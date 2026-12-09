using Bootstrap;
using UnityEngine;
using UnityEngine.Audio;
using UnityEngine.SceneManagement;

namespace Infra.UnityAudio
{
    /// <summary>
    /// Single authority for the mixer volume (design D1/D2). Lives on the persistent <c>Music</c>
    /// object so it survives scene changes. Unity does not serialize a mixer value across play
    /// sessions, so this re-applies the session value on every signal that can reset it.
    /// It also owns the legacy-settings migration, gated on the session being loaded, so a
    /// pre-login default (volume 0, no playerId) is never normalized over a real record; that
    /// default instead plays at full volume locally, without persisting.
    /// </summary>
    [DisallowMultipleComponent]
    public sealed class AudioSettingsApplier : MonoBehaviour
    {
        [SerializeField] private AudioMixer mixer;
        [SerializeField] private string masterParameter = "MasterVolume";

        public static AudioSettingsApplier Instance { get; private set; }

        public float CurrentVolume { get; private set; } = 1f;
        public bool CurrentMute { get; private set; }

        private void Awake()
        {
            if (Instance != null && Instance != this) return;
            Instance = this;

            AudioSettings.OnAudioConfigurationChanged += HandleAudioConfigurationChanged;
            SceneManager.sceneLoaded += HandleSceneLoaded;
            Refresh();
        }

        private void OnDestroy()
        {
            AudioSettings.OnAudioConfigurationChanged -= HandleAudioConfigurationChanged;
            SceneManager.sceneLoaded -= HandleSceneLoaded;
            if (Instance == this) Instance = null;
        }

        private void OnApplicationPause(bool paused)
        {
            if (paused)
            {
                if (ServiceLocator.Instance.TryGetService<AudioVolumeStore>(out var store)) store.Flush();
            }
            else
            {
                Refresh();
            }
        }

        private void OnApplicationFocus(bool focused)
        {
            if (focused) Refresh();
        }

        private void HandleAudioConfigurationChanged(bool deviceChanged) => Refresh();

        private void HandleSceneLoaded(Scene scene, LoadSceneMode mode) => Refresh();

        /// <summary>Applies a value coming from the configuration panel immediately (same frame).</summary>
        public void Apply(float volume, bool isMute)
        {
            CurrentVolume = Mathf.Clamp01(volume);
            CurrentMute = isMute;
            ApplyToMixer();
        }

        private void Refresh()
        {
            if (!ServiceLocator.Instance.TryGetService<IPlayerSessionService>(out var sessions)) return;
            var player = sessions.GetPlayerSessionData();
            if (player == null) return;

            var isLoaded = !string.IsNullOrEmpty(player.playerId);

            if (!isLoaded)
            {
                // No login: the record is a local default, not a user choice. A silent record without the
                // settings marker is simply uninitialized, so play at full volume locally. Deliberately not
                // persisted and no marker written: saving here would turn a default into a "chosen" value,
                // and a later real session could inherit silence (R-MIX-5: absence is not a chosen zero).
                if (player.audioSettingsVersion < AudioVolumeMath.CurrentSettingsVersion && player.volume <= 0.01f)
                {
                    Apply(1f, false);
                    return;
                }
            }
            else
            {
                var originalVolume = player.volume;
                var migration = AudioVolumeMath.Migrate(player.audioSettingsVersion, player.volume, player.isMute);
                if (migration.migrated)
                {
                    player.volume = migration.volume;
                    player.isMute = migration.isMute;
                    player.audioSettingsVersion = AudioVolumeMath.CurrentSettingsVersion;

                    if (!Mathf.Approximately(originalVolume, migration.volume))
                        Debug.Log($"[AudioSettingsApplier] Legacy audio record normalized to volume={migration.volume:0.##}, mute={migration.isMute}; marked version {AudioVolumeMath.CurrentSettingsVersion}.");

                    if (ServiceLocator.Instance.TryGetService<AudioVolumeStore>(out var store))
                    {
                        store.SetVolume(migration.volume);
                        store.SetMute(migration.isMute);
                        store.Flush();
                    }
                }
            }

            Apply(player.volume, player.isMute);
        }

        private void ApplyToMixer()
        {
            if (mixer == null) return;

            // Mute goes through the same parameter so a single authority covers music and SFX.
            var db = CurrentMute ? AudioVolumeMath.SilenceDb : AudioVolumeMath.ToDb(CurrentVolume);
            mixer.SetFloat(masterParameter, db);
        }
    }
}
