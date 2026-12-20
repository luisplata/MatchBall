# Contrato de pantalla: Store (Screen Kit v1.2)

Pantalla **Store** (`Assets/Scenes/MainMenu.unity`, panel `Canvas/Store` GO `526794096` / RT
`526794097`, offscreen en `x=-2000` en disco, fijado por `mainmenu.md`) reestilizada segun el
concepto aprobado `Docs/art/evidence/concepts/v15/store.jpg` (562x1000, sha256
`9b73c1ed14a8d9d955dba67229db42e1c46bb5bd1f26e831be33d18161fe2ed9`; pagina plana text-free:
placa de titulo ink con drips teal/naranja y barra bone, 2 tabs decorativos —1 activo teal + 1
inactivo plum—, rejilla de cards 3x2 y back pill teal). El contrato es este documento: prosa
para humanos + un unico bloque cercado json (abajo) que `build_screen.py` consume y que
`check_screen.py` valida (v1.2: `show`/`hide` de cualquier GO + `place` en memoria). El formato
y las reglas viven en `Docs/art/pipeline-ui-screens-v1.md`.

## Que cubre

- Escena: `Assets/Scenes/MainMenu.unity`. Canvas raiz `1765404667` (Canvas `1765404670`
  ScreenSpaceCamera, camara `180168347`, plane 100, sorting order 0; CanvasScaler `1765404669`
  `900x1900` match 0; GraphicRaycaster `1765404668`). `art_dir: "Store"` -> assets en
  `Assets/Art/UI/Store/`. 4 piezas: 1 backdrop composite **0 CU** (copia byte-identica de
  `Docs/art/ui/bg/bg1.jpg`, fondo aprobado de MainMenu) + 3 SVG rasterizados @2x con Chrome
  headless (title 705x138, tabs 652x93, back pill 215x95). 4 nodos, 0 cambios de C# runtime, 0
  archivos del kit. **Sin P0**: se consume el Screen Kit v1.2 tal cual (selftest_screen_kit
  39/39).
