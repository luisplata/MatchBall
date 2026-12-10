using System.Collections.Generic;
using UnityEngine;

namespace Infra.UnityAudio
{
    /// <summary>
    /// Concrete playback adapter for the persistent <c>Music</c> object (design D3/D4).
    /// Two <see cref="AudioSource"/>s keep music and one-shots independent: <c>StopMusic</c> and a
    /// track change only touch the music source, so a round-win effect already in flight finishes.
    /// </summary>
    /// <remarks>
    /// DEBT (design D4): this is intentionally a concrete adapter with no <c>IAudioPort</c>.
    /// Do NOT also register it as <c>IMusicController</c>. <see cref="MusicController"/> is the single
    /// registered facade; <c>ServiceLocator.RegisterService</c> asserts on duplicates, and the
    /// duplicate guard would then destroy the object, leaving the game silent with no exception.
    /// </remarks>
    [DisallowMultipleComponent]
    public sealed class UnityAudioPlayback : MonoBehaviour
    {
        private const float DefaultCooldown = 0.04f;
        private const float BounceCooldown = 0.03f;
        private const float CriticalCooldown = 0.9f;
        private const float DeadlineCooldown = 0.25f;

        [SerializeField] private AudioSource musicSource;
        [SerializeField] private AudioSource sfxSource;
        [SerializeField] private AudioClip[] musicClips;
        [SerializeField] private AudioClip[] sfxClips;

        /// <summary>Per-ID gate so three simultaneous balls do not stack into clipping (D3).</summary>
        private readonly Dictionary<string, float> nextPlayAt = new Dictionary<string, float>();

        public AudioSource MusicSource => musicSource;
        public AudioSource SfxSource => sfxSource;

        /// <summary>
        /// Name of the clip currently assigned to the music source, or <c>null</c> when it is empty.
        /// Read by <see cref="MusicSceneRouter"/> to classify the track through
        /// <see cref="AudioCatalog.IsLooping"/> instead of comparing strings by hand.
        /// </summary>
        public string CurrentMusicId => musicSource != null && musicSource.clip != null ? musicSource.clip.name : null;

        /// <summary>
        /// True while the music source is actually advancing. A finished or stopped clip reports false,
        /// which is what lets the router tell "a stinger is still sounding" from "the slot is free".
        /// </summary>
        public bool IsMusicPlaying => musicSource != null && musicSource.isPlaying;

        private void Awake()
        {
            EnsureSources();
        }

        /// <summary>
        /// S1a fallback: guarantees two sources exist even when the prefab has not been wired yet.
        /// S1b assigns the mixer groups and clips in the prefab; this stays as a safety net.
        /// </summary>
        public void EnsureSources()
        {
            if (musicSource == null)
            {
                musicSource = gameObject.AddComponent<AudioSource>();
                musicSource.playOnAwake = false;
                musicSource.loop = true;
            }

            if (sfxSource == null || sfxSource == musicSource)
            {
                sfxSource = gameObject.AddComponent<AudioSource>();
                sfxSource.playOnAwake = false;
            }
        }

        public void PlayMusic(string musicId)
        {
            var clip = Resolve(musicId);
            if (clip == null) return;
            if (musicSource.clip == clip && musicSource.isPlaying) return;

            musicSource.Stop();
            musicSource.clip = clip;
            // Catalog IDs decide looping (design §Catálogo). Legacy names are not in the catalog
            // and keep their historical loop so the menu does not fall silent during S1b.
            musicSource.loop = !AudioCatalog.IsKnown(musicId) || AudioCatalog.IsLooping(musicId);
            musicSource.Play();
        }

        public void PlaySfx(string sfxId)
        {
            if (string.IsNullOrEmpty(sfxId)) return;

            // Catalog IDs may fan out to variants; legacy names resolve one-to-one until the swap.
            var variants = AudioCatalog.VariantsOf(sfxId);
            var clipName = variants.Count > 0 ? variants[Random.Range(0, variants.Count)] : sfxId;
            var clip = Resolve(clipName);
            if (clip == null) return;
            if (!ConsumeCooldown(sfxId)) return;

            sfxSource.PlayOneShot(clip);
        }

        public void StopMusic()
        {
            musicSource.Stop();
        }

        /// <summary>
        /// True once per window. The gate is consumed only when a clip actually plays, so a burst
        /// of simultaneous calls collapses into one sound instead of clipping the bus.
        /// </summary>
        private bool ConsumeCooldown(string id)
        {
            var now = Time.unscaledTime;
            if (nextPlayAt.TryGetValue(id, out var next) && now < next) return false;

            nextPlayAt[id] = now + CooldownFor(id);
            return true;
        }

        private static float CooldownFor(string id)
        {
            switch (id)
            {
                case AudioCatalog.SfxBallBounce: return BounceCooldown;
                case AudioCatalog.SfxBalanceCritical: return CriticalCooldown;
                case AudioCatalog.SfxDeadlineTick: return DeadlineCooldown;
                default: return DefaultCooldown;
            }
        }

        /// <summary>Resolves by clip name (the current contract). Missing clips warn, never throw.</summary>
        private AudioClip Resolve(string id)
        {
            if (string.IsNullOrEmpty(id)) return null;

            if (musicClips != null)
            {
                foreach (var clip in musicClips)
                    if (clip != null && clip.name == id) return clip;
            }

            if (sfxClips != null)
            {
                foreach (var clip in sfxClips)
                    if (clip != null && clip.name == id) return clip;
            }

            Debug.LogWarning($"[UnityAudioPlayback] Audio clip '{id}' is not assigned in Music.prefab; playback skipped.");
            return null;
        }
    }
}
