# v43 — Lobby produccion (Screen Kit v1.4) — previews @2x y backdrop aprobado

- Wave de produccion de Lobby (horizontal). Concepto horizontal compuesto y candidatos Layer:
  `Docs/art/evidence/concepts/v42/` (aprobados el 2026-12-20, maintainer auto-delegated).
  Contrato: `Docs/art/screens/lobby.md`.
- Contenido (cada archivo es copia byte a byte del raster aprobado en
  `Docs/art/ui/lobby/approved/`):

| Archivo v43 | Pieza | px entrega | @2x / fuente | sha256 |
|---|---|---|---|---|
| `lobby_backdrop_preview.png` | `ui_lobby_backdrop_01` | 1920x1080 opaco | Layer candidato D `0c2a21dc-e6ee-460d-93bc-21b480dc614d` | `c2cb0eab8add563dc5612769738c95fd2918ebafe0393c20ecce9929e41e33c5` |
| `lobby_title_plate_preview_2x.png` | `ui_lobby_title_plate_01` | 840x150 cutout | SVG 1680x300 | `6cf7ba8831f37cdf15b360e2179444b75180cfc69348ac80367fa51baaf63796` |
| `lobby_row_halo_preview_2x.png` | `ui_lobby_row_halo_01` | 1500x520 cutout | SVG 3000x1040 | `e844443dbb2deb004eff746a1e87a45a5f8930887af8b74041f0faadbc4f3def` |
| `lobby_player_card_left_preview_2x.png` | `ui_lobby_player_card_left_01` | 400x500 cutout | SVG 800x1000 | `dfcfc656f0ef6d6107b5324dc4cb918ec2f1ae1ff4ac82308dd8f3ab27aa566f` |
| `lobby_player_card_right_preview_2x.png` | `ui_lobby_player_card_right_01` | 400x500 cutout | SVG 800x1000 | `b7c4b211284bfa2aa79d658dcd512e41e7412fb1d71e4877c649574ebab7e15f` |
| `lobby_avatar_left_preview_2x.png` | `ui_lobby_avatar_left_01` | 180x180 cutout | SVG 360x360 | `aedf9c66ea0943e9aca8fa7a617cb234669347ba547ee73b13b97b2303d639c3` |
| `lobby_avatar_right_preview_2x.png` | `ui_lobby_avatar_right_01` | 180x180 cutout | SVG 360x360 | `77cc4fde8c52655d049898248c75a9b5e8fa5dc2d8f058d423731ca8e6a012de` |
| `lobby_vs_preview_2x.png` | `ui_lobby_vs_01` | 190x190 cutout | SVG 380x380 | `35697db814d535a134d342b7b57557a4ba43c00adfe3df4cc900d635b64cc62b` |
| `lobby_countdown_rail_preview_2x.png` | `ui_lobby_countdown_rail_01` | 560x56 cutout | SVG 1120x112 | `efd0dfdbcc46f28b56f22eda47ff675ec83909e2f471de32a18c8dbf0620b021` |
| `lobby_countdown_fill_preview_2x.png` | `ui_lobby_countdown_fill_01` | 560x56 cutout (sliced 28/0/28/0) | SVG 1120x112 | `b5d018db80ba5eb8a96417123d16e7bd41c2c0e3f072d325fd196ea05225964e` |
| `lobby_ready_pill_preview_2x.png` | `ui_lobby_ready_pill_01` | 340x80 cutout | SVG 680x160 | `7c946200d5f0cb1ccd1543b43483cc1fb403aa74cf8b2d65f71dfd01ff46ed58` |

- Los `review_url` del contrato apuntan a estos archivos:
  `https://luisplata.github.io/MatchBall/v43/<archivo>`. Pagina:
  <https://luisplata.github.io/MatchBall/v43/index.html>.
- Rasters @2x: Google Chrome 159.0.8154.112 headless, fondo transparente, viewport exacto @2x;
  RGBA8; 4 esquinas alpha 0; bbox >= 20% (98.4% / 83.3% / 99.6% / 99.6% / 95.6% / 95.6% /
  99.0% / 96.1% / 96.1% / 90.9%). Sin `<text>` ni `<image>` en las fuentes; VS sin letras;
  placa y pill sin texto. Fill con border 28/0/28/0.
- Costo de la wave: 0 CU (previews); la corrida Layer unica (6.8 CU, balance 299.43363 ->
  292.63363) fue en v42.
