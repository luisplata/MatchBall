# Contrato de pantalla: Lobby (Screen Kit v1.4, vertical PvE)

Pantalla **Lobby / sala previa** (`Assets/Scenes/Lobby.unity`, buildIndex 4) del flujo **PvE
single-player** (`MainMenu` -> `Matching` -> `Lobby` -> `Game`). El change `lobby` (3f51c3f) la
compuso **horizontal** bajo la regla PvP del 2026-12-15; la aclaracion del cliente 2026-12-20
reserva el horizontal para PvP: Lobby es PvE-only y este change **lobby-pve** rehace la pantalla
en **VERTICAL** segun el concepto aprobado `Docs/art/evidence/concepts/v13/lobby.jpg` (562x1000,
sha256 `76e2a6f838421bd5603cdfb79a4f5996a2875f669e2aff6d31b641177d486a78`), que es la referencia
contractual (`reference.wave = "v13"`). El contrato es este documento: prosa para humanos + un
unico bloque cercado json (abajo) que `build_screen.py` consume y que `check_screen.py` valida
(kit **v1.4** sin cambios: probes en espacio de canvas derivados de
`invariants.canvases[0].scaler = [900, 1900, 0]`, `s = W/900 = 1.000` en los 3 tamanos). El
formato y las reglas viven en `Docs/art/pipeline-ui-screens-v1.md`.

## Que cubre

- **Mismo juego de 147 docs** (0 altas, 0 bajas; el set es el del change `lobby`): 4 GOs nuevos
  del restyle horizontal (`2084200001-004` TitlePlate, `2084200011-014` RowHalo,
  `2084200021-024` VsBurst, `2084200031-034` ReadyPill) + el `AspectRatioFitter` `2084200051`
  en `BG`; se editan ~35 docs de valores (escaler, LetterBoxer, layout, TMPs, Slider, piezas,
  instancia del prefab). `preserve_docs` enumera los **145** docs con owner propio (147 menos
  los 2 stripped `7700000301`/`7700000302`, sin GameObject propio; siguen protegidos por
  `expected_fields` y la instancia `7700000300`, que si esta en `preserve_docs`).
- **11 piezas** en `Assets/Art/UI/Lobby/` (mismos ids/GUIDs que la etapa horizontal; px y
  rasters nuevos): 1 backdrop Layer **1080x1920** (**6.8 CU** reales, 1 corrida de 4 variantes,
  cap 24) + 10 SVG rasterizados @2x con Chrome headless (**0 CU**): title_plate 840x150,
  row_halo 820x1100, player_card_left/right 336x520, avatar_left/right 224x224, vs 190x190,
  countdown_rail 560x56, countdown_fill 560x56 (sliced 28/0/28/0) y ready_pill 480x104.
- **10 nodos + 1 `sprite_fields`**: Backdrop, TitlePlate, RowHalo, PlayerCardLeft,
  PlayerCardRight, AvatarLeft, AvatarRight, VsBurst, CountdownRail y ReadyPill; el fill del
  countdown (`1145754623`, Image **m_Type 1 sliced**) se declara en `invariants.sprite_fields`
  porque `WIRE-TYPE` del kit exige `m_Type 0` en nodos (ver Desviaciones). Igual cuenta como
  pieza referenciada.
- **Split del selector PvE** (AD-13/AD-14): la instancia embebida `7700000300` apunta a la
  **nueva variante vertical** `Assets/Prefabs/PowerUp/PowerUpsSelectorPanelPortrait.prefab`
  (guids reemplazados en `m_SourcePrefab`, `m_Modifications` target y stripped docs, 4 puntos).
  `PowerUpsSelectorPanel.prefab` (horizontal), `PowerUpSelector.prefab` y `PvPPowerUps.unity`
  quedan **byte-identicos** (powerups PASS byte-identico). La instancia conserva su unico
  override `{2128185475 m_Enabled 0}` (velo dim off). Sus internos (`targetPrefabId != 0`) no
  son docs de escena: no se declaran nodos dentro del prefab y su interior no se dibuja en
  edit-mode (CanvasGroup alpha 0 + tiles runtime; cubierto por invariantes del prefab + smoke).
- **0 cambios de C# runtime y 0 archivos del kit** (v1.4 en main; `selftest_screen_kit.py`
  43/43): el lock de orientacion del dispositivo sigue siendo una **limitacion manual
  documentada**. `LobbyRules` (1427324116), `ShowProfileInLobby` (1427324114),
  `ShowPowerUpsInLobby` (7700000302) y sus campos serializados quedan intactos (flujo 5 s
  perfiles -> 5 s selector/countdown con `slider.value = delta/5` -> splash -> Game).
- **Retiro v1**: NINGUN sprite v1 pierde su ultimo consumidor. `BG.jpeg`, `GameTitle`,
  `BGProfile`, `PlayerAvatar`, `NpcAvatar` quedan en `forbidden_guids_in_scene`; ORPHAN queda en
  **23**; `provenance-v1.csv`, `placeholders-v1.csv` y `captures-v1.md` sin filas de lobby.
- **Captura**: 2 estados (`lobby_profile`, `lobby_countdown`) x 3 tamanos verticales
  (`900x1900`, `900x1600`, `900x1950`) = **6 baselines** en `Docs/art/verify/lobby/capture/`.
  En edit-mode el prefab instanciado tiene CanvasGroup alpha 0 serializado + 0 tiles: el interior
  del selector **no se dibuja** (declarado); las baselines cubren backdrop, placa + logo, halo,
  cards/avatares/nombres/VS (solo profile), rail + fill (0.65 authored) y ready pill.
- **Supersede**: se sobrescriben contrato, `lobby.build.json`, 10 SVG `src/`, 11 approved, 11
  PNG/meta `Assets/Art/UI/Lobby/`, 11 filas de `deliveries-ui-v1.csv` (upsert, fecha
  2026-12-20), las 6 baselines horizontales (se borran y reemplazan por 6 verticales), 3 smoke y
  `README.md`. Waves **v42** (concepto horizontal), **v43** (produccion horizontal) y
  **v44-verify** (capturas horizontales) se preservan como **historia**. Waves nuevas: **v48**
  produccion vertical y **v49-verify** capturas verticales (`Docs/art/evidence/concepts/`),
  con `?v=48`/`?v=49` en `concepts/index.html`.
- Aprobacion: `maintainer (auto-delegated)`, **2026-12-20**, `state = approved` por pieza.

## Reparto escena vs prefab (y por que)

| Capa | Que vive ahi | Por que |
|---|---|---|
| Escena `Lobby.unity` | backdrop Layer + AspectRatioFitter, `Title` (logo `GameTitle`) + `TitlePlate`, `RowHalo`, `ShowProfile` (cards 336x520, avatares plasma 224x224, TMPs "Player"/"NPC", `VsBurst` + TMP "Vs"), `Slider` (rail + fill + Handle off), `ReadyPill` | GOs de escena direccionables por `show/hide` del kit y declarables como `nodes`; capturables con `camera.Render()` (ScreenSpaceCamera) |
| Prefab `PowerUpsSelectorPanelPortrait.prefab` | TMP titulo "Elegi tus power-ups" (32pt bone-light) debajo de la placa, bloque 2x2 de tiles runtime 240x330, pills Listo/Volver inactivas | variante vertical propia de Lobby (PvE); el horizontal `PowerUpsSelectorPanel.prefab` sigue siendo el de PvP (`PvPPowerUps.unity`) sin cambios. Sus internos no son docs de escena ni capturables en edit-mode |

## Piezas (11) y GUIDs

GUID = md5 `darkvoid.screenkit/v1:lobby:<piece_id>` en 8-4-4-4-12 (YAML en hex sin guiones),
verificado libre en `Assets/**/*.meta`. Outputs `Assets/Art/UI/Lobby/<id>.png`; sprite
`{mode 1, ppu 100, max_tex 2048, pivot [0.5,0.5], border [0,0,0,0]}` (fill: border
`[28,0,28,0]`); build `{op fit, fit cover, resample lanczos, to px}`.

