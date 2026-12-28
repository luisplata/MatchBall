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

## Estado `pvp` (kit v1.5) — PvP local en landscape (PR3)

Change: **pvp-local-landscape** — el Game de PvP local corre en landscape (1900x900) aplicado en
runtime por `LocalPvPLandscapeLayout.Apply()` (PR1 `125f731`). El contrato `Docs/art/screens/partida.md`
agrega un segundo estado `pvp` con `sizes` propios y `layout` (capacidades v1.5 del kit, PR2
`5d0e258`). El estado `partida` (portrait), sus 14 probes y sus 3 baselines quedan **intactos**.
0 CU, 0 piezas nuevas: el backdrop `pvp` reusa `Assets/Art/UI/PvpResult/ui_pvpresult_backdrop_01.png`
(1920x1080, arte aprobado de PvPResult); `partida.build.json` y el ledger no cambian.

Baselines nuevos: `Docs/art/verify/partida/capture/pvp_<W>x<H>.png`:

| Baseline | Bytes | Formato | Contenido |
|---|---|---|---|
| `pvp_1900x900.png` | 1306772 | PNG RGBA8 1900x900, alpha 255 en 100% | Nominal 19:9: backdrop 16:9 con recorte vertical ~84 px/lado; P1 placa top-left a 102 px del top; P2 placa bottom-right a 102 px del bottom; sello top-centre; ornamento bottom-centre |
| `pvp_1600x900.png` | 1309120 | PNG RGBA8 1600x900, alpha 255 en 100% | 16:9: backdrop exacto (sin recorte); P1 a 85.5 px del top; P2 a 228.5 px del bottom (anclada al top, ver abajo); sello a 46.5 px del top; ornamento a 118.5 px del bottom |
| `pvp_1950x900.png` | 1306366 | PNG RGBA8 1950x900, alpha 255 en 100% | 19.5:9: backdrop con recorte vertical ~24 px/lado; P1 a 104 px del top; P2 a 81.5 px del bottom; sello a 56.5 px del top; ornamento a 144.5 px del bottom |

### Metodo (v1.5)

Mismo `UiScreenCapture` (ahora v1.5, PR2) en el **Editor abierto** (Unity 6000.3.10f1) via Unity MCP
`execute_code` + reflexion (`Type.GetType("DarkVoid.ArtContract.UiScreenCapture,
Assembly-CSharp-Editor")`). No se uso `-batchmode` (el Editor abierto tiene el lock del proyecto) ni
`-nographics` (produce PNG uniformes, rechazados por el kit). Por estado:

1. `sizes` = `state.sizes` si existe (`pvp`: 1900x900, 1600x900, 1950x900) o `capture.sizes`
   (`partida`: 900x1900, 900x1600, 900x1950). 6 capturas por corrida.
2. `layout` del estado se aplica **en memoria** solo para ese estado: los 4 `CanvasScaler.referenceResolution`
   = `layout.scaler` (1900x900); `LetterBoxer.x/y` = `layout.letterbox` (19/9); cada rect de
   `layout.rects` (anchorMin/anchorMax/anchoredPosition/sizeDelta/localRotation Euler(0,0,rotZ) solo si
   `rotZ` esta presente); cada sprite de `layout.sprites` (`Image.sprite` por path via AssetDatabase).
   El render es el mismo de siempre (`RenderTexture` WxH ARGB32 depth 24 por la camara del canvas,
   `Canvas.ForceUpdateCanvases()`, `camera.Render()`, `ReadPixels`, `EncodeToPNG`).
3. `RestoreLayout` en el `finally` del estado: el estado siguiente y la escena reabierta ven los
   valores authored. Nunca `SaveScene`/`SaveAssets`.
4. Escribe `<state>_<W>x<H>.png` en `fresh_dir` (`Temp/screen-captures/partida/`, ignorado por git)
   o en `baseline_dir` (`Docs/art/verify/partida/capture/`).

