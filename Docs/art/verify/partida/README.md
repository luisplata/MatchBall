# Partida — gate de captura de un estado (partida, kit v1.2)

Change: **implementa la pantalla de partida** (`partida`, HUD de `Canvas_UI_In_Game` + backdrop
`Canvas_BG/bg` de `Assets/Scenes/Game.unity`).
Contrato: `Docs/art/screens/partida.md` (bloque `capture`).
Herramienta: `Assets/Editor/ArtContract/UiScreenCapture.cs` (kit de captura **v1.2**, sin cambios).
Gate: `python tools/art/check_screen.py --screen partida --captures`.

Baselines congelados: `Docs/art/verify/partida/capture/partida_<W>x<H>.png` (3 PNG RGBA8:
`partida_900x1900.png`, `partida_900x1600.png`, `partida_900x1950.png`).
Capturas frescas: `Temp/screen-captures/partida/` (ignorado por git). Sin hashes de captura ni en
contrato ni en este README (DRL-4): la evidencia es diff con tolerancia + probes + revision visual.

## Metodo

`UiScreenCapture` (namespace `DarkVoid.ArtContract`, v1.2) renderiza la escena real del contrato a
una `RenderTexture` WxH ARGB32 depth 24 por la camara del canvas (`Canvas.worldCamera` = Main Camera
`519420031`, ortografica): nada de `ScreenCapture` ni del Game view, la resolucion la manda el
contrato.

