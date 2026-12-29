# Contrato de pantalla: MainMenu (Screen Kit v1.1)

Pantalla **MainMenu** (menu principal base de `Assets/Scenes/MainMenu.unity`, segundo piloto
del pipeline de UI sobre Screen Kit v1.1). El contrato es este documento: prosa para humanos +
un unico bloque cercado json (abajo) que `build_screen.py` consume y que `check_screen.py`
valida. El formato y las reglas viven en `Docs/art/pipeline-ui-screens-v1.md`.

## Que cubre

- Escena: `Assets/Scenes/MainMenu.unity`, canvas unico `Canvas` (GO `1765404667`, Canvas
  `1765404670`) ScreenSpaceCamera, camara `180168347`, plane 100, sorting order 0, CanvasScaler
  `900x1900` match 0. `CanvasDialog` (`1626486999`) no forma parte del contrato ni de los
  estados de captura.
- Concepto aprobado: `Docs/art/ui/menu.svg` (1080x1920, sha256
  `cfc4736163dd4b1f8d3b5693d081ba2b7f2a084127fa1967510fcc45248ef098`). Escala uniforme
  `s = 900/1080 = 5/6` (`x = (svgx - 540) * s`, `y = (960 - svgy) * s`) que mapea el concepto
  exactamente al safe core 900x1600 con anclas centradas (0.5, 0.5), sin estirar verticalmente
  en frames altos. El ancho de boton 400 (44.4% de 900) sigue al concepto por encima de la
  guia de 1/3 de ancho.
- Piezas nuevas bajo `Assets/Art/UI/MainMenu/` (`art_dir: "MainMenu"`), presupuesto **0 CU**
  (`estimated_cu: 0`, `cap_cu: 0`, `spent_cu: 0`): 4 reusos byte-identicos de insumos del
  concepto + 1 card compuesta (base SVG solo pill de tagline + mascota del cliente MB) + 1 logo del
  cliente MB. El builder baja el raster aprobado con LANCZOS al `px_entrega`
  o compone las capas de un `build.op composite`; no rasteriza SVG ni dibuja arte.
  - `ui_mainmenu_bg_01.png` 1080x1920 opaco (copia de `Docs/art/ui/bg/bg1.jpg`, fit cover).
  - `ui_mainmenu_logo_01.png` 448x245 cutout: **logo del cliente MB "MATCH BALLANCE"** (wordmark
    blanco con contorno magenta/plum, rayo teal en la A y splash naranja/magenta; entregado en
    `MB/LOGO/1798487379172.png`) copiado a
    `Docs/art/brand/export/logo_cliente_mb_2624x1534.png` (alpha-crop + resize lanczos).
    **Unica pieza con texto horneado de todo el pipeline** (excepcion declarada en
    `Docs/art/pipeline-ui-screens-v1.md`): el titulo ya no es texto localizable.
  - `ui_mainmenu_card_01.png` 680x600 cutout: **mascota del cliente MB + pill de tagline**
    (2026-12-29, sin placa magenta). Base SVG solo con la pill de tagline (sin placa magenta,
    sin sombra ni highlight, sin texto) rasterizada @2x + mascota
    `Docs/art/characters/cliente_mb/mascota_recorte.png` (alpha-crop de
    `mascota_1986x1984.png`, entregada en `MB/LOGO/1798487713716.png`) compuesta con
    `build.op composite`; la mascota flota sobre el fondo del menu con las patas sobre la pill
    de tagline. El 2026-12-29 se retiro la placa magenta (cuerpo con gradiente + sombra +
    highlight) a pedido del cliente; se conservan la mascota, la pill y el label TMP. Ya no
    quedan bolas circulares; el texto sigue siendo TMP vivo.
  - `ui_mainmenu_btn_play_01.png` 400x168, `ui_mainmenu_btn_shop_01.png` 400x175,
    `ui_mainmenu_btn_ballpass_01.png` 400x167, `ui_mainmenu_btn_settings_01.png` 400x175:
    copias byte-identicas de `Docs/art/ui/btn/norm/{orange,teal,magenta,bone}.png` con
    `fit stretch` (500x210 -> px de entrega; el concepto usa `preserveAspectRatio="none"` y el
    rect del nodo conserva los flotantes 400x168.33 / 175 / 166.67 / 175 con
    `m_PreserveAspect 0`).
- Retiro (S2): la placa de titulo `ui_mainmenu_title_01` (810x230) y su label TMP "MATCH
  BALLANCE" (GO `1985000101`, RT `1985000102`, CR `1985000103`, TMP `1985000104`) se retiraron
  del contrato, manifiesto, ledger y escena; su PNG + `.meta`
  (`Assets/Art/UI/MainMenu/ui_mainmenu_title_01.png`) y su fuente/approved
  (`Docs/art/ui/mainmenu/{src,approved}/`) se conservan sin referencias (precedente
  `login`/`splash`).
- 7 nodos: BG (`138677706`/Image `138677708` + AspectRatioFitter nuevo `138677711`), Title
  (`98294573`/Image `98294577`, ahora el sprite del logo), Card (`1667539686`/Image
  `1667539688`) y 4 botones (PLAY `686077421`, SHOP `244726868`, BALLPASS `1295401738`,
  SETTINGS `202596974`), con 5 labels TMP nuevos (GO/TMP `1985000111`-`1985000154`) hijos de
  Card y cada boton; el Title ya no tiene label.
- Layout S2: el Title pasa a `pos [0, 676.5]`, `sizeDelta [556, 245]` (logo 2.27:1, `m_Children
  []`) y Card + 4 botones bajan 88 unidades (Card `[0, 253.67]`; PLAY `[0, -147.17]`, SHOP
  `[0, -333.83]`, BALLPASS `[0, -521.33]`, SETTINGS `[0, -708.83]`). En el safe core 900x1600:
  logo arriba `676.5 + 122.5 = 799`, SETTINGS abajo `-708.83 - 87.5 = -796.33`; todo dentro de
  +-800 (logo a 1 px del borde superior, SETTINGS a 3.7 px del inferior).
- El cableado de la escena, los 2 materiales TMP de outline y el retiro de placeholders v1 se
  ejecutan en P2 (`MainMenu.unity`); este contrato y el builder no tocan la escena.

