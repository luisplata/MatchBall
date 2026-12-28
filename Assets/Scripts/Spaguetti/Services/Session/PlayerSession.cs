using System;
using System.Collections.Generic;
using System.Linq;
using App.Ports;
using App.UseCase;
using App.UseCase.GameConfiguration;
using App.UseCase.PowerUps;
using Cysharp.Threading.Tasks;
using Infra.UnityAudio;
using Presentation.Game;
using Unity.Services.Authentication;
using Unity.Services.Core;
using Unity.Services.Core.Environments;
using Unity.Services.Economy;
using Unity.Services.Friends;
using Unity.Services.RemoteConfig;
using UnityEngine;
using Random = UnityEngine.Random;

public class PlayerSession : MonoBehaviour, IPlayerSessionService, IStorageData, IGlobalSessionService
{
    /// <summary>Single local store key: session identity, progress and audio settings live here.</summary>
    private const string SessionKey = "playerSessionData";

    [SerializeField] private string environmentName;
    [SerializeField] private PowerUpsConfiguration powerUpsConfiguration;
    private PlayerSessionDataCustom _playerSessionData;
    private bool _readyToSignIn;
    private PowerUpsConfiguration _powerUpsConfigurationInstance;


    /// <summary>
    /// Indica si la sesión está lista para permitir el cambio de escena.
    /// </summary>
    public bool IsSessionReadyForSceneChange()
    {
        // Considera la sesión lista si está inicializada, logueada y los datos principales están cargados.
        // Puedes agregar más validaciones según necesidades (por ejemplo, que no haya operaciones pendientes).
        return _readyToSignIn && _playerSessionData != null && !string.IsNullOrEmpty(_playerSessionData.playerId) &&
               !string.IsNullOrEmpty(_playerSessionData.playerName);
    }

    public struct userAttributes
    {
    }

    public struct appAttributes
    {
    }

    private void Awake()
    {
        if (FindObjectsOfType<PlayerSession>().Length > 1)
        {
            Destroy(gameObject);
            return;
        }

        if (ServiceLocator.Instance.RegisterService<IPlayerSessionService>(this) &&
            ServiceLocator.Instance.RegisterService<IStorageData>(this) &&
            ServiceLocator.Instance.RegisterService<IGlobalSessionService>(this))
        {
            // await Initialize();

            SeedSessionData();
            DontDestroyOnLoad(gameObject);
            _readyToSignIn = true;
            _powerUpsConfigurationInstance = Instantiate(powerUpsConfiguration);
        }
    }

    /// <summary>
    /// Starts from audible defaults and, when a stored record exists, hydrates the audio fields from it
    /// (legacy records are normalized through <see cref="AudioVolumeMath.Migrate"/>). The identity stays
    /// blank until sign-in: a stored record without a playerId is only an audio carrier, never a session.
    /// </summary>
    private void SeedSessionData()
    {
        // A brand-new session starts audible: volume 0 would mix to -80 dB (silence). The version
        // marker keeps the legacy migration from treating this default as an absent record later.
        _playerSessionData = new PlayerSessionDataCustom
        {
            volume = 1f,
            isMute = false,
            audioSettingsVersion = AudioVolumeMath.CurrentSettingsVersion
        };

        if (TryReadStoredSession(out var stored))
        {
            ApplyStoredAudio(stored);
        }
    }

    private static bool TryReadStoredSession(out PlayerSessionDataCustom data)
    {
        data = null;
        var json = PlayerPrefs.GetString(SessionKey, string.Empty);
        if (string.IsNullOrWhiteSpace(json)) return false;

        try
        {
            data = JsonUtility.FromJson<PlayerSessionDataCustom>(json);
        }
        catch (Exception ex)
        {
            Debug.LogWarning($"[Session] Ignoring unreadable stored session: {ex.Message}");
            data = null;
        }

        return data != null;
    }

    private static bool HasIdentity(PlayerSessionDataCustom data)
    {
        return data != null && !string.IsNullOrWhiteSpace(data.playerId);
    }

    private static void WriteStoredSession(PlayerSessionDataCustom data)
    {
        if (data == null) return;
        PlayerPrefs.SetString(SessionKey, JsonUtility.ToJson(data));
        PlayerPrefs.Save();
    }

