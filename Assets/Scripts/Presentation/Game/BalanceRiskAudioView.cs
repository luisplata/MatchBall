using Domain.Services;
using Infra.UnityAudio;
using UnityEngine;

namespace Presentation.Game
{
    /// <summary>
    /// One per board root, composed at runtime next to <see cref="BalanceDangerShakeView"/>. Listens
    /// to <see cref="Balance.RiskChanged"/> and gives the graded near-loss risk a voice:
    /// <see cref="BalanceRisk.Mild"/> plays <c>sfx_balance_tilt</c>,
    /// <see cref="BalanceRisk.Strong"/> plays <c>sfx_balance_critical</c>, and
    /// <see cref="BalanceRisk.Safe"/> stays silent. The AI board is composed too but never sounds,
    /// matching the shake view: the player can only act on a board they own.
    /// </summary>
    /// <remarks>
    /// Two rules keep the alarm from machine-gunning:
    /// <list type="bullet">
    /// <item>
    /// <b>Change, not level.</b> The event already fires only on a real transition, and a repeated
    /// level is ignored. Mild never re-fires on its own: it is a warning, not a pulse.
    /// </item>
    /// <item>
    /// <b>A cooldown per ID.</b> A quick Mild&lt;-&gt;Strong oscillation still collapses into one
    /// hit per window, so a per-frame flip cannot stack sounds. <c>sfx_balance_critical</c> is the
    /// exception the design allows: a sustained Strong is an alarm, so it repeats as a slow
    /// heartbeat every <see cref="criticalCooldownSeconds"/> until the risk clears or the game ends.
    /// </item>
    /// </list>
    /// It writes no gameplay state and, through <see cref="SfxPlayer"/>, degrades to silence when
    /// the scene has no <see cref="IMusicController"/> (design D9).
    /// </remarks>
    public sealed class BalanceRiskAudioView : MonoBehaviour
    {
        [SerializeField] private Balance balance;

        [Header("Anti-machine-gun cooldowns (unscaled seconds)")]
        [Tooltip("Minimum time between two sfx_balance_tilt hits while the risk oscillates.")]
        [SerializeField, Min(0f)] private float tiltCooldownSeconds = 1.2f;

        [Tooltip("Minimum time between two sfx_balance_critical hits, including the sustained-Strong pulse.")]
        [SerializeField, Min(0f)] private float criticalCooldownSeconds = 2f;

        // The last observed level; Safe until the view adopts the board's live risk.
        private BalanceRisk _risk = BalanceRisk.Safe;
        private float _nextTiltAt;
        private float _nextCriticalAt;

        private GameManager _gameManager;

        private void OnEnable()
        {
            // Resolved from the board root when the view is composed at runtime, so the scene needs
            // no serialized reference and the two board roots stay byte-identical.
            if (balance == null) balance = GetComponentInChildren<Balance>(true);
            if (balance == null)
            {
                Debug.LogWarning($"[BalanceRiskAudioView] no balance reference on '{name}'.", this);
                enabled = false;
                return;
            }

            // Once, never per frame: the same lookup the shake view already makes safe.
            _gameManager = FindFirstObjectByType<GameManager>();
            balance.RiskChanged += OnRiskChanged;

            // Adopt the live level without a sound: only a transition is audible.
            _risk = balance.CurrentRisk;
        }

        private void OnDisable()
        {
            if (balance != null) balance.RiskChanged -= OnRiskChanged;
        }

        private void OnDestroy()
        {
            if (balance != null) balance.RiskChanged -= OnRiskChanged;
        }

        private void OnRiskChanged(BalanceRisk risk)
        {
            // A level repeated without a real transition is never re-fired: the event already only
            // fires on change, and this guard keeps a manual or duplicated raise silent.
            if (risk == _risk) return;
            _risk = risk;

            switch (risk)
            {
                case BalanceRisk.Mild:
                    TryPlay(AudioCatalog.SfxBalanceTilt, ref _nextTiltAt, tiltCooldownSeconds);
                    break;
                case BalanceRisk.Strong:
                    TryPlay(AudioCatalog.SfxBalanceCritical, ref _nextCriticalAt, criticalCooldownSeconds);
                    break;
            }
        }

        /// <summary>
        /// Sustained-Strong heartbeat. Nothing below runs for Safe or Mild, so the per-frame cost is
        /// one enum compare, and only a real alarm ever reaches the cooldown gate.
        /// </summary>
        private void Update()
        {
            if (_risk != BalanceRisk.Strong) return;
            if (!IsAudible()) return;

            var now = Time.unscaledTime;
            if (now < _nextCriticalAt) return;

            _nextCriticalAt = now + criticalCooldownSeconds;
            SfxPlayer.Play(AudioCatalog.SfxBalanceCritical);
        }

        private void TryPlay(string sfxId, ref float nextAt, float cooldownSeconds)
        {
            if (!IsAudible()) return;

            var now = Time.unscaledTime;
            if (now < nextAt) return;

            nextAt = now + cooldownSeconds;
            SfxPlayer.Play(sfxId);
        }

        /// <summary>
        /// Identity, not type: a human P2 is not a MachinePlayer, so this mirrors the shake view's
        /// ownership test and stays silent once either side of the match is over.
        /// </summary>
        private bool IsAudible()
        {
            if (_gameManager != null && _gameManager.IsGameOver()) return false;

            var player = balance != null ? balance.GetPlayer() : null;
            if (player == null || player.IsGameOver()) return false;

            return _gameManager != null
                   && (ReferenceEquals(player, _gameManager.GetFirstPlayer()) || _gameManager.IsLocalPvP());
        }
    }
}
