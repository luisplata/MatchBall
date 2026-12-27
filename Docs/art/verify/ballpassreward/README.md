# BallPass Reward — gate de captura de la fila de premio (`ballpassreward`, 3 estados, kit v1.3, target .prefab)

Change: **implementa el restyle de la lista de premios de BallPass** (`ballpass-rewards`, P3).
Target: `Assets/Prefabs/BallPass/ExampleToPass.prefab` (guid `7559f650bd35eb94ea8da74481a5f793`,
58 docs; lo instancia `ListOfRewards` en `Assets/Scenes/BallPass.unity`, que NO se toca en P2/P3).
Contrato: `Docs/art/screens/ballpassreward.md` (bloque `capture`: `stage`, 3 tamanos, 3 estados
por path, diff 16/0.005/2.0, 15 probes; 6 piezas, 4 nodos, 58 `preserve_docs`, 37 docs en
`expected_fields`, 1 `sprite_fields`).
Herramienta: `Assets/Editor/ArtContract/UiScreenCapture.cs` (**kit v1.3**, rama `CapturePrefab`).
Gate: `python tools/art/check_screen.py --screen ballpassreward --captures`.

Baselines congelados: `Docs/art/verify/ballpassreward/capture/` (9 PNG, `RGBA` 900xH).
Capturas frescas: `Temp/screen-captures/ballpassreward/` (ignorado por git). Sin hashes de
captura (DRL-4): la evidencia es tolerancia de diff + probes.
Screenshots de Play: `Docs/art/verify/ballpassreward/play-smoke/` (3 PNG 900x1900).

## Metodo (kit v1.3, escena temporal en memoria)

`UiScreenCapture` detecta que `scene` termina en `.prefab` y deriva a `CapturePrefab`; el flujo
escena v1.2 queda intacto. Nada de `ScreenCapture` ni del Game view en el gate: la resolucion la
manda el contrato.

