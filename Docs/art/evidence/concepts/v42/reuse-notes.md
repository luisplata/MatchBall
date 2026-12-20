# v42 — Lobby concepto horizontal (Screen Kit v1.4) — notas de reuso y aprobacion

- Cambio SDD: `lobby` (pantalla `lobby`, `art_dir "Lobby"`, escena `Assets/Scenes/Lobby.unity` +
  instancia embebida del selector compartido `PowerUpsSelectorPanel.prefab`, sin tocar el
  prefab). Regla cliente 2026-12-15: el flujo PvP se compone en HORIZONTAL. Concepto de
  lenguaje: `Docs/art/evidence/concepts/v13/lobby.jpg` (562x1000, sha256
  `76e2a6f838421bd5603cdfb79a4f5996a2875f669e2aff6d31b641177d486a78`), vertical.
- Composicion horizontal **compuesta** (definida por el design, no una corrida AI previa):
  `lobby_horizontal_concept.png` 1920x1080 = backdrop Layer (candidato D) + 10 piezas SVG +
  logo compartido `GameTitle` 190x38 en (-300,342), mapeados con `s = 1920/1900 = 1.010526`
  sobre el canvas visible 1900x1068.75 centrado en 1920x1080 (`px = (960 + x*s, 540 - y*s)`,
  tamano `(w*s, h*s)`). Estado **profile** (ShowProfile visible): RowHalo (0,0) 1500x520,
  TitlePlate (0,342) 840x150, GameTitle (-300,342) 190x38, PlayerCardLeft (-520,0) 400x500 +
  AvatarLeft (-520,110) 180x180, PlayerCardRight (520,0) 400x500 + AvatarRight (520,110)
  180x180, VsBurst (0,0) 190x190, ReadyPill (0,-386) 340x80, Slider rail (0,-300) 560x56 +
  fill sliced a 0.65 (ancho 364, borde 28/0/28/0; canvas x -280..84). Sin texto nuevo en la
  imagen: los TMP vivos "Player"/"NPC"/"Vs" se revisan en las capturas v44-verify y el smoke;
  el interior del selector (TMP H1 "Elegi tus power-ups", 4 tiles runtime, pills Listo/Volver)
  vive en el prefab instanciado (CanvasGroup alpha 0 en edit-mode), no se dibuja en la compuesta
  ni en las baselines y se revisa en el smoke Play.
- Presupuesto: **6.8 CU** de un cap de **24 CU** (`estimated_cu 6.8`, `cap_cu 24`, `spent_cu
  6.8`): 1 corrida Layer de 4 variantes, 0 CU de SVG (Chrome headless). Balance del workspace
  `f961d473-cc56-4193-aad7-e2a65c0d24f4`: **299.43363 -> 292.63363 CU**.
- Aprobacion: `maintainer (auto-delegated)`, **2026-12-20**: concepto horizontal compuesto y
  candidato D como backdrop de produccion (`ui_lobby_backdrop_01`). Pagina de revision:
  <https://luisplata.github.io/MatchBall/v42/index.html>; piezas @2x y backdrop en
  <https://luisplata.github.io/MatchBall/v43/index.html>.

## Backdrop Layer — 4 candidatos (1 corrida `run_model`, 1920x1080)

Workspace `f961d473-cc56-4193-aad7-e2a65c0d24f4`, reference set
`9c9955ea-f521-4fe1-b43e-9f11f699709d` (`matchballance-style-v1`, LoRA sobre flux), base model
`flux` auto-picked, modalidad image, `batch_size 4`, session
`5b5d2944-22fb-42ac-91a3-bf187e411978`, inference
`e85bb255-354a-454c-9dd4-85f60a934189`, costo real **6.8 CU** (estimado 6.8; sin
`parameters_adjusted`). Sin guidance file (v22 reuse-notes: flux rechaza la imagen de concepto
como reference_image; la corrida es solo prompt + reference_sets).

Prompt exacto:

> Horizontal 16:9 mobile game PvP lobby screen background, MatchBallance style. Deep plum and
> ink ground (#1A0A0F, #251720, #382739, #462D4B). Neon liquid swirl line-art and splats
> concentrated on the left and right edges and the four corners: hot magenta (#D91456,
> #EC0E4D), tangerine orange (#F47615, #F17B10), teal (#09A9B0, #6FC8C7), plum-violet blobs,
> sparkles and specks. Keep the central 70% (wide horizontal band across the middle) dark and
> free for chrome. No character, no text, no letters, no logo, no UI, no cards, no orbs, no
> rings, no avatars, no VS burst, no pill, no buttons, no frame, no border.

Metricas (Pillow; centro = banda central 70% x 50%; blob = pixeles saturados; bordes = tiras
laterales 12%; esquinas = 160x160 en cada punta):

| Slot | UUID | Archivo v42 | sha256 | Centro RGB | blob centro | bordes | Esquinas TL/TR/BL/BR | Estado |
|---|---|---|---|---|---|---|---|---|
| a | `069a5ac2-17e5-4980-941b-7f7fdcb858f0` | `bg_candidate_a_069a5ac2.png` | `2ff12cf47938d2cb85e670df1706f3be896ea85aa1a7afb2169fc4cf49c21e75` | (48.1,13.1,46.7) | 0.009 | 0.549 | naranja/magenta/magenta/teal | candidato (ground der con blob cerca de probe 0.21) |
| b | `e8fba414-44b3-47b0-b68c-203e88cfcfd5` | `bg_candidate_b_e8fba414.png` | `11cadb774d9dac663ae4ff2594d0c70199119f688a1e04e50e99cda13dc987e3` | (34.7,5.6,36.6) | 0.000 | 0.323 | ink/teal/magenta/ink | candidato (2 esquinas oscuras; blob con cara en sup-der: descartado) |
| c | `9efcf240-7080-44ba-ae79-12d2c085218e` | `bg_candidate_c_9efcf240.png` | `c830d8abd44799547165b91de32d413c082ea82836bf2e6d693081aa8b8cca83` | (39.8,9.7,47.5) | 0.001 | 0.421 | magenta/naranja/rojo/naranja | candidato (sin teal en esquinas) |
| d | `0c2a21dc-e6ee-460d-93bc-21b480dc614d` | `bg_candidate_d_0c2a21dc.png` | `c2cb0eab8add563dc5612769738c95fd2918ebafe0393c20ecce9929e41e33c5` | (39.3,9.5,41.1) | 0.000 | 0.591 | teal-naranja/naranja/magenta-teal/teal | **aprobado** |

Elegido el candidato **D** (`0c2a21dc-e6ee-460d-93bc-21b480dc614d`): centro 70% mas calmo
(39.3,9.5,41.1; blob 0.000), mayor densidad en bordes (0.591), 4 esquinas saturadas con las 3
familias de color y ground estable en las probes inferiores (38,9,39) y (38,9,38). Copia
aprobada byte a byte en `Docs/art/ui/lobby/approved/ui_lobby_backdrop_01.png` (PNG RGB
1920x1080; sha256 `c2cb0eab8add563dc5612769738c95fd2918ebafe0393c20ecce9929e41e33c5`).

## Composicion horizontal compuesta

`lobby_horizontal_concept.png` (1920x1080 RGB, estado profile): backdrop cover exacto 16:9;
orden back->front segun el orden de dibujo de la escena: RowHalo (0,0) 1500x520, TitlePlate
(0,342) 840x150, PlayerCardLeft (-520,0) 400x500, AvatarLeft (-520,110) 180x180,
PlayerCardRight (520,0) 400x500, AvatarRight (520,110) 180x180, VsBurst (0,0) 190x190,
ReadyPill (0,-386) 340x80, GameTitle (-300,342) 190x38, Slider rail (0,-300) 560x56, fill
sliced 0.65 (x -280..84). La compuesta no dibuja texto nuevo ni el interior del prefab.

## Piezas SVG (0 CU; previews @2x en v42 y v43)

10 fuentes en `Docs/art/ui/lobby/src/` sin `<text>` ni `<image>`, rasterizadas @2x con Google
Chrome 159.0.8154.112 headless (fondo transparente), aprobadas el 2026-12-20 y publicadas como
previews @2x en `v42/` (copia byte a byte del raster aprobado) y en `v43/` junto con el backdrop
aprobado:

| Pieza | px entrega | @2x | Contenido |
|---|---|---|---|
| `ui_lobby_title_plate_01` | 840x150 cutout | 1680x300 | placa plum redondeada rx 40, contorno ink, gloss, rim; acentos magenta (izq) y teal (der) en esquinas bajas; zonas planas logo (px 25..215) y TMP (px 230..770) |
| `ui_lobby_row_halo_01` | 1500x520 cutout | 3000x1040 | elipses punteadas concentricas teal/magenta/bone + corchetes laterales magenta/teal + destellos; centro transparente |
| `ui_lobby_player_card_left_01` | 400x500 cutout | 800x1000 | card plum rx 32, contorno ink, rim grueso naranja con gloss, rim interno, zona plana oscura para avatar+nombre |
| `ui_lobby_player_card_right_01` | 400x500 cutout | 800x1000 | idem con rim grueso teal |
| `ui_lobby_avatar_left_01` | 180x180 cutout | 360x360 | aro naranja grueso w 16 r 78 con contorno ink y gloss; disco plasma swirl magenta/teal/crema/plum |
| `ui_lobby_avatar_right_01` | 180x180 cutout | 360x360 | aro teal; disco plasma swirl naranja/magenta/plum/crema |
| `ui_lobby_vs_01` | 190x190 cutout | 380x380 | burst 8 puntas ink con borde naranja, burst interno, nucleo y 2 slashes bone; sin letras |
| `ui_lobby_countdown_rail_01` | 560x56 cutout | 1120x112 | pill ink/plum oscuro con rim teal, sombra interna y gloss; sin texto |
| `ui_lobby_countdown_fill_01` | 560x56 cutout | 1120x112 | pill teal -> mint con gloss bone superior; sliced border 28/0/28/0; sin texto |
| `ui_lobby_ready_pill_01` | 340x80 cutout | 680x160 | pill glossy naranja con contorno+shadow ink y barra placeholder bone 180x24 |

Previews en esta wave (`*_preview_2x.png`): `lobby_title_plate_preview_2x.png` (1680x300),
`lobby_row_halo_preview_2x.png` (3000x1040), `lobby_player_card_left_preview_2x.png` /
`lobby_player_card_right_preview_2x.png` (800x1000), `lobby_avatar_left_preview_2x.png` /
`lobby_avatar_right_preview_2x.png` (360x360), `lobby_vs_preview_2x.png` (380x380),
`lobby_countdown_rail_preview_2x.png` / `lobby_countdown_fill_preview_2x.png` (1120x112),
`lobby_ready_pill_preview_2x.png` (680x160). El backdrop aprobado se publica en
`v43/lobby_backdrop_preview.png`.

Decisiones de diseno: VS sin letras (el TMP "Vs" va encima); halo siempre activo detras de
perfil y selector; placa+logo visibles en ambas fases; 0 C# (sin lock landscape de dispositivo,
documentado como limitacion manual); ready pill decorativa (Lobby no tiene boton Listo; avance
automatico); sin stat rows (Lobby no tiene stats).
