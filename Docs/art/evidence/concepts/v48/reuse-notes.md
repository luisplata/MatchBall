# v48 — Lobby produccion vertical (Screen Kit v1.4) — candidatos Layer, previews @2x y backdrop aprobado

- Cambio SDD: `lobby-pve` (pantalla `lobby`, `art_dir "Lobby"`, escena
  `Assets/Scenes/Lobby.unity`). Corrige el layout horizontal del change `lobby`
  (waves v42/v43/v44-verify): Lobby es PvE-only (`MainMenu` -> `Matching` -> `Lobby` -> `Game`)
  y se compone en **VERTICAL** segun el concepto aprobado
  `Docs/art/evidence/concepts/v13/lobby.jpg` (562x1000, sha256
  `76e2a6f838421bd5603cdfb79a4f5996a2875f669e2aff6d31b641177d486a78`), que es la referencia
  contractual (`reference.wave = "v13"`). Sin wave de concepto: v13 ya estaba aprobado.
- Fecha: 2026-12-20. Repo `D:/Unity/MatchBall`, rama `main`.
- Contrato: `Docs/art/screens/lobby.md` (11 piezas, 10 nodos + 1 `sprite_fields`, 145
  `preserve_docs`, 16 probes / 27 entradas, captura `lobby_profile`/`lobby_countdown` en
  900x1900 / 900x1600 / 900x1950, frame 900x1900 match 0, safe_core 900x1600).
- Presupuesto: **6.8 CU** de un cap de **24 CU** (`estimated_cu 6.8`, `cap_cu 24`, `spent_cu
  6.8`): 1 corrida Layer de 4 variantes, 0 CU de SVG (Chrome headless). Balance del workspace
  `f961d473-cc56-4193-aad7-e2a65c0d24f4`: **279.03363 -> 272.23363 CU**.
- Aprobacion: `maintainer (auto-delegated)`, **2026-12-20** por pieza. Pagina de revision:
  <https://luisplata.github.io/MatchBall/v48/index.html>.
- **Supersede**: esta wave reemplaza la produccion horizontal de **v43** (y el concepto
  compuesto de **v42**, capturas **v44-verify**), que se preservan en `concepts/` como
  historia sin referencia en el contrato. Mismos ids/GUIDs de pieza; px/raster nuevos.

## Contenido (cada archivo es copia byte a byte del raster aprobado en `Docs/art/ui/lobby/approved/`)

| Archivo v48 | Pieza | px entrega | @2x / fuente | sha256 |
|---|---|---|---|---|
| `lobby_backdrop_preview.png` | `ui_lobby_backdrop_01` | 1080x1920 opaco | Layer candidato B `7cd89572-ccba-4337-a356-e6b020e02fbb` | `f2194a9d290eddaab751c90515eddd23067785dff0ac4eea478d0979eb45f1d2` |
| `lobby_title_plate_preview_2x.png` | `ui_lobby_title_plate_01` | 840x150 cutout | SVG 1680x300 | `6cf7ba8831f37cdf15b360e2179444b75180cfc69348ac80367fa51baaf63796` |
| `lobby_row_halo_preview_2x.png` | `ui_lobby_row_halo_01` | 820x1100 cutout | SVG 1640x2200 | `058c63f2fcf4a579c02f9a2e4a696e8ac7715f9573ed17beedb83b3352543231` |
| `lobby_player_card_left_preview_2x.png` | `ui_lobby_player_card_left_01` | 336x520 cutout | SVG 672x1040 | `10a56c5fb2ed0c2967b5be9b05095059f2abb320379e4a996687004c7bdafa6e` |
| `lobby_player_card_right_preview_2x.png` | `ui_lobby_player_card_right_01` | 336x520 cutout | SVG 672x1040 | `8b22bd06b815ba3adbd6503d392fc9fd0c0eacbba03a1b060ecbd99ab3d78e76` |
| `lobby_avatar_left_preview_2x.png` | `ui_lobby_avatar_left_01` | 224x224 cutout | SVG 448x448 | `45b067fc6914315653d10379f6d444c0901ea05296b2f2fd68dbe6ee3f96b2ac` |
| `lobby_avatar_right_preview_2x.png` | `ui_lobby_avatar_right_01` | 224x224 cutout | SVG 448x448 | `d65e9270df77d45bcac39c951f73afa0d5892b15a9040abbc19094087a5f9e23` |
| `lobby_vs_preview_2x.png` | `ui_lobby_vs_01` | 190x190 cutout | SVG 380x380 | `35697db814d535a134d342b7b57557a4ba43c00adfe3df4cc900d635b64cc62b` |
| `lobby_countdown_rail_preview_2x.png` | `ui_lobby_countdown_rail_01` | 560x56 cutout | SVG 1120x112 | `efd0dfdbcc46f28b56f22eda47ff675ec83909e2f471de32a18c8dbf0620b021` |
| `lobby_countdown_fill_preview_2x.png` | `ui_lobby_countdown_fill_01` | 560x56 cutout | SVG 1120x112 | `b5d018db80ba5eb8a96417123d16e7bd41c2c0e3f072d325fd196ea05225964e` |
| `lobby_ready_pill_preview_2x.png` | `ui_lobby_ready_pill_01` | 480x104 cutout | SVG 960x208 | `fe242f5e28ab1aeab3c32f1c613ce0e62854a940033fa5c1d490965325998dae` |

- Los `review_url` del contrato apuntan a estos archivos:
  `https://luisplata.github.io/MatchBall/v48/<archivo>`.
- 4 piezas SVG conservan la geometria ya vertical del restyle horizontal (`title_plate`
  840x150, `vs` 190x190, `countdown_rail/fill` 560x56): mismo SVG/GUID/sha @2x, re-rasterizado
  y sobrescrito en `approved/` byte a byte. 6 SVG nuevos verticales: `row_halo` 820x1100,
  `player_card_left/right` 336x520, `avatar_left/right` 224x224, `ready_pill` 480x104.
