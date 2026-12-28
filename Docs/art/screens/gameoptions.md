# Contrato de pantalla: GameOptions (Screen Kit v1.4)

Pantalla **GameOptions** (seleccion de modo del flujo "jugar") — panel
`Canvas/GameOptions` (GO `1145341975` / RT `1145341976`, offscreen en `x=-2000` en disco,
fijado por `mainmenu.md`) de `Assets/Scenes/MainMenu.unity`, reestilizada segun el concepto
compuesto aprobado `Docs/art/evidence/concepts/v53/gameoptions_concept_900x1900.png` (wave
v53: backdrop composite `bg1` + 7 piezas de este contrato + TMP vivos; lenguaje aprobado:
placa ink + texto blanco, pills glossy y sin texto horneado en las imagenes). S3b
(feedback-cliente, 2026-12-27): las cards muestran al personaje RobotTest (render del rig
por Pillow, 0 CU; pose `wave` en CardSingle; `wave` + `cheer` espejada en CardMulti, badge VS
al centro) en lugar del medallon de bolas; los personajes son permitidos (prosa actualizada)
y todo texto sigue siendo TMP vivo (sin texto horneado).
El contrato es este documento: prosa para humanos + un unico bloque cercado json (abajo) que
`build_screen.py` consume y que `check_screen.py` valida (v1.4: `show`/`hide` de cualquier GO
no-root + `place` en memoria; escaler clasico 900x1900 match 0). El formato y las reglas
viven en `Docs/art/pipeline-ui-screens-v1.md`.

> **Actualizacion 2026-12-28 (arte del cliente MB).** Las cards de modo pasan de RobotTest a la
> mascota del cliente: `ui_gameoptions_card_single_01` = base + `Docs/art/characters/cliente_mb/
> mascota_recorte.png` en rect `[328,108,165,200]`; `ui_gameoptions_card_multi_01` = base +
> mascota en `[161,112,157,190]` (izq) y `mascota_recorte_espejo.png` en `[501,112,157,190]`
> (der, espejo horizontal), badge VS al centro. Approved @2x 1640x960, approval `cliente (MB)`
> 2026-12-28, revision v69-cliente-mb. Probes 8/9 (CardSingle) y 12/13 (CardMulti) pasan a cabeza
> cyan / panza cyan claro / cabeza cyan / capucha violeta de la mascota. Baselines 3/3
> re-generadas.

## Que cubre

- Escena: `Assets/Scenes/MainMenu.unity`. Canvas raiz `1765404667` (Canvas `1765404670`
  ScreenSpaceCamera, camara `180168347`, plane 100, sorting order 0; CanvasScaler `1765404669`
  `900x1900` match 0; GraphicRaycaster `1765404668`). `art_dir: "GameOptions"` -> assets en
  `Assets/Art/UI/GameOptions/`. **7 piezas, 0 CU**: 1 backdrop composite (copia byte-identica
  de `Docs/art/ui/bg/bg1.jpg`, fondo aprobado de MainMenu, coherencia al llegar desde PLAY) +
  2 pills composite (copias byte-identicas de `Docs/art/ui/btn/norm/orange.png` y
  `norm/teal.png`) + 2 SVG rasterizados @2x con Chrome headless (title plate 760x148, btn
  back 215x95) + 2 cards composite (base SVG @2x sin bolas + personajes RobotTest renderizados
  con Pillow, 0 CU; card single 820x480, card multi 820x480). 7 nodos, 0 cambios de C# runtime, 0
  archivos del kit, 0 llamadas Layer. **Sin P0**: se consume el Screen Kit v1.4 tal cual
  (selftest_screen_kit 43/43).
- Tabla de piezas (GUID = md5 `darkvoid.screenkit/v1:gameoptions:<id>`):

| Pieza | px entrega | @2x / approved | GUID | sha256 approved | review_url |
|---|---|---|---|---|---|
| `ui_gameoptions_backdrop_01` | 1080x1920 opaco | `approved/ui_gameoptions_backdrop_01.jpg` (copia de bg1.jpg 1088x1920) | `de8e44ec-966e-2a97-dd25-ea31571e4ccc` | `238e61942785554e9ddd7aa1e5335788c4d33f206fea17d06ded2d624911339b` | `https://luisplata.github.io/MatchBall/v54/gameoptions_backdrop_preview.png` |
| `ui_gameoptions_title_01` | 760x148 cutout | `approved/ui_gameoptions_title_01@2x.png` 1520x296 | `eadfc693-8309-624f-e364-f5ab2a37574b` | `82159b3578f05c11bd346a9f8b12ebc4e8d883d9092367bf9ef034c3970e4a9c` | `https://luisplata.github.io/MatchBall/v54/gameoptions_title_preview_2x.png` |
| `ui_gameoptions_card_single_01` | 820x480 cutout | `approved/ui_gameoptions_card_single_01@2x.png` 1640x960 (preview del composite) | `dce3614f-1f53-7a55-787f-78461d441392` | `ac46aab69adff4fcdc13cf175444d395fcfcad54443aaa27712baa1ae48207c8` | `https://luisplata.github.io/MatchBall/v67-feedback-cliente/index.html` |
| `ui_gameoptions_card_multi_01` | 820x480 cutout | `approved/ui_gameoptions_card_multi_01@2x.png` 1640x960 (preview del composite) | `190a3235-7c89-eda4-6924-b17b80c9dd6b` | `ca4d2f3a80469d606a796223e95419e13b9f2882e758e8be48595105832f42b3` | `https://luisplata.github.io/MatchBall/v67-feedback-cliente/index.html` |
| `ui_gameoptions_btn_play_single_01` | 340x143 cutout | `approved/ui_gameoptions_btn_play_single_01.png` (copia de norm/orange.png 500x210) | `ec2a80d1-61ef-41f8-38dd-c6f20ce48c6e` | `dd631abdabb0b313cde55c32d81eab635e7c0560e8f98e32861514f2c973b169` | `https://luisplata.github.io/MatchBall/v54/gameoptions_btn_play_single_preview.png` |
| `ui_gameoptions_btn_play_multi_01` | 340x143 cutout | `approved/ui_gameoptions_btn_play_multi_01.png` (copia de norm/teal.png 500x210) | `80fdee4a-bcee-cd4d-ea6b-7530dc8f1e11` | `7671e3338bbbb77048d346e120ea8c3019707a7eb54d67d0b2a4f7f78aeec466` | `https://luisplata.github.io/MatchBall/v54/gameoptions_btn_play_multi_preview.png` |
| `ui_gameoptions_btn_back_01` | 215x95 cutout | `approved/ui_gameoptions_btn_back_01@2x.png` 430x190 | `54bd2c22-de88-5c43-5c00-378c996778f9` | `7949c70069f32292dc4ea84e2c7443de706f255ece928e94ddd8b4bfc7679501` | `https://luisplata.github.io/MatchBall/v54/gameoptions_btn_back_preview_2x.png` |

- Backdrop `ui_gameoptions_backdrop_01`: **composite reuse** 0 CU — copia byte-identica de
  `Docs/art/ui/bg/bg1.jpg` (1088x1920, sha256 `238e6194...`) en
  `Docs/art/ui/gameoptions/approved/ui_gameoptions_backdrop_01.jpg`; receta `fit cover
  lanczos` 1088x1920 -> 1080x1920 (recorta 4 px por lado). Misma familia que el MainMenu del
  que se llega por PLAY; sin candidatos ni corridas Layer.
- Pills `ui_gameoptions_btn_play_single_01` / `ui_gameoptions_btn_play_multi_01`: **composite
  reuse** 0 CU — copias byte-identicas de `Docs/art/ui/btn/norm/orange.png` (sha256
  `dd631abd...`) y `norm/teal.png` (`7671e333...`), 500x210; receta `fit stretch lanczos`
  500x210 -> 340x143 (el pill 340x143 se estira con el mismo aspecto relativo que usan los
  botones aprobados de MainMenu).
