# Contrato de pantalla: Instrucciones (Screen Kit v1.3)

Pantalla **Instrucciones** (`instrucciones`): overlay del tutorial en juego, cuyo dueno real es el
prefab `Assets/Prefabs/UI/TutorialOverlay.prefab` (guid
`21e41b8560992134b87439176844e7ed`, instancia `240425793` de `Assets/Scenes/Game.unity` bajo
`Canvas_UI`). Es la primera pantalla con **target `.prefab`** del Screen Kit **v1.3**: el contrato
declara `scene` `.prefab`, los nodos/invariantes se validan contra el YAML del prefab y la captura
corre en una escena temporal en memoria con `capture.stage`. El contrato es este documento: prosa
para humanos + un unico bloque cercado json (abajo). El formato y las reglas viven en
`Docs/art/pipeline-ui-screens-v1.md`.

## Que cubre

- Concepto: `Docs/art/evidence/concepts/v15/tutorial.jpg` (562x1000, sha256
  `188a68b9fe7add0514aa9f28306601fe856a6151876a2bb2f00f38fe9f7272d9`): "Instrucciones (panel):
  panel rectangular con borde, barras de texto, mano teal, dots y boton continuar". El concepto es
  un **panel full-page ilustrativo** (784x1111 centrado sobre el fondo plum con blobs magenta/teal/
  naranja y bokeh). Decision de alcance **A+** (Design AD-1): se transporta el lenguaje visual v15
  a la **geometria real de la burbuja** 400x520 del prefab (compacta 320x240), que en runtime no
  es modal en Drop/Match/Balance (el tablero sigue visible y tocable), con 4 pasos/4 dots, 2
  callouts world-anchored, RetryPanel, DangerStrip y Skip como hermano root. **Cero C# runtime**:
  `TutorialOverlay.cs`, `TutorialController.cs`, `TutorialStepDots.cs`, `TutorialWorldAnchor.cs`
  y `TutorialProjection.cs` no se tocan; `Game.unity` no se toca (la instancia hereda el prefab).
- Prefab: 143 docs (36 GameObject, 36 RectTransform, 39 MonoBehaviour, 32 CanvasRenderer), sin
  Canvas ni nested prefabs. El parche P2 cambia solo arte/tintas/labels/transiciones (22 docs);
  jerarquia, nombres, GOs, RTs (salvo el RT del label del Skip), componentes, scripts y todos los
  campos serializados de `TutorialOverlay` y `TutorialController` quedan intactos.
- 12 piezas en `Assets/Art/UI/Instrucciones/` (`art_dir: "Instrucciones"`): 11 SVG rasterizados
  @2x con Chrome headless 159 + 1 backdrop composite **0 CU** (copia byte-identica de
  `Docs/art/ui/ballpass/approved/ui_ballpass_backdrop_01.png`, sha256
  `82db7c517ad6eb20a06e8f58f3d3a3b2383d8011cad0531abf3541ae9bc168c3`, en
  `Docs/art/ui/instrucciones/approved/ui_instrucciones_backdrop_01.png`). El backdrop es solo el
  fondo del `capture.stage` (no esta cableado al prefab: en juego el overlay vive sobre el
  tablero): reinterpretacion declarada (fondo plum con blobs magenta/teal/naranja en las esquinas,
  familia mas cercana al concepto).
- 13 nodos Image (tabla de abajo) + 3 campos Sprite serializados de `TutorialStepDots`
  (`sprite_fields`: doneSprite/activeSprite/normalSprite). `ui_instrucciones_btn_primary_01`
  (280x84) la comparten ContinueButton y RetryButton (2 nodos, 1 pieza); `dot_done` solo se
  referencia por `sprite_fields`; el backdrop solo por `capture.stage.backdrop_piece`.
- Presupuesto **0 CU** (`estimated_cu 0`, `cap_cu 0`, `spent_cu 0`): sin corridas Layer; acumulado
  del ciclo sin cambios. Waves: produccion **v34** (`Docs/art/evidence/concepts/v34/`), verificacion
  **v35-verify** (`Docs/art/evidence/concepts/v35-verify/`); el par se fijo al aplicar porque el
  tope real era `v33-verify` (partida v32/v33; la reserva PvP v34/v35 no se habia usado).
- Aprobacion: `maintainer (auto-delegated)`, fecha **2026-12-19**, `state = approved` en cada
  pieza. Pagina de revision: https://luisplata.github.io/MatchBall/v34/index.html (previews:
  `https://luisplata.github.io/MatchBall/v34/instrucciones_<nombre>_preview_2x.png` para las 11
  SVG; `https://luisplata.github.io/MatchBall/v34/instrucciones_backdrop_preview.png` para el
  backdrop).

## Piezas y fuentes

| Pieza | px | raster approved | GUID (8-4-4-4-12) | sha256 approved |
|---|---|---|---|---|
| `ui_instrucciones_backdrop_01` | 1080x1920 | 1x | `ac8fd19a-cd6f-4059-8aa4-dff15ba42429` | `82db7c517ad6eb20a06e8f58f3d3a3b2383d8011cad0531abf3541ae9bc168c3` |
| `ui_instrucciones_panel_01` | 400x520 | @2x | `b34cb45b-7862-c690-368e-c2bc9dfc15b2` | `7fbd42aefc782b76f7bba8536a68f1d89f3b7c9815e2ed415b3d82ba80b5790c` |
| `ui_instrucciones_panel_retry_01` | 780x420 | @2x | `3b1ba221-4c72-fcf3-bcc3-48b78e40128a` | `cf48fd6bcc0363475fdd00c29c3e12c5bdfafffaf8399dbb5a375848127b7078` |
| `ui_instrucciones_dim_01` | 64x64 | @2x | `769fd68d-c7e8-6409-3f47-52d5f5d727f6` | `00cd6d5e87e4d580ac2524d55267889a04943eafe5cd46c96506e559c5370846` |
| `ui_instrucciones_hand_left_01` | 160x200 | @2x | `2073a715-ae6f-3a2e-92ae-d59691714c88` | `d621ed7b9758f4851c95ae651b862a857fc61c38503ae4f0ef3da2077ffc8657` |
| `ui_instrucciones_hand_right_01` | 160x200 | @2x | `7499121f-f853-53b9-e59f-38008d7efaf8` | `20434f4a324e59b9a31e01a88a62a89c33f69c4fc3bea6ce475ee583360a8f2b` |
| `ui_instrucciones_dot_done_01` | 28x28 | @2x | `e9463540-3e55-8b48-e30d-5b102bc6a4fe` | `c471fa970b93fe1f6c53ba862fedcd2356f83a149deedd7136840f933820a738` |
| `ui_instrucciones_dot_active_01` | 28x28 | @2x | `ad83e233-2a8c-1de9-d7a3-eff8185f74b2` | `10aef0628817130e2e96a0e9fdc7ac4d7938b85539fe86aaf2d27083069946a1` |
| `ui_instrucciones_dot_normal_01` | 28x28 | @2x | `ba9c759f-57f9-396c-2b60-1e40d7ed8d12` | `9c401eb5d53f1913c7c6335e4fe2d74a590558d06db1a3cc012df9ad0895eb94` |
| `ui_instrucciones_btn_primary_01` | 280x84 | @2x | `63d7f0e0-f9df-fbbb-51df-c8edb1fa61d0` | `90eb10c5e80fad13ad7bad9ce65a2cd85aff73747fdc0081640a44729af5d405` |
| `ui_instrucciones_btn_skip_01` | 120x56 | @2x | `458d8fb9-ca5d-8f94-ec59-d0eae35f1f50` | `28ff7ea549b5b674d7b1609d1ef90ebde9ebea10d02a5330103f123d3197fd50` |
| `ui_instrucciones_danger_strip_01` | 352x44 | @2x | `d164da24-22db-2665-feee-f4c90d3b2c6a` | `4d4c2bdbcfd083b5b98e0de941c714f02783d8b3cd43d914d0d6636767b2e464` |

- Fuentes SVG en `Docs/art/ui/instrucciones/src/` (11): `ui_instrucciones_panel_01.svg` (`0 0 400 520`),
  `ui_instrucciones_panel_retry_01.svg` (`0 0 780 420`), `ui_instrucciones_dim_01.svg`
  (`0 0 64 64`), `ui_instrucciones_hand_left_01.svg` y `ui_instrucciones_hand_right_01.svg`
  (`0 0 160 200`), `ui_instrucciones_dot_done_01.svg`, `ui_instrucciones_dot_active_01.svg` y
  `ui_instrucciones_dot_normal_01.svg` (`0 0 28 28`), `ui_instrucciones_btn_primary_01.svg`
  (`0 0 280 84`), `ui_instrucciones_btn_skip_01.svg` (`0 0 120 56`),
  `ui_instrucciones_danger_strip_01.svg` (`0 0 352 44`). Ninguno contiene elementos `text` ni
  `image`: todo el dibujo son rects/paths/elipses/gradientes/clips/filtros de blur.
- Paleta v15 transportada: ink `#1A0F13`, plum cuerpo `#382739`/`#362839` (marco ink inset 6/8,
  pantalla interna inset 16/22 con bokeh plum/magenta/teal/naranja en blur), hand teal
  `#0E9EA6`/`#1696A1` con contorno ink (derecha = espejo real dibujado, nunca `scale.x=-1`), dots
  naranja `#E58242` / magenta `#D21F5B` (gloss) / teal `#369AA3`, pill naranja glossy
  `#FB7A1E->#F27211->#D95306` con gloss `#FDA462` (sin barra), skip capsula bone `#D9CFD2` con
  contorno ink y knob naranja `#F27211` (zona izquierda plana para el TMP "Saltar"), danger strip
  capsula plum-ink `#3A2330` con borde ambar `#F5B233` (sin texto).
