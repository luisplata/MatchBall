# Contrato de pantalla: BallPass (Screen Kit v1.1)

Pantalla **BallPass** (`Assets/Scenes/BallPass.unity`, cuarto piloto del pipeline de UI sobre
Screen Kit v1.1). El contrato es este documento: prosa para humanos + un unico bloque cercado json
(abajo) que `build_screen.py` consume y que `check_screen.py` valida. El formato y las reglas viven
en `Docs/art/pipeline-ui-screens-v1.md`.

## Que cubre

- Escena: `Assets/Scenes/BallPass.unity`. Capa BallPass: Canvas root GO `84979715` (Canvas
  `84979718`, ScreenSpaceCamera, camara `934366670`, plane 100, sorting order 0, CanvasScaler
  `84979717` `900x1900` match 0). 6 piezas nuevas en `Assets/Art/UI/BallPass/` (`art_dir: "BallPass"`)
  y 6 nodos; el cuerpo ScrollView (`Pass` `779041109` / `season` `2059307470` / Scroll View
  `631979000` / Viewport `1609138554` / Content `1569109227` + GridLayoutGroup `900x350` +
  ContentSizeFitter + `ExampleToPass.prefab`) se conserva vivo y fuera de los nodos. La rejilla 3x3
  del concepto NO se hornea (limitacion A1) y la pill es `ButtonReturn` -> `ReturnToMenu`
  (desviacion semantica A2).
- 6 nodos sobre la capa BallPass (los nombres viejos de GO se conservan, AD-3):

  | Nodo | GO / Image | RT / componentes | path documentado | pieza |
  |---|---|---|---|---|
  | Backdrop (nuevo) | `1876000001` / `1876000004` | RT `1876000002`, CR `1876000003`, AspectRatioFitter `1876000005` (EnvelopeParent 0.5625) | `Canvas/Backdrop` | `ui_ballpass_backdrop_01` |
  | Dock (nuevo) | `1876000011` / `1876000014` | RT `1876000012`, CR `1876000013` | `Canvas/Dock` | `ui_ballpass_dock_01` |
  | Island = separate | `1192608408` / `1192608410` | RT `1192608409` | `Canvas/separate` | `ui_ballpass_island_01` |
  | Pill = ButtonReturn | `1154716772` / `1154716775` | RT `1154716773`, Button `1154716774` (ColorTint, targetGraphic `1154716775`, interactable 1), Sfx `1154716777` (sfx_ui_back) | `Canvas/Pass/buttons/ButtonReturn` | `ui_ballpass_btn_01` |
  | Tabs = Image | `1526145692` / `1526145694` | RT `1526145693` | `Canvas/Image` | `ui_ballpass_tabs_01` |
  | Title = Banner | `349805665` / `349805667` | RT `349805666` | `Canvas/Banner` | `ui_ballpass_title_01` |

- z-order del Canvas RT `84979719` (`m_Children`): Backdrop (`1876000002`), Dock (`1876000012`),
  separate/Island (`1192608409`), Pass (`779041110`: season, buttons/ButtonReturn), Image/Tabs
  (`1526145693`), Banner/Title (`349805666`). La pill (hija de Pass) dibuja sobre el Dock.
- Posiciones de diseno: buttons RT `957783674` anchoredPosition y `-472.24` (centro world y
  `-659.00`); ButtonReturn RT `1154716773` pos `(0, 0)` size `460x159`; Dock pos `(0, -734.3)`
  `900x133`; Island pos `(0, 270.6)` `685x432`; Tabs pos `(0, 546.1)` `488x99`; Title pos
  `(0, 673.4)` `593x123`.
- El cableado de la escena se ejecuta en P2 (`BallPass.unity`); este contrato y el builder no tocan
  la escena.

## Referencia y aprobacion

- Concepto de referencia: `Docs/art/evidence/concepts/v15/ballpass.jpg` (v15, 562x1000, sha256
  `f16074c0a5dba0d218e39f7597d2af0d53c74e26a8d50a9e13e8372e56cec491`). Escala uniforme
  `s = 900/562 = 1.601423` (`x = (px - 281) * s`, `y = (500 - py) * s`) que mapea el concepto al
  safe core 900x1600 centrado con anclas/pivot (0.5, 0.5) en todos los nodos. Medidas por pixel
  (Pillow): placa del titulo `#27182B` con extrusion `#33212F` y barra bone `#E2D0C2`; pestana
  naranja activa `#E8700F`/`#F4801D` y oscura inactiva `#261528`; isla liquida magenta `#E81356` /
  naranja `#EB6C16` / teal `#109DA0` con anillo bone `#E2D2C4` r 101 y track de 5 nodos; dock plum
  `#3B223F`; pill naranja glossy `#F58A1F`/`#F3750E`/`#EF5B01` con check bone `#E7D2BD`.
- Fondo `ui_ballpass_backdrop_01`: generado con Layer MCP en el workspace
  `f961d473-cc56-4193-aad7-e2a65c0d24f4` con el reference set `9c9955ea-f521-4fe1-b43e-9f11f699709d`
  (`matchballance-style-v1`, LoRA sobre flux), 1 corrida de 4 variantes a 1080x1920 (session
  `eb526e48-f57d-4200-a31f-9d9c06e9b3ad`, inference `987a64e6-c0b7-425f-9489-ffda61c94963`, base model `flux` auto-picked, modalidad image,
  batch_size 4; el prompt exacto esta en el json). No se paso el concepto como guidance file porque
  `FLUX.1 [dev]` no acepta reference images de edicion (el reference set entrenado aporta el estilo).
  Costo real **6.8 CU** (estimado 6.8; cap 24 CU; balance del workspace 340.23 -> 333.43 CU).
  Candidatos:

  | Slot | UUID | Archivo v22 | sha256 | Metricas (esquinas/borde/centro/MAD) | Estado |
  |---|---|---|---|---|---|
  | a | `ac69ae0a-5792-4a80-ad96-691bc94064dc` | `bg_candidate_a_ac69ae0a.png` | `82db7c517ad6eb20a06e8f58f3d3a3b2383d8011cad0531abf3541ae9bc168c3` | corners_blob 0.756; band_blob 0.332; ring_contrast 1.66; centro 40% RGB (63.8, 21.9, 74.7) lum 40.4; strip centro blob 0.000; MAD 56.97 | **elegido** |
  | b | `a6472427-a26e-4ab2-b84e-9692fc55075b` | `bg_candidate_b_a6472427.png` | `c5836fcfbc035dbedab9f81f4bdfe4558151c6baa7be1be3e419e8c190aa072f` | corners_blob 0.720; band_blob 0.191; ring_contrast 1.35; centro 40% RGB (54.5, 29.5, 59.6) lum 40.4; strip centro blob 0.000; MAD 53.32 | candidato |
  | c | `53fd80e7-8a32-4cb7-ba33-a6fdd1c31298` | `bg_candidate_c_53fd80e7.png` | `4244e5ee715b51e35f0dfffc1328637acaedd1eb6e69983b8d3f54d3ee583464` | corners_blob 0.675; band_blob 0.337; ring_contrast 1.53; centro 40% RGB (72.5, 17.3, 83.1) lum 41.3; strip centro blob 0.000; MAD 55.95 | candidato |
  | d | `6c668c54-f363-4211-b48b-a8f2188c3f26` | `bg_candidate_d_6c668c54.png` | `e8713bc9329616e0f16c211693314d1cec74ed97e69ca799e3c9515ac6e6cc0b` | corners_blob 0.671; band_blob 0.319; ring_contrast 1.63; centro 40% RGB (61.5, 24.0, 66.8) lum 40.1; strip centro blob 0.000; MAD 59.16 | candidato |

  Se eligio el candidato A (`ac69ae0a-5792-4a80-ad96-691bc94064dc`): mayor densidad de blobs en
  esquinas y bordes (corners_blob 0.756, ring_contrast 1.66, blobs magenta/teal/naranja en las 4
  esquinas con specks), centro oscuro libre para el chrome (media RGB del 40% central ~53.5, sin
  blobs en `|x| < 200`, `y` -500..500, strip blob 0.000), sin placa/pestanas/isla/rejilla/pill/
  dock/texto/personaje/marco, y MAD 56.97 cercano al minimo (b 53.32). Copia aprobada byte a byte
  en `Docs/art/ui/ballpass/approved/ui_ballpass_backdrop_01.png`, sha256
  `82db7c517ad6eb20a06e8f58f3d3a3b2383d8011cad0531abf3541ae9bc168c3`. PNG 1080x1920 RGB (opaco,
  alfa 255 implicito), sin chunks iCCP/gAMA (conserva el chunk caBX de procedencia C2PA de Layer).