- Mapeo concepto -> runtime (escala `s = 900/562 = 1.6014235`, `x=(px-281)*s`, `y=(500-py)*s`):
  placa de titulo -> `TitlePlate` 705x138 en `(0,643)` (canvas `(lx-352.5, 712-ly)`); tabs ->
  `Tabs` 652x93 en `(0,465)` (canvas `(lx-326, 511.5-ly)`), una sola pieza con contenedor ink,
  tab activo teal glossy con barra bone y tab inactivo plum con pill oscura; back pill ->
  `ButtonBack` 215x95 en `(0,-647)` (canvas `(lx-107.5, -599.5-ly)`); backdrop -> Image
  existente `526794098` (mas su CanvasRenderer `526794099`) reparentada a un GO hijo nuevo
  `Backdrop` `2085000041` (RT `2085000042` stretch, CR `2085000043`) con
  `AspectRatioFitter` `2085000031` `EnvelopeParent 0.5625` en ese hijo (ver "Backdrop en
  escena": el fitter NO puede ir en el GO `Store`).
- Tabla de piezas (GUID = md5 `darkvoid.screenkit/v1:store:<id>`):

| Pieza | px entrega | @2x / approved | GUID | sha256 approved | review_url |
|---|---|---|---|---|---|
| `ui_store_backdrop_01` | 1080x1920 opaco | `approved/ui_store_backdrop_01.jpg` (copia de bg1.jpg) | `5c1f9963-b895-de67-2225-f8e72b7ffe96` | `238e61942785554e9ddd7aa1e5335788c4d33f206fea17d06ded2d624911339b` | `https://luisplata.github.io/MatchBall/v30/index.html` |
| `ui_store_title_01` | 705x138 cutout | `approved/ui_store_title_01@2x.png` 1410x276 | `d8fe6fdb-3244-fb97-96cc-085015e619c7` | `f4b33df7847fd805646eb9399d59baafa2d77f1a2e36592e64534670d3c9c2cc` | `https://luisplata.github.io/MatchBall/v30/store_title_preview_2x.png` |
| `ui_store_tabs_01` | 652x93 cutout | `approved/ui_store_tabs_01@2x.png` 1304x186 | `c78acbb4-d367-5aab-8296-e10f7c650b73` | `6a29cf660315e46f8024faf67399aabee88ed7416705fc6be9fc84dd9aec8291` | `https://luisplata.github.io/MatchBall/v30/store_tabs_preview_2x.png` |
| `ui_store_btn_back_01` | 215x95 cutout | `approved/ui_store_btn_back_01@2x.png` 430x190 | `0132142c-eb33-60a0-d629-a41beebfed68` | `55125b406e9a94abc1d96f173aca6748f07f754a81d2645f549c6dae81ff92a0` | `https://luisplata.github.io/MatchBall/v30/store_btn_back_preview_2x.png` |

- Backdrop `ui_store_backdrop_01`: **composite reuse** 0 CU — copia byte-identica de
  `Docs/art/ui/bg/bg1.jpg` (1088x1920, sha256
  `238e61942785554e9ddd7aa1e5335788c4d33f206fea17d06ded2d624911339b`) en
  `Docs/art/ui/store/approved/ui_store_backdrop_01.jpg`; receta `fit cover lanczos`
  1088x1920 -> 1080x1920 (recorta 4 px por lado). Reinterpretacion declarada: `bg1` tiene
  swirls mas densos que `store.jpg` pero es la misma paleta/familia que MainMenu (coherencia de
  producto). Sin candidatos ni corridas Layer (0 CU; acumulado del ciclo 13.6/120).
- Fuentes SVG en `Docs/art/ui/store/src/` (`ui_store_title_01.svg` viewBox 705x138,
  `ui_store_tabs_01.svg` 652x93, `ui_store_btn_back_01.svg` 215x95): sin elementos `<text>` ni
  `<image>`, todo paths/rects/elipses/gradientes/clips. Paleta: ink `#1B0F11`/`#1B0F0F`,
  bone `#C7BCBA` (highlight `#DAD3D1`/`#DCD2D0`, sombra `#AFA3A1`), teal `#0FB0B8`/`#05A5A5`,
  activo `#17B6BE`->`#05A5A5`->`#03949C` (highlight `#6FD3D3`), pill `#09A1A6`/`#18BCC4`/`#05777C`
  (gloss `#7ADBDB`, burbujas `#B6ECEC`, sombra base `#046E74`, flecha bone `#E2D4CE` con sombra
  `#045F66`), plum `#311B32` (rim `#4A2C4C`, pill `#251329`), naranja `#F67613`/`#F58A2B`
  (highlight `#FFB37A`), contorno ink 5u en drips y 6u en tab activo. Rasters @2x con Google
  Chrome 159.0.8154.112 headless (`--default-background-color=00000000`,
  `--force-device-scale-factor=1`): RGBA8, tamano exacto 2x, 4 esquinas alpha 0, bbox opaco
  80.1%/92.2%/84.0% del canvas (>= 20%).
- Aprobacion: `maintainer (auto-delegated)`, fecha **2026-12-19**, `state = approved` en cada
  pieza; pagina de revision v30 (`https://luisplata.github.io/MatchBall/v30/index.html`).
- Escena (parche P2a): 16 docs nuevos: `2085000001-004` GO/RT/CanvasRenderer/Image
  `TitlePlate` hijo de Store RT `526794097`; `2085000011-014` `Tabs`; `2085000021-025`
  `ButtonBack` (GO/RT/CR/Image/Button); `2085000041-042` GO/RT `Backdrop` (hijo de Store RT,
  primer hijo) y `2085000031` `AspectRatioFitter` en GO `Backdrop` `2085000041` (agregado a su
  `m_Component`). El hijo `Backdrop` reusa el CanvasRenderer `526794099` e Image `526794098`
  existentes (reparentados; un unico CanvasRenderer por Graphic, corregido en P3 tras aviso de
  Unity "Backdrop does not reference component CanvasRenderer"). Ediciones: Canvas RT `1765404671` mueve `{fileID: 526794097}` al final de
  `m_Children` (Store pasa a dibujarse ultimo; con backdrop opaco tapa el menu y los botones);
  RT `526794097` `m_Children: [2085000042, 493957809, 2085000002, 2085000012, 2085000022]` y
  `m_AnchoredPosition {x: -2000, y: 0}` **intacta en disco**; GO `Store` `526794096`
  `m_Component` queda `[526794097, 526794100, 526794102, 526794103]` (Image `526794098` y
  CanvasRenderer `526794099` pasan al GO `2085000041`, cuyo `m_Component` es `[2085000042,
  526794099, 526794098, 2085000031]`); Image `526794098` `m_GameObject
  {fileID: 2085000041}`, `m_Sprite` = `ui_store_backdrop_01` (guid `5c1f9963...`),
  `m_PreserveAspect 1` (m_Color blanco, m_Type 0, raycast 1); CanvasRenderer `526794099`
  `m_GameObject {fileID: 2085000041}`; `PanelFloatingUiRules` `526794102` `closeButton` ->
  `[108417845, 1295401742, 2085000025]` (panel y showButton `[244726872]` intactos); ScrollView
  re-autorado (ver abajo); Image `493957811` del velo oscuro legacy -> `m_Enabled 0`. No se
  tocan `526794100`, `526794103`, ScrollRect `493957810`, ContentSizeFitter `1426636416`,
  Content RT `1426636414`, Viewport Mask `317781696`/Image `317781697`, scrollbars ni ningun
  otro doc. **Desviacion P2a respecto del design AD-4**: el `AspectRatioFitter` va en el hijo
  `Backdrop`, no en el GO `Store`; en Unity `EnvelopeParent` fuerza `anchoredPosition = (0,0)`
  del RT que lo lleva: al abrir la escena con el fitter en `Store` el RT `526794097` saltaba de
  `-2000` a `(0,0)` en edit mode (rompia la captura `menu`, que pasaria a mostrar Store encima
  del menu, y pelearía con `Hide()`); mismo precedente que `configuracion` AD-3.
- Nodos (4):

| # | Pieza | GO | Path | Image | Rect (pos / size) | Extra |
|---|---|---|---|---|---|---|
| N1 | `ui_store_backdrop_01` | `2085000041` | `Canvas/Store/Backdrop` | `526794098` | `(0,0)` stretch `0..1` sizeDelta `0` | preserveAspect 1; fitter `2085000031` en GO `2085000041` (EnvelopeParent 4, ratio 0.5625) |
| N2 | `ui_store_title_01` | `2085000001` | `Canvas/Store/TitlePlate` | `2085000004` | `(0,643)` 705x138, .5/.5 | raycast 0, preserveAspect 1 |
| N3 | `ui_store_tabs_01` | `2085000011` | `Canvas/Store/Tabs` | `2085000014` | `(0,465)` 652x93, .5/.5 | raycast 0, preserveAspect 1 |
| N4 | `ui_store_btn_back_01` | `2085000021` | `Canvas/Store/ButtonBack` | `2085000024` | `(0,-647)` 215x95, .5/.5 | raycast 1; Button `2085000025` transition 1 targetGraphic `2085000024` onClick vacio |

- Backdrop en escena (AD-4, corregido en apply): el `AspectRatioFitter` `2085000031` va en el
  GO hijo `Backdrop` `2085000041` (RT `2085000042` stretch `0..1` sobre Store RT, Image
  `526794098` reparentada + CR `526794099`), **no** en el GO `Store` `526794096`: en Unity
  `AspectRatioFitter` con `EnvelopeParent/FitInParent` ejecuta `UpdateRect` en edit mode
  (`ExecuteAlways`) y fuerza `anchoredPosition = (0,0)` y anchors `0..1` del RT que lo lleva;
  puesto en `Store` arrastraba `526794097` de `(-2000,0)` a `(0,0)` en memoria al abrir la
  escena (verificado con MCP: `store.pos=(0,0)`; la captura `menu` habria mostrado Store sobre
  el menu). Con el host hijo el RT `526794097` conserva `{x: -2000, y: 0}` en disco y en
  memoria; el hijo `Backdrop` mide 900x1900 (stretch al RT de Store, relativo a su padre) y el
  fitter lo dimensiona a 1068.75x1900 / 900x1600 / 1096.875x1950 a 900x1900/1600/1950; la Image
  (preserveAspect 1) dibuja el sprite full-bleed cuando Store se coloca en `(0,0)` (estado
  `store` o `Show()`). En la captura `menu` de MainMenu el GO `Store` sigue en `x=-2000`: centro
  en `-2000`, borde derecho `-2000 + 534.375 = -1465.6` (fuera de `[-450,450]`), no aparece; los
  hijos con ancla .5/.5 (Title/Tabs/ButtonBack) se mueven con el RT. `mainmenu.md` queda **sin
  diff**.
- Cierre sin C# (AD-6): `ButtonBack` (`2085000025`) se agrega al array `closeButton` de
  `PanelFloatingUiRules` `526794102` (junto a Home `108417845` inactivo y Ballpass `1295401742`);
  `Hide()` hace tween de `localPosition` a `(-2000,0,0)` y toca `SfxPanelClose` (el nuevo boton
  no tiene `SfxControllerClick` propio). SHOP `244726872` sigue en `showButton` -> `Show()`.
  `m_OnClick` de `2085000025` va vacio (el listener lo agrega `Start()`), `m_Transition 1`
  ColorTint sobre la Image `2085000024`. La flecha del back pill apunta a la derecha como el
  concepto aunque la accion es cerrar/volver (mapeo declarado).
- ScrollView re-autorado (AD-7; legacy roto: Viewport 0x0, grid 2 cols 300x400 spacing y 0):
  `Scroll View` RT `493957809` -> .5/.5, pos `(0,-50.4)`, size `740x765`; `Viewport` RT
  `317781695` -> stretch `0..1` pos `(0,0)` size `(0,0)` pivot .5/.5; `Content` RT `1426636414`
  sin cambio de forma (top-stretch, pivot (0,1)) + ContentSizeFitter `1426636416` vertical fit
  1; `GridLayoutGroup` `1426636415` -> padding 0/0/0/0, childAlignment 1 (UpperCenter),
  startCorner 0, startAxis 0 (horizontal, orden fila por fila: ICE, JOKER, LEAD en fila 1;
  RAY en fila 2), cellSize `219.4x368`, spacing `25.6x28.8`, constraint 1,
  count 3 (3*219.4 + 2*25.6 = 709.4 = ancho de la rejilla del concepto). Refs de ScrollRect
  (`m_Content 1426636414`, `m_Viewport 317781695`, scrollbars) y de StoreMediator
  (`storeItemsParent 1426636414`, `storeItem` prefab, `imagesFactory 526794103`) intactas.
  Image `493957811` (velo oscuro) `m_Enabled 0`; el drag del ScrollRect sigue via la Image
  `317781697` del Viewport (raycast 1). Scrollbars legacy 0x0 se conservan (invisibles;
  limitacion). Los 4 items reales de `EconomyLocal` (ICE, JOKER, LEAD, RAY; 100 GOLD c/u) se
  instancian 3 en fila 1 (x=125/370/615, y=-184) + 1 en fila 2 (x=125, y=-581); **limitacion
  de Unity**: `GridLayoutGroup` con `childAlignment UpperCenter` centra la grilla completa, no
  cada fila, asi que la card unica de la fila 2 queda en la columna 1 (izquierda), no centrada;
  centrarla exige C# fuera de alcance. `m_StartAxis 0` (fix P3 respecto del design AD-7 que
  puso 1): con `startAxis 1` (vertical) Unity llena por columnas (en la prueba Play: ICE y
  JOKER en columna 1; LEAD/RAY en fila 1), rompiendo el orden de lectura; con 0 el orden es
  fila por fila (ICE, JOKER, LEAD / RAY). Con mas items el scroll vertical funciona.
