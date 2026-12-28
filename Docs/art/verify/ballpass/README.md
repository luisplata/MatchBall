# BallPass — gate de captura de un estado (ballpass)

Change: **implementa la pantalla de ballpass** (tarea 4.x / PR P3), capa chrome-only de
`Assets/Scenes/BallPass.unity`.
Contrato: `Docs/art/screens/ballpass.md` (bloque `capture`).
Herramienta: `Assets/Editor/ArtContract/UiScreenCapture.cs`.
Gate: `python tools/art/check_screen.py --screen ballpass --captures`.

Baselines congelados: `Docs/art/verify/ballpass/capture/ballpass_<W>x<H>.png` (3 PNG).
Capturas frescas: `Temp/screen-captures/ballpass/` (ignorado por git).

## Metodo

`UiScreenCapture` (namespace `DarkVoid.ArtContract`) renderiza la escena real del contrato a una
`RenderTexture` WxH ARGB32 depth 24 por la camara del canvas (`Canvas.worldCamera` `934366670`,
Main Camera ortografica): nada de `ScreenCapture` ni del Game view, la resolucion la manda el
contrato.

1. Lee `Docs/art/screens/ballpass.md` (unico bloque cercano ```` ```json ````) con `JsonUtility`
   sobre un subconjunto minimo: `scene`, `capture.sizes` (`"900x1900"`), `capture.states`
   (`[{id, show[], hide[]}]`), `capture.fresh_dir`, `capture.baseline_dir`. Los `probes` los
   evalua el gate Python.
2. Abre `Assets/Scenes/BallPass.unity` en `Single` y resuelve los roots `show`/`hide` por fileID
   (`GlobalObjectId.targetObjectId` == fileID del YAML).
3. Estado unico `ballpass` (`show: [84979715]` Canvas root, `hide: []`): el editor no bombea
   frames, la captura es el layout estatico del estado `ballpass` (sin `Configure()`, sin
   `StartAnimation()`, sin filas de rewards). Por tamano:
   `RenderTexture.GetTemporary(W, H, 24, ARGB32)` en `camera.targetTexture`,
   `Canvas.ForceUpdateCanvases()` + `LayoutRebuilder.ForceRebuildLayoutImmediate(canvasRect)`,
   verifica cada `AspectRatioFitter` activo (Backdrop `1876000005`, EnvelopeParent `0.5625`),
   `camera.Render()`, `ReadPixels` a `Texture2D` RGBA32, `EncodeToPNG`.
4. Escribe `ballpass_<W>x<H>.png` en `capture.fresh_dir` (corrida fresca) o en
   `capture.baseline_dir` (`-uiScreenBaseline`).
5. `finally`: restaura `activeSelf`/`enabled` en memoria y reabre la escena de origen desde disco.
   Nunca `SaveScene` ni `AssetDatabase.SaveAssets`: `Assets/` queda intacto.

Negativas duras: no corre en play mode, compilando ni con escena sucia (exit 3); un PNG uniforme
(< 2 colores) es fallo (exit 1).

### Commands

```bash
# Frescas / baseline en el Editor abierto:
#   Tools > Art Contract > Screen capture > Capture screens (fresh)
#   (recorre todos los Docs/art/screens/*.md: splash + login + mainmenu + ballpass)
#   o llamar UiScreenCapture.Capture("ballpass", false, null) / Capture("ballpass", true, null).
# Frescas / baseline por batch (Editor cerrado):
Unity.exe -batchmode -quit -executeMethod DarkVoid.ArtContract.UiScreenCapture.BatchCaptureScreen \
    -uiScreen ballpass
Unity.exe -batchmode -quit -executeMethod DarkVoid.ArtContract.UiScreenCapture.BatchCaptureScreen \
    -uiScreen ballpass -uiScreenBaseline

# Gate (estatico + capturas):
python tools/art/check_screen.py --screen ballpass --captures
```

Exit codes de `UiScreenCapture`: `0` PASS / `1` error de captura (contrato, root, camara, fitter,
uniforme, E/S) / `3` estado del editor (play mode, compilando, escena sucia) / `5` excepcion.
`-uiScreenSizes "900x1900,900x1600,900x1950"` pisa `capture.sizes` para una corrida puntual.

En esta sesion el Editor estaba abierto (Unity 6000.3.10f1, pid 2312; el batch no puede tomar el
lock del proyecto): los baselines se generaron llamando a `UiScreenCapture.Capture("ballpass",
true, null)` desde el Editor abierto sobre `Assets/Scenes/BallPass.unity` limpio, y las frescas
con `Capture("ballpass", false, null)`. El menu generico `Capture screens (fresh)` y el batch
quedan para CI / Editor cerrado.

## Estados y tamanos

Escena: `Assets/Scenes/BallPass.unity` (Canvas root `84979715`, `Canvas` `84979718`
ScreenSpaceCamera, camara `934366670`, plane 100, sorting order 0; `CanvasScaler` `84979717`
900x1900 match 0 -> 1 unidad = 1 px a ancho 900). Orden de hijos del Canvas RT `84979719`:
`Backdrop`, `Dock`, `separate` (isla), `Pass` (body ScrollView + `buttons/ButtonReturn`), `Image`
(tabs), `Banner` (titulo).

| Estado | show | hide | Que se ve |
|---|---|---|---|
| `ballpass` | `84979715` (Canvas root) | `[]` | Fondo full-bleed + placa de titulo con barra bone + tabs naranja/oscura + isla con anillo y 5 nodos + cuerpo vacio + dock plum + pill naranja con check bone sobre el dock |

| Tamano | Rol | Archivos | Bytes |
|---|---|---|---|
| `900x1900` | authoring (`frame.authoring`) | `ballpass_900x1900.png` | 1095731 |
| `900x1600` | safe core (9:16) | `ballpass_900x1600.png` | 987703 |
| `900x1950` | pantalla 9:19.5 | `ballpass_900x1950.png` | 1108939 |

## Que muestran los baselines (inspeccion visual)

Los 3 PNG son RGBA8 900x1900 / 900x1600 / 900x1950; alfa 255 en el 100% de los pixeles (0 px con
alfa != 255): fondo edge-to-edge sin barras ni costuras. Revision visual hecha en P3 contra el
concepto aprobado `Docs/art/evidence/concepts/v15/ballpass.jpg`:

- Fondo full-bleed `ui_ballpass_backdrop_01` (1080x1920, cover con AspectRatioFitter EnvelopeParent
  0.5625, `Wr = 0.5625*H`): ground plum oscuro libre en el centro, blobs organicos magenta
  (arriba-izquierda), teal (arriba-derecha y abajo-izquierda) y naranja (abajo-derecha) densos en
  bordes/esquinas, specks y gotas; sin personaje, sin texto ni UI horneada. Es una reinterpretacion
  Layer de la paleta/composicion del concepto (formas y densidad de blobs distintas).
- Titulo: placa pill oscura `#27182B` con extrusion `#33212F` y sheen (`ui_ballpass_title_01`,
  593x123 en `y = +673.4`, centrada arriba), con 1 barra bone placeholder `#E2D0C2` (medida
  226/207..208/194) de 412x39 en el centro: ranura wordmark sin texto inventado (A3).