1. Lee `Docs/art/screens/ballpassreward.md` (unico bloque cercado ```` ```json ````) con
   `JsonUtility`: `scene`, `pieces[{id,output,px}]`, `capture.stage {backdrop_piece,
   background}`, `capture.sizes`, `capture.states[{id, show[], hide[], place[]?}]`, `fresh_dir`,
   `baseline_dir`.
2. Arma una escena nueva vacia EN MEMORIA (`EditorSceneManager.NewScene(EmptyScene, Single)`),
   nunca `SaveScene`/`SaveAssets`: `StageCamera` ortografica solid color `[0.02, 0.01, 0.02]`
   en (0,0,-1.428); `StageCanvas` ScreenSpaceCamera (plane 100, sortingOrder 51, CanvasScaler
   900x1900 match 0, GraphicRaycaster); `StageBackdrop` full-stretch con
   `ui_ballpassreward_backdrop_01.png` + AspectRatioFitter `EnvelopeParent` 0.5625; instancia NO
   destructiva de `ExampleToPass.prefab` bajo `StageCanvas`.
3. Indexa la instancia por path root-inclusive (`ExampleToPass`, `ExampleToPass/Card`,
   `ExampleToPass/Dim`, `ExampleToPass/content/{level,Image,Text (TMP),Claim,Slider,textLevel}`,
   `ExampleToPass/content/Slider/{Background,Fill Area,Fill,Handle Slide Area,Handle Slide Area/Handle}`;
   nombres unicos tras renombrar los dos `Image` root a `Card` y `Dim`).
4. Por estado (acumulativo, sin reset): prende `show`, apaga `hide`.
5. Por tamano: `RenderState` (RenderTexture WxH ARGB32 depth 24, `ForceUpdateCanvases`,
   rebuild, verificacion de `AspectRatioFitter`, `camera.Render()`, `ReadPixels`, `EncodeToPNG`),
   escribe `<state>_<W>x<H>.png` en `fresh_dir` o `baseline_dir`.
6. `finally`: restaura `activeSelf` y reabre la escena de origen desde disco; `git status` no
   cambia bajo `Assets/` tras capturar.

### Commands

```bash
# Ejecutado en el Editor abierto (Unity 6000.3.10f1, Login.unity limpia) via Unity MCP execute_code:
#   DarkVoid.ArtContract.UiScreenCapture.Capture("ballpassreward", false, null) -> frescas (rc 0)
#   DarkVoid.ArtContract.UiScreenCapture.Capture("ballpassreward", true, null)  -> baseline (rc 0)
# Batch (con el Editor cerrado):
Unity.exe -batchmode -quit -executeMethod DarkVoid.ArtContract.UiScreenCapture.BatchCaptureScreen \
    -uiScreen ballpassreward -uiScreenBaseline
Unity.exe -batchmode -quit -executeMethod DarkVoid.ArtContract.UiScreenCapture.BatchCaptureScreen \
    -uiScreen ballpassreward

# Gate (estatico + capturas):
python tools/art/check_screen.py --screen ballpassreward --captures
```

Resultados de esta corrida: `Capture("ballpassreward", false, null)` = **0** (9 capturas, 0
fallos, log `captura ballpassreward: prefab Assets/Prefabs/BallPass/ExampleToPass.prefab ·
stage backdrop ui_ballpassreward_backdrop_01 · 3 estado(s) x 3 tamano(s) · salida
Temp/screen-captures/ballpassreward (fresca)`), `Capture("ballpassreward", true, null)` = **0**
(9 capturas, 0 fallos, salida `Docs/art/verify/ballpassreward/capture (baseline)`). Sin
`FITTER-NOT-UPDATED` ni PNG uniformes. `check_screen --captures` = **PASS** (9/9, diff 0.00% en
los 9, 15/15 probes en los 3 tamanos). La corrida fresca se hizo ademas antes de congelar
baselines como probe edit-mode de P2 (task 2.4): card centrada sobre el backdrop, root 900xH,
Fill 320x14; sin errores de import en Unity (`AssetDatabase.Refresh` sin errores nuevos).

## Estados y tamanos

| Estado | Que muestra (edit mode) | Baselines |
|---|---|---|
| `reward_locked` | Card bloqueado/en curso: `ui_ballpassreward_card_01` (cuerpo plum marmol, contorno ink, canal de riel, well oscuro vacio, pestana de nivel con barra plum + TMP vivo "99", medallon con candado bone) + `rail_01` (ranura ink-plum vacia, sin Fill Area) + "99"; sin icono/texto de valor (`content/Image` oculto), sin `level`, sin `Claim` | `reward_locked_900x{1900,1600,1950}.png` |
| `reward_claimable` | Card reclamable: `ui_ballpassreward_card_cleared_01` en `content/level` (rim naranja, panel maroon marmol, well con rim naranja, pestana con barra teal y medallon teal con check bone) sobre la card base + `rail_01` + `rail_fill_01` lleno (320x14, capsula naranja glossy) en `Slider/Fill Area/Fill` + "99" | `reward_claimable_900x{1900,1600,1950}.png` |
| `reward_claimed` | Reclamado: `reward_claimable` + `ui_ballpassreward_claimed_01` en `content/Claim` (velo ink alpha 0.44, rim magenta, disco oscuro y check magenta grande con contorno ink y brillo bone); el riel lleno y "99" dibujan ENCIMA del velo (orden `level, Image, Claim, Slider, textLevel`); icono/texto de valor siguen ocultos | `reward_claimed_900x{1900,1600,1950}.png` |

Los 3 tamanos miden `900x1900` (authoring), `900x1600` (safe core) y `900x1950`; el Canvas
centra `(0,0)` con escala 1 (`canvases: []` -> escaler default 900x1900 match 0). La card
860x310 queda centrada en la celda 900x350 (20 px de margen lateral; 20 px arriba/abajo). El
riel (`Slider/Background`, 350x25 rotado -90, preserveAspect 1 -> 347.2x24.8) cruza y -175..+175
en x -400.68; en captura queda flotando 20 px sobre/bajo la card (en runtime la celda 900x350
con spacing 0 hace que los rieles de filas contiguas se toquen = track vertical continuo). El
backdrop (1080x1920, EnvelopeParent 0.5625) mide 900x1600 exacto a 900x1600 y 1068.75x1900 /
1096.875x1950 (full-height con recorte lateral) a 1900/1950; todos los probes caen sobre
card/riel, no sobre el backdrop.

## Que muestran las baselines (inspeccion visual vs v15/ballpass.jpg)

- **Card bloqueado/en curso** (`ui_ballpassreward_card_01` 860x310): reinterpretacion horizontal
  de la card plum del concepto: contorno ink rx42, cuerpo plum marmol `#543660 -> #472F49 ->
  #382240`, canal de riel a la izquierda (x16..44), well oscuro `#2C1731 -> #1D0D1A` (744x264,
  libre para el icono runtime y el label), pestana de nivel ink-plum con barra de acento plum
  `#8A6A95` (el TMP vivo "99" se dibuja encima en la region de la pestana) y medallon con
  candado bone `#DFCBC2` arriba-derecha (equivalente al candado del concepto).
