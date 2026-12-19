# v22 — BallPass produccion (Screen Kit v1.1) — notas de reuso y aprobacion

- Contrato: `Docs/art/screens/ballpass.md` (`reference.wave = "v15"`, `art_dir = "BallPass"`,
  escena `Assets/Scenes/BallPass.unity`, 6 piezas, 6 nodos, 1 estado de captura, 12 probes,
  37 `expected_fields`). Pantalla chrome-only (ver Limitaciones A1-A9).
- Concepto de referencia: `Docs/art/evidence/concepts/v15/ballpass.jpg` (562x1000), sha256
  `f16074c0a5dba0d218e39f7597d2af0d53c74e26a8d50a9e13e8372e56cec491`. Escala uniforme
  `s = 900/562 = 1.601423` (`x = (px - 281) * s`, `y = (500 - py) * s`) que mapea el concepto al
  safe core 900x1600 centrado con anclas/pivot (0.5, 0.5) en todos los nodos.
- Presupuesto: **6.8 CU** de un cap de **24 CU** (`estimated_cu: 6.8`, `cap_cu: 24`,
  `spent_cu: 6.8`): 1 fondo Layer (6.8 CU reales, 1 corrida de 4 variantes) + 5 piezas SVG
  (**0 CU**). Balance del workspace Layer `f961d473-cc56-4193-aad7-e2a65c0d24f4`:
  **340.23 -> 333.43 CU**.