- Tabs: pestana naranja activa (izq, squiggle claro) + pestana oscura inactiva (der, squiggles y
  dots abstractos) (`ui_ballpass_tabs_01`, 488x99 en `y = +546.1`): sin letras ni estados; arte
  decorativo (raycast 0, A4).
- Isla: blob liquido marmolado magenta/naranja/teal/plum + anillo bone r 101 con hueco + groove +
  5 nodos (2 naranjas, 3 magenta con capsula central oscura) (`ui_ballpass_island_01`, 685x432 en
  `y = +270.6`): decorativa, sin script/animation (A4).
- Cuerpo vacio entre tabs (borde inferior `y = 496.6`) y dock: **en edit mode no existen filas de
  rewards** (las 10 filas `ExampleToPass(Clone)` nacen en Play desde `ExampleToPass.prefab`); la
  rejilla 3x3 del concepto NO se hornea (A1/A6).
- Dock: banda plum `#3B223F` con top ink, rim, sombra y specks de colores (`ui_ballpass_dock_01`,
  900x133 en `y = -734.3`), ancho completo.
- Pill: `ButtonReturn` (`ui_ballpass_btn_01`, 460x159 en `y = -659`, dentro de `Pass` que se dibuja
  despues de `Dock`: z-order pill sobre dock, bordes superior/inferior del dock asoman detras):
  pill naranja glossy (cuerpo medido 238..241/93..101/2..5) con gloss, labio de profundidad y
  check bone (glifo medido 230..242/208..225/186..208). El arte es estilo claim; la accion real es
  `ButtonReturn` -> volver al menu (`sfx_ui_back`, `ReturnToMenu -> ShowSplashScreen ->
  LoadScene("MainMenu")`), desviacion semantica aceptada (A2).