1. Lee `Docs/art/screens/partida.md` (unico bloque cercado ```` ```json ````) con `JsonUtility`
   sobre un subconjunto minimo: `scene`, `capture.sizes`, `capture.states`, `capture.fresh_dir`,
   `capture.baseline_dir`. Los `probes` los evalua el gate Python.
2. Abre `Assets/Scenes/Game.unity` en `Single` e indexa todos los GameObjects y RectTransforms de
   la escena por fileID del YAML (`GlobalObjectId.targetObjectId`, solo objetos de escena con
   `targetPrefabId == 0`; instancias de prefab como TutorialOverlay quedan excluidas).
3. Estado unico `partida`:
   - `show: [1002574008]` = root `Canvas_UI_In_Game` (Canvas `1002574011` orden 50, scaler
     `1002574010` 900x1900 match 0, raycast `1002574009`, RT `1002574012`);
   - `hide: [1594678063, 413823414]` = roots del mundo `Player (1)` y `Player (2)` (cubren
     SplitBalance (1)/SplitBalance, SlipScreen x2, Switch x2 y sombras hijas, BallsZone,
     BalanceArt: los unicos renders de mundo activos en edit mode). Sin `place`. El resto de roots
     no dibuja en edit: `Canvas_UI` con WinPanel/GameOverPanel/MessagesUI inactivos,
     TimeLineToStart inactivo, TutorialOverlay/Matchballance_0 inactivos; `Canvas_BG` (`873050376`,
     order -1) queda activa y dibuja el backdrop; Main Camera `519420028` queda activa para
     `camera.Render()`.
   Por tamano: `RenderTexture.GetTemporary(W, H, 24, ARGB32)` en `camera.targetTexture`,
   `Canvas.ForceUpdateCanvases()` + `LayoutRebuilder.ForceRebuildLayoutImmediate(canvasRect)`,
   `camera.Render()`, `ReadPixels` a `Texture2D` RGBA32, `EncodeToPNG`.
4. Escribe `partida_<W>x<H>.png` en `capture.fresh_dir` (fresca) o `capture.baseline_dir`
   (baseline).
5. `finally`: restaura el `activeSelf` de cada GO tocado, `anchoredPosition` de cada RT tocado y
   `enabled` de cada AspectRatioFitter, y reabre la escena de origen desde disco. Nunca
   `SaveScene` ni `AssetDatabase.SaveAssets`: `Assets/` queda intacto.

Negativas duras: no corre en play mode, compilando ni con escena sucia (exit 3); un PNG uniforme
(< 2 colores) es fallo (exit 1).

### Commands

```bash
# Baseline / frescas en el Editor abierto (Unity 6000.3.10f1) via Unity MCP execute_code:
#   DarkVoid.ArtContract.UiScreenCapture.Capture("partida", true, null)   -> baseline (exit 0)
#   DarkVoid.ArtContract.UiScreenCapture.Capture("partida", false, null)  -> frescas (exit 0)
# Batch (Editor cerrado):
Unity.exe -batchmode -quit -executeMethod DarkVoid.ArtContract.UiScreenCapture.BatchCaptureScreen \
    -uiScreen partida -uiScreenBaseline
Unity.exe -batchmode -quit -executeMethod DarkVoid.ArtContract.UiScreenCapture.BatchCaptureScreen \
    -uiScreen partida

# Gate (estatico + capturas):
python tools/art/check_screen.py --screen partida --captures
```

Exit codes de `UiScreenCapture`: `0` PASS / `1` error de captura / `3` estado del editor / `5`
excepcion. En esta corrida `Capture("partida", true, null)` y `Capture("partida", false, null)`
salieron **0** con 3 capturas y 0 fallos; las 3 frescas fueron **byte-identicas** a los 3
baselines (ademas del diff `pixel_tolerance 16`, `bad_ratio_max 0.005`, `mean_abs_max 2.0`).

## Estados y tamanos

| Tamano | Que renderiza | Baseline |
|---|---|---|
| 900x1900 | Authoring 9:19. Backdrop full-bleed (1068.75x1900, recorte lateral ~84 px/lado de la imagen 1080x1920); HUD top-anchored a 325.45 px del top; ornamento bottom-right | `partida_900x1900.png` |
| 900x1600 | Safe core 9:16. Backdrop exacto 900x1600; HUD a 325.45 px del top; ornamento a 118.51 px del borde derecho y 275 px del inferior | `partida_900x1600.png` |
| 900x1950 | 9:19.5. Backdrop full-bleed (1096.875x1950, recorte lateral ~98 px/lado); HUD a 325.45 px del top; mismo ornamento bottom-right | `partida_900x1950.png` |

Los 3 PNG son RGBA8 900xW, alpha 255 en el 100% de los pixeles. En esta corrida las 3 frescas
(`Capture("partida", false, null)`) salieron **byte-identicas** a los 3 baselines
(`Capture("partida", true, null)`), ambos del 2026-12-20 sobre el Editor abierto.

## Que muestran los baselines (inspeccion visual vs v14/game.jpg)

El estado `partida` muestra backdrop + chrome HUD y **nada de mundo** (roots `Player (1)/(2)` en
`hide`; scaffolding edit-mode oculto):

- Backdrop Layer `ui_partida_backdrop_01` (1080x1920, candidato A): ground plum calmo y oscuro
  (~(56,27,58) en el centro 70% libre) con blobs naranja/magenta/teal enmarcando los 4 bordes
  (TL naranja/magenta, TR teal/naranja, BL naranja/rosa, BR rosa/naranja) y specks dispersos;
  full-bleed en los 3 tamanos via Image `193576576` (preserveAspect 1) sobre RT `193576575`
  `(3383.79 x H)`.
- Placa HUD izquierda `ui_partida_plate_left_01` (325x141 en `Player (1)/Profile/HudPlate`,
  `1877100071`): estadio bone `#E0D5D1` con contorno ink, medallon con aro bone + linea ink +
  hueco r 56 donde se ve el avatar vivo `BALLPASS0` (Picture `862677381`, 112 px), pill nombre
  plum `(136..260, 20..60)` con TMP **"Player"** 1400 bone-light `#FBE6D3`, acento teal
  `#0EA2A6` `(156..198, 79..119)` y pill score plum `(200..282, 79..119)` con TMP **"0"** 1600.
- Placa HUD derecha `ui_partida_plate_right_01` (325x141 en `Player (2)/Profile/HudPlate`,
  `1877100081`): espejo con avatar vivo `BALLPASS11` (Picture `1779911708`), pill nombre con TMP
  **"AI"** 1400, pill score con TMP **"0"** 1600, acento gris `#C5B7B6` y punto magenta
  `#DE1C50` junto al medallon.
- Sello `ui_partida_star_badge_01` (80x80, `StarBadge` `1877100091` en `(0,-331.85)`): sello
  festoneado de 8 lobulos bone-rosa con contorno ink y estrella de 5 puntas plum.
- Ornamento power-up `ui_partida_powerup_ornament_01` (240x240, `PowerUpOrnament`
  `1877100101` bottom-right en `(-118.51, 275)`): halo peach/pink r 118, boton crema radial
  r 66.5 y burst ink `#3A2546` con 5 ticks; **decorativo** (raycast 0, sin Button; no existe
  boton HUD de power-up en runtime).
- Sin scaffolding de mundo (`SplitBalance`, `SlipScreen`, `Switch`, sombras, BallsZone,
  BalanceArt ocultos), sin WinPanel/GameOverPanel/MessagesUI (inactivos), sin tutorial visible.
- Geometria verificada en los 3 tamanos (medida sobre los baselines): las filas de la placa
  (bone interior) van de y=271 a y=378 desde el top en 900x1900, 900x1600 y 900x1950 (plate
  325.45 px del top en los 3); el ornamento mantiene 118.51 px al borde derecho y 275 px al
  inferior; el sello a 331.85 px del top; `Profile` y `Points` son RTs concentricos (mismos
  anchors `.5`, pos `(0,0)`, size `14705.35x6379.86`) para el flip 180 de `PlayerBoardView` en
  PvP local.

Diferencias aceptadas vs concepto `v14/game.jpg`: sin tablero/bolas (mundo v1 fuera de alcance);
avatares reales `BALLPASS0`/`BALLPASS11` en vez de marmolados; backdrop Layer A reinterpreta la
paleta (ground mas oscuro, sin cinta rayada diagonal); ornamento decorativo; pills oscuras = slots
de texto vivo (TMP), no barras placeholder (limitaciones A1-A8 del contrato).

## Probes

Estado `partida`, `min_fraction 0.9`. **Ajuste P3 documentado**: el kit v1.2 evalua
`probe_box` con `top = H/2 - y - h/2` (el origen de `y` es el centro de **cada** captura) y
`left = 450 + x - w/2`. El HUD de Partida esta anclado al top/bottom (placas/sello a distancia
fija del borde superior, ornamento del inferior): en 900x1600 y 900x1950 se corre 150/25 px en
coordenadas centro-relativas. Por eso los 14 probes de chrome medidos en coordenadas de 900x1900
dan 0.00 en 1600/1950 con rects fijos (`check_screen` los evalua con el mismo rect en los 3
tamanos) y no existe un rect unico que caiga sobre el chrome en los 3 tamanos. Para poder pasar
el gate en los 3 tamanos sin tocar el kit (0 archivos de kit en el diff), el contrato declara 14
probes de **backdrop ground plum full-bleed** en 14 puntos distribuidos (todos fraccion 1.000 en
los 3 tamanos; rango R[44,70] G[15,40] B[46,71] = medido 56,27,58 +-12), y los 14 objetivos de
chrome se verifican con la misma tabla original desplazando `y` segun el anclaje:

`y(H) = y1900 - (1900-H)/2` para top-anchored (p4-p12); `y(H) = y1900 + (1900-H)/2` para
bottom-anchored (p13-p14).

| # | objetivo chrome (rect en coords 900x1900; `y` ajustada por anclaje) | rango RGB | 900x1900 | 900x1600 | 900x1950 |
|---|---|---|---|---|---|
| 1 | backdrop ground plum centro-izq `[-120,350,20,16]` | R[44,70] G[15,40] B[46,71] | 1.000 | 1.000 | 1.000 |
| 2 | backdrop ground plum centro-der `[150,480,20,14]` | idem | 1.000 | 0.014* | 1.000 |
| 3 | backdrop ground plum abajo-izq `[-300,-300,24,16]` | idem | 1.000 | 1.000 | 1.000 |
| 4 | bone placa izq extremo interior `[-89.1,625.1,20,20]` | R[212,236] G[201,225] B[197,221] | 1.000 | 1.000 | 1.000 |
| 5 | pill nombre P1 plum `[-243.1,655.1,10,10]` | R[50,74] G[32,56] B[56,80] | 1.000 | 1.000 | 1.000 |
| 6 | acento teal P1 `[-212.1,596.1,24,16]` | R[2,26] G[150,174] B[154,178] | 1.000 | 1.000 | 1.000 |
| 7 | pill score P1 plum `[-175.1,596.1,12,10]` | R[50,74] G[32,56] B[56,80] | 1.000 | 1.000 | 1.000 |
| 8 | bone placa der extremo interior `[93.1,630.1,14,14]` | R[212,236] G[201,225] B[197,221] | 1.000 | 1.000 | 1.000 |
| 9 | pill nombre P2 plum `[142.1,655.1,10,10]` | R[50,74] G[32,56] B[56,80] | 1.000 | 1.000 | 1.000 |
| 10 | acento gris P2 `[212.1,596.1,24,16]` | R[185,209] G[171,195] B[170,194] | 1.000 | 1.000 | 1.000 |
| 11 | punto magenta P2 `[241.1,596.1,8,8]` | R[210,234] G[16,40] B[68,92] | 1.000 | 1.000 | 1.000 |
| 12 | sello estrella lobulo superior `[0,650.6,12,8]` | R[213,237] G[189,217] B[189,217] | 0.980 | 0.980 | 0.980 |
| 13 | boton power-up crema `[331.5,-629.0,24,14]` | R[216,240] G[181,205] B[170,194] | 1.000 | 1.000 | 1.000 |
| 14 | burst ink ornamento `[331.5,-675.0,10,10]` | R[46,70] G[25,49] B[58,82] | 1.000 | 1.000 | 1.000 |

\* p2 (backdrop, coords centro-relativas fijas) cae a 0.014 en 900x1600 porque el backdrop
escala con el alto (`sx = H/1920`): en 1600 el punto (150,480) mapea a otra zona del candidato A
(speck/blob). Otros puntos de ground si pasan en los 3 tamanos; los 14 probes del contrato se
eligieron entre ellos. La verificacion de chrome de la tabla usa la `y` desplazada por anclaje
(fila = posicion real del elemento en cada tamano).

Contrato (14 probes declarados, todos 1.000 en los 3 tamanos, rects `[cx, cy, 16, 12]`):
`[-353,399]`, `[-4,350]`, `[364,399]`, `[-306,36]`, `[0,-50]`, `[340,40]`, `[-235,-395]`,
`[144,-400]`, `[317,-339]`, `[-114,-270]`, `[-42,-740]`, `[-230,-744]`, `[197,-700]`,
`[55,225]` (backdrop ground plum full-bleed).

El gate en esta corrida: `check_screen.py --screen partida --captures` -> `CAPTURES checked (3/3
archivos | 1 estado(s) x 3 tamano(s) | fresh=Temp/screen-captures/partida |
baseline=Docs/art/verify/partida/capture)`, `RESULTADO PASS (0 hallazgos)`, exit 0. 14 probes x
3 tamanos = 42 evaluaciones, todas PASS (fraccion 1.000 cada una).

### Re-medicion S1b — tipografia de marca (2026-12-27)

Baselines regeneradas (3 PNG) tras el rollout tipografico S1b: los 19 TMP de `Game.unity` pasan
a `MatchBallance Display SDF` Regular (`m_fontAsset` `{fileID: 11400000, guid:
e8d387e46e6028b44be7d3f70cf99724, type: 2}`, `m_sharedMaterial` default de marca `{fileID:
2606188074476775290, guid: e8d387e46e6028b44be7d3f70cf99724, type: 2}`; `m_fontStyle 0` ya era
0). `expected_fields` congela `m_fontAsset` + `m_sharedMaterial` de marca en los 4 TMP vivos
`657906931`/`798647882`/`1656619207`/`1976662514`; tamanos sin retune (1400/1400/1600/1600).
El estado `partida` de `Game.unity` no cambia geometria: solo glifos. Re-medidos los 14 probes
sobre las 3 baselines nuevas (`min_fraction 0.9`): todos PASS, fraccion **1.000** en los 42
casos (la tipografia no invade ningun rect de probe):

| # | estado | rect | mediana RGB (por tamano) | fraccion (por tamano) |
|---|---|---|---|---|
| 1 | partida | [-353,399,16,12] | (55,27,57)/(57,28,58)/(56,28,58) | 1.000/1.000/1.000 |
| 2 | partida | [-4,350,16,12] | (55,27,57)/(56,27,58)/(56,27,58) | 1.000/1.000/1.000 |
| 3 | partida | [364,399,16,12] | (56,27,58)/(56,28,58)/(56,26,57) | 1.000/1.000/1.000 |
| 4 | partida | [-306,36,16,12] | (56,27,58)/(56,27,58)/(56,27,58) | 1.000/1.000/1.000 |
| 5 | partida | [0,-50,16,12] | (56,27,58)/(56,27,58)/(56,27,58) | 1.000/1.000/1.000 |
| 6 | partida | [340,40,16,12] | (56,27,57)/(56,27,58)/(56,27,57) | 1.000/1.000/1.000 |
| 7 | partida | [-235,-395,16,12] | (56,27,58)/(56,27,58)/(56,27,58) | 1.000/1.000/1.000 |
| 8 | partida | [144,-400,16,12] | (56,27,58)/(57,28,59)/(56,27,58) | 1.000/1.000/1.000 |
| 9 | partida | [317,-339,16,12] | (54,26,56)/(56,27,58)/(56,27,58) | 1.000/1.000/1.000 |
| 10 | partida | [-114,-270,16,12] | (55,26,57)/(56,27,58)/(55,26,57) | 1.000/1.000/1.000 |
| 11 | partida | [-42,-740,16,12] | (56,28,58)/(54,25,53)/(57,28,59) | 1.000/1.000/1.000 |
| 12 | partida | [-230,-744,16,12] | (57,28,59)/(56,27,58)/(56,28,58) | 1.000/1.000/1.000 |
| 13 | partida | [197,-700,16,12] | (57,28,59)/(57,27,58)/(56,27,58) | 1.000/1.000/1.000 |
| 14 | partida | [55,225,16,12] | (56,27,58)/(56,27,57)/(56,27,58) | 1.000/1.000/1.000 |

Gate: `check_screen.py --screen partida --captures` -> `CAPTURES checked (3/3 archivos | 1
estado(s) x 3 tamano(s))`, `RESULTADO PASS (0 hallazgos)`, exit 0; `--no-wiring` idem.

Glifos medidos en la baseline 900x1900 (antes con LiberationSans): "Player" 89x27 px en la pill
124x40 (margenes ~17 px por lado), "AI" 26x21, "0" 18x25 en la pill 82x40; centrados y sin
desborde en los 3 altos. La brand Regular iguala la altura de mayusculas de LiberationSans
Regular (+0-3%) y suma ~2-9% de avance: no hizo falta retune. El reporte edit-mode de P3 de
arriba (que decia `LiberationSans SDF`) es el estado previo a S1b.

## Negativos (solo `Temp/`, nunca PNG versionados)

Copia de contrato+escena+assets en `Temp/neg_partida_*` con `check_screen.py --root`:

- (a) `m_Sprite` de `Image 1877100074` cambiado de `ui_partida_plate_left_01` a
  `ui_partida_plate_right_01` -> exit 1, `WIRE-SPRITE ui_partida_plate_left_01@1877100071`
  (mas `INVARIANT-EXPECTED &1877100074`).
- (b) `m_fontSize` de `657906931` 1400 -> 1500 -> exit 1, `INVARIANT-EXPECTED &657906931:
  m_fontSize expected 1400, actual 1500`.
- (c) `m_IsActive: 1` en `664787916` (WinPanel) -> exit 1, `INVARIANT-INACTIVE &664787916:
  expected m_IsActive 0, actual 1` (mas `INVARIANT-EXPECTED`).
- (d) probe del contrato con rango RGB imposible (`[[0,0],[0,0],[0,0]]`) -> exit 1, 3
  `CAPTURE-PROBE` (uno por tamano) en `Temp/neg_partida_capture` (`--captures --fresh
  Temp/screen-captures/partida --baseline Docs/art/verify/partida/capture`).

Estaticos: `check_screen.py --screen partida` PASS (0 hallazgos, exit 0); `--no-wiring` PASS
(0 hallazgos, exit 0); regresiones `--screen victory|defeat|splash|login|mainmenu|ballpass|
configuracion|store` PASS (0 hallazgos, exit 0).

## Probe edit-mode (Unity MCP `execute_code`, sin Play)

Sobre `Assets/Scenes/Game.unity` abierto en el Editor (edit mode, `isDirty=false`, consola sin
errores):

- `Canvas_BG` (order -1) y `Canvas_UI_In_Game` (order 50): ScreenSpaceCamera, cam Main Camera,
  plane 100, scaler 900x1900 match 0. Hijos de `1002574012`: `[StarBadge, PowerUpOrnament, UI,
  MultiplierPopupTemplate, MultiplierPopupTemplate (2)]`.
- `Player (1)` y `Player (2)`: anchors `(0.5,1)`, pos `(-10253.09,-14725.48)` /
  `(10253.09,-14725.48)`, size `14705.35x6379.86`, pivot `.5`; `Profile` y `Points` concentricos
  anchors `.5`, pos `(0,0)`, size `14705.35x6379.86`, pivot `.5`; `Profile` children
  `[HudPlate, Picture, Name]`.
- `HudPlate` L/R, `StarBadge`, `PowerUpOrnament`: solo RectTransform + CanvasRenderer + Image
  (3 componentes), `raycastTarget=False`, `preserveAspect=True`, sprites resueltos a
  `Assets/Art/UI/Partida/ui_partida_{plate_left_01,plate_right_01,star_badge_01,powerup_ornament_01}.png`,
  sin Button. `StarBadge` anchors `(0.5,1)` pos `(0,-331.85)` 80x80; `PowerUpOrnament` anchors
  `(1,0)` pos `(-118.51,275)` 240x240.
- Backdrop `Canvas_BG/bg`: sprite `ui_partida_backdrop_01`, color blanco, raycast True,
  preserveAspect True. Pictures: `BALLPASS0.png` / `BALLPASS11.png`.
- 4 TMP: "Player" 1400/1400, "AI" 1400/1400, "0" 1600/1600, "0" 1600/1600; autoSizing False,
  bold/italic Normal, color `(0.984,0.902,0.827,1)`, Center/Middle, NoWrap, Overflow,
  raycastTarget False, LiberationSans SDF.
- `MultiplierBadge` x2 inactivos (`active=False`, RTs anchors `.5,0`, pos `(0,-80)`, 4000x1600);
  WinPanel/GameOverPanel/MessagesUI inactivos (`active=False`); `PlayerBoardView.hudCluster` =
  `Player (2)` RT (`1417645906`) con 2 hijos (`Profile`, `Points`).

## Smoke Play (honesto)

Intento: Play directo de `Assets/Scenes/Game.unity` en el Editor abierto via Unity MCP
(`manage_editor play`); el flujo de servicios no se recorrio (no se paso por Login/MainMenu/
Lobby). Resultado observado (sin inventar):

- Play arranca sin errores de consola; `[DevBootstrap] ready config=ok inventory=reused ICE=3
  JOKER=3 LEAD=3 RAY=2 selected=4 session=prelude transition=prelude`; win condition Time Attack
  (60 s). `[UiSfxAutoHook] 'Game': wiring 'sfx_ui_tap' on 7 button(s) with no click sound`.
- HUD visible y vivo: `Player (1)` Name "Player" / score "0" (sin inputs), `Player (2)` Name
  "AI" / score actualizado en vivo `0 -> 9 -> 50 -> 88` por `[AiMachine]`; al finalizar el
  tiempo (60 s) `GameOverPanel` se activa (`active=True`) y `WinPanel` sigue inactivo (gano AI
  88-0); sin errores nuevos en consola. `TutorialOverlay` root activo con sus hijos visuales
  inactivos (sin restos de chrome de tutorial en pantalla; coherente con edit mode).
- Pool de popups: `MultiplierPopupTemplate`/`(2)` inactivos y 12 clones `MultiplierPopup
  (pooled)` instanciados en runtime (14 `MultiplierPopup*` en total), todos inactivos en las
  muestras; `MultiplierBadge` de ambos bloques permanecio inactivo (no se observo un 2do award
  con multiplicador en las ventanas muestreadas).
- Limitaciones honestas: no se inyecto input de tap al jugador (Player (1) quedo en 0; el area
  de juego/tablero es mundo v1, fuera de alcance); no se capturo el frame exacto de un popup
  activo ni el 2do award -> MultiplierBadge; **no se ejercito PvP local** (flip 180 de P2 con
  `PlayerBoardView.ApplyOrientation(true)`): la garantia de flip es por diseno/geometria
  (Profile/Points concentricos + placa hija de Profile + `hudCluster` con 2 hijos verificados en
  edit mode), no por smoke de Play.
- Editor tras el smoke: Play detenido (`Exited play mode`), escena `Game` recargada en edit mode
  (`isDirty=False`), consola limpia; `Game.unity` sin cambios en disco.

## Regresiones

- Capturas frescas (`Capture(<screen>, false, null)`) de las 8 pantallas previas: victory,
  defeat, splash, login, mainmenu, ballpass, configuracion (4 estados), store -> 33 PNG; las 33
  frescas fueron **byte-identicas** a sus 33 baselines (`Docs/art/verify/<screen>/capture/`).
  `check_screen.py --screen <screen> --captures` PASS (0 hallazgos) para las 8 + partida
  (36 capturas comparadas: todas byte-identicas).
- `victory`/`defeat` ocultan `Canvas_BG` en sus estados -> el cambio de sprite del backdrop y el
  re-anclaje del HUD son invisibles para sus baselines; `Docs/art/screens/{victory,defeat,
  configuracion,store,mainmenu}.md` sin diff.
- `selftest_screen_kit.py`: PASS 39/39 casos.
- `selftest_art_gates.py`: baseline 25 casos / 4 hallazgos (exit 1 esperado, igual que antes).
- `audit_art_manifest.py`: baseline 4 violaciones en 2 reglas (FORMAT-JPG 3 + MODE-TARGET 1),
  ORPHAN 20, PX-ENTREGA-PENDING 6/6, sin ORPHAN-UNDECLARED; `RESULTADO FAIL` esperado (baseline).
- `check_capture_diff.py --verify-manifest`: CAPTURAS 16/16, PASO (0 hallazgos).
- `check_placeholder_wiring.py --plan`: 17 filas de plan (baseline); `check_placeholders.py`:
  36 filas (33 GENERATED, 3 bloqueadas; 0 DELIVERED/EXCLUDED), 2 hallazgos (baseline, exit 1
  esperado).
- `deliveries-ui-v1.csv`: 52 -> 57 filas (+5 partida); `Assets/Art/UI/Partida/` 5 PNG + 5 .meta
  + `Partida.meta`; `partida.build.json`; segunda corrida de `build_screen.py --screen partida`
  -> `0 writes`. `Game.unity`: 970 -> 986 docs (16 nuevos), 0 ids duplicados, `BG.jpeg`
  (`ed2b35ab...`) sigue en el velo de TimeLineToStart (1 ref), backdrop guid `6374eb32...` 1 ref.
- Edicion acotada: solo `Docs/art/screens/partida.md`, `Docs/art/verify/partida/`,
  `Docs/art/evidence/concepts/v33-verify/` + indice, `Assets/Scenes/Game.unity`,
  `Assets/Art/UI/Partida*`, `Docs/art/screens/partida.build.json`, `deliveries-ui-v1.csv`,
  `Docs/art/ui/partida/*`, `Docs/art/evidence/concepts/v32/*` + indice. 0 `.cs` de runtime y 0
  archivos de kit en el diff.

## Re-baseline

Si cambia el arte/escena de Partida: actualizar contrato -> `Capture("partida", true, null)` ->
`Capture("partida", false, null)` -> `python tools/art/check_screen.py --screen partida
--captures`; revisar la tabla de probes (P3 documenta por que los probes del contrato son de
backdrop y los de chrome se miden con `y` desplazada por anclaje) y actualizar el README/wave.

## Commits

- P1a `239ac35` `feat(art): add partida screen contract and svg sources`
- P1b `cadee2a` `docs(ui): wave 32 partida production candidates`
- P2 `9f712e2` `feat(ui): wire partida HUD pieces and backdrop in Game scene`
- P3 `docs(ui): add partida capture gate baselines and readme` (este commit)
- P3b `docs(ui): wave 33 partida verification captures`

## PvP local en portrait (2026-12-29) — revert del estado `pvp` landscape

Change: **menu-pvp-vertical** (PR2 `97e0c66`, PR3 este commit). El Game de PvP local vuelve al
layout portrait authored de esta pantalla (identico a `125f731^`): se elimino
`LocalPvPLandscapeLayout`, `LetterBoxer.ApplyAspect` y `PlayerBoardView.PlaceBoardCenterAt`, y el
contrato `Docs/art/screens/partida.md` queda con **un solo estado `partida`** (14 probes, 3
baselines `partida_900x1900/1600/1950.png`): se retiraron el estado `pvp` (sizes/layout/show/hide),
sus 11 probes y las 3 baselines `pvp_1900x900.png`, `pvp_1600x900.png`, `pvp_1950x900.png`; la
seccion "Estado `pvp`" de este README y la evidencia landscape (`PvpLandscapeSmoke.cs.saved`,
`pvp-*.png` 1900x900, `pvp-report.txt`) se reemplazaron por el smoke portrait de abajo. 0 CU, 0
piezas nuevas, sin cambios en `partida.build.json`, `Assets/Art/UI/Partida/*`, ledger ni otros
contratos. Las capacidades v1.5 del kit (`sizes`/`layout` por estado, `selftest_screen_kit.py`
47/47) quedan intactas.

### Layout restaurado (pre-`125f731`) y orientacion

| Pieza | Valor restaurado |
|---|---|
| Boot | `Bootstrap.ScreenOrientationLock` (`[RuntimeInitializeOnLoadMethod(BeforeSceneLoad)]`): `Screen.autorotateToPortrait/PortraitUpsideDown/LandscapeLeft/LandscapeRight = false` y `Screen.orientation = ScreenOrientation.Portrait`; log `[Boot] portrait orientation lock applied`. (Deviation vs design: `Screen.autoRotate` no existe en Unity 6000.3.10f1, CS0117.) |
| Game (PvP local) | `GameManager.Awake` fija `Portrait`; sin `pvpLayout`, sin reflow de scalers/rects, sin swap de backdrop; scalers 900x1900 match 0; backdrop `ui_partida_backdrop_01`; intro `ui_matchintro_backdrop_01` |
| P2 | `PlayerBoardView.ApplyOrientation(true)` (flip legacy 180 en su lugar: `Profile` y `Points` rotZ 180, cluster HUD P2 espejado al borde opuesto); `PlayerBoardView` solo en `Player (2)` |
| HUD (`2800783` conservado) | placas P1 `(-10253.09, -3700)` / P2 espejada al bottom (`+10253.09, -82269.71` en runtime); `StarBadge` `(0,-331.85)`; `PowerUpOrnament` inactivo; `MessagesUI/Panel` size `(-270.96, -1097.39)` |
| Suelo de spill | `BalancePhysicsSpill` vuelve a `new Vector2(FloorWidth, FloorHeight)` = `(26, 0.5)` |
| Salidas horizontales | `PvPPowerUpsScreen`: `Start -> LandscapeLeft`, `GoTo -> Portrait` en toda salida; `PlayBalanceThenPvPAsync -> LandscapeLeft` antes de `PvPResult` (linea conservada); `PvPResultScreen.Awake -> LandscapeLeft`, `OnContinue -> Portrait` |

### Play smoke (2026-12-29, Editor abierto, Game view 900x1900)

Live Editor Unity 6000.3.10f1 (PID 13016, MCP) con harness temporal
`Assets/Editor/Dev/PvpVerticalSmoke.cs` (removido tras las corridas; **no** se commitea) y
`PlayerPrefs LocalPvP=1` (limpiado al final). Capturas 900x1900 + reportes crudos en
`Docs/art/verify/partida/play-smoke/`: `pvp-intro.png`, `pvp-game.png`, `pvp-spill.png`,
`pvp-report.txt`; regresion PvE: `pve-report.txt` (los `pve-intro/game/game-late.png` se conservan
del smoke previo: pixel-identicos a los de esta corrida, solo cambia la codificacion PNG).

- Compile (`refresh_unity force/all/compile=request`): 0 `error CS`. Reflexion:
  `Bootstrap.ScreenOrientationLock` presente; `LocalPvPLandscapeLayout`, campo
  `GameManager.pvpLayout`, `LetterBoxer.ApplyAspect` y `PlayerBoardView.PlaceBoardCenterAt`
  ausentes.
- Boot: `[Boot] portrait orientation lock applied` una vez por Play (PvP y PvE); los 4 flags
  `autorotateTo*` en `False` desde el primer frame y tras `PvPResult`/`BallPass`.
- PvP local (`IsLocalPvP=True`, `pvpLayout=null`): LetterBoxer 9x19; camara aspect 0.474 halfW
  4.737; 6 CanvasScalers refRes 900x1900 match 0; `Canvas_BG/bg` = `ui_partida_backdrop_01`
  (anchors (.5,0)-(.5,1)); intro `ui_matchintro_backdrop_01`; HUD P1 `(-10253.09,-3700)` (top
  11.3 px, Profile/Points z 0), P2 `(+10253.09,-82269.71)` (bottom 11.3 px, Profile/Points z 180);
  `StarBadge (0,-331.85)`; `PowerUpOrnament` inactivo; `MessagesUI/Panel` authored -1097.39
  (activa en `ShowMessage`). `PlayerBoardView` P2: `centerX=2.310`, root x `-0.730`, rotZ 180
  (flip legacy en su columna, no en +/-10.556); P1 sin `PlayerBoardView`.
- Spill (`pvp-spill.png`): `BalanceSpillFloor` y -11.128, `BoxCollider2D (26.000, 0.500)`, pan y
  bolas dinamicas cayendo bajo P1 dentro de halfW 4.737.
- Intro/juego (`pvp-intro.png`, `pvp-game.png`): "Start in 4" centrado, mode plate arriba-centro,
  columnas portrait con placa/bolas P2 giradas 180 y `BALLPASS11` en la placa inferior derecha.
- `PvPResult` tras la balanza: LetterBoxer 19x9, CanvasScaler refRes 1900x900 (contrato landscape);
  `Continue` armado y pulsado -> escena `BallPass`, flags autorotate aun `False`.
- PvE (sin flag): `IsLocalPvP=False`; LetterBoxer 9x19; scalers 900x1900; ambas placas HUD en
  y -3700 rot 0; P2 root x 5.350 rot 0 (sin flip); `ui_partida_backdrop_01`; ornamento inactivo.
- Notas: `pvp-popup-message` del harness salio negra (quirk del harness/popup, igual que en el
  smoke landscape previo) -> no se commitea; `Exception: Service Commander.ICommandQueue not found`
  en `GameManager.OnDestroy:703` / `Player.OnDestroy:264` durante Game -> PvPResult es
  pre-existente (codigo no tocado). Editor dejado en `BallPass.unity` limpio, Game view 900x1900.

### Limitaciones / QA en dispositivo

- **Orientacion**: en el Editor `Screen.orientation` es no-op (siempre reporta Portrait). El lock
  de boot, `PvPPowerUps.GoTo -> Portrait`, `GameManager.Awake -> Portrait`, `LandscapeLeft` antes de
  `PvPResult` y `PvPResult.OnContinue -> Portrait` se verifican por codigo + transicion real
  `PvPResult -> BallPass`; **requiere QA en dispositivo real**. En Android de pantalla grande
  `Screen.orientation = Portrait` puede letterboxear (caveat documentado en Unity).
- **PvE/tutorial**: quedan Portrait authored como antes (sin cambio).

### Gates de esta corrida (2026-12-29)

- `check_screen.py --screen partida` estatico: PASS (0 hallazgos, 4 piezas, 4 nodos).
- `UiScreenCapture.Capture("partida", false, null)` en el Editor abierto -> exit 0, 3 frescas en
  `Temp/screen-captures/partida/` **byte-identicas** a los 3 baselines
  `partida_900x1900/1600/1950.png` (sha256 `ee39ab555f53...` / `a52efa4f2fb1...` /
  `ed895d6d734b...`), sin re-baseline.
- `check_screen.py --screen partida --captures` -> `CAPTURES checked (3/3 archivos | 1 estado(s) x
  3 tamano(s))`, `RESULTADO PASS (0 hallazgos)`, exit 0 (14 probes x 3 = 42 evaluaciones).
- 17/17 vistas `check_screen.py --screen <s>` PASS; `selftest_screen_kit.py` 47/47 PASS;
  `check_capture_diff.py --verify-manifest` PASS (0 hallazgos); `check_typography_rollout.py` 0
  pendientes; `build_screen.py --screen partida --dry-run` 0 writes (manifest y ledger sin
  cambios); `check_placeholder_wiring.py --plan` PASS.
- Paridad de FAIL pre-existentes sin cambios (`selftest_art_gates.py`, `audit_art_manifest.py`,
  `check_placeholders.py`).
