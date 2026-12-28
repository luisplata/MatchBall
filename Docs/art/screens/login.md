# Contrato de pantalla: Login (Screen Kit v1.1)

Pantalla **Login** (capa login de `Assets/Scenes/Login.unity`, tercer piloto del pipeline de UI
sobre Screen Kit v1.1). El contrato es este documento: prosa para humanos + un unico bloque
cercado json (abajo) que `build_screen.py` consume y que `check_screen.py` valida. El formato y las
reglas viven en `Docs/art/pipeline-ui-screens-v1.md`.

## Que cubre

- Escena: `Assets/Scenes/Login.unity`. Capa login: Canvas root GO `1874291165` (Canvas
  `1874291168`, ScreenSpaceCamera, camara `647124091`, plane 100, sorting order 0, CanvasScaler
  `900x1900` match 0). La capa opening (Canvas `438133300`, orden 1) no se censa visualmente pero
  sus bindings de flujo (timeline, PlayableDirector `438133305`, SignalReceiver `803886387`,
  `Login` `941936719`) quedan invariantes.
- Concepto aprobado: `Docs/art/evidence/concepts/v12/login.jpg` (v12, 562x1000, sha256
  `1bcea41107241a719c9856e4b033d1f8f27adfad1c3256b62ea1bfa841f46dff`). Escala uniforme
  `s = 900/562 = 1.601423` (`x = (px - 281) * s`, `y = (500 - py) * s`) que mapea el concepto al
  safe core 900x1600 con anclas/pivot centrados (0.5, 0.5) en todos los nodos.
- Piezas nuevas bajo `Assets/Art/UI/Login/` (`art_dir: "Login"`), presupuesto **6.8 CU** de un
  cap de **24 CU** (`estimated_cu: 6.8`, `cap_cu: 24`, `spent_cu: 6.8`): 1 fondo Layer (1080x1920
  opaco) + 4 SVG cutout rasterizados @2x con Chrome headless (0 CU). El builder solo baja el
  raster aprobado con LANCZOS al `px_entrega`; no rasteriza SVG.
  - `ui_login_backdrop_01.png` 1080x1920 opaco: fondo full-bleed (ground plum libre en el centro,
    blobs magenta/naranja/teal y specks en bordes/esquinas; sin placa, dots, boton, terms, texto
    ni personaje), Layer.
  - `ui_login_plate_01.png` 573x178 cutout: pill oscuro `#1E0D13` rx 89 + 2 barras bone
    placeholder `#C6BCBD` (x 84.5 y 72 247x34 rx 17; x 350.5 y 72 136x34 rx 17), sin texto.
  - `ui_login_btn_01.png` 508x152 cutout: pill naranja glossy (lenguaje de la familia
    `ui_splash_btn_login_01.svg`; gradiente `#F58A1F`/`#F3750E`/`#EF5B01`, gloss/brillos
    `#FFA457`, depth `#9A4303`/`#6B2C03`, borde `#4A1E05` 4px, radios 74/69), sin texto.
  - `ui_login_dots_01.png` 130x32 cutout: 3 circulos r 15.5 en cx 16/65/114 cy 16, teal
    `#0EA3A1` (izq y centro) y naranja `#F7770C` (der), sin animacion ni texto.
  - `ui_login_terms_01.png` 240x18 cutout: barra bone `#C6BCBD` rx 9, sin texto, no interactiva.
- 5 nodos sobre la capa login: BG `1167615348`/Image `1167615350` (+ AspectRatioFitter
  `1167615353` EnvelopeParent), Title->plate `979641689`/Image `979641691`, Button->btn
  `1355960627`/Image `1355960630` (+ Button `1355960629` ColorTint y TMP label `791827991`/
  `791827993` "Login"), y 2 Image GOs nuevos hijos de `Canvas/Image`: Dots `1875000201` (TR
  `1875000202`, CR `1875000203`, Image `1875000204`) y Terms `1875000211` (TR `1875000212`, CR
  `1875000213`, Image `1875000214`).
- El cableado de la escena se ejecuta en P2 (`Login.unity`); este contrato y el builder no tocan la
  escena.

## Referencia y aprobacion (0.2 / 1.5 / 1.7)

