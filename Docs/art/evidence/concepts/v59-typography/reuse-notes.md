# v59-typography — MatchBallance Display: tipografia propia creada en SVG (svg-mcp) e importada a Unity

- Fecha: 2026-12-20. Repo `D:/Unity/MatchBall`, rama `main`.
- Origen: pedido del usuario ("¿podemos crear en SVG mcp la tipografia? ¿Puedes hacerlo e
  importarlo a Unity? ¿Para usarlo en todas las pantallas?") tras el feedback del cliente
  ("cambiarle la tipografia" al menu) y la eleccion del Wordmark C
  (`v50-logo/wordmark_candidate_c_d52d04f3.jpg`).
- **0 CU** (no se uso Layer). Todo vectorial + fontTools local.

## Diseno y pipeline

1. `tools/art/typography/build_typography.py` (contornos cubicos propios):
   - UPM 1000, ascender 900, descender -240, cap height 700, x-height 500, radio de trazo 82,
     side bearing 56, space 300.
   - Primitivas: `capsule`, `band_arc` (banda de arco eliptico), `ring`, `ellipse`, `disc`;
     contornos con winding consistente (exteriores horario, huecos antihorario).
   - 62 glifos base (A-Z, a-z, 0-9, puntuacion) + 52 acentuados compuestos por base + acento
     (agudo, grave, circunflejo, dieresis, tilde, cedula; en i/j acentuados se quita el punto).
   - Compilacion TTF: `fontTools.fontBuilder.FontBuilder` + `Cu2QuPen` + `TTGlyphPen`.
2. SVG via **svg-mcp** (canvas 2400x2300, fondo #1A0E10): 9 llamadas `draw_path` (una por fila,
   `fill` naranja #F17B10 / teal #09A9B0, `stroke: "none"`) en un `batch`; `export` a
   `Docs/art/typography/display-sheet.svg`; PNG `display-sheet.png` rasterizado con Chrome
   headless 159.
3. Unity (Editor abierto, MCP `execute_code`):
   - `AssetDatabase.Refresh()` importa el TTF -> GUID `411d5dc79df86154c977fbaa5dcebd93`.
   - `TMP_FontAsset.CreateFontAsset(font, 90, 9, GlyphRenderMode.SDFAA, 2048, 2048,
     AtlasPopulationMode.Dynamic, true)`; `TryAddCharacters(charset, out missing)` ->
     `missing = ""`, 142 glifos / 142 caracteres; luego `atlasPopulationMode = Static`.
   - Guardado: `Assets/Fonts/MatchBallance/MatchBallance Display SDF.asset` (+ atlas texture y
     material como sub-assets), GUID `e8d387e46e6028b44be7d3f70cf99724`.
4. Prueba de render real TMP (`unity_tmp_specimen.png`, 1600x900): Canvas WorldSpace +
   `TextMeshProUGUI` con el font asset nuevo, camara ortografica a RenderTexture, PNG.

## Artefactos

| Archivo | Descripcion |
|---|---|
| `display-sheet.svg` / `display-sheet.png` | hoja de especimen exportada de svg-mcp (2400x2300) |
| `unity_tmp_specimen.png` | render real TMP en Unity 1600x900 |
| `MatchBallanceDisplay-Regular.ttf` | copia de la fuente (142 glifos, 28 KB) |

En el repo:
- `Assets/Fonts/MatchBallance/MatchBallanceDisplay-Regular.ttf` (+ `.meta`)
- `Assets/Fonts/MatchBallance/MatchBallance Display SDF.asset` (+ `.meta`)
- `tools/art/typography/build_typography.py`
- `Docs/art/typography/{README.md,display-sheet.svg,display-sheet.png,unity_tmp_specimen.png,charset.txt,MatchBallanceDisplay-Regular.ttf}`

## Uso

- Asignar `font = MatchBallance Display SDF` (GUID `e8d387e46e6028b44be7d3f70cf99724`) en los
  TMP; material default del asset o un preset con outline (copiando el patron de
  `Assets/Art/UI/MainMenu/mainmenu_label_outline_015.mat`).
- **No se tocaron escenas ni contratos**: todas las pantallas siguen con LiberationSans SDF
  (`8f586378b4e144a9851e7b34d9b748ee`). El rollout por pantalla (mainmenu primero; luego el
  resto) cambia contratos, probes y capturas y va en SDD changes aparte.
- Rehacer TTF: `python tools/art/typography/build_typography.py ttf`; rehacer TMP asset: ver
  `Docs/art/typography/README.md`.
