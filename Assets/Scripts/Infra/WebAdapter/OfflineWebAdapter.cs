using System.Collections.Generic;
using Cysharp.Threading.Tasks;
using App.Ports;
using Domain.Entities;

namespace Infra.WebAdapter
{
    /// <summary>
    /// Network adapter for offline (QA) builds, composed over <see cref="WebAdapter" />.
    /// The members it delegates (player identity, ball pass, rewards) are already local - PlayerPrefs and
    /// <c>BallPassLocalStore</c> - so pass, rewards and progression keep their real data with no HTTP and no cloud.
    /// Only heroes and dialogs have no offline source: the backend was their only owner, so they are stubbed
    /// (empty list / empty payload) instead of hanging on the dead host.
    /// </summary>
    public class OfflineWebAdapter : IWebAdapter
    {
        private readonly WebAdapter _local;

        public OfflineWebAdapter()
        {
            // Empty base url: the delegated members below resolve locally and never build a request.
            _local = new WebAdapter(string.Empty, string.Empty);
        }

        // Delegated: player identity is local too (the HTTP calls in PlayerApi are already commented out).
        public UniTask AddPlayer(string playerId, string nickname, string key)
        {
            return _local.AddPlayer(playerId, nickname, key);
        }

        public UniTask LoginPlayer(string playerId)
        {
            return _local.LoginPlayer(playerId);
        }

        public UniTask UpdatePlayerNickname(string playerId, string playerName)
        {
            return _local.UpdatePlayerNickname(playerId, playerName);
        }

        public void UpdateJwtToken(string token)
        {
            _local.UpdateJwtToken(token);
        }

        // Delegated: the ball pass document and its progress live in PlayerPrefs through BallPassLocalStore.
        public UniTask<PlayerPassBall> GetPlayerPassBall()
        {
            return _local.GetPlayerPassBall();
        }

        public UniTask<List<RewardData>> GetRewards()
        {
            return _local.GetRewards();
        }

        public UniTask<List<RewardData>> GetPlayerRewards()
        {
            return _local.GetPlayerRewards();
        }

        public UniTask ClaimReward(int rewardLevel)
        {
            return _local.ClaimReward(rewardLevel);
        }

        public UniTask AddExperience(bool win)
        {
            return _local.AddExperience(win);
        }

        // Stubbed: heroes and dialogs only ever came from the backend, so offline has nothing to serve.
        public UniTask<List<Hero>> GetHeroes(string playerId)
        {
            return UniTask.FromResult(new List<Hero>());
        }

        public UniTask<DialogData> StartDialog(Hero hero, string playerId)
        {
            return UniTask.FromResult(new DialogData());
        }

        public UniTask<AnswerDialogResult> AnswerDialog(string playerId, string currentHeroHeroId, string nodeSequence,
            string optionKey)
        {
            return UniTask.FromResult(new AnswerDialogResult());
        }
    }
}
