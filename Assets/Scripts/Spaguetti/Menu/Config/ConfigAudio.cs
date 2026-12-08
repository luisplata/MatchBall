using Bootstrap;
using Infra.UnityAudio;
using UnityEngine;
using UnityEngine.UI;

public class ConfigAudio : MonoBehaviour
{
    private IConfigAudioMediator _mediator;
    [SerializeField] private Button muteButton;
    [SerializeField] private Button unmuteButton;
    [SerializeField] private Button closeButton;
    [SerializeField] private Slider volumeSlider;
    private bool _isMuted;
    private float _volume;
    private PlayerSessionDataCustom _player;

    public void Configure(IConfigAudioMediator mediator)
    {
        _mediator = mediator;

        // Played directly in MainMenu there is no session: stay silent instead of throwing (design D9).
        if (!ServiceLocator.Instance.TryGetService<IPlayerSessionService>(out var sessions)) return;
        _player = sessions.GetPlayerSessionData();
        if (_player == null) return;

        _isMuted = _player.isMute;
        _volume = _player.volume;

        muteButton.onClick.AddListener(ToggleMute);
        closeButton.onClick.AddListener(SaveData);
        volumeSlider.onValueChanged.AddListener(OnVolumeChanged);

        ChangeUiForMute();
        volumeSlider.SetValueWithoutNotify(_volume);

        // Re-apply once so the mixer matches the panel even if a scene load reset it.
        AudioSettingsApplier.Instance?.Apply(_volume, _isMuted);
    }

    private void ToggleMute()
    {
        _isMuted = !_isMuted;
        ChangeUiForMute();
        AudioSettingsApplier.Instance?.Apply(_volume, _isMuted);
        ResolveStore()?.SetMute(_isMuted);
    }

    private void OnVolumeChanged(float value)
    {
        _volume = value;
        // Same-frame change: the applier writes MasterVolume; the store debounces persistence.
        AudioSettingsApplier.Instance?.Apply(_volume, _isMuted);
        ResolveStore()?.SetVolume(_volume);
    }

    private void ChangeUiForMute()
    {
        if (_isMuted)
        {
            muteButton.gameObject.SetActive(false);
            unmuteButton.gameObject.SetActive(true);
        }
        else
        {
            muteButton.gameObject.SetActive(true);
            unmuteButton.gameObject.SetActive(false);
        }
    }

    public void SaveData()
    {
        AudioSettingsApplier.Instance?.Apply(_volume, _isMuted);

        var store = ResolveStore();
        if (store == null) return;

        store.SetVolume(_volume);
        store.SetMute(_isMuted);
        store.Flush();
    }

    private static AudioVolumeStore ResolveStore()
    {
        return ServiceLocator.Instance.TryGetService<AudioVolumeStore>(out var store) ? store : null;
    }
}
