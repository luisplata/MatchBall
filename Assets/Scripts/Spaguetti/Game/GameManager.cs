using System.Collections.Generic;
using App.UseCase;
using App.UseCase.GameConfiguration;
using App.UseCase.PowerUps;
using Bootstrap;
using Commander;
using Cysharp.Threading.Tasks;
using DG.Tweening;
using Infra.UnityAudio;
using Presentation.Game;
using Presentation.Tutorial;
using Spaguetti.Game;
using TMPro;
using UnityEngine;
using UnityEngine.Playables;
using UnityEngine.SceneManagement;
using Object = UnityEngine.Object;

public class GameManager : MonoBehaviour, IGameManager, IGameWinConditionContext
{
    // PvE result beat: the panel and its pieces play a short staged reveal over the frozen board,
    // then Continue/Duplicate stay dead for a guard so a reflex tap cannot skip the result before
    // it registers. Victory arms at 1.05 s (sequence 0.90 s); defeat is the heavier variant and
    // arms at 1.10 s (sequence 0.94 s). Both are longer than the old 0.75 s guard.
    private const float WinRevealSeconds = 1.05f;
    private const float LoseRevealSeconds = 1.10f;

    [SerializeField, InterfaceType(typeof(IPlayerReference))]
    private Object player1;

    private IPlayerReference PlayerRef1 => player1 as IPlayerReference;

// Optionally, adding a private property is recommended for
// automatically casting the object field to the interface.
    private IPlayer Player1 => PlayerRef1.GetPlayer();

    [SerializeField] private OtherPlayer player2;
    [SerializeField] private GameObject gameOverPanel, youWinPanel;
    [SerializeField] private GameObject messagePanel;
    [SerializeField] private TextMeshProUGUI messageText;
    [SerializeField] private string music;
    [SerializeField] private PlayableDirector director;
    private bool _isGameOver;
    private int _multiplier = 1;
    private bool _isTutorialMode;
    private bool _isLocalPvP;

    // Result reveal state (runtime only, never serialized): the running sequence, the exact
    // transforms/alphas captured before it, the panel group being armed and a run counter so a
    // stale arm wait from a previous run cannot cut a newer reveal short.
    private Sequence _reveal;
    private RevealTarget[] _revealTargets;
    private CanvasGroup _revealPanel;
    private int _revealGeneration;

    // Balance pre-beat run counter (runtime only): a stale beat continuation must never reveal a
    // result that a newer resolution already took over.
    private int _resultBeatGeneration;

    // Fallen balance pose/physics left by an Imbalance/Overflow beat (runtime only). PvE restores it
    // once the result panel fade is opaque (or on the arm/fallback paths); the scene unload on
    // OnDestroy always abandons it instead.
    private BalanceBeatHandle _beatHandle;

    private void ReleaseBeatHandle()
    {
        var handle = _beatHandle;
        _beatHandle = null;
        if (handle != null) handle.Release();
    }

    /// <summary>Opponent HUD state captured before the tutorial hid it, so it can be handed back.</summary>
    private bool _opponentHudWasActive;
    private bool _opponentHudHidden;

    /// <summary>Fixed feed for the first-run lesson: drop, then build the 3+ match on tap six.</summary>
    private static readonly string[] TutorialBallOrder =
    {
        "blue", "red", "blue", "red", "blue", "blue"
    };

    private readonly FullBalanceCondition _fullBalanceCondition = new();
    private readonly FirstTo100PointsRule _firstTo100PointsRule = new();
    private readonly TimeAttackRule _timeAttackRule = new();
    private List<IWinCondition> _winConditions = new();
    private IWinCondition _winCondition;
    private float _elapsedGameTime;
    [SerializeField] private TextMeshProUGUI gameMode;

    // Local PvP only: runtime landscape reflow of this portrait scene (null in other scenes/scenes
    // without it wired, and never touched by PvE or the tutorial).
    [SerializeField] private LocalPvPLandscapeLayout pvpLayout;