- Fuentes SVG en `Docs/art/ui/ballpass/src/`: `ui_ballpass_title_01.svg` (viewBox `0 0 593 123`),
  `ui_ballpass_tabs_01.svg` (`0 0 488 99`), `ui_ballpass_island_01.svg` (`0 0 685 432`),
  `ui_ballpass_dock_01.svg` (`0 0 900 133`) y `ui_ballpass_btn_01.svg` (`0 0 460 159`); ninguno
  contiene elementos `text` ni `image` (todo el dibujo son paths/rects/circulos/elipses y
  gradientes/clips). Rasters aprobados @2x producidos con Google Chrome 159.0.8154.112 headless
  (`--screenshot`, `--default-background-color=00000000`, `--force-device-scale-factor=1`,
  viewport/approved_px exactos 1186x246, 976x198, 1370x864, 1800x266 y 920x318, wrapper HTML con
  `img` al tamano de viewport) e ingeridos en `Docs/art/ui/ballpass/approved/`:
  `ui_ballpass_title_01@2x.png` sha256 `042e2aa7a14d19059c2d9478e57cb0e76a98970b5b2a6c4fe2241b1cb809c8a6`,
  `ui_ballpass_tabs_01@2x.png` sha256 `71ab27f9097b1e1d5ec64db4064e7832ec404e2c12f67096cbca61501016741c`,
  `ui_ballpass_island_01@2x.png` sha256 `e41b7c6421ba729bf8e270f9b18303518115018c52a33132d6717a825c0fd58b`,
  `ui_ballpass_dock_01@2x.png` sha256 `e98d066ab3482e8ecf97537bfdec61135d18575e65a05710d1739c8d647906a9`,
  `ui_ballpass_btn_01@2x.png` sha256 `d1dbd9d306eefdc2a7573d6216c01feef8a962a638c33c679ec37e9038155c2f`.
  (El design nombraba Chrome 159.0.8154.108; la build instalada al rasterizar fue
  159.0.8154.112.) Nota P3: los rasters P1a habian quedado dibujados a 1x en la esquina
  superior izquierda del lienzo @2x (el `img` del wrapper no llenaba el viewport); en P3 se
  re-rasterizaron a 2x real con el `img` al tamano completo del viewport y se reconstruyeron
  las 5 piezas. El downscale 2x es exacto y sin recorte (`fit cover`, aspect identico).
- Slots placeholder: `ui_ballpass_title_01` (`slot wordmark`, recipe `placeholder-bars-v1`) lleva 1
  barra bone `#E2D0C2` 412x39 rx 19.5 en la placa, que representa el wordmark; el wordmark legal la
  reemplaza en el mismo piece id/path/px. No se inventa texto en las imagenes.
- Aprobacion: maintainer con aprobacion delegada (`maintainer (auto-delegated)`), fecha
  2026-12-18; pagina de revision wave v22 `https://luisplata.github.io/MatchBall/v22/index.html`
  (backdrop: `v22/bg_candidate_a_ac69ae0a.png`; SVG: `v22/ballpass_title_preview_2x.png`,
  `v22/ballpass_tabs_preview_2x.png`, `v22/ballpass_island_preview_2x.png`,
  `v22/ballpass_dock_preview_2x.png`, `v22/ballpass_btn_preview_2x.png`, publicados en P1b).
  Cada pieza registra `approval.state = approved`, `approved_by`, `date`, `review_url`,
  `approved_piece` y `approved_sha256`. Costo 0 CU en las 5 piezas SVG + 6.8 CU del fondo Layer.

## Piezas y geometria

| Pieza | px | viewBox | SVG fuente | Contenido | Colores |
|---|---|---|---|---|---|
| `ui_ballpass_backdrop_01` | 1080x1920 | - (Layer) | - | fondo full-bleed: ground ink-plum en el centro, blobs magenta/naranja/teal + specks en bordes/esquinas, cunas ink abajo; sin UI | `#24111C`/`#2E1A2A`/`#3B233D`, `#E81356`, `#EB6C16`, `#10A8B0`, `#1A0E10` |
| `ui_ballpass_title_01` | 593x123 | `0 0 593 123` | `src/ui_ballpass_title_01.svg` | placa pill oscura + extrusion trapezoidal + sheen + 1 barra bone placeholder + highlight | `#27182B`, `#33212F`, `#1A0E10`, `#5A3F5C`, `#E2D0C2`, `#F4E7DB` |
| `ui_ballpass_tabs_01` | 488x99 | `0 0 488 99` | `src/ui_ballpass_tabs_01.svg` | pestana naranja activa (izq) + pestana oscura inactiva (der) con squiggles y dots abstractos, sin letras | `#F4801D`/`#E8700F`/`#D8610C`, `#4A1E05`, `#FFB05C`, `#261528`, `#4D374E`, `#1A0E10`, `#5A4260` |
| `ui_ballpass_island_01` | 685x432 | `0 0 685 432` | `src/ui_ballpass_island_01.svg` | blob liquido marmolado + anillo bone r 101 (hueco transparente) + groove y 5 nodos r 19 en el track | `#4F2D4C`, `#E81356`, `#EB6C16`, `#EE6D0F`, `#109DA0`, `#35B9BC`, `#4E376D`, `#8E2450`, `#1E0F14`, `#E5D2C6`, `#E2D2C4`, `#F4E8DC`, `#F05A2E`, `#E85A34`, `#B53268` |
| `ui_ballpass_dock_01` | 900x133 | `0 0 900 133` | `src/ui_ballpass_dock_01.svg` | banda plum redondeada (r 26 arriba / 16 abajo) con top ink, rim, sombra inferior y specks de colores | `#3B223F`, `#24141F`, `#5C3C63`, `#2C1830`, `#0FA6AE`, `#EB6C16`, `#E81356`, `#E5D2C6`, `#6B4568` |
| `ui_ballpass_btn_01` | 460x159 | `0 0 460 159` | `src/ui_ballpass_btn_01.svg` | pill naranja glossy con gloss, linea especular, glints, labio de profundidad, sombra de contacto y check bone | `#F58A1F`/`#F3750E`/`#EF5B01`/`#D95306`, `#FFFFFF`/`#FFA457`, `#FFD2A0`, `#FFE2C4`, `#4A1E05`, `#9A4303`, `#6B2C03`, `#E7D2BD`, `#7A2E05`, `#F8E9DA` |