- **Card reclamable** (`ui_ballpassreward_card_cleared_01` 860x310): rim naranja
  `#FFA23F -> #F17B10 -> #D95C08` inset 8, panel maroon marmol `#8F2759 -> #7D2452 -> #651B42`,
  well `#3A1330 -> #260B1E` con rim interno naranja, pestana con barra teal `#109DA0` y medallon
  teal `#3EC2C4 -> #0E8F95` con check bone `#F4E8DC` (el badge check del concepto, en grande).
  Se monta en el GO `level` (`claimedIcon` del script: `Reward.AnimToReceived` lo prende para
  `level < playerLevel`).
- **Reclamado** (`ui_ballpassreward_claimed_01` 860x310): velo ink-plum `#1A0B14` alpha 0.44
  redondeado inset 16 (margen transparente -> cutout), rim magenta `#E81356`, disco oscuro y
  check magenta grande `#E81356` con contorno ink w30 y brillo bone; el icono y el label de
  valor quedan atenuados bajo el velo (0.56 de brillo) pero legibles, mientras el riel lleno y
  "99" se dibujan por encima. Se monta en el GO `Claim` (`Reward.CallRewarded` /
  `ConfigureClaimed(true)` lo prenden).
- **Riel** (`ui_ballpassreward_rail_01` 350x25 en `Slider/Background`; `rail_fill_01` 320x14 en
  `Slider/Fill Area/Fill`): ranura capsula ink-plum con gloss inferior; el fill es una capsula
  naranja glossy `#FFB05C -> #F17B10 -> #D95C08` con `sprite.border [7,0,7,0]` y `m_Type 1`
  Sliced (conserva los extremos redondeados al crecer con el valor del Slider) + gloss bone.
  Fill Area 320x14 centrada y Fill anchors 0..1 -> al 100% mide 320x14; en runtime parcial
  `320*valor x 14` anclado arriba (Slider rotado -90, direccion 0).
- **Textos**: solo TMP vivos del prefab (`textLevel` "99" 36 blanca; `rewardText` "New Text"
  oculto en captura porque es data runtime). Sin texto horneado en SVG.
- **Icono de premio**: `content/Image` (BALLPASS3 placeholder de editor) queda OCULTO en
  capturas; en Play `Reward.Configure` carga el sprite Addressables (`gold` -> BALLPASS1.png;
  `POWERUP_*` -> BOLAS ESPECIALES*.png) y el texto de valor.

### Desviaciones / limitaciones declaradas

- El estado **actual (en curso)** (card plum + candado + Slider parcial xp%) NO es capturable
  en edit-mode: el valor del Slider es runtime y el Slider es `[ExecuteAlways]` (en edit-mode
  dibuja `m_Value 1` -> lleno). Se cubre en el smoke Play (fila 5 actual con slider 0.30,
  fill 96x14).
