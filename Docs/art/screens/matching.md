# Contrato de pantalla: Matching (Screen Kit v1.4, vertical PvE)

Pantalla **Matching** (`Assets/Scenes/Matching.unity`), compuesta en **VERTICAL** segun el concepto
aprobado `Docs/art/evidence/concepts/v13/matching.jpg` (562x1000, sha256
`038be25e59840c651fc3a4025bf1e430f1860ba5f510b832971568b7b6331dbe`). Este contrato pertenece al
change **matching-pve**, que corrige el layout horizontal del change `matching` (waves v36/v37/
v38-verify): Matching es PvE-only (MainMenu `PlaySinglePlayer` -> Matching -> Lobby -> Game; PvP va
MainMenu -> PvPPowerUps -> Game) y la regla del cliente (2026-12-15, aclaracion 2026-12-20) reserva
el horizontal para PvP. El contrato es este documento: prosa para humanos + un unico bloque cercado
json (abajo) que `build_screen.py` consume y que `check_screen.py` valida (kit **v1.4**, sin
cambios: probes en espacio de canvas derivados de `invariants.canvases[0].scaler = [900, 1900, 0]`,
`s = W/900 = 1.000` en los 3 tamanos). El formato y las reglas viven en
`Docs/art/pipeline-ui-screens-v1.md`.

## Que cubre

- Escena `Assets/Scenes/Matching.unity`: **71 docs** (P2 edita 14 docs de valores, 0 docs
  nuevos/removidos). Canvas unico ScreenSpaceCamera `1077409266` (order 1, camara `1031605171`,
  plane 100) con `CanvasScaler` **900x1900 match 0** y `LetterBoxer` **x 9 / y 19**
  (`referenceMode 0`). `art_dir: "Matching"` -> assets en `Assets/Art/UI/Matching/`.
- **7 piezas**: 3 nuevas verticales — 1 backdrop Layer 1080x1920 (**6.8 CU** reales, 1 corrida de
  4 variantes, cap 24) + 2 SVG rasterizados @2x con Chrome headless (**0 CU**): halo_vertical
  448x320 y cancel_pill_vertical 424x156 — y 4 **reusadas sin cambio** del change `matching`
  (v37): ring_left 340x340, ring_right 340x340, vs 150x150, loader 230x230 (mismo id/px/GUID/sha).
- **7 nodos** (Backdrop, RingLeft, RingRight, VsBurst, SearchHalo, Loading, CancelPill) + el TMP
  vivo `Text (TMP)` (`"LOOKING\nFOR RIVAL"`, unico texto de la pantalla) y el logo compartido
  `GameTitle` (conservado, sin pieza nueva).
- **0 cambios de kit y de C#**: el kit v1.4 (probes en espacio de canvas) queda intacto
  (`selftest_screen_kit.py` 43/43); 0 archivos `.cs`. Sin lock de orientacion en C#: la pantalla
  vertical coincide con el default portrait del proyecto (`defaultScreenOrientation 0`).
- **Supersede de las 3 piezas horizontales**: `ui_matching_backdrop_01` (guid
  `c9e1364d12a1e0cb2b7f479df867d182`), `ui_matching_halo_01` (`2d037e2d6e18fb9b818a622521d21aad`) y
  `ui_matching_cancel_pill_01` (`1200a3cc9793049728b8883e499a460e`) salen del contrato, del
  manifiesto (`matching.build.json`, 7 piezas) y del ledger UI (`deliveries-ui-v1.csv`, se borran
  sus 3 filas) y de las baselines; sus PNG/`.meta` en `Assets/Art/UI/Matching/`, `src/` y
  `approved/` se conservan sin referencia; waves v36/v37/v38-verify quedan como historia. Los 3
  GUIDs horizontales + los 2 v1 son `forbidden_guids_in_scene`.
- **Retiro v1** (sin cambios respecto de `matching`): `ui_matching_bg_01.png` (`BG_Search_Single.jpeg`,
  guid `8e58f547d6d6e0546beaf0c1c368b80a`) y `ui_common_loader_01.png` (`Loader anim.png`, guid
  `0bda8813150e9d541b5b2200a9e50993`) siguen `sin_pantalla` con motivo (ORPHAN 23);
  `GameTitle.png` (`da6c5630...`) se conserva (4 escenas). PNG y `.meta` v1 quedan.
- **Comportamiento intacto**: `MatchingScene` (`1427324114`) conserva `loading_panel`
  (`42185616`), `loading_icon` (`492700435`), `rotationSpeed 200`, `isMatching`, `Match()` sin
  caller y la secuencia splash -> interstitial -> loader -> 5 s -> Lobby; el loader rota sobre z
  centrado en su RT cuadrado 230x230 en `(0,0)` (pieza radialmente simetrica de 3 dots). Sin
  handler de cancelar.
- Aprobacion: `maintainer (auto-delegated)`, **2026-12-20**, `state = approved` por pieza; las 4
  reusadas conservan su aprobacion y `review_url` de **v37**. Waves de este change: **v45**
  produccion (4 candidatos Layer + previews @2x + backdrop) y **v46-verify** capturas verticales +
  smoke (`Docs/art/evidence/concepts/`). Concepto contractual: `v13/matching.jpg`
  (`reference.wave = "v13"`).

## Piezas (7) y GUIDs

GUID = md5 `darkvoid.screenkit/v1:matching:<piece_id>` en 8-4-4-4-12 (YAML en hex sin guiones),
verificado libre en `Assets/**/*.meta`. Outputs `Assets/Art/UI/Matching/<id>.png`; sprite
`{mode 1, ppu 100, max_tex 2048, pivot [0.5,0.5], border [0,0,0,0]}`; build `{op fit, fit cover,
resample lanczos, to px}`.

| Pieza | px entrega | Fuente / @2x | GUID | sha256 approved | review_url | Origen |
|---|---|---|---|---|---|---|
| `ui_matching_backdrop_vertical_01` | 1080x1920 opaco | Layer candidato A `ee76c4ba-3203-4de0-bdd5-938ede657aa6` (copia byte a byte) | `74088d2a-cc7f-c350-1a5c-53e23f147ed5` | `fb4643aba56812845ca11ee58f8b9904ee655cb96497f74dfb4c71f1ed5ee007` | `https://luisplata.github.io/MatchBall/v45/matching_backdrop_preview.png` | Nueva (v45) |
| `ui_matching_ring_left_01` | 340x340 cutout | `ui_matching_ring_left_01.svg`, @2x `680x680` (v37) | `c9f2c6ea-b9e2-4c2e-1085-d417f73ad24b` | `3d5cc82c4eaa62bb15c6b0d15ed4ddae1453be657f02bcdba64675fdda1b0bb2` | `https://luisplata.github.io/MatchBall/v37/matching_ring_left_preview_2x.png` | Reusada sin cambio |
| `ui_matching_ring_right_01` | 340x340 cutout | `ui_matching_ring_right_01.svg`, @2x `680x680` (v37) | `416a15b8-da85-1742-485a-d848d06ec659` | `5bf773f8767ad762d4bbceebbfc70b1d96d9bbcf32b8131de1388d874a5de46b` | `https://luisplata.github.io/MatchBall/v37/matching_ring_right_preview_2x.png` | Reusada sin cambio |
| `ui_matching_vs_01` | 150x150 cutout | `ui_matching_vs_01.svg`, @2x `300x300` (v37) | `0faa4489-e5ae-d239-4f08-29a452e30ec3` | `58ed3c98240703312f1cf8cb3baa383807c7fd38e4ba40ad0e0b05c8b9f634a8` | `https://luisplata.github.io/MatchBall/v37/matching_vs_preview_2x.png` | Reusada sin cambio |
| `ui_matching_loader_01` | 230x230 cutout | `ui_matching_loader_01.svg`, @2x `460x460` (v37) | `7dddf03e-783d-6481-6dc6-b88d726d35c8` | `86caf27bc121c1507b8fbbf1576933c6764743293446171bad3b6e0043f492e1` | `https://luisplata.github.io/MatchBall/v37/matching_loader_preview_2x.png` | Reusada sin cambio |
| `ui_matching_halo_vertical_01` | 448x320 cutout | `ui_matching_halo_vertical_01.svg`, @2x `896x640` | `64ff0010-9c74-8971-26d7-16eba1a8c433` | `e9ae4c3fd7ea059cd7f2d7fe94a3b1209ba18c1d31b2a787d7ff9a47eb7f4b14` | `https://luisplata.github.io/MatchBall/v45/matching_halo_vertical_preview_2x.png` | Nueva (v45) |
| `ui_matching_cancel_pill_vertical_01` | 424x156 cutout | `ui_matching_cancel_pill_vertical_01.svg`, @2x `848x312` | `f739f3b5-119c-5302-b0ba-3b37155654a9` | `538c19bc63e14d93102d2eee4ace0ee6219c1f8174f005ebf9bf74e594550085` | `https://luisplata.github.io/MatchBall/v45/matching_cancel_pill_vertical_preview_2x.png` | Nueva (v45) |