| Pieza | px entrega | Fuente / @2x | GUID | sha256 approved | review_url |
|---|---|---|---|---|---|
| `ui_lobby_backdrop_01` | 1080x1920 opaco | Layer candidato B `7cd89572-ccba-4337-a356-e6b020e02fbb` (copia byte a byte) | `3b0c25f8-0b65-3cee-8a08-e6881df6749d` | `f2194a9d290eddaab751c90515eddd23067785dff0ac4eea478d0979eb45f1d2` | `https://luisplata.github.io/MatchBall/v48/lobby_backdrop_preview.png` |
| `ui_lobby_title_plate_01` | 840x150 cutout | `Docs/art/ui/lobby/src/ui_lobby_title_plate_01.svg`, @2x `1680x300` | `b4dde94e-0a55-7f45-736e-88cd1f63d5b6` | `6cf7ba8831f37cdf15b360e2179444b75180cfc69348ac80367fa51baaf63796` | `https://luisplata.github.io/MatchBall/v48/lobby_title_plate_preview_2x.png` |
| `ui_lobby_row_halo_01` | 820x1100 cutout | `ui_lobby_row_halo_01.svg`, @2x `1640x2200` | `6cf8cc1b-5935-f794-26dc-d53df7bf967b` | `058c63f2fcf4a579c02f9a2e4a696e8ac7715f9573ed17beedb83b3352543231` | `https://luisplata.github.io/MatchBall/v48/lobby_row_halo_preview_2x.png` |
| `ui_lobby_player_card_left_01` | 336x520 cutout | `ui_lobby_player_card_left_01.svg`, @2x `672x1040` | `50369489-4991-134b-87e9-b7c9df26f852` | `10a56c5fb2ed0c2967b5be9b05095059f2abb320379e4a996687004c7bdafa6e` | `https://luisplata.github.io/MatchBall/v48/lobby_player_card_left_preview_2x.png` |
| `ui_lobby_player_card_right_01` | 336x520 cutout | `ui_lobby_player_card_right_01.svg`, @2x `672x1040` | `f9e68dce-4c92-a1fb-fafc-fd88fba4ca72` | `8b22bd06b815ba3adbd6503d392fc9fd0c0eacbba03a1b060ecbd99ab3d78e76` | `https://luisplata.github.io/MatchBall/v48/lobby_player_card_right_preview_2x.png` |
| `ui_lobby_avatar_left_01` | 224x224 cutout | `ui_lobby_avatar_left_01.svg`, @2x `448x448` | `630bd97d-7fe6-a1ab-f6cc-fb7108d2793c` | `45b067fc6914315653d10379f6d444c0901ea05296b2f2fd68dbe6ee3f96b2ac` | `https://luisplata.github.io/MatchBall/v48/lobby_avatar_left_preview_2x.png` |
| `ui_lobby_avatar_right_01` | 224x224 cutout | `ui_lobby_avatar_right_01.svg`, @2x `448x448` | `4f0d6e55-cd59-1b1d-4460-3b781c6a8cda` | `d65e9270df77d45bcac39c951f73afa0d5892b15a9040abbc19094087a5f9e23` | `https://luisplata.github.io/MatchBall/v48/lobby_avatar_right_preview_2x.png` |
| `ui_lobby_vs_01` | 190x190 cutout | `ui_lobby_vs_01.svg`, @2x `380x380` | `e8b01dba-7833-66f9-1dd6-2d8614e2028f` | `35697db814d535a134d342b7b57557a4ba43c00adfe3df4cc900d635b64cc62b` | `https://luisplata.github.io/MatchBall/v48/lobby_vs_preview_2x.png` |
| `ui_lobby_countdown_rail_01` | 560x56 cutout | `ui_lobby_countdown_rail_01.svg`, @2x `1120x112` | `603034d6-ab94-58f2-d123-c2ef701adef7` | `efd0dfdbcc46f28b56f22eda47ff675ec83909e2f471de32a18c8dbf0620b021` | `https://luisplata.github.io/MatchBall/v48/lobby_countdown_rail_preview_2x.png` |
| `ui_lobby_countdown_fill_01` | 560x56 cutout | `ui_lobby_countdown_fill_01.svg`, @2x `1120x112` | `ae708809-7d26-7b64-4f9c-82eab272c745` | `b5d018db80ba5eb8a96417123d16e7bd41c2c0e3f072d325fd196ea05225964e` | `https://luisplata.github.io/MatchBall/v48/lobby_countdown_fill_preview_2x.png` |
| `ui_lobby_ready_pill_01` | 480x104 cutout | `ui_lobby_ready_pill_01.svg`, @2x `960x208` | `9481a686-cb9a-1583-9706-45b6e29e3908` | `fe242f5e28ab1aeab3c32f1c613ce0e62854a940033fa5c1d490965325998dae` | `https://luisplata.github.io/MatchBall/v48/lobby_ready_pill_preview_2x.png` |

