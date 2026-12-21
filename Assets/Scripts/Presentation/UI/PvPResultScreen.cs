using System;
using Cysharp.Threading.Tasks;
using DG.Tweening;
using TMPro;
using UnityEngine;
using UnityEngine.SceneManagement;
using UnityEngine.UI;

namespace Presentation.UI
{
    /// <summary>
    /// Horizontal local-PvP result screen. Marks the winner (glow, crown, badge and the loser veil),
    /// reveals it once the splash is gone, guards Continue for a beat so a reflex tap cannot skip
    /// the result, and returns to the track on Continue without crediting coins or XP.
    /// </summary>
    public class PvPResultScreen : MonoBehaviour
    {
        // Reveal timeline: splash out (1.5 s, owned by the transition service) -> winner fade
        // (0.35 s) -> guard (0.35 s) -> Continue armed at ~2.2 s from load.
        private const float WinnerRevealSeconds = 0.35f;
        private const float ContinueGuardSeconds = 0.35f;

        [SerializeField] private Button continueButton;
        [SerializeField] private GameObject winnerLeft, winnerRight;
        [SerializeField] private TMP_Text nameLeft, scoreLeft, scoreRight;
        private bool _isNavigating;
        private CanvasGroup _winnerGroup;

        private void Awake()
        {
            Screen.orientation = ScreenOrientation.LandscapeLeft; // idempotent: GameManager flipped it under the splash
            continueButton.onClick.AddListener(OnContinue);
            // Continue stays dead until the reveal and its guard finish: the result must register
            // before it can be skipped (the scene keeps interactable 1; only Awake turns it off).
            continueButton.interactable = false;
            var storage = ServiceLocator.Instance.GetService<IStorageData>();
            var winner = storage.LoadDataGlobal(GlobalData.PvPWinner);
            storage.SaveDataGlobal(GlobalData.PvPWinner, string.Empty);
            var leftWins = winner != "2";
            winnerLeft.SetActive(leftWins);
            winnerRight.SetActive(!leftWins);
            _winnerGroup = ArmWinnerGroup(leftWins ? winnerLeft : winnerRight);
            ApplyScore(scoreLeft, storage, GlobalData.PvPScoreLeft);
            ApplyScore(scoreRight, storage, GlobalData.PvPScoreRight);
            var session = ServiceLocator.Instance.GetService<IPlayerSessionService>().GetPlayerSessionData();
            if (!string.IsNullOrWhiteSpace(session?.playerName)) nameLeft.text = session.playerName;
        }

        /// <summary>
        /// Adds a runtime CanvasGroup to the active winner block (glow, crown, badge and the loser
        /// veil) and starts it transparent. The loser block is never touched, so its own controls
        /// stay as authored.
        /// </summary>
        private static CanvasGroup ArmWinnerGroup(GameObject winner)
        {
            if (winner == null) return null;
            var group = winner.GetComponent<CanvasGroup>();
            if (group == null) group = winner.AddComponent<CanvasGroup>();
            group.alpha = 0f;
            return group;
        }

        private void Start()
        {
            // The screen loads behind the opaque splash started by GameManager: lift it now that
            // Awake has already written the winner and scores, so the result is never hidden, then
            // fade the winner in and arm Continue.
            RevealAsync().Forget();
        }

        /// <summary>
        /// Splash out -> winner fade -> guard -> Continue armed. Every beat is timed with UniTask
        /// delays on unscaled time, never with the tween completion: a killed or failed tween, a
        /// missing transition service or a thrown HideSplashScreen can never deadlock Continue.
        /// Leaving the scene cancels the waits through the destroy token.
        /// </summary>
        private async UniTaskVoid RevealAsync()
        {
            var token = this.GetCancellationTokenOnDestroy();
            try
            {
                try
                {
                    var transition = ServiceLocator.Instance.GetService<ITransitionService>();
                    if (transition != null) await transition.HideSplashScreen();
                }
                catch (Exception exception)
                {
                    // A failing transition must not swallow the result: warn and keep revealing.
                    Debug.LogWarning($"[PvPResultScreen] HideSplashScreen failed: {exception}", this);
                }

                if (_winnerGroup != null)
                {
                    _winnerGroup.DOFade(1f, WinnerRevealSeconds).SetUpdate(true).SetTarget(_winnerGroup);
                }
                await UniTask.Delay(TimeSpan.FromSeconds(WinnerRevealSeconds), DelayType.UnscaledDeltaTime,
                    cancellationToken: token);
                if (_winnerGroup != null)
                {
                    DOTween.Kill(_winnerGroup);
                    _winnerGroup.alpha = 1f;
                }

                await UniTask.Delay(TimeSpan.FromSeconds(ContinueGuardSeconds), DelayType.UnscaledDeltaTime,
                    cancellationToken: token);
                if (continueButton != null) continueButton.interactable = true;
            }
            catch (OperationCanceledException)
            {
                // The screen is being unloaded: nothing left to arm.
            }
            catch (Exception exception)
            {
                // Last-resort fallback: whatever broke, Continue must still open.
                Debug.LogWarning($"[PvPResultScreen] reveal failed, arming Continue anyway: {exception}", this);
                if (continueButton != null) continueButton.interactable = true;
            }
        }

        private static void ApplyScore(TMP_Text label, IStorageData storage, GlobalData key)
        {
            var raw = storage.LoadDataGlobal(key);
            storage.SaveDataGlobal(key, string.Empty);
            if (int.TryParse(raw, out var value)) label.text = value.ToString();
        }

        private void OnContinue()
        {
            if (_isNavigating) return;
            if (continueButton != null && !continueButton.interactable) return;
            _isNavigating = true;
            Screen.orientation = ScreenOrientation.Portrait;
            ServiceLocator.Instance.GetService<ITransitionService>()
                .ShowSplashScreen(() => SceneManager.LoadScene("BallPass"));
        }
    }
}