    private void PersistSession()
    {
        WriteStoredSession(_playerSessionData);
    }

    private void ApplyStoredAudio(PlayerSessionDataCustom stored)
    {
        if (stored == null || _playerSessionData == null) return;
        var migration = AudioVolumeMath.Migrate(stored.audioSettingsVersion, stored.volume, stored.isMute);
        _playerSessionData.volume = migration.volume;
        _playerSessionData.isMute = migration.isMute;
        _playerSessionData.audioSettingsVersion = AudioVolumeMath.CurrentSettingsVersion;
    }

    private static void SafeSignOut()
    {
        try
        {
            // Unity Services stay uninitialized in this offline build: touching AuthenticationService
            // before initialization throws and would mask the real sign-in error.
            if (UnityServices.State != ServicesInitializationState.Initialized) return;
            if (!AuthenticationService.Instance.IsSignedIn) return;
            AuthenticationService.Instance.SignOut();
        }
        catch (Exception ex)
        {
            Debug.LogWarning($"[Auth] Sign-out skipped: {ex.Message}");
        }
    }

    public async UniTask Initialize()
    {
        var initializationOptions = new InitializationOptions()
            .SetEnvironmentName(environmentName);

        await UnityServices.InitializeAsync(initializationOptions);
    }

    public async UniTask Login()
    {
        if (!_readyToSignIn)
        {
            await ServiceLocator.Instance.GetService<IMessageService>()
                .ErrorMessage("PlayerSession is not ready to sign in");
            return;
        }

        if (!await SignInAnonymouslyAsync())
        {
            return;
        }

        await UpdatePlayerData(_playerSessionData);

        ServiceLocator.Instance.GetService<IGameConfigurationUseCase>().LoadConfig();
        ServiceLocator.Instance.GetService<IPowerUpsUseCase>().LoadPowerUps().Forget();

        // RemoteConfigService.Instance.FetchCompleted += ApplyRemoteSettings;
        // RemoteConfigService.Instance.FetchConfigs(new userAttributes(), new appAttributes());
    }

    private void ApplyRemoteSettings(ConfigResponse obj)
    {
        ServiceLocator.Instance.GetService<IGameConfigurationUseCase>().LoadConfig();
        ServiceLocator.Instance.GetService<IPowerUpsUseCase>().LoadPowerUps().Forget();
    }

    public async UniTask UpdatePlayerData(PlayerSessionDataCustom player)
    {
        // foreach (var (key, value) in player.GetData())
        // {
        //     await SaveData(key, value);
        // }

        _playerSessionData = player;
        // await ServiceLocator.Instance.GetService<ILoginUseCase>().UpdatePlayerNickname(_playerSessionData.playerId, _playerSessionData.playerName);
    }

    public void SaveDataGlobal(GlobalData key, string value)
    {
        PlayerPrefs.SetString(key.ToString(), value);
    }

    public string LoadDataGlobal(GlobalData key)
    {
        return PlayerPrefs.GetString(key.ToString());
    }

    /// <summary>
    /// Persists what <see cref="SaveDataGlobal"/> staged. <c>PlayerPrefs.SetString</c> alone only
    /// touches memory, so a durable flag survives a force-kill only after this call.
    /// </summary>
    public void FlushGlobal()
    {
        PlayerPrefs.Save();
    }

    public UniTask Logout()
    {
        SafeSignOut();
        return UniTask.CompletedTask;
    }

    public PlayerSessionDataCustom GetPlayerSessionData()
    {
        return _playerSessionData;
    }

    public async UniTask AddCoins(int coins)
    {
        const string currencyId = "GOLD";
        int currentAmount = PlayerPrefs.GetInt(currencyId, 0);
        int newAmount = currentAmount + coins * 10;
        PlayerPrefs.SetInt(currencyId, newAmount);
        PlayerPrefs.Save();
    }

    /// <summary>
    /// Match income: score converts to gold 1:1 (no legacy x10).
    /// </summary>
    public async UniTask AddMatchGold(int amount)
    {
        const string currencyId = "GOLD";
        int currentAmount = PlayerPrefs.GetInt(currencyId, 0);
        int newAmount = currentAmount + amount;
        PlayerPrefs.SetInt(currencyId, newAmount);
        PlayerPrefs.Save();
    }

