# Defeat — gate de captura de un estado (defeat, kit v1.2)

Change: **implementa la pantalla de derrota** (`derrota`, tarea 4.x / PR P3), panel `GameOverPanel`
de `Assets/Scenes/Game.unity`.
Contrato: `Docs/art/screens/defeat.md` (bloque `capture`).
Herramienta: `Assets/Editor/ArtContract/UiScreenCapture.cs` (kit de captura **v1.2**, sin cambios).
Gate: `python tools/art/check_screen.py --screen defeat --captures`.

Baselines congelados: `Docs/art/verify/defeat/capture/defeat_<W>x<H>.png` (3 PNG).
Capturas frescas: `Temp/screen-captures/defeat/` (ignorado por git).

**Refresh 2026-12-21 (change `resultados`)**: la placa `ui_defeat_title_01` ya no lleva la barra
bone placeholder (SVG re-rasterizado, mismo id/path/px/GUID, re-aprobada 2026-12-21) y
`GameOverPanel/TitlePlate` suma el TMP `TitleText` `"DEFEAT"` 56 pt blanco `#FFFFFF` con la brand
font `MatchBallance Display SDF` (brand SDF renderiza en TMP; no hizo falta el fallback
LiberationSans). Se instalaron 3 baselines nuevas con `Capture("defeat", true, null)` el
2026-12-21 y las 3 frescas `Capture("defeat", false, null)` de la misma sesion quedaron
byte-identicas (sin hashes de captura en este README, DRL-4). Las baselines viejas (con barra)
quedan reemplazadas. Detalle en la seccion **Refresh `resultados`**.

## Metodo

`UiScreenCapture` (namespace `DarkVoid.ArtContract`, v1.2) renderiza la escena real del contrato a
una `RenderTexture` WxH ARGB32 depth 24 por la camara del canvas (`Canvas.worldCamera` `519420031`,
Main Camera ortografica): nada de `ScreenCapture` ni del Game view, la resolucion la manda el
contrato.