    private void Awake()
    {
        //hide result panels before any fallible boot code runs
        gameOverPanel.SetActive(false);
        youWinPanel.SetActive(false);
        HideMessage();

        //set FPS to 60
        Application.targetFrameRate = 60;
        //set screen dont sleep
        Screen.sleepTimeout = SleepTimeout.NeverSleep;
        //set dont restart app if it was paused
        Application.runInBackground = true;
        _winConditions.Add(_firstTo100PointsRule);
        _winConditions.Add(_timeAttackRule);

        ConsumeTutorialMode();
        ConsumeLocalPvP();

        // Orientation is chosen after the transient flags are consumed: local PvP is landscape end
        // to end (PvPPowerUps -> Game -> PvPResult); PvE, the tutorial and every other route keep
        // the app's portrait default. Set in Awake, under the still-opaque splash.
        Screen.orientation = _isLocalPvP ? ScreenOrientation.LandscapeLeft : ScreenOrientation.Portrait;
    }

    /// <summary>
    /// Reads the transient tutorial flag and consumes it immediately, so it can never reach a second
    /// match. In tutorial mode the AI player is switched off before its Awake/Configure chain can run
    /// and the human factory is reseeded with the lesson script.
    /// </summary>
    private void ConsumeTutorialMode()
    {
        var storage = ServiceLocator.Instance.GetService<IStorageData>();
        _isTutorialMode = storage.LoadDataGlobal(GlobalData.TutorialMode) == "1";

        if (!_isTutorialMode)
        {
            TutorialResume.Clear();
            return;
        }

        storage.SaveDataGlobal(GlobalData.TutorialMode, string.Empty);

        if (player2 != null) player2.gameObject.SetActive(false);
        if (gameMode != null) gameMode.gameObject.SetActive(false);

        // The opponent's scoreboard is not a child of its board, so disabling P2 leaves it drawn in
        // the top band. There is no AI in the lesson: take it off screen and remember what it was.
        HideTutorialOpponentHud();

        var ballFactory = Player1.GetBallZone()?.GetBallFactory();
        ballFactory?.SetConsumptionOrder(TutorialBallOrder);
        Debug.Log("[Tutorial] tutorial mode active: random win condition, AI, XP, gold and power-up spend suppressed.");
    }

    /// <summary>
    /// Reads the transient local-PvP flag and consumes it immediately, so a second boot is a normal
    /// match. In PvP it reflows the scene into the landscape layout and flips the second board so it
    /// reads upright from the opposite seat; in PvE and the tutorial nothing here runs and the
    /// scene keeps its authored portrait layout and transforms.
    /// </summary>
    private void ConsumeLocalPvP()
    {
        var storage = ServiceLocator.Instance.GetService<IStorageData>();
        _isLocalPvP = storage.LoadDataGlobal(GlobalData.LocalPvP) == "1";
        storage.SaveDataGlobal(GlobalData.LocalPvP, string.Empty);

        // A stale flag left by an interrupted PvP route must never take over the lesson: the
        // tutorial has one player and would end up with a flipped board for nobody.
        if (_isTutorialMode) _isLocalPvP = false;

        if (!_isLocalPvP) return;

        Debug.Log("[PvP] local PvP mode active: P2 is human, no Matching, no ad, no Lobby.");

        // Everything runs in Awake, before the splash hides, so no portrait or unflipped frame is
        // ever rendered. The layout also places both boards (P1 left, P2 right) and, for P2,
        // mirrors it about its own columns and turns it 180 degrees so it faces its owner.
        if (pvpLayout != null)
        {
            pvpLayout.Apply();
            return;
        }

        Debug.LogError("[PvP] GameManager has no LocalPvPLandscapeLayout wired; local PvP stays in the portrait layout.");
        var boardView = player2 != null ? player2.GetComponent<PlayerBoardView>() : null;
        if (boardView == null)
        {
            Debug.LogError("[PvP] P2 has no PlayerBoardView; the board is left unflipped.");
            return;
        }

        boardView.ApplyOrientation(true);
    }

    public void DuplcateCoins()
    {
        ServiceLocator.Instance.GetService<IAdModUseCase>().ShowRewarded(d => { _multiplier = (int)d; });
    }

