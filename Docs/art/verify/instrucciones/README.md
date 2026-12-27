# Instrucciones — gate de captura del overlay TutorialOverlay (4 estados, kit v1.3, target .prefab)

Change: **implementa pantalla de instrucciones** (`instrucciones`, P3).
Target: `Assets/Prefabs/UI/TutorialOverlay.prefab` (instancia `240425793` de `Assets/Scenes/Game.unity`
bajo `Canvas_UI`; el prefab NO se toca en P3 y `Game.unity` queda sin diff).
Contrato: `Docs/art/screens/instrucciones.md` (bloque `capture`: `stage`, 3 tamanos, 4 estados por
path, diff 16/0.005/2.0, 17 probes; 12 piezas, 13 nodos, 143 `preserve_docs`, 17 docs en
`expected_fields`, `sprite_fields` de `TutorialStepDots`).
Herramienta: `Assets/Editor/ArtContract/UiScreenCapture.cs` (**kit v1.3**, rama `CapturePrefab`).
Gate: `python tools/art/check_screen.py --screen instrucciones --captures`.

Baselines congelados: `Docs/art/verify/instrucciones/capture/` (12 PNG, `RGBA` 900xH).
Capturas frescas: `Temp/screen-captures/instrucciones/` (ignorado por git). Sin hashes de captura
(DRL-4): la evidencia es tolerancia de diff + probes.

## Metodo (kit v1.3: escena temporal en memoria)

`UiScreenCapture` (namespace `DarkVoid.ArtContract`, v1.3) detecta que `scene` termina en
`.prefab` (sonda de `scene` sobre el bloque json) y deriva a `CapturePrefab`; el flujo escena
v1.2 (`Capture`) queda intacto. Nada de `ScreenCapture` ni del Game view: la resolucion la manda el
contrato.