- Mapeo nodo -> pieza: tabla de la seccion "Que cubre". Anclas/pivot (0.5, 0.5) en Island, Pill,
  Tabs y Title; Backdrop full-stretch con AspectRatioFitter EnvelopeParent 0.5625; Dock centrado
  abajo.
- Probes 3-12 (piezas) usan coordenadas del canvas 900x1900 centrado: `rect = [x, y, w, h]` en
  unidades de canvas (centro en 0,0, y hacia arriba); mapeo a pixel
  `(450 + x - w/2, H/2 - y - h/2, w, h)`. Todos los rects caen dentro del safe core 900x1600.
  Los 2 probes de backdrop se midieron del backdrop aprobado (ver Captura); se afinan en P3.

## Reglas de entrega

- `px_entrega` es el tamano final en Unity (`px` de la pieza); `max_tex <= 2048`; PNG RGBA8 (o
  RGB opaco para el backdrop) sin chunks ICC/gAMA.
- `.meta` canonico Unity 6 TextureImporter (plantilla de `Assets/Sprites/BG_V2.png.meta`):
  Single, PPU 100, pivot 0.5/0.5, border 0, maxTextureSize 2048, sin mipmaps, sRGB,
  alphaIsTransparency, Bilinear, calidad 50. GUID deterministico
  `md5("darkvoid.screenkit/v1:ballpass:{piece_id}")` en 8-4-4-4-12:
  backdrop `26a5a3fd-ecd3-b87f-6265-252572866da7` (hex `26a5a3fdecd3b87f6265252572866da7`),
  title `92d3c71a-5c6d-8927-088b-ed22f2690c27` (`92d3c71a5c6d8927088bed22f2690c27`),
  tabs `8f264f0d-26d3-c028-97da-93f2496114ef` (`8f264f0d26d3c02897da93f2496114ef`),
  island `0c224a84-c643-13bd-f638-99775bc6655d` (`0c224a84c64313bdf63899775bc6655d`),
  dock `2173dbe7-d1f5-4e37-20f7-8bedbad9655f` (`2173dbe7d1f54e3720f78bedbad9655f`),
  btn `936ce9ad-20da-4c0c-e59e-d9a6fa1705ac` (`936ce9ad20da4c0ce59ed9a6fa1705ac`).
- Ledger UI: `Docs/art/deliveries-ui-v1.csv` (`pieza,sha256,autor,fecha`), `autor` = source
  (`layer`/`svg`), `fecha` = 2026-12-18. Manifiesto: `Docs/art/screens/ballpass.build.json`
  (ambos se escriben en P2 con el build).
- Cero TMP en la escena (sin labels); unico slot placeholder: barra wordmark en la placa.

## Wiring e invariantes

- Nodos y orden de hijos del Canvas RT `84979719`: Backdrop, Dock, separate/Island, Pass
  (season, buttons/ButtonReturn), Image/Tabs, Banner/Title.
- Legacy neutralizado: Image `957783675` (`Button_BG`, compartido) y `2059307472` (`BG.jpeg`,
  compartido) pasan a `m_Enabled 0` y `m_RaycastTarget 0` conservando su `m_Sprite`; Image
  `779041111` y `631979003` ya estan `m_Enabled 0` y no se tocan.
- Scrollbars `392758399` (Horizontal) y `966682478` (Vertical) pasan a `m_IsActive 0` (hijos y
  handles intactos; ScrollRect conserva las referencias a sus componentes).
- Raycast: solo la pill Image `1154716775` y el Viewport `1609138557` quedan con
  `m_RaycastTarget 1`; el resto de las piezas nuevas y legacy queda en 0.
- `forbidden_guids_in_scene`: los 4 sprites retirados en P2 (`5221f98c...`, `562ad0d6...`,
  `4e39a7ab...`, `b82eaf89...`); los compartidos `ebc2c279...`/`ed2b35ab...` siguen presentes y NO
  son prohibidos.
- `tap_sfx_markers`: vacio (AD-11); los SFX reales de la escena son SfxControllerClick
  `1154716777` (`sfx_ui_back`, script `ac9546b5...`) y SfxControllerClickDown `1569109231`
  (`sfx_ui_tap`, script `ecc1bd80...`), congelados en `expected_fields`.
- `preserve_docs`: 100 docs (91 originales de la escena + los 9 nuevos `1876000001-005`,
  `1876000011-014`); `expected_fields` congela 37 docs (Canvas/CanvasScaler, Canvas RT, nodos
  nuevos y reescritos, Button, Sfx, legacy oculto, ScrollRect, Viewport/RectMask, Content +
  GridLayoutGroup + ContentSizeFitter, BallPassRules/ListOfRewards/PlayerListOfRewards).
  El orden de `m_Children` no lo comprueba `doc_field` (multi-linea): se verifica en P3 por
  revision visual (z-order, pill sobre dock) y grep del bloque.

## Limitaciones temporales

- A1: sin rejilla 3x3 ni estados locked/claimable/claimed globales; el cuerpo vivo del ScrollView
  son 10 filas verticales de `ExampleToPass.prefab` con look legacy neon en Play.
- A2: la pill es `ButtonReturn` (`sfx_ui_back`, `ReturnToMenu` -> Splash -> MainMenu); no existe
  claim global.
- A3: el wordmark es una barra bone placeholder en la placa (sin texto/TMP).
- A4: tabs, island, ring, track y dock son decoracion estatica (raycast 0, sin script ni
  animacion).
- A5: el backdrop es una reinterpretacion Layer del concepto (o composite bg2/3/4 si Layer falla).
- A6: la captura edit-mode muestra el cuerpo vacio (las filas nacen en Play); scrollbars ocultos.
- A7: sin localizacion, sin C# nuevo, sin tocar `BallPassRules`/`ListOfRewards`/`Reward`/
  `ExampleToPass.prefab`.
- A8: `BG.jpeg`/`Button_BG` compartidos intactos; solo se retiran los 4 sprites BallPass-only en P2.
- A9: aprobacion auto-delegada 2026-12-18; wave v22 produccion / v23-verify capturas;
  `v15/ballpass.jpg` referencia.

## Captura

- Estado unico `ballpass`: muestra el Canvas root `84979715`, oculta `[]` (sin estado extra).
- Tamanos: 900x1900, 900x1600, 900x1950; baselines
  `Docs/art/verify/ballpass/capture/ballpass_900x1900.png`, `ballpass_900x1600.png`, `ballpass_900x1950.png`; frescas en
  `Temp/screen-captures/ballpass/`.
- Tolerancias de diff iguales a Splash/Login/MainMenu: `pixel_tolerance 16`, `bad_ratio_max 0.005`,
  `mean_abs_max 2.0`; sin hashes de captura (DRL-4).
