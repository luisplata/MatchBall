using System;
using System.Threading;
using Cysharp.Threading.Tasks;
using UnityEngine;

namespace Infra.UnityAudio
{
    /// <summary>
    /// Debounced writer for the audio settings (design D2). It only ever touches
    /// <c>volume</c>, <c>isMute</c> and <c>audioSettingsVersion</c> through
    /// <see cref="IStorageData.SaveData"/>, which is purely local persistence (offline).
    /// It never uses a second store and never calls <see cref="IStorageData.UpdatePlayerData"/>,
    /// whose persistence loop is dead (see PlayerSession.cs). The in-memory
    /// <see cref="PlayerSessionDataCustom"/> is updated immediately, so the live value never regresses.
    /// </summary>
    public sealed class AudioVolumeStore
    {
        private const string VolumeKey = "volume";
        private const string MuteKey = "isMute";
        public const string VersionKey = "audioSettingsVersion";

        private const int DebounceMilliseconds = 500;

        private readonly IStorageData _storage;
        private readonly IPlayerSessionService _session;
        private CancellationTokenSource _debounce;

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
        /// and when the app is paused. Local and idempotent: there is no network to fail.
        /// </summary>
        public void Flush()
        {
            _debounce?.Cancel();
            PersistAsync().Forget();
        }

        private void Stage()
        {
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
            var player = _session.GetPlayerSessionData();
            if (player == null) return;

            // The marker is written on every save: a stored volume now means "chosen", not "absent".
            player.audioSettingsVersion = AudioVolumeMath.CurrentSettingsVersion;

            // SaveData merges only volume, mute and marker into the stored session JSON (it ignores the
            // key and keeps any stored identity/progress), so one call is enough (design D2: one flush per save).
            await _storage.SaveData(VersionKey, (long)AudioVolumeMath.CurrentSettingsVersion);
        }
    }
}
