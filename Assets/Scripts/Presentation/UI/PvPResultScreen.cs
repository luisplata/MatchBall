using TMPro;
using UnityEngine;
using UnityEngine.SceneManagement;
using UnityEngine.UI;

namespace Presentation.UI
{
    /// <summary>
    /// Horizontal local-PvP result screen. Marks the winner (glow, crown and the loser veil) and
    /// returns to the track on Continue without crediting coins or XP.
    /// </summary>
    public class PvPResultScreen : MonoBehaviour
    {
        [SerializeField] private Button continueButton;
        [SerializeField] private GameObject winnerLeft, winnerRight;
        [SerializeField] private TMP_Text nameLeft, scoreLeft, scoreRight;
        private bool _isNavigating;

        private void Awake()
        {
            Screen.orientation = ScreenOrientation.LandscapeLeft; // idempotent: GameManager flipped it under the splash
            continueButton.onClick.AddListener(OnContinue);
            var storage = ServiceLocator.Instance.GetService<IStorageData>();
            var winner = storage.LoadDataGlobal(GlobalData.PvPWinner);
            storage.SaveDataGlobal(GlobalData.PvPWinner, string.Empty);
            var leftWins = winner != "2";
            winnerLeft.SetActive(leftWins);
            winnerRight.SetActive(!leftWins);
            ApplyScore(scoreLeft, storage, GlobalData.PvPScoreLeft);
            ApplyScore(scoreRight, storage, GlobalData.PvPScoreRight);
            var session = ServiceLocator.Instance.GetService<IPlayerSessionService>().GetPlayerSessionData();
            if (!string.IsNullOrWhiteSpace(session?.playerName)) nameLeft.text = session.playerName;
        }

        private void Start()
        {
            // The screen loads behind the opaque splash started by GameManager: lift it now that
            // Awake has already written the winner and scores, so the result is never hidden.
            ServiceLocator.Instance.GetService<ITransitionService>().HideSplashScreen();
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
            _isNavigating = true;
            Screen.orientation = ScreenOrientation.Portrait;
            ServiceLocator.Instance.GetService<ITransitionService>()
                .ShowSplashScreen(() => SceneManager.LoadScene("BallPass"));
        }
    }
}
