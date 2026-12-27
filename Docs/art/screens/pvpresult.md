# Contrato de pantalla: Resultado PvP horizontal (Screen Kit v1.4, escena nueva `PvPResult`)

Pantalla **Resultado PvP local** (`Assets/Scenes/PvPResult.unity`, escena nueva, **buildIndex 7**)
del flujo `MainMenu` -> `PvPPowerUps` -> `Game` (PvP local vertical) -> **`PvPResult`** (horizontal)
-> `BallPass`. Regla cliente 2026-12-15: el flujo PvP se compone en **HORIZONTAL**, los dos
jugadores deben verse **enfrentados** y el ganador marcado **sin ambiguedad**; la aclaracion
2026-12-20 reserva el vertical para PvE (`Game` sigue vertical, HUD y tablero PvP intactos). Este
contrato es el documento de la pantalla: prosa para humanos + un unico bloque cercado json
(abajo) que `build_screen.py` consume y que `check_screen.py` valida (kit **v1.4** sin cambios:
probes en espacio de canvas derivados de `invariants.canvases[0].scaler = [1900, 900, 0]`,
`s = W/1900` en los 3 tamanos). El formato y las reglas viven en
`Docs/art/pipeline-ui-screens-v1.md`. Change SDD: `pvp-result`.

## Que cubre

- **Escena nueva** `Assets/Scenes/PvPResult.unity` (guid `ff5e3a2af3878a2f3ef5ca72755cb038`,
  **123 docs** al crearse, 0 altas/bajas sobre escenas existentes; **+12 docs** del change
  `resultados` en P2a = **135 docs**: `TitleText` `2084700301-304`, `BadgeLeft` `2084700311-314`,
  `BadgeRight` `2084700321-324`): los docs de settings (`1..4`) y el
  esqueleto de camara/eventos/Canvas (`1031605170-177`, `1117450634-637`, `1077409266/269-272`)
  se copian de `PvPPowerUps.unity`; Canvas `1077409266` con `CanvasScaler` `1077409270`
  (`1900x900`, match 0), `GraphicRaycaster` `1077409269`, `Canvas` `1077409271`
  (ScreenSpaceCamera, camara `1031605171`, plane 100, order 1), RT `1077409272`; Main Camera
  `1031605170` con `LetterBoxer` `1031605174` (`x 19`, `y 9`, `referenceMode 0`, `onAwake 1`,
  `onUpdate 1`); EventSystem `1117450634` con `InputSystemUIInputModule`; sin AudioSource,
  PlayableDirector, prefab instances ni GOs legacy. Raiz `Rules` `2084700251` con el
  `MonoBehaviour` `PvPResultScreen` `2084700253` (script guid
  `4c8472e55928580fdb2447bec79510da`).
- **12 piezas** en `Assets/Art/UI/PvpResult/` (1 backdrop Layer **1920x1080** = **6.8 CU** reales,
  1 corrida de 4 variantes, cap 24; + 11 SVG rasterizados @2x con Chrome headless = **0 CU**):
  title_plate 840x150, player_card_left/right 440x520, avatar_left/right 200x200, vs 190x190,
  score_pill 240x90, winner_glow 600x680, crown 150x104, card_dim 440x520 y btn_primary 520x140.
  Sin personajes ni texto horneado; el VS no tiene letras.
- **16 nodos** (`nodes`) + extras sin pieza (`Title` = logo compartido `GameTitle`, `NameLeft`,
  `NameRight`, `ScoreLeft`, `ScoreRight`, `VsText`, `Label`, padres `WinnerLeft`/`WinnerRight`,
  y del change `resultados` en P2a: `TitleText` headline `WINNER` en `TitlePlate`, `BadgeLeft` /
  `BadgeRight` `WINNER` dentro de `WinnerLeft`/`WinnerRight`):
  BG, TitlePlate, LeftCard, AvatarLeft, ScorePillLeft, RightCard, AvatarRight, ScorePillRight,
  VsBurst, GlowLeft, CrownLeft, DimRight, GlowRight, CrownRight, DimLeft y Continue. `Continue`
  declara `button` (transition 1, targetGraphic = Image de Continue, `m_OnClick.m_Calls []`,
  listener en `Awake`); CardLeft/CardRight/ScorePillLeft/ScorePillRight/Continue declaran `label`
  (TMP vivos).
- **Headline y badge del ganador (change `resultados`, P2a)**: `TitleText` TMP `"WINNER"` 64 pt
  bone-light `#FBE6D3` (`rgba 4226208767`) en la zona libre de `TitlePlate` (px 230..770; centro
  canvas `(80, 352)`, rect 520x110) con la brand font `MatchBallance Display SDF` (`m_fontAsset
  {fileID: 11400000, guid: e8d387e46e6028b44be7d3f70cf99724, type: 2}`, `m_sharedMaterial
  {fileID: 2606188074476775290, guid: e8d387e46e6028b44be7d3f70cf99724, type: 2}`); badges TMP
  `"WINNER"` 40 pt ink `#1A0E10` (`rgba 437129471`, `360x72`, raycast 0) hijos de `WinnerLeft`
  en `(-500, -286)` y de `WinnerRight` en `(500, -286)`, asi el estado activo
  `WinnerLeft`/`WinnerRight` (toggleado por `PvPResultScreen.Awake` y por los estados de captura
  existentes) muestra el badge solo sobre la tarjeta ganadora, sin C# adicional ni estados
  nuevos. Sin outline; fallback documentado si la SDF no renderizara: LiberationSans SDF bold
  conservando rect/pt/color. `ui_pvpresult_title_plate_01` no se toca (ya tenia la zona libre).
  Contraste medido en las baselines P3 del badge ink sobre la banda del aura: medio ~3.0-3.2:1
  (umbral AA de texto grande = 3:1; 40 pt bold), ~5.4:1 en el cuarto claro y ~9:1 en el 20% mas
  claro; la franja superior del glifo toca la zona oscura de la banda (ver README). Se mantiene
  ink segun design R4 y se documenta la medicion.
- **2 estados** (`pvpresult_left_wins`, `pvpresult_right_wins`) x **3 tamanos** horizontales
  (`1900x900`, `1600x900`, `1950x900`) = **6 baselines** en `Docs/art/verify/pvpresult/capture/`.
  `WinnerLeft` (`2084700151`) y `WinnerRight` (`2084700191`) estan **inactivos en disco**
  (`inactive_gos`): el estado de captura prende uno y apaga el otro; en runtime
  `PvPResultScreen.Awake` activa exactamente uno segun `GlobalData.PvPWinner`.
- **Retiro v1**: ninguno. `GameTitle` (`da6c5630...`) se conserva compartido; `BG.jpeg`,
  `BGProfile`, `PlayerAvatar`, `NpcAvatar` quedan prohibidos en `forbidden_guids_in_scene`.
  ORPHAN, `provenance-v1.csv`, `placeholders-v1.csv` y `captures-v1.md` sin cambios.
- **Aprobacion**: `maintainer (auto-delegated)`, **2026-12-20**, `state = approved` por pieza.
  Las piezas no cambian en `resultados` (sin re-aprobacion); el headline/badge TMP y las
  baselines nuevas se aprueban el **2026-12-21** en la wave v63/v64-verify.

## Waves (design v49/v50/v51 -> waves reales v50/v51/v52-verify)

El design y las tasks nombraron v49/v50/v51-verify; al arrancar el apply el top real era **v49**
(despues de v47 logos y v48/v49-verify lobby vertical), asi que este change usa:

- **v50** (`Docs/art/evidence/concepts/v50/`): concepto horizontal compuesto
  `pvpresult_horizontal_concept.png` 1920x1080 (backdrop + 11 piezas en el layout + logo
  `GameTitle`, estado `left_wins`, sin texto nuevo), 4 candidatos Layer
  `bg_candidate_{a..d}_<uuid8>.png`, previews @2x de las 11 piezas SVG, `index.html`,
  `reuse-notes.md`. `reference = {concept: .../v50/pvpresult_horizontal_concept.png, wave: "v50"}`.
- **v51** (`Docs/art/evidence/concepts/v51/`): produccion aprobada = `pvpresult_backdrop_preview.png`
  (copia byte a byte del aprobado) + 11 previews @2x + `index.html` + `reuse-notes.md`; los
  `review_url` de cada pieza apuntan a `https://luisplata.github.io/MatchBall/v51/<archivo>`.
- **v52-verify** (`Docs/art/evidence/concepts/v52-verify/`): JPG 520px de las 6 baselines +
  capturas de smoke Play + `index.html` + `reuse-notes.md`; seccion nueva al tope de
  `Docs/art/evidence/concepts/index.html` (`?v=52`), preservando v49-verify/v48/v47.
- **Change `resultados` (2026-12-21)**: las piezas de pvpresult no cambian y conservan su
  aprobacion 2026-12-20 (wave v51); el headline/badges TMP y las 12 baselines nuevas se
  documentan en la wave **v63** (produccion: previews de las placas victory/defeat + mocks
  compuestos con la brand TTF) y **v64-verify** (12 baselines reales + smoke Play), sin pisar
  v50/v51/v52-verify.

## Piezas (12) y GUIDs

GUID = md5 `darkvoid.screenkit/v1:pvpresult:<piece_id>` en 8-4-4-4-12 (YAML en hex sin guiones),
verificado libre en `Assets/**/*.meta`. Outputs `Assets/Art/UI/PvpResult/<id>.png`; sprite
`{mode 1, ppu 100, max_tex 2048, pivot [0.5,0.5], border [0,0,0,0]}`; build `{op fit, fit cover,
resample lanczos, to px}`.

| Pieza | px entrega | Fuente / @2x | GUID | sha256 approved | review_url |
|---|---|---|---|---|---|
| `ui_pvpresult_backdrop_01` | 1920x1080 opaco | Layer candidato **D** `83772444-9078-4451-93f3-f44144de5254` (copia byte a byte) | `14032a721bda19b8e609db946b315ebf` | `d2753e5bae63a1006996bab82dbb516c39065818c7e33b05be28e2d8ca3f8e71` | `https://luisplata.github.io/MatchBall/v51/pvpresult_backdrop_preview.png` |
| `ui_pvpresult_title_plate_01` | 840x150 cutout | `Docs/art/ui/pvpresult/src/ui_pvpresult_title_plate_01.svg`, @2x `1680x300` | `233004b56fe03e6cd7fa53a27e75c91c` | `eec756dd76cdec987c09b169d059d472792b1b16c9bf22678e9abe951c890771` | `https://luisplata.github.io/MatchBall/v51/pvpresult_title_plate_preview_2x.png` |
| `ui_pvpresult_player_card_left_01` | 440x520 cutout | `ui_pvpresult_player_card_left_01.svg`, @2x `880x1040` | `3e432ec2c644e70b1f5404f08303643f` | `89f07c8b77c64b4bf147d0e9d78788f10dfcf894d5182a67140d9f57fb42d2fc` | `https://luisplata.github.io/MatchBall/v51/pvpresult_player_card_left_preview_2x.png` |
| `ui_pvpresult_player_card_right_01` | 440x520 cutout | `ui_pvpresult_player_card_right_01.svg`, @2x `880x1040` | `df0415a06f1a680e74dc0891d6fc115f` | `4c9a9167551f8719650b16ffd5d719cae95f39e357a6a18fac156e6a6ba01591` | `https://luisplata.github.io/MatchBall/v51/pvpresult_player_card_right_preview_2x.png` |
| `ui_pvpresult_avatar_left_01` | 200x200 cutout | `ui_pvpresult_avatar_left_01.svg`, @2x `400x400` | `e2975fb1830654c142f96a7c213bbe51` | `65f67b6972e825f56141bd28e20e21bc0234f4e816241f3a3260926146ad073d` | `https://luisplata.github.io/MatchBall/v51/pvpresult_avatar_left_preview_2x.png` |
| `ui_pvpresult_avatar_right_01` | 200x200 cutout | `ui_pvpresult_avatar_right_01.svg`, @2x `400x400` | `4c7605730c2cb9b8efd7a41208f11476` | `44ddd24c0d60a1f88ac7556ce6727f9eef0b27a76e40c632e266ec45d9ef456a` | `https://luisplata.github.io/MatchBall/v51/pvpresult_avatar_right_preview_2x.png` |
| `ui_pvpresult_vs_01` | 190x190 cutout | `ui_pvpresult_vs_01.svg`, @2x `380x380` | `961bcf8e69b6371ba71ffcf06e8212f4` | `ba066a2885bd84df2a4147031811ab82a75e487b71d48c056371de5278c7ac56` | `https://luisplata.github.io/MatchBall/v51/pvpresult_vs_preview_2x.png` |
| `ui_pvpresult_score_pill_01` | 240x90 cutout | `ui_pvpresult_score_pill_01.svg`, @2x `480x180` | `81006c3b5cfc81ca45432505a78faa1b` | `8b7437c3f608795d4018aa5c313de8312d3d17195a757c419ea8ab0f2a2265de` | `https://luisplata.github.io/MatchBall/v51/pvpresult_score_pill_preview_2x.png` |
| `ui_pvpresult_winner_glow_01` | 600x680 cutout | `ui_pvpresult_winner_glow_01.svg`, @2x `1200x1360` | `b94b52c5a0fc185dd90e9565517aeb63` | `a0dfb85c68640efb56e38da232a145e9ead1331acec74f206cc0a6d139e59993` | `https://luisplata.github.io/MatchBall/v51/pvpresult_winner_glow_preview_2x.png` |
| `ui_pvpresult_crown_01` | 150x104 cutout | `ui_pvpresult_crown_01.svg`, @2x `300x208` | `3f05c53a702d7d1b132eeb386679f3a5` | `6af68cc4ae02039c580fcd5e8934cdad6c49aacdd79b1706e372c0ef6cf2107a` | `https://luisplata.github.io/MatchBall/v51/pvpresult_crown_preview_2x.png` |
| `ui_pvpresult_card_dim_01` | 440x520 cutout | `ui_pvpresult_card_dim_01.svg`, @2x `880x1040` | `8bfc1b945ce70a1a6b9e62fa1022d6f5` | `8a0a6a3c1c2f417ce9c465c1020c57c7d504f754b7c6495f1078b48cfaa6b224` | `https://luisplata.github.io/MatchBall/v51/pvpresult_card_dim_preview_2x.png` |
| `ui_pvpresult_btn_primary_01` | 520x140 cutout | `ui_pvpresult_btn_primary_01.svg`, @2x `1040x280` | `71bf928b2639a458daf7f1a79bfaf95a` | `9df8c9aec7dcd4f91bb18447c5c21811c1e0320d5b0cd8ab757d5090f87088c7` | `https://luisplata.github.io/MatchBall/v51/pvpresult_btn_primary_preview_2x.png` |