- Sin arte legacy visible: `season` (Image `2059307472`, `BG.jpeg`) y `buttons` (Image `957783675`,
  `Button_BG.png`) tienen `m_Enabled 0` + `m_RaycastTarget 0`; la Image `779041111` de `Pass` y la
  `631979003` de Scroll View ya estaban `m_Enabled 0`. No hay neon legacy ni scrollbars visibles:
  el GO `Scrollbar Horizontal` `392758399` y el `Scrollbar Vertical` `966682478` estan inactivos;
  `Scroll View` tiene raycast apagado; 0 componentes TMP en la escena (el chrome no agrega texto).
- Centrado uniforme en los 3 altos (sin estirar): mismos centres (0,0); a 900x1600 todo el chrome
  entra dentro del safe core 900x1600 (rect del titulo desde ~65 px del borde superior, dock
  inferior 1467.8..1600.8 flush con el borde, 0.8 px fuera por diseno; pill centrada a ~1459 px);
  a 900x1900 y 900x1950 conserva el mismo centro. Sin recortes, sin bandas, sin bleed de legacy.

Diferencias aceptadas vs concepto v15/ballpass.jpg: sin rejilla 3x3 ni estados
locked/claimable/claimed ni claim global (A1); pill = volver al menu con glifo check en vez de
claim-all (A2); placa de titulo con barra bone placeholder sin wordmark legal (A3); tabs/isla/
anillo/track/dock son arte vectorial aprobado sin labels ni personaje; fondo Layer reinterpretado
(la paleta y composicion se mantienen, los blobs no son identicos).

### Defecto encontrado y corregido en P3 (honesto)

La primera corrida de baseline (P3, 21:57) mostro el chrome dibujado a **mitad de escala en la
cuadrant superior izquierdo** de cada pieza. Causa: los rasters @2x aprobados en P1a habian sido
rasterizados a 1x (el `img` del wrapper HTML no llenaba el viewport @2x), el bbox opaco de P1a
(>= 20%) igual pasaba en un cuadrante y `build_screen` hizo `fit cover` de ese lienzo a 1x. Se
re-rasterizaron las 5 piezas SVG con Chrome headless 159.0.8154.112 (wrapper con `img` al tamano
completo del viewport; bbox opaco ahora llena el lienzo: cobertura 0.9213 / 0.7283 / 0.8184 /
0.9977 / 0.9104), se actualizaron `approved/`, el contrato (`approved_sha256`), `v22/` previews +
`reuse-notes.md` y se reconstruyeron los assets con
`build_screen.py --screen ballpass --ack-sha ...` (commit
`fix(art): re-rasterize ballpass 2x svg pieces and rebuild assets`). Los 3 baselines de este README
y las mediciones de probes se generaron **despues** de ese fix. No hizo falta tocar escena, C#,
prefabs ni kit tools.

## Tolerancias de diff

Contra el baseline, mismo estado y tamano (`capture.diff` del contrato):

| Parametro | Valor | Significado |
|---|---|---|
| `pixel_tolerance` | 16 | pixel malo = max |delta| por canal (R, G, B, **A**) > 16 (0..255) |
| `bad_ratio_max` | 0.005 | fraccion maxima de pixeles malos (0.5%) |
| `mean_abs_max` | 2.0 | media absoluta maxima del diff sobre 4 canales (0..255) |

Mediciones de referencia:

- Frescas vs baseline en la misma sesion/maquina: 0 pixeles malos, mean abs 0.000 (PNG byte a
  byte identicos en esta corrida; el gate igual compara con tolerancia, no con hashes).
- **Sin hashes de captura (DRL-4)**: ningun archivo ni gate guarda sha256 de una captura; la
  evidencia es px + tolerancia + probes. Un blanco puro del fresco no es una captura valida
  (`CAPTURE-UNIFORM`).
- Tamper de bloque gris 300x300 en `900x1950` (negativo c2): bad ratio 0.05128 (> 0.005), mean
  abs 3.089 (> 2.0) -> `CAPTURE-DIFF`; un tamper de solo 480 px sobre un probe (negativo c3) no
  alcanza el diff pero cae por `CAPTURE-PROBE`.

## Probes (`capture.probes` del contrato)