- Aprobacion: `maintainer (auto-delegated)`, fecha **2026-12-18**, `state = approved` en cada
  pieza. Pagina de revision: <https://luisplata.github.io/MatchBall/v22/index.html>
  (backdrop: <https://luisplata.github.io/MatchBall/v22/bg_candidate_a_ac69ae0a.png>;
  SVG: <https://luisplata.github.io/MatchBall/v22/ballpass_title_preview_2x.png>,
  <https://luisplata.github.io/MatchBall/v22/ballpass_tabs_preview_2x.png>,
  <https://luisplata.github.io/MatchBall/v22/ballpass_island_preview_2x.png>,
  <https://luisplata.github.io/MatchBall/v22/ballpass_dock_preview_2x.png>,
  <https://luisplata.github.io/MatchBall/v22/ballpass_btn_preview_2x.png>).

## Fondo Layer — 4 candidatos (1 corrida `run_model`, 1080x1920)

Workspace `f961d473-cc56-4193-aad7-e2a65c0d24f4`, reference set
`9c9955ea-f521-4fe1-b43e-9f11f699709d` (`matchballance-style-v1`, LoRA sobre flux), base model
`flux` auto-picked, modalidad image, `batch_size 4`, prompt exacto del contrato (seccion Layer),
session `eb526e48-f57d-4200-a31f-9d9c06e9b3ad`, inference
`987a64e6-c0b7-425f-9489-ffda61c94963`, costo real **6.8 CU** (estimado 6.8).
Nota de la corrida: `FLUX.1 [dev]` no acepta la imagen de concepto como `reference_image`
(`INVALID_INPUTS editing_references`); el concepto se subio a Layer (file_id
`4163b379-680e-4ef7-986b-37169fcdafb3`) y la corrida uso `reference_sets` + el prompt exacto,
sin guidance file (el reference set entrenado aporta el estilo).

| Slot | UUID | Archivo v22 | sha256 | Metricas (esquinas/borde/centro/MAD) | Estado |
|---|---|---|---|---|---|
| a | `ac69ae0a-5792-4a80-ad96-691bc94064dc` | `bg_candidate_a_ac69ae0a.png` | `82db7c517ad6eb20a06e8f58f3d3a3b2383d8011cad0531abf3541ae9bc168c3` | corners_blob 0.756; band_blob 0.332; ring_contrast 1.66; centro 40% RGB (63.8, 21.9, 74.7) lum 40.4; strip centro blob 0.000; MAD 56.97 | **aprobado** |
| b | `a6472427-a26e-4ab2-b84e-9692fc55075b` | `bg_candidate_b_a6472427.png` | `c5836fcfbc035dbedab9f81f4bdfe4558151c6baa7be1be3e419e8c190aa072f` | corners_blob 0.720; band_blob 0.191; ring_contrast 1.35; centro 40% RGB (54.5, 29.5, 59.6) lum 40.4; strip centro blob 0.000; MAD 53.32 | candidato |
| c | `53fd80e7-8a32-4cb7-ba33-a6fdd1c31298` | `bg_candidate_c_53fd80e7.png` | `4244e5ee715b51e35f0dfffc1328637acaedd1eb6e69983b8d3f54d3ee583464` | corners_blob 0.675; band_blob 0.337; ring_contrast 1.53; centro 40% RGB (72.5, 17.3, 83.1) lum 41.3; strip centro blob 0.000; MAD 55.95 | candidato |
| d | `6c668c54-f363-4211-b48b-a8f2188c3f26` | `bg_candidate_d_6c668c54.png` | `e8713bc9329616e0f16c211693314d1cec74ed97e69ca799e3c9515ac6e6cc0b` | corners_blob 0.671; band_blob 0.319; ring_contrast 1.63; centro 40% RGB (61.5, 24.0, 66.8) lum 40.1; strip centro blob 0.000; MAD 59.16 | candidato |

Elegido el candidato **A** (`ac69ae0a-5792-4a80-ad96-691bc94064dc`): mayor densidad de blobs en
esquinas y bordes (corners_blob 0.756, ring_contrast 1.66, blobs magenta/teal/naranja en las 4
esquinas con specks), centro oscuro libre para el chrome (media RGB del 40% central ~53.5, sin
blobs en `|x| < 200`, `y` -500..500, strip blob 0.000), sin placa/pestanas/isla/rejilla/pill/
dock/texto/personaje/marco, y MAD 56.97 cercano al minimo (b 53.32). Copia aprobada byte a byte en
`Docs/art/ui/ballpass/approved/ui_ballpass_backdrop_01.png`
(sha256 `82db7c517ad6eb20a06e8f58f3d3a3b2383d8011cad0531abf3541ae9bc168c3`). PNG 1080x1920 RGB
(opaco, alfa 255 implicito), sin chunks iCCP/gAMA (conserva el chunk caBX de procedencia C2PA de
Layer). Los 4 candidatos se copian byte a byte a esta carpeta como `bg_candidate_<slot>_<id8>.png`.

## 5 fuentes SVG (sin `<text>` ni `<image>`; raster @2x con Chrome 159.0.8154.112 headless)

| Pieza | Fuente SVG | viewBox | Raster aprobado @2x | sha256 raster | px entrega |
|---|---|---|---|---|---|
| `ui_ballpass_title_01` | `Docs/art/ui/ballpass/src/ui_ballpass_title_01.svg` | `0 0 593 123` | `ui_ballpass_title_01@2x.png` 1186x246 | `042e2aa7a14d19059c2d9478e57cb0e76a98970b5b2a6c4fe2241b1cb809c8a6` | 593x123 (cover) |
| `ui_ballpass_tabs_01` | `Docs/art/ui/ballpass/src/ui_ballpass_tabs_01.svg` | `0 0 488 99` | `ui_ballpass_tabs_01@2x.png` 976x198 | `71ab27f9097b1e1d5ec64db4064e7832ec404e2c12f67096cbca61501016741c` | 488x99 (cover) |
| `ui_ballpass_island_01` | `Docs/art/ui/ballpass/src/ui_ballpass_island_01.svg` | `0 0 685 432` | `ui_ballpass_island_01@2x.png` 1370x864 | `e41b7c6421ba729bf8e270f9b18303518115018c52a33132d6717a825c0fd58b` | 685x432 (cover) |
| `ui_ballpass_dock_01` | `Docs/art/ui/ballpass/src/ui_ballpass_dock_01.svg` | `0 0 900 133` | `ui_ballpass_dock_01@2x.png` 1800x266 | `e98d066ab3482e8ecf97537bfdec61135d18575e65a05710d1739c8d647906a9` | 900x133 (cover) |
| `ui_ballpass_btn_01` | `Docs/art/ui/ballpass/src/ui_ballpass_btn_01.svg` | `0 0 460 159` | `ui_ballpass_btn_01@2x.png` 920x318 | `d1dbd9d306eefdc2a7573d6216c01feef8a962a638c33c679ec37e9038155c2f` | 460x159 (cover) |

(El design nombraba Chrome 159.0.8154.108; la build instalada al rasterizar P1a fue
159.0.8154.112.) sha256 de las fuentes SVG: title
`61bc05033468f69d943791590a5a552c661331d855569af39ac0ba4028f1ddcb`, tabs
`25c16f99fd6f4da5762dfec7540348b508c78d02e3737132622d8712bfb41b16`, island
`49312b7b495e9e20a2da5159e21c07da10a7928876e0b88d7eaf3984e95a9f66`, dock
`9e34c092de4e8119f28f5a1448af87a5af46d4326513798c93c89701a061289e`, btn
`2ff5b49f103226b67a9c49206217e233abaa6b4b2810d3dc54a68bb62f5c6873`.
Los rasters aprobados viven en `Docs/art/ui/ballpass/approved/` y se copian byte a byte a esta
carpeta como `ballpass_<pieza>_preview_2x.png`. **0 CU** en las 5 piezas SVG. Ninguno contiene
texto: el unico slot placeholder es la barra bone del wordmark en `ui_ballpass_title_01` (slot
`wordmark`, recipe `placeholder-bars-v1`, 1 barra `#E2D0C2` 412x39 rx 19.5). El downscale 2x es
exacto y sin recorte (`fit cover`, aspect identico). Rasters @2x RGBA con esquinas alpha 0 y
bbox opaco >= 22.5% (corregidos en P3: cobertura opaca real 0.9213 / 0.7283 / 0.8184 /
0.9977 / 0.9104 y bbox casi full canvas; los rasters P1a estaban dibujados a 1x en la
esquina superior izquierda del lienzo @2x y se re-rasterizaron a 2x con wrapper `img` al
tamano completo del viewport).

## Piezas aprobadas — GUID, sha y review URL

| id | px | GUID (contrato 8-4-4-4-12) | GUID .meta (32 hex) | sha256 aprobado | review_url |
|---|---|---|---|---|---|
| `ui_ballpass_backdrop_01` | 1080x1920 | `26a5a3fd-ecd3-b87f-6265-252572866da7` | `26a5a3fdecd3b87f6265252572866da7` | `82db7c517ad6eb20a06e8f58f3d3a3b2383d8011cad0531abf3541ae9bc168c3` | <https://luisplata.github.io/MatchBall/v22/bg_candidate_a_ac69ae0a.png> |
| `ui_ballpass_title_01` | 593x123 | `92d3c71a-5c6d-8927-088b-ed22f2690c27` | `92d3c71a5c6d8927088bed22f2690c27` | `042e2aa7a14d19059c2d9478e57cb0e76a98970b5b2a6c4fe2241b1cb809c8a6` | <https://luisplata.github.io/MatchBall/v22/ballpass_title_preview_2x.png> |
| `ui_ballpass_tabs_01` | 488x99 | `8f264f0d-26d3-c028-97da-93f2496114ef` | `8f264f0d26d3c02897da93f2496114ef` | `71ab27f9097b1e1d5ec64db4064e7832ec404e2c12f67096cbca61501016741c` | <https://luisplata.github.io/MatchBall/v22/ballpass_tabs_preview_2x.png> |
| `ui_ballpass_island_01` | 685x432 | `0c224a84-c643-13bd-f638-99775bc6655d` | `0c224a84c64313bdf63899775bc6655d` | `e41b7c6421ba729bf8e270f9b18303518115018c52a33132d6717a825c0fd58b` | <https://luisplata.github.io/MatchBall/v22/ballpass_island_preview_2x.png> |
| `ui_ballpass_dock_01` | 900x133 | `2173dbe7-d1f5-4e37-20f7-8bedbad9655f` | `2173dbe7d1f54e3720f78bedbad9655f` | `e98d066ab3482e8ecf97537bfdec61135d18575e65a05710d1739c8d647906a9` | <https://luisplata.github.io/MatchBall/v22/ballpass_dock_preview_2x.png> |
| `ui_ballpass_btn_01` | 460x159 | `936ce9ad-20da-4c0c-e59e-d9a6fa1705ac` | `936ce9ad20da4c0ce59ed9a6fa1705ac` | `d1dbd9d306eefdc2a7573d6216c01feef8a962a638c33c679ec37e9038155c2f` | <https://luisplata.github.io/MatchBall/v22/ballpass_btn_preview_2x.png> |

GUID deterministico = `md5("darkvoid.screenkit/v1:ballpass:<piece_id>")`. Cada pieza registra en
el contrato `approval.state = approved`, `approved_by = "maintainer (auto-delegated)"`,
`date = "2026-12-18"`, `review_url`, `approved_piece` y `approved_sha256`. Para las 5 piezas SVG
el sha aprobado es el del raster @2x de `Docs/art/ui/ballpass/approved/`; para el backdrop es el
del PNG aprobado `ui_ballpass_backdrop_01.png`.

## Previews publicados en `v22/`

| Archivo | px | Contenido | sha256 |
|---|---|---|---|
| `bg_candidate_a_ac69ae0a.png` | 1080x1920 | Copia byte-identica del candidato Layer A aprobado | `82db7c517ad6eb20a06e8f58f3d3a3b2383d8011cad0531abf3541ae9bc168c3` |
| `bg_candidate_b_a6472427.png` | 1080x1920 | Copia byte-identica del candidato Layer B | `c5836fcfbc035dbedab9f81f4bdfe4558151c6baa7be1be3e419e8c190aa072f` |
| `bg_candidate_c_53fd80e7.png` | 1080x1920 | Copia byte-identica del candidato Layer C | `4244e5ee715b51e35f0dfffc1328637acaedd1eb6e69983b8d3f54d3ee583464` |
| `bg_candidate_d_6c668c54.png` | 1080x1920 | Copia byte-identica del candidato Layer D | `e8713bc9329616e0f16c211693314d1cec74ed97e69ca799e3c9515ac6e6cc0b` |
| `ballpass_title_preview_2x.png` | 1186x246 | Copia byte-identica del raster aprobado `ui_ballpass_title_01@2x.png` (placa pill oscura + 1 barra bone placeholder, sin texto) | `042e2aa7a14d19059c2d9478e57cb0e76a98970b5b2a6c4fe2241b1cb809c8a6` |
| `ballpass_tabs_preview_2x.png` | 976x198 | Copia byte-identica del raster aprobado `ui_ballpass_tabs_01@2x.png` (pestana naranja + oscura, squiggles/dots abstractos) | `71ab27f9097b1e1d5ec64db4064e7832ec404e2c12f67096cbca61501016741c` |
| `ballpass_island_preview_2x.png` | 1370x864 | Copia byte-identica del raster aprobado `ui_ballpass_island_01@2x.png` (blob marmolado + anillo bone + 5 nodos) | `e41b7c6421ba729bf8e270f9b18303518115018c52a33132d6717a825c0fd58b` |
| `ballpass_dock_preview_2x.png` | 1800x266 | Copia byte-identica del raster aprobado `ui_ballpass_dock_01@2x.png` (banda plum + specks) | `e98d066ab3482e8ecf97537bfdec61135d18575e65a05710d1739c8d647906a9` |
| `ballpass_btn_preview_2x.png` | 920x318 | Copia byte-identica del raster aprobado `ui_ballpass_btn_01@2x.png` (pill naranja glossy + check bone) | `d1dbd9d306eefdc2a7573d6216c01feef8a962a638c33c679ec37e9038155c2f` |

Estado de las piezas: backdrop **aprobado** (candidato A), SVG **aprobadas**
(`maintainer (auto-delegated)`, 2026-12-18). Este wave v22 es evidencia de aprobacion (P1b): la
escena, los assets construidos y el ledger se generaron en P2 (ver tabla abajo).

## Piezas construidas (`Assets/Art/UI/BallPass/`)

Construidas en P2 (2026-12-18) con `build_screen.py --screen ballpass`: 6 PNG en
`Assets/Art/UI/BallPass/` + 6 `.meta` + `Assets/Art/UI/BallPass.meta`, 6 filas en
`Docs/art/deliveries-ui-v1.csv` y manifiesto `Docs/art/screens/ballpass.build.json`.

| id | px | GUID (contrato 8-4-4-4-12) | sha256 construido |
|---|---|---|---|
| `ui_ballpass_backdrop_01` | 1080x1920 | `26a5a3fd-ecd3-b87f-6265-252572866da7` | `107ead202b6082034e4aa808dcd756855e95977c0d436e5fc2447577092f4676` |
| `ui_ballpass_title_01` | 593x123 | `92d3c71a-5c6d-8927-088b-ed22f2690c27` | `b61f2c06953f5964785066e97176fe884bebad95f72f9e73f76de04ff5c14436` |
| `ui_ballpass_tabs_01` | 488x99 | `8f264f0d-26d3-c028-97da-93f2496114ef` | `5f5e84e38b3bd9b742efe8733f8ac5eaffe8ca5786d7f93cb9026b53f1360473` |
| `ui_ballpass_island_01` | 685x432 | `0c224a84-c643-13bd-f638-99775bc6655d` | `fee541c7627a5d13a9f34f2063cf99171c5fa579645ff9f73fb18a36941b5756` |
| `ui_ballpass_dock_01` | 900x133 | `2173dbe7-d1f5-4e37-20f7-8bedbad9655f` | `b159da1d7d9da412c8de58e635e0873a1c069c49ec54490762639314a5ae069a` |
| `ui_ballpass_btn_01` | 460x159 | `936ce9ad-20da-4c0c-e59e-d9a6fa1705ac` | `8d827f889abb26198ac552f52c672b0125aa437ad2f5eb85d950e0dfdb799f7e` |

## Alcance y limitaciones (A1-A9)

- **A1**: la rejilla 3x3 del concepto y los estados locked/claimable/claimed + claim global NO se
  implementan; el cuerpo ScrollView vivo de 10 filas (`Pass` 779041109 / `season` 2059307470 /
  Scroll View 631979000 / Viewport 1609138554 / Content 1569109227 + GridLayoutGroup 900x350 +
  ContentSizeFitter + `ExampleToPass.prefab`) se conserva legacy y sin tocar; un SDD posterior
  reestiliza prefab/layout.
- **A2**: la pill es `ButtonReturn` (arte estilo claim, accion volver al menu, `sfx_ui_back`); no
  existe claim-all.
- **A3**: el titulo es placa + 1 barra bone placeholder del wordmark; sin texto/TMP de wordmark.
- **A4**: tabs/island/ring/track/dock son decoracion estatica, raycast 0, sin script ni animacion.
- **A5**: backdrop = reinterpretacion Layer (6.8 CU, cap 24); el fallback composite bg2/3/4
  (0 CU) no se uso.
- **A6**: las filas en runtime conservan el look legacy sobre island/dock; las capturas edit-mode
  muestran el cuerpo vacio; scrollbars ocultos.
- **A7**: sin localizacion, sin C# nuevo, sin tocar BallPassRules/ListOfRewards/Reward/
  ExampleToPass.prefab.
- **A8**: `BG.jpeg`/`Button_BG.png` compartidos intactos; solo 4 sprites BallPass-only se retiran
  en P2; los sprites del prefab no se tocan.
- **A9**: aprobacion `maintainer (auto-delegated)` 2026-12-18; wave v22 = produccion, wave
  v23-verify = capturas en Unity; referencia `v15/ballpass.jpg`.
