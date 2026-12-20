# v28 — Configuracion produccion (Screen Kit v1.2) — notas de reuso y aprobacion

- Contrato: `Docs/art/screens/configuracion.md` (`reference.wave = "v15"`, `art_dir = "Configuracion"`,
  escena `Assets/Scenes/MainMenu.unity`, 15 piezas, 30 nodos, 4 estados de captura
  (`configuracion`, `configuracion_audio`, `configuracion_language`, `configuracion_name`) con kit
  v1.2 `place` en memoria, 28 probes, 298 `preserve_docs`, 59 docs en `expected_fields`). El
  contrato se valida recien tras el parche P2 de la escena (nodos nuevos `2084000001+`).
- Concepto de referencia: `Docs/art/evidence/concepts/v15/settings.jpg` (562x1000), sha256
  `b8d47f727533c17b7d5ef573f8705141407fac092f03eeb312e97c66f32ea64a`. Escala uniforme
  `s = 900/562 = 1.6014235`. Re-medido en P1a (Pillow): backdrop plum arriba `(59,39,64)`,
  esquina TL magenta `(234,18,84)`, pill naranja `(239,115,20)`, toggle ON teal `(10,176,184)`,
  knob OFF bone `(217,200,192)`. Sin personaje y sin texto horneado en imagenes.
- Presupuesto: **0 CU** (`estimated_cu: 0`, `cap_cu: 0`, `spent_cu: 0`); sin corridas Layer;
  acumulado del ciclo 13.6/120 CU (victory + defeat). 14 piezas SVG rasterizadas @2x con Google
  Chrome 159 headless (sin costo Layer).
- Backdrop `ui_config_backdrop_01`: **composite reuse** 0 CU — copia byte-identica de
  `Docs/art/ui/bg/bg1.jpg` (sha256
  `238e61942785554e9ddd7aa1e5335788c4d33f206fea17d06ded2d624911339b`) en
  `Docs/art/ui/configuracion/approved/ui_config_backdrop_01.jpg`; receta `fit cover lanczos`
  1088x1920 -> 1080x1920 (recorta 4 px por lado). Reinterpretacion declarada: el fondo aprobado
  de MainMenu (misma familia que `settings.jpg`, swirls mas densos). No hay candidatos Layer.
- Aprobacion: `maintainer (auto-delegated)`, fecha **2026-12-19**, `state = approved` en cada
  pieza. Pagina de revision: https://luisplata.github.io/MatchBall/v28/index.html (SVG:
  `https://luisplata.github.io/MatchBall/v28/config_` + nombre + `_preview_2x.png`;
  backdrop: `https://luisplata.github.io/MatchBall/v28/index.html`).

## Piezas SVG (14; rasters @2x en esta carpeta)

| Pieza | Preview @2x | Tamano @2x | GUID | sha256 approved |
|---|---|---|---|---|
| `ui_config_card_01` | `config_card_preview_2x.png` | 1492x2216 | `2fc13af7-3f79-38a1-2db6-fc75f609fd9f` | `5cdeb6bbd4bad469311ecb38d5a00fc3237c7e5823d940820cc382f2c29ac9b6` |
| `ui_config_title_01` | `config_title_preview_2x.png` | 928x256 | `b9b06a36-12bf-1bd9-5ea5-ec54516eb265` | `7d5036290ae3ce771fd03a9eb1b7332590c1f2e59913f1e0f9011075193c9099` |
| `ui_config_close_01` | `config_close_preview_2x.png` | 276x288 | `f032f91a-5ce3-5406-701b-6738ae8ec9a2` | `d3c6607f02dfc22284e073a0c1dd49cce7b891dc79a5b69645225d538cbe9d68` |
| `ui_config_row_audio_01` | `config_row_audio_preview_2x.png` | 1180x172 | `302408b4-bab1-684a-f33e-9175d28f7218` | `25295cc5a0889c45000f07ba1d2492a8ace368164096ba3fb79a92bb6d9b5f26` |
| `ui_config_row_language_01` | `config_row_language_preview_2x.png` | 1180x172 | `dd8503e3-c8b6-a09b-a6a7-c2b4561ba7dd` | `3a695f5bbf87bf3de49fde74c3067389540f77de16654248544ce6be442a3adf` |
| `ui_config_row_name_01` | `config_row_name_preview_2x.png` | 1160x180 | `04e94936-43a1-0c02-86a4-8b12ebbabfb0` | `379bffbaf671a1af1a7dce7dd8923fc0b38b6cfd7ca1fa1f52f1b584d82c7769` |
| `ui_config_toggle_on_01` | `config_toggle_on_preview_2x.png` | 384x196 | `0f8fabd1-348b-130f-8b47-8abbd1723761` | `aa894a2673aaf76729fb7a887104a8bf829ac41c4671746d186a412b968cf53f` |
| `ui_config_toggle_off_01` | `config_toggle_off_preview_2x.png` | 384x196 | `be7f9dca-a08c-0b9c-5ed5-a6436752403a` | `f17317b408f4bcc4136513e54b57666a3f2a532089764acb7e72db813b5470c3` |
| `ui_config_slider_track_01` | `config_slider_track_preview_2x.png` | 1168x96 | `61d9eee6-6b7e-d8b6-7763-b9fa357b48ee` | `2dc598460f8ebdc75be9cbebf4701b52e002b5d7467fbd8c9300e5d986c8b0ed` |
| `ui_config_slider_knob_01` | `config_slider_knob_preview_2x.png` | 120x120 | `22ac2220-35a9-da91-f73a-080029621536` | `0edb49516cec8aa015d17f69ee8863cf1e4e35c07af2829603cb5f406ff12a91` |
| `ui_config_capsule_01` | `config_capsule_preview_2x.png` | 1158x206 | `d0279d89-923a-505d-306e-94d0deb41076` | `c4a68a210f070f860143c14d3999bb59571e4ef8edb2f36e5bcd0d37c5a1ee7c` |
| `ui_config_btn_save_01` | `config_btn_save_preview_2x.png` | 734x252 | `280f4230-cf30-dac0-702c-5eb3859755ae` | `daf3f22fd0b3b6621ed982ba2872842e0a9700fa061fed9ac8bd9e711d982b33` |
| `ui_config_btn_back_01` | `config_btn_back_preview_2x.png` | 356x216 | `6e91c4d6-3eb5-d239-3623-f2b3dcf3cf7e` | `99617474bacd4a87db536f32fe565e64e5dd449650df3f047d49c7fa6ce246da` |
| `ui_config_btn_choice_01` | `config_btn_choice_preview_2x.png` | 1040x168 | `abbe83e0-7268-4b8c-25e2-d4c934c7536f` | `8adaef48d832adbe044c79824f6906e8c131878aee3ee6de4966efff22621a21` |

