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
        private const float BallGravityScale = 2.2f;
        private const float BallLinearDamping = 0.05f;
        private const float BallAngularDamping = 0.25f;
        private const float PanMass = 1.2f;
        private const float PanGravityScale = 2.0f;
        private const float PanLinearDamping = 0.05f;
        private const float PanAngularDamping = 0.1f;
        private const float PanColliderMargin = 0.92f;
        private const float FloorWidth = 10.4f;
        private const float FloorHeight = 0.5f;
        private const float FloorTopY = -8.6f;
        private const float FloorGapBelowPan = 1.5f;
        private const float Bounciness = 0.35f;
        private const float Friction = 0.4f;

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
        /// with impulses pointing away from the board. Returns null for a missing pan; on failure the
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

            var material = new PhysicsMaterial2D("BalanceSpill") { bounciness = Bounciness, friction = Friction };
            _material = material;

            // Pan: runtime body + box fitted to the sprite of the pan's art child.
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
            panBody.linearVelocity = new Vector2(outward * (overflow ? 0.9f : 0.6f), overflow ? 0.4f : 0.2f);
            panBody.angularVelocity = outward * (overflow ? 140f : 80f);

            var panCollider = pan.gameObject.AddComponent<BoxCollider2D>();
            _panCollider = panCollider;
            panCollider.sharedMaterial = material;
            var art = pan.Find("Square (2)")?.GetComponent<SpriteRenderer>();
            if (art == null) art = pan.GetComponentInChildren<SpriteRenderer>();
            if (art != null)
            {
                var bounds = art.localBounds;
                var center = pan.InverseTransformPoint(art.transform.TransformPoint(bounds.center));
                var scale = art.transform.localScale;
                panCollider.offset = new Vector2(center.x, center.y);
                panCollider.size = new Vector2(bounds.size.x * scale.x, bounds.size.y * scale.y) * PanColliderMargin;
            }
            else
            {
                Debug.LogWarning("[BalancePhysicsSpill] pan has no SpriteRenderer; using a default collider size.", pan);
                panCollider.size = new Vector2(0.64f, 0.64f);
            }

            // Balls: reuse the prefab's body and collider; capture first so Release can undo it.
            var balls = spillPath != null ? spillPath.GetBalls() : null;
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
                    rb.position = ball.transform.position;
                    rb.rotation = ball.transform.eulerAngles.z;
                    float spin = UnityEngine.Random.value < 0.5f ? -1f : 1f;
                    rb.linearVelocity = new Vector2(
                        outward * UnityEngine.Random.Range(overflow ? 1.2f : 0.6f, overflow ? 2.4f : 1.5f),
                        UnityEngine.Random.Range(overflow ? 0.5f : 0.1f, overflow ? 1.4f : 0.7f));
                    rb.angularVelocity = spin * UnityEngine.Random.Range(overflow ? 180f : 120f, overflow ? 540f : 360f);
                }
            }

            // Floor: static collider under the pan so the spill bounces and settles inside the camera.
            float topY = Mathf.Min(FloorTopY, pan.position.y - FloorGapBelowPan);
            _floor = new GameObject("BalanceSpillFloor");
            if (owner != null) _floor.transform.SetParent(owner.transform, true);
            _floor.transform.localScale = Vector3.one;
            _floor.transform.position = new Vector3(0f, topY - FloorHeight * 0.5f, 0f);
            var floorCollider = _floor.AddComponent<BoxCollider2D>();
            floorCollider.size = new Vector2(FloorWidth, FloorHeight);
            floorCollider.sharedMaterial = material;
        }
    }
}
