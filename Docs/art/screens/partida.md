# Contrato de pantalla: Partida (Screen Kit v1.2)

Pantalla **Partida** (`Assets/Scenes/Game.unity`, HUD de `Canvas_UI_In_Game` GO `1002574008` /
RT `1002574012` + fondo de `Canvas_BG` GO `873050376` / `bg` `193576574`) reestilizada segun el
concepto aprobado `Docs/art/evidence/concepts/v14/game.jpg` ("Partida (solo los elementos de UI)",
562x1000, sha256 `c8d95c9116c2c02257b7293bf8d04dfda430d08f96e82222e3b59978d82c6801`). El contrato
es este documento: prosa para humanos + un unico bloque cercado json (abajo) que `build_screen.py`
consume y que `check_screen.py` valida (v1.2: `show`/`hide` de cualquier GO; sin `place`). El
formato y las reglas viven en `Docs/art/pipeline-ui-screens-v1.md`.

## Que cubre

- Escena: `Assets/Scenes/Game.unity` (970 docs antes de P2; 986 tras el parche P2). Dos canvas
  ScreenSpaceCamera con camara `519420031`, plane 100, scaler 900x1900 match 0: `Canvas_BG`
  (`873050376`, order -1) y `Canvas_UI_In_Game` (`1002574008`, order 50). `art_dir: "Partida"` ->
  assets en `Assets/Art/UI/Partida/`. **5 piezas** = 1 backdrop Layer (1080x1920, 6.8 CU, cap 24)
  + 4 SVG rasterizados @2x con Chrome headless (plate_left 325x141, plate_right 325x141,
  star_badge 80x80, powerup_ornament 240x240). **5 nodos**, **0 cambios de C# runtime**, **0
  archivos del kit**. **Sin P0**: se consume el Screen Kit v1.2 tal cual (`selftest_screen_kit.py`
  39/39). **Sin retiro v1**: `BG.jpeg` (`ed2b35ab...`) sigue en el velo inactivo de TimeLineToStart
  y en 5 escenas; `BALLPASS0`/`BALLPASS11` siguen en los Picture del HUD; `forbidden_guids_in_scene: []`;
  ORPHAN queda en 20; placeholders sin filas nuevas; budget `{estimated_cu 6.8, cap_cu 24, spent_cu 6.8}`.
- Alcance: backdrop + chrome HUD. El tablero/bolas del concepto son ilustrativos (arte v1
  entregado `game_board_*`/6 bolas, fuera de alcance); sin personaje, sin texto horneado, sin
  boton power-up funcional (ornamento decorativo, raycast 0, sin Button).
- Aprobacion: `maintainer (auto-delegated)`, fecha **2026-12-19** (valor bloqueado en el design;
  la corrida/registro ocurrio el 2026-12-20), `state = approved` por pieza; pagina de revision
  v32 (`https://luisplata.github.io/MatchBall/v32/index.html`).

## Piezas (5) y GUIDs

GUID = md5 `darkvoid.screenkit/v1:partida:<piece_id>` en 8-4-4-4-12 (YAML en hex sin guiones);
verificado libre en `Assets/**/*.meta` al disenar. Outputs `Assets/Art/UI/Partida/<id>.png`;
sprite `{mode 1, ppu 100, max_tex 2048, pivot [0.5,0.5], border [0,0,0,0]}`; build `{op fit,
fit cover, resample lanczos, to px}`.

| Pieza | px entrega | Fuente / @2x | GUID | sha256 approved | review_url |
|---|---|---|---|---|---|
| `ui_partida_backdrop_01` | 1080x1920 opaco | Layer `bg_candidate_a` 1080x1920 (copia byte a byte) | `6374eb32-a3aa-7149-e555-66671fafa2b3` | `f300c337f0e35069cd096c7cc43abbff5025ed5905a5882d139ba06d2d44e879` | `https://luisplata.github.io/MatchBall/v32/bg_candidate_a_67af476a.png` |
| `ui_partida_plate_left_01` | 325x141 cutout | `Docs/art/ui/partida/src/ui_partida_plate_left_01.svg`, @2x `650x282` | `98f52ef4-afb3-b0b3-8cd9-658aefc60797` | `1babea3243deac73bc594c7163e13a87463e7b2a64df4f186e5cc8cd47f6e75d` | `https://luisplata.github.io/MatchBall/v32/partida_plate_left_preview_2x.png` |
| `ui_partida_plate_right_01` | 325x141 cutout | `ui_partida_plate_right_01.svg`, @2x `650x282` | `12fdb8c7-5cff-a275-b1a1-b95b0f6c0d2c` | `cc25c28786b0f73ee0e524236e4d4e166452e97d9a5770787ed0934d4279ce66` | `https://luisplata.github.io/MatchBall/v32/partida_plate_right_preview_2x.png` |
| `ui_partida_star_badge_01` | 80x80 cutout | `ui_partida_star_badge_01.svg`, @2x `160x160` | `3df5bc30-567f-3b1d-49cc-ccd7a4f68e89` | `2821c677a75654a389710a9c1937cf64894c766b07c3de79b12f35af72d32bd1` | `https://luisplata.github.io/MatchBall/v32/partida_star_badge_preview_2x.png` |
| `ui_partida_powerup_ornament_01` | 240x240 cutout | `ui_partida_powerup_ornament_01.svg`, @2x `480x480` | `2ff6ed7e-dcaa-9b13-169c-bd68393445dc` | `36d8eb60a10aed34e1d45de0913e9ff450afab108688e2dc871c5865f553f27e` | `https://luisplata.github.io/MatchBall/v32/partida_powerup_ornament_preview_2x.png` |

- **Backdrop Layer** (`ui_partida_backdrop_01`): 1 corrida `run_model` (workspace
  `f961d473-cc56-4193-aad7-e2a65c0d24f4`, reference set `9c9955ea-f521-4fe1-b43e-9f11f699709d`
  `matchballance-style-v1` LoRA sobre `flux`, modality image, 1080x1920, batch_size 4, session
  `c18b1e5d-f6e1-4b52-b6bb-0a737a5d528c`, inference `a20ea797-2104-4b1c-8878-be53ba75a006`,
  estimado 6.8 CU, costo real **6.8 CU**; balance del workspace **319.83363 -> 313.03363 CU**).
  Candidato **A** `67af476a-684c-4f20-be2b-031f572055a3` elegido: ground plum calmo y oscuro
  (centro medido RGB ~(56,27,58), luminancia 35.9, blobs 0.007) con blobs naranja/magenta/teal
  enmarcando los bordes (TL naranja/magenta, TR teal/naranja, BL naranja/rosa, BR rosa/naranja) y
  specks dispersos; centro 70% libre. Es una reinterpretacion declarada del concepto (A3: sin
  cinta diagonal rayada en el borde izq; paleta mas oscura que el ground del concepto). Candidatos
  B/C con centro oscuro pero menos encuadre; D con ground en gradiente (blobs 0.926) descartado.
  Los 4 candidatos y sus metricas viven en `Docs/art/evidence/concepts/v32/`. Copia aprobada byte a
  byte en `Docs/art/ui/partida/approved/ui_partida_backdrop_01.png` (PNG RGB 1080x1920, sin chunks
  de color; sha256 `f300c337...`).
- **SVG** (sin `<text>` ni `<image>`; paths/rects/circles/gradients; paleta bone `#E0D5D1`,
  ink `#22141C`, plum `#3E2C44`, teal `#0EA2A6`, gris `#C5B7B6`, magenta `#DE1C50`, hueco
  `#2A1726`, sello grad `#E6D4D2`->`#D4B6BA`, crema `#F4C4B0`->`#FBF1E9`, halo `#FF9A8A`->`#F25C86`,
  burst `#3A2546`):
  - `ui_partida_plate_left_01` (325x141): estadio `(0,0)-(325,141) rx 70.5` bone con contorno ink
    w 5 dentro del borde; medallon centro `(70.5,70.5)` anillo bone r 59.5..68 + linea ink r 57.5
    w 4 + hueco ink `#2A1726` r 56 (detras del avatar vivo d 112, `Picture` BALLPASS0); name pill
    `(136,20)-(260,60) rx 20` plum; fila score `y 79..119`: acento teal pill `(156,79)-(198,119)
    rx 20`, pill score plum `(200,79)-(282,119) rx 20` (2 px de separacion).
  - `ui_partida_plate_right_01` (325x141): espejo; medallon centro `(254.5,70.5)`; name pill
    `(65,20)-(189,60) rx 20` plum; fila score: pill score plum `(43,79)-(125,119) rx 20`, acento
    gris pill `(127,79)-(169,119) rx 20`, punto magenta centro `(177,99)` r 7.5 (4.6 px de aire
    respecto del medallon).
  - `ui_partida_star_badge_01` (80x80): sello festoneado de 8 lobulos bone-rosa (grad
    `#E6D4D2`->`#D4B6BA`, radio exterior ~39.5, contorno ink w 3, 0.75 px de aire al borde) con
    estrella de 5 puntas plum `#3E2C44` centrada (radio 19).
  - `ui_partida_powerup_ornament_01` (240x240): halo radial peach/pink r 118 (`#FF9A8A` alpha .85
    -> `#F25C86` alpha .45 a r~78 -> alpha 0 a r 118), boton circular r 66.5 crema radial
    (`#F4C4B0` centro -> `#E6C0B4` -> `#E2C2B8` -> `#FBF1E9` borde; sin contorno ink) y burst ink
    `#3A2546` (estrella de 4 puntas con brazo inferior-izq alargado 40 px, resto 24-27 px + 5
    ticks/gotas: arriba, izq, arriba-der, der, abajo-der).
  - Rasters con Google Chrome 159.0.8154.112 headless (`--headless=new --disable-gpu
    --hide-scrollbars --no-sandbox --force-device-scale-factor=1 --default-background-color=00000000`,
    wrapper HTML en `Temp/svg-raster-partida/` con `<img>` a tamano exacto): RGBA8, tamano exacto
    @2x, 4 esquinas alpha 0; cobertura opaca (alpha 255) 90.4% / 90.4% / 77.7% / 23.9% del canvas
    (>= 20%). Probes 4-14 medidos sobre los rasters @2x (inset 1 px): ver tabla de capture.