- 12 probes, `min_fraction 0.9`, afinados en P3 contra los baselines. Medición P3 sobre los 3
  baselines (ver `Docs/art/verify/ballpass/README.md`): 11/12 probes con fraccion 1.000 en los 3
  tamanos; probe 1 dio 0.9990 en 900x1600 (1 px `(39,28,43)` fuera del piso B 45) -> unico ajuste
  de rango: probe 1 B min 45 -> 38; los rects no se movieron y todos caen dentro de la imagen.
  Los 2 probes de backdrop se
  midieron en P1a sobre `ui_ballpass_backdrop_01.png` (1080x1920) mapeando el rect de canvas a pixel
  con el nodo Backdrop full-stretch + AspectRatioFitter EnvelopeParent 0.5625 (`Wr = 0.5625*H`,
  `Hr = H`, centrado; `ix = (cx + Wr/2)/Wr*1080`, `iy = (Hr/2 - cy)/Hr*1920`; crop con inset 2 px)
  en los 3 tamanos y tomando min/max por canal +-14 (clamp 0..255):
  - Probe 1 (ground LL): rect `[-395, -490, 40, 24]` (el rect original `[-380, -520, 40, 24]`
    tocaba el blob teal en H=1900/1950 y tenia spread 159/171) -> min RGB (51, 19, 59), max
    (64, 27, 71), spread (13, 8, 12) -> rango `[[37, 78], [5, 41], [45, 85]]`.
    Crops: H=1900 (123,1445,159,1465); H=1600 (44,1536,88,1560); H=1950 (133,1433,169,1452).
  - Probe 2 (ground UR): rect `[264, 784, 24, 16]` (el rect original `[380, 690, 24, 16]` tocaba
    el blob teal en los 3 tamanos, spread 166/179) -> min RGB (49, 22, 57), max (57, 27, 63),
    spread (8, 5, 6) -> rango `[[35, 71], [8, 41], [43, 77]]`.
    Crops: H=1900 (797,162,817,174); H=1600 (844,12,869,27); H=1950 (790,182,810,194).
  - Ninguno de los 2 rects cae sobre chrome (pill x -230..230, dock y -800.8..-667.8, isla
    y 54.6..486.6 x -342.5..342.5, tabs y 496.6..595.6, title y 611.9..734.9 x -296.5..296.5) y
    ambos quedan dentro del safe core 900x1600.

> **Actualizacion 2026-12-28 (arte del cliente MB).** `ui_ballpass_title_01` pasa de banner
> placeholder 593x123 (barra bone) a 340x185 con el logo del cliente (approved @2x 680x370, build
> fit cover 2:1); approval `cliente (MB)` 2026-12-28, revision v69-cliente-mb. Nodo Banner en
> `[0, 692]` `sizeDelta [340, 185]` (sobre los tabs en y 546.1, dentro del safe top 800). Probes
> 0-1 pasan a relleno blanco `[53,677,20,10]` y splash naranja `[121,734,14,10]`. Baselines 3/3
> re-generadas.

## Bloque json (unico, maquina)

