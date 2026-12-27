# Contrato de pantalla: Defeat (Screen Kit v1.2)

Pantalla **Defeat** (`Assets/Scenes/Game.unity`, sexto piloto del pipeline de UI sobre Screen Kit
v1.2). El contrato es este documento: prosa para humanos + un unico bloque cercado json (abajo) que
`build_screen.py` consume y que `check_screen.py` valida. El formato y las reglas viven en
`Docs/art/pipeline-ui-screens-v1.md`.

## Que cubre

- Escena: `Assets/Scenes/Game.unity` (build index 5). El panel de derrota es el subarbol
  `GameOverPanel` (`1796818361`, `m_IsActive: 0`) hijo de `Canvas_UI` (`1564453749`; Canvas
  `1564453752` ScreenSpaceCamera, camara `519420031`, plane 100, sorting order 51, CanvasScaler
  `1564453751` `900x1900` match 0). 6 piezas nuevas en `Assets/Art/UI/Defeat/` (`art_dir: "Defeat"`),
  6 nodos y 1 extra sin pieza (TMP headline `DEFEAT` en `TitlePlate`). `GameManager` (`1489016467`)
  conserva `gameOverPanel: 1796818361` y agrega reveal/guard en runtime sin serializados nuevos
  (ver Wiring).
- 6 nodos sobre el subarbol `GameOverPanel`:

  | Nodo | GO / Image | RT / componentes | path documentado | pieza |
  |---|---|---|---|---|
  | Backdrop (host = GameOverPanel) | `1796818361` / `1796818363` | RT `1796818362` full-stretch (anchor 0..1, pos 0, size 0), AspectRatioFitter `1877100060` (EnvelopeParent 0.5625) | `Canvas_UI/GameOverPanel` | `ui_defeat_backdrop_01` |
  | Title (nuevo) | `1877100041` / `1877100044` | RT `1877100042`, CR `1877100043` | `Canvas_UI/GameOverPanel/TitlePlate` | `ui_defeat_title_01` |
  | Medallion (Image) | `1974334986` / `1974334988` | RT `1974334987`, CR `1974334989` | `Canvas_UI/GameOverPanel/Image` | `ui_defeat_medallion_01` |
  | Tokens (nuevo) | `1877100051` / `1877100054` | RT `1877100052`, CR `1877100053` | `Canvas_UI/GameOverPanel/Tokens` | `ui_defeat_tokens_01` |
  | Primary (Continue) | `1096598809` / `1096598812` | RT `1096598810`, Button `1096598811`, CR `1096598813`, TMP `1616301572` | `Canvas_UI/GameOverPanel/Continue` | `ui_defeat_btn_primary_01` |
  | Secondary (Duplicate) | `884172399` / `884172402` | RT `884172400`, Button `884172401`, CR `884172403`, TMP `1094079064` | `Canvas_UI/GameOverPanel/Duplicate` | `ui_defeat_btn_secondary_01` |

- Extra sin pieza (TMP headline, P2a): `TitleText` (`1877100035` / RT `1877100036` / CR `1877100037` /
  TMP `1877100038`), hijo de `TitlePlate` RT `1877100042` (su `1877100036` se anexa a `m_Children`
  de `1877100042`), local `(0, 30)` => canvas `(0, 592.1)` (centro de la zona liberada por la
  barra, slab magenta limpio; el design tabulaba local `(0,-30)` => canvas `(0,532.1)` con el signo
  de y invertido respecto del espacio local de Unity: el eje de la barra quitada es canvas 592.1),
  rect `620x90`, texto `"DEFEAT"` 56 pt, brand font `MatchBallance Display SDF` (`m_fontAsset
  {fileID: 11400000, guid: e8d387e46e6028b44be7d3f70cf99724, type: 2}`, `m_sharedMaterial
  {fileID: 2606188074476775290, guid: e8d387e46e6028b44be7d3f70cf99724, type: 2}`), color blanco
  `#FFFFFF` (`m_fontColor32.rgba 4294967295`, `m_fontColor {r: 1, g: 1, b: 1, a: 1}`), H center
  `2` / V middle `512`, `m_RaycastTarget 0`, sin autosizing (`m_enableAutoSizing 0`),
  `m_TextWrappingMode 1`, `m_overflowMode 0`; sin outline (contraste blanco sobre magenta central
  `#D7174F` = 5.1:1; bordes `#B81545` = 6.2:1). Fallback documentado si la SDF no renderizara en
  TMP: LiberationSans SDF bold conservando rect/pt/color. `TitlePlate` conserva su Image
  `1877100044` debajo del TMP.
- z-order del RT `1796818362` (`m_Children`): Image/Medallion (`1974334987`), TitlePlate
  (`1877100042`), Tokens (`1877100052`), Continue/Primary (`1096598810`), Duplicate/Secondary
  (`884172400`). El backdrop es el Image del propio GameOverPanel (detras de sus hijos).
- Posiciones de diseno (canvas 900x1900 centrado, anclas y pivot 0.5): Title pos `(0, 562.1)` size
  `810x327`; Medallion pos `(0, 94.5)` size `660x660`; Tokens pos `(0, -336.3)` size `530x160`;
  Primary pos `(0, -550.9)` size `522x205`; Secondary pos `(0, -691.8)` size `304x128`.
- Comportamiento preservado (AD-3/AD-5/AD-6): `Continue` dispara `GameManager.RestartApplication`
  (1 llamada persistente, mode 1) y su label TMP conserva `"Continue"` 50 pt con color ink
  `#1A0E10` (0.1019608, 0.054902, 0.0627451, 1); `Duplicate` conserva sus 2 llamadas
  (`GameManager.DuplcateCoins` y `GameObject.SetActive(false)` sobre `884172399`) y su label TMP
  `"Duplicate coins"` baja a 32 pt ink `#1A0E10` para caber en la pill 304x128 (~217 u de ancho,
  margen ~43 u por lado). Ambos labels con `m_RaycastTarget 0`; las Images de los botones conservan
  raycast 1; el Image del backdrop (`1796818363`) pasa a opaco con raycast 1 (modal).
  `RestartApplication` acredita el oro (`Player1.GetCoins() * _multiplier`) y carga `BallPass`; el
  monto no se muestra en el panel.
- El cableado de la escena se ejecuta en P2 (`Game.unity`); este contrato y el builder no tocan la
  escena.

## Referencia y aprobacion

- Concepto de referencia: `Docs/art/evidence/concepts/v14/defeat.jpg` (v14, 562x1000, sha256
  `8979239e44fe0f7a9b0df15dfdcdf59e59c02ce26763d169669669aedcbd9f1b`). Escala uniforme
  `s = 900/562 = 1.601423` (`x = (px - 281) * s`, `y = (500 - py) * s`) que mapea el concepto al
  safe core 900x1600 centrado con anclas/pivot (0.5, 0.5) en todos los nodos. Medidas por pixel
  (Pillow, re-medidas en P1a): placa magenta con rim hot-pink `#EC1853`, contorno ink `#1E0E12`,
  gloss `#EC9FB7`, motivos teal `#1E9C9E` y naranja `#F66D25`, barra bone `#E0D6CD` 418x43
  (local 195..613 x 112..155; la barra del concepto se retiro del SVG el 2026-12-21; ver Titulo
  sin barra); medallon con 4 anillos ink `#1D0E13` (r 262.5..273.5, 287..295,
  299..309, 320..330) y disco swirl teal `#1E9C9E` con blobs naranja `#EE761F`, magenta
  `#D7174F`/`#EC1853` y grietas ink `#1D1012`; 3 fichas grises `#9C8688` agrietadas con contorno
  `#201013`, agujeros `#5A3350`, gloss `#CDC2BC` y barras bone `#E0D6CD` embebidas; pill primaria
  hot-magenta glossy; pill secundaria gris-teal `#7A9E9E`. Sin personaje y sin texto horneado en
  imagenes. La geometria medida coincide con la tabla del design dentro de +-2 px.