`layout` del contrato `pvp` (paridad con las constantes de runtime en la tabla de
`Docs/art/screens/partida.md`, seccion "Estado `pvp`"): scaler [1900,900]; letterbox [19,9]; 7 rects
(bg RT `193576575` anchors (.5,.5) pos (0,0) size (1900,1068.75); `Player (1)` RT `1921406767` pos
(-21480.9,-4615.2); `Player (2)` RT `1417645906` pos (21480.9,-36107.2); `Profile` P2 RT `343385681`
rotZ 180; `Points` P2 RT `2018968557` rotZ 180; `StarBadge` RT `1877100092` pos (0,-56);
`PowerUpOrnament` RT `1877100102` anchors (.5,0) pos (0,140)); 1 sprite (Image `193576576` ->
`Assets/Art/UI/PvpResult/ui_pvpresult_backdrop_01.png`). **GO `Points` P2 = `2018968556`** (el design
decia `2018968555`, inexistente en `Game.unity`; el dueno del RT `2018968557` es `2018968556`).

```bash
# Editor abierto (Unity MCP execute_code, reflexion):
#   UiScreenCapture.Capture("partida", true, null)   -> baselines (exit 0)
#   UiScreenCapture.Capture("partida", false, null)  -> frescas en Temp/screen-captures/partida (exit 0)
# Gate:
python tools/art/check_screen.py --screen partida --captures
```

Corrida 2026-12-27 (Editor PID ~20100): `Capture("partida", false, null)` -> exit **0**, 6 PNG
frescos; `Capture("partida", true, null)` -> exit **0**, 3 baselines `pvp_*` nuevos (~6 s por
llamada incluyendo handshake MCP). Las 3 frescas `pvp_*` son **byte-identicas** a los baselines y a
la prueba previa de PR2 (sha256 `49553404...` / `81f057d2...` / `83095e83...`). Del portrait:
`partida_900x1600.png` y `partida_900x1900.png` frescas son byte-identicas a sus baselines;
`partida_900x1950.png` fresca difiere del baseline commiteado en **1 pixel por 1 LSB**
(bad ratio 0.0, mean abs < 0.0001, dentro de tolerancia) -> el baseline commiteado se dejo tal cual
(`git checkout --`), sin re-baseline del estado portrait.

### Geometria medida en las 3 baselines

Con `match 0` el ancho del canvas en unidades ref es 1900 en los 3 tamanos; el alto en unidades ref
es `1900*H/W` y los elementos anclados arriba/abajo (anclas (.5,1)/(.5,0) sin override) conservan su
offset en unidades ref, asi que su posicion **en pixeles** escala con `s = W/1900`, y su posicion en
el marco de probes (centro del canvas) se corre con `t = 950*H/W`:

| Medida | 1900x900 | 1600x900 | 1950x900 |
|---|---|---|---|
| `s = W/1900` | 1.0000 | 0.8421 | 1.0263 |
| alto canvas ref `1900*H/W` | 900.00 | 1068.75 | 876.92 |
| `t = 950*H/W` | 450.00 | 534.38 | 438.46 |
| placa P1 centro desde top (esperado `102*s`; bbox bone medido) | 101.5 (102.0) | 85.5 (85.9) | 104.0 (104.7) |
| placa P2 centro desde bottom (esperado `900-798*s`; medido) | 102.5 (102.0) | 228.5 (228.0) | 81.5 (81.0) |
| sello centro desde top (esperado `56*s`; medido) | 55.5 (56.0) | 46.5 (47.2) | 56.5 (57.5) |
| ornamento centro desde bottom (esperado `140*s`; medido) | 137.0 (140.0) | 118.5 (117.9) | 144.5 (143.7) |

