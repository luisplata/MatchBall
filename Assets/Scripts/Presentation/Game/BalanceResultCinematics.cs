using System;
using System.Collections.Generic;
using Cysharp.Threading.Tasks;
using DG.Tweening;
using Spaguetti.Game;
using UnityEngine;

namespace Presentation.Game
{
    /// <summary>
    /// Plays the cause-specific balance beat before the result reveals. Animates only the existing
    /// balance art of one board (stem, pans, Line/LineaBase with their shadow LineRenderers and the
    /// balls on both paths) in the board root's frame. Imbalance and Overflow hold the tipped or
    /// squashed pose and hand the spilling pan and its balls to runtime physics at the detach point;
    /// the returned handle restores everything exactly or drops the pose. Objective keeps the
    /// DOTween-only celebration and restores before returning. Visual only; never throws.
    /// </summary>
    public static class BalanceResultCinematics
    {
        public const float ImbalanceSeconds = 1.50f;
        public const float OverflowSeconds = 1.40f;
        public const float ObjectiveSeconds = 1.00f;
        public const float TiltSeconds = 0.45f;
        public const float SquashSeconds = 0.35f;
        private const float SettleTimeoutSeconds = 0.35f;
        private const float TiltEnd = TiltSeconds / ImbalanceSeconds;
        private const float SquashEnd = SquashSeconds / OverflowSeconds;

        /// <summary>Nominal beat length for a cause; Unknown (never sent here) falls back to Imbalance.</summary>
        public static float Duration(GameOverCause cause) =>
            cause == GameOverCause.Overflow ? OverflowSeconds
            : cause == GameOverCause.Objective ? ObjectiveSeconds
            : ImbalanceSeconds;

        private static float DetachProgress(GameOverCause cause) =>
            cause == GameOverCause.Overflow ? SquashEnd
            : cause == GameOverCause.Objective ? 1f
            : TiltEnd;

        /// <summary>
        /// Runs the beat for <paramref name="featured"/> (loser for Imbalance/Overflow, winner for
        /// Objective). Completes after the nominal duration or when the owner is destroyed. Objective
        /// restores before returning (null handle); Imbalance/Overflow leave the held pose and physics
        /// live and return a handle whose Release restores and whose Abandon drops it.
        /// </summary>
        public static async UniTask<BalanceBeatHandle> PlayAsync(IPlayer featured, GameOverCause cause, MonoBehaviour owner)
        {
            if (featured == null || owner == null) return null;
            Rig rig = null;
            bool handedOver = false;
            try
            {
                var token = owner.GetCancellationTokenOnDestroy();
                if (!(featured.GetBalance() is Balance balance) || balance == null) return null;
                var root = balance.transform.parent;
                if (root == null) return null;

                // Bounded wait for a settle loop still moving pans/lines; a stuck flag delays the
                // beat at most 0.35 s and never hangs the result.
                float waited = 0f;
                while (balance.IsBalancing && waited < SettleTimeoutSeconds)
                {
                    await UniTask.Yield(PlayerLoopTiming.Update, token);
                    waited += Time.unscaledDeltaTime;
                }

                var shake = root.GetComponent<BalanceDangerShakeView>();
                if (shake != null) shake.StopImmediately();

                rig = Rig.Capture(balance, root, cause, owner);
                if (rig == null) return null;

                float seconds = Duration(cause);
                rig.Tween = DOTween.To(() => rig.Progress, value => { rig.Progress = value; rig.Apply(cause); }, 1f, seconds)
                    .SetEase(Ease.Linear).SetUpdate(true).SetLink(owner.gameObject);

                // The unscaled delay is the clock: a tween killed externally still ends the beat on
                // time and the finally restores (or abandons) the beat state.
                await UniTask.Delay(TimeSpan.FromSeconds(seconds), DelayType.UnscaledDeltaTime, cancellationToken: token);

                if (cause == GameOverCause.Objective)
                {
                    rig.Finish();
                    return null;
                }

                rig.Hold(cause);
                var handle = new BalanceBeatHandle(rig);
                handedOver = true;
                return handle;
            }
            catch (OperationCanceledException)
            {
                // The scene unloaded mid-beat: nothing left to restore or reveal.
                return null;
            }
            catch (Exception exception)
            {
                Debug.LogWarning($"[BalanceResultCinematics] {cause} beat failed: {exception}", owner);
                return null;
            }
            finally
            {
                if (!handedOver) rig?.Cancel();
            }
        }