1. Lee `Docs/art/screens/defeat.md` (unico bloque cercado ```` ```json ````) con `JsonUtility`
   sobre un subconjunto minimo: `scene`, `capture.sizes` (`"900x1900"`...), `capture.states`
   (`[{id, show[], hide[], place[]?}]`), `capture.fresh_dir`, `capture.baseline_dir`. Los
   `probes` los evalua el gate Python.
2. Abre `Assets/Scenes/Game.unity` en `Single` e indexa **todos** los GameObjects y
   RectTransforms de la escena por fileID del YAML (`GlobalObjectId.targetObjectId`, solo objetos
   de escena con `targetPrefabId == 0`; las instancias de prefab como TutorialOverlay quedan
   excluidas).
3. Estado unico `defeat` (kit v1.2):
   - `show: [1564453749, 1796818361]` = root `Canvas_UI` (Canvas orden 51, scaler 900x1900 match 0)
     + hijo inactivo `GameOverPanel` (`m_IsActive: 0` en el YAML);
   - `hide`: las 11 raices visuales de `Game.unity` (`873050376` Canvas_BG, `932947921`
     EventSystem, `1109489078` Virtual Camera, `1002574008` Canvas_UI_In_Game con el HUD,
     `1594678063` Player (1), `413823414` Player (2), `1489016466` GameManager, `1860302738`
     InputPlayer, `1806038872` TimeLineToStart, `1424823045` CheckerOfBallsBalance, `1219948768`
     Matchballance_0). Quedan activos `Main Camera` (`519420028`, necesaria para que
     `camera.Render()` dibuje) y los prefab roots no visuales (TutorialOverlay no dibuja en edit
     mode). `WinPanel` (`664787916`) queda inactivo (no listado);
   - `place: [{"go": 1796818361, "rect_file_id": 1796818362, "anchoredPosition": [0, 0]}]`: no-op
     sobre el RT de `GameOverPanel` que ejercita la ruta `place` de v1.2 (fija y restaura
     `anchoredPosition` en memoria).
   Por tamano: `RenderTexture.GetTemporary(W, H, 24, ARGB32)` en `camera.targetTexture`,
   `Canvas.ForceUpdateCanvases()` + `LayoutRebuilder.ForceRebuildLayoutImmediate(canvasRect)`,
   verifica cada `AspectRatioFitter` activo (`1877100060` en `GameOverPanel`, EnvelopeParent
   `0.5625`; a 900x1600 el rect queda 900x1600, a 900x1900 1068.75x1900 y a 900x1950
   1096.875x1950 -> el backdrop cubre full-bleed), `camera.Render()`, `ReadPixels` a `Texture2D`
   RGBA32, `EncodeToPNG`.
4. Escribe `defeat_<W>x<H>.png` en `capture.fresh_dir` (corrida fresca) o en
   `capture.baseline_dir` (`Capture("defeat", true, null)`).
5. `finally`: restaura el `activeSelf` de cada GO tocado (orden inverso), el `anchoredPosition` de
   cada RT tocado y el `enabled` de cada `AspectRatioFitter`, y reabre la escena de origen desde
   disco. Nunca `SaveScene` ni `AssetDatabase.SaveAssets`: `Assets/` queda intacto.

Negativas duras: no corre en play mode, compilando ni con escena sucia (exit 3); un PNG uniforme
(< 2 colores) es fallo (exit 1).

### Commands

```bash
# Frescas / baseline en el Editor abierto (Unity 6000.3.10f1, pid 2312):
#   Tools > Art Contract > Screen capture > Capture screens (fresh)
#   o llamar UiScreenCapture.Capture("defeat", false, null) / Capture("defeat", true, null)
#   via Unity MCP execute_code (como en esta corrida).
# Frescas / baseline por batch (Editor cerrado):
Unity.exe -batchmode -quit -executeMethod DarkVoid.ArtContract.UiScreenCapture.BatchCaptureScreen \
    -uiScreen defeat
Unity.exe -batchmode -quit -executeMethod DarkVoid.ArtContract.UiScreenCapture.BatchCaptureScreen \
    -uiScreen defeat -uiScreenBaseline

# Gate (estatico + capturas):
python tools/art/check_screen.py --screen defeat --captures
```

Exit codes de `UiScreenCapture`: `0` PASS / `1` error de captura (contrato, GO/RT, camara,
fitter, uniforme, E/S) / `3` estado del editor (play mode, compilando, escena sucia) / `5`
excepcion. `-uiScreenSizes "900x1900,900x1600,900x1950"` pisa `capture.sizes` para una corrida
puntual.

## Estados y tamanos

| Tamano | Que renderiza | Baseline |
|---|---|---|
| 900x1900 | Authoring 9:19. Backdrop full-bleed (rect del fitter 1068.75x1900 centrado: recorte lateral ~84 px por lado de la imagen 1080x1920), chrome centrado a escala 1.0 | `defeat_900x1900.png` |
| 900x1600 | Safe core 9:16. Backdrop exacto 900x1600 (sin recorte), chrome centrado sin recortes | `defeat_900x1600.png` |
| 900x1950 | 9:19.5. Backdrop full-bleed (rect 1096.875x1950, recorte lateral ~98 px por lado), chrome centrado sin estirar | `defeat_900x1950.png` |

Los 3 PNG son RGBA8 900xW, alpha 255 en el 100% de los pixeles. En esta corrida las 3 frescas
(`Capture("defeat", false, null)`) salieron **byte-identicas** a los 3 baselines
(`Capture("defeat", true, null)`), ambos del 2026-12-19 sobre el Editor abierto (pid 2312).

## Que muestran los baselines (inspeccion visual vs v14/defeat.jpg)

El estado `defeat` muestra **solo** el panel de derrota sobre el backdrop opaco, sin HUD, sin
tablero ni canvas de juego (las 11 raices visuales estan en `hide`):

- Backdrop Layer `ui_defeat_backdrop_01` (1080x1920, candidato A): ground plum calmo y oscuro
  (~(74,34,70)) con olas slate/teal subiendo del borde inferior, blobs oscuros en las esquinas
  inferiores y specks teal/naranja/magenta dispersos; centro 70% libre; full-bleed en los 3
  tamanos (el AspectRatioFitter EnvelopeParent 0.5625 cubre 9:19 y 9:19.5 recortando los lados, y
  encaja exacto en 9:16). Fondo distinto al de Victory (mas calmo, sin splats magenta/naranja).
- Placa de titulo `ui_defeat_title_01` (810x327 en `(0, 562.1)`): slab magenta ondulado con rim
  hot-pink `#EC1853`, contorno ink, gloss, 2 espirales teal + dots, 2 splats naranja + dots, 2
  blobs laterales y 2 drips inferiores; **sin barra placeholder** (2026-12-21): la zona liberada
  es slab magenta limpio y encima va el TMP **"DEFEAT"** 56 pt blanco `#FFFFFF` con la brand font
  `MatchBallance Display SDF`, centrado en canvas `(0, 592.1)` (glifo ~210x39u; contraste 5.1:1
  sobre el magenta central `#D7174F`, 6.2:1 en bordes `#B81545`). Sin texto horneado en el arte.
- Medallon `ui_defeat_medallion_01` (660x660 en `(0, 94.5)`): 4 anillos ink concentricos (r
  262.5..273.5, 287..295, 299..309, 320..330) y disco marmolado teal `#1E9C9E` con blobs naranja
  `#EE761F`, magenta `#D7174F`/`#EC1853` y grietas ink `#1D1012`. Sin personaje.
- 3 fichas `ui_defeat_tokens_01` (530x160 en `(0, -336.3)`): fichas grises agrietadas (disco,
  ameba, escudo) con contorno ink `#201013`, agujeros `#5A3350`, gloss `#CDC2BC` y 3 barras bone
  `#E0D6CD` embebidas.
- Pill primaria `ui_defeat_btn_primary_01` (522x205 en `(0, -550.9)`): pill hot-magenta glossy con
  borde ink y sombra; encima el TMP **"Continue"** 50 pt ink `#1A0E10` (bbox real medido 194x35 px,
  canvas x -97..97, y -533..-568; cuerpo x -241..241, y -606.9..-470.8 -> margenes L144/R144 y
  T62/B39; centrado, legible).
- Pill secundaria `ui_defeat_btn_secondary_01` (304x128 en `(0, -691.8)`): pill gris-teal glossy
  con borde ink y sombra; encima el TMP **"Duplicate coins"** 32 pt ink `#1A0E10` (bbox real medido
  212x29 px, canvas x -106..106, y -680..-709; cuerpo x -136.1..139.3, y -736.6..-658.2 ->
  margenes L30/R33 y T22/B28; una linea, legible). Corrige W-03 de victory (bone-light sobre teal
  daba 2.37:1); ink sobre `#7A9E9E` ~6.5:1 e ink sobre `#EA1450` ~4.2:1.

Diferencias aceptadas vs concepto v14/defeat.jpg: sin personaje; sin texto horneado (el titulo es
el TMP nuevo `"DEFEAT"` sobre la placa sin barra; las fichas siguen con barras bone decorativas;
textos vivos = `"DEFEAT"`, `"Continue"` y `"Duplicate coins"`); las 3 fichas son decorativas (el
oro se acredita al Continuar y se ve en BallPass); backdrop Layer = reinterpretacion de
composicion/paleta (sin cuñas ink de esquinas; olas slate/teal en su lugar); el medallon usa
blobs/grietas vectoriales en vez del marmolado denso del concepto.

## Tolerancias de diff

Contra el baseline, mismo estado y tamano (`capture.diff` del contrato): `pixel_tolerance 16`
(canal a canal, alfa incluido), `bad_ratio_max 0.005` (<= 0.5% de pixeles malos) y
`mean_abs_max 2.0` (media absoluta <= 2.0/255). Sin hashes de captura (DRL-4).

## Probes (`capture.probes` del contrato)

15 probes (2026-12-21), `min_fraction 0.9` (headline 0.13), rects en unidades canvas 900x1900
centradas. Los rangos RGB se midieron en P1a sobre el backdrop aprobado (probes 1-3, mapeando el
rect con el fitter EnvelopeParent 0.5625 en los 3 tamanos, inset 2 px) y sobre los rasters @2x
aprobados (probes 4-15, inset 2 px raster); el probe 5 se fijo en P3 contra el glifo TMP real.
Ajustes de rect documentados respecto de los nominales del design:

- **Probe 3** `[-380,-720,30,20]` -> `[-390,-560,30,16]`: en el backdrop aprobado (candidato A)
  las olas teal/slate del tercio inferior no son invariantes entre tamanos (el mismo rect caia
  sobre teal a 900x1600 y sobre ground a 900x1900/1950); el rect nuevo cae en ground plum limpio
  junto a la pill primaria en los 3 tamanos (RGB real (73..76,33..35,70..72), rango +-12).
- **Probe 8** `[0,362.5,12,10]` -> `[0,362.5,12,8]`: con h=10 el borde redondeado del probe box
  tomaba una fila con antialias del rim sobre el fondo y daba fraccion 0.90 exacta en los 3
  baselines; con h=8 todo el box cae dentro del anillo ink y da 1.0000 (96/96). El rango no
  cambio: (29,14,19) exacto.
- **Probe de la barra bone (4 viejo, `[0,592,180,24]`) retirado** en `resultados` (2026-12-21):
  lo reemplazan el **probe 4** `[164,592,36,20]` (cuerpo magenta limpio en la zona liberada, a la
  derecha del headline; medido ~(210,24,78), gradiente `#D7174F -> #C91A4C`) y el **probe 5**
  `[0,592,300,56]` (cobertura de tinta blanca `#FFFFFF` del TMP `"DEFEAT"`). El probe 5 se fijo
  en P3 contra las 3 baselines reales: 0.2158 / 0.2129 / 0.2162 -> `min_fraction 0.13` (= 0.2129
  - 0.08). El viejo probe 5 (slab magenta bajo la barra) pasa a ser el probe 6 y no toca glifos.
- Probes 1-3, 6-15 sin cambios de rect.

Medicion P3 (2026-12-21, baselines nuevas) sobre los 3 baselines (fraccion por tamano 900x1900 /
900x1600 / 900x1950):

| # | Probe | Rect (canvas) | Que mide | Fraccion 1900 / 1600 / 1950 |
|---|---|---|---|---|
| 1 | backdrop plum arriba-izq | `[-390, 80, 36, 24]` | ground plum `(74,34,71)` fuera del chrome | 1.0000 / 1.0000 / 1.0000 |
| 2 | backdrop plum arriba-der | `[390, 80, 36, 24]` | ground plum | 1.0000 / 1.0000 / 1.0000 |
| 3 | backdrop plum abajo-izq | `[-390, -560, 30, 16]` | ground plum junto a la pill primaria | 1.0000 / 1.0000 / 1.0000 |
| 4 | placa zona liberada | `[164, 592, 36, 20]` | cuerpo magenta limpio `~(210,24,78)` a la derecha del headline | 1.0000 / 1.0000 / 1.0000 |
| 5 | tinta headline DEFEAT | `[0, 592, 300, 56]` | cobertura blanca `#FFFFFF` del TMP 56 pt (min 0.13) | 0.2158 / 0.2129 / 0.2162 |
| 6 | slab magenta | `[-155, 520, 16, 10]` | cuerpo magenta bajo el headline `(198,25,75)` | 1.0000 / 1.0000 / 1.0000 |
| 7 | campo teal medallon | `[-73, 150.5, 26, 26]` | teal limpio `#1E9C9E` `(30,156,158)` (lock) | 1.0000 / 1.0000 / 1.0000 |
| 8 | rim ink medallon | `[0, 362.5, 12, 8]` | rim ink `#1D0E13` `(29,14,19)` arriba | 1.0000 / 1.0000 / 1.0000 |
| 9 | anillo exterior ink | `[-324, 94.5, 8, 12]` | anillo exterior `#1D0E13` izq | 1.0000 / 1.0000 / 1.0000 |
| 10 | barra ficha L | `[-190.6, -337.9, 32, 10]` | barra bone embebida `(224,214,205)` | 1.0000 / 1.0000 / 1.0000 |
| 11 | cuerpo mauve ficha C | `[-24, -315, 16, 16]` | cuerpo `#9C8688` `(157,135,137)` (lock) | 1.0000 / 1.0000 / 1.0000 |
| 12 | cuerpo mauve ficha R | `[217, -315.5, 14, 14]` | cuerpo `#9C8688` (lock) | 1.0000 / 1.0000 / 1.0000 |
| 13 | cuerpo rosa pill primaria | `[-170, -539, 30, 22]` | rosa `#EA1450` a la izq del label (lock) | 1.0000 / 1.0000 / 1.0000 |
| 14 | cuerpo gris-teal pill sec. | `[-118, -686, 14, 18]` | `#7A9E9E` `(122,158,158)` izq del label (lock) | 1.0000 / 1.0000 / 1.0000 |
| 15 | franja baja gris-teal | `[-90, -717, 30, 8]` | `#6C9296..#547A7D` `(103,141,144)` bajo el label (lock) | 1.0000 / 1.0000 / 1.0000 |

14/15 probes dan 1.0000 en los 3 tamanos y el 5 mide 0.2129-0.2162 (`min_fraction 0.13`).
Holgura de los probes 14/15 contra el label real de "Duplicate coins" (bbox canvas x -106..106,
y -680..-709): probe 14 ocupa x -125..-111 (5 px a la izquierda del label) y probe 15 ocupa y
-721..-713 (4 px debajo del label); ambos quedan dentro del cuerpo de la pill y fuera del TMP.
Probe 13 ocupa x -185..-155, lejos del label "Continue" (x -97..97).

### Re-medicion S1b — tipografia de marca (2026-12-27)

Baselines regeneradas (3 PNG) tras el rollout tipografico S1b: los 19 TMP de `Game.unity` pasan
a `MatchBallance Display SDF` Regular (`m_fontAsset` `{fileID: 11400000, guid:
e8d387e46e6028b44be7d3f70cf99724, type: 2}`, `m_sharedMaterial` default de marca `{fileID:
2606188074476775290, guid: e8d387e46e6028b44be7d3f70cf99724, type: 2}`). `expected_fields`
congela `m_fontAsset` + `m_sharedMaterial` de marca en `Continue` `1616301572` y `Duplicate
coins` `1094079064`; `TitleText` `1877100038` ya era de marca. Tamanos sin retune (50/32/56,
`m_fontStyle 0`). Re-medidos los 15 probes sobre las 3 baselines nuevas: mismos valores que la
tabla de arriba (probe 5 = 0.216/0.213/0.216 ink del headline; resto 1.000; todos PASS,
holgura minima +0.083 sobre `min_fraction`).

Gate: `check_screen.py --screen defeat --captures` -> `CAPTURES checked (3/3 archivos | 1
estado(s) x 3 tamano(s))`, `RESULTADO PASS (0 hallazgos)`, exit 0.

Glifos (900x1900): "Continue" 200x36 px en la pill 522x205; "Duplicate coins" 222x29 px en la
pill 304x128, margen ~41 px por lado; los probes 14/15 (y los demas) siguen fuera del glifo y
sin recorte en los 3 altos. La brand Regular iguala la altura de mayusculas de LiberationSans
Regular (+0-3%) y suma ~2-4% de avance: no hizo falta retune. `TitleText` "DEFEAT" (ya brand)
no cambia.

## Que verifica el gate (`check_screen.py --captures`)

- `CONTRACT` esquema + procedencia + aprobacion; `ASSET-*`/`META-*`/`GUID-REUSED`;
  `WIRE-*` (6 nodos: sprite exacto, RectTransform, fitter, color/preserveAspect/type, labels TMP
  con texto/color/fontSize 50 y 32); `WIRE-LEGACY` (`GameOver.png` guid `1c0f4c96...` ausente de
  `Game.unity`); `INVARIANT-*` (56 `preserve_docs` = 52 + `TitleText` `1877100035-038`, 29 docs
  en `expected_fields` = 25 + GO/RT/CR/TMP del headline, 3 `inactive_gos`, canvas `Canvas_UI`
  orden 51, `tap_sfx_markers: []`); `CAPTURE-*` (existencia, tamano, uniformidad, diff contra
  baseline y los 15 probes).

## Negativos (solo `Temp/`; ningun PNG versionado se toco)

Corridos sobre copias sandbox de defeat en `Temp/neg/root/` con
`check_screen.py --screen defeat --root <sandbox>` (capturas: `--fresh/--baseline` apuntando a una
copia en `Temp/neg/fresh/`):

| Caso | Mutacion | Resultado |
|---|---|---|
| clean | ninguna (sandbox) | exit 0 PASS (0 hallazgos) |
| (a) wiring sprite | `m_Sprite` de TitlePlate con guid `7945b35b...` (sprite de otra pieza) | exit 1 `WIRE-SPRITE ui_defeat_title_01@1877100041` |
| (b) label fontSize | `m_fontSize`/`m_fontSizeBase` de Duplicate `32 -> 50` | exit 1 `WIRE-LABEL-FONTSIZE ui_defeat_btn_secondary_01@1094079064` + `INVARIANT-EXPECTED &1094079064` (fontSize y fontSizeBase) |
| (c) legacy guid | guid `1c0f4c96...` (GameOver) reinsertado en `Game.unity` | exit 1 `WIRE-LEGACY` (+ `INVARIANT` forbidden + `WIRE-SPRITE`) |
| (d) probe | probe 4 con rgb `[0,1]` y baselines reales como frescas/baseline | exit 1 `CAPTURE-PROBE` en 900x1900, 900x1600 y 900x1950 |

Tras cada caso se restauro el sandbox y volvio a exit 0. El repo quedo sin cambios (`git status`
solo muestra este directorio nuevo de baselines/README).

## Gates de P2/P3 (resultados)

- `python tools/art/check_screen.py --screen defeat` -> PASS (0 hallazgos).
- `python tools/art/check_screen.py --screen defeat --no-wiring` -> PASS (0 hallazgos).
- `python tools/art/check_screen.py --screen defeat --captures` -> PASS (0 hallazgos; 3/3
  archivos, 1 estado x 3 tamanos, 14 probes).
- Regresiones `--screen victory|splash|login|mainmenu|ballpass` (estatico y `--captures` con
  frescas nuevas) -> los 5 PASS (0 hallazgos); 15/15 frescas byte-identicas a sus baselines
  (baselines intactos).
- `python tools/art/selftest_screen_kit.py` -> PASS 39/39 (incluye `kit-state-place`,
  `kit-state-place-captures`).
- `python tools/art/selftest_art_gates.py` -> FAIL (25 casos, 4 hallazgos) = baseline declarado.
- `python tools/art/audit_art_manifest.py` -> VIOLACIONES 4 en 2 reglas = baseline; ORPHAN 15
  (14 -> 15: +`ui_result_lose_01.png`); PX-ENTREGA-PENDING 6/6; sin ORPHAN-STALE.
- `python tools/art/check_placeholder_wiring.py --plan` -> FAIL (6 hallazgos) = baseline.
- `python tools/art/check_capture_diff.py --verify-manifest` -> PASS (CAPTURAS 18/18).
- `python tools/art/build_screen.py --screen defeat` -> 14 writes (6 PNG + 6 meta + manifiesto +
  ledger UI +6 filas, 27 -> 33); segunda corrida -> 0 writes.
- `python tools/art/build_screen.py --screen defeat --dry-run` (antes del build) -> 0 writes.
- Greps en `Game.unity`: `&1877100041` == 1, `&1877100051` == 1, `&1877100060` == 1; guid
  `1c0f4c96...` == 0; `22486f09...` == 0; `8febf562...` (Button_UI) == 0 en `Game.unity` y == 14
  en `MainMenu.unity`; fuente TMP `8f586378...` presente en ambos; 970 docs, 0 ids duplicados.

### Refresh `resultados` (2026-12-21)

- `build_screen.py --screen defeat --dry-run` -> `DRIFT ui_defeat_title_01` (unico);
  `--ack-sha ui_defeat_title_01` -> 3 writes (PNG + manifiesto + fila del ledger, fecha
  2026-12-21); segunda corrida -> 0 writes; `.meta` GUID intacto
  (`759b614a73bfe44ad402be2b441757b9`).
- `check_screen.py --screen defeat` y `--no-wiring` -> PASS (0 hallazgos).
- `check_screen.py --screen defeat --captures` -> PASS (0 hallazgos; 3/3 archivos, 1 estado x 3
  tamanos, 15 probes). Frescas `Capture("defeat", false, null)` byte-identicas a las 3 baselines
  nuevas `Capture("defeat", true, null)`.
- `selftest_screen_kit.py` -> PASS 43/43; `selftest_art_gates.py` -> FAIL (25 casos, 4
  hallazgos) = baseline; `audit_art_manifest.py` -> VIOLACIONES 4 en 2 reglas, ORPHAN 25, PX 6/6
  = baseline; `check_placeholder_wiring.py --plan`/`--require-captures` -> PASS;
  `check_placeholders.py` -> 33 GENERATED, 3 bloqueadas, 2 hallazgos = baseline;
  `check_capture_diff.py --verify-manifest` -> PASS. Las otras 14 pantallas con frescas nuevas:
  72/72 PNG byte-identicos a sus baselines.
- Negativos (sandbox `Temp/neg-resultados/` con `--root`, archivos reales intactos):
  `rgba 4294967295 -> 4226208767` en `1877100038` -> `INVARIANT-EXPECTED &1877100038: rgba
  expected 4294967295, actual 4226208767`; borrar el doc TMP / bajar la cobertura del headline
  por debajo del medido -> falla nombrando el fileID / `CAPTURE-PROBE` (ver victory README,
  misma sandbox); sandbox restaurado -> PASS.
- Revision visual (baselines 900x1900 / 1600 / 1950): "DEFEAT" blanco legible sobre el slab
  magenta, brand SDF renderiza en TMP (sin tofu, sin fallback), sin restos de la barra bone,
  centrado en `(0,592.1)`; `Continue` / `Duplicate coins` y resto del panel sin cambios.

## Probe edit-mode (Unity MCP, sin Play)

Con `Game.unity` parcheado abierto en el Editor (sin guardar; `scene.isDirty False`, 0 errores de
compilacion/import; 1 warning interno de MCP sin relacion):

- `GameOverPanel` inactivo (`activeSelf False`); `GameManager.gameOverPanel == GameOverPanel`
  (leido por `SerializedObject`), `youWinPanel == WinPanel` (`activeSelf False`); 27 componentes
  en el subarbol, 0 nulos/scripts faltantes; 5 hijos en orden `Image, TitlePlate, Tokens, Continue,
  Duplicate`; RT `(0,0)/(1,1)` pos `(0,0)` size `(0,0)`; `AspectRatioFitter` `1877100060`
  EnvelopeParent ratio `0.5625` habilitado.
- Imagenes: las 6 resuelven a su sprite `Assets/Art/UI/Defeat/ui_defeat_*.png` con GUID de medio
  (`28bcc1b7...`, `759b614a...`, `ee418406...`, `a7143b57...`, `4fbed11a...`, `7945b35b...`),
  `Simple` (`m_Type 0`), `preserveAspect True`, color blanco; raycast True en backdrop/Continue/
  Duplicate, False en TitlePlate/Medallion/Tokens.
- `Continue`: 1 llamada persistente `RestartApplication@GameManager`; `Duplicate`: 2 llamadas
  persistentes `DuplcateCoins@GameManager` + `SetActive@GameObject` (boolArg False sobre
  `884172399`); ambos interactuables (`m_Transition 1`), `targetGraphic` en su Image.
- TMP: `"Continue"` 50 pt RGBA (0.102, 0.055, 0.063, 1) raycast False; `"Duplicate coins"` 32 pt
  RGBA (0.102, 0.055, 0.063, 1) raycast False.
- RTs: TitlePlate `(0,562.1)` 810x327; Image `(0,94.5)` 660x660; Tokens `(0,-336.3)` 530x160;
  Continue `(0,-550.9)` 522x205; Duplicate `(0,-691.8)` 304x128; todos anchor/pivot 0.5.

## Smoke de Play mode (intento honesto via Unity MCP)

- Entorno: Editor 6000.3.10f1 abierto; `Game.unity` abierto en Play directo (el Editor tiene
  `DevBootstrap`; consola: `[DevBootstrap] ready config=ok inventory=reused ... session=prelude
  transition=prelude`, `Selected win condition: First to 100 points win`). No aparecieron
  excepciones de arranque en esta corrida (victory habia visto 2 `IndexOutOfRangeException` en
  Play directo; aca no se repitieron).
- `GameOverPanel.SetActive(true)` forzado en runtime (lo que hace `ResolveGameOver` al perder):
  panel activo, rect `1068.75x1900` en pantalla 900x1900 (aspecto 0.5625 via fitter), hijos
  activos en sus rects esperados (Image 660x660 en (0,94.5), TitlePlate 810x327 en (0,562.1),
  Tokens 530x160 en (0,-336.3), Continue 522x205 en (0,-550.9), Duplicate 304x128 en (0,-691.8)).
- `Duplicate.onClick.Invoke()`: sin excepcion; consola `[FakeAds] Mostrando Rewarded (simulado).`
  y `Duplicate.activeSelf` paso a False (segunda llamada persistente `SetActive(false)`). El
  callback asincrono del rewarded simulado no se observo; la acreditacion del multiplicador no es
  verificable en este entorno (limitacion del ad simulado, no del panel).
- `Continue.onClick.Invoke()`: sin excepcion; 4 s despues la escena activa en Play era
  `Assets/Scenes/BallPass.unity` (cargo via `RestartApplication` -> `AddCoinsAndLoadScene`).
  BallPass logueo los errores esperados de entrar directo sin pasar por Lobby (`Service
  Commander.ICommandQueue not found`, `Service IRewardFactoryService not found`); el oro
  acreditado fue el de la partida recien iniciada (no se jugo una partida real, no se verifico un
  monto > 0).
- Cierre: Play detenido via MCP; `Game.unity` sin cambios en disco; Editor reabrio `Login.unity`
  desde disco en estado limpio (`dirty False`), consola limpiada. La prueba de flujo completo
  Login real -> ... -> Game -> perder jugando -> ver el panel sin forzarlo -> Continuar/Duplicar
  queda **manual** (requiere sesion/red reales; fuera del entorno dev).

## Smoke Play — reveal + guarda (2026-12-21, change `resultados`)

Evidencia y metodo en `Docs/art/verify/resultados/play-smoke/smoke-log.md`; capturas
`03_pve_lose_fade_0.13s.png` y `04_pve_lose_full_1.00s.png`. Mismo metodo que victory
(`Time.captureFramerate = 60`; `ResolveGameOver(WinResult(p2, p1))` con `Player._coins = 23`;
clicks por `ExecuteEvents`). Medido: t=0 `GameOverPanel` activo (`WinPanel` inactivo),
`CanvasGroup.alpha 0.000`, botones False; t=0.126 alpha 0.604; t=0.350 alpha 1.000, botones
False, clicks Continue y Duplicate ignorados (`Duplicate.activeSelf` sigue True); t=0.752 guarda
vencida y en ese frame los clicks del callback (previsto a 0.70, frame jitter) actuaron:
Duplicate -> `activeSelf False` (rewarded mock fijo `_multiplier=2`), Continue -> splash ->
`BallPass` a t=3.60 con `GOLD +46` (23 x 2). Honesto: en derrota el click con evidencia limpia
"durante la guarda" es el de t=0.350; en victory hay clicks bloqueados a 0.323 y 0.726 y armado a
0.822. Consola sin errores de `GameManager` (solo ruido conocido del prelude). No cubierto:
timing en dispositivo real, toque fisico, audio audible (ver smoke-log).

## Re-baseline

```bash
# Editor abierto via MCP/execute_code:
#   DarkVoid.ArtContract.UiScreenCapture.Capture("defeat", true, null)
# o batch con el Editor cerrado:
Unity.exe -batchmode -quit -executeMethod DarkVoid.ArtContract.UiScreenCapture.BatchCaptureScreen \
    -uiScreen defeat -uiScreenBaseline
python tools/art/check_screen.py --screen defeat --captures   # exit 0
git add Docs/art/verify/defeat/capture && git commit -m "docs(ui): refresh defeat capture baselines"
```

Re-baseline solo cuando un cambio **legitimo** de contrato/escena/arte cambia la imagen esperada
(y en el mismo PR se actualizan probes/README si hace falta). Si el diff falla sin cambio de
codigo, primero mirar la captura fresca: un layout roto no se "arregla" re-baselineando.

## Maquina / version

- Unity **6000.3.10f1** (Unity 6.3 LTS), Windows Editor, proyecto MatchBall, Editor pid 2312.
- Commits de origen: P1a `d3906c3` (contrato + SVG + approved), P1b `f11abcc` (wave v26), P2a
  `3cd3a33` (Game.unity + `Assets/Art/UI/Defeat/` + build + ledger), P2b `8015626` (retiro v1
  `ui_result_lose_01`); este P3a agrega baselines x3, ajuste h 10->8 del probe 7 y este README.
- Baselines originales 2026-12-19 (`Capture("defeat", true, null)` sobre `Assets/Scenes/Game.unity`
  del commit `3cd3a33` (P2a) + `8015626` (P2b)); **refresh 2026-12-21** (change `resultados`,
  commits `62fb223`/`05a4126`/`fa2d2d0`): `Capture("defeat", true, null)` reescribio los 3 PNG y
  `Capture("defeat", false, null)` de la misma sesion quedo byte-identico. PNG RGBA8 900xW
  (alpha 255 en el 100% de los pixeles).
- Los pixeles de UI renderizada pueden variar levemente entre GPU/driver/version de Unity: por
  eso el gate usa tolerancia (0.5% pixeles malos, mean abs <= 2.0) + probes, no hashes. Si otra
  maquina da drift sistematico, re-baselinear ahi y anotar la maquina en este README.

## Limites declarados (A1-A8 y notas de captura)

- **A1**: el titulo es el TMP `"DEFEAT"` 56 pt blanco con la brand font `MatchBallance Display
  SDF` sobre la placa sin barra (2026-12-21); las 3 fichas siguen con barras bone placeholder
  decorativas (sin TMP de montos; no se inventa texto adicional ni localizacion). El fallback
  documentado (LiberationSans SDF bold) no hizo falta: la SDF renderizo en TMP.
- **A2**: las 3 fichas son decorativas; el oro se acredita al Continuar (`AddCoinsAndLoadScene`)
  y se ve en BallPass, no en el panel.
- **A3**: backdrop Layer = reinterpretacion de paleta/composicion del concepto (candidato A de la
  wave v26; ground plum mas claro que el concepto y sin cuñas ink de esquinas: olas slate/teal).
- **A4**: el PvP local usa los mismos paneles `WinPanel`/`GameOverPanel` (P1-framed a proposito,
  portrait lock); la regla "resultado PvP en horizontal" queda fuera de alcance.
- **A5**: aprobacion `maintainer (auto-delegated)` 2026-12-19; wave v26 produccion, wave
  v27-verify capturas reales; referencia `v14/defeat.jpg`.
- **A6**: `"Duplicate coins"` a 32 pt (en vez de 50) para entrar en la pill 304x128; `"Continue"`
  50 pt en 522x205; ambos labels en ink `#1A0E10` (corrige W-03 de victory).
- **A7**: `GameManager` agrega reveal/guard en runtime (CanvasGroup runtime + DOTween/UniTask,
  0 campos serializados nuevos, 0 cambios de YAML ni del doc `1489016467`) desde el change
  `resultados`; sin tocar `WinPanel`/`TutorialOverlay`/HUD; sin reordenar paneles como Canvas
  roots; kit v1.2 sin cambios (0 archivos del kit en el diff). El timing (fade 0.25 s + guarda
  0.75 s) NO lo cubren las capturas edit-mode: se verifica por Play smoke.
- **A8**: retiro v1 documentado solo de `ui_result_lose_01` (`Assets/Sprites/GameOver.png`): PNG y
  `.meta` quedan; `YouWin.png` ya fue retirado por victory; `Button_UI.png` y la fuente TMP siguen
  compartidas.
- **A9**: primer uso en escena de la brand font `MatchBallance Display SDF` (`e8d387...`) en
  `TitleText`; sin outline (blanco sobre magenta central `#D7174F` = 5.1:1; bordes `#B81545` =
  6.2:1; bone-light daba 4.2:1 y se descarto). El candidato de placa con barra (v26) queda
  superado; wave de produccion `resultados` = v63, verificacion = v64-verify. **Desviacion
  declarada**: el design tabulaba `local (0,-30)` (canvas 532.1); el eje real de la barra
  retirada es canvas 592.1 = `local (0,+30)` (signo de y local de Unity), donde se centro el TMP.
- **Empates**: sin estado `DRAW` (no existe en `WinResult`; TimeAttack empata a P1, en PvP
  `PvPWinner` faltante => izquierda gana) — diferido, documentado.
- **Captura edit-mode**: el panel se renderiza con el layout estatico del YAML (sin `Awake` de
  `GameManager`, sin animaciones/transiciones); el estado `defeat` oculta el juego con el `hide`
  de 11 raices porque la captura renderiza toda la escena vista por `main camera`.
- **DRL-4**: este README no contiene ningun hash 64-hex; el bloque `capture` del contrato no
  guarda hashes de capturas (solo `provenance.approved_sha256` de piezas aprobadas, que es
  provenance de arte, no de capturas); ningun baseline ni la wave v27-verify se referencian por
  hash.
