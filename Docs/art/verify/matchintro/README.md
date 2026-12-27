# MatchIntro — gate de captura de un estado (matchintro, kit v1.4)

Change: **implementa la pantalla MatchIntro** (overlay de indicador de modo e inicio de
partida de `Assets/Scenes/Game.unity`, subarbol `TimeLineToStart/Canva/Canvas/Image`, GO
`1742248663` / RT `1742248664`, Canvas `1073092602` order 20).
Contrato: `Docs/art/screens/matchintro.md` (bloque `capture`).
Herramienta: `Assets/Editor/ArtContract/UiScreenCapture.cs` (kit de captura **v1.4**, sin
cambios).
Gate: `python tools/art/check_screen.py --screen matchintro --captures`.

Baselines congelados: `Docs/art/verify/matchintro/capture/matchintro_<W>x<H>.png` (3 PNG RGBA8:
`matchintro_900x1900.png`, `matchintro_900x1600.png`, `matchintro_900x1950.png`).
Capturas frescas: `Temp/screen-captures/matchintro/` (ignorado por git). Sin hashes de captura
ni en contrato ni en este README (DRL-4): la evidencia es diff con tolerancia + probes +
revision visual.

## Metodo

`UiScreenCapture` (namespace `DarkVoid.ArtContract`, v1.4) renderiza la escena real del
contrato a una `RenderTexture` WxH ARGB32 depth 24 por la camara del canvas
(`Canvas.worldCamera` = Main Camera `519420031`, ortografica): nada de `ScreenCapture` ni del
Game view, la resolucion la manda el contrato.

1. Lee `Docs/art/screens/matchintro.md` (unico bloque cercado json) con `JsonUtility` sobre un
   subconjunto minimo: `scene`, `capture.sizes`, `capture.states`, `capture.fresh_dir`,
   `capture.baseline_dir`. Los `probes` los evalua el gate Python.
2. Abre `Assets/Scenes/Game.unity` en `Single` e indexa todos los GameObjects y
   RectTransforms de la escena por fileID del YAML (`GlobalObjectId.targetObjectId`).
3. Estado unico `matchintro`:
   - `show: [1742248663, 191536821]` = GO contenedor `Image` (target del Activation Track de
     `Starting.playable`; **en disco `m_IsActive 0`**) + conteo `count (2)` con TMP
     "Start in\n3";
   - `hide: [1594678063, 413823414, 1144126792, 1090185517, 102088792, 662015719]` = roots
     del mundo `Player (1)` y `Player (2)` (como en `partida`) + los otros 4 conteos ("5",
     "4", "2", "1"). Sin `place`.
   - `Canvas_UI_In_Game 1002574008` (order 50) ya esta activa en disco: el HUD real de
     Partida se compone encima del overlay (order 50 > 20); `Canvas_BG 873050376` (order -1)
     queda tapado por el backdrop opaco; Main Camera `519420028` queda activa para
     `camera.Render()`.
   Por tamano: `RenderTexture.GetTemporary(W, H, 24, ARGB32)` en `camera.targetTexture`,
   `Canvas.ForceUpdateCanvases()` + `LayoutRebuilder.ForceRebuildLayoutImmediate(canvasRect)`,
   `camera.Render()`, `ReadPixels` a `Texture2D` RGBA32, `EncodeToPNG`.
4. Escribe `matchintro_<W>x<H>.png` en `capture.fresh_dir` (fresca) o `capture.baseline_dir`
   (baseline).
5. `finally`: restaura el `activeSelf` de cada GO tocado y reabre la escena de origen desde
   disco. Nunca `SaveScene` ni `AssetDatabase.SaveAssets`: `Assets/` queda intacto.

Negativas duras: no corre en play mode, compilando ni con escena sucia (exit 3); un PNG
uniforme (< 2 colores) es fallo (exit 1).

### Commands