        internal sealed class Rig
        {
            private enum Role { Stem, PanLeft, PanRight, LineRoot, Ball }
            private struct Target { public Transform t; public Vector3 pos; public Quaternion rot; public Vector3 scale; public Role role; public bool leftSide; public bool detached; }
            private struct LineState { public LineRenderer lr; public bool worldSpace; public Vector3[] points; public bool beam; }
            private struct Pose { public float angle, sx, sy, dx, dy; }

            private readonly List<Target> _targets = new();
            private readonly List<LineState> _lines = new();
            private readonly List<BallanceControllerArt> _controllers = new();
            private Vector3 _pivot, _right, _up, _forward;
            private float _sign = 1f;
            private bool _restored;
            private bool _detached;
            private Transform _root;
            private MonoBehaviour _owner;
            private GameOverCause _cause;
            private Path _leftPath, _rightPath;
            private Transform _panLeft, _panRight;
            private bool _spillLeft;
            private float _detachProgress = 1f;
            private BalancePhysicsSpill _spill;

            public Tween Tween;
            public float Progress;

            public static Rig Capture(Balance balance, Transform root, GameOverCause cause, MonoBehaviour owner)
            {
                var rig = new Rig();
                var seen = new HashSet<Transform>();
                var bt = balance.transform;

                rig._owner = owner;
                rig._root = root;
                rig._cause = cause;
                rig._detachProgress = DetachProgress(cause);
                rig._panLeft = root.Find("BalanceLeftArt");
                rig._panRight = root.Find("BalanceRightArt");
                rig.Add(seen, root.Find("SplitBalance"), Role.Stem, false);
                rig.Add(seen, root.Find("SplitBalance (1)"), Role.Stem, false);
                rig.Add(seen, rig._panLeft, Role.PanLeft, true);
                rig.Add(seen, rig._panRight, Role.PanRight, false);
                rig.AddLineRoot(seen, bt.Find("Line"), true);
                rig.AddLineRoot(seen, bt.Find("LineaBase"), false);

                var left = balance.GetLeftPath();
                var right = balance.GetRightPath();
                rig._leftPath = left;
                rig._rightPath = right;
                AddBalls(rig, seen, left, true);
                AddBalls(rig, seen, right, false);

                rig._controllers.AddRange(balance.GetComponentsInChildren<BallanceControllerArt>(true));
                for (int i = 0; i < rig._controllers.Count; i++)
                {
                    if (rig._controllers[i] != null) rig._controllers[i].SetSuspended(true);
                }

                if (rig._targets.Count == 0)
                {
                    rig.RestoreLines();
                    rig.ResumeControllers();
                    rig._controllers.Clear();
                    return null;
                }

                rig._pivot = rig._panLeft != null && rig._panRight != null ? 0.5f * (rig._panLeft.position + rig._panRight.position) : bt.position;
                rig._right = root.right;
                rig._up = root.up;
                rig._forward = root.forward;
                rig._sign = (left?.GetOnlyBalls() ?? 0) >= (right?.GetOnlyBalls() ?? 0) ? 1f : -1f;
                rig._spillLeft = rig._sign > 0f;
                return rig;
            }

            private void Add(HashSet<Transform> seen, Transform t, Role role, bool leftSide)
            {
                if (t == null || !seen.Add(t)) return;
                _targets.Add(new Target { t = t, pos = t.position, rot = t.rotation, scale = t.localScale, role = role, leftSide = leftSide });
            }

            // Adds a line root as a flat target and parks its LineRenderers (own and shadow
            // children) in local space so they ride the moving transform.
            private void AddLineRoot(HashSet<Transform> seen, Transform lineRoot, bool beam)
            {
                if (lineRoot == null) return;
                Add(seen, lineRoot, Role.LineRoot, false);
                foreach (var lr in lineRoot.GetComponentsInChildren<LineRenderer>(true))
                {
                    var points = new Vector3[lr.positionCount];
                    for (int i = 0; i < points.Length; i++) points[i] = lr.GetPosition(i);
                    bool worldSpace = lr.useWorldSpace;
                    lr.useWorldSpace = false;
                    for (int i = 0; i < points.Length; i++) lr.SetPosition(i, lr.transform.InverseTransformPoint(points[i]));
                    _lines.Add(new LineState { lr = lr, worldSpace = worldSpace, points = points, beam = beam });
                }
            }

            private static void AddBalls(Rig rig, HashSet<Transform> seen, Path path, bool leftSide)
            {
                if (path == null) return;
                var balls = path.GetBalls();
                if (balls == null) return;
                foreach (var ball in balls)
                {
                    if (ball != null) rig.Add(seen, ball.transform, Role.Ball, leftSide);
                }
            }

