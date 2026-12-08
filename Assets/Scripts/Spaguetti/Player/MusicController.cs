using Infra.UnityAudio;
using UnityEngine;

/// <summary>
/// Legacy façade kept for the existing call sites (design D4). It is the single registered
/// <see cref="IMusicController"/> and owns the duplicate guard and <c>DontDestroyOnLoad</c>.
/// All playback is delegated to <see cref="UnityAudioPlayback"/>; this class holds no audio state.
/// </summary>
public class MusicController : MonoBehaviour, IMusicController
{
    [SerializeField] private UnityAudioPlayback playback;

    private void Awake()
    {
        if (FindObjectsOfType<MusicController>().Length > 1)
        {
            Destroy(gameObject);
            return;
        }

        if (playback == null) playback = GetComponent<UnityAudioPlayback>();

        if (ServiceLocator.Instance.RegisterService<IMusicController>(this))
        {
            DontDestroyOnLoad(gameObject);
        }
    }

    public void PlayMusic(string musicName)
    {
        if (playback != null) playback.PlayMusic(musicName);
    }

    public void PlaySfx(string sfName)
    {
        if (playback != null) playback.PlaySfx(sfName);
    }

    public void StopMusic()
    {
        if (playback != null) playback.StopMusic();
    }
}

public interface IMusicController
{
    void PlayMusic(string musicName);
    void PlaySfx(string sfName);
    void StopMusic();
}