```bash
# Baseline / frescas en el Editor abierto (Unity 6000.3.10f1) via Unity MCP execute_code:
#   DarkVoid.ArtContract.UiScreenCapture.Capture("matchintro", true, null)   -> baseline (exit 0)
#   DarkVoid.ArtContract.UiScreenCapture.Capture("matchintro", false, null)  -> frescas (exit 0)
# Batch (Editor cerrado):
Unity.exe -batchmode -quit -executeMethod DarkVoid.ArtContract.UiScreenCapture.BatchCaptureScreen \
    -uiScreen matchintro -uiScreenBaseline
Unity.exe -batchmode -quit -executeMethod DarkVoid.ArtContract.UiScreenCapture.BatchCaptureScreen \
    -uiScreen matchintro

# Gate (estatico + capturas):
python tools/art/check_screen.py --screen matchintro --captures
```

Exit codes de `UiScreenCapture`: `0` PASS / `1` error de captura / `3` estado del editor / `5`
excepcion. En esta corrida `Capture("matchintro", true, null)` y `Capture("matchintro", false,
null)` salieron **0** con 3 capturas y 0 fallos; las 3 frescas fueron **byte-identicas** a los
3 baselines (ademas del diff `pixel_tolerance 16`, `bad_ratio_max 0.005`, `mean_abs_max 2.0`).

## Estados y tamanos

| Tamano | Que renderiza | Baseline |
|---|---|---|
| 900x1900 | Authoring 9:19. Backdrop full-bleed (1068.75x1900, recorte lateral ~84 px/lado); HUD top-anchored a 325.45 px del top; mode plate en (0,295); burst + placa de conteo centrados (0,0); ornamento bottom-right | `matchintro_900x1900.png` |
| 900x1600 | Safe core 9:16. Backdrop exacto 900x1600; mismo chrome center-anchored (s=1); HUD a 325.45 px del top | `matchintro_900x1600.png` |
| 900x1950 | 9:19.5. Backdrop full-bleed (1096.875x1950, recorte lateral ~98 px/lado); mismo chrome centrado; HUD a 325.45 px del top | `matchintro_900x1950.png` |

Los 3 PNG son RGBA8 900xH, alpha 255 en el 100% de los pixeles. Las 3 frescas
(`Capture("matchintro", false, null)`) salieron **byte-identicas** a los 3 baselines
(`Capture("matchintro", true, null)`), ambos del 2026-12-20 sobre el Editor abierto.

## Que muestran los baselines (inspeccion visual)

El estado `matchintro` muestra el overlay restilado + el HUD real de Partida encima, sin
mundo y sin arte legacy:

- Backdrop `ui_matchintro_backdrop_01` (hijo `Backdrop` `9100001001` del contenedor, primer
  hijo de RT `1742248664`): copia byte a byte del backdrop aprobado de Partida (ground plum
  ~(56,27,58) + blobs naranja/magenta/teal en los bordes); full-bleed en los 3 tamanos via
  Image `9100001004` (preserveAspect 1) sobre RT `9100001002` (anchors `(0.5,0)-(0.5,1)`,
  sizeDelta `(3383.79,0)`). 0 referencias a `BG.jpeg`: la Image legacy `1742248665` quedo
  neutralizada (`m_Sprite {fileID: 0}`, raycast 0).
- Burst `ui_matchintro_burst_01` (`Burst` `9100001011`, 640x640 en (0,0), Image `9100001014`):
  halo radial peach/pink r 300 + ticks teal izq / magenta der / bone abajo (14x34 rx7) + dots
  del abanico inferior; visible alrededor de la placa de conteo.
- Placa de conteo `ui_matchintro_count_plate_01` (`Image` `1444004736`, RT `1444004737`
  440x300, Image `1444004738`): panel plum `#3E2C44` con contorno ink w 6, hairline bone,
  tick teal arriba y dots magenta laterales (reemplaza al placeholder `game_board_zone_veil_01`).
- Conteo vivo `count (2)` (`191536821`, TMP `191536824`): **"Start in\n3"** 64pt/64
  bone-light `#FBE6D3`, Center/Middle, raycast 0; los otros 4 conteos (5,4,2,1) ocultos por el
  estado.
