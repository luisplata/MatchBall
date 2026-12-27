# Victory — gate de captura de un estado (victory, kit v1.2)

Change: **implementa la pantalla de victoria** (`victoria`, tarea 4.x / PR P3), panel `WinPanel`
de `Assets/Scenes/Game.unity`.
Contrato: `Docs/art/screens/victory.md` (bloque `capture`).
Herramienta: `Assets/Editor/ArtContract/UiScreenCapture.cs` (kit de captura **v1.2**).
Gate: `python tools/art/check_screen.py --screen victory --captures`.

Baselines congelados: `Docs/art/verify/victory/capture/victory_<W>x<H>.png` (3 PNG).
Capturas frescas: `Temp/screen-captures/victory/` (ignorado por git).

**Refresh 2026-12-21 (change `resultados`)**: la placa `ui_victory_title_01` ya no lleva la barra
bone placeholder (SVG re-rasterizado, mismo id/path/px/GUID, re-aprobada 2026-12-21) y
`WinPanel/TitlePlate` suma el TMP `TitleText` `"VICTORY"` 60 pt ink `#1A0E10` con la brand font
`MatchBallance Display SDF` (brand SDF renderiza en TMP; no hizo falta el fallback
LiberationSans). Se instalaron 3 baselines nuevas con `Capture("victory", true, null)` el
2026-12-21 (Edit 6000.3.10f1) y las 3 frescas `Capture("victory", false, null)` de la misma
sesion quedaron byte-identicas (sin hashes de captura en este README, DRL-4). Las baselines
viejas (con barra) quedan reemplazadas. Detalle en la seccion **Refresh `resultados`**.

## Metodo

`UiScreenCapture` (namespace `DarkVoid.ArtContract`, v1.2) renderiza la escena real del contrato a
una `RenderTexture` WxH ARGB32 depth 24 por la camara del canvas (`Canvas.worldCamera` `519420031`,
Main Camera ortografica): nada de `ScreenCapture` ni del Game view, la resolucion la manda el
contrato.