Backdrop: `ui_config_backdrop_01` 1080x1920 opaco, `approved/ui_config_backdrop_01.jpg`
sha256 `238e61942785554e9ddd7aa1e5335788c4d33f206fea17d06ded2d624911339b`, GUID
`bb948230-e885-8354-b33e-cb1ea265d2f1` (`bb948230e8858354b33ecb1ea265d2f1`).

## Verificacion de rasters P1a

RGBA8, tamano exacto 2x, 4 esquinas alpha 0, bbox opaco >= 20% del canvas (cobertura 0.464 a
0.996). Detalle por pieza:
- card 746x1108 -> 1492x2216; title 464x128 -> 928x256; close 138x144 -> 276x288;
  row_audio 590x86 -> 1180x172; row_language 590x86 -> 1180x172; row_name 580x90 -> 1160x180;
  toggle_on 192x98 -> 384x196; toggle_off 192x98 -> 384x196; slider_track 584x48 -> 1168x96;
  slider_knob 60x60 -> 120x120; capsule 579x103 -> 1158x206; btn_save 367x126 -> 734x252;
  btn_back 178x108 -> 356x216; btn_choice 520x84 -> 1040x168.
- Ningun SVG contiene elementos `text` ni `image`: todo son paths con curvas Bezier cubicas,
  rects/circulos/elipses y gradientes/clips.

## Probes P1a (28; medianas medidas sobre los rasters @2x y bg1; rangos +-12)

| # | estado | rect canvas | pieza | mediana RGB |
|---|---|---|---|---|
| 1 | configuracion | [0,650,30,14] | backdrop (bg1, 3 tamanos) | (46,14,37) |
| 2 | configuracion | [-380,600,24,16] | backdrop (bg1, 3 tamanos) | (255,2,127) |
| 3 | configuracion | [30,500,36,12] | card | (77,52,77) |
| 4 | configuracion | [-330,486,20,16] | card | (232,18,85) |
| 5 | configuracion | [330,-480,20,16] | card | (234,111,19) |
| 6 | configuracion | [-154,388,24,10] | title | (234,110,19) |
| 7 | configuracion | [122,436,22,10] | title | (226,212,202) |
| 8 | configuracion | [323,496,14,14] | close | (219,203,196) |
| 9 | configuracion | [-21,252,28,12] | row_audio | (16,176,184) |
| 10 | configuracion | [261,252,22,12] | row_audio | (36,27,48) |
| 11 | configuracion | [164,145,28,12] | row_language | (237,127,41) |
| 12 | configuracion | [60,17,26,12] | row_name | (68,44,68) |
| 13 | configuracion | [-236,17,16,12] | row_name | (218,204,196) |
| 14 | configuracion | [235,13,10,8] | row_name | (18,169,164) |
| 15 | configuracion | [-216,-402,24,10] | btn_save (hub Return) | (244,130,42) |
| 16 | configuracion_audio | [-173,180,20,12] | toggle_on | (16,177,185) |
| 17 | configuracion_audio | [-70,180,12,12] | toggle_on | (108,199,200) |
| 18 | configuracion_audio | [164,180,20,12] | toggle_off | (88,57,84) |
| 19 | configuracion_audio | [68,180,12,12] | toggle_off | (218,201,193) |
| 20 | configuracion_audio | [190,-80,30,10] | slider_track | (36,27,48) |
| 21 | configuracion_audio | [-150,-80,28,10] | fill solido teal | (18,168,163) |
| 22 | configuracion_audio | [88,-80,12,12] | slider_knob | (108,199,200) |
| 23 | configuracion_language | [-205,239,22,12] | btn_choice | (223,207,200) |
| 24 | configuracion_language | [-205,-91,22,12] | btn_choice | (223,207,200) |
| 25 | configuracion_name | [0,30,30,12] | capsule | (41,28,55) |
| 26 | configuracion_name | [-210,74,26,6] | capsule | (30,14,25) |
| 27 | configuracion_name | [-216,-402,24,10] | btn_save (Name Save) | (244,130,42) |
| 28 | configuracion_name | [166,-404,18,12] | btn_back | (220,203,195) |

P3 confirma los 28 probes sobre las 12 baselines en
`Docs/art/verify/configuracion/README.md` y ajusta con `why` si hace falta.