    private void Start()
    {
        ServiceLocator.Instance.GetService<IMusicController>().StopMusic();

        _isGameOver = false;

        if (_isTutorialMode)
        {
            StartTutorialMatch();
            return;
        }

        //load win condition from random wincondition and inject context
        _winCondition = _winConditions[Random.Range(0, _winConditions.Count)];
        _winCondition.SetContext(this);
        gameMode.text = $"Game Mode: {_winCondition.GetDescription()}";
        Debug.Log($"Selected win condition: {_winCondition.GetDescription()}");

        ServiceLocator.Instance.GetService<ICommandQueue>().AddPlayer(Player1);
        var randomToUsePowerUp = ServiceLocator.Instance.GetService<IGameConfigurationUseCase>().GetConfig()
            .random_to_use_power_up;
        player2.AddPlayerInQueue(this, randomToUsePowerUp, _isLocalPvP);

        ServiceLocator.Instance.GetService<ITransitionService>().HideSplashScreen(() =>
        {
            PlayerRef1.Configure(this, ServiceLocator.Instance.GetService<IPowerUpsUseCase>().GetSelectedPowerUps());

            //get the gamemode to configure the game
            var gameMode = ServiceLocator.Instance.GetService<IStorageData>().LoadDataGlobal(GlobalData.GameMode);
            if (gameMode == GameMode.SinglePlayer.ToString())
            {
            }
            else if (gameMode == GameMode.MultiPlayer.ToString())
            {
            }
            else if (gameMode == GameMode.WithFriends.ToString())
            {
            }
            else
            {
                //player2.Configure(this, (float)director.duration);
            }

            player2.Configure(this, (float)director.duration,
                _isLocalPvP
                    // A guest inherits the host's selection exactly; never the zero-quantity dummy.
                    ? ServiceLocator.Instance.GetService<IPowerUpsUseCase>().GetSelectedPowerUps()
                    : ServiceLocator.Instance.GetService<IPlayerSessionService>().GetPlayerSessionData()
                        .GetPowerUpsDummy(),
                _isLocalPvP ? "Player 2" : "AI");
        });
    }

    /// <summary>
    /// Boots the human player alone: no win condition, no AI in the command queue, and an empty
    /// power-up budget so nothing can spawn or be spent while the lesson runs.
    /// </summary>
    private void StartTutorialMatch()
    {
        ServiceLocator.Instance.GetService<ICommandQueue>().AddPlayer(Player1);

        ServiceLocator.Instance.GetService<ITransitionService>().HideSplashScreen(() =>
        {
            PlayerRef1.Configure(this, System.Array.Empty<PowerUpData>());
            Debug.Log("[Tutorial] human player configured without power-ups; AI skipped.");
        });
    }

    private void Update()
    {
        if (_isTutorialMode) return;
        if (!ArePlayersReady() || _isGameOver) return;

        // Track elapsed game time for time-based win conditions
        _elapsedGameTime += Time.deltaTime;
    }

    private void FixedUpdate()
    {
        if (_isTutorialMode) return;
        if (!PlayerRef1.IsReadyToPlay() || !player2.ReadyToPlay()) return;

        // Update win condition (e.g., accumulate timer)
        _winCondition.OnFrameUpdate();

        if (_isGameOver) return;

        // Check full balance first (always has priority - safety fallback)
        WinResult balanceResult = _fullBalanceCondition.CheckWinCondition(Player1, player2.GetPlayer());
        if (balanceResult.IsValid)
        {
            ResolveGameOver(balanceResult);
            return;
        }

        // Check active win condition
        WinResult conditionResult = _winCondition.CheckWinCondition(Player1, player2.GetPlayer());
        if (conditionResult.IsValid)
        {
            ResolveGameOver(conditionResult);
        }
    }

