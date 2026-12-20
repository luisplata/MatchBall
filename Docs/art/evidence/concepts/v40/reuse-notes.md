# v40 — Power-ups produccion (Screen Kit v1.4) — previews @2x y backdrop aprobado

- Wave de produccion de Power-ups (horizontal). Concepto horizontal compuesto y candidatos
  Layer: `Docs/art/evidence/concepts/v39/` (aprobados el 2026-12-20, maintainer
  auto-delegated). Contrato: `Docs/art/screens/powerups.md`.
- Contenido (cada archivo es copia byte a byte del raster aprobado en
  `Docs/art/ui/powerups/approved/`):

| Archivo v40 | Pieza | px entrega | @2x / fuente | sha256 |
|---|---|---|---|---|
| `powerups_backdrop_preview.png` | `ui_powerups_backdrop_01` | 1920x1080 opaco | Layer candidato A `4ea9b49a-b1e3-4899-b047-4a0bc645f17f` | `5db657bb13a56e1263c2a68cce2a81240fe46ec92a75c94d447694880dce0ef5` |
| `powerups_title_plate_preview_2x.png` | `ui_powerups_title_plate_01` | 840x150 cutout | SVG 1680x300 | `b8dd3abc77379a19f8717ee7f65990fc15635e7660f71f4b3a66e5cb99a207c1` |
| `powerups_row_halo_preview_2x.png` | `ui_powerups_row_halo_01` | 1400x420 cutout | SVG 2800x840 | `11aefba10bd623b5a65499581a92d4061e2930a52f71cf3dcbc23c07d62ba847` |
| `powerups_player_panel_preview_2x.png` | `ui_powerups_player_panel_01` | 700x400 cutout | SVG 1400x800 | `f8e4668d0211689f54d0e4dfb1a4532a0695fad754519fba71bd2f7e8a710d11` |
| `powerups_vs_preview_2x.png` | `ui_powerups_vs_01` | 190x190 cutout | SVG 380x380 | `ba066a2885bd84df2a4147031811ab82a75e487b71d48c056371de5278c7ac56` |

- Los `review_url` del contrato apuntan a estos archivos:
  `https://luisplata.github.io/MatchBall/v40/<archivo>`. Pagina:
  <https://luisplata.github.io/MatchBall/v40/index.html>.
- Rasters @2x: Google Chrome 159.0.8154.112 headless, fondo transparente, viewport exacto
  @2x; RGBA8; 4 esquinas alpha 0; bbox >= 20% (98.4% / 81.3% / 98.8% / 92.8%). Sin `<text>` ni
  `<image>` en las fuentes; VS sin letras; placa sin texto.
- Costo de la wave: 0 CU (previews); la corrida Layer unica (6.8 CU, balance 306.23363 ->
  299.43363) fue en v39.