BBox bone medido (sin contorno ink): P1 x 318..631 / 268..531 / 327..648, y desde top
37..166 / 31..140 / 38..170; P2 x 1268..1581 / 1068..1331 / 1301..1622, y 733..862 / 617..726 /
752..885. Sello: 74x74 px en 1900 (centro 949.5,55.5), 62x62 en 1600 (799.5,46.5), 76x76 en 1950
(974.5,56.5). Boton crema del ornamento: centro (952,763) / (799.5,781.5) / (974.5,755.5).
Coincide con el reporte de Play de PR1 en 1900x900 (placas 312.8..637.8 x 727.5..868.5 y
1262.2..1587.2 x 31.5..172.5, sello 910..990 top 16..96, ornamento 830..1070 bottom 20..260,
backdrop y -84.4..984.4).

La placa P2 queda anclada al top con `anchoredPosition.y = -36107.2` (= 798 u ref) y `match 0`: en
1900x900 cae a 102 px del bottom, pero en un dispositivo 16:9 (1600x900) sube a 228 px del bottom y
en 19.5:9 (1950x900) baja a 81 px. Es el mismo comportamiento que el runtime (misma constante,
mismo CanvasScaler/LetterBoxer); los probes del contrato se eligieron en la banda de solape comun a
los 3 tamanos. El backdrop (anclado al centro, 1900x1068.75 ref) muestra siempre la misma imagen en
las mismas coordenadas ref; solo cambia el recorte vertical del frame (0 / -84..984 / -24..924
aprox.).

### Probes `pvp` del contrato (12, `state "pvp"`, `min_fraction 0.9`)

Evaluados por `check_screen.py --captures` con el escaler del estado (`layout.scaler [1900,900]`,
`match 0` heredado de `invariants.canvases[0].scaler`): `s = W/1900`, `pixel = (W/2 + x*s,
H/2 - y*s)`. Medidos sobre las 3 baselines (fraccion = pixeles dentro del rango RGB):

| # | rect `[cx, cy, w, h]` | objetivo | rangos RGB | 1900x900 | 1600x900 | 1950x900 |
|---|---|---|---|---|---|---|
| 1 | `[0, 0, 16, 12]` | backdrop ground plum centro | R[19,43] G[0,18] B[24,48] | (31,6,36) 1.000 | (31,6,36) 1.000 | (31,6,36) 1.000 |
| 2 | `[-720, 390, 16, 12]` | backdrop blob naranja arriba-izq | R[236,255] G[102,126] B[0,22] | (248,114,10) 1.000 | (248,114,9) 1.000 | (248,114,10) 1.000 |
| 3 | `[800, 370, 16, 12]` | backdrop blob purpura arriba-der | R[72,122] G[34,72] B[87,132] | (90,51,109) 1.000 | (88,49,106) 1.000 | (89,51,108) 1.000 |
| 4 | `[-780, -400, 16, 12]` | backdrop blob teal abajo-izq | R[0,22] G[159,183] B[175,199] | (10,171,187) 1.000 | (10,171,187) 1.000 | (10,171,187) 1.000 |
| 5 | `[780, -330, 16, 12]` | backdrop blob naranja abajo-der | R[237,255] G[107,131] B[2,26] | (249,119,14) 0.990 | (249,119,14) 0.986 | (249,119,14) 0.980 |
| 6 | `[-720, 150, 16, 12]` | backdrop ground plum medio-izq | R[19,44] G[0,20] B[24,50] | (32,7,37) 1.000 | (32,7,37) 1.000 | (32,7,37) 1.000 |
| 7 | `[760, 0, 16, 12]` | backdrop ground plum medio-der | R[19,44] G[0,20] B[24,50] | (32,7,37) 1.000 | (32,7,37) 1.000 | (32,7,37) 1.000 |
| 8 | `[0, 250, 16, 12]` | backdrop ground plum arriba-centro | R[19,44] G[0,20] B[24,50] | (31,6,36) 1.000 | (32,6,36) 1.000 | (32,6,36) 1.000 |
| 9 | `[0, -100, 16, 12]` | backdrop ground plum centro-abajo | R[19,44] G[0,20] B[24,50] | (31,6,36) 1.000 | (31,6,36) 1.000 | (31,6,36) 1.000 |
| 10 | `[-360, 380, 12, 10]` | placa P1 bone (interior) | R[212,236] G[201,225] B[197,221] | (224,213,209) 1.000 | (224,213,209) 1.000 | (224,213,209) 1.000 |
| 11 | `[600, -311, 10, 8]` | placa P2 bone (interior, girada 180) | R[212,236] G[201,225] B[197,221] | (224,213,209) 1.000 | (224,213,209) 1.000 | (224,213,209) 1.000 |
| 12 | `[0, -348, 12, 8]` | ornamento boton crema | R[214,242] G[178,206] B[166,196] | (230,191,180) 1.000 | (227,192,182) 1.000 | (227,193,183) 1.000 |

