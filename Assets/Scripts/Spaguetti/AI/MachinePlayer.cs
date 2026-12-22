using System.Collections.Generic;
using App.UseCase.GameConfiguration;
using Commander;
using Spaguetti.Game;
using UnityEngine;

internal class MachinePlayer : IPlayer, IMediatorBalance, IMediatorBallZone
{
    private readonly OtherPlayer _otherPlayer;
    private readonly FreezePlayerMono _freezePlayerMono;
    private readonly IBalance _balance;
    private readonly IBallZone _ballZone;

    private bool _isGameOver;
    private GameOverCause _lastGameOverCause = GameOverCause.Unknown;
    private IGameManager _gameManager;
    private int _coins;
    private IAiMachine _aiMachine;
    private readonly CommandQueue _commandQueue;
    private int _countOfPoints;
    private IReadOnlyList<PowerUpData> _poweups;
    
    private bool _readyToPlay;

    public MachinePlayer(OtherPlayer otherPlayer, IGameManager gameManager, FreezePlayerMono freezePlayerMono,
        int randomToUsePowerUp, float difficulty, float cadenceSeconds)
    {
        _otherPlayer = otherPlayer;
        _freezePlayerMono = freezePlayerMono;
        _balance = otherPlayer.Balance;
        _ballZone = otherPlayer.BallZone;
        Id = "Machine";
        _aiMachine = new AiMachine(this, gameManager, randomToUsePowerUp, difficulty, cadenceSeconds);
        _commandQueue = new CommandQueue();
        //configure the onGetPoint From IA
        _balance.OnGetPoints += OnGetPoints;
    }


    private void OnGetPoints()
    {
        _countOfPoints++;
        if (_countOfPoints < ServiceLocator.Instance.GetService<IGameConfigurationUseCase>().GetConfig()
                .how_much_match_to_get_power_up || !_ballZone.CanCreatePowerUp()) return;
        _countOfPoints = 0;
        ServiceLocator.Instance.GetService<IMusicController>().PlaySfx("sfx_powerup_spawn");
        _ballZone.CreatePowerUp();
    }

    public string Id { get; }

    public void AddCommand(ICommand command)
    {
        _commandQueue.AddCommand(command);
    }

    public bool IsBusy()
    {
        // Same meaning as the human players: a command is in flight. The controls flag still
        // counts, so a frozen board never reports itself free.
        return _commandQueue.IsBusy() || !_aiMachine.CanPlay();
    }

    public void ClearCommands()
    {
        _commandQueue.ClearCommands();
        // Emptying the queue is not the same as ending the match: an ice ball used to kill the
        // cycle here and nothing ever restarted it, so the rival went silent for the rest of the
        // game. Suspending keeps the state and the freeze's EnableControls resumes it.
        _aiMachine.Suspend();
    }

    public void EnableControls()
    {
        _balance.EnableControls();
        _ballZone.EnableControls();
        _aiMachine.SetCanPlay(true);
    }

    public void ConsumePowerUp(string prefabID)
    {
        Debug.Log($"[Machine] Ia dont consume!");
    }

    public IReadOnlyList<PowerUpData> GetPowerUps()
    {
        return _poweups;
    }

    public void ReadyToPlay()
    {
        _readyToPlay = true;
    }

    public bool IsReadyToPlay()
    {
        return _readyToPlay;
    }

    public void Configure(IGameManager gameManager, IReadOnlyList<PowerUpData> powerUps)
    {
        _gameManager = gameManager;
        _aiMachine.StartAI();
        _poweups = powerUps;
    }

    public int GetCoins()
    {
        return _coins;
    }

    public bool IsGameOver()
    {
        return _isGameOver;
    }

    public void DisableControls()
    {
        _balance.DisableControls();
        _ballZone.DisableControls();
        _aiMachine.SetCanPlay(false);
    }

    public void ConfigureBallZone(IReadOnlyList<PowerUpData> powerUps)
    {
        //Debug.Log("ConfigureBallZone");
        _balance.Configure(this);
        _ballZone.Configure(this, _gameManager, powerUps);
    }

    public void AddPoints(int points)
    {
        _coins += points;
        var scoreText = _otherPlayer.ScoreText;
        if (scoreText != null)
        {
            scoreText.text = $"{_coins}";
        }
        else
        {
            Debug.LogWarning($"[MachinePlayer] ScoreText is not wired; P2 points are {_coins}.");
        }
    }

    public GameOverCause LastGameOverCause => _lastGameOverCause;

    public void GameOver()
    {
        _isGameOver = true;
        _aiMachine.NotifyGameOver();
    }

    public void GameOver(GameOverCause cause)
    {
        if (cause != GameOverCause.Unknown) _lastGameOverCause = cause;
        _isGameOver = true;
        _aiMachine.NotifyGameOver();
    }

    public IBalance GetBalance()
    {
        return _balance;
    }

    public IBallZone GetBallZone()
    {
        return _ballZone;
    }

    public IGameManager GetGameManager()
    {
        return _gameManager;
    }

    public IPlayer GetPlayer()
    {
        return this;
    }


    public void FreezeGame(bool isFreeze)
    {
        if (isFreeze)
        {
            _freezePlayerMono.Freeze();
        }
        else
        {
            _freezePlayerMono.Unfreeze();
        }
    }
}