- El concepto v15 muestra cards ~cuadradas 3x3; la fila runtime es una celda 900x350 -> card
  horizontal 860x310 (aspect 2.77). Se transporta el lenguaje, no la grilla 3x3.
- El **backdrop** es solo fondo de `capture.stage` (copia byte a byte del aprobado BallPass);
  en Play las filas se dibujan sobre el chrome real de BallPass.
- La zona de texto del label de valor queda bajo el velo claimed solo atenuada (no tapada por
  el check): el check grande vive en el centro del well (y 85..165 SVG) y el texto de valor en
  la parte baja (y 217..267 SVG).
- Probe B1 de backdrop descartado en P3 (ver abajo).
- Sin feedback visible de press/disabled (Button ColorTint sobre root Image alpha 1/255;
  preexistente, se conserva). El `Handle` sigue con `m_Enabled 0`.
- `BALLPASS3.png` queda como placeholder de editor del rewardIcon y address
  `profileBackground_1` (Addressables intactos); `BG.jpeg` queda en BallPass.unity
  deshabilitado y otros (compartido); Separador_ballpass_levels.png y Check.png se retiran de
  consumidores (sin_pantalla, ORPHAN 23 -> 25) pero sus PNG/.meta se conservan.

## Probes (15; `min_fraction 0.9`; rect canvas centrado)

P1a los midio por simulacion de la composicion desde los rasters @2x aprobados; P3 los midio
sobre las 9 baselines reales: **15/15 pasan sin cambiar rangos** (medianas identicas en los 3
tamanos, fraccion 1.000 en todos). Ajustes declarados en P1a (antes de capturar): probe 9 se
mide en `[351, 114, 14, 14]` (svg 774..788 x 34..48, interior teal del medallon; el nominal
`[338,110]` caia sobre el borde ink y daba fraccion ~0.5); probe 10 usa
`[-332, 77, 40, 2]` (el nominal de alto 3 redondeaba distinto a 900x1950). **B1 (backdrop
`[-395, 600, 60, 60]`) se descarto**: medido en las baselines reales da 0.154/0.155 en
900x1900/1950 vs 1.000 en 900x1600 (`rgb [[166,255],[0,36],[58,107]]`): el encuadre
EnvelopeParent pasa de 900x1600 exacto a 1068.75x1900/1096.875x1950 con recorte lateral, asi
que la misma coordenada de canvas cae en otro punto del backdrop. Mismo criterio que D8 de
instrucciones.