    private void ResolveGameOver(WinResult result)
    {
        // The tutorial treats an overflow as a retry: never a real game over, never XP.
        if (_isTutorialMode) return;

        Player1.DisableControls();
        if (_isLocalPvP) player2.GetPlayer()?.DisableControls();
        _isGameOver = true;
        ServiceLocator.Instance.GetService<IMusicController>().StopMusic();
        Debug.Log($"Game Over! Winner: {result.Winner.GetType().Name}, Loser: {result.Loser.GetType().Name}");

        // The match-end sting sits on the SFX source, so it rides over (and never replaces) the
        // music_win / music_lose stinger started below.
        SfxPlayer.Play(AudioCatalog.SfxMatchEnd);

        // The panel stays P1-framed on purpose (a P2 win shows the game-over panel); what matters
        // for local PvP is that a result resolves in both directions and no account is credited.
        bool playerWon = result.Winner == Player1;

        // Read the cause before any GameOver(): the generic call keeps a cause already recorded by
        // Balance, and Objective only comes from the round rule (nobody was marked).
        var cause = ResolveCause(result);
        var featured = cause == GameOverCause.Objective ? result.Winner : result.Loser;
        int generation = ++_resultBeatGeneration;
        Debug.Log($"[GameOver] cause={cause}, featured={featured?.Id}");

        // P2 dies on every resolved result, PvP or not: in PvE the machine used to keep tapping
        // behind the game-over panel. GameOver is what ends its cycle, and it cannot be resumed.
        player2.GetPlayer()?.GameOver();

        if (_isLocalPvP)
        {
            // Local PvP resolves on its own horizontal screen: no Win/GameOver panel, no XP, no wallet.
            var storage = ServiceLocator.Instance.GetService<IStorageData>();
            storage.SaveDataGlobal(GlobalData.PvPWinner, playerWon ? "1" : "2");
            storage.SaveDataGlobal(GlobalData.PvPScoreLeft, Player1.GetCoins().ToString());
            storage.SaveDataGlobal(GlobalData.PvPScoreRight, (player2.GetPlayer()?.GetCoins() ?? 0).ToString());
            ServiceLocator.Instance.GetService<IMusicController>().PlayMusic(playerWon ? "music_win" : "music_lose");
            // Both boards are dead for either outcome (P2 was marked above). Player1.GameOver also
            // makes a queued FreezeBall's EnableControls a no-op, so no straggler revives P1.
            Player1.GameOver();
            PlayBalanceThenPvPAsync(featured, cause, generation).Forget();
            return;
        }

        PlayBalanceThenPvEAsync(featured, cause, playerWon, generation).Forget();
    }

    /// <summary>
    /// Derives the cause shown by the balance pre-beat. A marked loser carries the cause its
    /// balance recorded (Overflow stays Overflow; Imbalance and a defensive Unknown fall back to
    /// Imbalance); an unmarked loser means the round rule ended the match, so Objective.
    /// </summary>
    private static GameOverCause ResolveCause(WinResult result)
    {
        var loser = result.Loser;
        if (loser != null && loser.IsGameOver())
        {
            return loser.LastGameOverCause == GameOverCause.Overflow
                ? GameOverCause.Overflow
                : GameOverCause.Imbalance;
        }

        return GameOverCause.Objective;
    }

    /// <summary>
    /// Runs the balance beat, then the unchanged PvE result reveal. The beat is wrapped so a
    /// failure can only delay the panel within its own nominal duration, never swallow the result.
    /// </summary>
    private async UniTaskVoid PlayBalanceThenPvEAsync(IPlayer featured, GameOverCause cause, bool playerWon, int generation)
    {
        BalanceBeatHandle handle = null;
        try
        {
            handle = await BalanceResultCinematics.PlayAsync(featured, cause, this);
        }
        catch (System.Exception exception)
        {
            Debug.LogWarning($"[GameManager] balance beat failed: {exception}", this);
        }

        if (this == null || generation != _resultBeatGeneration)
        {
            handle?.Abandon();
            return;
        }

        _beatHandle = handle;

        if (playerWon)
        {
            ShowResultPanel(youWinPanel);
            ServiceLocator.Instance.GetService<IMusicController>().PlayMusic("music_win");
            ServiceLocator.Instance.GetService<ILoginUseCase>().AddExperience(true).Forget();
        }
        else
        {
            ShowResultPanel(gameOverPanel);
            ServiceLocator.Instance.GetService<IMusicController>().PlayMusic("music_lose");
            ServiceLocator.Instance.GetService<ILoginUseCase>().AddExperience(false).Forget();
        }
    }