- Invariantes: `forbidden_guids_in_scene: []` (Card/StoreExample nunca estuvieron en la escena;
  `BG.jpeg` sigue usada por docs legacy fuera de este contrato y por el resto de la escena -> no
  se prohibe); `preserve_docs` (60): los 44 docs existentes del subarbol Store/ScrollView con
  sus owners + los 16 nuevos (incluidos Image `526794098`/CR `526794099`, ahora con owner GO
  `2085000041` que los lista en `m_Component`); `expected_fields`: `526794097` (anchor 0..1,
  pos -2000,0, sizeDelta 0, pivot .5), `526794098` raycast 1/preserveAspect 1/m_GameObject
  2085000041, `526794099` m_GameObject 2085000041, `2085000041` m_Name Backdrop/activo,
  `2085000042` stretch `0..1` en `(0,0)` sizeDelta 0 pivot .5, `2085000004/014` raycast 0/
  type 0, `2085000024` raycast 1/type 0, `526794102.panel 526794096`, refs de StoreMediator
  `526794100` (prefab 96288531671a... + `storeItemsParent 1426636414` + `imagesFactory
  526794103`), 4 sprites BOLAS* de `526794103`, fitter `2085000031` (mode 4/ratio 0.5625 en
  GO `2085000041`), Button `2085000025` (transition 1/targetGraphic 2085000024/interactable 1), rects de
  `493957809`/`317781695`/`1426636414`/`1426636416`/`1426636415`, `493957811.m_Enabled 0` y
  Canvas/CanvasScaler/GraphicRaycaster. `closeButton` y `m_Padding` son multilinea -> se
  verifican por grep + probe edit-mode. `canvases`: Canvas raiz ScreenSpaceCamera 900x1900
  match 0; `tap_sfx_markers: []` (el SfxControllerClickDown `493957813` legacy del ScrollView no
  es `UiTapSfxMarker`); `inactive_gos: []` (ningun GO desactivado; el velo se apaga por
  `m_Enabled 0` de la Image).
