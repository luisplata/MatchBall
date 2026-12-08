using System;
using System.Threading;
using Cysharp.Threading.Tasks;
using UnityEngine;

namespace Infra.UnityAudio
{
    /// <summary>
    /// Debounced writer for the three audio keys in the existing session store (design D2).
    /// It only ever writes <c>volume</c>, <c>isMute</c> and <c>audioSettingsVersion</c> through
    /// <see cref="IStorageData.SaveData"/>, the single live path to Cloud Save. It never uses
    /// <c>PlayerPrefs</c> and never calls <see cref="IStorageData.UpdatePlayerData"/>, whose
    /// persistence loop is dead (see PlayerSession.cs).
    /// The in-memory <see cref="PlayerSessionDataCustom"/> is updated immediately so a save failure
    /// cannot roll the live value back.
    /// </summary>
    public sealed class AudioVolumeStore
    {
        public const string VolumeKey = "volume";
        public const string MuteKey = "isMute";
        public const string VersionKey = "audioSettingsVersion";

        private const int DebounceMilliseconds = 500;

        private readonly IStorageData _storage;
        private readonly IPlayerSessionService _session;
        private CancellationTokenSource _debounce;
        private bool _dirty;

        public AudioVolumeStore(IStorageData storage, IPlayerSessionService session)
        {
            _storage = storage ?? throw new ArgumentNullException(nameof(storage));
            _session = session ?? throw new ArgumentNullException(nameof(session));
        }

        /// <summary>Stages a new slider value; persistence is debounced.</summary>
        public void SetVolume(float volume)
        {
            var player = _session.GetPlayerSessionData();
            if (player != null) player.volume = Mathf.Clamp01(volume);
            Stage();
        }

        /// <summary>Stages a new mute flag; persistence is debounced.</summary>
        public void SetMute(bool isMute)
        {
            var player = _session.GetPlayerSessionData();
            if (player != null) player.isMute = isMute;
            Stage();
        }

        /// <summary>
        /// Writes the staged values now, without debounce. Called when the configuration panel closes
        /// and when the app is paused. A failed write stays dirty and is retried on the next call.
        /// </summary>
        public void Flush()
        {
            _debounce?.Cancel();
            if (!_dirty) return;
            PersistAsync().Forget();
        }

        private void Stage()
        {
            _dirty = true;
            _debounce?.Cancel();
            _debounce?.Dispose();
            _debounce = new CancellationTokenSource();
            DebouncedPersist(_debounce.Token).Forget();
        }

        private async UniTaskVoid DebouncedPersist(CancellationToken token)
        {
            var canceled = await UniTask.Delay(DebounceMilliseconds, cancellationToken: token)
                .SuppressCancellationThrow();
            if (canceled) return;
            await PersistAsync();
        }

        private async UniTask PersistAsync()
        {
            if (!_dirty) return;
            var player = _session.GetPlayerSessionData();
            if (player == null) return;

            // The marker is written on every successful save: a stored volume now means "chosen".
            player.audioSettingsVersion = AudioVolumeMath.CurrentSettingsVersion;

            try
            {
                await _storage.SaveData(VolumeKey, (double)player.volume);
                await _storage.SaveData(MuteKey, player.isMute);
                await _storage.SaveData(VersionKey, (long)AudioVolumeMath.CurrentSettingsVersion);
                _dirty = false;
            }
            catch (Exception exception)
            {
                _dirty = true;
                Debug.LogWarning($"[AudioVolumeStore] Could not persist audio settings, will retry: {exception.Message}");
            }
        }
    }
}
