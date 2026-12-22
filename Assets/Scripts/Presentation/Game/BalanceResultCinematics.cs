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
    /// balls on both paths) in the board root's frame, and always restores every transform, scale,
    /// useWorldSpace and world position exactly. Visual only; never throws to its caller.
    /// </summary>
    public static class BalanceResultCinematics
    {
        public const float ImbalanceSeconds = 0.85f;
        public const float OverflowSeconds = 0.80f;
        public const float ObjectiveSeconds = 0.75f;
        private const float SettleTimeoutSeconds = 0.35f;

        /// <summary>Nominal beat length for a cause; Unknown (never sent here) falls back to Imbalance.</summary>
        public static float Duration(GameOverCause cause) =>
            cause == GameOverCause.Overflow ? OverflowSeconds
            : cause == GameOverCause.Objective ? ObjectiveSeconds
            : ImbalanceSeconds;

        /// <summary>
        /// Runs the beat for <paramref name="featured"/> (loser for Imbalance/Overflow, winner for
        /// Objective). Completes after the nominal duration or when the owner is destroyed; all
        /// nodes are restored before returning.
        /// </summary>
        public static async UniTask PlayAsync(IPlayer featured, GameOverCause cause, MonoBehaviour owner)
        {
            if (featured == null || owner == null) return;
            Rig rig = null;
            try
            {
                var token = owner.GetCancellationTokenOnDestroy();
                if (!(featured.GetBalance() is Balance balance) || balance == null) return;
                var root = balance.transform.parent;
                if (root == null) return;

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

                rig = Rig.Capture(balance, root);
                if (rig == null) return;

                float seconds = Duration(cause);
                rig.Tween = DOTween.To(() => rig.Progress, value => { rig.Progress = value; rig.Apply(cause); }, 1f, seconds)
                    .SetEase(Ease.Linear).SetUpdate(true).SetLink(owner.gameObject);

                // The unscaled delay is the clock: a tween killed externally still ends the beat on
                // time and the finally restores the pose.
                await UniTask.Delay(TimeSpan.FromSeconds(seconds), DelayType.UnscaledDeltaTime, cancellationToken: token);
            }
            catch (OperationCanceledException)
            {
                // The scene unloaded mid-beat: nothing left to restore or reveal.
            }
            catch (Exception exception)
            {
                Debug.LogWarning($"[BalanceResultCinematics] {cause} beat failed: {exception}", owner);
            }
            finally
            {
                rig?.Finish();
            }
        }

        private sealed class Rig
        {
            private struct Target { public Transform t; public Vector3 pos; public Quaternion rot; public Vector3 scale; }
            private struct LineState { public LineRenderer lr; public bool worldSpace; public Vector3[] points; }
            private struct Pose { public float angle, sx, sy, dx, dy; }

            private readonly List<Target> _targets = new();
            private readonly List<LineState> _lines = new();
            private Vector3 _pivot, _right, _up, _forward;
            private float _sign = 1f;
            private bool _restored;

            public Tween Tween;
            public float Progress;

            public static Rig Capture(Balance balance, Transform root)
            {
                var rig = new Rig();
                var seen = new HashSet<Transform>();
                var bt = balance.transform;

                rig.Add(seen, root.Find("SplitBalance"));
                rig.Add(seen, root.Find("SplitBalance (1)"));
                var panL = root.Find("BalanceLeftArt");
                var panR = root.Find("BalanceRightArt");
                rig.Add(seen, panL);
                rig.Add(seen, panR);
                rig.AddLineRoot(seen, bt.Find("Line"));
                rig.AddLineRoot(seen, bt.Find("LineaBase"));

                var left = balance.GetLeftPath();
                var right = balance.GetRightPath();
                AddBalls(rig, seen, left);
                AddBalls(rig, seen, right);
                if (rig._targets.Count == 0)
                {
                    rig.RestoreLines();
                    return null;
                }

                rig._pivot = panL != null && panR != null ? 0.5f * (panL.position + panR.position) : bt.position;
                rig._right = root.right;
                rig._up = root.up;
                rig._forward = root.forward;
                rig._sign = (left?.GetOnlyBalls() ?? 0) >= (right?.GetOnlyBalls() ?? 0) ? 1f : -1f;
                return rig;
            }

            private void Add(HashSet<Transform> seen, Transform t)
            {
                if (t == null || !seen.Add(t)) return;
                _targets.Add(new Target { t = t, pos = t.position, rot = t.rotation, scale = t.localScale });
            }

            // Adds a line root as a flat target and parks its LineRenderers (own and shadow
            // children) in local space so they ride the moving transform.
            private void AddLineRoot(HashSet<Transform> seen, Transform lineRoot)
            {
                if (lineRoot == null) return;
                Add(seen, lineRoot);
                foreach (var lr in lineRoot.GetComponentsInChildren<LineRenderer>(true))
                {
                    var points = new Vector3[lr.positionCount];
                    for (int i = 0; i < points.Length; i++) points[i] = lr.GetPosition(i);
                    bool worldSpace = lr.useWorldSpace;
                    lr.useWorldSpace = false;
                    for (int i = 0; i < points.Length; i++) lr.SetPosition(i, lr.transform.InverseTransformPoint(points[i]));
                    _lines.Add(new LineState { lr = lr, worldSpace = worldSpace, points = points });
                }
            }

            private static void AddBalls(Rig rig, HashSet<Transform> seen, Path path)
            {
                if (path == null) return;
                var balls = path.GetBalls();
                if (balls == null) return;
                foreach (var ball in balls)
                {
                    if (ball != null) rig.Add(seen, ball.transform);
                }
            }

            // Poses every target from its captured original: scale and rotate about the panes' midpoint.
            public void Apply(GameOverCause cause)
            {
                var pose = Evaluate(cause, Progress, _sign);
                var rot = Quaternion.AngleAxis(pose.angle, _forward);
                var scale = new Vector3(pose.sx, pose.sy, 1f);
                var shift = _right * pose.dx + _up * pose.dy;
                for (int i = 0; i < _targets.Count; i++)
                {
                    var target = _targets[i];
                    if (target.t == null) continue;
                    var d = target.pos - _pivot;
                    var local = new Vector3(Vector3.Dot(d, _right) * pose.sx, Vector3.Dot(d, _up) * pose.sy, Vector3.Dot(d, _forward));
                    var pos = _pivot + rot * (_right * local.x + _up * local.y + _forward * local.z) + shift;
                    target.t.SetPositionAndRotation(pos, rot * target.rot);
                    target.t.localScale = Vector3.Scale(target.scale, scale);
                }
            }

            // Idempotent teardown: kill the tween (no callback), restore targets, then lines in reverse order.
            public void Finish()
            {
                if (_restored) return;
                _restored = true;
                if (Tween != null) { Tween.Kill(false); Tween = null; }
                for (int i = 0; i < _targets.Count; i++)
                {
                    var target = _targets[i];
                    if (target.t == null) continue;
                    target.t.SetPositionAndRotation(target.pos, target.rot);
                    target.t.localScale = target.scale;
                }
                RestoreLines();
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
                if (p <= 0f || p >= 1f) return new Pose { sx = 1f, sy = 1f }; // exact rest at both ends
                switch (cause)
                {
                    case GameOverCause.Overflow: return EvaluateOverflow(p);
                    case GameOverCause.Objective: return EvaluateObjective(p);
                    default: return EvaluateImbalance(p, sign);
                }
            }

            // Anticipation -5deg; quadratic fall to 67deg with a 1.25 u local descent; hold; ease back.
            private static Pose EvaluateImbalance(float p, float sign)
            {
                float angle, dy;
                if (p < 0.12f) { angle = -5f * OutQuad(p / 0.12f); dy = 0f; }
                else if (p < 0.48f) { float k = Square((p - 0.12f) / 0.36f); angle = -5f + 72f * k; dy = -1.25f * k; }
                else if (p < 0.62f) { angle = 67f; dy = -1.25f; }
                else { float inv = 1f - (p - 0.62f) / 0.38f; angle = 67f * inv * inv; dy = -1.25f * inv * inv; }
                return new Pose { angle = angle * sign, dy = dy, sx = 1f, sy = 1f };
            }

            // Swell +3%; squash to 1.06/0.84 with a 0.45 u sink and sin(p*80) rattle; OutBack rebound; settle.
            private static Pose EvaluateOverflow(float p)
            {
                float sx, sy, dy, rattle;
                if (p < 0.12f)
                {
                    float u = OutQuad(p / 0.12f);
                    sx = 1f - 0.015f * u; sy = 1f + 0.03f * u; dy = 0.05f * u; rattle = 0f;
                }
                else if (p < 0.40f)
                {
                    float k = Square((p - 0.12f) / 0.28f);
                    sx = 0.985f + 0.075f * k; sy = 1.03f - 0.19f * k; dy = 0.05f - 0.50f * k; rattle = 0.045f * k;
                }
                else if (p < 0.55f) { sx = 1.06f; sy = 0.84f; dy = -0.45f; rattle = 0.055f; }
                else if (p < 0.84f)
                {
                    float v = (p - 0.55f) / 0.29f;
                    float cubic = OutCubic(v);
                    sx = 1.06f - 0.06f * cubic; sy = 0.84f + 0.16f * OutBack(v); dy = -0.45f * (1f - cubic);
                    rattle = 0.045f * (1f - v) * (1f - v);
                }
                else { float v = (p - 0.84f) / 0.16f; sx = 1f; sy = 1f - 0.02f * Mathf.Sin(Mathf.PI * v); dy = 0f; rattle = 0f; }
                return new Pose { dx = Mathf.Sin(p * 80f) * rattle, sx = sx, sy = sy, dy = dy };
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
            private static float OutCubic(float x) => 1f - (1f - x) * (1f - x) * (1f - x);

            private static float OutBack(float x)
            {
                const float c1 = 1.70158f;
                const float c3 = c1 + 1f;
                float t = x - 1f;
                return 1f + c3 * t * t * t + c1 * t * t;
            }
        }
    }
}
