using System;
using Cysharp.Threading.Tasks;
using DG.Tweening;
using TMPro;
using UnityEngine;
using UnityEngine.SceneManagement;
using UnityEngine.UI;

namespace Presentation.UI
{
    /// <summary>
    /// Horizontal local-PvP result screen. Marks the winner (glow, crown, badge and the loser veil),
    /// plays a short staged reveal once the splash is gone (cards slide in, VS pops, the winner beat
    /// lands), guards Continue for a beat so a reflex tap cannot skip the result, and returns to the
    /// track on Continue without crediting coins or XP.
    /// </summary>
    public class PvPResultScreen : MonoBehaviour
    {
        // Reveal timeline after the splash: cards slide in (0.45 s), the VS pop and the winner beat
        // land inside 1.05 s, then a 0.35 s guard holds Continue dead. Continue is armed at
        // 1.40 s post-splash (~2.90 s from load: 1.5 s splash + 1.05 s reveal + 0.35 s guard).
        private const float RevealSeconds = 1.05f;
        private const float ContinueGuardSeconds = 0.35f;

        [SerializeField] private Button continueButton;
        [SerializeField] private GameObject winnerLeft, winnerRight;
        [SerializeField] private TMP_Text nameLeft, scoreLeft, scoreRight;
        private bool _isNavigating;
        private CanvasGroup _winnerGroup;

        // Reveal state (runtime only, never serialized): the running sequence, the tracked nodes
        // with their captured originals, aliases for the winner/loser cards and the final scores.
        private Sequence _reveal;
        private RevealTarget[] _revealTargets;
        private RevealTarget _leftCard, _rightCard, _vsBurst, _headline, _glow, _crown, _dim, _badge;
        private RevealTarget _winnerCard, _loserCard;
        private string _scoreLeftFinal, _scoreRightFinal;

        /// <summary>
        /// One animated node of the reveal: the exact state captured before the sequence starts
        /// plus the runtime CanvasGroup used to fade it. Restore() puts back the captured
        /// anchoredPosition, localScale and localRotation and forces alpha back to 1, so the final
        /// frame equals the authored static screen (no residual offset, rotation, scale or fade).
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

        private void Awake()
        {
            Screen.orientation = ScreenOrientation.LandscapeLeft; // idempotent: GameManager flipped it under the splash
            continueButton.onClick.AddListener(OnContinue);
            // Continue stays dead until the reveal and its guard finish: the result must register
            // before it can be skipped (the scene keeps interactable 1; only Awake turns it off).
            continueButton.interactable = false;
            var storage = ServiceLocator.Instance.GetService<IStorageData>();
            var winner = storage.LoadDataGlobal(GlobalData.PvPWinner);
            storage.SaveDataGlobal(GlobalData.PvPWinner, string.Empty);
            var leftWins = winner != "2";
            winnerLeft.SetActive(leftWins);
            winnerRight.SetActive(!leftWins);
            _winnerGroup = ArmWinnerGroup(leftWins ? winnerLeft : winnerRight);
            ApplyScore(scoreLeft, storage, GlobalData.PvPScoreLeft);
            ApplyScore(scoreRight, storage, GlobalData.PvPScoreRight);
            var session = ServiceLocator.Instance.GetService<IPlayerSessionService>().GetPlayerSessionData();
            if (!string.IsNullOrWhiteSpace(session?.playerName)) nameLeft.text = session.playerName;
            SetupReveal(leftWins);
        }

        /// <summary>
        /// Adds a runtime CanvasGroup to the active winner block (glow, crown, badge and the loser
        /// veil) and starts it transparent. The loser block is never touched, so its own controls
        /// stay as authored.
        /// </summary>
        private static CanvasGroup ArmWinnerGroup(GameObject winner)
        {
            if (winner == null) return null;
            var group = winner.GetComponent<CanvasGroup>();
            if (group == null) group = winner.AddComponent<CanvasGroup>();
            group.alpha = 0f;
            return group;
        }

