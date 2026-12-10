using Bootstrap;

namespace Infra.UnityAudio
{
    /// <summary>
    /// One-line SFX entry point for call sites that already own an event (a claim, a purchase, a
    /// level-up). It centralises the design D9 degradation: a scene with no persistent Music prefab
    /// has no controller, and the call is silently dropped instead of throwing from the locator.
    /// </summary>
    /// <remarks>
    /// This is deliberately not a service: it holds no state and must never be registered, because
    /// <see cref="MusicController"/> is the single registered <see cref="IMusicController"/>.
    /// </remarks>
    public static class SfxPlayer
    {
        public static void Play(string sfxId)
        {
            if (string.IsNullOrEmpty(sfxId)) return;

            if (ServiceLocator.Instance.TryGetService<IMusicController>(out var music) && music != null)
                music.PlaySfx(sfxId);
        }
    }
}
