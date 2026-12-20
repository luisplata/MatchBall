# v24 — Victory produccion (Screen Kit v1.2) — notas de reuso y aprobacion

- Contrato: `Docs/art/screens/victory.md` (`reference.wave = "v14"`, `art_dir = "Victory"`,
  escena `Assets/Scenes/Game.unity`, 6 piezas, 6 nodos, 1 estado de captura `victory` con kit
  v1.2 — show/hide de cualquier GameObject + `place` no-op —, 14 probes, 56 `preserve_docs`,
  25 docs en `expected_fields`). El contrato se valida recien tras el parche P2 de la escena.
- Concepto de referencia: `Docs/art/evidence/concepts/v14/victory.jpg` (562x1000), sha256
  `f6b2d08cea72e10061df22c5d85b7182f2d211dedcf1a0e39c39df03e22b70af`. Escala uniforme
  `s = 900/562 = 1.601423` (`x = (px - 281) * s`, `y = (500 - py) * s`) que mapea el concepto al
  safe core 900x1600 centrado con anclas/pivot (0.5, 0.5) en todos los nodos.
- Presupuesto: **6.8 CU** de un cap de **24 CU** (`estimated_cu: 6.8`, `cap_cu: 24`,
  `spent_cu: 6.8`): 1 fondo Layer (6.8 CU reales, 1 corrida de 4 variantes) + 5 piezas SVG
  (**0 CU**). Balance del workspace Layer `f961d473-cc56-4193-aad7-e2a65c0d24f4`:
  **333.43 -> 326.63 CU**.