`rect` = `[x, y, w, h]` en unidades de canvas 900x1900 centrado (centro 0,0, y hacia arriba);
mapeo a pixel del PNG de alto H: `left = 450 + x - w/2`, `top = H/2 - y - h/2`,
`right = left + w`, `bottom = top + h`. Los 12 probes son `state: "ballpass"`, rects dentro de la
imagen y dentro del safe core 900x1600, y fallan `CAPTURE-PROBE` si la fraccion de pixeles dentro
de los 3 rangos RGB es menor que `min_fraction` (0.90). Cobertura semantica: 2 de fondo (ground
libre LL y UR), cuerpo de la placa de titulo, barra bone placeholder, pestana naranja, pestana
oscura, marmol magenta de la isla, banda bone del anillo, nodo central del track, cuerpo de la
banda dock, cuerpo naranja de la pill y glifo bone del check.

| # | Probe | rect (canvas) | px en 1900 / 1600 / 1950 | rgb (min..max por canal) | Medido (RGB min..max, fraccion) |
|---|---|---|---|---|---|
| 1 | Ground plum libre abajo-izquierda (fondo) | `[-395, -490, 40, 24]` | (35,1428,40,24) / (35,1278,40,24) / (35,1453,40,24) | R 37..78, G 5..41, B 38..85 | 1900: 53..63/19..25/63..69; 1600: 39..61/20..28/43..67; 1950: 57..60/21..23/64..67 — **1.000** en 3 alturas |
| 2 | Ground plum libre arriba-derecha (fondo) | `[264, 784, 24, 16]` | (702,158,24,16) / (702,8,24,16) / (702,183,24,16) | R 35..71, G 8..41, B 43..77 | 1900: 53..58/23..27/59..63; 1600: 49..53/23..26/55..59; 1950: 53..57/22..27/60..64 — **1.000** en 3 alturas |
| 3 | Cuerpo de la placa oscura del titulo (izq de la barra) | `[-248, 678, 24, 20]` | (190,262,24,20) / (190,112,24,20) / (190,287,24,20) | R 20..70, G 8..48, B 22..68 | 39 / 24 / 43 — **1.000** en 3 alturas |
| 4 | Barra bone placeholder del wordmark | `[-120, 680.5, 80, 14]` | (290,262,80,14) / (290,112,80,14) / (290,288,80,14) | R 190..248, G 172..230, B 155..218 | 226 / 207..208 / 194 — **1.000** en 3 alturas |
| 5 | Relleno de la pestana naranja activa (tabs) | `[-190, 537, 30, 20]` | (245,403,30,20) / (245,253,30,20) / (245,428,30,20) | R 195..255, G 80..165, B 0..60 | 220..229 / 102..110 / 12..15 — **1.000** en 3 alturas |
| 6 | Relleno de la pestana oscura inactiva (tabs) | `[202, 520, 24, 20]` | (640,420,24,20) / (640,270,24,20) / (640,445,24,20) | R 15..75, G 5..50, B 20..70 | 38 / 21 / 40 — **1.000** en 3 alturas |
| 7 | Marmol magenta de la isla (izq del anillo) | `[-268, 320, 26, 20]` | (169,620,26,20) / (169,470,26,20) / (169,645,26,20) | R 190..255, G 0..70, B 45..130 | 231..232 / 18..19 / 85..86 — **1.000** en 3 alturas |
| 8 | Banda bone del anillo arriba del centro | `[0, 421, 10, 4]` | (445,527,10,4) / (445,377,10,4) / (445,552,10,4) | R 190..250, G 175..235, B 160..222 | 226..227 / 209..210 / 196 — **1.000** en 3 alturas |
| 9 | Relleno magenta del nodo central del track | `[2, 148, 12, 8]` | (446,798,12,8) / (446,648,12,8) / (446,823,12,8) | R 140..220, G 15..95, B 65..145 | 181..184 / 50..52 / 103..104 — **1.000** en 3 alturas |
| 10 | Cuerpo de la banda dock plum (izq de la pill) | `[-372, -694, 24, 10]` | (66,1639,24,10) / (66,1489,24,10) / (66,1664,24,10) | R 35..85, G 15..55, B 40..90 | 59 / 34 / 63 — **1.000** en 3 alturas |
| 11 | Cuerpo naranja glossy de la pill (abajo-izq) | `[-158, -668, 32, 16]` | (276,1610,32,16) / (276,1460,32,16) / (276,1635,32,16) | R 200..255, G 80..165, B 0..60 | 238..241 / 93..101 / 2..5 — **1.000** en 3 alturas |
| 12 | Glifo bone del check de la pill | `[15, -654, 10, 10]` | (460,1599,10,10) / (460,1449,10,10) / (460,1624,10,10) | R 190..250, G 175..232, B 158..218 | 230..242 / 208..225 / 186..208 — **1.000** en 3 alturas |