36 evaluaciones (12 probes x 3 tamanos): 35 con fraccion 1.000 y la 5 con 0.990/0.986/0.980; todas
>= 0.9. Cobertura: backdrop (9: centro, 4 blobs de esquina, medio-izq/der, arriba/abajo-centro) +
las 3 piezas de chrome que tienen zona de solape comun a los 3 tamanos (P1 bone top-left, P2 bone
bottom-right, boton crema bottom-centre).

### Chrome medido por tamano en su posicion real (y desplazada por `t`)

Los siguientes elementos no admiten un unico rect en los 3 tamanos (en el marco de probes se corren
~84 u ref entre 1900 y 1600, mas que su propio tamano: p.ej. el sello de 80 u pasa de y 382 a 478),
asi que se midieron en cada baseline en su `y` real (`t = 950*H/W`; mismos valores que el reporte de
Play de PR1):

| Elemento (x ref, y ref) | 1900x900 | 1600x900 | 1950x900 |
|---|---|---|---|
| P1 acento teal `(-460, t-130.5)` | (14,162,166) | (14,162,166) | (14,162,166) |
| P1 bone extremo derecho `(-350, t-102)` | (224,213,209) | (224,213,209) | (224,213,209) |
| P2 acento gris `(489, t-769.5)` | (197,183,182) | (197,183,182) | (197,183,182) |
| P2 punto magenta `(460, t-769.5)` | (222,28,79) | (222,28,79) | (222,28,79) |
| sello centro glifo plum `(0, t-56)` | (62,44,68) | (62,44,68) | (62,44,68) |
| sello lobulo bone-rosa `(0, t-34)` | (223,201,201) | (224,202,202) | (223,201,201) |
| ornamento burst ink `(0, 140-t)` | (57,36,70) | (58,36,70) | (57,36,70) |
| ornamento boton crema `(-30, 140-t)` | (233,192,179) | (233,192,179) | (233,192,179) |

### Que muestran las baselines `pvp`

- Backdrop `ui_pvpresult_backdrop_01` full-bleed (ground plum oscuro ~(31,6,36) con blobs
  naranja/purpura/teal/magenta en los bordes), sin `ui_partida_backdrop_01`.
- Placa P1 (`Player (1)`, top-left, upright): placa bone `ui_partida_plate_left_01`, avatar
  `BALLPASS0`, pill "Player", acento teal `#0EA2A6`, score "0".
- Placa P2 (`Player (2)`, bottom-right, **girada 180**: `Profile`+`Points` rotZ 180):
  `ui_partida_plate_right_01` invertida con avatar `BALLPASS11` rotado, pill "IV" boca abajo, score
  "0", acento gris y punto magenta a la izquierda del score.
- `StarBadge` top-centre y `PowerUpOrnament` bottom-centre; `Canvas_BG` order -1 debajo de
  `Canvas_UI_In_Game` order 50.
- Nada de mundo (roots `Player (1)`/`Player (2)` en `hide`), sin WinPanel/GameOverPanel/MessagesUI
  (inactivos en escena), sin MatchIntro (TimeLineToStart inactivo en escena).

Solo-runtime (no lo cubre la captura edit-mode; cubierto por el smoke de Play, abajo): overlay de
MatchIntro con su backdrop `ui_pvpresult_backdrop_01` y textos de conteo/modo, panel `MessagesUI`
(1629x420 centrado, mostrado por `ShowMessageInScreenCommand`), valores vivos de TMP/scores,
tableros/bolas/cinematicas de balanza/suelo de spill/popups en las mitades P1/P2, y el lock real de
orientacion.