- Captura (kit v1.2): estado unico `store` en `MainMenu.unity`:
  `show [1765404667, 526794096]`, `hide` de los 14 GOs activos del menu que quedarian bajo el
  panel (`BG 138677706`, `Image 1667539686`, `Button_Play 686077421`, `Title 98294573`,
  `GameOptions 1145341975`, `Menu 2052526146`, `Profile 710130478`, `Instruccions 1448102724`,
  `Configuration 1120369554`, `AudioSettings 103128438`, `LanguageSettings 206345209`,
  `NameSettings 1075823798`, `Profile 988236329`, `Heroes 328980549`; `filter 587598624` ya
  inactivo; roots no-Canvas no se tocan) y
  `place [{go: 526794096, rect_file_id: 526794097, anchoredPosition: [0,0]}]` (corrimiento real
  -2000 -> 0 en memoria; el kit restaura `anchoredPosition` y `activeSelf` en `finally` y
  recarga la escena de disco). 3 baselines `store_900x{1900,1600,1950}.png` en
  `Docs/art/verify/store/capture/`; frescas en `Temp/screen-captures/store/`; diff
  `pixel_tolerance 16`, `bad_ratio_max 0.005`, `mean_abs_max 2.0`; 16 probes de chrome
  `min_fraction 0.9` (medidos en P1a sobre los rasters @2x y bg1 simulando los 3 tamanos, con
  fitter 0.5625 y crop 4 px). Ajustes P1a con why: probe 3 (rect a blob naranja solido
  der-abajo), probe 4 (rect a blob teal solido inferior), probe 15 (rect 10u a la izquierda
  sobre el asta de la flecha); el resto conserva rect/rangos nominales del design.
- Tabla de probes (16; rect canvas 900x1900 centrado `[x,y,w,h]`, estado `store`):