| # | estado | rect | rgb (rangos) | mediana RGB 1900/1600/1950 | fraccion 1900/1600/1950 | objetivo |
|---|---|---|---|---|---|---|
| 1 | reward_locked | [-280, -45, 90, 100] | [[17,55],[0,36],[15,56]] | (33,16,33) x3 | 1.000 x3 | well plum oscuro (svg 105..195 x 150..250) |
| 2 | reward_locked | [10, -152, 120, 4] | [[16,48],[0,32],[3,35]] | (30,14,17) x3 | 1.000 x3 | contorno ink inferior de la card (svg y 305..309) |
| 3 | reward_locked | [354, 90, 10, 12] | [[208,244],[188,224],[179,214]] | (223,203,194) x3 | 1.000 x3 | cuerpo del candado bone (svg 779..789 x 59..71) |
| 4 | reward_locked | [-300, 110, 14, 40] | [[18,63],[2,45],[15,66]] | (38,22,39) x3 | 1.000 x3 | pestana de nivel ink-plum (svg 123..137 x 25..65) |
| 5 | reward_locked | [-401, -40, 8, 80] | [[17,55],[0,36],[15,56]] | (33,15,33) x3 | 1.000 x3 | ranura del riel vacia (x -405..-397) |
| 6 | reward_locked | [396, -30, 24, 120] | [[45,88],[22,63],[51,94]] | (63,40,68) x3 | 1.000 x3 | cuerpo plum a la derecha del well (svg 814..838 x 125..245) |
| 7 | reward_claimable | [396, -30, 24, 120] | [[92,134],[13,51],[54,94]] | (111,30,72) x3 | 1.000 x3 | cuerpo maroon (mismo rect) |
| 8 | reward_claimable | [418, -20, 5, 100] | [[215,255],[94,149],[0,44]] | (237,118,15) x3 | 1.000 x3 | rim naranja (svg 845.5..850.5) |
| 9 | reward_claimable | [351, 114, 14, 14] | [[30,73],[160,207],[164,210]] | (48,181,183) x3 | 1.000 x3 | medallon teal (svg 774..788 x 34..48) |
| 10 | reward_claimable | [-332, 77, 40, 2] | [[0,36],[136,177],[139,180]] | (18,159,162) x3 | 1.000 x3 | barra de acento teal de la pestana (svg 78..118 x 76.5..79.5) |
| 11 | reward_claimable | [-280, -45, 90, 100] | [[27,66],[0,33],[18,57]] | (44,13,35) x3 | 1.000 x3 | well maroon (mismo rect que 1) |
| 12 | reward_claimable | [-401, -40, 8, 80] | [[214,255],[92,171],[0,85]] | (241,122,14) x3 | 1.000 x3 | relleno naranja del riel |
| 13 | reward_claimed | [-401, -40, 8, 80] | [[214,255],[92,171],[0,85]] | (241,122,14) x3 | 1.000 x3 | riel lleno sigue naranja sobre el Claim |
| 14 | reward_claimed | [28, 30, 10, 10] | [[218,246],[5,37],[72,104]] | (232,19,86) x3 | 1.000 x3 | check magenta grande (svg 453..463 x 120..130) |
| 15 | reward_claimed | [396, -30, 24, 120] | [[56,95],[6,41],[33,69]] | (73,22,49) x3 | 1.000 x3 | cuerpo maroon atenuado por velo 0.44 |

Diff frescas vs baselines: **9/9 con bad ratio 0.000000 y mean abs 0.0000** (capturas
deterministas en el mismo Editor).

### Re-medicion S1c — tipografia de marca (2026-12-27)

