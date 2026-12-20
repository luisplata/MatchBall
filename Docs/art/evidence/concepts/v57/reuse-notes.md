# v57 — MatchIntro: produccion / concepto compuesto (Screen Kit v1.4)

- Cambio SDD: `matchintro` (pantalla `matchintro`, `art_dir "MatchIntro"`, escena
  `Assets/Scenes/Game.unity`, overlay `TimeLineToStart/Canva/Canvas` GO `1073092602`, order
  20). Fecha: 2026-12-20. Rama `main`. Wave **v57** (produccion; sin wave de concepto
  separada: concepto compuesto, 0 CU y 0 arte IA nuevo; v56 ocupada por `v56-logo-match-b`,
  v58-verify = capturas reales). La wave numero 55 estaba ocupada por `v55-logo-match` y
  `v55-verify` por `gameoptions`; al aplicar se tomo la siguiente libre: **v57**.
- Presupuesto: **0 CU** (`estimated_cu 0`, `cap_cu 0`, `spent_cu 0`); sin llamadas Layer.
  4 piezas: 1 backdrop composite (copia byte-identica de
  `Docs/art/ui/partida/approved/ui_partida_backdrop_01.png`, sha256
  `f300c337f0e35069cd096c7cc43abbff5025ed5905a5882d139ba06d2d44e879`, 1080x1920) + 3 SVG
  rasterizados @2x con Google Chrome 159.0.8154.112 headless (0 CU).
- Concepto compuesto: no hay concepto propio aprobado (el usuario aporto el screenshot
  legacy del overlay). Se reutiliza el backdrop aprobado de Partida (misma ground plum + blobs
  naranja/magenta/teal de borde; reinterpretacion declarada del fondo legacy `BG.jpeg`) y se
  agrega chrome SVG nuevo en la paleta de marca (plum `#3E2C44`, ink `#22141C`, bone `#E0D5D1`,
  teal `#0EA2A6`, magenta `#DE1C50`, peach `#FF9A8A`, pink `#F25C86`) + TMP vivos
  restilados (5 conteos "Start in\n5..1" 64pt y `GameMode` 36pt con wrap). La wave v58-verify
  publica las capturas reales de `Game.unity` (estado `matchintro` x 3 tamanos).
- Aprobacion: `maintainer (auto-delegated)`, **2026-12-20** por pieza. Contrato:
  `Docs/art/screens/matchintro.md` (4 piezas, 4 nodos, 51 `preserve_docs`, 18 probes).
  Verificacion: <https://luisplata.github.io/MatchBall/v58-verify/index.html>.

## Contenido (copias byte a byte del aprobado en `Docs/art/ui/matchintro/approved/`)

| Archivo v57 | Pieza | px entrega | @2x / fuente | GUID | sha256 |
|---|---|---|---|---|---|
| `matchintro_backdrop_preview.png` | `ui_matchintro_backdrop_01` | 1080x1920 opaco | copia de `ui_partida_backdrop_01.png` (1080x1920 RGB) | `e204b71d-95f6-0463-ccea-682e662ba753` | `f300c337f0e35069cd096c7cc43abbff5025ed5905a5882d139ba06d2d44e879` |
| `matchintro_burst_preview_2x.png` | `ui_matchintro_burst_01` | 640x640 cutout | SVG 1280x1280 | `34a81757-7d5f-e058-41ef-f95fe55da157` | `c0a458240fbdd7c516f89b9c1072364570f3906aa776b195d47aee2ae6f23e6c` |
| `matchintro_count_plate_preview_2x.png` | `ui_matchintro_count_plate_01` | 440x300 cutout | SVG 880x600 | `194f3de0-7568-83c4-96b4-256c7dc18bda` | `54d260eaeea43df8cdbfc4dde3616ef8aac5958d9fb1267735a0b4875b9d4dad` |
| `matchintro_mode_plate_preview_2x.png` | `ui_matchintro_mode_plate_01` | 860x170 cutout | SVG 1720x340 | `7172d998-0b2e-c657-56f9-e6092a2126de` | `e1179203b0ce90366f57b579ded54ab75a944ad6902e765dcb504af5f2177ad8` |

- Las 4 previews son copias byte a byte del archivo aprobado (backdrop = PNG RGB 1080x1920
  copiado de Partida; las 3 SVG = rasters @2x).
- Los `review_url` del contrato apuntan a `https://luisplata.github.io/MatchBall/v57/<archivo>`
  (backdrop: `v57/index.html`).
- Geometria SVG: count plate 440x300 (panel plum rx64 + contorno ink w6 + hairline bone w2.5 +
  tick teal (190,24,60,10) + dots magenta (55,150)/(385,150) r6); mode plate 860x170 (panel
  plum rx82 + hairline + pills teal (70,26,60,10) y magenta (730,26,60,10)); burst 640x640
  (halo radial peach/pink r300 + ticks teal (68,303)/magenta (558,303)/bone (313,553) 14x34 rx7
  + dots r4.5 en (195,536.5),(445,536.5) teal y (255.3,561.5),(384.7,561.5) magenta). Sin
  `<text>` ni `<image>`.
- Rasters @2x: RGBA8, tamano exacto, 4 esquinas alpha 0; alpha>0 97.15% (count), 95.85%
  (mode), 68.83% (burst, bbox 93.6% del canvas). Probes 7-18 medidos sobre los rasters: todos
  1.000.
- Retiro: el placeholder `game_board_zone_veil_01.png` (ultima fila `cableado` NEW del
  proyecto) pasa a `sin_slot` en P2; lo reemplaza `ui_matchintro_count_plate_01.png`.
  `BG.jpeg` sale de `Game.unity` (sigue en MainMenu/BallPass/ExampleToPass). 0 retiro de
  asset v1.
- Tras `python tools/art/build_screen.py --screen matchintro` (P2): 4 PNG + 4 `.meta` en
  `Assets/Art/UI/MatchIntro/` (GUID `md5("darkvoid.screenkit/v1:matchintro:<id>")`),
  manifiesto `Docs/art/screens/matchintro.build.json` y 4 filas nuevas en
  `Docs/art/deliveries-ui-v1.csv`; segunda corrida `0 writes`.
- Fuentes: `Docs/art/ui/matchintro/src/`; approved: `Docs/art/ui/matchintro/approved/`.
