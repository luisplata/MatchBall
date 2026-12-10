using UnityEngine;

namespace Infra.UnityAudio
{
    /// <summary>
    /// Installs the scene-music router and the UI tap hook once per play session, on a persistent host
    /// of their own. Keeping it out of the <c>Music</c> prefab means:
    /// <list type="bullet">
    /// <item>no scene or prefab YAML is touched, so the existing prefab instances stay byte-identical;</item>
    /// <item>a scene played directly in the editor (BallPass, Lobby, Matching…) still gets its music
    /// and its button taps, not only the routes that start from Login;</item>
    /// <item>the two systems never depend on the Music prefab shipping in every scene.</item>
    /// </list>
    /// <see cref="RuntimeInitializeLoadType.AfterSceneLoad"/> makes the first scene's Awake/OnEnable
    /// already done, so <c>MusicController</c> is registered when the router applies the initial track.
    /// </summary>
    internal static class AudioSceneBootstrap
    {
        [RuntimeInitializeOnLoadMethod(RuntimeInitializeLoadType.AfterSceneLoad)]
        private static void Install()
        {
            // Idempotent: a live instance means a previous install already owns both behaviours.
            if (MusicSceneRouter.Instance != null) return;

            var host = new GameObject("[AudioSceneRouter]");
            Object.DontDestroyOnLoad(host);

            host.AddComponent<MusicSceneRouter>();
            host.AddComponent<UiSfxAutoHook>();
            host.AddComponent<Presentation.Game.GameAudioFeedbackComposer>();
        }
    }
}
