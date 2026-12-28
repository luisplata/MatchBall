# Splash — gate de captura de un estado (opening)

Change: **Splash production pilot + Screen Kit v1** (tarea 4.x / PR 4); recortado a opening-only
por el change **Login** (P2, tarea 3.4: la capa login y su captura `login` pasaron a
`Docs/art/screens/login.md` / `Docs/art/verify/login/README.md`).
Contrato: `Docs/art/screens/splash.md` (bloque `capture`).
Herramienta: `Assets/Editor/ArtContract/UiScreenCapture.cs`.
Gate: `python tools/art/check_screen.py --screen splash --captures`.

Baselines congelados: `Docs/art/verify/splash/capture/<estado>_<W>x<H>.png` (3 PNG, solo
`opening_*`). Capturas frescas: `Temp/screen-captures/splash/` (ignorado por git).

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
   activo (si el rect no cumple `m.AspectRatio` +-0.01, lo re-habilita en memoria para forzar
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
#   (el label del menu no cambio; el contrato hoy declara solo el estado opening)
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

El baseline original se genero en esta sesion con el Editor abierto llamando al mismo metodo
versionado `UiScreenCapture.Capture("splash", true, null)` y frescas con
`Capture("splash", false, null)`. El comando batch queda para CI / Editor cerrado.

## Estados y tamanos

Escena: `Assets/Scenes/Login.unity` (Canvas opening `438133300` orden 1; Canvas login
`1874291165` orden 0, oculto en la captura; `CanvasScaler` 900x1900 match 0 -> 1 unidad = 1 px a
ancho 900).

| Estado | show | hide | Que se ve |
|---|---|---|---|
| `opening` | `438133300` (Canvas orden 1) | `1874291165` (Canvas login, orden 0) | Fondo full-bleed + placa/wordmark; sin boton |

La capa login de `Login.unity` (fondo login, placa/wordmark de login, boton "Login" 508x152,
dots, terms) pertenece al contrato `Docs/art/screens/login.md` y se captura en su propio estado
`login` (`Docs/art/verify/login/README.md`); el contrato Splash ya no declara esa capa ni la
pieza retirada `ui_splash_btn_login_01`.

| Tamano | Rol | Archivos |
|---|---|---|
| `900x1900` | authoring (`frame.authoring`) | `opening_900x1900.png` |
| `900x1600` | safe core (9:16) | `opening_900x1600.png` |
| `900x1950` | pantalla 9:19.5 | `opening_900x1950.png` |

La captura es en **edit mode** (el editor no bombea frames): el `Image` del Logo esta en alpha 1;
el timeline `loginOpening` solo anima en play mode. Por eso `opening` es el estado final del
opening (placa + wordmark visibles, sin boton porque el boton vive en el Canvas login apagado), no
un frame intermedio del fade.

## Que muestran los baselines (inspeccion visual)

- Fondo edge-to-edge en los 3 PNG, sin barras ni costuras: alfa 255 en el 100% de los pixeles
  (fondo opaco 1080x1920 en cover fit, AspectRatioFitter EnvelopeParent 0.5625).
- Placa oscura 840x600 + borde teal + blob naranja en el slot de wordmark, centrada en los tres
  altos y dentro del safe core 900x1600 (en 900x1600 entra con 30 px de margen por lado).
- Sin boton, sin pill, sin label TMP: en la zona `y = -488` se ve el fondo plum (50, 18, 55).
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

## Probes (`capture.probes` del contrato)

`rect` = `[x, y, w, h]` en unidades de canvas 900x1900 centrado (centro 0,0, y hacia arriba);
mapeo a pixel del PNG de alto H: `left = 450 + x - w/2`, `top = H/2 - y - h/2`,
`right = left + w`, `bottom = top + h`. Los 3 probes son `state: "opening"`. Un probe falla
`CAPTURE-PROBE` si la fraccion de pixeles dentro de los 3 rangos RGB es menor que `min_fraction`.

| Probe | Estado | rect (canvas) | px en 1900 / 1600 / 1950 | rgb (min..max por canal) | min_fraction | Medido |
|---|---|---|---|---|---|---|
| Placa oscura | `opening` | `[-280, -140, 50, 50]` | (145,1065..195,1115) / (145,915..195,965) / (145,1090..195,1140) | R 15..85, G 10..70, B 20..100 | 0.90 | **1.000** (RGB 28..32 / 15..18 / 20..26) |
| Wordmark naranja | `opening` | `[0, 10, 120, 50]` | (390,915..510,965) / (390,765..510,815) / (390,940..510,990) | R 190..255, G 90..190, B 0..90 | 0.90 | **1.000** (RGB 238..244 / 119..133 / 14..27) |
| Fondo plum donde iria el boton | `opening` | `[95, -488, 40, 24]` | (525,1426..565,1450) / (525,1276..565,1300) / (525,1451..565,1475) | R 25..110, G 5..80, B 25..120 | 0.90 | **1.000** (RGB 49..51 / 17..19 / 54..56) |

Los rangos tienen margen sobre lo medido (p. ej. fondo 49..51 medido dentro de 25..110). Si
cambia el arte o el layout, re-medir y re-tunear rangos/rects en el contrato (mismos `why` y
semantica).

## Que verifica el gate (`check_screen.py --captures`)

Por estado x tamano (3 pares): `CAPTURE-MISSING` (falta fresco o baseline), `CAPTURE-DECODE`,
`CAPTURE-SIZE` (fresco o baseline no mide WxH), `CAPTURE-UNIFORM`, `CAPTURE-DIFF` (bad ratio o
mean abs fuera de tolerancia), `CAPTURE-PROBE` (fraccion < `min_fraction`, o rect fuera de la
imagen). Exit 0 PASS / 1 hallazgos / 2 contrato ilegible. `--fresh DIR` / `--baseline DIR` pisan
los directorios del contrato (requieren `--captures`).

## Negativos (solo `Temp/`; ningun PNG versionado se toca)

En `tools/art/selftest_screen_kit.py` (sandbox `Temp/screen-kit-selftest/`, contrato sintetico
demo con 2 estados): `check-captures-clean`, `check-captures-swap`, `check-captures-diff`,
`check-captures-missing`, `check-captures-baseline-size`, `check-captures-uniform`,
`check-captures-override`.

Comprobados ademas sobre los baselines reales (copias en `Temp/opencode/neg/`):

- baseline `opening_900x1900.png` de 600x1200 -> 1 hallazgo `CAPTURE-SIZE opening 900x1900 ...
  baseline ... actual 600x1200`, exit 1.
- faltante: borrar `opening_900x1600.png` (baseline o fresco) -> `CAPTURE-MISSING opening 900x1600`,
  exit 1.
- probe tampered / pixel fuera de rango en la region del probe -> `CAPTURE-PROBE`, exit 1
  (cubierto por `check-captures-diff` y `check-captures-swap` del sandbox).

Los negativos viejos de "swap opening <-> login" y "borrar `login_900x1600.png`" se retiraron con
el estado `login` (esos PNG ya no existen en `Docs/art/verify/splash/capture/`). Si aparecen
archivos sobrantes en `Temp/screen-captures/splash/` (p. ej. `login_*.png` de corridas previas),
se borran a mano: el gate solo consume `<estado>_<W>x<H>.png` declarados por el contrato.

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
- Baselines `opening_*` generados 2026-12-16 desde el Editor abierto sobre
  `Assets/Scenes/Login.unity` (working file sha `a3023e52…`, commit `12a5fe7`); PNG RGBA8 900xW.
  No se tocaron en el trim a opening-only (2026-12-17): la capa opening no cambio.
- Los pixeles de UI renderizada pueden variar levemente entre GPU/driver/version de Unity: por
  eso el gate usa tolerancia (0.5% pixeles malos, mean abs <= 2.0) + probes, no hashes. Si otra
  maquina da drift sistematico, re-baselinar ahi y anotar la maquina en este README.

## Limites declarados

- La captura es edit-mode: no prueba el fade del timeline ni el play mode (clicks, `Configure()`,
  musica). Eso vive en el checklist de play mode del change (apply-progress/verify).
- El diff por tolerancia deja pasar cambios localizados chicos (< 0.5% de pixeles con |delta| >
  16 y mean abs <= 2.0): los probes cubren las regiones semanticas (placa, wordmark, fondo donde
  iria el boton); un cambio de arte fuera de esas regiones se juzga en review de la captura.
- Los probes asumen ancho de canvas 900 (`CanvasScaler` 900x1900 match 0); si el contrato cambia
  el frame de authoring, hay que re-mapear rects.

### Actualizacion 2026-12-28 (logo del cliente MB)

`ui_splash_title_01` es el logo del cliente (`logo_cliente_mb_recorte.png` en rect [20,82,800,436]
del canvas 840x600). Baselines `opening_900x{1900,1600,1950}.png` regeneradas con
`UiScreenCapture.Capture("splash", true, null)` (Editor abierto, exit 0); frescas byte-identicas;
gate PASS. Probes 2 y 3 retuneados: relleno blanco `[-129,-85,24,10]` (medido 253,253,253; 1.000)
y splash naranja `[280,98,24,16]` (medido 252,123,23; 1.000); probe 1 sin cambios (1.000).