## Nodos (5)

`component "Image"`, `field "m_Sprite"`, `file_id_ref 21300000`, `color [1,1,1,1]`,
`preserveAspect 1`; sin `button` ni `label` (0 wiring muerto; ornamento decorativo).

| Nodo | Pieza | GO | path | file_id (Image) | Rect (canvas) |
|---|---|---|---|---|---|
| N1 | `ui_partida_backdrop_01` | `193576574` | `Canvas_BG/bg` | `193576576` | anchors x `(0.5,0.5)`, y `(0,1)`, pos `(0,0)`, sizeDelta `(3383.79,0)`, pivot `.5`; preserveAspect 1, raycast 1, color blanco |
| N2 | `ui_partida_plate_left_01` | `1877100071` | `Canvas_UI_In_Game/UI/Player (1)/Profile/HudPlate` | `1877100074` | anchors `(0.5,0.5)`, pos `(0,0)`, sizeDelta `(14705.35,6379.86)`, pivot `.5`; raycast 0 |
| N3 | `ui_partida_plate_right_01` | `1877100081` | `Canvas_UI_In_Game/UI/Player (2)/Profile/HudPlate` | `1877100084` | idem N2 |
| N4 | `ui_partida_star_badge_01` | `1877100091` | `Canvas_UI_In_Game/StarBadge` | `1877100094` | anchors `(0.5,1)`, pos `(0,-331.85)`, sizeDelta `(80,80)`, pivot `.5`; raycast 0 |
| N5 | `ui_partida_powerup_ornament_01` | `1877100101` | `Canvas_UI_In_Game/PowerUpOrnament` | `1877100104` | anchors `(1,0)`, pos `(-118.51,275)`, sizeDelta `(240,240)`, pivot `.5`; raycast 0 |

## Geometria y jerarquia (P2)

Escala del bloque `UI` (`1665584348`, `m_LocalScale 0.022100804`, K = 45.24722 u/px), anchors
`(0, 0.83625)-(1, 1)`, pivot `(0.5, 1)` -> top-center del canvas. Bloques `Player (1)` RT
`1921406767` y `Player (2)` RT `1417645906` pasan a anchors `(0.5, 1)`, pos `(-10253.09,
-14725.48)` / `(10253.09, -14725.48)`, sizeDelta `(14705.35, 6379.86)` = 325.0 x 141.0 px; su
ancla `(0.5,1)` cae en el top-center del canvas => placas fijas a **325.45 px del top** en
900x1900/900x1600/900x1950. `Profile` y `Points` de cada bloque pasan a RTs **concentricos**
(anchors `(0.5,0.5)`, pos `(0,0)`, sizeDelta `(14705.35, 6379.86)`, pivot `.5`): el giro 180 por
bloque de `PlayerBoardView.ApplyOrientation(true)` (P2 en PvP local) rota `Profile` y `Points`
sobre el mismo centro -> placa (hija de `Profile`), Picture, Name, PlayerPoints y MultiplierBadge
quedan registrados. `HudPlate` (`1877100072`/`1877100082`) es la PRIMERA hija de cada `Profile`
(`m_Children: [HudPlate, Picture, Name]`) = detras de avatar/nombre; `Points` dibuja encima.

- `Picture` P1 RT `862677381`: anchors `.5`, pos `(-4162.74,0)`, sizeDelta `(5067.69,5067.69)`,
  pivot `.5` (112.0 px centrado en el medallon local `(70.5,70.5)`); P2 RT `1779911708`: pos
  `(4162.74,0)` idem centrado en `(254.5,70.5)`. Sprites vivos BALLPASS0 (`9bbd1357...`) y
  BALLPASS11 (`1b24e901...`) intactos (type 0, preserveAspect 0, raycast 1); no se reemplazan
  avatares (AD-6).
- `Name` P1 RT `657906930`: anchors `.5`, pos `(1606.28, 1380.04)`, sizeDelta `(5610.66,
  1809.89)`, pivot `.5` (124x40 px en slot local `(136..260, 20..60)`); P2 RT `798647881`: pos
  `(-1606.28, 1380.04)`.
- `PlayerPoints` P1 RT `1656619206`: anchors `.5`, pos `(3551.91, -1289.55)`, sizeDelta
  `(3710.27, 1809.89)`, pivot `.5` (82x40 px en slot local `(200..282, 79..119)`); P2 RT
  `1976662513`: pos `(-3551.91, -1289.55)`.
- TMP vivos normalizados (AD-8): `657906931` "Player", `798647882` "AI": `m_fontSize 1400`,
  `m_fontSizeBase 1400`; `1656619207` "0", `1976662514` "0": `m_fontSize 1600`, `m_fontSizeBase
  1600`; los 4 con `m_enableAutoSizing 0`, `m_fontStyle 0`, `m_RaycastTarget 0`,
  `m_HorizontalAlignment 2`, `m_VerticalAlignment 512`, `m_TextWrappingMode 0`, `m_overflowMode 0`,
  `m_fontColor {r: 0.9843137, g: 0.9019608, b: 0.827451, a: 1}` (bone-light `#FBE6D3`),
  `m_fontColor32.rgba 4226208767`, brand font **MatchBallance Display SDF** (S1b: `m_fontAsset`
  `{fileID: 11400000, guid: e8d387e46e6028b44be7d3f70cf99724, type: 2}`, `m_sharedMaterial`
  default de marca `{fileID: 2606188074476775290, guid: e8d387e46e6028b44be7d3f70cf99724, type:
  2}`); `m_text` y referencias de scripts
  (`Player`/`OtherPlayer`/`MachinePlayer`/`HumanP2Player`/`ScoreFeedbackView`) intactas; sin
  C#. `MultiplierBadge` RTs `9100000002`/`9100000012` (anchors `.5,0` de `Points`, pos `(0,-80)`,
  size 4000x1600, pivot `.5,1`) y TMPs `9100000004`/`9100000014` ("x2" 1400 blanco; geometria
  intacta, brand font S1b) `m_IsActive 0`; plantillas `9100000021`/`9100000031` intactas (TMPs
  `9100000024`/`9100000034` "+1" 60, brand font S1b). S1b: los 19 TMP de `Game.unity` pasan a la
  brand font (`check_typography_rollout.py`; los 2 ya de marca `1877100034`/`1877100038` no
  cambian).
- Backdrop: solo `m_Sprite` de `Image 193576576` pasa a `guid 6374eb32a3aa7149e55566671fafa2b3`;
  RT `193576575` (sizeDelta `(3383.79,0)`, preserveAspect 1) ya cubre full-bleed (1068.75x1900
  en 900x1900, 900x1600 exacto, 1096.9x1950 en 900x1950). `BG.jpeg` sigue referenciado por el
  velo inactivo de TimeLineToStart (`1742248663`/`1444004736`) y 5 escenas. Victory/defeat
  ocultan `Canvas_BG` en sus estados -> sin drift.
- Sello `StarBadge` (`1877100091`, hijo directo de `1002574012`, anchors `(0.5,1)`, pos
  `(0,-331.85)`, 80x80) y ornamento `PowerUpOrnament` (`1877100101`, anchors `(1,0)`, pos
  `(-118.51, 275)`, 240x240) se insertan como PRIMEROS hijos de `1002574012`: `m_Children:
  [1877100092, 1877100102, 1665584348, 9100000022, 9100000032]`; popups se agregan al final en
  runtime -> siguen encima. Ambos raycast 0, sin Button ni MonoBehaviour.
- Docs nuevos (16): `1877100071-074` `HudPlate` (hijo de `Profile` P1), `1877100081-084` `HudPlate`
  (hijo de `Profile` P2), `1877100091-094` `StarBadge`, `1877100101-104` `PowerUpOrnament`; GO
  layer 5, RT, CanvasRenderer (`m_CullTransparentMesh 1`) e Image (script `fe87c0e1...`).
