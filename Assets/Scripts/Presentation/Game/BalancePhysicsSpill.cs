using System;
using System.Collections.Generic;
using Spaguetti.Game;
using UnityEngine;

namespace Presentation.Game
{
    /// <summary>
    /// Hands a detaching balance pan and the balls it held to real 2D runtime physics: reuses each
    /// ball's existing Rigidbody2D/CircleCollider2D, adds a Rigidbody2D/BoxCollider2D to the pan and
    /// a temporary static floor with a shared runtime physics material. <see cref="Release"/> is
    /// idempotent and restores every captured field and destroys every added object.
    /// </summary>
    public sealed class BalancePhysicsSpill
    {
        // Tuning calibrated in Play against the 900x1900 Game view (visible x +-4.74, y +-10).
        // The hold pose (67deg Imbalance / squashed Overflow, also on the 180deg-flipped PvP board)
        // leaves the pan around y -5 and the ball stack up to ~3.9 u outside the frame. Slow gravity,
        // a real upward arc and the frame-aware inward drift below bring the spill back inside the
        // frame so it lands, bounces and rolls on a visible floor within the ~1 s beat.
        private const float BallGravityScale = 1.2f;
        private const float BallLinearDamping = 0.05f;
        private const float BallAngularDamping = 0.25f;
        private const float ImbalanceLift = 2f;
        private const float OverflowLiftMin = 2f;
        private const float OverflowLiftMax = 3f;
        private const float OverflowLateralMin = 0.8f;
        private const float OverflowLateralMax = 1.6f;
        private const float ImbalanceMinLateral = 0.6f;
        // Lateral speed is chosen so the farthest-outside ball crosses into the frame at
        // EntryTimeShare of its fall time (leaving room even when a frame stall shortens the
        // physics window); DefaultHalfWidth is the 900x1900 fallback without an orthographic camera.
        private const float DefaultHalfWidth = 4.74f;
        private const float FrameMargin = 0.5f;
        private const float EntryTimeShare = 0.6f;
        private const float MaxLateralSpeed = 8f;
        private const float PanLateralShare = 0.9f;
        private const float PanMinLateral = 0.6f;
        private const float PanSpin = 140f;
        private const float PanMass = 1.2f;
        private const float PanGravityScale = 1.4f;
        private const float PanLinearDamping = 0.05f;
        private const float PanAngularDamping = 0.1f;
        // Design-size pan box on the side opposite the resting balls: the fitted sprite box
        // (1.44x0.70 real bounds) overlapped the ball sitting on the pan at detach and Physics2D
        // kicked the stack. The ball's bottom is 0.01 above the pan centre (Imbalance) or 0.09
        // below it when the Overflow squash scales the stack spacing by 0.84, so the box edge
        // stops 0.14 from the centre on the far side.
        private const float PanColliderWidth = 0.64f;
        private const float PanColliderHeight = 0.52f;
        private const float PanColliderTopInset = 0.14f;
        // Floor: wide slab covering the whole frame width, so both spill sides and the flipped PvP
        // board land on it. Its top sits FloorGap below the lowest detached piece (pan or ball),
        // which keeps the bounce in frame (~y -6 on the P1 board, ~y +1 on the flipped PvP board).
        private const float FloorWidth = 26f;
        private const float FloorHeight = 0.5f;
        private const float FloorGap = 1f;
        private const float Bounciness = 0.55f;
        private const float Friction = 0.25f;

        private struct BallState
        {
            public Rigidbody2D rb;
            public CircleCollider2D col;
            public float gravityScale, linearDamping, angularDamping;
            public RigidbodyInterpolation2D interpolation;
            public CollisionDetectionMode2D collisionDetection;
            public bool enabled, isTrigger;
            public PhysicsMaterial2D material;
        }

        private readonly List<BallState> _balls = new();
        private Rigidbody2D _panBody;
        private BoxCollider2D _panCollider;
        private GameObject _floor;
        private PhysicsMaterial2D _material;
        private bool _released;