- Detalles de piezas: `panel_01` 400x520 rx 26 con marco ink y pantalla interna 368x488 rx 14 con
  29 ovals bokeh (`feGaussianBlur stdDeviation 9`, alpha 0.20..0.30) y rim ink alpha 0.35;
  `panel_retry_01` 780x420 rx 36 con marco ink inset 8 y pantalla interna inset 22 rx 20 con bokeh
  perimetral (centro libre para "CASI..." y el boton); `dim_01` 64x64 ink solido (`alpha opaque`,
  la Image lo tinta blanco x alpha 0.8 -> velo ink); `hand_*` ocupan y 8..146 del viewBox (el
  caption pill tapa y 152..200); `btn_primary_01` sin barra (lo tapa el TMP); `btn_skip_01` con
  knob en x 84..114 (label en region 4..81.6); `danger_strip_01` zona central plana.
- Rasters aprobados @2x en `Docs/art/ui/instrucciones/approved/` (mismo id + `@2x.png`) con Google
  Chrome 159.0.8154.112 headless (`--screenshot --default-background-color=00000000
  --force-device-scale-factor=1`, viewport = 2x px exacto, wrapper HTML con `img` a tamano
  completo). Verificacion P1a: RGBA/RGB del tamano exacto 2x, 4 esquinas alpha 0 (salvo `dim_01`
  que es opaco a proposito), bbox opaco >= 20% del canvas (0.53..1.00).

## Reglas de entrega

- `px_entrega` = `px` de la pieza; `max_tex` 2048; PNG RGBA8 sin chunks ICC/gAMA; 11 SVG `cutout`
  y `dim_01` + backdrop `opaque`.
- `.meta` canonico Unity 6 TextureImporter (plantilla `Assets/Sprites/BG_V2.png.meta`): Single,
  PPU 100, pivot 0.5/0.5, border 0, maxTextureSize 2048, sin mipmaps, sRGB, alphaIsTransparency.
  GUID deterministico `md5("darkvoid.screenkit/v1:instrucciones:" + id)` en 8-4-4-4-12 (tabla; en
  YAML hex sin guiones).
- Ledger UI `Docs/art/deliveries-ui-v1.csv` (`autor` = `svg`/`composite`, `fecha` = 2026-12-19,
  +12 filas) y manifiesto `Docs/art/screens/instrucciones.build.json`: los escribe P2 con
  `build_screen.py --screen instrucciones` (12 PNG + 12 `.meta`).
- Sin texto nuevo ni horneado: todos los textos son TMP vivos del prefab ("Saltar", "Continuar",
  "Reintentar", copy de pasos, "CASI...", labels de callout, Danger). Sin slots placeholder nuevos.
  S1c: los 11 TMP del prefab pasan a la brand font **MatchBallance Display SDF** (`m_fontAsset`
  `{fileID: 11400000, guid: e8d387e46e6028b44be7d3f70cf99724, type: 2}`, `m_sharedMaterial`
  default de marca `{fileID: 2606188074476775290, guid: e8d387e46e6028b44be7d3f70cf99724, type:
  2}`, `m_fontStyle 0`), tamanos sin retune (eran LiberationSans Regular): brand Regular iguala
  la altura de mayusculas y suma ~2-6% de avance; copy con `<b><size=125%>` y auto-size siguen
  entrando en la burbuja (ver `Docs/art/verify/instrucciones/README.md`, Re-medicion S1c).

## Nodos (13) y tabla de geometria

Todos los nodos son `Image` con `field "m_Sprite"` y `file_id_ref 21300000`; `path` es el path
root-inclusive del YAML del prefab (`hierarchy_paths`) y se verifica en `load_contract`.

| # | pieza | GO | path | Image | rect (anchor / pos / size / pivot) | extra |
|---|---|---|---|---|---|---|
| 1 | `ui_instrucciones_dim_01` | `7621761625255765950` | `TutorialOverlay/Dim` | `8739603602417464757` | stretch 0..1 / `[0,0]` / `[0,0]` | color `[1,1,1,0.8]` (velo ink) |
| 2 | `ui_instrucciones_panel_01` | `1900076388516626569` | `TutorialOverlay/Panel/Bubble` | `3027242272832308690` | stretch 0..1 / `[0,0]` / `[0,0]` | `m_Type 0`, color blanco, `preserveAspect 0` |
| 3 | `ui_instrucciones_hand_left_01` | `1018957886269993720` | `TutorialOverlay/CalloutLeft/Hand` | `1941503207372006211` | stretch / `[0,0]` / `[0,0]` | color blanco, `preserveAspect 1` |
| 4 | `ui_instrucciones_hand_right_01` | `7012355084969676208` | `TutorialOverlay/CalloutRight/Hand` | `928973077122679890` | stretch / `[0,0]` / `[0,0]` | color blanco, `preserveAspect 1` |
| 5 | `ui_instrucciones_dot_active_01` | `4928309408618652538` | `TutorialOverlay/Panel/Dots/Dot_0` | `1022664092732874352` | `[0,0.5]` / `[0,0]` / `[28,28]` / `[0,0.5]` | color `[1,1,1,1]` |
| 6 | `ui_instrucciones_dot_normal_01` | `889755736205189462` | `TutorialOverlay/Panel/Dots/Dot_1` | `4234698975584585765` | `[0,0.5]` / `[40,0]` / `[28,28]` / `[0,0.5]` | color `[1,1,1,0.45]` |
| 7 | `ui_instrucciones_dot_normal_01` | `2276544592066286586` | `TutorialOverlay/Panel/Dots/Dot_2` | `2113532530737673104` | `[0,0.5]` / `[80,0]` / `[28,28]` / `[0,0.5]` | color `[1,1,1,0.45]` |
| 8 | `ui_instrucciones_dot_normal_01` | `5417180094209506432` | `TutorialOverlay/Panel/Dots/Dot_3` | `2314898244210870747` | `[0,0.5]` / `[120,0]` / `[28,28]` / `[0,0.5]` | color `[1,1,1,0.45]` |
| 9 | `ui_instrucciones_btn_primary_01` | `4457656854360951806` | `TutorialOverlay/Panel/CloseGroup/ContinueButton` | `590936865342566279` | `[0.5,0]` / `[0,84]` / `[280,84]` / `[0.5,0]` | Button `4086706853667476754` transition 1, label "Continuar" 34 ink |
| 10 | `ui_instrucciones_btn_skip_01` | `2316709539209576461` | `TutorialOverlay/SkipButton` | `1100729603197301960` | `[0,0]` / `[485,348]` / `[120,56]` / `[0,0]` | Button `5447794708292514440` transition 1, label "Saltar" 26 ink |
| 11 | `ui_instrucciones_btn_primary_01` | `9130509667374157015` | `TutorialOverlay/RetryPanel/RetryButton` | `2939659829164936873` | `[0.5,0]` / `[0,16]` / `[280,84]` / `[0.5,0]` | Button `3227184629831050630` transition 1, label "Reintentar" 34 ink |
| 12 | `ui_instrucciones_panel_retry_01` | `4251471106717330118` | `TutorialOverlay/RetryPanel` | `6698048957423656483` | `[0.5,0.5]` / `[0,0]` / `[780,420]` / `[0.5,0.5]` | color blanco |
| 13 | `ui_instrucciones_danger_strip_01` | `6347447152628062142` | `TutorialOverlay/Panel/DangerStrip` | `779583714655960875` | `[0.5,0]` / `[0,176]` / `[352,44]` / `[0.5,0]` | color blanco, inactivo por defecto |

(El Design enumera "14 nodos" pero lista 13: 1 dim + 1 panel + 2 hands + 4 dots + 3 buttons + 1
panel_retry + 1 danger_strip. Se implementan los 13 enumerados.)

## Wiring e invariantes

- `preserve_docs`: los **143 docs** del prefab (36 GameObject + 36 RectTransform + 39
  MonoBehaviour + 32 CanvasRenderer), verificados contra el YAML: cada componente pertenece a su GO
  y figura en su `m_Component`. No se agrega ni borra ningun doc ni id.
- `expected_fields` (25 docs congelados): `TutorialOverlay` `7473347558362500881` (las 15
  referencias: dim, panel, tail, retryPanel, dropGroup, matchGroup, balanceGroup, closeGroup, dots,
  calloutLeft, calloutRight, dangerHint, skipButton, continueButton, retryButton); `TutorialController`
  `6464391718865314838` (overlay, `graphicsDelaySeconds 1.2`; el override 10 de `Game.unity` no se
  toca); `m_IsActive` de root `757923142766289188`=1, Panel `5880498828745827937`=0, RetryPanel
  `4251471106717330118`=0, Dim `7621761625255765950`=0, DangerStrip `6347447152628062142`=0,
  SkipButton `2316709539209576461`=0; RT del label del Skip `7571668194425050307` anchors
  `(0,0)-(0.68,1)` pos/size 0 pivot 0.5; TMP Skip `5101611217129305673` "Saltar" 26 ink
  `(0.1019608, 0.054902, 0.0627451, 1)`, TMP Continue `5505395346481263857` "Continuar" 34 ink,
  TMP Retry `5751925299225039398` "Reintentar" 34 ink (los 3 con brand font `m_fontAsset` +
  `m_sharedMaterial`, S1c); Tail Image `4003894568879202951`
  `m_Enabled 0`; los 3 Buttons `5447794708292514440`/`4086706853667476754`/`3227184629831050630`
  `m_Transition 1`, pressed/highlighted/selected/disabled `{fileID: 0}`, `m_Interactable 1`;
  `TutorialStepDots` `4010557344208999346` `doneColor a 0.8`, `activeColor a 1`,
  `normalColor a 0.45`. S1c agrega 8 docs TMP no-label del overlay (`1670832123521988866`,
  `4780639137176974728`, `2153091831065623802`, `1178309143210082036`, `9059094029704804668`,
  `6350722414042574695`, `7710000000000000004`, `5031446232257620399`: copy de pasos, "CASI",
  callouts y cuerpo de Retry) con `m_fontAsset` + `m_sharedMaterial` de marca.