- Mode plate `ui_matchintro_mode_plate_01` (`ModePlate` `9100001021`, RT `9100001022`
  (0,295) 860x170, Image `9100001024`): ribbon pill plum con pills teal/magenta arriba.
- `GameMode` (`393492712`, RT `393492713` (0,295) 800x150, TMP `393492714`): TMP vivo 36pt/36
  bone-light con el preview en disco **"Game Mode: First to 100 points win"** (1 linea
  centrada en la mode plate). En runtime `GameManager.Start()` lo sobreescribe con el modo
  sorteado.
- HUD de Partida (`Canvas_UI_In_Game`, order 50) arriba: placas `ui_partida_plate_left_01` /
  `_right_01` con avatares vivos BALLPASS0/11, TMP "Player"/"AI"/"0"/"0", sello
  `ui_partida_star_badge_01` y ornamento `ui_partida_powerup_ornament_01` bottom-right.
- Sin scaffolding de mundo (`Player (1)`/`Player (2)` en `hide`), sin WinPanel/GameOverPanel/
  MessagesUI (inactivos en `Canvas_UI`), sin tutorial visible, sin velo negro ni fondo JPEG.

## Probes

Estado `matchintro`, `min_fraction 0.9`, rect en canvas 900x1900 centrado (x/y = centro, w/h =
tamano, y hacia arriba). Overlay y chrome son center-anchored con s = W/900 = 1 en los 3
tamanos: los mismos 18 rects son validos en 900x1900/900x1600/900x1950. Medidos sobre las 3
baselines con `check_screen.probe_fraction` (18 x 3 = 54 evaluaciones, todas PASS):

| # | objetivo | rect [x,y,w,h] | rango RGB | mediana 1900/1600/1950 | fraccion 1900/1600/1950 |
|---|---|---|---|---|---|
| 1 | backdrop ground lateral-izq | `[-360,-260,16,12]` | R[44,70] G[15,40] B[46,71] | (55,26,57)/(57,28,59)/(55,26,57) | 1.000/1.000/1.000 |
| 2 | backdrop ground abajo-izq | `[-230,-440,16,12]` | idem | (56,27,58) x3 | 1.000/1.000/1.000 |
| 3 | backdrop ground abajo-centro | `[-60,-520,16,12]` | idem | (55,27,57)/(56,27,58)/(56,27,58) | 1.000/1.000/1.000 |
| 4 | backdrop ground abajo-centro-der | `[120,-560,16,12]` | idem | (55,27,57)/(57,28,59)/(56,27,58) | 1.000/1.000/1.000 |
| 5 | backdrop ground lateral-der | `[360,-320,16,12]` | idem | (56,27,58) x3 | 1.000/1.000/1.000 |
| 6 | backdrop ground fondo-der | `[180,-650,16,12]` | idem | (56,27,58)/(57,28,59)/(57,28,59) | 1.000/1.000/1.000 |
| 7 | placa conteo fill sup-izq | `[-140,102,14,10]` | R[50,74] G[32,56] B[56,80] | (62,44,68) x3 | 1.000/1.000/1.000 |
| 8 | placa conteo fill inf-der | `[140,-102,14,10]` | idem | (62,44,68) x3 | 1.000/1.000/1.000 |
| 9 | placa conteo tick teal | `[0,121,24,6]` | R[2,26] G[150,174] B[154,178] | (14,163,164) x3 | 1.000/1.000/1.000 |
| 10 | placa conteo dot magenta izq | `[-165,0,8,8]` | R[210,234] G[16,40] B[68,92] | (222,27,79) x3 | 1.000/1.000/1.000 |
| 11 | placa conteo dot magenta der | `[165,0,8,8]` | idem | (222,27,79) x3 | **0.969/0.969/0.969** |
| 12 | mode plate fill izq | `[-394,295,16,10]` | R[50,74] G[32,56] B[56,80] | (62,44,68) x3 | 1.000/1.000/1.000 |
| 13 | mode plate fill der | `[394,295,16,10]` | idem | (62,44,68) x3 | 1.000/1.000/1.000 |
| 14 | mode plate pill teal | `[-330,349,24,6]` | R[2,26] G[150,174] B[154,178] | (14,163,164) x3 | 1.000/1.000/1.000 |
| 15 | mode plate pill magenta | `[330,349,24,6]` | R[210,234] G[16,40] B[68,92] | (222,27,79) x3 | 1.000/1.000/1.000 |
| 16 | burst tick teal izq | `[-245,0,8,14]` | R[2,26] G[150,174] B[154,178] | (14,162,166) x3 | 1.000/1.000/1.000 |
| 17 | burst tick magenta der | `[245,0,8,14]` | R[210,234] G[16,40] B[68,92] | (222,28,80) x3 | 1.000/1.000/1.000 |
| 18 | burst tick bone inferior | `[0,-250,8,14]` | R[212,236] G[201,225] B[197,221] | (224,213,209) x3 | 1.000/1.000/1.000 |