| # | rect | objetivo | mediana rgb (1900/1600/1950) | rango RGB |
|---|---|---|---|---|
| 1 | `[0, -430, 40, 16]` | backdrop plum centro | (52,18,42)/(47,15,36)/(53,18,42) | `[[30, 85], [8, 45], [20, 72]]` |
| 2 | `[-300, -420, 30, 16]` | backdrop magenta izq | (254,2,123)/(255,1,123)/(255,3,124) | `[[210, 255], [0, 45], [80, 170]]` |
| 3 | `[330, -690, 12, 8]` | backdrop naranja der-abajo | (254,76,6)/(254,77,6)/(255,77,5) | `[[205, 255], [40, 125], [0, 70]]` |
| 4 | `[40, -780, 12, 8]` | backdrop teal inferior | (25,188,173)/(24,186,171)/(26,184,169) | `[[0, 85], [130, 235], [115, 215]]` |
| 5 | `[-187, 614, 30, 12]` | title placa ink | (27,15,17) | `[[10, 50], [3, 35], [5, 35]]` |
| 6 | `[-37, 646, 36, 10]` | title barra bone | (199,188,186) | `[[168, 225], [158, 215], [155, 215]]` |
| 7 | `[-296, 662, 12, 8]` | title drip teal | (6,166,168) | `[[0, 80], [140, 215], [140, 215]]` |
| 8 | `[-292, 594, 18, 10]` | title drip naranja | (246,118,19) | `[[205, 255], [80, 155], [0, 65]]` |
| 9 | `[-236, 506, 40, 6]` | tabs contenedor ink + velo | (40,28,28) | `[[8, 50], [3, 35], [3, 35]]` |
| 10 | `[-276, 465, 30, 12]` | tabs activo teal | (5,165,165) | `[[0, 90], [130, 215], [140, 215]]` |
| 11 | `[-161, 465, 40, 8]` | tabs barra bone | (199,188,186) | `[[168, 225], [158, 215], [155, 215]]` |
| 12 | `[64, 465, 14, 10]` | tabs pill interior plum | (37,19,41) | `[[20, 70], [8, 45], [22, 80]]` |
| 13 | `[-74, -650, 12, 10]` | back pill cuerpo teal | (9,161,166) | `[[0, 85], [120, 200], [125, 205]]` |
| 14 | `[2, -613, 30, 6]` | back pill gloss | (122,219,219) | `[[60, 165], [170, 245], [170, 245]]` |
| 15 | `[10, -647, 10, 7]` | back pill flecha bone | (226,212,206) | `[[185, 245], [175, 235], [170, 235]]` |
| 16 | `[2, -678, 14, 6]` | back pill sombra base | (4,110,116) | `[[0, 45], [70, 140], [75, 145]]` |

- Limitaciones y mapeo honesto (declaradas): (1) **4 items reales**, no 6: `EconomyLocal`
  devuelve 4 `PurchaseOption` (ICE, JOKER, LEAD, RAY; `100 GOLD` c/u) -> rejilla 3+1 con fila 2
  centrada; no se inventan cards ni estados lock/owned. (2) Iconos = sprites compartidos
  `BOLAS*` de `ImagesFactory` `526794103` (no monedas/gemas del concepto). (3) La card del
  prefab `Assets/Prefabs/Store/StoreElement.prefab` se restila con sprites built-in de Unity
  (`UISprite` 10907 sliced, `Knob` 10913) + tintes de paleta + TMP vivos: no hay pieza de
  contrato para el prefab porque `screen_contract._check_nodes` exige que toda pieza tenga nodo
  en el YAML de la escena y el prefab no esta en `MainMenu.unity`; card plana sin splatter.
  (4) `howMuchPerBuy` queda vacio en runtime: `StoreItemMapper` exige `Reward.type ==
  "powerup"` y `EconomyLocal` usa `"POWERUP_*"` (comportamiento pre-existente, fuera de
  alcance). (5) Tabs decorativos: no hay logica de filtro en C#. (6) En edit-mode `Content`
  esta vacio (las cards se instancian en `StoreMediator.Start` en Play): las baselines muestran
  chrome + backdrop, sin cards ni textos; el layout 3 cols se verifica por valores de
  componente + smoke Play. (7) Scrollbars legacy 0x0 conservados. (8) Sin SFX propio en el back
  pill (`Hide()` toca `SfxPanelClose`). (9) `BUY` es un TMP literal anadido a la card; precio y
  cantidad son TMP vivos.
- Prosa de referencia: `Docs/art/pipeline-ui-screens-v1.md`; evidencia de capturas en
  `Docs/art/verify/store/README.md` (P3) y wave `v31-verify`; presupuesto 0 CU (0/0/0).