- Fondo `ui_defeat_backdrop_01`: generado con Layer MCP en el workspace
  `f961d473-cc56-4193-aad7-e2a65c0d24f4` con el reference set `9c9955ea-f521-4fe1-b43e-9f11f699709d`
  (`matchballance-style-v1`, LoRA sobre flux), 1 corrida de 4 variantes a 1080x1920 (session
  `a815319d-36fd-4c90-b937-e30165381f3d`, inference `38b0420a-c001-4b45-bd53-f251868ff977`, base
  model `flux` auto-picked, modalidad image, batch_size 4; el prompt exacto esta en el json).
  Costo real **6.8 CU** (estimado 6.8; cap 24 CU; balance del workspace 326.63 -> 319.83 CU).
  Candidatos:

  | Slot | UUID | Archivo v26 | sha256 | Metricas (centro 40% RGB/lum, esquinas, blob, MAD) | Estado |
  |---|---|---|---|---|---|
  | a | `1b6b1462-aa79-4d9f-9039-a79fc98d81a1` | `bg_candidate_a_1b6b1462.png` | `e193cee5fcac5b8e5db657862cbce13e3536e61ec34c51ec807ed1a10d663f00` | centro RGB (73.6,33.6,70.3) lum 49.8; esquinas RGB (61.7,55.4,82.2); blob 0.087; MAD 40.06 | **elegido** |
  | b | `7ae0506b-bdfa-4050-8c74-0ab08c954478` | `bg_candidate_b_7ae0506b.png` | `972a20c3c80fcc00b139e7cf0f7a675db72d358fcf49244a9d4556b6d795208b` | centro RGB (92.4,60.7,101.8) lum 74.8; esquinas RGB (54.2,48.3,71.5); blob 0.599; MAD 42.45 | candidato |
  | c | `33d2881f-b2bc-4feb-bbef-ad211e0c9497` | `bg_candidate_c_33d2881f.png` | `d2174d6e19239fdda45cdd71674386c52c0cedb64926f7e022bb0db983e42b6e` | centro RGB (76.3,46.8,83.8) lum 59.9; esquinas RGB (55.4,31.3,58.5); blob 0.014; MAD 38.1 | candidato |
  | d | `d1af2af4-33aa-4910-9c78-fe5d05ba4522` | `bg_candidate_d_d1af2af4.png` | `26dd9d30342001330eeef04d4bcabab11e0dd7cdb153fefc0ed0edbf7ebfe6a1` | centro RGB (82.5,45.5,88.6) lum 61.5; esquinas RGB (55.4,34.8,60.0); blob 0.030; MAD 38.62 | candidato |

  Se eligio el candidato A (`1b6b1462-aa79-4d9f-9039-a79fc98d81a1`): ground plum calmo y oscuro
  (centro RGB ~(74,34,70), lum 49.8) con olas slate/teal subiendo del borde inferior y blobs
  oscuros en las esquinas inferiores, specks teal/naranja/magenta dispersos, centro 70% libre para
  el chrome y sin chrome ni personaje. El B tiene dos soles naranja/magenta brillantes (chrome);
  el C tiene una criatura con cuernos (personaje); el D tiene un bowl ink con llamas magenta y una
  pequena squiggle teal-naranja que parece una criatura (y su centro es mas claro, lum 61.5).
  Copia aprobada byte a byte en `Docs/art/ui/defeat/approved/ui_defeat_backdrop_01.png`, sha256
  `e193cee5fcac5b8e5db657862cbce13e3536e61ec34c51ec807ed1a10d663f00`. PNG 1080x1920 RGB (opaco,
  alfa 255 implicito), sin chunks iCCP/gAMA.
- Fuentes SVG en `Docs/art/ui/defeat/src/`: `ui_defeat_title_01.svg` (viewBox `0 0 810 327`),
  `ui_defeat_medallion_01.svg` (`0 0 660 660`), `ui_defeat_tokens_01.svg` (`0 0 530 160`),
  `ui_defeat_btn_primary_01.svg` (`0 0 522 205`) y `ui_defeat_btn_secondary_01.svg`
  (`0 0 304 128`); ninguno contiene elementos `text` ni `image` (todo el dibujo son paths/rects/
  circulos/elipses y gradientes/clips). Rasters aprobados @2x producidos con Google Chrome
  159.0.8154.112 headless (`--screenshot`, `--default-background-color=00000000`,
  `--force-device-scale-factor=1`, viewport/approved_px exactos 1620x654, 1320x1320, 1060x320,
  1044x410 y 608x256, wrapper HTML con `img` al tamano completo del viewport @2x) e ingeridos en
  `Docs/art/ui/defeat/approved/`:
  `ui_defeat_title_01@2x.png` sha256 `e792d361a45e241fe2e67c2b30bc944d51bdc1192e2972373807858989b156ce`,
  `ui_defeat_medallion_01@2x.png` sha256 `7498e796ac9b6286806866d0fa2a592723058fe82b74b43b7a022ef3fed4845c`,
  `ui_defeat_tokens_01@2x.png` sha256 `f1be1a733a33159d616d25f41c9f5b88e9ae3ff3f45c645d20e10606435c71c6`,
  `ui_defeat_btn_primary_01@2x.png` sha256 `bda83fafe0094060528901ec40830c2c8d703de939f52557d383d666b1b8f356`,
  `ui_defeat_btn_secondary_01@2x.png` sha256 `c2b38abd37c65c6d41dada7f9f35120c755c7cbf11c4cf257ada6bef089d51d2`.
  Verificacion P1a (2026-12-21, title re-rasterizado tras quitar la barra): RGBA8, tamano exacto,
  4 esquinas alpha 0, bbox opaco >= 20% (cobertura 0.7821 / 0.6724 / 0.5544 / 0.8257 / 0.7451;
  bbox ancho x alto 0.9951x0.9694 / 1.000x1.000 / 0.965x0.919 / 0.958x0.902 / 0.954x0.836). El
  downscale 2x es exacto y sin recorte (`fit cover`, aspect identico). Curvas cubicas
  (Catmull-Rom) en anillos, blobs y grietas; sin polylines densas `stroke-linejoin=round` (evita
  la rampa alfa de Chrome que contamino probes en victory).