    public bool PowerUpSelected(string powerUpName, bool isSelected)
    {
        var player = ServiceLocator.Instance.GetService<IPlayerSessionService>().GetPlayerSessionData();
        var powerUpsData = player.GetPowerUps();
        //var powerUpsData = player.GetPowerUpsDummy();
        var powerUpData = powerUpsData.Find(x => x.id == powerUpName);
        powerUpData.selected = isSelected;
        player.powerups_json = JsonUtility.ToJson(new PowerUpsData { powerups = powerUpsData });
        ServiceLocator.Instance.GetService<IStorageData>().UpdatePlayerData(player).Forget();
        return powerUpData.selected;
    }

    public void AddPowerUpToPlayer(StoreItemDataFromCloud powerUp, int count)
    {
        _playerSessionData.AddPowerUpToPlayer(powerUp, count);
        ServiceLocator.Instance.GetService<IStorageData>().UpdatePlayerData(_playerSessionData).Forget();
    }

    public bool CheckPowerUp(string powerUpId)
    {
        return _playerSessionData.CheckPowerUp(powerUpId);
    }

    private async UniTask<(bool, PlayerSessionDataCustom)> HasSavedSessionData()
    {
        // Only a record with a non-blank playerId is a session. A missing, unreadable or identity-less
        // record (for example the audio carrier written by SaveData before login) is never a session.
        if (TryReadStoredSession(out var playerSessionData) && HasIdentity(playerSessionData))
        {
            return (true, playerSessionData);
        }

        return (false, null);
    }