Probe 11 da 0.969 (31/32 px del crop 16x16 @2x dentro de rango): el borde antialias del dot
magenta (r 6 en 440x300 -> 12 px @2x) toca 1 px del rect; `min_fraction 0.9` lo tolera. Los 18
probes ya habian dado 1.000 sobre los rasters @2x y el backdrop simulado en P1a; en P1a se
corrigio el mapeo de los probes 12-15 (coordenadas de canvas con la placa desplazada a
y=+295 -> local y=0/54), sin cambiar rects ni rangos del contrato.

El gate en esta corrida: `check_screen.py --screen matchintro --captures` -> `CAPTURES checked
(3/3 archivos | 1 estado(s) x 3 tamano(s) | fresh=Temp/screen-captures/matchintro |
baseline=Docs/art/verify/matchintro/capture)`, `RESULTADO PASS (0 hallazgos)`, exit 0.

### Re-medicion S1b — tipografia de marca (2026-12-27)

Baselines regeneradas (3 PNG) tras el rollout tipografico S1b: los 19 TMP de `Game.unity` pasan
a `MatchBallance Display SDF` Regular (`m_fontAsset` `{fileID: 11400000, guid:
e8d387e46e6028b44be7d3f70cf99724, type: 2}`, `m_sharedMaterial` default de marca `{fileID:
2606188074476775290, guid: e8d387e46e6028b44be7d3f70cf99724, type: 2}`). `expected_fields`
congela `m_fontAsset` + `m_sharedMaterial` de marca en los 5 conteos `1144126794`/`1090185520`/
`191536824`/`102088795`/`662015722` y en `GameMode` `393492714`; tamanos sin retune (64/36).
Re-medidos los 18 probes sobre las 3 baselines nuevas (`min_fraction 0.9`): todos PASS, minimo
**0.969** (probe 11, los 3 tamanos); mismos valores que la tabla de arriba:

