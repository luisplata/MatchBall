using UnityEngine;
using UnityEngine.UI;

namespace Presentation.Game
{
    /// <summary>
    /// Runtime true-landscape reflow of the portrait Game scene for local PvP only.
    /// </summary>
    /// <remarks>
    /// Game.unity is authored 9:19 / 900x1900 for PvE. Local PvP plays landscape end to end
    /// (PvPPowerUps -> Game -> PvPResult), so GameManager calls <see cref="Apply"/> in Awake, under
    /// the still-opaque splash, only when the consumed GlobalData.LocalPvP flag was set. The numbers
    /// follow the landscape convention of PvPPowerUps / PvPResult (LetterBoxer 19:9, CanvasScaler
    /// 1900x900 match 0) and the preview 'pvp' state of the partida contract: edit mode, PvE and
    /// the tutorial never run this code, so the authored scene values stay untouched.
    /// </remarks>
    public sealed class LocalPvPLandscapeLayout : MonoBehaviour
    {
        // Landscape frame shared with PvPPowerUps / PvPResult.
        public const float AspectX = 19f;
        public const float AspectY = 9f;
        public const float ReferenceWidth = 1900f;
        public const float ReferenceHeight = 900f;

        // Visible world is 42.22 x 20 at ortho 10: each board sits centred in its half of the
        // frame, at world x -10.556 (P1, left, upright) and +10.556 (P2, right, flipped in place).
        public const float BoardCenterX = 10.556f;

        // HUD cluster blocks are anchored to the top edge of the scaled UI block (localScale K =
        // 0.022100804): a plate centre sits 102 px from the frame edge over its own board, and
        // 474.75 px either side of the frame centre. In the block's local units that is
        // 102 / K = 4615.2 and 474.75 / K = 21480.9. Player (2) starts at the top like P1 and
        // PlayerBoardView.ApplyOrientation mirrors it to the bottom edge (102 px margin).
        public const float HudBlockX = 21480.9f;
        public const float HudBlockY = 4615.2f;
        public const float StarBadgeY = -56f;
        public const float OrnamentY = 140f;

        // Approved 1920x1080 backdrop (ui_pvpresult_backdrop_01) covering the 1900x900 frame at
        // 16:9 inside the 19:9 frame (Image.preserveAspect fits the 1900x1068.75 rect).
        public const float BackdropWidth = 1900f;
        public const float BackdropHeight = 1068.75f;

        // MessagesUI panel is full-stretch inside the 900-high reference canvas:
        // 900 - 480 = 420 tall.
        public const float MessagesPanelHeightDelta = -480f;

        [Header("Frame")]
        [SerializeField] private LetterBoxer letterBoxer;
        [SerializeField] private CanvasScaler[] canvasScalers;

        [Header("Backdrop")]
        [SerializeField] private RectTransform backdropRect;
        [SerializeField] private Image backdropImage;
        [SerializeField] private Sprite pvpBackdrop;

        [Header("Match intro")]
        [SerializeField] private RectTransform introBackdropRect;
        [SerializeField] private Image introBackdropImage;

        [Header("HUD")]
        [SerializeField] private RectTransform player1Hud;
        [SerializeField] private RectTransform player2Hud;
        [SerializeField] private RectTransform starBadge;
        [SerializeField] private RectTransform ornament;

        [Header("Messages")]
        [SerializeField] private RectTransform messagesPanel;

        [Header("Boards")]
        [SerializeField] private Transform player1Root;
        [SerializeField] private Transform player2Root;
        [SerializeField] private PlayerBoardView player2BoardView;

        /// <summary>
        /// Applies the whole local-PvP landscape layout: frame, backdrops, HUD, message panel and
        /// board placement (P2 flipped in place after being centred). Missing references are
        /// reported with Debug.LogError and skipped so the rest of the layout still applies.
        /// </summary>
        public void Apply()
        {
            ApplyFrame();
            ApplyBackdrops();
            ApplyHud();
            ApplyMessages();
            PlaceBoards();
        }

        private void ApplyFrame()
        {
            if (letterBoxer != null)
            {
                letterBoxer.ApplyAspect(AspectX, AspectY);
            }
            else
            {
                Debug.LogError("[LocalPvPLandscapeLayout] letterBoxer is not wired; the camera keeps its authored 9:19 frame.", this);
            }

            if (canvasScalers == null || canvasScalers.Length == 0)
            {
                Debug.LogError("[LocalPvPLandscapeLayout] canvasScalers are not wired; the canvases keep 900x1900.", this);
            }
            else
            {
                var reference = new Vector2(ReferenceWidth, ReferenceHeight);
                for (var i = 0; i < canvasScalers.Length; i++)
                {
                    var scaler = canvasScalers[i];
                    if (scaler == null)
                    {
                        Debug.LogError($"[LocalPvPLandscapeLayout] canvasScalers[{i}] is null; that canvas keeps its authored reference resolution.", this);
                        continue;
                    }

                    scaler.referenceResolution = reference;
                }
            }

            // CanvasScalers only recompute in a canvas update. Force one now so the root canvas
            // already measures 1900x900 when PlayerBoardView mirrors P2's HUD cluster to the
            // opposite edge a few lines below (MirrorToOppositeEdge reads the canvas corners).
            Canvas.ForceUpdateCanvases();
        }