Sobre el afinado en P3: los rects no se movieron y ninguno cae fuera de la imagen. En la primera
medicion 11/12 probes daban fraccion 1.000 en los 3 tamanos; el probe 1 en 900x1600 dio 0.9990
(959/960 px) porque 1 px del borde del rect medía `(39,28,43)` y su B=43 quedaba 2 puntos debajo
del piso original 45. Unico cambio en el contrato: probe 1 rango B `45..85` -> `38..85` (el borde
R 37 y G 5..41 ya cubrian ese pixel). Tras el cambio: 12/12 probes con fraccion **1.000** en los
3 tamanos y gate exit 0. Los rangos siguen rechazando magenta, naranja, teal y bone del fondo y
los probes de pieza no tocan gloss/squiggles/specks. Si cambia el arte o el layout, re-medir y
re-tunear rangos/rects en el contrato (mismos `why` y semantica).

## Que verifica el gate (`check_screen.py --captures`)

Por estado x tamano (3 pares): `CAPTURE-MISSING` (falta fresco o baseline, naming cual),
`CAPTURE-DECODE`, `CAPTURE-SIZE` (fresco o baseline no mide WxH, naming esperado vs actual),
`CAPTURE-UNIFORM` (PNG fresco de un solo color), `CAPTURE-DIFF` (bad ratio o mean abs fuera de
tolerancia), `CAPTURE-PROBE` (fraccion < `min_fraction`, o rect fuera de la imagen). Exit 0 PASS /
1 hallazgos / 2 contrato ilegible. `--fresh DIR` / `--baseline DIR` pisan los directorios del
contrato (requieren `--captures`). Ademas corre el gate estatico completo (`CONTRACT`, `ASSET-*`,
`META-*`, `GUID-REUSED`, `WIRE-*`, `INVARIANT-*`).

## Negativos (solo `Temp/`; ningun PNG versionado se toco)

En `tools/art/selftest_screen_kit.py` (sandbox `Temp/screen-kit-selftest/`, 37/37 PASS) los
casos sinteticos `check-captures-{clean,swap,diff,missing,baseline-size,fresh-size,missing-baseline,uniform,override}`
cubren la logica del gate. Comprobados ademas sobre los baselines/frescas reales de ballpass
(copias en `Temp/p3-neg/`, ya borradas; overrides `--fresh`/`--baseline` solamente):

- (a) fresco `ballpass_900x1900.png` escalado a 900x1901 -> exit 1
  `CAPTURE-SIZE ballpass 900x1900: expected 900x1900, actual 900x1901`.
- (b) borrar fresco `ballpass_900x1600.png` -> exit 1 `CAPTURE-MISSING ballpass 900x1600 ...
  fresh ... missing`.
- (c1) copiar el fresco `ballpass_900x1600.png` sobre el fresco `ballpass_900x1900.png` -> exit 1
  `CAPTURE-SIZE ballpass 900x1900: expected 900x1900, actual 900x1600`.
- (c2) bloque gris 300x300 en (50,300) sobre el fresco `ballpass_900x1950.png` -> exit 1 con
  `CAPTURE-DIFF ballpass 900x1950: bad ratio 0.05128 ... mean abs 3.089` y 3 `CAPTURE-PROBE` (pill
  oscura 0.650, barra bone 0.893 y pestana naranja 0.000, porque el bloque tapa esas zonas).
- (c3) pintar de azul solo el rect del probe 3 (190,262..214,282) en el fresco
  `ballpass_900x1900.png` -> exit 1 con 1 solo `CAPTURE-PROBE ballpass 900x1900 [ballpass] cuerpo
  de la pill oscura ... actual 0.000 (0/480 px ...)`, sin `CAPTURE-DIFF`.
- (d1) baseline `ballpass_900x1600.png` de 600x1200 -> exit 1 `CAPTURE-SIZE ballpass 900x1600:
  baseline ... expected 900x1600, actual 600x1200`.
- (d2) borrar baseline `ballpass_900x1950.png` -> exit 1 `CAPTURE-MISSING ballpass 900x1950 ...
  baseline`.
- (d3) copia de un color: el gate evalua `CAPTURE-UNIFORM` sobre el **fresco** (un PNG de 1 color
  en fresh -> `CAPTURE-UNIFORM ... single colour (1)` + `CAPTURE-DIFF` + 12 `CAPTURE-PROBE`). Un
  baseline de un solo color no se etiqueta `CAPTURE-UNIFORM` (no es un fresco) y falla igual como
  `CAPTURE-DIFF ballpass 900x1600: bad ratio 0.99986 ... mean abs 53.152`; en ambos casos exit 1.
