# Contrato de pantalla: Victory (Screen Kit v1.2)

Pantalla **Victory** (`Assets/Scenes/Game.unity`, quinto piloto del pipeline de UI sobre Screen Kit
v1.2). El contrato es este documento: prosa para humanos + un unico bloque cercado json (abajo) que
`build_screen.py` consume y que `check_screen.py` valida. El formato y las reglas viven en
`Docs/art/pipeline-ui-screens-v1.md`.

## Que cubre

- Escena: `Assets/Scenes/Game.unity` (build index 5). El panel de victoria es el subarbol
  `WinPanel` (`664787916`, `m_IsActive: 0`) hijo de `Canvas_UI` (`1564453749`; Canvas `1564453752`
  ScreenSpaceCamera, camara `519420031`, plane 100, sorting order 51, CanvasScaler `1564453751`
  `900x1900` match 0). 6 piezas nuevas en `Assets/Art/UI/Victory/` (`art_dir: "Victory"`), 6 nodos y
  1 extra sin pieza (TMP headline `VICTORY` en `TitlePlate`). `GameManager` (`1489016467`) conserva
  `youWinPanel: 664787916` y agrega reveal/guard en runtime sin serializados nuevos (ver Wiring).
- 6 nodos sobre el subarbol `WinPanel`:

  | Nodo | GO / Image | RT / componentes | path documentado | pieza |
  |---|---|---|---|---|
  | Backdrop (host = WinPanel) | `664787916` / `664787918` | RT `664787917` full-stretch (anchor 0..1, pos 0, size 0), AspectRatioFitter `1877100020` (EnvelopeParent 0.5625) | `Canvas_UI/WinPanel` | `ui_victory_backdrop_01` |
  | Title (nuevo) | `1877100001` / `1877100004` | RT `1877100002`, CR `1877100003` | `Canvas_UI/WinPanel/TitlePlate` | `ui_victory_title_01` |
  | Medallion (WinImage) | `1039755956` / `1039755958` | RT `1039755957`, CR `1039755959` | `Canvas_UI/WinPanel/WinImage` | `ui_victory_medallion_01` |
  | Coins (nuevo) | `1877100011` / `1877100014` | RT `1877100012`, CR `1877100013` | `Canvas_UI/WinPanel/Coins` | `ui_victory_coins_01` |
  | Primary (Continue) | `200802312` / `200802315` | RT `200802313`, Button `200802314`, CR `200802316`, TMP `2099411412` | `Canvas_UI/WinPanel/Continue` | `ui_victory_btn_primary_01` |
  | Secondary (Duplicate) | `1954591725` / `1954591728` | RT `1954591726`, Button `1954591727`, CR `1954591729`, TMP `1754454152` | `Canvas_UI/WinPanel/Duplicate` | `ui_victory_btn_secondary_01` |

- Extra sin pieza (TMP headline, P2a): `TitleText` (`1877100031` / RT `1877100032` / CR `1877100033` /
  TMP `1877100034`), hijo de `TitlePlate` RT `1877100002` (su `1877100032` se anexa a `m_Children`
  de `1877100002`), local `(0, 10)` => canvas `(0, 569)` (centro de la zona liberada por la barra,
  slab naranja limpio; el design tabulaba local `(0,-10)` => canvas `(0,549)` con el signo de y
  invertido respecto del espacio local de Unity: el eje de la barra quitada es canvas 569), rect
  `600x96`, texto `"VICTORY"` 60 pt, brand font `MatchBallance Display SDF` (`m_fontAsset
  {fileID: 11400000, guid: e8d387e46e6028b44be7d3f70cf99724, type: 2}`, `m_sharedMaterial
  {fileID: 2606188074476775290, guid: e8d387e46e6028b44be7d3f70cf99724, type: 2}`), color ink
  `#1A0E10` (`m_fontColor32.rgba 437129471`, `m_fontColor {r: 0.1019608, g: 0.054902, b: 0.0627451,
  a: 1}`), H center `2` / V middle `512`, `m_RaycastTarget 0`, sin autosizing (`m_enableAutoSizing
  0`), `m_TextWrappingMode 1`, `m_overflowMode 0`; sin outline (contraste ink sobre naranja =
  6.79:1, mismo par que "Continue"). Fallback documentado si la SDF no renderizara en TMP:
  LiberationSans SDF bold conservando rect/pt/color. `TitlePlate` conserva su Image `1877100004`
  debajo del TMP.
- z-order del RT `664787917` (`m_Children`): WinImage/Medallion (`1039755957`), TitlePlate
  (`1877100002`), Coins (`1877100012`), Continue/Primary (`200802313`), Duplicate/Secondary
  (`1954591726`). El backdrop es el Image del propio WinPanel (detras de sus hijos).
- Posiciones de diseno (canvas 900x1900 centrado, anclas y pivot 0.5): Title pos `(0, 559)` size
  `750x286`; Medallion pos `(0, 86.5)` size `657x657`; Coins pos `(0, -365)` size `562x180`;
  Primary pos `(0, -568.5)` size `552x157`; Secondary pos `(0, -709.4)` size `292x88`.
- Comportamiento preservado (AD-3/AD-5/AD-6): `Continue` dispara `GameManager.RestartApplication`
  (1 llamada persistente, mode 1) y su label TMP conserva `"Continue"` 50 pt con color ink
  `#1A0E10` (0.1019608, 0.054902, 0.0627451, 1); `Duplicate` conserva sus 2 llamadas
  (`GameManager.DuplcateCoins` y `GameObject.SetActive(false)` sobre `1954591725`) y su label TMP
  `"Duplicate coins"` baja a 32 pt bone-light `#FBE6D3` (0.9843137, 0.9019608, 0.827451, 1) para
  caber en la pill 292x88 (~220 u de ancho con la brand font, margen ~36 u por lado). Ambos
  labels en **MatchBallance Display SDF** Regular (S1b: `m_fontAsset` `{fileID: 11400000, guid:
  e8d387e46e6028b44be7d3f70cf99724, type: 2}`, `m_sharedMaterial` default de marca `{fileID:
  2606188074476775290, guid: e8d387e46e6028b44be7d3f70cf99724, type: 2}`, `m_fontStyle 0`; sin
  retune de tamano: brand Regular iguala la altura de mayusculas de LiberationSans Regular y
  suma ~2-4% de avance), con `m_RaycastTarget 0`; las Images de los botones conservan raycast
  1; el Image del backdrop
  (`664787918`) pasa a opaco con raycast 1 (modal). `RestartApplication` acredita el oro
  (`Player1.GetCoins() * _multiplier`) y carga `BallPass`; el monto no se muestra en el panel.
- El cableado de la escena se ejecuta en P2 (`Game.unity`); este contrato y el builder no tocan la
  escena.

## Referencia y aprobacion

- Concepto de referencia: `Docs/art/evidence/concepts/v14/victory.jpg` (v14, 562x1000, sha256
  `f6b2d08cea72e10061df22c5d85b7182f2d211dedcf1a0e39c39df03e22b70af`). Escala uniforme
  `s = 900/562 = 1.601423` (`x = (px - 281) * s`, `y = (500 - py) * s`) que mapea el concepto al
  safe core 900x1600 centrado con anclas/pivot (0.5, 0.5) en todos los nodos. Medidas por pixel
  (Pillow): placa naranja `#F17B10` con rim hot-pink `#EC0E4D` y barra bone `#FBE6D3` (la barra
  del concepto se retiro del SVG el 2026-12-21; ver Titulo sin barra); medallon
  con anillo trenzado teal/magenta/bone y disco plum `#46324F`; 3 tokens con anillos hot-pink/
  naranja-dorado/teal y nucleo dorado; pill primaria naranja glossy; pill secundaria bicolor
  plum/teal. Sin personaje y sin texto horneado en imagenes.
