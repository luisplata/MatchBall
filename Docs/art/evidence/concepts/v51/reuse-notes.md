# v51 — Resultado PvP horizontal: produccion aprobada (Screen Kit v1.4)

- Cambio SDD: `pvp-result` (pantalla `pvpresult`, `art_dir "PvpResult"`, escena nueva
  `Assets/Scenes/PvPResult.unity`, buildIndex 7). Fecha: 2026-12-20. Rama `main`.
- Contrato: `Docs/art/screens/pvpresult.md` (12 piezas, 16 nodos, 123 `preserve_docs`,
  escaler `[1900, 900, 0]`, LetterBoxer x19 y9, captura 2 estados x 3 tamanos horizontales).
- Presupuesto: **6.8 CU** de un cap de **24 CU** (`estimated_cu 6.8`, `cap_cu 24`, `spent_cu
  6.8`): 1 corrida Layer de 4 variantes (session
  `48115e92-9339-42ae-8c03-095d9cec852b`, inference `a7892285-eb2f-4b7d-a98f-01280b5ede3d`,
  real 6.8; balance del workspace `f961d473-cc56-4193-aad7-e2a65c0d24f4`: **272.23363 ->
  265.43363 CU**) + 11 SVG rasterizados @2x con Chrome headless (0 CU). 0 guidance files.
- Aprobacion: `maintainer (auto-delegated)`, **2026-12-20** por pieza. Pagina de revision:
  <https://luisplata.github.io/MatchBall/v51/index.html>; concepto previo:
  <https://luisplata.github.io/MatchBall/v50/index.html>.

## Contenido (cada archivo es copia byte a byte del aprobado en `Docs/art/ui/pvpresult/approved/`)

| Archivo v51 | Pieza | px entrega | @2x / fuente | sha256 |
|---|---|---|---|---|
| `pvpresult_backdrop_preview.png` | `ui_pvpresult_backdrop_01` | 1920x1080 opaco | Layer candidato D `83772444-9078-4451-93f3-f44144de5254` | `d2753e5bae63a1006996bab82dbb516c39065818c7e33b05be28e2d8ca3f8e71` |
| `pvpresult_title_plate_preview_2x.png` | `ui_pvpresult_title_plate_01` | 840x150 cutout | SVG 1680x300 | `eec756dd76cdec987c09b169d059d472792b1b16c9bf22678e9abe951c890771` |
| `pvpresult_player_card_left_preview_2x.png` | `ui_pvpresult_player_card_left_01` | 440x520 cutout | SVG 880x1040 | `89f07c8b77c64b4bf147d0e9d78788f10dfcf894d5182a67140d9f57fb42d2fc` |
| `pvpresult_player_card_right_preview_2x.png` | `ui_pvpresult_player_card_right_01` | 440x520 cutout | SVG 880x1040 | `4c9a9167551f8719650b16ffd5d719cae95f39e357a6a18fac156e6a6ba01591` |
| `pvpresult_avatar_left_preview_2x.png` | `ui_pvpresult_avatar_left_01` | 200x200 cutout | SVG 400x400 | `65f67b6972e825f56141bd28e20e21bc0234f4e816241f3a3260926146ad073d` |
| `pvpresult_avatar_right_preview_2x.png` | `ui_pvpresult_avatar_right_01` | 200x200 cutout | SVG 400x400 | `44ddd24c0d60a1f88ac7556ce6727f9eef0b27a76e40c632e266ec45d9ef456a` |
| `pvpresult_vs_preview_2x.png` | `ui_pvpresult_vs_01` | 190x190 cutout | SVG 380x380 | `ba066a2885bd84df2a4147031811ab82a75e487b71d48c056371de5278c7ac56` |
| `pvpresult_score_pill_preview_2x.png` | `ui_pvpresult_score_pill_01` | 240x90 cutout | SVG 480x180 | `8b7437c3f608795d4018aa5c313de8312d3d17195a757c419ea8ab0f2a2265de` |
| `pvpresult_winner_glow_preview_2x.png` | `ui_pvpresult_winner_glow_01` | 600x680 cutout | SVG 1200x1360 | `a0dfb85c68640efb56e38da232a145e9ead1331acec74f206cc0a6d139e59993` |
| `pvpresult_crown_preview_2x.png` | `ui_pvpresult_crown_01` | 150x104 cutout | SVG 300x208 | `6af68cc4ae02039c580fcd5e8934cdad6c49aacdd79b1706e372c0ef6cf2107a` |
| `pvpresult_card_dim_preview_2x.png` | `ui_pvpresult_card_dim_01` | 440x520 cutout | SVG 880x1040 | `8a0a6a3c1c2f417ce9c465c1020c57c7d504f754b7c6495f1078b48cfaa6b224` |
| `pvpresult_btn_primary_preview_2x.png` | `ui_pvpresult_btn_primary_01` | 520x140 cutout | SVG 1040x280 | `9df8c9aec7dcd4f91bb18447c5c21811c1e0320d5b0cd8ab757d5090f87088c7` |

- Los `review_url` del contrato apuntan a `https://luisplata.github.io/MatchBall/v51/<archivo>`.
- Tras `python tools/art/build_screen.py --screen pvpresult`: 12 PNG + 12 `.meta` en
  `Assets/Art/UI/PvpResult/` (GUID `md5("darkvoid.screenkit/v1:pvpresult:<id>")`), manifiesto
  `Docs/art/screens/pvpresult.build.json` y 12 filas nuevas en `Docs/art/deliveries-ui-v1.csv`;
  segunda corrida `0 writes`.
- Sin retiro v1: `GameTitle` se reutiliza compartido; `BG.jpeg`/`BGProfile`/`PlayerAvatar`/
  `NpcAvatar` quedan prohibidos en la escena nueva; sin filas en `provenance-v1.csv`,
  `placeholders-v1.csv` ni `captures-v1.md`.