1. Lee `Docs/art/screens/victory.md` (unico bloque cercano ```` ```json ````) con `JsonUtility`
   sobre un subconjunto minimo: `scene`, `capture.sizes` (`"900x1900"`...), `capture.states`
   (`[{id, show[], hide[], place[]?}]`), `capture.fresh_dir`, `capture.baseline_dir`. Los
   `probes` los evalua el gate Python.
2. Abre `Assets/Scenes/Game.unity` en `Single` e indexa **todos** los GameObjects y
   RectTransforms de la escena por fileID del YAML (`GlobalObjectId.targetObjectId`, solo objetos
   de escena con `targetPrefabId == 0`; las instancias de prefab como TutorialOverlay quedan
   excluidas). Es la capacidad nueva v1.2: `show`/`hide` aceptan cualquier GO, root o hijo.
3. Estado unico `victory` (kit v1.2):
   - `show: [1564453749, 664787916]` = root `Canvas_UI` (Canvas orden 51, scaler 900x1900 match 0)
     + hijo inactivo `WinPanel` (`m_IsActive: 0` en el YAML);
   - `hide`: las 11 raices visuales de `Game.unity` (`873050376` Canvas_BG, `932947921`
     EventSystem, `1109489078` Virtual Camera, `1002574008` Canvas_UI_In_Game con el HUD,
     `1594678063` Player (1), `413823414` Player (2), `1489016466` GameManager, `1860302738`
     InputPlayer, `1806038872` TimeLineToStart, `1424823045` CheckerOfBallsBalance, `1219948768`
     Matchballance_0). Quedan activos `Main Camera` (`519420028`, necesaria para que
     `camera.Render()` dibuje) y los prefab roots no visuales (TutorialOverlay no dibuja en edit
     mode);
   - `place: [{"go": 664787916, "rect_file_id": 664787917, "anchoredPosition": [0, 0]}]`: no-op
     sobre el RT de `WinPanel` que ejercita la ruta `place` de v1.2 (fija y restaura
     `anchoredPosition` en memoria).
   Por tamano: `RenderTexture.GetTemporary(W, H, 24, ARGB32)` en `camera.targetTexture`,
   `Canvas.ForceUpdateCanvases()` + `LayoutRebuilder.ForceRebuildLayoutImmediate(canvasRect)`,
   verifica cada `AspectRatioFitter` activo (`1877100020` en `WinPanel`, EnvelopeParent `0.5625`;
   a 900x1600 el rect queda 900x1600, a 900x1900 1068.75x1900 y a 900x1900/1950 el backdrop
   cubre full-bleed), `camera.Render()`, `ReadPixels` a `Texture2D` RGBA32, `EncodeToPNG`.
4. Escribe `victory_<W>x<H>.png` en `capture.fresh_dir` (corrida fresca) o en
   `capture.baseline_dir` (`Capture("victory", true, null)`).
5. `finally`: restaura el `activeSelf` de cada GO tocado (orden inverso), el `anchoredPosition` de
   cada RT tocado y el `enabled` de cada `AspectRatioFitter`, y reabre la escena de origen desde
   disco. Nunca `SaveScene` ni `AssetDatabase.SaveAssets`: `Assets/` queda intacto.

Negativas duras: no corre en play mode, compilando ni con escena sucia (exit 3); un PNG uniforme
(< 2 colores) es fallo (exit 1).

### Commands

```bash
# Frescas / baseline en el Editor abierto (Unity 6000.3.10f1, pid 2312):
#   Tools > Art Contract > Screen capture > Capture screens (fresh)
#   o llamar UiScreenCapture.Capture("victory", false, null) / Capture("victory", true, null)
#   via Unity MCP execute_code (como en esta corrida).
# Frescas / baseline por batch (Editor cerrado):
Unity.exe -batchmode -quit -executeMethod DarkVoid.ArtContract.UiScreenCapture.BatchCaptureScreen \
    -uiScreen victory
Unity.exe -batchmode -quit -executeMethod DarkVoid.ArtContract.UiScreenCapture.BatchCaptureScreen \
    -uiScreen victory -uiScreenBaseline

# Gate (estatico + capturas):
python tools/art/check_screen.py --screen victory --captures
```

Exit codes de `UiScreenCapture`: `0` PASS / `1` error de captura (contrato, GO/RT, camara,
fitter, uniforme, E/S) / `3` estado del editor (play mode, compilando, escena sucia) / `5`
excepcion. `-uiScreenSizes "900x1900,900x1600,900x1950"` pisa `capture.sizes` para una corrida
puntual.

## Estados y tamanos

| Tamano | Que renderiza | Baseline |
|---|---|---|
| 900x1900 | Authoring 9:19. Backdrop full-bleed (rect del fitter 1068.75x1900 centrado: recorte lateral ~84 px por lado de la imagen 1080x1920), chrome centrado a escala 1.0 | `victory_900x1900.png` |
| 900x1600 | Safe core 9:16. Backdrop exacto 900x1600 (sin recorte), chrome centrado sin recortes | `victory_900x1600.png` |
| 900x1950 | 9:19.5. Backdrop full-bleed (rect 1096.875x1950, recorte lateral ~98 px por lado), chrome centrado sin estirar | `victory_900x1950.png` |

Los 3 PNG son RGBA8 900xW, alpha 255 en el 100% de los pixeles. En esta corrida las 3 frescas
(`Capture("victory", false, null)`) salieron **byte-identicas** a los 3 baselines
(`Capture("victory", true, null)`), ambos del 2026-12-19 sobre el Editor abierto (pid 2312).

## Que muestran los baselines (inspeccion visual vs v14/victory.jpg)

El estado `victory` muestra **solo** el panel de victoria sobre el backdrop opaco, sin HUD, sin
tablero ni canvas de juego (las 11 raices visuales estan en `hide`):

- Backdrop Layer `ui_victory_backdrop_01` (1080x1920, candidato A): ground ink-plum oscuro con
  splats magenta/teal/naranja y estrellas en las 4 esquinas; full-bleed en los 3 tamanos (el
  AspectRatioFitter EnvelopeParent 0.5625 cubre 9:19 y 9:19.5 recortando los lados, y encaja
  exacto en 9:16). Fondo distinto al de BallPass (composicion de victoria: magenta a la
  izquierda/derecha/abajo, naranja arriba-derecha/abajo-izquierda, teal de acentos).
- Placa de titulo `ui_victory_title_01` (750x286 en `(0, 559)`): slab naranja ondulado con rim
  hot-pink, contorno ink, gloss, 4 drips (teal/naranja/magenta/naranja) y confeti magenta/teal/
  plum/blanco a los lados; **sin barra placeholder** (2026-12-21): la zona liberada es slab
  naranja limpio y encima va el TMP **"VICTORY"** 60 pt ink `#1A0E10` con la brand font
  `MatchBallance Display SDF`, centrado en canvas `(0, 569)` (glifo ~249x44u; contraste 6.79:1).
  Sin texto horneado en el arte.
- Medallon `ui_victory_medallion_01` (657x657 en `(0, 86.5)`): anillo trenzado de 3 hebras
  (teal arriba, magenta y bone asomando entre las vueltas) en canal ink, con rim ink exterior;
  disco plum `#46324F` con swirl sutil. Sin personaje ni contenido.
- 3 monedas `ui_victory_coins_01` (562x180 en `(0, -365)`): tokens r70 con anillos hot-pink/
  naranja-dorado/teal y nucleo dorado con gloss + chispas; 3 barras bone-light decorativas debajo.
- Pill primaria `ui_victory_btn_primary_01` (552x157 en `(0, -568.5)`): pill naranja glossy con
  halo y borde ink; encima el TMP **"Continue"** 50 pt color ink `#1A0E10` (legible, centrado).
- Pill secundaria `ui_victory_btn_secondary_01` (292x88 en `(0, -709.4)`): pill bicolor plum
  (izq) / teal (der) con borde ink y gloss sutil; encima el TMP **"Duplicate coins"** 32 pt color
  bone-light `#FBE6D3` (entra en una linea, margen ~37 u por lado; legible sobre plum y sobre
  teal; el contraste sobre teal es el menor del par y se acepta, ver Open Questions del design).

Diferencias aceptadas vs concepto v14/victory.jpg: sin personaje; sin texto horneado (el titulo
es el TMP nuevo `"VICTORY"` sobre la placa sin barra; los montos de monedas siguen como barras
bone-light decorativas; textos vivos = `"VICTORY"`, `"Continue"` y `"Duplicate coins"`); las 3
monedas son decorativas (el oro se acredita al Continuar y se ve en BallPass); backdrop Layer es
reinterpretacion de composicion/paleta; el anillo trenzado es vectorial estilizado (3 hebras
onduladas con la teal al frente).

## Tolerancias de diff

Contra el baseline, mismo estado y tamano (`capture.diff` del contrato): `pixel_tolerance 16`
(canal a canal, alfa incluido), `bad_ratio_max 0.005` (<= 0.5% de pixeles malos) y
`mean_abs_max 2.0` (media absoluta <= 2.0/255). Sin hashes de captura (DRL-4).

## Probes (`capture.probes` del contrato)

15 probes (2026-12-21), `min_fraction 0.9` (headline 0.14), rects en unidades canvas 900x1900
centradas. Los rangos RGB se midieron en P1a sobre el backdrop aprobado (probes 1-3, mapeando el
rect con el fitter EnvelopeParent 0.5625 en los 3 tamanos, inset 2 px) y sobre los rasters @2x
aprobados (probes 4-15, inset 1 px; el probe 5 sobre el glifo TMP real en P3). Ajustes de rect
documentados en P1a respecto de los nominales del design:

- **Probe 3** `[-390,-700,30,20]` -> `[-370,-556,30,20]`: en el backdrop aprobado (candidato A)
  el rect nominal tocaba un blob magenta/naranja abajo-izquierda (R hasta 235, fraccion de ground
  ~0.6); el rect nuevo cae en ground oscuro junto a la pill primaria en los 3 tamanos
  (RGB real (34,14,36)..(43,20,45), rango +-8).
- **Probe de la barra bone (4 viejo, `[0,569,180,34]`) retirado** en `resultados` (2026-12-21):
  la barra ya no existe. Lo reemplazan el **probe 4** `[160,569,36,20]` (cuerpo naranja limpio
  en la zona liberada, a la derecha del headline; `(241,123,16)` exacto) y el **probe 5**
  `[0,569,300,60]` (cobertura de tinta ink `#1A0E10` del TMP `"VICTORY"`; rango +-12 sobre
  `(26,14,16)`). El probe 5 se fijo en P3 contra las 3 baselines reales: 0.2294 / 0.2229 /
  0.2301 -> `min_fraction 0.14` (= 0.2229 - 0.08).

Medicion P3 (2026-12-21, baselines nuevas) sobre los 3 baselines (fraccion por tamano 900x1900 /
900x1600 / 900x1950):

| # | Probe | Rect (canvas) | Que mide | Fraccion 1900 / 1600 / 1950 |
|---|---|---|---|---|
| 1 | backdrop ground AR | `[-390, 60, 36, 24]` | ground ink-plum (fuera del chrome) | 1.0000 / 1.0000 / 1.0000 |
| 2 | backdrop ground DR | `[390, 60, 36, 24]` | ground ink-plum | 1.0000 / 1.0000 / 1.0000 |
| 3 | backdrop ground abajo-izq | `[-370, -556, 30, 20]` | ground ink-plum junto a la pill primaria | 1.0000 / 1.0000 / 1.0000 |
| 4 | placa zona liberada | `[160, 569, 36, 20]` | cuerpo naranja `#F17B10` limpio a la derecha del headline | 1.0000 / 1.0000 / 1.0000 |
| 5 | tinta headline VICTORY | `[0, 569, 300, 60]` | cobertura ink `#1A0E10` del TMP 60 pt (min 0.14) | 0.2294 / 0.2229 / 0.2301 |
| 6 | slab naranja | `[-300, 600, 40, 20]` | cuerpo naranja `#F17B10` de la placa a la izquierda del headline | 1.0000 / 1.0000 / 1.0000 |
| 7 | disco medallon | `[0, 86.5, 90, 90]` | disco plum `#46324F` + swirl sutil | 1.0000 / 1.0000 / 1.0000 |
| 8 | anillo teal | `[0, 375, 14, 12]` | hebra teal `#09A9B0` en la cima | 0.9940 / 0.9940 / 0.9940 |
| 9 | token izq | `[-210, -346, 34, 34]` | nucleo dorado-naranja | 1.0000 / 1.0000 / 1.0000 |
| 10 | token centro | `[0, -346, 34, 34]` | nucleo dorado-naranja | 1.0000 / 1.0000 / 1.0000 |
| 11 | token der | `[210, -346, 34, 34]` | nucleo dorado-naranja | 1.0000 / 1.0000 / 1.0000 |
| 12 | barras monedas | `[0, -446.8, 44, 8]` | barra bone-light central | 1.0000 / 1.0000 / 1.0000 |
| 13 | pill primaria | `[-226, -568.5, 36, 22]` | cuerpo naranja de Continue | 1.0000 / 1.0000 / 1.0000 |
| 14 | pill secundaria izq | `[-128, -709.4, 22, 22]` | mitad plum `#46324F` | 1.0000 / 1.0000 / 1.0000 |
| 15 | pill secundaria der | `[128, -709.4, 22, 22]` | mitad teal `#09A9B0` | 0.9979 / 0.9979 / 0.9979 |

12/15 probes dan 1.0000 en los 3 tamanos; el probe 8 (0.9940) pierde ~5 px de borde antialias/AA
de la hebra sobre 572, el 15 (0.9979) ~1 px de AA contra el borde redondeado de la pill y el 5
mide 0.2229-0.2301 (tinta del glifo TMP sobre el rect de 300x60; `min_fraction 0.14`); todos muy
por encima de su minimo.

### Re-medicion S1b — tipografia de marca (2026-12-27)

Baselines regeneradas (3 PNG) tras el rollout tipografico S1b: los 19 TMP de `Game.unity` pasan
a `MatchBallance Display SDF` Regular (`m_fontAsset` `{fileID: 11400000, guid:
e8d387e46e6028b44be7d3f70cf99724, type: 2}`, `m_sharedMaterial` default de marca `{fileID:
2606188074476775290, guid: e8d387e46e6028b44be7d3f70cf99724, type: 2}`). `expected_fields`
congela `m_fontAsset` + `m_sharedMaterial` de marca en `Continue` `2099411412` y `Duplicate
coins` `1754454152`; `TitleText` `1877100034` ya era de marca. Tamanos sin retune (50/32/60,
`m_fontStyle 0`). Re-medidos los 15 probes sobre las 3 baselines nuevas: mismos valores que la
tabla de arriba (probe 5 = 0.229/0.223/0.230 ink del headline; probe 8 = 0.994; probe 15 =
0.998; resto 1.000; todos PASS, holgura minima +0.083 sobre `min_fraction`).

Gate: `check_screen.py --screen victory --captures` -> `CAPTURES checked (3/3 archivos | 1
estado(s) x 3 tamano(s))`, `RESULTADO PASS (0 hallazgos)`, exit 0.

Glifos (900x1900): "Continue" 200x35 px (antes 200x37 con LiberationSans) en la pill 552x157;
"Duplicate coins" 222x28 px (antes 213x29) en la pill 292x88, margen ~35-36 px por lado; sin
recorte en los 3 altos. La brand Regular iguala la altura de mayusculas de LiberationSans
Regular (+0-3%) y suma ~2-4% de avance: no hizo falta retune. `TitleText` "VICTORY" (ya brand)
no cambia.

## Que verifica el gate (`check_screen.py --captures`)

- `CONTRACT` esquema + procedencia + aprobacion; `ASSET-*`/`META-*`/`GUID-REUSED`;
  `WIRE-*` (6 nodos: sprite exacto, RectTransform, fitter, color/preserveAspect/type, labels TMP
  con texto/color/fontSize 50 y 32); `WIRE-LEGACY` (`YouWin.png` guid ausente de `Game.unity`);
  `INVARIANT-*` (60 `preserve_docs` = 56 + `TitleText` `1877100031-034`, 29 docs en
  `expected_fields` = 25 + GO/RT/CR/TMP del headline, 3 `inactive_gos`, canvas `Canvas_UI` orden
  51, `tap_sfx_markers: []`); `CAPTURE-*` (existencia, tamano, uniformidad, diff contra baseline
  y los 15 probes).

## Negativos (solo `Temp/`; ningun PNG versionado se toco)

Corridos sobre copias sandbox de victory en `Temp/victory-negatives/` con
`check_screen.main(["--screen","victory","--root",<sandbox>, ...])` / `build_screen.main(...)`:

| Caso | Mutacion | Resultado |
|---|---|---|
| clean | ninguna (con `--captures`) | exit 0 PASS |
| unapproved | `approval.state = pending` en `ui_victory_title_01` | exit 1 `CONTRACT ui_victory_title_01` |
| sha aprobado | `approved_sha256` en ceros en `ui_victory_medallion_01` | check exit 1 (nombra la pieza); build exit 3 `APPROVED-SHA ui_victory_medallion_01` |
| manifest stale | `sha256` de `ui_victory_coins_01` en `victory.build.json` en ceros | exit 1 (nombra `ui_victory_coins_01`) |
| legacy guid | guid `22486f09...` (YouWin) agregado a `Game.unity` | exit 1 `WIRE-LEGACY` |
| invariante | `m_IsActive: 1` en `MessagesUI` (`1267294489`) | exit 1 `INVARIANT-INACTIVE &1267294489` + `INVARIANT-EXPECTED &1267294489: m_IsActive expected 0, actual 1` |
| wiring sprite | `m_Sprite` de TitlePlate con guid en ceros | exit 1 `WIRE-SPRITE ui_victory_title_01@1877100001` |
| captura faltante | borrar fresca `victory_900x1900.png` | exit 1 `CAPTURE-MISSING victory 900x1900` |
| captura tamano | copiar la fresca 900x1950 sobre la de 900x1900 | exit 1 `CAPTURE-SIZE victory 900x1900` |
| probe | pintar 50x40 px oscuros sobre la pill primaria en la fresca 1900 | exit 1 `CAPTURE-PROBE` (el area es < 0.5% del lienzo: el diff por si solo la tolera; el probe semantico la detecta) |

## Gates de P2/P3 (resultados)

- `python tools/art/check_screen.py --screen victory` -> PASS (0 hallazgos).
- `python tools/art/check_screen.py --screen victory --no-wiring` -> PASS (0 hallazgos).
- `python tools/art/check_screen.py --screen victory --captures` -> PASS (0 hallazgos; 3/3
  archivos, 1 estado x 3 tamanos, 14 probes).
- Regresiones `--screen splash|login|mainmenu|ballpass` (estatico y `--captures` con frescas
  nuevas) -> los 4 PASS (0 hallazgos); baselines de las 4 pantallas sin cambios.
- `python tools/art/selftest_screen_kit.py` -> PASS 39/39 (incluye `kit-state-place`,
  `kit-state-place-captures`).
- `python tools/art/selftest_art_gates.py` -> FAIL (25 casos, 4 hallazgos) = baseline declarado.
- `python tools/art/audit_art_manifest.py` -> VIOLACIONES 4 en 2 reglas = baseline; ORPHAN 14
  (13 -> 14: +`ui_result_win_01.png`); PX-ENTREGA-PENDING 6/6; sin ORPHAN-STALE.
- `python tools/art/check_placeholder_wiring.py --plan` -> FAIL (6 hallazgos) = baseline.
- `python tools/art/check_capture_diff.py --verify-manifest` -> PASS (CAPTURAS 18/18).
- `python tools/art/build_screen.py --screen victory` -> 14 writes (6 PNG + 6 meta + manifiesto +
  ledger); segunda corrida -> 0 writes.
- Greps: `&1877100001` == 1 en `Game.unity`; guid `22486f09...` == 0; `Button_UI.png` guid
  `8febf562...` == 2 en `Game.unity` (GameOverPanel) y == 14 en `MainMenu.unity`.

### Refresh `resultados` (2026-12-21)

- `python tools/art/build_screen.py --screen victory --dry-run` -> `DRIFT ui_victory_title_01`
  (unico); `--ack-sha ui_victory_title_01` -> 3 writes (PNG + manifiesto + fila del ledger,
  fecha 2026-12-21); segunda corrida -> 0 writes; `.meta` GUID intacto
  (`ebee493d51727e852e2e8431fd22c778`).
- `check_screen.py --screen victory` y `--no-wiring` -> PASS (0 hallazgos).
- `check_screen.py --screen victory --captures` -> PASS (0 hallazgos; 3/3 archivos, 1 estado x 3
  tamanos, 15 probes). Frescas `Capture("victory", false, null)` byte-identicas a las 3
  baselines nuevas `Capture("victory", true, null)`.
- `check_screen.py --screen defeat|pvpresult|...` (los otros 16 screens) -> PASS; las otras 14
  pantallas con frescas nuevas (72/72 PNG byte-identicos a sus baselines).
- `selftest_screen_kit.py` -> PASS 43/43; `selftest_art_gates.py` -> FAIL (25 casos, 4
  hallazgos) = baseline; `audit_art_manifest.py` -> VIOLACIONES 4 en 2 reglas, ORPHAN 25, PX 6/6
  = baseline; `check_placeholder_wiring.py --plan` y `--require-captures` -> PASS;
  `check_placeholders.py` -> 33 GENERATED, 3 bloqueadas, 2 hallazgos = baseline;
  `check_capture_diff.py --verify-manifest` -> PASS.
- Negativos (sandbox `Temp/neg-resultados/` con `--root`, archivos reales intactos):
  `m_text VICTORY -> WIN` en `1877100034` -> `INVARIANT-EXPECTED &1877100034: m_text expected
  VICTORY, actual WIN`; `m_fontSize 60 -> 48` -> `INVARIANT-EXPECTED &1877100034: m_fontSize
  expected 60, actual 48`; `m_fontSizeBase 60 -> 48` -> `INVARIANT-EXPECTED &1877100034:
  m_fontSizeBase expected 60, actual 48`; borrar el doc TMP `1877100034` ->
  `INVARIANT-PRESERVE &1877100034: expected doc present in scene, actual missing`; bajar el probe
  5 a `min_fraction 0.30` -> 3 `CAPTURE-PROBE` (0.2294/0.2229/0.2301); mover el probe 4 (cuerpo
  en zona liberada) a `[0,569,60,24]` (zona con glifos) -> 3 `CAPTURE-PROBE`; sandbox restaurado
  -> PASS.
- Revision visual (baselines 900x1900 / 1600 / 1950): "VICTORY" legible en ink sobre el slab
  naranja, brand SDF renderiza en TMP (sin tofu, sin fallback), sin restos de la barra bone,
  centrado en `(0,569)`; `Continue` / `Duplicate coins` y resto del panel sin cambios.

## Probe edit-mode (Unity MCP, sin Play)

Con `Game.unity` abierto en el Editor (sin guardar; `scene.isDirty False`, 0 errores de consola):

- `WinPanel` inactivo (`activeSelf False`), padre `Canvas_UI`; `GameManager.youWinPanel ==
  WinPanel` (via reflexion del campo privado); RT `(0,0)/(1,1)` pos `(0,0)` size `(0,0)`;
  `AspectRatioFitter` EnvelopeParent ratio `0.5625`; hijos en orden `WinImage, TitlePlate, Coins,
  Continue, Duplicate`; 0 scripts faltantes en la escena.
- Imagenes: las 6 resuelven a su sprite `Assets/Art/UI/Victory/ui_victory_*.png` (`Simple`,
  `preserveAspect True`); raycast True en backdrop/Continue/Duplicate, False en TitlePlate/
  Medallion/Coins.
- `Continue`: 1 llamada persistente `RestartApplication@GameManager`; `Duplicate`: 2 llamadas
  persistentes `DuplcateCoins@GameManager` + `SetActive@GameObject`; ambos interactuables con
  `targetGraphic` en su Image.
- TMP: `"Continue"` 50 pt RGBA (0.102, 0.055, 0.063, 1) raycast False; `"Duplicate coins"` 32 pt
  RGBA (0.984, 0.902, 0.827, 1) raycast False.

## Smoke de Play mode (intento honesto via Unity MCP)

- Entorno: Editor 6000.3.10f1 abierto; `Game.unity` abierto en Play directo. El Editor tiene
  `DevBootstrap` (`[DevBootstrap] ready config=ok ... session=prelude transition=prelude`), asi
  que los servicios mockeados existen y `GameManager.Awake/Start` corren (`Selected win condition:
  Time Attack (60 seg)`). Al entrar en Play se registraron 2 `System.IndexOutOfRangeException`
  sin stack en la consola (no mencionan UI ni WinPanel; el juego siguio corriendo) — observacion
  honesta de este entorno de Play directo, no atribuida al restyle (0 cambios de C#; el panel se
  comporta segun el contrato).
- `WinPanel.SetActive(true)` forzado en runtime (lo que hace `ResolveGameOver` al ganar):
  panel activo, `TitlePlate`/`Coins`/`WinImage`/`Continue`/`Duplicate` activos, 6 imagenes con
  sprite resuelto, `WinPanel` rect 1068.75x1900 en pantalla 900x1900 (aspecto 0.5625), labels
  `GetPreferredValues`: "Continue" 200.6x55.9 dentro de 552x157; "Duplicate coins" 217.3x35.8
  dentro de 292x88 (margen ~37 u por lado).
- `Duplicate.onClick.Invoke()`: sin excepcion; el primer evento persistente llego al rewarded
  mock (`[FakeAds] Mostrando Rewarded (simulado).` en consola) y el segundo (`SetActive(false)`)
  oculto `Duplicate` (`dupActive False`). `GameManager._multiplier` quedo en 1 de inmediato
  porque el ad simulado no completo su callback en el mismo frame: la acreditacion del
  multiplicador no es verificable en este entorno (limitacion del ad simulado, no del panel).
- `Continue.onClick.Invoke()`: sin excepcion; `ITransitionService.ShowSplashScreen` corrio y
  `AddCoinsAndLoadScene` termino cargando `Assets/Scenes/BallPass.unity` (escena activa en Play
  5 s despues). BallPass logueo errores esperados de entrar directo sin pasar por Lobby
  (`Service Commander.ICommandQueue not found`, `Service IRewardFactoryService not found`); el
  oro acreditado fue el de la partida recien iniciada (no se jugo una partida real, asi que no
  se verifico un monto > 0).
- Cierre: Play detenido via MCP; `Game.unity` sin cambios en disco (`git status` limpio salvo
  este README); Editor reabrio `Login.unity` desde disco en estado limpio (`dirty False`), sin
  errores de compilacion. La prueba de flujo completo Login real (Google) -> MainMenu -> Matching
  -> Lobby -> Game -> ganar jugando queda **manual** (requiere sesion/red reales; fuera del
  entorno dev).

## Smoke Play — reveal + guarda (2026-12-21, change `resultados`)

Evidencia y metodo en `Docs/art/verify/resultados/play-smoke/smoke-log.md`; capturas
`01_pve_win_fade_0.10s.png` y `02_pve_win_full_1.00s.png`. Editor 6000.3.10f1 + Unity MCP
`execute_code`, Play via prelude dev, `Time.captureFramerate = 60` (frames ~1/60 para medir un
timing de 0.25/0.75 s), trigger `ResolveGameOver(WinResult(p1, p2))` por reflexion con
`Player._coins = 37`; clicks con `PointerEventData` por `ExecuteEvents` (respetan
`IsInteractable`). Medido: t=0 `WinPanel` activo con `CanvasGroup.alpha 0.000`, `interactable
False`, Continue/Duplicate `IsInteractable False`; t=0.102 alpha 0.606; t=0.220 alpha 0.973;
t=0.323 alpha 1.000 y click Continue ignorado; t=0.523/0.726 botones aun False y click a 0.726
ignorado; t=0.822 armado (`interactable True`, botones True; guarda 0.75 s vencida entre 0.73 y
0.82); t=1.109 click Duplicate -> `Duplicate.activeSelf False`; t=1.347 click Continue -> splash
-> `BallPass` a t=3.60 con `GOLD +37` (37 x multiplicador 1). Consola sin errores de
`GameManager` (solo ruido conocido del prelude al cargar BallPass directo). No cubierto: timing
en dispositivo real, toque fisico, audio audible (ver smoke-log).

## Re-baseline

```bash
# Editor abierto via MCP/execute_code:
#   DarkVoid.ArtContract.UiScreenCapture.Capture("victory", true, null)
# o batch con el Editor cerrado:
Unity.exe -batchmode -quit -executeMethod DarkVoid.ArtContract.UiScreenCapture.BatchCaptureScreen \
    -uiScreen victory -uiScreenBaseline
python tools/art/check_screen.py --screen victory --captures   # exit 0
git add Docs/art/verify/victory/capture && git commit -m "docs(ui): refresh victory capture baselines"
```

Re-baseline solo cuando un cambio **legitimo** de contrato/escena/arte cambia la imagen esperada
(y en el mismo PR se actualizan probes/README si hace falta). Si el diff falla sin cambio de
codigo, primero mirar la captura fresca: un layout roto no se "arregla" re-baselinando.

## Maquina / version

- Unity **6000.3.10f1** (Unity 6.3 LTS), Windows Editor, proyecto MatchBall, Editor pid 2312.
- Baselines originales 2026-12-19 (`Capture("victory", true, null)` sobre `Assets/Scenes/Game.unity`
  en el commit `53604c4`); **refresh 2026-12-21** (change `resultados`, commits `62fb223`/
  `05a4126`/`fa2d2d0`): `Capture("victory", true, null)` reescribio los 3 PNG y
  `Capture("victory", false, null)` de la misma sesion quedo byte-identico. PNG RGBA8 900xW
  (alpha 255 en el 100% de los pixeles).
- Los pixeles de UI renderizada pueden variar levemente entre GPU/driver/version de Unity: por
  eso el gate usa tolerancia (0.5% pixeles malos, mean abs <= 2.0) + probes, no hashes. Si otra
  maquina da drift sistematico, re-baselinear ahi y anotar la maquina en este README.

## Limites declarados (A1-A8 y notas de captura)

- **A1**: el titulo es el TMP `"VICTORY"` 60 pt ink con la brand font `MatchBallance Display
  SDF` sobre la placa sin barra (2026-12-21); las 3 monedas siguen con barras bone-light
  placeholder decorativas (sin TMP de montos; no se inventa texto adicional ni localizacion). El
  fallback documentado (LiberationSans SDF bold) no hizo falta: la SDF renderizo en TMP.
- **A2**: las 3 monedas son decorativas; el oro se acredita al Continuar (`AddCoinsAndLoadScene`)
  y se ve en BallPass, no en el panel.
- **A3**: backdrop Layer = reinterpretacion de composicion/paleta del concepto (splats no
  identicos; candidato A de la wave v24).
- **A4**: el PvP local usa los mismos paneles `WinPanel`/`GameOverPanel` (P1-framed a proposito,
  portrait lock); la regla "resultado PvP en horizontal" queda fuera de alcance.
- **A5**: aprobacion `maintainer (auto-delegated)` 2026-12-19; wave v24 produccion, wave
  v25-verify capturas reales; referencia `v14/victory.jpg`.
- **A6**: `"Duplicate coins"` a 32 pt (en vez de 50) para entrar en la pill 292x88; `"Continue"`
  50 pt en 552x157.
- **A7**: `GameManager` agrega reveal/guard en runtime (CanvasGroup runtime + DOTween/UniTask,
  0 campos serializados nuevos, 0 cambios de YAML ni del doc `1489016467`) desde el change
  `resultados`; sin tocar `GameOverPanel`/`TutorialOverlay`/HUD; sin reordenar paneles como
  Canvas roots. El timing (fade 0.25 s + guarda 0.75 s) NO lo cubren las capturas edit-mode
  (estaticas, sin `Awake`/`ResolveGameOver`): se verifica por Play smoke (seccion siguiente).
- **A8**: retiro v1 documentado solo de `ui_result_win_01` (`Assets/Sprites/YouWin.png`): PNG y
  `.meta` quedan; `GameOver.png` queda para derrota; `Button_UI.png` y la fuente TMP siguen
  compartidas.
- **A9**: primer uso en escena de la brand font `MatchBallance Display SDF` (`e8d387...`) en
  `TitleText`; sin outline (ink `#1A0E10` sobre naranja `#F17B10` = 6.79:1). El candidato de
  placa con barra (v24) queda superado; wave de produccion `resultados` = v63 (previews + mocks
  con brand TTF), verificacion = v64-verify. **Desviacion declarada**: el design tabulaba
  `local (0,-10)` (canvas 549); el eje real de la barra retirada es canvas 569 = `local (0,+10)`
  (signo de y local de Unity), donde se centro el TMP.
- **Empates**: sin estado `DRAW` (no existe en `WinResult`; TimeAttack empata a P1, en PvP
  `PvPWinner` faltante => izquierda gana) — diferido, documentado.
- **Captura edit-mode**: el panel se renderiza con el layout estatico del YAML (sin `Awake` de
  `GameManager`, sin animaciones/transiciones); el estado `victory` oculta el juego con el `hide`
  de 11 raices porque la captura renderiza toda la escena vista por `main camera`.
- **DRL-4**: este README no contiene ningun hash 64-hex; el bloque `capture` del contrato no
  guarda hashes de capturas (solo `provenance.approved_sha256` de piezas aprobadas, que es
  provenance de arte, no de capturas); ningun baseline ni la wave v25-verify se referencian por
  hash.