- Fondo `ui_victory_backdrop_01`: generado con Layer MCP en el workspace
  `f961d473-cc56-4193-aad7-e2a65c0d24f4` con el reference set `9c9955ea-f521-4fe1-b43e-9f11f699709d`
  (`matchballance-style-v1`, LoRA sobre flux), 1 corrida de 4 variantes a 1080x1920 (session
  `3d5bd0ef-2031-4902-a673-a0a1e9958393`, inference `88e230e5-7ddd-4566-bf64-fc2e89b77cc7`, base
  model `flux` auto-picked, modalidad image, batch_size 4; el prompt exacto esta en el json).
  Costo real **6.8 CU** (estimado 6.8; cap 24 CU; balance del workspace 333.43 -> 326.63 CU).
  Candidatos:

  | Slot | UUID | Archivo v24 | sha256 | Metricas (esquinas/borde/centro/MAD) | Estado |
  |---|---|---|---|---|---|
  | a | `aef4b2f3-10eb-4bba-aabb-9c8fd740baea` | `bg_candidate_a_aef4b2f3.png` | `3b5eb286372877791b2ef5292e348675e7636deb583eaca8b193c136b0b49d6e` | corners_blob 0.655; band_blob 0.339; ring_contrast 81.08; centro 40% RGB (34.0, 15.2, 39.6) lum 23.6; center_blob 0.000; strip centro blob 0.018; MAD 60.55 | **elegido** |
  | b | `3dec2ae6-3f52-4c43-9950-d1c6616ce578` | `bg_candidate_b_3dec2ae6.png` | `85351cfbf6072497e86d12fade1a22ce7770890c5addef3688184dfd4a294914` | corners_blob 0.439; band_blob 0.192; ring_contrast 65.48; centro 40% RGB (40.3, 10.2, 39.1) lum 22.5; center_blob 0.000; strip centro blob 0.003; MAD 58.92 | candidato |
  | c | `9fd2154c-f020-4fb6-bee3-437cefdbb2e3` | `bg_candidate_c_9fd2154c.png` | `b653164504d83cd780aca40d67d5a7bce85ff9c788a02db9b6e6ac9d424f43e0` | corners_blob 0.613; band_blob 0.275; ring_contrast 76.13; centro 40% RGB (46.4, 11.4, 45.9) lum 25.8; center_blob 0.001; strip centro blob 0.006; MAD 58.26 | candidato |
  | d | `c67c509a-6f08-4d11-ac83-3131c243f949` | `bg_candidate_d_c67c509a.png` | `581e0314633d702661dd50c8189109359f0807571f1cfa832c41a60f3219a99b` | corners_blob 0.554; band_blob 0.205; ring_contrast 70.13; centro 40% RGB (64.8, 25.3, 61.8) lum 41.2; center_blob 0.002; strip centro blob 0.004; MAD 50.56 | candidato |

  Se eligio el candidato A (`aef4b2f3-10eb-4bba-aabb-9c8fd740baea`): mayor densidad de blobs en
  esquinas y bordes (corners_blob 0.655, band_blob 0.339, ring_contrast 81.08; splats magenta/
  teal/naranja con estrellas en las 4 esquinas), centro oscuro libre para el chrome (media RGB del
  40% central ~(34,15,40), lum 23.6, center_blob 0.000), sin placa/medallon/monedas/pills/texto/
  personaje/marco. El D tenia MAD menor (50.56) pero un halo violeta brillante en el centro (lum
  41.2) y bordes mas pobres. Copia aprobada byte a byte en
  `Docs/art/ui/victory/approved/ui_victory_backdrop_01.png`, sha256
  `3b5eb286372877791b2ef5292e348675e7636deb583eaca8b193c136b0b49d6e`. PNG 1080x1920 RGB (opaco, alfa 255 implicito), sin chunks iCCP/gAMA (conserva
  el chunk caBX de procedencia C2PA de Layer).
- Fuentes SVG en `Docs/art/ui/victory/src/`: `ui_victory_title_01.svg` (viewBox `0 0 750 286`),
  `ui_victory_medallion_01.svg` (`0 0 657 657`), `ui_victory_coins_01.svg` (`0 0 562 180`),
  `ui_victory_btn_primary_01.svg` (`0 0 552 157`) y `ui_victory_btn_secondary_01.svg`
  (`0 0 292 88`); ninguno contiene elementos `text` ni `image` (todo el dibujo son paths/rects/
  circulos/elipses y gradientes/clips). Rasters aprobados @2x producidos con Google Chrome
  159.0.8154.112 headless (`--screenshot`, `--default-background-color=00000000`,
  `--force-device-scale-factor=1`, viewport/approved_px exactos 1500x572, 1314x1314, 1124x360,
  1104x314 y 584x176, wrapper HTML con `img` al tamano completo del viewport @2x) e ingeridos en
  `Docs/art/ui/victory/approved/`:
  `ui_victory_title_01@2x.png` sha256 `ba91ebe4a131c059954d489642aa7e872a23d2d1bd788fb78d8949c68513bfad`,
  `ui_victory_medallion_01@2x.png` sha256 `9101e97c15df33a30d637ac31979a94737ea443b48d0d8a5ca27f3a6935332bb`,
  `ui_victory_coins_01@2x.png` sha256 `f6985bb5e7ff0cd80c7aec65c19ab8d9536d5c6fa3182c1aec45189cf1ec2d5a`,
  `ui_victory_btn_primary_01@2x.png` sha256 `ac54b3ac56bfcecfeef3f00c440ac2578aad11a3a2a16fa807f1733903c26f79`,
  `ui_victory_btn_secondary_01@2x.png` sha256 `fe4c7a3c9ba25f674501cf4b6e520d54ce6d01bbc640d47f48bf50153bee4848`.
  Verificacion P1a (2026-12-21, title re-rasterizado tras quitar la barra): RGBA8, tamano exacto,
  4 esquinas alpha 0, bbox opaco >= 20% (cobertura 0.7846 / 0.6606 / 0.4999 / 0.9106 / 0.9114;
  bbox ancho x alto 0.9967x0.9895 / 0.916x0.916 / 0.996x0.994 / 0.993x0.975 / 0.993x0.977). El
  downscale 2x es exacto y sin recorte (`fit cover`, aspect identico). Nota: los polylines densos
  con `stroke-linejoin=round` en Chrome producian un borde alfa degradado por solapamiento de
  joins; el anillo trenzado y el swirl se emitieron como curvas cubicas (Catmull-Rom) para evitar
  el artefacto.
- Titulo sin barra (2026-12-21): `ui_victory_title_01` ya no declara `slot title` ni lleva barra
  placeholder; el rect de la barra bone-light `#FBE6D3` 398x66 (x176..574, y100..166, rx18) se
  retiro del SVG (reemplazo en el mismo piece id/path/px 750x286) y la zona queda como slab
  naranja limpio `#F17B10` con centro canvas (0, 569) para el TMP `"VICTORY"`. El candidato con
  barra (wave v24) queda superado. Las 3 barras bone-light 72x16 de las monedas siguen siendo
  decorativas (unicos slots placeholder). Textos en Unity: TMP `"VICTORY"` (nuevo, sobre la placa),
  `"Continue"` y `"Duplicate coins"` existentes; ningun texto horneado en arte.
