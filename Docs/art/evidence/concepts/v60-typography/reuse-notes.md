# v60-typography — MatchBallance Display v1.1: correccion de la e y la s minusculas

- Fecha: 2026-12-20. Repo `D:/Unity/MatchBall`, rama `main`.
- Pedido del usuario: "La e minuscula y la s quedaron horribles. Corrige y muestra de nuevo."
- Sobre la wave `v59-typography` (v1). **0 CU** (todo vectorial; mismo pipeline).

## Cambios en el generador

`tools/art/typography/build_typography.py`:

- `L_e`: antes `band_arc(135,250,140,168,320,40) + capsule(5,250,265,250)` (la barra gruesa de
  radio 82 tapaba todo el counter y el cierre de caps cerraba la abertura -> parecia theta/globo).
  Ahora: bowl `cx=140, rx=158, ry=176`; arco `band_arc(300, 10)` (abertura inferior derecha
  visible); barra media `capsule(52, 262, 294, 262, 44)` (radio 44 -> counters arriba/abajo).
- `L_s`: antes `band_arc(0,342,125,76,250,30) + band_arc(0,158,125,76,80,-160) + puente` con
  radio 82: `ry - r < 0` -> caia al fallback de elipse llena (blob). Ahora: correccion optica
  radio `r=64`, bandas `rx=132, ry=96` en `yU=338` / `yL=162`, misma cobertura angular
  (250..30 y 80..-160) + puente con r=64 -> counters visibles (68x32) y silueta S limpia.
- Sin cambios en el resto de glifos (142 en cmap / TTF; 28,432 bytes).

## Re-import en Unity

- TTF sobrescrito en `Assets/Fonts/MatchBallance/MatchBallanceDisplay-Regular.ttf` (mismo GUID
  `411d5dc79df86154c977fbaa5dcebd93`).
- TMP Font Asset recreado con `TMP_FontAsset.CreateFontAsset(font, 90, 9, SDFAA, 2048, 2048,
  Dynamic, true)` + `TryAddCharacters(charset)` -> `missing = ""`, 142 glifos / 142 caracteres,
  `atlasPopulationMode = Static`, guardado sobre el mismo path
  `Assets/Fonts/MatchBallance/MatchBallance Display SDF.asset` (mismo GUID
  `e8d387e46e6028b44be7d3f70cf99724`).
- Especimen TMP re-renderizado (`unity_tmp_specimen.png`): incluye "e s e s e s", "Elegí tus
  power-ups", "Espectacular", "settings / store / save / sound / score / ssss", "Capece / ese /
  siete / sol / sabor / Elvis" y acentos.

## Hoja SVG (svg-mcp)

- Re-exportada de svg-mcp: ahora **10 filas** (se agrego "settings / store / save / ssss / ese"),
  canvas 2400x2760 (antes 9 filas en 2300: la ultima fila quedaba cortada; ahora entra completa).
  PNG rasterizado con Chrome headless 159.

## Artefactos de la wave

| Archivo | Descripcion |
|---|---|
| `before_v59_display-sheet.png` / `before_v59_unity_tmp_specimen.png` | v1 (antes) |
| `display-sheet.svg` / `display-sheet.png` | hoja v1.1 exportada de svg-mcp (2400x2760) |
| `unity_tmp_specimen.png` | render TMP real v1.1 (1600x900) |
| `MatchBallanceDisplay-Regular.ttf` | copia de la fuente v1.1 |

Tambien actualizados en repo: `Docs/art/typography/{display-sheet.svg,display-sheet.png,unity_tmp_specimen.png,MatchBallanceDisplay-Regular.ttf,README.md}`,
`Assets/Fonts/MatchBallance/{MatchBallanceDisplay-Regular.ttf,MatchBallance Display SDF.asset}`,
`tools/art/typography/build_typography.py`.