Baselines regeneradas (9 PNG = 3 estados x 3 tamanos) tras el rollout tipografico S1c: los 2
TMP de `ExampleToPass.prefab` (`103594996713840311` "99" 36pt y `3999171409297778511` "New
Text" 36pt) pasan a `MatchBallance Display SDF` Regular (`m_fontAsset` `{fileID: 11400000,
guid: e8d387e46e6028b44be7d3f70cf99724, type: 2}`, `m_sharedMaterial` default de marca
`{fileID: 2606188074476775290, guid: e8d387e46e6028b44be7d3f70cf99724, type: 2}`, `m_fontStyle
0` ya era 0), tamanos SIN retune. `expected_fields` congela `m_fontAsset` + `m_sharedMaterial`
de marca en ambos. Re-medidos los 15 probes (45 evaluaciones: 6 locked + 6 claimable + 3
claimed, x 3 tamanos): todos PASS con fraccion **1.000** en los 45 casos.

Gate: `check_screen.py --screen ballpassreward --captures` -> `CAPTURES checked (9/9 archivos |
3 estado(s) x 3 tamano(s))`, `RESULTADO PASS (0 hallazgos)`, exit 0.

Glifos (900x1900): "99" 40x23 px (antes 36x24) centrado en el chip `Card` (cantidad con marca
mas ancha); el diff contra la baseline previa se limita a x 92..133, y 826..852 (solo el "99";
card, riel, check y fondo identicos) en los 3 estados. Sin recorte en los 3 altos.

## Negativos (copias en `Temp/ballpassreward-negatives/`, nunca versionados)

Sandbox = copia en `Temp/` de contrato + manifiesto + ledger + approved/src + concept v15 +
backdrop input + `Assets/Prefabs/BallPass/ExampleToPass.prefab` + `Assets/Art/UI/BallPassReward`;
baseline del sandbox PASS (exit 0). Cada caso muta la copia y corre
`check_screen.py --screen ballpassreward --root <sandbox>`:

| Caso | Mutacion | Resultado |
|---|---|---|
| N1 | guid BG.jpeg (`ed2b35ab...`) en Card Image | exit 1, `WIRE-LEGACY` (+ `WIRE-SPRITE`) |
| N2 | guid Separador (`431a08dc...`) en Claim Image | exit 1, `WIRE-LEGACY` (+ `WIRE-SPRITE`) |
| N3 | guid Check (`039458e0...`) en level Image | exit 1, `WIRE-LEGACY` (+ `WIRE-SPRITE`) |
| N4 | sprite de Card cambiado por `card_cleared` | exit 1, `WIRE-SPRITE ... card_01@2470509120681553791` |
| N5 | doc `&610055548530613870` (CanvasRenderer) removido | exit 1, `INVARIANT-PRESERVE &610055548530613870` |
| N6 | `Slider.m_Value` 1 -> 0 | exit 1, `INVARIANT-EXPECTED &4408108283814317238: m_Value` |
| N7 | `nodes[0].path` -> `ExampleToPass/Wrong` | exit 2, `CONTRACT ... nodes[0].path` |
| N8 | `textLevel.m_text` "99" -> "98" | exit 1, `WIRE-LABEL-TEXT` (+ `INVARIANT-EXPECTED`) |
| N9 | `Fill.m_Sprite` -> `ui_ballpassreward_rail_01` | exit 1, `INVARIANT-EXPECTED &2274838533517890707: m_Sprite` |
| N10 | restaurar sandbox | exit 0, PASS |

Resultado: **10/10 PASS**; los archivos versionados no se tocaron (todo en `Temp/`).

Gate P2 ademas: `check_screen --screen ballpassreward` y `--no-wiring` PASS (0 hallazgos, 6
piezas referenciadas = 4 nodos + 1 `sprite_fields` + 1 stage backdrop); probe edit-mode via
Unity MCP (`AssetDatabase.Refresh` + carga del prefab): 0 componentes missing, 0 refs rotas,
recursos con sprites nuevos (`card_01`, `card_cleared_01`, `claimed_01`, `rail_01`,
`rail_fill_01` Sliced), Fill 320x14, root RT anchors 0..1, Dim inactivo, orden de `content`
`[level, Image, Claim, Slider, textLevel]`; `BallPass.unity`, `ballpass.md`, scripts,
Addressables y `Assets/Sprites` con 0 diff.

## Smoke Play (honesto: que se observo y que no)

Unity 6000.3.10f1, Editor abierto via Unity MCP, ruta: `Assets/Scenes/Login.unity` (limpia) ->
Play -> `Login.StartGame()` -> `MainMenu` -> `Button.onClick.Invoke()` del boton `Ballpass`
(`MainMenuRules.ballPass`, listener `OpenBallPass`) -> splash/`LoadScene("BallPass")` ->
escena `Assets/Scenes/BallPass.unity` activa con `BallPassRules` enabled. Sin dispositivo
fisico; `onClick.Invoke()` (no pointer click real).

Perfil local honesto: el `playerBallPass` guardado estaba en **level 12, experience 0, claimed
1/10 (fila 2)** (avanzado por corridas de prueba previas); con ese perfil las 10 filas quedaban
"reclamables" (todas con `claimedIcon` ON, slider 1.00) salvo la fila 2 reclamada. Para ejercitar
los 4 estados visuales, se respaldo el string crudo de `PlayerPrefs["playerBallPass"]` en
`EditorPrefs`, se corrio el smoke con un documento QA **level 5, experience 30, claimed 1/10
(fila 2)**, y al salir de Play se restauro el string original verbatim (`DescribeCurrentState`
final: `level 12, experience 0, claimed 1/10`, backup borrado de EditorPrefs). El doc QA solo
vivio durante el smoke; no se guardo nada en el repo.

Observado en el segundo Play (QA level 5/exp 30):

- [x] 10 filas `ExampleToPass(Clone)` bajo `Canvas/Pass/season/Scroll View/Viewport/Content`
      (`content` 903x3500; `Viewport` 903x1296.24; `ScrollRect.verticalNormalizedPosition`
      arranca en 1.000). Cada fila: `RectTransform` 900x350, anchors `(0,1)-(0,1)`,
      `anchoredPosition (451.50, -175/-525/.../-3325)` -> el `GridLayoutGroup` pisa anchors,
      tamano y posicion al instanciar: la correccion del root RT a stretch no altera el layout
      de runtime (celdas 900x350, columna centrada).
- [x] Estados finales tras la animacion secuencial (1 s por fila): filas 1-4 `claimedIcon` ON,
      `claimed` OFF salvo fila 2 ON, slider 1.00, fill `320x14` (reclamable / reclamado);
      fila 5 (actual) `claimedIcon` OFF, `claimed` OFF, slider **0.30** (xp 30/100), fill
      **96x14** (well vacio + card plum + candado + riel parcial); filas 6-10
      (futuras/bloqueadas) `claimedIcon` OFF, slider **0.00**, fill `0x14` (riel vacio). La
      lectura se tomo con la animacion ya terminada (`AnimToHalfReceived(30, 1)`).
- [x] Sprites y textos vivos: card `ui_ballpassreward_card_01` en todas; `level` con
      `ui_ballpassreward_card_cleared_01`; `Claim` con `ui_ballpassreward_claimed_01`; riel
      `ui_ballpassreward_rail_01`; fill `ui_ballpassreward_rail_fill_01`; iconos Addressables
      reales (`BALLPASS1`, `BOLAS ESPECIALES`, `BOLAS ESPECIALES1`, `BOLAS ESPECIALES3`,
      `BOLAS ESPECIALES2`); textos `"1".."10"` y `"1000 Gold"`, `"Power Up Ice x 5"`, etc.
- [x] Scroll: `verticalNormalizedPosition=0` -> content y 2203.76; `=0.342` -> y 1450.00; drag
      simulado (`OnBeginDrag` + 10 `OnDrag` + `OnEndDrag`, +250 px) movio vnp de 1.000 a
      **-0.530** (content y 3372.19, overshoot elastico), igual que el smoke previo de BallPass.
- [x] Claim de una fila: fila 3 ("Power Up Ice x 5", reclamable) -> `rewardButton.onClick.Invoke()`
      -> `claimed` ON, `rewardButton.interactable=False`, `claimedRows=2`, store QA
      `claimed 2/10`; consola `Reward powerup claimed` (toast de `MessageService`). Sin errores
      nuevos. El claim actualiza el documento local (revertido al restaurar el backup).
- [x] Capturas de Play 900x1900 (`ScreenCapture.CaptureScreenshot`, Game view 900x1900):
      `play-smoke/01_top_claimable.png` (filas 1-4 con iconos/textos, fila 2 reclamada con velo
      y check magenta; riel lleno), `play-smoke/02_current_locked.png` (fila 5 actual con riel
      parcial y filas 6-8 bloqueadas con candado bone y riel vacio), `play-smoke/03_claimed_row.png`
      (fila 3 tras reclamar: velo + check magenta sobre el icono, texto atenuado). Se ve el
      chrome real de BallPass: las filas se dibujan sobre la isla/dock y bajo tabs/titulo/pill
      (orden de la escena intacto: `Pass` va despues de `separate`/`Dock` y antes de
      `Image`/`Banner`); la pill naranja tapa la fila inferior.
- [x] Consola: logs `Reward.Configure` (10 JSON de `reward.Reward`), `Reward powerup claimed`;
      unico error: `[Economy] Error al obtener compras: ArgumentNullException` preexistente en
      el boot de Play (ajeno a BallPass, igual que en el smoke previo). Sin excepciones de
      BallPass ni de captura.
- [x] Editor tras el smoke: Play detenido (`isPlaying False`), `Login.unity` reabierta limpia
      (`isDirty False`), `playerBallPass` restaurado (`level 12, experience 0, claimed 1/10`),
      `git status` sin cambios bajo `Assets/` ni en `BallPass.unity`.
- [ ] No cubierto: pointer click/touch/gamepad real, audio audible de SFX, dispositivo
      fisico/Game view real, animacion cuadro a cuadro (se muestreo el estado final y una
      lectura intermedia), claim con error de servicios, persistencia del claim tras reiniciar
      el Editor (el doc QA se restauro), modo con perfil level > 10 (se vio en el primer Play:
      todas las filas reclamables + fila 2 reclamada; no se capturo imagen).

## Regresiones

- `python tools/art/selftest_screen_kit.py` -> **43/43** PASS.
- `python tools/art/check_screen.py --screen ballpassreward [--no-wiring]` -> PASS (0 hallazgos);
  `--captures` -> PASS (9/9, 15/15 probes x 3 tamanos).
- Las **16 pantallas existentes** (`splash`, `login`, `mainmenu`, `ballpass`, `victory`,
  `defeat`, `configuracion`, `store`, `partida`, `instrucciones`, `matching`, `powerups`,
  `pvpresult`, `gameoptions`, `matchintro`) -> `check_screen` estatico **PASS** y `--captures`
  **PASS** contra sus frescas/baselines; `ballpass` chrome 3/3 byte-identico (BallPass.unity y
  `ballpass.md` con 0 diff).
- `python tools/art/audit_art_manifest.py` -> **VIOLACIONES 4 en 2 reglas** (FORMAT-JPG 3,
  MODE-TARGET 1), **ORPHAN 25** (23 -> 25 tras retirar `ui_pass_separator_level_01.png` y
  `ui_pass_state_check_01.png`), PROCEDENCIA 25 sin pantalla, PX-ENTREGA-PENDING 6/6; sin
  ORPHAN-STALE/UNDECLARED.
- `python tools/art/selftest_art_gates.py` -> **25 casos / 4 hallazgos** (baseline).
- `python tools/art/check_placeholder_wiring.py --plan` -> PASS 0 hallazgos.
- `python tools/art/check_capture_diff.py --verify-manifest Docs/art/evidence/captures-v1.md` ->
  PASS 0 (0/0).
- `python tools/art/check_placeholders.py` -> 33 GENERATED / 3 bloqueadas / 2 hallazgos
  preexistentes (sin cambios).
- `python tools/art/build_screen.py --screen ballpassreward --dry-run` -> 0 writes; segunda
  corrida real -> 0 writes; `build.json` y ledger +6.
- `git grep` de `431a08dc...` / `039458e0...` en `Assets/**` -> **0** (los PNG/.meta legacy se
  conservan); `BG.jpeg` (ed2b35ab) y BALLPASS3 siguen referenciados fuera del prefab / en
  Addressables; `Assets/Scenes/BallPass.unity`, `Assets/Scripts/**`,
  `Assets/AddressableAssetsData/**`, `Docs/art/screens/ballpass.md`, `Docs/art/verify/ballpass/**`
  con 0 diff; 0 `.cs` / 0 kit en el diff del change.

## Archivos

- `Docs/art/verify/ballpassreward/capture/*.png` (9 baselines), `play-smoke/*.png` (3), este
  README.
- `Docs/art/screens/ballpassreward.md` (+ `.build.json`), `Docs/art/ui/ballpassreward/{src,approved}`,
  `Assets/Art/UI/BallPassReward/` (+ `BallPassReward.meta`).
- `Assets/Prefabs/BallPass/ExampleToPass.prefab` (parche P2), `Docs/art/deliveries-ui-v1.csv`
  (+6), `Docs/art/{provenance-v1.csv, artes-requeridas-v1.csv, inventario-artes-v1.md,
  manifest-refresh-visual-v1.md}`, `tools/art/art_ledger.py` (`ORPHAN_MOTIVO` +2).
- Waves: `Docs/art/evidence/concepts/v61/` (produccion) y
  `Docs/art/evidence/concepts/v62-verify/` (capturas + smoke).
