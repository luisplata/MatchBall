# Splash — gate de captura de dos estados (P3)

Change: **Splash production pilot + Screen Kit v1** (tarea 4.x / PR 4).
Contrato: `Docs/art/screens/splash.md` (bloque `capture`).
Herramienta: `Assets/Editor/ArtContract/UiScreenCapture.cs`.
Gate: `python tools/art/check_screen.py --screen splash --captures`.

Baselines congelados: `Docs/art/verify/splash/capture/<estado>_<W>x<H>.png` (6 PNG).
Capturas frescas: `Temp/screen-captures/splash/` (ignorado por git).

## Metodo

`UiScreenCapture` (namespace `DarkVoid.ArtContract`) renderiza la escena real del contrato a una
`RenderTexture` WxH ARGB32 depth 24 por la camara del canvas (`Canvas.worldCamera`, 647124091):
nada de `ScreenCapture` ni del Game view, la resolucion la manda el contrato.

1. Lee `Docs/art/screens/<screen>.md` (unico bloque cercano ```` ```json ````) con `JsonUtility`
   sobre un subconjunto minimo: `scene`, `capture.sizes` (`"900x1900"`), `capture.states`
   (`[{id, show[], hide[]}]`), `capture.fresh_dir`, `capture.baseline_dir`. Los `probes` los
   evalua el gate Python.
2. Abre la escena del contrato en `Single` y resuelve los roots `show`/`hide` por fileID
   (`GlobalObjectId.targetObjectId` == fileID del YAML; las dos raices se llaman `Canvas`, por
   eso se direcciona por fileID y no por path).
3. Por estado: prende `show` y apaga `hide`. Por tamano: `RenderTexture.GetTemporary(W, H, 24,
   ARGB32)` en `camera.targetTexture`, `Canvas.ForceUpdateCanvases()` +
   `LayoutRebuilder.ForceRebuildLayoutImmediate(canvasRect)`, verifica cada `AspectRatioFitter`
   activo (si el rect no cumple `m_AspectRatio` +-0.01, lo re-habilita en memoria para forzar
   `UpdateRect`; si sigue mal falla `FITTER-NOT-UPDATED <estado> <W>x<H>` y no escribe esa
   captura), `camera.Render()`, `ReadPixels` a `Texture2D` RGBA32, `EncodeToPNG`.
4. Escribe `<state>_<W>x<H>.png` en `capture.fresh_dir` (menu / corrida fresca) o en
   `capture.baseline_dir` (`-uiScreenBaseline`).
5. `finally`: restaura `activeSelf`/`enabled` en memoria y reabre la escena de origen desde disco.
   Nunca `SaveScene` ni `AssetDatabase.SaveAssets`: `Assets/` queda intacto (0 cambios en
   `git status -- Assets/`; `UiContractAudit` sigue reportando el mismo resultado).

Negativas duras: no corre en play mode, compilando ni con escena sucia (exit 3); un PNG uniforme
(< 2 colores) es fallo (exit 1).

### Commands

```bash
# Frescas (menu en el Editor abierto, o batch):
#   Tools > Art Contract > Screen capture > Capture splash (two states)
Unity.exe -batchmode -quit -executeMethod DarkVoid.ArtContract.UiScreenCapture.BatchCaptureScreen \
    -uiScreen splash

# Baseline (sobrescribe Docs/art/verify/splash/capture/):
Unity.exe -batchmode -quit -executeMethod DarkVoid.ArtContract.UiScreenCapture.BatchCaptureScreen \
    -uiScreen splash -uiScreenBaseline

# Gate (estatico + capturas):
python tools/art/check_screen.py --screen splash --captures
```

Exit codes de `UiScreenCapture`: `0` PASS / `1` error de captura (contrato, root, camara, fitter,
uniforme, E/S) / `3` estado del editor (play mode, compilando, escena sucia) / `5` excepcion.
`-uiScreenSizes "900x1900,900x1600,900x1950"` pisa `capture.sizes` para una corrida puntual.

En esta sesion el Editor estaba abierto (el batch no puede tomar el lock del proyecto): el
baseline se genero llamando al mismo metodo versionado `UiScreenCapture.Capture("splash", true,
null)` desde el Editor abierto, y las frescas con `Capture("splash", false, null)` y con el menu
`Tools/Art Contract/Screen capture/Capture splash (two states)`. El comando batch queda para CI /
Editor cerrado.

## Estados y tamanos

Escena: `Assets/Scenes/Login.unity` (Canvas opening `438133300` orden 1; Canvas login
`1874291165` orden 0; `CanvasScaler` 900x1900 match 0 -> 1 unidad = 1 px a ancho 900).

| Estado | show | hide | Que se ve |
|---|---|---|---|
| `opening` | `438133300` (Canvas orden 1) | `1874291165` (Canvas orden 0) | Fondo full-bleed + placa/wordmark; sin boton |
| `login` | `1874291165` (Canvas orden 0) | `438133300` (Canvas orden 1) | Fondo full-bleed + placa/wordmark + pill "Login" |

| Tamano | Rol | Archivos |
|---|---|---|
| `900x1900` | authoring (`frame.authoring`) | `opening_900x1900.png`, `login_900x1900.png` |
| `900x1600` | safe core (9:16) | `opening_900x1600.png`, `login_900x1600.png` |
| `900x1950` | pantalla 9:19.5 | `opening_900x1950.png`, `login_900x1950.png` |

La captura es en **edit mode** (el editor no bombea frames): el `Image` del Logo esta en alpha 1
y el label TMP del boton esta activo; el timeline `loginOpening` solo anima en play mode. Por eso
`opening` es el estado final del opening (plato + wordmark visibles, boton ausente porque vive en
el Canvas login apagado), no un frame intermedio del fade.

## Que muestran los baselines (inspeccion visual)

- Fondo edge-to-edge en los 6 PNG, sin barras ni costuras: alfa 255 en el 100% de los pixeles
  (fondo opaco 1080x1920 en cover fit, AspectRatioFitter EnvelopeParent 0.5625).
- Placa oscura 840x600 + borde teal + blob naranja en el slot de wordmark, centrada en los tres
  altos y dentro del safe core 900x1600 (en 900x1600 entra con 30 px de margen por lado).
- Pill naranja glossy 300x110 centrada en `y = -488` con label blanco bold 40 "Login" solo en
  `login`; en `opening` esa zona es el fondo plum (50, 18, 55).
- `opening` vs `login` (mismo tamano) difieren **solo** en el rect del boton:
  `900x1900` bbox x 300..599, y 1383..1488; `900x1600` y 1233..1338; `900x1950` y 1408..1513
  (px con |delta| > 16: 29 414 en cada tamano). Sin salto de fondo/placa entre estados.
- Sin personaje, sin texto inventado (el wordmark es el blob naranja aprobado).

## Tolerancias de diff

Contra el baseline, mismo estado y tamano (`capture.diff` del contrato):

| Parametro | Valor | Significado |
|---|---|---|
| `pixel_tolerance` | 16 | pixel malo = max |delta| por canal (R, G, B, **A**) > 16 (0..255) |
| `bad_ratio_max` | 0.005 | fraccion maxima de pixeles malos (0.5%) |
| `mean_abs_max` | 2.0 | media absoluta maxima del diff sobre 4 canales (0..255) |

Mediciones de referencia:

- Frescas vs baseline en la misma sesion/maquina: 0 pixeles malos, mean abs 0.000 (bytes
  identicos en esta corrida; el gate igual compara con tolerancia, no con hashes).
- **Sin hashes de captura (DRL-4)**: ningun archivo ni gate guarda sha256 de una captura; la
  evidencia es px + tolerancia + probes. Un blanco puro del diff no es una captura valida
  (`CAPTURE-UNIFORM`).
- Estado cambiado (swap opening <-> login): bad ratio 0.0172 (1900), 0.0204 (1600), 0.0168
  (1950) > 0.005 -> `CAPTURE-DIFF`; mean abs 1.390 / 1.643 / 1.355 (< 2.0, no alcanza solo).
  Los probes tambien caen a 0.000 -> `CAPTURE-PROBE`. El swap falla por los dos lados.

## Probes (`capture.probes` del contrato)

`rect` = `[x, y, w, h]` en unidades de canvas 900x1900 centrado (centro 0,0, y hacia arriba);
mapeo a pixel del PNG de alto H: `left = 450 + x - w/2`, `top = H/2 - y - h/2`,
`right = left + w`, `bottom = top + h`. `state: both` se evalua en cada estado. Un probe falla
`CAPTURE-PROBE` si la fraccion de pixeles dentro de los 3 rangos RGB es menor que `min_fraction`.

| Probe | Estado | rect (canvas) | px en 1900 / 1600 / 1950 | rgb (min..max por canal) | min_fraction | Medido donde aplica | Medido en el estado contrario |
|---|---|---|---|---|---|---|---|
| Pill naranja del boton (franja a la derecha del label) | `login` | `[95, -488, 40, 24]` | (525,1426..565,1450) / (525,1276..565,1300) / (525,1451..565,1475) | R 200..255, G 80..190, B 0..90 | 0.90 | **1.000** (login, 3 alturas; RGB 232..242 / 113..128 / 12..23) | **0.000** (opening: 50,18,55) |
| Fondo plum donde iria el boton | `opening` | `[95, -488, 40, 24]` | igual al anterior | R 25..110, G 5..80, B 25..120 | 0.90 | **1.000** (opening, 3 alturas; RGB 49..51 / 17..19 / 54..56) | **0.000** (login: pill naranja) |
| Placa oscura | `both` | `[-280, -140, 50, 50]` | (145,1065..195,1115) / (145,915..195,965) / (145,1090..195,1140) | R 15..85, G 10..70, B 20..100 | 0.90 | **1.000** en opening y login (RGB 28..32 / 15..18 / 20..26) | n/a |
| Wordmark naranja | `both` | `[0, 10, 120, 50]` | (390,915..510,965) / (390,765..510,815) / (390,940..510,990) | R 190..255, G 90..190, B 0..90 | 0.90 | **1.000** en opening y login (RGB 238..244 / 119..133 / 14..27) | n/a |

Los rangos tienen margen sobre lo medido (p. ej. pill 232..242 medido dentro de 200..255) y
separan estados: un probe de estado da 1.000 en su estado y 0.000 en el otro. Si cambia el arte o
el layout, re-medir y re-tunear rangos/rects en el contrato (mismos `why` y semantica).

## Que verifica el gate (`check_screen.py --captures`)

Por estado x tamano (6 pares): `CAPTURE-MISSING` (falta fresco o baseline), `CAPTURE-DECODE`,
`CAPTURE-SIZE` (fresco o baseline no mide WxH), `CAPTURE-UNIFORM`, `CAPTURE-DIFF` (bad ratio o
mean abs fuera de tolerancia), `CAPTURE-PROBE` (fraccion < `min_fraction`, o rect fuera de la
imagen). Exit 0 PASS / 1 hallazgos / 2 contrato ilegible. `--fresh DIR` / `--baseline DIR` pisan
los directorios del contrato (requieren `--captures`).

## Negativos (solo `Temp/`; ningun PNG versionado se toca)

En `tools/art/selftest_screen_kit.py` (sandbox `Temp/screen-kit-selftest/`):

- `check-captures-clean`: 2 estados x 2 tamanos sinteticos -> PASS; regenerar las frescas
  identicas y volver a correr -> PASS.
- `check-captures-swap`: invertir opening/login -> exit 1 con `CAPTURE-PROBE`.
- `check-captures-diff`: bloque cambiado fuera de los probes -> exit 1 con `CAPTURE-DIFF`
  (mean abs) y sin `CAPTURE-PROBE`.
- `check-captures-missing`: borrar un tamano -> exit 1 `CAPTURE-MISSING <estado> <tamano>`.
- `check-captures-baseline-size`: baseline de 600x1200 -> exit 1 `CAPTURE-SIZE ... baseline`.
- `check-captures-uniform`: PNG de un color -> exit 1 `CAPTURE-UNIFORM` (+ `CAPTURE-PROBE`).
- `check-captures-override`: `--fresh DIR` / `--baseline DIR` se respetan.

Comprobados ademas sobre los baselines reales (copias en `Temp/opencode/neg/`):

- swap opening <-> login (6 PNG) -> 12 hallazgos (6 `CAPTURE-DIFF` + 6 `CAPTURE-PROBE`), exit 1.
- borrar `login_900x1600.png` -> 1 hallazgo `CAPTURE-MISSING login 900x1600`, exit 1.
- baseline `opening_900x1900.png` de 600x1200 -> 1 hallazgo `CAPTURE-SIZE opening 900x1900 ...
  baseline ... actual 600x1200`, exit 1.

## Re-baseline

```bash
Unity.exe -batchmode -quit -executeMethod DarkVoid.ArtContract.UiScreenCapture.BatchCaptureScreen \
    -uiScreen splash -uiScreenBaseline
python tools/art/check_screen.py --screen splash --captures   # exit 0
git add Docs/art/verify/splash/capture && git commit -m "docs(art): refresh splash capture baselines"
```

Re-baseline solo cuando un cambio **legitimo** de contrato/escena/arte cambia la imagen esperada
(y en el mismo PR se actualizan probes/README si hace falta). Si el diff falla sin cambio de
codigo, primero mirar la captura fresca: un layout roto no se "arregla" re-baselinando.

## Maquina / version

- Unity **6000.3.10f1** (Unity 6.3 LTS), Windows Editor, DX12, proyecto MatchBall.
- Baselines generados 2026-12-16 desde el Editor abierto sobre `Assets/Scenes/Login.unity`
  (working file sha `a3023e52…`, commit `12a5fe7`); PNG RGBA8 900xW.
- Los pixeles de UI renderizada pueden variar levemente entre GPU/driver/version de Unity: por
  eso el gate usa tolerancia (0.5% pixeles malos, mean abs <= 2.0) + probes, no hashes. Si otra
  maquina da drift sistematico, re-baselinar ahi y anotar la maquina en este README.

## Limites declarados

- La captura es edit-mode: no prueba el fade del timeline ni el play mode (clicks, `Configure()`,
  musica). Eso vive en el checklist de play mode del change (apply-progress/verify).
- El diff por tolerancia deja pasar cambios localizados chicos (< 0.5% de pixeles con |delta| >
  16 y mean abs <= 2.0): los probes cubren las regiones semanticas (boton/fondo donde iria,
  placa, wordmark); un cambio de arte fuera de esas regiones se juzga en review de la captura.
- Los probes asumen ancho de canvas 900 (`CanvasScaler` 900x1900 match 0); si el contrato cambia
  el frame de authoring, hay que re-mapear rects.