| # | estado | rect | mediana RGB (por tamano) | fraccion (por tamano) |
|---|---|---|---|---|
| 1 | matchintro | [-360,-260,16,12] | (55,26,57)/(57,28,59)/(55,26,57) | 1.000/1.000/1.000 |
| 2 | matchintro | [-230,-440,16,12] | (56,27,58)/(56,27,58)/(56,27,58) | 1.000/1.000/1.000 |
| 3 | matchintro | [-60,-520,16,12] | (55,27,57)/(56,27,58)/(56,27,58) | 1.000/1.000/1.000 |
| 4 | matchintro | [120,-560,16,12] | (55,27,57)/(57,28,59)/(56,27,58) | 1.000/1.000/1.000 |
| 5 | matchintro | [360,-320,16,12] | (56,27,58)/(56,27,58)/(56,27,58) | 1.000/1.000/1.000 |
| 6 | matchintro | [180,-650,16,12] | (56,27,58)/(57,28,59)/(57,28,59) | 1.000/1.000/1.000 |
| 7 | matchintro | [-140,102,14,10] | (62,44,68)/(62,44,68)/(62,44,68) | 1.000/1.000/1.000 |
| 8 | matchintro | [140,-102,14,10] | (62,44,68)/(62,44,68)/(62,44,68) | 1.000/1.000/1.000 |
| 9 | matchintro | [0,121,24,6] | (14,163,164)/(14,163,164)/(14,163,164) | 1.000/1.000/1.000 |
| 10 | matchintro | [-165,0,8,8] | (222,27,79)/(222,27,79)/(222,27,79) | 1.000/1.000/1.000 |
| 11 | matchintro | [165,0,8,8] | (222,27,79)/(222,27,79)/(222,27,79) | 0.969/0.969/0.969 |
| 12 | matchintro | [-394,295,16,10] | (62,44,68)/(62,44,68)/(62,44,68) | 1.000/1.000/1.000 |
| 13 | matchintro | [394,295,16,10] | (62,44,68)/(62,44,68)/(62,44,68) | 1.000/1.000/1.000 |
| 14 | matchintro | [-330,349,24,6] | (14,163,164)/(14,163,164)/(14,163,164) | 1.000/1.000/1.000 |
| 15 | matchintro | [330,349,24,6] | (222,27,79)/(222,27,79)/(222,27,79) | 1.000/1.000/1.000 |
| 16 | matchintro | [-245,0,8,14] | (14,162,166)/(14,162,166)/(14,162,166) | 1.000/1.000/1.000 |
| 17 | matchintro | [245,0,8,14] | (222,28,80)/(222,28,80)/(222,28,80) | 1.000/1.000/1.000 |
| 18 | matchintro | [0,-250,8,14] | (224,213,209)/(224,213,209)/(224,213,209) | 1.000/1.000/1.000 |

Gate: `check_screen.py --screen matchintro --captures` -> `CAPTURES checked (3/3 archivos | 1
estado(s) x 3 tamano(s))`, `RESULTADO PASS (0 hallazgos)`, exit 0.

Glifos: conteo "Start in\n3" 64 pt ~228x117 px centrado (antes 195x119 con LiberationSans) en
la placa 440x300; `GameMode` de 1 linea (First to 100) ~592 px de ancho (antes 568), glifo en
y 642..674 de la captura = local y ~72..104 de la placa, ~15 px bajo las pills (y 26..36) y
~30 px sobre el hairline inferior. TimeAttack en runtime (2 lineas, no capturado): ~785/695 px
con la brand (antes 742/650); la linea 1 entra en el RT de 800 px con ~7 px por lado ->
conserva el wrap en 2 lineas. Sin desborde en los 3 altos.

## Chequeo Python read-only de bindings y m_text

`m_SceneBindings` (PlayableDirector `1806038873`) y `m_text` multilinea de los conteos no son
expresables en `expected_fields`; se verifican con un chequeo Python read-only sobre
`Assets/Scenes/Game.unity` (mismo criterio que Partida con su geometria):

- 7 bindings exactos (`check_screen.parse_bindings` -> dict identico):

| key | value | rol |
|---|---|---|
| `-7161974884757793723` | `1742248663` | contenedor `Image` (backdrop/overlay) |
| `3873456742160097511` | `1144126792` | `count` "Start in\n5" |
| `-7096853224106739792` | `1090185517` | `count (1)` "Start in\n4" |
| `-4087872249324607048` | `191536821` | `count (2)` "Start in\n3" |
| `2296029176582577419` | `102088792` | `count (3)` "Start in\n2" |
| `5263964530201858961` | `662015719` | `count (4)` "Start in\n1" |
| `1892301906573185542` | `1806038875` | AudioSource (tracks `m_Clips []`, silencioso) |

- 5 `m_text` completos, con su bloque YAML crudo **identico** al commit base `e2380dc`:
  `1144126794` -> "Start in\n5" (5), `1090185520` -> "Start in\n4" (4), `191536824` ->
  "Start in\n3" (3), `102088795` -> "Start in\n2" (2), `662015722` -> "Start in\n1" (1)
  (single-quoted multilinea: linea vacia = `\n`, sangria recortada).