- Fuentes SVG en `Docs/art/ui/gameoptions/src/`: v1 `ui_gameoptions_title_01.svg` (viewBox
  760x148), `ui_gameoptions_card_single_01.svg` y `ui_gameoptions_card_multi_01.svg` (820x480,
  con el medallon de bolas) y `ui_gameoptions_btn_back_01.svg` (215x95); S3b agrega las bases
  sin bolas `ui_gameoptions_card_single_01_base.svg` y `ui_gameoptions_card_multi_01_base.svg`
  (820x480). Todas sin `<text>` ni `<image>`, todo paths/rects/circles/ellipses/polygon/
  gradientes/clips. Titulo: placa ink `#1B0F11` rx40 con rim `#2A1A1E`, gloss blanco 5%, drips
  teal `#0FB0B8->#05A5A5` (highlight `#5CC9CC`) TL/TR y naranja `#F58A2B->#F67613`
  (highlight `#FFB37A`) BL/BR con contorno ink 5u; zona central libre para el TMP.
  CardSingle base: sombra ink .35 blur 8, outer ink `#1A0E10` rx54, body magenta
  `#DC2C5C->#CE1650->#980A34` rx48, highlight blanco .28, blobs `#8A0A30 .5` (sin el medallon
  de 3 bolas de la v1). CardMulti base: mismo footprint plum `#5A3B5B->#432D46->#3C2742`,
  highlight blanco .16, liquidos teal `#0FB0B8->#05A5A5` TL/BR con ink 5 y badge VS (circulo
  ink `#1B0F11` r32, rim bone `#E2D4CE` 4, rayo bone `#FBE6D3` con stroke ink 2.5, sin letras);
  sin las 2 bolas de la v1. ButtonBack: espejo de `ui_store_btn_back_01` con flecha bone
  `#E2D4CE` apuntando a la IZQUIERDA (asta x87..143 y42..53, chevron (97,27)-(73,47.5)-(97,68)
  stroke 11, sombra `#045F66` 3u), cuerpo teal `#18BCC4->#09A1A6->#05777C`, gloss `#7ADBDB`,
  burbujas `#B6ECEC`, sombra base `#046E74`. Rasters @2x con Google Chrome 159.0.8154.113
  headless (`--default-background-color=00000000`, `--force-device-scale-factor=1`): RGBA8,
  tamano exacto 2x, 4 esquinas alpha 0; cobertura opaca title 76.1%, cards base 99.5%, back
  84.8% (>= 20%).
- Cards composite `ui_gameoptions_card_single_01` / `ui_gameoptions_card_multi_01` (S3b,
  feedback-cliente 2026-12-27): `provenance.source = composite`, `build.op = composite`,
  inputs con sha real (base @2x `09333969...` / `301c02fa...` + poses), mismos id/px/GUID y
  aprobacion `maintainer (auto-delegated)` 2026-12-27 (review_url v67). Personajes =
  `Docs/art/characters/robot_test/pose_wave.png` (sha256 `b9ce7670...`) y
  `pose_cheer_mirror.png` (sha256 `b6c86c17...`, pose `cheer` con `inherits` + `mirror` en
  `Assets/Art/Characters/RobotTest/poses.json`; render Pillow 887x1182, 0 CU). CardSingle:
  base `[0,0,820,480]` + `pose_wave` rect `[298,64,225,300]` (personaje centrado entre el
  label y el Play). CardMulti: base `[0,0,820,480]` + `pose_wave` rect `[142,84,195,260]`
  (robot A, izquierda) + `pose_cheer_mirror` rect `[482,84,195,260]` (robot B, derecha), badge
  VS al centro; rects simetricos respecto de x=410. Los rects son mayores que los nominales
  del design (`[335,115,150,200]` / `[230,115,150,200]` / `[450,115,150,200]`) porque el
  canvas de la pose (887x1182) tiene 226/227 px vacios arriba/abajo: con ellos el personaje
  visible queda en ~123 px de alto; con los rects finales el contenido mide ~185 px (single) /
  ~160 px (multi), con ~10-12 px de margen al label y al pill Play. Approved @2x =
  composicion de las mismas capas a 2x (1640x960) con `ui_screen_kit.op_composite`: shas
  `ac46aab6...` (single) y `ca4d2f3a...` (multi).
- Aprobacion: `maintainer (auto-delegated)`, fecha **2026-12-20** para las 5 piezas v1
  (`state = approved`; pagina de revision v54 `https://luisplata.github.io/MatchBall/v54/index.html`
  y concepto v53 `https://luisplata.github.io/MatchBall/v53/index.html`); las 2 cards composite
  re-aprobadas **2026-12-27** (pagina v67
  `https://luisplata.github.io/MatchBall/v67-feedback-cliente/index.html`).
- Escena (parche P2a; 24 docs nuevos 2086*, 0 docs borrados): `2086000001-003` GO/RT
  `Backdrop` + `AspectRatioFitter` `2086000003` (EnvelopeParent 4, ratio 0.5625; el fitter va
  SOLO en el GO hijo `Backdrop`, nunca en `1145341976`/`1145341975`: en Unity
  `EnvelopeParent` fuerza `anchoredPosition=(0,0)` del RT que lo lleva y el panel saltaria a
  pantalla en edit mode); el GO `Backdrop` reusa CanvasRenderer `1145341978` e Image
  `1145341977` existentes (reparentados; salen de `m_Component` de `1145341975`).
  `2086000011-014` `TitlePlate`; `2086000021-024` `TitleLabel` (TMP "SELECT MODE");
  `2086000031-034` `CardSingle`; `2086000041-044` `CardMulti`; `2086000051-055` `ButtonBack`
  (GO/RT/CR/Image/Button). Ediciones: Canvas RT `1765404671` mueve `{fileID: 1145341976}` al
  final de `m_Children` (despues de Store `526794097`; mientras GameOptions esta abierto el
  backdrop opaco tapa el menu y los pills, que antes flotaban encima; se cierra con Back);
  RT `1145341976` anchors `0..1`, sizeDelta `(0,0)`, pivot .5 y `m_AnchoredPosition {x: -2000,
  y: 0}` **intacta en disco**, `m_Children: [859516043, 2086000002, 2086000012, 2086000032,
  2086000042, 2086000052]`; GO `1145341975` `m_Component: [1145341976, 1145341979,
  1145341980]`; CR `1145341978` e Image `1145341977` `m_GameObject {fileID: 2086000001}`,
  Image sprite = `ui_gameoptions_backdrop_01` (guid `de8e44ec...`), `m_PreserveAspect 1`,
  `m_Type 0`, raycast 1; `PanelFloatingUiRules` `1145341979` `closeButton` ->
  `[108417845, 244726872, 1295401742, 2086000055]` (panel `1145341975` y `showButton
  [686077423]` intactos); `GameOptionMediator` `1145341980` **intacto** (4 campos, incluida
  `powerUpsSelectionPanel {fileID: 7700000201}` colgada preexistente); GO `859516042`
  `Container` `m_IsActive: 0` (todo el subarbol legacy dormido: 3 cards, title.png, VS.png,
  Button_UI.png, group.png, personajes, ScrollRect); reparents `697806331` (Button
  Single Player -> `2086000032`) y `554628200` (Button multi -> `2086000042`),
  `839437606` / `1298978049` (labels de card) con ambos lados de `m_Father`/`m_Children`
  actualizados; los wrappers legacy `1935787537`/`201602900` quedan vacios dentro de Container.
- Nodos (7):

| # | Pieza | GO | Path | Image | Rect (pos / size) | Extra |
|---|---|---|---|---|---|---|
| N1 | `ui_gameoptions_backdrop_01` | `2086000001` | `Canvas/GameOptions/Backdrop` | `1145341977` | `(0,0)` stretch `0..1` sizeDelta `0` | preserveAspect 1; fitter `2086000003` en GO `2086000001` (EnvelopeParent 4, ratio 0.5625) |
| N2 | `ui_gameoptions_title_01` | `2086000011` | `Canvas/GameOptions/TitlePlate` | `2086000014` | `(0,640)` 760x148, .5/.5 | preserveAspect 1; label TMP `2086000024` "SELECT MODE" 49 regular blanco |
| N3 | `ui_gameoptions_card_single_01` | `2086000031` | `Canvas/GameOptions/CardSingle` | `2086000034` | `(0,255)` 820x480, .5/.5 | preserveAspect 1; label TMP `839437607` "Single Player" 43 regular blanco |
| N4 | `ui_gameoptions_card_multi_01` | `2086000041` | `Canvas/GameOptions/CardMulti` | `2086000044` | `(0,-255)` 820x480, .5/.5 | preserveAspect 1; label TMP `1298978050` "Multiplayer local" 43 regular blanco |
| N5 | `ui_gameoptions_btn_play_single_01` | `697806330` | `Canvas/GameOptions/CardSingle/Button_Singleplayer` | `697806333` | `(0,-150)` 340x143, .5/.5 | preserveAspect 1; Button `697806332` transition 1 targetGraphic `697806333` onClick vacio; label TMP `1628394071` "Play" 46 regular ink |
| N6 | `ui_gameoptions_btn_play_multi_01` | `554628199` | `Canvas/GameOptions/CardMulti/Button` | `554628202` | `(0,-150)` 340x143, .5/.5 | preserveAspect 1; Button `554628201` transition 1 targetGraphic `554628202` onClick vacio; label TMP `22362647` "Play" 46 regular ink |
| N7 | `ui_gameoptions_btn_back_01` | `2086000051` | `Canvas/GameOptions/ButtonBack` | `2086000054` | `(0,-670)` 215x95, .5/.5 | preserveAspect 1; Button `2086000055` transition 1 targetGraphic `2086000054` onClick vacio |