- (e) contrato temporal (backup + restore byte-identico, verificado por bytes): probe 3 con rango
  R `0..1` -> exit 1 con 3 `CAPTURE-PROBE` (uno por tamano) nombrando el probe; probe 12 con
  rect `[800, -1600, 10, 10]` (fuera de la imagen) -> exit 1 con 3 `CAPTURE-PROBE ... rect [800,
  -1600, 10, 10] falls outside the 900xH capture`. El contrato real no quedo modificado por estas
  pruebas; el unico cambio real es el afinado del probe 1 descrito arriba.
- (f) DRL-4: este README no contiene ningun hash 64-hex; el bloque `capture` del contrato no
  guarda hashes de capturas (solo `provenance.approved_sha256` de piezas aprobadas/insumos y el
  sha del concepto de referencia, que son provenance de arte, no de capturas); ningun baseline ni
  la wave v23-verify se referencian por hash.

## Re-baseline

```bash
Unity.exe -batchmode -quit -executeMethod DarkVoid.ArtContract.UiScreenCapture.BatchCaptureScreen \
    -uiScreen ballpass -uiScreenBaseline
python tools/art/check_screen.py --screen ballpass --captures   # exit 0
git add Docs/art/verify/ballpass/capture && git commit -m "docs(ui): refresh ballpass capture baselines"
```

O desde el Editor abierto: `UiScreenCapture.Capture("ballpass", true, null)`. Re-baseline solo
cuando un cambio **legitimo** de contrato/escena/arte cambia la imagen esperada (y en el mismo PR
se actualizan probes/README si hace falta). Si el diff falla sin cambio de codigo, primero mirar
la captura fresca: un layout roto no se "arregla" re-baselinando.

## Maquina / version

- Unity **6000.3.10f1** (Unity 6.3 LTS), Windows Editor, proyecto MatchBall, Editor pid 2312.
- Baselines generados 2026-12-18 22:03 desde el Editor abierto sobre
  `Assets/Scenes/BallPass.unity` (HEAD `526cc77` + fix de rasters `86f37f4`, escena sin cambios
  desde P2) con `Capture("ballpass", true, null)`; PNG RGBA8 900xW (alpha 255 en el 100% de los
  pixeles). Frescas de la misma sesion: byte identicas.
- Los pixeles de UI renderizada pueden variar levemente entre GPU/driver/version de Unity: por
  eso el gate usa tolerancia (0.5% pixeles malos, mean abs <= 2.0) + probes, no hashes. Si otra
  maquina da drift sistematico, re-baselinar ahi y anotar la maquina en este README.

## Limites declarados (A1-A9 y notas de captura)

- **A1**: alcance chrome-only. La rejilla 3x3 del concepto, los estados locked/claimable/claimed
  horneados y el claim global NO se implementan (SDD posterior). El cuerpo ScrollView vivo de 10
  filas (`Pass` 779041109 / `season` 2059307470 / Scroll View 631979000 / Viewport 1609138554 /
  Content 1569109227 + GridLayoutGroup 900x350 + ContentSizeFitter + `ExampleToPass.prefab`) se
  conserva legacy y sin tocar.
- **A2**: la pill es `ButtonReturn`: arte estilo claim con check bone, accion volver al menu con
  `sfx_ui_back`; no existe claim-all.
- **A3**: el titulo es placa + 1 barra bone placeholder del wordmark; sin texto/TMP de wordmark.
- **A4**: tabs, isla, anillo, track y dock son decoracion estatica (raycast 0, sin Button, script
  ni animacion).
- **A5**: backdrop = reinterpretacion Layer (6.8 CU, cap 24); no se uso el fallback composite.
- **A6**: en Play las filas de rewards conservan el look legacy (prefab `ExampleToPass`) sobre la
  isla/dock; las capturas edit-mode muestran el cuerpo vacio porque las filas nacen en runtime.
- **A7**: sin localizacion, sin C# nuevo, sin cambios en `BallPassRules`/`ListOfRewards`/`Reward`/
  `ExampleToPass.prefab`.
- **A8**: `BG.jpeg`/`Button_BG.png` compartidos intactos; 4 sprites v1 BallPass-only retirados en
  P2; sprites del prefab sin tocar.
- **A9**: aprobacion `maintainer (auto-delegated)` 2026-12-18; wave v22 produccion, wave
  v23-verify capturas reales; referencia `v15/ballpass.jpg`.