- `sprite_fields`: `4010557344208999346` -> `doneSprite ui_instrucciones_dot_done_01`,
  `activeSprite ui_instrucciones_dot_active_01`, `normalSprite ui_instrucciones_dot_normal_01`
  (expandidos a `{fileID: 21300000, guid: <hex>, type: 3}` y evaluados como `INVARIANT-EXPECTED`,
  tambien con `--no-wiring`; el Dot_0/Dot_1..3 llevan ademas `m_Sprite` directo para que el
  edit-mode los pinte con los sprites nuevos).
- `forbidden_guids_in_scene`: los 15 GUIDs v1 del tutorial erradicados del prefab (dim
  `863b4b81...`, bubble `ea7430d8...`, continue normal/pressed `b2a56226...`/`d6ebb28f...`, retry
  normal/pressed `dd2ecba0...`/`aeeb8309...`, skip normal/pressed `302a5116...`/`ab761922...`,
  hand left/right `467cf0f7...`/`562e40b1...`, danger `65525385...`, dot done/active/normal
  `590b84a4...`/`c9c91e81...`/`41bb3e35...`, retry panel `664e6f02...`); WIRE-LEGACY falla si
  reaparece cualquiera. Los PNG/.meta v1 se conservan (retiro en P2b).
- `canvases: []` y `tap_sfx_markers: []` (el prefab no tiene Canvas ni marcadores de tap).
- `inactive_gos`: Dim, Panel, RetryPanel, CalloutLeft, CalloutRight, SkipButton y DangerStrip
  (los 7 GOs inactivos por defecto del prefab; el resto de GOs de grupos/dots/hands estan activos).
- Capa de texto/copy (no declarada como `label` de nodo para evitar mismatch de escapes no-ASCII
  en YAML): copias de pasos (`DropGroup`/`MatchGroup`/`BalanceGroup`/`CloseGroup` Copy fs32 blanco
  alineacion izquierda/arriba), "CASI..." fs38 blanco en RetryPanel, labels de callout
  "< IZQUIERDA"/"DERECHA >" fs30 ambar `(1, 0.85, 0.25, 1)` autosize y DangerStrip; quedan
  cubiertos por `preserve_docs` + captura. No se cambia ningun texto.
- `TutorialStepDots` en Play pisa el sprite de cada dot por paso (Done=4 pasos); en edit-mode se
  ve el estado por defecto: Dot_0 = active (magenta), Dot_1..3 = normal (teal alpha 0.45).

## Desviaciones declaradas vs concepto v15

- D1: el concepto es un panel full-page ilustrativo 784x1111 centrado; el runtime es la burbuja
  400x520 (compacta 320x240) no modal en Drop/Match/Balance (PlacePanel la ancla al tablero
  contrario). Se restila su chrome (plum/ink, marco negro, pantalla bokeh, pill naranja, skip
  bone+knob) sin cambiar geometria ni C#.
- D2: 4 dots (uno por paso: Done=4) con sprites done/active/normal (naranja/magenta/teal) vs 3
  dots coloreados del concepto; en captura se ve el estado edit-mode (active + 3 normal alpha
  0.45).
- D3: mano teal world-anchored en `CalloutLeft`/`CalloutRight` (con caption pill) vs una mano
  dentro del panel en el concepto; `hand_right` es espejo real dibujado.
- D4: Skip es hermano root del overlay (pinned abajo-izq de la burbuja por `PlaceSkip`), capsula
  bone + knob naranja **sin** las mini-barras del concepto; label "Saltar" ink fs26 en la region
  izquierda (el codigo no reposiciona el label).
- D5: RetryPanel (modal 780x420 "CASI..." + Reintentar) y DangerStrip (352x44, inactivo por
  defecto) no existen en el concepto; se restilan con la misma familia. DangerStrip no se captura
  (el estado edit-mode es inactivo; lo muestra `ShowDanger` en runtime).
- D6: el fondo del concepto (plum + blobs) no vive en el prefab (el overlay se dibuja sobre el
  tablero): se usa el backdrop aprobado de BallPass solo como `capture.stage.backdrop_piece`.
- D7: labels de pasos/copy/CASI/Danger conservan el texto actual del prefab (no se inventa texto).
- D8 (P3): los probes de backdrop que dependen de un rasgo no estable entre tamanos (plum
  superior, blob superior derecho) se descartaron: el backdrop con AspectRatioFitter EnvelopeParent
  desplaza su encuadre entre 900x1600/1900/1950. El probe de Skip se descarta porque su RT esta
  anclado abajo-izq (su y cambia con la altura del canvas). Ver
  `Docs/art/verify/instrucciones/README.md`.

## Captura

- Target `.prefab` (kit v1.3): `UiScreenCapture.CapturePrefab` arma una escena temporal en memoria
  (nunca SaveScene/SaveAssets): camara ortografica solid color con `stage.background`
  `[0.02, 0.01, 0.02]` en (0,0,-1.428), Canvas ScreenSpaceCamera (plane 100, sortingOrder 51,
  CanvasScaler 900x1900 match 0, GraphicRaycaster), `StageBackdrop` full-stretch con
  `ui_instrucciones_backdrop_01` (Image + AspectRatioFitter EnvelopeParent 0.5625) e instancia no
  destructiva de `TutorialOverlay.prefab` bajo el Canvas. Al terminar restaura y reabre la escena
  de origen.
- 4 estados acumulativos por path (root-inclusive, paths unicos del prefab):
  1. `step_drop`: show `TutorialOverlay/Panel`, `TutorialOverlay/SkipButton`,
     `TutorialOverlay/CalloutLeft`; hide `TutorialOverlay/Panel/MatchGroup`,
     `TutorialOverlay/Panel/BalanceGroup`, `TutorialOverlay/Panel/CloseGroup`; place
     `TutorialOverlay/CalloutLeft -> [-320, -150]`. Muestra la burbuja con el copy de Drop, dots,
     skip (arriba-der de la burbuja en x 35..155; a 900x1900 y -602..-546) y la mano izquierda con
     su caption pill.
  2. `step_balance`: show `TutorialOverlay/CalloutRight`, `TutorialOverlay/Panel/BalanceGroup`;
     hide `TutorialOverlay/CalloutLeft`, `TutorialOverlay/Panel/DropGroup`; place
     `TutorialOverlay/CalloutRight -> [320, -150]`. Copy de Balance + mano derecha.
  3. `step_close`: show `TutorialOverlay/Dim`, `TutorialOverlay/Panel/CloseGroup`; hide
     `TutorialOverlay/Panel/BalanceGroup`, `TutorialOverlay/CalloutRight`. Velo ink sobre el
     backdrop + copy "LISTO" + pill naranja "Continuar" (sin callouts).
  4. `retry`: show `TutorialOverlay/RetryPanel`; hide `TutorialOverlay/Panel`. Velo ink + modal
     780x420 "CASI..." con pill naranja "Reintentar"; Skip sigue visible (anclado abajo-izq).
- Tamanos: 900x1900 (authoring), 900x1600 (safe core), 900x1950; 12 baselines en
  `Docs/art/verify/instrucciones/capture/<state>_<W>x<H>.png`; frescas en
  `Temp/screen-captures/instrucciones/`.
- Diff: `pixel_tolerance 16`, `bad_ratio_max 0.005`, `mean_abs_max 2.0`; sin hashes de captura
  (DRL-4). 17 probes con `min_fraction 0.9`.
- Metodo de los probes: medidos en P1a por simulacion de la composicion desde los rasters
  @2x aprobados (piezas 1:1 en unidades de canvas, backdrop simulado con el mapeo
  EnvelopeParent en los 3 tamanos, dots normales con alpha 0.45, caption pill tint plum 0.9)
  y confirmados en P3 sobre las 12 baselines reales: 16/17 pasan sin cambios (medianas
  identicas a +-2) y el probe 15 (bokeh del modal retry) se movio de [-330,60] a [-300,-50]
  porque el texto "CASI" (TMP alineado arriba-izq) entraba en el rect (0.79 -> 1.00).
  Ver `Docs/art/verify/instrucciones/README.md`.
  `rect` = `[x, y, w, h]` en unidades de canvas 900x1900 centrado (x derecha, y arriba) ->
  pixel `(450 + x - w/2, H/2 - y - h/2, w, h)`.