    private async UniTask<bool> SignInAnonymouslyAsync(int maxRetries = 3)
    {
        int attempt = 0;

        while (attempt < maxRetries)
        {
            try
            {
                attempt++;
                Debug.Log($"[Auth] Anonymous sign-in attempt {attempt}/{maxRetries}");

                // if (!AuthenticationService.Instance.IsSignedIn)
                // {
                //     await AuthenticationService.Instance.SignInAnonymouslyAsync();
                // }

                // ✅ Initialize friends service (best-effort). Failures here (DNS, network, Unity Services) should
                // not block sign-in — we'll log and continue without friends if initialization fails.
                var friendsInitialized = false;
                try
                {
                    // await FriendsService.Instance.InitializeAsync();
                    friendsInitialized = true;
                }
                catch (RequestFailedException ex)
                {
                    Debug.LogWarning(
                        $"[Auth] FriendsService.InitializeAsync failed: {ex.Message}. Continuing without friends.");
                }
                catch (Exception ex)
                {
                    Debug.LogWarning($"[Auth] FriendsService.InitializeAsync unexpected error: {ex}");
                }

                if (friendsInitialized)
                {
                    try
                    {
                        // var friends = FriendsService.Instance.Friends;
                        // foreach (var friend in friends)
                        // {
                        //     Debug.Log($"[Friends] {friend}");
                        // }
                    }
                    catch (Exception ex)
                    {
                        Debug.LogWarning($"[Auth] Failed reading FriendsService.Instance.Friends: {ex.Message}");
                    }
                }

                // ✅ Load saved session or create new one
                if (await HasSavedSessionData() is (true, var savedSessionData))
                {
                    // HasSavedSessionData only returns records with a non-blank playerId, so this is a
                    // real session: load it and fill only what is missing.
                    _playerSessionData = savedSessionData;
                    if (string.IsNullOrWhiteSpace(_playerSessionData.playerName))
                    {
                        int randomSuffix = Random.Range(1000, 9999);
                        string baseName = SystemInfo.deviceUniqueIdentifier;
                        _playerSessionData.playerName = $"{baseName}_{randomSuffix}";
                        Debug.Log(
                            $"[Auth] Loaded session had empty playerName, assigned {_playerSessionData.playerName}");
                    }

                    Debug.Log($"[Auth] Loaded existing session for {_playerSessionData.playerName}");
                }
                else
                {
                    // Whatever is stored here is not a session (missing, unreadable, or a pre-login audio
                    // carrier with a blank playerId): carry its audio choice and create a new identity.
                    // Non-audio fields of an identity-less record are deliberately not carried.
                    TryReadStoredSession(out var storedSession);
                    if (storedSession != null)
                    {
                        ApplyStoredAudio(storedSession);
                    }

                    // _playerSessionData.playerId = AuthenticationService.Instance.PlayerId;
                    _playerSessionData.playerId = "Anonimus";

                    // Nickname único por dispositivo
                    int randomSuffix = Random.Range(1000, 9999);
                    string baseName = SystemInfo.deviceUniqueIdentifier;
                    _playerSessionData.playerName = $"{baseName}_{randomSuffix}";

                    _playerSessionData.playerEmail = "Anonymous";
                    _playerSessionData.playerPhotoUrl = "Anonymous";
                    _playerSessionData.isCreated = true;
                    _playerSessionData.cups = 0;
                    _playerSessionData.language = string.IsNullOrWhiteSpace(storedSession?.language)
                        ? "es"
                        : storedSession.language;
                    // Audio was seeded in Awake and carried from storage above: never reset it here.

                    Debug.Log($"[Auth] New anonymous session created: {_playerSessionData.playerName}");
                }

                // ✅ Sync with backend
                var loginUseCase = ServiceLocator.Instance.GetService<ILoginUseCase>();
                try
                {
                    await loginUseCase.AddPlayer(_playerSessionData,
                        "dev_player_key_change_in_production");
                }
                catch (Exception ex)
                {
                    Debug.LogWarning($"[Auth] AddPlayer failed, continuing with LoginPlayer. {ex.Message}");
                }

                await loginUseCase.LoginPlayer(_playerSessionData.playerId);

                // ✅ Language setup
                ServiceLocator.Instance.GetService<IMultiLanguageService>()
                    .ChangeLanguage(_playerSessionData.language);

                // Self-heal: persist the validated (or freshly generated) record with its audio fields,
                // regardless of whether AddPlayer persisted anything.
                PersistSession();

                Debug.Log("[Auth] Anonymous sign-in completed successfully.");
                return true;
            }
            catch (AuthenticationException ex)
            {
                Debug.LogError($"[Auth] AuthenticationException: {ex}");
                if (attempt >= maxRetries)
                {
                    ServiceLocator.Instance.GetService<IMessageService>()
                        .ErrorMessage("Error iniciando sesión, intenta de nuevo más tarde.").Forget();
                    return false;
                }
            }
            catch (RequestFailedException ex)
            {
                Debug.LogError($"[Auth] RequestFailedException: {ex.Message}");
                if (attempt >= maxRetries)
                {
                    ServiceLocator.Instance.GetService<IMessageService>()
                        .ErrorMessage("Problema de conexión, por favor revisa tu internet.").Forget();
                    return false;
                }
            }
            catch (Exception ex)
            {
                Debug.LogError($"[Auth] Exception: {ex}");
                SafeSignOut();

                if (attempt >= maxRetries)
                {
                    ServiceLocator.Instance.GetService<IMessageService>()
                        .ErrorMessage("Error inesperado, intenta más tarde.").Forget();
                    return false;
                }
            }

            // ⏳ Exponential backoff
            int delayMs = attempt * 2000; // 2s, 4s, 6s...
            await UniTask.Delay(delayMs);
        }

        return false;
    }


    /// <summary>
    /// Legacy name: today this is purely local session persistence. The boot path
    /// (HasSavedSessionData) reads PlayerPrefs["playerSessionData"], so that local copy is the source
    /// of truth. Audio must work fully offline: no CloudSave, no network, no real await.
    /// The key is ignored: only volume, isMute and audioSettingsVersion (from memory) are merged into
    /// the stored JSON, so a stored session identity/progress is never overwritten and a player without
    /// identity never gets one written for them.
    /// </summary>
    public UniTask SaveData(string key, object value)
    {
        if (_playerSessionData == null)
        {
            return UniTask.CompletedTask;
        }

        var hasMemoryIdentity = HasIdentity(_playerSessionData);
        var hasStoredSession = TryReadStoredSession(out var stored) && HasIdentity(stored);
        var hasStoredRecord = stored != null;

        PlayerSessionDataCustom baseRecord;
        if (hasMemoryIdentity)
        {
            // A loaded session owns its record; if the store lost it, memory is the full record to write.
            baseRecord = hasStoredSession ? stored : _playerSessionData;
        }
        else
        {
            // Pre-login: keep whatever is stored (an audio carrier or a full session) and only merge audio.
            baseRecord = hasStoredRecord ? stored : new PlayerSessionDataCustom();
        }

        baseRecord.volume = _playerSessionData.volume;
        baseRecord.isMute = _playerSessionData.isMute;
        baseRecord.audioSettingsVersion = _playerSessionData.audioSettingsVersion;

        PlayerPrefs.SetString(SessionKey, JsonUtility.ToJson(baseRecord));
        PlayerPrefs.Save();

        return UniTask.CompletedTask;
    }