- **Backdrop Layer** (`ui_matching_backdrop_vertical_01`): 1 corrida `run_model` (workspace
  `f961d473-cc56-4193-aad7-e2a65c0d24f4`, reference set `9c9955ea-f521-4fe1-b43e-9f11f699709d`
  `matchballance-style-v1` LoRA sobre `flux`, modality image, **1080x1920**, batch_size 4, session
  `5a42acd8-fbc4-41c6-ad38-e98f5054b121`, inference
  `a5a58353-eb51-4c84-86e9-58e965a9fad6`, estimado 6.8 CU, costo real **6.8 CU**; balance del
  workspace **292.63363 -> 285.83363 CU**, cap 24). Sin guidance file (v22 reuse-notes: el LoRA
  rechaza la imagen de concepto como reference_image; la corrida es prompt + reference_sets).
  Prompt exacto:

  > Vertical 9:16 mobile game matchmaking screen background, MatchBallance style. Deep ink-plum ground (#230910, #3B2539, #462D4B). Bold flat vector liquid splats concentrated on the left and right edges and the four corners: hot magenta (#EC0E4D), tangerine orange (#F17B10), teal (#09A9B0), dark plum-violet blobs, stars, diamonds, rays and specks. Keep the central 70% (tall vertical column across the middle) dark and free for chrome. No character, no text, no letters, no logo, no UI, no plate, no ring, no medallion, no dots, no pill, no buttons, no frame, no border.

  Candidatos (1080x1920 RGB; metricas medidas con Pillow sobre la ventana visible 900x1600:
  columna central = 70% de ancho x 50% de alto centrada, mean RGB y fraccion blob = pixeles
  saturados `(max-min)/max > 0.45` con max > 90; bordes = tiras laterales de 16% izq/der;
  esquinas = 4 cajas de 30% x 18%; contraste = std de luminancia; zona Title/TMP = cajas de
  302x56 y 440x130): **A** `ee76c4ba-3203-4de0-bdd5-938ede657aa6` columna (38.0,5.5,36.4) blob
  0.000, bordes 0.318, esquinas 0.466 (TL 0.379 plum, TR 0.356 naranja, BL 0.459 teal, BR 0.669
  magenta), contraste 26.4, zona Title 3.1% / zona glifos TMP 0.0%; **B** `0c2c0e4b-db44-4291-8183-e61e24956dea`
  columna (46.2,7.9,39.8) blob 0.001, bordes 0.344, esquinas 0.394, contraste 30.1, pero drip
  magenta detras del centro del Title (pixel (540,56) = 175,5,66); **C** `cb7bfbe8-3fec-45fc-b6da-7e1ed20301bb`
  columna (40.2,8.7,41.8) blob 0.001, bordes 0.460, esquinas 0.487, contraste 32.8, pero el blob
  magenta superior-der invade x +80..+151 del Title (zona Title 13.6%) y el borde del anillo izq;
  **D** `63858ad1-b2f7-4da6-8c91-f69370db609d` columna (46.4,7.4,47.7) blob 0.002 con glow
  magenta/violeta grande en el centro, bordes 0.464, esquinas 0.643, contraste 38.6, zona Title
  44.9%. **Elegido A**: columna central libre (blob 0.000), zona Title/TMP limpia (3.1% / 0.0%),
  densidad en bordes/esquinas (0.466 / 0.318) y contraste 26.4; MAD de A contra B/C/D = 22.5 /
  21.6 / 28.1. Copia byte a byte en
  `Docs/art/ui/matching/approved/ui_matching_backdrop_vertical_01.png` (PNG RGB 1080x1920; sha256
  `fb4643aba56812845ca11ee58f8b9904ee655cb96497f74dfb4c71f1ed5ee007`). Los 4 candidatos viven en
  `Docs/art/evidence/concepts/v45/`.
- **SVG** (sin `<text>` ni `<image>`; paths/circles/gradients; paleta ink `#1A0E10`, magenta
  `#EC0E4D/#F8356E/#B40C3F`, naranja `#F17B10`, teal `#09A9B0`, mint `#BFF5E4`, bone `#FBE6D3`,
  gris `#B9A6BA`, sombra `#D9BFA8`):
  - `ui_matching_halo_vertical_01` (448x320): centro (224,160); 10 crescentes bone/gris/teal
    (alpha .42-.72) alrededor de un centro vacio: izq exterior fino (bbox 17..48 x 104..264), izq
    interior grueso (46..90 x 60..250), teal izq (90..114 x 114..224), swoosh bone inf-izq
    (53..125 x 227..315), der interior grueso (315..372 x 37..296), der exterior (336..400 x
    54..286), teal der (330..356 x 90..250), arcos exteriores der (397..429 x 54..216 y 400..424
    x 84..190) y top-right (322..394 x 5..91); polvo: 36 dots r 1.5..3.5 sobre anillo eliptico rx
    124..214 / ry 96..156 (bone `#FBE6D3`, mint `#BFF5E4`, gris `#B9A6BA`, teal `#09A9B0`,
    naranja `#F17B10`, magenta `#EC0E4D`; alpha .5-.95) + 12 dots r 2.0/2.6 sobre anillos r
    145..154; centro r<118 transparente; sin 3 dots grandes (los aporta el loader).
  - `ui_matching_cancel_pill_vertical_01` (424x156): sombra ink alpha .55 (x 12..420, y 13..153,
    rx 70); cuerpo capsula x 4..420, y 5..151 (h 146, rx 73) gradiente `#F8356E -> #EC0E4D ->
    #B40C3F` con contorno ink w 5; gloss superior + ellipse highlight; barra placeholder bone
    `#FBE6D3` 240x58 rx 29 en x 92..332, y 69..127 (centro y 98, 20u bajo el centro del cuerpo)
    con brillo blanco alpha .55 y sombra `#D9BFA8`; **sin texto ni icono**.
  - Rasters con Google Chrome 159.0.8154.112 headless --screenshot
    (--default-background-color=00000000, --force-device-scale-factor=1) (wrapper HTML en
    `Temp/matching-pve/raster/` con `<img>` a tamano exacto): RGBA8, tamano exacto @2x
    (896x640 / 848x312), 4 esquinas alpha 0; cobertura: halo alpha max 246 (0.0% alpha 255, bbox
    no vacio 91.0%), pill alpha 255 = 88.5% (bbox 96.1%); ambos >= 20%.

## Nodos (7)

`component "Image"`, `field "m_Sprite"`, `file_id_ref 21300000`, `color [1,1,1,1]`,
`preserveAspect 1`; sin `button` ni `label` (0 wiring muerto; decorativo, raycast 0 via
`expected_fields`). Todos los RT: anchors `.5/.5`, pivot `.5` (canvas 900x1900 centrado), salvo
`BG` full-stretch.

| Nodo | Pieza | GO | path | file_id (Image) | Rect (canvas) |
|---|---|---|---|---|---|
| N1 | `ui_matching_backdrop_vertical_01` | `1715925113` | `Canvas/BG` | `1715925115` | full-stretch anchors `(0,0)-(1,1)`, pos `(0,0)`, sizeDelta `(0,0)`, pivot `.5` + `AspectRatioFitter` `1877200051` EnvelopeParent (mode 4) ratio `0.5625` |
| N2 | `ui_matching_ring_left_01` | `1877200001` | `Canvas/Filter/Panel/RingLeft` | `1877200004` | anchors `.5`, pos `(-251,404)`, sizeDelta `(340,340)`, pivot `.5` |
| N3 | `ui_matching_ring_right_01` | `1877200011` | `Canvas/Filter/Panel/RingRight` | `1877200014` | anchors `.5`, pos `(251,404)`, sizeDelta `(340,340)`, pivot `.5` |
| N4 | `ui_matching_vs_01` | `1877200021` | `Canvas/Filter/Panel/VsBurst` | `1877200024` | anchors `.5`, pos `(0,404)`, sizeDelta `(150,150)`, pivot `.5` |
| N5 | `ui_matching_loader_01` | `492700433` | `Canvas/Filter/Panel/Loading` | `492700435` | anchors `.5`, pos `(0,0)`, sizeDelta `(230,230)`, pivot `.5` (GO existente; el script lo rota) |
| N6 | `ui_matching_halo_vertical_01` | `1877200031` | `Canvas/Filter/Panel/SearchHalo` | `1877200034` | anchors `.5`, pos `(0,0)`, sizeDelta `(448,320)`, pivot `.5` |
| N7 | `ui_matching_cancel_pill_vertical_01` | `1877200041` | `Canvas/Filter/Panel/CancelPill` | `1877200044` | anchors `.5`, pos `(0,-342)`, sizeDelta `(424,156)`, pivot `.5` |

Extremos del contenido: x `-421..421` (anillos `+-251` +- 170), y `-420..772` (pill `-342-78` ..
Title `744+28`). Zona segura comun `900x1600` (x `+-450`, y `+-800`): margen minimo 29 horizontal
y 28 vertical. Cadena de jugadores/VS en y `234..574` (centro 404), halo en y `-160..160`,
loader en `(0,0)`, pill en `-420..-264`, TMP 700x130 en `(0,638)` y Title 302x56 en `(0,744)`.

## Geometria y jerarquia (P2)

- `CanvasScaler 1077409270`: `m_ReferenceResolution {x: 900, y: 1900}` (`m_MatchWidthOrHeight 0`,
  `m_ScreenMatchMode 0`, `m_UiScaleMode 1` ya presentes). `LetterBoxer 1031605174`: `x 9`, `y 19`
  (`referenceMode 0`; width 960/height 540 sin uso).
- `BG` (`1715925113`): RT `1715925114` full-stretch (anchors `(0,0)-(1,1)`, pos `(0,0)`,
  sizeDelta `(0,0)`, pivot `.5`); Image `1715925115` sprite -> backdrop vertical
  (`74088d2a...`), `m_RaycastTarget 0`; `AspectRatioFitter` `1877200051` (script `86710e43...`):
  `m_AspectMode 4` (EnvelopeParent), `m_AspectRatio 0.5625` (= 1080/1920), `m_Enabled 1`,
  referenciado en `m_Component` de `1715925113`. El `PlayableDirector` `1077409268` solo hace
  Activation Track sobre `BG` (binding intacto).
- `Filter` (`2128185473`): `Image 2128185475` sigue `m_Enabled 0` (velo dim off; backdrop opaco).
  `Title` (`1080928503`) queda hijo de `Filter` (fuera de `Panel`): RT `1080928504` anchors
  `.5/.5`, pos `(0,744)`, sizeDelta `(302,56)`, pivot `.5`; Image `1080928505` conserva
  `GameTitle` (`da6c5630...`) con `m_RaycastTarget 0`.
- `Panel` (`42185616`, activo): RT `42185617` full-stretch bajo `Filter`; `m_Children` en orden
  back->front sin cambio: `[1877200032 (SearchHalo), 492700434 (Loading), 1877200002 (RingLeft),
  1877200012 (RingRight), 1877200022 (VsBurst), 1877200042 (CancelPill), 141010821 (Text)]`.
- `Text (TMP)` (`141010820` / RT `141010821` / TMP `141010822`): RT anchors `.5`, pos `(0,638)`,
  sizeDelta `(700,130)`, pivot `.5`; `m_text` **intacto** (`LOOKING` + linea nueva +
  `FOR RIVAL`); `m_fontSize 46`, `m_fontSizeBase 46`, `m_fontStyle 0`, `m_RaycastTarget 0`,
  `m_HorizontalAlignment 2`, `m_VerticalAlignment 512`, `m_fontColor {r: 0.9843137, g:
  0.9019608, b: 0.827451, a: 1}` (bone-light), `m_fontColor32.rgba 4226208767`. S1c: brand font
  **MatchBallance Display SDF** (`m_fontAsset` `{fileID: 11400000, guid:
  e8d387e46e6028b44be7d3f70cf99724, type: 2}`, `m_sharedMaterial` default de marca `{fileID:
  2606188074476775290, guid: e8d387e46e6028b44be7d3f70cf99724, type: 2}`, `m_fontStyle 0`);
  tamano SIN retune (46pt): brand Regular iguala la altura de mayusculas de LiberationSans
  Regular y suma ~2-6% de avance; las 2 lineas entran en el RT 700x130.
- `Loading` (`492700433`): RT `492700434` anchors `.5`, pos `(0,0)`, sizeDelta `(230,230)`,
  pivot `.5`; Image `492700435` sprite `ui_matching_loader_01`, `m_RaycastTarget 0`; el script
  rota `loading_icon` (`492700435`) sobre z a 200 grados/s alrededor del centro del RT.
- `SearchHalo` (`1877200031`): RT `1877200032` pos `(0,0)` sizeDelta `(448,320)`; Image
  `1877200034` sprite `ui_matching_halo_vertical_01`. `CancelPill` (`1877200041`): RT `1877200042`
  pos `(0,-342)` sizeDelta `(424,156)`; Image `1877200044` sprite
  `ui_matching_cancel_pill_vertical_01`.
- **14 docs editados** (0 nuevos, 0 removidos; 71 docs): `1077409270` scaler 900x1900;
  `1031605174` x 9 / y 19; `1715925115` sprite backdrop vertical; `1877200051` ratio 0.5625;
  `1877200002` pos (-251,404); `1877200012` pos (251,404); `1877200022` pos (0,404); `1877200032`
  pos (0,0) size 448x320; `1877200034` sprite halo vertical; `492700434` pos (0,0); `1877200042`
  pos (0,-342) size 424x156; `1877200044` sprite pill vertical; `141010821` pos (0,638);
  `1080928504` pos (0,744).
- Intactos: `141010822` (TMP), `1080928505` (Title), `492700435`, `1877200004/014/024`,
  `2128185475` (`m_Enabled 0`), `1427324114` (MatchingScene: `loading_panel 42185616`,
  `loading_icon 492700435`, `rotationSpeed 200`, `isMatching 0`), Canvas `1077409271`,
  GraphicRaycaster `1077409269`, PlayableDirector `1077409268` (binding `BG 1715925113`),
  AudioSource `1077409267`, EventSystem `1117450634/35/36/37`, Main Camera `1031605170-177`,
  Rules `1427324112/13`, PrefabInstance `1380429308`, SceneRoots, `m_Children` de Panel y Filter.
  **0 lineas de C#** (sin `Screen.orientation`).

## Invariantes

- `forbidden_guids_in_scene`: los 2 v1 — `8e58f547d6d6e0546beaf0c1c368b80a` (`BG_Search_Single.jpeg`,
  `ui_matching_bg_01`) y `0bda8813150e9d541b5b2200a9e50993` (`Loader anim.png`,
  `ui_common_loader_01`) — y los 3 horizontales retirados — `c9e1364d12a1e0cb2b7f479df867d182`
  (backdrop_01), `2d037e2d6e18fb9b818a622521d21aad` (halo_01), `1200a3cc9793049728b8883e499a460e`
  (cancel_pill_01). `GameTitle` `da6c56300fee4054280942410aef5e4b` **no** se prohibe (se conserva).
- `canvases`: `[{go 1077409266, order 1, camera 1031605171, plane 100, scaler [900, 1900, 0]}]`.
- `tap_sfx_markers: []`, `inactive_gos: []`.
- `preserve_docs`: **71** = los mismos 71 fileIDs del contrato horizontal (identidad de escena
  intacta, sin altas ni bajas): `42185616/17` Panel, `141010820-823` Text (TMP), `492700433-436`
  Loading, `1031605170-177` Main Camera, `1077409266-272` Canvas + AudioSource + PlayableDirector
  + GraphicRaycaster + CanvasScaler + Canvas + RT, `1080928503-506` Title, `1117450634-637`
  EventSystem, `1380429308` PrefabInstance, `1427324112-114` Rules, `1715925113-116` BG,
  `2128185473-476` Filter, `9223372036854775807` SceneRoots, `1877200001-004, 011-014, 021-024,
  031-034, 041-044, 051`.
- `expected_fields`: valores exactos del YAML tras P2 (ver bloque json): scaler `{x: 900, y:
  1900}` match 0, LetterBoxer x9 y19, BG RT full-stretch + Image backdrop raycast 0 + fitter
  4/0.5625, Filter Image enabled 0, Panel RT, Loading RT 230x230 en `(0,0)` + Image loader, TMP RT
  `(0,638)` 700x130 + texto/tamano/color/raycast/material (S1c: brand font `m_fontAsset` +
  `m_sharedMaterial`), Title RT `(0,744)` 302x56 + Image
  GameTitle raycast 0, MatchingScene refs, y por cada nodo nuevo GO activo (layer 5, nombre), RT
  (father `42185617`, anchors, pos, size, pivot) e Image (raycast 0, sprite, type 0,
  preserveAspect 1, color blanco).
- Sin `sprite_fields` (todas las referencias de piezas son `nodes[].field = m_Sprite`).

## Capture

- `fresh_dir "Temp/screen-captures/matching"`, `baseline_dir "Docs/art/verify/matching/capture"`,
  `sizes ["900x1900","900x1600","900x1950"]`, `diff {pixel_tolerance 16, bad_ratio_max 0.005,
  mean_abs_max 2.0}`; sin hashes de captura (DRL-4). Baselines: `matching_search_900x1900.png`,
  `matching_search_900x1600.png`, `matching_search_900x1950.png` (reemplazan las 3 horizontales,
  que se borran).
- Estado unico `matching_search`: `show [1077409266, 42185616]` (Canvas + Panel), `hide []`.
  En edit-mode se renderiza todo lo activo: Canvas (BG backdrop + Filter/Panel con halo, loader,
  ring left/right, VS, pill, TMP; Title/logo) y las 7 piezas; `transition.prefab` esta inactivo.
  `Main Camera 1031605170` activa para `camera.Render()`; LetterBoxer no corre en edit-mode
  (`cam.rect` 0,0,1,1).
- Probes (12) en unidades de canvas centradas; el kit v1.4 los mapea con el escaler del contrato
  `[900, 1900, 0]` (`s = W/900 = 1.000` en los 3 tamanos): `box = (450 + x - w/2, H/2 - y - h/2,
  450 + x + w/2, H/2 - y + h/2)`. Todos los rects caen dentro de `+-450, +-800` (zona segura
  900x1600). Coeficiente backdrop (px fuente por unidad de canvas): 900x1600 = 1.200000 (encaje
  exacto), 900x1900 = 1.010526 (rect BG 1068.75x1900, recorte lateral 84.4 px), 900x1950 =
  0.984615 (rect BG 1096.875x1950, recorte lateral 98.4 px). Probes medidos y afinados en P3
  sobre las 3 baselines reales (fraccion = 900x1900 / 900x1600 / 900x1950):

| # | Que | rect | rgb | min | medido baseline |
|---|---|---|---|---|---|
| 1 | backdrop ground arriba-izq | `[-260,640,24,16]` | r 28..48, g 2..12, b 24..46 | 0.90 | 1.000/1.000/1.000 (34..39, 5..8, 30..37) |
| 2 | backdrop ground arriba-der | `[260,640,24,16]` | r 28..48, g 2..12, b 24..46 | 0.90 | 1.000/1.000/1.000 (37..38, 5..6, 36..37) |
| 3 | backdrop ground abajo-centro | `[0,-600,24,16]` | r 28..48, g 2..12, b 24..46 | 0.90 | 1.000/1.000/1.000 (36..39, 5..6, 32..36) |
| 4 | backdrop splat superior (blob plum-rosa sup-izq) | **`[-375,745,20,14]`** | **r 65..240, g 10..95, b 60..170** | **0.80** | 1.000/0.979/1.000 (102/113/102, 41/30/43, 97/84/99) |
| 5 | backdrop splat inferior (blob magenta abajo-centro) | **`[160,-728,30,20]`** | r 190..255, g 0..90, b 50..150 | **0.90** | 1.000/1.000/1.000 (238,5,90) |
| 6 | anillo izq banda magenta (r155) | `[-251,559,16,10]` | r 215..255, g 18..85, b 78..135 | 0.90 | 1.000/1.000/1.000 (247,51,108) |
| 7 | anillo der banda teal (r155) | `[251,559,16,10]` | r 12..72, g 175..235, b 185..245 | 0.90 | 1.000/1.000/1.000 (40,206,214) |
| 8 | VS borde naranja punta sup | `[0,471,12,8]` | r 185..255, g 85..165, b 0..50 | 0.55 | 0.635/0.635/0.635 (177,85,20) |
| 9 | halo crescente bone grueso izq | **`[-158,55,12,8]`** | r 120..230, g 110..210, b 120..220 | **0.80** | 0.979/0.979/0.979 (189,165,160) |
| 10 | loader dot teal superior | `[0,92,10,10]` | r 0..65, g 135..205, b 140..205 | 0.70 | 0.850/0.850/0.850 |
| 11 | pill magenta cuerpo | `[-150,-342,30,16]` | r 195..255, g 0..65, b 45..115 | 0.90 | 1.000/1.000/1.000 (228,13,74) |
| 12 | pill barra bone | `[0,-362,50,12]` | r 225..255, g 205..250, b 185..240 | 0.90 | 1.000/1.000/1.000 (251,230,211) |

## Desviaciones declaradas

- **VS sin letras**: se reusa `ui_matching_vs_01` (burst 8 puntas ink/naranja + 2 slashes, sin
  texto). El concepto v13 trae "VS" horneado; la regla prohibe texto nuevo y no hay TMP nuevo.
- **Loader orbital de 3 dots**: se reusa `ui_matching_loader_01` (3 dots teal/mint/cream sobre
  r 92 + aro r 100, simetria de 3) en y `(0,0)` dentro del halo. El concepto muestra los 3 dots en
  fila horizontal; una fila rotando no es simetrica, el loader orbital conserva el giro limpio a
  200 grados/s centrado en su RT 230x230 sin C#.
- **Pill de cancelar decorativa** (sin `Button` ni `onClick`, raycast 0): `Match()` sigue sin
  caller; no hay handler de cancelar (C# + decision de producto, fuera de alcance).
- **TMP unico texto / sin placa de titulo**: `"LOOKING\nFOR RIVAL"` intacto, 46pt bone-light, RT
  700x130 en `(0,638)`; `expected_fields` congela la primera linea (`"'LOOKING"`), la segunda
  linea y el resto del bloque se protegen con `preserve_docs`, la revision del YAML en P2 y la
  captura. El concepto no tiene placa: `Title` es el logo compartido `GameTitle` 302x56 en
  `(0,744)` sobre plum oscuro limpio.
- **`m_fontColor32.rgba` 4226208767** (`0xFBE6D3FF`, bone-light real de las escenas) se conserva
  del contrato anterior; el design horizontal anotaba 4294698707 (byte order invertido).
- **Sin lock de orientacion en C#**: la pantalla vertical coincide con el default portrait del
  proyecto; no hay `Screen.orientation` ni limitacion de banda 19:9.
- **Supersede por ids nuevos** (AD-1): las 3 piezas horizontales retiradas conservan sus bytes
  aprobados, `src/` y `approved/` como historia; las 4 cuadradas se reusan con mismo
  id/px/GUID/sha/aprobacion.
- **Probes nominales afinados en P3**: medidos sobre el candidato A y las 3 baselines reales. El
  ground del candidato A mide (30..39, 5..8, 30..38) (no el (32..80, 10..50, 30..85) nominal): se
  ajusto el rango de los probes 1-3 y su min a 0.90 (rects sin cambio, 1.000 en los 3). Probe 4:
  el nominal naranja `[-380,720]` no existe en 1900/1950 (el naranja superior-der queda fuera del
  safe core por el recorte lateral) y el splat superior presente en los 3 tamanos es el blob
  plum-rosa arriba-izq -> rect `[-375,745,20,14]`, rango r 65..240 / g 10..95 / b 60..170, min 0.80
  (1.000/0.979/1.000). Probe 5: el nominal `[380,-720]` cae en ground en 1900/1950 -> rect
  `[160,-728,30,20]` sobre el blob magenta abajo-centro, rango sin cambio, min 0.90 (1.000 en
  los 3). Probe 8: rect nominal, medido 0.635 en los 3 (min 0.55). Probe 9: el nominal y=20 caia
  entre las dos bandas del crescente -> rect `[-158,55,12,8]` sobre la banda bone gruesa izq,
  rango sin cambio, min 0.80 (0.979 en los 3). Probes 6, 7, 10, 11 y 12: sin cambio (1.000 /
  0.850). La tabla de arriba y el bloque json ya tienen los valores finales; el detalle esta en
  `Docs/art/verify/matching/README.md`.

```json
{
  "version": 1,
  "screen": "matching",
  "art_dir": "Matching",
  "scene": "Assets/Scenes/Matching.unity",
  "reference": {
    "concept": "Docs/art/evidence/concepts/v13/matching.jpg",
    "wave": "v13"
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
      "id": "ui_matching_backdrop_vertical_01",
      "output": "Assets/Art/UI/Matching/ui_matching_backdrop_vertical_01.png",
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
          "workflow": "run_model (base_model flux auto-picked, LoRA matchballance-style-v1 applied, modality image, 1080x1920, batch_size 4, reference Docs/art/evidence/concepts/v13/matching.jpg, session 5a42acd8-fbc4-41c6-ad38-e98f5054b121, inference a5a58353-eb51-4c84-86e9-58e965a9fad6)",
          "prompt": "Vertical 9:16 mobile game matchmaking screen background, MatchBallance style. Deep ink-plum ground (#230910, #3B2539, #462D4B). Bold flat vector liquid splats concentrated on the left and right edges and the four corners: hot magenta (#EC0E4D), tangerine orange (#F17B10), teal (#09A9B0), dark plum-violet blobs, stars, diamonds, rays and specks. Keep the central 70% (tall vertical column across the middle) dark and free for chrome. No character, no text, no letters, no logo, no UI, no plate, no ring, no medallion, no dots, no pill, no buttons, no frame, no border.",
          "candidate_asset_id": "ee76c4ba-3203-4de0-bdd5-938ede657aa6",
          "cu_cost": 6.8,
          "concept": "v13/matching.jpg"
        },
        "approved_piece": "Docs/art/ui/matching/approved/ui_matching_backdrop_vertical_01.png",
        "approved_sha256": "fb4643aba56812845ca11ee58f8b9904ee655cb96497f74dfb4c71f1ed5ee007",
        "approval": {
          "state": "approved",
          "approved_by": "maintainer (auto-delegated)",
          "date": "2026-12-20",
          "review_url": "https://luisplata.github.io/MatchBall/v45/matching_backdrop_preview.png"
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
      "id": "ui_matching_ring_left_01",
      "output": "Assets/Art/UI/Matching/ui_matching_ring_left_01.png",
      "px": [
        340,
        340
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
          "source": "Docs/art/ui/matching/src/ui_matching_ring_left_01.svg",
          "viewBox": "0 0 340 340"
        },
        "raster": {
          "tool": "Google Chrome 159.0.8154.112 headless --screenshot (--default-background-color=00000000, --force-device-scale-factor=1)",
          "viewport": [
            680,
            680
          ],
          "approved_px": [
            680,
            680
          ],
          "scale": "2x"
        },
        "approved_piece": "Docs/art/ui/matching/approved/ui_matching_ring_left_01@2x.png",
        "approved_sha256": "3d5cc82c4eaa62bb15c6b0d15ed4ddae1453be657f02bcdba64675fdda1b0bb2",
        "approval": {
          "state": "approved",
          "approved_by": "maintainer (auto-delegated)",
          "date": "2026-12-20",
          "review_url": "https://luisplata.github.io/MatchBall/v37/matching_ring_left_preview_2x.png"
        }
      },
      "build": {
        "op": "fit",
        "fit": "cover",
        "resample": "lanczos",
        "to": [
          340,
          340
        ]
      }
    },
    {
      "id": "ui_matching_ring_right_01",
      "output": "Assets/Art/UI/Matching/ui_matching_ring_right_01.png",
      "px": [
        340,
        340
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
          "source": "Docs/art/ui/matching/src/ui_matching_ring_right_01.svg",
          "viewBox": "0 0 340 340"
        },
        "raster": {
          "tool": "Google Chrome 159.0.8154.112 headless --screenshot (--default-background-color=00000000, --force-device-scale-factor=1)",
          "viewport": [
            680,
            680
          ],
          "approved_px": [
            680,
            680
          ],
          "scale": "2x"
        },
        "approved_piece": "Docs/art/ui/matching/approved/ui_matching_ring_right_01@2x.png",
        "approved_sha256": "5bf773f8767ad762d4bbceebbfc70b1d96d9bbcf32b8131de1388d874a5de46b",
        "approval": {
          "state": "approved",
          "approved_by": "maintainer (auto-delegated)",
          "date": "2026-12-20",
          "review_url": "https://luisplata.github.io/MatchBall/v37/matching_ring_right_preview_2x.png"
        }
      },
      "build": {
        "op": "fit",
        "fit": "cover",
        "resample": "lanczos",
        "to": [
          340,
          340
        ]
      }
    },
    {
      "id": "ui_matching_vs_01",
      "output": "Assets/Art/UI/Matching/ui_matching_vs_01.png",
      "px": [
        150,
        150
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
          "source": "Docs/art/ui/matching/src/ui_matching_vs_01.svg",
          "viewBox": "0 0 150 150"
        },
        "raster": {
          "tool": "Google Chrome 159.0.8154.112 headless --screenshot (--default-background-color=00000000, --force-device-scale-factor=1)",
          "viewport": [
            300,
            300
          ],
          "approved_px": [
            300,
            300
          ],
          "scale": "2x"
        },
        "approved_piece": "Docs/art/ui/matching/approved/ui_matching_vs_01@2x.png",
        "approved_sha256": "58ed3c98240703312f1cf8cb3baa383807c7fd38e4ba40ad0e0b05c8b9f634a8",
        "approval": {
          "state": "approved",
          "approved_by": "maintainer (auto-delegated)",
          "date": "2026-12-20",
          "review_url": "https://luisplata.github.io/MatchBall/v37/matching_vs_preview_2x.png"
        }
      },
      "build": {
        "op": "fit",
        "fit": "cover",
        "resample": "lanczos",
        "to": [
          150,
          150
        ]
      }
    },
    {
      "id": "ui_matching_loader_01",
      "output": "Assets/Art/UI/Matching/ui_matching_loader_01.png",
      "px": [
        230,
        230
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
          "source": "Docs/art/ui/matching/src/ui_matching_loader_01.svg",
          "viewBox": "0 0 230 230"
        },
        "raster": {
          "tool": "Google Chrome 159.0.8154.112 headless --screenshot (--default-background-color=00000000, --force-device-scale-factor=1)",
          "viewport": [
            460,
            460
          ],
          "approved_px": [
            460,
            460
          ],
          "scale": "2x"
        },
        "approved_piece": "Docs/art/ui/matching/approved/ui_matching_loader_01@2x.png",
        "approved_sha256": "86caf27bc121c1507b8fbbf1576933c6764743293446171bad3b6e0043f492e1",
        "approval": {
          "state": "approved",
          "approved_by": "maintainer (auto-delegated)",
          "date": "2026-12-20",
          "review_url": "https://luisplata.github.io/MatchBall/v37/matching_loader_preview_2x.png"
        }
      },
      "build": {
        "op": "fit",
        "fit": "cover",
        "resample": "lanczos",
        "to": [
          230,
          230
        ]
      }
    },
    {
      "id": "ui_matching_halo_vertical_01",
      "output": "Assets/Art/UI/Matching/ui_matching_halo_vertical_01.png",
      "px": [
        448,
        320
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
          "source": "Docs/art/ui/matching/src/ui_matching_halo_vertical_01.svg",
          "viewBox": "0 0 448 320"
        },
        "raster": {
          "tool": "Google Chrome 159.0.8154.112 headless --screenshot (--default-background-color=00000000, --force-device-scale-factor=1)",
          "viewport": [
            896,
            640
          ],
          "approved_px": [
            896,
            640
          ],
          "scale": "2x"
        },
        "approved_piece": "Docs/art/ui/matching/approved/ui_matching_halo_vertical_01@2x.png",
        "approved_sha256": "e9ae4c3fd7ea059cd7f2d7fe94a3b1209ba18c1d31b2a787d7ff9a47eb7f4b14",
        "approval": {
          "state": "approved",
          "approved_by": "maintainer (auto-delegated)",
          "date": "2026-12-20",
          "review_url": "https://luisplata.github.io/MatchBall/v45/matching_halo_vertical_preview_2x.png"
        }
      },
      "build": {
        "op": "fit",
        "fit": "cover",
        "resample": "lanczos",
        "to": [
          448,
          320
        ]
      }
    },
    {
      "id": "ui_matching_cancel_pill_vertical_01",
      "output": "Assets/Art/UI/Matching/ui_matching_cancel_pill_vertical_01.png",
      "px": [
        424,
        156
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
          "source": "Docs/art/ui/matching/src/ui_matching_cancel_pill_vertical_01.svg",
          "viewBox": "0 0 424 156"
        },
        "raster": {
          "tool": "Google Chrome 159.0.8154.112 headless --screenshot (--default-background-color=00000000, --force-device-scale-factor=1)",
          "viewport": [
            848,
            312
          ],
          "approved_px": [
            848,
            312
          ],
          "scale": "2x"
        },
        "approved_piece": "Docs/art/ui/matching/approved/ui_matching_cancel_pill_vertical_01@2x.png",
        "approved_sha256": "538c19bc63e14d93102d2eee4ace0ee6219c1f8174f005ebf9bf74e594550085",
        "approval": {
          "state": "approved",
          "approved_by": "maintainer (auto-delegated)",
          "date": "2026-12-20",
          "review_url": "https://luisplata.github.io/MatchBall/v45/matching_cancel_pill_vertical_preview_2x.png"
        }
      },
      "build": {
        "op": "fit",
        "fit": "cover",
        "resample": "lanczos",
        "to": [
          424,
          156
        ]
      }
    }
  ],
  "nodes": [
    {
      "piece": "ui_matching_backdrop_vertical_01",
      "go": 1715925113,
      "path": "Canvas/BG",
      "component": "Image",
      "file_id": 1715925115,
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
        "go": 1715925113,
        "component": 1877200051,
        "aspectMode": 4,
        "aspectRatio": 0.5625
      }
    },
    {
      "piece": "ui_matching_ring_left_01",
      "go": 1877200001,
      "path": "Canvas/Filter/Panel/RingLeft",
      "component": "Image",
      "file_id": 1877200004,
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
          -251,
          404
        ],
        "sizeDelta": [
          340,
          340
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
      "piece": "ui_matching_ring_right_01",
      "go": 1877200011,
      "path": "Canvas/Filter/Panel/RingRight",
      "component": "Image",
      "file_id": 1877200014,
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
          251,
          404
        ],
        "sizeDelta": [
          340,
          340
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
      "piece": "ui_matching_vs_01",
      "go": 1877200021,
      "path": "Canvas/Filter/Panel/VsBurst",
      "component": "Image",
      "file_id": 1877200024,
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
          404
        ],
        "sizeDelta": [
          150,
          150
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
      "piece": "ui_matching_loader_01",
      "go": 492700433,
      "path": "Canvas/Filter/Panel/Loading",
      "component": "Image",
      "file_id": 492700435,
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
          230,
          230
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
      "piece": "ui_matching_halo_vertical_01",
      "go": 1877200031,
      "path": "Canvas/Filter/Panel/SearchHalo",
      "component": "Image",
      "file_id": 1877200034,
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
          448,
          320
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
      "piece": "ui_matching_cancel_pill_vertical_01",
      "go": 1877200041,
      "path": "Canvas/Filter/Panel/CancelPill",
      "component": "Image",
      "file_id": 1877200044,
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
          -342
        ],
        "sizeDelta": [
          424,
          156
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
      "8e58f547d6d6e0546beaf0c1c368b80a",
      "0bda8813150e9d541b5b2200a9e50993",
      "c9e1364d12a1e0cb2b7f479df867d182",
      "2d037e2d6e18fb9b818a622521d21aad",
      "1200a3cc9793049728b8883e499a460e"
    ],
    "preserve_docs": [
      1,
      2,
      3,
      4,
      42185616,
      42185617,
      141010820,
      141010821,
      141010822,
      141010823,
      492700433,
      492700434,
      492700435,
      492700436,
      1031605170,
      1031605171,
      1031605172,
      1031605173,
      1031605174,
      1031605175,
      1031605176,
      1031605177,
      1077409266,
      1077409267,
      1077409268,
      1077409269,
      1077409270,
      1077409271,
      1077409272,
      1080928503,
      1080928504,
      1080928505,
      1080928506,
      1117450634,
      1117450635,
      1117450636,
      1117450637,
      1380429308,
      1427324112,
      1427324113,
      1427324114,
      1715925113,
      1715925114,
      1715925115,
      1715925116,
      2128185473,
      2128185474,
      2128185475,
      2128185476,
      9223372036854775807,
      1877200001,
      1877200002,
      1877200003,
      1877200004,
      1877200011,
      1877200012,
      1877200013,
      1877200014,
      1877200021,
      1877200022,
      1877200023,
      1877200024,
      1877200031,
      1877200032,
      1877200033,
      1877200034,
      1877200041,
      1877200042,
      1877200043,
      1877200044,
      1877200051
    ],
    "expected_fields": {
      "42185616": {
        "m_IsActive": "1"
      },
      "42185617": {
        "m_Father": "{fileID: 2128185474}",
        "m_AnchorMin": "{x: 0, y: 0}",
        "m_AnchorMax": "{x: 1, y: 1}",
        "m_AnchoredPosition": "{x: 0, y: 0}",
        "m_SizeDelta": "{x: 0, y: 0}",
        "m_Pivot": "{x: 0.5, y: 0.5}"
      },
      "141010820": {
        "m_IsActive": "1"
      },
      "141010821": {
        "m_Father": "{fileID: 42185617}",
        "m_AnchorMin": "{x: 0.5, y: 0.5}",
        "m_AnchorMax": "{x: 0.5, y: 0.5}",
        "m_AnchoredPosition": "{x: 0, y: 638}",
        "m_SizeDelta": "{x: 700, y: 130}",
        "m_Pivot": "{x: 0.5, y: 0.5}"
      },
      "141010822": {
        "m_text": "'LOOKING",
        "m_fontSize": "46",
        "m_fontSizeBase": "46",
        "m_fontStyle": "0",
        "m_RaycastTarget": "0",
        "m_HorizontalAlignment": "2",
        "m_VerticalAlignment": "512",
        "m_fontColor": "{r: 0.9843137, g: 0.9019608, b: 0.827451, a: 1}",
        "rgba": "4226208767",
        "m_sharedMaterial": "{fileID: 2606188074476775290, guid: e8d387e46e6028b44be7d3f70cf99724, type: 2}",
        "m_fontAsset": "{fileID: 11400000, guid: e8d387e46e6028b44be7d3f70cf99724, type: 2}"
      },
      "492700433": {
        "m_IsActive": "1"
      },
      "492700434": {
        "m_Father": "{fileID: 42185617}",
        "m_AnchorMin": "{x: 0.5, y: 0.5}",
        "m_AnchorMax": "{x: 0.5, y: 0.5}",
        "m_AnchoredPosition": "{x: 0, y: 0}",
        "m_SizeDelta": "{x: 230, y: 230}",
        "m_Pivot": "{x: 0.5, y: 0.5}"
      },
      "492700435": {
        "m_RaycastTarget": "0",
        "m_Sprite": "guid:7dddf03e783d64816dc6b88d726d35c8",
        "m_Type": "0",
        "m_PreserveAspect": "1",
        "m_Color": "{r: 1, g: 1, b: 1, a: 1}"
      },
      "1031605174": {
        "referenceMode": "0",
        "x": "9",
        "y": "19",
        "onAwake": "1",
        "onUpdate": "1"
      },
      "1077409269": {
        "m_IgnoreReversedGraphics": "1",
        "m_BlockingObjects": "0"
      },
      "1077409270": {
        "m_UiScaleMode": "1",
        "m_ReferenceResolution": "{x: 900, y: 1900}",
        "m_ScreenMatchMode": "0",
        "m_MatchWidthOrHeight": "0"
      },
      "1077409271": {
        "m_RenderMode": "1",
        "m_Camera": "{fileID: 1031605171}",
        "m_PlaneDistance": "100",
        "m_SortingOrder": "1"
      },
      "1080928503": {
        "m_IsActive": "1"
      },
      "1080928504": {
        "m_Father": "{fileID: 2128185474}",
        "m_AnchorMin": "{x: 0.5, y: 0.5}",
        "m_AnchorMax": "{x: 0.5, y: 0.5}",
        "m_AnchoredPosition": "{x: 0, y: 744}",
        "m_SizeDelta": "{x: 302, y: 56}",
        "m_Pivot": "{x: 0.5, y: 0.5}"
      },
      "1080928505": {
        "m_RaycastTarget": "0",
        "m_Sprite": "guid:da6c56300fee4054280942410aef5e4b",
        "m_Type": "0",
        "m_PreserveAspect": "1"
      },
      "1427324114": {
        "loading_panel": "{fileID: 42185616}",
        "loading_icon": "{fileID: 492700435}",
        "rotationSpeed": "200",
        "isMatching": "0"
      },
      "1715925113": {
        "m_IsActive": "1"
      },
      "1715925114": {
        "m_Father": "{fileID: 1077409272}",
        "m_AnchorMin": "{x: 0, y: 0}",
        "m_AnchorMax": "{x: 1, y: 1}",
        "m_AnchoredPosition": "{x: 0, y: 0}",
        "m_SizeDelta": "{x: 0, y: 0}",
        "m_Pivot": "{x: 0.5, y: 0.5}"
      },
      "1715925115": {
        "m_RaycastTarget": "0",
        "m_Sprite": "guid:74088d2acc7fc3501a5c53e23f147ed5",
        "m_Type": "0",
        "m_PreserveAspect": "1",
        "m_Color": "{r: 1, g: 1, b: 1, a: 1}"
      },
      "1877200001": {
        "m_IsActive": "1",
        "m_Layer": "5",
        "m_Name": "RingLeft"
      },
      "1877200002": {
        "m_Father": "{fileID: 42185617}",
        "m_AnchorMin": "{x: 0.5, y: 0.5}",
        "m_AnchorMax": "{x: 0.5, y: 0.5}",
        "m_AnchoredPosition": "{x: -251, y: 404}",
        "m_SizeDelta": "{x: 340, y: 340}",
        "m_Pivot": "{x: 0.5, y: 0.5}"
      },
      "1877200004": {
        "m_RaycastTarget": "0",
        "m_Sprite": "guid:c9f2c6eab9e24c2e1085d417f73ad24b",
        "m_Type": "0",
        "m_PreserveAspect": "1",
        "m_Color": "{r: 1, g: 1, b: 1, a: 1}"
      },
      "1877200011": {
        "m_IsActive": "1",
        "m_Layer": "5",
        "m_Name": "RingRight"
      },
      "1877200012": {
        "m_Father": "{fileID: 42185617}",
        "m_AnchorMin": "{x: 0.5, y: 0.5}",
        "m_AnchorMax": "{x: 0.5, y: 0.5}",
        "m_AnchoredPosition": "{x: 251, y: 404}",
        "m_SizeDelta": "{x: 340, y: 340}",
        "m_Pivot": "{x: 0.5, y: 0.5}"
      },
      "1877200014": {
        "m_RaycastTarget": "0",
        "m_Sprite": "guid:416a15b8da851742485ad848d06ec659",
        "m_Type": "0",
        "m_PreserveAspect": "1",
        "m_Color": "{r: 1, g: 1, b: 1, a: 1}"
      },
      "1877200021": {
        "m_IsActive": "1",
        "m_Layer": "5",
        "m_Name": "VsBurst"
      },
      "1877200022": {
        "m_Father": "{fileID: 42185617}",
        "m_AnchorMin": "{x: 0.5, y: 0.5}",
        "m_AnchorMax": "{x: 0.5, y: 0.5}",
        "m_AnchoredPosition": "{x: 0, y: 404}",
        "m_SizeDelta": "{x: 150, y: 150}",
        "m_Pivot": "{x: 0.5, y: 0.5}"
      },
      "1877200024": {
        "m_RaycastTarget": "0",
        "m_Sprite": "guid:0faa4489e5aed2394f0829a452e30ec3",
        "m_Type": "0",
        "m_PreserveAspect": "1",
        "m_Color": "{r: 1, g: 1, b: 1, a: 1}"
      },
      "1877200031": {
        "m_IsActive": "1",
        "m_Layer": "5",
        "m_Name": "SearchHalo"
      },
      "1877200032": {
        "m_Father": "{fileID: 42185617}",
        "m_AnchorMin": "{x: 0.5, y: 0.5}",
        "m_AnchorMax": "{x: 0.5, y: 0.5}",
        "m_AnchoredPosition": "{x: 0, y: 0}",
        "m_SizeDelta": "{x: 448, y: 320}",
        "m_Pivot": "{x: 0.5, y: 0.5}"
      },
      "1877200034": {
        "m_RaycastTarget": "0",
        "m_Sprite": "guid:64ff00109c74897126d716eba1a8c433",
        "m_Type": "0",
        "m_PreserveAspect": "1",
        "m_Color": "{r: 1, g: 1, b: 1, a: 1}"
      },
      "1877200041": {
        "m_IsActive": "1",
        "m_Layer": "5",
        "m_Name": "CancelPill"
      },
      "1877200042": {
        "m_Father": "{fileID: 42185617}",
        "m_AnchorMin": "{x: 0.5, y: 0.5}",
        "m_AnchorMax": "{x: 0.5, y: 0.5}",
        "m_AnchoredPosition": "{x: 0, y: -342}",
        "m_SizeDelta": "{x: 424, y: 156}",
        "m_Pivot": "{x: 0.5, y: 0.5}"
      },
      "1877200044": {
        "m_RaycastTarget": "0",
        "m_Sprite": "guid:f739f3b5119c5302b0ba3b37155654a9",
        "m_Type": "0",
        "m_PreserveAspect": "1",
        "m_Color": "{r: 1, g: 1, b: 1, a: 1}"
      },
      "1877200051": {
        "m_AspectMode": "4",
        "m_AspectRatio": "0.5625",
        "m_Enabled": "1"
      },
      "2128185475": {
        "m_Enabled": "0"
      }
    },
    "canvases": [
      {
        "go": 1077409266,
        "order": 1,
        "camera": 1031605171,
        "plane": 100,
        "scaler": [
          900,
          1900,
          0
        ]
      }
    ],
    "tap_sfx_markers": [],
    "inactive_gos": []
  },
  "capture": {
    "fresh_dir": "Temp/screen-captures/matching",
    "baseline_dir": "Docs/art/verify/matching/capture",
    "sizes": [
      "900x1900",
      "900x1600",
      "900x1950"
    ],
    "states": [
      {
        "id": "matching_search",
        "show": [
          1077409266,
          42185616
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
        "state": "matching_search",
        "rect": [
          -260,
          640,
          24,
          16
        ],
        "rgb": [
          [
            28,
            48
          ],
          [
            2,
            12
          ],
          [
            24,
            46
          ]
        ],
        "min_fraction": 0.9,
        "why": "backdrop ground plum arriba-izq, columna central (P3: 1.000 en los 3; px 34..39, 5..8, 30..37)"
      },
      {
        "state": "matching_search",
        "rect": [
          260,
          640,
          24,
          16
        ],
        "rgb": [
          [
            28,
            48
          ],
          [
            2,
            12
          ],
          [
            24,
            46
          ]
        ],
        "min_fraction": 0.9,
        "why": "backdrop ground plum arriba-der, columna central (P3: 1.000 en los 3; px 37..38, 5..6, 36..37)"
      },
      {
        "state": "matching_search",
        "rect": [
          0,
          -600,
          24,
          16
        ],
        "rgb": [
          [
            28,
            48
          ],
          [
            2,
            12
          ],
          [
            24,
            46
          ]
        ],
        "min_fraction": 0.9,
        "why": "backdrop ground plum abajo-centro (P3: 1.000 en los 3; px 36..39, 5..6, 32..36)"
      },
      {
        "state": "matching_search",
        "rect": [
          -375,
          745,
          20,
          14
        ],
        "rgb": [
          [
            65,
            240
          ],
          [
            10,
            95
          ],
          [
            60,
            170
          ]
        ],
        "min_fraction": 0.8,
        "why": "backdrop splat superior: blob plum-rosa arriba-izq (P3: 1.000/0.979/1.000 en 1900/1600/1950; nominal naranja [-380,720] y el naranja sup-der quedan fuera del safe core en 1900/1950 por el recorte lateral)"
      },
      {
        "state": "matching_search",
        "rect": [
          160,
          -728,
          30,
          20
        ],
        "rgb": [
          [
            190,
            255
          ],
          [
            0,
            90
          ],
          [
            50,
            150
          ]
        ],
        "min_fraction": 0.9,
        "why": "backdrop splat inferior: blob magenta abajo-centro (P3: 1.000 en los 3, px 238,5,90; nominal [380,-720] cae en ground en 1900/1950)"
      },
      {
        "state": "matching_search",
        "rect": [
          -251,
          559,
          16,
          10
        ],
        "rgb": [
          [
            215,
            255
          ],
          [
            18,
            85
          ],
          [
            78,
            135
          ]
        ],
        "min_fraction": 0.9,
        "why": "anillo izq banda magenta (r 155 del centro -251,404; P3: 1.000 en los 3, px 247,51,108)"
      },
      {
        "state": "matching_search",
        "rect": [
          251,
          559,
          16,
          10
        ],
        "rgb": [
          [
            12,
            72
          ],
          [
            175,
            235
          ],
          [
            185,
            245
          ]
        ],
        "min_fraction": 0.9,
        "why": "anillo der banda teal (r 155 del centro 251,404; P3: 1.000 en los 3, px 40,206,214)"
      },
      {
        "state": "matching_search",
        "rect": [
          0,
          471,
          12,
          8
        ],
        "rgb": [
          [
            185,
            255
          ],
          [
            85,
            165
          ],
          [
            0,
            50
          ]
        ],
        "min_fraction": 0.55,
        "why": "VS borde naranja punta superior (P3: 0.635 en los 3, px 177,85,20)"
      },
      {
        "state": "matching_search",
        "rect": [
          -158,
          55,
          12,
          8
        ],
        "rgb": [
          [
            120,
            230
          ],
          [
            110,
            210
          ],
          [
            120,
            220
          ]
        ],
        "min_fraction": 0.8,
        "why": "halo crescente bone grueso izq (P3: 0.979 en los 3, px 189,165,160; rect nominal y=20 caia entre bandas, movido a y=55)"
      },
      {
        "state": "matching_search",
        "rect": [
          0,
          92,
          10,
          10
        ],
        "rgb": [
          [
            0,
            65
          ],
          [
            135,
            205
          ],
          [
            140,
            205
          ]
        ],
        "min_fraction": 0.7,
        "why": "loader dot teal superior (dot (0,92) r 14; P3: 0.850 en los 3)"
      },
      {
        "state": "matching_search",
        "rect": [
          -150,
          -342,
          30,
          16
        ],
        "rgb": [
          [
            195,
            255
          ],
          [
            0,
            65
          ],
          [
            45,
            115
          ]
        ],
        "min_fraction": 0.9,
        "why": "pill magenta cuerpo (P3: 1.000 en los 3, px 228,13,74)"
      },
      {
        "state": "matching_search",
        "rect": [
          0,
          -362,
          50,
          12
        ],
        "rgb": [
          [
            225,
            255
          ],
          [
            205,
            250
          ],
          [
            185,
            240
          ]
        ],
        "min_fraction": 0.9,
        "why": "pill barra bone (barra 240x58 centro (0,-362); P3: 1.000 en los 3, px 251,230,211)"
      }
    ]
  }
}
```
