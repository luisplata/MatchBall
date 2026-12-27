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

## Uso en pantallas (rollout completo — feedback-cliente S1, 2026-12-27)

La tipografia de marca esta desplegada en **todas** las pantallas y prefabs de juego: el cambio
`feedback-cliente` S1 (commits `3c45839`, `684d22c`, `6577a76`) paso los 122 TMP de juego que
seguian en `LiberationSans SDF` a **MatchBallance Display SDF** (`m_fontAsset` `{fileID:
11400000, guid: e8d387e46e6028b44be7d3f70cf99724, type: 2}`, material default de marca `{fileID:
2606188074476775290, ...}`, `m_fontStyle 0`); los 5 que ya estaban en marca (Game x2, PvPResult
x3) quedaron intactos. `Docs/art/screens/*.md` congelan `m_fontAsset`/`m_sharedMaterial` en
`expected_fields` de los labels declarados y las capturas se regeneraron.

- Gate: `python tools/art/check_typography_rollout.py` escanea `Assets/**/*.unity|*.prefab`
  (excluye `Assets/Matthew Guz/**`): **143 archivos, 126 TMP de juego, 126 en marca, 0 fuera de
  marca**, fallback OK -> PASS 0 hallazgos. (Eran 127 antes de S2; el TMP del titulo de
  MainMenu `1985000104` se retiro con el logo.)
- Glifos faltantes: `Assets/TextMesh Pro/Resources/TMP Settings.asset` declara
  `m_fallbackFontAssets = [LiberationSans SDF]` (GUID `8f586378b4e144a9851e7b34d9b748ee`, 250
  glifos, ASCII completo): cubre caracteres fuera de los 142 glifos de marca (p. ej. `# @ ^ { }
  ~ × … ’ •` en nombres de jugador). El Font Asset de marca no se modifico.
- Presets de outline: `Assets/Art/UI/MainMenu/mainmenu_label_outline_020.mat` y `_015.mat`
  apuntan al atlas de marca (`_MainTex` fileID `4476316700971885379`, 2048x2048, ratios
  0.9/1/0.73125).
- Tamanos: los labels capturados en Bold falso (S1a, style 1 -> 0) se retunearon +4-8% para
  igualar la altura de mayusculas de LiberationSans Bold (brand Regular es ~0.81-0.96x mas
  angosta); en Regular (S1b/S1c) los tamanos quedaron iguales salvo Login 60 -> 64. Detalle por
  pantalla en `Docs/art/verify/<pantalla>/README.md` ("Re-medicion S1a/S1b/S1c").
- Excepcion de texto horneado: el logo `ui_mainmenu_logo_01` (S2) es la unica pieza con texto
  horneado del pipeline; el resto del texto sigue siendo TMP vivo.
- No usar la fuente para texto de gameplay renderizado fuera de TMP sin revisar cobertura
  (fallback configurado solo en TMP Settings).

## Wave de revision

- `Docs/art/evidence/concepts/v59-typography/` y la galeria general
  (<https://luisplata.github.io/MatchBall/?v=59>).
