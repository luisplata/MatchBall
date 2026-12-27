# Contrato de pantalla: Power-ups (Screen Kit v1.4)

Pantalla **Power-ups** (`Assets/Scenes/PvPPowerUps.unity` + selector compartido
`Assets/Prefabs/PowerUp/PowerUpsSelectorPanel.prefab` y su tile
`Assets/Prefabs/PowerUpSelector/PowerUpSelector.prefab`), compuesta en **HORIZONTAL** segun
la regla PvP del cliente 2026-12-15 (`Docs/art/ui/pantallas-a-generar-v1.md:139-147`). El unico
concepto aprobado (`Docs/art/evidence/concepts/v13/powerups.jpg`, 562x1000, sha256
`dcf3efabaf2523444a77fc56ccff40a20abbae0a0e2e1662ae99ffac13706d39`) es vertical y se usa solo
como lenguaje visual; la referencia contractual es la **composicion horizontal compuesta**
`Docs/art/evidence/concepts/v39/powerups_horizontal_concept.png` (1920x1080: backdrop Layer +
4 piezas SVG en el layout de este contrato + logo `GameTitle`; sin texto nuevo en la imagen).
El contrato es este documento: prosa para humanos + un unico bloque cercado json (abajo) que
`build_screen.py` consume y que `check_screen.py` valida (kit **v1.4**: probes en espacio de
canvas derivados de `invariants.canvases[0].scaler = [1900, 900, 0]`). El formato y las reglas
viven en `Docs/art/pipeline-ui-screens-v1.md`.

## Que cubre

- **Contrato unico de escena** (AD-1): el chrome que vive en `Assets/Scenes/PvPPowerUps.unity`
  (backdrop, placa de titulo + logo `GameTitle`, halo de fila, perfil VS horizontal con paneles
  y burst VS). **13 docs nuevos** (3 GOs x GO+RT+CanvasRenderer+Image = `1975300001-004`
  TitlePlate, `1975300011-014` RowHalo, `1975300021-024` VsBurst, mas el `AspectRatioFitter`
  `1975300031` en `BG`) y **~20 docs editados**; la escena pasa de **130 a 143 docs**.
  `preserve_docs` enumera los **141** docs con owner propio (130 existentes + 13 nuevos - 2
  stripped `7700000301`/`7700000302`, que no tienen GameObject propio y el gate no puede
  validar como `INVARIANT-PRESERVE`; siguen protegidos por `expected_fields`/wiring y la
  instancia `7700000300`). Nota: el design anotaba "9 docs nuevos / 139" por error
  aritmetico; el conteo real es 13 nuevos / 143 docs (141 en `preserve_docs`).
- **5 piezas** en `Assets/Art/UI/PowerUps/`: 1 backdrop Layer 1920x1080 (**6.8 CU** reales, 1
  corrida de 4 variantes, cap 24) + 4 SVG rasterizados @2x con Chrome headless (**0 CU**):
  title_plate 840x150, row_halo 1400x420, player_panel 700x400, vs 190x190.
- **6 nodos** (Backdrop, TitlePlate, RowHalo, PlayerPanelLeft, PlayerPanelRight, VsBurst): el
  panel de jugador es 1 pieza reutilizada por 2 nodos (`Profile` y `Profile (1)`).
