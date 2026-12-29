using DG.Tweening;
using UnityEngine;

public class FreezePlayerMono : MonoBehaviour
{
    private const float FadeInSeconds = 0.2f;
    private const float FadeOutSeconds = 0.25f;
    private const float PulseAmount = 0.02f;
    private const float PulseHalfSeconds = 0.9f;
    private const float ShimmerOpacity = 0.9f;

    [SerializeField] private GameObject zone;
    [SerializeField] private Sprite freezeSprite;
    [SerializeField] private Sprite[] shimmerFrames = System.Array.Empty<Sprite>();
    [SerializeField] private float shimmerFps = 10f;

    private sealed class ZoneView
    {
        public GameObject Root;
        public SpriteRenderer Base;
        public SpriteRenderer Shimmer;
        public Sprite[] Frames;
        public Tween Fade;
        public Tween Pulse;
        public float Alpha;
        public float Clock;
        public int Frame;
    }

    private ZoneView _view;
    private ZoneView _fading;

    public void Freeze()
    {
        if (zone == null || freezeSprite == null) return;
        UnfreezeImmediate();

        // The zone is a child of its board: after the P2 flip its up axis is the board's,
        // so the overlay must inherit the rotation or it renders upside down.
        // Uniform scale only: the sprite is authored at its displayed aspect (410x1024 px at
        // 100 PPU = 4.10 x 10.24 world, the zone rect). The zone's x factor (0.4) was the old
        // squash and is never copied, so the overlay is never stretched on any axis.
        float uniform = Mathf.Abs(zone.transform.lossyScale.y);
        if (uniform <= 0f) uniform = 1f;
        var root = new GameObject("FreezeZone");
        root.transform.position = zone.transform.position;
        root.transform.rotation = zone.transform.rotation;
        root.transform.localScale = new Vector3(uniform, uniform, 1f);

        var view = new ZoneView { Root = root, Alpha = 0f };
        view.Base = root.AddComponent<SpriteRenderer>();
        view.Base.sortingOrder = 100;
        view.Base.sprite = freezeSprite;

        Sprite[] frames = shimmerFrames;
        Sprite first = frames != null && frames.Length >= 2 ? frames[0] : null;
        if (first != null)
        {
            for (int i = 1; i < frames.Length; i++)
            {
                if (frames[i] == null)
                {
                    first = null;
                    break;
                }
            }
        }

        if (first != null)
        {
            // Shimmer cells share the master aspect (205x512 = exact half of 410x1024), so a
            // single uniform factor maps the cell onto the same displayed rect (x2 here):
            // one scale for both axes, never a per-axis ratio.
            Vector2 baseSize = freezeSprite.bounds.size;
            Vector2 frameSize = first.bounds.size;
            float fit = frameSize.y > 0f ? baseSize.y / frameSize.y : 1f;
            var shimmerGo = new GameObject("Shimmer");
            shimmerGo.transform.SetParent(root.transform, false);
            shimmerGo.transform.localScale = new Vector3(fit, fit, 1f);
            view.Shimmer = shimmerGo.AddComponent<SpriteRenderer>();
            view.Shimmer.sortingOrder = 101;
            view.Shimmer.sprite = first;
            view.Frames = frames;
        }

        ApplyAlpha(view, 0f);
        _view = view;

        view.Fade = DOTween.To(() => view.Alpha, a => ApplyAlpha(view, a), 1f, FadeInSeconds)
            .SetEase(Ease.OutQuad)
            .SetUpdate(true)
            .SetLink(root);
        view.Pulse = root.transform.DOScale(root.transform.localScale * (1f + PulseAmount), PulseHalfSeconds)
            .SetLoops(-1, LoopType.Yoyo)
            .SetEase(Ease.InOutSine)
            .SetUpdate(true)
            .SetLink(root);
    }

    public void Unfreeze()
    {
        ZoneView view = _view;
        if (view == null) return;
        _view = null;
        _fading = view;
        KillTweens(view);

        GameObject root = view.Root;
        view.Fade = DOTween.To(() => view.Alpha, a => ApplyAlpha(view, a), 0f, FadeOutSeconds)
            .SetEase(Ease.InQuad)
            .SetUpdate(true)
            .SetLink(root)
            .OnComplete(() =>
            {
                view.Fade = null;
                if (ReferenceEquals(_fading, view)) _fading = null;
                if (root != null) Destroy(root);
            });
    }

    private void Update()
    {
        ZoneView view = _view;
        if (view == null || view.Shimmer == null) return;

        view.Clock += Time.unscaledDeltaTime;
        float step = 1f / Mathf.Max(1f, shimmerFps);
        if (view.Clock < step) return;

        int count = view.Frames.Length;
        do
        {
            view.Clock -= step;
            view.Frame++;
            if (view.Frame >= count) view.Frame = 0;
        } while (view.Clock >= step);
        view.Shimmer.sprite = view.Frames[view.Frame];
    }

    private void OnDestroy()
    {
        UnfreezeImmediate();
    }

    private void UnfreezeImmediate()
    {
        DestroyView(_view);
        _view = null;
        DestroyView(_fading);
        _fading = null;
    }

    private void DestroyView(ZoneView view)
    {
        if (view == null) return;
        KillTweens(view);
        if (view.Root != null) Destroy(view.Root);
    }

    private static void KillTweens(ZoneView view)
    {
        if (view.Pulse != null)
        {
            view.Pulse.Kill();
            view.Pulse = null;
        }

        if (view.Fade != null)
        {
            view.Fade.Kill();
            view.Fade = null;
        }
    }

    private static void ApplyAlpha(ZoneView view, float alpha)
    {
        view.Alpha = alpha;
        view.Base.color = new Color(1f, 1f, 1f, alpha);
        if (view.Shimmer != null) view.Shimmer.color = new Color(1f, 1f, 1f, alpha * ShimmerOpacity);
    }
}