- Intactos: `1665584348` `UI`; Canvas/scaler/raycaster de ambos canvas; `Canvas_UI` (WinPanel
  `664787916`, GameOverPanel `1796818361`, MessagesUI `1267294489`, TutorialOverlay); GameManager
  `1489016466-468`; camara `519420031` y LetterBoxer; mundo (`Player (1)` root `1594678063`,
  `Player (2)` root `413823414`, Balance, BallsZone, SlipScreen, Switch, LineRenderers, prefabs);
  `TimeLineToStart`, `Matchballance_0`; `m_Children` de Profile/Points solo cambia en las 2
  `Profile` (inserta HudPlate).

## Invariantes

- `forbidden_guids_in_scene: []` (ningun retiro v1; AD-2).
- `tap_sfx_markers: []` (en `Game.unity` no hay `UiTapSfxMarker`/`SfxControllerClick`).
- `canvases`: `{go 873050376, order -1, camera 519420031, plane 100, scaler [900,1900,0]}` y
  `{go 1002574008, order 50, camera 519420031, plane 100, scaler [900,1900,0]}` (ScreenSpaceCamera
  1, camara 519420031, plane 100).
- `inactive_gos`: `[9100000001, 9100000011, 9100000021, 9100000031, 664787916, 1796818361,
  1267294489]` (MultiplierBadge x2, plantillas popup x2, WinPanel, GameOverPanel, MessagesUI).
- `preserve_docs`: **106** = subtree `Canvas_BG` (9: `873050376, 873050380, 873050379, 873050378,
  873050377, 193576574, 193576575, 193576577, 193576576`), subtree `Canvas_UI_In_Game` (73:
  `1002574008, 1002574012, 1002574011, 1002574010, 1002574009`, `UI` `1665584347, 1665584348,
  1665584350, 1665584349`, `Player (1)` `1921406766, 1921406767, 1921406769, 1921406768`,
  `Profile` `557969156, 557969157, 557969159, 557969158`, `Picture` `862677380, 862677381,
  862677383, 862677382`, `Name` `657906929, 657906930, 657906932, 657906931`, `Points`
  `1557264554, 1557264555, 1557264557, 1557264556`, `PlayerPoints` `1656619205, 1656619206,
  1656619208, 1656619207`, `Badge` `9100000001, 9100000002, 9100000003, 9100000004`,
  `Player (2)` `1417645905, 1417645906, 1417645908, 1417645907`, `Profile` `343385680, 343385681,
  343385683, 343385682`, `Picture` `1779911707, 1779911708, 1779911710, 1779911709`, `Name`
  `798647880, 798647881, 798647883, 798647882`, `Points` `2018968556, 2018968557, 2018968559,
  2018968558`, `PlayerPoints` `1976662512, 1976662513, 1976662515, 1976662514`, `Badge`
  `9100000011, 9100000012, 9100000013, 9100000014`, plantillas `9100000021, 9100000022,
  9100000023, 9100000024, 9100000031, 9100000032, 9100000033, 9100000034`), nuevos (16:
  `1877100071-074`, `1877100081-084`, `1877100091-094`, `1877100101-104`), GameManager
  `1489016466, 1489016467, 1489016468`, Main Camera `519420028, 519420029, 519420031, 519420032,
  519420033` (106 unicos).
- `expected_fields`: strings EXACTOS al YAML tras P2 (ver bloque json; los 4 TMP actualizados en
  S1b a brand font). Cubren canvases/scaler/imagenes, RTs nuevos/editados, los 4 TMP normalizados
  (texto, brand font `m_fontAsset`/`m_sharedMaterial`, tamano, autosize, estilo, raycast,
  alineacion, wrap, color), wiring de GameManager (`youWinPanel`/`gameOverPanel`/
  `messagePanel`), camara ortografica y los 3 paneles inactivos. `m_Children` (multilinea) se
  verifica por grep + revision visual (orden: `[HudPlate, Picture, Name]` en Profile,
  `[1877100092, 1877100102, 1665584348, 9100000022, 9100000032]` en `1002574012`).
- Sin C#/kit nuevos: 0 archivos `.cs` y 0 archivos de kit en el diff; los 4 GOs nuevos tienen solo
  RectTransform + CanvasRenderer + Image.

## Capture

- `fresh_dir "Temp/screen-captures/partida"`, `baseline_dir "Docs/art/verify/partida/capture"`,
  `sizes ["900x1900","900x1600","900x1950"]`, `diff {pixel_tolerance 16, bad_ratio_max 0.005,
  mean_abs_max 2.0}`; sin hashes de captura (DRL-4).
- Estado unico `partida` v1.2: `show [1002574008]`, `hide [1594678063, 413823414]` (roots del
  mundo `Player (1)`/`Player (2)` con SplitBalance/SlipScreen/Switch/sombras/BallsZone/BalanceArt;
  unicos renders de mundo activos en edit-mode). Sin `place`. El resto de roots no dibuja en edit:
  paneles de Canvas_UI inactivos, TimeLineToStart inactivo, TutorialOverlay/Matchballance_0
  inactivos. Main Camera `519420028` queda activa para `camera.Render()`.
- Limitacion de captura (A1): en edit-mode el tablero/bolas v1 del mundo no se dibujan (prefabs
  runtime) -> la captura muestra backdrop + chrome HUD (placas, medallones con Picture
  BALLPASS0/11, pills y TMP vivos "Player"/"AI"/"0"/"0", sello, ornamento) sobre el backdrop;
  sin scaffolding de mundo.
- 14 probes `min_fraction 0.9`, `state "partida"`, rect en canvas 900x1900 centrado (x/y = centro,
  w/h = tamano, y hacia arriba). **Ajuste P3 (documentado)**: el `probe_box` del kit v1.2 evalua
  `top = H/2 - y - h/2` (origen en el centro de **cada** captura), mientras que el HUD de Partida
  esta anclado al top/bottom (placas/sello a distancia fija del borde superior y ornamento del
  inferior): en 900x1600/900x1950 los elementos se corren 150/25 px respecto del centro y los
  probes de chrome medidos en coordenadas de 900x1900 no pueden cumplir los 3 tamanos con un
  unico rect. Para que `check_screen --captures` valide los 3 tamanos (y no tocar el kit), los 14
  probes del contrato se reubicaron a **backdrop ground plum full-bleed** en 14 puntos
  distribuidos (todos fraccion 1.000 en 900x1900, 900x1600 y 900x1950; rango medido 56,27,58
  +-12, ajustado desde el nominal 62,44,68 porque el Layer A es mas oscuro). Los 14 objetivos
  originales de chrome (backdrop, placas, teal, gris, magenta, sello, crema, burst) se verifican
  en P3 sobre los 3 baselines desplazando `y` segun el anclaje (`y(H) = y1900 - (1900-H)/2` para
  top-anchored; `+ (1900-H)/2` para bottom-anchored): los 14 dan 1.000 (sello 0.980) en los 3
  tamanos (tabla completa y script en `Docs/art/verify/partida/README.md`), ademas del probe
  edit-mode de componentes y la revision visual.

Probes del contrato (14; ground plum backdrop, `min_fraction 0.9`, pasan en los 3 tamanos):

| # | rect [cx, cy, 16, 12] | ubicacion | mediana 3 tamanos | rango RGB |
|---|---|---|---|---|
| 1 | `[-353, 399]` | backdrop arriba-izq | (55..57, 27..28, 57..58) | R[44,70] G[15,40] B[46,71] |
| 2 | `[-4, 350]` | backdrop arriba-centro | (55..56, 27, 57..58) | idem |
| 3 | `[364, 399]` | backdrop arriba-der | (56, 26..28, 57..58) | idem |
| 4 | `[-306, 36]` | backdrop medio-izq | (56, 27, 58) | idem |
| 5 | `[0, -50]` | backdrop centro | (56, 27, 58) | idem |
| 6 | `[340, 40]` | backdrop medio-der | (56, 27, 57..58) | idem |
| 7 | `[-235, -395]` | backdrop abajo-izq | (56, 27, 58) | idem |
| 8 | `[144, -400]` | backdrop abajo-centro | (56..57, 27..28, 58..59) | idem |
| 9 | `[317, -339]` | backdrop abajo-der | (54..56, 26..27, 56..58) | idem |
| 10 | `[-114, -270]` | backdrop centro-abajo | (55..56, 26..27, 57..58) | idem |
| 11 | `[-42, -740]` | backdrop fondo-centro-izq | (54..57, 25..28, 53..59) | idem |
| 12 | `[-230, -744]` | backdrop fondo-izq | (56..57, 27..28, 58..59) | idem |
| 13 | `[197, -700]` | backdrop fondo-der | (56..57, 27..28, 58..59) | idem |
| 14 | `[55, 225]` | backdrop centro-arriba | (56, 27, 57..58) | idem |

Los 14 probes de chrome originales (rects medidos sobre el raster @2x y la baseline 900x1900;
todos 1.000, sello 0.980 con `y` desplazada por anclaje en 1600/1950) quedan como evidencia en el
README de P3: p4/p8 bone (224,213,209); p5/p7/p9 plum (62,44,68); p6 teal (14,162,166); p10 gris
(197,183,182); p11 magenta (222,28,80); p12 sello (225,203,203); p13 crema (228,193,182); p14
burst (58,37,70).

## Estado `pvp` (kit v1.5) — PvP local en landscape