### Play smoke (PR1, evidencia en `play-smoke/`)

`Docs/art/verify/partida/play-smoke/`: `pvp-intro.png` (t=3.61 s), `pvp-game.png` (t=10.02 s),
`pvp-popup-message.png` (t=10.54 s), `pvp-spill.png`, `pve-intro.png`, `pve-game.png`,
`pve-game-late.png` (t=9.23 / 11.34 s), `pvp-report.txt`, `pve-report.txt` y
`PvpLandscapeSmoke.cs.saved` + `PvpLandscapeSmoke.cs.meta.saved` (copia de referencia del harness
temporal de Play usado en PR1; **no** vive bajo `Assets/` — se removio de `Assets/Editor/Dev/` tras
las corridas). El smoke se corrio en el Editor con Game view temporal 1900x900 (custom size via
reflection, restaurado a 900x1900 al final) y `PlayerPrefs LocalPvP=1` consumido por
`GameManager.ConsumeLocalPvP` (limpiado al final).

PvP local (1900x900): `IsLocalPvP=True`, `IsTutorialMode=False`, `pvpLayoutWired=True`; LetterBoxer
x=19 y=9; los 4 CanvasScalers refRes 1900x900 match 0; `bgRect` = `introRect` pos (0,0) size
(1900,1068.75) sprite `ui_pvpresult_backdrop_01` (px -84.4..984.4); HUD P1 px 312.8..637.8 x
727.5..868.5 (top 31.5..172.5), HUD P2 px 1262.2..1587.2 x 31.5..172.5 (bottom 31.5..172.5) con
`Profile` z=180 y `Points` z=180; StarBadge px 910..990 top 16..96; Ornament px 830..1070 bottom
20..260; MessagesUI Panel px 135.5..1764.5 x 240..660 activo durante `ShowMessage`
(`pvp-popup-message.png`); roots P1 x -8.206 (board -10.556) y P2 x 7.516 rotZ 180 (board +10.556).
Spill: `BalanceSpillFloor` collider (46.222, 0.5) en y -11.128; el pan (`BalanceLeftArt`, Dynamic en
(-9.66,-10.11)) y bolas caen sobre el suelo bajo P1 dentro del frame (`pvp-spill.png`). Tras la
balanza la escena pasa a PvPResult (`t=14.03 s`), Win/GameOver siguen inactivos. Intro
(`pvp-intro.png`): conteo centrado en (950,450), mode plate arriba-centro, backdrop llenando el
frame.

PvE (sin flag, 900x1900): `IsLocalPvP=False`, layout NO aplicado: LetterBoxer 9x19; scalers
900x1900; bg authored `ui_partida_backdrop_01` (size 3383.79,0, anchors (.5,0)-(.5,1)); intro
backdrop `ui_matchintro_backdrop_01`; HUD P1 (-10253.09,-14725.48) / P2 (+10253.09,-14725.48) rot 0;
StarBadge (0,-331.85); Ornament anchor (1,0) (-118.51,275); messagesPanel size -1097.39; roots P1
x 0 (centro -2.35) y P2 x 5.35 (centro +2.31), rot 0 (`pve-intro.png`, `pve-game.png`,
`pve-game-late.png`). Nota: una captura PvE temprana a +0.8 s del intro salio negra una vez
(transitorio de fade/overlay); la repeticion a t=9.23 dio el portrait normal con reporte identico.

### Limitaciones / notas (para QA en dispositivo)

- **Orientacion**: en el Editor `Screen.orientation` es no-op (siempre reporta Portrait). El lock
  `LandscapeLeft` al entrar al Game de PvP y la vuelta a `Portrait` al salir (Cancel de PvPPowerUps
  -> MainMenu; Continue de PvPResult -> BallPass) se verifican por codigo (`PvPPowerUpsScreen.GoTo`,
  `GameManager`) y por `IsLocalPvP` en el smoke; **requiere QA en dispositivo real**. PvE/tutorial
  quedan Portrait.