- Copy y tipografia: unico literal nuevo = TMP `2086000024` **"SELECT MODE"** (49pt
  blanco `{1,1,1,1}` sobre placa ink; ASCII, consistente con el copy ingles de la pantalla y
  con "SETTINGS" de configuracion). Se conservan sin tocar `m_text` los 4 TMP existentes:
  "Single Player" `839437607`, "Multiplayer local" `1298978050`, "Play" `1628394071` y "Play"
  `22362647` (restilizados S1a: 43pt blanco en cards; 46pt ink `#1A0E10` sobre pills).
  **MatchBallance Display SDF** Regular (`m_fontAsset` `{fileID: 11400000, guid:
  e8d387e46e6028b44be7d3f70cf99724, type: 2}`, material default de marca `{fileID:
  2606188074476775290, guid: e8d387e4..., type: 2}`, `m_fontStyle 0` en los 5 labels),
  alineacion 2/512, `m_RaycastTarget 0`, sin material de outline nuevo. `expected_fields`
  congela `m_fontAsset` + `m_sharedMaterial` + `m_fontSize`/`m_fontSizeBase` (49/43/43/46/46) +
  `m_fontStyle 0`. Retune S1a: brand regular ~0.88x el ancho de LiberationSans Bold a igual
  tamano; +4-8% para igualar altura de mayusculas y ocupar la placa/pills como antes. Contrastes:
  blanco/ink 15.6, blanco/plum 9.5, blanco/magenta-top ~4.6, ink/naranja 5.7, ink/teal 5.6.
- Cierre sin C#: `ButtonBack` (`2086000055`) se agrega al array `closeButton` de
  `PanelFloatingUiRules` `1145341979` (junto a Home `108417845` inactivo, SHOP `244726872` y
  BALLPASS `1295401742`); `Hide()` hace tween de `panel.localPosition` a `(-2000,0,0)` y toca
  `SfxPanelClose` (el boton nuevo no tiene `SfxControllerClick` propio ni `UiTapSfxMarker`);
  `showButton [686077423]` (PLAY de MainMenu) sigue en `Show()`. `m_OnClick` de `2086000055`
  va vacio (el listener lo agrega `Start()`), `m_Transition 1` ColorTint sobre la Image
  `2086000054`. La flecha del back pill apunta a la izquierda (volver/cerrar).
- Invariantes: `forbidden_guids_in_scene: []` (los GUIDs legacy siguen en YAML dentro de
  `Container` inactivo; limitacion declarada, no se retira arte v1); `preserve_docs` (170 =
  146 docs existentes del subarbol GameOptions + 24 nuevos 2086*; los 1145341975-1980 viven y
  sus owners los listan: Image `1145341977` y CR `1145341978` pasan a `m_Component` del GO
  `2086000001`); `expected_fields` (Canvas/CanvasScaler/GraphicRaycaster; RT `1145341976`
  anchor 0..1/pos -2000/0/sizeDelta 0/pivot .5/father `1765404671`; Backdrop; Title; Cards;
  ButtonBack; Play single/multi; labels; `1145341979.panel 1145341975`;
  `1145341980` playSinglePlayerButton/playLocalPvPButton/singlePlayerSceneIndex;
  `859516042.m_IsActive 0`; `1145341977/78.m_GameObject 2086000001`); `canvases`: Canvas raiz
  ScreenSpaceCamera 900x1900 match 0; `tap_sfx_markers: []`; `inactive_gos: [859516042]`.
  `closeButton` y `m_Children` son multilinea -> se verifican por grep + probe edit-mode. No se
  fija `powerUpsSelectionPanel` (se conserva por YAML).
- Captura (kit v1.4): estado unico `gameoptions` en `MainMenu.unity`: `show [1765404667,
  1145341975]`, `hide` de los 14 GOs activos del menu que quedarian bajo el panel (`BG
  138677706`, `Image 1667539686`, `Button_Play 686077421`, `Title 98294573`, `Menu
  2052526146`, `Profile 710130478`, `Instruccions 1448102724`, `Configuration 1120369554`,
  `AudioSettings 103128438`, `LanguageSettings 206345209`, `NameSettings 1075823798`,
  `Profile 988236329`, `Heroes 328980549`, `Store 526794096`; `filter 587598624` ya inactivo;
  roots no-Canvas no se tocan) y `place [{go: 1145341975, rect_file_id: 1145341976,
  anchoredPosition: [0,0]}]` (corrimiento real -2000 -> 0 en memoria; el kit restaura
  `anchoredPosition` y `activeSelf` en `finally` y recarga la escena de disco). 3 baselines
  `gameoptions_900x{1900,1600,1950}.png` en `Docs/art/verify/gameoptions/capture/`; frescas
  en `Temp/screen-captures/gameoptions/`; diff `pixel_tolerance 16`, `bad_ratio_max 0.005`,
  `mean_abs_max 2.0`; 16 probes `min_fraction 0.9` en espacio canvas clasico (escaler 900
  1900 0). Ajustes P1a respecto de los nominales del design (todos con `why` en el JSON):
  probes 1-4 (backdrop: los rects nominales caen sobre swirls que cambian con el reescalado
  del fitter entre 1900/1600/1950; recolocados a mesetas estables medidas sobre bg1 simulado
  a los 3 tamanos); probe 16 (asta de flecha: rect 5u arriba a `y=-670`, porque el nominal en
  `y=-675` invadia la sombra `#045F66` bajo el asta). Ajuste P3: probe 4 movido de
  `[432,-23,24,14]` (sim 0.914 al 1600; captura real 0.839 por el filtrado bilineal de Unity
  en el borde del swirl) a la meseta solida `[350,0,24,12]` (1.000 en los 3 tamanos); el resto
  de los rects/rangos no cambio. Ajuste S3b (feedback-cliente 2026-12-27): los probes 9, 10,
  13 y 14 pasan de las bolas del medallon a los personajes RobotTest — 9 visor del robot de
  CardSingle (`pose_wave`), 10 pecho/torso de CardSingle, 13 visor del robot A de CardMulti
  (`pose_wave`), 14 pecho/torso del robot B de CardMulti (`pose_cheer_mirror`); rects de
  10x10 px de canvas centrados en zonas solidas medidas sobre el composite y confirmados en
  las 3 baselines nuevas (fraccion 1.000 en los 3 tamanos).
- Tabla de probes (16; rect canvas 900x1900 centrado `[x,y,w,h]`, estado `gameoptions`;
  medianas y fracciones re-medidas en S1a/S3b sobre las 3 baselines actuales de
  `Docs/art/verify/gameoptions/capture/`):