## Referencia y aprobacion (0.2 / 1.5 / 1.7)

- Concepto de referencia: `Docs/art/ui/menu.svg`, sha256
  `cfc4736163dd4b1f8d3b5693d081ba2b7f2a084127fa1967510fcc45248ef098`.
- Fuentes SVG en `Docs/art/ui/mainmenu/src/`: `ui_mainmenu_card_01_base.svg` (2026-12-29;
  width 816, height 720, viewBox `132 190 816 720`; **solo la pill de tagline**
  `rect x235 y756 610x64 rx32 #1A0E10 40%`; sin `<defs>`, sin `cardGrad`/`soft`, sin placa
  magenta, sombra ni highlight, **sin bolas ni `<text>`**); no contiene `<text>` (los textos
  son TMP en la escena). Las fuentes retiradas `ui_mainmenu_card_01.svg` (con las 3 bolas v1) y
  `ui_mainmenu_title_01.svg` (width 972, height 276, viewBox `54 20 972 276`, filtro `soft`
  blur 10) se conservan sin referencias.
- Rasters aprobados @2x en `Docs/art/ui/mainmenu/approved/`:
  - `ui_mainmenu_card_01_base@2x.png` 1632x1440 sha256
    `d78f8dbb9c2075f33b842c2ecb591f88dd8fc3f27468167adcb97964376fe1d5`: raster de
    `ui_mainmenu_card_01_base.svg` producido con Google Chrome 159.0.8154.113 headless
    (`--screenshot`, `--default-background-color=00000000`, `--force-device-scale-factor=1`,
    viewport 1632x1440, wrapper HTML con `img` al tamano de viewport); contiene solo la pill
    (bbox 206..1425 x 1132..1259, alfa max 102, resto transparente). Es insumo (`inputs`) y
    capa base del composite.
  - `ui_mainmenu_card_01@2x.png` 1360x1200 sha256
    `c836532106fc2a5c8a024f6cf938fc6eac0878439f54669f435052b4294ae149`: **preview aprobada
    @2x** del composite (mismas capas que el build a 2x: base `[0,0,1360,1200]` + mascota
    `[300,82,704,856]`, compuesta con `ui_screen_kit.op_composite`). El build a 680x600 no lee
    esos pixeles: compone `build.layers` y solo valida el sha del preview aprobado.
  - `ui_mainmenu_logo_01@2x.png` 896x490 sha256
    `cd2a2415b669dc19dceaa0fc8508802ab53abc1230f9050e50521a85306eb815`: derivado 100% del
    logo del cliente MB `Docs/art/brand/export/logo_cliente_mb_2624x1534.png` (sha256
    `bb58e5b1f7f4691d32c7ee28ebba76f03d24dbf917a65eb880b16a4993d49ac3`, 2624x1534 RGBA,
    entregado en `MB/LOGO/1798487379172.png`): recorte al bounding box del canal alfa
    (97,45..2562,1388 -> 2465x1343, aspecto 1.8354) + resize LANCZOS a 896x490; el builder
    baja 2:1 exacto (`fit cover`) a 448x245. 0 CU, sin generacion IA.
  - La placa retirada `ui_mainmenu_title_01@2x.png` (1944x552) se conserva sin referencias.
- Reusos: `ui_mainmenu_bg_01.jpg` = `Docs/art/ui/bg/bg1.jpg` sha
  `238e61942785554e9ddd7aa1e5335788c4d33f206fea17d06ded2d624911339b`; botones =
  `norm/orange.png` `dd631abdabb0b313cde55c32d81eab635e7c0560e8f98e32861514f2c973b169`,
  `norm/teal.png` `7671e3338bbbb77048d346e120ea8c3019707a7eb54d67d0b2a4f7f78aeec466`,
  `norm/magenta.png` `ee787bff5ef2cbb965d8c4581cd8290e4b9440adbd1aa04f232742ee7e6db75f`,
  `norm/bone.png` `54724c8cbdd385c8f299e6f96915523cd09832ce8d04f54a103f23cf5a0c9825`.
- Aprobacion: fecha 2026-12-17 para bg/botones, `maintainer (auto-delegated)`, pagina de
  revision `https://luisplata.github.io/MatchBall/v18/index.html`. El logo
  `ui_mainmenu_logo_01` y la card `ui_mainmenu_card_01` vigentes son arte entregada por el
  **cliente (MB)** el 2026-12-28 (`approved_by: "cliente (MB)"`, pagina de revision
  `https://luisplata.github.io/MatchBall/v69-cliente-mb/index.html`); reemplazan las
  versiones del 2026-12-27 (S2/S3a, `maintainer (auto-delegated)`,
  `https://luisplata.github.io/MatchBall/v67-feedback-cliente/index.html`). La card
  `ui_mainmenu_card_01` se re-aprobo el 2026-12-29 (`date: "2026-12-29"`, mismo
  `approved_by`/`review_url` v69 como referencia del arte del cliente) al retirarle la placa
  magenta por feedback del cliente del 2026-12-29 (sin pagina de revision nueva). Cada pieza
  registra `approval.state = approved`, `approved_by`, `date`, `review_url`, `approved_piece`
  y `approved_sha256`; los composites registran `inputs[{path,sha256}]` + `recipe` con sha
  reales verificados por el contrato. Costo 0 CU.

## Reglas de entrega

- `px_entrega` es el tamano final en Unity; `max_tex <= 2048`; PNG RGBA8 sin chunks ICC/gAMA.
- `.meta` canonico Unity 6 TextureImporter (plantilla de `Assets/Sprites/BG_V2.png.meta`):
  Single, PPU 100, pivot 0.5/0.5, border 0, maxTextureSize 2048, sin mipmaps, sRGB,
  alphaIsTransparency, Bilinear, calidad 50. GUID deterministico
  `md5("darkvoid.screenkit/v1:mainmenu:{piece_id}")` en 8-4-4-4-12:
  bg `2fe3b924-1779-f53f-3bf9-7e000ad1b1df`,
  logo `9b8c514c-e8df-9062-62bb-285e7c615786`,
  card `dbb1744a-ff3d-f388-487a-4d36d6bd883b`,
  play `6635985b-f8c3-43b1-d5ed-b5ad07705288`,
  shop `a420ca45-f35a-7c73-8738-9fb008145e80`,
  ballpass `ee99df79-e4be-83f4-e38a-cc9b2a252f31`,
  settings `84665398-30cc-8f69-a4bf-eaab2b954cfa`.
  (La placa retirada `ui_mainmenu_title_01` tenia `7a7aebc4-89a6-1657-5018-2cc483510e0e`; su
  `.meta` se conserva.)