- Titulo sin barra (2026-12-21): `ui_defeat_title_01` ya no declara `slot title` ni lleva barra
  placeholder; los 3 rects de la barra bone `#E0D6CD` 418x43 (x195..613, y112..155, rx14; brillo
  `#F2ECE6` y sombra `#C6B8AE`) se retiraron del SVG (reemplazo en el mismo piece id/path/px
  810x327) y la zona queda como slab magenta limpio con centro canvas (0, 592.1) para el TMP
  `"DEFEAT"`. El candidato con barra (wave v26) queda superado. Las 3 barras bone embebidas en las
  fichas siguen siendo decorativas (unicos slots placeholder). Textos en Unity: TMP `"DEFEAT"`
  (nuevo, sobre la placa), `"Continue"` y `"Duplicate coins"` existentes; ningun texto horneado en
  arte.
- Aprobacion: maintainer con aprobacion delegada (`maintainer (auto-delegated)`). Piezas de
  2026-12-19; pagina de revision wave v26 `https://luisplata.github.io/MatchBall/v26/index.html`
  (backdrop: `https://luisplata.github.io/MatchBall/v26/bg_candidate_a_1b6b1462.png`;
  SVG: `.../v26/defeat_medallion_preview_2x.png`, `.../v26/defeat_tokens_preview_2x.png`,
  `.../v26/defeat_btn_primary_preview_2x.png`, `.../v26/defeat_btn_secondary_preview_2x.png`).
  `ui_defeat_title_01` re-aprobado 2026-12-21 (sin barra): pagina de revision wave v63
  `https://luisplata.github.io/MatchBall/v63/index.html`, preview
  `https://luisplata.github.io/MatchBall/v63/resultados_defeat_title_preview_2x.png`.

## Reglas de entrega

- `px_entrega` es el tamano final en Unity (`px` de la pieza); `max_tex` como maximo 2048; PNG RGBA8 (o
  RGB opaco para el backdrop) sin chunks ICC/gAMA.
- `.meta` canonico Unity 6 TextureImporter (plantilla de `Assets/Sprites/BG_V2.png.meta`):
  Single, PPU 100, pivot 0.5/0.5, border 0, maxTextureSize 2048, sin mipmaps, sRGB,
  alphaIsTransparency, Bilinear, calidad 50. GUID deterministico
  `md5("darkvoid.screenkit/v1:defeat:{piece_id}")` en 8-4-4-4-12:
  backdrop `28bcc1b7-4d01-a482-b2a9-618b30fbc288` (hex `28bcc1b74d01a482b2a9618b30fbc288`),
  title `759b614a-73bf-e44a-d402-be2b441757b9` (`759b614a73bfe44ad402be2b441757b9`),
  medallion `ee418406-0f9d-f45e-864e-4a1c878fffd2` (`ee4184060f9df45e864e4a1c878fffd2`),
  tokens `a7143b57-8831-2d32-2b81-846d2fa31222` (`a7143b5788312d322b81846d2fa31222`),
  primary `4fbed11a-264c-6618-c17c-53cabf6bf387` (`4fbed11a264c6618c17c53cabf6bf387`),
  secondary `7945b35b-9e14-5f28-c129-449ea272c485` (`7945b35b9e145f28c129449ea272c485`).
- Ledger UI: `Docs/art/deliveries-ui-v1.csv` (`pieza,sha256,autor,fecha`), `autor` = source
  (`layer`/`svg`), `fecha` = fecha de la aprobacion (2026-12-19; `ui_defeat_title_01` 2026-12-21).
  Manifiesto: `Docs/art/screens/defeat.build.json` (build P1a 2026-12-21 con `--ack-sha
  ui_defeat_title_01`: 3 writes, segunda corrida 0 writes).
- Unicos slots placeholder: las 3 barras decorativas embebidas en las fichas (el titulo ya no es
  placeholder).

## Wiring e invariantes

- GameOverPanel (`1796818361`) pasa de rect 900x1600 centrado y velo dim a host del backdrop
  full-stretch (`m_AnchorMin {0,0}` / `m_AnchorMax {1,1}`, pos 0, size 0) + AspectRatioFitter
  `1877100060` (EnvelopeParent `m_AspectMode 4`, `m_AspectRatio 0.5625`, script `86710e43...`) para
  cubrir full-bleed en 9:19/9:16/9:20; su Image `1796818363` pasa de velo dim
  `(0,0,0,0.7294118)` a backdrop opaco blanco `(1,1,1,1)` con sprite
  `28bcc1b74d01a482b2a9618b30fbc288`, `m_Type 0`, `m_PreserveAspect 1`, `m_RaycastTarget 1`
  (conserva modalidad). GameOverPanel, WinPanel (`664787916`) y MessagesUI (`1267294489`) siguen
  inactivos (`inactive_gos`).
- `Image` (`1974334986`) -> medallon: RT `1974334987` pasa a centro `.5/.5` pos `(0, 94.5)` size
  `660x660`; Image `1974334988` cambia sprite a `ee4184060f9df45e864e4a1c878fffd2` y
  `m_RaycastTarget 0`.
- `Continue` (`1096598809`) -> pill primaria: RT `1096598810` pos `(0, -550.9)` size `522x205`;
  Image `1096598812` sprite `4fbed11a264c6618c17c53cabf6bf387`, `m_Type 1->0`,
  `m_PreserveAspect 0->1`, raycast 1; Button `1096598811` intacto; TMP `1616301572`
  `m_RaycastTarget 1->0`, `m_fontColor32.rgba 4281479730->437129471`, `m_fontColor {r: 0.1019608,
  g: 0.054902, b: 0.0627451, a: 1}`, fontSize/Base 50, brand font **MatchBallance Display SDF**
  (S1b: `m_fontAsset` `{fileID: 11400000, guid: e8d387e46e6028b44be7d3f70cf99724, type: 2}`,
  `m_sharedMaterial` default de marca `{fileID: 2606188074476775290, guid:
  e8d387e46e6028b44be7d3f70cf99724, type: 2}`, `m_fontStyle 0`; glifo ~200x36 u).
- `Duplicate` (`884172399`) -> pill secundaria: RT `884172400` pos `(0, -691.8)` size `304x128`;
  Image `884172402` sprite `7945b35b9e145f28c129449ea272c485`, `m_Type 1->0`, `m_PreserveAspect
  0->1`, raycast 1; Button `884172401` intacto; TMP `1094079064` `m_RaycastTarget 1->0`,
  `m_fontColor32.rgba 4281479730->437129471`, `m_fontColor {r: 0.1019608, g: 0.054902,
  b: 0.0627451, a: 1}`, fontSize/Base 50->32, brand font S1b (mismos `m_fontAsset`/
  `m_sharedMaterial` de marca; glifo ~222x29 u en la pill 304x128, margen ~41 u por lado; sin
  retune: brand Regular iguala la altura de mayusculas de LiberationSans Regular y suma ~2-4%
  de avance).
- GOs nuevos: `TitlePlate` (`1877100041-044`) y `Tokens` (`1877100051-054`) insertados en
  `m_Children` de `1796818362` orden `[1974334987, 1877100042, 1877100052, 1096598810,
  884172400]`; `AspectRatioFitter` `1877100060` agregado a `m_Component` de `1796818361`. En P2a
  se agrega `TitleText` (`1877100035-038`, GO/RT/CR/TMP) como hijo de `TitlePlate` RT `1877100042`
  (`m_Children [1877100036]`), con las 4 referencias TMP en `expected_fields` (`m_text DEFEAT`,
  `m_fontAsset`/`m_sharedMaterial` brand SDF, `m_fontSize`/`m_fontSizeBase` 56, `rgba` 4294967295,
  `m_fontColor` blanco, alineacion 2/512, `m_RaycastTarget 0`, `m_enableAutoSizing 0`,
  `m_TextWrappingMode 1`, `m_overflowMode 0`).