- `Assets/Animations/StartGame/Starting.playable`: 0 lineas de diff base..HEAD.
- `m_text` de `GameMode 393492714`: `'Game Mode: First to 100 points win'` (single-quoted YAML;
  `expected_fields` lo congela con comillas; `doc_field` devuelve el valor con comillas).
- `m_Children` de RT `1742248664`: `[9100001002 (Backdrop), 9100001012 (Burst), 1444004737
  (placa de conteo), 1144126796, 1090185518, 191536822, 102088793, 662015720 (conteos 5..1),
  9100001022 (ModePlate), 393492713 (GameMode)]` (10 hijos).
- `Game.unity`: 998 cabeceras `--- !u!` (993 con `&fileID` + 5 `stripped`); 0 referencias a
  `ed2b35ab...` (BG.jpeg) y `90a5caf1...` (velo); 51 docs de `preserve_docs` presentes; 0
  scripts faltantes en los 343 GameObjects (`GetMonoBehavioursWithMissingScriptCount`).

## Negativos (solo `Temp/`, nunca PNG versionados)

- (a) contrato con `approved_sha256` de `ui_matchintro_count_plate_01` alterado a ceros ->
  `build_screen.py --screen matchintro` -> `APPROVED-SHA ui_matchintro_count_plate_01: file
  54d260ea... != contract 0000...`, `REFUSED: 1 provenance problem(s); 0 writes`, **exit 3**;
  contrato restaurado.
- (b) `m_Sprite` de `Image 9100001004` (Backdrop) cambiado al GUID de la placa de conteo ->
  `check_screen.py --screen matchintro` -> **exit 1**, `WIRE-SPRITE
  ui_matchintro_backdrop_01@9100001001` + `INVARIANT-EXPECTED &9100001004: m_Sprite ...`;
  `Game.unity` restaurado.
- (c) `m_fontSize` del TMP `1144126794` 64 -> 65 -> **exit 1**, `INVARIANT-EXPECTED
  &1144126794: m_fontSize expected 64, actual 65`; `Game.unity` restaurado.
- (d) probe 1 del contrato con rango RGB imposible `[[0,0],[0,0],[0,0]]` ->
  `check_screen.py --screen matchintro --captures` -> **exit 1**, 3 `CAPTURE-PROBE` (uno por
  tamano: 900x1900/1600/1950, actual 0.000); contrato restaurado (`PASS` de nuevo).
- Quirk de gate documentado: `doc_field("m_text")` devuelve solo la primera linea de los
  conteos ("`'Start in`"); por eso `expected_fields` congela propiedades de los conteos y no
  su `m_text` (verificado arriba en Python); `GameMode` si es single-line y se congela con
  comillas YAML.

## Probe edit-mode (Unity MCP `execute_code`, sin Play)

Sobre `Assets/Scenes/Game.unity` abierto en el Editor (edit mode, `isDirty=False`):

- `TimeLineToStart/Canva/Canvas/Image` (`1742248663`): `activeSelf=False` en disco; hijos en
  orden: `Backdrop` (Image `ui_matchintro_backdrop_01`, ray 0, preserveAspect 1, 3383.79x0,
  pos 0,0), `Burst` (`ui_matchintro_burst_01`, 640x640), `Image` (`ui_matchintro_count_plate_01`,
  440x300), `count` (TMP 64, ray 0, Middle/Center, bone-light RGBA(0.984,0.902,0.827,1),
  "Start in\n5"), `count (1)` (64, "Start in\n4"), `count (2)` (64, "Start in\n3"), `count (3)`
  (64, "Start in\n2"), `count (4)` (64, "Start in\n1"), `ModePlate`
  (`ui_matchintro_mode_plate_01`, 860x170, pos 0,295), `GameMode`
  (TMP 36, ray 0, Middle/Center, bone-light, "Game Mode: First to 100 points win").
- 343 GameObjects en escena, 0 `MonoBehavioursWithMissingScriptCount`; consola sin errores
  nuevos de captura; `Game.unity` sin cambios en disco (`git status` limpio en `Assets/`).

## Smoke Play (honesto)