```json
{
  "version": 1,
  "screen": "store",
  "art_dir": "Store",
  "scene": "Assets/Scenes/MainMenu.unity",
  "reference": {
    "concept": "Docs/art/evidence/concepts/v15/store.jpg",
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
    "estimated_cu": 0,
    "cap_cu": 0,
    "spent_cu": 0
  },
  "pieces": [
    {
      "id": "ui_store_backdrop_01",
      "output": "Assets/Art/UI/Store/ui_store_backdrop_01.png",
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
        "recipe": "reuse: byte-identical copy bg1.jpg (fondo aprobado de MainMenu, misma familia que store.jpg); fit cover 1088x1920 -> 1080x1920 crops 4px/side",
        "approved_piece": "Docs/art/ui/store/approved/ui_store_backdrop_01.jpg",
        "approved_sha256": "238e61942785554e9ddd7aa1e5335788c4d33f206fea17d06ded2d624911339b",
        "approval": {
          "state": "approved",
          "approved_by": "maintainer (auto-delegated)",
          "date": "2026-12-19",
          "review_url": "https://luisplata.github.io/MatchBall/v30/index.html"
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
      "id": "ui_store_title_01",
      "output": "Assets/Art/UI/Store/ui_store_title_01.png",
      "px": [
        705,
        138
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
          "source": "Docs/art/ui/store/src/ui_store_title_01.svg",
          "viewBox": "0 0 705 138"
        },
        "raster": {
          "tool": "Google Chrome 159.0.8154.112 headless --screenshot (--default-background-color=00000000, --force-device-scale-factor=1)",
          "viewport": [
            1410,
            276
          ],
          "approved_px": [
            1410,
            276
          ],
          "scale": "2x"
        },
        "approved_piece": "Docs/art/ui/store/approved/ui_store_title_01@2x.png",
        "approved_sha256": "f4b33df7847fd805646eb9399d59baafa2d77f1a2e36592e64534670d3c9c2cc",
        "approval": {
          "state": "approved",
          "approved_by": "maintainer (auto-delegated)",
          "date": "2026-12-19",
          "review_url": "https://luisplata.github.io/MatchBall/v30/store_title_preview_2x.png"
        }
      },
      "build": {
        "op": "fit",
        "fit": "cover",
        "resample": "lanczos",
        "to": [
          705,
          138
        ]
      }
    },
    {
      "id": "ui_store_tabs_01",
      "output": "Assets/Art/UI/Store/ui_store_tabs_01.png",
      "px": [
        652,
        93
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
          "source": "Docs/art/ui/store/src/ui_store_tabs_01.svg",
          "viewBox": "0 0 652 93"
        },
        "raster": {
          "tool": "Google Chrome 159.0.8154.112 headless --screenshot (--default-background-color=00000000, --force-device-scale-factor=1)",
          "viewport": [
            1304,
            186
          ],
          "approved_px": [
            1304,
            186
          ],
          "scale": "2x"
        },
        "approved_piece": "Docs/art/ui/store/approved/ui_store_tabs_01@2x.png",
        "approved_sha256": "6a29cf660315e46f8024faf67399aabee88ed7416705fc6be9fc84dd9aec8291",
        "approval": {
          "state": "approved",
          "approved_by": "maintainer (auto-delegated)",
          "date": "2026-12-19",
          "review_url": "https://luisplata.github.io/MatchBall/v30/store_tabs_preview_2x.png"
        }
      },
      "build": {
        "op": "fit",
        "fit": "cover",
        "resample": "lanczos",
        "to": [
          652,
          93
        ]
      }
    },
    {
      "id": "ui_store_btn_back_01",
      "output": "Assets/Art/UI/Store/ui_store_btn_back_01.png",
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
          "source": "Docs/art/ui/store/src/ui_store_btn_back_01.svg",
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
        "approved_piece": "Docs/art/ui/store/approved/ui_store_btn_back_01@2x.png",
        "approved_sha256": "55125b406e9a94abc1d96f173aca6748f07f754a81d2645f549c6dae81ff92a0",
        "approval": {
          "state": "approved",
          "approved_by": "maintainer (auto-delegated)",
          "date": "2026-12-19",
          "review_url": "https://luisplata.github.io/MatchBall/v30/store_btn_back_preview_2x.png"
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
      "piece": "ui_store_backdrop_01",
      "go": 2085000041,
      "path": "Canvas/Store/Backdrop",
      "component": "Image",
      "file_id": 526794098,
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
        "go": 2085000041,
        "component": 2085000031,
        "aspectMode": 4,
        "aspectRatio": 0.5625
      }
    },
    {
      "piece": "ui_store_title_01",
      "go": 2085000001,
      "path": "Canvas/Store/TitlePlate",
      "component": "Image",
      "file_id": 2085000004,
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
          643
        ],
        "sizeDelta": [
          705,
          138
        ],
        "pivot": [
          0.5,
          0.5
        ]
      }
    },
    {
      "piece": "ui_store_tabs_01",
      "go": 2085000011,
      "path": "Canvas/Store/Tabs",
      "component": "Image",
      "file_id": 2085000014,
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
          465
        ],
        "sizeDelta": [
          652,
          93
        ],
        "pivot": [
          0.5,
          0.5
        ]
      }
    },
    {
      "piece": "ui_store_btn_back_01",
      "go": 2085000021,
      "path": "Canvas/Store/ButtonBack",
      "component": "Image",
      "file_id": 2085000024,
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
          -647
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
        "component": 2085000025,
        "transition": 1,
        "targetGraphic": 2085000024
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
    "inactive_gos": [],
    "preserve_docs": [
      526794096,
      526794097,
      526794098,
      526794099,
      526794100,
      526794102,
      526794103,
      493957808,
      493957809,
      493957810,
      493957811,
      493957812,
      493957813,
      317781694,
      317781695,
      317781696,
      317781697,
      317781698,
      1426636413,
      1426636414,
      1426636415,
      1426636416,
      2089623939,
      2089623940,
      2089623941,
      2089623942,
      2089623943,
      2135824392,
      2135824393,
      1528010127,
      1528010128,
      1528010129,
      1528010130,
      2013930707,
      2013930708,
      2013930709,
      2013930710,
      2013930711,
      561272468,
      561272469,
      218447754,
      218447755,
      218447756,
      218447757,
      2085000001,
      2085000002,
      2085000003,
      2085000004,
      2085000011,
      2085000012,
      2085000013,
      2085000014,
      2085000021,
      2085000022,
      2085000023,
      2085000024,
      2085000025,
      2085000031,
      2085000041,
      2085000042
    ],
    "expected_fields": {
      "526794097": {
        "m_AnchorMin": "{x: 0, y: 0}",
        "m_AnchorMax": "{x: 1, y: 1}",
        "m_AnchoredPosition": "{x: -2000, y: 0}",
        "m_SizeDelta": "{x: 0, y: 0}",
        "m_Pivot": "{x: 0.5, y: 0.5}"
      },
      "526794098": {
        "m_RaycastTarget": "1",
        "m_PreserveAspect": "1",
        "m_GameObject": "{fileID: 2085000041}"
      },
      "526794099": {
        "m_GameObject": "{fileID: 2085000041}"
      },
      "2085000041": {
        "m_Name": "Backdrop",
        "m_IsActive": "1"
      },
      "2085000042": {
        "m_AnchorMin": "{x: 0, y: 0}",
        "m_AnchorMax": "{x: 1, y: 1}",
        "m_AnchoredPosition": "{x: 0, y: 0}",
        "m_SizeDelta": "{x: 0, y: 0}",
        "m_Pivot": "{x: 0.5, y: 0.5}"
      },
      "2085000004": {
        "m_RaycastTarget": "0",
        "m_Type": "0"
      },
      "2085000014": {
        "m_RaycastTarget": "0",
        "m_Type": "0"
      },
      "2085000024": {
        "m_RaycastTarget": "1",
        "m_Type": "0"
      },
      "526794102": {
        "panel": "{fileID: 526794096}"
      },
      "526794100": {
        "storeItem": "{fileID: 8932873258652865352, guid: 96288531671a5994494c4f994b25b0bc, type: 3}",
        "storeItemsParent": "{fileID: 1426636414}",
        "imagesFactory": "{fileID: 526794103}"
      },
      "526794103": {
        "sprite": "{fileID: 21300000, guid: 0ecc96716dd904e41a6aabc210e0624a, type: 3}",
        "sprite2": "{fileID: 21300000, guid: fbaddf3210b708247816562c13e8d8b4, type: 3}",
        "sprite3": "{fileID: 21300000, guid: 8c04cf6a0074f1642a41b32264ad9d45, type: 3}",
        "sprite4": "{fileID: 21300000, guid: bc6b9068705e85347aa44c3e8981073d, type: 3}"
      },
      "2085000031": {
        "m_AspectMode": "4",
        "m_AspectRatio": "0.5625"
      },
      "2085000025": {
        "m_Transition": "1",
        "m_TargetGraphic": "{fileID: 2085000024}",
        "m_Interactable": "1"
      },
      "493957809": {
        "m_AnchorMin": "{x: 0.5, y: 0.5}",
        "m_AnchorMax": "{x: 0.5, y: 0.5}",
        "m_AnchoredPosition": "{x: 0, y: -50.4}",
        "m_SizeDelta": "{x: 740, y: 765}",
        "m_Pivot": "{x: 0.5, y: 0.5}"
      },
      "317781695": {
        "m_AnchorMin": "{x: 0, y: 0}",
        "m_AnchorMax": "{x: 1, y: 1}",
        "m_AnchoredPosition": "{x: 0, y: 0}",
        "m_SizeDelta": "{x: 0, y: 0}",
        "m_Pivot": "{x: 0.5, y: 0.5}"
      },
      "1426636415": {
        "m_CellSize": "{x: 219.4, y: 368}",
        "m_Spacing": "{x: 25.6, y: 28.8}",
        "m_Constraint": "1",
        "m_ConstraintCount": "3",
        "m_ChildAlignment": "1",
        "m_StartAxis": "0"
      },
      "1426636416": {
        "m_HorizontalFit": "0",
        "m_VerticalFit": "1"
      },
      "493957811": {
        "m_Enabled": "0"
      },
      "1426636414": {
        "m_AnchorMin": "{x: 0, y: 1}",
        "m_AnchorMax": "{x: 1, y: 1}",
        "m_AnchoredPosition": "{x: 0, y: 0}",
        "m_SizeDelta": "{x: 0, y: 0}",
        "m_Pivot": "{x: 0, y: 1}"
      },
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
      }
    }
  },
  "capture": {
    "fresh_dir": "Temp/screen-captures/store",
    "baseline_dir": "Docs/art/verify/store/capture",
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
        "id": "store",
        "show": [
          1765404667,
          526794096
        ],
        "hide": [
          138677706,
          1667539686,
          686077421,
          98294573,
          1145341975,
          2052526146,
          710130478,
          1448102724,
          1120369554,
          103128438,
          206345209,
          1075823798,
          988236329,
          328980549
        ],
        "place": [
          {
            "go": 526794096,
            "rect_file_id": 526794097,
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
        "state": "store",
        "rect": [
          0,
          -430,
          40,
          16
        ],
        "rgb": [
          [
            30,
            85
          ],
          [
            8,
            45
          ],
          [
            20,
            72
          ]
        ],
        "min_fraction": 0.9,
        "why": "backdrop plum centro bajo la rejilla (bg1, panel 0.5625H): mediana 3 tamanos 900x1900/1600/1950 (52,18,42)/(47,15,36)/(53,18,42); fraccion 1.000/0.997/1.000"
      },
      {
        "state": "store",
        "rect": [
          -300,
          -420,
          30,
          16
        ],
        "rgb": [
          [
            210,
            255
          ],
          [
            0,
            45
          ],
          [
            80,
            170
          ]
        ],
        "min_fraction": 0.9,
        "why": "backdrop magenta izq (bg1): mediana (254,2,123)/(255,1,123)/(255,3,124); fraccion 1.000 en los 3 tamanos"
      },
      {
        "state": "store",
        "rect": [
          330,
          -690,
          12,
          8
        ],
        "rgb": [
          [
            205,
            255
          ],
          [
            40,
            125
          ],
          [
            0,
            70
          ]
        ],
        "min_fraction": 0.9,
        "why": "backdrop naranja der-abajo (bg1): P1a ajusto rect (nominal [390,-300,24,14] cruzaba swirls oscuros/borde: 0.702/0.479/0.250 por el reescalado k=1920/H del fitter EnvelopeParent) -> blob naranja solido; mediana (254,76,6)/(254,77,6)/(255,77,5); fraccion 1.000/0.979/1.000"
      },
      {
        "state": "store",
        "rect": [
          40,
          -780,
          12,
          8
        ],
        "rgb": [
          [
            0,
            85
          ],
          [
            130,
            235
          ],
          [
            115,
            215
          ]
        ],
        "min_fraction": 0.9,
        "why": "backdrop teal inferior (bg1): P1a ajusto rect (nominal [420,620,24,14] caia sobre swirls magenta/oscuros a 1600 y 1900: 0.685/0.030/0.917) -> blob teal solido bajo el back pill; mediana (25,188,173)/(24,186,171)/(26,184,169); fraccion 1.000 en los 3 tamanos"
      },
      {
        "state": "store",
        "rect": [
          -187,
          614,
          30,
          12
        ],
        "rgb": [
          [
            10,
            50
          ],
          [
            3,
            35
          ],
          [
            5,
            35
          ]
        ],
        "min_fraction": 0.9,
        "why": "title placa ink #1B0F11 (raster @2x, mediana 27,15,17); fraccion 1.000"
      },
      {
        "state": "store",
        "rect": [
          -37,
          646,
          36,
          10
        ],
        "rgb": [
          [
            168,
            225
          ],
          [
            158,
            215
          ],
          [
            155,
            215
          ]
        ],
        "min_fraction": 0.9,
        "why": "title barra bone #C7BCBA (mediana 199,188,186); fraccion 1.000"
      },
      {
        "state": "store",
        "rect": [
          -296,
          662,
          12,
          8
        ],
        "rgb": [
          [
            0,
            80
          ],
          [
            140,
            215
          ],
          [
            140,
            215
          ]
        ],
        "min_fraction": 0.9,
        "why": "title drip teal (chorro TL gradiente #0FB0B8->#05A5A5; mediana 6,166,168); fraccion 1.000"
      },
      {
        "state": "store",
        "rect": [
          -292,
          594,
          18,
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
        "why": "title drip naranja #F67613 (mediana 246,118,19); fraccion 1.000"
      },
      {
        "state": "store",
        "rect": [
          -236,
          506,
          40,
          6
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
        "why": "tabs contenedor ink #1B0F0F con velo blanco 6% y4..8 (mediana 40,28,28); fraccion 1.000"
      },
      {
        "state": "store",
        "rect": [
          -276,
          465,
          30,
          12
        ],
        "rgb": [
          [
            0,
            90
          ],
          [
            130,
            215
          ],
          [
            140,
            215
          ]
        ],
        "min_fraction": 0.9,
        "why": "tabs activo teal #05A5A5 (mediana 5,165,165); fraccion 1.000"
      },
      {
        "state": "store",
        "rect": [
          -161,
          465,
          40,
          8
        ],
        "rgb": [
          [
            168,
            225
          ],
          [
            158,
            215
          ],
          [
            155,
            215
          ]
        ],
        "min_fraction": 0.9,
        "why": "tabs barra bone #C7BCBA (mediana 199,188,186); fraccion 1.000"
      },
      {
        "state": "store",
        "rect": [
          64,
          465,
          14,
          10
        ],
        "rgb": [
          [
            20,
            70
          ],
          [
            8,
            45
          ],
          [
            22,
            80
          ]
        ],
        "min_fraction": 0.9,
        "why": "tabs inactivo pill interior #251329 (mediana 37,19,41); fraccion 1.000"
      },
      {
        "state": "store",
        "rect": [
          -74,
          -650,
          12,
          10
        ],
        "rgb": [
          [
            0,
            85
          ],
          [
            120,
            200
          ],
          [
            125,
            205
          ]
        ],
        "min_fraction": 0.9,
        "why": "back pill cuerpo teal #09A1A6 (mediana 9,161,166); fraccion 1.000"
      },
      {
        "state": "store",
        "rect": [
          2,
          -613,
          30,
          6
        ],
        "rgb": [
          [
            60,
            165
          ],
          [
            170,
            245
          ],
          [
            170,
            245
          ]
        ],
        "min_fraction": 0.9,
        "why": "back pill gloss #7ADBDB (mediana 122,219,219; rango cubre el antialias de borde 60,197,203); fraccion 1.000"
      },
      {
        "state": "store",
        "rect": [
          10,
          -647,
          10,
          7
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
        "why": "back pill flecha bone #E2D4CE: P1a ajusto rect (nominal [20,-647,10,7] cae en el hueco entre asta x72..128 y chevron desde x~131: 0.517/0.517/0.550) -> asta solida x112..122; mediana 226,212,206; fraccion 1.000"
      },
      {
        "state": "store",
        "rect": [
          2,
          -678,
          14,
          6
        ],
        "rgb": [
          [
            0,
            45
          ],
          [
            70,
            140
          ],
          [
            75,
            145
          ]
        ],
        "min_fraction": 0.9,
        "why": "back pill sombra base #046E74 (mediana 4,110,116); fraccion 1.000"
      }
    ]
  }
}
```