    /// <summary>
    /// Runs the balance beat, then rotates and sends the unchanged splash → PvPResult flow.
    /// </summary>
    private async UniTaskVoid PlayBalanceThenPvPAsync(IPlayer featured, GameOverCause cause, int generation)
    {
        BalanceBeatHandle handle = null;
        try
        {
            handle = await BalanceResultCinematics.PlayAsync(featured, cause, this);
        }
        catch (System.Exception exception)
        {
            Debug.LogWarning($"[GameManager] balance beat failed: {exception}", this);
        }

        if (this == null || generation != _resultBeatGeneration)
        {
            handle?.Abandon();
            return;
        }

        // The fallen pan/balls stay live under the splash; LoadScene("PvPResult") unloads the
        // scene and OnDestroy abandons the handle without restoring.
        _beatHandle = handle;

        // The rotation starts under the splash so the vertical board is never shown sideways.
        Screen.orientation = ScreenOrientation.LandscapeLeft;
        ServiceLocator.Instance.GetService<ITransitionService>()
            .ShowSplashScreen(() => SceneManager.LoadScene("PvPResult"));
    }

    /// <summary>
    /// One animated node of a result reveal: the exact state captured before the sequence starts
    /// plus the runtime CanvasGroup (when the node fades). Restore() puts back the captured
    /// anchoredPosition, localScale and localRotation and forces alpha back to 1, so a finished or
    /// aborted reveal leaves no residual offset, scale or fade.
    /// </summary>
    private sealed class RevealTarget
    {
        public readonly RectTransform rt;
        public readonly Vector2 pos;
        public readonly Vector3 scale;
        public readonly Quaternion rot;
        public readonly CanvasGroup group;

        public RevealTarget(RectTransform rt, CanvasGroup group)
        {
            this.rt = rt;
            this.group = group;
            if (rt == null) return;
            pos = rt.anchoredPosition;
            scale = rt.localScale;
            rot = rt.localRotation;
        }

        public void Restore()
        {
            if (rt != null)
            {
                rt.anchoredPosition = pos;
                rt.localScale = scale;
                rt.localRotation = rot;
            }

            if (group != null) group.alpha = 1f;
        }
    }

    /// <summary>Gets or adds the runtime CanvasGroup used to fade a node without touching its art.</summary>
    private static CanvasGroup GroupFor(RectTransform rt)
    {
        if (rt == null) return null;
        var group = rt.GetComponent<CanvasGroup>();
        if (group == null) group = rt.gameObject.AddComponent<CanvasGroup>();
        return group;
    }

    /// <summary>
    /// Captures a child of <paramref name="parent"/> by name as a reveal target. A missing or
    /// renamed node returns null so its tweens are simply skipped and the reveal still arms.
    /// </summary>
    private static RevealTarget Track(Transform parent, string name, bool withGroup)
    {
        if (parent == null) return null;
        var rt = parent.Find(name) as RectTransform;
        if (rt == null) return null;
        return new RevealTarget(rt, withGroup ? GroupFor(rt) : null);
    }

    /// <summary>
    /// Shows a PvE result panel with a short staged reveal and a dead input window: the panel fades
    /// in over the frozen board while its medallion, title plate, headline, token row and buttons
    /// play their beats (see PlayReveal), then Continue/Duplicate open when the guard elapses. The
    /// CanvasGroup is added at runtime on purpose: the scene YAML and the serialized GameManager
    /// references stay untouched, and the group blocks Continue and Duplicate alike
    /// (Selectable.IsInteractable honors CanvasGroup.interactable without touching their
    /// persistent OnClick calls). A re-call kills and restores the previous run first.
    /// </summary>
    private void ShowResultPanel(GameObject panel)
    {
        if (panel == null)
        {
            ReleaseBeatHandle();
            return;
        }
        var group = panel.GetComponent<CanvasGroup>();
        if (group == null) group = panel.AddComponent<CanvasGroup>();
        Finish();
        _revealPanel = group;
        _revealGeneration++;
        group.alpha = 0f;
        group.interactable = false;
        group.blocksRaycasts = true;
        panel.SetActive(true);
        var won = panel == youWinPanel;
        ArmResultPanelAsync(group, won ? WinRevealSeconds : LoseRevealSeconds, _revealGeneration).Forget();
        PlayReveal(panel, won);
    }