Play directo de `Assets/Scenes/Game.unity` en el Editor abierto via Unity MCP
(`manage_editor play`), con el prelude dev (`DevGameBootstrap`: escena `DevGame` -> carga
`Game`; el flujo Login/MainMenu/Lobby no se recorrio). Se registro un sampler en
`EditorApplication.update` durante Play que muestrea por frame el contenedor, hijos activos en
jerarquia y el texto de `GameMode` (extracto de transiciones en
`Docs/art/verify/matchintro/play-smoke/sampler-transitions.txt`; log completo
`Temp/play-smoke-matchintro.log`, 2911 lineas, frames 2..1500 = t 0.02..25.92 s):

- frame 2 (t=0.02 s): escena `DevGame` (prelude, sin overlay).
- frame 3 (t=0.12 s): escena `Game` cargada; contenedor **activo**;
  `activeInHierarchy=[Backdrop,Burst,Image,count,ModePlate,GameMode]`; `GameMode` con texto
  **real** de runtime: **"Game Mode: Time Attack (60 seg): Player with the most points when
  time runs out wins."** (modo sorteado TimeAttack, 85 chars; coincide con el caso largo
  simulado en el contrato: envuelve 2 lineas dentro de la mode plate).
- Conteo unico por vez: `count` ("Start in\n5") 0.12..1.02 s -> `count (1)` (4) 1.04 s ->
  `count (2)` (3) 2.11 s -> `count (3)` (2) 3.03 s -> `count (4)` (1) 4.03 s (~1 s cada uno).
- t=5.01 s (frame 275): contenedor **inactivo** (`activeInHierarchy=[]`), y sigue inactivo en
  todos los samples hasta frame 1500 / t=25.92 s (`m_PostPlaybackState 3` confirmado).
- Gameplay continua: a t=23.4 s (frame 1368) `container=False`, 4 TMP activos de HUD y scores
  `0` / `9` (la AI ya anoto 9); `TutorialOverlay` root activo con hijos visuales inactivos
  (mismo comportamiento que Partida).
- Consola: en el primer intento de Play (no muestreado) la consola mostro 1 error
  `Exception: Service Commander.ICommandQueue not found` (ruido conocido del prelude dev al
  hacer Play directo de Game.unity, no del overlay); el segundo Play (muestreado) termino con
  **0 errores** en consola. Editor tras el smoke: Play detenido, `MainMenu.unity` reabierta en
  edit mode (`isDirty=False`), `Game.unity` sin cambios en disco.
- Limitaciones honestas: sin captura del Game view (solo muestreo de estado por frame); sin
  instrumentacion de tiempos exactos (el muestreo es por `EditorApplication.update`, no hay
  garantia sub-frame); tutorial (que desactiva `GameMode` en runtime) y PvP local (flip de
  `Player (2)`) no ejercitados; el texto real observado fue TimeAttack (FirstTo100 solo se ve
  como preview en las capturas); la apariencia en dispositivo no se evalua (Editor 900x1900).

## Retiro del placeholder `game_board_zone_veil_01`

- `Docs/art/placeholders-v1.md`: fila `game_board_zone_veil_01.png` -> `sin_slot`; mapa NEW 36:
  **0 `cableado` + 33 `sin_slot` + 3 `bloqueado`** (+1 REPLACE cableada
  `ball_state_frozen_01.png`); seccion "Velo legacy del countdown retirado tras matchintro".
- `Docs/art/evidence/captures-v1.md`: 0 filas (1 -> 0 capturas); `captures-v1.md` conserva la
  excepcion declarada `ball_state_frozen_01.png`.
- `Docs/art/manifest-refresh-visual-v1.md` §9: nota de retiro en la fila de tabla; csv §9 sin
  cambio. PNG, `.meta` y captura historica del veil permanecen.
