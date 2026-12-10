using System;
using System.Collections.Generic;
using System.Threading;
using Bootstrap;
using Cysharp.Threading.Tasks;
using UnityEngine;
using UnityEngine.SceneManagement;

namespace Infra.UnityAudio
{
    /// <summary>
    /// Gives every shipped scene its own track, so no route is silent (design §Catálogo / D4 follow-up).
    /// The table is the single place a scene-to-track decision exists: the router listens to
    /// <see cref="SceneManager.sceneLoaded"/> and never needs a call site per scene.
    /// </summary>
    /// <remarks>
    /// Two hard rules shape this class:
    /// <list type="bullet">
    /// <item>
    /// <b>Whitelist, not guessing.</b> A scene that is not in <see cref="SceneMusic"/> (every
    /// <c>Dev/*</c> harness and the effect-pack demo scenes) keeps whatever is already playing.
    /// "Do not force anything" is expressed as "not mapped", so adding a Dev scene costs no code.
    /// </item>
    /// <item>
    /// <b>Never cut a one-shot.</b> <c>music_win</c> and <c>music_lose</c> are non-looping stingers and
    /// the player can reach <c>BallPass</c> while one is still sounding. The router asks
    /// <see cref="AudioCatalog.IsLooping"/> through <see cref="UnityAudioPlayback"/>: while a
    /// non-looping catalog clip is in flight it waits for the clip to end and only then applies the
    /// scene track. Skipping was the alternative; waiting keeps the scene from ending up silent.
    /// </item>
    /// </list>
    /// It is installed on its own persistent host by <see cref="AudioSceneBootstrap"/>, so it also
    /// works when a scene is played directly in the editor, not only through the Login boot.
    /// <see cref="PlayMusic"/> already early-returns on the same clip, so re-asserting the current
    /// track is free.
    /// </remarks>
    [DisallowMultipleComponent]
    public sealed class MusicSceneRouter : MonoBehaviour
    {
        /// <summary>Scene name -> catalog music id. An explicit table on purpose (see remarks).</summary>
        private static readonly Dictionary<string, string> SceneMusic =
            new Dictionary<string, string>(StringComparer.Ordinal)
            {
                { "Login", AudioCatalog.MusicMenu },
                { "MainMenu", AudioCatalog.MusicMenu },
                { "BallPass", AudioCatalog.MusicPass },
                { "Matching", AudioCatalog.MusicMatching },
                { "Lobby", AudioCatalog.MusicMatching },
                { "Game", AudioCatalog.MusicGame },
                { "PvPPowerUps", AudioCatalog.MusicMatching }
            };

        public static MusicSceneRouter Instance { get; private set; }

        private UnityAudioPlayback _playback;

        // The in-flight apply. A new scene load cancels it so two routes can never fight over the source.
        private CancellationTokenSource _pendingApply;

        private void Awake()
        {
            // Persistent singleton: a second copy (a scene that also ships the Music prefab) only
            // removes its own component and never touches the delegate list.
            if (Instance != null && Instance != this)
            {
                Destroy(this);
                return;
            }

            Instance = this;
            SceneManager.sceneLoaded += HandleSceneLoaded;

            // The bootstrap runs after the first scene is loaded, so its sceneLoaded already fired.
            ApplyFor(SceneManager.GetActiveScene());
        }

        private void OnDestroy()
        {
            SceneManager.sceneLoaded -= HandleSceneLoaded;
            CancelPending();
            if (Instance == this) Instance = null;
        }

        private void HandleSceneLoaded(Scene scene, LoadSceneMode mode) => ApplyFor(scene);

        private void ApplyFor(Scene scene)
        {
            if (!SceneMusic.TryGetValue(scene.name, out var musicId)) return;
            Schedule(musicId);
        }

        private void Schedule(string musicId)
        {
            // A scene with no Music prefab has no controller: accepted silent degradation (design D9).
            if (!ServiceLocator.Instance.TryGetService<IMusicController>(out var music) || music == null) return;

            CancelPending();
            var cts = new CancellationTokenSource();
            _pendingApply = cts;
            RunAsync(musicId, music, cts).Forget();
        }

        private async UniTaskVoid RunAsync(string musicId, IMusicController music, CancellationTokenSource cts)
        {
            try
            {
                // One frame of slack: the scene's own Start()/Configure() may still decide this
                // scene's track (GameManager stops the music; Login and MainMenu start theirs after
                // their intro). Let the authored decision land, then fill whatever gap is left.
                await UniTask.NextFrame(cts.Token);

                var playback = ResolvePlayback();
                if (playback != null && IsOneShotInFlight(playback))
                {
                    // Same object for the whole wait: no per-frame lookup, only a cheap isPlaying read.
                    await UniTask.WaitUntil(() => !IsOneShotInFlight(playback), cancellationToken: cts.Token);
                }

                if (music != null) music.PlayMusic(musicId);
            }
            catch (OperationCanceledException)
            {
                // Superseded by a newer load, or the router is being torn down: nothing to apply.
            }
            finally
            {
                if (ReferenceEquals(_pendingApply, cts)) _pendingApply = null;
                cts.Dispose();
            }
        }

        private void CancelPending()
        {
            var pending = _pendingApply;
            if (pending == null) return;

            // Disposal belongs to RunAsync's finally, which always runs on cancellation.
            _pendingApply = null;
            pending.Cancel();
        }

        private UnityAudioPlayback ResolvePlayback()
        {
            if (_playback != null) return _playback;

            // Once per scene load at most, never per frame: the Music prefab may live in the scene.
            _playback = FindFirstObjectByType<UnityAudioPlayback>();
            return _playback;
        }

        /// <summary>
        /// True while a non-looping catalog track is sounding. Classification goes through the catalog
        /// instead of string comparisons, and an unlisted (legacy) clip stays interruptible so the
        /// pre-catalog behaviour is preserved.
        /// </summary>
        private static bool IsOneShotInFlight(UnityAudioPlayback playback)
        {
            if (playback == null || !playback.IsMusicPlaying) return false;

            var currentId = playback.CurrentMusicId;
            return AudioCatalog.IsKnown(currentId) && !AudioCatalog.IsLooping(currentId);
        }
    }
}
