# Contrato de pantalla: Lobby (Screen Kit v1.4)

Pantalla **Lobby / sala previa** (`Assets/Scenes/Lobby.unity`, buildIndex 4) del flujo PvP
single-player (`Matching -> Lobby -> Game`), compuesta en **HORIZONTAL** segun la regla PvP del
cliente 2026-12-15 (`Docs/art/ui/pantallas-a-generar-v1.md:139-147`). El unico concepto aprobado
(`Docs/art/evidence/concepts/v13/lobby.jpg`, 562x1000, sha256
`76e2a6f838421bd5603cdfb79a4f5996a2875f669e2aff6d31b641177d486a78`) es vertical y se usa solo
como lenguaje visual; la referencia contractual es la **composicion horizontal compuesta**
`Docs/art/evidence/concepts/v42/lobby_horizontal_concept.png` (1920x1080: backdrop Layer
aprobado + 10 piezas SVG en el layout de este contrato + logo `GameTitle`; sin texto nuevo en la
imagen). El contrato es este documento: prosa para humanos + un unico bloque cercado json (abajo)
que `build_screen.py` consume y que `check_screen.py` valida (kit **v1.4**: probes en espacio de
canvas derivados de `invariants.canvases[0].scaler = [1900, 900, 0]`). El formato y las reglas
viven en `Docs/art/pipeline-ui-screens-v1.md`.

## Que cubre

- **Contrato unico de escena** (AD-1): el chrome que vive en `Assets/Scenes/Lobby.unity`
  (backdrop, placa de titulo + logo `GameTitle`, halo de fila, 2 cards de jugador con avatares
  plasma y nombres TMP vivos, burst VS con el TMP "Vs" encima, countdown rail + fill sobre el
  Slider existente y ready pill decorativa). **17 docs nuevos** (4 GOs x GO+RT+CanvasRenderer+Image =
  `2084200001-004` TitlePlate, `2084200011-014` RowHalo, `2084200021-024` VsBurst,
  `2084200031-034` ReadyPill, mas el `AspectRatioFitter` `2084200051` en `BG`) y ~34 docs
  editados; la escena pasa de **130 a 147 docs**. `preserve_docs` enumera los **145** docs con
  owner propio (130 existentes + 17 nuevos - 2 stripped `7700000301`/`7700000302`, que no tienen
  GameObject propio y el gate no puede validar como `INVARIANT-PRESERVE`; siguen protegidos por
  `expected_fields`/wiring y la instancia `7700000300`, que si esta en `preserve_docs`).
- **11 piezas** en `Assets/Art/UI/Lobby/`: 1 backdrop Layer 1920x1080 (**6.8 CU** reales, 1
  corrida de 4 variantes, cap 24) + 10 SVG rasterizados @2x con Chrome headless (**0 CU**):
  title_plate 840x150, row_halo 1500x520, player_card_left/right 400x500, avatar_left/right
  180x180, vs 190x190, countdown_rail 560x56, countdown_fill 560x56 (sliced 28/0/28/0) y
  ready_pill 340x80.
- **10 nodos + 1 `sprite_fields`**: nodos Backdrop, TitlePlate, RowHalo, PlayerCardLeft,
  PlayerCardRight, AvatarLeft, AvatarRight, VsBurst, CountdownRail y ReadyPill; el fill del
  countdown (`1145754623`, Image **m_Type 1 sliced**) se declara en `invariants.sprite_fields`
  porque `WIRE-TYPE` del kit exige `m_Type 0` en nodos (ver Desviaciones). Igual cuenta como
  pieza referenciada.
- **Reuso del selector de power-ups compartido** (`PowerUpsSelectorPanel.prefab`, instancia
  embebida `7700000300` con su unico override `{2128185475 m_Enabled 0}`): NO se toca el prefab
  ni la instancia; hereda el restyle horizontal del change powerups (Page FitInParent 2.1111111
  == canvas 1900x900, TMP titulo en (80,342) sobre la placa, fila de 4 tiles, pills Listo/Volver
  inactivas). Sus internos (`targetPrefabId != 0`) no son docs de escena: no se declaran nodos
  dentro del prefab.
- **0 cambios de C# runtime** (AD-13): el lock landscape del dispositivo es una **limitacion
  manual documentada**; `LobbyRules`, `ShowProfileInLobby`, `ShowPowerUpsInLobby` y sus campos
  serializados quedan intactos (flujo 5 s perfiles -> 5 s selector/countdown con
  `slider.value = delta/5` -> splash -> Game). **0 archivos del kit** (v1.4 en main).
- **Retiro v1**: NINGUN sprite pierde su ultimo consumidor (AD-15): `BG.jpeg` (otras escenas +
  prefab), `GameTitle` (MainMenu/Matching/PvPPowerUps/Lobby), `BGProfile` (HeroPrefab),
  `PlayerAvatar`/`NpcAvatar` (PvPPowerUps). ORPHAN queda en **23**; `placeholders-v1` y
  `captures-v1` sin filas de lobby; provenance/ORPHAN_MOTIVO/artes-requeridas sin cambios.
- **Captura**: 2 estados (`lobby_profile`, `lobby_countdown`) x 3 tamanos (1900x900, 1600x900,
  1950x900) = 6 baselines. En edit-mode el prefab instanciado tiene CanvasGroup alpha 0
  serializado + tiles runtime: el interior del selector **no se dibuja** (declarado, AD-12); las
  baselines cubren backdrop, placa + logo, halo, cards/avatares/nombres/VS (solo profile),
  rail + fill (0.65 authored) y ready pill.
- Aprobacion: `maintainer (auto-delegated)`, **2026-12-20**, `state = approved` por pieza.
  Waves: **v42** concepto horizontal compuesto + 4 candidatos Layer, **v43** produccion
  (previews @2x + backdrop), **v44-verify** capturas (`Docs/art/evidence/concepts/`).

## Reparto escena vs prefab (y por que)

| Capa | Que vive ahi | Por que |
|---|---|---|
| Escena `Lobby.unity` | backdrop Layer + AspectRatioFitter, `Title` (logo `GameTitle`) + `TitlePlate`, `RowHalo`, `ShowProfile` (cards 400x500, avatares plasma, TMPs "Player"/"NPC", `VsBurst` + TMP "Vs"), `Slider` (rail + fill + Handle off), `ReadyPill` | son GOs de escena direccionables por `show/hide` del kit y declarables como `nodes`; capturables con `camera.Render()` (ScreenSpaceCamera) |
| Prefab `PowerUpsSelectorPanel.prefab` | titulo TMP "Elegi tus power-ups", fila de tiles runtime, pills Listo/Volver | compartido con PvPPowerUps; restilado en el change powerups (ungated); en Lobby hereda el layout horizontal completo (canvas 1900x900). Sus internos no son docs de escena ni capturables en edit-mode |

## Piezas (11) y GUIDs

GUID = md5 `darkvoid.screenkit/v1:lobby:<piece_id>` en 8-4-4-4-12 (YAML en hex sin guiones),
verificado libre en `Assets/**/*.meta`. Outputs `Assets/Art/UI/Lobby/<id>.png`; sprite
`{mode 1, ppu 100, max_tex 2048, pivot [0.5,0.5], border [0,0,0,0]}` (fill: border
`[28,0,28,0]`); build `{op fit, fit cover, resample lanczos, to px}`.

| Pieza | px entrega | Fuente / @2x | GUID | sha256 approved | review_url |
|---|---|---|---|---|---|
| `ui_lobby_backdrop_01` | 1920x1080 opaco | Layer candidato D `0c2a21dc-e6ee-460d-93bc-21b480dc614d` (copia byte a byte) | `3b0c25f8-0b65-3cee-8a08-e6881df6749d` | `c2cb0eab8add563dc5612769738c95fd2918ebafe0393c20ecce9929e41e33c5` | `https://luisplata.github.io/MatchBall/v43/lobby_backdrop_preview.png` |
| `ui_lobby_title_plate_01` | 840x150 cutout | `Docs/art/ui/lobby/src/ui_lobby_title_plate_01.svg`, @2x `1680x300` | `b4dde94e-0a55-7f45-736e-88cd1f63d5b6` | `6cf7ba8831f37cdf15b360e2179444b75180cfc69348ac80367fa51baaf63796` | `https://luisplata.github.io/MatchBall/v43/lobby_title_plate_preview_2x.png` |
| `ui_lobby_row_halo_01` | 1500x520 cutout | `ui_lobby_row_halo_01.svg`, @2x `3000x1040` | `6cf8cc1b-5935-f794-26dc-d53df7bf967b` | `e844443dbb2deb004eff746a1e87a45a5f8930887af8b74041f0faadbc4f3def` | `https://luisplata.github.io/MatchBall/v43/lobby_row_halo_preview_2x.png` |
| `ui_lobby_player_card_left_01` | 400x500 cutout | `ui_lobby_player_card_left_01.svg`, @2x `800x1000` | `50369489-4991-134b-87e9-b7c9df26f852` | `dfcfc656f0ef6d6107b5324dc4cb918ec2f1ae1ff4ac82308dd8f3ab27aa566f` | `https://luisplata.github.io/MatchBall/v43/lobby_player_card_left_preview_2x.png` |
| `ui_lobby_player_card_right_01` | 400x500 cutout | `ui_lobby_player_card_right_01.svg`, @2x `800x1000` | `f9e68dce-4c92-a1fb-fafc-fd88fba4ca72` | `b7c4b211284bfa2aa79d658dcd512e41e7412fb1d71e4877c649574ebab7e15f` | `https://luisplata.github.io/MatchBall/v43/lobby_player_card_right_preview_2x.png` |
| `ui_lobby_avatar_left_01` | 180x180 cutout | `ui_lobby_avatar_left_01.svg`, @2x `360x360` | `630bd97d-7fe6-a1ab-f6cc-fb7108d2793c` | `aedf9c66ea0943e9aca8fa7a617cb234669347ba547ee73b13b97b2303d639c3` | `https://luisplata.github.io/MatchBall/v43/lobby_avatar_left_preview_2x.png` |
| `ui_lobby_avatar_right_01` | 180x180 cutout | `ui_lobby_avatar_right_01.svg`, @2x `360x360` | `4f0d6e55-cd59-1b1d-4460-3b781c6a8cda` | `77cc4fde8c52655d049898248c75a9b5e8fa5dc2d8f058d423731ca8e6a012de` | `https://luisplata.github.io/MatchBall/v43/lobby_avatar_right_preview_2x.png` |
| `ui_lobby_vs_01` | 190x190 cutout | `ui_lobby_vs_01.svg`, @2x `380x380` | `e8b01dba-7833-66f9-1dd6-2d8614e2028f` | `35697db814d535a134d342b7b57557a4ba43c00adfe3df4cc900d635b64cc62b` | `https://luisplata.github.io/MatchBall/v43/lobby_vs_preview_2x.png` |
| `ui_lobby_countdown_rail_01` | 560x56 cutout | `ui_lobby_countdown_rail_01.svg`, @2x `1120x112` | `603034d6-ab94-58f2-d123-c2ef701adef7` | `efd0dfdbcc46f28b56f22eda47ff675ec83909e2f471de32a18c8dbf0620b021` | `https://luisplata.github.io/MatchBall/v43/lobby_countdown_rail_preview_2x.png` |
| `ui_lobby_countdown_fill_01` | 560x56 cutout | `ui_lobby_countdown_fill_01.svg`, @2x `1120x112` | `ae708809-7d26-7b64-4f9c-82eab272c745` | `b5d018db80ba5eb8a96417123d16e7bd41c2c0e3f072d325fd196ea05225964e` | `https://luisplata.github.io/MatchBall/v43/lobby_countdown_fill_preview_2x.png` |
| `ui_lobby_ready_pill_01` | 340x80 cutout | `ui_lobby_ready_pill_01.svg`, @2x `680x160` | `9481a686-cb9a-1583-9706-45b6e29e3908` | `7c946200d5f0cb1ccd1543b43483cc1fb403aa74cf8b2d65f71dfd01ff46ed58` | `https://luisplata.github.io/MatchBall/v43/lobby_ready_pill_preview_2x.png` |