1. Lee `Docs/art/screens/instrucciones.md` (unico bloque cercado ```` ```json ````) con
   `JsonUtility`: `scene`, `pieces[{id,output,px}]`, `capture.stage {backdrop_piece, background}`,
   `capture.sizes`, `capture.states[{id, show[], hide[], place[]?}]`, `fresh_dir`, `baseline_dir`.
   `ValidatePrefabContract` espeja el schema v1.3 (stage obligatorio, backdrop existente en
   `pieces`, paths strings, `place` sin `rect_file_id`).
2. Arma una escena nueva vacia EN MEMORIA (`EditorSceneManager.NewScene(EmptyScene, Single)`),
   nunca `SaveScene`/`SaveAssets`:
   - `StageCamera`: Camera ortografica, `clearFlags SolidColor`, backgroundColor =
     `stage.background` `[0.02, 0.01, 0.02]`, orthographicSize 10, near 0.3, far 1000,
     cullingMask -1, posicion `(0, 0, -1.428)`.
   - `StageCanvas`: Canvas ScreenSpaceCamera (`worldCamera` = StageCamera, plane 100,
     sortingOrder 51), CanvasScaler ScaleWithScreenSize `900x1900` match 0, GraphicRaycaster.
   - `StageBackdrop`: GO full-stretch (0..1) con Image del sprite de
     `pieces[ui_instrucciones_backdrop_01].output` (`Assets/Art/UI/Instrucciones/ui_instrucciones_backdrop_01.png`),
     color blanco, `m_Type 0`, raycast off, + AspectRatioFitter `EnvelopeParent` `aspectRatio 0.5625`.
   - Instancia NO destructiva del prefab (`PrefabUtility.InstantiatePrefab`) bajo `StageCanvas`.
3. Indexa la instancia por path de jerarquia root-inclusive (`TutorialOverlay`,
   `TutorialOverlay/Panel`, ..., `TutorialOverlay/Panel/Dots/Dot_3`; 36 GOs, nombres unicos).
4. Por estado (acumulativo, sin reset): prende `show`, apaga `hide`, aplica `place`
   (`{go: <path>, anchoredPosition: [x, y]}` fija el `RectTransform` del GO en memoria).
5. Por tamano: reutiliza `RenderState` (RenderTexture temporal WxH ARGB32 depth 24, enlazada a la
   camara del stage -> el Canvas mide WxH, `ForceUpdateCanvases`, rebuild, verificacion de
   `AspectRatioFitter` activos, `camera.Render()`, `ReadPixels`, `EncodeToPNG`). Escribe
   `<state>_<W>x<H>.png` en `fresh_dir` o `baseline_dir`.
6. `finally`: restaura `activeSelf`/`anchoredPosition`/`enabled` y reabre la escena de origen
   (`Game.unity`, que estaba abierta y limpia) desde disco; si no habia origen, deja escena
   vacia. `git status` no cambia bajo `Assets/` tras capturar.

### Commands

```bash
# Ejecutado en el Editor abierto (Unity 6000.3.10f1, Game.unity limpia) via Unity MCP execute_code:
#   DarkVoid.ArtContract.UiScreenCapture.Capture("instrucciones", true, null)   -> baseline (exit 0)
#   DarkVoid.ArtContract.UiScreenCapture.Capture("instrucciones", false, null)  -> frescas (exit 0)
# Batch (con el Editor cerrado; en esta sesion el Editor tenia el proyecto abierto y el batch se
# niega: "another Unity instance is running with this project open"):
Unity.exe -batchmode -quit -executeMethod DarkVoid.ArtContract.UiScreenCapture.BatchCaptureScreen \
    -uiScreen instrucciones -uiScreenBaseline
Unity.exe -batchmode -quit -executeMethod DarkVoid.ArtContract.UiScreenCapture.BatchCaptureScreen \
    -uiScreen instrucciones

# Gate (estatico + capturas):
python tools/art/check_screen.py --screen instrucciones --captures
```

Resultados de esta corrida: `Capture("instrucciones", true, null)` = **0** (12 capturas, 0 fallos,
log `captura instrucciones: prefab Assets/Prefabs/UI/TutorialOverlay.prefab · stage backdrop
ui_instrucciones_backdrop_01 · 4 estado(s) x 3 tamano(s) · salida
Docs/art/verify/instrucciones/capture (baseline)`), `Capture("instrucciones", false, null)` = **0**
(12 capturas, 0 fallos). Sin `FITTER-NOT-UPDATED` ni PNG uniformes. `check_screen --captures` =
**PASS** (12/12, diff 0.00% en los 12, 17/17 probes en los 3 tamanos).

## Estados y tamanos

| Estado | Que muestra (edit mode) | Baselines |
|---|---|---|
| `step_drop` | Burbuja `Panel` (plum + marco ink + pantalla bokeh) con copy "SOLTÁ UNA BOLA…" + 4 dots (Dot_0 active magenta; Dot_1..3 normal teal alpha 0.45), `CalloutLeft` (mano teal izquierda + caption pill "< IZQUIERDA") en `[-320,-150]`, `SkipButton` (capsula bone + knob naranja + "Saltar" ink) en su posicion de diseno `(485,348)` anclada abajo-izq; `DropGroup` visible, Match/Balance/Close ocultos | `step_drop_900x1900.png`, `step_drop_900x1600.png`, `step_drop_900x1950.png` |
| `step_balance` | Copy "MANTENÉ EL EQUILIBRIO…" (`BalanceGroup`), `CalloutRight` (mano teal derecha + caption pill "DERECHA >") en `[320,-150]`; `DropGroup` y `CalloutLeft` ocultos | `step_balance_900x{1900,1600,1950}.png` |
| `step_close` | `Dim` (velo ink alpha 0.8 sobre el backdrop), copy "LISTO…" y pill naranja glossy "Continuar" (ink 34) en `CloseGroup`; sin callouts | `step_close_900x{1900,1600,1950}.png` |
| `retry` | `Dim` + `RetryPanel` (modal 780x420 con bokeh, copy "CASI…" TMP blanco 38, pill naranja "Reintentar" ink 34); `Panel` oculto; `SkipButton` sigue visible | `retry_900x{1900,1600,1950}.png` |

Los 3 tamanos miden `900x1900`, `900x1600` (safe core) y `900x1950`. El canvas centra `(0,0)` a
900 de ancho (escala 1). El backdrop con `AspectRatioFitter EnvelopeParent 0.5625` mide
900x1600 exacto a 900x1600 y 1068.75x1900 / 1096.875x1950 (full-bleed recortado al centro) a
1900/1950. `SkipButton` esta anclado a la esquina inferior izquierda del root: su `y` cambia con la
altura del canvas (a 900x1900: x 35..155, y -602..-546; a 1600: y -452..-396; a 1950: y -627..-571).

## Que muestran las baselines (inspeccion visual vs v15/tutorial.jpg)

- **Burbuja** (`ui_instrucciones_panel_01` 400x520): cuerpo plum `#382739` con marco ink `#1A0F13`,
  pantalla interna con bokeh plum/magenta/teal/naranja — replica el lenguaje del panel del
  concepto (marco negro grueso, interior plum con bokeh) a la geometria real de la burbuja.
- **Copy**: TMP vivos del prefab (no se invento texto): "SOLTÁ UNA BOLA…", "MANTENÉ EL
  EQUILIBRIO…", "LISTO", "CASI…" con su copy de ayuda; alineados a la izquierda/arriba como en el
  YAML. Sin texto horneado en imagenes.
- **Dots** (tira 148x28, Dot_i cada 40u): Dot_0 = `ui_instrucciones_dot_active_01` (magenta con
  gloss, alpha 1) y Dot_1..3 = `ui_instrucciones_dot_normal_01` (teal alpha 0.45) — estado
  edit-mode; en Play `TutorialStepDots` repinta done/active/normal por paso (done naranja alpha 0.8).
- **Manos**: `hand_left`/`hand_right` teal con contorno ink, espejo real dibujado; caption pill plum
  `(0.07,0.08,0.12,0.9)` con label ambar `< IZQUIERDA` / `DERECHA >` (el TMP con autosize/overflow
  sobresale levemente del pill de 160u, igual que en el prefab original; no se toco).
- **Skip** (`ui_instrucciones_btn_skip_01` 120x56): capsula bone `#D9CFD2` con contorno ink y knob
  naranja; label "Saltar" ink 26 en la region izquierda.
- **Continue / Reintentar** (`ui_instrucciones_btn_primary_01` 280x84): pill naranja glossy
  `#FB7A1E->#F27211->#D95306` con gloss `#FDA462`, contorno ink y sombra; labels ink 34.
- **Retry modal** (`ui_instrucciones_panel_retry_01` 780x420): misma familia (plum, marco ink,
  bokeh perimetral, centro libre) con el copy "CASI…" arriba-izq y la pill "Reintentar" abajo.
- **Backdrop del stage**: copia byte-identica del backdrop aprobado de BallPass (0 CU). En juego
  el overlay se dibuja sobre el tablero real (ver smoke); el backdrop es solo el fondo de captura.

### Desviaciones vs concepto v15 (declaradas en contrato D1-D8)

- El concepto (`v15/tutorial.jpg`) es un **panel full-page ilustrativo** 784x1111 centrado sobre el
  fondo plum; el runtime es la burbuja 400x520 (compacta 320x240), **no modal** en
  Drop/Match/Balance (PlacePanel la ancla al tablero contrario). Alcance A+: chrome v15 sobre la
  geometria real, cero C#.
- 4 dots (uno por paso: Done=4) con sprites done/active/normal vs 3 dots coloreados del concepto.
- Mano teal world-anchored en callouts (`CalloutLeft`/`CalloutRight` + caption pill) vs una mano
  dentro del panel en el concepto.
- Skip = hermano root (pinned abajo-izq de la burbuja por `PlaceSkip`), capsula bone + knob naranja
  **sin** las mini-barras del concepto.
- RetryPanel y DangerStrip no existen en el concepto; se restilaron con la misma familia.
- **DangerStrip no se captura** en las baselines: es un GO inactivo por defecto y lo muestra
  `ShowDanger` en runtime (se ve restilado en el smoke Play). **CaptionPill** conserva
  `m_Sprite {fileID: 0}` (fila `bloqueado` del mapa v1, no se toca: se ve como rect plum solido).
- **Modo compacto** (320x240, canvasHeight < 568 o banda < 400) no se captura: el panel se estira
  (`m_Type 0`, `preserveAspect 0`) por decision de diseno; las baselines son 900x1900/1600/1950.
- En `step_balance`, `CalloutRight` colocado en `[320,-150]` (design) se superpone a la burbuja
  (que en edit-mode vive a la derecha del canvas, x 11..411): la mano derecha y su pill se dibujan
  encima del copy. En Play, `PlacePanel` mueve la burbuja a la izquierda del tablero y el callout
  apunta al carril derecho (ver smoke); el `place` de captura solo reproduce la posicion del
  callout respecto del canvas.

## Probes (17; `min_fraction 0.9`; rect canvas centrado)

P1a los midio por simulacion de la composicion sobre los rasters @2x aprobados (EnvelopeParent del
backdrop simulado en los 3 tamanos, dots normales alpha 0.45, caption pill plum 0.9); P3 los midio
sobre las 12 baselines reales: **16/17 pasaron sin cambios** (medianas identicas a +-2) y **solo el
probe 15** (bokeh del modal retry) se movio de `[-330, 60, 60, 40]` a `[-300, -50, 60, 40]` porque
el texto "CASI" (TMP arriba-izq) entraba en el rect (fraccion 0.79 -> 1.00). Se descartaron en P1a
los probes de backdrop no estables entre tamanos (plum superior, blob superior derecho) y el de
Skip (anclado abajo-izq, su `y` depende de la altura). Rangos y `why` en el contrato.

| # | estado | rect | mediana RGB 1900/1600/1950 | fraccion 1900/1600/1950 | objetivo |
|---|---|---|---|---|---|
| 1 | step_drop | [-365, 680, 70, 70] | (237,5,83)/(187,6,79)/(233,5,81) | 1.000 / 0.979 / 1.000 | backdrop composite magenta sup-izq |
| 2 | step_drop | [211, 33, 160, 8] | (25,15,19) x3 | 1.000 / 1.000 / 1.000 | marco ink del panel |
| 3 | step_drop | [211, 41, 80, 3] | (59,42,62) x3 | 1.000 / 1.000 / 1.000 | cuerpo plum exterior del panel |
| 4 | step_drop | [75, 0, 60, 32] | (66,46,68) x3 | 1.000 / 1.000 / 1.000 | pantalla interna plum + bokeh |
| 5 | step_drop | [153, 2, 12, 12] | (210,31,91) x3 | 0.993 / 0.993 / 0.993 | Dot_0 active magenta |
| 6 | step_drop | [191, 6, 16, 16] | (56,92,107) x3 | 1.000 / 1.000 / 1.000 | Dot_1 normal teal alpha 0.45 |
| 7 | step_drop | [271, 6, 16, 16] | (55,92,106) x3 | 1.000 / 1.000 / 1.000 | Dot_3 normal teal alpha 0.45 |
| 8 | step_drop | [-320, -162, 20, 12] | (22,150,161) x3 | 0.967 / 0.967 / 0.967 | palma mano izquierda teal |
| 9 | step_balance | [320, -162, 20, 12] | (22,150,161) x3 | 0.967 / 0.967 / 0.967 | palma mano derecha teal (espejo) |
| 10 | step_balance | [320, -298, 80, 8] | (22,22,34) x3 | 1.000 / 1.000 / 1.000 | franja inferior caption pill plum |
| 11 | step_close | [-365, 680, 70, 70] | (68,13,32)/(58,13,31)/(68,13,31) | 1.000 / 1.000 / 1.000 | velo dim (alpha 0.8) sobre backdrop |
| 12 | step_close | [310, -350, 32, 44] | (242,114,17) x3 | 1.000 / 1.000 / 1.000 | pill Continue naranja (lado der.) |
| 13 | retry | [-365, 680, 70, 70] | (68,13,32)/(58,13,31)/(68,13,31) | 1.000 / 1.000 / 1.000 | velo dim sobre backdrop (retry) |
| 14 | retry | [0, 195, 200, 10] | (26,15,19) x3 | 1.000 / 1.000 / 1.000 | marco ink superior del modal retry |
| 15 | retry | [-300, -50, 60, 40] | (68,43,63) x3 | 1.000 / 1.000 / 1.000 | pantalla plum + bokeh (abajo-izq libre) — **rect ajustado en P3** |
| 16 | retry | [96, -152, 36, 44] | (242,112,17) x3 | 0.999 / 0.999 / 0.999 | pill Reintentar naranja (lado der.) |
| 17 | retry | [-112, -152, 40, 48] | (241,112,17) x3 | 0.922 / 0.922 / 0.922 | pill Reintentar naranja (lado izq.) |

Diff frescas vs baselines: **12/12 con bad ratio 0.000000 y mean abs 0.0000** (capturas
deterministas en el mismo Editor).

### Re-medicion S1c — tipografia de marca (2026-12-27)

Baselines regeneradas (12 PNG = 4 estados x 3 tamanos) tras el rollout tipografico S1c: los 11
TMP de `TutorialOverlay.prefab` pasan a `MatchBallance Display SDF` Regular (`m_fontAsset`
`{fileID: 11400000, guid: e8d387e46e6028b44be7d3f70cf99724, type: 2}`, `m_sharedMaterial`
default de marca `{fileID: 2606188074476775290, guid: e8d387e46e6028b44be7d3f70cf99724, type:
2}`; `m_fontStyle 0` ya era 0), tamanos SIN retune (32 auto / 38 / 34 / 34 / 26 / 30 auto x4 /
36 / 32 auto). `expected_fields` congela `m_fontAsset` + `m_sharedMaterial` de marca en los 3
labels (Saltar/Continuar/Reintentar) y agrega los 8 TMP no-label (copy de pasos, "CASI",
callouts, cuerpo de Retry y LISTO): 17 -> 25 docs. Re-medidos los 17 probes (51 evaluaciones:
step_drop 7, step_balance 3, step_close 2, retry 5, x 3 tamanos): todos PASS; minimo **0.922**
(probe 17, retry, `min 0.9`, margen +0.022); no-1.000: probe 1 @1600x900 = 0.979, 5 = 0.993,
8/9 = 0.967, 16 = 0.959/0.958/0.962, 17 = 0.922; los demas 1.000.

Gate: `check_screen.py --screen instrucciones --captures` -> `CAPTURES checked (12/12 archivos |
4 estado(s) x 3 tamano(s))`, `RESULTADO PASS (0 hallazgos)`, exit 0.

Glifos (900x1900, borde interior derecho de la burbuja en x ~844): el bloque de texto de la
burbuja llega como maximo a x 830 en `step_drop` (antes 831), 818 en `step_balance` (antes
829), 804 en `step_close` (antes 786) y 786 en el cuerpo de `retry`; margen >= 14 px, sin
recorte. Wraps conservados: "SOLTA UNA BOLA" 1 linea, "MANTENE EL EQUILIBRIO" 2 lineas,
"LISTO" 1 linea; cuerpo de pasos 3/4/4 lineas y cuerpo de Retry 2 lineas; el hand de
`CalloutRight` sigue tapando la misma zona del texto de `step_balance` que antes (layering
pre-existente). "Continuar"/"Reintentar" 34 y "Saltar" 26 entran en sus botones/pill.

## Negativos (copias en `Temp/instrucciones-negatives/`, nunca versionados)

Sandbox = copia en `Temp/` de contrato + manifiesto + ledger + approved/src + concept + backdrop
input + prefab + `Assets/Art/UI/Instrucciones`; baseline del sandbox PASS (exit 0). Cada caso muta
la copia y corre `check_screen.py --screen instrucciones --root <sandbox>`:

| Caso | Mutacion | Resultado |
|---|---|---|
| a | `nodes[0].path` distinto del YAML (`TutorialOverlay/Wrong`) | exit 2, `CONTRACT ... nodes[0].path` |
| b | `show` con fileID int en contrato prefab | exit 2, `capture.states[0].show[0] ... paths (strings)` |
| c | sprite de `hand_left` cambiado por el de `hand_right` (GUID) | exit 1, `WIRE-SPRITE` |
| d | Button Skip `m_Transition 1 -> 2` | exit 1, `WIRE-BUTTON-TRANSITION` |
| e | TMP "Saltar" `m_fontSize 26 -> 34` | exit 1, `WIRE-LABEL-FONTSIZE` |
| e2 | TMP "Saltar" `m_fontColor` ink -> blanco | exit 1, `WIRE-LABEL-COLOR` |
| f | GUID v1 reinsetado en Dim (`863b4b81...`) | exit 1, `WIRE-LEGACY` |
| g | `TutorialStepDots.doneSprite` -> dot_active (con y sin `--no-wiring`) | exit 1, `INVARIANT-EXPECTED &4010557344208999346: doneSprite` |
| h | probe 1 con rango RGB imposible sobre baselines/frescas reales | exit 1, `CAPTURE-PROBE ... step_drop` |

Resultado: **10/10 PASS**; los archivos versionados no se tocaron (todo en `Temp/`).

Probe edit-mode via Unity MCP (`PrefabUtility.LoadPrefabContents`, sin Play ni guardar): las 15
referencias de `TutorialOverlay` resuelven (Dim, Panel, Tail, RetryPanel, Drop/Match/Balance/
CloseGroup, Dots, CalloutLeft/Right, DangerStrip, Skip/Continue/RetryButton); `TutorialController`
overlay + `graphicsDelaySeconds 1.2`; `TutorialStepDots` 4 dots + 3 sprites nuevos + alphas
0.8/1/0.45; 13 Images con sprites de `Assets/Art/UI/Instrucciones/` (0 ajenos); 3 Buttons ColorTint
con `m_PressedSprite` vacio y `m_TargetGraphic` en su Image; TMP "Saltar" 26 / "Continuar" 34 /
"Reintentar" 34 en ink `(0.102, 0.055, 0.063, 1)`; Dim color `(1,1,1,0.8)`; Tail Image
`m_Enabled 0`; sin errores de consola ni refs rotas.

## Smoke Play (honesto: que se observo y que no)

Via el menu de dev existente `Tools/MatchBall/Dev/Play Tutorial` (`Assets/Editor/Dev/PlayTutorial.cs`,
ya en el repo): escribe `GlobalData.TutorialMode "1"` en PlayerPrefs, abre `Game.unity` y entra a
Play; el prelude `DevGame` carga `Game`, `GameManager.ConsumeTutorialMode` consume el flag y
`TutorialController` muestra el overlay tras `graphicsDelaySeconds` (override 10 s de la instancia;
se espero ~28 s). Observado en Play (Edit mode Play, `UnityEditor.EditorApplication.isPlaying=True`,
scene `Assets/Scenes/Game.unity`):

- `TutorialOverlay` presente; en el paso Drop (`step_drop`): `Panel` activo (burbuja 400x520
  reubicada por `PlacePanel` junto al tablero, `anchoredPosition` ~(223, 3) del root), `Dim` inactivo,
  `ContinueButton` inactivo, `SkipButton` activo; 13 Images del overlay con sprites de
  `Instrucciones` (8 visibles en ese paso).
- Captura de pantalla `ScreenCapture` 900x1900 (`Docs/art/evidence/concepts/v35-verify/instrucciones_play_smoke.jpg`,
  copia original en `Temp/opencode/instrucciones/play_smoke.png`): se ve el tablero real con HUD
  Player 0, la burbuja restilada (plum + marco ink + bokeh) con dots magenta/teal, "SOLTÁ UNA
  BOLA…" + copy, `CalloutLeft` teal + caption "< IZQUIERDA", `SkipButton` bone + knob naranja +
  "Saltar" y **`DangerStrip` restilado** ("Si sigues así, se reinicia el intento." con capsula
  plum-ink y borde ambar) superpuesto al copy (comportamiento runtime existente de `ShowDanger`).
- Consola del Editor: 0 errores al entrar/salir. Salida de Play: `Game.unity` dirty=False, sin
  diff en git; el Editor queda en edit mode con `Game.unity` abierta y limpia.

No ejercitado en el smoke (honesto): avance por los pasos Match/Balance/Close, tap en el tablero,
transicion a BallPass, `ShowRetry`/retry y `ShowDanger` temporizado, ni el modo compacto; esos
estados quedan cubiertos por contrato + capturas edit-mode y el comportamiento C# no fue
modificado (0 cambios en `Assets/Scripts/**`).

## Regresiones

- `python tools/art/selftest_screen_kit.py` -> **41/41** (39 previos + `kit-prefab-contract` +
  `kit-prefab-check`).
- `python tools/art/check_screen.py --screen instrucciones [--no-wiring]` -> PASS (0 hallazgos).
- `python tools/art/check_screen.py --screen <s> [--captures]` para splash, login, mainmenu,
  ballpass, victory, defeat, configuracion, store, partida -> **PASS** en estatico y con capturas
  frescas recien capturadas (0 drift contra baselines).
- `python tools/art/audit_art_manifest.py` -> **4 violaciones / 2 reglas** (FORMAT-JPG 3,
  MODE-TARGET 1), ORPHAN 20, PX 6/6 sin drift.
- `python tools/art/selftest_art_gates.py` -> **25 casos / 4 hallazgos** (baseline).
- `python tools/art/check_placeholder_wiring.py --plan` -> **0 hallazgos** (antes 6: los 6 eran
  filas tutorial cableadas con tinte no normalizado; al retirar las 15 filas a `sin_slot` el plan
  queda limpio; sin VALOR/FALTA nuevos).
- `python tools/art/check_placeholders.py` -> 33 GENERATED, 3 bloqueadas; 36 filas; 2 hallazgos
  preexistentes (`game_board_zone_veil_01` RGB vs RGBA), sin cambios.
- `python tools/art/check_capture_diff.py --verify-manifest` -> **1/1 PASS** (capturas-v1: las 15
  filas tutorial salieron; queda `game_board_zone_veil_01.png` + la excepcion declarada
  `ball_state_frozen_01.png`).
- `assets/Prefabs/UI/TutorialOverlay.prefab`: 143 docs antes y despues (36 GO / 36 RT / 39 MB /
  32 CanvasRenderer), 0 ids nuevos/borrados; `Game.unity` y `Assets/Scripts/**` sin diff.

## Archivos

- `Docs/art/verify/instrucciones/capture/*.png` (12 baselines), este README.
- `Docs/art/screens/instrucciones.md` (contrato + `instrucciones.build.json`),
  `Docs/art/ui/instrucciones/{src,approved}`, `Assets/Art/UI/Instrucciones/`.
- `Assets/Prefabs/UI/TutorialOverlay.prefab` (parche P2), `Docs/art/placeholders-v1.md`,
  `Docs/art/evidence/captures-v1.md`, `Docs/art/manifest-refresh-visual-v1.md` (retiro P2b).
- Waves: `Docs/art/evidence/concepts/v34/` (produccion) y
  `Docs/art/evidence/concepts/v35-verify/` (capturas + smoke).