- Aprobacion: maintainer con aprobacion delegada (`maintainer (auto-delegated)`). Piezas de
  2026-12-19; pagina de revision wave v24 `https://luisplata.github.io/MatchBall/v24/index.html`
  (backdrop: `https://luisplata.github.io/MatchBall/v24/bg_candidate_a_aef4b2f3.png`;
  SVG: `.../v24/victory_medallion_preview_2x.png`, `.../v24/victory_coins_preview_2x.png`,
  `.../v24/victory_btn_primary_preview_2x.png`, `.../v24/victory_btn_secondary_preview_2x.png`).
  `ui_victory_title_01` re-aprobado 2026-12-21 (sin barra): pagina de revision wave v63
  `https://luisplata.github.io/MatchBall/v63/index.html`, preview
  `https://luisplata.github.io/MatchBall/v63/resultados_victory_title_preview_2x.png`.

## Reglas de entrega

- `px_entrega` es el tamano final en Unity (`px` de la pieza); `max_tex <= 2048`; PNG RGBA8 (o
  RGB opaco para el backdrop) sin chunks ICC/gAMA.
- `.meta` canonico Unity 6 TextureImporter (plantilla de `Assets/Sprites/BG_V2.png.meta`):
  Single, PPU 100, pivot 0.5/0.5, border 0, maxTextureSize 2048, sin mipmaps, sRGB,
  alphaIsTransparency, Bilinear, calidad 50. GUID deterministico
  `md5("darkvoid.screenkit/v1:victory:{piece_id}")` en 8-4-4-4-12:
  backdrop `896ec97c-d719-4bd1-ee56-a74f5ee11395` (hex `896ec97cd7194bd1ee56a74f5ee11395`),
  title `ebee493d-5172-7e85-2e2e-8431fd22c778` (`ebee493d51727e852e2e8431fd22c778`),
  medallion `02397101-733a-10e3-94dd-376ef4395578` (`02397101733a10e394dd376ef4395578`),
  coins `791c9541-9827-c361-a003-cd124d4bc3c3` (`791c95419827c361a003cd124d4bc3c3`),
  primary `bf02044f-4f25-4654-37f7-9b18c6101675` (`bf02044f4f25465437f79b18c6101675`),
  secondary `51d883f1-8502-9525-de8f-93fb8fc1c99a` (`51d883f185029525de8f93fb8fc1c99a`).
- Ledger UI: `Docs/art/deliveries-ui-v1.csv` (`pieza,sha256,autor,fecha`), `autor` = source
  (`layer`/`svg`), `fecha` = fecha de la aprobacion (2026-12-19; `ui_victory_title_01`
  2026-12-21). Manifiesto: `Docs/art/screens/victory.build.json` (build P1a 2026-12-21 con
  `--ack-sha ui_victory_title_01`: 3 writes, segunda corrida 0 writes).
- Unicos slots placeholder: las 3 barras decorativas de monedas (el titulo ya no es placeholder).

## Wiring e invariantes

- WinPanel (`664787916`) pasa de `900x1600` centrado y velo dim a host del backdrop full-stretch
  (`m_AnchorMin {0,0}` / `m_AnchorMax {1,1}`, pos 0, size 0) + AspectRatioFitter `1877100020`
  (EnvelopeParent `m_AspectMode 4`, `m_AspectRatio 0.5625`, script `86710e43...`) para cubrir
  full-bleed en 9:19/9:16/9:20; su Image `664787918` pasa de velo dim `(0,0,0,0.6509804)` a
  backdrop opaco blanco `(1,1,1,1)` con sprite `896ec97cd7194bd1ee56a74f5ee11395`, `m_Type 0`, `m_PreserveAspect 1`,
  `m_RaycastTarget 1` (conserva modalidad). WinPanel y GameOverPanel (`1796818361`) y MessagesUI
  (`1267294489`) siguen inactivos (`inactive_gos`).
- `WinImage` (`1039755956`) -> medallon: RT `1039755957` pasa de stretch a centro `.5/.5` pos
  `(0, 86.5)` size `657x657`; Image `1039755958` cambia sprite a `02397101733a10e394dd376ef4395578` y
  `m_RaycastTarget 0`.
- `Continue` (`200802312`) -> pill primaria: RT `200802313` pos `(0, -568.5)` size `552x157`;
  Image `200802315` sprite `bf02044f4f25465437f79b18c6101675`, `m_Type 1->0`, `m_PreserveAspect 0->1`, raycast 1;
  Button `200802314` intacto; TMP `2099411412` `m_RaycastTarget 1->0`, `m_fontColor32.rgba
  437129471`, `m_fontColor {r: 0.1019608, g: 0.054902, b: 0.0627451, a: 1}`, fontSize/Base 50.
- `Duplicate` (`1954591725`) -> pill secundaria: RT `1954591726` pos `(0, -709.4)` size `292x88`;
  Image `1954591728` sprite `51d883f185029525de8f93fb8fc1c99a`, `m_Type 1->0`, `m_PreserveAspect 0->1`, raycast 1;
  Button `1954591727` intacto; TMP `1754454152` `m_RaycastTarget 1->0`, `m_fontColor32.rgba
  4226208767`, `m_fontColor {r: 0.9843137, g: 0.9019608, b: 0.827451, a: 1}`, fontSize/Base
  50->32.
- GOs nuevos: `TitlePlate` (`1877100001-004`) y `Coins` (`1877100011-014`) insertados en
  `m_Children` de `664787917` entre WinImage y Continue; `AspectRatioFitter` `1877100020` agregado a
  `m_Component` de `664787916`. En P2a se agrega `TitleText` (`1877100031-034`, GO/RT/CR/TMP) como
  hijo de `TitlePlate` RT `1877100002` (`m_Children [1877100032]`), con las 4 referencias TMP en
  `expected_fields` (`m_text VICTORY`, `m_fontAsset`/`m_sharedMaterial` brand SDF, `m_fontSize`/
  `m_fontSizeBase` 60, `rgba` 437129471, `m_fontColor` ink, alineacion 2/512, `m_RaycastTarget 0`,
  `m_enableAutoSizing 0`, `m_TextWrappingMode 1`, `m_overflowMode 0`).
- `forbidden_guids_in_scene`: `22486f0944983374f8fb33564b711d8f` (`YouWin.png` /
  `ui_result_win_01`, retirada). `Button_UI.png` (`8febf562...`) sigue compartida con MainMenu y el
  GameOverPanel (`Continue` `1096598809`, `Duplicate` `884172399`): NO es prohibida. La fuente TMP
  de LiberationSans (`8f586378...`) tampoco; la brand font `MatchBallance Display SDF`
  (`e8d387e46e6028b44be7d3f70cf99724`, primer uso en escena: `TitleText`) tampoco es legacy.
- `tap_sfx_markers`: vacio `[]` (en `Game.unity` no hay `SfxControllerClick` `ac9546b5...`,
  `SfxControllerClickDown` `ecc1bd80...` ni `UiTapSfxMarker`). Los botones de victoria no tienen
  bloque `button` en el contrato (AD-6): sus OnClick son persistentes (no `m_Calls: []`) y se
  congelan por `expected_fields` (`m_Transition`, `m_TargetGraphic`, `m_Interactable`) + probe
  edit-mode en P3.