- **Restyle del prefab compartido ungated** (`PowerUpsSelectorPanel.prefab` + su tile
  `PowerUpSelector.prefab`, AD-11/AD-12) con built-ins/tintes/TMP: Page 1900x900 (ratio
  2.1111111 FitInParent), titulo TMP "Elegí tus power-ups" en (80,342) 540x90 46pt bone-light
  sobre la placa de escena, grilla de 1 fila centrada (Flexible, StartAxis Horizontal,
  MiddleCenter, celdas 240x330, spacing 30x30), pills "Listo" (naranja #F27211, texto ink) y
  "Volver" (magenta #D21F5B, texto bone-light) con UISprite built-in 10907 sliced, tile con
  card plum #2D1A2B, bola 176x176, disco de seleccion Knob teal #6FC8C7 236x236, badge Knob
  ink 58x58 con contador "xN" 30pt, label strip bone 196x40. Sin piezas de este contrato en
  los prefabs (regla pieza<->nodo). **Los scripts y la logica de seleccion quedan intactos**.
  S1c: los 3 TMP del selector (`PowerUpsSelectorPanel.prefab`: titulo `1106683360`, Confirm
  `7700000203` "Listo", Cancel `7700000213` "Volver") y el contador `455658489810682547` "x6"
  de `PowerUpSelector.prefab` pasan a la brand font **MatchBallance Display SDF**
  (`m_fontAsset` `{fileID: 11400000, guid: e8d387e46e6028b44be7d3f70cf99724, type: 2}`,
  `m_sharedMaterial` default de marca `{fileID: 2606188074476775290, guid:
  e8d387e46e6028b44be7d3f70cf99724, type: 2}`, `m_fontStyle 0`), tamanos sin retune (46/46/46 y
  30); el gemelo `PowerUpsSelectorPanelPortrait.prefab` recibe el mismo swap (ver lobby.md).
- **0 cambios de C# runtime** (AD-15): el lock landscape del dispositivo es una **limitacion
  manual documentada**; `PvPPowerUpsScreen`, `ShowProfileInLobby`, `PowerUpsSelectionPanelView`,
  `PowerUpSelector` y `ShowPowerUpsInLobby` intactos. **0 archivos del kit**; la unica pieza de
  kit es el delta Python v1.4 ya en main (`selftest_screen_kit.py` 43/43).
- **Retiro v1**: `ui_menu_btn_friends_01.png` (`Btn_Friends.png`, guid
  `1001ef0c0755f6a4087e561a7d3e561e`) queda `sin_pantalla` con motivo (su unico consumidor
  eran los Image de Confirm/Cancel del prefab, reemplazados por built-ins): ORPHAN 22 -> 23.
  Se conservan `BG.jpeg`, `GameTitle`, `BGProfile` (Lobby + HeroPrefab), avatares
  `PlayerAvatar`/`NpcAvatar`, `ball_blue` y las BOLAS ESPECIALES de gameplay.
  placeholders-v1 y captures-v1 no cambian.
- **Captura**: 2 estados (`powerups_profile`, `powerups_selector`) x 3 tamanos (1900x900,
  1600x900, 1950x900) = 6 baselines. En edit-mode el prefab instanciado tiene CanvasGroup alpha
  0 (runtime lo sube con fade), los tiles se crean en `Configure` y Confirm/Cancel estan
  inactivos: el interior del selector **no se dibuja en la compuesta ni en las baselines**
  (declarado, AD-2); se verifica por invariantes YAML + probes grep + smoke Play.
- Aprobacion: `maintainer (auto-delegated)`, **2026-12-20**, `state = approved` por pieza.
  Waves: **v39** concepto horizontal compuesto + 4 candidatos Layer, **v40** produccion
  (previews @2x + backdrop), **v41-verify** capturas (`Docs/art/evidence/concepts/`).

## Reparto escena vs prefab (y por que)

| Capa | Que vive ahi | Por que |
|---|---|---|
| Escena `PvPPowerUps.unity` | backdrop Layer + AspectRatioFitter, `Title` (logo `GameTitle`) + `TitlePlate`, `RowHalo`, `ShowProfile` (perfil VS: paneles, avatares/nombres existentes, `Vs` TMP sobre `VsBurst`) | son GOs de escena direccionables por `show/hide` del kit y declarables como `nodes` del contrato; capturables con `camera.Render()` (ScreenSpaceCamera) |
| Prefab `PowerUpsSelectorPanel.prefab` | titulo TMP, fila de cartas (tiles runtime), pills Listo/Volver | compartido con Lobby (interino) y MainMenu (instancia inactiva); sus internos (`targetPrefabId != 0`) no son docs de escena ni capturables en edit-mode; Screen Kit v1.3 (contratos `.prefab`) tiene stage fijo 900x1900 vertical, alpha 0 serializado y botones inactivos |
| Prefab `PowerUpSelector.prefab` | tile: card, bola, disco de seleccion, badge, label strip, contador | instanciado en runtime por `ShowPowerUpsInLobby.Configure` (0..4 tiles segun inventario) |

## Piezas (5) y GUIDs

GUID = md5 `darkvoid.screenkit/v1:powerups:<piece_id>` en 8-4-4-4-12 (YAML en hex sin guiones),
verificado libre en `Assets/**/*.meta`. Outputs `Assets/Art/UI/PowerUps/<id>.png`; sprite
`{mode 1, ppu 100, max_tex 2048, pivot [0.5,0.5], border [0,0,0,0]}`; build `{op fit, fit cover,
resample lanczos, to px}`.

| Pieza | px entrega | Fuente / @2x | GUID | sha256 approved | review_url |
|---|---|---|---|---|---|
| `ui_powerups_backdrop_01` | 1920x1080 opaco | Layer candidato A `4ea9b49a-b1e3-4899-b047-4a0bc645f17f` (copia byte a byte) | `15553868-fe29-3c67-5eb0-215fa56ea5b3` | `5db657bb13a56e1263c2a68cce2a81240fe46ec92a75c94d447694880dce0ef5` | `https://luisplata.github.io/MatchBall/v40/powerups_backdrop_preview.png` |
| `ui_powerups_title_plate_01` | 840x150 cutout | `Docs/art/ui/powerups/src/ui_powerups_title_plate_01.svg`, @2x `1680x300` | `252d0f6c-aa86-c966-7abd-cf46a9a2fb1a` | `b8dd3abc77379a19f8717ee7f65990fc15635e7660f71f4b3a66e5cb99a207c1` | `https://luisplata.github.io/MatchBall/v40/powerups_title_plate_preview_2x.png` |
| `ui_powerups_row_halo_01` | 1400x420 cutout | `ui_powerups_row_halo_01.svg`, @2x `2800x840` | `fd5432a0-c3de-3ac0-5459-d1a189853884` | `11aefba10bd623b5a65499581a92d4061e2930a52f71cf3dcbc23c07d62ba847` | `https://luisplata.github.io/MatchBall/v40/powerups_row_halo_preview_2x.png` |
| `ui_powerups_player_panel_01` | 700x400 cutout | `ui_powerups_player_panel_01.svg`, @2x `1400x800` | `1351379b-a69c-47e1-265e-76dc24abea23` | `f8e4668d0211689f54d0e4dfb1a4532a0695fad754519fba71bd2f7e8a710d11` | `https://luisplata.github.io/MatchBall/v40/powerups_player_panel_preview_2x.png` |
| `ui_powerups_vs_01` | 190x190 cutout | `ui_powerups_vs_01.svg`, @2x `380x380` | `551e3834-cb23-51b4-e3c2-25eeb8fa9352` | `ba066a2885bd84df2a4147031811ab82a75e487b71d48c056371de5278c7ac56` | `https://luisplata.github.io/MatchBall/v40/powerups_vs_preview_2x.png` |

- **Backdrop Layer** (`ui_powerups_backdrop_01`): 1 corrida `run_model` (workspace
  `f961d473-cc56-4193-aad7-e2a65c0d24f4`, reference set `9c9955ea-f521-4fe1-b43e-9f11f699709d`
  `matchballance-style-v1` LoRA sobre `flux`, modality image, **1920x1080**, batch_size 4,
  session `8c659111-d002-4776-b0ae-726c550072d3`, inference
  `6aea4091-ec55-4970-a1c1-b97900612c09`, estimado 6.8 CU, costo real **6.8 CU**; balance del
  workspace **306.23363 -> 299.43363 CU**). Sin guidance file (v22 reuse-notes: el LoRA rechaza
  la imagen de concepto como reference_image; la corrida es prompt + reference_sets).
  Prompt exacto:

  > Horizontal 16:9 mobile game power-up selection screen background, MatchBallance style. Deep plum and ink ground (#1A0A0F, #251720, #432C46). Neon liquid swirl line-art and splats concentrated on the left and right edges and the four corners: hot magenta (#D91456), tangerine orange (#F17B10), teal (#09A9B0, #6FC8C7), plum-violet blobs, sparkles and specks. Keep the central 70% (wide horizontal band across the middle) dark and free for chrome. No character, no text, no letters, no logo, no UI, no cards, no orbs, no plate, no ring, no buttons, no frame, no border.

  Candidatos (metricas medidas con Pillow; centro = banda central 70% x 50%; blob = pixeles
  saturados; bordes = tiras laterales 12%): **A** `4ea9b49a-b1e3-4899-b047-4a0bc645f17f` centro
  (46.8,13.1,50.0) blob 0.009, bordes 0.471, esquinas naranja/teal/teal/violeta;
  **B** `c250a2bf-4c75-4f52-b474-68f1d33301ff` centro (43.0,12.6,42.6) blob 0.004, bordes 0.424,
  pluma magenta abajo-centro que invade la zona de las pills; **C** `de45588d-8f50-4523-8ec4-c7d0555b319e`
  centro (74.9,22.7,49.8) blob 0.234, bordes 0.314 (salpicadura horizontal que cruza el centro:
  descartado); **D** `fc371b54-95e9-44bb-a1e3-8dbd74e06c9c` centro (48.2,13.2,53.2) blob 0.04,
  bordes 0.508, densidad solo en sup-izq y abajo-der (2 esquinas oscuras). **Elegido A**:
  centro 70% calmo y oscuro, densidad en bordes y 4 esquinas, ground estable en las probes
  inferiores. Copia byte a byte en `Docs/art/ui/powerups/approved/ui_powerups_backdrop_01.png`
  (PNG RGB 1920x1080; sha256 `5db657bb13a56e12...`). Los 4 candidatos viven en
  `Docs/art/evidence/concepts/v39/`.
- **SVG** (sin `<text>` ni `<image>`; paths/circles/ellipses/gradients; paleta ink `#1A0A0F`,
  plum `#3A2334/#382739/#2D1A2B`, magenta `#D91456`, naranja `#F17B10`, teal `#09A9B0/#6FC8C7`,
  bone `#FBE6D3`):
  - `ui_powerups_title_plate_01` (840x150): placa redondeada rx 42 con contorno ink w 6, cuerpo
    gradiente `#3A2334 -> #2D1A2B`, gloss superior bone alpha .06, rim interno plum; acentos
    neon en las esquinas bajas (barra magenta `#D91456` izq en px 16..52, barra teal `#09A9B0`
    der en px 788..824, y ~124..130) + specks en esquinas sup; **zonas planas** para el logo
    (px 25..215, y 56..94) y el TMP titulo (px 230..770, y 30..120); transparente fuera.
  - `ui_powerups_row_halo_01` (1400x420): arcos punteados concentricos (elipses anchas) teal
    `#09A9B0` w 6 rx 640 ry 168 (alpha .85), magenta `#D91456` w 5 rx 568 ry 144 (alpha .70),
    bone `#FBE6D3` w 3 rx 496 ry 118 (alpha .45), teal w 4 rx 424 ry 92 (alpha .55); corchetes
    laterales (magenta izq / teal der, w 9) + destellos; centro transparente.
  - `ui_powerups_player_panel_01` (700x400): panel rx 34 con contorno ink w 7, cuerpo gradiente
    `#382739 -> #2D1A2B`, bokeh plum/magenta/naranja muy suave en las 4 esquinas (alpha
    .12-.18, recortado al cuerpo), rim interno teal `#09A9B0` w 3 alpha .55, recuadro interno
    x 20..680 y 20..380 plano oscuro `#2A1829` para avatar/nombre; transparente fuera.
  - `ui_powerups_vs_01` (190x190): burst de 8 puntas ink `#1A0A0F` centro (95,95) r outer 89 /
    inner 40, borde naranja `#F17B10` w 5; burst interno r 56/25 `#2E1220`; nucleo radial
    naranja->magenta; 2 slashes cruzados bone `#FBE6D3` w 9; **sin letras**.
  - Rasters con Google Chrome 159.0.8154.112 headless --screenshot
    (--default-background-color=00000000, --force-device-scale-factor=1) (wrapper HTML en
    `Temp/svg-raster-powerups/` con `<img>` a tamano exacto): RGBA8, tamano exacto @2x, 4
    esquinas alpha 0; cobertura opaque (alpha 255): title_plate 97.0%, row_halo 0.1% (alpha
    max 255, dashed), player_panel 98.4%, vs 35.5%; bbox no vacio 98.4% / 81.3% / 98.8% /
    92.8% (>= 20%).

## Nodos (6)

`component "Image"`, `field "m_Sprite"`, `file_id_ref 21300000`, `color [1,1,1,1]`,
`preserveAspect` 1 (0 en los paneles de jugador, que llenan exacto su celda 700x400); sin
`button` ni `label` (decorativo, raycast 0 via `expected_fields`).

| Nodo | Pieza | GO | path | file_id (Image) | Rect (canvas) |
|---|---|---|---|---|---|
| N1 | `ui_powerups_backdrop_01` | `1715925113` | `Canvas/BG` | `1715925115` | full-stretch anchors `(0,0)-(1,1)`, pos `(0,0)`, sizeDelta `(0,0)`, pivot `.5` + `AspectRatioFitter` `1975300031` EnvelopeParent (mode 4) ratio `1.7777778` |
| N2 | `ui_powerups_title_plate_01` | `1975300001` | `Canvas/Filter/TitlePlate` | `1975300004` | anchors `.5`, pos `(0,342)`, sizeDelta `(840,150)`, pivot `.5` |
| N3 | `ui_powerups_row_halo_01` | `1975300011` | `Canvas/Filter/RowHalo` | `1975300014` | anchors `.5`, pos `(0,30)`, sizeDelta `(1400,420)`, pivot `.5` |
| N4 | `ui_powerups_player_panel_01` | `887745629` | `Canvas/Filter/ShowProfile/Scroll View/Viewport/Content/Profile` | `887745631` | anchors `(0,0)-(0,0)`, pos `(0,0)`, sizeDelta `(0,0)`, pivot `.5` (celda GridLayout 700x400 -> centro -375, 0) |
| N5 | `ui_powerups_player_panel_01` | `977945357` | `Canvas/Filter/ShowProfile/Scroll View/Viewport/Content/Profile (1)` | `977945359` | anchors `(0,0)-(0,0)`, pos `(0,0)`, sizeDelta `(0,0)`, pivot `.5` (celda -> centro +375, 0) |
| N6 | `ui_powerups_vs_01` | `1975300021` | `Canvas/Filter/ShowProfile/VsBurst` | `1975300024` | anchors `.5`, pos `(0,0)`, sizeDelta `(190,190)`, pivot `.5` |

Extremos del contenido: x -725..725, y -390..417. Canvas visible por tamano (match 0): 1900x900,
1900x1068.75 (1600x900), 1900x876.92 (1950x900) -> zona segura comun `1950x900` (x +-950,
y +-438.46): margen >= 21 vertical y >= 225 horizontal.

## Geometria y jerarquia (P2)

- `CanvasScaler 1077409270`: `m_ReferenceResolution {x: 1900, y: 900}` (m_MatchWidthOrHeight 0,
  m_ScreenMatchMode 0, m_UiScaleMode 1 ya presentes). `LetterBoxer 1031605174`: `x 19`, `y 9`
  (`referenceMode 0`; width 960/height 540 sin uso).
- `BG` (`1715925113`): RT `1715925114` pasa a full-stretch (anchors `(0,0)-(1,1)`, pos `(0,0)`,
  sizeDelta `(0,0)`, pivot `.5`); Image `1715925115` sprite -> backdrop, `m_RaycastTarget 0`;
  se agrega `AspectRatioFitter` `1975300031` (script `86710e43...`): `m_AspectMode 4`
  (EnvelopeParent), `m_AspectRatio 1.7777778`, `m_Enabled 1`, referenciado en `m_Component` de
  `1715925113`. El `PlayableDirector` `1077409268` solo hace Activation Track sobre `BG`.
- `Filter` (`2128185473`): RT `2128185474` full-stretch (pos 0,0 size 0,0) para que
  Filter-local == canvas; `m_Children` back->front: `[1975300012 (RowHalo), 1975300002
  (TitlePlate), 333017794 (ShowProfile), 7700000301 (prefab RT)]`. TitlePlate va ANTES del
  prefab instanciado: si queda despues, la placa tapa el TMP H1 "Elegi tus power-ups" del
  prefab (el design omitia TitlePlate de la lista; corregido en P3 tras el smoke Play).
  Image `2128185475` -> `m_Enabled 0` (velo dim off; backdrop opaco).
- `Title` (`1080928503`): en `PvPPowerUps.unity` es hijo de `Canvas` (RT `1077409272`, se
  dibuja encima de `Filter`: el logo queda sobre la placa); se conserva su padre real de la
  escena (el design lo asumia bajo `Filter`). RT `1080928504` anchors `.5/.5`, pos `(-300,342)`,
  sizeDelta `(190,38)`, pivot `.5`; Image `1080928505` conserva `GameTitle` (`da6c5630...`) con
  `m_RaycastTarget 0`, `m_PreserveAspect 1`. Queda dentro de la placa (placa local x -420..420:
  logo -395..-205) y es visible en ambas fases ("placa de marca").
- `TitlePlate` (`1975300001`, hijo de `Filter`, antes de `ShowProfile`): RT `1975300002` anchors
  `.5`, pos `(0,342)`, sizeDelta `(840,150)`, pivot `.5`; Image `1975300004` pieza placa.
- `RowHalo` (`1975300011`, hijo de `Filter`, primero en `m_Children`): RT `1975300012` anchors
  `.5`, pos `(0,30)`, sizeDelta `(1400,420)`, pivot `.5`; Image `1975300014` pieza halo. GO de
  escena siempre activo debajo de `ShowProfile` y del prefab: sirve de escenario a ambas fases.
- `ShowProfile` (`333017793`): RT `333017794` full-stretch; `m_Children` back->front:
  `[1121244001 (Scroll View), 1975300022 (VsBurst), 2108906709 (Text (TMP) Vs)]`.
  CanvasGroup `333017795` alpha 1 (runtime lo anima via `ShowProfileInLobby`).
- `Scroll View` (`1121244000`): RT `1121244001` full-stretch (sin cambio); Image `1121244003`
  -> `m_Enabled 0` (caja translucent legacy; el backdrop la reemplaza); ScrollRect `1121244002`
  intacto (horizontal/vertical 0, movementType 0).
- `Viewport` (`2106955471`, **desviacion necesaria**): RT `2106955472` estaba colapsado en la
  escena original (anchors `(0,0)-(0,0)`, size `0`, pivot `(0,1)` — layout portrait legacy); con
  el `Mask` `2106955474` recortaba las cards a 0x0. Pasa a full-stretch (anchors `(0,0)-(1,1)`,
  pos `(0,0)`, sizeDelta `(0,0)`, pivot `.5`) para cumplir "viewport full canvas" (AD-9) y que
  las cards se vean en una fila. Mask `2106955473/74/75` y ScrollRect intactos.
- `Content` (`820838894`): RT `820838895` stretch al Viewport (anchors `(0,0)-(1,1)`, pos 0,
  size 0, pivot `(0,1)`), sin cambio; `GridLayoutGroup 820838897` -> `m_StartAxis 0`
  (Horizontal), `m_ConstraintCount 2` (FixedColumnCount 2); se conservan `m_CellSize 700x400`,
  `m_Spacing 50x150`, padding 50, `m_ChildAlignment 4` (MiddleCenter) -> 2 celdas en una fila
  centradas en x +-375, y 0. `ContentSizeFitter 820838896` sigue deshabilitado.
- Paneles: Image `887745631` (`Profile`) y `977945359` (`Profile (1)`) -> pieza
  `ui_powerups_player_panel_01`, `m_Type 0`, `m_PreserveAspect 0`, `m_RaycastTarget 0`
  (BGProfile `72ed9a9c...` deja de estar en esta escena; sigue en Lobby/HeroPrefab).
  Avatares: Image `1313802271` (`PlayerAvatar` `80793527...`) y `740925879` (`NpcAvatar`
  `996c4027...`) conservados, `m_RaycastTarget 0`. TMPs `1619928936` ("Player") y `2019718525`
  ("Player 2"): `m_text` intacto, `m_RaycastTarget 0`, `m_fontColor` bone-light
  `(0.9843137, 0.9019608, 0.827451, 1)` rgba `4226208767`; S1c: brand font MatchBallance
  Display SDF (`m_fontAsset` `{fileID: 11400000, guid: e8d387e46e6028b44be7d3f70cf99724, type:
  2}`, `m_sharedMaterial` default de marca `{fileID: 2606188074476775290, guid:
  e8d387e46e6028b44be7d3f70cf99724, type: 2}`, `m_fontStyle 0`), tamanos SIN retune (36/36).
- `Vs` TMP (`2108906708` / RT `2108906709` / TMP `2108906710`): RT anchors `.5`, pos
  `(0,20)`, sizeDelta `(200,50)`, pivot `.5`; `m_text "Vs"` intacto, `m_fontSize 80`,
  `m_RaycastTarget 0`, `m_fontColor` bone-light rgba `4226208767`; S1c: brand font
  (`m_fontAsset` + `m_sharedMaterial` de marca, `m_fontStyle 0`), 80pt sin retune.
- `VsBurst` (`1975300021`, hijo de `ShowProfile`, entre Scroll View y el TMP Vs): RT
  `1975300022` anchors `.5`, pos `(0,0)`, sizeDelta `(190,190)`, pivot `.5`; Image
  `1975300024` pieza burst (sin letras; el TMP "Vs" va encima).
- PrefabInstance `7700000300` (selector): `m_Modifications` se reduce a **solo**
  `{target: 2128185475, propertyPath: m_Enabled, value: 0}`; se ELIMINAN los 13 overrides de
  colapso (748124563 x2, 902402375 x2, 1145579020 x2, 1271611697 x4, 1548519319 x2,
  1975291590 x1). Resto de la instancia (parent `2128185474`, stripped RT `7700000301`,
  stripped MB `7700000302`) intacto.
- Docs nuevos: 3 GOs (layer 5, activos: `TitlePlate`, `RowHalo`, `VsBurst`; `m_Component`
  `[RT, CanvasRenderer, Image]`), RT anchors `.5`, pivot `.5`, CanvasRenderer
  `m_CullTransparentMesh 1`, Image script `fe87c0e1...`, sprite `{fileID: 21300000, guid:
  <hex>, type: 3}`, color blanco, `m_Type 0`, `m_PreserveAspect 1`, `m_RaycastTarget 0`; y el
  fitter `1975300031` agregado a `m_Component` de `BG 1715925113`.
- Intactos: Canvas `1077409271`, Canvas RT `1077409272`, GraphicRaycaster `1077409269`,
  PlayableDirector `1077409268` (binding `BG 1715925113`), AudioSource `1077409267`, EventSystem
  `1117450634-637`, Main Camera `1031605170-177`, Rules `1427324112-115` (ShowProfileInLobby
  `profileCanvasGroup 333017795`; PvPPowerUpsScreen `showProfileInLobby 1427324114`,
  `powerUpsSelectionPanel 7700000302`, `profileHoldSeconds 1.2`), Slider `214816617` subtree
  (inactivo), scrollbars de ShowProfile, transition `1380429308`, SceneRoots.

## Invariantes

- `forbidden_guids_in_scene`: `ed2b35ab1ba9db746b58a772e9f3c4f8` (`BG.jpeg`,
  `ui_menu_bg_01`) y `72ed9a9c8bdcf0b4f8fabcca045d8855` (`BGProfile`,
  `ui_menu_panel_profile_01`). `GameTitle` `da6c56300fee4054280942410aef5e4b` y los avatares
  `80793527c4e2c0843a5ef10a262777f6` / `996c402736a5ed84ebf2d7f809bef329` **no** se prohiben
  (se conservan).
- `canvases`: `[{go 1077409266, order 1, camera 1031605171, plane 100, scaler [1900, 900, 0]}]`.
- `tap_sfx_markers: []`, `inactive_gos: []`.
- `preserve_docs`: **141** = 130 existentes + 13 nuevos (`1975300001-004, 011-014, 021-024,
  031`) - 2 stripped (`7700000301`, `7700000302`).
- `expected_fields`: valores exactos del YAML tras P2 (ver bloque json): scaler 1900x900 match
  0, LetterBoxer x19 y9, BG RT full-stretch + Image backdrop raycast 0 + fitter 4/1.7777778,
  Filter RT full-stretch + Image enabled 0, Title RT (-300,342) 190x38 + Image GameTitle raycast
  0, ShowProfile RT full-stretch, GridLayout Horizontal / FixedColumnCount 2 / 700x400 / 50x150
  / MiddleCenter, paneles Image (pieza, type 0, preserveAspect 0, raycast 0), Scroll View Image
  enabled 0, Viewport RT full-stretch, avatares raycast 0 + sprites conservados, TMPs Player /
  Player 2 / Vs (raycast 0, bone-light rgba 4226208767, Vs 80pt, RT (0,20) 200x50; S1c: brand
  font `m_fontAsset` + `m_sharedMaterial`), rules,
  y por cada nodo nuevo GO activo (layer 5, nombre), RT (father, anchors, pos, size, pivot) e
  Image (raycast 0, sprite, type 0, preserveAspect 1, color blanco).
- Sin `sprite_fields` (todas las referencias de piezas son `nodes[].field = m_Sprite`).
- `m_fontColor32.rgba` se fija a **4226208767** (`0xFBE6D3FF`, bone-light real); el design
  anotaba 4294698707 con el orden de bytes invertido (misma desviacion que matching).

## Capture

- `fresh_dir "Temp/screen-captures/powerups"`, `baseline_dir "Docs/art/verify/powerups/capture"`,
  `sizes ["1900x900","1600x900","1950x900"]`, `diff {pixel_tolerance 16, bad_ratio_max 0.005,
  mean_abs_max 2.0}`; sin hashes de captura (DRL-4).
- Estados (2):
  - `powerups_profile`: `show [1077409266, 333017793]` (Canvas + ShowProfile), `hide []`. En
    edit-mode: backdrop, logo + placa, halo detras, perfil VS horizontal (paneles 700x400 en
    x +-375, avatares/nombres, burst VS con "Vs" encima). El prefab instanciado (alpha 0,
    Confirm/Cancel inactivos, 0 tiles) no se dibuja.
  - `powerups_selector`: `show [1077409266]`, `hide [333017793]`. En edit-mode: backdrop, logo +
    placa, halo (visible completo). El contenido del prefab (titulo H1, fila de tiles, pills) no
    se dibuja en edit-mode (declarado, AD-2) y no hay BG.jpeg ni BGProfile.
- Probes (18 entradas = 7 "both" en los 2 estados + 4 solo profile) en unidades de canvas
  centradas; el kit v1.4 las mapea con `s = W/1900` (`refW 1900, refH 900, match 0`). Los rects
  nominales se midieron sobre la compuesta y se afinan sobre los 3 baselines reales en P3
  (ver `Docs/art/verify/powerups/README.md`):

| # | Estado | Que | rect | rgb | min |
|---|---|---|---|---|---|
| 1 | both | backdrop ground abajo-izq | `[-300,-330,40,20]` | r 30..70, g 4..28, b 34..74 | 0.90 |
| 2 | both | backdrop ground abajo-der | `[300,-330,40,20]` | r 30..74, g 4..26, b 36..78 | 0.90 |
| 3 | both | backdrop blob magenta esquina sup-der | `[830,380,30,20]` | r 90..250, g 0..70, b 40..125 | 0.45 |
| 4 | both | placa titulo cuerpo plano central | `[0,342,30,12]` | r 34..70, g 20..48, b 34..68 | 0.90 |
| 5 | both | placa acento teal esquina baja der | `[386,290,14,6]` | r 0..60, g 110..200, b 120..200 | 0.80 |
| 6 | both | placa acento magenta esquina baja izq | `[-400,289,16,4]` | r 150..255, g 5..70, b 40..125 | 0.60 |
| 7 | both | halo arco teal punteado, hueco central | `[-34,196,24,8]` | r 0..70, g 110..200, b 120..210 | 0.45 |
| 8 | profile | panel jugador izq cuerpo plano | `[-375,160,24,10]` | r 34..54, g 16..34, b 33..52 | 0.90 |
| 9 | profile | panel jugador der cuerpo plano | `[375,160,24,10]` | r 34..54, g 16..34, b 33..52 | 0.90 |
| 10 | profile | panel jugador izq rim teal interno | `[-711,0,4,10]` | r 10..70, g 50..160, b 60..170 | 0.35 |
| 11 | profile | burst VS borde naranja punta superior | `[0,80,12,8]` | r 160..255, g 60..160, b 0..80 | 0.55 |

## Desviaciones declaradas

- **0 C# runtime** (AD-15): sin `Screen.orientation = LandscapeLeft` en `PvPPowerUpsScreen.cs`;
  el layout es horizontal por CanvasScaler 1900x900 match 0 + LetterBoxer x19 y9; en un
  dispositivo portrait por defecto se vera como banda 19:9 centrada (documentado en README).
- **Viewport de ShowProfile** (`2106955472`): la escena original lo tenia 0x0 (anchors 0,0 /
  size 0) con `Mask` — recortaba las cards a nada en horizontal. Pasa a full-stretch para
  cumplir "viewport full canvas" (AD-9); `Mask`/`ScrollRect`/`Content` intactos. `Content`
  mantiene su pivot `(0,1)` y anchors stretch; `GridLayoutGroup` centra las 2 celdas en el
  canvas (MiddleCenter).
- **Conteo de docs**: 13 nuevos (3 GOs x 4 + fitter) -> 130 -> 143; `preserve_docs` 141 (el
  design decia 9/139 por error aritmetico; los 2 stripped de la instancia no tienen owner
  GameObject y el gate los rechazaria como `INVARIANT-PRESERVE`).
- **`Title` bajo `Canvas`**: `1080928504.m_Father` es `1077409272` (Canvas RT) en la escena
  real, no `Filter` como anotaba el design; se conserva (logo por encima de la placa).
- **`Filter` RT del prefab** (`2128185474`): pasa a full-stretch (pos 0,0 size 0,0) para que
  el TMP titulo en (80,342) caiga exacto sobre la placa (`page-center == canvas-center`); en
  ambas escenas su Image esta deshabilitada por override (m_Enabled 0).
- **Grilla Flexible**: `m_Constraint 0` (Flexible) con `m_ConstraintCount 1` irrelevante;
  hasta 5 celdas por fila en el ancho 1560 (hoy 0..4 tiles).
- **Fila de tiles alineada arriba en el row container**: `ContentSizeFitter` (vertical
  PreferredSize) reduce `Content` a 330 de alto (1 fila) y el `ScrollRect` normaliza
  `anchoredPosition.y` a 0 (ancla superior): las celdas quedan centradas horizontalmente en
  x 375/645/915/1185 (4 tiles) con centro y = **65** (no 30), ocupando y -100..230 dentro del
  row container 1560x400 en (0,30) (y -170..230); el halo (0,30) 1400x420 sigue enmarcando la
  fila. Se probo bajar `Content` a y -35 (centro 30) pero el `ScrollRect` lo clampa a 0; se
  conserva el valor del design (pos 0,0).
- **TitlePlate antes del prefab**: `Filter.m_Children` = [RowHalo, TitlePlate, ShowProfile,
  prefab RT] (ver arriba); con la placa al final el TMP H1 del prefab quedaba oculto en el
  smoke Play.
- **rgba bone-light/ink**: `4226208767` real (design anotaba 4294698707 ARGB).
- **Interior del selector no capturable** (AD-2): el prefab instanciado tiene CanvasGroup alpha
  0 serializado, Confirm/Cancel inactivos y 0 tiles en edit-mode; las baselines cubren backdrop,
  placa + logo, halo y perfil VS. Prefab restilado ungated (probes grep + smoke Play).
- **4 vs 5 cartas** (AD-16): `AllPowerUps.asset` lista 4 power-ups (Joker, Lead, Ray, Ice); el
  shell existe pero no esta configurado. La grilla Flexible de 1 fila admite 5 si se configura;
  hoy 0..4 tiles segun inventario. No se toca configuracion ni gameplay.
- **Lobby interino** (AD-14): `Lobby.unity` embebe el mismo prefab (instancia `7700000300`, solo
  override Filter m_Enabled 0) y no se toca; hereda el selector horizontal dentro de su canvas
  aun vertical 900x1900 -> Page 900x426 centrado, fila de 1050u y pills +-510u recortadas por
  el borde. Aceptado y coordinado: el change lobby (siguiente) consume el selector horizontal.
  `MainMenu.unity` tiene la instancia `7700000200` inactiva: sin impacto.
- **Concepto horizontal**: definido por el design como composicion [backdrop Layer + piezas
  SVG + logo] (`v39/powerups_horizontal_concept.png`, estado profile; `powerups_horizontal_concept_selector.png`
  estado selector sin paneles ni burst), no como jpg AI previo; el jpg vertical
  `v13/powerups.jpg` solo aporta lenguaje visual.
- **`m_text` no-ASCII**: "Elegí tus power-ups" vive en el prefab (fuera de la escena); el gate
  cubre "Player", "Player 2" y "Vs" por `expected_fields` y la captura.

```json
{
  "version": 1,
  "screen": "powerups",
  "art_dir": "PowerUps",
  "scene": "Assets/Scenes/PvPPowerUps.unity",
  "reference": {
    "concept": "Docs/art/evidence/concepts/v39/powerups_horizontal_concept.png",
    "wave": "v39"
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
      "id": "ui_powerups_backdrop_01",
      "output": "Assets/Art/UI/PowerUps/ui_powerups_backdrop_01.png",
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
          "workflow": "run_model (base_model flux auto-picked, LoRA matchballance-style-v1 applied, modality image, 1920x1080, batch_size 4, reference Docs/art/evidence/concepts/v13/powerups.jpg, session 8c659111-d002-4776-b0ae-726c550072d3, inference 6aea4091-ec55-4970-a1c1-b97900612c09)",
          "prompt": "Horizontal 16:9 mobile game power-up selection screen background, MatchBallance style. Deep plum and ink ground (#1A0A0F, #251720, #432C46). Neon liquid swirl line-art and splats concentrated on the left and right edges and the four corners: hot magenta (#D91456), tangerine orange (#F17B10), teal (#09A9B0, #6FC8C7), plum-violet blobs, sparkles and specks. Keep the central 70% (wide horizontal band across the middle) dark and free for chrome. No character, no text, no letters, no logo, no UI, no cards, no orbs, no plate, no ring, no buttons, no frame, no border.",
          "candidate_asset_id": "4ea9b49a-b1e3-4899-b047-4a0bc645f17f",
          "cu_cost": 6.8,
          "concept": "v13/powerups.jpg"
        },
        "approved_piece": "Docs/art/ui/powerups/approved/ui_powerups_backdrop_01.png",
        "approved_sha256": "5db657bb13a56e1263c2a68cce2a81240fe46ec92a75c94d447694880dce0ef5",
        "approval": {
          "state": "approved",
          "approved_by": "maintainer (auto-delegated)",
          "date": "2026-12-20",
          "review_url": "https://luisplata.github.io/MatchBall/v40/powerups_backdrop_preview.png"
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
      "id": "ui_powerups_title_plate_01",
      "output": "Assets/Art/UI/PowerUps/ui_powerups_title_plate_01.png",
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
          "source": "Docs/art/ui/powerups/src/ui_powerups_title_plate_01.svg",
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
        "approved_piece": "Docs/art/ui/powerups/approved/ui_powerups_title_plate_01@2x.png",
        "approved_sha256": "b8dd3abc77379a19f8717ee7f65990fc15635e7660f71f4b3a66e5cb99a207c1",
        "approval": {
          "state": "approved",
          "approved_by": "maintainer (auto-delegated)",
          "date": "2026-12-20",
          "review_url": "https://luisplata.github.io/MatchBall/v40/powerups_title_plate_preview_2x.png"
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
      "id": "ui_powerups_row_halo_01",
      "output": "Assets/Art/UI/PowerUps/ui_powerups_row_halo_01.png",
      "px": [
        1400,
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
          "source": "Docs/art/ui/powerups/src/ui_powerups_row_halo_01.svg",
          "viewBox": "0 0 1400 420"
        },
        "raster": {
          "tool": "Google Chrome 159.0.8154.112 headless --screenshot (--default-background-color=00000000, --force-device-scale-factor=1)",
          "viewport": [
            2800,
            840
          ],
          "approved_px": [
            2800,
            840
          ],
          "scale": "2x"
        },
        "approved_piece": "Docs/art/ui/powerups/approved/ui_powerups_row_halo_01@2x.png",
        "approved_sha256": "11aefba10bd623b5a65499581a92d4061e2930a52f71cf3dcbc23c07d62ba847",
        "approval": {
          "state": "approved",
          "approved_by": "maintainer (auto-delegated)",
          "date": "2026-12-20",
          "review_url": "https://luisplata.github.io/MatchBall/v40/powerups_row_halo_preview_2x.png"
        }
      },
      "build": {
        "op": "fit",
        "fit": "cover",
        "resample": "lanczos",
        "to": [
          1400,
          420
        ]
      }
    },
    {
      "id": "ui_powerups_player_panel_01",
      "output": "Assets/Art/UI/PowerUps/ui_powerups_player_panel_01.png",
      "px": [
        700,
        400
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
          "source": "Docs/art/ui/powerups/src/ui_powerups_player_panel_01.svg",
          "viewBox": "0 0 700 400"
        },
        "raster": {
          "tool": "Google Chrome 159.0.8154.112 headless --screenshot (--default-background-color=00000000, --force-device-scale-factor=1)",
          "viewport": [
            1400,
            800
          ],
          "approved_px": [
            1400,
            800
          ],
          "scale": "2x"
        },
        "approved_piece": "Docs/art/ui/powerups/approved/ui_powerups_player_panel_01@2x.png",
        "approved_sha256": "f8e4668d0211689f54d0e4dfb1a4532a0695fad754519fba71bd2f7e8a710d11",
        "approval": {
          "state": "approved",
          "approved_by": "maintainer (auto-delegated)",
          "date": "2026-12-20",
          "review_url": "https://luisplata.github.io/MatchBall/v40/powerups_player_panel_preview_2x.png"
        }
      },
      "build": {
        "op": "fit",
        "fit": "cover",
        "resample": "lanczos",
        "to": [
          700,
          400
        ]
      }
    },
    {
      "id": "ui_powerups_vs_01",
      "output": "Assets/Art/UI/PowerUps/ui_powerups_vs_01.png",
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
          "source": "Docs/art/ui/powerups/src/ui_powerups_vs_01.svg",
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
        "approved_piece": "Docs/art/ui/powerups/approved/ui_powerups_vs_01@2x.png",
        "approved_sha256": "ba066a2885bd84df2a4147031811ab82a75e487b71d48c056371de5278c7ac56",
        "approval": {
          "state": "approved",
          "approved_by": "maintainer (auto-delegated)",
          "date": "2026-12-20",
          "review_url": "https://luisplata.github.io/MatchBall/v40/powerups_vs_preview_2x.png"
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
    }
  ],
  "nodes": [
    {
      "piece": "ui_powerups_backdrop_01",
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
        "component": 1975300031,
        "aspectMode": 4,
        "aspectRatio": 1.7777778
      }
    },
    {
      "piece": "ui_powerups_title_plate_01",
      "go": 1975300001,
      "path": "Canvas/Filter/TitlePlate",
      "component": "Image",
      "file_id": 1975300004,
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
      "piece": "ui_powerups_row_halo_01",
      "go": 1975300011,
      "path": "Canvas/Filter/RowHalo",
      "component": "Image",
      "file_id": 1975300014,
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
          30
        ],
        "sizeDelta": [
          1400,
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
      "preserveAspect": 1
    },
    {
      "piece": "ui_powerups_player_panel_01",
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
      "piece": "ui_powerups_player_panel_01",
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
      "piece": "ui_powerups_vs_01",
      "go": 1975300021,
      "path": "Canvas/Filter/ShowProfile/VsBurst",
      "component": "Image",
      "file_id": 1975300024,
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
    }
  ],
  "invariants": {
    "forbidden_guids_in_scene": [
      "ed2b35ab1ba9db746b58a772e9f3c4f8",
      "72ed9a9c8bdcf0b4f8fabcca045d8855"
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
      1427324115,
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
      1975300001,
      1975300002,
      1975300003,
      1975300004,
      1975300011,
      1975300012,
      1975300013,
      1975300014,
      1975300021,
      1975300022,
      1975300023,
      1975300024,
      1975300031,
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
        "m_Sprite": "guid:15553868fe293c675eb0215fa56ea5b3",
        "m_Type": "0",
        "m_PreserveAspect": "1",
        "m_Color": "{r: 1, g: 1, b: 1, a: 1}"
      },
      "1975300031": {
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
        "m_CellSize": "{x: 700, y: 400}",
        "m_Spacing": "{x: 50, y: 150}",
        "m_Constraint": "1",
        "m_ConstraintCount": "2"
      },
      "887745631": {
        "m_RaycastTarget": "0",
        "m_Sprite": "guid:1351379ba69c47e1265e76dc24abea23",
        "m_Type": "0",
        "m_PreserveAspect": "0"
      },
      "977945359": {
        "m_RaycastTarget": "0",
        "m_Sprite": "guid:1351379ba69c47e1265e76dc24abea23",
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
      "1313802271": {
        "m_RaycastTarget": "0",
        "m_Sprite": "guid:80793527c4e2c0843a5ef10a262777f6"
      },
      "740925879": {
        "m_RaycastTarget": "0",
        "m_Sprite": "guid:996c402736a5ed84ebf2d7f809bef329"
      },
      "1619928936": {
        "m_RaycastTarget": "0",
        "m_fontColor": "{r: 0.9843137, g: 0.9019608, b: 0.827451, a: 1}",
        "rgba": "4226208767",
        "m_text": "Player",
        "m_fontAsset": "{fileID: 11400000, guid: e8d387e46e6028b44be7d3f70cf99724, type: 2}",
        "m_sharedMaterial": "{fileID: 2606188074476775290, guid: e8d387e46e6028b44be7d3f70cf99724, type: 2}"
      },
      "2019718525": {
        "m_RaycastTarget": "0",
        "m_fontColor": "{r: 0.9843137, g: 0.9019608, b: 0.827451, a: 1}",
        "rgba": "4226208767",
        "m_text": "Player 2",
        "m_fontAsset": "{fileID: 11400000, guid: e8d387e46e6028b44be7d3f70cf99724, type: 2}",
        "m_sharedMaterial": "{fileID: 2606188074476775290, guid: e8d387e46e6028b44be7d3f70cf99724, type: 2}"
      },
      "2108906709": {
        "m_AnchorMin": "{x: 0.5, y: 0.5}",
        "m_AnchorMax": "{x: 0.5, y: 0.5}",
        "m_AnchoredPosition": "{x: 0, y: 20}",
        "m_SizeDelta": "{x: 200, y: 50}",
        "m_Pivot": "{x: 0.5, y: 0.5}"
      },
      "2108906710": {
        "m_RaycastTarget": "0",
        "m_fontSize": "80",
        "m_fontColor": "{r: 0.9843137, g: 0.9019608, b: 0.827451, a: 1}",
        "rgba": "4226208767",
        "m_text": "Vs",
        "m_fontAsset": "{fileID: 11400000, guid: e8d387e46e6028b44be7d3f70cf99724, type: 2}",
        "m_sharedMaterial": "{fileID: 2606188074476775290, guid: e8d387e46e6028b44be7d3f70cf99724, type: 2}"
      },
      "1427324114": {
        "profileCanvasGroup": "{fileID: 333017795}"
      },
      "1427324115": {
        "showProfileInLobby": "{fileID: 1427324114}",
        "powerUpsSelectionPanel": "{fileID: 7700000302}",
        "profileHoldSeconds": "1.2"
      },
      "1975300001": {
        "m_IsActive": "1",
        "m_Layer": "5",
        "m_Name": "TitlePlate"
      },
      "1975300002": {
        "m_Father": "{fileID: 2128185474}",
        "m_AnchorMin": "{x: 0.5, y: 0.5}",
        "m_AnchorMax": "{x: 0.5, y: 0.5}",
        "m_AnchoredPosition": "{x: 0, y: 342}",
        "m_SizeDelta": "{x: 840, y: 150}",
        "m_Pivot": "{x: 0.5, y: 0.5}"
      },
      "1975300004": {
        "m_RaycastTarget": "0",
        "m_Sprite": "guid:252d0f6caa86c9667abdcf46a9a2fb1a",
        "m_Type": "0",
        "m_PreserveAspect": "1",
        "m_Color": "{r: 1, g: 1, b: 1, a: 1}"
      },
      "1975300011": {
        "m_IsActive": "1",
        "m_Layer": "5",
        "m_Name": "RowHalo"
      },
      "1975300012": {
        "m_Father": "{fileID: 2128185474}",
        "m_AnchorMin": "{x: 0.5, y: 0.5}",
        "m_AnchorMax": "{x: 0.5, y: 0.5}",
        "m_AnchoredPosition": "{x: 0, y: 30}",
        "m_SizeDelta": "{x: 1400, y: 420}",
        "m_Pivot": "{x: 0.5, y: 0.5}"
      },
      "1975300014": {
        "m_RaycastTarget": "0",
        "m_Sprite": "guid:fd5432a0c3de3ac05459d1a189853884",
        "m_Type": "0",
        "m_PreserveAspect": "1",
        "m_Color": "{r: 1, g: 1, b: 1, a: 1}"
      },
      "1975300021": {
        "m_IsActive": "1",
        "m_Layer": "5",
        "m_Name": "VsBurst"
      },
      "1975300022": {
        "m_Father": "{fileID: 333017794}",
        "m_AnchorMin": "{x: 0.5, y: 0.5}",
        "m_AnchorMax": "{x: 0.5, y: 0.5}",
        "m_AnchoredPosition": "{x: 0, y: 0}",
        "m_SizeDelta": "{x: 190, y: 190}",
        "m_Pivot": "{x: 0.5, y: 0.5}"
      },
      "1975300024": {
        "m_RaycastTarget": "0",
        "m_Sprite": "guid:551e3834cb2351b4e3c225eeb8fa9352",
        "m_Type": "0",
        "m_PreserveAspect": "1",
        "m_Color": "{r: 1, g: 1, b: 1, a: 1}"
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
    "fresh_dir": "Temp/screen-captures/powerups",
    "baseline_dir": "Docs/art/verify/powerups/capture",
    "sizes": [
      "1900x900",
      "1600x900",
      "1950x900"
    ],
    "states": [
      {
        "id": "powerups_profile",
        "show": [
          1077409266,
          333017793
        ],
        "hide": []
      },
      {
        "id": "powerups_selector",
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
        "state": "powerups_profile",
        "rect": [
          -300,
          -330,
          40,
          20
        ],
        "rgb": [
          [
            30,
            70
          ],
          [
            4,
            28
          ],
          [
            34,
            74
          ]
        ],
        "min_fraction": 0.9,
        "why": "backdrop ground plum abajo-izq (compuesta 47,13,52)"
      },
      {
        "state": "powerups_selector",
        "rect": [
          -300,
          -330,
          40,
          20
        ],
        "rgb": [
          [
            30,
            70
          ],
          [
            4,
            28
          ],
          [
            34,
            74
          ]
        ],
        "min_fraction": 0.9,
        "why": "backdrop ground plum abajo-izq (compuesta 47,13,52)"
      },
      {
        "state": "powerups_profile",
        "rect": [
          300,
          -330,
          40,
          20
        ],
        "rgb": [
          [
            30,
            74
          ],
          [
            4,
            26
          ],
          [
            36,
            78
          ]
        ],
        "min_fraction": 0.9,
        "why": "backdrop ground plum abajo-der (compuesta 54,10,60)"
      },
      {
        "state": "powerups_selector",
        "rect": [
          300,
          -330,
          40,
          20
        ],
        "rgb": [
          [
            30,
            74
          ],
          [
            4,
            26
          ],
          [
            36,
            78
          ]
        ],
        "min_fraction": 0.9,
        "why": "backdrop ground plum abajo-der (compuesta 54,10,60)"
      },
      {
        "state": "powerups_profile",
        "rect": [
          830,
          380,
          30,
          20
        ],
        "rgb": [
          [
            90,
            250
          ],
          [
            0,
            70
          ],
          [
            40,
            125
          ]
        ],
        "min_fraction": 0.45,
        "why": "backdrop blob magenta esquina sup-der (compuesta 128,20,69; 0.59)"
      },
      {
        "state": "powerups_selector",
        "rect": [
          830,
          380,
          30,
          20
        ],
        "rgb": [
          [
            90,
            250
          ],
          [
            0,
            70
          ],
          [
            40,
            125
          ]
        ],
        "min_fraction": 0.45,
        "why": "backdrop blob magenta esquina sup-der (compuesta 128,20,69; 0.59)"
      },
      {
        "state": "powerups_profile",
        "rect": [
          0,
          342,
          30,
          12
        ],
        "rgb": [
          [
            34,
            70
          ],
          [
            20,
            48
          ],
          [
            34,
            68
          ]
        ],
        "min_fraction": 0.9,
        "why": "placa titulo cuerpo plano central (compuesta 51,32,48)"
      },
      {
        "state": "powerups_selector",
        "rect": [
          0,
          342,
          30,
          12
        ],
        "rgb": [
          [
            34,
            70
          ],
          [
            20,
            48
          ],
          [
            34,
            68
          ]
        ],
        "min_fraction": 0.9,
        "why": "placa titulo cuerpo plano central (compuesta 51,32,48)"
      },
      {
        "state": "powerups_profile",
        "rect": [
          386,
          290,
          14,
          6
        ],
        "rgb": [
          [
            0,
            60
          ],
          [
            110,
            200
          ],
          [
            120,
            200
          ]
        ],
        "min_fraction": 0.8,
        "why": "placa titulo acento teal esquina baja derecha (compuesta 10,165,173)"
      },
      {
        "state": "powerups_selector",
        "rect": [
          386,
          290,
          14,
          6
        ],
        "rgb": [
          [
            0,
            60
          ],
          [
            110,
            200
          ],
          [
            120,
            200
          ]
        ],
        "min_fraction": 0.8,
        "why": "placa titulo acento teal esquina baja derecha (compuesta 10,165,173)"
      },
      {
        "state": "powerups_profile",
        "rect": [
          -400,
          289,
          16,
          4
        ],
        "rgb": [
          [
            150,
            255
          ],
          [
            5,
            70
          ],
          [
            40,
            125
          ]
        ],
        "min_fraction": 0.6,
        "why": "placa titulo acento magenta esquina baja izquierda (compuesta 155,18,65; 0.69)"
      },
      {
        "state": "powerups_selector",
        "rect": [
          -400,
          289,
          16,
          4
        ],
        "rgb": [
          [
            150,
            255
          ],
          [
            5,
            70
          ],
          [
            40,
            125
          ]
        ],
        "min_fraction": 0.6,
        "why": "placa titulo acento magenta esquina baja izquierda (compuesta 155,18,65; 0.69)"
      },
      {
        "state": "powerups_profile",
        "rect": [
          -34,
          196,
          24,
          8
        ],
        "rgb": [
          [
            0,
            70
          ],
          [
            110,
            200
          ],
          [
            120,
            210
          ]
        ],
        "min_fraction": 0.45,
        "why": "halo arco teal punteado en el hueco central sobre el burst (compuesta 0.65; rect nominal [0,236] caia fuera del arco)"
      },
      {
        "state": "powerups_selector",
        "rect": [
          -34,
          196,
          24,
          8
        ],
        "rgb": [
          [
            0,
            70
          ],
          [
            110,
            200
          ],
          [
            120,
            210
          ]
        ],
        "min_fraction": 0.45,
        "why": "halo arco teal punteado en el hueco central sobre el burst (compuesta 0.65; rect nominal [0,236] caia fuera del arco)"
      },
      {
        "state": "powerups_profile",
        "rect": [
          -375,
          160,
          24,
          10
        ],
        "rgb": [
          [
            34,
            54
          ],
          [
            16,
            34
          ],
          [
            33,
            52
          ]
        ],
        "min_fraction": 0.9,
        "why": "panel jugador izq cuerpo plano (compuesta 42,24,41)"
      },
      {
        "state": "powerups_profile",
        "rect": [
          375,
          160,
          24,
          10
        ],
        "rgb": [
          [
            34,
            54
          ],
          [
            16,
            34
          ],
          [
            33,
            52
          ]
        ],
        "min_fraction": 0.9,
        "why": "panel jugador der cuerpo plano (compuesta 42,24,41)"
      },
      {
        "state": "powerups_profile",
        "rect": [
          -711,
          0,
          4,
          10
        ],
        "rgb": [
          [
            10,
            70
          ],
          [
            50,
            160
          ],
          [
            60,
            170
          ]
        ],
        "min_fraction": 0.35,
        "why": "panel jugador izq rim teal interno (compuesta 26,112,122; rect nominal de 6u mezclaba ink)"
      },
      {
        "state": "powerups_profile",
        "rect": [
          0,
          80,
          12,
          8
        ],
        "rgb": [
          [
            160,
            255
          ],
          [
            60,
            160
          ],
          [
            0,
            80
          ]
        ],
        "min_fraction": 0.55,
        "why": "burst VS borde naranja punta superior (compuesta 0.79)"
      }
    ]
  }
}
```