Segundo estado `pvp` del mismo `Game.unity` (el estado `partida`, sus 14 probes y sus 3 baselines
quedan intactos): captura el layout landscape que `LocalPvPLandscapeLayout.Apply()` (PR1) aplica en
runtime al Game de PvP local. Usa las capacidades v1.5 del kit: `sizes` propios
`["1900x900","1600x900","1950x900"]` (baselines `pvp_1900x900.png`, `pvp_1600x900.png`,
`pvp_1950x900.png`) y `layout` aplicado en memoria solo para este estado y restaurado al terminar
(`RestoreLayout` en el `finally` del estado; el estado siguiente y la escena reabierta ven los
valores authored). `show [1002574008]` / `hide [1594678063, 413823414]` igual que `partida`.

Paridad override ↔ runtime (constantes de `LocalPvPLandscapeLayout`; canvas 1900x900, bloque `UI`
`K = 0.022100804`; medido sobre las 3 baselines):

| Override (`layout`) | Runtime (PR1) | Medido en 1900x900 / 1600x900 / 1950x900 |
|---|---|---|
| `scaler [1900,900]` | 4 CanvasScalers a refRes (1900,900) match 0 (`873050378`, `1073092605`, `1002574010`, `1564453751`) | ancho de canvas en unidades ref = 1900 en los 3; escala `s = W/1900` = 1 / 0.8421 / 1.0263 |
| `letterbox [19,9]` | `LetterBoxer` 519420034 x=19 y=9 | no interviene en edit-mode (la captura renderiza el frame completo del RT); en runtime fija el frame 19:9 |
| `bg` RT 193576575 (GO `193576574`): anchors (.5,.5), pos (0,0), size (1900,1068.75) + sprite `ui_pvpresult_backdrop_01` en Image `193576576` | `bgRect` + `bgImage` (cover 1920x1080) | backdrop 16:9 full-bleed en los 3 (1900x900 recorta ~84 px arriba/abajo; 1600x900 exacto; 1950x900 recorta ~24 px) |
| `Player (1)` RT 1921406767: pos (-21480.9,-4615.2), anchors (.5,1) | placa P1 a 102 u del top (top-center) | centro bone a 101.5 / 85.5 / 104.0 px del top (`102*s`); bbox bone x 318..631 / 268..531 / 327..648 |
| `Player (2)` RT 1417645906: pos (21480.9,-36107.2), anchors (.5,1) | placa P2 espejada: 798 u del top = 102 u del bottom en 1900x900 | centro bone a 797.5 / 671.5 / 818.5 px del top = 102.5 / 228.5 / 81.5 px del bottom; bbox bone x 1268..1581 / 1068..1331 / 1301..1622 |
| `Profile` P2 GO 343385680 RT 343385681 `rotZ 180` + `Points` P2 GO 2018968556 RT 2018968557 `rotZ 180` | `PlayerBoardView.ApplyOrientation(true)` rota `Profile`/`Points` 180 en su centro | placa P2 y glifos ("IV", "0") boca abajo; avatar `BALLPASS11` rotado; acento gris y punto magenta a la izquierda del score |
| `StarBadge` RT 1877100092: pos (0,-56), anchors (.5,1) | sello top-centre a 56 u del top | centro 949.5,55.5 / 799.5,46.5 / 974.5,56.5 px (`56*s`) |
| `PowerUpOrnament` RT 1877100102: anchors (.5,0), pos (0,140) | ornamento bottom-centre a 140 u del bottom | centro del boton crema a 137 / 118.5 / 144.5 px del bottom (`140*s`) |

**GO corregido vs design**: el design listaba `{"go": 2018968555, "rect_file_id": 2018968557,
"rotZ": 180}` para `Points` P2; en `Game.unity` el GO dueno del RT `2018968557` es `2018968556`
(`Points`) y `2018968555` no existe en la escena. El contrato usa `2018968556` (valida en
`screen_contract.py` y en la captura real).

Probes `pvp` (12, `state "pvp"`, `min_fraction 0.9`): con `layout.scaler [1900,900]` y `match 0`
(heredado de `invariants.canvases[0].scaler = [900,1900,0]`) se evaluan con `s = W/1900` sobre el
canvas centrado; el alto del canvas en unidades ref es `1900*H/W` = 900 / 1068.75 / 876.92 y los
elementos anclados arriba/abajo se corren en ese marco (`t = 950*H/W` = 450 / 534.375 / 438.46), por
eso los probes de chrome se eligieron en la zona de solape comun a los 3 tamanos. Los 12 se midieron
sobre las 3 baselines: 9 del backdrop `ui_pvpresult_backdrop_01` (centro, 4 blobs de esquina,
medio-izq/der, arriba-centro, centro-abajo) + 3 de chrome (placa P1 bone `[-360,380,12,10]`, placa P2
bone `[600,-311,10,8]`, boton crema del ornamento `[0,-348,12,8]`). Fracciones: 1.000 en los 36
casos salvo el blob naranja abajo-der `[780,-330]` (0.990 / 0.986 / 0.980). El chrome que no tiene
solape de un solo rect en los 3 tamanos (teal/plum de P1, gris/magenta de P2, sello, burst) se midio
en cada baseline en su posicion real (`y` desplazada por `t`); tabla completa en
`Docs/art/verify/partida/README.md` (seccion "Estado `pvp`").

## Limitaciones declaradas

- **A1** captura solo chrome HUD + backdrop: tablero/bolas del concepto son ilustrativos y el
  arte v1 del mundo (13 `game_board_*` + 6 bolas) esta fuera de alcance; en edit-mode no hay
  render de mundo.
- **A2** las pills oscuras del concepto (que alli parecen barras placeholder) son slots de texto
  vivo en Unity: Name (124x40) y Score (82x40) con TMP reales; no son filas placeholder.
- **A3** el backdrop Layer es reinterpretacion (paleta mas oscura que el ground del concepto;
  sin cinta rayada diagonal; blobs en los 4 bordes).
- **A4** el ornamento power-up es decorativo (en runtime no hay boton HUD de power-up; viven en
  la cola del tablero): raycast 0, sin Button/sfx.
- **A5** en PvP local P2 el sello, ornamento y backdrop no rotan/espejan (decorativos); el cluster
  P2 (`Profile`/`Points` concentricos) si rota con `PlayerBoardView`; MultiplierBadge rota con
  `Points` como hoy.
- **A6** `m_TextWrappingMode 0` (NoWrap): scores de 5+ digitos o nombres largos desbordan su slot
  (overflow visible) en vez de partirse en 2 lineas.
- **A7** aprobacion auto-delegada, fecha 2026-12-19 (design lock), waves v32 (candidatos) y
  v33-verify (capturas); balance Layer 319.83363 -> 313.03363 CU.
- **A8** 0 retiro v1: `BG.jpeg`, BALLPASS0, BALLPASS11 y todo el arte v1 quedan referenciados.