- Gates medidos tras el retiro: `check_placeholder_wiring.py --plan` PASS (36 NEW: 0 cableado,
  33 sin_slot, 3 bloqueado; REPLACE 1 cableado `ball_state_frozen_01.png`; PENDIENTE 1 = esa
  fila REPLACE cableada sin captura, cubierta por `CAPTURE_EXCEPTIONS`; **no es 0** — la
  expectativa "PENDIENTE 0" del design no contaba la fila REPLACE de `ball_state_frozen_01`,
  que sigue igual que el baseline). `--require-captures` PASS (0 hallazgos; "1 cableada(s) sin
  captura: 1 declarada(s), 0 sin declarar" = `ball_state_frozen_01`). `check_capture_diff.py
  --verify-manifest` PASS (0/0). `check_placeholders.py` FAIL baseline (36 filas, 33
  GENERATED, 2 hallazgos IHDR del PNG historico del veil; no se toca el PNG).

## Regresiones

- Capturas frescas (`Capture(<screen>, false, null)`) de `partida`, `victory` y `defeat` (las
  otras pantallas de `Game.unity`): las 9 frescas fueron **byte-identicas** a sus 9 baselines
  (`Docs/art/verify/{partida,victory,defeat}/capture/`). `partida` no capta el overlay porque
  `1742248663` sigue `m_IsActive 0` en disco (su estado no lo muestra).
- `check_screen.py --screen <screen> --captures` PASS (0 hallazgos) para `matchintro` +
  `partida`, `victory`, `defeat`, `mainmenu`, `splash`, `login`, `matching`, `lobby`,
  `powerups`, `store`, `configuracion`, `instrucciones`, `ballpass`, `gameoptions`, `pvpresult`
  (baselines y frescas de las pantallas no-Game sin cambios; escenas no tocadas).
- Estaticos `check_screen.py --screen <screen>` PASS en las 16 pantallas; `matchintro
  --no-wiring` PASS.
- `selftest_screen_kit.py`: PASS 43/43 casos.
- `audit_art_manifest.py`: baseline intacto — `VIOLACIONES 4 en 2 reglas`, `ORPHAN 23`,
  `PX-ENTREGA-PENDING 6/6`, `RESULTADO FAIL` esperado (BG.jpeg sigue en MainMenu/BallPass/
  ExampleToPass; el veil es NEW no REPLACE).
- `selftest_art_gates.py`: `RESULTADO FAIL (25 casos, 4 hallazgos)` — igual al baseline.
- `build_screen.py --screen matchintro`: 10 writes (4 PNG + 4 `.meta` + manifiesto + ledger);
  2a corrida `0 writes`; output del backdrop sha256
  `c41a085f782e3a552881a05ac455e713c8a4e7050d6576e154dfab474e935d6b` (igual al de Partida).
- `deliveries-ui-v1.csv`: 111 -> 115 lineas (+4: composite + 3 svg). `Game.unity`: 986 -> 998
  docs (+12), 0 ids duplicados. `Docs/art/screens/{partida,victory,defeat,...}.md` sin diff;
  `Assets/Animations/StartGame/Starting.playable` sin diff.
- Edicion acotada: solo `Docs/art/screens/matchintro.md`, `Docs/art/ui/matchintro/*`,
  `Assets/Art/UI/MatchIntro*`, `Docs/art/screens/matchintro.build.json`,
  `Docs/art/deliveries-ui-v1.csv`, `Assets/Scenes/Game.unity`, `Docs/art/placeholders-v1.md`,
  `Docs/art/evidence/captures-v1.md`, `Docs/art/manifest-refresh-visual-v1.md`,
  `Docs/art/verify/matchintro/*`, `Docs/art/evidence/concepts/v57`, `v58-verify`, `index.html`.
  0 `.cs` y 0 archivos de kit (`tools/art`, `UiScreenCapture.cs`) en el diff. Arbol sucio ajeno
  excluido (no se toco nada fuera de esos paths).

## Re-baseline

Si cambia el arte/escena del overlay de MatchIntro: actualizar contrato -> `Capture("matchintro",
true, null)` -> `Capture("matchintro", false, null)` -> `python tools/art/check_screen.py
--screen matchintro --captures`; revisar la tabla de probes y la wave `v58-verify`.