- Rasters @2x: Google Chrome 159.0.8154.112 headless, fondo transparente, viewport exacto @2x;
  RGBA8; 4 esquinas alpha 0; cobertura opaque 97.1% / 0.1% (halo alpha max 255) / 97.6% /
  97.6% / 75.3% / 75.3% / 39.6% / 94.0% / 90.2% / 89.5%; bbox no vacio 86.9% (halo) .. 99.5%
  (cards). Sin `<text>` ni `<image>` en las fuentes; VS sin letras; ready pill decorativa.

## Backdrop Layer — 4 candidatos verticales (1 corrida `run_model`, 1080x1920)

Workspace `f961d473-cc56-4193-aad7-e2a65c0d24f4`, reference set
`9c9955ea-f521-4fe1-b43e-9f11f699709d` (`matchballance-style-v1`, LoRA sobre flux), base model
`flux` auto-picked, modalidad image, `1080x1920`, `batch_size 4`, session
`9789710e-1da9-4c7f-b224-9688b9cb094f`, inference `936234d6-7a36-4c75-89f5-8c15d5883037`,
costo real **6.8 CU** (estimado 6.8; sin `parameters_adjusted`; LoRA aplicado). Sin guidance
files (v22 reuse-notes: el LoRA rechaza la imagen de concepto como reference_image; la corrida
es prompt + reference_sets). Prompt exacto:

> Vertical 9:16 mobile game PvE lobby screen background, MatchBallance style. Deep plum and ink ground (#1A0A0F, #251720, #382739, #462D4B). Neon liquid swirls, swirl line-art and splats concentrated along the left and right edges and in the four corners: hot magenta (#D91456, #EC0E4D), tangerine orange (#F47615, #F17B10), teal (#09A9B0, #6FC8C7), plum-violet blobs, sparkles and specks. Keep the central vertical band (middle 70% width across the full height) dark and free for chrome. No character, no text, no letters, no logo, no UI, no cards, no orbs, no rings, no avatars, no VS burst, no pill, no buttons, no frame, no border.

Metricas (Pillow sobre la ventana visible 900x1600: columna central = 70% de ancho x 50% de
alto centrada; blob = `(max-min)/max > 0.45` con max > 90; bordes = tiras laterales 16%;
esquinas = 4 cajas 30% x 18%; contraste = std de luminancia; selector = caja 620x760 centrada;
rail = caja 560x60 en (0,-580)):

| Candidato | Archivo | asset id | Columna / blob | Bordes | Esquinas TL/TR/BL/BR | Contraste | Selector / Rail | Veredicto |
|---|---|---|---|---|---|---|---|---|
| A | `bg_candidate_a_27e37ff5.png` | `27e37ff5-a84b-4062-a507-b55c2ebbad7d` | (30.1,7.8,28.1) / 0.037 | 0.438 | 0.317 / 0.631 / 0.637 / 0.565 | 29.3 | 3.0% / 0.1% | descartado |
| B | `bg_candidate_b_7cd89572.png` | `7cd89572-ccba-4337-a356-e6b020e02fbb` | (36.6,8.4,37.3) / 0.015 | 0.438 | 0.527 / 0.539 / 0.609 / 0.795 | 29.6 | 1.5% / 6.5% | **APROBADO** |
| C | `bg_candidate_c_f9055797.png` | `f9055797-ef51-4599-9a7d-b09ebd8adeb9` | (47.4,14.4,46.9) / 0.029 | 0.482 | 0.545 / 0.530 / 0.319 / 0.572 | 30.0 | 2.7% / 8.4% | descartado |
| D | `bg_candidate_d_6ace079c.png` | `6ace079c-ba8d-46fd-a7dd-e25e826dbb2b` | (20.8,7.0,21.6) / 0.012 | 0.419 | 0.521 / 0.671 / 0.565 / 0.774 | 34.0 | 1.6% / 20.6% | descartado |

- **Elegido B**: la banda central vertical mas limpia (centro x 300..600 full alto blob 0.2%;
  columna 0.015; selector 1.5%; cards 6.2/4.5%), las 4 esquinas saturadas y parejas
  (0.527..0.795), bordes 0.438 con swirls naranja/magenta/teal, contraste 29.6 y rail/ground
  oscuro (35,12,40); MAD de B contra A/C/D = 26.4 / 27.0 / 30.9. A tiene centro/selector mas
  cargados (3.0%) y esquinas desparejas (TL 0.317); C trae glow violeta central y BL floja
  (0.319); D tiene glow magenta/violeta central grande (centro 3.5%, rail 20.6%).
  `lobby_backdrop_preview.png` es copia byte a byte del candidato B (PNG RGB 1080x1920).
- Copia byte a byte como `Assets/Art/UI/Lobby/ui_lobby_backdrop_01.png` (build `op fit cover
  lanczos` a 1080x1920 -> sha256 `f2194a9d290eddaab751c90515eddd23067785dff0ac4eea478d0979eb45f1d2`,
  GUID `3b0c25f8-0b65-3cee-8a08-e6881df6749d`).

## Nota de reuso

- `title_plate`, `vs`, `countdown_rail`, `countdown_fill` conservan bytes @2x y sha de la
  etapa horizontal (misma geometria vertical 840x150 / 190x190 / 560x56); los `review_url` de
  esta wave apuntan a las copias de v48 (mismas bytes).
- El prefab compartido `PowerUpsSelectorPanel.prefab` no se toca en este change: Lobby usa la
  variante nueva `PowerUpsSelectorPanelPortrait.prefab` (P2a), documentada en el contrato.