- Concepto de referencia: `Docs/art/evidence/concepts/v12/login.jpg`, sha256
  `1bcea41107241a719c9856e4b033d1f8f27adfad1c3256b62ea1bfa841f46dff`. Medidas del concepto
  verificadas por pixel (Pillow): placa 358x111 px (radio = mitad de altura -> pill), barras
  wordmark 2 en `#C6BCBD`, boton naranja glossy, 3 dots dia 31 spacing 49 (teal/teal/naranja),
  barra terms 240x18; mapeo a canvas: plate (0, +548.5) 573x178, button (0, -488) 508x152,
  dots (0, 0) 130x32 (concepto +0.8 redondeado), terms (0, -609) 240x18 (concepto -609.3
  redondeado).
- Fondo `ui_login_backdrop_01`: generado con Layer MCP en el workspace
  `f961d473-cc56-4193-aad7-e2a65c0d24f4` con el reference set `9c9955ea-f521-4fe1-b43e-9f11f699709d`
  (`matchballance-style-v1`, LoRA sobre flux), 1 corrida de 4 variantes a 1080x1920, costo real
  **6.8 CU** (estimado 6.8; cap 24 CU; balance del workspace 347.03 -> 340.23 CU). Candidatos:
  `cec361f6-1275-4dc3-834b-200ad58093c7` (a), `f4a81828-ded4-4140-b99f-32b0be596802` (b),
  `862299b1-a38e-41bf-81ce-ff1a16cea0c3` (c), `013f07aa-d2de-4ee0-bbcd-b33bdb5114a7` (d). Se
  eligio el candidato C (`862299b1-a38e-41bf-81ce-ff1a16cea0c3`): mayor densidad de blobs en
  bordes/esquinas (magenta/naranja/teal con specks), centro plum libre para placa/boton/dots/
  terms, sin personaje, sin placa, sin boton, sin dots, sin texto ni UI, y menor MAD vs concepto
  (49.0). Copia aprobada byte a byte en `Docs/art/ui/login/approved/ui_login_backdrop_01.png`,
  sha256 `7656a05b2b1acc448752e9e212a7463876292536c750a172ca3c047a14d73f5d`.
- Fuentes SVG en `Docs/art/ui/login/src/`: `ui_login_plate_01.svg` (viewBox `0 0 573 178`),
  `ui_login_btn_01.svg` (`0 0 508 152`), `ui_login_dots_01.svg` (`0 0 130 32`) y
  `ui_login_terms_01.svg` (`0 0 240 18`); ninguno contiene `<text>` (los textos son TMP en la
  escena). Rasters aprobados @2x producidos con Google Chrome 159.0.8154.108 headless
  (`--screenshot`, `--default-background-color=00000000`, `--force-device-scale-factor=1`,
  viewport/approved_px exactos 1146x356, 1016x304, 260x64 y 480x36, wrapper HTML con `img` al
  tamano de viewport) e ingeridos en `Docs/art/ui/login/approved/`:
  `ui_login_plate_01@2x.png` sha256 `f812f8ed59e7b14139a66724d9c191347f8bc76a081bac9907808394b5ae0c88`,
  `ui_login_btn_01@2x.png` sha256 `0846cc30fd8bcfa1c60ee3a95ce154cf37750c92c35efc4cd396f9a69aa9079d`,
  `ui_login_dots_01@2x.png` sha256 `4e74bf7d9a90682c40b5e12f5f019f2bdd6724cc89d12635306587d29eea2bb8`,
  `ui_login_terms_01@2x.png` sha256 `db76f63426f996d3b5c1a020294e1b1188572d6420f40af4d19de5183c72a7df`.
  El downscale 2x es exacto y sin recorte (`fit cover`, aspect identico).
- Slots placeholder: `ui_login_plate_01` (`slot wordmark`, recipe `placeholder-bars-v1`) lleva 2
  barras bone que representan el wordmark; el wordmark legal las reemplaza en el mismo piece
  id/path/px. `ui_login_terms_01` (`slot terms`, recipe `placeholder-bone-bar-v1`) es una barra
  bone no interactiva; no existe copy legal en el repo; el texto/link legal la reemplaza en el
  mismo id/path/px. No se inventa texto en las imagenes.
- Aprobacion: maintainer con aprobacion delegada (`maintainer (auto-delegated)`), fecha
  2026-12-17; pagina de revision wave v20 `https://luisplata.github.io/MatchBall/v20/index.html`
  (backdrop: `v20/bg_candidate_c_862299b1.png`; SVG: `v20/login_{plate,btn,dots,terms}_preview_2x.png`).
  Cada pieza registra `approval.state = approved`, `approved_by`, `date`, `review_url`,
  `approved_piece` y `approved_sha256`. Costo 0 CU en las 4 piezas SVG + 6.8 CU del fondo Layer.