- **Backdrop Layer** (`ui_pvpresult_backdrop_01`): 1 corrida `run_model` (workspace
  `f961d473-cc56-4193-aad7-e2a65c0d24f4`, reference set `9c9955ea-f521-4fe1-b43e-9f11f699709d`
  `matchballance-style-v1` LoRA sobre `flux`, modality image, **1920x1080**, batch_size 4,
  session `48115e92-9339-42ae-8c03-095d9cec852b`, inference
  `a7892285-eb2f-4b7d-a98f-01280b5ede3d`, estimado 6.8 CU, costo real **6.8 CU**; balance del
  workspace **272.23363 -> 265.43363 CU**, cap 24; sin `parameters_adjusted`, LoRA aplicado;
  0 guidance files). Prompt exacto:

  > Horizontal 16:9 mobile game PvP result screen background, MatchBallance style. Deep plum and ink ground (#1A0A0F, #251720, #382739, #462D4B). Neon liquid swirls, swirl line-art and splats concentrated on the left and right edges and in the four corners: hot magenta (#D91456, #EC0E4D), tangerine orange (#F47615, #F17B10), teal (#09A9B0, #6FC8C7), plum-violet blobs, sparkles and specks. Keep the central wide horizontal band (middle 70% height across the full width) dark and free for chrome: two facing player cards, a versus burst and buttons. No character, no people, no faces, no text, no letters, no logo, no UI, no cards, no orbs, no rings, no avatars, no VS burst, no pill, no buttons, no frame, no border.

  Candidatos (1920x1080 RGB; metricas Pillow: `content` = caja x 200..1720, y 230..850 donde
  caen placa/cards/VS/Continue; `band` = banda central 70% de alto (y 162..918) a ancho completo;
  blob = `(max-min)/max > 0.45` con max > 90; esquinas = 4 cajas 25% x 28%; bordes = tiras
  laterales 12%; contraste = std de luminancia): **A** `fbc62884` content mean 17.9 / blob 5.7%
  (orbe naranja en el tercio inferior), band blob 19.6%, esquinas 0.717/0.490/0.698/0.786, bordes
  0.697/0.618; **B** `abdc91e3` content 23.1 / blob 4.7%, band 15.9%, esquinas
  0.351/0.611/0.690/0.352 (TL/BR flojas); **C** `3759cc89` content 23.7 / blob 2.3%, band 17.8%,
  esquinas 0.352/0.497/0.369/0.342 pero con **bandas planas oscuras arriba/abajo** (~95 px,
  filas 0..95 y 985..1080 planas ~10, defecto de letterboxing); **D** `83772444-9078-4451-93f3-f44144de5254`
  content mean 15.8 / blob 1.9% (banda mas calma y oscura), band 13.7%, esquinas
  0.587/0.616/0.491/0.762, bordes 0.563/0.630, contraste 14.1, full-bleed. **Elegido D**:
  full-bleed (sin bandas planas), centro mas limpio (blob 1.9%, mean 15.8), 4 esquinas
  saturadas (magenta/naranja/teal/plum-violeta) y bordes densos; copia byte a byte en
  `Docs/art/ui/pvpresult/approved/ui_pvpresult_backdrop_01.png` (PNG RGB 1920x1080; sha256
  `d2753e5bae63a1006996bab82dbb516c39065818c7e33b05be28e2d8ca3f8e71`). Los 4 candidatos viven en
  `Docs/art/evidence/concepts/v50/` (`bg_candidate_<a..d>_<8hex>.png`).
- **SVG** (sin `<text>` ni `<image>`; paleta ink `#1A0A0F`/`#1A0E10`, plum
  `#382739/#32202F/#2D1A2B/#2E1B2E/#261524`, magenta `#D91456`, naranja `#F47615/#F17B10`, teal
  `#09A9B0/#6FC8C7`, bone `#FBE6D3/#D6C6AB`, oro `#FFC93C/#F2A81A/#FFE27A/#FBE6D3`):
  - `ui_pvpresult_title_plate_01` (840x150): placa rx 44, contorno ink w 6, cuerpo gradiente
    `#3A2334 -> #32202F -> #2D1A2B`, gloss bone .06, rim interno `#53324A` w 2; acentos bajos
    magenta `#D91456` (x 8..66, y 127..139) izq y teal `#09A9B0` (x 774..830) der; specks.
    Zonas planas: logo px 25..215 y TMP/placa px 230..770 (centro libre para titulo).
  - `ui_pvpresult_player_card_left_01` / `_right_01` (440x520): card rx 32, contorno ink w 7,
    cuerpo plum gradiente, interior oscuro plano `#261524` (x 31..409, y 31..489) para avatar,
    nombre y score pill, rim w 10 (naranja `#F47615` izq / teal `#09A9B0` der) con gloss bone,
    acento hacia el centro (chevron + dots en el borde derecho de la izq / izquierdo de la der);
    transparente fuera de las esquinas rx 32.
  - `ui_pvpresult_avatar_left_01` / `_right_01` (200x200, centro 100): disco ink r 98, aro w 18 r
    89 (naranja izq / teal der), disco plasma r 86 radial (izq magenta->teal->plum->ink; der
    naranja->magenta->plum->ink) con swirl abstracto (bone/magenta/teal/crema; der
    bone/naranja/plum/crema) y gloss en el aro; transparente fuera.
  - `ui_pvpresult_vs_01` (190x190): burst 8 puntas ink (r 92/44) con borde naranja `#F17B10` w 5,
    burst interno `#2E1220`, nucleo radial naranja->magenta->ink r 40 (.85) y 2 slashes
    cruzados bone w 9; **sin letras** (el TMP "Vs" va encima).
  - `ui_pvpresult_score_pill_01` (240x90): pill rx 24, cuerpo `#2D1A2B -> #241420 -> #1A0A0F`,
    rim bone `#FBE6D3` w 3 (.85), gloss bone .10 arriba; centro plano para digitos.
  - `ui_pvpresult_winner_glow_01` (600x680): marco/aura alrededor de la card: banda de 50u
    (blur 9, gradiente oro `#FFC93C -> #F2A81A -> #F47615`) + rim interno `#FFE27A` w 6 en
    local 66..534 x 66..614 + 8 rayos `#FFC93C` en bordes/diagonales; **centro transparente**
    (mask hole local 74..526 x 74..606 = rect de la card 440x520 en 80..520 x 80..600) y
    transparente fuera de la banda.
  - `ui_pvpresult_crown_01` (150x104): corona dorada `#FFE27A -> #FFC93C -> #F2A81A` con
    contorno ink w 6, banda inferior `#F2A81A` w 5, 3 puntas con bolas (10,30)/(75,10)/(140,30),
    brillos bone y specks; gemas magenta/teal en la banda.
  - `ui_pvpresult_card_dim_01` (440x520): velo rx 32 ink/plum alpha .60 -> .68 con borde sutil
    `#382739` w 3 y filo bone .10 (oscurece la card perdedora).
  - `ui_pvpresult_btn_primary_01` (520x140): pill glossy naranja `#F8941F -> #F17B10 ->
    #E96F0C -> #C84803`, halo naranja .18, contorno ink w 7, gloss bone .55, sombra inferior y
    arco de luz; misma familia que `ui_victory_btn_primary_01`; sin texto.
  - Rasters con Google Chrome 159.0.8154.112 headless `--screenshot`
    (`--default-background-color=00000000`, `--force-device-scale-factor=1`) (wrapper HTML en
    `Temp/pvp-result/raster/` con `<img>` a tamano exacto): RGBA8, tamano exacto @2x, 4 esquinas
    alpha 0. Cobertura opaque (alpha 255) / bbox no vacio: title_plate 96.9% / 98.4%,
    cards 99.5% / 100%, avatares 75.0% / 96.0%, vs 35.5% / 92.8% (misma geometria que
    `ui_powerups_vs_01`), score_pill 90.0% / 97.0%, glow 3.6% / 100% (alpha>0 39.8%),
    crown 52.7% / 89.9%, card_dim 0% opaque / 99.6% (alpha>0 99.2%), btn 85.9% / 96.4%.

## Nodos (16) y geometria

`component "Image"`, `field "m_Sprite"`, `file_id_ref 21300000`, `color [1,1,1,1]`,
`preserveAspect` 1 en las 16 (todas las piezas se dibujan a su tamano exacto px). Anchors `.5/.5`
y pivot `.5` salvo BG (full-stretch).

| Nodo | Pieza | path | GO | file_id (Image) | Rect (canvas) / extra |
|---|---|---|---|---|---|
| N1 BG | `ui_pvpresult_backdrop_01` | `Canvas/BG` | `2084700001` | `2084700004` | full-stretch anchors `(0,0)-(1,1)`, pos `(0,0)`, sizeDelta `(0,0)`, pivot `.5` + `AspectRatioFitter` `2084700005` EnvelopeParent (mode 4) ratio `1.7777778` |
| N2 TitlePlate | `ui_pvpresult_title_plate_01` | `Canvas/TitlePlate` | `2084700021` | `2084700024` | pos `(0, 352)`, size `(840, 150)` |
| N3 CardLeft | `ui_pvpresult_player_card_left_01` | `Canvas/LeftCard` | `2084700031` | `2084700034` | pos `(-500, 0)`, size `(440, 520)`; `label` TMP NameLeft `2084700074` "Player" 36pt bone-light autoajuste 20..36 |
| N4 AvatarLeft | `ui_pvpresult_avatar_left_01` | `Canvas/LeftCard/AvatarLeft` | `2084700041` | `2084700044` | pos `(0, 118)`, size `(200, 200)` (card-local) |
| N5 ScorePillLeft | `ui_pvpresult_score_pill_01` | `Canvas/LeftCard/ScorePillLeft` | `2084700051` | `2084700054` | pos `(0, -180)`, size `(240, 90)`; `label` TMP ScoreLeft `2084700064` "0" 44pt bone-light autoajuste 20..44 |
| N6 CardRight | `ui_pvpresult_player_card_right_01` | `Canvas/RightCard` | `2084700081` | `2084700084` | pos `(500, 0)`, size `(440, 520)`; `label` TMP NameRight `2084700124` "Player 2" 36pt bone-light autoajuste 20..36 |
| N7 AvatarRight | `ui_pvpresult_avatar_right_01` | `Canvas/RightCard/AvatarRight` | `2084700091` | `2084700094` | pos `(0, 118)`, size `(200, 200)` |
| N8 ScorePillRight | `ui_pvpresult_score_pill_01` | `Canvas/RightCard/ScorePillRight` | `2084700101` | `2084700104` | pos `(0, -180)`, size `(240, 90)`; `label` TMP ScoreRight `2084700114` "0" 44pt bone-light autoajuste 20..44 (misma pieza) |
| N9 VsBurst | `ui_pvpresult_vs_01` | `Canvas/VsBurst` | `2084700131` | `2084700134` | pos `(0, 60)`, size `(190, 190)` |
| N10 GlowLeft | `ui_pvpresult_winner_glow_01` | `Canvas/WinnerLeft/GlowLeft` | `2084700161` | `2084700164` | pos `(-500, 0)`, size `(600, 680)` |
| N11 CrownLeft | `ui_pvpresult_crown_01` | `Canvas/WinnerLeft/CrownLeft` | `2084700171` | `2084700174` | pos `(-500, 262)`, size `(150, 104)` |
| N12 DimRight | `ui_pvpresult_card_dim_01` | `Canvas/WinnerLeft/DimRight` | `2084700181` | `2084700184` | pos `(500, 0)`, size `(440, 520)` |
| N13 GlowRight | `ui_pvpresult_winner_glow_01` | `Canvas/WinnerRight/GlowRight` | `2084700201` | `2084700204` | pos `(500, 0)`, size `(600, 680)` (misma pieza) |
| N14 CrownRight | `ui_pvpresult_crown_01` | `Canvas/WinnerRight/CrownRight` | `2084700211` | `2084700214` | pos `(500, 262)`, size `(150, 104)` (misma pieza) |
| N15 DimLeft | `ui_pvpresult_card_dim_01` | `Canvas/WinnerRight/DimLeft` | `2084700221` | `2084700224` | pos `(-500, 0)`, size `(440, 520)` (misma pieza) |
| N16 Continue | `ui_pvpresult_btn_primary_01` | `Canvas/Continue` | `2084700231` | `2084700234` | pos `(0, -356)`, size `(520, 140)`; Image `raycastTarget 1`; `Button` `2084700235` transition 1, targetGraphic `2084700234`, onClick vacio; `label` TMP Label `2084700244` "Continue" 50pt ink |

Extras sin pieza:

- `Title` (`2084700011`/RT `2084700012`/Image `2084700014`): logo compartido `GameTitle` (guid
  `da6c56300fee4054280942410aef5e4b`) 190x38 en `(-300, 342)`, `preserveAspect 1`,
  `raycastTarget 0`.
- `NameLeft` (`2084700071`/RT `2084700072`/TMP `2084700074`) y `NameRight`
  (`2084700121`/RT `2084700122`/TMP `2084700124`): hijos de LeftCard/RightCard en `(0, -70)`
  400x54, 36pt (autoajuste 20..36), bone-light `rgba 4226208767`; H center / V middle,
  `raycastTarget 0`; textos authored "Player" / "Player 2"; brand font S1b (glifos en 1900x900:
  "Player" ~106x35 u, "Player 2" ~138x35 u; el autoajuste queda en 36).
- `ScoreLeft` (`2084700061`/RT `2084700062`/TMP `2084700064`) y `ScoreRight`
  (`2084700111`/RT `2084700112`/TMP `2084700114`): hijos de ScorePillLeft/Right en `(0, 0)`
  200x70, 44pt (autoajuste 20..44), bone-light `rgba 4226208767`; texto authored "0"; brand
  font S1b (glifo "0" ~23x33 u; el autoajuste queda en 44).
- `VsText` (`2084700141`/RT `2084700142`/TMP `2084700144`): TMP "Vs" 80pt bone-light
  220x60 en `(0, 0)` hijo de `VsBurst` (centro canvas `(0, 60)` = centro del burst),
  H center / V middle, `raycastTarget 0`; brand font S1b (glifo ~85x59 u).
- `WinnerLeft` (`2084700151`/RT `2084700152`) y `WinnerRight` (`2084700191`/RT `2084700192`):
  padres vacios en `(0, 0)` (size `0x0`), `m_IsActive 0` -> `inactive_gos`; hijos Glow/Crown/Dim
  con posiciones de canvas.
- `TitleText` (`2084700301`/RT `2084700302`/CR `2084700303`/TMP `2084700304`, P2a): hijo de
  `TitlePlate` RT `2084700022` (`m_Children [2084700302]`) en local `(80, 0)` => canvas
  `(80, 352)`, rect `520x110`, TMP `"WINNER"` 64 pt bone-light `#FBE6D3` (`rgba 4226208767`,
  `m_fontColor {r: 0.9843137, g: 0.9019608, b: 0.827451, a: 1}`), brand font `MatchBallance
  Display SDF`, H center `2` / V middle `512`, `m_RaycastTarget 0`, `m_enableAutoSizing 0`,
  `m_TextWrappingMode 1`, `m_overflowMode 0`; sin outline (contraste 12.8:1 sobre plum
  `#32202F`). Glifo ~233x45u centrado en `(80, 352)` dentro de la zona libre (px 230..770) sin
  tocar el logo (`GameTitle` termina en px 215).
- `BadgeLeft` (`2084700311`/RT `2084700312`/CR `2084700313`/TMP `2084700314`) y `BadgeRight`
  (`2084700321`/RT `2084700322`/CR `2084700323`/TMP `2084700324`, P2a): hijos de `WinnerLeft`
  RT `2084700152` en `(-500, -286)` y de `WinnerRight` RT `2084700192` en `(500, -286)`
  (anexados al final de sus `m_Children`), rect `360x72`, TMP `"WINNER"` 40 pt ink `#1A0E10`
  (`rgba 437129471`, `m_fontColor {r: 0.1019608, g: 0.054902, b: 0.0627451, a: 1}`), brand font
  `MatchBallance Display SDF`, H center / V middle, `m_RaycastTarget 0`, `m_enableAutoSizing 0`.
  `m_IsActive 1` en disco: heredan el apagado de `WinnerLeft`/`WinnerRight`. Glifo caps ~29u
  centrado en `-286` => `-300..-272`, debajo del borde de la tarjeta (`-260`), sobre el glow
  (`y -340..340`, `x 200..800`), sin tocar `Continue` (`x +-260`, `y -426..-286`).
- `Label` (`2084700241`/RT `2084700242`/TMP `2084700244`): TMP "Continue" 50pt ink
  `rgba 437129471` 440x120 en `(0, 0)` hijo de Continue, H center / V middle, `raycastTarget 0`;
  brand font S1b (glifo ~200x36 u en la pill 520x140).
- Los 6 TMP de la pantalla pasan en S1b a **MatchBallance Display SDF** (`m_fontAsset` `{fileID:
  11400000, guid: e8d387e46e6028b44be7d3f70cf99724, type: 2}`, `m_sharedMaterial` default de
  marca `{fileID: 2606188074476775290, guid: e8d387e46e6028b44be7d3f70cf99724, type: 2}`,
  `m_fontStyle 0`) con los mismos tamanos (36/44/36/44/80/50) y autoajuste; los 3 TMP de
  `resultados` (`2084700304`/`0314`/`0324`) ya eran de marca y no cambian. Brand Regular iguala
  la altura de mayusculas de LiberationSans Regular y suma ~2-6% de avance; todo entra en pills y
  cards sin retune.
- Todos los TMP `raycastTarget 0`; todas las Images `raycastTarget 0` salvo la de Continue (`1`).
- Extremos del contenido (canvas 1900x900, safe core 1950x900 -> x `+-950`, y `+-438.46`):
  x `+-800` (glow), y `-426` (Continue) .. `+427` (TitlePlate) -> dentro del safe core con
  margen vertical >= 11.46 y horizontal >= 150. Altura de contenido 853 <= 876.92.
- Canvas visible por tamano (match 0, `s = W/1900`): 1900x900 (`s 1.000`, unidades visibles
  1900 x 900), 1600x900 (`s 0.842`, 1900 x 1068.75), 1950x900 (`s 1.026`, 1900 x 876.92).
  Backdrop EnvelopeParent 1.7777778: 1900x900 -> 1900x1068.75 (recorte 84.375 arriba/abajo);
  1600x900 -> 1600x900 exacto; 1950x900 -> 1950x1096.875 (recorte 98.44 arriba/abajo).

## Z-order del Canvas (m_Children, back -> front)

`m_Children` de RT `1077409272`: `BG 2084700002`, `LeftCard 2084700032`, `RightCard 2084700082`,
`VsBurst 2084700132`, `WinnerLeft 2084700152`, `WinnerRight 2084700192`, `TitlePlate 2084700022`,
`Title 2084700012`, `Continue 2084700232`. Internos (P2a): `m_Children` de TitlePlate RT
`2084700022` = `[2084700302]` (TitleText, encima de su Image); `m_Children` de WinnerLeft RT
`2084700152` = `[2084700162, 2084700172, 2084700182, 2084700312]` (BadgeLeft al final, encima de
Glow/Crown/Dim); `m_Children` de WinnerRight RT `2084700192` = `[2084700202, 2084700212,
2084700222, 2084700322]` (BadgeRight al final). El badge queda dentro del padre ganador: se
dibuja despues del glow y se apaga con el padre en el lado perdedor.

Desviacion declarada respecto de la lista del design ("BG, Title, TitlePlate, LeftCard,
RightCard, VsBurst, WinnerLeft, WinnerRight, Continue"): con Title antes de TitlePlate el logo
`GameTitle` queda tapado por la placa opaca (incompatible con "logo 190x38 en (-300, 342) sobre la
placa") y con WinnerLeft/WinnerRight despues de TitlePlate la banda dorada del aura tapa el
acento magenta de la placa (x -412..-354, y 288..300, dentro de la caja del glow -800..-200 x
-340..340). Se mantiene el orden relativo pedido (BG al fondo; cards antes de VsBurst; Winner
despues de las cards para que el aura/velo cubran; Continue al frente) con TitlePlate y Title
por encima del aura: `TitlePlate` y `Title` en el mismo bloque de chrome superior, Continue el
ultimo hijo. El glow conserva el transparente central sobre la card y el velo sigue cubriendo la
card perdedora.

## Invariantes

- `forbidden_guids_in_scene`: los 4 GUIDs v1 — `ed2b35ab1ba9db746b58a772e9f3c4f8` (`BG.jpeg`),
  `72ed9a9c8bdcf0b4f8fabcca045d8855` (`BGProfile`), `80793527c4e2c0843a5ef10a262777f6`
  (`PlayerAvatar`), `996c402736a5ed84ebf2d7f809bef329` (`NpcAvatar`). `GameTitle`
  `da6c56300fee4054280942410aef5e4b` **no** se prohibe (se conserva, compartido).
- `preserve_docs`: los **135** docs de la escena (123 originales + `2084700301-304`,
  `2084700311-314`, `2084700321-324` de P2a; incluye settings `1..4`, la camara/letterboxer,
  EventSystem, Canvas, Rules, los docs de nodos/extras y `SceneRoots` `9223372036854775807`).
- `expected_fields`: 95 fileIDs: scaler/canvas/raycaster/LetterBoxer/camara, RT del Canvas, los
  16 GOs + RTs + Images de nodos (rect, sprite, tipo, preserveAspect, raycastTarget, color), el
  fitter `2084700005` (mode 4, ratio 1.7777778), Title (logo), los 6 TMP (texto, brand font
  `m_fontAsset`/`m_sharedMaterial` S1b, fontSize,
  fontSizeMin/Max, autoajuste, alineacion, color/rgba, raycastTarget), WinnerLeft/Right (inactivos),
  Continue/Button (transition, targetGraphic), `Rules` con las 6 referencias de
  `PvPResultScreen`, y los 3 nodos TMP de P2a (`TitleText` GO/RT/CR/TMP y `BadgeLeft`/`BadgeRight`
  GO/RT/CR/TMP: nombre, activo, padre, rect, `m_text WINNER`, brand font `m_fontAsset`/
  `m_sharedMaterial`, `m_fontSize`/Base 64/40, `rgba`, `m_fontColor`, alineacion 2/512, raycast 0,
  autosizing 0, wrapping 1, overflow 0). Congela el z-order indirectamente via `m_Father` de cada
  RT y las capturas.
- `canvases`: `[{go: 1077409266, order: 1, camera: 1031605171, plane: 100, scaler: [1900, 900, 0]}]`.
- `tap_sfx_markers: []`, `inactive_gos: [2084700151, 2084700191]`.

## Captura: 2 estados x 3 tamanos = 6 baselines

- `fresh_dir: Temp/screen-captures/pvpresult` (ignorado por git); `baseline_dir:
  Docs/art/verify/pvpresult/capture`; `sizes ["1900x900", "1600x900", "1950x900"]`; diff
  `{pixel_tolerance 16, bad_ratio_max 0.005, mean_abs_max 2.0}`.
- Estados: `pvpresult_left_wins` `{show [1077409266, 2084700151], hide [2084700191]}`;
  `pvpresult_right_wins` `{show [1077409266, 2084700191], hide [2084700151]}`. `WinnerLeft` y
  `WinnerRight` son los padres inactivos en disco; cada estado prende exactamente uno.
- Probes: **34 probes (50 entradas)**; rects en espacio de canvas
  (centro 0,0 = centro del canvas 1900x900, `s = W/1900`), `left = round(W/2 + (x - w/2)*s)`,
  `top = round(H/2 - (y + h/2)*s)`. Probes 1-28 originales de pvp-result + 6 nuevos de
  `resultados` (P2a, afinados en P3 = medido - 0.08): 29 cuerpo plum de la placa en la zona
  libre a la derecha del headline `[250,352,40,16]` (both, fraccion 1.000), 30 cobertura de tinta
  bone-light del headline `"WINNER"` `[80,352,300,60]` (both, medido 0.2882 / 0.2801 / 0.2850 ->
  `min_fraction 0.20`), 31/32 cobertura de tinta ink del badge del ganador `[-+500,-286,300,36]`
  (`left_wins`/`right_wins`, medido 0.1829/0.1802/0.1794 y 0.1820/0.1806/0.1789 -> `min_fraction
  0.09`), 33/34 backdrop ground sin ink en el lado perdedor `[+500,-286,60,16]` (`left_wins`) /
  `[-500,-286,60,16]` (`right_wins`, fraccion 1.000; el ink `(26,14,16)` queda fuera del rango
  por B). Todos los rangos quedaron medidos en P3 contra las 6 baselines reales (tabla abajo en
  `Docs/art/verify/pvpresult/README.md`).

## Escena, compilacion y flujo (P2)

- `ProjectSettings/EditorBuildSettings.asset`: `Assets/Scenes/PvPResult.unity` enabled al final
  (**indice 7**), sin reordenar 0..6 (singlePlayerSceneIndex 3, Matching->4, Lobby->5,
  PvPPowerUps->6). `Assets/Editor/CiBuild.cs` `DevPreludeScenes()` incluye la escena nueva.
- C# (minimo, sin tocar `Game.unity`/`PvPPowerUps.unity`/`Lobby.unity`/`Matching.unity` ni
  prefabs): `GlobalData` +`PvPWinner`, `PvPScoreLeft`, `PvPScoreRight` (transitorias, al final
  del enum; `PlayerSession.cs`); `GameManager.ResolveGameOver` rama temprana `_isLocalPvP`
  (escribe flags, `music_win`/`music_lose`, `GameOver` ambos, `Screen.orientation =
  LandscapeLeft`, splash -> `LoadScene("PvPResult")`, `return`; PvE intacto y `Awake` sigue
  fijando Portrait para el gameplay PvP vertical); `PvPResultScreen.Awake` fija LandscapeLeft
  (idempotente), consume y limpia `PvPWinner`/`PvPScoreLeft`/`PvPScoreRight`, activa
  WinnerLeft (`winner != "2"`) o WinnerRight (`winner == "2"`), escribe `nameLeft` (sesion o
  fallback "Player") y scores; `OnContinue` (guard `_isNavigating`): Portrait + splash ->
  `LoadScene("BallPass")` sin monedas ni XP ni StopMusic; `PvPPowerUpsScreen.Start` fija
  LandscapeLeft como primera linea y `GoTo` restaura Portrait tras el guard (Confirm -> Game,
  Cancel -> MainMenu).
- C# reveal/guard (P2b, `PvPResultScreen.cs`, +88/-6 lineas, 0 serializados nuevos: el doc
  `2084700253` conserva sus 6 refs y el YAML de escena deja `continueButton` interactable 1):
  constante `WinnerRevealSeconds 0.35`, `ContinueGuardSeconds 0.35`, campo privado no
  serializado `_winnerGroup`. `Awake` pone `continueButton.interactable = false` y agrega (o
  reusa) un `CanvasGroup` runtime solo al bloque ganador activo (`winnerLeft` o `winnerRight`)
  con `alpha 0` (`ArmWinnerGroup`); el bloque perdedor no se toca y el badge TMP es hijo del
  ganador, asi que aparece con el fade. `Start` llama `RevealAsync().Forget()`: (1)
  `await transition.HideSplashScreen()` en try/catch (si el servicio falla o el GO es nulo,
  warning y sigue); (2) si hay `_winnerGroup`, `DOFade(1, 0.35 s)` unscaled + `UniTask.Delay(0.35
  s, UnscaledDeltaTime)` + `DOTween.Kill` + `alpha 1`; (3) `UniTask.Delay(0.35 s,
  UnscaledDeltaTime)`; (4) `continueButton.interactable = true`. Timeline: t=0 carga, 0..1.5 s
  splash + Continue no interactable, 1.5..1.85 s fade del ganador, 1.85..2.2 s guarda, ~2.2 s
  Continue habilitado. Los delays usan `GetCancellationTokenOnDestroy()` (salir de escena
  cancela sin excepciones) y un catch final re-arma Continue si algo falla: ningun tween muerto
  ni excepcion deja deadlock. `OnContinue` conserva `_isNavigating` y agrega `if
  (!continueButton.interactable) return;`.
- Limitaciones: el Editor no rota el dispositivo (el lock/restauracion se verifica por log de
  `Screen.orientation` en Play smoke y el dispositivo real queda como prueba manual); el timing
  del reveal/guarda (2.2 s) solo se verifica por Play smoke (las capturas edit-mode son
  estaticas y no corren `Awake`/`Start`); sin manejo de empate (ver A-limites en README).

```json
{
  "version": 1,
  "screen": "pvpresult",
  "art_dir": "PvpResult",
  "scene": "Assets/Scenes/PvPResult.unity",
  "reference": {
    "concept": "Docs/art/evidence/concepts/v50/pvpresult_horizontal_concept.png",
    "wave": "v50"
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
      "id": "ui_pvpresult_backdrop_01",
      "output": "Assets/Art/UI/PvpResult/ui_pvpresult_backdrop_01.png",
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
          "workflow": "run_model (base_model flux auto-picked, LoRA matchballance-style-v1 applied, modality image, 1920x1080, batch_size 4, session 48115e92-9339-42ae-8c03-095d9cec852b, inference a7892285-eb2f-4b7d-a98f-01280b5ede3d)",
          "prompt": "Horizontal 16:9 mobile game PvP result screen background, MatchBallance style. Deep plum and ink ground (#1A0A0F, #251720, #382739, #462D4B). Neon liquid swirls, swirl line-art and splats concentrated on the left and right edges and in the four corners: hot magenta (#D91456, #EC0E4D), tangerine orange (#F47615, #F17B10), teal (#09A9B0, #6FC8C7), plum-violet blobs, sparkles and specks. Keep the central wide horizontal band (middle 70% height across the full width) dark and free for chrome: two facing player cards, a versus burst and buttons. No character, no people, no faces, no text, no letters, no logo, no UI, no cards, no orbs, no rings, no avatars, no VS burst, no pill, no buttons, no frame, no border.",
          "candidate_asset_id": "83772444-9078-4451-93f3-f44144de5254",
          "cu_cost": 6.8,
          "concept": "Docs/art/evidence/concepts/v50/pvpresult_horizontal_concept.png"
        },
        "approved_piece": "Docs/art/ui/pvpresult/approved/ui_pvpresult_backdrop_01.png",
        "approved_sha256": "d2753e5bae63a1006996bab82dbb516c39065818c7e33b05be28e2d8ca3f8e71",
        "approval": {
          "state": "approved",
          "approved_by": "maintainer (auto-delegated)",
          "date": "2026-12-20",
          "review_url": "https://luisplata.github.io/MatchBall/v51/pvpresult_backdrop_preview.png"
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
      "id": "ui_pvpresult_title_plate_01",
      "output": "Assets/Art/UI/PvpResult/ui_pvpresult_title_plate_01.png",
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
          "source": "Docs/art/ui/pvpresult/src/ui_pvpresult_title_plate_01.svg",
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
        "approved_piece": "Docs/art/ui/pvpresult/approved/ui_pvpresult_title_plate_01@2x.png",
        "approved_sha256": "eec756dd76cdec987c09b169d059d472792b1b16c9bf22678e9abe951c890771",
        "approval": {
          "state": "approved",
          "approved_by": "maintainer (auto-delegated)",
          "date": "2026-12-20",
          "review_url": "https://luisplata.github.io/MatchBall/v51/pvpresult_title_plate_preview_2x.png"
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
      "id": "ui_pvpresult_player_card_left_01",
      "output": "Assets/Art/UI/PvpResult/ui_pvpresult_player_card_left_01.png",
      "px": [
        440,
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
          "source": "Docs/art/ui/pvpresult/src/ui_pvpresult_player_card_left_01.svg",
          "viewBox": "0 0 440 520"
        },
        "raster": {
          "tool": "Google Chrome 159.0.8154.112 headless --screenshot (--default-background-color=00000000, --force-device-scale-factor=1)",
          "viewport": [
            880,
            1040
          ],
          "approved_px": [
            880,
            1040
          ],
          "scale": "2x"
        },
        "approved_piece": "Docs/art/ui/pvpresult/approved/ui_pvpresult_player_card_left_01@2x.png",
        "approved_sha256": "89f07c8b77c64b4bf147d0e9d78788f10dfcf894d5182a67140d9f57fb42d2fc",
        "approval": {
          "state": "approved",
          "approved_by": "maintainer (auto-delegated)",
          "date": "2026-12-20",
          "review_url": "https://luisplata.github.io/MatchBall/v51/pvpresult_player_card_left_preview_2x.png"
        }
      },
      "build": {
        "op": "fit",
        "fit": "cover",
        "resample": "lanczos",
        "to": [
          440,
          520
        ]
      }
    },
    {
      "id": "ui_pvpresult_player_card_right_01",
      "output": "Assets/Art/UI/PvpResult/ui_pvpresult_player_card_right_01.png",
      "px": [
        440,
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
          "source": "Docs/art/ui/pvpresult/src/ui_pvpresult_player_card_right_01.svg",
          "viewBox": "0 0 440 520"
        },
        "raster": {
          "tool": "Google Chrome 159.0.8154.112 headless --screenshot (--default-background-color=00000000, --force-device-scale-factor=1)",
          "viewport": [
            880,
            1040
          ],
          "approved_px": [
            880,
            1040
          ],
          "scale": "2x"
        },
        "approved_piece": "Docs/art/ui/pvpresult/approved/ui_pvpresult_player_card_right_01@2x.png",
        "approved_sha256": "4c9a9167551f8719650b16ffd5d719cae95f39e357a6a18fac156e6a6ba01591",
        "approval": {
          "state": "approved",
          "approved_by": "maintainer (auto-delegated)",
          "date": "2026-12-20",
          "review_url": "https://luisplata.github.io/MatchBall/v51/pvpresult_player_card_right_preview_2x.png"
        }
      },
      "build": {
        "op": "fit",
        "fit": "cover",
        "resample": "lanczos",
        "to": [
          440,
          520
        ]
      }
    },
    {
      "id": "ui_pvpresult_avatar_left_01",
      "output": "Assets/Art/UI/PvpResult/ui_pvpresult_avatar_left_01.png",
      "px": [
        200,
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
          "source": "Docs/art/ui/pvpresult/src/ui_pvpresult_avatar_left_01.svg",
          "viewBox": "0 0 200 200"
        },
        "raster": {
          "tool": "Google Chrome 159.0.8154.112 headless --screenshot (--default-background-color=00000000, --force-device-scale-factor=1)",
          "viewport": [
            400,
            400
          ],
          "approved_px": [
            400,
            400
          ],
          "scale": "2x"
        },
        "approved_piece": "Docs/art/ui/pvpresult/approved/ui_pvpresult_avatar_left_01@2x.png",
        "approved_sha256": "65f67b6972e825f56141bd28e20e21bc0234f4e816241f3a3260926146ad073d",
        "approval": {
          "state": "approved",
          "approved_by": "maintainer (auto-delegated)",
          "date": "2026-12-20",
          "review_url": "https://luisplata.github.io/MatchBall/v51/pvpresult_avatar_left_preview_2x.png"
        }
      },
      "build": {
        "op": "fit",
        "fit": "cover",
        "resample": "lanczos",
        "to": [
          200,
          200
        ]
      }
    },
    {
      "id": "ui_pvpresult_avatar_right_01",
      "output": "Assets/Art/UI/PvpResult/ui_pvpresult_avatar_right_01.png",
      "px": [
        200,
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
          "source": "Docs/art/ui/pvpresult/src/ui_pvpresult_avatar_right_01.svg",
          "viewBox": "0 0 200 200"
        },
        "raster": {
          "tool": "Google Chrome 159.0.8154.112 headless --screenshot (--default-background-color=00000000, --force-device-scale-factor=1)",
          "viewport": [
            400,
            400
          ],
          "approved_px": [
            400,
            400
          ],
          "scale": "2x"
        },
        "approved_piece": "Docs/art/ui/pvpresult/approved/ui_pvpresult_avatar_right_01@2x.png",
        "approved_sha256": "44ddd24c0d60a1f88ac7556ce6727f9eef0b27a76e40c632e266ec45d9ef456a",
        "approval": {
          "state": "approved",
          "approved_by": "maintainer (auto-delegated)",
          "date": "2026-12-20",
          "review_url": "https://luisplata.github.io/MatchBall/v51/pvpresult_avatar_right_preview_2x.png"
        }
      },
      "build": {
        "op": "fit",
        "fit": "cover",
        "resample": "lanczos",
        "to": [
          200,
          200
        ]
      }
    },
    {
      "id": "ui_pvpresult_vs_01",
      "output": "Assets/Art/UI/PvpResult/ui_pvpresult_vs_01.png",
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
          "source": "Docs/art/ui/pvpresult/src/ui_pvpresult_vs_01.svg",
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
        "approved_piece": "Docs/art/ui/pvpresult/approved/ui_pvpresult_vs_01@2x.png",
        "approved_sha256": "ba066a2885bd84df2a4147031811ab82a75e487b71d48c056371de5278c7ac56",
        "approval": {
          "state": "approved",
          "approved_by": "maintainer (auto-delegated)",
          "date": "2026-12-20",
          "review_url": "https://luisplata.github.io/MatchBall/v51/pvpresult_vs_preview_2x.png"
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
      "id": "ui_pvpresult_score_pill_01",
      "output": "Assets/Art/UI/PvpResult/ui_pvpresult_score_pill_01.png",
      "px": [
        240,
        90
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
          "source": "Docs/art/ui/pvpresult/src/ui_pvpresult_score_pill_01.svg",
          "viewBox": "0 0 240 90"
        },
        "raster": {
          "tool": "Google Chrome 159.0.8154.112 headless --screenshot (--default-background-color=00000000, --force-device-scale-factor=1)",
          "viewport": [
            480,
            180
          ],
          "approved_px": [
            480,
            180
          ],
          "scale": "2x"
        },
        "approved_piece": "Docs/art/ui/pvpresult/approved/ui_pvpresult_score_pill_01@2x.png",
        "approved_sha256": "8b7437c3f608795d4018aa5c313de8312d3d17195a757c419ea8ab0f2a2265de",
        "approval": {
          "state": "approved",
          "approved_by": "maintainer (auto-delegated)",
          "date": "2026-12-20",
          "review_url": "https://luisplata.github.io/MatchBall/v51/pvpresult_score_pill_preview_2x.png"
        }
      },
      "build": {
        "op": "fit",
        "fit": "cover",
        "resample": "lanczos",
        "to": [
          240,
          90
        ]
      }
    },
    {
      "id": "ui_pvpresult_winner_glow_01",
      "output": "Assets/Art/UI/PvpResult/ui_pvpresult_winner_glow_01.png",
      "px": [
        600,
        680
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
          "source": "Docs/art/ui/pvpresult/src/ui_pvpresult_winner_glow_01.svg",
          "viewBox": "0 0 600 680"
        },
        "raster": {
          "tool": "Google Chrome 159.0.8154.112 headless --screenshot (--default-background-color=00000000, --force-device-scale-factor=1)",
          "viewport": [
            1200,
            1360
          ],
          "approved_px": [
            1200,
            1360
          ],
          "scale": "2x"
        },
        "approved_piece": "Docs/art/ui/pvpresult/approved/ui_pvpresult_winner_glow_01@2x.png",
        "approved_sha256": "a0dfb85c68640efb56e38da232a145e9ead1331acec74f206cc0a6d139e59993",
        "approval": {
          "state": "approved",
          "approved_by": "maintainer (auto-delegated)",
          "date": "2026-12-20",
          "review_url": "https://luisplata.github.io/MatchBall/v51/pvpresult_winner_glow_preview_2x.png"
        }
      },
      "build": {
        "op": "fit",
        "fit": "cover",
        "resample": "lanczos",
        "to": [
          600,
          680
        ]
      }
    },
    {
      "id": "ui_pvpresult_crown_01",
      "output": "Assets/Art/UI/PvpResult/ui_pvpresult_crown_01.png",
      "px": [
        150,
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
          "source": "Docs/art/ui/pvpresult/src/ui_pvpresult_crown_01.svg",
          "viewBox": "0 0 150 104"
        },
        "raster": {
          "tool": "Google Chrome 159.0.8154.112 headless --screenshot (--default-background-color=00000000, --force-device-scale-factor=1)",
          "viewport": [
            300,
            208
          ],
          "approved_px": [
            300,
            208
          ],
          "scale": "2x"
        },
        "approved_piece": "Docs/art/ui/pvpresult/approved/ui_pvpresult_crown_01@2x.png",
        "approved_sha256": "6af68cc4ae02039c580fcd5e8934cdad6c49aacdd79b1706e372c0ef6cf2107a",
        "approval": {
          "state": "approved",
          "approved_by": "maintainer (auto-delegated)",
          "date": "2026-12-20",
          "review_url": "https://luisplata.github.io/MatchBall/v51/pvpresult_crown_preview_2x.png"
        }
      },
      "build": {
        "op": "fit",
        "fit": "cover",
        "resample": "lanczos",
        "to": [
          150,
          104
        ]
      }
    },
    {
      "id": "ui_pvpresult_card_dim_01",
      "output": "Assets/Art/UI/PvpResult/ui_pvpresult_card_dim_01.png",
      "px": [
        440,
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
          "source": "Docs/art/ui/pvpresult/src/ui_pvpresult_card_dim_01.svg",
          "viewBox": "0 0 440 520"
        },
        "raster": {
          "tool": "Google Chrome 159.0.8154.112 headless --screenshot (--default-background-color=00000000, --force-device-scale-factor=1)",
          "viewport": [
            880,
            1040
          ],
          "approved_px": [
            880,
            1040
          ],
          "scale": "2x"
        },
        "approved_piece": "Docs/art/ui/pvpresult/approved/ui_pvpresult_card_dim_01@2x.png",
        "approved_sha256": "8a0a6a3c1c2f417ce9c465c1020c57c7d504f754b7c6495f1078b48cfaa6b224",
        "approval": {
          "state": "approved",
          "approved_by": "maintainer (auto-delegated)",
          "date": "2026-12-20",
          "review_url": "https://luisplata.github.io/MatchBall/v51/pvpresult_card_dim_preview_2x.png"
        }
      },
      "build": {
        "op": "fit",
        "fit": "cover",
        "resample": "lanczos",
        "to": [
          440,
          520
        ]
      }
    },
    {
      "id": "ui_pvpresult_btn_primary_01",
      "output": "Assets/Art/UI/PvpResult/ui_pvpresult_btn_primary_01.png",
      "px": [
        520,
        140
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
          "source": "Docs/art/ui/pvpresult/src/ui_pvpresult_btn_primary_01.svg",
          "viewBox": "0 0 520 140"
        },
        "raster": {
          "tool": "Google Chrome 159.0.8154.112 headless --screenshot (--default-background-color=00000000, --force-device-scale-factor=1)",
          "viewport": [
            1040,
            280
          ],
          "approved_px": [
            1040,
            280
          ],
          "scale": "2x"
        },
        "approved_piece": "Docs/art/ui/pvpresult/approved/ui_pvpresult_btn_primary_01@2x.png",
        "approved_sha256": "9df8c9aec7dcd4f91bb18447c5c21811c1e0320d5b0cd8ab757d5090f87088c7",
        "approval": {
          "state": "approved",
          "approved_by": "maintainer (auto-delegated)",
          "date": "2026-12-20",
          "review_url": "https://luisplata.github.io/MatchBall/v51/pvpresult_btn_primary_preview_2x.png"
        }
      },
      "build": {
        "op": "fit",
        "fit": "cover",
        "resample": "lanczos",
        "to": [
          520,
          140
        ]
      }
    }
  ],
  "nodes": [
    {
      "piece": "ui_pvpresult_backdrop_01",
      "go": 2084700001,
      "path": "Canvas/BG",
      "component": "Image",
      "file_id": 2084700004,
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
        "go": 2084700001,
        "component": 2084700005,
        "aspectMode": 4,
        "aspectRatio": 1.7777778
      }
    },
    {
      "piece": "ui_pvpresult_title_plate_01",
      "go": 2084700021,
      "path": "Canvas/TitlePlate",
      "component": "Image",
      "file_id": 2084700024,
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
          352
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
      "piece": "ui_pvpresult_player_card_left_01",
      "go": 2084700031,
      "path": "Canvas/LeftCard",
      "component": "Image",
      "file_id": 2084700034,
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
          -500,
          0
        ],
        "sizeDelta": [
          440,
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
      "preserveAspect": 1,
      "label": {
        "go": 2084700071,
        "component": 2084700074,
        "text": "Player",
        "color": [
          0.9843137,
          0.9019608,
          0.827451,
          1
        ],
        "fontSize": 36,
        "fontStyle": 0
      }
    },
    {
      "piece": "ui_pvpresult_avatar_left_01",
      "go": 2084700041,
      "path": "Canvas/LeftCard/AvatarLeft",
      "component": "Image",
      "file_id": 2084700044,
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
          118
        ],
        "sizeDelta": [
          200,
          200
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
      "piece": "ui_pvpresult_score_pill_01",
      "go": 2084700051,
      "path": "Canvas/LeftCard/ScorePillLeft",
      "component": "Image",
      "file_id": 2084700054,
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
          -180
        ],
        "sizeDelta": [
          240,
          90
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
        "go": 2084700061,
        "component": 2084700064,
        "text": "0",
        "color": [
          0.9843137,
          0.9019608,
          0.827451,
          1
        ],
        "fontSize": 44,
        "fontStyle": 0
      }
    },
    {
      "piece": "ui_pvpresult_player_card_right_01",
      "go": 2084700081,
      "path": "Canvas/RightCard",
      "component": "Image",
      "file_id": 2084700084,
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
          500,
          0
        ],
        "sizeDelta": [
          440,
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
      "preserveAspect": 1,
      "label": {
        "go": 2084700121,
        "component": 2084700124,
        "text": "Player 2",
        "color": [
          0.9843137,
          0.9019608,
          0.827451,
          1
        ],
        "fontSize": 36,
        "fontStyle": 0
      }
    },
    {
      "piece": "ui_pvpresult_avatar_right_01",
      "go": 2084700091,
      "path": "Canvas/RightCard/AvatarRight",
      "component": "Image",
      "file_id": 2084700094,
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
          118
        ],
        "sizeDelta": [
          200,
          200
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
      "piece": "ui_pvpresult_score_pill_01",
      "go": 2084700101,
      "path": "Canvas/RightCard/ScorePillRight",
      "component": "Image",
      "file_id": 2084700104,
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
          -180
        ],
        "sizeDelta": [
          240,
          90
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
        "go": 2084700111,
        "component": 2084700114,
        "text": "0",
        "color": [
          0.9843137,
          0.9019608,
          0.827451,
          1
        ],
        "fontSize": 44,
        "fontStyle": 0
      }
    },
    {
      "piece": "ui_pvpresult_vs_01",
      "go": 2084700131,
      "path": "Canvas/VsBurst",
      "component": "Image",
      "file_id": 2084700134,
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
          60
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
      "piece": "ui_pvpresult_winner_glow_01",
      "go": 2084700161,
      "path": "Canvas/WinnerLeft/GlowLeft",
      "component": "Image",
      "file_id": 2084700164,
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
          -500,
          0
        ],
        "sizeDelta": [
          600,
          680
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
      "piece": "ui_pvpresult_crown_01",
      "go": 2084700171,
      "path": "Canvas/WinnerLeft/CrownLeft",
      "component": "Image",
      "file_id": 2084700174,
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
          -500,
          262
        ],
        "sizeDelta": [
          150,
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
    },
    {
      "piece": "ui_pvpresult_card_dim_01",
      "go": 2084700181,
      "path": "Canvas/WinnerLeft/DimRight",
      "component": "Image",
      "file_id": 2084700184,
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
          500,
          0
        ],
        "sizeDelta": [
          440,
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
      "piece": "ui_pvpresult_winner_glow_01",
      "go": 2084700201,
      "path": "Canvas/WinnerRight/GlowRight",
      "component": "Image",
      "file_id": 2084700204,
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
          500,
          0
        ],
        "sizeDelta": [
          600,
          680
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
      "piece": "ui_pvpresult_crown_01",
      "go": 2084700211,
      "path": "Canvas/WinnerRight/CrownRight",
      "component": "Image",
      "file_id": 2084700214,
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
          500,
          262
        ],
        "sizeDelta": [
          150,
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
    },
    {
      "piece": "ui_pvpresult_card_dim_01",
      "go": 2084700221,
      "path": "Canvas/WinnerRight/DimLeft",
      "component": "Image",
      "file_id": 2084700224,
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
          -500,
          0
        ],
        "sizeDelta": [
          440,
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
      "piece": "ui_pvpresult_btn_primary_01",
      "go": 2084700231,
      "path": "Canvas/Continue",
      "component": "Image",
      "file_id": 2084700234,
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
          -356
        ],
        "sizeDelta": [
          520,
          140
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
        "component": 2084700235,
        "transition": 1,
        "targetGraphic": 2084700234
      },
      "label": {
        "go": 2084700241,
        "component": 2084700244,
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
      1031605170,
      1031605171,
      1031605172,
      1031605173,
      1031605174,
      1031605175,
      1031605176,
      1031605177,
      1077409266,
      1077409269,
      1077409270,
      1077409271,
      1077409272,
      1117450634,
      1117450635,
      1117450636,
      1117450637,
      2084700001,
      2084700002,
      2084700003,
      2084700004,
      2084700005,
      2084700011,
      2084700012,
      2084700013,
      2084700014,
      2084700021,
      2084700022,
      2084700023,
      2084700024,
      2084700031,
      2084700032,
      2084700033,
      2084700034,
      2084700041,
      2084700042,
      2084700043,
      2084700044,
      2084700051,
      2084700052,
      2084700053,
      2084700054,
      2084700061,
      2084700062,
      2084700063,
      2084700064,
      2084700071,
      2084700072,
      2084700073,
      2084700074,
      2084700081,
      2084700082,
      2084700083,
      2084700084,
      2084700091,
      2084700092,
      2084700093,
      2084700094,
      2084700101,
      2084700102,
      2084700103,
      2084700104,
      2084700111,
      2084700112,
      2084700113,
      2084700114,
      2084700121,
      2084700122,
      2084700123,
      2084700124,
      2084700131,
      2084700132,
      2084700133,
      2084700134,
      2084700141,
      2084700142,
      2084700143,
      2084700144,
      2084700151,
      2084700152,
      2084700161,
      2084700162,
      2084700163,
      2084700164,
      2084700171,
      2084700172,
      2084700173,
      2084700174,
      2084700181,
      2084700182,
      2084700183,
      2084700184,
      2084700191,
      2084700192,
      2084700201,
      2084700202,
      2084700203,
      2084700204,
      2084700211,
      2084700212,
      2084700213,
      2084700214,
      2084700221,
      2084700222,
      2084700223,
      2084700224,
      2084700231,
      2084700232,
      2084700233,
      2084700234,
      2084700235,
      2084700241,
      2084700242,
      2084700243,
      2084700244,
      2084700251,
      2084700252,
      2084700253,
      2084700301,
      2084700302,
      2084700303,
      2084700304,
      2084700311,
      2084700312,
      2084700313,
      2084700314,
      2084700321,
      2084700322,
      2084700323,
      2084700324,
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
      "1031605171": {
        "m_ClearFlags": "2",
        "orthographic": "1",
        "m_Depth": "-1"
      },
      "1077409272": {
        "m_AnchorMin": "{x: 0, y: 0}",
        "m_AnchorMax": "{x: 0, y: 0}",
        "m_AnchoredPosition": "{x: 0, y: 0}",
        "m_SizeDelta": "{x: 0, y: 0}",
        "m_Pivot": "{x: 0, y: 0}"
      },
      "2084700001": {
        "m_Name": "BG",
        "m_IsActive": "1",
        "m_Layer": "5"
      },
      "2084700002": {
        "m_Father": "{fileID: 1077409272}",
        "m_AnchorMin": "{x: 0, y: 0}",
        "m_AnchorMax": "{x: 1, y: 1}",
        "m_AnchoredPosition": "{x: 0, y: 0}",
        "m_SizeDelta": "{x: 0, y: 0}",
        "m_Pivot": "{x: 0.5, y: 0.5}"
      },
      "2084700004": {
        "m_RaycastTarget": "0",
        "m_Sprite": "guid:14032a721bda19b8e609db946b315ebf",
        "m_Type": "0",
        "m_PreserveAspect": "1",
        "m_Color": "{r: 1, g: 1, b: 1, a: 1}"
      },
      "2084700005": {
        "m_AspectMode": "4",
        "m_AspectRatio": "1.7777778",
        "m_Enabled": "1"
      },
      "2084700021": {
        "m_Name": "TitlePlate",
        "m_IsActive": "1",
        "m_Layer": "5"
      },
      "2084700022": {
        "m_Father": "{fileID: 1077409272}",
        "m_AnchorMin": "{x: 0.5, y: 0.5}",
        "m_AnchorMax": "{x: 0.5, y: 0.5}",
        "m_AnchoredPosition": "{x: 0, y: 352}",
        "m_SizeDelta": "{x: 840, y: 150}",
        "m_Pivot": "{x: 0.5, y: 0.5}"
      },
      "2084700024": {
        "m_RaycastTarget": "0",
        "m_Sprite": "guid:233004b56fe03e6cd7fa53a27e75c91c",
        "m_Type": "0",
        "m_PreserveAspect": "1",
        "m_Color": "{r: 1, g: 1, b: 1, a: 1}"
      },
      "2084700031": {
        "m_Name": "LeftCard",
        "m_IsActive": "1",
        "m_Layer": "5"
      },
      "2084700032": {
        "m_Father": "{fileID: 1077409272}",
        "m_AnchorMin": "{x: 0.5, y: 0.5}",
        "m_AnchorMax": "{x: 0.5, y: 0.5}",
        "m_AnchoredPosition": "{x: -500, y: 0}",
        "m_SizeDelta": "{x: 440, y: 520}",
        "m_Pivot": "{x: 0.5, y: 0.5}"
      },
      "2084700034": {
        "m_RaycastTarget": "0",
        "m_Sprite": "guid:3e432ec2c644e70b1f5404f08303643f",
        "m_Type": "0",
        "m_PreserveAspect": "1",
        "m_Color": "{r: 1, g: 1, b: 1, a: 1}"
      },
      "2084700071": {
        "m_Name": "NameLeft",
        "m_IsActive": "1",
        "m_Layer": "5"
      },
      "2084700072": {
        "m_Father": "{fileID: 2084700032}",
        "m_AnchorMin": "{x: 0.5, y: 0.5}",
        "m_AnchorMax": "{x: 0.5, y: 0.5}",
        "m_AnchoredPosition": "{x: 0, y: -70}",
        "m_SizeDelta": "{x: 400, y: 54}",
        "m_Pivot": "{x: 0.5, y: 0.5}"
      },
      "2084700074": {
        "m_RaycastTarget": "0",
        "m_text": "Player",
        "m_fontSize": "36",
        "m_fontSizeBase": "36",
        "m_enableAutoSizing": "1",
        "m_fontSizeMin": "20",
        "m_fontSizeMax": "36",
        "m_HorizontalAlignment": "2",
        "m_VerticalAlignment": "512",
        "m_fontColor": "{r: 0.9843137, g: 0.9019608, b: 0.827451, a: 1}",
        "rgba": "4226208767",
        "m_fontAsset": "{fileID: 11400000, guid: e8d387e46e6028b44be7d3f70cf99724, type: 2}",
        "m_sharedMaterial": "{fileID: 2606188074476775290, guid: e8d387e46e6028b44be7d3f70cf99724, type: 2}"
      },
      "2084700041": {
        "m_Name": "AvatarLeft",
        "m_IsActive": "1",
        "m_Layer": "5"
      },
      "2084700042": {
        "m_Father": "{fileID: 2084700032}",
        "m_AnchorMin": "{x: 0.5, y: 0.5}",
        "m_AnchorMax": "{x: 0.5, y: 0.5}",
        "m_AnchoredPosition": "{x: 0, y: 118}",
        "m_SizeDelta": "{x: 200, y: 200}",
        "m_Pivot": "{x: 0.5, y: 0.5}"
      },
      "2084700044": {
        "m_RaycastTarget": "0",
        "m_Sprite": "guid:e2975fb1830654c142f96a7c213bbe51",
        "m_Type": "0",
        "m_PreserveAspect": "1",
        "m_Color": "{r: 1, g: 1, b: 1, a: 1}"
      },
      "2084700051": {
        "m_Name": "ScorePillLeft",
        "m_IsActive": "1",
        "m_Layer": "5"
      },
      "2084700052": {
        "m_Father": "{fileID: 2084700032}",
        "m_AnchorMin": "{x: 0.5, y: 0.5}",
        "m_AnchorMax": "{x: 0.5, y: 0.5}",
        "m_AnchoredPosition": "{x: 0, y: -180}",
        "m_SizeDelta": "{x: 240, y: 90}",
        "m_Pivot": "{x: 0.5, y: 0.5}"
      },
      "2084700054": {
        "m_RaycastTarget": "0",
        "m_Sprite": "guid:81006c3b5cfc81ca45432505a78faa1b",
        "m_Type": "0",
        "m_PreserveAspect": "1",
        "m_Color": "{r: 1, g: 1, b: 1, a: 1}"
      },
      "2084700061": {
        "m_Name": "ScoreLeft",
        "m_IsActive": "1",
        "m_Layer": "5"
      },
      "2084700062": {
        "m_Father": "{fileID: 2084700052}",
        "m_AnchorMin": "{x: 0.5, y: 0.5}",
        "m_AnchorMax": "{x: 0.5, y: 0.5}",
        "m_AnchoredPosition": "{x: 0, y: 0}",
        "m_SizeDelta": "{x: 200, y: 70}",
        "m_Pivot": "{x: 0.5, y: 0.5}"
      },
      "2084700064": {
        "m_RaycastTarget": "0",
        "m_text": "0",
        "m_fontSize": "44",
        "m_fontSizeBase": "44",
        "m_enableAutoSizing": "1",
        "m_fontSizeMin": "20",
        "m_fontSizeMax": "44",
        "m_HorizontalAlignment": "2",
        "m_VerticalAlignment": "512",
        "m_fontColor": "{r: 0.9843137, g: 0.9019608, b: 0.827451, a: 1}",
        "rgba": "4226208767",
        "m_fontAsset": "{fileID: 11400000, guid: e8d387e46e6028b44be7d3f70cf99724, type: 2}",
        "m_sharedMaterial": "{fileID: 2606188074476775290, guid: e8d387e46e6028b44be7d3f70cf99724, type: 2}"
      },
      "2084700081": {
        "m_Name": "RightCard",
        "m_IsActive": "1",
        "m_Layer": "5"
      },
      "2084700082": {
        "m_Father": "{fileID: 1077409272}",
        "m_AnchorMin": "{x: 0.5, y: 0.5}",
        "m_AnchorMax": "{x: 0.5, y: 0.5}",
        "m_AnchoredPosition": "{x: 500, y: 0}",
        "m_SizeDelta": "{x: 440, y: 520}",
        "m_Pivot": "{x: 0.5, y: 0.5}"
      },
      "2084700084": {
        "m_RaycastTarget": "0",
        "m_Sprite": "guid:df0415a06f1a680e74dc0891d6fc115f",
        "m_Type": "0",
        "m_PreserveAspect": "1",
        "m_Color": "{r: 1, g: 1, b: 1, a: 1}"
      },
      "2084700121": {
        "m_Name": "NameRight",
        "m_IsActive": "1",
        "m_Layer": "5"
      },
      "2084700122": {
        "m_Father": "{fileID: 2084700082}",
        "m_AnchorMin": "{x: 0.5, y: 0.5}",
        "m_AnchorMax": "{x: 0.5, y: 0.5}",
        "m_AnchoredPosition": "{x: 0, y: -70}",
        "m_SizeDelta": "{x: 400, y: 54}",
        "m_Pivot": "{x: 0.5, y: 0.5}"
      },
      "2084700124": {
        "m_RaycastTarget": "0",
        "m_text": "Player 2",
        "m_fontSize": "36",
        "m_fontSizeBase": "36",
        "m_enableAutoSizing": "1",
        "m_fontSizeMin": "20",
        "m_fontSizeMax": "36",
        "m_HorizontalAlignment": "2",
        "m_VerticalAlignment": "512",
        "m_fontColor": "{r: 0.9843137, g: 0.9019608, b: 0.827451, a: 1}",
        "rgba": "4226208767",
        "m_fontAsset": "{fileID: 11400000, guid: e8d387e46e6028b44be7d3f70cf99724, type: 2}",
        "m_sharedMaterial": "{fileID: 2606188074476775290, guid: e8d387e46e6028b44be7d3f70cf99724, type: 2}"
      },
      "2084700091": {
        "m_Name": "AvatarRight",
        "m_IsActive": "1",
        "m_Layer": "5"
      },
      "2084700092": {
        "m_Father": "{fileID: 2084700082}",
        "m_AnchorMin": "{x: 0.5, y: 0.5}",
        "m_AnchorMax": "{x: 0.5, y: 0.5}",
        "m_AnchoredPosition": "{x: 0, y: 118}",
        "m_SizeDelta": "{x: 200, y: 200}",
        "m_Pivot": "{x: 0.5, y: 0.5}"
      },
      "2084700094": {
        "m_RaycastTarget": "0",
        "m_Sprite": "guid:4c7605730c2cb9b8efd7a41208f11476",
        "m_Type": "0",
        "m_PreserveAspect": "1",
        "m_Color": "{r: 1, g: 1, b: 1, a: 1}"
      },
      "2084700101": {
        "m_Name": "ScorePillRight",
        "m_IsActive": "1",
        "m_Layer": "5"
      },
      "2084700102": {
        "m_Father": "{fileID: 2084700082}",
        "m_AnchorMin": "{x: 0.5, y: 0.5}",
        "m_AnchorMax": "{x: 0.5, y: 0.5}",
        "m_AnchoredPosition": "{x: 0, y: -180}",
        "m_SizeDelta": "{x: 240, y: 90}",
        "m_Pivot": "{x: 0.5, y: 0.5}"
      },
      "2084700104": {
        "m_RaycastTarget": "0",
        "m_Sprite": "guid:81006c3b5cfc81ca45432505a78faa1b",
        "m_Type": "0",
        "m_PreserveAspect": "1",
        "m_Color": "{r: 1, g: 1, b: 1, a: 1}"
      },
      "2084700111": {
        "m_Name": "ScoreRight",
        "m_IsActive": "1",
        "m_Layer": "5"
      },
      "2084700112": {
        "m_Father": "{fileID: 2084700102}",
        "m_AnchorMin": "{x: 0.5, y: 0.5}",
        "m_AnchorMax": "{x: 0.5, y: 0.5}",
        "m_AnchoredPosition": "{x: 0, y: 0}",
        "m_SizeDelta": "{x: 200, y: 70}",
        "m_Pivot": "{x: 0.5, y: 0.5}"
      },
      "2084700114": {
        "m_RaycastTarget": "0",
        "m_text": "0",
        "m_fontSize": "44",
        "m_fontSizeBase": "44",
        "m_enableAutoSizing": "1",
        "m_fontSizeMin": "20",
        "m_fontSizeMax": "44",
        "m_HorizontalAlignment": "2",
        "m_VerticalAlignment": "512",
        "m_fontColor": "{r: 0.9843137, g: 0.9019608, b: 0.827451, a: 1}",
        "rgba": "4226208767",
        "m_fontAsset": "{fileID: 11400000, guid: e8d387e46e6028b44be7d3f70cf99724, type: 2}",
        "m_sharedMaterial": "{fileID: 2606188074476775290, guid: e8d387e46e6028b44be7d3f70cf99724, type: 2}"
      },
      "2084700131": {
        "m_Name": "VsBurst",
        "m_IsActive": "1",
        "m_Layer": "5"
      },
      "2084700132": {
        "m_Father": "{fileID: 1077409272}",
        "m_AnchorMin": "{x: 0.5, y: 0.5}",
        "m_AnchorMax": "{x: 0.5, y: 0.5}",
        "m_AnchoredPosition": "{x: 0, y: 60}",
        "m_SizeDelta": "{x: 190, y: 190}",
        "m_Pivot": "{x: 0.5, y: 0.5}"
      },
      "2084700134": {
        "m_RaycastTarget": "0",
        "m_Sprite": "guid:961bcf8e69b6371ba71ffcf06e8212f4",
        "m_Type": "0",
        "m_PreserveAspect": "1",
        "m_Color": "{r: 1, g: 1, b: 1, a: 1}"
      },
      "2084700161": {
        "m_Name": "GlowLeft",
        "m_IsActive": "1",
        "m_Layer": "5"
      },
      "2084700162": {
        "m_Father": "{fileID: 2084700152}",
        "m_AnchorMin": "{x: 0.5, y: 0.5}",
        "m_AnchorMax": "{x: 0.5, y: 0.5}",
        "m_AnchoredPosition": "{x: -500, y: 0}",
        "m_SizeDelta": "{x: 600, y: 680}",
        "m_Pivot": "{x: 0.5, y: 0.5}"
      },
      "2084700164": {
        "m_RaycastTarget": "0",
        "m_Sprite": "guid:b94b52c5a0fc185dd90e9565517aeb63",
        "m_Type": "0",
        "m_PreserveAspect": "1",
        "m_Color": "{r: 1, g: 1, b: 1, a: 1}"
      },
      "2084700171": {
        "m_Name": "CrownLeft",
        "m_IsActive": "1",
        "m_Layer": "5"
      },
      "2084700172": {
        "m_Father": "{fileID: 2084700152}",
        "m_AnchorMin": "{x: 0.5, y: 0.5}",
        "m_AnchorMax": "{x: 0.5, y: 0.5}",
        "m_AnchoredPosition": "{x: -500, y: 262}",
        "m_SizeDelta": "{x: 150, y: 104}",
        "m_Pivot": "{x: 0.5, y: 0.5}"
      },
      "2084700174": {
        "m_RaycastTarget": "0",
        "m_Sprite": "guid:3f05c53a702d7d1b132eeb386679f3a5",
        "m_Type": "0",
        "m_PreserveAspect": "1",
        "m_Color": "{r: 1, g: 1, b: 1, a: 1}"
      },
      "2084700181": {
        "m_Name": "DimRight",
        "m_IsActive": "1",
        "m_Layer": "5"
      },
      "2084700182": {
        "m_Father": "{fileID: 2084700152}",
        "m_AnchorMin": "{x: 0.5, y: 0.5}",
        "m_AnchorMax": "{x: 0.5, y: 0.5}",
        "m_AnchoredPosition": "{x: 500, y: 0}",
        "m_SizeDelta": "{x: 440, y: 520}",
        "m_Pivot": "{x: 0.5, y: 0.5}"
      },
      "2084700184": {
        "m_RaycastTarget": "0",
        "m_Sprite": "guid:8bfc1b945ce70a1a6b9e62fa1022d6f5",
        "m_Type": "0",
        "m_PreserveAspect": "1",
        "m_Color": "{r: 1, g: 1, b: 1, a: 1}"
      },
      "2084700201": {
        "m_Name": "GlowRight",
        "m_IsActive": "1",
        "m_Layer": "5"
      },
      "2084700202": {
        "m_Father": "{fileID: 2084700192}",
        "m_AnchorMin": "{x: 0.5, y: 0.5}",
        "m_AnchorMax": "{x: 0.5, y: 0.5}",
        "m_AnchoredPosition": "{x: 500, y: 0}",
        "m_SizeDelta": "{x: 600, y: 680}",
        "m_Pivot": "{x: 0.5, y: 0.5}"
      },
      "2084700204": {
        "m_RaycastTarget": "0",
        "m_Sprite": "guid:b94b52c5a0fc185dd90e9565517aeb63",
        "m_Type": "0",
        "m_PreserveAspect": "1",
        "m_Color": "{r: 1, g: 1, b: 1, a: 1}"
      },
      "2084700211": {
        "m_Name": "CrownRight",
        "m_IsActive": "1",
        "m_Layer": "5"
      },
      "2084700212": {
        "m_Father": "{fileID: 2084700192}",
        "m_AnchorMin": "{x: 0.5, y: 0.5}",
        "m_AnchorMax": "{x: 0.5, y: 0.5}",
        "m_AnchoredPosition": "{x: 500, y: 262}",
        "m_SizeDelta": "{x: 150, y: 104}",
        "m_Pivot": "{x: 0.5, y: 0.5}"
      },
      "2084700214": {
        "m_RaycastTarget": "0",
        "m_Sprite": "guid:3f05c53a702d7d1b132eeb386679f3a5",
        "m_Type": "0",
        "m_PreserveAspect": "1",
        "m_Color": "{r: 1, g: 1, b: 1, a: 1}"
      },
      "2084700221": {
        "m_Name": "DimLeft",
        "m_IsActive": "1",
        "m_Layer": "5"
      },
      "2084700222": {
        "m_Father": "{fileID: 2084700192}",
        "m_AnchorMin": "{x: 0.5, y: 0.5}",
        "m_AnchorMax": "{x: 0.5, y: 0.5}",
        "m_AnchoredPosition": "{x: -500, y: 0}",
        "m_SizeDelta": "{x: 440, y: 520}",
        "m_Pivot": "{x: 0.5, y: 0.5}"
      },
      "2084700224": {
        "m_RaycastTarget": "0",
        "m_Sprite": "guid:8bfc1b945ce70a1a6b9e62fa1022d6f5",
        "m_Type": "0",
        "m_PreserveAspect": "1",
        "m_Color": "{r: 1, g: 1, b: 1, a: 1}"
      },
      "2084700231": {
        "m_Name": "Continue",
        "m_IsActive": "1",
        "m_Layer": "5"
      },
      "2084700232": {
        "m_Father": "{fileID: 1077409272}",
        "m_AnchorMin": "{x: 0.5, y: 0.5}",
        "m_AnchorMax": "{x: 0.5, y: 0.5}",
        "m_AnchoredPosition": "{x: 0, y: -356}",
        "m_SizeDelta": "{x: 520, y: 140}",
        "m_Pivot": "{x: 0.5, y: 0.5}"
      },
      "2084700234": {
        "m_RaycastTarget": "1",
        "m_Sprite": "guid:71bf928b2639a458daf7f1a79bfaf95a",
        "m_Type": "0",
        "m_PreserveAspect": "1",
        "m_Color": "{r: 1, g: 1, b: 1, a: 1}"
      },
      "2084700235": {
        "m_Transition": "1",
        "m_Interactable": "1",
        "m_TargetGraphic": "{fileID: 2084700234}"
      },
      "2084700241": {
        "m_Name": "Label",
        "m_IsActive": "1",
        "m_Layer": "5"
      },
      "2084700242": {
        "m_Father": "{fileID: 2084700232}",
        "m_AnchorMin": "{x: 0.5, y: 0.5}",
        "m_AnchorMax": "{x: 0.5, y: 0.5}",
        "m_AnchoredPosition": "{x: 0, y: 0}",
        "m_SizeDelta": "{x: 440, y: 120}",
        "m_Pivot": "{x: 0.5, y: 0.5}"
      },
      "2084700244": {
        "m_RaycastTarget": "0",
        "m_text": "Continue",
        "m_fontSize": "50",
        "m_fontSizeBase": "50",
        "m_enableAutoSizing": "0",
        "m_fontSizeMin": "18",
        "m_fontSizeMax": "72",
        "m_HorizontalAlignment": "2",
        "m_VerticalAlignment": "512",
        "m_fontColor": "{r: 0.1019608, g: 0.054902, b: 0.0627451, a: 1}",
        "rgba": "437129471",
        "m_fontAsset": "{fileID: 11400000, guid: e8d387e46e6028b44be7d3f70cf99724, type: 2}",
        "m_sharedMaterial": "{fileID: 2606188074476775290, guid: e8d387e46e6028b44be7d3f70cf99724, type: 2}"
      },
      "2084700011": {
        "m_Name": "Title",
        "m_IsActive": "1",
        "m_Layer": "5"
      },
      "2084700012": {
        "m_Father": "{fileID: 1077409272}",
        "m_AnchorMin": "{x: 0.5, y: 0.5}",
        "m_AnchorMax": "{x: 0.5, y: 0.5}",
        "m_AnchoredPosition": "{x: -300, y: 342}",
        "m_SizeDelta": "{x: 190, y: 38}",
        "m_Pivot": "{x: 0.5, y: 0.5}"
      },
      "2084700014": {
        "m_RaycastTarget": "0",
        "m_Sprite": "guid:da6c56300fee4054280942410aef5e4b",
        "m_Type": "0",
        "m_PreserveAspect": "1",
        "m_Color": "{r: 1, g: 1, b: 1, a: 1}"
      },
      "2084700141": {
        "m_Name": "VsText",
        "m_IsActive": "1",
        "m_Layer": "5"
      },
      "2084700142": {
        "m_Father": "{fileID: 2084700132}",
        "m_AnchorMin": "{x: 0.5, y: 0.5}",
        "m_AnchorMax": "{x: 0.5, y: 0.5}",
        "m_AnchoredPosition": "{x: 0, y: 0}",
        "m_SizeDelta": "{x: 220, y: 60}",
        "m_Pivot": "{x: 0.5, y: 0.5}"
      },
      "2084700144": {
        "m_RaycastTarget": "0",
        "m_text": "Vs",
        "m_fontSize": "80",
        "m_fontSizeBase": "80",
        "m_enableAutoSizing": "0",
        "m_fontSizeMin": "18",
        "m_fontSizeMax": "72",
        "m_HorizontalAlignment": "2",
        "m_VerticalAlignment": "512",
        "m_fontColor": "{r: 0.9843137, g: 0.9019608, b: 0.827451, a: 1}",
        "rgba": "4226208767",
        "m_fontAsset": "{fileID: 11400000, guid: e8d387e46e6028b44be7d3f70cf99724, type: 2}",
        "m_sharedMaterial": "{fileID: 2606188074476775290, guid: e8d387e46e6028b44be7d3f70cf99724, type: 2}"
      },
      "2084700151": {
        "m_Name": "WinnerLeft",
        "m_IsActive": "0"
      },
      "2084700152": {
        "m_Father": "{fileID: 1077409272}",
        "m_AnchoredPosition": "{x: 0, y: 0}",
        "m_SizeDelta": "{x: 0, y: 0}"
      },
      "2084700191": {
        "m_Name": "WinnerRight",
        "m_IsActive": "0"
      },
      "2084700192": {
        "m_Father": "{fileID: 1077409272}",
        "m_AnchoredPosition": "{x: 0, y: 0}",
        "m_SizeDelta": "{x: 0, y: 0}"
      },
      "2084700251": {
        "m_Name": "Rules",
        "m_IsActive": "1",
        "m_Layer": "0"
      },
      "2084700253": {
        "continueButton": "{fileID: 2084700235}",
        "winnerLeft": "{fileID: 2084700151}",
        "winnerRight": "{fileID: 2084700191}",
        "nameLeft": "{fileID: 2084700074}",
        "scoreLeft": "{fileID: 2084700064}",
        "scoreRight": "{fileID: 2084700114}"
      },
      "2084700301": {
        "m_Name": "TitleText",
        "m_IsActive": "1"
      },
      "2084700302": {
        "m_Father": "{fileID: 2084700022}",
        "m_AnchorMin": "{x: 0.5, y: 0.5}",
        "m_AnchorMax": "{x: 0.5, y: 0.5}",
        "m_AnchoredPosition": "{x: 80, y: 0}",
        "m_SizeDelta": "{x: 520, y: 110}",
        "m_Pivot": "{x: 0.5, y: 0.5}"
      },
      "2084700303": {
        "m_GameObject": "{fileID: 2084700301}",
        "m_CullTransparentMesh": "1"
      },
      "2084700304": {
        "m_text": "WINNER",
        "m_fontAsset": "{fileID: 11400000, guid: e8d387e46e6028b44be7d3f70cf99724, type: 2}",
        "m_sharedMaterial": "{fileID: 2606188074476775290, guid: e8d387e46e6028b44be7d3f70cf99724, type: 2}",
        "m_fontSize": "64",
        "m_fontSizeBase": "64",
        "m_fontStyle": "0",
        "rgba": "4226208767",
        "m_fontColor": "{r: 0.9843137, g: 0.9019608, b: 0.827451, a: 1}",
        "m_enableAutoSizing": "0",
        "m_HorizontalAlignment": "2",
        "m_VerticalAlignment": "512",
        "m_RaycastTarget": "0",
        "m_TextWrappingMode": "1",
        "m_overflowMode": "0"
      },
      "2084700311": {
        "m_Name": "BadgeLeft",
        "m_IsActive": "1"
      },
      "2084700312": {
        "m_Father": "{fileID: 2084700152}",
        "m_AnchorMin": "{x: 0.5, y: 0.5}",
        "m_AnchorMax": "{x: 0.5, y: 0.5}",
        "m_AnchoredPosition": "{x: -500, y: -286}",
        "m_SizeDelta": "{x: 360, y: 72}",
        "m_Pivot": "{x: 0.5, y: 0.5}"
      },
      "2084700313": {
        "m_GameObject": "{fileID: 2084700311}",
        "m_CullTransparentMesh": "1"
      },
      "2084700314": {
        "m_text": "WINNER",
        "m_fontAsset": "{fileID: 11400000, guid: e8d387e46e6028b44be7d3f70cf99724, type: 2}",
        "m_sharedMaterial": "{fileID: 2606188074476775290, guid: e8d387e46e6028b44be7d3f70cf99724, type: 2}",
        "m_fontSize": "40",
        "m_fontSizeBase": "40",
        "m_fontStyle": "0",
        "rgba": "437129471",
        "m_fontColor": "{r: 0.1019608, g: 0.054902, b: 0.0627451, a: 1}",
        "m_enableAutoSizing": "0",
        "m_HorizontalAlignment": "2",
        "m_VerticalAlignment": "512",
        "m_RaycastTarget": "0",
        "m_TextWrappingMode": "1",
        "m_overflowMode": "0"
      },
      "2084700321": {
        "m_Name": "BadgeRight",
        "m_IsActive": "1"
      },
      "2084700322": {
        "m_Father": "{fileID: 2084700192}",
        "m_AnchorMin": "{x: 0.5, y: 0.5}",
        "m_AnchorMax": "{x: 0.5, y: 0.5}",
        "m_AnchoredPosition": "{x: 500, y: -286}",
        "m_SizeDelta": "{x: 360, y: 72}",
        "m_Pivot": "{x: 0.5, y: 0.5}"
      },
      "2084700323": {
        "m_GameObject": "{fileID: 2084700321}",
        "m_CullTransparentMesh": "1"
      },
      "2084700324": {
        "m_text": "WINNER",
        "m_fontAsset": "{fileID: 11400000, guid: e8d387e46e6028b44be7d3f70cf99724, type: 2}",
        "m_sharedMaterial": "{fileID: 2606188074476775290, guid: e8d387e46e6028b44be7d3f70cf99724, type: 2}",
        "m_fontSize": "40",
        "m_fontSizeBase": "40",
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
    "inactive_gos": [
      2084700151,
      2084700191
    ]
  },
  "capture": {
    "fresh_dir": "Temp/screen-captures/pvpresult",
    "baseline_dir": "Docs/art/verify/pvpresult/capture",
    "sizes": [
      "1900x900",
      "1600x900",
      "1950x900"
    ],
    "states": [
      {
        "id": "pvpresult_left_wins",
        "show": [
          1077409266,
          2084700151
        ],
        "hide": [
          2084700191
        ]
      },
      {
        "id": "pvpresult_right_wins",
        "show": [
          1077409266,
          2084700191
        ],
        "hide": [
          2084700151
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
        "state": "both",
        "rect": [
          -150,
          100,
          30,
          12
        ],
        "rgb": [
          [
            25,
            39
          ],
          [
            3,
            11
          ],
          [
            29,
            44
          ]
        ],
        "min_fraction": 0.9,
        "why": "backdrop ground plum-ink entre card izq y VS (medido (31,6,36) sd 1 en ambos estados)"
      },
      {
        "state": "both",
        "rect": [
          150,
          100,
          30,
          12
        ],
        "rgb": [
          [
            25,
            39
          ],
          [
            3,
            11
          ],
          [
            29,
            44
          ]
        ],
        "min_fraction": 0.9,
        "why": "backdrop ground plum-ink entre VS y card der (medido (31,6,36))"
      },
      {
        "state": "both",
        "rect": [
          0,
          -110,
          40,
          20
        ],
        "rgb": [
          [
            25,
            39
          ],
          [
            3,
            11
          ],
          [
            29,
            44
          ]
        ],
        "min_fraction": 0.9,
        "why": "backdrop ground plum-ink entre VS y Continue (medido (31,6,36))"
      },
      {
        "state": "both",
        "rect": [
          -920,
          415,
          20,
          14
        ],
        "rgb": [
          [
            215,
            255
          ],
          [
            85,
            145
          ],
          [
            0,
            40
          ]
        ],
        "min_fraction": 0.85,
        "why": "backdrop esquina sup-izq naranja (medido (244,115,13) sd 7)"
      },
      {
        "state": "both",
        "rect": [
          900,
          420,
          20,
          12
        ],
        "rgb": [
          [
            85,
            125
          ],
          [
            45,
            80
          ],
          [
            100,
            145
          ]
        ],
        "min_fraction": 0.9,
        "why": "backdrop esquina sup-der plum-violeta (medido (103,61,124) sd 1)"
      },
      {
        "state": "both",
        "rect": [
          -900,
          -425,
          20,
          10
        ],
        "rgb": [
          [
            0,
            45
          ],
          [
            95,
            160
          ],
          [
            105,
            175
          ]
        ],
        "min_fraction": 0.85,
        "why": "backdrop esquina inf-izq teal (medido (12,127,141) sd 6)"
      },
      {
        "state": "both",
        "rect": [
          -60,
          352,
          30,
          12
        ],
        "rgb": [
          [
            40,
            62
          ],
          [
            22,
            42
          ],
          [
            36,
            58
          ]
        ],
        "min_fraction": 0.9,
        "why": "placa titulo cuerpo plum central (medido (50,32,47) sd 1)"
      },
      {
        "state": "both",
        "rect": [
          -390,
          293,
          24,
          4
        ],
        "rgb": [
          [
            190,
            245
          ],
          [
            8,
            40
          ],
          [
            65,
            110
          ]
        ],
        "min_fraction": 0.9,
        "why": "placa acento magenta izq (medido (217,20,86) sd 1)"
      },
      {
        "state": "both",
        "rect": [
          380,
          293,
          24,
          4
        ],
        "rgb": [
          [
            0,
            35
          ],
          [
            145,
            195
          ],
          [
            150,
            200
          ]
        ],
        "min_fraction": 0.9,
        "why": "placa acento teal der (medido (8,170,177) sd 2)"
      },
      {
        "state": "both",
        "rect": [
          -560,
          -180,
          30,
          14
        ],
        "rgb": [
          [
            26,
            46
          ],
          [
            12,
            30
          ],
          [
            22,
            40
          ]
        ],
        "min_fraction": 0.9,
        "why": "score pill izq cuerpo oscuro plano fuera del digito (medido (36,20,31) sd 1)"
      },
      {
        "state": "both",
        "rect": [
          530,
          -180,
          30,
          14
        ],
        "rgb": [
          [
            26,
            46
          ],
          [
            12,
            30
          ],
          [
            22,
            40
          ]
        ],
        "min_fraction": 0.9,
        "why": "score pill der cuerpo oscuro plano fuera del digito (medido (35,21,30) sd 1)"
      },
      {
        "state": "both",
        "rect": [
          0,
          142,
          10,
          8
        ],
        "rgb": [
          [
            185,
            255
          ],
          [
            75,
            155
          ],
          [
            0,
            45
          ]
        ],
        "min_fraction": 0.45,
        "why": "VS burst punta superior borde naranja (medido (219,108,16))"
      },
      {
        "state": "both",
        "rect": [
          -180,
          -356,
          30,
          16
        ],
        "rgb": [
          [
            210,
            255
          ],
          [
            92,
            132
          ],
          [
            2,
            30
          ]
        ],
        "min_fraction": 0.9,
        "why": "Continue pill cuerpo naranja (medido (234,112,12) sd 2)"
      },
      {
        "state": "both",
        "rect": [
          -170,
          -320,
          30,
          8
        ],
        "rgb": [
          [
            225,
            255
          ],
          [
            135,
            200
          ],
          [
            55,
            130
          ]
        ],
        "min_fraction": 0.55,
        "why": "Continue pill gloss bone superior (medido (248,172,94) sd 18/32)"
      },
      {
        "state": "pvpresult_left_wins",
        "rect": [
          -712,
          0,
          4,
          14
        ],
        "rgb": [
          [
            215,
            255
          ],
          [
            95,
            140
          ],
          [
            5,
            40
          ]
        ],
        "min_fraction": 0.9,
        "why": "card izq rim naranja encendido (medido (243,117,21) sd 2/1/0)"
      },
      {
        "state": "pvpresult_left_wins",
        "rect": [
          -594,
          116,
          6,
          8
        ],
        "rgb": [
          [
            215,
            255
          ],
          [
            95,
            140
          ],
          [
            8,
            45
          ]
        ],
        "min_fraction": 0.85,
        "why": "avatar izq aro naranja encendido (medido (243,116,24) sd 6/2/3)"
      },
      {
        "state": "pvpresult_left_wins",
        "rect": [
          -650,
          300,
          30,
          16
        ],
        "rgb": [
          [
            170,
            255
          ],
          [
            120,
            200
          ],
          [
            15,
            90
          ]
        ],
        "min_fraction": 0.6,
        "why": "glow ganador izq banda dorada superior (medido (212,162,52) sd 29/25/3; en right_wins ground (33,7,37))"
      },
      {
        "state": "pvpresult_left_wins",
        "rect": [
          -514,
          250,
          28,
          10
        ],
        "rgb": [
          [
            225,
            255
          ],
          [
            160,
            210
          ],
          [
            20,
            70
          ]
        ],
        "min_fraction": 0.9,
        "why": "corona dorada sobre card izq (medido (250,186,44) sd 1; en right_wins velada (112,54,20))"
      },
      {
        "state": "pvpresult_left_wins",
        "rect": [
          712,
          0,
          4,
          14
        ],
        "rgb": [
          [
            15,
            42
          ],
          [
            55,
            92
          ],
          [
            62,
            100
          ]
        ],
        "min_fraction": 0.8,
        "why": "velo dim sobre card der: rim teal oscurecido (medido (27,73,80) sd 8/5/5; sin velo (8,169,176))"
      },
      {
        "state": "pvpresult_left_wins",
        "rect": [
          640,
          190,
          30,
          16
        ],
        "rgb": [
          [
            27,
            34
          ],
          [
            13,
            19
          ],
          [
            20,
            28
          ]
        ],
        "min_fraction": 0.9,
        "why": "velo dim sobre card der: cuerpo oscurecido (medido (31,16,24) sd 0; sin velo (38,23,37))"
      },
      {
        "state": "pvpresult_left_wins",
        "rect": [
          -501,
          -180,
          26,
          36
        ],
        "rgb": [
          [
            185,
            255
          ],
          [
            165,
            245
          ],
          [
            145,
            235
          ]
        ],
        "min_fraction": 0.18,
        "why": "digito bone '0' en score pill izq (TMP 44pt bone-light; bbox glifo 20x31u en (-500,-180), medido ~0.23)"
      },
      {
        "state": "pvpresult_right_wins",
        "rect": [
          710,
          0,
          4,
          14
        ],
        "rgb": [
          [
            0,
            35
          ],
          [
            145,
            195
          ],
          [
            150,
            200
          ]
        ],
        "min_fraction": 0.9,
        "why": "card der rim teal encendido (medido (8,169,176) sd 0/0/0)"
      },
      {
        "state": "pvpresult_right_wins",
        "rect": [
          594,
          116,
          6,
          8
        ],
        "rgb": [
          [
            0,
            35
          ],
          [
            145,
            195
          ],
          [
            150,
            200
          ]
        ],
        "min_fraction": 0.85,
        "why": "avatar der aro teal encendido (medido (9,169,176) sd 1/2/2)"
      },
      {
        "state": "pvpresult_right_wins",
        "rect": [
          650,
          300,
          30,
          16
        ],
        "rgb": [
          [
            170,
            255
          ],
          [
            120,
            200
          ],
          [
            15,
            90
          ]
        ],
        "min_fraction": 0.6,
        "why": "glow ganador der banda dorada superior (espejo; medido igual que el izq)"
      },
      {
        "state": "pvpresult_right_wins",
        "rect": [
          514,
          250,
          28,
          10
        ],
        "rgb": [
          [
            225,
            255
          ],
          [
            160,
            210
          ],
          [
            20,
            70
          ]
        ],
        "min_fraction": 0.9,
        "why": "corona dorada sobre card der (medido (250,186,44) sd 1)"
      },
      {
        "state": "pvpresult_right_wins",
        "rect": [
          -712,
          0,
          4,
          14
        ],
        "rgb": [
          [
            90,
            135
          ],
          [
            35,
            80
          ],
          [
            8,
            45
          ]
        ],
        "min_fraction": 0.8,
        "why": "velo dim sobre card izq: rim naranja oscurecido (medido (110,55,26) sd 5/6/7; sin velo (243,117,21))"
      },
      {
        "state": "pvpresult_right_wins",
        "rect": [
          -670,
          190,
          30,
          16
        ],
        "rgb": [
          [
            28,
            35
          ],
          [
            13,
            20
          ],
          [
            20,
            28
          ]
        ],
        "min_fraction": 0.9,
        "why": "velo dim sobre card izq: cuerpo oscurecido (medido (32,16,24) sd 0; sin velo (40,23,36))"
      },
      {
        "state": "pvpresult_right_wins",
        "rect": [
          501,
          -180,
          26,
          36
        ],
        "rgb": [
          [
            185,
            255
          ],
          [
            165,
            245
          ],
          [
            145,
            235
          ]
        ],
        "min_fraction": 0.18,
        "why": "digito bone '0' en score pill der (TMP 44pt bone-light; bbox glifo 20x31u en (500,-180), medido ~0.23)"
      },
      {
        "state": "both",
        "rect": [
          250,
          352,
          40,
          16
        ],
        "rgb": [
          [
            40,
            62
          ],
          [
            22,
            43
          ],
          [
            37,
            58
          ]
        ],
        "min_fraction": 0.9,
        "why": "placa titulo cuerpo plum en la zona libre px 230..770 a la derecha del headline TMP 'WINNER' (medido del raster (50,32,47) sd 1); sin glifos"
      },
      {
        "state": "both",
        "rect": [
          80,
          352,
          300,
          60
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
        "min_fraction": 0.2,
        "why": "cobertura de tinta del headline TMP 'WINNER' 64pt bone-light #FBE6D3 sobre la placa plum (glifo ~233x45u centrado en (80,352)); medido en P3 sobre las 6 baselines: 0.2882 / 0.2801 / 0.2850 (1900x900 / 1600x900 / 1950x900); min_fraction 0.20 = 0.2801 - 0.08"
      },
      {
        "state": "pvpresult_left_wins",
        "rect": [
          -500,
          -286,
          300,
          36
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
        "min_fraction": 0.09,
        "why": "cobertura de tinta ink #1A0E10 del badge TMP 'WINNER' 40pt en el lado ganador izq (WinnerLeft) en (-+500,-286) sobre la banda del aura (glifo ~146x29u); medido en P3 sobre las 3 baselines del estado: 0.1829 / 0.1802 / 0.1794 (1900x900 / 1600x900 / 1950x900); min_fraction 0.09 = 0.1794 - 0.08"
      },
      {
        "state": "pvpresult_right_wins",
        "rect": [
          500,
          -286,
          300,
          36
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
        "min_fraction": 0.09,
        "why": "cobertura de tinta ink #1A0E10 del badge TMP 'WINNER' 40pt en el lado ganador der (WinnerRight) en (-+500,-286) sobre la banda del aura (glifo ~146x29u); medido en P3 sobre las 3 baselines del estado: 0.1820 / 0.1806 / 0.1789 (1900x900 / 1600x900 / 1950x900); min_fraction 0.09 = 0.1794 - 0.08"
      },
      {
        "state": "pvpresult_left_wins",
        "rect": [
          500,
          -286,
          60,
          16
        ],
        "rgb": [
          [
            21,
            42
          ],
          [
            0,
            17
          ],
          [
            26,
            46
          ]
        ],
        "min_fraction": 0.9,
        "why": "lado perdedor (der) sin badge: backdrop ground plum-ink en (500,-286) (medido del backdrop (31,7,36); el ink del badge (26,14,16) queda fuera del rango por B=16 < 26)"
      },
      {
        "state": "pvpresult_right_wins",
        "rect": [
          -500,
          -286,
          60,
          16
        ],
        "rgb": [
          [
            21,
            42
          ],
          [
            0,
            17
          ],
          [
            26,
            46
          ]
        ],
        "min_fraction": 0.9,
        "why": "lado perdedor (izq) sin badge: backdrop ground plum-ink en (-500,-286) (medido del backdrop (31,7,36); el ink del badge queda fuera del rango)"
      }
    ]
  }
}
```