- La captura es edit-mode: no prueba filas, sliders, claim, drag/scroll, fade/transicion, audio
  ni el camino de error. Eso vive en el smoke de Play mode de abajo.
- Scrollbars: en edit mode ambos GO (`392758399`, `966682478`) estan inactivos y no aparecen en
  los baselines. En Play, la uGUI de Unity 6.3 (`ScrollRect.UpdateScrollbarVisibility`, modo
  AutoHide por defecto) reactiva el GO `Scrollbar Vertical` cuando el contenido (3500 px) excede
  el viewport; su RectTransform mide ancho 0 (anchor x = 1, `sizeDelta.x = 0`), asi que sigue
  siendo invisible y sin area de click (verificado en el smoke). `Scrollbar Horizontal` queda
  inactivo (horizontal off, alto 0).
- El diff por tolerancia deja pasar cambios localizados chicos (< 0.5% de pixeles con |delta| >
  16 y mean abs <= 2.0): los probes cubren las regiones semanticas (2 fondos, placa, barra bone,
  2 tabs, marmol, anillo, nodo, dock, pill, check); un cambio de arte fuera de esas regiones se
  juzga en review de la captura.

## Smoke de Play mode (manual + lo verificado via Unity MCP)

Resultado 2026-12-18/19 (hora local del Editor 21:57-22:2x), Unity 6000.3.10f1, Editor abierto via
MCP, `Assets/Scenes/Login.unity` abierta desde disco (limpia, `isDirty False`) -> Play ->
`Login.StartGame()` (misma entrada que el smoke de MainMenu: bootstrap de servicios/sesion
persistente) -> `MainMenu` activo -> click (`onClick.Invoke()`) del boton `Canvas/Menu/Ballpass`
(`1295401738`/`1295401742`, `MainMenuRules.OpenBallPass`) -> `ShowSplashScreen` + fade ->
`LoadScene("BallPass")`.

- [x] Llegada a BallPass (t = 54.03 s / 39.89 s en dos corridas): escena activa
  `Assets/Scenes/BallPass.unity`; `Rules` activo con `BallPassRules` enabled; sin banner de error
  de `BallPassRules` (no aparecio ningun `ErrorMessage` de rewards/battle pass en consola);
  `RewardList.Count = 10`; `Content` (`1569109227`) con 10 hijos `ExampleToPass(Clone)`; los 10
  `Reward` tienen `progressBar` (Slider), `rewardButton` (Button), `claimed`/`claimedIcon` y TMP
  legacy (`level`/`rewardText`: nivel "1".."10", "1000 Gold", "500 Gold", "Power Up Ice x 5", ...).
- [x] Sliders animan: muestra intermedia a t = 54.03 s con un slider en `0.604` (en vuelo 0 -> 1,
  `AnimToReceived` 1 s por fila) y a t = 78.70 s valores finales en orden de `RewardList`:
  niveles 1..8 -> `1.00` con `claimedIcon` activo; nivel 9 (nivel actual del jugador, xp 50) ->
  `0.50` (`AnimToHalfReceived`, `claimedIcon` inactivo); nivel 10 -> `0.00`. El jugador de la
  sesion local esta en nivel 9 con 50/100 de experiencia.
- [x] Chrome visible en Play con las filas legacy dibujadas encima: Canvas root `84979715` hijos
  `Backdrop`, `Dock`, `separate`, `Pass`, `Image`, `Banner` activos; sprites `ui_ballpass_*`
  correctos; `Image` (tabs) `ui_ballpass_tabs_01` 488x99 raycast 0; `Banner` titulo; `separate`
  isla; `Dock`; `ButtonReturn` pill 460x159 interactable con `Button` target `ButtonReturn`.
  Legacy oculto: `season` (GO `2059307470`) Image `enabled=False` sprite `BG` raycast False;
  `buttons/Image` (`Button_BG`) `enabled=False` raycast False; Image de `Pass` `enabled=False`.
  TMP: 21 `TMP_Text` cargados = 20 de las 10 filas (level + rewardText) + 1 fuera de `Canvas/`
  (overlay de `MessageService`); **0 TMP dentro del chrome** (Backdrop/Dock/separate/Image/
  Banner/Pass/buttons/ButtonReturn).
