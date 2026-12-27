# Contrato de pantalla: BallPass Reward (Screen Kit v1.3, target .prefab)

Pantalla **BallPass Reward** (`ballpassreward`): fila de premio de la lista de recompensas de
BallPass, cuyo dueno real es el prefab `Assets/Prefabs/BallPass/ExampleToPass.prefab` (guid
`7559f650bd35eb94ea8da74481a5f793`, 58 docs, instanciado 10 veces por `ListOfRewards` en
`Assets/Scenes/BallPass.unity`). Es el segundo contrato con **target `.prefab`** del Screen Kit
**v1.3**: el contrato declara `scene` `.prefab` (modo prefab), los nodos/invariantes se validan
contra el YAML del prefab y la captura corre en una escena temporal en memoria con
`capture.stage`. El contrato es este documento: prosa para humanos + un unico bloque cercado
json (abajo). El formato y las reglas viven en `Docs/art/pipeline-ui-screens-v1.md`.

## Que cubre

- Concepto: `Docs/art/evidence/concepts/v15/ballpass.jpg` (562x1000): lenguaje de cards de la
  lista de premios del Pase (card plum con candado, card maroon con rim naranja y check teal,
  card reclamada con velo/check magenta, riel oscuro). Se transporta a la geometria horizontal
  real de la fila runtime (celda 900x350 de `GridLayoutGroup`, card 860x310): reinterpretacion
  declarada del card cuadrado del concepto. Referencia: `wave v15`.
- 6 piezas en `Assets/Art/UI/BallPassReward/` (`art_dir: "BallPassReward"`): 5 SVG rasterizados
  @2x con Google Chrome 159.0.8154.112 headless + 1 backdrop composite **0 CU** (copia
  byte-identica de `Docs/art/ui/ballpass/approved/ui_ballpass_backdrop_01.png`, sha256
  `82db7c517ad6eb20a06e8f58f3d3a3b2383d8011cad0531abf3541ae9bc168c3`, en
  `Docs/art/ui/ballpassreward/approved/ui_ballpassreward_backdrop_01.png`). El backdrop es solo
  el fondo de `capture.stage` (no se cablea al prefab).
- 4 nodos Image: `ExampleToPass/Card` (`ui_ballpassreward_card_01`, estado bloqueado/en curso),
  `ExampleToPass/content/level` (`ui_ballpassreward_card_cleared_01`, GO que `Reward` prende
  como `claimedIcon` para `level < playerLevel`), `ExampleToPass/content/Claim`
  (`ui_ballpassreward_claimed_01`, GO que el script prende al reclamar) y
  `ExampleToPass/content/Slider/Background` (`ui_ballpassreward_rail_01`). El fill del riel
  (`Slider/Fill Area/Fill`, Image `2274838533517890707`) se declara por
  `invariants.sprite_fields` -> `ui_ballpassreward_rail_fill_01` (m_Type 1 Sliced, border
  `[7,0,7,0]`). El label `textLevel` ("99", TMP vivo) se congela en el nodo `Card`.
- Prefab: 58 docs (15 GameObject, 15 RectTransform, 16 MonoBehaviour, 12 CanvasRenderer), sin
  Canvas ni nested prefabs. P2 parchea SOLO YAML: root RT a stretch, renames `Card`/`Dim`, Dim
  inactivo, RTs/sprites/raycast de Card/level/Claim, reorden de `content.m_Children`
  `[level, Image, Claim, Slider, textLevel]`, RTs de Fill Area/Fill y sprite/colores de
  Background/Fill. `Reward`, `Button`, root Image, `RectMask2D`, rewardIcon, rewardText,
  textLevel, Slider y Handle quedan intactos; `BallPass.unity` y `Assets/Scripts/**` no se tocan.
- Presupuesto **0 CU** (`estimated_cu 0`, `cap_cu 0`, `spent_cu 0`): sin corridas Layer. Waves:
  produccion **v61** (`Docs/art/evidence/concepts/v61/`), verificacion **v62-verify**
  (`Docs/art/evidence/concepts/v62-verify/`); el par se fijo al aplicar porque el tope real era
  `v60-typography` (workstream ajeno de tipografia; v57 matchintro, v58-verify, v59/v60 typography).
- Aprobacion: `maintainer (auto-delegated)`, fecha **2026-12-20**, `state = approved` en cada
  pieza. Pagina de revision: https://luisplata.github.io/MatchBall/v61/index.html (previews:
  `https://luisplata.github.io/MatchBall/v61/ballpassreward_<nombre>_preview_2x.png` para las 5
  SVG; `https://luisplata.github.io/MatchBall/v61/ballpassreward_backdrop_preview.png` para el
  backdrop).

## Piezas y fuentes

| Pieza | px | @2x approved | GUID (8-4-4-4-12) | sha256 approved |
|---|---|---|---|---|
| `ui_ballpassreward_backdrop_01` | 1080x1920 | 1x (composite) | `e84987e0-cab7-6331-4f4e-421225399674` | `82db7c517ad6eb20a06e8f58f3d3a3b2383d8011cad0531abf3541ae9bc168c3` |
| `ui_ballpassreward_card_01` | 860x310 | 1720x620 | `66837851-a052-37a8-15d3-53738809af3e` | `49bd9e915a9d3c56ec7aed0fd4eb26eab3ce88b8c54db232ec645c0a8d7747ca` |
| `ui_ballpassreward_card_cleared_01` | 860x310 | 1720x620 | `c414f98f-671d-6002-489d-e491dadcabfa` | `44deb02849c345f0c088ed5ebd9c746fa5ce070dcb2edf1b9b78705ea7ddce8d` |
| `ui_ballpassreward_claimed_01` | 860x310 | 1720x620 | `2a6eec62-8321-3ab1-ed26-83d604538114` | `24b9429bf5fd311db00a41400cb09c6e7ee637b4ff0fdc7489ec0106ca0d968c` |
| `ui_ballpassreward_rail_01` | 350x25 | 700x50 | `3112ef7c-63a7-a6a5-40ab-33e7bc5d474a` | `199342a388a6005f2903b9bfbf712a49a02974ebf104e22a66502db02cb17da9` |
| `ui_ballpassreward_rail_fill_01` | 320x14 | 640x28 | `650bb944-b74f-cdfa-4771-5383ae6478c6` | `e3ce278a75bca8c286a7e09ab26270ccc356a9d8814a11d6fe81685b96295322` |