- Aprobacion: `maintainer (auto-delegated)`, fecha **2026-12-19**, `state = approved` en cada
  pieza. Pagina de revision: <https://luisplata.github.io/MatchBall/v24/index.html>
  (backdrop: <https://luisplata.github.io/MatchBall/v24/bg_candidate_a_aef4b2f3.png>;
  SVG: <https://luisplata.github.io/MatchBall/v24/victory_title_preview_2x.png>,
  <https://luisplata.github.io/MatchBall/v24/victory_medallion_preview_2x.png>,
  <https://luisplata.github.io/MatchBall/v24/victory_coins_preview_2x.png>,
  <https://luisplata.github.io/MatchBall/v24/victory_btn_primary_preview_2x.png>,
  <https://luisplata.github.io/MatchBall/v24/victory_btn_secondary_preview_2x.png>).

## Fondo Layer — 4 candidatos (1 corrida `run_model`, 1080x1920)

Workspace `f961d473-cc56-4193-aad7-e2a65c0d24f4`, reference set
`9c9955ea-f521-4fe1-b43e-9f11f699709d` (`matchballance-style-v1`, LoRA sobre flux), base model
`flux` auto-picked, modalidad image, `batch_size 4`, prompt exacto del contrato (seccion Layer),
session `3d5bd0ef-2031-4902-a673-a0a1e9958393`, inference
`88e230e5-7ddd-4566-bf64-fc2e89b77cc7`, costo real **6.8 CU** (estimado 6.8). Sin guidance file
(el reference set entrenado aporta el estilo; `FLUX.1 [dev]` no acepta reference images de
edicion).

| Slot | UUID | Archivo v24 | sha256 | Metricas (esquinas/borde/centro/MAD) | Estado |
|---|---|---|---|---|---|
| a | `aef4b2f3-10eb-4bba-aabb-9c8fd740baea` | `bg_candidate_a_aef4b2f3.png` | `3b5eb286372877791b2ef5292e348675e7636deb583eaca8b193c136b0b49d6e` | corners_blob 0.655; band_blob 0.339; ring_contrast 81.08; centro 40% RGB (34.0, 15.2, 39.6) lum 23.6; center_blob 0.000; strip centro blob 0.018; MAD 60.55 | **aprobado** |
| b | `3dec2ae6-3f52-4c43-9950-d1c6616ce578` | `bg_candidate_b_3dec2ae6.png` | `85351cfbf6072497e86d12fade1a22ce7770890c5addef3688184dfd4a294914` | corners_blob 0.439; band_blob 0.192; ring_contrast 65.48; centro 40% RGB (40.3, 10.2, 39.1) lum 22.5; center_blob 0.000; strip centro blob 0.003; MAD 58.92 | candidato |
| c | `9fd2154c-f020-4fb6-bee3-437cefdbb2e3` | `bg_candidate_c_9fd2154c.png` | `b653164504d83cd780aca40d67d5a7bce85ff9c788a02db9b6e6ac9d424f43e0` | corners_blob 0.613; band_blob 0.275; ring_contrast 76.13; centro 40% RGB (46.4, 11.4, 45.9) lum 25.8; center_blob 0.001; strip centro blob 0.006; MAD 58.26 | candidato |
| d | `c67c509a-6f08-4d11-ac83-3131c243f949` | `bg_candidate_d_c67c509a.png` | `581e0314633d702661dd50c8189109359f0807571f1cfa832c41a60f3219a99b` | corners_blob 0.554; band_blob 0.205; ring_contrast 70.13; centro 40% RGB (64.8, 25.3, 61.8) lum 41.2; center_blob 0.002; strip centro blob 0.004; MAD 50.56 | candidato |

Elegido el candidato **A** (`aef4b2f3-10eb-4bba-aabb-9c8fd740baea`): mayor densidad de blobs en
esquinas y bordes (corners_blob 0.655, band_blob 0.339, ring_contrast 81.08, splats magenta/teal/
naranja con estrellas en las 4 esquinas), centro oscuro libre para el chrome (media RGB del 40%
central ~(34,15,40), lum 23.6, center_blob 0.000), sin placa/medallon/monedas/pills/texto/
personaje/marco. D tenia MAD menor (50.56) pero un halo violeta brillante en el centro (lum
41.2) y bordes mas pobres. Copia aprobada byte a byte en
`Docs/art/ui/victory/approved/ui_victory_backdrop_01.png`
(sha256 `3b5eb286372877791b2ef5292e348675e7636deb583eaca8b193c136b0b49d6e`). PNG 1080x1920 RGB
(opaco, alfa 255 implicito), sin chunks iCCP/gAMA (conserva el chunk caBX de procedencia C2PA de
Layer). Los 4 candidatos se copian byte a byte a esta carpeta como `bg_candidate_<slot>_<id8>.png`.

## 5 fuentes SVG (sin `<text>` ni `<image>`; raster @2x con Chrome 159.0.8154.112 headless)

| Pieza | Fuente SVG | viewBox | Raster aprobado @2x | sha256 raster | px entrega |
|---|---|---|---|---|---|
| `ui_victory_title_01` | `Docs/art/ui/victory/src/ui_victory_title_01.svg` | `0 0 750 286` | `ui_victory_title_01@2x.png` 1500x572 | `c6efa4700b521db41e934bf05f62e2910a57edb3f0b3d39be6d057b6628524e7` | 750x286 (cover) |
| `ui_victory_medallion_01` | `Docs/art/ui/victory/src/ui_victory_medallion_01.svg` | `0 0 657 657` | `ui_victory_medallion_01@2x.png` 1314x1314 | `9101e97c15df33a30d637ac31979a94737ea443b48d0d8a5ca27f3a6935332bb` | 657x657 (cover) |
| `ui_victory_coins_01` | `Docs/art/ui/victory/src/ui_victory_coins_01.svg` | `0 0 562 180` | `ui_victory_coins_01@2x.png` 1124x360 | `f6985bb5e7ff0cd80c7aec65c19ab8d9536d5c6fa3182c1aec45189cf1ec2d5a` | 562x180 (cover) |
| `ui_victory_btn_primary_01` | `Docs/art/ui/victory/src/ui_victory_btn_primary_01.svg` | `0 0 552 157` | `ui_victory_btn_primary_01@2x.png` 1104x314 | `ac54b3ac56bfcecfeef3f00c440ac2578aad11a3a2a16fa807f1733903c26f79` | 552x157 (cover) |
| `ui_victory_btn_secondary_01` | `Docs/art/ui/victory/src/ui_victory_btn_secondary_01.svg` | `0 0 292 88` | `ui_victory_btn_secondary_01@2x.png` 584x176 | `fe4c7a3c9ba25f674501cf4b6e520d54ce6d01bbc640d47f48bf50153bee4848` | 292x88 (cover) |

Rasters producidos con Chrome headless (`--screenshot`, `--default-background-color=00000000`,
`--force-device-scale-factor=1`, viewport = approved_px exacto, wrapper HTML con `img` al tamano
completo del viewport @2x). Verificacion P1a: RGBA8, tamano exacto, 4 esquinas alpha 0, bbox opaco
>= 20% (cobertura 0.7887 / 0.6606 / 0.4999 / 0.9106 / 0.9114). Los previews de esta carpeta
(`victory_*_preview_2x.png`) son copia byte a byte de los aprobados en
`Docs/art/ui/victory/approved/`.

## GUIDs de pieza (`md5("darkvoid.screenkit/v1:victory:<piece_id>")`)

| Pieza | GUID 8-4-4-4-12 | Hex 32 |
|---|---|---|
| `ui_victory_backdrop_01` | `896ec97c-d719-4bd1-ee56-a74f5ee11395` | `896ec97cd7194bd1ee56a74f5ee11395` |
| `ui_victory_title_01` | `ebee493d-5172-7e85-2e2e-8431fd22c778` | `ebee493d51727e852e2e8431fd22c778` |
| `ui_victory_medallion_01` | `02397101-733a-10e3-94dd-376ef4395578` | `02397101733a10e394dd376ef4395578` |
| `ui_victory_coins_01` | `791c9541-9827-c361-a003-cd124d4bc3c3` | `791c95419827c361a003cd124d4bc3c3` |
| `ui_victory_btn_primary_01` | `bf02044f-4f25-4654-37f7-9b18c6101675` | `bf02044f4f25465437f79b18c6101675` |
| `ui_victory_btn_secondary_01` | `51d883f1-8502-9525-de8f-93fb8fc1c99a` | `51d883f185029525de8f93fb8fc1c99a` |

## Mapeo en la escena (`Assets/Scenes/Game.unity`, P2)

| Pieza | Host (GO / Image) | Notas |
|---|---|---|
| `ui_victory_backdrop_01` | WinPanel `664787916` / Image `664787918` | RT full-stretch + AspectRatioFitter `1877100020` (EnvelopeParent 0.5625); Image opaca raycast 1 |
| `ui_victory_title_01` | TitlePlate `1877100001` / Image `1877100004` (nuevo) | RT `1877100002` pos (0,559) 750x286; barra bone placeholder |
| `ui_victory_medallion_01` | WinImage `1039755956` / Image `1039755958` | RT `1039755957` pos (0,86.5) 657x657 |
| `ui_victory_coins_01` | Coins `1877100011` / Image `1877100014` (nuevo) | RT `1877100012` pos (0,-365) 562x180 |
| `ui_victory_btn_primary_01` | Continue `200802312` / Image `200802315` | RT `200802313` pos (0,-568.5) 552x157; TMP "Continue" 50 pt ink; OnClick persistente RestartApplication |
| `ui_victory_btn_secondary_01` | Duplicate `1954591725` / Image `1954591728` | RT `1954591726` pos (0,-709.4) 292x88; TMP "Duplicate coins" 32 pt bone-light; OnClick DuplcateCoins + SetActive(false) |

Retiro v1: `ui_result_win_01` (`Assets/Sprites/YouWin.png`) queda sin consumidor al reemplazar
`WinImage` (su unico uso) y se declara retirada en P2; `Button_UI.png` y la fuente TMP siguen
compartidas (MainMenu / GameOverPanel). Sin texto horneado; sin personaje.