- [x] Scroll/drag: `ScrollRect` (`631979001`/`631979002`, "Scroll View") con `content` Content
  alto 3500, `viewport` Viewport (Image raycast True, `RectMask2D`), `verticalNormalizedPosition`
  arranca en 1.000 (`content.anchoredPosition = (0, 0)`). Drag simulado (`OnBeginDrag` + 10
  `OnDrag` + `OnEndDrag` con `PointerEventData` sobre el ScrollRect, +250 px) movio `vnp` a
  -0.530 con `content.anchoredPosition = (0, 3372.19)` (overshoot elastico durante el drag);
  `vnp = 0` -> `anchoredPosition = (0, 2203.76)` (= 3500 - 1296.24 de viewport); `vnp = 1` ->
  `(0, 0)`. `Scrollbar Horizontal` GO inactivo; `Scrollbar Vertical` GO reactivado por
  `ScrollRect` AutoHide (uGUI 6.3) con ancho 0 px -> invisible, sin area de click. No se probo
  touch/gamepad ni inercia visual en Game view.
- [x] Claim de una fila: fila nivel 2 (`rewardText` "500 Gold", `claimed` inactivo,
  `claimedIcon` activo, `rewardButton.interactable = True`) -> `rewardButton.onClick.Invoke()`
  (listener runtime `CallRewarded`): quedo `claimed` activo, `rewardButton.interactable = False`,
  log de consola `Reward gold claimed`; `PlayerPrefs` clave `playerBallPass` paso de
  `"claimed":0` a `"claimed":1` en `rewardId 2 / level 2` (el string JSON en memoria se
  actualiza; el codigo existente no llama `PlayerPrefs.Save()`, lo persiste Unity al cerrar/guardar;
  no se probo persistencia tras reiniciar el Editor). Sin errores de claim. El claim queda
  "pegado" al `playerBallPass` local de la sesion de pruebas.
- [x] Pill -> MainMenu: `ButtonReturn` `onClick.Invoke()` (t = 407.87 s) ->
  `BallPassRules.ReturnToMenu` -> `ShowSplashScreen` -> `LoadScene("MainMenu")`; a t = 422.10 s la
  escena activa es `Assets/Scenes/MainMenu.unity` con `MainMenuRules` enabled y sin
  `BallPassRules`. Sin excepciones. Nota honesta de SFX: `sfx_ui_back` esta congelado en el
  contrato (`expected_fields`: componente `1154716777` SfxControllerClick, `sfxName sfx_ui_back`,
  verificado por `check_screen`), pero el SFX se dispara en `SfxControllerClick.OnPointerClick`
  (pointer click real); el smoke invoco `Button.onClick.Invoke()` y no simulo el pointer click ni
  puede verificar audio por MCP -> reproducibilidad audible de `sfx_ui_back` no verificada en
  este smoke (queda para prueba manual en dispositivo).
- [x] Camino de error: `BallPassRules.cs`, `ListOfRewards.cs`, `Reward.cs` no fueron modificados
  por este change (`git diff 92a7443 -- Assets/Scripts` vacio) -> verificado por inspeccion
  (diff vacio); no se forzo el fallo de servicios en el smoke. Consola con 0 errores nuevos de
  BallPass; unica error pre-existente observada: `[Economy] Error al obtener compras:
  System.ArgumentNullException ...` (fetch de compras de Economy, ajena a BallPass, en boot de
  Play), mas warnings pre-existentes de MCP-FOR-UNITY por el puerto.
- [x] Estado del Editor tras el smoke: play mode detenido (`isPlaying False`), escena activa
  `Assets/Scenes/Login.unity` con `isDirty False` (nada guardado ni modificado), `git status`
  limpio salvo los artefactos de P3; `Assets/Editor/CiBuild.cs.meta` regenerado untracked por el
  Editor y borrado a mano.
- [ ] No cubierto en este smoke: pointer click/touch/gamepad real (se invoco `onClick.Invoke()`),
  audio audible de `sfx_ui_back`/tap, vista en Game view en dispositivo real, persistencia de
  `playerBallPass` tras cerrar y reabrir el Editor, camino de error de `BallPassRules.Start`
  (solo inspeccionado por diff vacio), animacion de sliders muestreada solo en 2 instantes
  (uno en vuelo + estado final).

### Actualizacion 2026-12-28 (logo del cliente MB)

`ui_ballpass_title_01` 340x185 en `[0, 692]` (logo del cliente). Baselines
`ballpass_900x{1900,1600,1950}.png` regeneradas; frescas byte-identicas; gate PASS. Probes 0-1
retuneados: blanco `[53,677,20,10]` (254,254,254; 0.955) y naranja `[121,734,14,10]`
(252,121,23; 0.921).