- Fuentes SVG en `Docs/art/ui/ballpassreward/src/` (5): `ui_ballpassreward_card_01.svg`,
  `ui_ballpassreward_card_cleared_01.svg`, `ui_ballpassreward_claimed_01.svg` (`0 0 860 310`),
  `ui_ballpassreward_rail_01.svg` (`0 0 350 25`), `ui_ballpassreward_rail_fill_01.svg`
  (`0 0 320 14`). Ninguno contiene elementos `text` ni `image`: rects, paths, elipses,
  polylines, gradientes, clips y un `feGaussianBlur` de marmol. Sin personaje.
- Paleta v15: ink `#1E0E11`; plum cuerpo `#543660 -> #472F49 -> #382240`; maroon cuerpo
  `#8F2759 -> #7D2452 -> #651B42`; naranja `#FFA23F -> #F17B10 -> #D95C08`; magenta `#E81356`;
  teal `#3EC2C4 -> #0E8F95` y `#109DA0`; bone `#E2D0C2`/`#DFCBC2`/`#F4E8DC`.
- Detalles de piezas (coords SVG top-left, card 860x310 centrada en la celda 900x350; canvas
  x = sx - 430, y = 155 - sy):
  - `card_01`: contorno ink rx42; cuerpo inset 11 rx32 con marmol plum blureado; canal de riel
    x16..44; well `x 58..802 y 24..288` rx30 gradiente plum oscuro con marmol alpha 0.22 y
    specks; pestana de nivel `x 54..142 y 8..84` rx18 con barra de acento plum `#8A6A95` en
    `x 66..130 y 74..79`; medallon con candado bone (cuerpo `x 778..812 y 52..78`, shackle,
    keyhole) en (795,55).
  - `card_cleared_01`: contorno ink rx42; rim naranja inset 8 rx34; panel maroon inset 16 rx28
    con marmol; mismo canal/well pero rim interno naranja alpha 0.25; pestana con barra teal
    `#109DA0`; medallon teal (gradiente `#3EC2C4 -> #0E8F95`, circulo r31) con check bone
    `(778,56)-(790,69)-(814,42)` w9 round y sombra ink.
  - `claimed_01`: velo `#1A0B14` alpha 0.44 en rect inset 16 rx28 (16 px de margen transparente
    -> esquinas alpha 0); rim magenta `#E81356` w4 alpha 0.85; disco `#1E0A16` r62 alpha 0.55 en
    (440,128); check grande `(385,128)-(420,165)-(495,85)` con contorno ink w30 + magenta w20;
    brillo bone en el brazo largo y glint; 3 specks. No tapa la zona de texto (solo velo).
  - `rail_01`: capsula 350x25 rx12.5 ink; ranura interior inset 3 rx9.5 gradiente
    `#2A152E -> #1A0A14`; linea de sombra superior y highlight bone inferior alpha 0.10.
  - `rail_fill_01`: capsula 320x14 rx7 gradiente vertical `#FFB05C 0% -> #F17B10 45% ->
    #D95C08 100%`; gloss bone alpha 0.45 w1.5 en y 2.5; `sprite.border [7,0,7,0]` (m_Type 1
    Sliced en el prefab).
- Rasters aprobados @2x en `Docs/art/ui/ballpassreward/approved/` (mismo id + `@2x.png`) con
  Google Chrome 159.0.8154.112 headless (`--screenshot --default-background-color=00000000
  --force-device-scale-factor=1`, viewport = 2x px exacto, wrapper HTML con `img` a tamano
  completo). Verificacion P1a: RGBA tamano exacto 2x; 4 esquinas alpha 0; bbox opaco >= 20%
  (100% en card/card_cleared/rail/rail_fill, 86.3% en claimed); alpha>0 99.5/99.5/86.1/98.7/99.3%.
- `.meta` canonico Unity 6 TextureImporter (plantilla de `BG_V2.png.meta`): Single, PPU 100,
  pivot 0.5/0.5, border 0 (salvo `rail_fill` `[7,0,7,0]`), maxTextureSize 2048, sin mipmaps,
  sRGB, alphaIsTransparency. GUID deterministico `md5("darkvoid.screenkit/v1:ballpassreward:" +
  id)` en 8-4-4-4-12; carpeta `Assets/Art/UI/BallPassReward.meta` guid
  `6917ac11-4603-75a5-bd1e-ddff3062945e`.
- Ledger UI `Docs/art/deliveries-ui-v1.csv` (`autor` = `svg` x5 / `composite` x1, `fecha` =
  2026-12-20, +6 filas) y manifiesto `Docs/art/screens/ballpassreward.build.json`: los escribe
  P2 con `build_screen.py --screen ballpassreward` (6 PNG + 6 `.meta`).
- Sin texto nuevo ni horneado: los unicos textos visibles son TMP vivos del prefab (textLevel
  "99" y rewardText "New Text"/valores runtime). `rewardIcon` y `rewardText` son data runtime
  (sprite Addressables y texto de valor) y se ocultan en captura. S1c: los 2 TMP del prefab
  pasan a la brand font **MatchBallance Display SDF** (`m_fontAsset` `{fileID: 11400000, guid:
  e8d387e46e6028b44be7d3f70cf99724, type: 2}`, `m_sharedMaterial` default de marca `{fileID:
  2606188074476775290, guid: e8d387e46e6028b44be7d3f70cf99724, type: 2}`, `m_fontStyle 0`),
  tamanos sin retune (36/36): brand Regular iguala la altura de mayusculas de LiberationSans
  Regular y suma ~2-6% de avance; "99" sigue centrado en la card.

## Mapa de estados zero-C#

| Estado runtime | Cuando | claimedIcon (`level`) | Claim | Slider | Visual resultante |
|---|---|---|---|---|---|
| bloqueado / futuro | `level > playerLevel` | OFF | OFF | 0 | `card_01` plum + candado + riel vacio + "99" |
| actual (en curso) | `level == playerLevel` | OFF | OFF | xp% (parcial) | `card_01` plum + candado + riel parcial + "99" (no capturable en edit-mode) |
| reclamable | `level < playerLevel` y !claimed | ON | OFF | 1 | `card_cleared_01` maroon + rim naranja + check teal + riel lleno |
| reclamado | `level < playerLevel` y claimed | ON | ON | 1 | `card_cleared_01` + `claimed_01` velo + check magenta + riel lleno ("99" encima) |