    /// <summary>
    /// Builds the PvE reveal sequence on existing children of the panel. Victory (sequence 0.90 s)
    /// pops the medallion with OutBack and bounces the headline; defeat (sequence 0.94 s) is the
    /// heavier variant: the medallion settles with OutCubic and takes a horizontal punch, the
    /// plate and headline drop without overshoot and the token row travels a shorter offset. Every
    /// tween runs unscaled and the sequence is linked to this object so scene unload kills it.
    /// OnComplete and the arm timer both call the idempotent Finish.
    /// </summary>
    private void PlayReveal(GameObject panel, bool won)
    {
        try
        {
            var parent = panel.transform;
            var medallion = Track(parent, won ? "WinImage" : "Image", false);
            var plate = Track(parent, "TitlePlate", true);
            var headline = Track(parent, "TitlePlate/TitleText", false);
            var tokens = Track(parent, won ? "Coins" : "Tokens", true);
            var primary = Track(parent, "Continue", true);
            var secondary = Track(parent, "Duplicate", true);
            var all = new[] { medallion, plate, headline, tokens, primary, secondary };
            _revealTargets = System.Array.FindAll(all, target => target != null);
            if (_revealTargets.Length == 0)
            {
                Finish();
                return;
            }

            // Initial states are applied synchronously in the same frame the panel is shown, so the
            // tweens below always start from these values (offset from the captured originals,
            // never hardcoded final positions).
            if (medallion != null) medallion.rt.localScale = medallion.scale * (won ? 0.55f : 0.62f);
            if (headline != null) headline.rt.localScale = headline.scale * 1.35f;
            if (plate != null)
            {
                plate.rt.anchoredPosition = plate.pos + new Vector2(0f, won ? 90f : 110f);
                if (plate.group != null) plate.group.alpha = 0f;
            }

            if (tokens != null)
            {
                tokens.rt.anchoredPosition = tokens.pos + new Vector2(0f, won ? -40f : -22f);
                if (tokens.group != null) tokens.group.alpha = 0f;
            }

            foreach (var button in new[] { primary, secondary })
            {
                if (button == null) continue;
                button.rt.anchoredPosition = button.pos + new Vector2(0f, -28f);
                if (button.group != null) button.group.alpha = 0f;
            }

            var sequence = DOTween.Sequence().SetUpdate(true).SetLink(gameObject);
            _reveal = sequence;
            if (_revealPanel != null)
            {
                // Once the panel is fully opaque the fallen balance can be restored unseen.
                sequence.Insert(0f, _revealPanel.DOFade(1f, won ? 0.15f : 0.18f).SetEase(Ease.OutQuad).OnComplete(ReleaseBeatHandle));
            }

            if (medallion != null)
            {
                if (won)
                {
                    sequence.Insert(0.05f, medallion.rt.DOScale(medallion.scale, 0.55f).SetEase(Ease.OutBack));
                }
                else
                {
                    sequence.Insert(0.06f, medallion.rt.DOScale(medallion.scale, 0.64f).SetEase(Ease.OutCubic));
                    sequence.Insert(0.70f, medallion.rt.DOPunchAnchorPos(new Vector2(8f, 0f), 0.22f, 4, 0.5f));
                }
            }

            if (plate != null)
            {
                sequence.Insert(won ? 0.22f : 0.24f,
                    plate.rt.DOAnchorPos(plate.pos, won ? 0.40f : 0.44f).SetEase(Ease.OutCubic));
                if (plate.group != null)
                    sequence.Insert(won ? 0.22f : 0.24f,
                        plate.group.DOFade(1f, won ? 0.22f : 0.24f).SetEase(Ease.OutQuad));
            }

            if (tokens != null)
            {
                sequence.Insert(won ? 0.40f : 0.44f,
                    tokens.rt.DOAnchorPos(tokens.pos, won ? 0.34f : 0.36f).SetEase(Ease.OutCubic));
                if (tokens.group != null)
                    sequence.Insert(won ? 0.40f : 0.44f,
                        tokens.group.DOFade(1f, won ? 0.22f : 0.24f).SetEase(Ease.OutQuad));
            }

            if (headline != null)
            {
                sequence.Insert(won ? 0.50f : 0.56f,
                    headline.rt.DOScale(headline.scale, won ? 0.18f : 0.22f)
                        .SetEase(won ? Ease.OutBack : Ease.OutCubic));
            }

            foreach (var button in new[] { primary, secondary })
            {
                if (button == null) continue;
                sequence.Insert(won ? 0.64f : 0.68f,
                    button.rt.DOAnchorPos(button.pos, 0.26f).SetEase(Ease.OutCubic));
                if (button.group != null)
                    sequence.Insert(won ? 0.64f : 0.68f,
                        button.group.DOFade(1f, 0.20f).SetEase(Ease.OutQuad));
            }

            sequence.OnComplete(Finish);
        }
        catch (System.Exception exception)
        {
            // A broken reveal must never swallow the result: warn, restore and let the arm timer
            // open the panel on time.
            Debug.LogWarning($"[GameManager] result reveal failed: {exception}", this);
            ReleaseBeatHandle();
            Finish();
        }
    }