## Reglas de entrega

- `px_entrega` es el tamano final en Unity; `max_tex <= 2048`; PNG RGBA8 sin chunks ICC/gAMA.
- `.meta` canonico Unity 6 TextureImporter (plantilla de `Assets/Sprites/BG_V2.png.meta`):
  Single, PPU 100, pivot 0.5/0.5, border 0, maxTextureSize 2048, sin mipmaps, sRGB,
  alphaIsTransparency, Bilinear, calidad 50. GUID deterministico
  `md5("darkvoid.screenkit/v1:login:{piece_id}")` en 8-4-4-4-12:
  backdrop `50bfa1eb-e4a6-e1e5-357b-a7b6af1f6094`,
  plate `96714d1d-3e60-f97e-2509-afbfe1587a38`,
  btn `8da56d87-1a6a-6c1c-71f6-665e21ad9d0e`,
  dots `73f08640-b4df-e598-a76b-a93a2ad64a35`,
  terms `b1c4b036-e8fe-0545-e006-5d111c813687`.
- Ledger UI: `Docs/art/deliveries-ui-v1.csv` (`pieza,sha256,autor,fecha`), `autor` = source
  (`layer`/`svg`), `fecha` = 2026-12-17. Manifiesto: `Docs/art/screens/login.build.json`.
- Unico texto de la pantalla: TMP vivo `791827993` "Login" (GO `791827991`), blanco, **MatchBallance
  Display SDF** Regular (S1c: `m_fontAsset` `{fileID: 11400000, guid:
  e8d387e46e6028b44be7d3f70cf99724, type: 2}`, `m_sharedMaterial` default de marca `{fileID:
  2606188074476775290, guid: e8d387e46e6028b44be7d3f70cf99724, type: 2}`, `m_fontStyle 0`),
  `fontSize 64` (era 60 bold falso; +6.7% conserva la extension visual porque brand Regular
  rinde ~0.85-0.95x el ancho de LiberationSans SDF Bold con altura de mayusculas equivalente),
  centrado, sin outline; las barras
  del plate y terms son placeholders graficos sin texto.
- `capture.probes` usa coordenadas del canvas 900x1900 centrado: `rect = [x, y, w, h]` en
  unidades de canvas (centro en 0,0, y hacia arriba); mapeo a pixel
  `(450 + x - w/2, H/2 - y - h/2, w, h)`. Los 10 probes iniciales cubren fondo plum (centro y
  centro inferior), placa oscura, barra L, barra R, 2 dots teal, dot naranja, boton naranja
  (franja izquierda del TMP label), barra terms; se afinan en P3 contra las capturas reales.

## Limitaciones temporales

- Barras placeholder: wordmark (2 barras bone en la placa) y terms (barra bone no interactiva)
  sin copy legal ni localizacion; el texto/link real los reemplaza en el mismo id/path/px.