`Reward.cs` / `ListOfRewards.cs` no cambian: `Configure` apaga claimed/claimedIcon y pone
Slider 0; `AnimToReceived` prende claimedIcon; `ConfigureClaimed`/`CallRewarded` prenden Claim.
No hay GOs nuevos ni scripts nuevos.

## Nodos (4) y tabla de geometria

Todos los nodos son `Image` con `field "m_Sprite"`; `path` es el path root-inclusive del YAML
del prefab (`hierarchy_paths`) y se verifica en `load_contract`.

| # | pieza | GO | path | Image | rect (anchor / pos / size / pivot) | extra |
|---|---|---|---|---|---|---|
| 1 | `ui_ballpassreward_card_01` | `2470509120681553791` | `ExampleToPass/Card` | `8946693851691823509` | `[0.5,0.5]` / `[0,0]` / `[860,310]` / `[0.5,0.5]` | color blanco, `preserveAspect 1`, label `textLevel` ("99" 36 blanca) |
| 2 | `ui_ballpassreward_card_cleared_01` | `5064765825722258453` | `ExampleToPass/content/level` | `6451101740295193381` | `[0.5,0.5]` / `[0,0]` / `[860,310]` / `[0.5,0.5]` | color blanco, `preserveAspect 1` |
| 3 | `ui_ballpassreward_claimed_01` | `42845112576278662` | `ExampleToPass/content/Claim` | `8156765026432195750` | `[0.5,0.5]` / `[0,0]` / `[860,310]` / `[0.5,0.5]` | color blanco, `preserveAspect 1` |
| 4 | `ui_ballpassreward_rail_01` | `8271495315234916786` | `ExampleToPass/content/Slider/Background` | `6550300500626000526` | `[0.5,0]`..`[0.5,1]` / `[0,0]` / `[349.99,0]` / `[0.5,0.5]` | color blanco, `preserveAspect 1` |

## Wiring e invariantes

- `preserve_docs`: los **58 docs** del prefab (15 GameObject, 15 RectTransform, 16
  MonoBehaviour, 12 CanvasRenderer); cada componente pertenece a su GO y figura en su
  `m_Component`. No se agrega ni borra ningun doc ni id.
- `expected_fields` (37 docs congelados): root RT `8565266249536532822` (anchors 0..1 pos/size
  0 pivot .5), root GO `2112602977914488033`, root Image `7762832322518584382` (color blanco
  alpha 1/255, raycast 1, sprite 0, type 0), `RectMask2D 1111404995950392290`; `Reward`
  `-1211418679382914486` (7 referencias); `Button 2223582553904805960` (transition 1,
  targetGraphic root Image, interactable 1); `Card` GO/RT/Image; `Dim`
  `866934729272831751` (`m_Name Dim`, `m_IsActive 0`) e Image `2176291116622227810` (raycast 0,
  color negra alpha 0.50980395); `content` RT `8406104542950132805`; `level` GO/RT/Image;
  `Claim` GO/RT/Image; `rewardIcon` GO/RT/Image (BALLPASS3 `d96d460e...`, rect (0,33)
  700.28x166.4, preserveAspect 1, raycast 0); `rewardText` TMP ("New Text" 36 blanca) y su RT;
  `Slider` GO/RT (`z -0.7071068, w 0.7071068`, pos (-400.68,-0.0015075), size 349.99x24.8) y
  Slider `4408108283814317238` (dir 0, min 0, max 1, value 1, FillRect/HandleRect/TargetGraphic);
  `Background` GO/RT/Image; `Fill Area` GO/RT (0.5,0.5) 320x14; `Fill` RT anchors 0..1 size 0
  e Image (type 1 Sliced, preserveAspect 0, raycast 0, blanca); `Handle` Image
  `1818905002005330488` (`m_Enabled 0`); `textLevel` GO/RT/TMP ("99" 36 blanca); `rewardText`
  TMP ("New Text" 36 blanca) - ambos con brand font `m_fontAsset` + `m_sharedMaterial`, S1c.
- `sprite_fields`: `2274838533517890707` -> `m_Sprite ui_ballpassreward_rail_fill_01`.
- `forbidden_guids_in_scene`: `ed2b35ab1ba9db746b58a772e9f3c4f8` (BG.jpeg legacy),
  `431a08dc86d2c2e4f8f0c10e05c3df07` (Separador_ballpass_levels.png) y
  `039458e0d5bac46498daa508a69c8e72` (Check.png): WIRE-LEGACY falla si reaparecen.
- `inactive_gos`: `866934729272831751` (Dim). `canvases: []` y `tap_sfx_markers: []` (el prefab
  no tiene Canvas ni marcadores de tap).
- Orden de dibujo: `content.m_Children = [level (2767634680988679865), Image
  (2671133947703892813), Claim (4320475939053066650), Slider (1130180162521699828), textLevel
  (1175186910172085717)]`; `root.m_Children = [Card, Dim, content]`. El orden de
  `m_Children` no lo chequea `doc_field` (multilinea): se verifica con grep en P2 + capturas +
  smoke.
- Retiro P2b: `ui_pass_separator_level_01` (Separador_ballpass_levels.png) y
  `ui_pass_state_check_01` (Check.png) quedan `sin_pantalla` (ORPHAN 23 -> 25); BG.jpeg
  (compartido, sigue en BallPass.unity deshabilitado y otros), BALLPASS3.png (placeholder de
  editor + address `profileBackground_1`) y los iconos Addressables no se retiran.

## Captura

- Target `.prefab` (kit v1.3): `UiScreenCapture.CapturePrefab` arma una escena temporal en
  memoria (nunca SaveScene/SaveAssets): camara ortografica solid color con `stage.background`
  `[0.02, 0.01, 0.02]` en (0,0,-1.428), Canvas ScreenSpaceCamera (plane 100, sortingOrder 51,
  CanvasScaler 900x1900 match 0, GraphicRaycaster), `StageBackdrop` full-stretch con
  `ui_ballpassreward_backdrop_01` (Image + AspectRatioFitter EnvelopeParent 0.5625) e
  instancia no destructiva de `ExampleToPass.prefab` bajo el Canvas.
