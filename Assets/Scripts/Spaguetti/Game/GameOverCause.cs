namespace Spaguetti.Game
{
    /// <summary>Why the balance ended a player's match; presentation uses it to pick a result beat.</summary>
    public enum GameOverCause
    {
        Unknown = 0,
        Imbalance = 1,
        Overflow = 2,
        Objective = 3
    }
}