- `preserve_docs`: 60 docs (Canvas_UI `1564453749-753`, WinPanel `664787916-919` + fitter
  `1877100020`, TitlePlate `1877100001-004`, TitleText `1877100031-034` (GO/RT/CR/TMP), Coins
  `1877100011-014`, WinImage `1039755956-959`, Continue `200802312-316` + TMP `2099411410-413`,
  Duplicate `1954591725-729` + TMP `1754454150-153`, GameManager `1489016466-468`, Main Camera
  `519420028/029/031/032/033`, GameOverPanel `1796818361-864`, MessagesUI `1267294489-492`). No
  incluye `240425793/240425794` (TutorialOverlay: instancia de prefab sin doc class-1 propia).
- `expected_fields` congela 29 docs (Canvas/CanvasScaler/Raycaster, WinPanel RT/Image/fitter,
  TitlePlate, TitleText GO/RT/CR/TMP (texto, brand font, tamano, color, alineacion, raycast,
  autosizing), Coins, WinImage, Continue Image/Button/TMP y Duplicate Image/Button/TMP (los 2
  labels TMP con brand font `m_fontAsset`/`m_sharedMaterial`, S1b), GameManager
  refs, camara orthographic, inactivos).
- El orden de `m_Children` no lo comprueba `doc_field` (multi-linea): se verifica en P3 por
  revision visual (z-order) y grep del bloque.
- C# reveal/guard (P2b, `Assets/Scripts/Spaguetti/Game/GameManager.cs`, +57 lineas, 0
  serializados nuevos): la rama PvE de `ResolveGameOver` llama `ShowResultPanel(youWinPanel)` /
  `ShowResultPanel(gameOverPanel)` en lugar de `SetActive(true)`. `ShowResultPanel` agrega (o
  reusa) un `CanvasGroup` en runtime al panel, lo deja `alpha 0`, `interactable false`,
  `blocksRaycasts true`, activa el panel y lanza `DOFade(1, 0.25 s)` unscaled;
  `ArmResultPanelAsync` espera `0.75 s` con `UniTask.Delay(..., DelayType.UnscaledDeltaTime,
  GetCancellationTokenOnDestroy)` y al vencer fuerza `alpha 1` (`DOTween.Kill`) e `interactable
  true`. Mientras dura la guarda Continue y Duplicate no responden (`Selectable.IsInteractable`
  honra `CanvasGroup.interactable`) sin tocar sus OnClick persistentes ni la logica de oro/XP/
  BallPass/musica; si la escena se descarga la espera se cancela (token de destroy). La rama PvP
  y el tutorial no cambian. `GameManager` `1489016467` conserva sus 3 refs congeladas.

## Limitaciones temporales

- A1: el titulo es un TMP `"VICTORY"` 60 pt ink con la brand font sobre la placa sin barra (P2a);
  las 3 monedas usan barras bone-light placeholder decorativas (no hay TMP de montos; no se
  inventa texto adicional ni localizacion). Fallback si la brand SDF no renderizara en TMP:
  LiberationSans SDF bold conservando rect/pt/color.
- A2: las 3 monedas y sus barras son decorativas; el oro ganado se acredita al Continuar
  (`AddCoinsAndLoadScene`) y se ve en BallPass, no en el panel.
- A3: el backdrop es una reinterpretacion Layer del concepto (paleta y composicion se mantienen,
  los splats no son identicos).
- A4: PvP local usa los mismos paneles `WinPanel`/`GameOverPanel` (P1-framed a proposito, portrait
  lock); la regla "resultado PvP en horizontal" queda fuera de alcance (mismo precedente que la
  exploracion).
- A5: aprobacion auto-delegada 2026-12-19; wave v24 produccion / v25-verify capturas;
  `v14/victory.jpg` referencia.
- A6: label `"Duplicate coins"` a 32 pt (en vez de 50) para entrar en la pill 292x88; continue
  50 pt en pill 552x157.
- A7: `GameManager` agrega reveal/guard en runtime (CanvasGroup runtime + DOTween/UniTask, 0
  campos serializados nuevos, 0 cambios al YAML de escena ni al doc `1489016467`); sin tocar
  `GameOverPanel`/`TutorialOverlay`/HUD (`Canvas_UI_In_Game`); sin reordenar paneles como Canvas
  roots; OnClick persistentes, oro/XP/BallPass/musica intactos.
- A8: retiro v1 documentado solo de `ui_result_win_01` (`Assets/Sprites/YouWin.png`): PNG y `.meta`
  quedan; `GameOver.png` queda para derrota; `Button_UI.png` y la fuente TMP siguen compartidas.
- A9: primer uso en escena de la brand font `MatchBallance Display SDF` (`e8d387...`, atlas
  estatico con A-Z) en `TitleText`; sin outline (contraste ink `#1A0E10` sobre naranja `#F17B10`
  = 6.79:1). El candidato de placa con barra (v24) queda superado por el reemplazo de 2026-12-21.

## Captura

- Estado unico `victory` (kit v1.2): `show: [1564453749, 664787916]` (Canvas_UI root + WinPanel
  hijo inactivo), `hide`: las 11 raices visuales de `Game.unity` (`873050376` Canvas_BG,
  `932947921` EventSystem, `1109489078` Virtual Camera, `1002574008` Canvas_UI_In_Game,
  `1594678063` Player (1), `413823414` Player (2), `1489016466` GameManager, `1860302738`
  InputPlayer, `1806038872` TimeLineToStart, `1424823045` CheckerOfBallsBalance, `1219948768`
  Matchballance_0). Quedan activos `Main Camera` (`519420028`, necesaria para `camera.Render()`) y
  los prefab roots no visuales (TutorialOverlay no dibuja en edit mode). `place` no-op sobre
  WinPanel: `[{"go": 664787916, "rect_file_id": 664787917, "anchoredPosition": [0, 0]}]`
  (ejercita la ruta v1.2 y restaura en `finally`).
- Tamanos: 900x1900, 900x1600, 900x1950; baselines
  `Docs/art/verify/victory/capture/victory_900x1900.png`, `victory_900x1600.png`,
  `victory_900x1950.png`; frescas en `Temp/screen-captures/victory/`.
- Tolerancias de diff iguales a Splash/Login/MainMenu/BallPass: `pixel_tolerance 16`,
  `bad_ratio_max 0.005`, `mean_abs_max 2.0`; sin hashes de captura (DRL-4).