| # | estado | rect | rgb (rangos) | min_fraction | why |
|---|---|---|---|---|---|
| 1 | `step_drop` | `[-365, 680, 70, 70]` | `[[150, 255], [0, 120], [30, 115]]` | 0.9 | backdrop composite magenta blob top-left (stage backdrop visible around the bubble) |
| 2 | `step_drop` | `[211, 33, 160, 8]` | `[[15, 40], [8, 25], [10, 30]]` | 0.9 | panel ink frame band on top of the bubble (#1A0F13) |
| 3 | `step_drop` | `[211, 41, 80, 3]` | `[[45, 75], [30, 55], [45, 78]]` | 0.9 | panel outer plum body (#382739-ish) above the ink frame |
| 4 | `step_drop` | `[75, 0, 60, 32]` | `[[45, 85], [30, 62], [46, 82]]` | 0.9 | inner plum screen with soft bokeh, left of the dots and above the copy |
| 5 | `step_drop` | `[153, 2, 12, 12]` | `[[180, 235], [10, 45], [60, 115]]` | 0.9 | Dot_0 active sprite (magenta #D21F5B) in edit mode (no TutorialStepDots override) |
| 6 | `step_drop` | `[191, 6, 16, 16]` | `[[45, 80], [75, 120], [88, 135]]` | 0.9 | Dot_1 normal sprite (teal #369AA3) tinted alpha 0.45 over the plum screen |
| 7 | `step_drop` | `[271, 6, 16, 16]` | `[[45, 80], [75, 120], [88, 135]]` | 0.9 | Dot_3 normal sprite (teal #369AA3) tinted alpha 0.45 over the plum screen |
| 8 | `step_drop` | `[-320, -162, 20, 12]` | `[[8, 45], [130, 180], [140, 185]]` | 0.9 | left hand palm teal (#1696A1) inside CalloutLeft placed at [-320,-150] |
| 9 | `step_balance` | `[320, -162, 20, 12]` | `[[8, 45], [130, 180], [140, 185]]` | 0.9 | right hand palm teal (real mirror piece) inside CalloutRight placed at [320,-150] |
| 10 | `step_balance` | `[320, -298, 80, 8]` | `[[14, 34], [14, 34], [24, 48]]` | 0.9 | caption pill plum strip (bottom band below the amber label glyphs) |
| 11 | `step_close` | `[-365, 680, 70, 70]` | `[[40, 95], [2, 35], [12, 55]]` | 0.9 | dim ink veil (alpha 0.8) over the backdrop magenta blob |
| 12 | `step_close` | `[310, -350, 32, 44]` | `[[200, 255], [80, 160], [0, 70]]` | 0.9 | orange glossy Continue pill right side (outside the ink label glyphs) |
| 13 | `retry` | `[-365, 680, 70, 70]` | `[[40, 95], [2, 35], [12, 55]]` | 0.9 | dim ink veil over the backdrop magenta blob in the retry state |
| 14 | `retry` | `[0, 195, 200, 10]` | `[[15, 40], [8, 25], [10, 30]]` | 0.9 | retry modal ink frame top band (#1A0F13) |
| 15 | `retry` | `[-300, -50, 60, 40]` | `[[45, 82], [30, 58], [46, 80]]` | 0.9 | retry modal inner plum screen with soft bokeh, bottom-left free of copy and button |
| 16 | `retry` | `[96, -152, 36, 44]` | `[[200, 255], [80, 160], [0, 70]]` | 0.9 | orange glossy Reintentar pill right side |
| 17 | `retry` | `[-112, -152, 40, 48]` | `[[200, 255], [80, 160], [0, 70]]` | 0.9 | orange glossy Reintentar pill left side (outside the ink glyphs) |

## Bloque json (unico, maquina)

```json
{
  "version": 1,
  "screen": "instrucciones",
  "art_dir": "Instrucciones",
  "scene": "Assets/Prefabs/UI/TutorialOverlay.prefab",
  "reference": {
    "concept": "Docs/art/evidence/concepts/v15/tutorial.jpg",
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
      "id": "ui_instrucciones_backdrop_01",
      "output": "Assets/Art/UI/Instrucciones/ui_instrucciones_backdrop_01.png",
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
            "path": "Docs/art/ui/ballpass/approved/ui_ballpass_backdrop_01.png",
            "sha256": "82db7c517ad6eb20a06e8f58f3d3a3b2383d8011cad0531abf3541ae9bc168c3"
          }
        ],
        "recipe": "reuse: byte-identical copy of the approved BallPass backdrop ui_ballpass_backdrop_01.png (0 CU, no Layer run); used only as the capture.stage backdrop (not wired to the prefab: in game the overlay sits over the board); declared reinterpretation: plum ground with magenta, teal and orange liquid blobs at the corners, closest MatchBallance family to v15/tutorial.jpg",
        "approved_piece": "Docs/art/ui/instrucciones/approved/ui_instrucciones_backdrop_01.png",
        "approved_sha256": "82db7c517ad6eb20a06e8f58f3d3a3b2383d8011cad0531abf3541ae9bc168c3",
        "approval": {
          "state": "approved",
          "approved_by": "maintainer (auto-delegated)",
          "date": "2026-12-19",
          "review_url": "https://luisplata.github.io/MatchBall/v34/instrucciones_backdrop_preview.png"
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
      "id": "ui_instrucciones_panel_01",
      "output": "Assets/Art/UI/Instrucciones/ui_instrucciones_panel_01.png",
      "px": [
        400,
        520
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
          "source": "Docs/art/ui/instrucciones/src/ui_instrucciones_panel_01.svg",
          "viewBox": "0 0 400 520"
        },
        "raster": {
          "tool": "Google Chrome 159.0.8154.112 headless --screenshot (--default-background-color=00000000, --force-device-scale-factor=1)",
          "viewport": [
            800,
            1040
          ],
          "approved_px": [
            800,
            1040
          ],
          "scale": "2x"
        },
        "approved_piece": "Docs/art/ui/instrucciones/approved/ui_instrucciones_panel_01@2x.png",
        "approved_sha256": "7fbd42aefc782b76f7bba8536a68f1d89f3b7c9815e2ed415b3d82ba80b5790c",
        "approval": {
          "state": "approved",
          "approved_by": "maintainer (auto-delegated)",
          "date": "2026-12-19",
          "review_url": "https://luisplata.github.io/MatchBall/v34/instrucciones_panel_preview_2x.png"
        }
      },
      "build": {
        "op": "fit",
        "fit": "cover",
        "resample": "lanczos",
        "to": [
          400,
          520
        ]
      }
    },
    {
      "id": "ui_instrucciones_panel_retry_01",
      "output": "Assets/Art/UI/Instrucciones/ui_instrucciones_panel_retry_01.png",
      "px": [
        780,
        420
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
          "source": "Docs/art/ui/instrucciones/src/ui_instrucciones_panel_retry_01.svg",
          "viewBox": "0 0 780 420"
        },
        "raster": {
          "tool": "Google Chrome 159.0.8154.112 headless --screenshot (--default-background-color=00000000, --force-device-scale-factor=1)",
          "viewport": [
            1560,
            840
          ],
          "approved_px": [
            1560,
            840
          ],
          "scale": "2x"
        },
        "approved_piece": "Docs/art/ui/instrucciones/approved/ui_instrucciones_panel_retry_01@2x.png",
        "approved_sha256": "cf48fd6bcc0363475fdd00c29c3e12c5bdfafffaf8399dbb5a375848127b7078",
        "approval": {
          "state": "approved",
          "approved_by": "maintainer (auto-delegated)",
          "date": "2026-12-19",
          "review_url": "https://luisplata.github.io/MatchBall/v34/instrucciones_panel_retry_preview_2x.png"
        }
      },
      "build": {
        "op": "fit",
        "fit": "cover",
        "resample": "lanczos",
        "to": [
          780,
          420
        ]
      }
    },
    {
      "id": "ui_instrucciones_dim_01",
      "output": "Assets/Art/UI/Instrucciones/ui_instrucciones_dim_01.png",
      "px": [
        64,
        64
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
        "source": "svg",
        "svg": {
          "source": "Docs/art/ui/instrucciones/src/ui_instrucciones_dim_01.svg",
          "viewBox": "0 0 64 64"
        },
        "raster": {
          "tool": "Google Chrome 159.0.8154.112 headless --screenshot (--default-background-color=00000000, --force-device-scale-factor=1)",
          "viewport": [
            128,
            128
          ],
          "approved_px": [
            128,
            128
          ],
          "scale": "2x"
        },
        "approved_piece": "Docs/art/ui/instrucciones/approved/ui_instrucciones_dim_01@2x.png",
        "approved_sha256": "00cd6d5e87e4d580ac2524d55267889a04943eafe5cd46c96506e559c5370846",
        "approval": {
          "state": "approved",
          "approved_by": "maintainer (auto-delegated)",
          "date": "2026-12-19",
          "review_url": "https://luisplata.github.io/MatchBall/v34/instrucciones_dim_preview_2x.png"
        }
      },
      "build": {
        "op": "fit",
        "fit": "cover",
        "resample": "lanczos",
        "to": [
          64,
          64
        ]
      }
    },
    {
      "id": "ui_instrucciones_hand_left_01",
      "output": "Assets/Art/UI/Instrucciones/ui_instrucciones_hand_left_01.png",
      "px": [
        160,
        200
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
          "source": "Docs/art/ui/instrucciones/src/ui_instrucciones_hand_left_01.svg",
          "viewBox": "0 0 160 200"
        },
        "raster": {
          "tool": "Google Chrome 159.0.8154.112 headless --screenshot (--default-background-color=00000000, --force-device-scale-factor=1)",
          "viewport": [
            320,
            400
          ],
          "approved_px": [
            320,
            400
          ],
          "scale": "2x"
        },
        "approved_piece": "Docs/art/ui/instrucciones/approved/ui_instrucciones_hand_left_01@2x.png",
        "approved_sha256": "d621ed7b9758f4851c95ae651b862a857fc61c38503ae4f0ef3da2077ffc8657",
        "approval": {
          "state": "approved",
          "approved_by": "maintainer (auto-delegated)",
          "date": "2026-12-19",
          "review_url": "https://luisplata.github.io/MatchBall/v34/instrucciones_hand_left_preview_2x.png"
        }
      },
      "build": {
        "op": "fit",
        "fit": "cover",
        "resample": "lanczos",
        "to": [
          160,
          200
        ]
      }
    },
    {
      "id": "ui_instrucciones_hand_right_01",
      "output": "Assets/Art/UI/Instrucciones/ui_instrucciones_hand_right_01.png",
      "px": [
        160,
        200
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
          "source": "Docs/art/ui/instrucciones/src/ui_instrucciones_hand_right_01.svg",
          "viewBox": "0 0 160 200"
        },
        "raster": {
          "tool": "Google Chrome 159.0.8154.112 headless --screenshot (--default-background-color=00000000, --force-device-scale-factor=1)",
          "viewport": [
            320,
            400
          ],
          "approved_px": [
            320,
            400
          ],
          "scale": "2x"
        },
        "approved_piece": "Docs/art/ui/instrucciones/approved/ui_instrucciones_hand_right_01@2x.png",
        "approved_sha256": "20434f4a324e59b9a31e01a88a62a89c33f69c4fc3bea6ce475ee583360a8f2b",
        "approval": {
          "state": "approved",
          "approved_by": "maintainer (auto-delegated)",
          "date": "2026-12-19",
          "review_url": "https://luisplata.github.io/MatchBall/v34/instrucciones_hand_right_preview_2x.png"
        }
      },
      "build": {
        "op": "fit",
        "fit": "cover",
        "resample": "lanczos",
        "to": [
          160,
          200
        ]
      }
    },
    {
      "id": "ui_instrucciones_dot_done_01",
      "output": "Assets/Art/UI/Instrucciones/ui_instrucciones_dot_done_01.png",
      "px": [
        28,
        28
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
          "source": "Docs/art/ui/instrucciones/src/ui_instrucciones_dot_done_01.svg",
          "viewBox": "0 0 28 28"
        },
        "raster": {
          "tool": "Google Chrome 159.0.8154.112 headless --screenshot (--default-background-color=00000000, --force-device-scale-factor=1)",
          "viewport": [
            56,
            56
          ],
          "approved_px": [
            56,
            56
          ],
          "scale": "2x"
        },
        "approved_piece": "Docs/art/ui/instrucciones/approved/ui_instrucciones_dot_done_01@2x.png",
        "approved_sha256": "c471fa970b93fe1f6c53ba862fedcd2356f83a149deedd7136840f933820a738",
        "approval": {
          "state": "approved",
          "approved_by": "maintainer (auto-delegated)",
          "date": "2026-12-19",
          "review_url": "https://luisplata.github.io/MatchBall/v34/instrucciones_dot_done_preview_2x.png"
        }
      },
      "build": {
        "op": "fit",
        "fit": "cover",
        "resample": "lanczos",
        "to": [
          28,
          28
        ]
      }
    },
    {
      "id": "ui_instrucciones_dot_active_01",
      "output": "Assets/Art/UI/Instrucciones/ui_instrucciones_dot_active_01.png",
      "px": [
        28,
        28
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
          "source": "Docs/art/ui/instrucciones/src/ui_instrucciones_dot_active_01.svg",
          "viewBox": "0 0 28 28"
        },
        "raster": {
          "tool": "Google Chrome 159.0.8154.112 headless --screenshot (--default-background-color=00000000, --force-device-scale-factor=1)",
          "viewport": [
            56,
            56
          ],
          "approved_px": [
            56,
            56
          ],
          "scale": "2x"
        },
        "approved_piece": "Docs/art/ui/instrucciones/approved/ui_instrucciones_dot_active_01@2x.png",
        "approved_sha256": "10aef0628817130e2e96a0e9fdc7ac4d7938b85539fe86aaf2d27083069946a1",
        "approval": {
          "state": "approved",
          "approved_by": "maintainer (auto-delegated)",
          "date": "2026-12-19",
          "review_url": "https://luisplata.github.io/MatchBall/v34/instrucciones_dot_active_preview_2x.png"
        }
      },
      "build": {
        "op": "fit",
        "fit": "cover",
        "resample": "lanczos",
        "to": [
          28,
          28
        ]
      }
    },
    {
      "id": "ui_instrucciones_dot_normal_01",
      "output": "Assets/Art/UI/Instrucciones/ui_instrucciones_dot_normal_01.png",
      "px": [
        28,
        28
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
          "source": "Docs/art/ui/instrucciones/src/ui_instrucciones_dot_normal_01.svg",
          "viewBox": "0 0 28 28"
        },
        "raster": {
          "tool": "Google Chrome 159.0.8154.112 headless --screenshot (--default-background-color=00000000, --force-device-scale-factor=1)",
          "viewport": [
            56,
            56
          ],
          "approved_px": [
            56,
            56
          ],
          "scale": "2x"
        },
        "approved_piece": "Docs/art/ui/instrucciones/approved/ui_instrucciones_dot_normal_01@2x.png",
        "approved_sha256": "9c401eb5d53f1913c7c6335e4fe2d74a590558d06db1a3cc012df9ad0895eb94",
        "approval": {
          "state": "approved",
          "approved_by": "maintainer (auto-delegated)",
          "date": "2026-12-19",
          "review_url": "https://luisplata.github.io/MatchBall/v34/instrucciones_dot_normal_preview_2x.png"
        }
      },
      "build": {
        "op": "fit",
        "fit": "cover",
        "resample": "lanczos",
        "to": [
          28,
          28
        ]
      }
    },
    {
      "id": "ui_instrucciones_btn_primary_01",
      "output": "Assets/Art/UI/Instrucciones/ui_instrucciones_btn_primary_01.png",
      "px": [
        280,
        84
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
          "source": "Docs/art/ui/instrucciones/src/ui_instrucciones_btn_primary_01.svg",
          "viewBox": "0 0 280 84"
        },
        "raster": {
          "tool": "Google Chrome 159.0.8154.112 headless --screenshot (--default-background-color=00000000, --force-device-scale-factor=1)",
          "viewport": [
            560,
            168
          ],
          "approved_px": [
            560,
            168
          ],
          "scale": "2x"
        },
        "approved_piece": "Docs/art/ui/instrucciones/approved/ui_instrucciones_btn_primary_01@2x.png",
        "approved_sha256": "90eb10c5e80fad13ad7bad9ce65a2cd85aff73747fdc0081640a44729af5d405",
        "approval": {
          "state": "approved",
          "approved_by": "maintainer (auto-delegated)",
          "date": "2026-12-19",
          "review_url": "https://luisplata.github.io/MatchBall/v34/instrucciones_btn_primary_preview_2x.png"
        }
      },
      "build": {
        "op": "fit",
        "fit": "cover",
        "resample": "lanczos",
        "to": [
          280,
          84
        ]
      }
    },
    {
      "id": "ui_instrucciones_btn_skip_01",
      "output": "Assets/Art/UI/Instrucciones/ui_instrucciones_btn_skip_01.png",
      "px": [
        120,
        56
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
          "source": "Docs/art/ui/instrucciones/src/ui_instrucciones_btn_skip_01.svg",
          "viewBox": "0 0 120 56"
        },
        "raster": {
          "tool": "Google Chrome 159.0.8154.112 headless --screenshot (--default-background-color=00000000, --force-device-scale-factor=1)",
          "viewport": [
            240,
            112
          ],
          "approved_px": [
            240,
            112
          ],
          "scale": "2x"
        },
        "approved_piece": "Docs/art/ui/instrucciones/approved/ui_instrucciones_btn_skip_01@2x.png",
        "approved_sha256": "28ff7ea549b5b674d7b1609d1ef90ebde9ebea10d02a5330103f123d3197fd50",
        "approval": {
          "state": "approved",
          "approved_by": "maintainer (auto-delegated)",
          "date": "2026-12-19",
          "review_url": "https://luisplata.github.io/MatchBall/v34/instrucciones_btn_skip_preview_2x.png"
        }
      },
      "build": {
        "op": "fit",
        "fit": "cover",
        "resample": "lanczos",
        "to": [
          120,
          56
        ]
      }
    },
    {
      "id": "ui_instrucciones_danger_strip_01",
      "output": "Assets/Art/UI/Instrucciones/ui_instrucciones_danger_strip_01.png",
      "px": [
        352,
        44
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
          "source": "Docs/art/ui/instrucciones/src/ui_instrucciones_danger_strip_01.svg",
          "viewBox": "0 0 352 44"
        },
        "raster": {
          "tool": "Google Chrome 159.0.8154.112 headless --screenshot (--default-background-color=00000000, --force-device-scale-factor=1)",
          "viewport": [
            704,
            88
          ],
          "approved_px": [
            704,
            88
          ],
          "scale": "2x"
        },
        "approved_piece": "Docs/art/ui/instrucciones/approved/ui_instrucciones_danger_strip_01@2x.png",
        "approved_sha256": "4d4c2bdbcfd083b5b98e0de941c714f02783d8b3cd43d914d0d6636767b2e464",
        "approval": {
          "state": "approved",
          "approved_by": "maintainer (auto-delegated)",
          "date": "2026-12-19",
          "review_url": "https://luisplata.github.io/MatchBall/v34/instrucciones_danger_strip_preview_2x.png"
        }
      },
      "build": {
        "op": "fit",
        "fit": "cover",
        "resample": "lanczos",
        "to": [
          352,
          44
        ]
      }
    }
  ],
  "nodes": [
    {
      "piece": "ui_instrucciones_dim_01",
      "go": 7621761625255765950,
      "path": "TutorialOverlay/Dim",
      "component": "Image",
      "file_id": 8739603602417464757,
      "field": "m_Sprite",
      "file_id_ref": 21300000,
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
      "color": [
        1,
        1,
        1,
        0.8
      ],
      "preserveAspect": 0
    },
    {
      "piece": "ui_instrucciones_panel_01",
      "go": 1900076388516626569,
      "path": "TutorialOverlay/Panel/Bubble",
      "component": "Image",
      "file_id": 3027242272832308690,
      "field": "m_Sprite",
      "file_id_ref": 21300000,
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
      "color": [
        1,
        1,
        1,
        1
      ],
      "preserveAspect": 0
    },
    {
      "piece": "ui_instrucciones_hand_left_01",
      "go": 1018957886269993720,
      "path": "TutorialOverlay/CalloutLeft/Hand",
      "component": "Image",
      "file_id": 1941503207372006211,
      "field": "m_Sprite",
      "file_id_ref": 21300000,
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
      "color": [
        1,
        1,
        1,
        1
      ],
      "preserveAspect": 1
    },
    {
      "piece": "ui_instrucciones_hand_right_01",
      "go": 7012355084969676208,
      "path": "TutorialOverlay/CalloutRight/Hand",
      "component": "Image",
      "file_id": 928973077122679890,
      "field": "m_Sprite",
      "file_id_ref": 21300000,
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
      "color": [
        1,
        1,
        1,
        1
      ],
      "preserveAspect": 1
    },
    {
      "piece": "ui_instrucciones_dot_active_01",
      "go": 4928309408618652538,
      "path": "TutorialOverlay/Panel/Dots/Dot_0",
      "component": "Image",
      "file_id": 1022664092732874352,
      "field": "m_Sprite",
      "file_id_ref": 21300000,
      "rect": {
        "anchorMin": [
          0,
          0.5
        ],
        "anchorMax": [
          0,
          0.5
        ],
        "pos": [
          0,
          0
        ],
        "sizeDelta": [
          28,
          28
        ],
        "pivot": [
          0,
          0.5
        ]
      },
      "color": [
        1,
        1,
        1,
        1
      ],
      "preserveAspect": 0
    },
    {
      "piece": "ui_instrucciones_dot_normal_01",
      "go": 889755736205189462,
      "path": "TutorialOverlay/Panel/Dots/Dot_1",
      "component": "Image",
      "file_id": 4234698975584585765,
      "field": "m_Sprite",
      "file_id_ref": 21300000,
      "rect": {
        "anchorMin": [
          0,
          0.5
        ],
        "anchorMax": [
          0,
          0.5
        ],
        "pos": [
          40,
          0
        ],
        "sizeDelta": [
          28,
          28
        ],
        "pivot": [
          0,
          0.5
        ]
      },
      "color": [
        1,
        1,
        1,
        0.45
      ],
      "preserveAspect": 0
    },
    {
      "piece": "ui_instrucciones_dot_normal_01",
      "go": 2276544592066286586,
      "path": "TutorialOverlay/Panel/Dots/Dot_2",
      "component": "Image",
      "file_id": 2113532530737673104,
      "field": "m_Sprite",
      "file_id_ref": 21300000,
      "rect": {
        "anchorMin": [
          0,
          0.5
        ],
        "anchorMax": [
          0,
          0.5
        ],
        "pos": [
          80,
          0
        ],
        "sizeDelta": [
          28,
          28
        ],
        "pivot": [
          0,
          0.5
        ]
      },
      "color": [
        1,
        1,
        1,
        0.45
      ],
      "preserveAspect": 0
    },
    {
      "piece": "ui_instrucciones_dot_normal_01",
      "go": 5417180094209506432,
      "path": "TutorialOverlay/Panel/Dots/Dot_3",
      "component": "Image",
      "file_id": 2314898244210870747,
      "field": "m_Sprite",
      "file_id_ref": 21300000,
      "rect": {
        "anchorMin": [
          0,
          0.5
        ],
        "anchorMax": [
          0,
          0.5
        ],
        "pos": [
          120,
          0
        ],
        "sizeDelta": [
          28,
          28
        ],
        "pivot": [
          0,
          0.5
        ]
      },
      "color": [
        1,
        1,
        1,
        0.45
      ],
      "preserveAspect": 0
    },
    {
      "piece": "ui_instrucciones_btn_primary_01",
      "go": 4457656854360951806,
      "path": "TutorialOverlay/Panel/CloseGroup/ContinueButton",
      "component": "Image",
      "file_id": 590936865342566279,
      "field": "m_Sprite",
      "file_id_ref": 21300000,
      "rect": {
        "anchorMin": [
          0.5,
          0
        ],
        "anchorMax": [
          0.5,
          0
        ],
        "pos": [
          0,
          84
        ],
        "sizeDelta": [
          280,
          84
        ],
        "pivot": [
          0.5,
          0
        ]
      },
      "color": [
        1,
        1,
        1,
        1
      ],
      "preserveAspect": 0,
      "button": {
        "component": 4086706853667476754,
        "transition": 1,
        "targetGraphic": 590936865342566279
      },
      "label": {
        "go": 4165461720082522356,
        "component": 5505395346481263857,
        "text": "Continuar",
        "color": [
          0.1019608,
          0.054902,
          0.0627451,
          1
        ],
        "fontSize": 34,
        "fontStyle": 0
      }
    },
    {
      "piece": "ui_instrucciones_btn_skip_01",
      "go": 2316709539209576461,
      "path": "TutorialOverlay/SkipButton",
      "component": "Image",
      "file_id": 1100729603197301960,
      "field": "m_Sprite",
      "file_id_ref": 21300000,
      "rect": {
        "anchorMin": [
          0,
          0
        ],
        "anchorMax": [
          0,
          0
        ],
        "pos": [
          485,
          348
        ],
        "sizeDelta": [
          120,
          56
        ],
        "pivot": [
          0,
          0
        ]
      },
      "color": [
        1,
        1,
        1,
        1
      ],
      "preserveAspect": 0,
      "button": {
        "component": 5447794708292514440,
        "transition": 1,
        "targetGraphic": 1100729603197301960
      },
      "label": {
        "go": 6262123297273727829,
        "component": 5101611217129305673,
        "text": "Saltar",
        "color": [
          0.1019608,
          0.054902,
          0.0627451,
          1
        ],
        "fontSize": 26,
        "fontStyle": 0
      }
    },
    {
      "piece": "ui_instrucciones_btn_primary_01",
      "go": 9130509667374157015,
      "path": "TutorialOverlay/RetryPanel/RetryButton",
      "component": "Image",
      "file_id": 2939659829164936873,
      "field": "m_Sprite",
      "file_id_ref": 21300000,
      "rect": {
        "anchorMin": [
          0.5,
          0
        ],
        "anchorMax": [
          0.5,
          0
        ],
        "pos": [
          0,
          16
        ],
        "sizeDelta": [
          280,
          84
        ],
        "pivot": [
          0.5,
          0
        ]
      },
      "color": [
        1,
        1,
        1,
        1
      ],
      "preserveAspect": 0,
      "button": {
        "component": 3227184629831050630,
        "transition": 1,
        "targetGraphic": 2939659829164936873
      },
      "label": {
        "go": 8915793196946236084,
        "component": 5751925299225039398,
        "text": "Reintentar",
        "color": [
          0.1019608,
          0.054902,
          0.0627451,
          1
        ],
        "fontSize": 34,
        "fontStyle": 0
      }
    },
    {
      "piece": "ui_instrucciones_panel_retry_01",
      "go": 4251471106717330118,
      "path": "TutorialOverlay/RetryPanel",
      "component": "Image",
      "file_id": 6698048957423656483,
      "field": "m_Sprite",
      "file_id_ref": 21300000,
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
          780,
          420
        ],
        "pivot": [
          0.5,
          0.5
        ]
      },
      "color": [
        1,
        1,
        1,
        1
      ],
      "preserveAspect": 0
    },
    {
      "piece": "ui_instrucciones_danger_strip_01",
      "go": 6347447152628062142,
      "path": "TutorialOverlay/Panel/DangerStrip",
      "component": "Image",
      "file_id": 779583714655960875,
      "field": "m_Sprite",
      "file_id_ref": 21300000,
      "rect": {
        "anchorMin": [
          0.5,
          0
        ],
        "anchorMax": [
          0.5,
          0
        ],
        "pos": [
          0,
          176
        ],
        "sizeDelta": [
          352,
          44
        ],
        "pivot": [
          0.5,
          0
        ]
      },
      "color": [
        1,
        1,
        1,
        1
      ],
      "preserveAspect": 0
    }
  ],
  "invariants": {
    "forbidden_guids_in_scene": [
      "863b4b81ce0514543974a718a796ebc5",
      "ea7430d8aa8a3db41a3301266cb02879",
      "b2a562264b9c71c43bc9f943c1fa1b29",
      "d6ebb28f115f8dc4baf2bc53e8eef658",
      "dd2ecba043c8cda479ecb6e14201b1d1",
      "aeeb830900ceb374694d5d74224f8718",
      "302a5116cbbd2924dba9437f034e405b",
      "ab761922c6d7e1c4caafa17fd945cd56",
      "467cf0f7d93ad484f924dc4942cad1fb",
      "562e40b12da1b28408d61b5c15d86956",
      "65525385632ce734997c5a797572032e",
      "590b84a4d4ce224478d921144b60b83e",
      "c9c91e81526b34849a0d1776ef28c331",
      "41bb3e353b0bf6d4b9ee0f19ad40cf16",
      "664e6f0219444e84587269730c8f7adf"
    ],
    "preserve_docs": [
      303405104662621139,
      973537170855584060,
      4010557344208999346,
      757923142766289188,
      7588137669761517580,
      7473347558362500881,
      6464391718865314838,
      889755736205189462,
      5082944687165630908,
      8037615808675053192,
      4234698975584585765,
      1018957886269993720,
      5607111842621398112,
      8491895221785434759,
      1941503207372006211,
      1900076388516626569,
      3902682013180244638,
      8301868620018999073,
      3027242272832308690,
      2276544592066286586,
      3624215658062857660,
      5242207130845751357,
      2113532530737673104,
      2316709539209576461,
      1418559069081457637,
      677894736729140323,
      1100729603197301960,
      5447794708292514440,
      2526302149246005756,
      4955303801583440402,
      5008213805256340598,
      4003894568879202951,
      3309154505232282363,
      414761934447210953,
      7486628569046726697,
      3311523277667181139,
      1837776809831231795,
      876467969240511893,
      8810390603192616064,
      3437664163054179814,
      5310786280532668585,
      491664675089914675,
      1670832123521988866,
      3682397341760913066,
      4290393443804742607,
      7736875182784880659,
      4780639137176974728,
      4165461720082522356,
      7496546220891055239,
      435196406423496422,
      5505395346481263857,
      4251471106717330118,
      7085574977419753307,
      2281884835910517762,
      6698048957423656483,
      4457656854360951806,
      5297445231736072913,
      6740300785846722926,
      590936865342566279,
      4086706853667476754,
      4928309408618652538,
      5644731914242007935,
      4199784384451555429,
      1022664092732874352,
      4978908966415710441,
      245724493130817366,
      7327069118765426343,
      4682586008237031948,
      5274937138395539921,
      6459897833780294625,
      8696153629892625667,
      2153091831065623802,
      5417180094209506432,
      2627287470877647461,
      5652270979246857072,
      2314898244210870747,
      5790157372671677222,
      8705056747597983986,
      1172851367751357015,
      5905250952819799768,
      5880498828745827937,
      9150734783025712698,
      8992788223302005032,
      5892417229331618945,
      3552927574458176073,
      7345463984005827448,
      1178309143210082036,
      5936921594534668736,
      5022965801877882773,
      4665463803245520098,
      3205427544812125227,
      5979566128009877708,
      5533841887918440321,
      3100643376467502573,
      4061599916957036839,
      6262123297273727829,
      7571668194425050307,
      6297972518475621753,
      5101611217129305673,
      6347447152628062142,
      2904922491564353802,
      1480529148642822242,
      779583714655960875,
      6598372961474145598,
      8152077748291418443,
      727317757276726084,
      8066856489019132776,
      6644272559710850008,
      5678708164331310098,
      8304953078450824553,
      9059094029704804668,
      7012355084969676208,
      5956595300050711283,
      6115978224390553323,
      928973077122679890,
      7135022151762106492,
      8095446718645323912,
      7795800769372068796,
      6350722414042574695,
      7621761625255765950,
      1467148983376518067,
      7225545506628468602,
      8739603602417464757,
      7710000000000000001,
      7710000000000000002,
      7710000000000000003,
      7710000000000000004,
      7983852820477629555,
      5475672357257100270,
      7800985252175399286,
      5031446232257620399,
      8915793196946236084,
      6658067850509990256,
      78586483932554729,
      5751925299225039398,
      8934583501607185092,
      2326116451435522161,
      1249392339177978322,
      9130509667374157015,
      4408858448171185278,
      788268017701742056,
      2939659829164936873,
      3227184629831050630
    ],
    "expected_fields": {
      "7473347558362500881": {
        "dim": "{fileID: 8739603602417464757}",
        "panel": "{fileID: 9150734783025712698}",
        "tail": "{fileID: 4955303801583440402}",
        "retryPanel": "{fileID: 4251471106717330118}",
        "dropGroup": "{fileID: 4978908966415710441}",
        "matchGroup": "{fileID: 6598372961474145598}",
        "balanceGroup": "{fileID: 5936921594534668736}",
        "closeGroup": "{fileID: 5790157372671677222}",
        "dots": "{fileID: 4010557344208999346}",
        "calloutLeft": "{fileID: 7486628569046726697}",
        "calloutRight": "{fileID: 1249392339177978322}",
        "dangerHint": "{fileID: 6347447152628062142}",
        "skipButton": "{fileID: 5447794708292514440}",
        "continueButton": "{fileID: 4086706853667476754}",
        "retryButton": "{fileID: 3227184629831050630}"
      },
      "6464391718865314838": {
        "overlay": "{fileID: 7473347558362500881}",
        "graphicsDelaySeconds": "1.2"
      },
      "757923142766289188": {
        "m_IsActive": "1"
      },
      "5880498828745827937": {
        "m_IsActive": "0"
      },
      "4251471106717330118": {
        "m_IsActive": "0"
      },
      "7621761625255765950": {
        "m_IsActive": "0"
      },
      "6347447152628062142": {
        "m_IsActive": "0"
      },
      "2316709539209576461": {
        "m_IsActive": "0"
      },
      "7571668194425050307": {
        "m_AnchorMin": "{x: 0, y: 0}",
        "m_AnchorMax": "{x: 0.68, y: 1}",
        "m_AnchoredPosition": "{x: 0, y: 0}",
        "m_SizeDelta": "{x: 0, y: 0}",
        "m_Pivot": "{x: 0.5, y: 0.5}"
      },
      "5101611217129305673": {
        "m_text": "Saltar",
        "m_fontSize": "26",
        "m_fontSizeBase": "26",
        "m_fontColor": "{r: 0.1019608, g: 0.054902, b: 0.0627451, a: 1}",
        "m_fontAsset": "{fileID: 11400000, guid: e8d387e46e6028b44be7d3f70cf99724, type: 2}",
        "m_sharedMaterial": "{fileID: 2606188074476775290, guid: e8d387e46e6028b44be7d3f70cf99724, type: 2}"
      },
      "5505395346481263857": {
        "m_text": "Continuar",
        "m_fontSize": "34",
        "m_fontColor": "{r: 0.1019608, g: 0.054902, b: 0.0627451, a: 1}",
        "m_fontAsset": "{fileID: 11400000, guid: e8d387e46e6028b44be7d3f70cf99724, type: 2}",
        "m_sharedMaterial": "{fileID: 2606188074476775290, guid: e8d387e46e6028b44be7d3f70cf99724, type: 2}"
      },
      "5751925299225039398": {
        "m_text": "Reintentar",
        "m_fontSize": "34",
        "m_fontColor": "{r: 0.1019608, g: 0.054902, b: 0.0627451, a: 1}",
        "m_fontAsset": "{fileID: 11400000, guid: e8d387e46e6028b44be7d3f70cf99724, type: 2}",
        "m_sharedMaterial": "{fileID: 2606188074476775290, guid: e8d387e46e6028b44be7d3f70cf99724, type: 2}"
      },
      "4003894568879202951": {
        "m_Enabled": "0"
      },
      "5447794708292514440": {
        "m_Transition": "1",
        "m_PressedSprite": "{fileID: 0}",
        "m_HighlightedSprite": "{fileID: 0}",
        "m_SelectedSprite": "{fileID: 0}",
        "m_DisabledSprite": "{fileID: 0}",
        "m_Interactable": "1"
      },
      "4086706853667476754": {
        "m_Transition": "1",
        "m_PressedSprite": "{fileID: 0}",
        "m_HighlightedSprite": "{fileID: 0}",
        "m_SelectedSprite": "{fileID: 0}",
        "m_DisabledSprite": "{fileID: 0}",
        "m_Interactable": "1"
      },
      "3227184629831050630": {
        "m_Transition": "1",
        "m_PressedSprite": "{fileID: 0}",
        "m_HighlightedSprite": "{fileID: 0}",
        "m_SelectedSprite": "{fileID: 0}",
        "m_DisabledSprite": "{fileID: 0}",
        "m_Interactable": "1"
      },
      "4010557344208999346": {
        "doneColor": "{r: 1, g: 1, b: 1, a: 0.8}",
        "activeColor": "{r: 1, g: 1, b: 1, a: 1}",
        "normalColor": "{r: 1, g: 1, b: 1, a: 0.45}"
      },
      "1670832123521988866": {
        "m_fontAsset": "{fileID: 11400000, guid: e8d387e46e6028b44be7d3f70cf99724, type: 2}",
        "m_sharedMaterial": "{fileID: 2606188074476775290, guid: e8d387e46e6028b44be7d3f70cf99724, type: 2}"
      },
      "4780639137176974728": {
        "m_fontAsset": "{fileID: 11400000, guid: e8d387e46e6028b44be7d3f70cf99724, type: 2}",
        "m_sharedMaterial": "{fileID: 2606188074476775290, guid: e8d387e46e6028b44be7d3f70cf99724, type: 2}"
      },
      "2153091831065623802": {
        "m_fontAsset": "{fileID: 11400000, guid: e8d387e46e6028b44be7d3f70cf99724, type: 2}",
        "m_sharedMaterial": "{fileID: 2606188074476775290, guid: e8d387e46e6028b44be7d3f70cf99724, type: 2}"
      },
      "1178309143210082036": {
        "m_fontAsset": "{fileID: 11400000, guid: e8d387e46e6028b44be7d3f70cf99724, type: 2}",
        "m_sharedMaterial": "{fileID: 2606188074476775290, guid: e8d387e46e6028b44be7d3f70cf99724, type: 2}"
      },
      "9059094029704804668": {
        "m_fontAsset": "{fileID: 11400000, guid: e8d387e46e6028b44be7d3f70cf99724, type: 2}",
        "m_sharedMaterial": "{fileID: 2606188074476775290, guid: e8d387e46e6028b44be7d3f70cf99724, type: 2}"
      },
      "6350722414042574695": {
        "m_fontAsset": "{fileID: 11400000, guid: e8d387e46e6028b44be7d3f70cf99724, type: 2}",
        "m_sharedMaterial": "{fileID: 2606188074476775290, guid: e8d387e46e6028b44be7d3f70cf99724, type: 2}"
      },
      "7710000000000000004": {
        "m_fontAsset": "{fileID: 11400000, guid: e8d387e46e6028b44be7d3f70cf99724, type: 2}",
        "m_sharedMaterial": "{fileID: 2606188074476775290, guid: e8d387e46e6028b44be7d3f70cf99724, type: 2}"
      },
      "5031446232257620399": {
        "m_fontAsset": "{fileID: 11400000, guid: e8d387e46e6028b44be7d3f70cf99724, type: 2}",
        "m_sharedMaterial": "{fileID: 2606188074476775290, guid: e8d387e46e6028b44be7d3f70cf99724, type: 2}"
      }
    },
    "sprite_fields": {
      "4010557344208999346": {
        "doneSprite": "ui_instrucciones_dot_done_01",
        "activeSprite": "ui_instrucciones_dot_active_01",
        "normalSprite": "ui_instrucciones_dot_normal_01"
      }
    },
    "inactive_gos": [
      7621761625255765950,
      5880498828745827937,
      4251471106717330118,
      3309154505232282363,
      8934583501607185092,
      2316709539209576461,
      6347447152628062142
    ],
    "canvases": [],
    "tap_sfx_markers": []
  },
  "capture": {
    "fresh_dir": "Temp/screen-captures/instrucciones",
    "baseline_dir": "Docs/art/verify/instrucciones/capture",
    "sizes": [
      "900x1900",
      "900x1600",
      "900x1950"
    ],
    "stage": {
      "backdrop_piece": "ui_instrucciones_backdrop_01",
      "background": [
        0.02,
        0.01,
        0.02
      ]
    },
    "states": [
      {
        "id": "step_drop",
        "show": [
          "TutorialOverlay/Panel",
          "TutorialOverlay/SkipButton",
          "TutorialOverlay/CalloutLeft"
        ],
        "hide": [
          "TutorialOverlay/Panel/MatchGroup",
          "TutorialOverlay/Panel/BalanceGroup",
          "TutorialOverlay/Panel/CloseGroup"
        ],
        "place": [
          {
            "go": "TutorialOverlay/CalloutLeft",
            "anchoredPosition": [
              -320,
              -150
            ]
          }
        ]
      },
      {
        "id": "step_balance",
        "show": [
          "TutorialOverlay/CalloutRight",
          "TutorialOverlay/Panel/BalanceGroup"
        ],
        "hide": [
          "TutorialOverlay/CalloutLeft",
          "TutorialOverlay/Panel/DropGroup"
        ],
        "place": [
          {
            "go": "TutorialOverlay/CalloutRight",
            "anchoredPosition": [
              320,
              -150
            ]
          }
        ]
      },
      {
        "id": "step_close",
        "show": [
          "TutorialOverlay/Dim",
          "TutorialOverlay/Panel/CloseGroup"
        ],
        "hide": [
          "TutorialOverlay/Panel/BalanceGroup",
          "TutorialOverlay/CalloutRight"
        ]
      },
      {
        "id": "retry",
        "show": [
          "TutorialOverlay/RetryPanel"
        ],
        "hide": [
          "TutorialOverlay/Panel"
        ]
      }
    ],
    "diff": {
      "pixel_tolerance": 16,
      "bad_ratio_max": 0.005,
      "mean_abs_max": 2.0
    },
    "probes": [
      {
        "state": "step_drop",
        "rect": [
          -365,
          680,
          70,
          70
        ],
        "rgb": [
          [
            150,
            255
          ],
          [
            0,
            120
          ],
          [
            30,
            115
          ]
        ],
        "min_fraction": 0.9,
        "why": "backdrop composite magenta blob top-left (stage backdrop visible around the bubble)"
      },
      {
        "state": "step_drop",
        "rect": [
          211,
          33,
          160,
          8
        ],
        "rgb": [
          [
            15,
            40
          ],
          [
            8,
            25
          ],
          [
            10,
            30
          ]
        ],
        "min_fraction": 0.9,
        "why": "panel ink frame band on top of the bubble (#1A0F13)"
      },
      {
        "state": "step_drop",
        "rect": [
          211,
          41,
          80,
          3
        ],
        "rgb": [
          [
            45,
            75
          ],
          [
            30,
            55
          ],
          [
            45,
            78
          ]
        ],
        "min_fraction": 0.9,
        "why": "panel outer plum body (#382739-ish) above the ink frame"
      },
      {
        "state": "step_drop",
        "rect": [
          75,
          0,
          60,
          32
        ],
        "rgb": [
          [
            45,
            85
          ],
          [
            30,
            62
          ],
          [
            46,
            82
          ]
        ],
        "min_fraction": 0.9,
        "why": "inner plum screen with soft bokeh, left of the dots and above the copy"
      },
      {
        "state": "step_drop",
        "rect": [
          153,
          2,
          12,
          12
        ],
        "rgb": [
          [
            180,
            235
          ],
          [
            10,
            45
          ],
          [
            60,
            115
          ]
        ],
        "min_fraction": 0.9,
        "why": "Dot_0 active sprite (magenta #D21F5B) in edit mode (no TutorialStepDots override)"
      },
      {
        "state": "step_drop",
        "rect": [
          191,
          6,
          16,
          16
        ],
        "rgb": [
          [
            45,
            80
          ],
          [
            75,
            120
          ],
          [
            88,
            135
          ]
        ],
        "min_fraction": 0.9,
        "why": "Dot_1 normal sprite (teal #369AA3) tinted alpha 0.45 over the plum screen"
      },
      {
        "state": "step_drop",
        "rect": [
          271,
          6,
          16,
          16
        ],
        "rgb": [
          [
            45,
            80
          ],
          [
            75,
            120
          ],
          [
            88,
            135
          ]
        ],
        "min_fraction": 0.9,
        "why": "Dot_3 normal sprite (teal #369AA3) tinted alpha 0.45 over the plum screen"
      },
      {
        "state": "step_drop",
        "rect": [
          -320,
          -162,
          20,
          12
        ],
        "rgb": [
          [
            8,
            45
          ],
          [
            130,
            180
          ],
          [
            140,
            185
          ]
        ],
        "min_fraction": 0.9,
        "why": "left hand palm teal (#1696A1) inside CalloutLeft placed at [-320,-150]"
      },
      {
        "state": "step_balance",
        "rect": [
          320,
          -162,
          20,
          12
        ],
        "rgb": [
          [
            8,
            45
          ],
          [
            130,
            180
          ],
          [
            140,
            185
          ]
        ],
        "min_fraction": 0.9,
        "why": "right hand palm teal (real mirror piece) inside CalloutRight placed at [320,-150]"
      },
      {
        "state": "step_balance",
        "rect": [
          320,
          -298,
          80,
          8
        ],
        "rgb": [
          [
            14,
            34
          ],
          [
            14,
            34
          ],
          [
            24,
            48
          ]
        ],
        "min_fraction": 0.9,
        "why": "caption pill plum strip (bottom band below the amber label glyphs)"
      },
      {
        "state": "step_close",
        "rect": [
          -365,
          680,
          70,
          70
        ],
        "rgb": [
          [
            40,
            95
          ],
          [
            2,
            35
          ],
          [
            12,
            55
          ]
        ],
        "min_fraction": 0.9,
        "why": "dim ink veil (alpha 0.8) over the backdrop magenta blob"
      },
      {
        "state": "step_close",
        "rect": [
          310,
          -350,
          32,
          44
        ],
        "rgb": [
          [
            200,
            255
          ],
          [
            80,
            160
          ],
          [
            0,
            70
          ]
        ],
        "min_fraction": 0.9,
        "why": "orange glossy Continue pill right side (outside the ink label glyphs)"
      },
      {
        "state": "retry",
        "rect": [
          -365,
          680,
          70,
          70
        ],
        "rgb": [
          [
            40,
            95
          ],
          [
            2,
            35
          ],
          [
            12,
            55
          ]
        ],
        "min_fraction": 0.9,
        "why": "dim ink veil over the backdrop magenta blob in the retry state"
      },
      {
        "state": "retry",
        "rect": [
          0,
          195,
          200,
          10
        ],
        "rgb": [
          [
            15,
            40
          ],
          [
            8,
            25
          ],
          [
            10,
            30
          ]
        ],
        "min_fraction": 0.9,
        "why": "retry modal ink frame top band (#1A0F13)"
      },
      {
        "state": "retry",
        "rect": [
          -300,
          -50,
          60,
          40
        ],
        "rgb": [
          [
            45,
            82
          ],
          [
            30,
            58
          ],
          [
            46,
            80
          ]
        ],
        "min_fraction": 0.9,
        "why": "retry modal inner plum screen with soft bokeh, bottom-left free of copy and button"
      },
      {
        "state": "retry",
        "rect": [
          96,
          -152,
          36,
          44
        ],
        "rgb": [
          [
            200,
            255
          ],
          [
            80,
            160
          ],
          [
            0,
            70
          ]
        ],
        "min_fraction": 0.9,
        "why": "orange glossy Reintentar pill right side"
      },
      {
        "state": "retry",
        "rect": [
          -112,
          -152,
          40,
          48
        ],
        "rgb": [
          [
            200,
            255
          ],
          [
            80,
            160
          ],
          [
            0,
            70
          ]
        ],
        "min_fraction": 0.9,
        "why": "orange glossy Reintentar pill left side (outside the ink glyphs)"
      }
    ]
  }
}
```