| # | rect | objetivo | mediana RGB (1900/1600/1950) | rango RGB | fraccion (1900/1600/1950) |
|---|---|---|---|---|---|
| 1 | `[-348, 727, 24, 14]` | backdrop bg1 magenta sup-izq | (156,21,97)/(156,21,97)/(157,21,97) | `[[120, 195], [0, 60], [60, 135]]` | 1.000/0.938/1.000 |
| 2 | `[-340, 0, 20, 10]` | backdrop bg1 plum izq-medio | (44,15,35)/(45,15,35)/(44,15,36) | `[[25, 80], [5, 42], [18, 68]]` | 1.000/1.000/1.000 |
| 3 | `[40, -775, 20, 10]` | backdrop bg1 teal inferior | (25,187,171)/(23,185,171)/(27,183,169) | `[[0, 70], [145, 220], [140, 205]]` | 0.950/1.000/0.980 |
| 4 | `[350, 0, 24, 12]` | backdrop bg1 plum der-medio | (53,18,42)/(53,18,42)/(53,18,42) | `[[20, 85], [2, 45], [10, 72]]` | 1.000/1.000/1.000 |
| 5 | `[-300, 632, 30, 14]` | title placa ink | (27,15,17) | `[[8, 50], [3, 35], [3, 35]]` | 1.000/1.000/1.000 |
| 6 | `[-350, 692, 14, 10]` | title drip teal TL | (11,172,177) | `[[0, 95], [140, 220], [140, 225]]` | 1.000/1.000/1.000 |
| 7 | `[-350, 596, 16, 10]` | title drip naranja BL | (246,118,19) | `[[205, 255], [80, 155], [0, 65]]` | 1.000/1.000/1.000 |
| 8 | `[-352, 323, 24, 14]` | CardSingle body magenta | (209,26,82) | `[[175, 245], [0, 62], [50, 125]]` | 1.000/1.000/1.000 |
| 9 | `[4, 338, 10, 10]` | CardSingle robot visor (`pose_wave`) | (85,118,145) | `[[60, 110], [95, 145], [120, 170]]` | 1.000/1.000/1.000 |
| 10 | `[12, 285, 10, 10]` | CardSingle robot pecho/torso (`pose_wave`) | (143,169,190) | `[[115, 165], [140, 195], [165, 215]]` | 1.000/1.000/1.000 |
| 11 | `[-90, 96, 24, 12]` | Play single pill naranja | (235,99,8) | `[[205, 255], [70, 135], [0, 45]]` | 1.000/1.000/1.000 |
| 12 | `[-352, -197, 24, 14]` | CardMulti body plum | (72,48,75) | `[[52, 95], [32, 68], [54, 98]]` | 1.000/1.000/1.000 |
| 13 | `[-170, -178, 10, 10]` | CardMulti robot A visor (izq, `pose_wave`) | (85,118,145) | `[[60, 110], [95, 145], [120, 170]]` | 1.000/1.000/1.000 |
| 14 | `[175, -224, 10, 10]` | CardMulti robot B pecho/torso (der, `pose_cheer_mirror`) | (142,169,190) | `[[115, 165], [140, 195], [165, 215]]` | 1.000/1.000/1.000 |
| 15 | `[-90, -414, 24, 12]` | Play multi pill teal | (14,155,157) | `[[0, 55], [125, 190], [125, 190]]` | 1.000/1.000/1.000 |
| 16 | `[-12, -670, 14, 8]` | ButtonBack asta flecha bone | (227,213,206) | `[[185, 245], [175, 235], [170, 235]]` | 0.991/0.991/0.991 |

- Limitaciones y mapeo honesto (declaradas): (1) `Container` legacy (`859516042`) queda
  dormido (`m_IsActive 0`) con TODO su subarbol y referencias (`title.png`, `VS.png`,
  `Button_UI.png`, `group.png`, sprites de personajes, ScrollRect) — no se retira arte v1
  (preserva `mainmenu.md` y el ledger): los GUIDs legacy siguen en el YAML dentro del
  contenedor inactivo, por eso `forbidden_guids_in_scene` es `[]`. (2) La card "Play With
  Friends" (sin handler; online muerto) queda dormida en `Container`: no se renderiza ni se
  crea una card fantasma. (3) Copy mixto heredado en ingles/voseo ("Single Player",
  "Multiplayer local", "Play"); unico literal nuevo "SELECT MODE" (49pt regular blanco sobre
  placa ink). (4) Sin feedback de seleccion especial: los dos handlers existentes
  (`GameOptionMediator`) se conservan sin cambios (Single Player -> Tutorial/Matching segun
  `TutorialCompleted`; Multiplayer local -> PvPPowerUps). (5) Back pill sin SFX propio
  (`Hide()` toca `SfxPanelClose`). (6) Badge VS sin probe (rayo de cobertura irregular):
  cubierto por revision visual + negativos. (7) Backdrop = reinterpretacion `bg1` (misma
  familia que MainMenu; mas denso que el fondo legacy `BG.jpeg`); 0 CU. (8) En edit mode las
  cards muestran el chrome + los personajes RobotTest fijos (poses del rig, sin contenido
  dinamico) + TMP vivos: las baselines son backdrop + chrome + personajes + TMP. (9) Los
  probes 9/10/13/14 miden los personajes (visor / pecho); los negativos y la revision visual
  cubren el resto del cuerpo (brazos, piernas, badge VS).
- Prosa de referencia: `Docs/art/pipeline-ui-screens-v1.md`; evidencia de capturas en
  `Docs/art/verify/gameoptions/README.md` (P3) y wave `v55-verify`; presupuesto 0 CU
  (0/0/0), sin llamadas Layer.

