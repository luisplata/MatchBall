using System;
using System.Collections.Generic;
using System.Linq;
using App.Reward;
using Bootstrap;
using Cysharp.Threading.Tasks;
using Domain.Entities;
using Newtonsoft.Json;
using Presentation.Game;
using Unity.Services.CloudSave.Models;
using Unity.Services.Economy;
using UnityEngine;

[Serializable]
public class PlayerSessionDataCustom
{
    public string playerId;
    public string playerName;
    public string playerEmail;
    public string playerPhotoUrl;
    public bool isCreated;
    public int cups;
    public string language;
    public bool isMute;
    public float volume;

    /// <summary>
    /// Audio-settings marker (design D2). 0 = legacy/absent record; 1 = a stored volume (even 0) is a
    /// real choice. Kept beside isMute/volume so the migration can tell "no field" from "chose silence".
    /// </summary>
    public int audioSettingsVersion;
    public string powerups_json;

    public List<PowerUpData> GetPowerUpsDummy()
    {
#if UNITY_EDITOR
        // ListOfPowerUps
        return new List<PowerUpData>
        {
            new() { id = "POWERUP_LEAD", selected = false },
            new() { id = "POWERUP_RAY", selected = false },
            new() { id = "POWERUP_JOKER", selected = false },
            new() { id = "POWERUP_ICE", selected = false },
        };
#else
        // ListOfPowerUps
        return new List<PowerUpData>
        {
            new() { id = "POWERUP_LEAD", selected = false },
            new() { id = "POWERUP_RAY", selected = false },
            new() { id = "POWERUP_JOKER", selected = false },
            new() { id = "POWERUP_ICE", selected = false },
        };
#endif
    }

    public Dictionary<string, object> GetData()
    {
        return new Dictionary<string, object>
        {
            { "playerId", playerId },
            { "playerName", playerName },
            { "playerEmail", playerEmail },
            { "playerPhotoUrl", playerPhotoUrl },
            { "isCreated", isCreated },
            { "cups", cups },
            { "language", language },
            { "isMute", isMute },
            { "volume", volume },
            { "audioSettingsVersion", audioSettingsVersion },
            { "powerups_json", powerups_json }
        };
    }

    public async UniTask<int> GetCoins()
    {
        return PlayerPrefs.GetInt("GOLD", 0);
    }

    public void LoadData(Dictionary<string, Item> loadAllAsync)
    {
        foreach (var result in loadAllAsync)
        {
            switch (result.Key)
            {
                case "playerId":
                    playerId = result.Value.Value.GetAsString();
                    break;
                case "playerName":
                    playerName = result.Value.Value.GetAsString();
                    break;
                case "playerEmail":
                    playerEmail = result.Value.Value.GetAsString();
                    break;
                case "playerPhotoUrl":
                    playerPhotoUrl = result.Value.Value.GetAsString();
                    break;
                case "isCreated":
                    isCreated = result.Value.Value.GetAs<bool>();
                    break;
                case "cups":
                    cups = result.Value.Value.GetAs<int>();
                    break;
                case "language":
                    language = result.Value.Value.GetAsString();
                    break;
                case "isMute":
                    isMute = result.Value.Value.GetAs<bool>();
                    break;
                case "volume":
                    volume = result.Value.Value.GetAs<float>();
                    break;
                case "audioSettingsVersion":
                    audioSettingsVersion = result.Value.Value.GetAs<int>();
                    break;
                case "powerups_json":
                    powerups_json = result.Value.Value.GetAsString();
                    break;
            }
        }
    }

    public List<PowerUpData> GetPowerUps()
    {
        try
        {
            Debug.Log(powerups_json);
            return JsonUtility.FromJson<PowerUpsData>(powerups_json).powerups;
        }
        catch (Exception e)
        {
            return new List<PowerUpData>();
        }
    }

    public async UniTask<RewardDataJson> AddReward(RewardData rewardData)
    {
        var payload = JsonConvert.DeserializeObject<RewardDataJson>(rewardData.Reward);
        if (payload == null || string.IsNullOrWhiteSpace(payload.type))
            throw new Exception($"Ball pass reward at level {rewardData.Level} has no type.");

        if (!ServiceLocator.Instance.TryGetService<IRewardCatalog>(out var catalog))
            throw new InvalidOperationException(
                "IRewardCatalog is not registered. Start Play from Login or the DevGame prelude.");

        var outcome = await catalog.GrantAsync(payload.type, payload.body);

        // A failure must surface so the caller does not mark the claim. A skip is marked on purpose
        // (unknown kind or unusable body) so the row cannot be claimed forever.
        if (outcome == RewardGrantOutcome.Failed)
            throw new Exception($"Reward '{payload.type}' at level {rewardData.Level} could not be granted.");

        if (outcome == RewardGrantOutcome.Skipped)
            Debug.LogWarning($"[BallPass] Reward '{payload.type}' at level {rewardData.Level} was skipped.");

        return payload;
    }

    [Obsolete("Use IClaimPowerUpUseCase or IBuyItemUseCase Services to claim or buy powerups")]
    public void AddPowerUpToPlayer(StoreItemDataFromCloud powerUp, int count)
    {
        var player = ServiceLocator.Instance.GetService<IPlayerSessionService>().GetPlayerSessionData();
        var powerUpsData = ServiceLocator.Instance.GetService<IGlobalSessionService>().GetListOfPowerUps();

        // Buscar definición del powerup en tu catálogo
        var powerUpData = powerUpsData.Find(x => x.id == powerUp.RewardItemId);
        if (powerUpData == null)
            throw new Exception($"El powerup {powerUp.RewardItemId} no existe en el catálogo global.");

        var allPowerUps = player.GetPowerUps();

        // Agregarlo count veces
        for (int i = 0; i < count; i++)
        {
            allPowerUps.Add(powerUpData);
        }

        // Guardar en JSON
        player.powerups_json = JsonUtility.ToJson(new PowerUpsData { powerups = allPowerUps });
        ServiceLocator.Instance.GetService<IStorageData>().UpdatePlayerData(player).Forget();
    }


    public bool CheckPowerUp(string powerUpId)
    {
        var player = ServiceLocator.Instance.GetService<IPlayerSessionService>().GetPlayerSessionData();
        var powerUpsData = ServiceLocator.Instance.GetService<IGlobalSessionService>().GetListOfPowerUps();
        var powerUpData = powerUpsData.Find(x => x.id == powerUpId);
        var allPowerUps = player.GetPowerUps();

        return allPowerUps.Any(x => x.id == powerUpData.id);
    }
}