- `forbidden_guids_in_scene`: `1c0f4c9635ff5a84da4a7b96fce23543` (`GameOver.png` /
  `ui_result_lose_01`, retirada). `Button_UI.png` (`8febf562...`) sigue compartida con MainMenu(14)
  y Game(2: Continue/Duplicate): NO es prohibida. La fuente TMP de LiberationSans (`8f586378...`)
  tampoco; la brand font `MatchBallance Display SDF` (`e8d387e46e6028b44be7d3f70cf99724`, primer
  uso en escena: `TitleText`) tampoco es legacy.
- `tap_sfx_markers`: vacio `[]` (en `Game.unity` no hay `SfxControllerClick` `ac9546b5...`,
  `SfxControllerClickDown` `ecc1bd80...` ni `UiTapSfxMarker`). Los botones de derrota no tienen
  bloque `button` en el contrato (AD-6): sus OnClick son persistentes (no `m_Calls: []`) y se
  congelan por `expected_fields` (`m_Transition`, `m_TargetGraphic`, `m_Interactable`) + probe
  edit-mode en P2/P3.
- `preserve_docs`: 56 docs (Canvas_UI `1564453749-753`, GameOverPanel `1796818361-864`, Image
  `1974334986-989`, Continue `1096598809-813`, TMP `1616301570-573`, Duplicate `884172399-403`,
  TMP `1094079062-065`, TitlePlate `1877100041-044`, TitleText `1877100035-038` (GO/RT/CR/TMP),
  Tokens `1877100051-054`, fitter `1877100060`, GameManager `1489016466-468`, Main Camera
  `519420028/029/031/032/033`, MessagesUI `1267294489-492`). No incluye `240425793/240425794`
  (TutorialOverlay: instancia de prefab sin doc class-1 propia).
- `expected_fields` congela 29 docs (Canvas/CanvasScaler/Raycaster, GameOverPanel RT/Image/fitter,
  TitlePlate, TitleText GO/RT/CR/TMP (texto, brand font, tamano, color, alineacion, raycast,
  autosizing), Tokens, Image, Continue Image/Button/TMP y Duplicate Image/Button/TMP (los 2
  labels TMP con brand font `m_fontAsset`/`m_sharedMaterial`, S1b), GameManager
  refs, camara orthographic, inactivos WinPanel y MessagesUI). Los `expected_fields` de victory
  sobre `1796818361` (`m_IsActive "0"`), `664787916` (`m_IsActive "0"`) y `1489016467` se
  conservan.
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

- A1: el titulo es un TMP `"DEFEAT"` 56 pt blanco con la brand font sobre la placa sin barra
  (P2a); las 3 fichas usan barras bone placeholder decorativas (no hay TMP de montos; no se
  inventa texto adicional ni localizacion). Fallback si la brand SDF no renderizara en TMP:
  LiberationSans SDF bold conservando rect/pt/color.
- A2: las 3 fichas y sus barras son decorativas; el oro ganado se acredita al Continuar
  (`AddCoinsAndLoadScene`) y se ve en BallPass, no en el panel.
- A3: el backdrop es una reinterpretacion Layer del concepto (paleta plum calma y olas
  slate/teal se mantienen; no es identico y no tiene las cuñas ink de las esquinas que pedia el
  prompt).
- A4: PvP local usa los mismos paneles `WinPanel`/`GameOverPanel` (P1-framed a proposito, portrait
  lock); la regla "resultado PvP en horizontal" queda fuera de alcance.
- A5: aprobacion auto-delegada 2026-12-19; wave v26 produccion / v27-verify capturas;
  `v14/defeat.jpg` referencia.
- A6: label `"Duplicate coins"` a 32 pt (en vez de 50) para entrar en la pill 304x128; continue
  50 pt en pill 522x205.
- A7: `GameManager` agrega reveal/guard en runtime (CanvasGroup runtime + DOTween/UniTask, 0
  campos serializados nuevos, 0 cambios al YAML de escena ni al doc `1489016467`); sin tocar
  `WinPanel`/`TutorialOverlay`/HUD (`Canvas_UI_In_Game`); sin reordenar paneles como Canvas
  roots; OnClick persistentes, oro/XP/BallPass/musica intactos.
- A8: retiro v1 documentado solo de `ui_result_lose_01` (`Assets/Sprites/GameOver.png`): PNG y
  `.meta` quedan; `YouWin.png` ya fue retirado por victory; `Button_UI.png` y la fuente TMP siguen
  compartidas.
- A9: primer uso en escena de la brand font `MatchBallance Display SDF` (`e8d387...`, atlas
  estatico con A-Z) en `TitleText`; sin outline (contraste blanco `#FFFFFF` sobre magenta central
  `#D7174F` = 5.1:1; bordes `#B81545` = 6.2:1; bone-light daba 4.2:1 y se descarto). El candidato
  de placa con barra (v26) queda superado por el reemplazo de 2026-12-21.

## Captura

- Estado unico `defeat` (kit v1.2): `show: [1564453749, 1796818361]` (Canvas_UI root + GameOverPanel
  hijo inactivo), `hide`: las 11 raices visuales de `Game.unity` (`873050376` Canvas_BG,
  `932947921` EventSystem, `1109489078` Virtual Camera, `1002574008` Canvas_UI_In_Game,
  `1594678063` Player (1), `413823414` Player (2), `1489016466` GameManager, `1860302738`
  InputPlayer, `1806038872` TimeLineToStart, `1424823045` CheckerOfBallsBalance, `1219948768`
  Matchballance_0). Quedan activos `Main Camera` (`519420028`, necesaria para `camera.Render()`) y
  los prefab roots no visuales (TutorialOverlay no dibuja en edit mode). WinPanel queda inactivo.
  `place` no-op sobre GameOverPanel: `[{"go": 1796818361, "rect_file_id": 1796818362,
  "anchoredPosition": [0, 0]}]` (ejercita la ruta v1.2 y restaura en `finally`).
- Tamanos: 900x1900, 900x1600, 900x1950; baselines
  `Docs/art/verify/defeat/capture/defeat_900x1900.png`, `defeat_900x1600.png`,
  `defeat_900x1950.png`; frescas en `Temp/screen-captures/defeat/`.
- Tolerancias de diff iguales a Splash/Login/MainMenu/BallPass/Victory: `pixel_tolerance 16`,
  `bad_ratio_max 0.005`, `mean_abs_max 2.0`; sin hashes de captura (DRL-4).