```json
{
  "version": 1,
  "screen": "gameoptions",
  "art_dir": "GameOptions",
  "scene": "Assets/Scenes/MainMenu.unity",
  "reference": {
    "concept": "Docs/art/evidence/concepts/v53/gameoptions_concept_900x1900.png",
    "wave": "v53"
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
    "estimated_cu": 0,
    "cap_cu": 0,
    "spent_cu": 0
  },
  "pieces": [
    {
      "id": "ui_gameoptions_backdrop_01",
      "output": "Assets/Art/UI/GameOptions/ui_gameoptions_backdrop_01.png",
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
        "source": "composite",
        "inputs": [
          {
            "path": "Docs/art/ui/bg/bg1.jpg",
            "sha256": "238e61942785554e9ddd7aa1e5335788c4d33f206fea17d06ded2d624911339b"
          }
        ],
        "recipe": "reuse: byte-identical copy bg1.jpg (fondo aprobado de MainMenu, coherencia al llegar desde PLAY); fit cover 1088x1920 -> 1080x1920 crops 4px/side",
        "approved_piece": "Docs/art/ui/gameoptions/approved/ui_gameoptions_backdrop_01.jpg",
        "approved_sha256": "238e61942785554e9ddd7aa1e5335788c4d33f206fea17d06ded2d624911339b",
        "approval": {
          "state": "approved",
          "approved_by": "maintainer (auto-delegated)",
          "date": "2026-12-20",
          "review_url": "https://luisplata.github.io/MatchBall/v54/gameoptions_backdrop_preview.png"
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
      "id": "ui_gameoptions_title_01",
      "output": "Assets/Art/UI/GameOptions/ui_gameoptions_title_01.png",
      "px": [
        760,
        148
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
          "source": "Docs/art/ui/gameoptions/src/ui_gameoptions_title_01.svg",
          "viewBox": "0 0 760 148"
        },
        "raster": {
          "tool": "Google Chrome 159.0.8154.112 headless --screenshot (--default-background-color=00000000, --force-device-scale-factor=1)",
          "viewport": [
            1520,
            296
          ],
          "approved_px": [
            1520,
            296
          ],
          "scale": "2x"
        },
        "approved_piece": "Docs/art/ui/gameoptions/approved/ui_gameoptions_title_01@2x.png",
        "approved_sha256": "82159b3578f05c11bd346a9f8b12ebc4e8d883d9092367bf9ef034c3970e4a9c",
        "approval": {
          "state": "approved",
          "approved_by": "maintainer (auto-delegated)",
          "date": "2026-12-20",
          "review_url": "https://luisplata.github.io/MatchBall/v54/gameoptions_title_preview_2x.png"
        }
      },
      "build": {
        "op": "fit",
        "fit": "cover",
        "resample": "lanczos",
        "to": [
          760,
          148
        ]
      }
    },
    {
      "id": "ui_gameoptions_card_single_01",
      "output": "Assets/Art/UI/GameOptions/ui_gameoptions_card_single_01.png",
      "px": [
        820,
        480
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
            "path": "Docs/art/ui/gameoptions/approved/ui_gameoptions_card_single_01_base@2x.png",
            "sha256": "09333969329c65be059653dc753a3de7635891094e1ab636141bf9bb8f1733cd"
          },
          {
            "path": "Docs/art/characters/cliente_mb/mascota_recorte.png",
            "sha256": "f4ea88fc1f14c4df9b5501606867ec4df16c4eb26c79f5dcc9c1864b61d701ce"
          }
        ],
        "recipe": "card base (SVG sin medallon de bolas: card magenta + highlight + blobs) rasterizado con Chrome headless @2x 1640x960 + mascota del cliente MB (Docs/art/characters/cliente_mb/mascota_recorte.png, alpha-crop 1597x1939 de mascota_1986x1984.png) compuesto en build.op composite: base rect [0,0,820,480], mascota rect [328,108,165,200] (entre el label y el boton Play). Approved @2x = mismas capas a 2x (1640x960, mascota [656,216,330,400]). 0 CU",
        "raster": {
          "tool": "Google Chrome 159.0.8154.113 headless --screenshot (--default-background-color=00000000, --force-device-scale-factor=1)",
          "viewport": [
            1640,
            960
          ],
          "approved_px": [
            1640,
            960
          ],
          "scale": "2x"
        },
        "approved_piece": "Docs/art/ui/gameoptions/approved/ui_gameoptions_card_single_01@2x.png",
        "approved_sha256": "089791236a0ca0fe365248489e9c1ea55e12b868bdf86c4b046a093acb9b3556",
        "approval": {
          "state": "approved",
          "approved_by": "cliente (MB)",
          "date": "2026-12-28",
          "review_url": "https://luisplata.github.io/MatchBall/v69-cliente-mb/index.html"
        }
      },
      "build": {
        "op": "composite",
        "to": [
          820,
          480
        ],
        "layers": [
          {
            "path": "Docs/art/ui/gameoptions/approved/ui_gameoptions_card_single_01_base@2x.png",
            "rect": [
              0,
              0,
              820,
              480
            ]
          },
          {
            "path": "Docs/art/characters/cliente_mb/mascota_recorte.png",
            "rect": [
              328,
              108,
              165,
              200
            ]
          }
        ]
      }
    },
    {
      "id": "ui_gameoptions_card_multi_01",
      "output": "Assets/Art/UI/GameOptions/ui_gameoptions_card_multi_01.png",
      "px": [
        820,
        480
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
            "path": "Docs/art/ui/gameoptions/approved/ui_gameoptions_card_multi_01_base@2x.png",
            "sha256": "301c02fa9d0c7df4c38fbef7ba15ab14ed58cfbca3bfc6c6a7b9d05877678b17"
          },
          {
            "path": "Docs/art/characters/cliente_mb/mascota_recorte.png",
            "sha256": "f4ea88fc1f14c4df9b5501606867ec4df16c4eb26c79f5dcc9c1864b61d701ce"
          },
          {
            "path": "Docs/art/characters/cliente_mb/mascota_recorte_espejo.png",
            "sha256": "12d730eb1be5dc45c8369e36247c2ba770c1091dc6362ecf007756ee17a68a8f"
          }
        ],
        "recipe": "card base (SVG sin las 2 bolas, conserva liquidos teal y badge VS) rasterizado con Chrome headless @2x 1640x960 + dos mascotas del cliente MB compuestas en build.op composite: mascota_recorte.png rect [161,112,157,190] (izquierda) y mascota_recorte_espejo.png (espejo horizontal) rect [501,112,157,190] (derecha); badge VS en el centro. Approved @2x = mismas capas a 2x (1640x960, [322,224,314,380] y [1002,224,314,380]). 0 CU",
        "raster": {
          "tool": "Google Chrome 159.0.8154.113 headless --screenshot (--default-background-color=00000000, --force-device-scale-factor=1)",
          "viewport": [
            1640,
            960
          ],
          "approved_px": [
            1640,
            960
          ],
          "scale": "2x"
        },
        "approved_piece": "Docs/art/ui/gameoptions/approved/ui_gameoptions_card_multi_01@2x.png",
        "approved_sha256": "c4610e605ee1fda6ee99d0aa9cc986dabaf3adb7afdb7ac83a2acbbbec47128f",
        "approval": {
          "state": "approved",
          "approved_by": "cliente (MB)",
          "date": "2026-12-28",
          "review_url": "https://luisplata.github.io/MatchBall/v69-cliente-mb/index.html"
        }
      },
      "build": {
        "op": "composite",
        "to": [
          820,
          480
        ],
        "layers": [
          {
            "path": "Docs/art/ui/gameoptions/approved/ui_gameoptions_card_multi_01_base@2x.png",
            "rect": [
              0,
              0,
              820,
              480
            ]
          },
          {
            "path": "Docs/art/characters/cliente_mb/mascota_recorte.png",
            "rect": [
              161,
              112,
              157,
              190
            ]
          },
          {
            "path": "Docs/art/characters/cliente_mb/mascota_recorte_espejo.png",
            "rect": [
              501,
              112,
              157,
              190
            ]
          }
        ]
      }
    },
    {
      "id": "ui_gameoptions_btn_play_single_01",
      "output": "Assets/Art/UI/GameOptions/ui_gameoptions_btn_play_single_01.png",
      "px": [
        340,
        143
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
            "path": "Docs/art/ui/btn/norm/orange.png",
            "sha256": "dd631abdabb0b313cde55c32d81eab635e7c0560e8f98e32861514f2c973b169"
          }
        ],
        "recipe": "reuse: byte-identical copy norm/orange.png (boton glossy aprobado de MainMenu, 500x210); fit stretch 500x210 -> 340x143",
        "approved_piece": "Docs/art/ui/gameoptions/approved/ui_gameoptions_btn_play_single_01.png",
        "approved_sha256": "dd631abdabb0b313cde55c32d81eab635e7c0560e8f98e32861514f2c973b169",
        "approval": {
          "state": "approved",
          "approved_by": "maintainer (auto-delegated)",
          "date": "2026-12-20",
          "review_url": "https://luisplata.github.io/MatchBall/v54/gameoptions_btn_play_single_preview.png"
        }
      },
      "build": {
        "op": "fit",
        "fit": "stretch",
        "resample": "lanczos",
        "to": [
          340,
          143
        ]
      }
    },
    {
      "id": "ui_gameoptions_btn_play_multi_01",
      "output": "Assets/Art/UI/GameOptions/ui_gameoptions_btn_play_multi_01.png",
      "px": [
        340,
        143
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
            "path": "Docs/art/ui/btn/norm/teal.png",
            "sha256": "7671e3338bbbb77048d346e120ea8c3019707a7eb54d67d0b2a4f7f78aeec466"
          }
        ],
        "recipe": "reuse: byte-identical copy norm/teal.png (boton glossy aprobado de MainMenu, 500x210); fit stretch 500x210 -> 340x143",
        "approved_piece": "Docs/art/ui/gameoptions/approved/ui_gameoptions_btn_play_multi_01.png",
        "approved_sha256": "7671e3338bbbb77048d346e120ea8c3019707a7eb54d67d0b2a4f7f78aeec466",
        "approval": {
          "state": "approved",
          "approved_by": "maintainer (auto-delegated)",
          "date": "2026-12-20",
          "review_url": "https://luisplata.github.io/MatchBall/v54/gameoptions_btn_play_multi_preview.png"
        }
      },
      "build": {
        "op": "fit",
        "fit": "stretch",
        "resample": "lanczos",
        "to": [
          340,
          143
        ]
      }
    },
    {
      "id": "ui_gameoptions_btn_back_01",
      "output": "Assets/Art/UI/GameOptions/ui_gameoptions_btn_back_01.png",
      "px": [
        215,
        95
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
          "source": "Docs/art/ui/gameoptions/src/ui_gameoptions_btn_back_01.svg",
          "viewBox": "0 0 215 95"
        },
        "raster": {
          "tool": "Google Chrome 159.0.8154.112 headless --screenshot (--default-background-color=00000000, --force-device-scale-factor=1)",
          "viewport": [
            430,
            190
          ],
          "approved_px": [
            430,
            190
          ],
          "scale": "2x"
        },
        "approved_piece": "Docs/art/ui/gameoptions/approved/ui_gameoptions_btn_back_01@2x.png",
        "approved_sha256": "7949c70069f32292dc4ea84e2c7443de706f255ece928e94ddd8b4bfc7679501",
        "approval": {
          "state": "approved",
          "approved_by": "maintainer (auto-delegated)",
          "date": "2026-12-20",
          "review_url": "https://luisplata.github.io/MatchBall/v54/gameoptions_btn_back_preview_2x.png"
        }
      },
      "build": {
        "op": "fit",
        "fit": "cover",
        "resample": "lanczos",
        "to": [
          215,
          95
        ]
      }
    }
  ],
  "nodes": [
    {
      "piece": "ui_gameoptions_backdrop_01",
      "go": 2086000001,
      "path": "Canvas/GameOptions/Backdrop",
      "component": "Image",
      "file_id": 1145341977,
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
      "fitter": {
        "go": 2086000001,
        "component": 2086000003,
        "aspectMode": 4,
        "aspectRatio": 0.5625
      }
    },
    {
      "piece": "ui_gameoptions_title_01",
      "go": 2086000011,
      "path": "Canvas/GameOptions/TitlePlate",
      "component": "Image",
      "file_id": 2086000014,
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
          640
        ],
        "sizeDelta": [
          760,
          148
        ],
        "pivot": [
          0.5,
          0.5
        ]
      },
      "label": {
        "go": 2086000021,
        "component": 2086000024,
        "text": "SELECT MODE",
        "color": [
          1,
          1,
          1,
          1
        ],
        "fontSize": 49,
        "fontStyle": 0
      }
    },
    {
      "piece": "ui_gameoptions_card_single_01",
      "go": 2086000031,
      "path": "Canvas/GameOptions/CardSingle",
      "component": "Image",
      "file_id": 2086000034,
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
          255
        ],
        "sizeDelta": [
          820,
          480
        ],
        "pivot": [
          0.5,
          0.5
        ]
      },
      "label": {
        "go": 839437605,
        "component": 839437607,
        "text": "Single Player",
        "color": [
          1,
          1,
          1,
          1
        ],
        "fontSize": 43,
        "fontStyle": 0
      }
    },
    {
      "piece": "ui_gameoptions_card_multi_01",
      "go": 2086000041,
      "path": "Canvas/GameOptions/CardMulti",
      "component": "Image",
      "file_id": 2086000044,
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
          -255
        ],
        "sizeDelta": [
          820,
          480
        ],
        "pivot": [
          0.5,
          0.5
        ]
      },
      "label": {
        "go": 1298978048,
        "component": 1298978050,
        "text": "Multiplayer local",
        "color": [
          1,
          1,
          1,
          1
        ],
        "fontSize": 43,
        "fontStyle": 0
      }
    },
    {
      "piece": "ui_gameoptions_btn_play_single_01",
      "go": 697806330,
      "path": "Canvas/GameOptions/CardSingle/Button_Singleplayer",
      "component": "Image",
      "file_id": 697806333,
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
          -150
        ],
        "sizeDelta": [
          340,
          143
        ],
        "pivot": [
          0.5,
          0.5
        ]
      },
      "button": {
        "component": 697806332,
        "transition": 1,
        "targetGraphic": 697806333
      },
      "label": {
        "go": 1628394069,
        "component": 1628394071,
        "text": "Play",
        "color": [
          0.1019608,
          0.054902,
          0.0627451,
          1
        ],
        "fontSize": 46,
        "fontStyle": 0
      }
    },
    {
      "piece": "ui_gameoptions_btn_play_multi_01",
      "go": 554628199,
      "path": "Canvas/GameOptions/CardMulti/Button",
      "component": "Image",
      "file_id": 554628202,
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
          -150
        ],
        "sizeDelta": [
          340,
          143
        ],
        "pivot": [
          0.5,
          0.5
        ]
      },
      "button": {
        "component": 554628201,
        "transition": 1,
        "targetGraphic": 554628202
      },
      "label": {
        "go": 22362645,
        "component": 22362647,
        "text": "Play",
        "color": [
          0.1019608,
          0.054902,
          0.0627451,
          1
        ],
        "fontSize": 46,
        "fontStyle": 0
      }
    },
    {
      "piece": "ui_gameoptions_btn_back_01",
      "go": 2086000051,
      "path": "Canvas/GameOptions/ButtonBack",
      "component": "Image",
      "file_id": 2086000054,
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
          -670
        ],
        "sizeDelta": [
          215,
          95
        ],
        "pivot": [
          0.5,
          0.5
        ]
      },
      "button": {
        "component": 2086000055,
        "transition": 1,
        "targetGraphic": 2086000054
      }
    }
  ],
  "invariants": {
    "forbidden_guids_in_scene": [],
    "canvases": [
      {
        "go": 1765404667,
        "order": 0,
        "camera": 180168347,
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
      859516042
    ],
    "preserve_docs": [
      21545442,
      21545443,
      21545444,
      21545445,
      22362645,
      22362646,
      22362647,
      22362648,
      201602899,
      201602900,
      201602901,
      201602902,
      244477140,
      244477141,
      244477142,
      244477143,
      244477144,
      388016419,
      388016420,
      388016421,
      388016422,
      439878282,
      439878283,
      439878284,
      439878285,
      461380189,
      461380190,
      461380191,
      461380192,
      554628199,
      554628200,
      554628201,
      554628202,
      554628203,
      638442429,
      638442430,
      638442431,
      638442432,
      655738968,
      655738969,
      655738970,
      655738971,
      655738972,
      697806330,
      697806331,
      697806332,
      697806333,
      697806334,
      722012507,
      722012508,
      722012509,
      722012510,
      722012511,
      839437605,
      839437606,
      839437607,
      839437608,
      858675801,
      858675802,
      858675803,
      858675804,
      859516042,
      859516043,
      859516044,
      859516045,
      859516046,
      869773995,
      869773996,
      869773997,
      869773998,
      905111513,
      905111514,
      905111515,
      905111516,
      985724682,
      985724683,
      985724684,
      985724685,
      985724686,
      1145341975,
      1145341976,
      1145341977,
      1145341978,
      1145341979,
      1145341980,
      1222571569,
      1222571570,
      1222571571,
      1222571572,
      1298978048,
      1298978049,
      1298978050,
      1298978051,
      1321526075,
      1321526076,
      1321526077,
      1321526078,
      1329931455,
      1329931456,
      1349852147,
      1349852148,
      1349852149,
      1349852150,
      1360901108,
      1360901109,
      1360901110,
      1360901111,
      1455393622,
      1455393623,
      1455393624,
      1455393625,
      1626826903,
      1626826904,
      1626826905,
      1626826906,
      1628258735,
      1628258736,
      1628258737,
      1628258738,
      1628394069,
      1628394070,
      1628394071,
      1628394072,
      1706987626,
      1706987627,
      1706987628,
      1706987629,
      1706987630,
      1754586533,
      1754586534,
      1778677379,
      1778677380,
      1778677381,
      1778677382,
      1935787536,
      1935787537,
      1935787538,
      1935787539,
      1943892849,
      1943892850,
      1943892851,
      1943892852,
      2027398341,
      2027398342,
      2027398343,
      2027398344,
      2086000001,
      2086000002,
      2086000003,
      2086000011,
      2086000012,
      2086000013,
      2086000014,
      2086000021,
      2086000022,
      2086000023,
      2086000024,
      2086000031,
      2086000032,
      2086000033,
      2086000034,
      2086000041,
      2086000042,
      2086000043,
      2086000044,
      2086000051,
      2086000052,
      2086000053,
      2086000054,
      2086000055
    ],
    "expected_fields": {
      "1765404670": {
        "m_RenderMode": "1",
        "m_Camera": "{fileID: 180168347}",
        "m_PlaneDistance": "100",
        "m_SortingOrder": "0"
      },
      "1765404669": {
        "m_UiScaleMode": "1",
        "m_ReferenceResolution": "{x: 900, y: 1900}",
        "m_ScreenMatchMode": "0",
        "m_MatchWidthOrHeight": "0"
      },
      "1765404668": {
        "m_IgnoreReversedGraphics": "1",
        "m_BlockingObjects": "0"
      },
      "1145341976": {
        "m_AnchorMin": "{x: 0, y: 0}",
        "m_AnchorMax": "{x: 1, y: 1}",
        "m_AnchoredPosition": "{x: -2000, y: 0}",
        "m_SizeDelta": "{x: 0, y: 0}",
        "m_Pivot": "{x: 0.5, y: 0.5}",
        "m_Father": "{fileID: 1765404671}"
      },
      "2086000002": {
        "m_AnchorMin": "{x: 0, y: 0}",
        "m_AnchorMax": "{x: 1, y: 1}",
        "m_AnchoredPosition": "{x: 0, y: 0}",
        "m_SizeDelta": "{x: 0, y: 0}",
        "m_Pivot": "{x: 0.5, y: 0.5}"
      },
      "2086000003": {
        "m_AspectMode": "4",
        "m_AspectRatio": "0.5625"
      },
      "1145341977": {
        "m_GameObject": "{fileID: 2086000001}",
        "m_Sprite": "{fileID: 21300000, guid: de8e44ec966e2a97dd25ea31571e4ccc, type: 3}",
        "m_Type": "0",
        "m_PreserveAspect": "1",
        "m_RaycastTarget": "1"
      },
      "1145341978": {
        "m_GameObject": "{fileID: 2086000001}"
      },
      "2086000012": {
        "m_AnchorMin": "{x: 0.5, y: 0.5}",
        "m_AnchorMax": "{x: 0.5, y: 0.5}",
        "m_AnchoredPosition": "{x: 0, y: 640}",
        "m_SizeDelta": "{x: 760, y: 148}",
        "m_Pivot": "{x: 0.5, y: 0.5}"
      },
      "2086000014": {
        "m_RaycastTarget": "0",
        "m_Type": "0",
        "m_PreserveAspect": "1"
      },
      "2086000022": {
        "m_AnchorMin": "{x: 0.5, y: 0.5}",
        "m_AnchorMax": "{x: 0.5, y: 0.5}",
        "m_AnchoredPosition": "{x: 0, y: 0}",
        "m_SizeDelta": "{x: 640, y: 70}",
        "m_Pivot": "{x: 0.5, y: 0.5}"
      },
      "2086000024": {
        "m_text": "SELECT MODE",
        "m_fontSize": "49",
        "m_fontSizeBase": "49",
        "m_fontStyle": "0",
        "m_HorizontalAlignment": "2",
        "m_VerticalAlignment": "512",
        "m_RaycastTarget": "0",
        "m_fontColor": "{r: 1, g: 1, b: 1, a: 1}",
        "m_fontAsset": "{fileID: 11400000, guid: e8d387e46e6028b44be7d3f70cf99724, type: 2}",
        "m_sharedMaterial": "{fileID: 2606188074476775290, guid: e8d387e46e6028b44be7d3f70cf99724, type: 2}"
      },
      "2086000032": {
        "m_AnchorMin": "{x: 0.5, y: 0.5}",
        "m_AnchorMax": "{x: 0.5, y: 0.5}",
        "m_AnchoredPosition": "{x: 0, y: 255}",
        "m_SizeDelta": "{x: 820, y: 480}",
        "m_Pivot": "{x: 0.5, y: 0.5}"
      },
      "2086000034": {
        "m_RaycastTarget": "0",
        "m_Type": "0",
        "m_PreserveAspect": "1"
      },
      "2086000042": {
        "m_AnchorMin": "{x: 0.5, y: 0.5}",
        "m_AnchorMax": "{x: 0.5, y: 0.5}",
        "m_AnchoredPosition": "{x: 0, y: -255}",
        "m_SizeDelta": "{x: 820, y: 480}",
        "m_Pivot": "{x: 0.5, y: 0.5}"
      },
      "2086000044": {
        "m_RaycastTarget": "0",
        "m_Type": "0",
        "m_PreserveAspect": "1"
      },
      "2086000052": {
        "m_AnchorMin": "{x: 0.5, y: 0.5}",
        "m_AnchorMax": "{x: 0.5, y: 0.5}",
        "m_AnchoredPosition": "{x: 0, y: -670}",
        "m_SizeDelta": "{x: 215, y: 95}",
        "m_Pivot": "{x: 0.5, y: 0.5}"
      },
      "2086000054": {
        "m_RaycastTarget": "1",
        "m_Type": "0",
        "m_PreserveAspect": "1"
      },
      "2086000055": {
        "m_Transition": "1",
        "m_TargetGraphic": "{fileID: 2086000054}",
        "m_Interactable": "1"
      },
      "697806331": {
        "m_AnchorMin": "{x: 0.5, y: 0.5}",
        "m_AnchorMax": "{x: 0.5, y: 0.5}",
        "m_AnchoredPosition": "{x: 0, y: -150}",
        "m_SizeDelta": "{x: 340, y: 143}",
        "m_Pivot": "{x: 0.5, y: 0.5}"
      },
      "697806333": {
        "m_Sprite": "{fileID: 21300000, guid: ec2a80d161ef41f838ddc6f20ce48c6e, type: 3}",
        "m_Type": "0",
        "m_PreserveAspect": "1",
        "m_RaycastTarget": "1"
      },
      "697806332": {
        "m_Transition": "1",
        "m_TargetGraphic": "{fileID: 697806333}",
        "m_Interactable": "1"
      },
      "1628394070": {
        "m_AnchorMin": "{x: 0.5, y: 0.5}",
        "m_AnchorMax": "{x: 0.5, y: 0.5}",
        "m_AnchoredPosition": "{x: 0, y: 0}",
        "m_SizeDelta": "{x: 300, y: 80}",
        "m_Pivot": "{x: 0.5, y: 0.5}"
      },
      "1628394071": {
        "m_text": "Play",
        "m_fontSize": "46",
        "m_fontSizeBase": "46",
        "m_fontStyle": "0",
        "m_HorizontalAlignment": "2",
        "m_VerticalAlignment": "512",
        "m_RaycastTarget": "0",
        "m_fontColor": "{r: 0.1019608, g: 0.054902, b: 0.0627451, a: 1}",
        "m_fontAsset": "{fileID: 11400000, guid: e8d387e46e6028b44be7d3f70cf99724, type: 2}",
        "m_sharedMaterial": "{fileID: 2606188074476775290, guid: e8d387e46e6028b44be7d3f70cf99724, type: 2}"
      },
      "554628200": {
        "m_AnchorMin": "{x: 0.5, y: 0.5}",
        "m_AnchorMax": "{x: 0.5, y: 0.5}",
        "m_AnchoredPosition": "{x: 0, y: -150}",
        "m_SizeDelta": "{x: 340, y: 143}",
        "m_Pivot": "{x: 0.5, y: 0.5}"
      },
      "554628202": {
        "m_Sprite": "{fileID: 21300000, guid: 80fdee4abceecd4dea6b7530dc8f1e11, type: 3}",
        "m_Type": "0",
        "m_PreserveAspect": "1",
        "m_RaycastTarget": "1"
      },
      "554628201": {
        "m_Transition": "1",
        "m_TargetGraphic": "{fileID: 554628202}",
        "m_Interactable": "1"
      },
      "22362646": {
        "m_AnchorMin": "{x: 0.5, y: 0.5}",
        "m_AnchorMax": "{x: 0.5, y: 0.5}",
        "m_AnchoredPosition": "{x: 0, y: 0}",
        "m_SizeDelta": "{x: 300, y: 80}",
        "m_Pivot": "{x: 0.5, y: 0.5}"
      },
      "22362647": {
        "m_text": "Play",
        "m_fontSize": "46",
        "m_fontSizeBase": "46",
        "m_fontStyle": "0",
        "m_HorizontalAlignment": "2",
        "m_VerticalAlignment": "512",
        "m_RaycastTarget": "0",
        "m_fontColor": "{r: 0.1019608, g: 0.054902, b: 0.0627451, a: 1}",
        "m_fontAsset": "{fileID: 11400000, guid: e8d387e46e6028b44be7d3f70cf99724, type: 2}",
        "m_sharedMaterial": "{fileID: 2606188074476775290, guid: e8d387e46e6028b44be7d3f70cf99724, type: 2}"
      },
      "839437606": {
        "m_Father": "{fileID: 2086000032}",
        "m_AnchorMin": "{x: 0.5, y: 0.5}",
        "m_AnchorMax": "{x: 0.5, y: 0.5}",
        "m_AnchoredPosition": "{x: 0, y: 162}",
        "m_SizeDelta": "{x: 700, y: 66}",
        "m_Pivot": "{x: 0.5, y: 0.5}"
      },
      "839437607": {
        "m_text": "Single Player",
        "m_fontSize": "43",
        "m_fontSizeBase": "43",
        "m_fontStyle": "0",
        "m_HorizontalAlignment": "2",
        "m_VerticalAlignment": "512",
        "m_RaycastTarget": "0",
        "m_fontColor": "{r: 1, g: 1, b: 1, a: 1}",
        "m_fontAsset": "{fileID: 11400000, guid: e8d387e46e6028b44be7d3f70cf99724, type: 2}",
        "m_sharedMaterial": "{fileID: 2606188074476775290, guid: e8d387e46e6028b44be7d3f70cf99724, type: 2}"
      },
      "1298978049": {
        "m_Father": "{fileID: 2086000042}",
        "m_AnchorMin": "{x: 0.5, y: 0.5}",
        "m_AnchorMax": "{x: 0.5, y: 0.5}",
        "m_AnchoredPosition": "{x: 0, y: 162}",
        "m_SizeDelta": "{x: 700, y: 66}",
        "m_Pivot": "{x: 0.5, y: 0.5}"
      },
      "1298978050": {
        "m_text": "Multiplayer local",
        "m_fontSize": "43",
        "m_fontSizeBase": "43",
        "m_fontStyle": "0",
        "m_HorizontalAlignment": "2",
        "m_VerticalAlignment": "512",
        "m_RaycastTarget": "0",
        "m_fontColor": "{r: 1, g: 1, b: 1, a: 1}",
        "m_fontAsset": "{fileID: 11400000, guid: e8d387e46e6028b44be7d3f70cf99724, type: 2}",
        "m_sharedMaterial": "{fileID: 2606188074476775290, guid: e8d387e46e6028b44be7d3f70cf99724, type: 2}"
      },
      "1145341979": {
        "panel": "{fileID: 1145341975}"
      },
      "1145341980": {
        "playSinglePlayerButton": "{fileID: 697806332}",
        "playLocalPvPButton": "{fileID: 554628201}",
        "singlePlayerSceneIndex": "3"
      },
      "859516042": {
        "m_IsActive": "0"
      }
    }
  },
  "capture": {
    "fresh_dir": "Temp/screen-captures/gameoptions",
    "baseline_dir": "Docs/art/verify/gameoptions/capture",
    "sizes": [
      "900x1900",
      "900x1600",
      "900x1950"
    ],
    "diff": {
      "pixel_tolerance": 16,
      "bad_ratio_max": 0.005,
      "mean_abs_max": 2.0
    },
    "states": [
      {
        "id": "gameoptions",
        "show": [
          1765404667,
          1145341975
        ],
        "hide": [
          138677706,
          1667539686,
          686077421,
          98294573,
          2052526146,
          710130478,
          1448102724,
          1120369554,
          103128438,
          206345209,
          1075823798,
          988236329,
          328980549,
          526794096
        ],
        "place": [
          {
            "go": 1145341975,
            "rect_file_id": 1145341976,
            "anchoredPosition": [
              0,
              0
            ]
          }
        ]
      }
    ],
    "probes": [
      {
        "state": "gameoptions",
        "rect": [
          -348,
          727,
          24,
          14
        ],
        "rgb": [
          [
            120,
            195
          ],
          [
            0,
            60
          ],
          [
            60,
            135
          ]
        ],
        "min_fraction": 0.9,
        "why": "backdrop bg1 magenta sup-izq (fitter 0.5625; 1900/1600/1950): (156,21,97)/(156,21,97)/(157,21,97); fraccion 1.000/0.938/1.000 P1a movio el rect nominal [-408,755,16,10] (caia sobre swirls naranja/oscuros al reescalar el fitter en 1600/1950) a la meseta magenta del strip superior."
      },
      {
        "state": "gameoptions",
        "rect": [
          -340,
          0,
          20,
          10
        ],
        "rgb": [
          [
            25,
            80
          ],
          [
            5,
            42
          ],
          [
            18,
            68
          ]
        ],
        "min_fraction": 0.9,
        "why": "backdrop bg1 plum oscuro izq-medio (gap entre cards; bg1 real es plum alli): (44,15,35)/(45,15,35)/(44,15,36); fraccion 1.000/1.000/1.000 P1a movio el rect nominal [-436,-5,12,10] (en bg1 real esa zona es plum oscuro con un swirl teal al 1600, no slate-teal) a la meseta plum del gap."
      },
      {
        "state": "gameoptions",
        "rect": [
          40,
          -775,
          20,
          10
        ],
        "rgb": [
          [
            0,
            70
          ],
          [
            145,
            220
          ],
          [
            140,
            205
          ]
        ],
        "min_fraction": 0.9,
        "why": "backdrop bg1 teal inferior (blob teal solido; 1900/1600/1950): (25,187,171)/(23,185,171)/(27,183,169); fraccion 0.950/1.000/0.980 P1a movio el rect nominal [-436,-305,12,10] (zona de swirls cambiantes con el fitter) al blob teal solido inferior."
      },
      {
        "state": "gameoptions",
        "rect": [
          350,
          0,
          24,
          12
        ],
        "rgb": [
          [
            20,
            85
          ],
          [
            2,
            45
          ],
          [
            10,
            72
          ]
        ],
        "min_fraction": 0.9,
        "why": "backdrop bg1 plum oscuro der-medio (gap entre cards, lado derecho): (53,18,42)/(53,18,42)/(53,18,42); fraccion 1.000/1.000/1.000 P1a movio el rect nominal [422,-5,12,10] (swirls oscuros) a la meseta plum del borde derecho [432,-23,24,14]; P3 lo corrio a [350,0,24,12] a 1600 (sim 0.914 pero captura real 0.839 por el filtrado bilineal de Unity en el borde del swirl)."
      },
      {
        "state": "gameoptions",
        "rect": [
          -300,
          632,
          30,
          14
        ],
        "rgb": [
          [
            8,
            50
          ],
          [
            3,
            35
          ],
          [
            3,
            35
          ]
        ],
        "min_fraction": 0.9,
        "why": "title placa ink #1B0F11: mediana (27,15,17); fraccion 1.000"
      },
      {
        "state": "gameoptions",
        "rect": [
          -350,
          692,
          14,
          10
        ],
        "rgb": [
          [
            0,
            95
          ],
          [
            140,
            220
          ],
          [
            140,
            225
          ]
        ],
        "min_fraction": 0.9,
        "why": "title drip teal TL #0FB0B8->#05A5A5: mediana (11,172,177); fraccion 1.000"
      },
      {
        "state": "gameoptions",
        "rect": [
          -350,
          596,
          16,
          10
        ],
        "rgb": [
          [
            205,
            255
          ],
          [
            80,
            155
          ],
          [
            0,
            65
          ]
        ],
        "min_fraction": 0.9,
        "why": "title drip naranja BL #F67613: mediana (246,118,19); fraccion 1.000"
      },
      {
        "state": "gameoptions",
        "rect": [
          -352,
          323,
          24,
          14
        ],
        "rgb": [
          [
            175,
            245
          ],
          [
            0,
            62
          ],
          [
            50,
            125
          ]
        ],
        "min_fraction": 0.9,
        "why": "CardSingle body magenta #DC2C5C->#CE1650: mediana (209,26,82); fraccion 1.000"
      },
      {
        "state": "gameoptions",
        "rect": [
          -14,
          348,
          14,
          10
        ],
        "rgb": [
          [
            15,
            60
          ],
          [
            160,
            210
          ],
          [
            170,
            215
          ]
        ],
        "min_fraction": 0.9,
        "why": "client MB mascot cyan head on CardSingle (Single Player) in gameoptions state"
      },
      {
        "state": "gameoptions",
        "rect": [
          17,
          256,
          12,
          8
        ],
        "rgb": [
          [
            95,
            150
          ],
          [
            188,
            235
          ],
          [
            190,
            235
          ]
        ],
        "min_fraction": 0.9,
        "why": "client MB mascot light-cyan belly on CardSingle (Single Player) in gameoptions state"
      },
      {
        "state": "gameoptions",
        "rect": [
          -90,
          96,
          24,
          12
        ],
        "rgb": [
          [
            205,
            255
          ],
          [
            70,
            135
          ],
          [
            0,
            45
          ]
        ],
        "min_fraction": 0.9,
        "why": "Play single pill naranja (norm/orange.png 500x210 -> 340x143 caja 68..92,75..87): mediana (235,99,8); fraccion 1.000"
      },
      {
        "state": "gameoptions",
        "rect": [
          -352,
          -197,
          24,
          14
        ],
        "rgb": [
          [
            52,
            95
          ],
          [
            32,
            68
          ],
          [
            54,
            98
          ]
        ],
        "min_fraction": 0.9,
        "why": "CardMulti body plum #5A3B5B->#432D46: mediana (72,48,75); fraccion 1.000"
      },
      {
        "state": "gameoptions",
        "rect": [
          -176,
          -180,
          14,
          10
        ],
        "rgb": [
          [
            15,
            60
          ],
          [
            160,
            210
          ],
          [
            170,
            215
          ]
        ],
        "min_fraction": 0.9,
        "why": "client MB mascot A (left, cyan head) on CardMulti (Multiplayer local) in gameoptions state"
      },
      {
        "state": "gameoptions",
        "rect": [
          114,
          -122,
          14,
          10
        ],
        "rgb": [
          [
            55,
            110
          ],
          [
            25,
            75
          ],
          [
            55,
            110
          ]
        ],
        "min_fraction": 0.9,
        "why": "client MB mascot B (right, purple hoodie) on CardMulti (Multiplayer local) in gameoptions state"
      },
      {
        "state": "gameoptions",
        "rect": [
          -90,
          -414,
          24,
          12
        ],
        "rgb": [
          [
            0,
            55
          ],
          [
            125,
            190
          ],
          [
            125,
            190
          ]
        ],
        "min_fraction": 0.9,
        "why": "Play multi pill teal (norm/teal.png 500x210 -> 340x143 caja 68..92,75..87): mediana (14,155,157); fraccion 1.000"
      },
      {
        "state": "gameoptions",
        "rect": [
          -12,
          -670,
          14,
          8
        ],
        "rgb": [
          [
            185,
            245
          ],
          [
            175,
            235
          ],
          [
            170,
            235
          ]
        ],
        "min_fraction": 0.9,
        "why": "ButtonBack asta de flecha bone #E2D4CE (local x92.5..106.5 y43.5..51.5): mediana (227,213,206); fraccion 0.991 P1a movio el rect 5u arriba a y=-670 (nominal [-12,-675,14,8] invadia la sombra #045F66 bajo el asta: ~0.55)."
      }
    ]
  }
}
```