- 3 estados acumulativos por path (root-inclusive):
  1. `reward_locked`: hide `ExampleToPass/content/level`, `ExampleToPass/content/Claim`,
     `ExampleToPass/content/Image`, `ExampleToPass/content/Slider/Fill Area`. Card plum +
     candado + pestana + well vacio + riel ranura vacia + "99".
  2. `reward_claimable`: show `ExampleToPass/content/level`,
     `ExampleToPass/content/Slider/Fill Area`. Card maroon + rim naranja + check teal + riel
     lleno + "99".
  3. `reward_claimed`: show `ExampleToPass/content/Claim`. + velo ink + check magenta (riel
     lleno y "99" encima).
- Tamanos: 900x1900 (authoring), 900x1600 (safe core), 900x1950; 9 baselines en
  `Docs/art/verify/ballpassreward/capture/<state>_<W>x<H>.png`; frescas en
  `Temp/screen-captures/ballpassreward/`.
- Diff: `pixel_tolerance 16`, `bad_ratio_max 0.005`, `mean_abs_max 2.0`; sin hashes de
  captura (DRL-4). 15 probes nominales con `min_fraction 0.9` (el B1 de backdrop opcional se
  midio en P3 y se descarto: el encuadre del backdrop con EnvelopeParent no es estable entre
  900x1600 y 900x1900/1950; ver `Docs/art/verify/ballpassreward/README.md`).
- Metodo de los probes: medidos en P1a por simulacion de la composicion desde los rasters @2x
  aprobados (card/cleared/claimed 1:1 en unidades de canvas, riel rotado -90 y fill 320x14) y
  confirmados en P3 sobre las 9 baselines reales (15/15 pasan sin cambiar rangos; el B1 de
  backdrop se descarto). Ajustes P1a declarados: el probe 9 se mide en `[351, 114, 14, 14]`
  (svg 774..788 x 34..48, interior teal del medallon) porque el rect nominal `[338,110]`
  caia sobre el borde ink; el probe 10 usa altura 2 (`[-332, 77, 40, 2]`) para que el mapeo
  a pixel sea entero en los 3 tamanos (el nominal de alto 3 redondeaba distinto a 900x1950).
  `rect` = `[x, y, w, h]` en unidades de canvas 900x1900 centrado (x derecha, y arriba) ->
  pixel `(450 + x - w/2, H/2 - y - h/2, w, h)`.