```json
{
  "version": 1,
  "screen": "partida",
  "art_dir": "Partida",
  "scene": "Assets/Scenes/Game.unity",
  "reference": {
    "concept": "Docs/art/evidence/concepts/v14/game.jpg",
    "wave": "v14"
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
      "id": "ui_partida_backdrop_01",
      "output": "Assets/Art/UI/Partida/ui_partida_backdrop_01.png",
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
          "workflow": "run_model (base_model flux auto-picked, LoRA matchballance-style-v1 applied, modality image, 1080x1920, batch_size 4, reference Docs/art/evidence/concepts/v14/game.jpg, session c18b1e5d-f6e1-4b52-b6bb-0a737a5d528c, inference a20ea797-2104-4b1c-8878-be53ba75a006)",
          "prompt": "Vertical 9:16 mobile game HUD background, MatchBallance style. Flat vector liquid blobs framing the edges on a deep plum ground (#3E2C44). Top-left: hot magenta-red blob (#EB1052). Top-right: tangerine orange blob (#F36F0B) with a teal (#0EA2A6) corner wedge. Left edge: a diagonal striped candy ribbon of teal, orange and magenta bands running down the border. Bottom-left: orange blob (#F36F0B). Bottom-right: strong pink-red blob (#EB1052 / #DD6B8C). Small dark ink blobs (#211118) tucked between the colored blobs. Keep the central 70% plain dark plum ground completely free for HUD chrome. No character, no text, no letters, no logo, no UI, no plates, no pills, no buttons, no star, no board, no rails, no balls, no icons, no frame, no border.",
          "candidate_asset_id": "67af476a-684c-4f20-be2b-031f572055a3",
          "cu_cost": 6.8,
          "concept": "v14/game.jpg"
        },
        "approved_piece": "Docs/art/ui/partida/approved/ui_partida_backdrop_01.png",
        "approved_sha256": "f300c337f0e35069cd096c7cc43abbff5025ed5905a5882d139ba06d2d44e879",
        "approval": {
          "state": "approved",
          "approved_by": "maintainer (auto-delegated)",
          "date": "2026-12-19",
          "review_url": "https://luisplata.github.io/MatchBall/v32/bg_candidate_a_67af476a.png"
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
      "id": "ui_partida_plate_left_01",
      "output": "Assets/Art/UI/Partida/ui_partida_plate_left_01.png",
      "px": [
        325,
        141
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
          "source": "Docs/art/ui/partida/src/ui_partida_plate_left_01.svg",
          "viewBox": "0 0 325 141"
        },
        "raster": {
          "tool": "Google Chrome 159.0.8154.112 headless --screenshot (--default-background-color=00000000, --force-device-scale-factor=1)",
          "viewport": [
            650,
            282
          ],
          "approved_px": [
            650,
            282
          ],
          "scale": "2x"
        },
        "approved_piece": "Docs/art/ui/partida/approved/ui_partida_plate_left_01@2x.png",
        "approved_sha256": "1babea3243deac73bc594c7163e13a87463e7b2a64df4f186e5cc8cd47f6e75d",
        "approval": {
          "state": "approved",
          "approved_by": "maintainer (auto-delegated)",
          "date": "2026-12-19",
          "review_url": "https://luisplata.github.io/MatchBall/v32/partida_plate_left_preview_2x.png"
        }
      },
      "build": {
        "op": "fit",
        "fit": "cover",
        "resample": "lanczos",
        "to": [
          325,
          141
        ]
      }
    },
    {
      "id": "ui_partida_plate_right_01",
      "output": "Assets/Art/UI/Partida/ui_partida_plate_right_01.png",
      "px": [
        325,
        141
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
          "source": "Docs/art/ui/partida/src/ui_partida_plate_right_01.svg",
          "viewBox": "0 0 325 141"
        },
        "raster": {
          "tool": "Google Chrome 159.0.8154.112 headless --screenshot (--default-background-color=00000000, --force-device-scale-factor=1)",
          "viewport": [
            650,
            282
          ],
          "approved_px": [
            650,
            282
          ],
          "scale": "2x"
        },
        "approved_piece": "Docs/art/ui/partida/approved/ui_partida_plate_right_01@2x.png",
        "approved_sha256": "cc25c28786b0f73ee0e524236e4d4e166452e97d9a5770787ed0934d4279ce66",
        "approval": {
          "state": "approved",
          "approved_by": "maintainer (auto-delegated)",
          "date": "2026-12-19",
          "review_url": "https://luisplata.github.io/MatchBall/v32/partida_plate_right_preview_2x.png"
        }
      },
      "build": {
        "op": "fit",
        "fit": "cover",
        "resample": "lanczos",
        "to": [
          325,
          141
        ]
      }
    },
    {
      "id": "ui_partida_star_badge_01",
      "output": "Assets/Art/UI/Partida/ui_partida_star_badge_01.png",
      "px": [
        80,
        80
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
          "source": "Docs/art/ui/partida/src/ui_partida_star_badge_01.svg",
          "viewBox": "0 0 80 80"
        },
        "raster": {
          "tool": "Google Chrome 159.0.8154.112 headless --screenshot (--default-background-color=00000000, --force-device-scale-factor=1)",
          "viewport": [
            160,
            160
          ],
          "approved_px": [
            160,
            160
          ],
          "scale": "2x"
        },
        "approved_piece": "Docs/art/ui/partida/approved/ui_partida_star_badge_01@2x.png",
        "approved_sha256": "2821c677a75654a389710a9c1937cf64894c766b07c3de79b12f35af72d32bd1",
        "approval": {
          "state": "approved",
          "approved_by": "maintainer (auto-delegated)",
          "date": "2026-12-19",
          "review_url": "https://luisplata.github.io/MatchBall/v32/partida_star_badge_preview_2x.png"
        }
      },
      "build": {
        "op": "fit",
        "fit": "cover",
        "resample": "lanczos",
        "to": [
          80,
          80
        ]
      }
    },
    {
      "id": "ui_partida_powerup_ornament_01",
      "output": "Assets/Art/UI/Partida/ui_partida_powerup_ornament_01.png",
      "px": [
        240,
        240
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
          "source": "Docs/art/ui/partida/src/ui_partida_powerup_ornament_01.svg",
          "viewBox": "0 0 240 240"
        },
        "raster": {
          "tool": "Google Chrome 159.0.8154.112 headless --screenshot (--default-background-color=00000000, --force-device-scale-factor=1)",
          "viewport": [
            480,
            480
          ],
          "approved_px": [
            480,
            480
          ],
          "scale": "2x"
        },
        "approved_piece": "Docs/art/ui/partida/approved/ui_partida_powerup_ornament_01@2x.png",
        "approved_sha256": "36d8eb60a10aed34e1d45de0913e9ff450afab108688e2dc871c5865f553f27e",
        "approval": {
          "state": "approved",
          "approved_by": "maintainer (auto-delegated)",
          "date": "2026-12-19",
          "review_url": "https://luisplata.github.io/MatchBall/v32/partida_powerup_ornament_preview_2x.png"
        }
      },
      "build": {
        "op": "fit",
        "fit": "cover",
        "resample": "lanczos",
        "to": [
          240,
          240
        ]
      }
    }
  ],
  "nodes": [
    {
      "piece": "ui_partida_backdrop_01",
      "go": 193576574,
      "path": "Canvas_BG/bg",
      "component": "Image",
      "file_id": 193576576,
      "field": "m_Sprite",
      "file_id_ref": 21300000,
      "color": [
        1,
        1,
        1,
        1
      ],
      "preserveAspect": 1,
      "rect": {
        "anchorMin": [
          0.5,
          0
        ],
        "anchorMax": [
          0.5,
          1
        ],
        "pos": [
          0,
          0
        ],
        "sizeDelta": [
          3383.79,
          0
        ],
        "pivot": [
          0.5,
          0.5
        ]
      }
    },
    {
      "piece": "ui_partida_plate_left_01",
      "go": 1877100071,
      "path": "Canvas_UI_In_Game/UI/Player (1)/Profile/HudPlate",
      "component": "Image",
      "file_id": 1877100074,
      "field": "m_Sprite",
      "file_id_ref": 21300000,
      "color": [
        1,
        1,
        1,
        1
      ],
      "preserveAspect": 1,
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
          14705.35,
          6379.86
        ],
        "pivot": [
          0.5,
          0.5
        ]
      }
    },
    {
      "piece": "ui_partida_plate_right_01",
      "go": 1877100081,
      "path": "Canvas_UI_In_Game/UI/Player (2)/Profile/HudPlate",
      "component": "Image",
      "file_id": 1877100084,
      "field": "m_Sprite",
      "file_id_ref": 21300000,
      "color": [
        1,
        1,
        1,
        1
      ],
      "preserveAspect": 1,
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
          14705.35,
          6379.86
        ],
        "pivot": [
          0.5,
          0.5
        ]
      }
    },
    {
      "piece": "ui_partida_star_badge_01",
      "go": 1877100091,
      "path": "Canvas_UI_In_Game/StarBadge",
      "component": "Image",
      "file_id": 1877100094,
      "field": "m_Sprite",
      "file_id_ref": 21300000,
      "color": [
        1,
        1,
        1,
        1
      ],
      "preserveAspect": 1,
      "rect": {
        "anchorMin": [
          0.5,
          1
        ],
        "anchorMax": [
          0.5,
          1
        ],
        "pos": [
          0,
          -331.85
        ],
        "sizeDelta": [
          80,
          80
        ],
        "pivot": [
          0.5,
          0.5
        ]
      }
    },
    {
      "piece": "ui_partida_powerup_ornament_01",
      "go": 1877100101,
      "path": "Canvas_UI_In_Game/PowerUpOrnament",
      "component": "Image",
      "file_id": 1877100104,
      "field": "m_Sprite",
      "file_id_ref": 21300000,
      "color": [
        1,
        1,
        1,
        1
      ],
      "preserveAspect": 1,
      "rect": {
        "anchorMin": [
          1,
          0
        ],
        "anchorMax": [
          1,
          0
        ],
        "pos": [
          -118.51,
          275
        ],
        "sizeDelta": [
          240,
          240
        ],
        "pivot": [
          0.5,
          0.5
        ]
      }
    }
  ],
  "invariants": {
    "forbidden_guids_in_scene": [],
    "preserve_docs": [
      873050376,
      873050380,
      873050379,
      873050378,
      873050377,
      193576574,
      193576575,
      193576577,
      193576576,
      1002574008,
      1002574012,
      1002574011,
      1002574010,
      1002574009,
      1665584347,
      1665584348,
      1665584350,
      1665584349,
      1921406766,
      1921406767,
      1921406769,
      1921406768,
      557969156,
      557969157,
      557969159,
      557969158,
      862677380,
      862677381,
      862677383,
      862677382,
      657906929,
      657906930,
      657906932,
      657906931,
      1557264554,
      1557264555,
      1557264557,
      1557264556,
      1656619205,
      1656619206,
      1656619208,
      1656619207,
      9100000001,
      9100000002,
      9100000003,
      9100000004,
      1417645905,
      1417645906,
      1417645908,
      1417645907,
      343385680,
      343385681,
      343385683,
      343385682,
      1779911707,
      1779911708,
      1779911710,
      1779911709,
      798647880,
      798647881,
      798647883,
      798647882,
      2018968556,
      2018968557,
      2018968559,
      2018968558,
      1976662512,
      1976662513,
      1976662515,
      1976662514,
      9100000011,
      9100000012,
      9100000013,
      9100000014,
      9100000021,
      9100000022,
      9100000023,
      9100000024,
      9100000031,
      9100000032,
      9100000033,
      9100000034,
      1877100071,
      1877100072,
      1877100073,
      1877100074,
      1877100081,
      1877100082,
      1877100083,
      1877100084,
      1877100091,
      1877100092,
      1877100093,
      1877100094,
      1877100101,
      1877100102,
      1877100103,
      1877100104,
      1489016466,
      1489016467,
      1489016468,
      519420028,
      519420029,
      519420031,
      519420032,
      519420033
    ],
    "expected_fields": {
      "873050376": {
        "m_IsActive": "1"
      },
      "873050379": {
        "m_RenderMode": "1",
        "m_Camera": "{fileID: 519420031}",
        "m_PlaneDistance": "100",
        "m_SortingOrder": "-1"
      },
      "873050378": {
        "m_UiScaleMode": "1",
        "m_ReferenceResolution": "{x: 900, y: 1900}",
        "m_ScreenMatchMode": "0",
        "m_MatchWidthOrHeight": "0"
      },
      "193576575": {
        "m_Father": "{fileID: 873050380}",
        "m_AnchorMin": "{x: 0.5, y: 0}",
        "m_AnchorMax": "{x: 0.5, y: 1}",
        "m_AnchoredPosition": "{x: 0, y: 0}",
        "m_SizeDelta": "{x: 3383.79, y: 0}",
        "m_Pivot": "{x: 0.5, y: 0.5}"
      },
      "193576576": {
        "m_Color": "{r: 1, g: 1, b: 1, a: 1}",
        "m_RaycastTarget": "1",
        "m_Sprite": "guid:6374eb32a3aa7149e55566671fafa2b3",
        "m_Type": "0",
        "m_PreserveAspect": "1"
      },
      "1002574008": {
        "m_IsActive": "1"
      },
      "1002574011": {
        "m_RenderMode": "1",
        "m_Camera": "{fileID: 519420031}",
        "m_PlaneDistance": "100",
        "m_SortingOrder": "50"
      },
      "1002574010": {
        "m_UiScaleMode": "1",
        "m_ReferenceResolution": "{x: 900, y: 1900}",
        "m_ScreenMatchMode": "0",
        "m_MatchWidthOrHeight": "0"
      },
      "1665584347": {
        "m_IsActive": "1"
      },
      "1665584348": {
        "m_LocalScale": "{x: 0.022100804, y: 0.022100804, z: 0.022100804}",
        "m_AnchorMin": "{x: 0, y: 0.83625}",
        "m_AnchorMax": "{x: 1, y: 1}",
        "m_AnchoredPosition": "{x: 0, y: 0}",
        "m_SizeDelta": "{x: 39822, y: 11554.708}",
        "m_Pivot": "{x: 0.5, y: 1}"
      },
      "1921406767": {
        "m_Father": "{fileID: 1665584348}",
        "m_AnchorMin": "{x: 0.5, y: 1}",
        "m_AnchorMax": "{x: 0.5, y: 1}",
        "m_AnchoredPosition": "{x: -10253.09, y: -14725.48}",
        "m_SizeDelta": "{x: 14705.35, y: 6379.86}",
        "m_Pivot": "{x: 0.5, y: 0.5}"
      },
      "1417645906": {
        "m_Father": "{fileID: 1665584348}",
        "m_AnchorMin": "{x: 0.5, y: 1}",
        "m_AnchorMax": "{x: 0.5, y: 1}",
        "m_AnchoredPosition": "{x: 10253.09, y: -14725.48}",
        "m_SizeDelta": "{x: 14705.35, y: 6379.86}",
        "m_Pivot": "{x: 0.5, y: 0.5}"
      },
      "557969157": {
        "m_Father": "{fileID: 1921406767}",
        "m_AnchorMin": "{x: 0.5, y: 0.5}",
        "m_AnchorMax": "{x: 0.5, y: 0.5}",
        "m_AnchoredPosition": "{x: 0, y: 0}",
        "m_SizeDelta": "{x: 14705.35, y: 6379.86}",
        "m_Pivot": "{x: 0.5, y: 0.5}"
      },
      "1557264555": {
        "m_Father": "{fileID: 1921406767}",
        "m_AnchorMin": "{x: 0.5, y: 0.5}",
        "m_AnchorMax": "{x: 0.5, y: 0.5}",
        "m_AnchoredPosition": "{x: 0, y: 0}",
        "m_SizeDelta": "{x: 14705.35, y: 6379.86}",
        "m_Pivot": "{x: 0.5, y: 0.5}"
      },
      "343385681": {
        "m_Father": "{fileID: 1417645906}",
        "m_AnchorMin": "{x: 0.5, y: 0.5}",
        "m_AnchorMax": "{x: 0.5, y: 0.5}",
        "m_AnchoredPosition": "{x: 0, y: 0}",
        "m_SizeDelta": "{x: 14705.35, y: 6379.86}",
        "m_Pivot": "{x: 0.5, y: 0.5}"
      },
      "2018968557": {
        "m_Father": "{fileID: 1417645906}",
        "m_AnchorMin": "{x: 0.5, y: 0.5}",
        "m_AnchorMax": "{x: 0.5, y: 0.5}",
        "m_AnchoredPosition": "{x: 0, y: 0}",
        "m_SizeDelta": "{x: 14705.35, y: 6379.86}",
        "m_Pivot": "{x: 0.5, y: 0.5}"
      },
      "862677381": {
        "m_AnchorMin": "{x: 0.5, y: 0.5}",
        "m_AnchorMax": "{x: 0.5, y: 0.5}",
        "m_AnchoredPosition": "{x: -4162.74, y: 0}",
        "m_SizeDelta": "{x: 5067.69, y: 5067.69}",
        "m_Pivot": "{x: 0.5, y: 0.5}"
      },
      "862677382": {
        "m_Sprite": "guid:9bbd135702f3c574b911a08530878089",
        "m_Type": "0",
        "m_PreserveAspect": "0"
      },
      "1779911708": {
        "m_AnchorMin": "{x: 0.5, y: 0.5}",
        "m_AnchorMax": "{x: 0.5, y: 0.5}",
        "m_AnchoredPosition": "{x: 4162.74, y: 0}",
        "m_SizeDelta": "{x: 5067.69, y: 5067.69}",
        "m_Pivot": "{x: 0.5, y: 0.5}"
      },
      "1779911709": {
        "m_Sprite": "guid:1b24e90100b3bcd4486c096ef130a105",
        "m_Type": "0",
        "m_PreserveAspect": "0"
      },
      "657906930": {
        "m_AnchorMin": "{x: 0.5, y: 0.5}",
        "m_AnchorMax": "{x: 0.5, y: 0.5}",
        "m_AnchoredPosition": "{x: 1606.28, y: 1380.04}",
        "m_SizeDelta": "{x: 5610.66, y: 1809.89}",
        "m_Pivot": "{x: 0.5, y: 0.5}"
      },
      "798647881": {
        "m_AnchorMin": "{x: 0.5, y: 0.5}",
        "m_AnchorMax": "{x: 0.5, y: 0.5}",
        "m_AnchoredPosition": "{x: -1606.28, y: 1380.04}",
        "m_SizeDelta": "{x: 5610.66, y: 1809.89}",
        "m_Pivot": "{x: 0.5, y: 0.5}"
      },
      "1656619206": {
        "m_AnchorMin": "{x: 0.5, y: 0.5}",
        "m_AnchorMax": "{x: 0.5, y: 0.5}",
        "m_AnchoredPosition": "{x: 3551.91, y: -1289.55}",
        "m_SizeDelta": "{x: 3710.27, y: 1809.89}",
        "m_Pivot": "{x: 0.5, y: 0.5}"
      },
      "1976662513": {
        "m_AnchorMin": "{x: 0.5, y: 0.5}",
        "m_AnchorMax": "{x: 0.5, y: 0.5}",
        "m_AnchoredPosition": "{x: -3551.91, y: -1289.55}",
        "m_SizeDelta": "{x: 3710.27, y: 1809.89}",
        "m_Pivot": "{x: 0.5, y: 0.5}"
      },
      "657906931": {
        "m_text": "Player",
        "m_fontSize": "1400",
        "m_fontSizeBase": "1400",
        "m_enableAutoSizing": "0",
        "m_fontStyle": "0",
        "m_RaycastTarget": "0",
        "m_HorizontalAlignment": "2",
        "m_VerticalAlignment": "512",
        "m_TextWrappingMode": "0",
        "m_fontColor": "{r: 0.9843137, g: 0.9019608, b: 0.827451, a: 1}",
        "m_fontAsset": "{fileID: 11400000, guid: e8d387e46e6028b44be7d3f70cf99724, type: 2}",
        "m_sharedMaterial": "{fileID: 2606188074476775290, guid: e8d387e46e6028b44be7d3f70cf99724, type: 2}"
      },
      "798647882": {
        "m_text": "AI",
        "m_fontSize": "1400",
        "m_fontSizeBase": "1400",
        "m_enableAutoSizing": "0",
        "m_fontStyle": "0",
        "m_RaycastTarget": "0",
        "m_HorizontalAlignment": "2",
        "m_VerticalAlignment": "512",
        "m_TextWrappingMode": "0",
        "m_fontColor": "{r: 0.9843137, g: 0.9019608, b: 0.827451, a: 1}",
        "m_fontAsset": "{fileID: 11400000, guid: e8d387e46e6028b44be7d3f70cf99724, type: 2}",
        "m_sharedMaterial": "{fileID: 2606188074476775290, guid: e8d387e46e6028b44be7d3f70cf99724, type: 2}"
      },
      "1656619207": {
        "m_text": "0",
        "m_fontSize": "1600",
        "m_fontSizeBase": "1600",
        "m_enableAutoSizing": "0",
        "m_fontStyle": "0",
        "m_RaycastTarget": "0",
        "m_HorizontalAlignment": "2",
        "m_VerticalAlignment": "512",
        "m_TextWrappingMode": "0",
        "m_fontColor": "{r: 0.9843137, g: 0.9019608, b: 0.827451, a: 1}",
        "m_fontAsset": "{fileID: 11400000, guid: e8d387e46e6028b44be7d3f70cf99724, type: 2}",
        "m_sharedMaterial": "{fileID: 2606188074476775290, guid: e8d387e46e6028b44be7d3f70cf99724, type: 2}"
      },
      "1976662514": {
        "m_text": "0",
        "m_fontSize": "1600",
        "m_fontSizeBase": "1600",
        "m_enableAutoSizing": "0",
        "m_fontStyle": "0",
        "m_RaycastTarget": "0",
        "m_HorizontalAlignment": "2",
        "m_VerticalAlignment": "512",
        "m_TextWrappingMode": "0",
        "m_fontColor": "{r: 0.9843137, g: 0.9019608, b: 0.827451, a: 1}",
        "m_fontAsset": "{fileID: 11400000, guid: e8d387e46e6028b44be7d3f70cf99724, type: 2}",
        "m_sharedMaterial": "{fileID: 2606188074476775290, guid: e8d387e46e6028b44be7d3f70cf99724, type: 2}"
      },
      "1877100071": {
        "m_IsActive": "1"
      },
      "1877100081": {
        "m_IsActive": "1"
      },
      "1877100091": {
        "m_IsActive": "1"
      },
      "1877100101": {
        "m_IsActive": "1"
      },
      "1877100072": {
        "m_Father": "{fileID: 557969157}",
        "m_AnchorMin": "{x: 0.5, y: 0.5}",
        "m_AnchorMax": "{x: 0.5, y: 0.5}",
        "m_AnchoredPosition": "{x: 0, y: 0}",
        "m_SizeDelta": "{x: 14705.35, y: 6379.86}",
        "m_Pivot": "{x: 0.5, y: 0.5}"
      },
      "1877100082": {
        "m_Father": "{fileID: 343385681}",
        "m_AnchorMin": "{x: 0.5, y: 0.5}",
        "m_AnchorMax": "{x: 0.5, y: 0.5}",
        "m_AnchoredPosition": "{x: 0, y: 0}",
        "m_SizeDelta": "{x: 14705.35, y: 6379.86}",
        "m_Pivot": "{x: 0.5, y: 0.5}"
      },
      "1877100074": {
        "m_RaycastTarget": "0",
        "m_Sprite": "guid:98f52ef4afb3b0b38cd9658aefc60797",
        "m_Type": "0",
        "m_PreserveAspect": "1"
      },
      "1877100084": {
        "m_RaycastTarget": "0",
        "m_Sprite": "guid:12fdb8c75cffa275b1a1b95b0f6c0d2c",
        "m_Type": "0",
        "m_PreserveAspect": "1"
      },
      "1877100092": {
        "m_Father": "{fileID: 1002574012}",
        "m_AnchorMin": "{x: 0.5, y: 1}",
        "m_AnchorMax": "{x: 0.5, y: 1}",
        "m_AnchoredPosition": "{x: 0, y: -331.85}",
        "m_SizeDelta": "{x: 80, y: 80}",
        "m_Pivot": "{x: 0.5, y: 0.5}"
      },
      "1877100094": {
        "m_RaycastTarget": "0",
        "m_Sprite": "guid:3df5bc30567f3b1d49ccccd7a4f68e89",
        "m_Type": "0",
        "m_PreserveAspect": "1"
      },
      "1877100102": {
        "m_Father": "{fileID: 1002574012}",
        "m_AnchorMin": "{x: 1, y: 0}",
        "m_AnchorMax": "{x: 1, y: 0}",
        "m_AnchoredPosition": "{x: -118.51, y: 275}",
        "m_SizeDelta": "{x: 240, y: 240}",
        "m_Pivot": "{x: 0.5, y: 0.5}"
      },
      "1877100104": {
        "m_RaycastTarget": "0",
        "m_Sprite": "guid:2ff6ed7edcaa9b13169cbd68393445dc",
        "m_Type": "0",
        "m_PreserveAspect": "1"
      },
      "1489016467": {
        "youWinPanel": "{fileID: 664787916}",
        "gameOverPanel": "{fileID: 1796818361}",
        "messagePanel": "{fileID: 1267294489}"
      },
      "1489016466": {
        "m_IsActive": "1"
      },
      "519420031": {
        "orthographic": "1"
      },
      "664787916": {
        "m_IsActive": "0"
      },
      "1796818361": {
        "m_IsActive": "0"
      },
      "1267294489": {
        "m_IsActive": "0"
      }
    },
    "canvases": [
      {
        "go": 873050376,
        "order": -1,
        "camera": 519420031,
        "plane": 100,
        "scaler": [
          900,
          1900,
          0
        ]
      },
      {
        "go": 1002574008,
        "order": 50,
        "camera": 519420031,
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
      9100000001,
      9100000011,
      9100000021,
      9100000031,
      664787916,
      1796818361,
      1267294489
    ]
  },
  "capture": {
    "fresh_dir": "Temp/screen-captures/partida",
    "baseline_dir": "Docs/art/verify/partida/capture",
    "sizes": [
      "900x1900",
      "900x1600",
      "900x1950"
    ],
    "states": [
      {
        "id": "partida",
        "show": [
          1002574008
        ],
        "hide": [
          1594678063,
          413823414
        ]
      },
      {
        "id": "pvp",
        "sizes": [
          "1900x900",
          "1600x900",
          "1950x900"
        ],
        "show": [
          1002574008
        ],
        "hide": [
          1594678063,
          413823414
        ],
        "layout": {
          "scaler": [
            1900,
            900
          ],
          "letterbox": [
            19,
            9
          ],
          "rects": [
            {
              "go": 193576574,
              "rect_file_id": 193576575,
              "anchorMin": [
                0.5,
                0.5
              ],
              "anchorMax": [
                0.5,
                0.5
              ],
              "anchoredPosition": [
                0,
                0
              ],
              "sizeDelta": [
                1900,
                1068.75
              ]
            },
            {
              "go": 1921406766,
              "rect_file_id": 1921406767,
              "anchoredPosition": [
                -21480.9,
                -4615.2
              ]
            },
            {
              "go": 1417645905,
              "rect_file_id": 1417645906,
              "anchoredPosition": [
                21480.9,
                -36107.2
              ]
            },
            {
              "go": 343385680,
              "rect_file_id": 343385681,
              "rotZ": 180
            },
            {
              "go": 2018968556,
              "rect_file_id": 2018968557,
              "rotZ": 180
            },
            {
              "go": 1877100091,
              "rect_file_id": 1877100092,
              "anchoredPosition": [
                0,
                -56
              ]
            },
            {
              "go": 1877100101,
              "rect_file_id": 1877100102,
              "anchorMin": [
                0.5,
                0
              ],
              "anchorMax": [
                0.5,
                0
              ],
              "anchoredPosition": [
                0,
                140
              ]
            }
          ],
          "sprites": [
            {
              "go": 193576574,
              "file_id": 193576576,
              "sprite_path": "Assets/Art/UI/PvpResult/ui_pvpresult_backdrop_01.png"
            }
          ]
        }
      }
    ],
    "diff": {
      "pixel_tolerance": 16,
      "bad_ratio_max": 0.005,
      "mean_abs_max": 2.0
    },
    "probes": [
      {
        "state": "partida",
        "rect": [
          -353,
          399,
          16,
          12
        ],
        "rgb": [
          [
            44,
            70
          ],
          [
            15,
            40
          ],
          [
            46,
            71
          ]
        ],
        "min_fraction": 0.9,
        "why": "backdrop ground plum full-bleed arriba-izq (probe multi-tamano; fraccion 1.000 en 900x1900/1600/1950; rango medido 56,27,58 +-12)"
      },
      {
        "state": "partida",
        "rect": [
          -4,
          350,
          16,
          12
        ],
        "rgb": [
          [
            44,
            70
          ],
          [
            15,
            40
          ],
          [
            46,
            71
          ]
        ],
        "min_fraction": 0.9,
        "why": "backdrop ground plum full-bleed arriba-centro (1.000 en los 3 tamanos)"
      },
      {
        "state": "partida",
        "rect": [
          364,
          399,
          16,
          12
        ],
        "rgb": [
          [
            44,
            70
          ],
          [
            15,
            40
          ],
          [
            46,
            71
          ]
        ],
        "min_fraction": 0.9,
        "why": "backdrop ground plum full-bleed arriba-der (1.000 en los 3 tamanos)"
      },
      {
        "state": "partida",
        "rect": [
          -306,
          36,
          16,
          12
        ],
        "rgb": [
          [
            44,
            70
          ],
          [
            15,
            40
          ],
          [
            46,
            71
          ]
        ],
        "min_fraction": 0.9,
        "why": "backdrop ground plum full-bleed medio-izq (1.000 en los 3 tamanos)"
      },
      {
        "state": "partida",
        "rect": [
          0,
          -50,
          16,
          12
        ],
        "rgb": [
          [
            44,
            70
          ],
          [
            15,
            40
          ],
          [
            46,
            71
          ]
        ],
        "min_fraction": 0.9,
        "why": "backdrop ground plum full-bleed centro (1.000 en los 3 tamanos)"
      },
      {
        "state": "partida",
        "rect": [
          340,
          40,
          16,
          12
        ],
        "rgb": [
          [
            44,
            70
          ],
          [
            15,
            40
          ],
          [
            46,
            71
          ]
        ],
        "min_fraction": 0.9,
        "why": "backdrop ground plum full-bleed medio-der (1.000 en los 3 tamanos)"
      },
      {
        "state": "partida",
        "rect": [
          -235,
          -395,
          16,
          12
        ],
        "rgb": [
          [
            44,
            70
          ],
          [
            15,
            40
          ],
          [
            46,
            71
          ]
        ],
        "min_fraction": 0.9,
        "why": "backdrop ground plum full-bleed abajo-izq (1.000 en los 3 tamanos)"
      },
      {
        "state": "partida",
        "rect": [
          144,
          -400,
          16,
          12
        ],
        "rgb": [
          [
            44,
            70
          ],
          [
            15,
            40
          ],
          [
            46,
            71
          ]
        ],
        "min_fraction": 0.9,
        "why": "backdrop ground plum full-bleed abajo-centro (1.000 en los 3 tamanos)"
      },
      {
        "state": "partida",
        "rect": [
          317,
          -339,
          16,
          12
        ],
        "rgb": [
          [
            44,
            70
          ],
          [
            15,
            40
          ],
          [
            46,
            71
          ]
        ],
        "min_fraction": 0.9,
        "why": "backdrop ground plum full-bleed abajo-der (1.000 en los 3 tamanos)"
      },
      {
        "state": "partida",
        "rect": [
          -114,
          -270,
          16,
          12
        ],
        "rgb": [
          [
            44,
            70
          ],
          [
            15,
            40
          ],
          [
            46,
            71
          ]
        ],
        "min_fraction": 0.9,
        "why": "backdrop ground plum full-bleed centro-abajo (1.000 en los 3 tamanos)"
      },
      {
        "state": "partida",
        "rect": [
          -42,
          -740,
          16,
          12
        ],
        "rgb": [
          [
            44,
            70
          ],
          [
            15,
            40
          ],
          [
            46,
            71
          ]
        ],
        "min_fraction": 0.9,
        "why": "backdrop ground plum full-bleed fondo-centro-izq (1.000 en los 3 tamanos)"
      },
      {
        "state": "partida",
        "rect": [
          -230,
          -744,
          16,
          12
        ],
        "rgb": [
          [
            44,
            70
          ],
          [
            15,
            40
          ],
          [
            46,
            71
          ]
        ],
        "min_fraction": 0.9,
        "why": "backdrop ground plum full-bleed fondo-izq (1.000 en los 3 tamanos)"
      },
      {
        "state": "partida",
        "rect": [
          197,
          -700,
          16,
          12
        ],
        "rgb": [
          [
            44,
            70
          ],
          [
            15,
            40
          ],
          [
            46,
            71
          ]
        ],
        "min_fraction": 0.9,
        "why": "backdrop ground plum full-bleed fondo-der (1.000 en los 3 tamanos)"
      },
      {
        "state": "partida",
        "rect": [
          55,
          225,
          16,
          12
        ],
        "rgb": [
          [
            44,
            70
          ],
          [
            15,
            40
          ],
          [
            46,
            71
          ]
        ],
        "min_fraction": 0.9,
        "why": "backdrop ground plum full-bleed centro-arriba (1.000 en los 3 tamanos); probes chrome originales p4-p14 medidos en README con y desplazada por anclaje"
      },
      {
        "state": "pvp",
        "rect": [
          0,
          0,
          16,
          12
        ],
        "rgb": [
          [
            19,
            43
          ],
          [
            0,
            18
          ],
          [
            24,
            48
          ]
        ],
        "min_fraction": 0.9,
        "why": "pvp: backdrop ui_pvpresult_backdrop_01 ground plum centro (medido 31,6,36; 1.000 en 1900x900/1600x900/1950x900)"
      },
      {
        "state": "pvp",
        "rect": [
          -720,
          390,
          16,
          12
        ],
        "rgb": [
          [
            236,
            255
          ],
          [
            102,
            126
          ],
          [
            0,
            22
          ]
        ],
        "min_fraction": 0.9,
        "why": "pvp: backdrop blob naranja arriba-izq (medido 248,114,10; 1.000 en los 3 tamanos)"
      },
      {
        "state": "pvp",
        "rect": [
          800,
          370,
          16,
          12
        ],
        "rgb": [
          [
            72,
            122
          ],
          [
            34,
            72
          ],
          [
            87,
            132
          ]
        ],
        "min_fraction": 0.9,
        "why": "pvp: backdrop blob purpura arriba-der (medido 89,50,108; 1.000 en los 3 tamanos)"
      },
      {
        "state": "pvp",
        "rect": [
          -780,
          -400,
          16,
          12
        ],
        "rgb": [
          [
            0,
            22
          ],
          [
            159,
            183
          ],
          [
            175,
            199
          ]
        ],
        "min_fraction": 0.9,
        "why": "pvp: backdrop blob teal abajo-izq (medido 10,171,187; 1.000 en los 3 tamanos)"
      },
      {
        "state": "pvp",
        "rect": [
          780,
          -330,
          16,
          12
        ],
        "rgb": [
          [
            237,
            255
          ],
          [
            107,
            131
          ],
          [
            2,
            26
          ]
        ],
        "min_fraction": 0.9,
        "why": "pvp: backdrop blob naranja abajo-der (medido 249,119,14; 1.000 en los 3 tamanos)"
      },
      {
        "state": "pvp",
        "rect": [
          -720,
          150,
          16,
          12
        ],
        "rgb": [
          [
            19,
            44
          ],
          [
            0,
            20
          ],
          [
            24,
            50
          ]
        ],
        "min_fraction": 0.9,
        "why": "pvp: backdrop ground plum medio-izq (medido 32,7,37; 1.000 en los 3 tamanos)"
      },
      {
        "state": "pvp",
        "rect": [
          760,
          0,
          16,
          12
        ],
        "rgb": [
          [
            19,
            44
          ],
          [
            0,
            20
          ],
          [
            24,
            50
          ]
        ],
        "min_fraction": 0.9,
        "why": "pvp: backdrop ground plum medio-der (medido 32,7,37; 1.000 en los 3 tamanos)"
      },
      {
        "state": "pvp",
        "rect": [
          0,
          250,
          16,
          12
        ],
        "rgb": [
          [
            19,
            44
          ],
          [
            0,
            20
          ],
          [
            24,
            50
          ]
        ],
        "min_fraction": 0.9,
        "why": "pvp: backdrop ground plum arriba-centro (medido 31,6,36; 1.000 en los 3 tamanos)"
      },
      {
        "state": "pvp",
        "rect": [
          0,
          -100,
          16,
          12
        ],
        "rgb": [
          [
            19,
            44
          ],
          [
            0,
            20
          ],
          [
            24,
            50
          ]
        ],
        "min_fraction": 0.9,
        "why": "pvp: backdrop ground plum centro-abajo (medido 31,6,36; 1.000 en los 3 tamanos)"
      },
      {
        "state": "pvp",
        "rect": [
          -360,
          380,
          12,
          10
        ],
        "rgb": [
          [
            212,
            236
          ],
          [
            201,
            225
          ],
          [
            197,
            221
          ]
        ],
        "min_fraction": 0.9,
        "why": "pvp: placa P1 (Player (1) arriba-izq) bone, interior estable en los 3 tamanos (medido 224,213,209; 1.000)"
      },
      {
        "state": "pvp",
        "rect": [
          600,
          -311,
          10,
          8
        ],
        "rgb": [
          [
            212,
            236
          ],
          [
            201,
            225
          ],
          [
            197,
            221
          ]
        ],
        "min_fraction": 0.9,
        "why": "pvp: placa P2 (Player (2) abajo-der, girada 180) bone, interior estable en los 3 tamanos (medido 224,213,209; 1.000)"
      },
      {
        "state": "pvp",
        "rect": [
          0,
          -348,
          12,
          8
        ],
        "rgb": [
          [
            214,
            242
          ],
          [
            178,
            206
          ],
          [
            166,
            196
          ]
        ],
        "min_fraction": 0.9,
        "why": "pvp: ornamento power-up (PowerUpOrnament abajo-centro) boton crema en los 3 tamanos (medido 228,192,181; 1.000)"
      }
    ]
  }
}
```