```json
{
  "version": 1,
  "screen": "ballpass",
  "art_dir": "BallPass",
  "scene": "Assets/Scenes/BallPass.unity",
  "reference": {
    "concept": "Docs/art/evidence/concepts/v15/ballpass.jpg",
    "wave": "v15"
  },
  "frame": {
    "authoring": "900x1900",
    "units_per_px_at_900": 1,
    "sizes": [
      "900x1900",
      "900x1600",
      "900x1950"
    ],
    "safe_core": "900x1600"
  },
  "budget": {
    "estimated_cu": 6.8,
    "cap_cu": 24,
    "spent_cu": 6.8
  },
  "pieces": [
    {
      "id": "ui_ballpass_backdrop_01",
      "output": "Assets/Art/UI/BallPass/ui_ballpass_backdrop_01.png",
      "px": [
        1080,
        1920
      ],
      "alpha": "opaque",
      "sprite": {
        "mode": 1,
        "ppu": 100,
        "max_tex": 2048,
        "pivot": [
          0.5,
          0.5
        ],
        "border": [
          0,
          0,
          0,
          0
        ]
      },
      "provenance": {
        "source": "layer",
        "layer": {
          "workspace_id": "f961d473-cc56-4193-aad7-e2a65c0d24f4",
          "reference_set_id": "9c9955ea-f521-4fe1-b43e-9f11f699709d",
          "workflow": "run_model (base_model flux auto-picked, LoRA matchballance-style-v1 applied, modality image, 1080x1920, batch_size 4, reference Docs/art/evidence/concepts/v15/ballpass.jpg, session eb526e48-f57d-4200-a31f-9d9c06e9b3ad, inference 987a64e6-c0b7-425f-9489-ffda61c94963)",
          "prompt": "Vertical 9:16 mobile game battle-pass screen background, MatchBallance style. Deep ink-plum ground (#24111C and #2E1A2A) covering the whole center of the image. Around the outer edges and four corners only: dense bold flat vector-style organic liquid swirl blobs in hot magenta (#E81356), tangerine orange (#EB6C16) and teal (#10A8B0), with small scattered colored dots and specks near the edges and darker ink wedges (#1A0E10) in the bottom corners. Lower edge settles into deep plum ink (#3B233D). Smooth clean shapes, crisp edges, subtle dark vignette. No character, no text, no letters, no logo, no wordmark, no title plate, no pill, no tabs, no island, no ring, no track, no nodes, no reward grid, no cards, no buttons, no check mark, no dock band, no UI elements, no frame, no border.",
          "candidate_asset_id": "ac69ae0a-5792-4a80-ad96-691bc94064dc",
          "cu_cost": 6.8,
          "concept": "v15/ballpass.jpg"
        },
        "approved_piece": "Docs/art/ui/ballpass/approved/ui_ballpass_backdrop_01.png",
        "approved_sha256": "82db7c517ad6eb20a06e8f58f3d3a3b2383d8011cad0531abf3541ae9bc168c3",
        "approval": {
          "state": "approved",
          "approved_by": "maintainer (auto-delegated)",
          "date": "2026-12-18",
          "review_url": "https://luisplata.github.io/MatchBall/v22/bg_candidate_a_ac69ae0a.png"
        }
      },
      "build": {
        "op": "fit",
        "fit": "cover",
        "resample": "lanczos",
        "to": [
          1080,
          1920
        ]
      }
    },
    {
      "id": "ui_ballpass_title_01",
      "output": "Assets/Art/UI/BallPass/ui_ballpass_title_01.png",
      "px": [
        340,
        185
      ],
      "alpha": "cutout",
      "sprite": {
        "mode": 1,
        "ppu": 100,
        "max_tex": 2048,
        "pivot": [
          0.5,
          0.5
        ],
        "border": [
          0,
          0,
          0,
          0
        ]
      },
      "provenance": {
        "source": "composite",
        "inputs": [
          {
            "path": "Docs/art/brand/export/logo_cliente_mb_recorte.png",
            "sha256": "670deb5f3cb076f8298e552ce722e1048c43ddeacdf08d3a69e2ea30abee2ad2"
          }
        ],
        "recipe": "client logo (MB/LOGO/1798487379172.png -> alpha-crop Docs/art/brand/export/logo_cliente_mb_recorte.png 2465x1343) resized lanczos al approved @2x 680x370; build fit cover 680x370 -> 340x185 (2:1 exacto). Reemplaza el banner placeholder 593x123; el nodo Banner sube a [0,692] con sizeDelta [340,185]. 0 CU",
        "approved_piece": "Docs/art/ui/ballpass/approved/ui_ballpass_title_01@2x.png",
        "approved_sha256": "29bce2b2dd5d387c21fc4fa4645e6015166cffcd0135cb424128de7bc54d42d8",
        "approval": {
          "state": "approved",
          "approved_by": "cliente (MB)",
          "date": "2026-12-28",
          "review_url": "https://luisplata.github.io/MatchBall/v69-cliente-mb/index.html"
        }
      },
      "build": {
        "op": "fit",
        "fit": "cover",
        "resample": "lanczos",
        "to": [
          340,
          185
        ]
      }
    },
    {
      "id": "ui_ballpass_tabs_01",
      "output": "Assets/Art/UI/BallPass/ui_ballpass_tabs_01.png",
      "px": [
        488,
        99
      ],
      "alpha": "cutout",
      "sprite": {
        "mode": 1,
        "ppu": 100,
        "max_tex": 2048,
        "pivot": [
          0.5,
          0.5
        ],
        "border": [
          0,
          0,
          0,
          0
        ]
      },
      "provenance": {
        "source": "svg",
        "svg": {
          "source": "Docs/art/ui/ballpass/src/ui_ballpass_tabs_01.svg",
          "viewBox": "0 0 488 99"
        },
        "raster": {
          "tool": "Google Chrome 159.0.8154.112 headless --screenshot (--default-background-color=00000000, --force-device-scale-factor=1)",
          "viewport": [
            976,
            198
          ],
          "approved_px": [
            976,
            198
          ],
          "scale": "2x"
        },
        "approved_piece": "Docs/art/ui/ballpass/approved/ui_ballpass_tabs_01@2x.png",
        "approved_sha256": "71ab27f9097b1e1d5ec64db4064e7832ec404e2c12f67096cbca61501016741c",
        "approval": {
          "state": "approved",
          "approved_by": "maintainer (auto-delegated)",
          "date": "2026-12-18",
          "review_url": "https://luisplata.github.io/MatchBall/v22/ballpass_tabs_preview_2x.png"
        }
      },
      "build": {
        "op": "fit",
        "fit": "cover",
        "resample": "lanczos",
        "to": [
          488,
          99
        ]
      }
    },
    {
      "id": "ui_ballpass_island_01",
      "output": "Assets/Art/UI/BallPass/ui_ballpass_island_01.png",
      "px": [
        685,
        432
      ],
      "alpha": "cutout",
      "sprite": {
        "mode": 1,
        "ppu": 100,
        "max_tex": 2048,
        "pivot": [
          0.5,
          0.5
        ],
        "border": [
          0,
          0,
          0,
          0
        ]
      },
      "provenance": {
        "source": "svg",
        "svg": {
          "source": "Docs/art/ui/ballpass/src/ui_ballpass_island_01.svg",
          "viewBox": "0 0 685 432"
        },
        "raster": {
          "tool": "Google Chrome 159.0.8154.112 headless --screenshot (--default-background-color=00000000, --force-device-scale-factor=1)",
          "viewport": [
            1370,
            864
          ],
          "approved_px": [
            1370,
            864
          ],
          "scale": "2x"
        },
        "approved_piece": "Docs/art/ui/ballpass/approved/ui_ballpass_island_01@2x.png",
        "approved_sha256": "e41b7c6421ba729bf8e270f9b18303518115018c52a33132d6717a825c0fd58b",
        "approval": {
          "state": "approved",
          "approved_by": "maintainer (auto-delegated)",
          "date": "2026-12-18",
          "review_url": "https://luisplata.github.io/MatchBall/v22/ballpass_island_preview_2x.png"
        }
      },
      "build": {
        "op": "fit",
        "fit": "cover",
        "resample": "lanczos",
        "to": [
          685,
          432
        ]
      }
    },
    {
      "id": "ui_ballpass_dock_01",
      "output": "Assets/Art/UI/BallPass/ui_ballpass_dock_01.png",
      "px": [
        900,
        133
      ],
      "alpha": "cutout",
      "sprite": {
        "mode": 1,
        "ppu": 100,
        "max_tex": 2048,
        "pivot": [
          0.5,
          0.5
        ],
        "border": [
          0,
          0,
          0,
          0
        ]
      },
      "provenance": {
        "source": "svg",
        "svg": {
          "source": "Docs/art/ui/ballpass/src/ui_ballpass_dock_01.svg",
          "viewBox": "0 0 900 133"
        },
        "raster": {
          "tool": "Google Chrome 159.0.8154.112 headless --screenshot (--default-background-color=00000000, --force-device-scale-factor=1)",
          "viewport": [
            1800,
            266
          ],
          "approved_px": [
            1800,
            266
          ],
          "scale": "2x"
        },
        "approved_piece": "Docs/art/ui/ballpass/approved/ui_ballpass_dock_01@2x.png",
        "approved_sha256": "e98d066ab3482e8ecf97537bfdec61135d18575e65a05710d1739c8d647906a9",
        "approval": {
          "state": "approved",
          "approved_by": "maintainer (auto-delegated)",
          "date": "2026-12-18",
          "review_url": "https://luisplata.github.io/MatchBall/v22/ballpass_dock_preview_2x.png"
        }
      },
      "build": {
        "op": "fit",
        "fit": "cover",
        "resample": "lanczos",
        "to": [
          900,
          133
        ]
      }
    },
    {
      "id": "ui_ballpass_btn_01",
      "output": "Assets/Art/UI/BallPass/ui_ballpass_btn_01.png",
      "px": [
        460,
        159
      ],
      "alpha": "cutout",
      "sprite": {
        "mode": 1,
        "ppu": 100,
        "max_tex": 2048,
        "pivot": [
          0.5,
          0.5
        ],
        "border": [
          0,
          0,
          0,
          0
        ]
      },
      "provenance": {
        "source": "svg",
        "svg": {
          "source": "Docs/art/ui/ballpass/src/ui_ballpass_btn_01.svg",
          "viewBox": "0 0 460 159",
          "reference": [
            "Docs/art/ui/login/src/ui_login_btn_01.svg",
            "Docs/art/ui/splash/src/ui_splash_btn_login_01.svg",
            "Docs/art/ui/btn/out/btn_orange.png"
          ]
        },
        "raster": {
          "tool": "Google Chrome 159.0.8154.112 headless --screenshot (--default-background-color=00000000, --force-device-scale-factor=1)",
          "viewport": [
            920,
            318
          ],
          "approved_px": [
            920,
            318
          ],
          "scale": "2x"
        },
        "approved_piece": "Docs/art/ui/ballpass/approved/ui_ballpass_btn_01@2x.png",
        "approved_sha256": "d1dbd9d306eefdc2a7573d6216c01feef8a962a638c33c679ec37e9038155c2f",
        "approval": {
          "state": "approved",
          "approved_by": "maintainer (auto-delegated)",
          "date": "2026-12-18",
          "review_url": "https://luisplata.github.io/MatchBall/v22/ballpass_btn_preview_2x.png"
        }
      },
      "build": {
        "op": "fit",
        "fit": "cover",
        "resample": "lanczos",
        "to": [
          460,
          159
        ]
      }
    }
  ],
  "nodes": [
    {
      "piece": "ui_ballpass_backdrop_01",
      "go": 1876000001,
      "path": "Canvas/Backdrop",
      "component": "Image",
      "file_id": 1876000004,
      "field": "m_Sprite",
      "file_id_ref": 21300000,
      "rect": {
        "anchorMin": [
          0,
          0
        ],
        "anchorMax": [
          1,
          1
        ],
        "pos": [
          0,
          0
        ],
        "sizeDelta": [
          0,
          0
        ],
        "pivot": [
          0.5,
          0.5
        ]
      },
      "color": [
        1,
        1,
        1,
        1
      ],
      "preserveAspect": 1,
      "fitter": {
        "go": 1876000001,
        "component": 1876000005,
        "aspectMode": 4,
        "aspectRatio": 0.5625
      }
    },
    {
      "piece": "ui_ballpass_dock_01",
      "go": 1876000011,
      "path": "Canvas/Dock",
      "component": "Image",
      "file_id": 1876000014,
      "field": "m_Sprite",
      "file_id_ref": 21300000,
      "rect": {
        "anchorMin": [
          0.5,
          0.5
        ],
        "anchorMax": [
          0.5,
          0.5
        ],
        "pos": [
          0,
          -734.3
        ],
        "sizeDelta": [
          900,
          133
        ],
        "pivot": [
          0.5,
          0.5
        ]
      },
      "color": [
        1,
        1,
        1,
        1
      ],
      "preserveAspect": 1
    },
    {
      "piece": "ui_ballpass_island_01",
      "go": 1192608408,
      "path": "Canvas/separate",
      "component": "Image",
      "file_id": 1192608410,
      "field": "m_Sprite",
      "file_id_ref": 21300000,
      "rect": {
        "anchorMin": [
          0.5,
          0.5
        ],
        "anchorMax": [
          0.5,
          0.5
        ],
        "pos": [
          0,
          270.6
        ],
        "sizeDelta": [
          685,
          432
        ],
        "pivot": [
          0.5,
          0.5
        ]
      },
      "color": [
        1,
        1,
        1,
        1
      ],
      "preserveAspect": 1
    },
    {
      "piece": "ui_ballpass_btn_01",
      "go": 1154716772,
      "path": "Canvas/Pass/buttons/ButtonReturn",
      "component": "Image",
      "file_id": 1154716775,
      "field": "m_Sprite",
      "file_id_ref": 21300000,
      "rect": {
        "anchorMin": [
          0.5,
          0.5
        ],
        "anchorMax": [
          0.5,
          0.5
        ],
        "pos": [
          0,
          0
        ],
        "sizeDelta": [
          460,
          159
        ],
        "pivot": [
          0.5,
          0.5
        ]
      },
      "color": [
        1,
        1,
        1,
        1
      ],
      "preserveAspect": 1,
      "button": {
        "component": 1154716774,
        "transition": 1,
        "targetGraphic": 1154716775
      }
    },
    {
      "piece": "ui_ballpass_tabs_01",
      "go": 1526145692,
      "path": "Canvas/Image",
      "component": "Image",
      "file_id": 1526145694,
      "field": "m_Sprite",
      "file_id_ref": 21300000,
      "rect": {
        "anchorMin": [
          0.5,
          0.5
        ],
        "anchorMax": [
          0.5,
          0.5
        ],
        "pos": [
          0,
          546.1
        ],
        "sizeDelta": [
          488,
          99
        ],
        "pivot": [
          0.5,
          0.5
        ]
      },
      "color": [
        1,
        1,
        1,
        1
      ],
      "preserveAspect": 1
    },
    {
      "piece": "ui_ballpass_title_01",
      "go": 349805665,
      "path": "Canvas/Banner",
      "component": "Image",
      "file_id": 349805667,
      "field": "m_Sprite",
      "file_id_ref": 21300000,
      "rect": {
        "anchorMin": [
          0.5,
          0.5
        ],
        "anchorMax": [
          0.5,
          0.5
        ],
        "pos": [
          0,
          692
        ],
        "sizeDelta": [
          340,
          185
        ],
        "pivot": [
          0.5,
          0.5
        ]
      },
      "color": [
        1,
        1,
        1,
        1
      ],
      "preserveAspect": 1
    }
  ],
  "invariants": {
    "forbidden_guids_in_scene": [
      "5221f98c3bd037e458ea502539a1aefc",
      "562ad0d6b801c824d8fe54209b0e6f8e",
      "4e39a7ab315a22e408a456d2d15d0976",
      "b82eaf899a0da6a40abc07bf238d0cc6"
    ],
    "preserve_docs": [
      84979715,
      84979716,
      84979717,
      84979718,
      84979719,
      141977479,
      141977480,
      141977481,
      255620949,
      255620950,
      255620951,
      255620952,
      349805665,
      349805666,
      349805667,
      349805668,
      392758399,
      392758400,
      392758401,
      392758402,
      392758403,
      631979000,
      631979001,
      631979002,
      631979003,
      631979004,
      779041109,
      779041110,
      779041111,
      779041112,
      880198514,
      880198515,
      880198516,
      880198517,
      934366669,
      934366670,
      934366671,
      934366672,
      934366673,
      934366674,
      934366675,
      934366676,
      957783673,
      957783674,
      957783675,
      957783676,
      966682478,
      966682479,
      966682480,
      966682481,
      966682482,
      1126603280,
      1126603281,
      1126603282,
      1126603283,
      1140275702,
      1140275703,
      1154716772,
      1154716773,
      1154716774,
      1154716775,
      1154716776,
      1154716777,
      1192608408,
      1192608409,
      1192608410,
      1192608411,
      1526145692,
      1526145693,
      1526145694,
      1526145695,
      1569109227,
      1569109228,
      1569109229,
      1569109230,
      1569109231,
      1609138554,
      1609138555,
      1609138556,
      1609138557,
      1609138558,
      1630973848,
      1630973849,
      1791447642,
      1791447643,
      1791447644,
      1791447645,
      1876000001,
      1876000002,
      1876000003,
      1876000004,
      1876000005,
      1876000011,
      1876000012,
      1876000013,
      1876000014,
      2059307470,
      2059307471,
      2059307472,
      2059307473
    ],
    "canvases": [
      {
        "go": 84979715,
        "order": 0,
        "camera": 934366670,
        "plane": 100,
        "scaler": [
          900,
          1900,
          0
        ]
      }
    ],
    "tap_sfx_markers": [],
    "inactive_gos": [
      392758399,
      966682478
    ],
    "expected_fields": {
      "84979718": {
        "m_RenderMode": "1",
        "m_Camera": "{fileID: 934366670}",
        "m_PlaneDistance": "100",
        "m_SortingOrder": "0"
      },
      "84979717": {
        "m_UiScaleMode": "1",
        "m_ReferenceResolution": "{x: 900, y: 1900}",
        "m_ScreenMatchMode": "0",
        "m_MatchWidthOrHeight": "0"
      },
      "84979719": {
        "m_AnchorMin": "{x: 0, y: 0}",
        "m_AnchorMax": "{x: 0, y: 0}",
        "m_AnchoredPosition": "{x: 0, y: 0}",
        "m_SizeDelta": "{x: 0, y: 0}",
        "m_Pivot": "{x: 0, y: 0}"
      },
      "1876000002": {
        "m_Father": "{fileID: 84979719}",
        "m_AnchorMin": "{x: 0, y: 0}",
        "m_AnchorMax": "{x: 1, y: 1}",
        "m_AnchoredPosition": "{x: 0, y: 0}",
        "m_SizeDelta": "{x: 0, y: 0}",
        "m_Pivot": "{x: 0.5, y: 0.5}"
      },
      "1876000004": {
        "m_Script": "guid:fe87c0e1cc204ed48ad3b37840f39efc",
        "m_Color": "{r: 1, g: 1, b: 1, a: 1}",
        "m_RaycastTarget": "0",
        "m_Sprite": "guid:26a5a3fdecd3b87f6265252572866da7",
        "m_Type": "0",
        "m_PreserveAspect": "1"
      },
      "1876000005": {
        "m_Script": "guid:86710e43de46f6f4bac7c8e50813a599",
        "m_AspectMode": "4",
        "m_AspectRatio": "0.5625"
      },
      "1876000012": {
        "m_Father": "{fileID: 84979719}",
        "m_AnchorMin": "{x: 0.5, y: 0.5}",
        "m_AnchorMax": "{x: 0.5, y: 0.5}",
        "m_AnchoredPosition": "{x: 0, y: -734.3}",
        "m_SizeDelta": "{x: 900, y: 133}",
        "m_Pivot": "{x: 0.5, y: 0.5}"
      },
      "1876000014": {
        "m_Script": "guid:fe87c0e1cc204ed48ad3b37840f39efc",
        "m_Color": "{r: 1, g: 1, b: 1, a: 1}",
        "m_RaycastTarget": "0",
        "m_Sprite": "guid:2173dbe7d1f54e3720f78bedbad9655f",
        "m_Type": "0",
        "m_PreserveAspect": "1"
      },
      "349805666": {
        "m_AnchorMin": "{x: 0.5, y: 0.5}",
        "m_AnchorMax": "{x: 0.5, y: 0.5}",
        "m_AnchoredPosition": "{x: 0, y: 692}",
        "m_SizeDelta": "{x: 340, y: 185}",
        "m_Pivot": "{x: 0.5, y: 0.5}"
      },
      "349805667": {
        "m_RaycastTarget": "0",
        "m_Sprite": "guid:92d3c71a5c6d8927088bed22f2690c27",
        "m_Type": "0",
        "m_PreserveAspect": "1"
      },
      "1526145693": {
        "m_AnchorMin": "{x: 0.5, y: 0.5}",
        "m_AnchorMax": "{x: 0.5, y: 0.5}",
        "m_AnchoredPosition": "{x: 0, y: 546.1}",
        "m_SizeDelta": "{x: 488, y: 99}",
        "m_Pivot": "{x: 0.5, y: 0.5}"
      },
      "1526145694": {
        "m_RaycastTarget": "0",
        "m_Sprite": "guid:8f264f0d26d3c02897da93f2496114ef",
        "m_Type": "0",
        "m_PreserveAspect": "1"
      },
      "1192608409": {
        "m_AnchorMin": "{x: 0.5, y: 0.5}",
        "m_AnchorMax": "{x: 0.5, y: 0.5}",
        "m_AnchoredPosition": "{x: 0, y: 270.6}",
        "m_SizeDelta": "{x: 685, y: 432}",
        "m_Pivot": "{x: 0.5, y: 0.5}"
      },
      "1192608410": {
        "m_RaycastTarget": "0",
        "m_Sprite": "guid:0c224a84c64313bdf63899775bc6655d",
        "m_Type": "0",
        "m_PreserveAspect": "1"
      },
      "1154716773": {
        "m_AnchorMin": "{x: 0.5, y: 0.5}",
        "m_AnchorMax": "{x: 0.5, y: 0.5}",
        "m_AnchoredPosition": "{x: 0, y: 0}",
        "m_SizeDelta": "{x: 460, y: 159}",
        "m_Pivot": "{x: 0.5, y: 0.5}"
      },
      "1154716775": {
        "m_RaycastTarget": "1",
        "m_Sprite": "guid:936ce9ad20da4c0ce59ed9a6fa1705ac",
        "m_Type": "0",
        "m_PreserveAspect": "1"
      },
      "1154716774": {
        "m_Script": "guid:4e29b1a8efbd4b44bb3f3716e73f07ff",
        "m_Transition": "1",
        "m_TargetGraphic": "{fileID: 1154716775}",
        "m_Interactable": "1"
      },
      "1154716777": {
        "m_Script": "guid:ac9546b5fa12c334cbf22e4520715f60",
        "sfxName": "sfx_ui_back"
      },
      "957783674": {
        "m_AnchorMin": "{x: 0, y: 0}",
        "m_AnchorMax": "{x: 1, y: 1}",
        "m_AnchoredPosition": "{x: 0, y: -472.24}",
        "m_SizeDelta": "{x: 0, y: -1198.21}",
        "m_Pivot": "{x: 0.5, y: 0.5}"
      },
      "957783675": {
        "m_Enabled": "0",
        "m_RaycastTarget": "0",
        "m_Sprite": "guid:ebc2c279646a7c047add83c5af85aa9f"
      },
      "2059307471": {
        "m_AnchorMin": "{x: 0, y: 0}",
        "m_AnchorMax": "{x: 1, y: 1}",
        "m_AnchoredPosition": "{x: 0, y: 115.119995}",
        "m_SizeDelta": "{x: 0, y: -230.24}",
        "m_Pivot": "{x: 0.5, y: 0.5}"
      },
      "2059307472": {
        "m_Enabled": "0",
        "m_RaycastTarget": "0",
        "m_Sprite": "guid:ed2b35ab1ba9db746b58a772e9f3c4f8"
      },
      "779041110": {
        "m_AnchorMin": "{x: 0, y: 0}",
        "m_AnchorMax": "{x: 1, y: 1}",
        "m_AnchoredPosition": "{x: 0, y: -186.76001}",
        "m_SizeDelta": "{x: 0, y: -373.52}",
        "m_Pivot": "{x: 0.5, y: 0.5}"
      },
      "779041111": {
        "m_Enabled": "0",
        "m_Sprite": "{fileID: 0}"
      },
      "631979001": {
        "m_AnchorMin": "{x: 0, y: 0}",
        "m_AnchorMax": "{x: 1, y: 1}",
        "m_AnchoredPosition": "{x: 0, y: 0}",
        "m_SizeDelta": "{x: 0, y: 0}",
        "m_Pivot": "{x: 0.5, y: 0.5}"
      },
      "631979003": {
        "m_Enabled": "0"
      },
      "631979002": {
        "m_Script": "guid:1aa08ab6e0800fa44ae55d278d1423e3",
        "m_Content": "{fileID: 1569109228}",
        "m_Viewport": "{fileID: 1609138555}",
        "m_Horizontal": "0",
        "m_Vertical": "1",
        "m_HorizontalScrollbar": "{fileID: 392758401}",
        "m_VerticalScrollbar": "{fileID: 966682480}"
      },
      "1609138555": {
        "m_AnchorMin": "{x: 0, y: 0}",
        "m_AnchorMax": "{x: 0, y: 0}",
        "m_AnchoredPosition": "{x: 0, y: 0}",
        "m_SizeDelta": "{x: 0, y: 0}",
        "m_Pivot": "{x: 0, y: 1}"
      },
      "1609138556": {
        "m_Script": "guid:31a19414c41e5ae4aae2af33fee712f6",
        "m_ShowMaskGraphic": "0"
      },
      "1609138557": {
        "m_RaycastTarget": "1",
        "m_Type": "1"
      },
      "1569109228": {
        "m_AnchorMin": "{x: 0, y: 1}",
        "m_AnchorMax": "{x: 1, y: 1}",
        "m_AnchoredPosition": "{x: 0, y: 0}",
        "m_SizeDelta": "{x: 0, y: 0}",
        "m_Pivot": "{x: 0, y: 1}"
      },
      "1569109229": {
        "m_Script": "guid:8a8695521f0d02e499659fee002a26c2",
        "m_CellSize": "{x: 900, y: 350}",
        "m_Spacing": "{x: 0, y: 0}",
        "m_Constraint": "0",
        "m_StartAxis": "0"
      },
      "1569109230": {
        "m_Script": "guid:3245ec927659c4140ac4f8d17403cc18",
        "m_HorizontalFit": "0",
        "m_VerticalFit": "1"
      },
      "1569109231": {
        "m_Script": "guid:ecc1bd809a0b4426b342f21759819cf7",
        "sfxName": "sfx_ui_tap"
      },
      "255620951": {
        "m_Script": "guid:334503db05d21c042a9e1e37cd48bfc8",
        "returnButton": "{fileID: 1154716774}",
        "listOfRewards": "{fileID: 141977480}",
        "playerListOfRewards": "{fileID: 255620952}"
      },
      "255620952": {
        "m_Script": "guid:298dcc34768141b385b7bed981e7f7f8"
      },
      "141977480": {
        "m_Script": "guid:0ab6bd311ee842209c38c119147ffe61",
        "rewardPrefab": "{fileID: -1211418679382914486, guid: 7559f650bd35eb94ea8da74481a5f793, type: 3}",
        "rewardsContainer": "{fileID: 1569109228}"
      }
    }
  },
  "capture": {
    "fresh_dir": "Temp/screen-captures/ballpass",
    "baseline_dir": "Docs/art/verify/ballpass/capture",
    "sizes": [
      "900x1900",
      "900x1600",
      "900x1950"
    ],
    "states": [
      {
        "id": "ballpass",
        "show": [
          84979715
        ],
        "hide": []
      }
    ],
    "diff": {
      "pixel_tolerance": 16,
      "bad_ratio_max": 0.005,
      "mean_abs_max": 2.0
    },
    "probes": [
      {
        "state": "ballpass",
        "rect": [
          -395,
          -490,
          40,
          24
        ],
        "rgb": [
          [
            37,
            78
          ],
          [
            5,
            41
          ],
          [
            38,
            85
          ]
        ],
        "min_fraction": 0.9,
        "why": "backdrop ground libre abajo-izquierda (fuera de pill/dock/island); rect movido desde [-380,-520] porque tocaba el blob teal; rangos medidos del backdrop aprobado en P1a sobre 3 tamanos (H=1900/1600/1950, inset 2 px); P3: piso B 45->38 porque 1 px del rect en 900x1600 (39,28,43) caia 2 puntos debajo del piso"
      },
      {
        "state": "ballpass",
        "rect": [
          264,
          784,
          24,
          16
        ],
        "rgb": [
          [
            35,
            71
          ],
          [
            8,
            41
          ],
          [
            43,
            77
          ]
        ],
        "min_fraction": 0.9,
        "why": "backdrop ground libre arriba-derecha (fuera de la placa de titulo); rect movido desde [380,690] porque tocaba el blob teal; rangos medidos del backdrop aprobado en P1a sobre 3 tamanos (H=1900/1600/1950, inset 2 px)"
      },
      {
        "state": "ballpass",
        "rect": [
          53,
          677,
          20,
          10
        ],
        "rgb": [
          [
            200,
            255
          ],
          [
            200,
            255
          ],
          [
            200,
            255
          ]
        ],
        "min_fraction": 0.9,
        "why": "client MB brand logo white letter fill (title) visible in ballpass state"
      },
      {
        "state": "ballpass",
        "rect": [
          121,
          734,
          14,
          10
        ],
        "rgb": [
          [
            200,
            255
          ],
          [
            90,
            170
          ],
          [
            0,
            80
          ]
        ],
        "min_fraction": 0.9,
        "why": "client MB brand logo orange splash (title) visible in ballpass state"
      },
      {
        "state": "ballpass",
        "rect": [
          -190,
          537,
          30,
          20
        ],
        "rgb": [
          [
            195,
            255
          ],
          [
            80,
            165
          ],
          [
            0,
            60
          ]
        ],
        "min_fraction": 0.9,
        "why": "relleno de la pestana naranja activa de tabs (izquierda, cuerpo bajo, lejos de squiggle/gloss)"
      },
      {
        "state": "ballpass",
        "rect": [
          202,
          520,
          24,
          20
        ],
        "rgb": [
          [
            15,
            75
          ],
          [
            5,
            50
          ],
          [
            20,
            70
          ]
        ],
        "min_fraction": 0.9,
        "why": "relleno de la pestana oscura inactiva de tabs (#261528), lejos de squiggles/dots"
      },
      {
        "state": "ballpass",
        "rect": [
          -268,
          320,
          26,
          20
        ],
        "rgb": [
          [
            190,
            255
          ],
          [
            0,
            70
          ],
          [
            45,
            130
          ]
        ],
        "min_fraction": 0.9,
        "why": "marmol magenta de la isla (#E81356) a la izquierda del anillo"
      },
      {
        "state": "ballpass",
        "rect": [
          0,
          421,
          10,
          4
        ],
        "rgb": [
          [
            190,
            250
          ],
          [
            175,
            235
          ],
          [
            160,
            222
          ]
        ],
        "min_fraction": 0.9,
        "why": "banda bone del anillo arriba del centro (#E2D2C4), entre los bordes ink"
      },
      {
        "state": "ballpass",
        "rect": [
          2,
          148,
          12,
          8
        ],
        "rgb": [
          [
            140,
            220
          ],
          [
            15,
            95
          ],
          [
            65,
            145
          ]
        ],
        "min_fraction": 0.9,
        "why": "relleno magenta del nodo central del track (#B53268), lejos de gloss y contorno"
      },
      {
        "state": "ballpass",
        "rect": [
          -372,
          -694,
          24,
          10
        ],
        "rgb": [
          [
            35,
            85
          ],
          [
            15,
            55
          ],
          [
            40,
            90
          ]
        ],
        "min_fraction": 0.9,
        "why": "cuerpo de la banda dock plum a la izquierda de la pill (#3B223F), lejos de specks"
      },
      {
        "state": "ballpass",
        "rect": [
          -158,
          -668,
          32,
          16
        ],
        "rgb": [
          [
            200,
            255
          ],
          [
            80,
            165
          ],
          [
            0,
            60
          ]
        ],
        "min_fraction": 0.9,
        "why": "cuerpo naranja glossy de la pill abajo-izquierda (gradiente #F3750E/#EF5B01), lejos de gloss/check"
      },
      {
        "state": "ballpass",
        "rect": [
          15,
          -654,
          10,
          10
        ],
        "rgb": [
          [
            190,
            250
          ],
          [
            175,
            232
          ],
          [
            158,
            218
          ]
        ],
        "min_fraction": 0.9,
        "why": "glifo bone del check de la pill (#E7D2BD) sobre su brazo ascendente"
      }
    ]
  }
}
```