- Ledger UI: `Docs/art/deliveries-ui-v1.csv` (`pieza,sha256,autor,fecha`), `autor` = source
  (todo `composite`), `fecha` = 2026-12-17 (logo `ui_mainmenu_logo_01`: 2026-12-28, arte
  entregada por el cliente MB; card `ui_mainmenu_card_01`: 2026-12-29, arte del cliente MB
  con la placa magenta retirada). La fila
  `ui_mainmenu_title_01.png` se quito del ledger en S2. Manifiesto:
  `Docs/art/screens/mainmenu.build.json`.
- Labels TMP: 5 GOs nuevos hijos de Card y los 4 botones (el Title ya no tiene label); textos
  literales `"EQUILIBRA LAS BOLAS"`, `"PLAY"`, `"SHOP"`, `"BALLPASS"`, `"SETTINGS"`; tamanos
  26 / 64 / 62 / 47 / 49 (retune S1a: MatchBallance Display Regular es ~0.88x el ancho de
  LiberationSans SDF Bold a igual tamano; se subio ~4-6% para igualar la altura de
  mayusculas); **MatchBallance Display SDF** Regular (`m_fontAsset`
  `{fileID: 11400000, guid: e8d387e46e6028b44be7d3f70cf99724, type: 2}`, `m_fontStyle 0`, sin
  bold sintetico); fill blanco + outline `#1A0E10` (~0.2; tagline ~0.15) mediante **material
  preset TMP standalone** referenciado por `m_sharedMaterial` (`mainmenu_label_outline_020` /
  `_015`; TMP no serializa `m_outlineColor`/`m_outlineWidth` en el componente: esas claves
  nunca se escriben en el YAML), salvo SETTINGS con fill `#1A0E10`, sin outline y material
  default de la fuente de marca (`{fileID: 2606188074476775290, guid:
  e8d387e46e6028b44be7d3f70cf99724, type: 2}`). `expected_fields` congela `m_fontAsset` en los
  5 labels TMP y `m_sharedMaterial` en SETTINGS; los 4 labels con outline los valida
  `WIRE-LABEL-OUTLINE` contra su preset. Los presets `mainmenu_label_outline_020` / `_015` se
  reapuntaron al atlas de marca (S1a: `_MainTex` `{fileID: 4476316700971885379, guid:
  e8d387e46e6028b44be7d3f70cf99724, type: 2}`, `_TextureWidth/Height` 2048, `_GradientScale 10`,
  `_ScaleRatioA/B/C` 0.9/1/0.73125, `_FaceDilate 0`, keyword `OUTLINE_ON`, `_OutlineWidth`
  0.2/0.15, `_OutlineColor` ink). Alineacion medio-centro (`m_HorizontalAlignment 2`, `m_VerticalAlignment 512`),
  `m_RaycastTarget 0`, fijadas via `expected_fields`. Los 4 labels con outline (tagline y
  botones) quedan centrados en su nodo; el label del Title ("MATCH BALLANCE", GO
  `1985000101`-TMP `1985000104`) se elimino en S2 junto con su doc; la tagline sobre la pill de
  la card lleva offset
  `m_AnchoredPosition {x: 0, y: -198.33}` en su TR `1985000112` (centro en canvas y 143.33,
  pill del concepto svg y 788 -> `y = (960 - 788) * 5/6`), afinado en P3 tras la revision
  visual de las primeras capturas y fijado via `expected_fields`. El `Button` inerte del Title
  (`98294576`, `m_Interactable 0`, `m_Transition 1`, `m_TargetGraphic 98294577`) tiene
  `m_DisabledColor {r: 1, g: 1, b: 1, a: 1}` (antes el default `0.784,0.784,0.784,0.502`):
  con blanco opaco el estado `Disabled` no altera la opacidad del sprite del Titulo (el logo se
  renderiza a plena opacidad; antes la placa se oscurecia al ~50%) sin cambiar el estado
  deshabilitado ni el onClick. Fijado via `expected_fields`.
- `capture.probes` usa coordenadas del canvas 900x1900 centrado: `rect = [x, y, w, h]` en
  unidades de canvas (centro en 0,0, y hacia arriba); mapeo a pixel
  `(450 + x - w/2, H/2 - y - h/2, w, h)`. Los 11 probes estan afinados contra los 3 baselines
  reales (tabla medida en `Docs/art/verify/mainmenu/README.md`): el probe 1 muestrea el
  relleno blanco de una letra del wordmark del logo del cliente (`[-182, 649, 24, 10]`); el
  probe 2 (`[-200, 378.67, 30, 24]`, mismo rect que antes) ya no muestrea el cuerpo magenta de
  la card: desde 2026-12-29 la placa se retiro y ese rect cae sobre el fondo del menu (rango
  R 0..175, G 0..60, B 0..115: cubre el fondo oscuro y el blob rosa que asoma a 900x1600, y
  excluye el magenta viejo 238,26,85); los probes 3-5 (2026-12-28) muestrean a la mascota del
  cliente MB: cabeza cyan (`[-40, 412, 20, 20]`), manga de la capucha violeta
  (`[93, 323, 16, 16]`) y panza cyan claro (`[5, 255, 20, 20]`), con `min_fraction 0.9`
  (fraccion medida 1.000 en los 3 tamanos); las franjas de boton 6-9 se ubican +60 unidades de
  canvas sobre el centro del boton (por encima de las mayusculas TMP centradas; BALLPASS en
  `y -464`); el probe de fondo lateral oscuro (10) queda en el borde izquierdo
  (`[-370, 140, 20, 40]`), sin cambios; y el probe 11 (2026-12-29) muestrea la pill de
  tagline a la derecha de la mascota (`[230, 55, 20, 12]`, barra oscura semi-transparente
  `#1A0E10` al 40% sobre el fondo, medido 42,17,31), con `min_fraction 0.9` (1.000 en los 3
  tamanos).