- 15 probes, `min_fraction 0.9` (headline 0.14), rects nominales del design afinados en P1a
  contra los rasters aprobados y rangos medidos en P1a; confirmados sobre los 3 baselines en P3
  (ver `Docs/art/verify/victory/README.md`). El probe de la barra bone (zona liberada) se
  reemplazo por dos probes: cuerpo naranja en la zona liberada `[160,569,36,20]` (fraccion 1.000
  en los 3 tamanos) y cobertura de tinta del headline `[0,569,300,60]` (ink `#1A0E10`; medido en
  P3 sobre las 3 baselines TMP 0.2294 / 0.2229 / 0.2301 -> `min_fraction 0.14` = 0.2229 - 0.08);
  su rect mide el glifo TMP de la escena, no un raster. Los 3 probes de backdrop se midieron
  sobre
  `ui_victory_backdrop_01.png` (1080x1920) mapeando el rect de canvas a pixel con el nodo Backdrop
  full-stretch + AspectRatioFitter EnvelopeParent 0.5625 (`Wr = 0.5625*H`, `Hr = H`, centrado;
  `ix = (cx + Wr/2)/Wr*1080`, `iy = (H/2 - cy)/H*1920`; crop con inset 2 px) en los 3 tamanos y
  tomando min/max por canal +-8..12 (clamp 0..255). Los 11 probes de piezas se midieron sobre los
  rasters @2x aprobados mapeando el rect de canvas al pixel del raster (`(canvas - pos) * 2` con
  inset 1 px). Rango del probe 8 (hebra teal): (9,169,176) exacto; probe 12 (barra bone-light de
  monedas): (251,230,211) exacto; probe 6 (slab naranja): (241,123,16) exacto; probe 4 (cuerpo
  naranja en la zona liberada): (241,123,16) exacto; probes 14/15: (70,50,79)/(9,169,176)
  exactos. El probe 5 (cobertura de tinta del headline) se midio en P3 sobre las baselines TMP:
  0.2294 / 0.2229 / 0.2301 (`min_fraction 0.14`); el probe 4 da 1.000 en los 3 tamanos.

## Bloque json (unico, maquina)

