using UnityEngine;

namespace Bootstrap
{
    /// <summary>
    /// Locks the app to portrait before any scene loads, so the cold start and every scene that
    /// does not ask for landscape stay upright. Horizontal screens (PvPPowerUps, PvPResult) still
    /// take LandscapeLeft on entry and restore Portrait on exit.
    /// </summary>
    public static class ScreenOrientationLock
    {
        [RuntimeInitializeOnLoadMethod(RuntimeInitializeLoadType.BeforeSceneLoad)]
        static void LockPortrait()
        {
            // Unity has no Screen.autoRotate: turning off every autorotate flag is the equivalent.
            Screen.autorotateToPortrait = false;
            Screen.autorotateToPortraitUpsideDown = false;
            Screen.autorotateToLandscapeLeft = false;
            Screen.autorotateToLandscapeRight = false;
            Screen.orientation = ScreenOrientation.Portrait;
            Debug.Log("[Boot] portrait orientation lock applied");
        }
    }
}
