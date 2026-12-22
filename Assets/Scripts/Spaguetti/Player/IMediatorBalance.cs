using Spaguetti.Game;

public interface IMediatorBalance
{
    void AddPoints(int points);
    void GameOver();
    void GameOver(GameOverCause cause);
    IPlayer GetPlayer();
    int GetCoins();
}
