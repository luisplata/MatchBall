using Infra.UnityAudio;
using UnityEngine;

namespace Presentation.Game
{
    /// <summary>
    /// One per human board root. Gives the placement deadline a voice: while
    /// <see cref="PlacementDeadlineController.IsCounting"/> is true it plays <c>sfx_deadline_tick</c>
    /// once per <see cref="tickIntervalSeconds"/>, and it is silent the instant the clock stops
    /// (queue busy, game over, expired, tutorial inactive, app backgrounded) — all of those already
    /// read as "not counting" from the controller, so this view owns no state of its own.
    /// </summary>
    /// <remarks>
    /// The accumulator pauses instead of resetting when the clock stops, so the sub-second busy
    /// window of every accepted placement cannot starve the tick forever. It does reset when the
    /// deadline itself restarts (a real placement consumed the front ball), detected by
    /// <see cref="PlacementDeadlineController.RemainingSeconds"/> jumping up, so a fresh window
    /// starts its first tick a full interval in. Through <see cref="SfxPlayer"/> it degrades to
    /// silence with no <see cref="IMusicController"/> (design D9).
    /// </remarks>
    public sealed class DeadlineAudioView : MonoBehaviour
    {
        [SerializeField] private PlacementDeadlineController deadline;

        [Tooltip("Seconds between ticks. The design floor is one second: faster reads as a broken beep.")]
        [SerializeField, Min(1f)] private float tickIntervalSeconds = 1f;

        private float _elapsed;
        private float _lastRemaining;

        private void OnEnable()
        {
            // Same runtime composition as the risk view: the deadline controller sits on this root.
            if (deadline == null) deadline = GetComponent<PlacementDeadlineController>();
            if (deadline == null)
            {
                Debug.LogWarning($"[DeadlineAudioView] no deadline reference on '{name}'.", this);
                enabled = false;
            }
        }

        private void Update()
        {
            if (deadline == null || !deadline.IsCounting)
            {
                // Silent when the clock is not running; the accumulator is kept so the next counted
                // frame resumes the cadence instead of restarting it.
                return;
            }

            var remaining = deadline.RemainingSeconds;

            // The controller only ever lowers RemainingSeconds while it accrues, so any increase is
            // a Reset() (a placement consumed the ball) and the tick phase starts from zero.
            if (remaining > _lastRemaining) _elapsed = 0f;
            _lastRemaining = remaining;

            _elapsed += Time.unscaledDeltaTime;
            if (_elapsed < tickIntervalSeconds) return;

            // Restart the window instead of subtracting one interval: a long hitch must never bank
            // several ticks and fire them on consecutive frames.
            _elapsed = 0f;
            SfxPlayer.Play(AudioCatalog.SfxDeadlineTick);
        }
    }
}
