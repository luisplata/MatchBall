using Bootstrap;
using UnityEngine;

public abstract class SfxController : MonoBehaviour
{
    [SerializeField] private string sfxName;

    protected void PlaySfx()
    {
        // A scene without the persistent Music prefab has no controller. That is accepted
        // degradation (design D9): stay silent, never throw from ServiceLocator.
        if (ServiceLocator.Instance.TryGetService<IMusicController>(out var music) && music != null)
            music.PlaySfx(sfxName);
    }
}