        private void ApplyBackdrops()
        {
            if (pvpBackdrop == null)
            {
                Debug.LogError("[LocalPvPLandscapeLayout] pvpBackdrop sprite is not wired; backdrops keep their portrait art.", this);
            }

            ApplyBackdrop(backdropRect, backdropImage, "bg");
            ApplyBackdrop(introBackdropRect, introBackdropImage, "MatchIntro backdrop");
        }

        private void ApplyBackdrop(RectTransform rect, Image image, string label)
        {
            if (rect == null)
            {
                Debug.LogError($"[LocalPvPLandscapeLayout] {label} rect is not wired; it keeps its portrait rect.", this);
            }
            else
            {
                rect.anchorMin = new Vector2(0.5f, 0.5f);
                rect.anchorMax = new Vector2(0.5f, 0.5f);
                rect.anchoredPosition = Vector2.zero;
                rect.sizeDelta = new Vector2(BackdropWidth, BackdropHeight);
            }

            if (image == null)
            {
                Debug.LogError($"[LocalPvPLandscapeLayout] {label} Image is not wired; it keeps its portrait sprite.", this);
                return;
            }

            if (pvpBackdrop != null) image.sprite = pvpBackdrop;
        }

        private void ApplyHud()
        {
            PlaceHudBlock(player1Hud, -HudBlockX, -HudBlockY, "Player (1)");
            PlaceHudBlock(player2Hud, HudBlockX, -HudBlockY, "Player (2)");

            if (starBadge != null)
            {
                starBadge.anchorMin = new Vector2(0.5f, 1f);
                starBadge.anchorMax = new Vector2(0.5f, 1f);
                starBadge.anchoredPosition = new Vector2(0f, StarBadgeY);
            }
            else
            {
                Debug.LogError("[LocalPvPLandscapeLayout] starBadge is not wired; it keeps its portrait position.", this);
            }

            if (ornament != null)
            {
                ornament.anchorMin = new Vector2(0.5f, 0f);
                ornament.anchorMax = new Vector2(0.5f, 0f);
                ornament.anchoredPosition = new Vector2(0f, OrnamentY);
            }
            else
            {
                Debug.LogError("[LocalPvPLandscapeLayout] ornament is not wired; it keeps its portrait position.", this);
            }
        }

        private void PlaceHudBlock(RectTransform block, float x, float y, string label)
        {
            if (block == null)
            {
                Debug.LogError($"[LocalPvPLandscapeLayout] {label} HUD block is not wired; it keeps its portrait position.", this);
                return;
            }

            // The authored portrait blocks are anchored to the top edge of the scaled UI block at
            // anchor x 0.5; keep that anchor and only move the block.
            block.anchorMin = new Vector2(0.5f, 1f);
            block.anchorMax = new Vector2(0.5f, 1f);
            block.anchoredPosition = new Vector2(x, y);
        }

        private void ApplyMessages()
        {
            if (messagesPanel == null)
            {
                Debug.LogError("[LocalPvPLandscapeLayout] messagesPanel is not wired; the message banner keeps its portrait height.", this);
                return;
            }

            var size = messagesPanel.sizeDelta;
            size.y = MessagesPanelHeightDelta;
            messagesPanel.sizeDelta = size;
        }

        private void PlaceBoards()
        {
            var player1Board = player1Root != null ? player1Root.GetComponent<PlayerBoardView>() : null;
            if (player1Board == null)
            {
                Debug.LogError("[LocalPvPLandscapeLayout] P1 root has no PlayerBoardView; P1 stays at its authored centre.", this);
            }
            else
            {
                player1Board.PlaceBoardCenterAt(-BoardCenterX);
            }

            if (player2BoardView == null && player2Root != null)
            {
                player2BoardView = player2Root.GetComponent<PlayerBoardView>();
            }

            if (player2BoardView == null)
            {
                Debug.LogError("[LocalPvPLandscapeLayout] P2 has no PlayerBoardView; P2 stays at its authored centre and is left unflipped.", this);
                return;
            }

            player2BoardView.PlaceBoardCenterAt(BoardCenterX);
            // Flip only after the placement: ApplyOrientation pivots on the board's own columns
            // (now at +10.556), mirrors the board in place and moves P2's HUD cluster to the
            // opposite (bottom) edge, 102 px from it.
            player2BoardView.ApplyOrientation(true);
        }
    }
}
