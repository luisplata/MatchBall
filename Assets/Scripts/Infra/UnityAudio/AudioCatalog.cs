using System;
using System.Collections.Generic;

namespace Infra.UnityAudio
{
    /// <summary>
    /// Single source of truth for the audio catalog (design §Catálogo, contract of G2).
    /// 32 IDs: 6 music + 26 SFX, which map to 6 + 28 files because
    /// <see cref="SfxBallBounce"/> ships three variants (<c>_01.._03</c>).
    /// The asset name IS the API: no prefixes, no spaces, lowercase, and the only allowed
    /// suffix is <c>_01.._03</c> on the bounce group.
    /// </summary>
    /// <remarks>
    /// Runtime and editor both read this class; the build validator never duplicates the list.
    /// </remarks>
    public static class AudioCatalog
    {
        // ---------------------------------------------------------------- Música (6 IDs)
        public const string MusicMenu = "music_menu";
        public const string MusicGame = "music_game";
        public const string MusicPass = "music_pass";
        public const string MusicMatching = "music_matching";
        public const string MusicWin = "music_win";
        public const string MusicLose = "music_lose";

        // ------------------------------------------------------------------- SFX (26 IDs)
        public const string SfxBallDrop = "sfx_ball_drop";
        public const string SfxBallBounce = "sfx_ball_bounce";
        public const string SfxBalanceTilt = "sfx_balance_tilt";
        public const string SfxBalanceCritical = "sfx_balance_critical";
        public const string SfxRoundWin = "sfx_round_win";
        public const string SfxRoundLose = "sfx_round_lose";
        public const string SfxUiTap = "sfx_ui_tap";
        public const string SfxUiBack = "sfx_ui_back";
        public const string SfxUiError = "sfx_ui_error";
        public const string SfxPanelOpen = "sfx_panel_open";
        public const string SfxPanelClose = "sfx_panel_close";
        public const string SfxTabSwitch = "sfx_tab_switch";
        public const string SfxCoinGain = "sfx_coin_gain";
        public const string SfxRewardClaim = "sfx_reward_claim";
        public const string SfxPassLevelUp = "sfx_pass_levelup";
        public const string SfxStoreBuy = "sfx_store_buy";
        public const string SfxPowerUpSelect = "sfx_powerup_select";
        public const string SfxPowerUpUse = "sfx_powerup_use";
        public const string SfxPowerUpSpawn = "sfx_powerup_spawn";
        public const string SfxMatchStart = "sfx_match_start";
        public const string SfxMatchEnd = "sfx_match_end";
        public const string SfxBallFreeze = "sfx_ball_freeze";
        public const string SfxBallJoker = "sfx_ball_joker";
        public const string SfxTutorialStep = "sfx_tutorial_step";
        public const string SfxMatchPop = "sfx_match_pop";
        public const string SfxDeadlineTick = "sfx_deadline_tick";

        /// <summary>The six music IDs, in design-table order.</summary>
        public static readonly string[] MusicIds =
        {
            MusicMenu, MusicGame, MusicPass, MusicMatching, MusicWin, MusicLose
        };

        /// <summary>The twenty-six SFX IDs, in design-table order. The bounce counts once.</summary>
        public static readonly string[] SfxIds =
        {
            SfxBallDrop, SfxBallBounce, SfxBalanceTilt, SfxBalanceCritical, SfxRoundWin, SfxRoundLose,
            SfxUiTap, SfxUiBack, SfxUiError, SfxPanelOpen, SfxPanelClose, SfxTabSwitch,
            SfxCoinGain, SfxRewardClaim, SfxPassLevelUp, SfxStoreBuy, SfxPowerUpSelect, SfxPowerUpUse,
            SfxPowerUpSpawn, SfxMatchStart, SfxMatchEnd, SfxBallFreeze, SfxBallJoker, SfxTutorialStep,
            SfxMatchPop, SfxDeadlineTick
        };

        /// <summary>All 32 IDs: 6 music followed by 26 SFX.</summary>
        public static readonly string[] AllIds = Combine(MusicIds, SfxIds);

        private static readonly Dictionary<string, string[]> VariantGroups = BuildVariantGroups();

        /// <summary>
        /// Warn-mode gate for G2 until the assets exist (S1b). Every assertion in
        /// <c>Tools/Audio/Validate Catalog</c> is reported as a warning and the build is not
        /// blocked while this is <c>true</c>. S2b flips it to <c>false</c> (task 6.1) after the
        /// rename swap; nothing else needs to change to turn G2 into a hard gate.
        /// </summary>
        /// <remarks>
        /// Deliberately a <c>static readonly</c> field, not a <c>const</c>: a compile-time
        /// <c>true</c> makes the validator's failure branches unreachable and Unity reports
        /// CS0162. Flipping this one line is still the whole change S2b needs.
        /// </remarks>
        public static readonly bool CatalogPending = false;

        /// <summary>True when a track loops seamlessly (design §Catálogo: 4 of 6 music IDs).</summary>
        public static bool IsLooping(string id)
        {
            switch (id)
            {
                case MusicMenu:
                case MusicGame:
                case MusicPass:
                case MusicMatching:
                    return true;
                default:
                    return false;
            }
        }

        /// <summary>
        /// The file names that back an ID. Most IDs resolve to themselves; the bounce resolves to
        /// its three variants. Unknown IDs return an empty list (callers warn, never throw).
        /// </summary>
        public static IReadOnlyList<string> VariantsOf(string id)
        {
            if (id != null && VariantGroups.TryGetValue(id, out var variants)) return variants;
            return Array.Empty<string>();
        }

        /// <summary>True for the 32 catalog IDs; legacy names return false.</summary>
        public static bool IsKnown(string id)
        {
            return id != null && VariantGroups.ContainsKey(id);
        }

        private static string[] Combine(string[] first, string[] second)
        {
            var all = new string[first.Length + second.Length];
            Array.Copy(first, 0, all, 0, first.Length);
            Array.Copy(second, 0, all, first.Length, second.Length);
            return all;
        }

        private static Dictionary<string, string[]> BuildVariantGroups()
        {
            var groups = new Dictionary<string, string[]>(AllIds.Length, StringComparer.Ordinal);
            foreach (var id in AllIds) groups[id] = new[] { id };

            groups[SfxBallBounce] = new[]
            {
                SfxBallBounce + "_01", SfxBallBounce + "_02", SfxBallBounce + "_03"
            };

            return groups;
        }
    }
}