## Limitaciones temporales

- Los paneles legacy que abren los botones (GameOptions, Store, Configuration, Profile, Heroes)
  conservan sus visuales legacy; este change no los rediseña.
- Home queda oculto (`m_IsActive 0`): Store se cierra solo via BALLPASS (carga de escena) y
  GameOptions solo via SHOP -> Store o BALLPASS; Configuration conserva su boton Return.
- Queda oculta la entrada a Help/Instruccions/Tutorial, Profile panel, Heroes y los contadores
  vivos de copas/monedas (siguen activos y actualizandose en TMP inactivo; nunca se hornean).
  Tutorial sigue alcanzable via GameOptions cuando `TutorialCompleted != true`.
- Los placeholders legacy `ui_menu_btn_play_pressed_01` y
  `ui_hud_btn_settings_pressed_01` se retiran: PLAY y SETTINGS pasan a `m_Transition 1`
  (ColorTint) con `m_PressedSprite` limpiado.
- Tipografia de marca MatchBallance Display SDF Regular (142 glifos) en lugar de Arial Black,
  con outline via material preset TMP en vez de campos del componente; los glifos fuera del set
  de marca (p.ej. `# @ ^ { } ~`) caen al fallback LiberationSans SDF declarado en `TMP Settings`
  `m_fallbackFontAssets`. El Font Asset de marca y su atlas no se modifican.
- **Excepcion de texto horneado (S2)**: el titulo de MainMenu es el logo de marca
  `ui_mainmenu_logo_01`, cuya imagen contiene el texto "MATCH BALLANCE" horneado (marca, no
  texto de UI). Es la **unica** pieza con texto horneado de todo el pipeline de pantallas y se
  registra en `Docs/art/pipeline-ui-screens-v1.md`; MainMenu no tiene titulo localizable. El
  resto del texto de MainMenu (tagline `1985000114`, labels de botones `1985000124`-`154`) sigue
  siendo TMP vivo; no se hornea ningun otro texto. El label TMP del Title ("MATCH BALLANCE") y
  la placa `ui_mainmenu_title_01` se retiraron.
- El ancho de boton 400 (44.4%) sigue al concepto por encima de la guia de 1/3.
- **Personaje en la card (2026-12-28, reemplaza a S3a)**: `ui_mainmenu_card_01` es un
  composite de la base sin bolas + `Docs/art/characters/cliente_mb/mascota_recorte.png`
  (1597x1939, alpha-crop de la mascota entregada por el cliente en `MB/LOGO/1798487713716.png`)
  en `rect [150, 41, 352, 428]`, dentro de la card y con las patas sobre la pill de tagline
  (sin texto horneado). Las poses RobotTest (`Docs/art/characters/robot_test/*`, S3a) quedan
  como insumo sin referencias; el prefab `robot_test.prefab` nunca se uso en runtime.
- **Placa magenta retirada (2026-12-29)**: por feedback del cliente, `ui_mainmenu_card_01`
  pierde el cuadrado magenta (cuerpo con gradiente + sombra + highlight) de la base; la base
  queda solo con la pill de tagline (mismo rect) y la mascota del cliente flota sobre el fondo
  del menu con las patas sobre la pill. Misma pieza/id/px/GUID `dbb1744a-ff3d-f388-487a-4d36d6bd883b`,
  mismo nodo Card `1667539686`/Image `1667539688` (680x600, `pos [0, 253.67]`), mismos probes
  3-5 de la mascota; `MainMenu.unity` no se toca. Las cards de GameOptions no cambian.

## Captura

- Estado unico `menu`: muestra el canvas raiz `1765404667` (no oculta nada; `CanvasDialog`
  queda inactivo en disco y fuera de alcance).
- Tamanos: 900x1900, 900x1600, 900x1950; baselines
  `Docs/art/verify/mainmenu/capture/menu_<W>x<H>.png`; frescas en
  `Temp/screen-captures/mainmenu/`.
- Tolerancias de diff iguales a Splash: `pixel_tolerance 16`, `bad_ratio_max 0.005`,
  `mean_abs_max 2.0`; sin hashes de captura (DRL-4). Probes 11 (relleno blanco del wordmark del
  logo, fondo del menu donde estaba la placa magenta, mascota del cliente MB: cabeza / manga de
  capucha / panza, 4 franjas superiores de botones, fondo lateral oscuro y pill de tagline),
  `min_fraction 0.9`.

## Bloque json (unico, maquina)