    /// <summary>
    /// Opens the panel for input once the reveal guard elapses. The wait is a UniTask delay on
    /// unscaled time (not the tween completion): a killed tween or a failed sequence cannot leave
    /// the panel dead, and the destroy token cancels the wait when the scene unloads. On expiry the
    /// reveal is finished (exact restore) and alpha is forced to 1 so the panel is never left
    /// half-faded.
    /// </summary>
    private async UniTaskVoid ArmResultPanelAsync(CanvasGroup group, float seconds, int generation)
    {
        var token = this.GetCancellationTokenOnDestroy();
        try
        {
            await UniTask.Delay(System.TimeSpan.FromSeconds(seconds),
                DelayType.UnscaledDeltaTime, cancellationToken: token);
        }
        catch (System.OperationCanceledException)
        {
            // The scene unloaded (Continue navigated away): there is no panel left to arm.
            return;
        }

        if (group == null || generation != _revealGeneration) return;
        Finish();
        group.alpha = 1f;
        group.interactable = true;
        // Fallback: if the panel fade never completed, the panel is opaque now anyway.
        ReleaseBeatHandle();
    }

    /// <summary>
    /// Ends the running reveal (if any) and restores every tracked node to its captured transform
    /// and alpha. Idempotent: called from the sequence OnComplete, from the arm timer expiry, from
    /// the failure catch and before a re-run. Kill(false) does not fire OnComplete.
    /// </summary>
    private void Finish()
    {
        if (_reveal != null)
        {
            _reveal.Kill(false);
            _reveal = null;
        }

        if (_revealTargets != null)
        {
            for (var i = 0; i < _revealTargets.Length; i++) _revealTargets[i].Restore();
            _revealTargets = null;
        }

        if (_revealPanel != null) _revealPanel.alpha = 1f;
    }

    #region IGameWinConditionContext Implementation

    public float GetElapsedGameTime()
    {
        return _elapsedGameTime;
    }

    public bool ArePlayersReady()
    {
        if (_isTutorialMode) return false;
        return PlayerRef1.IsReadyToPlay() && player2.ReadyToPlay();
    }

    #endregion

    private void OnDestroy()
    {
        // Scene unload: a beat handle still live (PvP splash → PvPResult, or a result navigated
        // away) is dropped without restoring; the scene teardown cleans its runtime objects.
        var beat = _beatHandle;
        _beatHandle = null;
        if (beat != null) beat.Abandon();

        // The tutorial never creates the AI player, so its commands were never queued.
        if (player2 != null && player2.GetPlayer() != null)
        {
            // Ending the board is what stops the AI loop: clearing its commands only suspends it,
            // and a suspended loop would survive the scene teardown holding destroyed references.
            player2.GetPlayer().GameOver();
            ServiceLocator.Instance.GetService<ICommandQueue>().ClearCommands(player2.GetPlayer());
            ServiceLocator.Instance.GetService<ICommandQueue>().RemovePlayer(player2.GetPlayer());
        }

        // The queue may already be gone while the editor tears Play mode down.
        if (!ServiceLocator.Instance.TryGetService<ICommandQueue>(out var queue) || queue == null) return;

        queue.ClearCommands(Player1);
        queue.RemovePlayer(Player1);
    }