        /// <summary>
        /// Detaches <paramref name="pan"/> and the balls of <paramref name="spillPath"/> into 2D physics
        /// with a frame-aware arc toward the board axis. Returns null for a missing pan; on failure the
        /// partial setup is released and the exception is rethrown.
        /// </summary>
        public static BalancePhysicsSpill Launch(Transform pan, Path spillPath, Transform root, GameObject owner, GameOverCause cause, bool spillLeft)
        {
            if (pan == null) return null;
            var spill = new BalancePhysicsSpill();
            try
            {
                spill.Build(pan, spillPath, root, owner, cause, spillLeft);
                return spill;
            }
            catch
            {
                spill.Release();
                throw;
            }
        }

        /// <summary>
        /// Stops every body, restores the balls' captured physics fields and destroys the pan's added
        /// components, the temporary floor and the runtime material. Idempotent and null-safe.
        /// </summary>
        public void Release()
        {
            if (_released) return;
            _released = true;
            for (int i = 0; i < _balls.Count; i++)
            {
                var state = _balls[i];
                if (state.rb != null)
                {
                    state.rb.linearVelocity = Vector2.zero;
                    state.rb.angularVelocity = 0f;
                    state.rb.gravityScale = state.gravityScale;
                    state.rb.linearDamping = state.linearDamping;
                    state.rb.angularDamping = state.angularDamping;
                    state.rb.interpolation = state.interpolation;
                    state.rb.collisionDetectionMode = state.collisionDetection;
                }
                if (_panCollider != null && state.col != null) Physics2D.IgnoreCollision(_panCollider, state.col, false);
                if (state.col != null)
                {
                    state.col.enabled = state.enabled;
                    state.col.isTrigger = state.isTrigger;
                    state.col.sharedMaterial = state.material;
                }
            }
            _balls.Clear();
            if (_panBody != null) UnityEngine.Object.Destroy(_panBody);
            _panBody = null;
            if (_panCollider != null) UnityEngine.Object.Destroy(_panCollider);
            _panCollider = null;
            if (_floor != null) UnityEngine.Object.Destroy(_floor);
            _floor = null;
            if (_material != null) UnityEngine.Object.Destroy(_material);
            _material = null;
        }