            // Poses every target still owned by the beat; once p reaches the detach point the spilling
            // pan and its balls leave the tween for good.
            public void Apply(GameOverCause cause)
            {
                var pose = Evaluate(cause, Progress, _sign);
                var rot = Quaternion.AngleAxis(pose.angle, _forward);
                var scale = new Vector3(pose.sx, pose.sy, 1f);
                var shift = _right * pose.dx + _up * pose.dy;
                for (int i = 0; i < _targets.Count; i++)
                {
                    var target = _targets[i];
                    if (target.t == null || target.detached) continue;
                    var d = target.pos - _pivot;
                    var local = new Vector3(Vector3.Dot(d, _right) * pose.sx, Vector3.Dot(d, _up) * pose.sy, Vector3.Dot(d, _forward));
                    var pos = _pivot + rot * (_right * local.x + _up * local.y + _forward * local.z) + shift;
                    target.t.SetPositionAndRotation(pos, rot * target.rot);
                    target.t.localScale = Vector3.Scale(target.scale, scale);
                }

                if (cause != GameOverCause.Objective && !_detached && Progress >= _detachProgress) Detach();
            }

            // One-shot handoff: cuts the beam end on the spilling side at the midpoint between the
            // pans, launches the pan and its balls into physics and stops posing them.
            private void Detach()
            {
                if (_detached) return;
                _detached = true;
                try
                {
                    var pan = _spillLeft ? _panLeft : _panRight;
                    var mid = _panLeft != null && _panRight != null
                        ? 0.5f * (_panLeft.position + _panRight.position)
                        : (pan != null ? pan.position : _pivot);
                    int end = _spillLeft ? 0 : 1;
                    for (int i = 0; i < _lines.Count; i++)
                    {
                        var line = _lines[i];
                        if (!line.beam || line.lr == null || line.lr.positionCount <= end) continue;
                        line.lr.SetPosition(end, line.lr.transform.InverseTransformPoint(mid));
                    }

                    _spill = BalancePhysicsSpill.Launch(pan, _spillLeft ? _leftPath : _rightPath, _root,
                        _owner != null ? _owner.gameObject : null, _cause, _spillLeft);

                    for (int i = 0; i < _targets.Count; i++)
                    {
                        var target = _targets[i];
                        bool falls = (target.role == Role.PanLeft && _spillLeft)
                            || (target.role == Role.PanRight && !_spillLeft)
                            || (target.role == Role.Ball && target.leftSide == _spillLeft);
                        if (!falls) continue;
                        target.detached = true;
                        _targets[i] = target;
                    }
                }
                catch (Exception exception)
                {
                    // A failed handoff must never break the beat: warn, drop the partial spill and
                    // let the held pose plus Release carry on.
                    Debug.LogWarning($"[BalanceResultCinematics] detach failed: {exception}", _owner);
                    if (_spill != null) { _spill.Release(); _spill = null; }
                }
            }

            // Kills the tween and leaves the exact held pose (detaching now if the tween never reached it).
            public void Hold(GameOverCause cause)
            {
                if (Tween != null) { Tween.Kill(false); Tween = null; }
                Progress = 1f;
                Apply(cause);
            }

            // Idempotent teardown for Objective: kill the tween, restore targets and lines, resume art.
            public void Finish()
            {
                if (_restored) return;
                _restored = true;
                if (Tween != null) { Tween.Kill(false); Tween = null; }
                RestoreTargets();
                RestoreLines();
                ResumeControllers();
                _controllers.Clear();
            }

            // Idempotent exact restore used after the PvE panel is opaque: physics lets go first, then
            // transforms, lines and the balance art controllers come back.
            public void Release()
            {
                if (_restored) return;
                _restored = true;
                if (Tween != null) { Tween.Kill(false); Tween = null; }
                if (_spill != null) { _spill.Release(); _spill = null; }
                RestoreTargets();
                RestoreLines();
                ResumeControllers();
                _controllers.Clear();
            }

            // Idempotent drop without restoring (scene unload): the tween dies and references are cleared.
            public void Abandon()
            {
                if (_restored) return;
                _restored = true;
                if (Tween != null) { Tween.Kill(false); Tween = null; }
                _spill = null;
                _targets.Clear();
                _lines.Clear();
                _controllers.Clear();
            }

            public void Cancel()
            {
                if (_owner != null) Release();
                else Abandon();
            }

            private void RestoreTargets()
            {
                for (int i = 0; i < _targets.Count; i++)
                {
                    var target = _targets[i];
                    if (target.t == null) continue;
                    target.t.SetPositionAndRotation(target.pos, target.rot);
                    target.t.localScale = target.scale;
                }
            }

