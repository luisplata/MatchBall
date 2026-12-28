# Login — gate de captura de un estado (login)

Change: **implementa la pantalla de login** (tarea 4.x / PR P3), capa login de
`Assets/Scenes/Login.unity`.
Contrato: `Docs/art/screens/login.md` (bloque `capture`).
Herramienta: `Assets/Editor/ArtContract/UiScreenCapture.cs`.
Gate: `python tools/art/check_screen.py --screen login --captures`.

Baselines congelados: `Docs/art/verify/login/capture/login_<W>x<H>.png` (3 PNG).
Capturas frescas: `Temp/screen-captures/login/` (ignorado por git).

## Metodo

`UiScreenCapture` (namespace `DarkVoid.ArtContract`) renderiza la escena real del contrato a una
`RenderTexture` WxH ARGB32 depth 24 por la camara del canvas (`Canvas.worldCamera`, 647124091):
nada de `ScreenCapture` ni del Game view, la resolucion la manda el contrato.

1. Lee `Docs/art/screens/login.md` (unico bloque cercano ```` ```json ````) con `JsonUtility`
   sobre un subconjunto minimo: `scene`, `capture.sizes` (`"900x1900"`), `capture.states`
   (`[{id, show[], hide[]}]`), `capture.fresh_dir`, `capture.baseline_dir`. Los `probes` los
   evalua el gate Python.
2. Abre `Assets/Scenes/Login.unity` en `Single` y resuelve los roots `show`/`hide` por fileID
   (`GlobalObjectId.targetObjectId` == fileID del YAML; las dos raices se llaman `Canvas`, por
   eso se direcciona por fileID y no por path).
3. Estado unico `login` (`show: [1874291165]` Canvas login orden 0, `hide: [438133300]` Canvas
   opening orden 1): el editor no bombea frames, la captura es el layout estatico del estado
   `login` (sin timeline, sin fade, sin `Configure()`). Por tamano:
   `RenderTexture.GetTemporary(W, H, 24, ARGB32)` en `camera.targetTexture`,
   `Canvas.ForceUpdateCanvases()` + `LayoutRebuilder.ForceRebuildLayoutImmediate(canvasRect)`,
   verifica cada `AspectRatioFitter` activo (BG `1167615353`, EnvelopeParent `0.5625`), `camera.Render()`,
   `ReadPixels` a `Texture2D` RGBA32, `EncodeToPNG`.
4. Escribe `login_<W>x<H>.png` en `capture.fresh_dir` (corrida fresca) o en
   `capture.baseline_dir` (`-uiScreenBaseline`).
5. `finally`: restaura `activeSelf`/`enabled` en memoria y reabre la escena de origen desde disco.
   Nunca `SaveScene` ni `AssetDatabase.SaveAssets`: `Assets/` queda intacto.

Negativas duras: no corre en play mode, compilando ni con escena sucia (exit 3); un PNG uniforme
(< 2 colores) es fallo (exit 1).

### Commands

```bash
# Frescas / baseline en el Editor abierto:
#   Tools > Art Contract > Screen capture > Capture screens (fresh)
#   (recorre todos los Docs/art/screens/*.md: splash + login + mainmenu; escribe a cada fresh_dir)
#   o llamar UiScreenCapture.Capture("login", false, null) / Capture("login", true, null).
# Frescas / baseline por batch (Editor cerrado):
Unity.exe -batchmode -quit -executeMethod DarkVoid.ArtContract.UiScreenCapture.BatchCaptureScreen \
    -uiScreen login
Unity.exe -batchmode -quit -executeMethod DarkVoid.ArtContract.UiScreenCapture.BatchCaptureScreen \
    -uiScreen login -uiScreenBaseline

# Gate (estatico + capturas):
python tools/art/check_screen.py --screen login --captures
```

Exit codes de `UiScreenCapture`: `0` PASS / `1` error de captura (contrato, root, camara, fitter,
uniforme, E/S) / `3` estado del editor (play mode, compilando, escena sucia) / `5` excepcion.
`-uiScreenSizes "900x1900,900x1600,900x1950"` pisa `capture.sizes` para una corrida puntual.

En esta sesion el Editor estaba abierto (el batch no puede tomar el lock del proyecto): los
baselines se generaron llamando a `UiScreenCapture.Capture("login", true, null)` desde el Editor
abierto sobre `Login.unity` limpio, y las frescas con `Capture("login", false, null)`. El menu
generico `Capture screens (fresh)` y el batch quedan para CI / Editor cerrado. Nota: el menu
`Capture splash (two states)` conserva su label viejo; el contrato `splash` solo declara `opening`.

## Estados y tamanos

Escena: `Assets/Scenes/Login.unity` (Canvas login `1874291165`, Canvas `1874291168`
ScreenSpaceCamera, camara `647124091`, plane 100, sorting order 0; `CanvasScaler` 900x1900
match 0 -> 1 unidad = 1 px a ancho 900; Canvas opening `438133300` orden 1 aparte).

| Estado | show | hide | Que se ve |
|---|---|---|---|
| `login` | `1874291165` (Canvas login) | `438133300` (Canvas opening) | Capa login: fondo full-bleed + placa con 2 barras + 3 dots + boton "Login" + barra terms |

| Tamano | Rol | Archivos | Bytes |
|---|---|---|---|
| `900x1900` | authoring (`frame.authoring`) | `login_900x1900.png` | 1149000 |
| `900x1600` | safe core (9:16) | `login_900x1600.png` | 1147128 |
| `900x1950` | pantalla 9:19.5 | `login_900x1950.png` | 1146018 |

La capa opening pertenece al contrato `splash` (`Docs/art/verify/splash/README.md`); la captura
`login` oculta ese Canvas root por fileID. El label "Login" es TMP vivo (`791827993`), no va
horneado en ninguna pieza.

## Que muestran los baselines (inspeccion visual)

Los 3 PNG son RGBA8 900x1900 / 900x1600 / 900x1950; alfa 255 en el 100% de los pixeles (0 px con
alfa != 255): fondo edge-to-edge sin barras ni costuras. Revision visual hecha en P3 contra el
concepto aprobado `Docs/art/evidence/concepts/v12/login.jpg`:

- Fondo full-bleed `ui_login_backdrop_01` (1080x1920, cover con AspectRatioFitter EnvelopeParent
  0.5625): ground plum libre en el centro, blobs organicos magenta/naranja/teal densos en
  bordes/esquinas con specks y estrellitas; sin personaje, sin texto ni UI horneada. El ground
  tiene gradiente suave (mas oscuro arriba ~56..60/12..15/50..61, mas magenta abajo
  ~87..98/8..12/77..84).
- Placa pill oscura `#1E0D13` (medida 30/13/19) 573x178 en `y = +548.5`, centrada arriba, con 2
  barras bone placeholder `#C6BCBD` (medidas 198/188/189; barra L 247x34, barra R 136x34) dentro:
  wordmark placeholder sin texto inventado.
- 3 dots estaticos centrados en `(0, 0)` (130x32): teal/teal/naranja (`#0EA3A1` medido 14/163/161
  y 13..14/162..163/160..161; `#F7770C` medido 247/119/12), diametro 31, spacing 49.
- Boton naranja glossy `ui_login_btn_01` 508x152 en `y = -488`: gradiente naranja con gloss
  superior claro, borde oscuro y depth inferior (medicion en la franja izquierda 242..243 /
  113..119 / 11..17); label TMP "Login" blanco bold 60pt centrado, legible y sin recorte ni
  clipping (sin outline: el contraste sobre naranja es suficiente; no se agrego preset material).
- Barra bone placeholder de terms `ui_login_terms_01` 240x18 en `y = -609` (medida 198/188/189):
  no interactiva, sin texto legal.
- Centrado uniforme en los 3 altos (sin estirar): a 900x1600 el contenido entra completo dentro
  del safe core (placa a ~162 px del borde superior, terms termina a ~182 px del borde inferior);
  a 900x1900 y 900x1950 conserva el mismo centro. No hay arte legacy ni de splash: no queda el
  pill viejo de splash, ni la placa 840x600, ni el wordmark naranja del opening.
- Diferencias aceptadas vs concepto v12: el concepto dibuja una pill bone placeholder dentro del
  boton naranja; el diseno aprobado usa el label TMP vivo "Login" en su lugar. El fondo Layer es
  una reinterpretacion de la paleta/composicion (densidad y formas de blobs distintas; el ground
  inferior tira a magenta). Las barras de wordmark y terms son placeholders hasta el copy legal.

Ajustes hechos en P3: solo rangos de probes en `Docs/art/screens/login.md` (ver abajo). No hizo
falta tocar escena, piezas ni label; los baselines se generaron una vez con la escena como quedo
en P2.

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
  evidencia es px + tolerancia + probes. Un blanco puro del diff no es una captura valida
  (`CAPTURE-UNIFORM`).
- Tamper de bloque gris 300x300 en `900x1950` (negativo c2): bad ratio 0.05128 (> 0.005), mean
  abs 3.684 (> 2.0) -> `CAPTURE-DIFF`; un tamper de solo 576 px sobre un probe (negativo c3) no
  alcanza el diff pero cae por `CAPTURE-PROBE`.
- Regresion splash: `Capture("splash", false, null)` -> 3 frescas `opening_*` en
  `Temp/screen-captures/splash/`; `check_screen.py --screen splash --captures` PASS 3/3, 0
  pixeles malos, mean abs 0.000 (byte identicas a los baselines `opening_*`); los `login_*.png`
  viejos que quedaban en ese directorio se ignoran (el gate solo consume `opening_*`).

## Probes (`capture.probes` del contrato)

`rect` = `[x, y, w, h]` en unidades de canvas 900x1900 centrado (centro 0,0, y hacia arriba);
mapeo a pixel del PNG de alto H: `left = 450 + x - w/2`, `top = H/2 - y - h/2`,
`right = left + w`, `bottom = top + h`. Los 10 probes son `state: "login"` y fallan
`CAPTURE-PROBE` si la fraccion de pixeles dentro de los 3 rangos RGB es menor que
`min_fraction` (0.90). Todos los rects quedan claros del label "Login" (probe 7 mide la franja
izquierda del boton, x -200..-160).

| # | Probe | rect (canvas) | px en 1900 / 1600 / 1950 | rgb (min..max por canal) | Medido (RGB min..max, fraccion) |
|---|---|---|---|---|---|
| 1 | Cuerpo de la placa pill oscura (extremo izq) | `[-255, 548.5, 24, 24]` | (183,390..207,414) / (183,240..207,264) / (183,414..207,438) | R 15..60, G 5..40, B 10..50 | 30 / 13 / 19 — **1.000** en 3 alturas |
| 2 | Barra bone L del wordmark placeholder | `[-78.5, 548.5, 60, 14]` | (342,394..402,408) / (342,244..402,258) / (342,420..402,434) | R 175..225, G 165..215, B 165..215 | 198 / 188 / 189 — **1.000** en 3 alturas |
| 3 | Barra bone R del wordmark placeholder | `[132, 548.5, 60, 14]` | (552,394..612,408) / (552,244..612,258) / (552,420..612,434) | R 175..225, G 165..215, B 165..215 | 198 / 188 / 189 — **1.000** en 3 alturas |
| 4 | Dot teal izquierdo | `[-49, 0, 12, 12]` | (395,944..407,956) / (395,794..407,806) / (395,969..407,981) | R 0..70, G 130..200, B 130..200 | 14 / 163 / 161 — **1.000** en 3 alturas |
| 5 | Dot teal central | `[0, 0, 12, 12]` | (444,944..456,956) / (444,794..456,806) / (444,969..456,981) | R 0..70, G 130..200, B 130..200 | 13..14 / 162..163 / 160..161 — **1.000** en 3 alturas |
| 6 | Dot naranja derecho | `[49, 0, 12, 12]` | (493,944..505,956) / (493,794..505,806) / (493,969..505,981) | R 215..255, G 80..160, B 0..60 | 247 / 119 / 12 — **1.000** en 3 alturas |
| 7 | Franja naranja glossy del boton (izq del label) | `[-180, -488, 40, 20]` | (250,1428..290,1448) / (250,1278..290,1298) / (250,1453..290,1473) | R 200..255, G 80..170, B 0..70 | R 242..243, G 113..119, B 11..17 — **1.000** en 3 alturas |
| 8 | Barra bone terms placeholder | `[0, -609, 80, 10]` | (410,1554..490,1564) / (410,1404..490,1414) / (410,1579..490,1589) | R 175..225, G 165..215, B 165..215 | 198 / 188 / 189 — **1.000** en 3 alturas |
| 9 | Ground plum del fondo (centro libre) | `[220, 200, 40, 40]` | (650,730..690,770) / (650,580..690,620) / (650,755..690,795) | R 35..85, G 0..40, B 35..85 | 1900: 54..60/11..15/52..59; 1600: 52..61/10..15/50..59; 1950: 54..60/10..14/52..59 — **1.000** en 3 alturas |
| 10 | Ground plum del fondo (centro inferior) | `[0, -720, 60, 30]` | (420,1655..480,1685) / (420,1505..480,1535) / (420,1680..480,1710) | R 65..120, G 0..35, B 55..105 | 1900: 88..93/8..12/77..82; 1600: 91..98/8..11/78..84; 1950: 87..93/8..12/77..82 — **1.000** en 3 alturas |

Sobre el afinado: en la primera medicion los 8 probes de piezas daban 1.000 con los rangos
iniciales del contrato. Los 2 probes de fondo plum fallaban (fraccion 0.000) porque el rango
inicial G 25..75 no contemplaba el ground real (G 8..15): el piso del fondo Layer es mas oscuro
y con menos verde que el estimado del diseno. Se midio el rect y un halo de +-20/60 px alrededor
(variacion estable, sin blobs dentro del rect) y se reemplazaron los rangos por R 35..85 / G 0..40
/ B 35..85 (centro) y R 65..120 / G 0..35 / B 55..105 (centro inferior): cubren lo medido con
margen y siguen rechazando magenta, naranja, teal y bone del fondo. Los rects no se movieron. Si
cambia el arte o el layout, re-medir y re-tunear rangos/rects en el contrato (mismos `why` y
semantica).

### Re-medicion S1c — tipografia de marca (2026-12-27)

Baselines regeneradas (3 PNG) tras el rollout tipografico S1c: el TMP `791827993` de `Login.unity`
("Login") pasa a `MatchBallance Display SDF` Regular (`m_fontAsset` `{fileID: 11400000, guid:
e8d387e46e6028b44be7d3f70cf99724, type: 2}`, `m_sharedMaterial` default de marca `{fileID:
2606188074476775290, guid: e8d387e46e6028b44be7d3f70cf99724, type: 2}`), `m_fontStyle 1 -> 0` y
retune `fontSize 60 -> 64` (+6.7%): era un label bold falso de LiberationSans SDF; brand Regular
rinde ~0.85-0.95x su ancho con altura de mayusculas equivalente. `expected_fields` congela
`m_fontAsset` + `m_sharedMaterial` de marca, `m_fontSize`/`m_fontSizeBase 64` y `m_fontStyle 0`;
el label del nodo `Canvas/Image/Button` del contrato baja a `fontStyle 0`, `fontSize 64`.
Re-medidos los 10 probes sobre las 3 baselines nuevas (`min_fraction 0.9`): todos PASS con
fraccion **1.000** en los 30 casos (mismos valores que la tabla de arriba; el probe 7, franja
izquierda del boton, sigue en (242,116,13) 1.000).

Gate: `check_screen.py --screen login --captures` -> `CAPTURES checked (3/3 archivos | 1
estado(s) x 3 tamano(s))`, `RESULTADO PASS (0 hallazgos)`, exit 0.

Glifos (900x1900): "Login" blanco 151x51 px centrado en el boton 508x152 (antes 157x55 con
LiberationSans SDF Bold 60); el diff contra la baseline previa se limita a x 371..529, y
1414..1471 (solo el label; fondo, placa, dots, boton y terms identicos). Sin recorte en los 3
altos. Las notas de arriba que describen "Login" como LiberationSans SDF Bold 60 son el estado
previo a S1c.

## Que verifica el gate (`check_screen.py --captures`)

Por estado x tamano (3 pares): `CAPTURE-MISSING` (falta fresco o baseline, naming cual),
`CAPTURE-DECODE`, `CAPTURE-SIZE` (fresco o baseline no mide WxH, naming esperado vs actual),
`CAPTURE-UNIFORM`, `CAPTURE-DIFF` (bad ratio o mean abs fuera de tolerancia), `CAPTURE-PROBE`
(fraccion < `min_fraction`, o rect fuera de la imagen). Exit 0 PASS / 1 hallazgos / 2 contrato
ilegible. `--fresh DIR` / `--baseline DIR` pisan los directorios del contrato (requieren
`--captures`).

## Negativos (solo `Temp/`; ningun PNG versionado se toco)

En `tools/art/selftest_screen_kit.py` (sandbox `Temp/screen-kit-selftest/`, 37/37 PASS) los
casos sinteticos `check-captures-{clean,swap,diff,missing,baseline-size,fresh-size,missing-baseline,uniform,override}`
cubren la logica del gate. Comprobados ademas sobre los baselines/frescas reales de login (copias
en `Temp/opencode/p3-neg/`, ya borradas):

- (a) fresco `login_900x1900.png` escalado a 900x1901 -> exit 1
  `CAPTURE-SIZE login 900x1900: expected 900x1900, actual 900x1901`.
- (b) borrar fresco `login_900x1600.png` -> exit 1 `CAPTURE-MISSING login 900x1600 ... fresh ... missing`.
- (c1) copiar el fresco `login_900x1600.png` sobre `login_900x1900.png` -> exit 1
  `CAPTURE-SIZE login 900x1900: expected 900x1900, actual 900x1600`.
- (c2) bloque gris 300x300 en (50,300) sobre el fresco `login_900x1950.png` -> exit 1 con
  `CAPTURE-DIFF login 900x1950: bad ratio 0.05128 ... mean abs 3.684` y 2 `CAPTURE-PROBE`
  (placa 0.000 y barra L 0.867, porque el bloque tapa esa zona).
- (c3) pintar de azul solo el rect del probe de placa (183,390..207,414) en el fresco
  `login_900x1900.png` -> exit 1 con 1 solo `CAPTURE-PROBE login 900x1900 [login] dark plate pill
  body ... actual 0.000 (0/576 px ...)`, sin `CAPTURE-DIFF`.
- (d1) baseline `login_900x1600.png` de 600x1200 -> exit 1
  `CAPTURE-SIZE login 900x1600: baseline ... expected 900x1600, actual 600x1200`.
- (d2) borrar baseline `login_900x1950.png` -> exit 1 `CAPTURE-MISSING login 900x1950 ... baseline`.
- (e) contrato temporal (`--root` con junction a `Assets/`, `Docs/art/ui`, `Docs/art/evidence` y
  copia de `login.md` con el rango del probe de placa en R 0..1) -> exit 1 con 3 `CAPTURE-PROBE`
  (uno por tamano) nombrando el probe; el contrato real no se toco.
- (f) DRL-4: este README no contiene ningun hash 64-hex; el contrato solo guarda los sha256 de
  provenance de piezas aprobadas/insumos, no de capturas; ningun baseline se referencia por hash.

## Re-baseline

```bash
Unity.exe -batchmode -quit -executeMethod DarkVoid.ArtContract.UiScreenCapture.BatchCaptureScreen \
    -uiScreen login -uiScreenBaseline
python tools/art/check_screen.py --screen login --captures   # exit 0
git add Docs/art/verify/login/capture && git commit -m "docs(ui): refresh login capture baselines"
```

O desde el Editor abierto: `UiScreenCapture.Capture("login", true, null)`. Re-baseline solo
cuando un cambio **legitimo** de contrato/escena/arte cambia la imagen esperada (y en el mismo PR
se actualizan probes/README si hace falta). Si el diff falla sin cambio de codigo, primero mirar
la captura fresca: un layout roto no se "arregla" re-baselinando.

## Maquina / version

- Unity **6000.3.10f1** (Unity 6.3 LTS), Windows Editor, DX12, proyecto MatchBall.
- Baselines generados 2026-12-17 desde el Editor abierto sobre `Assets/Scenes/Login.unity`
  (commit base P2 `955f679`, escena sin cambios en P3) con `Capture("login", true, null)`; PNG
  RGBA8 900xW (alpha 255 en el 100% de los pixeles).
- Los pixeles de UI renderizada pueden variar levemente entre GPU/driver/version de Unity: por
  eso el gate usa tolerancia (0.5% pixeles malos, mean abs <= 2.0) + probes, no hashes. Si otra
  maquina da drift sistematico, re-baselinar ahi y anotar la maquina en este README.

## Limites declarados

- La captura es edit-mode: no prueba el timeline del opening, `Configure()`, clicks, banner de
  login, fade, `LoadScene(1)` ni audio. Eso vive en el smoke de play mode de abajo.
- Barras placeholder: wordmark (2 barras bone en la placa) y terms (barra bone no interactiva)
  sin copy legal ni localizacion; no hay texto inventado. El texto/link real los reemplaza en el
  mismo piece id/path/px.
- Dots estaticos (arte decorativo): sin animacion, sin animator/script, sin estado `loading` en
  el contrato ni en la UI.
- El fondo cambia en `Configure()` (~4.983 s, splash bg -> login bg) sin crossfade; salto
  aceptado (sin C# nuevo). La capa login ya esta activa debajo del Canvas opening (orden 1) y el
  opening se desactiva en `Configure()`.
- Disabled ColorTint del Button queda con los defaults del prefab (sin rediseno); legibilidad
  del estado deshabilitado no se capturo (ver smoke).
- Anclas/pivots centrados (0.5, 0.5) con `CanvasScaler` 900x1900 match 0; los probes asumen
  ancho de canvas 900; si el contrato cambia el frame de authoring, re-mapear rects.
- 2 GameObjects nuevos hijos de `Canvas/Image`: Dots `1875000201` (TR `1875000202`, CR `1875000203`,
  Image `1875000204`) y Terms `1875000211` (TR `1875000212`, CR `1875000213`, Image `1875000214`);
  sin scripts propios. Reusan GO/componentes existentes BG `1167615350`, Title `979641691`,
  Button `1355960629`/`1355960630` y TMP `791827993`.
- Tipografia LiberationSans SDF Bold (default TMP) en vez de la fuente del concepto; sin outline
  (contraste suficiente sobre el naranja en la revision visual).
- Click del boton mantiene `Login.LoginGoogle` (sesion anonima de Unity Services via
  `PlayerSession`, sin PlayGames/Google API real); label "Login" hardcodeado sin localizacion.
- El diff por tolerancia deja pasar cambios localizados chicos (< 0.5% de pixeles con |delta| >
  16 y mean abs <= 2.0): los probes cubren las regiones semanticas (placa, 2 barras, 3 dots,
  franja del boton, terms, 2 zonas de fondo); un cambio de arte fuera de esas regiones se juzga
  en review de la captura.

## Smoke de Play mode (manual + lo verificado via Unity MCP)

Resultado 2026-12-17, Unity 6000.3.10f1, Editor abierto via MCP, `Assets/Scenes/Login.unity`
abierta desde disco (limpia, isDirty False), `PlayableDirector` del opening con
`duration = 4.983` s:

- [x] Play (t = 0.00 s, frame 1): root Canvas opening `438133300` activo; `loginButton` GO
      inactivo (`Login.Awake` lo apaga); login Canvas root `1874291165` activo por debajo
      (orden 0). No se logro una muestra intermedia entre 0 y 4.983 s: el siguiente read del MCP
      ya fue a t = 9.07 s (post-`Configure`). El estado opening visible durante el timeline
      queda verificado por su captura `opening_*` y por esta lectura inicial.
- [x] Post-`Configure` (t = 9.07 s): root Canvas opening `438133300` inactivo; Canvas login
      `1874291165` activo; `loginButton` GO activo e `interactable = True`, Image `ui_login_btn_01`
      508x152, label TMP `"Login"` 60pt Bold; capa login activa con sprites `ui_login_backdrop_01`
      (BG), `ui_login_plate_01` (Title), `ui_login_dots_01` (Dots), `ui_login_terms_01` (Terms);
      AudioSource `Music` reproduciendo `music_menu`. 0 errores de consola hasta aca.
- [x] Click (`Button 1355960629.onClick.Invoke()` a t = 35.59 s): banner TMP `"Logging in..."`
      visible en el overlay de `MessageService`; `loginButton.interactable = False` leido en el
      mismo instante. La sesion anonima de Unity Services (sesion local existente
      `c086..._3983`) completo en el intento 1/3 antes del siguiente read: logs
      `[Auth] Anonymous sign-in attempt 1/3`, `[Auth] Loaded session missing playerId, set to
      Anonimus`, `[Auth] Loaded existing session ...`, `[Auth] Anonymous sign-in completed
      successfully.`, `Welcome c086..._3983`; `loginButton.gameObject.SetActive(false)` (GO
      inactivo en el read). Luego `UniTask.Delay(1000)` + fade 1.5 s + `LoadScene(1)`: a
      t = 43.81 s la escena activa es `Assets/Scenes/MainMenu.unity` (logs `DOTween initialized`
      y `[UiSfxAutoHook] 'MainMenu': wiring 'sfx_ui_tap' on 11 button(s)`). Sin excepciones ni
      errores reales de consola.
- [x] Estado del Editor tras el smoke: play mode detenido (`isPlaying False`), escena activa
      `Assets/Scenes/Login.unity` con `isDirty False` (nada guardado ni modificado),
      `git status -- Assets/` limpio; `Assets/Editor/CiBuild.cs.meta` regenerado untracked por el
      Editor y borrado a mano.
- [ ] No cubierto en este smoke: estado visual del disabled tint (0.784/0.784/0.784/0.502) — el
      exito fue mas rapido que el round-trip del MCP y el GO ya estaba inactivo; camino de error
      offline / reintentos (`Error logging in, please try again later.`, delays 2 s / 4 s, boton
      rehabilitado) porque habia sesion/red; click fisico/touch/gamepad y SFX tap; vista en Game
      view en dispositivo real; login con Google real en build (aqui es sesion anonima Unity
      Services). Verificacion manual en dispositivo pendiente.

### Actualizacion 2026-12-28 (logo del cliente MB)

`ui_login_plate_01` ahora mide 514x280 (logo del cliente, approved @2x 1028x560) y el Title
(`979641690`) va a `sizeDelta [514, 280]` en `[0, 548.5]`. Baselines `login_900x{1900,1600,1950}.png`
regeneradas; frescas byte-identicas; gate PASS. Probes 0-2 retuneados: blanco `[-138,504,24,10]`
(254,254,254; 1.000), naranja `[180,618,16,12]` (252,125,27; 1.000), teal `[7,509,16,12]`
(27,187,194; 1.000).