- 15 probes, `min_fraction 0.9` (headline 0.13), recetas en P1a contra los rasters aprobados;
  confirmados sobre los 3 baselines en P3 (ver `Docs/art/verify/defeat/README.md`). El probe de la
  barra bone (zona liberada) se reemplazo por dos probes: cuerpo magenta en la zona liberada
  `[164,592,36,20]` (fraccion 1.000 en los 3 tamanos) y cobertura de tinta blanca del headline
  `[0,592,300,56]` (`#FFFFFF`; medido en P3 sobre las 3 baselines TMP 0.2158 / 0.2129 / 0.2162 ->
  `min_fraction 0.13` = 0.2129 - 0.08); sus rects miden el raster/TMP de la escena. Los 3 probes
  de backdrop se midieron sobre `ui_defeat_backdrop_01.png`
  (1080x1920) mapeando el rect de canvas a pixel con el nodo Backdrop full-stretch +
  AspectRatioFitter EnvelopeParent 0.5625 (`Wr = 0.5625*H`, `Hr = H`, centrado; `ix = (cx/Wr +
  0.5)*1080`, `iy = (0.5 - cy/H)*1920`; crop con inset 2 px) en los 3 tamanos y tomando min/max
  por canal +-12 (clamp 0..255). El probe 3 se movio a ground limpio abajo-izquierda
  (`[-390,-560,30,16]`) porque el candidato aprobado tiene olas teal/slate en el tercio inferior
  que no son invariantes entre tamanos. Los probes de piezas (4-15) se midieron sobre los rasters
  @2x aprobados mapeando el rect de canvas al pixel del raster (`(canvas - pos + size/2) * 2` con
  inset 2 px raster). En P3 el probe 8 paso de h=10 a h=8 (borde redondeado del box tomaba una
  fila antialias: 0.90 -> 1.00 en los 3 baselines); el resto de probes se confirmo sobre los
  baselines (1.00 en los 3 tamanos). Valores exactos (medidos en 2026-12-19; el title cambio en
  2026-12-21 y sus probes 4-6 se re-miden en P3): probe 10 (224,214,205); probe 6 (198,25,75);
  probe 7 (30,156,158); probe 8/9 (29,14,19); probe 11/12 (157,135,137); probe 14 (122,158,158);
  probe 15 (103,141,144) con variacion 97..109/135..147/138..151. Lock de diseno respetados:
  probe 7 (campo teal local 236..280 x 250..300), probe 11/12 (cuerpo mauve 233..249 x 51..67 y
  475..489 x 52.2..66.2), probe 13 (cuerpo rosa 76..106 x 79.6..101.6), probe 14/15 (cuerpo
  gris-teal 27..41 x 49.2..67.2 y 47..77 x 85.2..93.2). Ajustes menores de apertura para
  respetar los locks: punto derecho de la ficha R en (486,74) r4.8 (y 69.2..78.8, debajo del lock
  52.2..66.2), lagrima de la ficha C en x 292..305 y lagrima de la ficha R en y 91.5..106 (fuera
  de las barras).

## Bloque json (unico, maquina)