            private void ResumeControllers()
            {
                for (int i = 0; i < _controllers.Count; i++)
                {
                    var controller = _controllers[i];
                    if (controller == null) continue;
                    controller.SetSuspended(false);
                    try { controller.UpdatePositions(); }
                    catch (Exception exception)
                    {
                        Debug.LogWarning($"[BalanceResultCinematics] balance art resume failed: {exception}", controller);
                    }
                }
            }

            private void RestoreLines()
            {
                for (int i = _lines.Count - 1; i >= 0; i--)
                {
                    var line = _lines[i];
                    if (line.lr == null || line.points == null) continue;
                    line.lr.useWorldSpace = line.worldSpace;
                    for (int j = 0; j < line.points.Length; j++)
                        line.lr.SetPosition(j, line.worldSpace ? line.points[j] : line.lr.transform.InverseTransformPoint(line.points[j]));
                }
                _lines.Clear();
            }

            private static Pose Evaluate(GameOverCause cause, float p, float sign)
            {
                p = Mathf.Clamp01(p);
                if (p <= 0f) return new Pose { sx = 1f, sy = 1f }; // exact rest at the start
                switch (cause)
                {
                    case GameOverCause.Overflow: return EvaluateOverflow(p);
                    case GameOverCause.Objective: return EvaluateObjective(p);
                    default: return EvaluateImbalance(p, sign);
                }
            }

            // Anticipation -5deg then quadratic fall to 67deg with a 1.25 u descent; holds (no recovery).
            private static Pose EvaluateImbalance(float p, float sign)
            {
                float angle, dy;
                if (p >= TiltEnd) { angle = 67f; dy = -1.25f; }
                else
                {
                    float tp = p / TiltEnd;
                    if (tp < 0.15f) { angle = -5f * OutQuad(tp / 0.15f); dy = 0f; }
                    else { float k = Square((tp - 0.15f) / 0.85f); angle = -5f + 72f * k; dy = -1.25f * k; }
                }
                return new Pose { angle = angle * sign, dy = dy, sx = 1f, sy = 1f };
            }

            // Swell +3% then squash to 1.06/0.84 with a 0.5 u sink and sin(p*140) rattle; holds (no rebound).
            private static Pose EvaluateOverflow(float p)
            {
                if (p >= SquashEnd) return new Pose { sx = 1.06f, sy = 0.84f, dy = -0.45f };
                float tp = p / SquashEnd;
                float sx, sy, dy, dx;
                if (tp < 0.15f)
                {
                    float u = OutQuad(tp / 0.15f);
                    sx = 1f - 0.015f * u; sy = 1f + 0.03f * u; dy = 0.05f * u; dx = 0f;
                }
                else
                {
                    float k = Square((tp - 0.15f) / 0.85f);
                    sx = 0.985f + 0.075f * k; sy = 1.03f - 0.19f * k; dy = 0.05f - 0.50f * k;
                    dx = Mathf.Sin(p * 140f) * 0.05f * k * Mathf.Clamp01((1f - tp) / 0.15f);
                }
                return new Pose { dx = dx, sx = sx, sy = sy, dy = dy };
            }

            // Symmetric celebration: lift 0.55 w with a small landing dip, pulse 1+0.05/0.09 w, rock 6deg.
            private static Pose EvaluateObjective(float p)
            {
                float w = Mathf.Sin(Mathf.PI * p);
                float dy = 0.55f * w;
                if (p > 0.55f) dy -= 0.12f * Mathf.Sin(Mathf.PI * (p - 0.55f) / 0.45f);
                return new Pose { angle = 6f * Mathf.Sin(2f * Mathf.PI * p) * w, sx = 1f + 0.05f * w, sy = 1f + 0.09f * w, dy = dy };
            }

            private static float Square(float x) => x * x;
            private static float OutQuad(float x) => 1f - (1f - x) * (1f - x);
        }
    }

    /// <summary>Owns the fallen balance pose/physics left after a spill beat. Release restores exactly; Abandon drops it.</summary>
    public sealed class BalanceBeatHandle
    {
        private BalanceResultCinematics.Rig _rig;

        internal BalanceBeatHandle(BalanceResultCinematics.Rig rig)
        {
            _rig = rig;
        }

        /// <summary>True while the fallen pose/physics is still owned by this handle.</summary>
        public bool IsActive => _rig != null;

        /// <summary>Restores pose, lines, physics and art controllers exactly. Idempotent and null-safe.</summary>
        public void Release()
        {
            var rig = _rig;
            _rig = null;
            if (rig != null) rig.Release();
        }

        /// <summary>Kills the beat tween and drops references without restoring (scene unload cleans up).</summary>
        public void Abandon()
        {
            var rig = _rig;
            _rig = null;
            if (rig != null) rig.Abandon();
        }
    }
}