    public int GetExperienceToWin()
    {
        return ServiceLocator.Instance.GetService<IGameConfigurationUseCase>().GetConfig().exp_by_win;
    }

    public int GetExperienceToLose()
    {
        return ServiceLocator.Instance.GetService<IGameConfigurationUseCase>().GetConfig().exp_by_lose;
    }

    public List<PowerUpData> GetListOfPowerUps()
    {
        return _powerUpsConfigurationInstance.GetPowerUps()
            .Select(powerUp => new PowerUpData { id = powerUp.Value.Id, selected = false }).ToList();
    }

    public int HowMuchPowerUpsByBuy(string name)
    {
        var upper = name.ToUpper();

        return upper switch
        {
            var s when s.Contains("LEAD") => ServiceLocator.Instance.GetService<IGameConfigurationUseCase>().GetConfig()
                .powerup_lead_per_buy,
            var s when s.Contains("RAY") => ServiceLocator.Instance.GetService<IGameConfigurationUseCase>().GetConfig()
                .powerup_ray_per_buy,
            var s when s.Contains("ICE") => ServiceLocator.Instance.GetService<IGameConfigurationUseCase>().GetConfig()
                .powerup_ice_per_buy,
            var s when s.Contains("JOKER") => ServiceLocator.Instance.GetService<IGameConfigurationUseCase>()
                .GetConfig().powerup_joker_per_buy,
            _ => 0
        };
    }
}

public interface IGlobalSessionService
{
    int GetExperienceToWin();
    int GetExperienceToLose();
    List<PowerUpData> GetListOfPowerUps();

    int HowMuchPowerUpsByBuy(string name);
}

/// <summary>
/// To Save and Load data from the storage
/// Use this interface to save and load data from the storage
/// To global data use SaveDataGlobal and LoadDataGlobal use GlobalData enum
/// And create a new enum for each global data; please dont use string
/// </summary>
public interface IStorageData
{
    UniTask SaveData(string key, object value);
    UniTask UpdatePlayerData(PlayerSessionDataCustom player);
    void SaveDataGlobal(GlobalData key, string value);

    string LoadDataGlobal(GlobalData key);

    /// <summary>Persists the staged global values (SaveDataGlobal does not write to disk by itself).</summary>
    void FlushGlobal();
}

public enum GlobalData
{
    GameMode,

    /// <summary>Transient: set to "1" right before loading Game, consumed on read by GameManager.</summary>
    TutorialMode,

    /// <summary>Durable: set to "true" only when the tutorial is completed or skipped.</summary>
    TutorialCompleted,

    /// <summary>Transient: set to "1" right before loading Game, consumed on read by GameManager.</summary>
    LocalPvP,

    /// <summary>Transient: "1" = P1 (left) won, "2" = P2 (right) won. Written by GameManager, consumed by PvPResultScreen.</summary>
    PvPWinner,

    /// <summary>Transient: final P1 (left) match score (GetCoins).</summary>
    PvPScoreLeft,

    /// <summary>Transient: final P2 (right) match score (GetCoins).</summary>
    PvPScoreRight
}

public enum GameMode
{
    SinglePlayer,
    MultiPlayer,
    WithFriends
}

public interface IPlayerSessionService
{
    UniTask Initialize();
    UniTask Login();
    UniTask Logout();
    PlayerSessionDataCustom GetPlayerSessionData();
    UniTask AddCoins(int coins);
    UniTask AddMatchGold(int amount);
    bool PowerUpSelected(string powerUpName, bool isSelected);
    void AddPowerUpToPlayer(StoreItemDataFromCloud powerUp, int count);
    bool CheckPowerUp(string powerUpId);
}


[Serializable]
public class PowerUpData
{
    public string id;
    public bool selected;
    public int quantity;
}

[Serializable]
public class PowerUpsData
{
    public List<PowerUpData> powerups;
}