```json
{
  "version": 1,
  "screen": "defeat",
  "art_dir": "Defeat",
  "scene": "Assets/Scenes/Game.unity",
  "reference": {
    "concept": "Docs/art/evidence/concepts/v14/defeat.jpg",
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
      "id": "ui_defeat_backdrop_01",
      "output": "Assets/Art/UI/Defeat/ui_defeat_backdrop_01.png",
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
          "workflow": "run_model (base_model flux auto-picked, LoRA matchballance-style-v1 applied, modality image, 1080x1920, batch_size 4, reference Docs/art/evidence/concepts/v14/defeat.jpg, session a815319d-36fd-4c90-b937-e30165381f3d, inference 38b0420a-c001-4b45-bd53-f251868ff977)",
          "prompt": "Vertical 9:16 mobile game defeat screen background, MatchBallance style. Calm muted deep plum ground (#332234, #382E41) with soft low-contrast swirl blobs in lighter and darker plum (#443147, #251821). Lower third: slate blue-grey blobs (#323947, #333947) rising from the bottom edge, dark ink wedges (#1E0F12, #1E0B11) at the bottom corners. A few tiny sparse teal (#1E9C9E) specks and small dots. Low contrast, quieter than a victory screen. Keep the central 70% dark and free for chrome. No character, no text, no letters, no logo, no UI, no plate, no banner, no medallion, no ring, no vinyl, no tokens, no coins, no pills, no buttons, no frame, no border.",
          "candidate_asset_id": "1b6b1462-aa79-4d9f-9039-a79fc98d81a1",
          "cu_cost": 6.8,
          "concept": "v14/defeat.jpg"
        },
        "approved_piece": "Docs/art/ui/defeat/approved/ui_defeat_backdrop_01.png",
        "approved_sha256": "e193cee5fcac5b8e5db657862cbce13e3536e61ec34c51ec807ed1a10d663f00",
        "approval": {
          "state": "approved",
          "approved_by": "maintainer (auto-delegated)",
          "date": "2026-12-19",
          "review_url": "https://luisplata.github.io/MatchBall/v26/bg_candidate_a_1b6b1462.png"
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
      "id": "ui_defeat_title_01",
      "output": "Assets/Art/UI/Defeat/ui_defeat_title_01.png",
      "px": [
        810,
        327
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
          "source": "Docs/art/ui/defeat/src/ui_defeat_title_01.svg",
          "viewBox": "0 0 810 327",
          "reference": [
            "Docs/art/evidence/concepts/v14/defeat.jpg"
          ]
        },
        "raster": {
          "tool": "Google Chrome 159.0.8154.112 headless --screenshot (--default-background-color=00000000, --force-device-scale-factor=1)",
          "wrapper": "img al tamano completo del viewport @2x (sin recorte; esquinas alpha 0)"
        },
        "approved_piece": "Docs/art/ui/defeat/approved/ui_defeat_title_01@2x.png",
        "approved_sha256": "e792d361a45e241fe2e67c2b30bc944d51bdc1192e2972373807858989b156ce",
        "approval": {
          "state": "approved",
          "approved_by": "maintainer (auto-delegated)",
          "date": "2026-12-21",
          "review_url": "https://luisplata.github.io/MatchBall/v63/resultados_defeat_title_preview_2x.png"
        }
      },
      "build": {
        "op": "fit",
        "fit": "cover",
        "resample": "lanczos",
        "to": [
          810,
          327
        ]
      }
    },
    {
      "id": "ui_defeat_medallion_01",
      "output": "Assets/Art/UI/Defeat/ui_defeat_medallion_01.png",
      "px": [
        660,
        660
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
          "source": "Docs/art/ui/defeat/src/ui_defeat_medallion_01.svg",
          "viewBox": "0 0 660 660",
          "reference": [
            "Docs/art/evidence/concepts/v14/defeat.jpg"
          ]
        },
        "raster": {
          "tool": "Google Chrome 159.0.8154.112 headless --screenshot (--default-background-color=00000000, --force-device-scale-factor=1)",
          "wrapper": "img al tamano completo del viewport @2x (sin recorte; esquinas alpha 0)"
        },
        "approved_piece": "Docs/art/ui/defeat/approved/ui_defeat_medallion_01@2x.png",
        "approved_sha256": "7498e796ac9b6286806866d0fa2a592723058fe82b74b43b7a022ef3fed4845c",
        "approval": {
          "state": "approved",
          "approved_by": "maintainer (auto-delegated)",
          "date": "2026-12-19",
          "review_url": "https://luisplata.github.io/MatchBall/v26/defeat_medallion_preview_2x.png"
        }
      },
      "build": {
        "op": "fit",
        "fit": "cover",
        "resample": "lanczos",
        "to": [
          660,
          660
        ]
      }
    },
    {
      "id": "ui_defeat_tokens_01",
      "output": "Assets/Art/UI/Defeat/ui_defeat_tokens_01.png",
      "px": [
        530,
        160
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
          "source": "Docs/art/ui/defeat/src/ui_defeat_tokens_01.svg",
          "viewBox": "0 0 530 160",
          "reference": [
            "Docs/art/evidence/concepts/v14/defeat.jpg"
          ]
        },
        "raster": {
          "tool": "Google Chrome 159.0.8154.112 headless --screenshot (--default-background-color=00000000, --force-device-scale-factor=1)",
          "wrapper": "img al tamano completo del viewport @2x (sin recorte; esquinas alpha 0)"
        },
        "approved_piece": "Docs/art/ui/defeat/approved/ui_defeat_tokens_01@2x.png",
        "approved_sha256": "f1be1a733a33159d616d25f41c9f5b88e9ae3ff3f45c645d20e10606435c71c6",
        "approval": {
          "state": "approved",
          "approved_by": "maintainer (auto-delegated)",
          "date": "2026-12-19",
          "review_url": "https://luisplata.github.io/MatchBall/v26/defeat_tokens_preview_2x.png"
        }
      },
      "build": {
        "op": "fit",
        "fit": "cover",
        "resample": "lanczos",
        "to": [
          530,
          160
        ]
      }
    },
    {
      "id": "ui_defeat_btn_primary_01",
      "output": "Assets/Art/UI/Defeat/ui_defeat_btn_primary_01.png",
      "px": [
        522,
        205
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
          "source": "Docs/art/ui/defeat/src/ui_defeat_btn_primary_01.svg",
          "viewBox": "0 0 522 205",
          "reference": [
            "Docs/art/evidence/concepts/v14/defeat.jpg"
          ]
        },
        "raster": {
          "tool": "Google Chrome 159.0.8154.112 headless --screenshot (--default-background-color=00000000, --force-device-scale-factor=1)",
          "wrapper": "img al tamano completo del viewport @2x (sin recorte; esquinas alpha 0)"
        },
        "approved_piece": "Docs/art/ui/defeat/approved/ui_defeat_btn_primary_01@2x.png",
        "approved_sha256": "bda83fafe0094060528901ec40830c2c8d703de939f52557d383d666b1b8f356",
        "approval": {
          "state": "approved",
          "approved_by": "maintainer (auto-delegated)",
          "date": "2026-12-19",
          "review_url": "https://luisplata.github.io/MatchBall/v26/defeat_btn_primary_preview_2x.png"
        }
      },
      "build": {
        "op": "fit",
        "fit": "cover",
        "resample": "lanczos",
        "to": [
          522,
          205
        ]
      }
    },
    {
      "id": "ui_defeat_btn_secondary_01",
      "output": "Assets/Art/UI/Defeat/ui_defeat_btn_secondary_01.png",
      "px": [
        304,
        128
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
          "source": "Docs/art/ui/defeat/src/ui_defeat_btn_secondary_01.svg",
          "viewBox": "0 0 304 128",
          "reference": [
            "Docs/art/evidence/concepts/v14/defeat.jpg"
          ]
        },
        "raster": {
          "tool": "Google Chrome 159.0.8154.112 headless --screenshot (--default-background-color=00000000, --force-device-scale-factor=1)",
          "wrapper": "img al tamano completo del viewport @2x (sin recorte; esquinas alpha 0)"
        },
        "approved_piece": "Docs/art/ui/defeat/approved/ui_defeat_btn_secondary_01@2x.png",
        "approved_sha256": "c2b38abd37c65c6d41dada7f9f35120c755c7cbf11c4cf257ada6bef089d51d2",
        "approval": {
          "state": "approved",
          "approved_by": "maintainer (auto-delegated)",
          "date": "2026-12-19",
          "review_url": "https://luisplata.github.io/MatchBall/v26/defeat_btn_secondary_preview_2x.png"
        }
      },
      "build": {
        "op": "fit",
        "fit": "cover",
        "resample": "lanczos",
        "to": [
          304,
          128
        ]
      }
    }
  ],
  "nodes": [
    {
      "piece": "ui_defeat_backdrop_01",
      "go": 1796818361,
      "path": "Canvas_UI/GameOverPanel",
      "component": "Image",
      "file_id": 1796818363,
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
        "go": 1796818361,
        "component": 1877100060,
        "aspectMode": 4,
        "aspectRatio": 0.5625
      }
    },
    {
      "piece": "ui_defeat_title_01",
      "go": 1877100041,
      "path": "Canvas_UI/GameOverPanel/TitlePlate",
      "component": "Image",
      "file_id": 1877100044,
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
          562.1
        ],
        "sizeDelta": [
          810,
          327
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
      "piece": "ui_defeat_medallion_01",
      "go": 1974334986,
      "path": "Canvas_UI/GameOverPanel/Image",
      "component": "Image",
      "file_id": 1974334988,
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
          94.5
        ],
        "sizeDelta": [
          660,
          660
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
      "piece": "ui_defeat_tokens_01",
      "go": 1877100051,
      "path": "Canvas_UI/GameOverPanel/Tokens",
      "component": "Image",
      "file_id": 1877100054,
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
          -336.3
        ],
        "sizeDelta": [
          530,
          160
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
      "piece": "ui_defeat_btn_primary_01",
      "go": 1096598809,
      "path": "Canvas_UI/GameOverPanel/Continue",
      "component": "Image",
      "file_id": 1096598812,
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
          -550.9
        ],
        "sizeDelta": [
          522,
          205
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
        "go": 1616301570,
        "component": 1616301572,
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
      "piece": "ui_defeat_btn_secondary_01",
      "go": 884172399,
      "path": "Canvas_UI/GameOverPanel/Duplicate",
      "component": "Image",
      "file_id": 884172402,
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
          -691.8
        ],
        "sizeDelta": [
          304,
          128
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
        "go": 1094079062,
        "component": 1094079064,
        "text": "Duplicate coins",
        "color": [
          0.1019608,
          0.054902,
          0.0627451,
          1
        ],
        "fontSize": 32,
        "fontStyle": 0
      }
    }
  ],
  "invariants": {
    "forbidden_guids_in_scene": [
      "1c0f4c9635ff5a84da4a7b96fce23543"
    ],
    "preserve_docs": [
      1564453749,
      1564453750,
      1564453751,
      1564453752,
      1564453753,
      1796818361,
      1796818362,
      1796818363,
      1796818364,
      1974334986,
      1974334987,
      1974334988,
      1974334989,
      1096598809,
      1096598810,
      1096598811,
      1096598812,
      1096598813,
      1616301570,
      1616301571,
      1616301572,
      1616301573,
      884172399,
      884172400,
      884172401,
      884172402,
      884172403,
      1094079062,
      1094079063,
      1094079064,
      1094079065,
      1877100041,
      1877100042,
      1877100043,
      1877100044,
      1877100035,
      1877100036,
      1877100037,
      1877100038,
      1877100051,
      1877100052,
      1877100053,
      1877100054,
      1877100060,
      1489016466,
      1489016467,
      1489016468,
      519420028,
      519420029,
      519420031,
      519420032,
      519420033,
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
      "1796818361": {
        "m_IsActive": "0"
      },
      "1796818362": {
        "m_Father": "{fileID: 1564453753}",
        "m_AnchorMin": "{x: 0, y: 0}",
        "m_AnchorMax": "{x: 1, y: 1}",
        "m_AnchoredPosition": "{x: 0, y: 0}",
        "m_SizeDelta": "{x: 0, y: 0}",
        "m_Pivot": "{x: 0.5, y: 0.5}"
      },
      "1796818363": {
        "m_Color": "{r: 1, g: 1, b: 1, a: 1}",
        "m_RaycastTarget": "1",
        "m_Sprite": "guid:28bcc1b74d01a482b2a9618b30fbc288",
        "m_Type": "0",
        "m_PreserveAspect": "1"
      },
      "1877100060": {
        "m_Script": "guid:86710e43de46f6f4bac7c8e50813a599",
        "m_AspectMode": "4",
        "m_AspectRatio": "0.5625"
      },
      "1877100042": {
        "m_Father": "{fileID: 1796818362}",
        "m_AnchorMin": "{x: 0.5, y: 0.5}",
        "m_AnchorMax": "{x: 0.5, y: 0.5}",
        "m_AnchoredPosition": "{x: 0, y: 562.1}",
        "m_SizeDelta": "{x: 810, y: 327}",
        "m_Pivot": "{x: 0.5, y: 0.5}"
      },
      "1877100044": {
        "m_RaycastTarget": "0",
        "m_Sprite": "guid:759b614a73bfe44ad402be2b441757b9",
        "m_Type": "0",
        "m_PreserveAspect": "1"
      },
      "1877100052": {
        "m_Father": "{fileID: 1796818362}",
        "m_AnchorMin": "{x: 0.5, y: 0.5}",
        "m_AnchorMax": "{x: 0.5, y: 0.5}",
        "m_AnchoredPosition": "{x: 0, y: -336.3}",
        "m_SizeDelta": "{x: 530, y: 160}",
        "m_Pivot": "{x: 0.5, y: 0.5}"
      },
      "1877100054": {
        "m_RaycastTarget": "0",
        "m_Sprite": "guid:a7143b5788312d322b81846d2fa31222",
        "m_Type": "0",
        "m_PreserveAspect": "1"
      },
      "1974334987": {
        "m_AnchorMin": "{x: 0.5, y: 0.5}",
        "m_AnchorMax": "{x: 0.5, y: 0.5}",
        "m_AnchoredPosition": "{x: 0, y: 94.5}",
        "m_SizeDelta": "{x: 660, y: 660}",
        "m_Pivot": "{x: 0.5, y: 0.5}"
      },
      "1974334988": {
        "m_RaycastTarget": "0",
        "m_Sprite": "guid:ee4184060f9df45e864e4a1c878fffd2",
        "m_Type": "0",
        "m_PreserveAspect": "1"
      },
      "1096598810": {
        "m_AnchoredPosition": "{x: 0, y: -550.9}",
        "m_SizeDelta": "{x: 522, y: 205}"
      },
      "1096598812": {
        "m_RaycastTarget": "1",
        "m_Sprite": "guid:4fbed11a264c6618c17c53cabf6bf387",
        "m_Type": "0",
        "m_PreserveAspect": "1"
      },
      "1096598811": {
        "m_Transition": "1",
        "m_TargetGraphic": "{fileID: 1096598812}",
        "m_Interactable": "1"
      },
      "1616301572": {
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
      "884172400": {
        "m_AnchoredPosition": "{x: 0, y: -691.8}",
        "m_SizeDelta": "{x: 304, y: 128}"
      },
      "884172402": {
        "m_RaycastTarget": "1",
        "m_Sprite": "guid:7945b35b9e145f28c129449ea272c485",
        "m_Type": "0",
        "m_PreserveAspect": "1"
      },
      "884172401": {
        "m_Transition": "1",
        "m_TargetGraphic": "{fileID: 884172402}",
        "m_Interactable": "1"
      },
      "1094079064": {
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
        "gameOverPanel": "{fileID: 1796818361}",
        "youWinPanel": "{fileID: 664787916}",
        "messagePanel": "{fileID: 1267294489}"
      },
      "519420031": {
        "orthographic": "1"
      },
      "664787916": {
        "m_IsActive": "0"
      },
      "1267294489": {
        "m_IsActive": "0"
      },
      "1877100035": {
        "m_Name": "TitleText",
        "m_IsActive": "1"
      },
      "1877100036": {
        "m_Father": "{fileID: 1877100042}",
        "m_AnchorMin": "{x: 0.5, y: 0.5}",
        "m_AnchorMax": "{x: 0.5, y: 0.5}",
        "m_AnchoredPosition": "{x: 0, y: 30}",
        "m_SizeDelta": "{x: 620, y: 90}",
        "m_Pivot": "{x: 0.5, y: 0.5}"
      },
      "1877100037": {
        "m_GameObject": "{fileID: 1877100035}",
        "m_CullTransparentMesh": "1"
      },
      "1877100038": {
        "m_text": "DEFEAT",
        "m_fontAsset": "{fileID: 11400000, guid: e8d387e46e6028b44be7d3f70cf99724, type: 2}",
        "m_sharedMaterial": "{fileID: 2606188074476775290, guid: e8d387e46e6028b44be7d3f70cf99724, type: 2}",
        "m_fontSize": "56",
        "m_fontSizeBase": "56",
        "m_fontStyle": "0",
        "rgba": "4294967295",
        "m_fontColor": "{r: 1, g: 1, b: 1, a: 1}",
        "m_enableAutoSizing": "0",
        "m_HorizontalAlignment": "2",
        "m_VerticalAlignment": "512",
        "m_RaycastTarget": "0",
        "m_TextWrappingMode": "1",
        "m_overflowMode": "0"
      }
    },
    "inactive_gos": [
      1796818361,
      664787916,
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
    "fresh_dir": "Temp/screen-captures/defeat",
    "baseline_dir": "Docs/art/verify/defeat/capture",
    "sizes": [
      "900x1900",
      "900x1600",
      "900x1950"
    ],
    "states": [
      {
        "id": "defeat",
        "show": [
          1564453749,
          1796818361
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
            "go": 1796818361,
            "rect_file_id": 1796818362,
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
        "state": "defeat",
        "rect": [
          -390,
          80,
          36,
          24
        ],
        "rgb": [
          [
            60,
            87
          ],
          [
            20,
            47
          ],
          [
            57,
            84
          ]
        ],
        "min_fraction": 0.9,
        "why": "backdrop plum arriba-izquierda (fuera del chrome); medido del backdrop aprobado en P1a en 900x1900/900x1600/900x1950 (inset 2 px): RGB real min (72,32,69), max (75,35,72) +-12"
      },
      {
        "state": "defeat",
        "rect": [
          390,
          80,
          36,
          24
        ],
        "rgb": [
          [
            60,
            87
          ],
          [
            20,
            47
          ],
          [
            57,
            84
          ]
        ],
        "min_fraction": 0.9,
        "why": "backdrop plum arriba-derecha; medido del backdrop aprobado en P1a en los 3 tamanos (inset 2 px): RGB real min (72,32,69), max (75,35,72) +-12"
      },
      {
        "state": "defeat",
        "rect": [
          -390,
          -560,
          30,
          16
        ],
        "rgb": [
          [
            61,
            88
          ],
          [
            21,
            47
          ],
          [
            58,
            84
          ]
        ],
        "min_fraction": 0.9,
        "why": "backdrop plum abajo-izquierda junto a la pill primaria; rect movido desde el nominal [-380,-720] porque el candidato aprobado tiene olas teal/slate en el tercio inferior que cambian de fila entre 900x1600 y 900x1900 (el nominal caia sobre teal a 1600 y sobre ground a 1900); medido en los 3 tamanos (inset 2 px): RGB real min (73,33,70), max (76,35,72) +-12"
      },
      {
        "state": "defeat",
        "rect": [
          164,
          592,
          36,
          20
        ],
        "rgb": [
          [
            198,
            221
          ],
          [
            14,
            34
          ],
          [
            68,
            88
          ]
        ],
        "min_fraction": 0.9,
        "why": "cuerpo magenta de la placa en la zona liberada por la barra (a la derecha del headline TMP) (#D7174F->#C91A4C); medido del raster @2x: ~(210,24,78), rango +-10; min_fraction provisional, se confirma en P3"
      },
      {
        "state": "defeat",
        "rect": [
          0,
          592,
          300,
          56
        ],
        "rgb": [
          [
            235,
            255
          ],
          [
            235,
            255
          ],
          [
            235,
            255
          ]
        ],
        "min_fraction": 0.13,
        "why": "cobertura de tinta blanca del headline TMP 'DEFEAT' 56pt blanco #FFFFFF sobre el slab magenta (glifo ~210x39u centrado en (0,592.1)); medido en P3 sobre las 3 baselines TMP: 0.2158 / 0.2129 / 0.2162 (900x1900 / 1600 / 1950); min_fraction 0.13 = 0.2129 - 0.08"
      },
      {
        "state": "defeat",
        "rect": [
          -155,
          520,
          16,
          10
        ],
        "rgb": [
          [
            186,
            210
          ],
          [
            13,
            37
          ],
          [
            63,
            87
          ]
        ],
        "min_fraction": 0.9,
        "why": "slab magenta de la placa bajo el headline (#C91A4C..#B81545); medido del raster @2x: (198,25,75) (min 197,25,74 max 199,25,76), rango +-12"
      },
      {
        "state": "defeat",
        "rect": [
          -73,
          150.5,
          26,
          26
        ],
        "rgb": [
          [
            18,
            42
          ],
          [
            144,
            168
          ],
          [
            146,
            170
          ]
        ],
        "min_fraction": 0.9,
        "why": "campo teal solido del swirl del medallon (#1E9C9E, lock local 236..280 x 250..300); medido del raster @2x: (30,156,158) exacto, rango +-12"
      },
      {
        "state": "defeat",
        "rect": [
          0,
          362.5,
          12,
          8
        ],
        "rgb": [
          [
            17,
            41
          ],
          [
            2,
            26
          ],
          [
            7,
            31
          ]
        ],
        "min_fraction": 0.9,
        "why": "rim ink del medallon arriba (#1D0E13, r 262.5..273.5); medido del raster @2x: (29,14,19) exacto, rango +-12; rect h 10->8 en P3: con h=10 el borde redondeado del probe box tomaba una fila con antialias y daba fraccion 0.90 exacta en los 3 baselines; con h=8 da 1.00 (96/96) en los 3"
      },
      {
        "state": "defeat",
        "rect": [
          -324,
          94.5,
          8,
          12
        ],
        "rgb": [
          [
            17,
            41
          ],
          [
            2,
            26
          ],
          [
            7,
            31
          ]
        ],
        "min_fraction": 0.9,
        "why": "anillo exterior ink del medallon a la izquierda (#1D0E13, r 320..330); medido del raster @2x: (29,14,19) exacto, rango +-12"
      },
      {
        "state": "defeat",
        "rect": [
          -190.6,
          -337.9,
          32,
          10
        ],
        "rgb": [
          [
            212,
            236
          ],
          [
            202,
            226
          ],
          [
            193,
            217
          ]
        ],
        "min_fraction": 0.9,
        "why": "barra bone embebida de la ficha L (#E0D6CD, local 48.8..100.1 x 72..91.2); medido del raster @2x: (224,214,205) exacto, rango +-12"
      },
      {
        "state": "defeat",
        "rect": [
          -24,
          -315,
          16,
          16
        ],
        "rgb": [
          [
            144,
            170
          ],
          [
            122,
            148
          ],
          [
            124,
            150
          ]
        ],
        "min_fraction": 0.9,
        "why": "cuerpo mauve limpio de la ficha C (#9C8688, lock local 233..249 x 51..67); medido del raster @2x: (157,135,137) (min 156,134,136 max 158,136,138), rango +-12"
      },
      {
        "state": "defeat",
        "rect": [
          217,
          -315.5,
          14,
          14
        ],
        "rgb": [
          [
            144,
            170
          ],
          [
            122,
            148
          ],
          [
            124,
            150
          ]
        ],
        "min_fraction": 0.9,
        "why": "cuerpo mauve limpio de la ficha R (#9C8688, lock local 475..489 x 52.2..66.2); medido del raster @2x: (157,135,137) (min 156,134,136 max 158,136,138), rango +-12"
      },
      {
        "state": "defeat",
        "rect": [
          -170,
          -539,
          30,
          22
        ],
        "rgb": [
          [
            219,
            249
          ],
          [
            8,
            46
          ],
          [
            67,
            103
          ]
        ],
        "min_fraction": 0.9,
        "why": "cuerpo rosa limpio de la pill primaria a la izquierda del label (#EA1450, lock local 76..106 x 79.6..101.6); medido del raster @2x: min (231,20,79), max (237,34,91), rango +-12"
      },
      {
        "state": "defeat",
        "rect": [
          -118,
          -686,
          14,
          18
        ],
        "rgb": [
          [
            110,
            134
          ],
          [
            146,
            170
          ],
          [
            146,
            170
          ]
        ],
        "min_fraction": 0.9,
        "why": "cuerpo gris-teal limpio de la pill secundaria (#7A9E9E, lock local 27..41 x 49.2..67.2); medido del raster @2x: (122,158,158) exacto, rango +-12"
      },
      {
        "state": "defeat",
        "rect": [
          -90,
          -717,
          30,
          8
        ],
        "rgb": [
          [
            85,
            121
          ],
          [
            123,
            159
          ],
          [
            126,
            163
          ]
        ],
        "min_fraction": 0.9,
        "why": "franja baja gris-teal de la pill secundaria bajo el label (#6C9296..#547A7D, lock local 47..77 x 85.2..93.2); medido del raster @2x: min (97,135,138), max (109,147,151), rango +-12"
      }
    ]
  }
}
```