    public void RestartApplication()
    {
        ServiceLocator.Instance.GetService<ITransitionService>().ShowSplashScreen(AddCoinsAndLoadScene);
    }

    private async void AddCoinsAndLoadScene()
    {
        // Local PvP leaves the wallet exactly as it was: the match scores are not currency.
        if (!_isLocalPvP)
        {
            await ServiceLocator.Instance.GetService<IPlayerSessionService>().AddMatchGold(Player1.GetCoins() * _multiplier);
            // Payday: the coin ring lands before the BallPass track takes over.
            SfxPlayer.Play(AudioCatalog.SfxCoinGain);
        }

        SceneManager.LoadScene("BallPass");
    }

    public void ShowMessage(string message)
    {
        messageText.text = message;
        messagePanel.SetActive(true);
    }

    public void HideMessage()
    {
        messagePanel.SetActive(false);
        messageText.text = string.Empty;
    }

    public PlayableDirector GetDirectorOpening()
    {
        return director;
    }

    public string GetMusic()
    {
        return music;
    }

    public IPlayer GetFirstPlayer()
    {
        return Player1;
    }

    /// <summary>
    /// The opponent board's root, so the tutorial can anchor its bubble to the empty half of the
    /// screen. Null-safe: the tutorial falls back to a fixed world point when it is missing.
    /// </summary>
    public Transform GetOpponentBoardRoot()
    {
        return player2 != null ? player2.transform : null;
    }

    /// <summary>
    /// Takes the opponent's HUD cluster off screen for the tutorial and records its previous state,
    /// so a cluster another system had already hidden is not switched back on by us.
    /// </summary>
    private void HideTutorialOpponentHud()
    {
        var cluster = GetOpponentHudCluster();
        if (cluster == null) return;

        _opponentHudWasActive = cluster.gameObject.activeSelf;
        _opponentHudHidden = true;
        cluster.gameObject.SetActive(false);
    }

    /// <summary>
    /// Hands the opponent HUD back to whatever state it had before the tutorial started. Called on
    /// every way out of the lesson, including the aborts, so no match inherits a hidden scoreboard.
    /// </summary>
    public void RestoreTutorialOpponentHud()
    {
        if (!_opponentHudHidden) return;

        _opponentHudHidden = false;

        var cluster = GetOpponentHudCluster();
        if (cluster == null) return;

        cluster.gameObject.SetActive(_opponentHudWasActive);
    }

    private RectTransform GetOpponentHudCluster()
    {
        if (player2 == null) return null;

        var boardView = player2.GetComponent<PlayerBoardView>();
        return boardView != null ? boardView.HudCluster : null;
    }

    public bool IsGameOver()
    {
        return _isGameOver;
    }

    /// <summary>True only while this match was booted by the transient tutorial flag.</summary>
    public bool IsTutorialMode()
    {
        return _isTutorialMode;
    }

    /// <summary>True only while this match was booted by the transient local-PvP flag.</summary>
    public bool IsLocalPvP()
    {
        return _isLocalPvP;
    }

    public IPlayer GetOtherPlayer(IPlayer player)
    {
        // Identity, not type: a human P2 is not a MachinePlayer, and the type test answered with P2
        // itself, so P2's orbs hit P2's own board. In PvE both directions map exactly as before
        // (Player -> P2, MachinePlayer -> Player1).
        return ReferenceEquals(player, Player1) ? player2.GetPlayer() : Player1;
    }
}

public interface IGameManager
{
    void ShowMessage(string message);
    void HideMessage();
    PlayableDirector GetDirectorOpening();
    string GetMusic();
    IPlayer GetFirstPlayer();
    bool IsGameOver();
    bool IsTutorialMode();
    bool IsLocalPvP();
    IPlayer GetOtherPlayer(IPlayer player);
}