- **Backdrop Layer** (`ui_lobby_backdrop_01`): 1 corrida `run_model` (workspace
  `f961d473-cc56-4193-aad7-e2a65c0d24f4`, reference set `9c9955ea-f521-4fe1-b43e-9f11f699709d`
  `matchballance-style-v1` LoRA sobre `flux`, modality image, **1080x1920**, batch_size 4,
  session `9789710e-1da9-4c7f-b224-9688b9cb094f`, inference
  `936234d6-7a36-4c75-89f5-8c15d5883037`, estimado 6.8 CU, costo real **6.8 CU**; balance del
  workspace **279.03363 -> 272.23363 CU**, cap 24; sin `parameters_adjusted`, LoRA aplicado;
  0 guidance files). Prompt exacto:

  > Vertical 9:16 mobile game PvE lobby screen background, MatchBallance style. Deep plum and
  > ink ground (#1A0A0F, #251720, #382739, #462D4B). Neon liquid swirls, swirl line-art and
  > splats concentrated along the left and right edges and in the four corners: hot magenta
  > (#D91456, #EC0E4D), tangerine orange (#F47615, #F17B10), teal (#09A9B0, #6FC8C7),
  > plum-violet blobs, sparkles and specks. Keep the central vertical band (middle 70% width
  > across the full height) dark and free for chrome. No character, no text, no letters, no
  > logo, no UI, no cards, no orbs, no rings, no avatars, no VS burst, no pill, no buttons, no
  > frame, no border.

  Candidatos (1080x1920 RGB; metricas Pillow sobre la ventana visible 900x1600: columna
  central = 70% de ancho x 50% de alto centrada, blob = `(max-min)/max > 0.45` con max > 90;
  bordes = tiras laterales 16% izq/der; esquinas = 4 cajas 30% x 18%; contraste = std de
  luminancia; selector = caja 620x760 centrada; rail = caja 560x60 en (0,-580); centro =
  banda x 300..600 full alto): **A** `27e37ff5-a84b-4062-a507-b55c2ebbad7d` columna
  (30.1,7.8,28.1) blob 0.037, bordes 0.438, esquinas TL/TR/BL/BR 0.317/0.631/0.637/0.565,
  contraste 29.3, centro 1.4% pero selector 3.0% y rail 0.1%; **B**
  `7cd89572-ccba-4337-a356-e6b020e02fbb` columna (36.6,8.4,37.3) blob 0.015, bordes 0.438,
  esquinas 0.527/0.539/0.609/0.795, contraste 29.6, centro 0.2%, selector 1.5%, cards
  6.2/4.5%, rail 6.5% (ground 35,12,40); **C** `f9055797-ef51-4599-9a7d-b09ebd8adeb9` columna
  (47.4,14.4,46.9) blob 0.029 con glow violeta en el centro (centro 0.7%, selector 2.7%),
  bordes 0.482, esquinas 0.545/0.530/0.319/0.572 (BL floja 0.319); **D**
  `6ace079c-ba8d-46fd-a7dd-e25e826dbb2b` columna (20.8,7.0,21.6) blob 0.012 pero glow
  magenta/violeta en el centro (centro 3.5%, rail 20.6%, pill 25.4%) y esquinas
  0.521/0.671/0.565/0.774. **Elegido B**: la banda central vertical mas limpia (centro 0.2%,
  selector 1.5%), las 4 esquinas saturadas y parejas (0.527..0.795), bordes 0.438 con las 3
  familias de color, contraste 29.6 y rail/ground oscuro; MAD de B contra A/C/D = 26.4 / 27.0
  / 30.9. Copia byte a byte en `Docs/art/ui/lobby/approved/ui_lobby_backdrop_01.png` (PNG RGB
  1080x1920; sha256 `f2194a9d290eddaab751c90515eddd23067785dff0ac4eea478d0979eb45f1d2`). Los
  4 candidatos viven en `Docs/art/evidence/concepts/v48/` (`bg_candidate_<a..d>_<8hex>.png`).
- **SVG** (sin `<text>` ni `<image>`; paths/circles/ellipses/gradients; paleta ink `#1A0A0F`,
  plum `#3A2334/#382739/#2D1A2B`, magenta `#D91456`, naranja `#F47615/#F17B10`, teal
  `#09A9B0/#6FC8C7`, bone `#FBE6D3/#D6C6AB`):
  - `ui_lobby_title_plate_01` (840x150): placa rx 40, contorno ink w 6, cuerpo gradiente
    `#3A2334 -> #32202F -> #2D1A2B`, gloss bone .06, rim interno `#53324A` w 2; acentos neon
    bajos: magenta `#D91456` (rect x 8..66, y 127..139) izq y teal `#09A9B0` (x 774..830) der
    con mini-gloss; specks. Zonas planas: logo px 25..215 y TMP titulo px 230..770.
  - `ui_lobby_row_halo_01` (820x1100, centro 410,550): glow radial magenta .07; elipses
    punteadas concentricas teal `#09A9B0` rx 330 ry 520 w 6 (.85, top y 30 en la columna
    central), magenta `#D91456` rx 300 ry 472 w 5 (.75), bone `#FBE6D3` rx 266 ry 414 w 3
    (.5), teal rx 232 ry 356 w 4 (.6), magenta rx 198 ry 298 w 3 (.4); corchetes laterales
    (magenta izq x 40..86 / teal der x 734..780, w 9/3) + dots y destellos; centro transparente.
  - `ui_lobby_player_card_left_01` / `_right_01` (336x520, radio capsula 58): contorno ink w 7,
    seccion superior plum `#382739 -> #32202F -> #2D1A2B` (y 4..~266) con zona oscura
    `#2E1B2E` 236x236 rx 58 centrada en el avatar (SVG 50..286, 32..268); rim grueso w 10
    (naranja `#F47615` izq / teal `#09A9B0` der) con gloss bone; panel inferior bone
    `#FBE6D3 -> #EAD6BE` (x 22..314, y 266..502, rx 44) con domo curvo (arco `#D6C6AB` .55) y
    zona plana para el nombre; transparente fuera.
  - `ui_lobby_avatar_left_01` / `_right_01` (224x224, centro 112): disco ink r 110; aro w 20 r
    98 (naranja izq / teal der); disco plasma r 96 radial (izq magenta/teal/plum/ink; der
    naranja/magenta/plum/ink) con swirl abstracto (bone, magenta/naranja, teal/magenta, blob
    bone) y gloss en el aro; transparente fuera.
  - `ui_lobby_vs_01` (190x190): burst 8 puntas ink centro (95,95) r outer 92 / inner 44, borde
    naranja `#F17B10` w 5; burst interno `#2E1220`; nucleo radial naranja->magenta r 38
    (.88); 2 slashes cruzados bone w 9; **sin letras** (el TMP "Vs" va encima).
  - `ui_lobby_countdown_rail_01` (560x56): pill rx 25, cuerpo `#1A0A0F -> #2D182D`, rim teal
    w 4, sombra interna ink .55, gloss bone .06; transparente fuera.
  - `ui_lobby_countdown_fill_01` (560x56): pill rx 26, gradiente vertical teal `#09A9B0` ->
    `#2BB8BD` -> mint `#6FC8C7`, gloss bone .35 arriba, contorno ink .35; **sliced border
    28/0/28/0**; transparente fuera.
  - `ui_lobby_ready_pill_01` (480x104): sombra ink + cuerpo glossy naranja `#F47615` ->
    `#F17B10` -> `#D9640E` rx 44 con contorno ink w 5; gloss bone .4 arriba, sombra ink .18
    abajo; barra placeholder bone `#FBE6D3` 240x28 rx 14 centrada en (240,52) con highlight
    blanco .55; sin texto.
  - Rasters con Google Chrome 159.0.8154.112 headless --screenshot
    (--default-background-color=00000000, --force-device-scale-factor=1) (wrapper HTML en
    `Temp/lobby-pve/raster/` con `<img>` a tamano exacto): RGBA8, tamano exacto @2x, 4 esquinas
    alpha 0. Cobertura opaque (alpha 255): title_plate 97.1%, row_halo 0.1% (alpha max 255,
    alpha>0 30.3%), player_card_left/right 97.6%, avatar_left/right 75.3%, vs 39.6%,
    countdown_rail 94.0%, countdown_fill 90.2%, ready_pill 89.5%; bbox no vacio 98.4% / 86.9%
    / 99.5% / 99.5% / 96.5% / 96.5% / 99.0% / 96.1% / 96.1% / 93.4% (>= 20%). title_plate, vs,
    rail y fill conservan su geometria de 840x150 / 190x190 / 560x56 (mismos bytes @2x); el
    resto son fuentes verticales nuevas.

## Nodos (10 + 1 sprite_fields)

`component "Image"`, `field "m_Sprite"`, `file_id_ref 21300000`, `color [1,1,1,1]`,
`preserveAspect` 1 (0 en cards, rail y fill); sin `button` ni `label` (decorativo, raycast 0 via
`expected_fields`).

| Nodo | Pieza | GO | path | file_id (Image) | Rect (canvas) |
|---|---|---|---|---|---|
| N1 | `ui_lobby_backdrop_01` | `1715925113` | `Canvas/BG` | `1715925115` | full-stretch anchors `(0,0)-(1,1)`, pos `(0,0)`, sizeDelta `(0,0)`, pivot `.5` + `AspectRatioFitter` `2084200051` EnvelopeParent (mode 4) ratio `0.5625` |
| N2 | `ui_lobby_title_plate_01` | `2084200001` | `Canvas/Filter/TitlePlate` | `2084200004` | anchors `.5`, pos `(0,710)`, sizeDelta `(840,150)`, pivot `.5` |
| N3 | `ui_lobby_row_halo_01` | `2084200011` | `Canvas/Filter/RowHalo` | `2084200014` | anchors `.5`, pos `(0,70)`, sizeDelta `(820,1100)`, pivot `.5` |
| N4 | `ui_lobby_player_card_left_01` | `887745629` | `Canvas/Filter/ShowProfile/Scroll View/Viewport/Content/Profile` | `887745631` | anchors `(0,0)-(0,0)`, pos `(0,0)`, sizeDelta `(0,0)`, pivot `.5` (celda GridLayout 336x520 -> centro -194, 370) |
| N5 | `ui_lobby_player_card_right_01` | `977945357` | `Canvas/Filter/ShowProfile/Scroll View/Viewport/Content/Profile (1)` | `977945359` | anchors `(0,0)-(0,0)`, pos `(0,0)`, sizeDelta `(0,0)`, pivot `.5` (celda -> centro +194, 370) |
| N6 | `ui_lobby_avatar_left_01` | `1313802269` | `Canvas/Filter/ShowProfile/Scroll View/Viewport/Content/Profile/Image` | `1313802271` | anchors `.5`, pos `(0,110)`, sizeDelta `(224,224)`, pivot `.5` (card-local) |
| N7 | `ui_lobby_avatar_right_01` | `740925877` | `Canvas/Filter/ShowProfile/Scroll View/Viewport/Content/Profile (1)/Image` | `740925879` | anchors `.5`, pos `(0,110)`, sizeDelta `(224,224)`, pivot `.5` (card-local; conserva `m_LocalScale x=-1`) |
| N8 | `ui_lobby_vs_01` | `2084200021` | `Canvas/Filter/ShowProfile/VsBurst` | `2084200024` | anchors `.5`, pos `(0,320)`, sizeDelta `(190,190)`, pivot `.5` |
| N9 | `ui_lobby_countdown_rail_01` | `174385813` | `Canvas/Slider/Background` | `174385815` | full-stretch anchors `(0,0)-(1,1)`, pos `(0,0)`, sizeDelta `(0,0)`, pivot `.5` |
| N10 | `ui_lobby_ready_pill_01` | `2084200031` | `Canvas/Filter/ReadyPill` | `2084200034` | anchors `.5`, pos `(0,-690)`, sizeDelta `(480,104)`, pivot `.5` |
| SF1 | `ui_lobby_countdown_fill_01` | `1145754621` | `Canvas/Slider/Fill Area/Fill` | `1145754623` | `sprite_fields` (m_Type 1 sliced): anchors `(0,0)-(0.65,1)`, pos `(0,0)`, sizeDelta `(0,0)`, pivot `.5` (Fill Area full-stretch) |

Extremos del contenido: x `-420..420` (placa 840; halo `+-410`; cards `+-362`; pill `+-240`),
y `-742..785` (ready pill `-690-52`; rail `-580-28`; cards `370+-260`; VS `320+-95`; halo
`70+-550`; placa `710+-75`). Zona segura comun `900x1600` (x `+-450`, y `+-800`): margen minimo
30 horizontal, 58 abajo y 15 arriba. Canvas visible por tamano (match 0, `s = 1.000`):
900x1900, 900x1600, 900x1950. Backdrop EnvelopeParent 0.5625: 900x1900 -> rect 1068.75x1900
(recorte lateral 84.375/side); 900x1600 -> 900x1600 exacto; 900x1950 -> 1096.875x1950
(recorte 98.4/side).

## Geometria y jerarquia (P2)

- `CanvasScaler 1077409270`: `m_ReferenceResolution {x: 900, y: 1900}` (`m_MatchWidthOrHeight
  0`, `m_ScreenMatchMode 0`, `m_UiScaleMode 1` ya presentes). `LetterBoxer 1031605174`: `x 9`,
  `y 19` (`referenceMode 0`; width 960/height 540 sin uso).
- `BG` (`1715925113`): RT `1715925114` full-stretch (anchors `(0,0)-(1,1)`, pos `(0,0)`,
  sizeDelta `(0,0)`, pivot `.5`); Image `1715925115` sprite -> backdrop vertical, `m_RaycastTarget
  0`, `m_Type 0`, `m_PreserveAspect 1`; `AspectRatioFitter` `2084200051`: `m_AspectMode 4`
  (EnvelopeParent), `m_AspectRatio 0.5625` (= 1080/1920), `m_Enabled 1`, referenciado en
  `m_Component` de `1715925113`. `PlayableDirector 1077409268` solo hace Activation Track
  sobre `BG`.
- `Filter` (`2128185473`): RT `2128185474` full-stretch; `m_Children` back->front:
  `[2084200012 (RowHalo), 2084200002 (TitlePlate), 333017794 (ShowProfile), 7700000301 (prefab
  RT), 2084200032 (ReadyPill)]`; Image `2128185475` `m_Enabled 0` (velo dim off; backdrop
  opaco).
- `Title` (`1080928503`, hijo de `Canvas` RT `1077409272`, dibuja encima de `Filter`): RT
  `1080928504` anchors `.5/.5`, pos `(-300, 710)`, sizeDelta `(190, 38)`, pivot `.5`; Image
  `1080928505` conserva `GameTitle` (`da6c5630...`) con `m_RaycastTarget 0`,
  `m_PreserveAspect 1`; cae en la zona plana logo de la placa (local x -395..-205).
- `TitlePlate` (`2084200001`, hijo de `Filter`, antes de `ShowProfile`): RT `2084200002`
  anchors `.5`, pos `(0, 714)`, sizeDelta `(286, 156)`, pivot `.5` (placa con el logo cliente,
  y 636..792); Image `2084200004` pieza placa. El TMP titulo del prefab Portrait (540x90, 32pt
  en (0, 615)) queda debajo de la placa (ver `Docs/art/verify/lobby-titulo/`): ya no cae sobre
  el logo.
- `RowHalo` (`2084200011`, hijo de `Filter`, primero): RT `2084200012` anchors `.5`, pos
  `(0, 70)`, sizeDelta `(820, 1100)`, pivot `.5`; Image `2084200014` pieza halo. Activo en
  ambas fases (cubre zona cards y bloque selector).
- `ShowProfile` (`333017793`): RT `333017794` full-stretch; `m_Children` back->front:
  `[1121244001 (Scroll View), 2084200022 (VsBurst), 2108906709 (Text (TMP) Vs)]`; CanvasGroup
  `333017795` alpha 1 (runtime lo anima via `ShowProfileInLobby`).
- `Scroll View` (`1121244000`): RT `1121244001` -> anchors `.5/.5`, pos `(0, 370)`, sizeDelta
  `(780, 540)`, pivot `.5`; Image `1121244003` `m_Enabled 0`; ScrollRect `1121244002`
  intacto.
- `Viewport` (`2106955471`): RT `2106955472` full-stretch (correccion necesaria heredada del
  change lobby: la escena original lo tenia 0x0 y el Mask recortaba las cards); Mask
  `2106955473/74/75` y ScrollRect intactos.
- `Content` (`820838894`): RT `820838895` stretch al Viewport (anchors `(0,0)-(1,1)`, pos
  `(0,0.00012207031)`, size `0`, pivot `(0,1)`), sin cambio; `GridLayoutGroup 820838897` ->
  `m_StartAxis 0` (Horizontal), `m_ChildAlignment 4` (MiddleCenter), `m_Constraint 1`
  (FixedColumnCount), `m_ConstraintCount 2`, `m_CellSize 336x520`, `m_Spacing 52x0`, padding
  50 -> 2 celdas centradas en **x +-194, y 370** (cards x -362..-26 / +26..+362, y +110..+630).
  `ContentSizeFitter 820838896` sigue deshabilitado.
- Cards: Image `887745631` / `977945359` -> piezas `ui_lobby_player_card_left_01` /
  `_right_01`, `m_Type 0`, `m_PreserveAspect 0`, `m_RaycastTarget 0` (BGProfile `72ed9a9c...`
  y otros GUIDs v1 ausentes).
- Avatares: RT `1313802270` (`Profile/Image`) -> anchors `.5`, pos `(0,110)`, sizeDelta
  `(224,224)`; Image `1313802271` -> pieza `ui_lobby_avatar_left_01`, type 0, preserveAspect
  1, raycast 0. Avatar der: GO `740925877` / RT `740925878` -> anchors `.5`, pos `(0,110)`,
  sizeDelta `(224,224)` (conserva `m_LocalScale {x:-1,y:1,z:1}`); Image `740925879` -> pieza
  `ui_lobby_avatar_right_01`.
- Nombres: TMP `1619928936` ("Player") y `2019718525` ("NPC"): RT `1619928935` /
  `2019718524` anchors `.5`, pos `(0, -50)`, sizeDelta `(300, 64)`, pivot `.5`; `m_text`
  intacto, `m_fontSize 44` (`m_fontSizeBase 44`), `m_RaycastTarget 0`, `m_fontColor` plum
  oscuro `{r: 0.1764706, g: 0.1019608, b: 0.1686275, a: 1}` (rgba `4281014829`; contraste
  ~9:1 sobre el panel bone). S1c: los 3 TMP de la escena ("Player", "NPC", "Vs") pasan a la
  brand font **MatchBallance Display SDF** (`m_fontAsset` `{fileID: 11400000, guid:
  e8d387e46e6028b44be7d3f70cf99724, type: 2}`, `m_sharedMaterial` default de marca `{fileID:
  2606188074476775290, guid: e8d387e46e6028b44be7d3f70cf99724, type: 2}`, `m_fontStyle 0`);
  tamanos SIN retune (44/44/80): brand Regular iguala la altura de mayusculas de LiberationSans
  Regular y suma ~2-6% de avance; los 3 entran en sus RTs (`Docs/art/verify/lobby/README.md`,
  Re-medicion S1c).
- `VsBurst` (`2084200021`, hijo de `ShowProfile`): RT `2084200022` anchors `.5`, pos `(0,320)`,
  sizeDelta `(190,190)`, pivot `.5`; Image `2084200024` pieza burst (sin letras). TMP `Vs`
  (`2108906708` / RT `2108906709` / TMP `2108906710`): RT anchors `.5`, pos `(0,320)`,
  sizeDelta `(200,50)`, pivot `.5`; `m_text "Vs"` intacto, `m_fontSize 80` (`m_fontSizeBase
  80`), `m_RaycastTarget 0`, `m_fontColor` bone-light rgba `4226208767`.
- `Slider` (`214816617`/RT `214816618`/Slider `214816619`, ultimo hijo de `Canvas`): RT
  anchors `.5`, pos `(0, -580)`, sizeDelta `(560, 56)`, pivot `.5`; `m_Value 0.65` authored
  (preview; runtime `LobbyRules` lo sobreescribe 0 -> 1 con `slider.value = delta/5`);
  `m_FillRect 1145754622`, `m_HandleRect 811941852`, `m_Direction 0`, `m_MinValue 0`,
  `m_MaxValue 1` intactos. `Background` (`174385813`): RT `174385814` full-stretch; Image
  `174385815` -> pieza `ui_lobby_countdown_rail_01`, type 0, preserveAspect 0, raycast 0.
  `Fill Area` (`325485765`): RT `325485766` full-stretch; `Fill` (`1145754621`): RT
  `1145754622` anchors `(0,0)-(0.65,1)`, pos 0, size 0; Image `1145754623` -> pieza
  `ui_lobby_countdown_fill_01`, **m_Type 1 (sliced 28/0/28/0)**, preserveAspect 0, raycast 0.
  `Handle Slide Area` (`855018275`/RT `855018276`) intacto; `Handle` (`811941851`):
  `m_IsActive 0`.
- `ReadyPill` (`2084200031`, hijo de `Filter`, ultimo): RT `2084200032` anchors `.5`, pos
  `(0, -690)`, sizeDelta `(480, 104)`, pivot `.5`; Image `2084200034` pieza pill, sin Button,
  raycast 0. Decorativa (Lobby no tiene boton Listo; Confirm/Cancel del prefab inactivos,
  avance automatico 5 s + 5 s).
- Prefab Portrait: instancia `7700000300` (hijo de `Filter`): `m_SourcePrefab {fileID:
  100100000, guid: c7f2a4d81b6e4a93b0d5e2f7a8c1d394, type: 3}`, 1 override `{target {fileID: 2128185475, guid:
  c7f2a4d81b6e4a93b0d5e2f7a8c1d394, type: 3}, propertyPath m_Enabled, value 0}`; stripped RT `7700000301` ->
  `{fileID: 7700000002, guid: c7f2a4d81b6e4a93b0d5e2f7a8c1d394, type: 3}` y stripped MB `7700000302` ->
  `{fileID: 7700000007, guid: c7f2a4d81b6e4a93b0d5e2f7a8c1d394, type: 3}`. `LobbyRules.showPowerUpsInLobby ->
  {fileID: 7700000302}` intacto. 4 guids horizontales `59062c2690b44c00913c1fd472c087c1`
  reemplazados por el guid Portrait.
- Intactos: Canvas `1077409271`, Canvas RT `1077409272` (orden de hijos `[BG, Filter, Title,
  Slider]`), GraphicRaycaster `1077409269`, PlayableDirector `1077409268`, AudioSource
  `1077409267`, EventSystem `1117450634-637`, Main Camera `1031605170-177`, Rules
  `1427324112-116` (ShowProfileInLobby `1427324114`; LobbyRules `1427324116`:
  `showProfileInLobby 1427324114`, `showPowerUpsInLobby 7700000302`, `slider 214816619`,
  `timeToStart 5`, `sceneToLoad 5`), CanvasGroup `333017795`, ScrollRect `1121244002`,
  Viewport/Mask `2106955471-75`, scrollbars `1177315294-98`/`595241404-408`, Content
  `820838894-896`, GOs Profile/Profile (1) `887745629/977945357`, TitlePlate/RowHalo/VsBurst/
  ReadyPill GOs/RT/CR, transition `1380429308`, SceneRoots.

## Invariantes

- `forbidden_guids_in_scene`: los 4 GUIDs v1 — `ed2b35ab1ba9db746b58a772e9f3c4f8` (`BG.jpeg`),
  `72ed9a9c8bdcf0b4f8fabcca045d8855` (`BGProfile`), `80793527c4e2c0843a5ef10a262777f6`
  (`PlayerAvatar`), `996c402736a5ed84ebf2d7f809bef329` (`NpcAvatar`). `GameTitle`
  `da6c56300fee4054280942410aef5e4b` **no** se prohibe (se conserva, compartido).
- `preserve_docs`: **145** = los 147 docs de la escena menos los 2 stripped `7700000301`/
  `7700000302` (sin owner GameObject propio; protegidos por `expected_fields`); incluye la
  instancia `7700000300` y los 17 docs nuevos del restyle horizontal.
- `expected_fields`: 55 fileIDs (los 51 del change `lobby` con valores verticales + `820838895`
  stretch + `7700000300/301/302` con el guid Portrait en `m_SourcePrefab` y
  `m_CorrespondingSourceObject`). Congela scaler 900x1900 match 0, LetterBoxer 9/19, Canvas
  mode 1/camera/order, fitter 0.5625, sprites de las 11 piezas, anchors/pos/size de
  Title/placa/halo/Scroll View/GridLayout/avatares/TMPs/VS/Slider/Fill/ReadyPill (S1c: los 3
  TMP de escena `1619928936`/`2019718525`/`2108906710` con brand font `m_fontAsset` +
  `m_sharedMaterial`), 4 guids
  prohibidos via `forbidden_guids_in_scene`, `sprite_fields` del fill (`m_Type 1`), estado de
  `Filter` m_Enabled 0 y campos de scripts.
- `canvases`: `[{go 1077409266, order 1, camera 1031605171, plane 100, scaler [900, 1900, 0]}]`.
- `tap_sfx_markers: []`, `inactive_gos: []`.

## Prefab `PowerUpsSelectorPanelPortrait.prefab` (P2a, split PvE)

- Nuevo `Assets/Prefabs/PowerUp/PowerUpsSelectorPanelPortrait.prefab` + `.meta` con guid
  `c7f2a4d81b6e4a93b0d5e2f7a8c1d394` (libre en `Assets/**/*.meta`), copia byte a byte de
  `PowerUpsSelectorPanel.prefab` con los mismos fileIDs internos (`7700000001-008`,
  `7700000101-106`, `7700000201-214`, `2128185473-476`, `1106683358-361`, `349218512-516`,
  `849817640-644`, `1271611696-700`, `1975291589-592`, `748124562-566`, `1548519318-322`,
  `98294573-578`, `2393712091349638182`, `2196839171155976647`, `6472131163903149296`) y
  scripts (`ShowPowerUpsInLobby` `57013a4c...`, `PowerUpsSelectionPanelView` `0806105f...`);
  root `m_Name: PowerUpsSelectorPanelPortrait`.
- Ediciones: (a) CanvasScaler `7700000004` `m_ReferenceResolution {x: 900, y: 1900}` (match 0);
  (b) Page fitter `6472131163903149296` `m_AspectRatio 0.47368422` (mode 3 FitInParent -> Page
  900x1900 / 757.9x1600 / 900x1900); (c) TMP titulo RT `1106683359` -> **`(0, 615)` 540x90,
  32pt** (lobby-titulo 2026-12-31: `m_fontSize`/`m_fontSizeBase` 46 -> 32, sizeDelta sin cambio;
  texto/font brand bone-light rgba 4226208767/raycast 0/alineacion Center-Middle intactos.
  Motivo: la placa del cliente ocupa y 636..792 y el arco teal exterior del halo tiene su tope
  solido en y 588 al centro -> banda libre de solo 48u; el titulo a 46pt tenia tinta 41.4u
  (y 686..728, x -133..292) y pisaba el logo; a 32pt la tinta mide 293x27u (y 599..626,
  x -147..146; prediccion 299x28.8u), ancho ~= placa 286, margenes 10.0u a la placa y 11.0u al arco: lee como
  logo + subtitulo. Evidencia Play: `Docs/art/verify/lobby-titulo/`). S1c: los 3 TMP del prefab
  Portrait -titulo `1106683360`, Confirm `7700000203` "Listo", Cancel `7700000213` "Volver"-
  pasan a la brand font con el mismo swap que el horizontal `PowerUpsSelectorPanel.prefab`,
  `m_fontAsset`/`m_sharedMaterial` de marca y `m_fontStyle 0`; Confirm/Cancel siguen a 46pt
  (inactivos en Lobby) sin retune); (d) `PowerUpsSelector` RT
  `349218513` -> anchors `.5/.5`, pos `(0, -50)`, sizeDelta `(620, 760)`; su Image `349218515`
  sigue `m_Enabled 0`; CanvasGroup `349218514` intacto; (e) `Scroll View` `849817641` /
  `Viewport` `1271611697` stretch intactos; `Content` RT `1975291590` stretch-horizontal top
  (anchors `(0,1)-(1,1)`, pivot `(0,1)`); `GridLayoutGroup 1975291591`: `m_StartAxis 0`,
  `m_ChildAlignment 4`, `m_Constraint 1` (FixedColumnCount), `m_ConstraintCount 2`,
  `m_CellSize 240x330`, `m_Spacing 30x30`, padding 0; `ContentSizeFitter 1975291592` vertical
  fit 2 intacto; `ScrollRect 849817642` (vertical 1, horizontal 0) intacto -> 4 tiles en bloque
  2x2 510x690 centrado (tiles x +-135, centros y +165 / -195; bloque y +330..-360); con 5 items
  la 3ra fila hace scroll vertical; (f) `ConfirmButton` RT `98294574` -> `(225, -448)` 340x110;
  `CancelButton` RT `7700000102` -> `(-180, -448)` 340x110; Image/Button/Sfx/Labels 46pt
  intactos; ambos `m_IsActive 0`; `PowerUpsSelectionPanelView` `7700000008` con campos
  intactos; (g) `Filter` Image `2128185475` queda `m_Enabled 1` en el prefab (Lobby lo apaga
  por override `m_Enabled 0`). Guids de assets referenciados (`PowerUpSelector 79a9b4c...`,
  config `1e6607...`) y built-ins sin cambio.
- `PowerUpsSelectorPanel.prefab`, `PowerUpSelector.prefab` y `PvPPowerUps.unity` quedan
  **byte-identicos**; powerups `--captures` PASS sin drift.

## Captura: 2 estados x 3 tamanos = 6 baselines

- `fresh_dir: Temp/screen-captures/lobby` (ignorado por git); `baseline_dir:
  Docs/art/verify/lobby/capture`; `sizes ["900x1900", "900x1600", "900x1950"]`; diff
  `{pixel_tolerance 16, bad_ratio_max 0.005, mean_abs_max 2.0}`.
- Estados: `lobby_profile` `{show [1077409266, 333017793], hide []}` (todo el chrome visible);
  `lobby_countdown` `{show [1077409266], hide [333017793]}` (sin cards/VS/TMPs; queda backdrop,
  placa+logo, halo, rail/fill y ready pill). Sin `place`.
- Probes: **16 probes (27 entradas = 11 "both" x 2 estados + 5 solo profile)**; rects en
  espacio de canvas (centro 0,0 = centro del canvas 900x1900, `s=1`), `left = 450 + x - w/2`,
  `top = H/2 - y - h/2`. Rect y rangos finales en el bloque json, afinados contra las
  baselines reales en P3 sin tocar escena ni piezas (11 both: backdrop ground L/R en la banda
  libre entre halo y rail `[-+220,-520]`, blob lateral naranja, placa cuerpo, placa acentos
  magenta/teal en el interior del rect fuera del mini-gloss, halo arco teal columna central
  .40, rail track, fill teal, ready pill cuerpo fuera de la barra y barra bone fuera del
  highlight; 5 profile: card rims naranja/teal, avatar rings naranja/teal sobre el aro visible
  r 96..108, VS borde naranja .55). Detalle medido en `Docs/art/verify/lobby/README.md`.

## Supersede y ledger

- Se SOBRESCRIBEN: `Docs/art/screens/lobby.md`, `lobby.build.json` (11 piezas), 10 SVG `src/`,
  11 approved, 11 PNG/meta `Assets/Art/UI/Lobby/` (GUIDs de pieza sin cambio), 11 filas lobby
  de `deliveries-ui-v1.csv` (upsert 1 fila por pieza, fecha 2026-12-20), 6 baselines
  `verify/lobby/capture/lobby_{profile,countdown}_{900x1900,900x1600,900x1950}.png` (se borran
  las 6 horizontales `*_{1900x900,1600x900,1950x900}.png`), 3 `play-smoke/*.png` (`01_profile`,
  `02_selector`, `03_selector_fill`, 900x1900) y `README.md`.
- Se PRESERVA: waves v42/v43/v44-verify (historia, no se borran), v48/v49-verify nuevas,
  `concepts/index.html` con `?v=48`/`?v=49` y nota de supersede; `provenance-v1.csv`,
  `placeholders-v1.csv`, `captures-v1.md`, ledger de otras pantallas: sin cambios.

## Desviaciones / decisiones documentadas

- **Fill en `sprite_fields`** (10 nodos + 1 sprite_fields, no 11 nodos): el Image
  `1145754623` es `m_Type 1` (sliced 28/0/28/0) y `WIRE-TYPE` del kit exige `m_Type 0` en
  todo nodo; se declara por `invariants.sprite_fields` (valida tambien en modo escena) y la
  pieza cuenta como referenciada. No es posible con el kit actual sin cambiar kit (0 cambios
  de kit).
- **Sin docs nuevos** (147 antes y despues): el restyle horizontal del change `lobby` ya
  introdujo los 17 docs; este change reescribe valores.
- **`Content` RT `820838895`** conserva su `m_AnchoredPosition.y = 0.00012207031`
  pre-existente de Unity; se congela el valor real en `expected_fields`.
- **Card vertical**: seccion superior plum con zona oscura para el avatar (224x224 en
  card-local (0,110) -> SVG centro (168,150)) y panel inferior bone con domo curvo; el nombre
  va en plum oscuro 44pt card-local (0,-50) (contraste ~9:1 sobre bone).
- **Ready pill decorativa** (AD-12): Lobby no tiene boton "Listo" ni countdown numerico; el
  avance es automatico (5 s + 5 s). Desviacion declarada respecto del boton grande del
  concepto.
- **Sin stat rows**: las cards tienen avatar + nombre; Lobby no tiene stats.
- **W1 slider authored 0.65** (AD-11): preview de captura/baseline (visible tambien durante
  los 5 s de perfiles); en runtime `LobbyRules` escribe `slider.value = delta/5` (0 -> 1).
  Cambiarlo exigiria C# (0 C#).
- **Interior del selector no capturable** (AD-15): el prefab instanciado tiene CanvasGroup
  alpha 0 serializado, Confirm/Cancel inactivos y 0 tiles en edit-mode; el interior se cubre
  con invariantes del prefab Portrait + probe edit-mode + smoke Play.
- **0 C# runtime** (AD-1/AD-18): el lock de orientacion del dispositivo es limitacion manual
  documentada; en el Editor el Game view portrait 900x1900 muestra la pantalla vertical sin
  banda LetterBoxer.
- **Avatar derecho**: GO real `740925877` / RT `740925878`, conserva `m_LocalScale
  {x:-1,y:1,z:1}` pre-existente (espejo horizontal del aro/swirl); la pieza vertical
  `ui_lobby_avatar_right_01` se dibuja espejada respecto de su fuente.
- **Probes**: 16 (27 entradas), rects/rangos afinados contra baseline en P3 se documentan en
  `Docs/art/verify/lobby/README.md`.

> **Actualizacion 2026-12-28 (arte del cliente MB).** `ui_lobby_title_plate_01` pasa de placa
> 840x150 (con texto horneado) a 286x156 con el logo del cliente (approved @2x 572x312, build fit
> cover 2:1); approval `cliente (MB)` 2026-12-28, revision v69-cliente-mb. Nodo TitlePlate en
> `[0, 714]` `sizeDelta [286, 156]` (entre el safe top y las cards, que arrancan en y 623). El
> GO legacy `Title` (`1080928503`, sprite `GameTitle`) se oculta (`m_IsActive 0`, agregado a
> `inactive_gos`): duplicaba el wordmark viejo encimado. Probes de placa (3-5 / 14-16) pasan a
> relleno blanco `[43,704,12,8]`, splash magenta `[-98,734,12,8]` y splash naranja
> `[102,748,12,8]`. Baselines 6/6 re-generadas.

> **Actualizacion 2026-12-31 (lobby-titulo — el titulo del selector no pisa el logo).** En la
> fase de power-ups del Lobby portrait el TMP titulo "Elegí tus power-ups"
> (`PowerUpsSelectorPanelPortrait.prefab`, TMP `1106683360`) se imprimia sobre la placa del
> cliente (`TitlePlate`, y 636..792). Se corrige solo en el prefab: RT `1106683359`
> `(80, 710)` -> **`(0, 615)`** y TMP `1106683360` `m_fontSize`/`m_fontSizeBase` 46 -> **32**
> (sizeDelta 540x90, texto, brand font/material, bone-light, alineacion y raycast intactos;
> Confirm/Cancel siguen 46pt). La banda libre entre la placa (636) y el tope solido del arco
> teal exterior (588 al centro) es de 48u, asi que 32pt (tinta medida 293x27u, y 599..626, x
> -147..146; margenes 10.0u / 11.0u) reemplaza el 46pt (tinta 41.4u, y 686..728) que no
> entraba. 0 C#, `Lobby.unity` y el prefab horizontal sin tocar, 6/6 baselines
> byte-identicas. Evidencia Play antes/despues y mediciones:
> `Docs/art/verify/lobby-titulo/README.md`.

## Waves

- **v48** (produccion vertical, `Docs/art/evidence/concepts/v48/`): 4 candidatos backdrop
  1080x1920, `lobby_backdrop_preview.png` (copia del aprobado), 10 previews @2x, `index.html`,
  `reuse-notes.md`; `concepts/index.html?=48` con nota de supersede de v42/v43/v44-verify.
- **v49-verify** (`Docs/art/evidence/concepts/v49-verify/`): 6 capturas baseline jpg (520 px
  ancho, calidad 86) + 3 smoke jpg + `index.html`; `concepts/index.html?=49`.
- **Historia**: v42 (concepto horizontal compuesto + 4 candidatos Layer), v43 (produccion
  horizontal), v44-verify (capturas horizontales) se preservan sin cambios.

```json
{
  "version": 1,
  "screen": "lobby",
  "art_dir": "Lobby",
  "scene": "Assets/Scenes/Lobby.unity",
  "reference": {
    "concept": "Docs/art/evidence/concepts/v13/lobby.jpg",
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
      "id": "ui_lobby_backdrop_01",
      "output": "Assets/Art/UI/Lobby/ui_lobby_backdrop_01.png",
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
          "workflow": "run_model (base_model flux auto-picked, LoRA matchballance-style-v1 applied, modality image, 1080x1920, batch_size 4, session 9789710e-1da9-4c7f-b224-9688b9cb094f, inference 936234d6-7a36-4c75-89f5-8c15d5883037)",
          "prompt": "Vertical 9:16 mobile game PvE lobby screen background, MatchBallance style. Deep plum and ink ground (#1A0A0F, #251720, #382739, #462D4B). Neon liquid swirls, swirl line-art and splats concentrated along the left and right edges and in the four corners: hot magenta (#D91456, #EC0E4D), tangerine orange (#F47615, #F17B10), teal (#09A9B0, #6FC8C7), plum-violet blobs, sparkles and specks. Keep the central vertical band (middle 70% width across the full height) dark and free for chrome. No character, no text, no letters, no logo, no UI, no cards, no orbs, no rings, no avatars, no VS burst, no pill, no buttons, no frame, no border.",
          "candidate_asset_id": "7cd89572-ccba-4337-a356-e6b020e02fbb",
          "cu_cost": 6.8,
          "concept": "v13/lobby.jpg"
        },
        "approved_piece": "Docs/art/ui/lobby/approved/ui_lobby_backdrop_01.png",
        "approved_sha256": "f2194a9d290eddaab751c90515eddd23067785dff0ac4eea478d0979eb45f1d2",
        "approval": {
          "state": "approved",
          "approved_by": "maintainer (auto-delegated)",
          "date": "2026-12-20",
          "review_url": "https://luisplata.github.io/MatchBall/v48/lobby_backdrop_preview.png"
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
      "id": "ui_lobby_title_plate_01",
      "output": "Assets/Art/UI/Lobby/ui_lobby_title_plate_01.png",
      "px": [
        286,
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
        "source": "composite",
        "inputs": [
          {
            "path": "Docs/art/brand/export/logo_cliente_mb_recorte.png",
            "sha256": "670deb5f3cb076f8298e552ce722e1048c43ddeacdf08d3a69e2ea30abee2ad2"
          }
        ],
        "recipe": "client logo (MB/LOGO/1798487379172.png -> alpha-crop Docs/art/brand/export/logo_cliente_mb_recorte.png 2465x1343) resized lanczos al approved @2x 572x312; build fit cover 572x312 -> 286x156 (2:1 exacto). Reemplaza la placa 840x150 con texto horneado; el nodo TitlePlate queda en [0,714] con sizeDelta [286,156] (entre el safe top y las cards). Se oculta el Title legacy GameTitle (1080928503). 0 CU",
        "approved_piece": "Docs/art/ui/lobby/approved/ui_lobby_title_plate_01@2x.png",
        "approved_sha256": "f8f798d7cfdfb41ae5ecca6c234a3d99c88ac07199bd3934f99b33d0704be698",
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
          286,
          156
        ]
      }
    },
    {
      "id": "ui_lobby_row_halo_01",
      "output": "Assets/Art/UI/Lobby/ui_lobby_row_halo_01.png",
      "px": [
        820,
        1100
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
          "viewBox": "0 0 820 1100"
        },
        "raster": {
          "tool": "Google Chrome 159.0.8154.112 headless --screenshot (--default-background-color=00000000, --force-device-scale-factor=1)",
          "viewport": [
            1640,
            2200
          ],
          "approved_px": [
            1640,
            2200
          ],
          "scale": "2x"
        },
        "approved_piece": "Docs/art/ui/lobby/approved/ui_lobby_row_halo_01@2x.png",
        "approved_sha256": "058c63f2fcf4a579c02f9a2e4a696e8ac7715f9573ed17beedb83b3352543231",
        "approval": {
          "state": "approved",
          "approved_by": "maintainer (auto-delegated)",
          "date": "2026-12-20",
          "review_url": "https://luisplata.github.io/MatchBall/v48/lobby_row_halo_preview_2x.png"
        }
      },
      "build": {
        "op": "fit",
        "fit": "cover",
        "resample": "lanczos",
        "to": [
          820,
          1100
        ]
      }
    },
    {
      "id": "ui_lobby_player_card_left_01",
      "output": "Assets/Art/UI/Lobby/ui_lobby_player_card_left_01.png",
      "px": [
        336,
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
          "source": "Docs/art/ui/lobby/src/ui_lobby_player_card_left_01.svg",
          "viewBox": "0 0 336 520"
        },
        "raster": {
          "tool": "Google Chrome 159.0.8154.112 headless --screenshot (--default-background-color=00000000, --force-device-scale-factor=1)",
          "viewport": [
            672,
            1040
          ],
          "approved_px": [
            672,
            1040
          ],
          "scale": "2x"
        },
        "approved_piece": "Docs/art/ui/lobby/approved/ui_lobby_player_card_left_01@2x.png",
        "approved_sha256": "10a56c5fb2ed0c2967b5be9b05095059f2abb320379e4a996687004c7bdafa6e",
        "approval": {
          "state": "approved",
          "approved_by": "maintainer (auto-delegated)",
          "date": "2026-12-20",
          "review_url": "https://luisplata.github.io/MatchBall/v48/lobby_player_card_left_preview_2x.png"
        }
      },
      "build": {
        "op": "fit",
        "fit": "cover",
        "resample": "lanczos",
        "to": [
          336,
          520
        ]
      }
    },
    {
      "id": "ui_lobby_player_card_right_01",
      "output": "Assets/Art/UI/Lobby/ui_lobby_player_card_right_01.png",
      "px": [
        336,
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
          "source": "Docs/art/ui/lobby/src/ui_lobby_player_card_right_01.svg",
          "viewBox": "0 0 336 520"
        },
        "raster": {
          "tool": "Google Chrome 159.0.8154.112 headless --screenshot (--default-background-color=00000000, --force-device-scale-factor=1)",
          "viewport": [
            672,
            1040
          ],
          "approved_px": [
            672,
            1040
          ],
          "scale": "2x"
        },
        "approved_piece": "Docs/art/ui/lobby/approved/ui_lobby_player_card_right_01@2x.png",
        "approved_sha256": "8b22bd06b815ba3adbd6503d392fc9fd0c0eacbba03a1b060ecbd99ab3d78e76",
        "approval": {
          "state": "approved",
          "approved_by": "maintainer (auto-delegated)",
          "date": "2026-12-20",
          "review_url": "https://luisplata.github.io/MatchBall/v48/lobby_player_card_right_preview_2x.png"
        }
      },
      "build": {
        "op": "fit",
        "fit": "cover",
        "resample": "lanczos",
        "to": [
          336,
          520
        ]
      }
    },
    {
      "id": "ui_lobby_avatar_left_01",
      "output": "Assets/Art/UI/Lobby/ui_lobby_avatar_left_01.png",
      "px": [
        224,
        224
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
          "viewBox": "0 0 224 224"
        },
        "raster": {
          "tool": "Google Chrome 159.0.8154.112 headless --screenshot (--default-background-color=00000000, --force-device-scale-factor=1)",
          "viewport": [
            448,
            448
          ],
          "approved_px": [
            448,
            448
          ],
          "scale": "2x"
        },
        "approved_piece": "Docs/art/ui/lobby/approved/ui_lobby_avatar_left_01@2x.png",
        "approved_sha256": "45b067fc6914315653d10379f6d444c0901ea05296b2f2fd68dbe6ee3f96b2ac",
        "approval": {
          "state": "approved",
          "approved_by": "maintainer (auto-delegated)",
          "date": "2026-12-20",
          "review_url": "https://luisplata.github.io/MatchBall/v48/lobby_avatar_left_preview_2x.png"
        }
      },
      "build": {
        "op": "fit",
        "fit": "cover",
        "resample": "lanczos",
        "to": [
          224,
          224
        ]
      }
    },
    {
      "id": "ui_lobby_avatar_right_01",
      "output": "Assets/Art/UI/Lobby/ui_lobby_avatar_right_01.png",
      "px": [
        224,
        224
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
          "viewBox": "0 0 224 224"
        },
        "raster": {
          "tool": "Google Chrome 159.0.8154.112 headless --screenshot (--default-background-color=00000000, --force-device-scale-factor=1)",
          "viewport": [
            448,
            448
          ],
          "approved_px": [
            448,
            448
          ],
          "scale": "2x"
        },
        "approved_piece": "Docs/art/ui/lobby/approved/ui_lobby_avatar_right_01@2x.png",
        "approved_sha256": "d65e9270df77d45bcac39c951f73afa0d5892b15a9040abbc19094087a5f9e23",
        "approval": {
          "state": "approved",
          "approved_by": "maintainer (auto-delegated)",
          "date": "2026-12-20",
          "review_url": "https://luisplata.github.io/MatchBall/v48/lobby_avatar_right_preview_2x.png"
        }
      },
      "build": {
        "op": "fit",
        "fit": "cover",
        "resample": "lanczos",
        "to": [
          224,
          224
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
          "review_url": "https://luisplata.github.io/MatchBall/v48/lobby_vs_preview_2x.png"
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
          "review_url": "https://luisplata.github.io/MatchBall/v48/lobby_countdown_rail_preview_2x.png"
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
          "review_url": "https://luisplata.github.io/MatchBall/v48/lobby_countdown_fill_preview_2x.png"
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
        480,
        104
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
          "viewBox": "0 0 480 104"
        },
        "raster": {
          "tool": "Google Chrome 159.0.8154.112 headless --screenshot (--default-background-color=00000000, --force-device-scale-factor=1)",
          "viewport": [
            960,
            208
          ],
          "approved_px": [
            960,
            208
          ],
          "scale": "2x"
        },
        "approved_piece": "Docs/art/ui/lobby/approved/ui_lobby_ready_pill_01@2x.png",
        "approved_sha256": "fe242f5e28ab1aeab3c32f1c613ce0e62854a940033fa5c1d490965325998dae",
        "approval": {
          "state": "approved",
          "approved_by": "maintainer (auto-delegated)",
          "date": "2026-12-20",
          "review_url": "https://luisplata.github.io/MatchBall/v48/lobby_ready_pill_preview_2x.png"
        }
      },
      "build": {
        "op": "fit",
        "fit": "cover",
        "resample": "lanczos",
        "to": [
          480,
          104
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
        "aspectRatio": 0.5625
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
          714
        ],
        "sizeDelta": [
          286,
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
          70
        ],
        "sizeDelta": [
          820,
          1100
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
          224,
          224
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
          224,
          224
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
          320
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
          -690
        ],
        "sizeDelta": [
          480,
          104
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
      "1077409269": {
        "m_IgnoreReversedGraphics": "1",
        "m_BlockingObjects": "0"
      },
      "1031605174": {
        "x": "9",
        "y": "19",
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
        "m_AspectRatio": "0.5625",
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
        "m_AnchoredPosition": "{x: -300, y: 710}",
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
      "1121244001": {
        "m_Father": "{fileID: 333017794}",
        "m_AnchorMin": "{x: 0.5, y: 0.5}",
        "m_AnchorMax": "{x: 0.5, y: 0.5}",
        "m_AnchoredPosition": "{x: 0, y: 370}",
        "m_SizeDelta": "{x: 780, y: 540}",
        "m_Pivot": "{x: 0.5, y: 0.5}"
      },
      "2106955472": {
        "m_Father": "{fileID: 1121244001}",
        "m_AnchorMin": "{x: 0, y: 0}",
        "m_AnchorMax": "{x: 1, y: 1}",
        "m_AnchoredPosition": "{x: 0, y: 0}",
        "m_SizeDelta": "{x: 0, y: 0}",
        "m_Pivot": "{x: 0.5, y: 0.5}"
      },
      "820838895": {
        "m_Father": "{fileID: 2106955472}",
        "m_AnchorMin": "{x: 0, y: 0}",
        "m_AnchorMax": "{x: 1, y: 1}",
        "m_AnchoredPosition": "{x: 0, y: 0.00012207031}",
        "m_SizeDelta": "{x: 0, y: 0}",
        "m_Pivot": "{x: 0, y: 1}"
      },
      "820838897": {
        "m_StartAxis": "0",
        "m_ChildAlignment": "4",
        "m_CellSize": "{x: 336, y: 520}",
        "m_Spacing": "{x: 52, y: 0}",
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
      "1313802270": {
        "m_Father": "{fileID: 887745630}",
        "m_AnchorMin": "{x: 0.5, y: 0.5}",
        "m_AnchorMax": "{x: 0.5, y: 0.5}",
        "m_AnchoredPosition": "{x: 0, y: 110}",
        "m_SizeDelta": "{x: 224, y: 224}",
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
        "m_SizeDelta": "{x: 224, y: 224}",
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
        "m_AnchoredPosition": "{x: 0, y: -50}",
        "m_SizeDelta": "{x: 300, y: 64}",
        "m_Pivot": "{x: 0.5, y: 0.5}"
      },
      "1619928936": {
        "m_RaycastTarget": "0",
        "m_fontSize": "44",
        "m_fontSizeBase": "44",
        "m_fontColor": "{r: 0.1764706, g: 0.1019608, b: 0.1686275, a: 1}",
        "rgba": "4281014829",
        "m_text": "Player",
        "m_fontAsset": "{fileID: 11400000, guid: e8d387e46e6028b44be7d3f70cf99724, type: 2}",
        "m_sharedMaterial": "{fileID: 2606188074476775290, guid: e8d387e46e6028b44be7d3f70cf99724, type: 2}"
      },
      "2019718524": {
        "m_Father": "{fileID: 977945358}",
        "m_AnchorMin": "{x: 0.5, y: 0.5}",
        "m_AnchorMax": "{x: 0.5, y: 0.5}",
        "m_AnchoredPosition": "{x: 0, y: -50}",
        "m_SizeDelta": "{x: 300, y: 64}",
        "m_Pivot": "{x: 0.5, y: 0.5}"
      },
      "2019718525": {
        "m_RaycastTarget": "0",
        "m_fontSize": "44",
        "m_fontSizeBase": "44",
        "m_fontColor": "{r: 0.1764706, g: 0.1019608, b: 0.1686275, a: 1}",
        "rgba": "4281014829",
        "m_text": "NPC",
        "m_fontAsset": "{fileID: 11400000, guid: e8d387e46e6028b44be7d3f70cf99724, type: 2}",
        "m_sharedMaterial": "{fileID: 2606188074476775290, guid: e8d387e46e6028b44be7d3f70cf99724, type: 2}"
      },
      "2108906709": {
        "m_Father": "{fileID: 333017794}",
        "m_AnchorMin": "{x: 0.5, y: 0.5}",
        "m_AnchorMax": "{x: 0.5, y: 0.5}",
        "m_AnchoredPosition": "{x: 0, y: 320}",
        "m_SizeDelta": "{x: 200, y: 50}",
        "m_Pivot": "{x: 0.5, y: 0.5}"
      },
      "2108906710": {
        "m_RaycastTarget": "0",
        "m_fontSize": "80",
        "m_fontSizeBase": "80",
        "m_fontColor": "{r: 0.9843137, g: 0.9019608, b: 0.827451, a: 1}",
        "rgba": "4226208767",
        "m_text": "Vs",
        "m_fontAsset": "{fileID: 11400000, guid: e8d387e46e6028b44be7d3f70cf99724, type: 2}",
        "m_sharedMaterial": "{fileID: 2606188074476775290, guid: e8d387e46e6028b44be7d3f70cf99724, type: 2}"
      },
      "214816618": {
        "m_Father": "{fileID: 1077409272}",
        "m_AnchorMin": "{x: 0.5, y: 0.5}",
        "m_AnchorMax": "{x: 0.5, y: 0.5}",
        "m_AnchoredPosition": "{x: 0, y: -580}",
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
        "m_AnchoredPosition": "{x: 0, y: 714}",
        "m_SizeDelta": "{x: 286, y: 156}",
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
        "m_AnchoredPosition": "{x: 0, y: 70}",
        "m_SizeDelta": "{x: 820, y: 1100}",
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
        "m_AnchoredPosition": "{x: 0, y: 320}",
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
        "m_AnchoredPosition": "{x: 0, y: -690}",
        "m_SizeDelta": "{x: 480, y: 104}",
        "m_Pivot": "{x: 0.5, y: 0.5}"
      },
      "2084200034": {
        "m_RaycastTarget": "0",
        "m_Sprite": "guid:9481a686cb9a1583970645b6e29e3908",
        "m_Type": "0",
        "m_PreserveAspect": "1",
        "m_Color": "{r: 1, g: 1, b: 1, a: 1}"
      },
      "7700000300": {
        "m_SourcePrefab": "{fileID: 100100000, guid: c7f2a4d81b6e4a93b0d5e2f7a8c1d394, type: 3}"
      },
      "7700000301": {
        "m_CorrespondingSourceObject": "{fileID: 7700000002, guid: c7f2a4d81b6e4a93b0d5e2f7a8c1d394, type: 3}"
      },
      "7700000302": {
        "m_CorrespondingSourceObject": "{fileID: 7700000007, guid: c7f2a4d81b6e4a93b0d5e2f7a8c1d394, type: 3}"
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
          900,
          1900,
          0
        ]
      }
    ],
    "tap_sfx_markers": [],
    "inactive_gos": [
      1080928503
    ]
  },
  "capture": {
    "fresh_dir": "Temp/screen-captures/lobby",
    "baseline_dir": "Docs/art/verify/lobby/capture",
    "sizes": [
      "900x1900",
      "900x1600",
      "900x1950"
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
          -220,
          -520,
          20,
          10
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
        "why": "backdrop ground L | backdrop ground plum en la banda libre entre halo y rail, izq (visible 900x1600, candidate B)"
      },
      {
        "state": "lobby_profile",
        "rect": [
          220,
          -520,
          20,
          10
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
        "why": "backdrop ground R | backdrop ground plum en la banda libre entre halo y rail, der (visible 900x1600, candidate B)"
      },
      {
        "state": "lobby_profile",
        "rect": [
          -430,
          520,
          16,
          20
        ],
        "rgb": [
          [
            200,
            255
          ],
          [
            55,
            130
          ],
          [
            0,
            45
          ]
        ],
        "min_fraction": 0.8,
        "why": "backdrop blob lateral | backdrop blob naranja lateral izq (candidate B medido 225,82,6)"
      },
      {
        "state": "lobby_profile",
        "rect": [
          43,
          704,
          12,
          8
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
        "why": "client MB brand logo white letter fill (TitlePlate) visible in lobby_profile state"
      },
      {
        "state": "lobby_profile",
        "rect": [
          -98,
          734,
          12,
          8
        ],
        "rgb": [
          [
            190,
            255
          ],
          [
            10,
            90
          ],
          [
            70,
            150
          ]
        ],
        "min_fraction": 0.9,
        "why": "client MB brand logo magenta splash (TitlePlate) visible in lobby_profile state"
      },
      {
        "state": "lobby_profile",
        "rect": [
          102,
          748,
          12,
          8
        ],
        "rgb": [
          [
            200,
            255
          ],
          [
            90,
            170
          ],
          [
            0,
            80
          ]
        ],
        "min_fraction": 0.9,
        "why": "client MB brand logo orange splash (TitlePlate) visible in lobby_profile state"
      },
      {
        "state": "lobby_profile",
        "rect": [
          0,
          590,
          20,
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
        "why": "halo arco teal punteado, columna central | halo arco teal punteado en la columna central (visible en ambos estados; 0.738)"
      },
      {
        "state": "lobby_profile",
        "rect": [
          200,
          -580,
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
        "why": "rail track oscuro | rail countdown cuerpo oscuro"
      },
      {
        "state": "lobby_profile",
        "rect": [
          -150,
          -580,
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
        "why": "fill teal (valor 0.65 authored) | fill teal countdown (sliced, valor 0.65 authored)"
      },
      {
        "state": "lobby_profile",
        "rect": [
          -180,
          -690,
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
        "why": "ready pill cuerpo naranja | ready pill cuerpo naranja (fuera de la barra bone)"
      },
      {
        "state": "lobby_profile",
        "rect": [
          0,
          -693,
          40,
          8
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
        "why": "ready pill barra bone | ready pill barra placeholder bone (fuera del highlight)"
      },
      {
        "state": "lobby_countdown",
        "rect": [
          -220,
          -520,
          20,
          10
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
        "why": "backdrop ground L | backdrop ground plum en la banda libre entre halo y rail, izq (visible 900x1600, candidate B)"
      },
      {
        "state": "lobby_countdown",
        "rect": [
          220,
          -520,
          20,
          10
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
        "why": "backdrop ground R | backdrop ground plum en la banda libre entre halo y rail, der (visible 900x1600, candidate B)"
      },
      {
        "state": "lobby_countdown",
        "rect": [
          -430,
          520,
          16,
          20
        ],
        "rgb": [
          [
            200,
            255
          ],
          [
            55,
            130
          ],
          [
            0,
            45
          ]
        ],
        "min_fraction": 0.8,
        "why": "backdrop blob lateral | backdrop blob naranja lateral izq (candidate B medido 225,82,6)"
      },
      {
        "state": "lobby_countdown",
        "rect": [
          43,
          704,
          12,
          8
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
        "why": "client MB brand logo white letter fill (TitlePlate) visible in lobby_countdown state"
      },
      {
        "state": "lobby_countdown",
        "rect": [
          -98,
          734,
          12,
          8
        ],
        "rgb": [
          [
            190,
            255
          ],
          [
            10,
            90
          ],
          [
            70,
            150
          ]
        ],
        "min_fraction": 0.9,
        "why": "client MB brand logo magenta splash (TitlePlate) visible in lobby_countdown state"
      },
      {
        "state": "lobby_countdown",
        "rect": [
          102,
          748,
          12,
          8
        ],
        "rgb": [
          [
            200,
            255
          ],
          [
            90,
            170
          ],
          [
            0,
            80
          ]
        ],
        "min_fraction": 0.9,
        "why": "client MB brand logo orange splash (TitlePlate) visible in lobby_countdown state"
      },
      {
        "state": "lobby_countdown",
        "rect": [
          0,
          590,
          20,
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
        "why": "halo arco teal punteado, columna central | halo arco teal punteado en la columna central (visible en ambos estados; 0.738)"
      },
      {
        "state": "lobby_countdown",
        "rect": [
          200,
          -580,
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
        "why": "rail track oscuro | rail countdown cuerpo oscuro"
      },
      {
        "state": "lobby_countdown",
        "rect": [
          -150,
          -580,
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
        "why": "fill teal (valor 0.65 authored) | fill teal countdown (sliced, valor 0.65 authored)"
      },
      {
        "state": "lobby_countdown",
        "rect": [
          -180,
          -690,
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
        "why": "ready pill cuerpo naranja | ready pill cuerpo naranja (fuera de la barra bone)"
      },
      {
        "state": "lobby_countdown",
        "rect": [
          0,
          -693,
          40,
          8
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
        "why": "ready pill barra bone | ready pill barra placeholder bone (fuera del highlight)"
      },
      {
        "state": "lobby_profile",
        "rect": [
          -355,
          400,
          6,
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
        "why": "card rim izq naranja | player card izq rim naranja (card centro -192.5,370)"
      },
      {
        "state": "lobby_profile",
        "rect": [
          355,
          400,
          6,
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
        "why": "card rim der teal | player card der rim teal (card centro +195.5,370)"
      },
      {
        "state": "lobby_profile",
        "rect": [
          -193,
          581,
          16,
          6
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
            47
          ]
        ],
        "min_fraction": 0.8,
        "why": "avatar ring izq naranja | avatar izq aro naranjo visible r 96..108 (avatar centro -192.5,478.5)"
      },
      {
        "state": "lobby_profile",
        "rect": [
          194,
          581,
          16,
          6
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
        "why": "avatar ring der teal | avatar der aro teal visible r 96..108 (avatar centro +195.5,478.5)"
      },
      {
        "state": "lobby_profile",
        "rect": [
          0,
          402,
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
        "why": "VS borde naranja punta superior | VS burst borde naranja punta superior (burst centro 0,320)"
      }
    ]
  }
}
```
