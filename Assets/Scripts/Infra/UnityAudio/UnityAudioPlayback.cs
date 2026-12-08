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
        [SerializeField] private AudioSource musicSource;
        [SerializeField] private AudioSource sfxSource;
        [SerializeField] private AudioClip[] musicClips;
        [SerializeField] private AudioClip[] sfxClips;

        public AudioSource MusicSource => musicSource;
        public AudioSource SfxSource => sfxSource;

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
            // S1b decides looping from AudioCatalog; the legacy behaviour for now is music loops.
            musicSource.loop = true;
            musicSource.Play();
        }

        public void PlaySfx(string sfxId)
        {
            var clip = Resolve(sfxId);
            if (clip == null) return;
            sfxSource.PlayOneShot(clip);
        }

        public void StopMusic()
        {
            musicSource.Stop();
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
