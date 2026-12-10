using Infra.UnityAudio;
using UnityEngine;
using UnityEngine.SceneManagement;

namespace Presentation.Game
{
    /// <summary>
    /// Attaches the game-state audio views (<see cref="BalanceRiskAudioView"/> and
    /// <see cref="DeadlineAudioView"/>) to every board root of the <c>Game</c> scene, once per scene
    /// load, on the same GameObject that already carries the matching shake view and the deadline
    /// controller.
    /// </summary>
    /// <remarks>
    /// This is scene composition in code on purpose. Game.unity is a large hand-tuned scene and a
    /// save from the editor re-serialises every object, burying the two added components under
    /// hundreds of lines of unrelated churn. The views need no serialized reference either: they
    /// resolve their board from their own root, so the scene stays untouched. Installed on the
    /// persistent audio host by <see cref="AudioSceneBootstrap"/>, so playing <c>Game</c> directly in
    /// the editor is covered too. Idempotent: a view already present is left alone.
    /// </remarks>
    [DisallowMultipleComponent]
    public sealed class GameAudioFeedbackComposer : MonoBehaviour
    {
        private const string GameSceneName = "Game";

        private void Awake()
        {
            SceneManager.sceneLoaded += HandleSceneLoaded;

            // The bootstrap runs after the first scene is loaded, so its sceneLoaded already fired.
            Compose(SceneManager.GetActiveScene());
        }

        private void OnDestroy()
        {
            SceneManager.sceneLoaded -= HandleSceneLoaded;
        }

        private void HandleSceneLoaded(Scene scene, LoadSceneMode mode) => Compose(scene);

        private static void Compose(Scene scene)
        {
            if (scene.name != GameSceneName) return;

            // Once per scene load, never per frame.
            var boards = Object.FindObjectsByType<BalanceDangerShakeView>(FindObjectsSortMode.None);
            foreach (var board in boards)
            {
                var host = board.gameObject;
                if (host.GetComponent<BalanceRiskAudioView>() == null) host.AddComponent<BalanceRiskAudioView>();
                if (host.GetComponent<DeadlineAudioView>() == null) host.AddComponent<DeadlineAudioView>();
            }
        }
    }
}