```json
{
  "version": 1,
  "screen": "victory",
  "art_dir": "Victory",
  "scene": "Assets/Scenes/Game.unity",
  "reference": {
    "concept": "Docs/art/evidence/concepts/v14/victory.jpg",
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
      "id": "ui_victory_backdrop_01",
      "output": "Assets/Art/UI/Victory/ui_victory_backdrop_01.png",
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
          "workflow": "run_model (base_model flux auto-picked, LoRA matchballance-style-v1 applied, modality image, 1080x1920, batch_size 4, reference Docs/art/evidence/concepts/v14/victory.jpg, session 3d5bd0ef-2031-4902-a673-a0a1e9958393, inference 88e230e5-7ddd-4566-bf64-fc2e89b77cc7)",
          "prompt": "Vertical 9:16 mobile game victory screen background, MatchBallance style. Deep ink-plum ground (#230910, #3B2539, #46324F). Dense bold flat vector liquid splats: hot magenta (#EC0E4D) left, right and bottom; tangerine orange (#F17B10) top-right and bottom-left; teal (#09A9B0) accents; stars, diamonds, rays and specks near edges; dark ink wedges (#1A0E10) at the bottom corners. Keep the central 80% ground dark and free for chrome. No character, no text, no letters, no logo, no UI, no plate, no medallion, no ring, no coins, no pills, no buttons, no frame, no border.",
          "candidate_asset_id": "aef4b2f3-10eb-4bba-aabb-9c8fd740baea",
          "cu_cost": 6.8,
          "concept": "v14/victory.jpg"
        },
        "approved_piece": "Docs/art/ui/victory/approved/ui_victory_backdrop_01.png",
        "approved_sha256": "3b5eb286372877791b2ef5292e348675e7636deb583eaca8b193c136b0b49d6e",
        "approval": {
          "state": "approved",
          "approved_by": "maintainer (auto-delegated)",
          "date": "2026-12-19",
          "review_url": "https://luisplata.github.io/MatchBall/v24/bg_candidate_a_aef4b2f3.png"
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
      "id": "ui_victory_title_01",
      "output": "Assets/Art/UI/Victory/ui_victory_title_01.png",
      "px": [
        750,
        286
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
          "source": "Docs/art/ui/victory/src/ui_victory_title_01.svg",
          "viewBox": "0 0 750 286",
          "reference": [
            "Docs/art/evidence/concepts/v14/victory.jpg"
          ]
        },
        "raster": {
          "tool": "Google Chrome 159.0.8154.112 headless --screenshot (--default-background-color=00000000, --force-device-scale-factor=1)",
          "wrapper": "img al tamano completo del viewport @2x (sin recorte; esquinas alpha 0)"
        },
        "approved_piece": "Docs/art/ui/victory/approved/ui_victory_title_01@2x.png",
        "approved_sha256": "ba91ebe4a131c059954d489642aa7e872a23d2d1bd788fb78d8949c68513bfad",
        "approval": {
          "state": "approved",
          "approved_by": "maintainer (auto-delegated)",
          "date": "2026-12-21",
          "review_url": "https://luisplata.github.io/MatchBall/v63/resultados_victory_title_preview_2x.png"
        }
      },
      "build": {
        "op": "fit",
        "fit": "cover",
        "resample": "lanczos",
        "to": [
          750,
          286
        ]
      }
    },
    {
      "id": "ui_victory_medallion_01",
      "output": "Assets/Art/UI/Victory/ui_victory_medallion_01.png",
      "px": [
        657,
        657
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
          "source": "Docs/art/ui/victory/src/ui_victory_medallion_01.svg",
          "viewBox": "0 0 657 657",
          "reference": [
            "Docs/art/evidence/concepts/v14/victory.jpg"
          ]
        },
        "raster": {
          "tool": "Google Chrome 159.0.8154.112 headless --screenshot (--default-background-color=00000000, --force-device-scale-factor=1)",
          "wrapper": "img al tamano completo del viewport @2x (sin recorte; esquinas alpha 0)"
        },
        "approved_piece": "Docs/art/ui/victory/approved/ui_victory_medallion_01@2x.png",
        "approved_sha256": "9101e97c15df33a30d637ac31979a94737ea443b48d0d8a5ca27f3a6935332bb",
        "approval": {
          "state": "approved",
          "approved_by": "maintainer (auto-delegated)",
          "date": "2026-12-19",
          "review_url": "https://luisplata.github.io/MatchBall/v24/victory_medallion_preview_2x.png"
        }
      },
      "build": {
        "op": "fit",
        "fit": "cover",
        "resample": "lanczos",
        "to": [
          657,
          657
        ]
      }
    },
    {
      "id": "ui_victory_coins_01",
      "output": "Assets/Art/UI/Victory/ui_victory_coins_01.png",
      "px": [
        562,
        180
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
          "source": "Docs/art/ui/victory/src/ui_victory_coins_01.svg",
          "viewBox": "0 0 562 180",
          "reference": [
            "Docs/art/evidence/concepts/v14/victory.jpg"
          ]
        },
        "raster": {
          "tool": "Google Chrome 159.0.8154.112 headless --screenshot (--default-background-color=00000000, --force-device-scale-factor=1)",
          "wrapper": "img al tamano completo del viewport @2x (sin recorte; esquinas alpha 0)"
        },
        "approved_piece": "Docs/art/ui/victory/approved/ui_victory_coins_01@2x.png",
        "approved_sha256": "f6985bb5e7ff0cd80c7aec65c19ab8d9536d5c6fa3182c1aec45189cf1ec2d5a",
        "approval": {
          "state": "approved",
          "approved_by": "maintainer (auto-delegated)",
          "date": "2026-12-19",
          "review_url": "https://luisplata.github.io/MatchBall/v24/victory_coins_preview_2x.png"
        }
      },
      "build": {
        "op": "fit",
        "fit": "cover",
        "resample": "lanczos",
        "to": [
          562,
          180
        ]
      }
    },
    {
      "id": "ui_victory_btn_primary_01",
      "output": "Assets/Art/UI/Victory/ui_victory_btn_primary_01.png",
      "px": [
        552,
        157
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
          "source": "Docs/art/ui/victory/src/ui_victory_btn_primary_01.svg",
          "viewBox": "0 0 552 157",
          "reference": [
            "Docs/art/evidence/concepts/v14/victory.jpg"
          ]
        },
        "raster": {
          "tool": "Google Chrome 159.0.8154.112 headless --screenshot (--default-background-color=00000000, --force-device-scale-factor=1)",
          "wrapper": "img al tamano completo del viewport @2x (sin recorte; esquinas alpha 0)"
        },
        "approved_piece": "Docs/art/ui/victory/approved/ui_victory_btn_primary_01@2x.png",
        "approved_sha256": "ac54b3ac56bfcecfeef3f00c440ac2578aad11a3a2a16fa807f1733903c26f79",
        "approval": {
          "state": "approved",
          "approved_by": "maintainer (auto-delegated)",
          "date": "2026-12-19",
          "review_url": "https://luisplata.github.io/MatchBall/v24/victory_btn_primary_preview_2x.png"
        }
      },
      "build": {
        "op": "fit",
        "fit": "cover",
        "resample": "lanczos",
        "to": [
          552,
          157
        ]
      }
    },
    {
      "id": "ui_victory_btn_secondary_01",
      "output": "Assets/Art/UI/Victory/ui_victory_btn_secondary_01.png",
      "px": [
        292,
        88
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
          "source": "Docs/art/ui/victory/src/ui_victory_btn_secondary_01.svg",
          "viewBox": "0 0 292 88",
          "reference": [
            "Docs/art/evidence/concepts/v14/victory.jpg"
          ]
        },
        "raster": {
          "tool": "Google Chrome 159.0.8154.112 headless --screenshot (--default-background-color=00000000, --force-device-scale-factor=1)",
          "wrapper": "img al tamano completo del viewport @2x (sin recorte; esquinas alpha 0)"
        },
        "approved_piece": "Docs/art/ui/victory/approved/ui_victory_btn_secondary_01@2x.png",
        "approved_sha256": "fe4c7a3c9ba25f674501cf4b6e520d54ce6d01bbc640d47f48bf50153bee4848",
        "approval": {
          "state": "approved",
          "approved_by": "maintainer (auto-delegated)",
          "date": "2026-12-19",
          "review_url": "https://luisplata.github.io/MatchBall/v24/victory_btn_secondary_preview_2x.png"
        }
      },
      "build": {
        "op": "fit",
        "fit": "cover",
        "resample": "lanczos",
        "to": [
          292,
          88
        ]
      }
    }
  ],
  "nodes": [
    {
      "piece": "ui_victory_backdrop_01",
      "go": 664787916,
      "path": "Canvas_UI/WinPanel",
      "component": "Image",
      "file_id": 664787918,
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
      "preserveAspect": 1,
      "fitter": {
        "go": 664787916,
        "component": 1877100020,
        "aspectMode": 4,
        "aspectRatio": 0.5625
      }
    },
    {
      "piece": "ui_victory_title_01",
      "go": 1877100001,
      "path": "Canvas_UI/WinPanel/TitlePlate",
      "component": "Image",
      "file_id": 1877100004,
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
        "pivot": [
          0.5,
          0.5
        ],
        "pos": [
          0,
          559
        ],
        "sizeDelta": [
          750,
          286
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
      "piece": "ui_victory_medallion_01",
      "go": 1039755956,
      "path": "Canvas_UI/WinPanel/WinImage",
      "component": "Image",
      "file_id": 1039755958,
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
        "pivot": [
          0.5,
          0.5
        ],
        "pos": [
          0,
          86.5
        ],
        "sizeDelta": [
          657,
          657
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
      "piece": "ui_victory_coins_01",
      "go": 1877100011,
      "path": "Canvas_UI/WinPanel/Coins",
      "component": "Image",
      "file_id": 1877100014,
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
        "pivot": [
          0.5,
          0.5
        ],
        "pos": [
          0,
          -365
        ],
        "sizeDelta": [
          562,
          180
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
      "piece": "ui_victory_btn_primary_01",
      "go": 200802312,
      "path": "Canvas_UI/WinPanel/Continue",
      "component": "Image",
      "file_id": 200802315,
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
        "pivot": [
          0.5,
          0.5
        ],
        "pos": [
          0,
          -568.5
        ],
        "sizeDelta": [
          552,
          157
        ]
      },
      "color": [
        1,
        1,
        1,
        1
      ],
      "preserveAspect": 1,
      "label": {
        "go": 2099411410,
        "component": 2099411412,
        "text": "Continue",
        "color": [
          0.1019608,
          0.054902,
          0.0627451,
          1
        ],
        "fontSize": 50,
        "fontStyle": 0
      }
    },
    {
      "piece": "ui_victory_btn_secondary_01",
      "go": 1954591725,
      "path": "Canvas_UI/WinPanel/Duplicate",
      "component": "Image",
      "file_id": 1954591728,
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
        "pivot": [
          0.5,
          0.5
        ],
        "pos": [
          0,
          -709.4
        ],
        "sizeDelta": [
          292,
          88
        ]
      },
      "color": [
        1,
        1,
        1,
        1
      ],
      "preserveAspect": 1,
      "label": {
        "go": 1754454150,
        "component": 1754454152,
        "text": "Duplicate coins",
        "color": [
          0.9843137,
          0.9019608,
          0.827451,
          1
        ],
        "fontSize": 32,
        "fontStyle": 0
      }
    }
  ],
  "invariants": {
    "forbidden_guids_in_scene": [
      "22486f0944983374f8fb33564b711d8f"
    ],
    "preserve_docs": [
      1564453749,
      1564453750,
      1564453751,
      1564453752,
      1564453753,
      664787916,
      664787917,
      664787918,
      664787919,
      1877100020,
      1877100001,
      1877100002,
      1877100003,
      1877100004,
      1877100031,
      1877100032,
      1877100033,
      1877100034,
      1877100011,
      1877100012,
      1877100013,
      1877100014,
      1039755956,
      1039755957,
      1039755958,
      1039755959,
      200802312,
      200802313,
      200802314,
      200802315,
      200802316,
      2099411410,
      2099411411,
      2099411412,
      2099411413,
      1954591725,
      1954591726,
      1954591727,
      1954591728,
      1954591729,
      1754454150,
      1754454151,
      1754454152,
      1754454153,
      1489016466,
      1489016467,
      1489016468,
      519420028,
      519420029,
      519420031,
      519420032,
      519420033,
      1796818361,
      1796818362,
      1796818363,
      1796818364,
      1267294489,
      1267294490,
      1267294491,
      1267294492
    ],
    "expected_fields": {
      "1564453752": {
        "m_RenderMode": "1",
        "m_Camera": "{fileID: 519420031}",
        "m_PlaneDistance": "100",
        "m_SortingOrder": "51"
      },
      "1564453751": {
        "m_UiScaleMode": "1",
        "m_ReferenceResolution": "{x: 900, y: 1900}",
        "m_ScreenMatchMode": "0",
        "m_MatchWidthOrHeight": "0"
      },
      "1564453750": {
        "m_IgnoreReversedGraphics": "1",
        "m_BlockingObjects": "0"
      },
      "664787916": {
        "m_IsActive": "0"
      },
      "664787917": {
        "m_Father": "{fileID: 1564453753}",
        "m_AnchorMin": "{x: 0, y: 0}",
        "m_AnchorMax": "{x: 1, y: 1}",
        "m_AnchoredPosition": "{x: 0, y: 0}",
        "m_SizeDelta": "{x: 0, y: 0}",
        "m_Pivot": "{x: 0.5, y: 0.5}"
      },
      "664787918": {
        "m_Color": "{r: 1, g: 1, b: 1, a: 1}",
        "m_RaycastTarget": "1",
        "m_Sprite": "guid:896ec97cd7194bd1ee56a74f5ee11395",
        "m_Type": "0",
        "m_PreserveAspect": "1"
      },
      "1877100020": {
        "m_Script": "guid:86710e43de46f6f4bac7c8e50813a599",
        "m_AspectMode": "4",
        "m_AspectRatio": "0.5625"
      },
      "1877100002": {
        "m_Father": "{fileID: 664787917}",
        "m_AnchorMin": "{x: 0.5, y: 0.5}",
        "m_AnchorMax": "{x: 0.5, y: 0.5}",
        "m_AnchoredPosition": "{x: 0, y: 559}",
        "m_SizeDelta": "{x: 750, y: 286}",
        "m_Pivot": "{x: 0.5, y: 0.5}"
      },
      "1877100004": {
        "m_RaycastTarget": "0",
        "m_Sprite": "guid:ebee493d51727e852e2e8431fd22c778",
        "m_Type": "0",
        "m_PreserveAspect": "1"
      },
      "1877100012": {
        "m_Father": "{fileID: 664787917}",
        "m_AnchorMin": "{x: 0.5, y: 0.5}",
        "m_AnchorMax": "{x: 0.5, y: 0.5}",
        "m_AnchoredPosition": "{x: 0, y: -365}",
        "m_SizeDelta": "{x: 562, y: 180}",
        "m_Pivot": "{x: 0.5, y: 0.5}"
      },
      "1877100014": {
        "m_RaycastTarget": "0",
        "m_Sprite": "guid:791c95419827c361a003cd124d4bc3c3",
        "m_Type": "0",
        "m_PreserveAspect": "1"
      },
      "1039755957": {
        "m_AnchorMin": "{x: 0.5, y: 0.5}",
        "m_AnchorMax": "{x: 0.5, y: 0.5}",
        "m_AnchoredPosition": "{x: 0, y: 86.5}",
        "m_SizeDelta": "{x: 657, y: 657}",
        "m_Pivot": "{x: 0.5, y: 0.5}"
      },
      "1039755958": {
        "m_RaycastTarget": "0",
        "m_Sprite": "guid:02397101733a10e394dd376ef4395578",
        "m_Type": "0",
        "m_PreserveAspect": "1"
      },
      "200802313": {
        "m_AnchoredPosition": "{x: 0, y: -568.5}",
        "m_SizeDelta": "{x: 552, y: 157}"
      },
      "200802315": {
        "m_RaycastTarget": "1",
        "m_Sprite": "guid:bf02044f4f25465437f79b18c6101675",
        "m_Type": "0",
        "m_PreserveAspect": "1"
      },
      "200802314": {
        "m_Transition": "1",
        "m_TargetGraphic": "{fileID: 200802315}",
        "m_Interactable": "1"
      },
      "2099411412": {
        "m_text": "Continue",
        "m_fontSize": "50",
        "m_fontSizeBase": "50",
        "m_fontStyle": "0",
        "m_RaycastTarget": "0",
        "m_HorizontalAlignment": "2",
        "m_VerticalAlignment": "512",
        "m_fontAsset": "{fileID: 11400000, guid: e8d387e46e6028b44be7d3f70cf99724, type: 2}",
        "m_sharedMaterial": "{fileID: 2606188074476775290, guid: e8d387e46e6028b44be7d3f70cf99724, type: 2}"
      },
      "1954591726": {
        "m_AnchoredPosition": "{x: 0, y: -709.4}",
        "m_SizeDelta": "{x: 292, y: 88}"
      },
      "1954591728": {
        "m_RaycastTarget": "1",
        "m_Sprite": "guid:51d883f185029525de8f93fb8fc1c99a",
        "m_Type": "0",
        "m_PreserveAspect": "1"
      },
      "1954591727": {
        "m_Transition": "1",
        "m_TargetGraphic": "{fileID: 1954591728}",
        "m_Interactable": "1"
      },
      "1754454152": {
        "m_text": "Duplicate coins",
        "m_fontSize": "32",
        "m_fontSizeBase": "32",
        "m_fontStyle": "0",
        "m_RaycastTarget": "0",
        "m_HorizontalAlignment": "2",
        "m_VerticalAlignment": "512",
        "m_fontAsset": "{fileID: 11400000, guid: e8d387e46e6028b44be7d3f70cf99724, type: 2}",
        "m_sharedMaterial": "{fileID: 2606188074476775290, guid: e8d387e46e6028b44be7d3f70cf99724, type: 2}"
      },
      "1489016467": {
        "youWinPanel": "{fileID: 664787916}",
        "gameOverPanel": "{fileID: 1796818361}",
        "messagePanel": "{fileID: 1267294489}"
      },
      "519420031": {
        "orthographic": "1"
      },
      "1796818361": {
        "m_IsActive": "0"
      },
      "1267294489": {
        "m_IsActive": "0"
      },
      "1877100031": {
        "m_Name": "TitleText",
        "m_IsActive": "1"
      },
      "1877100032": {
        "m_Father": "{fileID: 1877100002}",
        "m_AnchorMin": "{x: 0.5, y: 0.5}",
        "m_AnchorMax": "{x: 0.5, y: 0.5}",
        "m_AnchoredPosition": "{x: 0, y: 10}",
        "m_SizeDelta": "{x: 600, y: 96}",
        "m_Pivot": "{x: 0.5, y: 0.5}"
      },
      "1877100033": {
        "m_GameObject": "{fileID: 1877100031}",
        "m_CullTransparentMesh": "1"
      },
      "1877100034": {
        "m_text": "VICTORY",
        "m_fontAsset": "{fileID: 11400000, guid: e8d387e46e6028b44be7d3f70cf99724, type: 2}",
        "m_sharedMaterial": "{fileID: 2606188074476775290, guid: e8d387e46e6028b44be7d3f70cf99724, type: 2}",
        "m_fontSize": "60",
        "m_fontSizeBase": "60",
        "m_fontStyle": "0",
        "rgba": "437129471",
        "m_fontColor": "{r: 0.1019608, g: 0.054902, b: 0.0627451, a: 1}",
        "m_enableAutoSizing": "0",
        "m_HorizontalAlignment": "2",
        "m_VerticalAlignment": "512",
        "m_RaycastTarget": "0",
        "m_TextWrappingMode": "1",
        "m_overflowMode": "0"
      }
    },
    "inactive_gos": [
      664787916,
      1796818361,
      1267294489
    ],
    "canvases": [
      {
        "go": 1564453749,
        "order": 51,
        "camera": 519420031,
        "plane": 100,
        "scaler": [
          900,
          1900,
          0
        ]
      }
    ],
    "tap_sfx_markers": []
  },
  "capture": {
    "fresh_dir": "Temp/screen-captures/victory",
    "baseline_dir": "Docs/art/verify/victory/capture",
    "sizes": [
      "900x1900",
      "900x1600",
      "900x1950"
    ],
    "states": [
      {
        "id": "victory",
        "show": [
          1564453749,
          664787916
        ],
        "hide": [
          873050376,
          932947921,
          1109489078,
          1002574008,
          1594678063,
          413823414,
          1489016466,
          1860302738,
          1806038872,
          1424823045,
          1219948768
        ],
        "place": [
          {
            "go": 664787916,
            "rect_file_id": 664787917,
            "anchoredPosition": [
              0,
              0
            ]
          }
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
        "state": "victory",
        "rect": [
          -390,
          60,
          36,
          24
        ],
        "rgb": [
          [
            24,
            44
          ],
          [
            6,
            26
          ],
          [
            29,
            50
          ]
        ],
        "min_fraction": 0.9,
        "why": "backdrop ground arriba-izquierda (fuera del chrome); medido del backdrop aprobado en P1a en 900x1900/900x1600/900x1950 (inset 2 px): RGB real min (32,14,37), max (35,17,41) +-8"
      },
      {
        "state": "victory",
        "rect": [
          390,
          60,
          36,
          24
        ],
        "rgb": [
          [
            24,
            46
          ],
          [
            5,
            26
          ],
          [
            30,
            52
          ]
        ],
        "min_fraction": 0.9,
        "why": "backdrop ground arriba-derecha; medido del backdrop aprobado en P1a en los 3 tamanos (inset 2 px): RGB real (32,13,38)..(37,18,43) +-8"
      },
      {
        "state": "victory",
        "rect": [
          -370,
          -556,
          30,
          20
        ],
        "rgb": [
          [
            26,
            51
          ],
          [
            6,
            28
          ],
          [
            28,
            53
          ]
        ],
        "min_fraction": 0.9,
        "why": "backdrop ground abajo-izquierda junto a la pill primaria; rect movido desde el nominal [-390,-700] porque ahi tocaba un blob magenta/naranja del backdrop aprobado (R hasta 235); medido en los 3 tamanos (inset 2 px): RGB real (34,14,36)..(43,20,45) +-8"
      },
      {
        "state": "victory",
        "rect": [
          160,
          569,
          36,
          20
        ],
        "rgb": [
          [
            229,
            253
          ],
          [
            111,
            135
          ],
          [
            4,
            28
          ]
        ],
        "min_fraction": 0.9,
        "why": "cuerpo naranja de la placa en la zona liberada por la barra (a la derecha del headline TMP) (#F17B10); medido del raster @2x: (241,123,16) exacto, rango +-12; min_fraction provisional, se confirma en P3"
      },
      {
        "state": "victory",
        "rect": [
          0,
          569,
          300,
          60
        ],
        "rgb": [
          [
            14,
            38
          ],
          [
            2,
            28
          ],
          [
            4,
            28
          ]
        ],
        "min_fraction": 0.14,
        "why": "cobertura de tinta del headline TMP 'VICTORY' 60pt ink #1A0E10 sobre el slab naranja (glifo ~249x44u centrado en (0,569)); medido en P3 sobre las 3 baselines TMP: 0.2294 / 0.2229 / 0.2301 (900x1900 / 1600 / 1950); min_fraction 0.14 = 0.2229 - 0.08"
      },
      {
        "state": "victory",
        "rect": [
          -300,
          600,
          40,
          20
        ],
        "rgb": [
          [
            229,
            253
          ],
          [
            111,
            135
          ],
          [
            4,
            28
          ]
        ],
        "min_fraction": 0.9,
        "why": "slab naranja de la placa de titulo a la izquierda del headline (#F17B10); medido del raster: (241,123,16) exacto, rango +-12"
      },
      {
        "state": "victory",
        "rect": [
          0,
          86.5,
          90,
          90
        ],
        "rgb": [
          [
            50,
            92
          ],
          [
            32,
            66
          ],
          [
            58,
            104
          ]
        ],
        "min_fraction": 0.9,
        "why": "disco plum del medallon con swirl sutil (#46324F + hebras #523A5E/#3D2B47); medido del raster @2x en la ventana central 90x90: R 61..81, G 42..57, B 70..93 +-10"
      },
      {
        "state": "victory",
        "rect": [
          0,
          375,
          14,
          12
        ],
        "rgb": [
          [
            0,
            22
          ],
          [
            157,
            181
          ],
          [
            164,
            188
          ]
        ],
        "min_fraction": 0.9,
        "why": "hebra teal en la cima del anillo trenzado (#09A9B0); medido del raster: (9,169,176) exacto en la ventana, rango +-12"
      },
      {
        "state": "victory",
        "rect": [
          -210,
          -346,
          34,
          34
        ],
        "rgb": [
          [
            235,
            255
          ],
          [
            154,
            240
          ],
          [
            25,
            156
          ]
        ],
        "min_fraction": 0.9,
        "why": "nucleo dorado-naranja del token izquierdo; medido del raster @2x: R 247..255, G 166..228, B 37..144 (gradiente #FFE066/#FFC22E/#F08A1C) +-12"
      },
      {
        "state": "victory",
        "rect": [
          0,
          -346,
          34,
          34
        ],
        "rgb": [
          [
            235,
            255
          ],
          [
            154,
            240
          ],
          [
            25,
            156
          ]
        ],
        "min_fraction": 0.9,
        "why": "nucleo dorado-naranja del token central; medido del raster @2x: R 247..255, G 166..228, B 37..144 +-12"
      },
      {
        "state": "victory",
        "rect": [
          210,
          -346,
          34,
          34
        ],
        "rgb": [
          [
            235,
            255
          ],
          [
            154,
            240
          ],
          [
            25,
            156
          ]
        ],
        "min_fraction": 0.9,
        "why": "nucleo dorado-naranja del token derecho; medido del raster @2x: R 247..255, G 166..228, B 37..144 +-12"
      },
      {
        "state": "victory",
        "rect": [
          0,
          -446.8,
          44,
          8
        ],
        "rgb": [
          [
            239,
            255
          ],
          [
            218,
            242
          ],
          [
            199,
            223
          ]
        ],
        "min_fraction": 0.9,
        "why": "barra bone-light de las monedas (barra central 72x16 rx8 en y164..180); medido del raster: (251,230,211) exacto, rango +-12"
      },
      {
        "state": "victory",
        "rect": [
          -226,
          -568.5,
          36,
          22
        ],
        "rgb": [
          [
            219,
            249
          ],
          [
            96,
            129
          ],
          [
            3,
            26
          ]
        ],
        "min_fraction": 0.9,
        "why": "cuerpo naranja de la pill primaria Continue a la izquierda del label; medido del raster @2x: R 231..237, G 108..117, B 11..14 (gradiente) +-12"
      },
      {
        "state": "victory",
        "rect": [
          -128,
          -709.4,
          22,
          22
        ],
        "rgb": [
          [
            58,
            82
          ],
          [
            38,
            62
          ],
          [
            67,
            91
          ]
        ],
        "min_fraction": 0.9,
        "why": "mitad izquierda plum de la pill secundaria Duplicate (#46324F); medido del raster: (70,50,79) exacto, rango +-12"
      },
      {
        "state": "victory",
        "rect": [
          128,
          -709.4,
          22,
          22
        ],
        "rgb": [
          [
            0,
            21
          ],
          [
            157,
            181
          ],
          [
            164,
            188
          ]
        ],
        "min_fraction": 0.9,
        "why": "mitad derecha teal de la pill secundaria Duplicate (#09A9B0); medido del raster: (9,169,176) exacto, rango +-12"
      }
    ]
  }
}
```