```json
{
  "version": 1,
  "screen": "mainmenu",
  "art_dir": "MainMenu",
  "scene": "Assets/Scenes/MainMenu.unity",
  "reference": {
    "concept": "Docs/art/ui/menu.svg",
    "wave": "v18"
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
      "id": "ui_mainmenu_bg_01",
      "output": "Assets/Art/UI/MainMenu/ui_mainmenu_bg_01.png",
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
        "recipe": "reuse: byte-identical copy bg1.jpg (exact image embedded in menu.svg); fit cover 1088x1920 -> 1080x1920 crops 4px/side",
        "approved_piece": "Docs/art/ui/mainmenu/approved/ui_mainmenu_bg_01.jpg",
        "approved_sha256": "238e61942785554e9ddd7aa1e5335788c4d33f206fea17d06ded2d624911339b",
        "approval": {
          "state": "approved",
          "approved_by": "maintainer (auto-delegated)",
          "date": "2026-12-17",
          "review_url": "https://luisplata.github.io/MatchBall/v18/index.html"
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
      "id": "ui_mainmenu_logo_01",
      "output": "Assets/Art/UI/MainMenu/ui_mainmenu_logo_01.png",
      "px": [
        448,
        245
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
            "path": "Docs/art/brand/export/logo_cliente_mb_2624x1534.png",
            "sha256": "bb58e5b1f7f4691d32c7ee28ebba76f03d24dbf917a65eb880b16a4993d49ac3"
          }
        ],
        "recipe": "client logo (MB/LOGO 1798487379172.png, entregado por el cliente el 2026-12-28): alpha-crop de Docs/art/brand/export/logo_cliente_mb_2624x1534.png (bbox 97,45..2562,1388 -> 2465x1343, aspect 1.8354) resized lanczos al approved @2x 896x490; build fit cover 896x490 -> 448x245 (downscale 2:1 exacto, sin crop). Excepcion de texto horneado: la marca MATCH BALLANCE es parte de la imagen del logo; MainMenu no tiene titulo TMP",
        "approved_piece": "Docs/art/ui/mainmenu/approved/ui_mainmenu_logo_01@2x.png",
        "approved_sha256": "cd2a2415b669dc19dceaa0fc8508802ab53abc1230f9050e50521a85306eb815",
        "approval": {
          "state": "approved",
          "approved_by": "cliente (MB)",
          "date": "2026-12-28",
          "review_url": "https://luisplata.github.io/MatchBall/v69-cliente-mb/index.html"
        }
      },
      "build": {
        "op": "fit",
        "fit": "cover",
        "resample": "lanczos",
        "to": [
          448,
          245
        ]
      }
    },
    {
      "id": "ui_mainmenu_card_01",
      "output": "Assets/Art/UI/MainMenu/ui_mainmenu_card_01.png",
      "px": [
        680,
        600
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
            "path": "Docs/art/ui/mainmenu/approved/ui_mainmenu_card_01_base@2x.png",
            "sha256": "d78f8dbb9c2075f33b842c2ecb591f88dd8fc3f27468167adcb97964376fe1d5"
          },
          {
            "path": "Docs/art/characters/cliente_mb/mascota_recorte.png",
            "sha256": "f4ea88fc1f14c4df9b5501606867ec4df16c4eb26c79f5dcc9c1864b61d701ce"
          }
        ],
        "recipe": "card base (SVG solo pill de tagline, sin placa magenta ni sombra ni highlight; 2026-12-29) rasterizado con Chrome headless @2x 1632x1440 + mascota del cliente MB (Docs/art/characters/cliente_mb/mascota_recorte.png, alpha-crop 1597x1939 de mascota_1986x1984.png) compuesto en build.op composite: base rect [0,0,680,600], mascota rect [150,41,352,428] (flotando sobre el fondo del menu, patas sobre la pill de tagline). Approved @2x = mismas capas a 2x (1360x1200, mascota rect [300,82,704,856]). 0 CU",
        "raster": {
          "tool": "Google Chrome 159.0.8154.113 headless --screenshot (--default-background-color=00000000, --force-device-scale-factor=1)",
          "viewport": [
            1632,
            1440
          ],
          "approved_px": [
            1632,
            1440
          ],
          "scale": "2x"
        },
        "approved_piece": "Docs/art/ui/mainmenu/approved/ui_mainmenu_card_01@2x.png",
        "approved_sha256": "c836532106fc2a5c8a024f6cf938fc6eac0878439f54669f435052b4294ae149",
        "approval": {
          "state": "approved",
          "approved_by": "cliente (MB)",
          "date": "2026-12-29",
          "review_url": "https://luisplata.github.io/MatchBall/v69-cliente-mb/index.html"
        }
      },
      "build": {
        "op": "composite",
        "to": [
          680,
          600
        ],
        "layers": [
          {
            "path": "Docs/art/ui/mainmenu/approved/ui_mainmenu_card_01_base@2x.png",
            "rect": [
              0,
              0,
              680,
              600
            ]
          },
          {
            "path": "Docs/art/characters/cliente_mb/mascota_recorte.png",
            "rect": [
              150,
              41,
              352,
              428
            ]
          }
        ]
      }
    },
    {
      "id": "ui_mainmenu_btn_play_01",
      "output": "Assets/Art/UI/MainMenu/ui_mainmenu_btn_play_01.png",
      "px": [
        400,
        168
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
        "recipe": "reuse: byte-identical copy norm/orange.png (500x210, exact menu.svg image1); fit stretch 500x210 -> 400x168 (concept uses preserveAspectRatio none; node rect 400x168.33)",
        "approved_piece": "Docs/art/ui/mainmenu/approved/ui_mainmenu_btn_play_01.png",
        "approved_sha256": "dd631abdabb0b313cde55c32d81eab635e7c0560e8f98e32861514f2c973b169",
        "approval": {
          "state": "approved",
          "approved_by": "maintainer (auto-delegated)",
          "date": "2026-12-17",
          "review_url": "https://luisplata.github.io/MatchBall/v18/index.html"
        }
      },
      "build": {
        "op": "fit",
        "fit": "stretch",
        "resample": "lanczos",
        "to": [
          400,
          168
        ]
      }
    },
    {
      "id": "ui_mainmenu_btn_shop_01",
      "output": "Assets/Art/UI/MainMenu/ui_mainmenu_btn_shop_01.png",
      "px": [
        400,
        175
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
        "recipe": "reuse: byte-identical copy norm/teal.png (500x210, exact menu.svg image); fit stretch 500x210 -> 400x175 (concept uses preserveAspectRatio none; node rect 400x175)",
        "approved_piece": "Docs/art/ui/mainmenu/approved/ui_mainmenu_btn_shop_01.png",
        "approved_sha256": "7671e3338bbbb77048d346e120ea8c3019707a7eb54d67d0b2a4f7f78aeec466",
        "approval": {
          "state": "approved",
          "approved_by": "maintainer (auto-delegated)",
          "date": "2026-12-17",
          "review_url": "https://luisplata.github.io/MatchBall/v18/index.html"
        }
      },
      "build": {
        "op": "fit",
        "fit": "stretch",
        "resample": "lanczos",
        "to": [
          400,
          175
        ]
      }
    },
    {
      "id": "ui_mainmenu_btn_ballpass_01",
      "output": "Assets/Art/UI/MainMenu/ui_mainmenu_btn_ballpass_01.png",
      "px": [
        400,
        167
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
            "path": "Docs/art/ui/btn/norm/magenta.png",
            "sha256": "ee787bff5ef2cbb965d8c4581cd8290e4b9440adbd1aa04f232742ee7e6db75f"
          }
        ],
        "recipe": "reuse: byte-identical copy norm/magenta.png (500x210, exact menu.svg image); fit stretch 500x210 -> 400x167 (concept uses preserveAspectRatio none; node rect 400x166.67)",
        "approved_piece": "Docs/art/ui/mainmenu/approved/ui_mainmenu_btn_ballpass_01.png",
        "approved_sha256": "ee787bff5ef2cbb965d8c4581cd8290e4b9440adbd1aa04f232742ee7e6db75f",
        "approval": {
          "state": "approved",
          "approved_by": "maintainer (auto-delegated)",
          "date": "2026-12-17",
          "review_url": "https://luisplata.github.io/MatchBall/v18/index.html"
        }
      },
      "build": {
        "op": "fit",
        "fit": "stretch",
        "resample": "lanczos",
        "to": [
          400,
          167
        ]
      }
    },
    {
      "id": "ui_mainmenu_btn_settings_01",
      "output": "Assets/Art/UI/MainMenu/ui_mainmenu_btn_settings_01.png",
      "px": [
        400,
        175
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
            "path": "Docs/art/ui/btn/norm/bone.png",
            "sha256": "54724c8cbdd385c8f299e6f96915523cd09832ce8d04f54a103f23cf5a0c9825"
          }
        ],
        "recipe": "reuse: byte-identical copy norm/bone.png (500x210, exact menu.svg image); fit stretch 500x210 -> 400x175 (concept uses preserveAspectRatio none; node rect 400x175)",
        "approved_piece": "Docs/art/ui/mainmenu/approved/ui_mainmenu_btn_settings_01.png",
        "approved_sha256": "54724c8cbdd385c8f299e6f96915523cd09832ce8d04f54a103f23cf5a0c9825",
        "approval": {
          "state": "approved",
          "approved_by": "maintainer (auto-delegated)",
          "date": "2026-12-17",
          "review_url": "https://luisplata.github.io/MatchBall/v18/index.html"
        }
      },
      "build": {
        "op": "fit",
        "fit": "stretch",
        "resample": "lanczos",
        "to": [
          400,
          175
        ]
      }
    }
  ],
  "nodes": [
    {
      "piece": "ui_mainmenu_bg_01",
      "go": 138677706,
      "path": "Canvas/BG",
      "component": "Image",
      "file_id": 138677708,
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
        "go": 138677706,
        "component": 138677711,
        "aspectMode": 4,
        "aspectRatio": 0.5625
      }
    },
    {
      "piece": "ui_mainmenu_logo_01",
      "go": 98294573,
      "path": "Canvas/Title",
      "component": "Image",
      "file_id": 98294577,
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
          676.5
        ],
        "sizeDelta": [
          448,
          245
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
      "piece": "ui_mainmenu_card_01",
      "go": 1667539686,
      "path": "Canvas/Image",
      "component": "Image",
      "file_id": 1667539688,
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
          253.67
        ],
        "sizeDelta": [
          680,
          600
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
      "label": {
        "go": 1985000111,
        "component": 1985000114,
        "text": "EQUILIBRA LAS BOLAS",
        "color": [
          1,
          1,
          1,
          1
        ],
        "fontSize": 26,
        "fontStyle": 0,
        "outlineColor": [
          0.1019608,
          0.05490196,
          0.0627451,
          1
        ],
        "outlineWidth": 0.15
      }
    },
    {
      "piece": "ui_mainmenu_btn_play_01",
      "go": 686077421,
      "path": "Canvas/Button_Play",
      "component": "Image",
      "file_id": 686077424,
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
          -147.17
        ],
        "sizeDelta": [
          400,
          168.33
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
      "preserveAspect": 0,
      "button": {
        "component": 686077423,
        "transition": 1,
        "targetGraphic": 686077424
      },
      "label": {
        "go": 1985000121,
        "component": 1985000124,
        "text": "PLAY",
        "color": [
          1,
          1,
          1,
          1
        ],
        "fontSize": 64,
        "fontStyle": 0,
        "outlineColor": [
          0.1019608,
          0.05490196,
          0.0627451,
          1
        ],
        "outlineWidth": 0.2
      }
    },
    {
      "piece": "ui_mainmenu_btn_shop_01",
      "go": 244726868,
      "path": "Canvas/Menu/Store",
      "component": "Image",
      "file_id": 244726870,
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
          -333.83
        ],
        "sizeDelta": [
          400,
          175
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
      "preserveAspect": 0,
      "button": {
        "component": 244726872,
        "transition": 1,
        "targetGraphic": 244726870
      },
      "label": {
        "go": 1985000131,
        "component": 1985000134,
        "text": "SHOP",
        "color": [
          1,
          1,
          1,
          1
        ],
        "fontSize": 62,
        "fontStyle": 0,
        "outlineColor": [
          0.1019608,
          0.05490196,
          0.0627451,
          1
        ],
        "outlineWidth": 0.2
      }
    },
    {
      "piece": "ui_mainmenu_btn_ballpass_01",
      "go": 1295401738,
      "path": "Canvas/Menu/Ballpass",
      "component": "Image",
      "file_id": 1295401740,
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
          -521.33
        ],
        "sizeDelta": [
          400,
          166.67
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
      "preserveAspect": 0,
      "button": {
        "component": 1295401742,
        "transition": 1,
        "targetGraphic": 1295401740
      },
      "label": {
        "go": 1985000141,
        "component": 1985000144,
        "text": "BALLPASS",
        "color": [
          1,
          1,
          1,
          1
        ],
        "fontSize": 47,
        "fontStyle": 0,
        "outlineColor": [
          0.1019608,
          0.05490196,
          0.0627451,
          1
        ],
        "outlineWidth": 0.2
      }
    },
    {
      "piece": "ui_mainmenu_btn_settings_01",
      "go": 202596974,
      "path": "Canvas/Profile/Settings",
      "component": "Image",
      "file_id": 202596976,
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
          -708.83
        ],
        "sizeDelta": [
          400,
          175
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
      "preserveAspect": 0,
      "button": {
        "component": 202596978,
        "transition": 1,
        "targetGraphic": 202596976
      },
      "label": {
        "go": 1985000151,
        "component": 1985000154,
        "text": "SETTINGS",
        "color": [
          0.1019608,
          0.05490196,
          0.0627451,
          1
        ],
        "fontSize": 49,
        "fontStyle": 0
      }
    }
  ],
  "invariants": {
    "forbidden_guids_in_scene": [
      "7d8a0062ac56e89469677eb2a53d94c4",
      "1001ef0c0755f6a4087e561a7d3e561e",
      "ab028c1172ad65e4bac4a0e63ee29eeb",
      "278f7b61540df7c4eaa3189f1e37451f",
      "9963175359c0802499e219cd4d5850e2",
      "3cf0f683473b5754dbdb2a047370dcdf",
      "0fb5a98c35385804598eaa1577f8ba87"
    ],
    "preserve_docs": [
      1765404668,
      1765404669,
      1765404670,
      1765404671,
      1684275013,
      1684275014,
      1684275015,
      1684275016,
      1212599874,
      1212599875,
      138677707,
      138677708,
      138677709,
      138677710,
      587598625,
      587598626,
      587598627,
      1667539687,
      1667539688,
      1667539689,
      686077422,
      686077423,
      686077424,
      686077425,
      686077426,
      98294574,
      98294575,
      98294576,
      98294577,
      98294578,
      2052526147,
      2052526148,
      2052526149,
      108417842,
      108417843,
      108417844,
      108417845,
      108417846,
      244726869,
      244726870,
      244726871,
      244726872,
      244726873,
      1295401739,
      1295401740,
      1295401741,
      1295401742,
      1295401743,
      710130479,
      710130481,
      680983711,
      680983712,
      680983713,
      680983714,
      648719674,
      648719675,
      648719676,
      1105137550,
      1105137551,
      1105137552,
      1105137553,
      146594294,
      146594295,
      146594296,
      2055632273,
      2055632274,
      2055632275,
      2055632276,
      495751039,
      495751040,
      495751041,
      495751042,
      495751043,
      202596975,
      202596976,
      202596977,
      202596978,
      202596979,
      526794096,
      526794097,
      526794098,
      526794099,
      526794100,
      526794102,
      526794103,
      1145341975,
      1145341976,
      1145341977,
      1145341978,
      1145341979,
      1145341980,
      988236329,
      988236330,
      988236331,
      988236332,
      328980549,
      328980550,
      328980552,
      328980553,
      1120369558,
      1120369560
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
      "526794097": {
        "m_AnchoredPosition": "{x: -2000, y: 0}"
      },
      "1145341976": {
        "m_AnchoredPosition": "{x: -2000, y: 0}"
      },
      "988236330": {
        "m_AnchoredPosition": "{x: -2000, y: 0}"
      },
      "328980550": {
        "m_AnchoredPosition": "{x: -2000, y: 0}"
      },
      "2052526147": {
        "m_AnchorMin": "{x: 0.5, y: 0.5}",
        "m_AnchorMax": "{x: 0.5, y: 0.5}",
        "m_AnchoredPosition": "{x: 0, y: 0}",
        "m_SizeDelta": "{x: 900, y: 1600}",
        "m_Pivot": "{x: 0.5, y: 0.5}"
      },
      "710130479": {
        "m_AnchorMin": "{x: 0.5, y: 0.5}",
        "m_AnchorMax": "{x: 0.5, y: 0.5}",
        "m_AnchoredPosition": "{x: 0, y: 0}",
        "m_SizeDelta": "{x: 900, y: 1600}",
        "m_Pivot": "{x: 0.5, y: 0.5}"
      },
      "2052526148": {
        "m_Enabled": "0"
      },
      "686077423": {
        "m_Transition": "1",
        "m_TargetGraphic": "{fileID: 686077424}",
        "m_PressedSprite": "{fileID: 0}",
        "m_Interactable": "1"
      },
      "244726872": {
        "m_Transition": "1",
        "m_TargetGraphic": "{fileID: 244726870}",
        "m_PressedSprite": "{fileID: 0}",
        "m_Interactable": "1"
      },
      "1295401742": {
        "m_Transition": "1",
        "m_TargetGraphic": "{fileID: 1295401740}",
        "m_PressedSprite": "{fileID: 0}",
        "m_Interactable": "1"
      },
      "202596978": {
        "m_Transition": "1",
        "m_TargetGraphic": "{fileID: 202596976}",
        "m_PressedSprite": "{fileID: 0}",
        "m_Interactable": "1"
      },
      "98294576": {
        "m_Transition": "1",
        "m_TargetGraphic": "{fileID: 98294577}",
        "m_Interactable": "0",
        "m_DisabledColor": "{r: 1, g: 1, b: 1, a: 1}"
      },
      "98294577": {
        "m_RaycastTarget": "0"
      },
      "1684275014": {
        "storeButton": "{fileID: 244726872}",
        "homeButton": "{fileID: 108417845}",
        "ballPass": "{fileID: 1295401742}",
        "settingsButton": "{fileID: 202596978}",
        "tutorialButton": "{fileID: 1239401667}",
        "helpPanel": "{fileID: 1448102724}"
      },
      "1212599874": {
        "profileImage": "{fileID: 0}",
        "profileCups": "{fileID: 1105137552}",
        "profileCurrency": "{fileID: 2055632275}"
      },
      "526794102": {
        "panel": "{fileID: 526794096}"
      },
      "1145341979": {
        "panel": "{fileID: 1145341975}"
      },
      "988236332": {
        "panel": "{fileID: 988236329}"
      },
      "328980553": {
        "panel": "{fileID: 328980549}"
      },
      "1684275015": {
        "panelDialog": "{fileID: 1626486999}",
        "canvasGroupDialog": "{fileID: 571018782}",
        "textDialog": "{fileID: 308864374}",
        "imageDialog": "{fileID: 1924739325}",
        "nextButton": "{fileID: 1855247063}",
        "buttonA": "{fileID: 1648012737}",
        "buttonB": "{fileID: 1367464333}",
        "panelOfQuestions": "{fileID: 1654161917}"
      },
      "1684275016": {
        "cardsParent": "{fileID: 986348771}"
      },
      "1985000112": {
        "m_AnchorMin": "{x: 0, y: 0}",
        "m_AnchorMax": "{x: 1, y: 1}",
        "m_AnchoredPosition": "{x: 0, y: -198.33}",
        "m_SizeDelta": "{x: 0, y: 0}",
        "m_Pivot": "{x: 0.5, y: 0.5}"
      },
      "1985000114": {
        "m_RaycastTarget": "0",
        "m_HorizontalAlignment": "2",
        "m_VerticalAlignment": "512",
        "m_fontSizeBase": "26",
        "m_fontAsset": "{fileID: 11400000, guid: e8d387e46e6028b44be7d3f70cf99724, type: 2}"
      },
      "1985000124": {
        "m_RaycastTarget": "0",
        "m_HorizontalAlignment": "2",
        "m_VerticalAlignment": "512",
        "m_fontSizeBase": "64",
        "m_fontAsset": "{fileID: 11400000, guid: e8d387e46e6028b44be7d3f70cf99724, type: 2}"
      },
      "1985000134": {
        "m_RaycastTarget": "0",
        "m_HorizontalAlignment": "2",
        "m_VerticalAlignment": "512",
        "m_fontSizeBase": "62",
        "m_fontAsset": "{fileID: 11400000, guid: e8d387e46e6028b44be7d3f70cf99724, type: 2}"
      },
      "1985000144": {
        "m_RaycastTarget": "0",
        "m_HorizontalAlignment": "2",
        "m_VerticalAlignment": "512",
        "m_fontSizeBase": "47",
        "m_fontAsset": "{fileID: 11400000, guid: e8d387e46e6028b44be7d3f70cf99724, type: 2}"
      },
      "1985000154": {
        "m_RaycastTarget": "0",
        "m_HorizontalAlignment": "2",
        "m_VerticalAlignment": "512",
        "m_fontSizeBase": "49",
        "m_fontAsset": "{fileID: 11400000, guid: e8d387e46e6028b44be7d3f70cf99724, type: 2}",
        "m_sharedMaterial": "{fileID: 2606188074476775290, guid: e8d387e46e6028b44be7d3f70cf99724, type: 2}"
      },
      "138677711": {
        "m_AspectMode": "4",
        "m_AspectRatio": "0.5625"
      }
    },
    "inactive_gos": [
      587598624,
      108417841,
      680983710,
      648719673,
      146594293,
      495751038
    ],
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
    "tap_sfx_markers": [
      686077426,
      244726873,
      1295401743,
      202596979
    ]
  },
  "capture": {
    "fresh_dir": "Temp/screen-captures/mainmenu",
    "baseline_dir": "Docs/art/verify/mainmenu/capture",
    "sizes": [
      "900x1900",
      "900x1600",
      "900x1950"
    ],
    "states": [
      {
        "id": "menu",
        "show": [
          1765404667
        ],
        "hide": []
      }
    ],
    "diff": {
      "pixel_tolerance": 16,
      "bad_ratio_max": 0.005,
      "mean_abs_max": 2.0
    },
    "probes": [
      {
        "state": "menu",
        "rect": [
          -182,
          649,
          24,
          10
        ],
        "rgb": [
          [
            200,
            255
          ],
          [
            200,
            255
          ],
          [
            200,
            255
          ]
        ],
        "min_fraction": 0.9,
        "why": "brand logo white letter fill (client MB MATCH BALLANCE wordmark) visible in menu state"
      },
      {
        "state": "menu",
        "rect": [
          -200,
          378.67,
          30,
          24
        ],
        "rgb": [
          [
            0,
            175
          ],
          [
            0,
            60
          ],
          [
            0,
            115
          ]
        ],
        "min_fraction": 0.9,
        "why": "menu background where the magenta card plate used to be (no plate) in menu state"
      },
      {
        "state": "menu",
        "rect": [
          -40,
          412,
          20,
          20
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
        "why": "client MB mascot cyan head on the card in menu state"
      },
      {
        "state": "menu",
        "rect": [
          93,
          323,
          16,
          16
        ],
        "rgb": [
          [
            65,
            115
          ],
          [
            25,
            70
          ],
          [
            78,
            125
          ]
        ],
        "min_fraction": 0.9,
        "why": "client MB mascot purple hoodie sleeve on the card in menu state"
      },
      {
        "state": "menu",
        "rect": [
          5,
          255,
          20,
          20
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
        "why": "client MB mascot light-cyan belly on the card in menu state"
      },
      {
        "state": "menu",
        "rect": [
          0,
          -87.17,
          80,
          12
        ],
        "rgb": [
          [
            200,
            255
          ],
          [
            80,
            190
          ],
          [
            0,
            90
          ]
        ],
        "min_fraction": 0.9,
        "why": "PLAY top orange band visible in menu state"
      },
      {
        "state": "menu",
        "rect": [
          0,
          -273.83,
          80,
          12
        ],
        "rgb": [
          [
            40,
            200
          ],
          [
            150,
            255
          ],
          [
            150,
            255
          ]
        ],
        "min_fraction": 0.9,
        "why": "SHOP top teal band visible in menu state"
      },
      {
        "state": "menu",
        "rect": [
          0,
          -464,
          80,
          12
        ],
        "rgb": [
          [
            180,
            255
          ],
          [
            40,
            180
          ],
          [
            90,
            200
          ]
        ],
        "min_fraction": 0.9,
        "why": "BALLPASS top magenta band visible in menu state"
      },
      {
        "state": "menu",
        "rect": [
          0,
          -648.83,
          80,
          12
        ],
        "rgb": [
          [
            180,
            255
          ],
          [
            170,
            255
          ],
          [
            170,
            255
          ]
        ],
        "min_fraction": 0.9,
        "why": "SETTINGS top bone band visible in menu state"
      },
      {
        "state": "menu",
        "rect": [
          -370,
          140,
          20,
          40
        ],
        "rgb": [
          [
            15,
            80
          ],
          [
            0,
            55
          ],
          [
            10,
            70
          ]
        ],
        "min_fraction": 0.9,
        "why": "dark background side probe visible in menu state"
      },
      {
        "state": "menu",
        "rect": [
          230,
          55,
          20,
          12
        ],
        "rgb": [
          [
            30,
            60
          ],
          [
            5,
            32
          ],
          [
            20,
            48
          ]
        ],
        "min_fraction": 0.9,
        "why": "tagline pill dark bar right of the mascot visible in menu state"
      }
    ]
  }
}
```