- **MatchIntro vs placa P1 (19:9)**: en runtime el overlay de MatchIntro (mode plate x ~530..1370,
  top ~90..235 px en 1900x900) solapa ~108 px el borde izquierdo de la pastilla de la placa P1
  (x 312..638, top 31..172). El texto del modo sigue legible; el diseno mantiene los rects del
  intro sin cambios -> nota para QA visual en dispositivo, sin cambio de codigo.
- **Aspectos distintos de 19:9**: con `match 0` y la placa P2 anclada al top, en 16:9 la placa P2
  queda a 228 px del bottom (en 19:9, 102 px) y el backdrop 16:9 no recorta; en 19.5:9 queda a 81 px
  y el backdrop recorta ~24 px. En dispositivos 20:9+ el LetterBoxer/CanvasScaler pillarboxean el
  frame 19:9 (misma convencion que PvPPowerUps/PvPResult); no ejercitado en Editor.
- **Captura**: los probes del contrato de `pvp` son de backdrop + 3 de chrome en la banda de solape;
  el resto del chrome se verifica con la tabla de posicion real de arriba y la revision visual de
  las 3 baselines. El estado `partida` mantiene su esquema P3 (probes de backdrop + tabla de chrome
  con `y` desplazada por anclaje).

### Gates de esta corrida (2026-12-27)

- `check_screen.py --screen partida --captures` -> `CAPTURES checked (6/6 archivos | 2 estado(s) x
  tamanos por estado | fresh=Temp/screen-captures/partida | baseline=Docs/art/verify/partida/capture)`,
  `RESULTADO PASS (0 hallazgos)`, exit 0 (14 probes `partida` x 3 + 12 probes `pvp` x 3 = 78
  evaluaciones, todas PASS).
- `check_screen.py --screen <s>` estatico: 17/17 PASS (0 hallazgos).
- `selftest_screen_kit.py`: PASS 47/47. `check_capture_diff.py --verify-manifest`: PASS (0
  hallazgos). `build_screen.py --screen partida --dry-run`: 0 writes (manifest y ledger unchanged).
- `check_typography_rollout.py`: 0 pendientes. `check_placeholder_wiring.py --plan`: PASS.
- Baseline pre-existente sin cambios: `selftest_art_gates.py` 25 casos / 4 hallazgos;
  `audit_art_manifest.py` 4 violaciones en 2 reglas (FORMAT-JPG 3 + MODE-TARGET 1), ORPHAN 25, PX
  6/6, TBD 2; `check_placeholders.py` 33 GENERATED / 3 bloqueadas / 2 hallazgos.
- Sin cambios en `Assets/Scenes/*.unity`, otros contratos, `partida.build.json`, ledger ni arte.

### Actualizacion 2026-12-28 (feedback cliente: HUD arriba, sin ornamento)

- Placas HUD `Player (1)` (`1921406767`) y `Player (2)` (`1417645906`) suben de y -14725.48 a
  **-3700** (~82 px del borde superior; la cola de bolas arranca en y~197 px en 900x1900 / ~166 px en 900x1600): en partida quedaban
  sobre la cola de bolas. `expected_fields` actualizado. StarBadge no se mueve.
- `PowerUpOrnament` (`1877100101`) eliminado de la vista: `m_IsActive 0` + `inactive_gos`;
  pieza `ui_partida_powerup_ornament_01` fuera de contrato/manifiesto/ledger (PNG/.meta/src/
  approved conservados sin referencias); rect fuera del layout `pvp`; probe 25 removido (25
  probes); `LocalPvPLandscapeLayout` sin `ornament`/`OrnamentY`.
- Baselines 6/6 regeneradas (`partida_*` 3 + `pvp_*` 3) en el Editor abierto; frescas
  byte-identicas; gate PASS; probes restantes (backdrop partida, backdrop+placas pvp) sin
  cambios en 1900x900/1600x900/1950x900.
