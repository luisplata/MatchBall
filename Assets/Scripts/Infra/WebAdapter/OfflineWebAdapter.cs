using System;
using System.Collections.Generic;
using Cysharp.Threading.Tasks;
using App.Ports;
using Domain.Entities;

namespace Infra.WebAdapter
{
    /// <summary>
    /// Network adapter for offline (QA) builds. Every <see cref="IWebAdapter" /> member resolves
    /// in-process, with no disk and no HTTP, so the boot path (Login → MainMenu → BallPass → Game)
    /// never waits on the dead backend host <c>back.matchballance.com</c>.
    /// Cost: rewards, ball pass, heroes and dialogs come back empty/default, so those screens show
    /// their empty state instead of real progression.
    /// </summary>
    public class OfflineWebAdapter : IWebAdapter
    {
        public UniTask<PlayerPassBall> GetPlayerPassBall()
        {
            return UniTask.FromResult(new PlayerPassBall(
                0,
                string.Empty,
                1,
                0,
                DateTime.MinValue,
                DateTime.MinValue,
                new List<PlayerReward>()));
        }

        public UniTask<List<RewardData>> GetRewards()
        {
            return UniTask.FromResult(new List<RewardData>());
        }

        public UniTask ClaimReward(int rewardLevel)
        {
            return UniTask.CompletedTask;
        }

        public UniTask AddExperience(bool win)
        {
            return UniTask.CompletedTask;
        }

        public void UpdateJwtToken(string token)
        {
            // Offline: nothing authenticates, so the token has no destination.
        }

        public UniTask LoginPlayer(string playerId)
        {
            return UniTask.CompletedTask;
        }

        public UniTask AddPlayer(string playerId, string nickname, string key)
        {
            return UniTask.CompletedTask;
        }

        public UniTask UpdatePlayerNickname(string playerId, string playerName)
        {
            return UniTask.CompletedTask;
        }

        public UniTask<List<RewardData>> GetPlayerRewards()
        {
            return UniTask.FromResult(new List<RewardData>());
        }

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
