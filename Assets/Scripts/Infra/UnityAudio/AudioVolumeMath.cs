using UnityEngine;

namespace Infra.UnityAudio
{
    /// <summary>
    /// Pure audio-mix math shared by the runtime applier and the session migration.
    /// No MonoBehaviour/Engine state, so it is safe to call from edit-time tooling too.
    /// </summary>
    public static class AudioVolumeMath
    {
        /// <summary>Bottoms out the current mixer parameter; -80 dB is Unity's practical silence.</summary>
        public const float SilenceDb = -80f;

        /// <summary>Current audio-settings marker. Anything below this is a legacy/absent record.</summary>
        public const int CurrentSettingsVersion = 1;

        /// <summary>
        /// Maps a linear slider value (0..1) to decibels. 1 -> 0 dB, 0.5 -> -6, 0.05 -> -26, 0 -> -80.
        /// </summary>
        public static float ToDb(float volume)
        {
            if (volume <= 0.0001f) return SilenceDb;
            return Mathf.Clamp(20f * Mathf.Log10(volume), SilenceDb, 0f);
        }

        /// <summary>
        /// Normalizes a session record against the audio-settings marker (design D2).
        /// A record with version &gt;= 1 keeps an explicit 0: silence is a choice (R-MIX-5).
        /// A legacy record (version &lt; 1) with a missing volume (deserialized as ~0) is normalized to 1
        /// so an old session does not start muted (R-MIX-4). A legacy record with a real volume is kept.
        /// <c>migrated</c> tells the caller to write the marker back.
        /// </summary>
        public static (float volume, bool isMute, bool migrated) Migrate(int version, float volume, bool isMute)
        {
            if (version >= CurrentSettingsVersion) return (volume, isMute, false);
            if (volume <= 0.01f) return (1f, false, true);
            return (volume, isMute, true);
        }
    }
}
