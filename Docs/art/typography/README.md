# Tipografia de marca — MatchBallance Display (v1.1)

> v1.1 (2026-12-20): se rediseñaron la **e** y la **s** minusculas (e con abertura inferior
> derecha y barra media mas fina; s con trazo 64 y counters visibles). TTF y TMP Font Asset
> actualizados en el mismo path/GUID; wave de revision `Docs/art/evidence/concepts/v60-typography/`.

Tipografia display propia del juego, derivada del **Wordmark C** elegido por el cliente en la
ronda 2 de logos (`Docs/art/evidence/concepts/v50-logo/wordmark_candidate_c_d52d04f3.jpg`:
"MATCH" naranja + "BALLANCE" teal con letras burbuja redondeadas). No usa Layer (0 CU): es
diseno vectorial propio compilado a TTF.

## Piezas

| Pieza | Ruta | Notas |
|---|---|---|
| Fuente TTF | `Assets/Fonts/MatchBallance/MatchBallanceDisplay-Regular.ttf` | 142 glifos; GUID `411d5dc79df86154c977fbaa5dcebd93` |
| TMP Font Asset SDF | `Assets/Fonts/MatchBallance/MatchBallance Display SDF.asset` | estatico, atlas 2048x2048, sampling 90pt, padding 9, SDFAA; 142 glifos; GUID `e8d387e46e6028b44be7d3f70cf99724` |
| Generador | `tools/art/typography/build_typography.py` | contornos cubicos propios (capsulas/bandas de arco/anillos) -> TTF con fontTools 4.69.1 |
| Hoja SVG (svg-mcp) | `Docs/art/typography/display-sheet.svg` (+ `.png`) | dibujada en el canvas de **svg-mcp** (`draw_path` por fila, `export`), 2400x2760 (10 filas) |
| Especimen Unity TMP | `Docs/art/typography/unity_tmp_specimen.png` | render real 1600x900 con el Font Asset SDF en el Editor (TextMeshProUGUI + RenderTexture) |
| Charset | `Docs/art/typography/charset.txt` | los 142 caracteres cargados en el atlas SDF |

## Diseno

- UPM 1000; ascender 900, descender -240; cap height 700; x-height 500; radio de trazo 82
  monolineal con terminales redondos (mismo lenguaje "burbuja gloss" del wordmark).
- Sin contorno ni brillo horneados: el borde (`OUTLINE_ON`), sombra/underlay y colores se hacen
  con material TMP, igual que el resto de la UI. El material default es el del propio Font Asset.
- Cobertura (142 glifos): ASCII usado por la UI (` !"$%&'()*+,-./0-9:;<=>?A-Z\[]_a-z|`),
  puntuacion extra (`¡¿()[]-+=/<>%_|&$*`), y Latin-1 / acentos es-fr-it en mayus y minus:
  `áàâäãéèêëíìîïóòôöõúùûüñçýÿ` y `ÁÀÂÄÃÉÈÊËÍÌÎÏÓÒÔÖÕÚÙÛÜÑÇÝŸ`.
- Los acentos se componen sobre el glifo base (agudo, grave, circunflejo, dieresis, tilde,
  cedula); en `í`/`j` acentuados el punto se reemplaza por el acento.

## Rehacer

```bash
# TTF (desde la raiz del repo; escribe en Assets/Fonts/MatchBallance/)
python tools/art/typography/build_typography.py ttf
# hoja SVG local (sin svg-mcp)
python tools/art/typography/build_typography.py sheet   # -> Temp/typo/sheet.svg
```

El TMP Font Asset se recrea en el Editor (MCP `execute_code` o consola C#). Lo que hace el
script de import:

1. `AssetDatabase.Refresh()` (importa el TTF -> GUID `411d5dc79df86154c977fbaa5dcebd93`).
2. `TMP_FontAsset.CreateFontAsset(font, 90, 9, GlyphRenderMode.SDFAA, 2048, 2048,
   AtlasPopulationMode.Dynamic, true)`.
3. `TryAddCharacters(charset, out missing)` (missing = "") y pasar a
   `atlasPopulationMode = Static`.
4. `AssetDatabase.CreateAsset(fa, "Assets/Fonts/MatchBallance/MatchBallance Display SDF.asset")`,
   `AddObjectToAsset(atlasTexture)`, `AddObjectToAsset(material)`, `SaveAssets()`.

## Uso en pantallas (pendiente de rollout)

Para usar la fuente en una pantalla hay que asignar en cada `TextMeshProUGUI`/TMP:
`font = MatchBallance Display SDF` y un material compatible (default o un preset con outline,
p. ej. copiando el patron de `Assets/Art/UI/MainMenu/mainmenu_label_outline_015.mat`).
Hoy **todas** las pantallas siguen con `LiberationSans SDF` (GUID `8f586378b4e144a9851e7b34d9b748ee`):
el cambio de tipografia por pantalla implica actualizar contratos/probes/capturas de cada
pantalla (SDD change por pantalla o change `game-typography` con slices). El Font Asset ya esta
listo para usar en cualquier escena/prefab.

## Wave de revision

- `Docs/art/evidence/concepts/v59-typography/` y la galeria general
  (<https://luisplata.github.io/MatchBall/?v=59>).
