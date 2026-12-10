using UnityEngine;

namespace Infra.UnityAudio
{
    /// <summary>
    /// Runtime-only stamp added by <see cref="UiSfxAutoHook"/> to every button it wired.
    /// It is never serialized into an asset, so it disappears with the scene, and it is the only
    /// thing that lets the hook answer "did I already add a listener here?".
    /// </summary>
    [DisallowMultipleComponent]
    public sealed class UiTapSfxMarker : MonoBehaviour
    {
    }
}