- **Backdrop Layer** (`ui_lobby_backdrop_01`): 1 corrida `run_model` (workspace
  `f961d473-cc56-4193-aad7-e2a65c0d24f4`, reference set `9c9955ea-f521-4fe1-b43e-9f11f699709d`
  `matchballance-style-v1` LoRA sobre `flux`, modality image, **1920x1080**, batch_size 4,
  session `5b5d2944-22fb-42ac-91a3-bf187e411978`, inference
  `e85bb255-354a-454c-9dd4-85f60a934189`, estimado 6.8 CU, costo real **6.8 CU**; balance del
  workspace **299.43363 -> 292.63363 CU**). Sin guidance file (v22 reuse-notes: el LoRA rechaza
  la imagen de concepto como reference_image; la corrida es prompt + reference_sets). Prompt
  exacto:

  > Horizontal 16:9 mobile game PvP lobby screen background, MatchBallance style. Deep plum and ink ground (#1A0A0F, #251720, #382739, #462D4B). Neon liquid swirl line-art and splats concentrated on the left and right edges and the four corners: hot magenta (#D91456, #EC0E4D), tangerine orange (#F47615, #F17B10), teal (#09A9B0, #6FC8C7), plum-violet blobs, sparkles and specks. Keep the central 70% (wide horizontal band across the middle) dark and free for chrome. No character, no text, no letters, no logo, no UI, no cards, no orbs, no rings, no avatars, no VS burst, no pill, no buttons, no frame, no border.

  Candidatos (metricas medidas con Pillow; centro = banda central 70% x 50%; blob = pixeles
  saturados; bordes = tiras laterales 12%; esquinas = 160x160 en cada punta): **A**
  `069a5ac2-17e5-4980-941b-7f7fdcb858f0` centro (48.1,13.1,46.7) blob 0.009, bordes 0.549,
  esquinas naranja/magenta/magenta/teal (ground der 0.21 ocupado cerca de probe); **B**
  `e8fba414-44b3-47b0-b68c-203e88cfcfd5` centro (34.7,5.6,36.6) blob 0.000, bordes 0.323,
  2 esquinas oscuras y un blob con cara en sup-der (descartado); **C**
  `9efcf240-7080-44ba-ae79-12d2c085218e` centro (39.8,9.7,47.5) blob 0.001, bordes 0.421,
  esquinas magenta/naranja/rojo/naranja (sin teal en esquinas); **D**
  `0c2a21dc-e6ee-460d-93bc-21b480dc614d` centro (39.3,9.5,41.1) blob 0.000, bordes 0.591,
  esquinas teal-naranja/naranja/magenta-teal/teal. **Elegido D**: centro 70% mas calmo (blob
  0.000), mayor densidad en bordes (0.591), 4 esquinas saturadas con las 3 familias de color, y
  ground estable en las probes inferiores (38,9,39) y (38,9,38). Copia byte a byte en
  `Docs/art/ui/lobby/approved/ui_lobby_backdrop_01.png` (PNG RGB 1920x1080; sha256
  `c2cb0eab8add563d...`). Los 4 candidatos viven en `Docs/art/evidence/concepts/v42/`.
- **SVG** (sin `<text>` ni `<image>`; paths/circles/ellipses/gradients; paleta ink `#1A0A0F`,
  plum `#3A2334/#382739/#2D1A2B`, magenta `#D91456`, naranja `#F47615/#F17B10`, teal
  `#09A9B0/#6FC8C7`, bone `#FBE6D3/#D6C6AB`):
  - `ui_lobby_title_plate_01` (840x150): placa redondeada rx 40, contorno ink w 6, cuerpo
    gradiente `#3A2334 -> #2D1A2B`, gloss bone .06, rim interno plum; acentos neon bajos:
    magenta izq `#D91456` (rect x 8..66, y 127..139) y teal der `#09A9B0` (rect x 774..830)
    con mini-gloss; specks en esquinas; zonas planas para el logo (px 25..215) y el TMP titulo
    (px 230..770); transparente fuera.
  - `ui_lobby_row_halo_01` (1500x520, centro 750,260): elipses punteadas concentricas teal
    `#09A9B0` rx 692 ry 229 w 6 (alpha .85), magenta `#D91456` rx 630 ry 196 w 5 (.75), bone
    `#FBE6D3` rx 558 ry 163 w 3 (.5), teal rx 486 ry 130 w 4 (.6), magenta rx 414 ry 100 w 3
    (.4); corchetes laterales (magenta izq x~78 / teal der x~1422, w 9) + destellos; centro
    transparente.
  - `ui_lobby_player_card_left_01` / `_right_01` (400x500): card rx 32 con contorno ink w 7,
    cuerpo gradiente `#382739 -> #2D1A2B`, bokeh suave, rim grueso w 10 (naranja `#F47615` izq
    / teal `#09A9B0` der) con gloss bone, rim interno w 2, zona plana oscura `#2A1829`
    (x 22..378, y 22..478) para avatar + nombre; transparente fuera.
  - `ui_lobby_avatar_left_01` / `_right_01` (180x180): circulo r 88 ink; aro w 16 (naranja izq
    / teal der) r 78; disco plasma r 70 con radial + swirl abstracto (izq magenta/teal/crema/
    plum; der naranja/magenta/plum/crema) y gloss en el aro; transparente fuera.
  - `ui_lobby_vs_01` (190x190): burst 8 puntas ink centro (95,95) r outer 92 / inner 44, borde
    naranja `#F17B10` w 5; burst interno r 60/28 `#2E1220`; nucleo radial naranja->magenta r 38;
    2 slashes cruzados bone w 9; **sin letras** (el TMP "Vs" va encima).
  - `ui_lobby_countdown_rail_01` (560x56): pill rx 25, cuerpo gradiente `#1A0A0F -> #2D182D`,
    rim teal `#09A9B0` w 4, sombra interna ink, gloss bone .06; transparente fuera.
  - `ui_lobby_countdown_fill_01` (560x56): pill rx 26, gradiente vertical teal `#09A9B0` ->
    `#2BB8BD` -> mint `#6FC8C7`, gloss bone .35 en la banda superior, contorno ink .35;
    transparente fuera; **sliced border 28/0/28/0** (el centro se estira, las puntas redondeadas
    se conservan al crecer el fill en runtime).
  - `ui_lobby_ready_pill_01` (340x80): sombra/contorno ink, cuerpo glossy naranja `#F47615 ->
    #F17B10 -> #D9640E` rx 34, gloss bone .4 arriba, sombra inferior ink .18, barra placeholder
    bone `#FBE6D3` 180x24 rx 12 centrada en (170,40) con mini highlight; sin texto.
  - Rasters con Google Chrome 159.0.8154.112 headless --screenshot
    (--default-background-color=00000000, --force-device-scale-factor=1) (wrapper HTML en
    `Temp/svg-raster-lobby/` con `<img>` a tamano exacto): RGBA8, tamano exacto @2x, 4
    esquinas alpha 0; cobertura opaque (alpha 255): title_plate 97.1%, row_halo 0.1% (alpha
    max 255, dashed), player_card_left/right 99.0%, avatar_left/right 74.5%, vs 39.6%,
    countdown_rail 94.0%, countdown_fill 90.2%, ready_pill 86.4%; bbox no vacio 98.4% /
    83.3% / 99.6% / 99.6% / 95.6% / 95.6% / 99.0% / 96.1% / 96.1% / 90.9% (>= 20%).

## Nodos (10 + 1 sprite_fields)

`component "Image"`, `field "m_Sprite"`, `file_id_ref 21300000`, `color [1,1,1,1]`,
`preserveAspect` 1 (0 en cards, rail y fill, que llenan exacto su celda/riel); sin `button` ni
`label` (decorativo, raycast 0 via `expected_fields`).

| Nodo | Pieza | GO | path | file_id (Image) | Rect (canvas) |
|---|---|---|---|---|---|
| N1 | `ui_lobby_backdrop_01` | `1715925113` | `Canvas/BG` | `1715925115` | full-stretch anchors `(0,0)-(1,1)`, pos `(0,0)`, sizeDelta `(0,0)`, pivot `.5` + `AspectRatioFitter` `2084200051` EnvelopeParent (mode 4) ratio `1.7777778` |
| N2 | `ui_lobby_title_plate_01` | `2084200001` | `Canvas/Filter/TitlePlate` | `2084200004` | anchors `.5`, pos `(0,342)`, sizeDelta `(840,150)`, pivot `.5` |
| N3 | `ui_lobby_row_halo_01` | `2084200011` | `Canvas/Filter/RowHalo` | `2084200014` | anchors `.5`, pos `(0,0)`, sizeDelta `(1500,520)`, pivot `.5` |
| N4 | `ui_lobby_player_card_left_01` | `887745629` | `Canvas/Filter/ShowProfile/Scroll View/Viewport/Content/Profile` | `887745631` | anchors `(0,0)-(0,0)`, pos `(0,0)`, sizeDelta `(0,0)`, pivot `.5` (celda GridLayout 400x500 -> centro -520, 0) |
| N5 | `ui_lobby_player_card_right_01` | `977945357` | `Canvas/Filter/ShowProfile/Scroll View/Viewport/Content/Profile (1)` | `977945359` | anchors `(0,0)-(0,0)`, pos `(0,0)`, sizeDelta `(0,0)`, pivot `.5` (celda -> centro +520, 0) |
| N6 | `ui_lobby_avatar_left_01` | `1313802269` | `Canvas/Filter/ShowProfile/Scroll View/Viewport/Content/Profile/Image` | `1313802271` | anchors `.5`, pos `(0,110)`, sizeDelta `(180,180)`, pivot `.5` (card-local) |
| N7 | `ui_lobby_avatar_right_01` | `740925877` | `Canvas/Filter/ShowProfile/Scroll View/Viewport/Content/Profile (1)/Image` | `740925879` | anchors `.5`, pos `(0,110)`, sizeDelta `(180,180)`, pivot `.5` (card-local) |
| N8 | `ui_lobby_vs_01` | `2084200021` | `Canvas/Filter/ShowProfile/VsBurst` | `2084200024` | anchors `.5`, pos `(0,0)`, sizeDelta `(190,190)`, pivot `.5` |
| N9 | `ui_lobby_countdown_rail_01` | `174385813` | `Canvas/Slider/Background` | `174385815` | full-stretch anchors `(0,0)-(1,1)`, pos `(0,0)`, sizeDelta `(0,0)`, pivot `.5` |
| N10 | `ui_lobby_ready_pill_01` | `2084200031` | `Canvas/Filter/ReadyPill` | `2084200034` | anchors `.5`, pos `(0,-386)`, sizeDelta `(340,80)`, pivot `.5` |
| SF1 | `ui_lobby_countdown_fill_01` | `1145754621` | `Canvas/Slider/Fill Area/Fill` | `1145754623` | `sprite_fields` (m_Type 1 sliced): anchors `(0,0)-(0.65,1)`, pos `(0,0)`, sizeDelta `(0,0)`, pivot `.5` (Fill Area full-stretch) |

Extremos del contenido: x -750..750 (RowHalo), y -426 (ReadyPill) .. +417 (TitlePlate). Canvas
visible por tamano (match 0): 1900x900, 1900x1068.75 (1600x900), 1900x876.92 (1950x900) ->
zona segura comun `1950x900` (x +-950, y +-438.46): margen >= 12.46 vertical y >= 200 horizontal.

## Geometria y jerarquia (P2)

- `CanvasScaler 1077409270`: `m_ReferenceResolution {x: 1900, y: 900}` (m_MatchWidthOrHeight 0,
  m_ScreenMatchMode 0, m_UiScaleMode 1 ya presentes). `LetterBoxer 1031605174`: `x 19`, `y 9`
  (`referenceMode 0`; width 960/height 540 sin uso).
- `BG` (`1715925113`): RT `1715925114` pasa a full-stretch (anchors `(0,0)-(1,1)`, pos `(0,0)`,
  sizeDelta `(0,0)`, pivot `.5`); Image `1715925115` sprite -> backdrop, `m_RaycastTarget 0`;
  se agrega `AspectRatioFitter` `2084200051` (script 86710e43...): `m_AspectMode 4`
  (EnvelopeParent), `m_AspectRatio 1.7777778`, `m_Enabled 1`, referenciado en `m_Component` de
  `1715925113`. El `PlayableDirector` `1077409268` solo hace Activation Track sobre `BG`.
- `Filter` (`2128185473`): RT `2128185474` full-stretch (pos 0,0 size 0,0) para que
  Filter-local == canvas; `m_Children` back->front: `[2084200012 (RowHalo), 2084200002
  (TitlePlate), 333017794 (ShowProfile), 7700000301 (prefab RT), 2084200032 (ReadyPill)]`.
  Image `2128185475` -> `m_Enabled 0` (velo dim off; backdrop opaco).
- `Title` (`1080928503`): es hijo de `Canvas` (RT `1077409272`, se dibuja encima de `Filter`:
  el logo queda sobre la placa) y conserva su padre real; RT `1080928504` anchors `.5/.5`, pos
  `(-300,342)`, sizeDelta `(190,38)`, pivot `.5`; Image `1080928505` conserva `GameTitle`
  (`da6c5630...`) con `m_RaycastTarget 0`, `m_PreserveAspect 1`. Queda dentro de la placa (local
  x -395..-205) y es visible en ambas fases ("placa de marca").
- `TitlePlate` (`2084200001`, hijo de `Filter`, antes de `ShowProfile`): RT `2084200002` anchors
  `.5`, pos `(0,342)`, sizeDelta `(840,150)`, pivot `.5`; Image `2084200004` pieza placa.
- `RowHalo` (`2084200011`, hijo de `Filter`, primero en `m_Children`): RT `2084200012` anchors
  `.5`, pos `(0,0)`, sizeDelta `(1500,520)`, pivot `.5`; Image `2084200014` pieza halo. GO de
  escena siempre activo debajo de `ShowProfile` y del prefab: sirve de escenario a ambas fases.
- `ShowProfile` (`333017793`): RT `333017794` full-stretch; `m_Children` back->front:
  `[1121244001 (Scroll View), 2084200022 (VsBurst), 2108906709 (Text (TMP) Vs)]`.
  CanvasGroup `333017795` alpha 1 (runtime lo anima via `ShowProfileInLobby`).
- `Scroll View` (`1121244000`): RT `1121244001` full-stretch (sin cambio); Image `1121244003`
  -> `m_Enabled 0` (caja translucent legacy; el backdrop la reemplaza); ScrollRect `1121244002`
  intacto (horizontal/vertical 0, movementType 0).
- `Viewport` (`2106955471`, **desviacion necesaria**): RT `2106955472` estaba colapsado en la
  escena original (anchors `(0,0)-(0,0)`, size `0`, pivot `(0,1)` — layout portrait legacy); con
  el `Mask` `2106955474` recortaba las cards a 0x0. Pasa a full-stretch (anchors `(0,0)-(1,1)`,
  pos `(0,0)`, sizeDelta `(0,0)`, pivot `.5`) como en powerups para que las cards se vean en una
  fila. Mask `2106955473/74/75` y ScrollRect intactos.
- `Content` (`820838894`): RT `820838895` stretch al Viewport (anchors `(0,0)-(1,1)`, pos 0,
  size 0, pivot `(0,1)`), sin cambio; `GridLayoutGroup 820838897` -> `m_StartAxis 0`
  (Horizontal), `m_Constraint 1` (FixedColumnCount), `m_ConstraintCount 2`; se conservan
  `m_Padding` 50, `m_ChildAlignment 4` (MiddleCenter), `m_CellSize 400x500` y `m_Spacing
  (640,0)` -> 2 celdas en una fila centradas en x +-520, y 0. `ContentSizeFitter 820838896`
  sigue deshabilitado.
- Cards: Image `887745631` (`Profile`) y `977945359` (`Profile (1)`) -> piezas
  `ui_lobby_player_card_left_01` / `_right_01`, `m_Type 0`, `m_PreserveAspect 0`,
  `m_RaycastTarget 0` (BGProfile `72ed9a9c...` deja de estar en esta escena; sigue en
  HeroPrefab).
- Avatares: RT `1313802270` (`Player/Image`) -> anchors `.5`, pos `(0,110)`, sizeDelta
  `(180,180)`; Image `1313802271` -> pieza `ui_lobby_avatar_left_01`, type 0, preserveAspect 1,
  raycast 0 (PlayerAvatar `80793527...` deja de estar en esta escena). Avatar der: GO `740925877`
  ("Image", hijo de `Profile (1)`) / RT `740925878` -> anchors `.5`, pos `(0,110)`, sizeDelta
  `(180,180)` (conserva su `m_LocalScale {x:-1,y:1,z:1}` pre-existente = espejo horizontal del
  aro/swirl; el diseno lo anotaba como GO `740925875`, el fileID real es `740925877`); Image
  `740925879` -> pieza `ui_lobby_avatar_right_01`, type 0, preserveAspect 1, raycast 0
  (NpcAvatar `996c4027...` deja de estar en esta escena).
- Nombres: TMP `1619928936` ("Player") y `2019718525` ("NPC"): RT `1619928935` / `2019718524`
  anchors `.5`, pos `(0,-45)`, sizeDelta `(320,64)`, pivot `.5`; `m_text` intacto, `m_fontSize
  40` (`m_fontSizeBase 40`), `m_RaycastTarget 0`, `m_fontColor` bone-light
  `(0.9843137, 0.9019608, 0.827451, 1)` rgba `4226208767`.
- `VsBurst` (`2084200021`, hijo de `ShowProfile`, entre Scroll View y el TMP Vs): RT
  `2084200022` anchors `.5`, pos `(0,0)`, sizeDelta `(190,190)`, pivot `.5`; Image
  `2084200024` pieza burst (sin letras; el TMP "Vs" va encima). TMP `Vs` (`2108906708` / RT
  `2108906709` / TMP `2108906710`): RT anchors `.5`, pos `(0,0)`, sizeDelta `(200,50)`, pivot
  `.5`; `m_text "Vs"` intacto, `m_fontSize 80` (`m_fontSizeBase 80`), `m_RaycastTarget 0`,
  `m_fontColor` bone-light rgba `4226208767`.
- `Slider` (`214816617`/RT `214816618`/Slider `214816619`, ultimo hijo de `Canvas`, dibuja sobre
  `Filter`): RT -> anchors `.5`, pos `(0,-300)`, sizeDelta `(560,56)`, pivot `.5`; `m_Value
  **0.65**` authored (preview de captura; runtime `LobbyRules` lo sobreescribe 0 -> 1 con
  `slider.value = delta/5`); `m_FillRect` `1145754622`, `m_HandleRect` `811941852`,
  `m_Direction 0`, `m_MinValue 0`, `m_MaxValue 1` intactos.
  - `Background` (`174385813`): RT `174385814` full-stretch (anchors `(0,0)-(1,1)`, pos 0, size
    0); Image `174385815` -> pieza `ui_lobby_countdown_rail_01`, type 0, preserveAspect 0,
    raycast 0.
  - `Fill Area` (`325485765`): RT `325485766` full-stretch; `Fill` (`1145754621`): RT
    `1145754622` anchors authored `(0,0)-(0.65,1)`, pos 0, size 0 (el Slider actualiza
    anchorMax.x en runtime); Image `1145754623` -> pieza `ui_lobby_countdown_fill_01`, **type 1
    (sliced, border 28/0/28/0)**, preserveAspect 0, raycast 0.
  - `Handle Slide Area` (`855018275`/RT `855018276`) intacto; `Handle` (`811941851`):
    `m_IsActive 0` (knob decorativo off; el Slider sigue actualizando los anchors del fill).
- `ReadyPill` (`2084200031`, hijo de `Filter`, ultimo): RT `2084200032` anchors `.5`, pos
  `(0,-386)`, sizeDelta `(340,80)`, pivot `.5`; Image `2084200034` pieza pill, sin Button,
  raycast 0. Decorativa (Lobby no tiene boton Listo: Confirm/Cancel del prefab inactivos,
  avance automatico 5 s + 5 s).
- Docs nuevos: 4 GOs (layer 5, activos: `TitlePlate`, `RowHalo`, `VsBurst`, `ReadyPill`;
  `m_Component` `[RT, CanvasRenderer, Image]`), RT anchors `.5`, pivot `.5`, CanvasRenderer
  `m_CullTransparentMesh 1`, Image script `fe87c0e1...`, sprite `{fileID: 21300000, guid:
  <hex>, type: 3}`, color blanco, `m_Type 0`, `m_PreserveAspect 1`, `m_RaycastTarget 0`; y el
  fitter `2084200051` agregado a `m_Component` de `BG 1715925113`.
- Intactos: Canvas `1077409271`, Canvas RT `1077409272` (orden de hijos `[BG, Filter, Title,
  Slider]`), GraphicRaycaster `1077409269`, PlayableDirector `1077409268` (binding `BG
  1715925113`), AudioSource `1077409267`, EventSystem `1117450634-637`, Main Camera
  `1031605170-177`, Rules `1427324112-116` (ShowProfileInLobby `1427324114`; LobbyRules
  `1427324116`: `showProfileInLobby 1427324114`, `showPowerUpsInLobby 7700000302`, `slider
  214816619`, `timeToStart 5`, `sceneToLoad 5`), CanvasGroup `333017795`, scrollbars de
  ShowProfile `1177315294-298` / `595241404-408`, Handle Slide Area `855018275/76`, PrefabInstance
  `7700000300` + stripped `7700000301`/`7700000302` (solo override `{2128185475 m_Enabled 0}`),
  transition `1380429308`, SceneRoots.

## Invariantes

- `forbidden_guids_in_scene`: `ed2b35ab1ba9db746b58a772e9f3c4f8` (`BG.jpeg`), `72ed9a9c8bdcf0b4f8fabcca045d8855`
  (`BGProfile`), `80793527c4e2c0843a5ef10a262777f6` (`PlayerAvatar`) y
  `996c402736a5ed84ebf2d7f809bef329` (`NpcAvatar`). `GameTitle`
  `da6c56300fee4054280942410aef5e4b` **no** se prohibe (se conserva, 1 ocurrencia).
- `canvases`: `[{go 1077409266, order 1, camera 1031605171, plane 100, scaler [1900, 900, 0]}]`.
- `tap_sfx_markers: []`, `inactive_gos: []` (el Handle `811941851` inactivo se congela por
  `expected_fields`).
- `preserve_docs`: **145** = 130 existentes + 17 nuevos (`2084200001-004, 011-014, 021-024,
  031-034, 051`) - 2 stripped (`7700000301`, `7700000302`).
- `sprite_fields`: `{"1145754623": {"m_Sprite": "ui_lobby_countdown_fill_01"}}` (fill sliced).
- `expected_fields`: valores exactos del YAML tras P2 (ver bloque json): scaler 1900x900 match
  0, LetterBoxer x19 y9, BG RT full-stretch + Image backdrop raycast 0 + fitter 4/1.7777778,
  Filter RT full-stretch + Image enabled 0, Title RT (-300,342) 190x38 + Image GameTitle raycast
  0, ShowProfile RT full-stretch, GridLayout Horizontal / FixedColumnCount 2 / 400x500 / 640x0
  / MiddleCenter, cards Image (pieza, type 0, preserveAspect 0, raycast 0), Scroll View Image
  enabled 0, Viewport RT full-stretch, avatar RTs (0,110) 180x180 + Images (piezas, type 0,
  preserveAspect 1, raycast 0), TMPs Player / NPC (40pt) / Vs (80pt) raycast 0 bone-light rgba
  4226208767, RTs de nombres (0,-45) 320x64 y de Vs (0,0) 200x50, rules, Slider RT (0,-300)
  560x56 + Slider m_Value 0.65 + refs, rail/fill/Handle, y por cada nodo nuevo GO activo
  (layer 5, nombre), RT (father, anchors, pos, size, pivot) e Image (raycast 0, sprite, type 0,
  preserveAspect 1, color blanco).
- `m_fontColor32.rgba` se fija a **4226208767** (`0xFBE6D3FF`, bone-light real); el design
  anotaba 4294698707 con el orden de bytes invertido (misma desviacion que matching/powerups).

## Capture

- `fresh_dir "Temp/screen-captures/lobby"`, `baseline_dir "Docs/art/verify/lobby/capture"`,
  `sizes ["1900x900","1600x900","1950x900"]`, `diff {pixel_tolerance 16, bad_ratio_max 0.005,
  mean_abs_max 2.0}`; sin hashes de captura (DRL-4).
- Estados (2):
  - `lobby_profile`: `show [1077409266, 333017793]` (Canvas + ShowProfile), `hide []`. En
    edit-mode: backdrop, logo + placa, halo, 2 cards 400x500 en x +-520 con avatares plasma en
    (0,110), TMPs "Player"/"NPC" en (0,-45), burst VS con "Vs" encima; rail + fill (0.65
    authored) y ready pill. El prefab instanciado (alpha 0, 0 tiles) no se dibuja.
  - `lobby_countdown`: `show [1077409266]`, `hide [333017793]`. En edit-mode: backdrop, logo +
    placa, halo completo, rail + fill (0.65), ready pill. El contenido del prefab (TMP H1 "Elegi
    tus power-ups", fila de 4 tiles runtime) no se dibuja en edit-mode (declarado, AD-12); no hay
    BG.jpeg, BGProfile, PlayerAvatar ni NpcAvatar.
- Probes: **16 probes nominales** (el design anotaba 15; la enumeracion real da 16: 11 "both" +
  5 solo profile = 27 entradas) en unidades de canvas centradas; el kit v1.4 las mapea con
  `s = W/1900` (`refW 1900, refH 900, match 0`). Los rects/RGB nominales se midieron sobre la
  compuesta y se afinan sobre los 3 baselines reales en P3 (ver
  `Docs/art/verify/lobby/README.md`):

| # | Estado | Que | rect | rgb | min |
|---|---|---|---|---|---|
| 1 | both | backdrop ground abajo-izq | `[-520,-400,30,16]` | r 24..54, g 0..24, b 24..56 | 0.90 |
| 2 | both | backdrop ground abajo-der | `[520,-400,30,16]` | r 24..64, g 0..28, b 24..56 | 0.80 |
| 3 | both | backdrop esquina sup-der naranja | `[850,380,30,20]` | r 200..255, g 60..135, b 0..40 | 0.90 |
| 4 | both | placa titulo cuerpo plano central | `[0,342,30,12]` | r 36..66, g 20..46, b 32..62 | 0.90 |
| 5 | both | placa acento magenta esquina baja izq | `[-403,282,8,6]` | r 190..255, g 5..45, b 60..115 | 0.90 |
| 6 | both | placa acento teal esquina baja der | `[403,282,8,6]` | r 0..40, g 140..195, b 145..200 | 0.90 |
| 7 | both | halo arco teal punteado, columna central | `[0,230,24,8]` | r 0..60, g 105..185, b 120..195 | 0.40 |
| 8 | both | rail track oscuro | `[220,-300,24,12]` | r 22..48, g 8..28, b 18..42 | 0.90 |
| 9 | both | fill teal (valor 0.65 authored) | `[-150,-300,24,12]` | r 20..150, g 160..215, b 165..215 | 0.90 |
| 10 | both | ready pill cuerpo naranja | `[-110,-386,24,12]` | r 215..255, g 95..150, b 0..45 | 0.90 |
| 11 | both | ready pill barra bone | `[0,-386,40,10]` | r 230..255, g 210..245, b 190..230 | 0.90 |
| 12 | profile | card rim izq naranja | `[-714,100,8,16]` | r 200..255, g 90..150, b 0..45 | 0.65 |
| 13 | profile | card rim der teal | `[714,100,8,16]` | r 0..45, g 140..195, b 145..200 | 0.65 |
| 14 | profile | avatar ring izq naranja | `[-520,191,16,8]` | r 200..255, g 90..150, b 0..50 | 0.80 |
| 15 | profile | avatar ring der teal | `[520,191,16,8]` | r 0..45, g 140..200, b 145..205 | 0.80 |
| 16 | profile | VS borde naranja punta superior | `[0,88,10,8]` | r 200..255, g 90..160, b 0..60 | 0.55 |

## Desviaciones declaradas

- **0 C# runtime** (AD-13): sin `Screen.orientation = LandscapeLeft`; el layout es horizontal
  por CanvasScaler 1900x900 match 0 + LetterBoxer x19 y9; en un dispositivo portrait por defecto
  se vera la banda 19:9 centrada (documentado en README). Sin toggle de chrome.
- **Fill del countdown en `sprite_fields`** (10 nodos + 1 sprite_fields, no 11 nodos): el Image
  `1145754623` es `m_Type 1` (sliced, border 28/0/28/0) y `WIRE-TYPE` del kit exige `m_Type 0`
  en todo nodo. Se declara por `invariants.sprite_fields` (capacidad v1.3, valida tambien en
  modo escena): la pieza cuenta como referenciada y `INVARIANT-EXPECTED` congela `m_Type 1`,
  `m_PreserveAspect 0`, `m_RaycastTarget 0` y el sprite. El design pedia 11 nodos y "sin
  sprite_fields"; no es posible con el kit actual sin cambiar kit.
- **Conteo de probes**: 16 probes (27 entradas), no 15, segun la enumeracion del design (11
  "both" + 5 profile).
- **Conteo de docs**: 17 nuevos (4 GOs x 4 + fitter) -> 130 -> 147; `preserve_docs` 145 (130
  existentes + 17 nuevos - 2 stripped `7700000301`/`7700000302`, que no tienen owner GameObject
  y el gate los rechazaria como `INVARIANT-PRESERVE`; el PrefabInstance `7700000300` si esta).
- **Viewport de ShowProfile** (`2106955472`): la escena original lo tenia 0x0 (anchors 0,0 /
  size 0, pivot (0,1)) con `Mask` — recortaba las cards a nada en horizontal. Pasa a
  full-stretch (misma correccion necesaria que en powerups); `Mask`/`ScrollRect`/`Content`
  intactos. `GridLayoutGroup` centra las 2 celdas 400x500 con spacing 640 en el canvas
  (MiddleCenter) -> centros x +-520, y 0.
- **Avatar derecho**: el GO real es `740925877` / RT `740925878` (el design anotaba
  `740925875`); conserva su `m_LocalScale {x:-1,y:1,z:1}` pre-existente (espejo horizontal del
  aro/swirl).
- **`Title` bajo `Canvas`**: `1080928504.m_Father` es `1077409272` (Canvas RT) en la escena
  real, no `Filter` como anotaba la tabla del design; se conserva (logo por encima de la placa).
- **rgba bone-light / ink**: `4226208767` real (`0xFBE6D3FF`); el design anotaba 4294698707
  (ARGB).
- **Ready pill decorativa** (AD-11): Lobby no tiene boton "Listo" ni countdown numerico; el
  avance es automatico (5 s + 5 s). Desviacion declarada respecto del boton grande del concepto.
- **Sin stat rows** (AD-14): las cards tienen avatar + nombre; Lobby no tiene stats.
- **Interior del selector no capturable** (AD-12): el prefab instanciado tiene CanvasGroup alpha
  0 serializado, Confirm/Cancel inactivos y 0 tiles en edit-mode; las baselines cubren backdrop,
  placa + logo, halo, perfil VS, rail/fill y ready pill. La instancia y el prefab restilado son
  ungated (cubiertos por invariantes + smoke Play).
- **Concepto horizontal**: definido por el design como composicion [backdrop Layer + 10 piezas
  SVG + logo] (`v42/lobby_horizontal_concept.png`, estado profile con rail 0.65 + ready pill),
  no como jpg AI previo; el jpg vertical `v13/lobby.jpg` solo aporta lenguaje visual. La
  compuesta no dibuja TMP (los TMP vivos "Player"/"NPC"/"Vs" y el H1 del prefab se revisan en
  las baselines y el smoke); el interior del prefab no se dibuja.
- **Slider authored 0.65**: preview de captura; en runtime `LobbyRules` escribe `slider.value =
  delta/5` (0 -> 1 en 5 s).

```json
{
  "version": 1,
  "screen": "lobby",
  "art_dir": "Lobby",
  "scene": "Assets/Scenes/Lobby.unity",
  "reference": {
    "concept": "Docs/art/evidence/concepts/v42/lobby_horizontal_concept.png",
    "wave": "v42"
  },
  "frame": {
    "authoring": "1900x900",
    "units_per_px_at_900": 1,
    "sizes": [
      "1900x900",
      "1600x900",
      "1950x900"
    ],
    "safe_core": "1950x900"
  },
  "budget": {
    "estimated_cu": 6.8,
    "cap_cu": 24,
    "spent_cu": 6.8
  },
  "pieces": [
    {
      "id": "ui_lobby_backdrop_01",
      "output": "Assets/Art/UI/Lobby/ui_lobby_backdrop_01.png",
      "px": [
        1920,
        1080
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
          "workflow": "run_model (base_model flux auto-picked, LoRA matchballance-style-v1 applied, modality image, 1920x1080, batch_size 4, reference Docs/art/evidence/concepts/v13/lobby.jpg, session 5b5d2944-22fb-42ac-91a3-bf187e411978, inference e85bb255-354a-454c-9dd4-85f60a934189)",
          "prompt": "Horizontal 16:9 mobile game PvP lobby screen background, MatchBallance style. Deep plum and ink ground (#1A0A0F, #251720, #382739, #462D4B). Neon liquid swirl line-art and splats concentrated on the left and right edges and the four corners: hot magenta (#D91456, #EC0E4D), tangerine orange (#F47615, #F17B10), teal (#09A9B0, #6FC8C7), plum-violet blobs, sparkles and specks. Keep the central 70% (wide horizontal band across the middle) dark and free for chrome. No character, no text, no letters, no logo, no UI, no cards, no orbs, no rings, no avatars, no VS burst, no pill, no buttons, no frame, no border.",
          "candidate_asset_id": "0c2a21dc-e6ee-460d-93bc-21b480dc614d",
          "cu_cost": 6.8,
          "concept": "v13/lobby.jpg"
        },
        "approved_piece": "Docs/art/ui/lobby/approved/ui_lobby_backdrop_01.png",
        "approved_sha256": "c2cb0eab8add563dc5612769738c95fd2918ebafe0393c20ecce9929e41e33c5",
        "approval": {
          "state": "approved",
          "approved_by": "maintainer (auto-delegated)",
          "date": "2026-12-20",
          "review_url": "https://luisplata.github.io/MatchBall/v43/lobby_backdrop_preview.png"
        }
      },
      "build": {
        "op": "fit",
        "fit": "cover",
        "resample": "lanczos",
        "to": [
          1920,
          1080
        ]
      }
    },
    {
      "id": "ui_lobby_title_plate_01",
      "output": "Assets/Art/UI/Lobby/ui_lobby_title_plate_01.png",
      "px": [
        840,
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
          "source": "Docs/art/ui/lobby/src/ui_lobby_title_plate_01.svg",
          "viewBox": "0 0 840 150"
        },
        "raster": {
          "tool": "Google Chrome 159.0.8154.112 headless --screenshot (--default-background-color=00000000, --force-device-scale-factor=1)",
          "viewport": [
            1680,
            300
          ],
          "approved_px": [
            1680,
            300
          ],
          "scale": "2x"
        },
        "approved_piece": "Docs/art/ui/lobby/approved/ui_lobby_title_plate_01@2x.png",
        "approved_sha256": "6cf7ba8831f37cdf15b360e2179444b75180cfc69348ac80367fa51baaf63796",
        "approval": {
          "state": "approved",
          "approved_by": "maintainer (auto-delegated)",
          "date": "2026-12-20",
          "review_url": "https://luisplata.github.io/MatchBall/v43/lobby_title_plate_preview_2x.png"
        }
      },
      "build": {
        "op": "fit",
        "fit": "cover",
        "resample": "lanczos",
        "to": [
          840,
          150
        ]
      }
    },
    {
      "id": "ui_lobby_row_halo_01",
      "output": "Assets/Art/UI/Lobby/ui_lobby_row_halo_01.png",
      "px": [
        1500,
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
          "source": "Docs/art/ui/lobby/src/ui_lobby_row_halo_01.svg",
          "viewBox": "0 0 1500 520"
        },
        "raster": {
          "tool": "Google Chrome 159.0.8154.112 headless --screenshot (--default-background-color=00000000, --force-device-scale-factor=1)",
          "viewport": [
            3000,
            1040
          ],
          "approved_px": [
            3000,
            1040
          ],
          "scale": "2x"
        },
        "approved_piece": "Docs/art/ui/lobby/approved/ui_lobby_row_halo_01@2x.png",
        "approved_sha256": "e844443dbb2deb004eff746a1e87a45a5f8930887af8b74041f0faadbc4f3def",
        "approval": {
          "state": "approved",
          "approved_by": "maintainer (auto-delegated)",
          "date": "2026-12-20",
          "review_url": "https://luisplata.github.io/MatchBall/v43/lobby_row_halo_preview_2x.png"
        }
      },
      "build": {
        "op": "fit",
        "fit": "cover",
        "resample": "lanczos",
        "to": [
          1500,
          520
        ]
      }
    },
    {
      "id": "ui_lobby_player_card_left_01",
      "output": "Assets/Art/UI/Lobby/ui_lobby_player_card_left_01.png",
      "px": [
        400,
        500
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
          "source": "Docs/art/ui/lobby/src/ui_lobby_player_card_left_01.svg",
          "viewBox": "0 0 400 500"
        },
        "raster": {
          "tool": "Google Chrome 159.0.8154.112 headless --screenshot (--default-background-color=00000000, --force-device-scale-factor=1)",
          "viewport": [
            800,
            1000
          ],
          "approved_px": [
            800,
            1000
          ],
          "scale": "2x"
        },
        "approved_piece": "Docs/art/ui/lobby/approved/ui_lobby_player_card_left_01@2x.png",
        "approved_sha256": "dfcfc656f0ef6d6107b5324dc4cb918ec2f1ae1ff4ac82308dd8f3ab27aa566f",
        "approval": {
          "state": "approved",
          "approved_by": "maintainer (auto-delegated)",
          "date": "2026-12-20",
          "review_url": "https://luisplata.github.io/MatchBall/v43/lobby_player_card_left_preview_2x.png"
        }
      },
      "build": {
        "op": "fit",
        "fit": "cover",
        "resample": "lanczos",
        "to": [
          400,
          500
        ]
      }
    },
    {
      "id": "ui_lobby_player_card_right_01",
      "output": "Assets/Art/UI/Lobby/ui_lobby_player_card_right_01.png",
      "px": [
        400,
        500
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
          "source": "Docs/art/ui/lobby/src/ui_lobby_player_card_right_01.svg",
          "viewBox": "0 0 400 500"
        },
        "raster": {
          "tool": "Google Chrome 159.0.8154.112 headless --screenshot (--default-background-color=00000000, --force-device-scale-factor=1)",
          "viewport": [
            800,
            1000
          ],
          "approved_px": [
            800,
            1000
          ],
          "scale": "2x"
        },
        "approved_piece": "Docs/art/ui/lobby/approved/ui_lobby_player_card_right_01@2x.png",
        "approved_sha256": "b7c4b211284bfa2aa79d658dcd512e41e7412fb1d71e4877c649574ebab7e15f",
        "approval": {
          "state": "approved",
          "approved_by": "maintainer (auto-delegated)",
          "date": "2026-12-20",
          "review_url": "https://luisplata.github.io/MatchBall/v43/lobby_player_card_right_preview_2x.png"
        }
      },
      "build": {
        "op": "fit",
        "fit": "cover",
        "resample": "lanczos",
        "to": [
          400,
          500
        ]
      }
    },
    {
      "id": "ui_lobby_avatar_left_01",
      "output": "Assets/Art/UI/Lobby/ui_lobby_avatar_left_01.png",
      "px": [
        180,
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
          "source": "Docs/art/ui/lobby/src/ui_lobby_avatar_left_01.svg",
          "viewBox": "0 0 180 180"
        },
        "raster": {
          "tool": "Google Chrome 159.0.8154.112 headless --screenshot (--default-background-color=00000000, --force-device-scale-factor=1)",
          "viewport": [
            360,
            360
          ],
          "approved_px": [
            360,
            360
          ],
          "scale": "2x"
        },
        "approved_piece": "Docs/art/ui/lobby/approved/ui_lobby_avatar_left_01@2x.png",
        "approved_sha256": "aedf9c66ea0943e9aca8fa7a617cb234669347ba547ee73b13b97b2303d639c3",
        "approval": {
          "state": "approved",
          "approved_by": "maintainer (auto-delegated)",
          "date": "2026-12-20",
          "review_url": "https://luisplata.github.io/MatchBall/v43/lobby_avatar_left_preview_2x.png"
        }
      },
      "build": {
        "op": "fit",
        "fit": "cover",
        "resample": "lanczos",
        "to": [
          180,
          180
        ]
      }
    },
    {
      "id": "ui_lobby_avatar_right_01",
      "output": "Assets/Art/UI/Lobby/ui_lobby_avatar_right_01.png",
      "px": [
        180,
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
          "source": "Docs/art/ui/lobby/src/ui_lobby_avatar_right_01.svg",
          "viewBox": "0 0 180 180"
        },
        "raster": {
          "tool": "Google Chrome 159.0.8154.112 headless --screenshot (--default-background-color=00000000, --force-device-scale-factor=1)",
          "viewport": [
            360,
            360
          ],
          "approved_px": [
            360,
            360
          ],
          "scale": "2x"
        },
        "approved_piece": "Docs/art/ui/lobby/approved/ui_lobby_avatar_right_01@2x.png",
        "approved_sha256": "77cc4fde8c52655d049898248c75a9b5e8fa5dc2d8f058d423731ca8e6a012de",
        "approval": {
          "state": "approved",
          "approved_by": "maintainer (auto-delegated)",
          "date": "2026-12-20",
          "review_url": "https://luisplata.github.io/MatchBall/v43/lobby_avatar_right_preview_2x.png"
        }
      },
      "build": {
        "op": "fit",
        "fit": "cover",
        "resample": "lanczos",
        "to": [
          180,
          180
        ]
      }
    },
    {
      "id": "ui_lobby_vs_01",
      "output": "Assets/Art/UI/Lobby/ui_lobby_vs_01.png",
      "px": [
        190,
        190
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
          "source": "Docs/art/ui/lobby/src/ui_lobby_vs_01.svg",
          "viewBox": "0 0 190 190"
        },
        "raster": {
          "tool": "Google Chrome 159.0.8154.112 headless --screenshot (--default-background-color=00000000, --force-device-scale-factor=1)",
          "viewport": [
            380,
            380
          ],
          "approved_px": [
            380,
            380
          ],
          "scale": "2x"
        },
        "approved_piece": "Docs/art/ui/lobby/approved/ui_lobby_vs_01@2x.png",
        "approved_sha256": "35697db814d535a134d342b7b57557a4ba43c00adfe3df4cc900d635b64cc62b",
        "approval": {
          "state": "approved",
          "approved_by": "maintainer (auto-delegated)",
          "date": "2026-12-20",
          "review_url": "https://luisplata.github.io/MatchBall/v43/lobby_vs_preview_2x.png"
        }
      },
      "build": {
        "op": "fit",
        "fit": "cover",
        "resample": "lanczos",
        "to": [
          190,
          190
        ]
      }
    },
    {
      "id": "ui_lobby_countdown_rail_01",
      "output": "Assets/Art/UI/Lobby/ui_lobby_countdown_rail_01.png",
      "px": [
        560,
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
          "source": "Docs/art/ui/lobby/src/ui_lobby_countdown_rail_01.svg",
          "viewBox": "0 0 560 56"
        },
        "raster": {
          "tool": "Google Chrome 159.0.8154.112 headless --screenshot (--default-background-color=00000000, --force-device-scale-factor=1)",
          "viewport": [
            1120,
            112
          ],
          "approved_px": [
            1120,
            112
          ],
          "scale": "2x"
        },
        "approved_piece": "Docs/art/ui/lobby/approved/ui_lobby_countdown_rail_01@2x.png",
        "approved_sha256": "efd0dfdbcc46f28b56f22eda47ff675ec83909e2f471de32a18c8dbf0620b021",
        "approval": {
          "state": "approved",
          "approved_by": "maintainer (auto-delegated)",
          "date": "2026-12-20",
          "review_url": "https://luisplata.github.io/MatchBall/v43/lobby_countdown_rail_preview_2x.png"
        }
      },
      "build": {
        "op": "fit",
        "fit": "cover",
        "resample": "lanczos",
        "to": [
          560,
          56
        ]
      }
    },
    {
      "id": "ui_lobby_countdown_fill_01",
      "output": "Assets/Art/UI/Lobby/ui_lobby_countdown_fill_01.png",
      "px": [
        560,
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
          28,
          0,
          28,
          0
        ]
      },
      "provenance": {
        "source": "svg",
        "svg": {
          "source": "Docs/art/ui/lobby/src/ui_lobby_countdown_fill_01.svg",
          "viewBox": "0 0 560 56"
        },
        "raster": {
          "tool": "Google Chrome 159.0.8154.112 headless --screenshot (--default-background-color=00000000, --force-device-scale-factor=1)",
          "viewport": [
            1120,
            112
          ],
          "approved_px": [
            1120,
            112
          ],
          "scale": "2x"
        },
        "approved_piece": "Docs/art/ui/lobby/approved/ui_lobby_countdown_fill_01@2x.png",
        "approved_sha256": "b5d018db80ba5eb8a96417123d16e7bd41c2c0e3f072d325fd196ea05225964e",
        "approval": {
          "state": "approved",
          "approved_by": "maintainer (auto-delegated)",
          "date": "2026-12-20",
          "review_url": "https://luisplata.github.io/MatchBall/v43/lobby_countdown_fill_preview_2x.png"
        }
      },
      "build": {
        "op": "fit",
        "fit": "cover",
        "resample": "lanczos",
        "to": [
          560,
          56
        ]
      }
    },
    {
      "id": "ui_lobby_ready_pill_01",
      "output": "Assets/Art/UI/Lobby/ui_lobby_ready_pill_01.png",
      "px": [
        340,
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
          "source": "Docs/art/ui/lobby/src/ui_lobby_ready_pill_01.svg",
          "viewBox": "0 0 340 80"
        },
        "raster": {
          "tool": "Google Chrome 159.0.8154.112 headless --screenshot (--default-background-color=00000000, --force-device-scale-factor=1)",
          "viewport": [
            680,
            160
          ],
          "approved_px": [
            680,
            160
          ],
          "scale": "2x"
        },
        "approved_piece": "Docs/art/ui/lobby/approved/ui_lobby_ready_pill_01@2x.png",
        "approved_sha256": "7c946200d5f0cb1ccd1543b43483cc1fb403aa74cf8b2d65f71dfd01ff46ed58",
        "approval": {
          "state": "approved",
          "approved_by": "maintainer (auto-delegated)",
          "date": "2026-12-20",
          "review_url": "https://luisplata.github.io/MatchBall/v43/lobby_ready_pill_preview_2x.png"
        }
      },
      "build": {
        "op": "fit",
        "fit": "cover",
        "resample": "lanczos",
        "to": [
          340,
          80
        ]
      }
    }
  ],
  "nodes": [
    {
      "piece": "ui_lobby_backdrop_01",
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
        "component": 2084200051,
        "aspectMode": 4,
        "aspectRatio": 1.7777778
      }
    },
    {
      "piece": "ui_lobby_title_plate_01",
      "go": 2084200001,
      "path": "Canvas/Filter/TitlePlate",
      "component": "Image",
      "file_id": 2084200004,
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
          342
        ],
        "sizeDelta": [
          840,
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
      "piece": "ui_lobby_row_halo_01",
      "go": 2084200011,
      "path": "Canvas/Filter/RowHalo",
      "component": "Image",
      "file_id": 2084200014,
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
          1500,
          520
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
      "piece": "ui_lobby_player_card_left_01",
      "go": 887745629,
      "path": "Canvas/Filter/ShowProfile/Scroll View/Viewport/Content/Profile",
      "component": "Image",
      "file_id": 887745631,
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
      "piece": "ui_lobby_player_card_right_01",
      "go": 977945357,
      "path": "Canvas/Filter/ShowProfile/Scroll View/Viewport/Content/Profile (1)",
      "component": "Image",
      "file_id": 977945359,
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
      "piece": "ui_lobby_avatar_left_01",
      "go": 1313802269,
      "path": "Canvas/Filter/ShowProfile/Scroll View/Viewport/Content/Profile/Image",
      "component": "Image",
      "file_id": 1313802271,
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
          110
        ],
        "sizeDelta": [
          180,
          180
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
      "piece": "ui_lobby_avatar_right_01",
      "go": 740925877,
      "path": "Canvas/Filter/ShowProfile/Scroll View/Viewport/Content/Profile (1)/Image",
      "component": "Image",
      "file_id": 740925879,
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
          110
        ],
        "sizeDelta": [
          180,
          180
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
      "piece": "ui_lobby_vs_01",
      "go": 2084200021,
      "path": "Canvas/Filter/ShowProfile/VsBurst",
      "component": "Image",
      "file_id": 2084200024,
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
          190,
          190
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
      "piece": "ui_lobby_countdown_rail_01",
      "go": 174385813,
      "path": "Canvas/Slider/Background",
      "component": "Image",
      "file_id": 174385815,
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
      "piece": "ui_lobby_ready_pill_01",
      "go": 2084200031,
      "path": "Canvas/Filter/ReadyPill",
      "component": "Image",
      "file_id": 2084200034,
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
          -386
        ],
        "sizeDelta": [
          340,
          80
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
      "ed2b35ab1ba9db746b58a772e9f3c4f8",
      "72ed9a9c8bdcf0b4f8fabcca045d8855",
      "80793527c4e2c0843a5ef10a262777f6",
      "996c402736a5ed84ebf2d7f809bef329"
    ],
    "preserve_docs": [
      1,
      2,
      3,
      4,
      174385813,
      174385814,
      174385815,
      174385816,
      214816617,
      214816618,
      214816619,
      325485765,
      325485766,
      333017793,
      333017794,
      333017795,
      595241404,
      595241405,
      595241406,
      595241407,
      595241408,
      740925877,
      740925878,
      740925879,
      740925880,
      811941851,
      811941852,
      811941853,
      811941854,
      820838894,
      820838895,
      820838896,
      820838897,
      855018275,
      855018276,
      855778022,
      855778023,
      887745629,
      887745630,
      887745631,
      887745632,
      977945357,
      977945358,
      977945359,
      977945360,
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
      1121244000,
      1121244001,
      1121244002,
      1121244003,
      1121244004,
      1145754621,
      1145754622,
      1145754623,
      1145754624,
      1177315294,
      1177315295,
      1177315296,
      1177315297,
      1177315298,
      1313802269,
      1313802270,
      1313802271,
      1313802272,
      1380429308,
      1427324112,
      1427324113,
      1427324114,
      1427324116,
      1571517567,
      1571517568,
      1571517569,
      1571517570,
      1619928934,
      1619928935,
      1619928936,
      1619928937,
      1653990424,
      1653990425,
      1653990426,
      1653990427,
      1687907513,
      1687907514,
      1715925113,
      1715925114,
      1715925115,
      1715925116,
      2019718523,
      2019718524,
      2019718525,
      2019718526,
      2106955471,
      2106955472,
      2106955473,
      2106955474,
      2106955475,
      2108906708,
      2108906709,
      2108906710,
      2108906711,
      2128185473,
      2128185474,
      2128185475,
      2128185476,
      7700000300,
      2084200001,
      2084200002,
      2084200003,
      2084200004,
      2084200011,
      2084200012,
      2084200013,
      2084200014,
      2084200021,
      2084200022,
      2084200023,
      2084200024,
      2084200031,
      2084200032,
      2084200033,
      2084200034,
      2084200051,
      9223372036854775807
    ],
    "expected_fields": {
      "1077409270": {
        "m_UiScaleMode": "1",
        "m_ReferenceResolution": "{x: 1900, y: 900}",
        "m_ScreenMatchMode": "0",
        "m_MatchWidthOrHeight": "0"
      },
      "1077409271": {
        "m_RenderMode": "1",
        "m_Camera": "{fileID: 1031605171}",
        "m_PlaneDistance": "100",
        "m_SortingOrder": "1"
      },
      "1077409269": {
        "m_IgnoreReversedGraphics": "1",
        "m_BlockingObjects": "0"
      },
      "1031605174": {
        "x": "19",
        "y": "9",
        "referenceMode": "0",
        "onAwake": "1",
        "onUpdate": "1"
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
        "m_Sprite": "guid:3b0c25f80b653cee8a08e6881df6749d",
        "m_Type": "0",
        "m_PreserveAspect": "1",
        "m_Color": "{r: 1, g: 1, b: 1, a: 1}"
      },
      "2084200051": {
        "m_AspectMode": "4",
        "m_AspectRatio": "1.7777778",
        "m_Enabled": "1"
      },
      "2128185474": {
        "m_Father": "{fileID: 1077409272}",
        "m_AnchorMin": "{x: 0, y: 0}",
        "m_AnchorMax": "{x: 1, y: 1}",
        "m_AnchoredPosition": "{x: 0, y: 0}",
        "m_SizeDelta": "{x: 0, y: 0}",
        "m_Pivot": "{x: 0.5, y: 0.5}"
      },
      "2128185475": {
        "m_Enabled": "0"
      },
      "1080928504": {
        "m_Father": "{fileID: 1077409272}",
        "m_AnchorMin": "{x: 0.5, y: 0.5}",
        "m_AnchorMax": "{x: 0.5, y: 0.5}",
        "m_AnchoredPosition": "{x: -300, y: 342}",
        "m_SizeDelta": "{x: 190, y: 38}",
        "m_Pivot": "{x: 0.5, y: 0.5}"
      },
      "1080928505": {
        "m_RaycastTarget": "0",
        "m_Sprite": "guid:da6c56300fee4054280942410aef5e4b",
        "m_Type": "0",
        "m_PreserveAspect": "1"
      },
      "333017794": {
        "m_Father": "{fileID: 2128185474}",
        "m_AnchorMin": "{x: 0, y: 0}",
        "m_AnchorMax": "{x: 1, y: 1}",
        "m_AnchoredPosition": "{x: 0, y: 0}",
        "m_SizeDelta": "{x: 0, y: 0}",
        "m_Pivot": "{x: 0.5, y: 0.5}"
      },
      "820838897": {
        "m_StartAxis": "0",
        "m_ChildAlignment": "4",
        "m_CellSize": "{x: 400, y: 500}",
        "m_Spacing": "{x: 640, y: 0}",
        "m_Constraint": "1",
        "m_ConstraintCount": "2"
      },
      "887745631": {
        "m_RaycastTarget": "0",
        "m_Sprite": "guid:503694894991134b87e9b7c9df26f852",
        "m_Type": "0",
        "m_PreserveAspect": "0"
      },
      "977945359": {
        "m_RaycastTarget": "0",
        "m_Sprite": "guid:f9e68dce4c92a1fbfafcfd88fba4ca72",
        "m_Type": "0",
        "m_PreserveAspect": "0"
      },
      "1121244003": {
        "m_Enabled": "0"
      },
      "2106955472": {
        "m_Father": "{fileID: 1121244001}",
        "m_AnchorMin": "{x: 0, y: 0}",
        "m_AnchorMax": "{x: 1, y: 1}",
        "m_AnchoredPosition": "{x: 0, y: 0}",
        "m_SizeDelta": "{x: 0, y: 0}",
        "m_Pivot": "{x: 0.5, y: 0.5}"
      },
      "1313802270": {
        "m_Father": "{fileID: 887745630}",
        "m_AnchorMin": "{x: 0.5, y: 0.5}",
        "m_AnchorMax": "{x: 0.5, y: 0.5}",
        "m_AnchoredPosition": "{x: 0, y: 110}",
        "m_SizeDelta": "{x: 180, y: 180}",
        "m_Pivot": "{x: 0.5, y: 0.5}"
      },
      "1313802271": {
        "m_RaycastTarget": "0",
        "m_Sprite": "guid:630bd97d7fe6a1abf6ccfb7108d2793c",
        "m_Type": "0",
        "m_PreserveAspect": "1"
      },
      "740925878": {
        "m_Father": "{fileID: 977945358}",
        "m_AnchorMin": "{x: 0.5, y: 0.5}",
        "m_AnchorMax": "{x: 0.5, y: 0.5}",
        "m_AnchoredPosition": "{x: 0, y: 110}",
        "m_SizeDelta": "{x: 180, y: 180}",
        "m_Pivot": "{x: 0.5, y: 0.5}"
      },
      "740925879": {
        "m_RaycastTarget": "0",
        "m_Sprite": "guid:4f0d6e55cd591b1d44603b781c6a8cda",
        "m_Type": "0",
        "m_PreserveAspect": "1"
      },
      "1619928935": {
        "m_Father": "{fileID: 887745630}",
        "m_AnchorMin": "{x: 0.5, y: 0.5}",
        "m_AnchorMax": "{x: 0.5, y: 0.5}",
        "m_AnchoredPosition": "{x: 0, y: -45}",
        "m_SizeDelta": "{x: 320, y: 64}",
        "m_Pivot": "{x: 0.5, y: 0.5}"
      },
      "1619928936": {
        "m_RaycastTarget": "0",
        "m_fontSize": "40",
        "m_fontSizeBase": "40",
        "m_fontColor": "{r: 0.9843137, g: 0.9019608, b: 0.827451, a: 1}",
        "rgba": "4226208767",
        "m_text": "Player"
      },
      "2019718524": {
        "m_Father": "{fileID: 977945358}",
        "m_AnchorMin": "{x: 0.5, y: 0.5}",
        "m_AnchorMax": "{x: 0.5, y: 0.5}",
        "m_AnchoredPosition": "{x: 0, y: -45}",
        "m_SizeDelta": "{x: 320, y: 64}",
        "m_Pivot": "{x: 0.5, y: 0.5}"
      },
      "2019718525": {
        "m_RaycastTarget": "0",
        "m_fontSize": "40",
        "m_fontSizeBase": "40",
        "m_fontColor": "{r: 0.9843137, g: 0.9019608, b: 0.827451, a: 1}",
        "rgba": "4226208767",
        "m_text": "NPC"
      },
      "2108906709": {
        "m_Father": "{fileID: 333017794}",
        "m_AnchorMin": "{x: 0.5, y: 0.5}",
        "m_AnchorMax": "{x: 0.5, y: 0.5}",
        "m_AnchoredPosition": "{x: 0, y: 0}",
        "m_SizeDelta": "{x: 200, y: 50}",
        "m_Pivot": "{x: 0.5, y: 0.5}"
      },
      "2108906710": {
        "m_RaycastTarget": "0",
        "m_fontSize": "80",
        "m_fontSizeBase": "80",
        "m_fontColor": "{r: 0.9843137, g: 0.9019608, b: 0.827451, a: 1}",
        "rgba": "4226208767",
        "m_text": "Vs"
      },
      "214816618": {
        "m_Father": "{fileID: 1077409272}",
        "m_AnchorMin": "{x: 0.5, y: 0.5}",
        "m_AnchorMax": "{x: 0.5, y: 0.5}",
        "m_AnchoredPosition": "{x: 0, y: -300}",
        "m_SizeDelta": "{x: 560, y: 56}",
        "m_Pivot": "{x: 0.5, y: 0.5}"
      },
      "214816619": {
        "m_Value": "0.65",
        "m_FillRect": "{fileID: 1145754622}",
        "m_HandleRect": "{fileID: 811941852}",
        "m_Direction": "0",
        "m_MinValue": "0",
        "m_MaxValue": "1"
      },
      "174385814": {
        "m_Father": "{fileID: 214816618}",
        "m_AnchorMin": "{x: 0, y: 0}",
        "m_AnchorMax": "{x: 1, y: 1}",
        "m_AnchoredPosition": "{x: 0, y: 0}",
        "m_SizeDelta": "{x: 0, y: 0}",
        "m_Pivot": "{x: 0.5, y: 0.5}"
      },
      "174385815": {
        "m_RaycastTarget": "0",
        "m_Sprite": "guid:603034d6ab9458f2d123c2ef701adef7",
        "m_Type": "0",
        "m_PreserveAspect": "0"
      },
      "325485766": {
        "m_Father": "{fileID: 214816618}",
        "m_AnchorMin": "{x: 0, y: 0}",
        "m_AnchorMax": "{x: 1, y: 1}",
        "m_AnchoredPosition": "{x: 0, y: 0}",
        "m_SizeDelta": "{x: 0, y: 0}",
        "m_Pivot": "{x: 0.5, y: 0.5}"
      },
      "1145754622": {
        "m_Father": "{fileID: 325485766}",
        "m_AnchorMin": "{x: 0, y: 0}",
        "m_AnchorMax": "{x: 0.65, y: 1}",
        "m_AnchoredPosition": "{x: 0, y: 0}",
        "m_SizeDelta": "{x: 0, y: 0}",
        "m_Pivot": "{x: 0.5, y: 0.5}"
      },
      "1145754623": {
        "m_RaycastTarget": "0",
        "m_Type": "1",
        "m_PreserveAspect": "0"
      },
      "811941851": {
        "m_IsActive": "0"
      },
      "1427324114": {
        "profileCanvasGroup": "{fileID: 333017795}"
      },
      "1427324116": {
        "showProfileInLobby": "{fileID: 1427324114}",
        "showPowerUpsInLobby": "{fileID: 7700000302}",
        "slider": "{fileID: 214816619}",
        "timeToStart": "5",
        "sceneToLoad": "5"
      },
      "333017795": {
        "m_Alpha": "1"
      },
      "2084200001": {
        "m_IsActive": "1",
        "m_Layer": "5",
        "m_Name": "TitlePlate"
      },
      "2084200002": {
        "m_Father": "{fileID: 2128185474}",
        "m_AnchorMin": "{x: 0.5, y: 0.5}",
        "m_AnchorMax": "{x: 0.5, y: 0.5}",
        "m_AnchoredPosition": "{x: 0, y: 342}",
        "m_SizeDelta": "{x: 840, y: 150}",
        "m_Pivot": "{x: 0.5, y: 0.5}"
      },
      "2084200004": {
        "m_RaycastTarget": "0",
        "m_Sprite": "guid:b4dde94e0a557f45736e88cd1f63d5b6",
        "m_Type": "0",
        "m_PreserveAspect": "1",
        "m_Color": "{r: 1, g: 1, b: 1, a: 1}"
      },
      "2084200011": {
        "m_IsActive": "1",
        "m_Layer": "5",
        "m_Name": "RowHalo"
      },
      "2084200012": {
        "m_Father": "{fileID: 2128185474}",
        "m_AnchorMin": "{x: 0.5, y: 0.5}",
        "m_AnchorMax": "{x: 0.5, y: 0.5}",
        "m_AnchoredPosition": "{x: 0, y: 0}",
        "m_SizeDelta": "{x: 1500, y: 520}",
        "m_Pivot": "{x: 0.5, y: 0.5}"
      },
      "2084200014": {
        "m_RaycastTarget": "0",
        "m_Sprite": "guid:6cf8cc1b5935f79426dcd53df7bf967b",
        "m_Type": "0",
        "m_PreserveAspect": "1",
        "m_Color": "{r: 1, g: 1, b: 1, a: 1}"
      },
      "2084200021": {
        "m_IsActive": "1",
        "m_Layer": "5",
        "m_Name": "VsBurst"
      },
      "2084200022": {
        "m_Father": "{fileID: 333017794}",
        "m_AnchorMin": "{x: 0.5, y: 0.5}",
        "m_AnchorMax": "{x: 0.5, y: 0.5}",
        "m_AnchoredPosition": "{x: 0, y: 0}",
        "m_SizeDelta": "{x: 190, y: 190}",
        "m_Pivot": "{x: 0.5, y: 0.5}"
      },
      "2084200024": {
        "m_RaycastTarget": "0",
        "m_Sprite": "guid:e8b01dba783366f91dd62d8614e2028f",
        "m_Type": "0",
        "m_PreserveAspect": "1",
        "m_Color": "{r: 1, g: 1, b: 1, a: 1}"
      },
      "2084200031": {
        "m_IsActive": "1",
        "m_Layer": "5",
        "m_Name": "ReadyPill"
      },
      "2084200032": {
        "m_Father": "{fileID: 2128185474}",
        "m_AnchorMin": "{x: 0.5, y: 0.5}",
        "m_AnchorMax": "{x: 0.5, y: 0.5}",
        "m_AnchoredPosition": "{x: 0, y: -386}",
        "m_SizeDelta": "{x: 340, y: 80}",
        "m_Pivot": "{x: 0.5, y: 0.5}"
      },
      "2084200034": {
        "m_RaycastTarget": "0",
        "m_Sprite": "guid:9481a686cb9a1583970645b6e29e3908",
        "m_Type": "0",
        "m_PreserveAspect": "1",
        "m_Color": "{r: 1, g: 1, b: 1, a: 1}"
      }
    },
    "sprite_fields": {
      "1145754623": {
        "m_Sprite": "ui_lobby_countdown_fill_01"
      }
    },
    "canvases": [
      {
        "go": 1077409266,
        "order": 1,
        "camera": 1031605171,
        "plane": 100,
        "scaler": [
          1900,
          900,
          0
        ]
      }
    ],
    "tap_sfx_markers": [],
    "inactive_gos": []
  },
  "capture": {
    "fresh_dir": "Temp/screen-captures/lobby",
    "baseline_dir": "Docs/art/verify/lobby/capture",
    "sizes": [
      "1900x900",
      "1600x900",
      "1950x900"
    ],
    "states": [
      {
        "id": "lobby_profile",
        "show": [
          1077409266,
          333017793
        ],
        "hide": []
      },
      {
        "id": "lobby_countdown",
        "show": [
          1077409266
        ],
        "hide": [
          333017793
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
        "state": "lobby_profile",
        "rect": [
          -520,
          -400,
          30,
          16
        ],
        "rgb": [
          [
            24,
            54
          ],
          [
            0,
            24
          ],
          [
            24,
            56
          ]
        ],
        "min_fraction": 0.9,
        "why": "backdrop ground L | backdrop ground plum abajo-izq (compuesta 38,9,39)"
      },
      {
        "state": "lobby_profile",
        "rect": [
          520,
          -400,
          30,
          16
        ],
        "rgb": [
          [
            24,
            64
          ],
          [
            0,
            28
          ],
          [
            24,
            56
          ]
        ],
        "min_fraction": 0.8,
        "why": "backdrop ground R | backdrop ground abajo-der (compuesta 38,9,38; 0.91)"
      },
      {
        "state": "lobby_profile",
        "rect": [
          850,
          380,
          30,
          20
        ],
        "rgb": [
          [
            200,
            255
          ],
          [
            60,
            135
          ],
          [
            0,
            40
          ]
        ],
        "min_fraction": 0.9,
        "why": "backdrop esquina sup-der naranja | backdrop esquina naranja (compuesta 230,96,12)"
      },
      {
        "state": "lobby_profile",
        "rect": [
          0,
          342,
          30,
          12
        ],
        "rgb": [
          [
            36,
            66
          ],
          [
            20,
            46
          ],
          [
            32,
            62
          ]
        ],
        "min_fraction": 0.9,
        "why": "placa titulo cuerpo plano central | placa titulo cuerpo plano central (compuesta 51,32,48)"
      },
      {
        "state": "lobby_profile",
        "rect": [
          -403,
          282,
          8,
          6
        ],
        "rgb": [
          [
            190,
            255
          ],
          [
            5,
            45
          ],
          [
            60,
            115
          ]
        ],
        "min_fraction": 0.9,
        "why": "placa acento magenta esquina baja izq | placa acento magenta esquina baja izq (baseline 217,20,86; 1.00)"
      },
      {
        "state": "lobby_profile",
        "rect": [
          403,
          282,
          8,
          6
        ],
        "rgb": [
          [
            0,
            40
          ],
          [
            140,
            195
          ],
          [
            145,
            200
          ]
        ],
        "min_fraction": 0.9,
        "why": "placa acento teal esquina baja der | placa acento teal esquina baja der (baseline 9,170,176; 0.98-1.00)"
      },
      {
        "state": "lobby_profile",
        "rect": [
          0,
          230,
          24,
          8
        ],
        "rgb": [
          [
            0,
            60
          ],
          [
            105,
            185
          ],
          [
            120,
            195
          ]
        ],
        "min_fraction": 0.4,
        "why": "halo arco teal punteado, columna central | halo arco teal punteado en la columna central (baseline 0.47-0.60; visible en ambos estados)"
      },
      {
        "state": "lobby_profile",
        "rect": [
          220,
          -300,
          24,
          12
        ],
        "rgb": [
          [
            22,
            48
          ],
          [
            8,
            28
          ],
          [
            18,
            42
          ]
        ],
        "min_fraction": 0.9,
        "why": "rail track oscuro | rail countdown cuerpo oscuro (compuesta 35,17,30)"
      },
      {
        "state": "lobby_profile",
        "rect": [
          -150,
          -300,
          24,
          12
        ],
        "rgb": [
          [
            20,
            150
          ],
          [
            160,
            215
          ],
          [
            165,
            215
          ]
        ],
        "min_fraction": 0.9,
        "why": "fill teal (valor 0.65 authored) | fill teal countdown (baseline 44,184,188; 1.00)"
      },
      {
        "state": "lobby_profile",
        "rect": [
          -110,
          -386,
          24,
          12
        ],
        "rgb": [
          [
            215,
            255
          ],
          [
            95,
            150
          ],
          [
            0,
            45
          ]
        ],
        "min_fraction": 0.9,
        "why": "ready pill cuerpo naranja | ready pill cuerpo naranja (compuesta 241,122,17)"
      },
      {
        "state": "lobby_profile",
        "rect": [
          0,
          -386,
          40,
          10
        ],
        "rgb": [
          [
            230,
            255
          ],
          [
            210,
            245
          ],
          [
            190,
            230
          ]
        ],
        "min_fraction": 0.9,
        "why": "ready pill barra bone | ready pill barra placeholder bone (compuesta 251,230,211)"
      },
      {
        "state": "lobby_countdown",
        "rect": [
          -520,
          -400,
          30,
          16
        ],
        "rgb": [
          [
            24,
            54
          ],
          [
            0,
            24
          ],
          [
            24,
            56
          ]
        ],
        "min_fraction": 0.9,
        "why": "backdrop ground L | backdrop ground plum abajo-izq (compuesta 38,9,39)"
      },
      {
        "state": "lobby_countdown",
        "rect": [
          520,
          -400,
          30,
          16
        ],
        "rgb": [
          [
            24,
            64
          ],
          [
            0,
            28
          ],
          [
            24,
            56
          ]
        ],
        "min_fraction": 0.8,
        "why": "backdrop ground R | backdrop ground abajo-der (compuesta 38,9,38; 0.91)"
      },
      {
        "state": "lobby_countdown",
        "rect": [
          850,
          380,
          30,
          20
        ],
        "rgb": [
          [
            200,
            255
          ],
          [
            60,
            135
          ],
          [
            0,
            40
          ]
        ],
        "min_fraction": 0.9,
        "why": "backdrop esquina sup-der naranja | backdrop esquina naranja (compuesta 230,96,12)"
      },
      {
        "state": "lobby_countdown",
        "rect": [
          0,
          342,
          30,
          12
        ],
        "rgb": [
          [
            36,
            66
          ],
          [
            20,
            46
          ],
          [
            32,
            62
          ]
        ],
        "min_fraction": 0.9,
        "why": "placa titulo cuerpo plano central | placa titulo cuerpo plano central (compuesta 51,32,48)"
      },
      {
        "state": "lobby_countdown",
        "rect": [
          -403,
          282,
          8,
          6
        ],
        "rgb": [
          [
            190,
            255
          ],
          [
            5,
            45
          ],
          [
            60,
            115
          ]
        ],
        "min_fraction": 0.9,
        "why": "placa acento magenta esquina baja izq | placa acento magenta esquina baja izq (baseline 217,20,86; 1.00)"
      },
      {
        "state": "lobby_countdown",
        "rect": [
          403,
          282,
          8,
          6
        ],
        "rgb": [
          [
            0,
            40
          ],
          [
            140,
            195
          ],
          [
            145,
            200
          ]
        ],
        "min_fraction": 0.9,
        "why": "placa acento teal esquina baja der | placa acento teal esquina baja der (baseline 9,170,176; 0.98-1.00)"
      },
      {
        "state": "lobby_countdown",
        "rect": [
          0,
          230,
          24,
          8
        ],
        "rgb": [
          [
            0,
            60
          ],
          [
            105,
            185
          ],
          [
            120,
            195
          ]
        ],
        "min_fraction": 0.4,
        "why": "halo arco teal punteado, columna central | halo arco teal punteado en la columna central (baseline 0.47-0.60; visible en ambos estados)"
      },
      {
        "state": "lobby_countdown",
        "rect": [
          220,
          -300,
          24,
          12
        ],
        "rgb": [
          [
            22,
            48
          ],
          [
            8,
            28
          ],
          [
            18,
            42
          ]
        ],
        "min_fraction": 0.9,
        "why": "rail track oscuro | rail countdown cuerpo oscuro (compuesta 35,17,30)"
      },
      {
        "state": "lobby_countdown",
        "rect": [
          -150,
          -300,
          24,
          12
        ],
        "rgb": [
          [
            20,
            150
          ],
          [
            160,
            215
          ],
          [
            165,
            215
          ]
        ],
        "min_fraction": 0.9,
        "why": "fill teal (valor 0.65 authored) | fill teal countdown (baseline 44,184,188; 1.00)"
      },
      {
        "state": "lobby_countdown",
        "rect": [
          -110,
          -386,
          24,
          12
        ],
        "rgb": [
          [
            215,
            255
          ],
          [
            95,
            150
          ],
          [
            0,
            45
          ]
        ],
        "min_fraction": 0.9,
        "why": "ready pill cuerpo naranja | ready pill cuerpo naranja (compuesta 241,122,17)"
      },
      {
        "state": "lobby_countdown",
        "rect": [
          0,
          -386,
          40,
          10
        ],
        "rgb": [
          [
            230,
            255
          ],
          [
            210,
            245
          ],
          [
            190,
            230
          ]
        ],
        "min_fraction": 0.9,
        "why": "ready pill barra bone | ready pill barra placeholder bone (compuesta 251,230,211)"
      },
      {
        "state": "lobby_profile",
        "rect": [
          -714,
          100,
          8,
          16
        ],
        "rgb": [
          [
            200,
            255
          ],
          [
            90,
            150
          ],
          [
            0,
            45
          ]
        ],
        "min_fraction": 0.65,
        "why": "card rim izq naranja | player card izq rim naranja (compuesta 244,118,21; 0.78)"
      },
      {
        "state": "lobby_profile",
        "rect": [
          714,
          100,
          8,
          16
        ],
        "rgb": [
          [
            0,
            45
          ],
          [
            140,
            195
          ],
          [
            145,
            200
          ]
        ],
        "min_fraction": 0.65,
        "why": "card rim der teal | player card der rim teal (compuesta 9,169,176; 0.78)"
      },
      {
        "state": "lobby_profile",
        "rect": [
          -520,
          191,
          16,
          8
        ],
        "rgb": [
          [
            200,
            255
          ],
          [
            90,
            150
          ],
          [
            0,
            50
          ]
        ],
        "min_fraction": 0.8,
        "why": "avatar ring izq naranja | avatar izq aro naranja (compuesta 244,118,21; 0.93)"
      },
      {
        "state": "lobby_profile",
        "rect": [
          520,
          191,
          16,
          8
        ],
        "rgb": [
          [
            0,
            45
          ],
          [
            140,
            200
          ],
          [
            145,
            205
          ]
        ],
        "min_fraction": 0.8,
        "why": "avatar ring der teal | avatar der aro teal (compuesta 9,169,176; 0.95)"
      },
      {
        "state": "lobby_profile",
        "rect": [
          0,
          88,
          10,
          8
        ],
        "rgb": [
          [
            200,
            255
          ],
          [
            90,
            160
          ],
          [
            0,
            60
          ]
        ],
        "min_fraction": 0.55,
        "why": "VS borde naranja punta superior | VS burst borde naranja punta superior (compuesta 239,123,16; 0.70)"
      }
    ]
  }
}
```