- Limitaciones honestas: el estado "actual" (Slider parcial) NO es capturable en edit-mode
  (valor runtime); icono de premio y texto de valor son data runtime (Addressables + "New
  Text") y se ocultan en captura; se cubren por invariantes + smoke Play.

## Bloque json (unico, maquina)

```json
{
  "version": 1,
  "screen": "ballpassreward",
  "art_dir": "BallPassReward",
  "scene": "Assets/Prefabs/BallPass/ExampleToPass.prefab",
  "reference": {
    "concept": "Docs/art/evidence/concepts/v15/ballpass.jpg",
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
      "id": "ui_ballpassreward_backdrop_01",
      "output": "Assets/Art/UI/BallPassReward/ui_ballpassreward_backdrop_01.png",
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
        "recipe": "reuse: byte-identical copy of the approved BallPass backdrop ui_ballpass_backdrop_01.png (0 CU, no Layer run); used only as the capture.stage backdrop (not wired to the prefab); declared reinterpretation: approved BallPass ground behind the reward rows",
        "approved_piece": "Docs/art/ui/ballpassreward/approved/ui_ballpassreward_backdrop_01.png",
        "approved_sha256": "82db7c517ad6eb20a06e8f58f3d3a3b2383d8011cad0531abf3541ae9bc168c3",
        "approval": {
          "state": "approved",
          "approved_by": "maintainer (auto-delegated)",
          "date": "2026-12-20",
          "review_url": "https://luisplata.github.io/MatchBall/v61/ballpassreward_backdrop_preview.png"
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
      "id": "ui_ballpassreward_card_01",
      "output": "Assets/Art/UI/BallPassReward/ui_ballpassreward_card_01.png",
      "px": [
        860,
        310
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
          "source": "Docs/art/ui/ballpassreward/src/ui_ballpassreward_card_01.svg",
          "viewBox": "0 0 860 310"
        },
        "raster": {
          "tool": "Google Chrome 159.0.8154.112 headless --screenshot (--default-background-color=00000000, --force-device-scale-factor=1)",
          "viewport": [
            1720,
            620
          ],
          "approved_px": [
            1720,
            620
          ],
          "scale": "2x"
        },
        "approved_piece": "Docs/art/ui/ballpassreward/approved/ui_ballpassreward_card_01@2x.png",
        "approved_sha256": "49bd9e915a9d3c56ec7aed0fd4eb26eab3ce88b8c54db232ec645c0a8d7747ca",
        "approval": {
          "state": "approved",
          "approved_by": "maintainer (auto-delegated)",
          "date": "2026-12-20",
          "review_url": "https://luisplata.github.io/MatchBall/v61/ballpassreward_card_preview_2x.png"
        }
      },
      "build": {
        "op": "fit",
        "fit": "cover",
        "resample": "lanczos",
        "to": [
          860,
          310
        ]
      }
    },
    {
      "id": "ui_ballpassreward_card_cleared_01",
      "output": "Assets/Art/UI/BallPassReward/ui_ballpassreward_card_cleared_01.png",
      "px": [
        860,
        310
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
          "source": "Docs/art/ui/ballpassreward/src/ui_ballpassreward_card_cleared_01.svg",
          "viewBox": "0 0 860 310"
        },
        "raster": {
          "tool": "Google Chrome 159.0.8154.112 headless --screenshot (--default-background-color=00000000, --force-device-scale-factor=1)",
          "viewport": [
            1720,
            620
          ],
          "approved_px": [
            1720,
            620
          ],
          "scale": "2x"
        },
        "approved_piece": "Docs/art/ui/ballpassreward/approved/ui_ballpassreward_card_cleared_01@2x.png",
        "approved_sha256": "44deb02849c345f0c088ed5ebd9c746fa5ce070dcb2edf1b9b78705ea7ddce8d",
        "approval": {
          "state": "approved",
          "approved_by": "maintainer (auto-delegated)",
          "date": "2026-12-20",
          "review_url": "https://luisplata.github.io/MatchBall/v61/ballpassreward_card_cleared_preview_2x.png"
        }
      },
      "build": {
        "op": "fit",
        "fit": "cover",
        "resample": "lanczos",
        "to": [
          860,
          310
        ]
      }
    },
    {
      "id": "ui_ballpassreward_claimed_01",
      "output": "Assets/Art/UI/BallPassReward/ui_ballpassreward_claimed_01.png",
      "px": [
        860,
        310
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
          "source": "Docs/art/ui/ballpassreward/src/ui_ballpassreward_claimed_01.svg",
          "viewBox": "0 0 860 310"
        },
        "raster": {
          "tool": "Google Chrome 159.0.8154.112 headless --screenshot (--default-background-color=00000000, --force-device-scale-factor=1)",
          "viewport": [
            1720,
            620
          ],
          "approved_px": [
            1720,
            620
          ],
          "scale": "2x"
        },
        "approved_piece": "Docs/art/ui/ballpassreward/approved/ui_ballpassreward_claimed_01@2x.png",
        "approved_sha256": "24b9429bf5fd311db00a41400cb09c6e7ee637b4ff0fdc7489ec0106ca0d968c",
        "approval": {
          "state": "approved",
          "approved_by": "maintainer (auto-delegated)",
          "date": "2026-12-20",
          "review_url": "https://luisplata.github.io/MatchBall/v61/ballpassreward_claimed_preview_2x.png"
        }
      },
      "build": {
        "op": "fit",
        "fit": "cover",
        "resample": "lanczos",
        "to": [
          860,
          310
        ]
      }
    },
    {
      "id": "ui_ballpassreward_rail_01",
      "output": "Assets/Art/UI/BallPassReward/ui_ballpassreward_rail_01.png",
      "px": [
        350,
        25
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
          "source": "Docs/art/ui/ballpassreward/src/ui_ballpassreward_rail_01.svg",
          "viewBox": "0 0 350 25"
        },
        "raster": {
          "tool": "Google Chrome 159.0.8154.112 headless --screenshot (--default-background-color=00000000, --force-device-scale-factor=1)",
          "viewport": [
            700,
            50
          ],
          "approved_px": [
            700,
            50
          ],
          "scale": "2x"
        },
        "approved_piece": "Docs/art/ui/ballpassreward/approved/ui_ballpassreward_rail_01@2x.png",
        "approved_sha256": "199342a388a6005f2903b9bfbf712a49a02974ebf104e22a66502db02cb17da9",
        "approval": {
          "state": "approved",
          "approved_by": "maintainer (auto-delegated)",
          "date": "2026-12-20",
          "review_url": "https://luisplata.github.io/MatchBall/v61/ballpassreward_rail_preview_2x.png"
        }
      },
      "build": {
        "op": "fit",
        "fit": "cover",
        "resample": "lanczos",
        "to": [
          350,
          25
        ]
      }
    },
    {
      "id": "ui_ballpassreward_rail_fill_01",
      "output": "Assets/Art/UI/BallPassReward/ui_ballpassreward_rail_fill_01.png",
      "px": [
        320,
        14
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
          7,
          0,
          7,
          0
        ]
      },
      "provenance": {
        "source": "svg",
        "svg": {
          "source": "Docs/art/ui/ballpassreward/src/ui_ballpassreward_rail_fill_01.svg",
          "viewBox": "0 0 320 14"
        },
        "raster": {
          "tool": "Google Chrome 159.0.8154.112 headless --screenshot (--default-background-color=00000000, --force-device-scale-factor=1)",
          "viewport": [
            640,
            28
          ],
          "approved_px": [
            640,
            28
          ],
          "scale": "2x"
        },
        "approved_piece": "Docs/art/ui/ballpassreward/approved/ui_ballpassreward_rail_fill_01@2x.png",
        "approved_sha256": "e3ce278a75bca8c286a7e09ab26270ccc356a9d8814a11d6fe81685b96295322",
        "approval": {
          "state": "approved",
          "approved_by": "maintainer (auto-delegated)",
          "date": "2026-12-20",
          "review_url": "https://luisplata.github.io/MatchBall/v61/ballpassreward_rail_fill_preview_2x.png"
        }
      },
      "build": {
        "op": "fit",
        "fit": "cover",
        "resample": "lanczos",
        "to": [
          320,
          14
        ]
      }
    }
  ],
  "nodes": [
    {
      "piece": "ui_ballpassreward_card_01",
      "go": 2470509120681553791,
      "path": "ExampleToPass/Card",
      "component": "Image",
      "file_id": 8946693851691823509,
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
          860,
          310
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
        "go": 6206212978359747738,
        "component": 103594996713840311,
        "text": "99",
        "color": [
          1,
          1,
          1,
          1
        ],
        "fontSize": 36,
        "fontStyle": 0
      }
    },
    {
      "piece": "ui_ballpassreward_card_cleared_01",
      "go": 5064765825722258453,
      "path": "ExampleToPass/content/level",
      "component": "Image",
      "file_id": 6451101740295193381,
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
          860,
          310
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
      "piece": "ui_ballpassreward_claimed_01",
      "go": 42845112576278662,
      "path": "ExampleToPass/content/Claim",
      "component": "Image",
      "file_id": 8156765026432195750,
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
          860,
          310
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
      "piece": "ui_ballpassreward_rail_01",
      "go": 8271495315234916786,
      "path": "ExampleToPass/content/Slider/Background",
      "component": "Image",
      "file_id": 6550300500626000526,
      "field": "m_Sprite",
      "file_id_ref": 21300000,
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
          349.99,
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
    }
  ],
  "invariants": {
    "preserve_docs": [
      -1211418679382914486,
      42845112576278662,
      103594996713840311,
      183477755375896891,
      433309899839545848,
      610055548530613870,
      866934729272831751,
      1111404995950392290,
      1130180162521699828,
      1175186910172085717,
      1394810972028549954,
      1560076424692545826,
      1661476115707915189,
      1818905002005330488,
      1980186124375758533,
      2112602977914488033,
      2176291116622227810,
      2223582553904805960,
      2274838533517890707,
      2371577644689937145,
      2470509120681553791,
      2547305017535461763,
      2671133947703892813,
      2767634680988679865,
      2877358481334358175,
      2971462416625990594,
      3199763595525985339,
      3348167924689005069,
      3354855554626354203,
      3588785965227821408,
      3999171409297778511,
      4320475939053066650,
      4408108283814317238,
      4978362427823497309,
      5064765825722258453,
      5553258468976662794,
      6023128794340156042,
      6206212978359747738,
      6451101740295193381,
      6550300500626000526,
      6574253870082340830,
      6654567015954855094,
      7057118730162511023,
      7162022889053325896,
      7215207360804270423,
      7226648924050528012,
      7269620360222744296,
      7331005024292070976,
      7598777321595006003,
      7754361225584826150,
      7762832322518584382,
      8156765026432195750,
      8271495315234916786,
      8406104542950132805,
      8457538690881348693,
      8565266249536532822,
      8592243628060203101,
      8946693851691823509
    ],
    "forbidden_guids_in_scene": [
      "ed2b35ab1ba9db746b58a772e9f3c4f8",
      "431a08dc86d2c2e4f8f0c10e05c3df07",
      "039458e0d5bac46498daa508a69c8e72"
    ],
    "expected_fields": {
      "8565266249536532822": {
        "m_AnchorMin": "{x: 0, y: 0}",
        "m_AnchorMax": "{x: 1, y: 1}",
        "m_AnchoredPosition": "{x: 0, y: 0}",
        "m_SizeDelta": "{x: 0, y: 0}",
        "m_Pivot": "{x: 0.5, y: 0.5}"
      },
      "2112602977914488033": {
        "m_IsActive": "1"
      },
      "7762832322518584382": {
        "m_Color": "{r: 1, g: 1, b: 1, a: 0.003921569}",
        "m_RaycastTarget": "1",
        "m_Sprite": "{fileID: 0}",
        "m_Type": "0"
      },
      "1111404995950392290": {
        "m_Enabled": "1"
      },
      "-1211418679382914486": {
        "level": "{fileID: 103594996713840311}",
        "rewardButton": "{fileID: 2223582553904805960}",
        "progressBar": "{fileID: 4408108283814317238}",
        "claimed": "{fileID: 42845112576278662}",
        "claimedIcon": "{fileID: 5064765825722258453}",
        "rewardIcon": "{fileID: 3199763595525985339}",
        "rewardText": "{fileID: 3999171409297778511}"
      },
      "2223582553904805960": {
        "m_Transition": "1",
        "m_TargetGraphic": "{fileID: 7762832322518584382}",
        "m_Interactable": "1"
      },
      "2470509120681553791": {
        "m_Name": "Card",
        "m_IsActive": "1"
      },
      "6023128794340156042": {
        "m_AnchorMin": "{x: 0.5, y: 0.5}",
        "m_AnchorMax": "{x: 0.5, y: 0.5}",
        "m_AnchoredPosition": "{x: 0, y: 0}",
        "m_SizeDelta": "{x: 860, y: 310}",
        "m_Pivot": "{x: 0.5, y: 0.5}"
      },
      "8946693851691823509": {
        "m_RaycastTarget": "0",
        "m_Type": "0",
        "m_PreserveAspect": "1"
      },
      "866934729272831751": {
        "m_Name": "Dim",
        "m_IsActive": "0"
      },
      "2176291116622227810": {
        "m_RaycastTarget": "0",
        "m_Color": "{r: 0, g: 0, b: 0, a: 0.50980395}"
      },
      "8406104542950132805": {
        "m_Father": "{fileID: 8565266249536532822}",
        "m_AnchorMin": "{x: 0, y: 0}",
        "m_AnchorMax": "{x: 1, y: 1}",
        "m_AnchoredPosition": "{x: 0, y: 0}",
        "m_SizeDelta": "{x: 0, y: 0}",
        "m_Pivot": "{x: 0.5, y: 0.5}"
      },
      "5064765825722258453": {
        "m_Name": "level",
        "m_IsActive": "1"
      },
      "2767634680988679865": {
        "m_AnchorMin": "{x: 0.5, y: 0.5}",
        "m_AnchorMax": "{x: 0.5, y: 0.5}",
        "m_AnchoredPosition": "{x: 0, y: 0}",
        "m_SizeDelta": "{x: 860, y: 310}",
        "m_Pivot": "{x: 0.5, y: 0.5}",
        "m_Father": "{fileID: 8406104542950132805}"
      },
      "6451101740295193381": {
        "m_RaycastTarget": "0",
        "m_PreserveAspect": "1",
        "m_Type": "0"
      },
      "42845112576278662": {
        "m_IsActive": "1"
      },
      "4320475939053066650": {
        "m_AnchorMin": "{x: 0.5, y: 0.5}",
        "m_AnchorMax": "{x: 0.5, y: 0.5}",
        "m_AnchoredPosition": "{x: 0, y: 0}",
        "m_SizeDelta": "{x: 860, y: 310}",
        "m_Pivot": "{x: 0.5, y: 0.5}",
        "m_Father": "{fileID: 8406104542950132805}"
      },
      "8156765026432195750": {
        "m_RaycastTarget": "0",
        "m_PreserveAspect": "1",
        "m_Type": "0"
      },
      "183477755375896891": {
        "m_IsActive": "1"
      },
      "2671133947703892813": {
        "m_AnchorMin": "{x: 0.5, y: 0.5}",
        "m_AnchorMax": "{x: 0.5, y: 0.5}",
        "m_AnchoredPosition": "{x: 0, y: 33}",
        "m_SizeDelta": "{x: 700.28, y: 166.4}",
        "m_Pivot": "{x: 0.5, y: 0.5}",
        "m_Father": "{fileID: 8406104542950132805}"
      },
      "3199763595525985339": {
        "m_Sprite": "{fileID: 21300000, guid: d96d460e6d86aa746b710dbee78e12ca, type: 3}",
        "m_RaycastTarget": "0",
        "m_PreserveAspect": "1",
        "m_Type": "0"
      },
      "3999171409297778511": {
        "m_text": "New Text",
        "m_fontSize": "36",
        "m_fontSizeBase": "36",
        "m_fontColor": "{r: 1, g: 1, b: 1, a: 1}",
        "m_fontAsset": "{fileID: 11400000, guid: e8d387e46e6028b44be7d3f70cf99724, type: 2}",
        "m_sharedMaterial": "{fileID: 2606188074476775290, guid: e8d387e46e6028b44be7d3f70cf99724, type: 2}"
      },
      "4978362427823497309": {
        "m_AnchorMin": "{x: 0, y: 0}",
        "m_AnchorMax": "{x: 1, y: 0}",
        "m_AnchoredPosition": "{x: 0, y: -36.6}",
        "m_SizeDelta": "{x: 0, y: 50}",
        "m_Pivot": "{x: 0.5, y: 0.5}",
        "m_Father": "{fileID: 2671133947703892813}"
      },
      "6654567015954855094": {
        "m_IsActive": "1"
      },
      "1130180162521699828": {
        "m_LocalRotation": "{x: 0, y: 0, z: -0.7071068, w: 0.7071068}",
        "m_AnchoredPosition": "{x: -400.68, y: -0.0015075}",
        "m_SizeDelta": "{x: 349.99, y: 24.8}",
        "m_Pivot": "{x: 0.5, y: 0.5}",
        "m_AnchorMin": "{x: 0.5, y: 0.5}",
        "m_AnchorMax": "{x: 0.5, y: 0.5}",
        "m_Father": "{fileID: 8406104542950132805}"
      },
      "4408108283814317238": {
        "m_FillRect": "{fileID: 1661476115707915189}",
        "m_HandleRect": "{fileID: 1394810972028549954}",
        "m_TargetGraphic": "{fileID: 1818905002005330488}",
        "m_Direction": "0",
        "m_MinValue": "0",
        "m_MaxValue": "1",
        "m_Value": "1",
        "m_Interactable": "1"
      },
      "8271495315234916786": {
        "m_Name": "Background"
      },
      "7057118730162511023": {
        "m_AnchorMin": "{x: 0.5, y: 0}",
        "m_AnchorMax": "{x: 0.5, y: 1}",
        "m_AnchoredPosition": "{x: 0, y: 0}",
        "m_SizeDelta": "{x: 349.99, y: 0}",
        "m_Pivot": "{x: 0.5, y: 0.5}",
        "m_Father": "{fileID: 1130180162521699828}"
      },
      "6550300500626000526": {
        "m_Color": "{r: 1, g: 1, b: 1, a: 1}",
        "m_RaycastTarget": "0",
        "m_Type": "0",
        "m_PreserveAspect": "1"
      },
      "7269620360222744296": {
        "m_IsActive": "1"
      },
      "8592243628060203101": {
        "m_AnchorMin": "{x: 0.5, y: 0.5}",
        "m_AnchorMax": "{x: 0.5, y: 0.5}",
        "m_AnchoredPosition": "{x: 0, y: 0}",
        "m_SizeDelta": "{x: 320, y: 14}",
        "m_Pivot": "{x: 0.5, y: 0.5}",
        "m_Father": "{fileID: 1130180162521699828}"
      },
      "1661476115707915189": {
        "m_AnchorMin": "{x: 0, y: 0}",
        "m_AnchorMax": "{x: 1, y: 1}",
        "m_AnchoredPosition": "{x: 0, y: 0}",
        "m_SizeDelta": "{x: 0, y: 0}",
        "m_Pivot": "{x: 0.5, y: 0.5}",
        "m_Father": "{fileID: 8592243628060203101}"
      },
      "2274838533517890707": {
        "m_Color": "{r: 1, g: 1, b: 1, a: 1}",
        "m_RaycastTarget": "0",
        "m_Type": "1",
        "m_PreserveAspect": "0"
      },
      "1818905002005330488": {
        "m_Enabled": "0"
      },
      "6206212978359747738": {
        "m_IsActive": "1"
      },
      "1175186910172085717": {
        "m_AnchorMin": "{x: 0.5, y: 0.5}",
        "m_AnchorMax": "{x: 0.5, y: 0.5}",
        "m_AnchoredPosition": "{x: -337.02, y: 110.9}",
        "m_SizeDelta": "{x: 68.485, y: 55.4}",
        "m_Pivot": "{x: 0.5, y: 0.5}",
        "m_Father": "{fileID: 8406104542950132805}"
      },
      "103594996713840311": {
        "m_text": "99",
        "m_fontSize": "36",
        "m_fontSizeBase": "36",
        "m_fontColor": "{r: 1, g: 1, b: 1, a: 1}",
        "m_fontAsset": "{fileID: 11400000, guid: e8d387e46e6028b44be7d3f70cf99724, type: 2}",
        "m_sharedMaterial": "{fileID: 2606188074476775290, guid: e8d387e46e6028b44be7d3f70cf99724, type: 2}"
      }
    },
    "sprite_fields": {
      "2274838533517890707": {
        "m_Sprite": "ui_ballpassreward_rail_fill_01"
      }
    },
    "inactive_gos": [
      866934729272831751
    ],
    "canvases": [],
    "tap_sfx_markers": []
  },
  "capture": {
    "fresh_dir": "Temp/screen-captures/ballpassreward",
    "baseline_dir": "Docs/art/verify/ballpassreward/capture",
    "sizes": [
      "900x1900",
      "900x1600",
      "900x1950"
    ],
    "stage": {
      "backdrop_piece": "ui_ballpassreward_backdrop_01",
      "background": [
        0.02,
        0.01,
        0.02
      ]
    },
    "states": [
      {
        "id": "reward_locked",
        "show": [],
        "hide": [
          "ExampleToPass/content/level",
          "ExampleToPass/content/Claim",
          "ExampleToPass/content/Image",
          "ExampleToPass/content/Slider/Fill Area"
        ]
      },
      {
        "id": "reward_claimable",
        "show": [
          "ExampleToPass/content/level",
          "ExampleToPass/content/Slider/Fill Area"
        ],
        "hide": []
      },
      {
        "id": "reward_claimed",
        "show": [
          "ExampleToPass/content/Claim"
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
        "state": "reward_locked",
        "rect": [
          -280,
          -45,
          90,
          100
        ],
        "rgb": [
          [
            17,
            55
          ],
          [
            0,
            36
          ],
          [
            15,
            56
          ]
        ],
        "min_fraction": 0.9,
        "why": "well plum oscuro (svg 105..195 x 150..250): well libre de icono/texto en locked"
      },
      {
        "state": "reward_locked",
        "rect": [
          10,
          -152,
          120,
          4
        ],
        "rgb": [
          [
            16,
            48
          ],
          [
            0,
            32
          ],
          [
            3,
            35
          ]
        ],
        "min_fraction": 0.9,
        "why": "contorno ink inferior de la card (svg y 305..309): ink #1E0E11 presente en los 3 estados"
      },
      {
        "state": "reward_locked",
        "rect": [
          354,
          90,
          10,
          12
        ],
        "rgb": [
          [
            208,
            244
          ],
          [
            188,
            224
          ],
          [
            179,
            214
          ]
        ],
        "min_fraction": 0.9,
        "why": "cuerpo del candado bone (svg 779..789 x 59..71): candado bone #DFCBC2"
      },
      {
        "state": "reward_locked",
        "rect": [
          -300,
          110,
          14,
          40
        ],
        "rgb": [
          [
            18,
            63
          ],
          [
            2,
            45
          ],
          [
            15,
            66
          ]
        ],
        "min_fraction": 0.9,
        "why": "pestana de nivel ink-plum (svg 123..137 x 25..65): fondo oscuro de la pestana, a la derecha de '99'"
      },
      {
        "state": "reward_locked",
        "rect": [
          -401,
          -40,
          8,
          80
        ],
        "rgb": [
          [
            17,
            55
          ],
          [
            0,
            36
          ],
          [
            15,
            56
          ]
        ],
        "min_fraction": 0.9,
        "why": "ranura del riel vacia (x -405..-397): rail groove ink-plum sin fill"
      },
      {
        "state": "reward_locked",
        "rect": [
          396,
          -30,
          24,
          120
        ],
        "rgb": [
          [
            45,
            88
          ],
          [
            22,
            63
          ],
          [
            51,
            94
          ]
        ],
        "min_fraction": 0.9,
        "why": "cuerpo plum a la derecha del well (svg 814..838 x 125..245): plum #472F49 (+-marmol)"
      },
      {
        "state": "reward_claimable",
        "rect": [
          396,
          -30,
          24,
          120
        ],
        "rgb": [
          [
            92,
            134
          ],
          [
            13,
            51
          ],
          [
            54,
            94
          ]
        ],
        "min_fraction": 0.9,
        "why": "cuerpo maroon (mismo rect): maroon #7D2452"
      },
      {
        "state": "reward_claimable",
        "rect": [
          418,
          -20,
          5,
          100
        ],
        "rgb": [
          [
            215,
            255
          ],
          [
            94,
            149
          ],
          [
            0,
            44
          ]
        ],
        "min_fraction": 0.9,
        "why": "rim naranja (canvas x 415.5..420.5 = svg 845.5..850.5): banda naranja 844..852"
      },
      {
        "state": "reward_claimable",
        "rect": [
          351,
          114,
          14,
          14
        ],
        "rgb": [
          [
            30,
            73
          ],
          [
            160,
            207
          ],
          [
            164,
            210
          ]
        ],
        "min_fraction": 0.9,
        "why": "medallon teal (svg 774..788 x 34..48): teal #3EC2C4..#0E8F95 dentro del circulo r 31, lejos del check"
      },
      {
        "state": "reward_claimable",
        "rect": [
          -332,
          77,
          40,
          2
        ],
        "rgb": [
          [
            0,
            36
          ],
          [
            136,
            177
          ],
          [
            139,
            180
          ]
        ],
        "min_fraction": 0.9,
        "why": "barra de acento teal de la pestana (svg 78..118 x 76.5..79.5): teal #109DA0"
      },
      {
        "state": "reward_claimable",
        "rect": [
          -280,
          -45,
          90,
          100
        ],
        "rgb": [
          [
            27,
            66
          ],
          [
            0,
            33
          ],
          [
            18,
            57
          ]
        ],
        "min_fraction": 0.9,
        "why": "well maroon (mismo rect que 1): well #3A1330 -> #260B1E"
      },
      {
        "state": "reward_claimable",
        "rect": [
          -401,
          -40,
          8,
          80
        ],
        "rgb": [
          [
            214,
            255
          ],
          [
            92,
            171
          ],
          [
            0,
            85
          ]
        ],
        "min_fraction": 0.9,
        "why": "relleno naranja del riel: rail_fill #FFB05C..#D95C08"
      },
      {
        "state": "reward_claimed",
        "rect": [
          -401,
          -40,
          8,
          80
        ],
        "rgb": [
          [
            214,
            255
          ],
          [
            92,
            171
          ],
          [
            0,
            85
          ]
        ],
        "min_fraction": 0.9,
        "why": "riel lleno sigue naranja sobre el Claim: Slider dibuja encima del velo"
      },
      {
        "state": "reward_claimed",
        "rect": [
          28,
          30,
          10,
          10
        ],
        "rgb": [
          [
            218,
            246
          ],
          [
            5,
            37
          ],
          [
            72,
            104
          ]
        ],
        "min_fraction": 0.9,
        "why": "check magenta grande (svg 453..463 x 120..130): centro del brazo largo, dentro del stroke de 20 px"
      },
      {
        "state": "reward_claimed",
        "rect": [
          396,
          -30,
          24,
          120
        ],
        "rgb": [
          [
            56,
            95
          ],
          [
            6,
            41
          ],
          [
            33,
            69
          ]
        ],
        "min_fraction": 0.9,
        "why": "cuerpo maroon atenuado por velo 0.44: maroon*0.56 + veil #1A0B14*0.44"
      }
    ]
  }
}
```

## Archivos y referencias

- Prefab: `Assets/Prefabs/BallPass/ExampleToPass.prefab` (P2; `BallPass.unity` sin diff).
- Arte: `Docs/art/ui/ballpassreward/{src,approved}/`, `Assets/Art/UI/BallPassReward/`.
- Verify: `Docs/art/verify/ballpassreward/README.md` + 9 baselines en `capture/`.
- Waves: `Docs/art/evidence/concepts/v61/` (produccion) y `Docs/art/evidence/concepts/v62-verify/`.
- Retiro P2b: `ui_pass_separator_level_01` y `ui_pass_state_check_01` -> `sin_pantalla` en
  `Docs/art/provenance-v1.csv`, `Docs/art/artes-requeridas-v1.csv`, `Docs/art/inventario-artes-v1.md`,
  `Docs/art/manifest-refresh-visual-v1.md` y `tools/art/art_ledger.py` (`ORPHAN_MOTIVO` +2).