- Dots estaticos de arte decorativo: sin animacion, sin animator/script, sin estado `loading`.
- El fondo cambia en `Configure()` (~4.98 s, splash bg -> login bg) sin crossfade; salto
  aceptado (sin C# nuevo).
- Disabled ColorTint del Button queda con los defaults (sin rediseño); legibilidad a revisar en
  el smoke de Play.
- Tipografia: brand MatchBallance Display SDF Regular desde S1c (`m_fontStyle 0`, 64pt) en vez
  de LiberationSans SDF Bold; outline no agregado (fallback material preset TMP si P3 muestra
  contraste pobre).
- Click del boton mantiene `Login.LoginGoogle` (sesion anonima de Unity Services via
  PlayerSession; sin PlayGames/Google API); label "Login" hardcodeado sin localizacion.

## Captura

- Estado unico `login`: muestra el Canvas root `1874291165`, oculta `438133300` (opening). Sin
  estado `loading` (el kit solo toggla roots; dots estaticos).
- Tamanos: 900x1900, 900x1600, 900x1950; baselines
  `Docs/art/verify/login/capture/login_<W>x<H>.png`; frescas en
  `Temp/screen-captures/login/`.
- Tolerancias de diff iguales a Splash: `pixel_tolerance 16`, `bad_ratio_max 0.005`,
  `mean_abs_max 2.0`; sin hashes de captura (DRL-4). 10 probes, `min_fraction 0.9`, afinados en
  P3 contra los baselines `login_900x{1900,1600,1950}.png`: los 8 probes de piezas dan 1.000 con
  los rangos iniciales (placa 30/13/19, barras y terms bone 198/188/189, dots teal 14/163/161 y
  13..14/162..163/160..161, dot naranja 247/119/12, boton naranja 242..243/113..119/11..17); los
  2 probes de fondo plum se midieron en 52..61/10..15/50..59 (centro libre) y
  88..98/8..12/77..84 (centro inferior) y sus rangos se ajustaron con margen (ver README
  `Docs/art/verify/login/README.md`).

> **Actualizacion 2026-12-28 (arte del cliente MB).** `ui_login_plate_01` pasa de placa
> placeholder 573x178 (dos barras bone) a 514x280 con el logo del cliente
> (`Docs/art/brand/export/logo_cliente_mb_recorte.png` -> approved @2x 1028x560, build fit cover
> 2:1); approval `cliente (MB)` 2026-12-28, revision v69-cliente-mb. El nodo Title (`979641690`)
> mantiene centro `[0, 548.5]` y cambia `sizeDelta` a `[514, 280]` (escena + nodo + ef no aplica).
> Probes 0-2 pasan a relleno blanco de una letra (`[-138,504,24,10]`), splash naranja
> (`[180,618,16,12]`) y rayo teal de la A (`[7,509,16,12]`). Baselines 3/3 re-generadas.

## Bloque json (unico, maquina)

```json
{
  "version": 1,
  "screen": "login",
  "art_dir": "Login",
  "scene": "Assets/Scenes/Login.unity",
  "reference": {
    "concept": "Docs/art/evidence/concepts/v12/login.jpg",
    "wave": "v12"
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
      "id": "ui_login_backdrop_01",
      "output": "Assets/Art/UI/Login/ui_login_backdrop_01.png",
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
          "workflow": "run_model (base_model flux auto-picked, LoRA matchballance-style-v1 applied, modality image, 1080x1920, batch_size 4, session 57ac333c-3d3f-4ce7-84d4-cf9096befcee, inference 5d5438d6-8ac7-404f-ac27-662d2b859492)",
          "prompt": "Vertical 9:16 mobile game login screen background, MatchBallance style. Deep plum ground (#43314A and #46324F) completely free and empty in the center. Around the outer edges and corners only: dense bold flat vector-style organic liquid swirl blobs in magenta (#EC0E4D), orange (#F17B10) and teal (#09A9B0), with small scattered colored dots and specks near the edges. Smooth clean shapes, crisp edges, subtle dark vignette. No character, no text, no letters, no logo, no wordmark, no dark plate, no pill, no button, no loading dots, no terms bar, no UI elements, no frame, no border.",
          "candidate_asset_id": "862299b1-a38e-41bf-81ce-ff1a16cea0c3",
          "cu_cost": 6.8,
          "concept": "v12/login.jpg"
        },
        "approved_piece": "Docs/art/ui/login/approved/ui_login_backdrop_01.png",
        "approved_sha256": "7656a05b2b1acc448752e9e212a7463876292536c750a172ca3c047a14d73f5d",
        "approval": {
          "state": "approved",
          "approved_by": "maintainer (auto-delegated)",
          "date": "2026-12-17",
          "review_url": "https://luisplata.github.io/MatchBall/v20/bg_candidate_c_862299b1.png"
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
      "id": "ui_login_plate_01",
      "output": "Assets/Art/UI/Login/ui_login_plate_01.png",
      "px": [
        514,
        280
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
            "path": "Docs/art/brand/export/logo_cliente_mb_recorte.png",
            "sha256": "670deb5f3cb076f8298e552ce722e1048c43ddeacdf08d3a69e2ea30abee2ad2"
          }
        ],
        "recipe": "client logo (MB/LOGO/1798487379172.png -> alpha-crop Docs/art/brand/export/logo_cliente_mb_recorte.png 2465x1343) resized lanczos al approved @2x 1028x560; build fit cover 1028x560 -> 514x280 (2:1 exacto). Reemplaza la placa placeholder (573x178, dos barras bone); el nodo Title pasa a sizeDelta [514,280] en el mismo centro [0,548.5]. 0 CU",
        "approved_piece": "Docs/art/ui/login/approved/ui_login_plate_01@2x.png",
        "approved_sha256": "84f9ef0bf46381c5c74209f6a1c6da073d49923eaf496fe0bb6bca1b833ad2d9",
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
          514,
          280
        ]
      }
    },
    {
      "id": "ui_login_btn_01",
      "output": "Assets/Art/UI/Login/ui_login_btn_01.png",
      "px": [
        508,
        152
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
          "source": "Docs/art/ui/login/src/ui_login_btn_01.svg",
          "viewBox": "0 0 508 152",
          "reference": [
            "Docs/art/ui/splash/src/ui_splash_btn_login_01.svg",
            "Docs/art/ui/btn/out/btn_orange.png",
            "Docs/art/ui/btn/norm/orange.png"
          ]
        },
        "raster": {
          "tool": "Google Chrome 159.0.8154.108 headless --screenshot (--default-background-color=00000000, --force-device-scale-factor=1)",
          "viewport": [
            1016,
            304
          ],
          "approved_px": [
            1016,
            304
          ],
          "scale": "2x"
        },
        "approved_piece": "Docs/art/ui/login/approved/ui_login_btn_01@2x.png",
        "approved_sha256": "0846cc30fd8bcfa1c60ee3a95ce154cf37750c92c35efc4cd396f9a69aa9079d",
        "approval": {
          "state": "approved",
          "approved_by": "maintainer (auto-delegated)",
          "date": "2026-12-17",
          "review_url": "https://luisplata.github.io/MatchBall/v20/login_btn_preview_2x.png"
        }
      },
      "build": {
        "op": "fit",
        "fit": "cover",
        "resample": "lanczos",
        "to": [
          508,
          152
        ]
      }
    },
    {
      "id": "ui_login_dots_01",
      "output": "Assets/Art/UI/Login/ui_login_dots_01.png",
      "px": [
        130,
        32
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
          "source": "Docs/art/ui/login/src/ui_login_dots_01.svg",
          "viewBox": "0 0 130 32"
        },
        "raster": {
          "tool": "Google Chrome 159.0.8154.108 headless --screenshot (--default-background-color=00000000, --force-device-scale-factor=1)",
          "viewport": [
            260,
            64
          ],
          "approved_px": [
            260,
            64
          ],
          "scale": "2x"
        },
        "approved_piece": "Docs/art/ui/login/approved/ui_login_dots_01@2x.png",
        "approved_sha256": "4e74bf7d9a90682c40b5e12f5f019f2bdd6724cc89d12635306587d29eea2bb8",
        "approval": {
          "state": "approved",
          "approved_by": "maintainer (auto-delegated)",
          "date": "2026-12-17",
          "review_url": "https://luisplata.github.io/MatchBall/v20/login_dots_preview_2x.png"
        }
      },
      "build": {
        "op": "fit",
        "fit": "cover",
        "resample": "lanczos",
        "to": [
          130,
          32
        ]
      }
    },
    {
      "id": "ui_login_terms_01",
      "output": "Assets/Art/UI/Login/ui_login_terms_01.png",
      "px": [
        240,
        18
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
          "source": "Docs/art/ui/login/src/ui_login_terms_01.svg",
          "viewBox": "0 0 240 18"
        },
        "slot": {
          "name": "terms",
          "recipe": "placeholder-bone-bar-v1",
          "note": "Barra bone placeholder no interactiva; no existe copy legal en el repo; el texto/link legal la reemplaza en el mismo id/path/px."
        },
        "raster": {
          "tool": "Google Chrome 159.0.8154.108 headless --screenshot (--default-background-color=00000000, --force-device-scale-factor=1)",
          "viewport": [
            480,
            36
          ],
          "approved_px": [
            480,
            36
          ],
          "scale": "2x"
        },
        "approved_piece": "Docs/art/ui/login/approved/ui_login_terms_01@2x.png",
        "approved_sha256": "db76f63426f996d3b5c1a020294e1b1188572d6420f40af4d19de5183c72a7df",
        "approval": {
          "state": "approved",
          "approved_by": "maintainer (auto-delegated)",
          "date": "2026-12-17",
          "review_url": "https://luisplata.github.io/MatchBall/v20/login_terms_preview_2x.png"
        }
      },
      "build": {
        "op": "fit",
        "fit": "cover",
        "resample": "lanczos",
        "to": [
          240,
          18
        ]
      }
    }
  ],
  "nodes": [
    {
      "piece": "ui_login_backdrop_01",
      "go": 1167615348,
      "path": "Canvas/Image",
      "component": "Image",
      "file_id": 1167615350,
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
        "go": 1167615348,
        "component": 1167615353,
        "aspectMode": 4,
        "aspectRatio": 0.5625
      }
    },
    {
      "piece": "ui_login_plate_01",
      "go": 979641689,
      "path": "Canvas/Image/Title",
      "component": "Image",
      "file_id": 979641691,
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
          548.5
        ],
        "sizeDelta": [
          514,
          280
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
      "piece": "ui_login_btn_01",
      "go": 1355960627,
      "path": "Canvas/Image/Button",
      "component": "Image",
      "file_id": 1355960630,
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
          -488
        ],
        "sizeDelta": [
          508,
          152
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
      "button": {
        "component": 1355960629,
        "transition": 1,
        "targetGraphic": 1355960630
      },
      "label": {
        "go": 791827991,
        "component": 791827993,
        "text": "Login",
        "color": [
          1,
          1,
          1,
          1
        ],
        "fontSize": 64,
        "fontStyle": 0
      }
    },
    {
      "piece": "ui_login_dots_01",
      "go": 1875000201,
      "path": "Canvas/Image/Dots",
      "component": "Image",
      "file_id": 1875000204,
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
          130,
          32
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
      "piece": "ui_login_terms_01",
      "go": 1875000211,
      "path": "Canvas/Image/Terms",
      "component": "Image",
      "file_id": 1875000214,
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
          -609
        ],
        "sizeDelta": [
          240,
          18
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
    }
  ],
  "invariants": {
    "forbidden_guids_in_scene": [
      "4736c360e52e04b4ebb879a11353ae4e",
      "da6c56300fee4054280942410aef5e4b",
      "ec3f8a03e58cb668bc1b11bd32449019",
      "071dedce39ee4f04cb1d4997544b809a",
      "f9c164c7ee4103ac1aef1d9b847107b2"
    ],
    "preserve_docs": [
      438133301,
      438133302,
      438133303,
      438133304,
      438133305,
      438133306,
      803886386,
      803886387,
      941936719,
      1167615348,
      1167615349,
      1167615350,
      1167615351,
      1167615352,
      1167615353,
      979641689,
      979641690,
      979641691,
      979641692,
      1355960627,
      1355960628,
      1355960629,
      1355960630,
      1355960631,
      1355960632,
      791827991,
      791827992,
      791827993,
      791827994,
      1874291165,
      1874291166,
      1874291167,
      1874291168,
      1874291169,
      1875000201,
      1875000202,
      1875000203,
      1875000204,
      1875000211,
      1875000212,
      1875000213,
      1875000214
    ],
    "director_bindings": {
      "4024243491375549440": 1840646343,
      "-4618906615743236478": 803886382,
      "-8158358023846171572": 803886386,
      "7947145261375375378": 438133306
    },
    "signal_guid": "9d80f02f62de5354c91d64ea4c2fab94",
    "login_component": {
      "file_id": 941936719,
      "loginButton": 1355960629,
      "openingCinematic": 438133305
    },
    "canvases": [
      {
        "go": 438133300,
        "order": 1,
        "camera": 647124091,
        "plane": 100,
        "scaler": [
          900,
          1900,
          0
        ]
      },
      {
        "go": 1874291165,
        "order": 0,
        "camera": 647124091,
        "plane": 100,
        "scaler": [
          900,
          1900,
          0
        ]
      }
    ],
    "tap_sfx_markers": [
      1355960632,
      1167615352
    ],
    "expected_fields": {
      "1874291168": {
        "m_RenderMode": "1",
        "m_Camera": "{fileID: 647124091}",
        "m_PlaneDistance": "100",
        "m_SortingOrder": "0"
      },
      "1874291167": {
        "m_UiScaleMode": "1",
        "m_ReferenceResolution": "{x: 900, y: 1900}",
        "m_ScreenMatchMode": "0",
        "m_MatchWidthOrHeight": "0"
      },
      "1167615353": {
        "m_AspectMode": "4",
        "m_AspectRatio": "0.5625"
      },
      "979641691": {
        "m_RaycastTarget": "0"
      },
      "1355960630": {
        "m_RaycastTarget": "1",
        "m_PreserveAspect": "1"
      },
      "791827993": {
        "m_RaycastTarget": "0",
        "m_HorizontalAlignment": "2",
        "m_VerticalAlignment": "512",
        "m_fontSizeBase": "64",
        "m_fontStyle": "0",
        "m_fontSize": "64",
        "m_fontAsset": "{fileID: 11400000, guid: e8d387e46e6028b44be7d3f70cf99724, type: 2}",
        "m_sharedMaterial": "{fileID: 2606188074476775290, guid: e8d387e46e6028b44be7d3f70cf99724, type: 2}"
      },
      "1875000204": {
        "m_RaycastTarget": "0"
      },
      "1875000214": {
        "m_RaycastTarget": "0"
      }
    }
  },
  "capture": {
    "fresh_dir": "Temp/screen-captures/login",
    "baseline_dir": "Docs/art/verify/login/capture",
    "sizes": [
      "900x1900",
      "900x1600",
      "900x1950"
    ],
    "states": [
      {
        "id": "login",
        "show": [
          1874291165
        ],
        "hide": [
          438133300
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
        "state": "login",
        "rect": [
          -138,
          504,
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
        "why": "client MB brand logo white letter fill visible in login state"
      },
      {
        "state": "login",
        "rect": [
          180,
          618,
          16,
          12
        ],
        "rgb": [
          [
            210,
            255
          ],
          [
            90,
            180
          ],
          [
            0,
            80
          ]
        ],
        "min_fraction": 0.9,
        "why": "client MB brand logo orange splash inside the title area visible in login state"
      },
      {
        "state": "login",
        "rect": [
          7,
          509,
          16,
          12
        ],
        "rgb": [
          [
            0,
            70
          ],
          [
            130,
            210
          ],
          [
            140,
            220
          ]
        ],
        "min_fraction": 0.9,
        "why": "client MB brand logo teal lightning bolt (A of BALLANCE) visible in login state"
      },
      {
        "state": "login",
        "rect": [
          -49,
          0,
          12,
          12
        ],
        "rgb": [
          [
            0,
            70
          ],
          [
            130,
            200
          ],
          [
            130,
            200
          ]
        ],
        "min_fraction": 0.9,
        "why": "left teal loading dot visible in login state"
      },
      {
        "state": "login",
        "rect": [
          0,
          0,
          12,
          12
        ],
        "rgb": [
          [
            0,
            70
          ],
          [
            130,
            200
          ],
          [
            130,
            200
          ]
        ],
        "min_fraction": 0.9,
        "why": "middle teal loading dot visible in login state"
      },
      {
        "state": "login",
        "rect": [
          49,
          0,
          12,
          12
        ],
        "rgb": [
          [
            215,
            255
          ],
          [
            80,
            160
          ],
          [
            0,
            60
          ]
        ],
        "min_fraction": 0.9,
        "why": "right orange loading dot visible in login state"
      },
      {
        "state": "login",
        "rect": [
          -180,
          -488,
          40,
          20
        ],
        "rgb": [
          [
            200,
            255
          ],
          [
            80,
            170
          ],
          [
            0,
            70
          ]
        ],
        "min_fraction": 0.9,
        "why": "orange glossy Login button pill left of TMP label visible in login state"
      },
      {
        "state": "login",
        "rect": [
          0,
          -609,
          80,
          10
        ],
        "rgb": [
          [
            175,
            225
          ],
          [
            165,
            215
          ],
          [
            165,
            215
          ]
        ],
        "min_fraction": 0.9,
        "why": "bone terms placeholder bar visible in login state"
      },
      {
        "state": "login",
        "rect": [
          220,
          200,
          40,
          40
        ],
        "rgb": [
          [
            35,
            85
          ],
          [
            0,
            40
          ],
          [
            35,
            85
          ]
        ],
        "min_fraction": 0.9,
        "why": "plum ground of login backdrop free center visible in login state"
      },
      {
        "state": "login",
        "rect": [
          0,
          -720,
          60,
          30
        ],
        "rgb": [
          [
            65,
            120
          ],
          [
            0,
            35
          ],
          [
            55,
            105
          ]
        ],
        "min_fraction": 0.9,
        "why": "plum ground of login backdrop lower center visible in login state"
      }
    ]
  }
}
```