        private void Start()
        {
            // The screen loads behind the opaque splash started by GameManager: lift it now that
            // Awake has already written the winner and scores, so the result is never hidden, then
            // play the reveal and arm Continue.
            RevealAsync().Forget();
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
        /// renamed node returns null so its tweens are skipped and the screen still arms.
        /// </summary>
        private static RevealTarget Track(Transform parent, string name)
        {
            if (parent == null) return null;
            var rt = parent.Find(name) as RectTransform;
            if (rt == null) return null;
            return new RevealTarget(rt, GroupFor(rt));
        }

        /// <summary>
        /// Snapshots the reveal nodes and hides them (alpha 0) before the splash lifts. Everything
        /// is looked up from the serialized references (continueButton's canvas, the active winner
        /// block): no scene YAML and no serialized field changes. Left/right are symmetric; the
        /// winner side gets Glow/Crown/Badge and the other side's Dim veil.
        /// </summary>
        private void SetupReveal(bool leftWins)
        {
            var canvas = continueButton != null ? continueButton.transform.parent : null;
            _leftCard = Track(canvas, "LeftCard");
            _rightCard = Track(canvas, "RightCard");
            _vsBurst = Track(canvas, "VsBurst");
            _headline = Track(canvas, "TitlePlate/TitleText");
            var winner = leftWins ? winnerLeft : winnerRight;
            var winnerRoot = winner != null ? winner.transform : null;
            var side = leftWins ? "Left" : "Right";
            var other = leftWins ? "Right" : "Left";
            _glow = Track(winnerRoot, "Glow" + side);
            _crown = Track(winnerRoot, "Crown" + side);
            _dim = Track(winnerRoot, "Dim" + other);
            _badge = Track(winnerRoot, "Badge" + side);
            _winnerCard = leftWins ? _leftCard : _rightCard;
            _loserCard = leftWins ? _rightCard : _leftCard;
            _scoreLeftFinal = scoreLeft != null ? scoreLeft.text : null;
            _scoreRightFinal = scoreRight != null ? scoreRight.text : null;

            var all = new[] { _leftCard, _rightCard, _vsBurst, _headline, _glow, _crown, _dim, _badge };
            _revealTargets = Array.FindAll(all, target => target != null);
            for (var i = 0; i < _revealTargets.Length; i++)
            {
                if (_revealTargets[i].group != null) _revealTargets[i].group.alpha = 0f;
            }
        }

        /// <summary>
        /// Splash out -> reveal (1.05 s) -> guard (0.35 s) -> Continue armed. Every beat is timed
        /// with UniTask delays on unscaled time, never with the tween completion: a killed or
        /// failed tween, a missing transition service or a thrown HideSplashScreen can never
        /// deadlock Continue. Leaving the scene cancels the waits through the destroy token.
        /// </summary>
        private async UniTaskVoid RevealAsync()
        {
            var token = this.GetCancellationTokenOnDestroy();
            try
            {
                try
                {
                    var transition = ServiceLocator.Instance.GetService<ITransitionService>();
                    if (transition != null) await transition.HideSplashScreen();
                }
                catch (Exception exception)
                {
                    // A failing transition must not swallow the result: warn and keep revealing.
                    Debug.LogWarning($"[PvPResultScreen] HideSplashScreen failed: {exception}", this);
                }

                if (_winnerGroup != null) _winnerGroup.alpha = 1f;
                PlayReveal();
                await UniTask.Delay(TimeSpan.FromSeconds(RevealSeconds + ContinueGuardSeconds),
                    DelayType.UnscaledDeltaTime, cancellationToken: token);
                Finish();
                if (continueButton != null) continueButton.interactable = true;
            }
            catch (OperationCanceledException)
            {
                // The screen is being unloaded: nothing left to arm.
            }
            catch (Exception exception)
            {
                // Last-resort fallback: whatever broke, restore and open Continue anyway.
                Debug.LogWarning($"[PvPResultScreen] reveal failed, arming Continue anyway: {exception}", this);
                Finish();
                if (continueButton != null) continueButton.interactable = true;
            }
        }

        /// <summary>
        /// Builds the reveal sequence on the tracked nodes. Cards slide in from their sides with
        /// fade; scores count up; the VS burst pops and straightens; then the winner beat lands
        /// (card pop, glow/veil/crown/badge, headline stamp) while the loser card dips and comes
        /// back. The last tween ends at 1.05 s. Unscaled, linked to this object so scene unload
        /// kills it; OnComplete and the arm timer both call the idempotent Finish.
        /// </summary>
        private void PlayReveal()
        {
            try
            {
                if (_revealTargets == null || _revealTargets.Length == 0)
                {
                    Finish();
                    return;
                }

                // Initial states are applied synchronously in the same frame the reveal starts, so
                // the tweens below start from these values (offsets from the captured originals,
                // never hardcoded final positions). Alphas were zeroed in SetupReveal.
                if (_leftCard != null) _leftCard.rt.anchoredPosition = _leftCard.pos + new Vector2(-360f, 0f);
                if (_rightCard != null) _rightCard.rt.anchoredPosition = _rightCard.pos + new Vector2(360f, 0f);
                if (_vsBurst != null)
                {
                    _vsBurst.rt.localScale = _vsBurst.scale * 0.72f;
                    _vsBurst.rt.localRotation = Quaternion.Euler(0f, 0f, -12f);
                }

                if (_headline != null) _headline.rt.localScale = _headline.scale * 1.35f;
                if (_badge != null) _badge.rt.localScale = _badge.scale * 1.3f;
                if (_crown != null) _crown.rt.anchoredPosition = _crown.pos + new Vector2(0f, 90f);

                var sequence = DOTween.Sequence().SetUpdate(true).SetLink(gameObject);
                _reveal = sequence;

                if (_leftCard != null)
                {
                    sequence.Insert(0f, _leftCard.rt.DOAnchorPos(_leftCard.pos, 0.45f).SetEase(Ease.OutCubic));
                    if (_leftCard.group != null)
                        sequence.Insert(0f, _leftCard.group.DOFade(1f, 0.24f).SetEase(Ease.OutQuad));
                }

                if (_rightCard != null)
                {
                    sequence.Insert(0f, _rightCard.rt.DOAnchorPos(_rightCard.pos, 0.45f).SetEase(Ease.OutCubic));
                    if (_rightCard.group != null)
                        sequence.Insert(0f, _rightCard.group.DOFade(1f, 0.24f).SetEase(Ease.OutQuad));
                }

                AddCountUp(sequence, scoreLeft, _scoreLeftFinal);
                AddCountUp(sequence, scoreRight, _scoreRightFinal);

                if (_vsBurst != null)
                {
                    sequence.Insert(0.38f, _vsBurst.rt.DOScale(_vsBurst.scale * 1.14f, 0.22f).SetEase(Ease.OutCubic));
                    sequence.Insert(0.38f,
                        _vsBurst.rt.DOLocalRotateQuaternion(_vsBurst.rot, 0.22f).SetEase(Ease.OutCubic));
                    if (_vsBurst.group != null)
                        sequence.Insert(0.38f, _vsBurst.group.DOFade(1f, 0.12f).SetEase(Ease.OutQuad));
                    sequence.Insert(0.60f, _vsBurst.rt.DOScale(_vsBurst.scale, 0.12f).SetEase(Ease.InOutSine)
                        .From(_vsBurst.scale * 1.14f, false));
                }

                if (_glow != null && _glow.group != null)
                    sequence.Insert(0.58f, _glow.group.DOFade(1f, 0.30f).SetEase(Ease.OutQuad));
                if (_dim != null && _dim.group != null)
                    sequence.Insert(0.61f, _dim.group.DOFade(1f, 0.30f).SetEase(Ease.OutQuad));

                if (_badge != null)
                {
                    if (_badge.group != null)
                        sequence.Insert(0.58f, _badge.group.DOFade(1f, 0.12f).SetEase(Ease.OutQuad));
                    sequence.Insert(0.58f, _badge.rt.DOScale(_badge.scale, 0.18f).SetEase(Ease.OutBack));
                }

                if (_headline != null)
                {
                    if (_headline.group != null)
                        sequence.Insert(0.58f, _headline.group.DOFade(1f, 0.16f).SetEase(Ease.OutQuad));
                    sequence.Insert(0.58f, _headline.rt.DOScale(_headline.scale, 0.18f).SetEase(Ease.OutBack));
                }

                if (_crown != null)
                {
                    if (_crown.group != null)
                        sequence.Insert(0.58f, _crown.group.DOFade(1f, 0.16f).SetEase(Ease.OutQuad));
                    sequence.Insert(0.58f, _crown.rt.DOAnchorPos(_crown.pos, 0.38f).SetEase(Ease.OutBack, 1.6f));
                }

                if (_winnerCard != null)
                {
                    sequence.Insert(0.58f,
                        _winnerCard.rt.DOScale(_winnerCard.scale * 1.05f, 0.15f).SetEase(Ease.OutQuad));
                    sequence.Insert(0.73f, _winnerCard.rt.DOScale(_winnerCard.scale, 0.19f).SetEase(Ease.OutBack)
                        .From(_winnerCard.scale * 1.05f, false));
                }

                if (_loserCard != null)
                {
                    sequence.Insert(0.58f,
                        _loserCard.rt.DOScale(_loserCard.scale * 0.97f, 0.25f).SetEase(Ease.OutQuad));
                    sequence.Insert(0.88f, _loserCard.rt.DOScale(_loserCard.scale, 0.17f).SetEase(Ease.InOutSine)
                        .From(_loserCard.scale * 0.97f, false));
                    if (_loserCard.group != null)
                    {
                        sequence.Insert(0.58f,
                            _loserCard.group.DOFade(0.9f, 0.25f).SetEase(Ease.OutQuad).From(1f, false));
                        sequence.Insert(0.88f,
                            _loserCard.group.DOFade(1f, 0.17f).SetEase(Ease.InOutSine).From(0.9f, false));
                    }
                }

                sequence.OnComplete(Finish);
            }
            catch (Exception exception)
            {
                Debug.LogWarning($"[PvPResultScreen] reveal failed: {exception}", this);
                Finish();
            }
        }

        /// <summary>
        /// Adds the integer count-up for a numeric score label (0.14-0.60 s) when it parses and is
        /// positive; the label starts at "0" so the final value never flashes before the count.
        /// Finish restores the final text.
        /// </summary>
        private static void AddCountUp(Sequence sequence, TMP_Text label, string finalText)
        {
            if (label == null || string.IsNullOrEmpty(finalText)) return;
            if (!int.TryParse(finalText, out var value) || value <= 0) return;
            label.text = "0";
            sequence.Insert(0.14f, DOTween.To(() => 0, v =>
            {
                if (label != null) label.text = v.ToString();
            }, value, 0.46f).SetEase(Ease.OutCubic));
        }

        /// <summary>
        /// Ends the running reveal (if any) and restores every tracked node to its captured
        /// transform, the winner block and node alphas to 1 and the score labels to their final
        /// text. Idempotent: called from OnComplete, from the arm timer expiry and from the catch.
        /// </summary>
        private void Finish()
        {
            if (_reveal != null)
            {
                _reveal.Kill(false);
                _reveal = null;
            }

            if (_winnerGroup != null) _winnerGroup.alpha = 1f;
            if (_revealTargets != null)
            {
                for (var i = 0; i < _revealTargets.Length; i++) _revealTargets[i].Restore();
            }

            if (scoreLeft != null && _scoreLeftFinal != null) scoreLeft.text = _scoreLeftFinal;
            if (scoreRight != null && _scoreRightFinal != null) scoreRight.text = _scoreRightFinal;
        }

        private static void ApplyScore(TMP_Text label, IStorageData storage, GlobalData key)
        {
            var raw = storage.LoadDataGlobal(key);
            storage.SaveDataGlobal(key, string.Empty);
            if (int.TryParse(raw, out var value)) label.text = value.ToString();
        }

        private void OnContinue()
        {
            if (_isNavigating) return;
            if (continueButton != null && !continueButton.interactable) return;
            _isNavigating = true;
            Screen.orientation = ScreenOrientation.Portrait;
            ServiceLocator.Instance.GetService<ITransitionService>()
                .ShowSplashScreen(() => SceneManager.LoadScene("BallPass"));
        }
    }
}
