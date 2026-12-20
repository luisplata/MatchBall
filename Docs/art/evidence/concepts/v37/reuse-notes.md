# v37 — Matching produccion (Screen Kit v1.4) — previews @2x y backdrop aprobado

- Wave de produccion de Matching (horizontal). Concepto horizontal compuesto y candidatos
  Layer: `Docs/art/evidence/concepts/v36/` (aprobados el 2026-12-20, maintainer
  auto-delegated). Contrato: `Docs/art/screens/matching.md`.
- Contenido (cada archivo es copia byte a byte del raster aprobado en
  `Docs/art/ui/matching/approved/`):

| Archivo v37 | Pieza | px entrega | @2x / fuente | sha256 |
|---|---|---|---|---|
| `matching_backdrop_preview.png` | `ui_matching_backdrop_01` | 1920x1080 opaco | Layer candidato C `69cb6c84-0eef-4abe-8ac7-29f7cea999b0` | `7b575e0d6afe7672747d3ea737feaab1291ae7a4e3b2158f9e9b2691effd8e0a` |
| `matching_ring_left_preview_2x.png` | `ui_matching_ring_left_01` | 340x340 cutout | SVG 680x680 | `3d5cc82c4eaa62bb15c6b0d15ed4ddae1453be657f02bcdba64675fdda1b0bb2` |
| `matching_ring_right_preview_2x.png` | `ui_matching_ring_right_01` | 340x340 cutout | SVG 680x680 | `5bf773f8767ad762d4bbceebbfc70b1d96d9bbcf32b8131de1388d874a5de46b` |
| `matching_vs_preview_2x.png` | `ui_matching_vs_01` | 150x150 cutout | SVG 300x300 | `58ed3c98240703312f1cf8cb3baa383807c7fd38e4ba40ad0e0b05c8b9f634a8` |
| `matching_halo_preview_2x.png` | `ui_matching_halo_01` | 580x244 cutout | SVG 1160x488 | `b9ae74ec674298fdc858ff744cb915c1d17bc481947d7efcc778cd3648af7028` |
| `matching_loader_preview_2x.png` | `ui_matching_loader_01` | 230x230 cutout | SVG 460x460 | `86caf27bc121c1507b8fbbf1576933c6764743293446171bad3b6e0043f492e1` |
| `matching_cancel_pill_preview_2x.png` | `ui_matching_cancel_pill_01` | 400x126 cutout | SVG 800x252 | `785e17ae01f9a0780aa18f54b529b465d34652e322c7b76c0143fde5532a8165` |

- Los `review_url` del contrato apuntan a estos archivos:
  `https://luisplata.github.io/MatchBall/v37/<archivo>`. Pagina:
  <https://luisplata.github.io/MatchBall/v37/index.html>.
- Rasters @2x: Google Chrome 159.0.8154.112 headless, fondo transparente, viewport exacto
  @2x; RGBA8; 4 esquinas alpha 0; bbox >= 20% (95.3% / 95.3% / 98.7% / 73.7% / 82.9% /
  81.4%). Sin `<text>` ni `<image>` en las fuentes; VS sin letras; pill sin texto.
