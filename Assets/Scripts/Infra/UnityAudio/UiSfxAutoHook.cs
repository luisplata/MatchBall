using UnityEngine;
using UnityEngine.SceneManagement;
using UnityEngine.UI;

namespace Infra.UnityAudio
{
    /// <summary>
    /// Makes every interactive button in a shipped scene audible without hand-wiring one component per
    /// button. On <see cref="SceneManager.sceneLoaded"/> it walks the scene once, and for each
    /// <see cref="Button"/> that has no click sound yet it adds one listener that fires
    /// <c>sfx_ui_tap</c> through <see cref="SfxPlayer"/>.
    /// </summary>
    /// <remarks>
    /// The rules that keep it safe:
    /// <list type="bullet">
    /// <item>
    /// <b>Dedupe is mandatory.</b> A button whose own GameObject already carries any
    /// <see cref="SfxController"/>, or whose ancestors/descendants carry a click/down controller, is
    /// left alone. Pointer clicks bubble up the hierarchy, so checking only the button itself would
    /// double the sound on the scroll-view buttons that already sit under a <c>sfx_ui_tap</c> handler.
    /// </item>
    /// <item>
    /// <b>Idempotent.</b> <see cref="UiTapSfxMarker"/> records that a button was hooked, so a second
    /// pass (scene re-entered additively, hook re-enabled) can never add a duplicate listener.
    /// </item>
    /// <item>
    /// <b>Disabled controls stay silent.</b> <see cref="Button.onClick"/> does not fire while the
    /// button is inactive or not interactable; the listener re-checks both anyway, so a programmatic
    /// invoke cannot sound on a disabled control.
    /// </item>
    /// <item>
    /// <b>No MusicController, no exception (design D9).</b> <see cref="SfxPlayer"/> degrades to silence.
    /// </item>
    /// </list>
    /// Listeners are added in runtime code on purpose: the scenes stay untouched, and the 35 buttons
    /// that already own a controller keep their authored sound.
    /// </remarks>
    [DisallowMultipleComponent]
    public sealed class UiSfxAutoHook : MonoBehaviour
    {
        [Tooltip("Catalog id played on a hooked button. Defaults to sfx_ui_tap.")]
        [SerializeField] private string tapSfxId = AudioCatalog.SfxUiTap;

        public static UiSfxAutoHook Instance { get; private set; }

        private void Awake()
        {
            if (Instance != null && Instance != this)
            {
                Destroy(this);
                return;
            }

            Instance = this;
            SceneManager.sceneLoaded += HandleSceneLoaded;

            // The bootstrap runs after the first scene is loaded, so its sceneLoaded already fired.
            HookScene(SceneManager.GetActiveScene());
        }

        private void OnDestroy()
        {
            SceneManager.sceneLoaded -= HandleSceneLoaded;
            if (Instance == this) Instance = null;
        }

        private void HandleSceneLoaded(Scene scene, LoadSceneMode mode) => HookScene(scene);

        private void HookScene(Scene scene)
        {
            // Dev harnesses and the effect-pack demos are not in the build (buildIndex -1): they are
            // debug surfaces and stay exactly as authored, silent included.
            if (scene.buildIndex < 0) return;

            // Once per scene load, never per frame.
            var buttons = FindObjectsByType<Button>(FindObjectsInactive.Include, FindObjectsSortMode.None);

            var hooked = 0;
            foreach (var button in buttons)
            {
                if (TryHook(button)) hooked++;
            }

            if (hooked > 0)
            {
                Debug.Log($"[UiSfxAutoHook] '{scene.name}': wiring '{tapSfxId}' on {hooked} button(s) with no click sound.");
            }
        }

        private bool TryHook(Button button)
        {
            if (button == null || button.onClick == null) return false;

            var go = button.gameObject;

            // Already hooked by us (idempotence) or already audible by authored design (dedupe).
            if (go.GetComponent<UiTapSfxMarker>() != null) return false;
            if (HasClickSoundAlready(go)) return false;

            go.AddComponent<UiTapSfxMarker>();
            button.onClick.AddListener(() => PlayTap(button));
            return true;
        }

        /// <summary>
        /// True when a pointer click on this button is already covered by an authored
        /// <see cref="SfxController"/>: on the button itself, on an ancestor (the click bubbles up to
        /// it) or on a descendant (which may be the object that receives the raycast).
        /// </summary>
        private static bool HasClickSoundAlready(GameObject go)
        {
            if (go.GetComponent<SfxController>() != null) return true;

            for (var parent = go.transform.parent; parent != null; parent = parent.parent)
            {
                if (parent.GetComponent<SfxController>() != null) return true;
            }

            // Hover controllers are not click sounds; only the two click variants count here.
            return go.GetComponentsInChildren<SfxControllerClick>(true).Length > 0
                   || go.GetComponentsInChildren<SfxControllerClickDown>(true).Length > 0;
        }

        private void PlayTap(Button button)
        {
            // onClick already gates on this; the re-check keeps a manual Invoke of the event silent.
            if (button == null || !button.isActiveAndEnabled || !button.IsInteractable()) return;

            SfxPlayer.Play(tapSfxId);
        }
    }
}