        private void Build(Transform pan, Path spillPath, Transform root, GameObject owner, GameOverCause cause, bool spillLeft)
        {
            bool overflow = cause == GameOverCause.Overflow;
            float facing = root != null ? Mathf.Sign(root.right.x) : 1f;
            if (facing == 0f) facing = 1f;
            float outward = (spillLeft ? -1f : 1f) * facing;
            // Lateral impulses go back toward the board axis so the spill crosses into the frame
            // instead of leaving it (gravity and the lift are world up, so the arc rises on screen
            // in both board orientations).
            float inward = -outward;

            // Frame edges in world x (orthographic main camera; default 900x1900 view as fallback).
            float frameLeft = -DefaultHalfWidth, frameRight = DefaultHalfWidth;
            var camera = Camera.main;
            if (camera != null && camera.orthographic)
            {
                float halfWidth = camera.orthographicSize * camera.aspect;
                frameLeft = camera.transform.position.x - halfWidth;
                frameRight = camera.transform.position.x + halfWidth;
            }

            // Pre-pass over the spill: lowest piece (sets the floor height) and how far the spill
            // starts outside the frame (sets the inward speed that brings it back in view).
            var balls = spillPath != null ? spillPath.GetBalls() : null;
            float lowest = pan.position.y, lowY = pan.position.y, lowRadius = 0f;
            float farY = pan.position.y, farRadius = 0f, maxOutside = 0f, ballSide = 1f;
            bool ballSideSet = false;
            if (balls != null)
            {
                for (int i = 0; i < balls.Count; i++)
                {
                    var ball = balls[i];
                    if (ball == null) continue;
                    var col = ball.GetComponent<CircleCollider2D>();
                    if (col == null) continue;
                    float radius = col.radius * Mathf.Max(Mathf.Abs(ball.transform.lossyScale.x), Mathf.Abs(ball.transform.lossyScale.y));
                    Vector3 p = ball.transform.position;
                    if (!ballSideSet) { ballSideSet = true; ballSide = pan.InverseTransformPoint(p).y < 0f ? -1f : 1f; }
                    if (p.y - radius < lowest) { lowest = p.y - radius; lowY = p.y; lowRadius = radius; }
                    float outside = p.x > frameRight ? p.x - frameRight : (p.x < frameLeft ? frameLeft - p.x : 0f);
                    if (outside > maxOutside) { maxOutside = outside; farY = p.y; farRadius = radius; }
                }
            }
            float floorTop = lowest - FloorGap;
            float referenceY = maxOutside > 0f ? farY : lowY;
            float referenceRadius = maxOutside > 0f ? farRadius : lowRadius;
            float fall = Mathf.Max(0.1f, referenceY - (floorTop + referenceRadius));
            float gravity = -Physics2D.gravity.y * BallGravityScale;
            if (gravity < 0.01f) gravity = 9.81f * BallGravityScale;
            float referenceLift = overflow ? OverflowLiftMax : ImbalanceLift;
            float referenceFlight = (referenceLift + Mathf.Sqrt(referenceLift * referenceLift + 2f * gravity * fall)) / gravity;
            // Cluster lateral speed: the farthest-outside ball crosses the frame edge at
            // EntryTimeShare of its fall. The whole cluster uses this speed so it translates inward
            // without compressing into itself (compression chains momentum into the pan and kicks
            // it at detach), and the pan is thrown along with it. Spills already inside the frame
            // (Overflow, the P2 PvE board) only get a slight inward drift.
            float bringIn = Mathf.Clamp((maxOutside + FrameMargin) / Mathf.Max(0.05f, EntryTimeShare * referenceFlight), 0f, MaxLateralSpeed);

            var material = new PhysicsMaterial2D("BalanceSpill") { bounciness = Bounciness, friction = Friction };
            _material = material;

            // Pan: runtime body on the spill pose with a design-size box on the far side of the
            // resting ball (the fitted sprite box 1.44x0.70 overlapped that ball and Physics2D
            // kicked the stack at detach). The pan rides in with the cluster and bounces off the
            // floor instead of sliding out of the frame.
            var panBody = pan.gameObject.AddComponent<Rigidbody2D>();
            _panBody = panBody;
            panBody.bodyType = RigidbodyType2D.Dynamic;
            panBody.simulated = true;
            panBody.mass = PanMass;
            panBody.gravityScale = PanGravityScale;
            panBody.linearDamping = PanLinearDamping;
            panBody.angularDamping = PanAngularDamping;
            panBody.interpolation = RigidbodyInterpolation2D.Interpolate;
            panBody.collisionDetectionMode = CollisionDetectionMode2D.Continuous;
            panBody.position = pan.position;
            panBody.rotation = pan.eulerAngles.z;

            var panCollider = pan.gameObject.AddComponent<BoxCollider2D>();
            _panCollider = panCollider;
            panCollider.sharedMaterial = material;
            var art = pan.Find("Square (2)")?.GetComponent<SpriteRenderer>();
            if (art == null) art = pan.GetComponentInChildren<SpriteRenderer>();
            float centerX = 0f;
            if (art != null)
            {
                var bounds = art.localBounds;
                centerX = pan.InverseTransformPoint(art.transform.TransformPoint(bounds.center)).x;
            }
            else
            {
                Debug.LogWarning("[BalancePhysicsSpill] pan has no SpriteRenderer; centring the default collider.", pan);
            }
            panCollider.size = new Vector2(PanColliderWidth, PanColliderHeight);
            // Box on the side of the pan away from the first resting ball (world-down in both
            // board orientations), so the pan meets the floor with its underside.
            panCollider.offset = new Vector2(centerX, -ballSide * (PanColliderHeight * 0.5f + PanColliderTopInset));

            // Balls: reuse the prefab's body and collider; capture first so Release can undo it.
            if (balls != null)
            {
                for (int i = 0; i < balls.Count; i++)
                {
                    var ball = balls[i];
                    if (ball == null) continue;
                    var rb = ball.GetComponent<Rigidbody2D>();
                    var col = ball.GetComponent<CircleCollider2D>();
                    if (rb == null || col == null)
                    {
                        Debug.LogWarning($"[BalancePhysicsSpill] ball '{ball.name}' lacks Rigidbody2D/CircleCollider2D; skipped.", ball);
                        continue;
                    }
                    _balls.Add(new BallState
                    {
                        rb = rb,
                        col = col,
                        gravityScale = rb.gravityScale,
                        linearDamping = rb.linearDamping,
                        angularDamping = rb.angularDamping,
                        interpolation = rb.interpolation,
                        collisionDetection = rb.collisionDetectionMode,
                        enabled = col.enabled,
                        isTrigger = col.isTrigger,
                        material = col.sharedMaterial,
                    });
                    rb.gravityScale = BallGravityScale;
                    rb.linearDamping = BallLinearDamping;
                    rb.angularDamping = BallAngularDamping;
                    rb.interpolation = RigidbodyInterpolation2D.Interpolate;
                    rb.collisionDetectionMode = CollisionDetectionMode2D.Continuous;
                    col.enabled = true;
                    col.isTrigger = false;
                    col.sharedMaterial = material;
                    // The pan sits inside the ball stack on the 180deg-flipped PvP board (ball0
                    // above it, balls 1-3 below it), so any pan box overlaps a resting ball at
                    // detach; keep pan-vs-its-balls out of Physics2D so the handoff never kicks
                    // the stack. The pan still collides with the floor and the balls with each other.
                    Physics2D.IgnoreCollision(panCollider, col, true);
                    rb.position = ball.transform.position;
                    rb.rotation = ball.transform.eulerAngles.z;
                    float lateral, lift;
                    if (overflow)
                    {
                        lateral = UnityEngine.Random.Range(OverflowLateralMin, OverflowLateralMax);
                        lift = UnityEngine.Random.Range(OverflowLiftMin, OverflowLiftMax);
                    }
                    else
                    {
                        lateral = Mathf.Max(ImbalanceMinLateral, bringIn);
                        lift = ImbalanceLift;
                    }
                    if (bringIn > lateral) lateral = bringIn;
                    float spin = UnityEngine.Random.value < 0.5f ? -1f : 1f;
                    rb.linearVelocity = new Vector2(inward * lateral, lift);
                    rb.angularVelocity = spin * UnityEngine.Random.Range(overflow ? 180f : 120f, overflow ? 540f : 360f);
                }
            }

            // Floor: static slab under the whole spill so the pan and balls land and bounce in view.
            // At least the calibrated 26-unit portrait width, and wide enough to span the whole
            // visible frame when the camera is wider (landscape local PvP: 42.22 units wide), so a
            // spill under either board lands on the slab inside the frame.
            float floorWidth = Mathf.Max(FloorWidth, frameRight - frameLeft + 4f);
            _floor = new GameObject("BalanceSpillFloor");
            if (owner != null) _floor.transform.SetParent(owner.transform, true);
            _floor.transform.localScale = Vector3.one;
            _floor.transform.position = new Vector3(0f, floorTop - FloorHeight * 0.5f, 0f);
            var floorCollider = _floor.AddComponent<BoxCollider2D>();
            floorCollider.size = new Vector2(floorWidth, FloorHeight);
            floorCollider.sharedMaterial = material;

            // Launch velocities go last: configuring colliders can make Physics2D resolve an
            // overlap on the spot, so the handoff must be the final write.
            panBody.linearVelocity = new Vector2(
                inward * (overflow ? 0.8f : Mathf.Max(PanMinLateral, bringIn * PanLateralShare)),
                overflow ? 0.7f : 0.6f);
            panBody.angularVelocity = outward * PanSpin;
        }
    }
}
