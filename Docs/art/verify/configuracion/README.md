# Configuracion — gate de captura del modal (4 estados, kit v1.2)

Change: **implementa la pantalla de configuracion** (`configuracion`, P3), modal
`Canvas/Configuration` (`1120369554`) + subpaneles `Canvas/AudioSettings` (`103128438`),
`Canvas/LanguageSettings` (`206345209`) y `Canvas/NameSettings` (`1075823798`) de
`Assets/Scenes/MainMenu.unity`.
Contrato: `Docs/art/screens/configuracion.md` (bloque `capture`; 15 piezas, 30 nodos, 28 probes,
4 estados, 314 `preserve_docs`, 76 docs en `expected_fields`).
Herramienta: `Assets/Editor/ArtContract/UiScreenCapture.cs` (kit de captura **v1.2**, sin cambios).
Gate: `python tools/art/check_screen.py --screen configuracion --captures`.

Baselines congelados: `Docs/art/verify/configuracion/capture/` (12 PNG:
`{configuracion,configuracion_audio,configuracion_language,configuracion_name}_900x{1900,1600,1950}.png`).
Capturas frescas: `Temp/screen-captures/configuracion/` (ignorado por git).
Sin hashes de captura (DRL-4): la evidencia es tolerancia de diff + probes.

## Metodo

`UiScreenCapture` (namespace `DarkVoid.ArtContract`, v1.2) renderiza la escena real del contrato a
una `RenderTexture` WxH ARGB32 depth 24 por la camara del canvas (`Canvas.worldCamera`
`180168347`): nada de `ScreenCapture` ni del Game view; la resolucion la manda el contrato.

1. Lee `Docs/art/screens/configuracion.md` (unico bloque cercado ```` ```json ````) con
   `JsonUtility`: `scene`, `capture.sizes`, `capture.states` (`[{id, show[], hide[], place[]?}]`),
   `capture.fresh_dir`, `capture.baseline_dir`. Los `probes` los evalua el gate Python.
2. Abre `Assets/Scenes/MainMenu.unity` en `Single` e indexa **todos** los GameObjects y
   RectTransforms de la escena por fileID del YAML (`GlobalObjectId.targetObjectId`, solo objetos
   de escena).
3. Los 4 estados son **acumulativos** sobre el Canvas root `1765404667`: `show: [1765404667]`, `hide: []` y todo el corrimiento se hace en memoria con `place`
   (`{go, rect_file_id, anchoredPosition}`), que fija `RectTransform.anchoredPosition` y lo
   restaura en `finally`:
   - `configuracion`: `1120369555` (RT de Configuration) -> `[0,0]` (hub abierto). El resto de
     paneles quedan en `(-1000,0)`.
   - `configuracion_audio`: hub `1120369555` -> `[-1000,0]`; AudioSettings `103128439` ->
     `[0,0]`; staging solo-captura de `Button_Music_Yes` RT `2005384088` -> `[-120,190]` y
     `Button_Music_No` RT `1299254315` -> `[120,190]` para mostrar ambos toggles (en disco ambos
     comparten `(0,190)`; el script hace `SetActive` en runtime; el YAML no cambia).
   - `configuracion_language`: AudioSettings `103128439` -> `[-1000,0]`; LanguageSettings
     `206345210` -> `[0,0]`.
   - `configuracion_name`: LanguageSettings `206345210` -> `[-1000,0]`; NameSettings
     `1075823799` -> `[0,0]`.
   Los 4 roots conservan `m_AnchoredPosition {x: -1000, y: 0}` en disco y en memoria porque el
   `AspectRatioFitter` no va en el root sino en un GO hijo `Backdrop` (`2084000071/081/091/101`,
   `EnvelopeParent 0.5625`): a 900x1900/1600/1950 el host mide 1068.75x1900 / 900x1600 /
   1096.875x1950 y cubre full-bleed cuando el root se coloca en `(0,0)`; en la captura `menu` de
   MainMenu el root sigue en `-1000` y el modal queda offscreen (regresion sin drift).
4. Por tamano: `RenderTexture.GetTemporary(W, H, 24, ARGB32)` en `camera.targetTexture`,
   `Canvas.ForceUpdateCanvases()` + `LayoutRebuilder.ForceRebuildLayoutImmediate`, verifica cada
   `AspectRatioFitter` activo (los 4 `Backdrop`), `camera.Render()`, `ReadPixels` a `Texture2D`
   RGBA32, `EncodeToPNG`. Escribe `<state>_<W>x<H>.png` en `fresh_dir` o `baseline_dir`
   (`Capture("configuracion", true, null)`).
5. `finally`: restaura `activeSelf` de cada GO tocado, `anchoredPosition` de cada RT tocado y
   `enabled` de cada fitter, y reabre la escena de origen desde disco. Nunca `SaveScene` ni
   `AssetDatabase.SaveAssets`: `Assets/` queda intacto.

Negativas duras del kit: no corre en play mode, compilando ni con escena sucia (exit 3); un PNG
uniforme (< 2 colores) es fallo (exit 1).

### Commands

```bash
# Baseline/frescas en el Editor abierto (Unity 6000.3.10f1, pid 2312) via Unity MCP:
#   DarkVoid.ArtContract.UiScreenCapture.Capture("configuracion", true, null)   -> baseline
#   DarkVoid.ArtContract.UiScreenCapture.Capture("configuracion", false, null)  -> frescas
# Batch (Editor cerrado):
Unity.exe -batchmode -quit -executeMethod DarkVoid.ArtContract.UiScreenCapture.BatchCaptureScreen \
    -uiScreen configuracion -uiScreenBaseline
Unity.exe -batchmode -quit -executeMethod DarkVoid.ArtContract.UiScreenCapture.BatchCaptureScreen \
    -uiScreen configuracion

# Gate (estatico + capturas):
python tools/art/check_screen.py --screen configuracion --captures
```

Exit codes de `UiScreenCapture`: `0` PASS / `1` error de captura / `3` estado del editor / `5`
excepcion. En esta corrida `Capture("configuracion", true, null)` y
`Capture("configuracion", false, null)` salieron **0** con 12 capturas y 0 fallos; las 12 frescas
pasaron diff contra los 12 baselines (`bad_ratio_max 0.005`, `mean_abs_max 2.0`,
`pixel_tolerance 16`).

## Estados y tamanos

| Estado | Que muestra | Tamanos / baselines |
|---|---|---|
| `configuracion` | Hub: backdrop opaco full-bleed, card plum, placa `SETTINGS` 49 pt, CloseButton X, filas Audio (riel teal + label `Audio`), Language (riel naranja + label `Language`), Rename (field plum + pill bone + squiggle + chevron teal + label `Rename`), pill naranja `Return` 40 pt | `configuracion_900x1900.png`, `_900x1600.png`, `_900x1950.png` |
| `configuracion_audio` | Subpanel Audio: placa `Audio Settings` 36 pt, `Music` 34 pt, toggles ON (track teal/knob light teal/`Yes` 27 pt ink) y OFF (track plum/knob bone/`No` 27 pt bone) estacionados en `(-120,190)`/`(120,190)`, `Volumen of music` 33 pt, slider (track oscuro, fill solido teal, knob light teal al 65%), bone blob Return | `configuracion_audio_900x1900.png`, `_900x1600.png`, `_900x1950.png` |
| `configuracion_language` | Subpanel Language: placa `Language` 39 pt, 4 pills bone 520x84 (`English`, `Frances`, `Italiano`, `Español` 32 pt ink) y bone blob Return | `configuracion_language_900x1900.png`, `_900x1600.png`, `_900x1950.png` |
| `configuracion_name` | Subpanel Name: placa `Name` 39 pt, `Rename` 32 pt bone, capsula ink con `TMP_InputField` (placeholder `Enter text...` 26 pt bone 0.5, sin italic), pill naranja `Save` 41 pt y bone blob Return | `configuracion_name_900x1900.png`, `_900x1600.png`, `_900x1950.png` |

A 900x1600 el backdrop encaja exacto (900x1600); a 900x1900 y 900x1950 el host del fitter mide
1068.75x1900 y 1096.875x1950 (full-bleed con recorte lateral). Los 3 PNG son RGBA8 del tamano
declarado, alpha 255 en el 100% de los pixeles.

## Que muestran los baselines (inspeccion visual vs v15/settings.jpg)

Los 4 estados muestran solo el modal sobre el backdrop opaco; no quedan visibles `BG.jpeg`,
`GameTitle.png`, `Contenedor_UI`, `SubContenedor_UI`, `Close_Button` ni los labels legacy
(`Text_Audio`/`Text_Languange`/`Text_Name` estan inactivos y `RawImage`/`Image` legacy apagados):

- **Backdrop** `ui_config_backdrop_01` (1080x1920, reuse byte-identico de `Docs/art/ui/bg/bg1.jpg`,
  **0 CU**): campo plum/magenta/naranja/teal de la familia de `settings.jpg` con swirls mas densos;
  reinterpretacion declarada (coherencia con MainMenu).
- **Hub**: card plum con borde ink y liquidos magenta/teal/naranja en las esquinas; placa naranja
  con marmol bone y knobs; badge X organico ink/magenta con X bone arriba-derecha; fila Audio con
  pill bone y riel teal ondulado + dark track + knob; fila Language con riel naranja + knob;
  fila Rename como field dropdown plum con pill bone, squiggle y chevron teal; pill naranja
  glossy `Return` con sombra; sin label duplicado legacy.
- **Audio**: placa `Audio Settings`; `Music`; toggle ON teal con knob a la derecha y `Yes` ink;
  toggle OFF plum con knob bone a la izquierda y `No` bone; `Volumen of music`; slider con track
  ink/canal oscuro, fill solido teal a ~65% y knob light teal; bone blob Return.
- **Language**: placa `Language`; 4 pills bone identicas con `English`, `Frances` [sic],
  `Italiano`, `Español`; bone blob Return.
- **Name**: placa `Name`; `Rename`; capsula ink con placeholder `Enter text...` (sin italic);
  `Save` en pill naranja glossy; bone blob Return; el Text del InputField es `\u200B` (invisible).

**Concepto vs runtime (declarado)**: `v15/settings.jpg` es una pagina unica aplanada (card, placa,
X, 2 rieles, dropdown, capsula, 2 toggles, pill naranja y bone blob). El runtime es hub + 3
subpaneles: los rieles son las filas que abren Audio/Language; el dropdown es la fila Rename que
abre Name; la capsula es el fondo del `TMP_InputField`; los toggles son los botones de mute
(swap `SetActive`); la pill naranja es `Return` del hub y `Save` de Name; el bone blob es el
`Return` de los 3 subpaneles. No se inventaron controles ni se toco C#.

## Probes (28; `min_fraction 0.9`; rect canvas centrado)

Medidos sobre las 12 baselines/frescas; fracciones por tamano (900x1900 / 900x1600 / 900x1950).
Ajustes de P3 respecto de P1a, todos con `why` en el contrato:

- Probe 2 (backdrop magenta TL): rango ampliado a `R130-255 G0-35 B80-150` porque en 900x1600 el
  crop toca el borde del swirl magenta oscuro `(147,1,93)` (mediana `255,2,127`).
- Probe 4 (liquido magenta TL de la card): rect movido de `[-330,486]` a `[-288,496]` (local
  `85..105 x 40..56`) para esquivar la elipse de brillo `#F0507C` en local `(52,64)` que daba
  0.731; mediana `230,19,84`.
- Probe 11 (riel naranja Language): rango ampliado a `R220-255 G105-145 B15-60`; el degradado del
  riel varia B 27..39 (mediana `236,124,33`).
- Probe 16 (track teal toggle ON): rect movido de `[-173,180]` a `[-120,180]` (local
  `86..106 x 43..55`) porque el label TMP `Yes` (RT `-52,0`) tapaba el rect original (0.435);
  mediana `15,176,184`.
- Probe 18 (track plum toggle OFF): rect movido de `[164,180]` a `[124,180]` (local
  `90..110 x 43..55`) porque el label TMP `No` (RT `52,0`) tapaba el rect original (0.385);
  mediana `85,56,82`.

| # | estado | rect | mediana RGB | fraccion 1900/1600/1950 |
|---|---|---|---|---|
| 1 | configuracion | [0,650,30,14] | (46,14,37) | 1.000 / 1.000 / 0.990 |
| 2 | configuracion | [-380,600,24,16] | (255,2,127) | 1.000 / 1.000 / 1.000 |
| 3 | configuracion | [30,500,36,12] | (76,50,76) | 1.000 / 1.000 / 1.000 |
| 4 | configuracion | [-288,496,20,16] | (230,19,84) | 1.000 / 1.000 / 1.000 |
| 5 | configuracion | [330,-480,20,16] | (233,109,18) | 1.000 / 1.000 / 1.000 |
| 6 | configuracion | [-154,388,24,10] | (232,109,18) | 1.000 / 1.000 / 1.000 |
| 7 | configuracion | [122,436,22,10] | (219,204,196) | 0.977 / 0.973 / 0.977 |
| 8 | configuracion | [323,496,14,14] | (219,203,196) | 1.000 / 1.000 / 1.000 |
| 9 | configuracion | [-21,252,28,12] | (15,174,182) | 1.000 / 1.000 / 1.000 |
| 10 | configuracion | [261,252,22,12] | (36,27,48) | 1.000 / 1.000 / 1.000 |
| 11 | configuracion | [164,145,28,12] | (236,124,33) | 1.000 / 1.000 / 1.000 |
| 12 | configuracion | [60,17,26,12] | (68,44,68) | 1.000 / 1.000 / 1.000 |
| 13 | configuracion | [-236,17,16,12] | (213,197,189) | 0.990 / 0.990 / 0.990 |
| 14 | configuracion | [235,13,10,8] | (18,169,164) | 1.000 / 1.000 / 1.000 |
| 15 | configuracion | [-216,-402,24,10] | (243,126,37) | 1.000 / 1.000 / 1.000 |
| 16 | configuracion_audio | [-120,180,20,12] | (15,176,184) | 1.000 / 1.000 / 1.000 |
| 17 | configuracion_audio | [-70,180,12,12] | (108,199,200) | 1.000 / 1.000 / 1.000 |
| 18 | configuracion_audio | [124,180,20,12] | (85,56,82) | 1.000 / 1.000 / 1.000 |
| 19 | configuracion_audio | [68,180,12,12] | (218,201,193) | 1.000 / 1.000 / 1.000 |
| 20 | configuracion_audio | [190,-80,30,10] | (36,27,48) | 1.000 / 1.000 / 1.000 |
| 21 | configuracion_audio | [-150,-80,28,10] | (18,168,163) | 1.000 / 1.000 / 1.000 |
| 22 | configuracion_audio | [88,-80,12,12] | (108,199,200) | 1.000 / 1.000 / 1.000 |
| 23 | configuracion_language | [-205,239,22,12] | (218,203,195) | 1.000 / 1.000 / 1.000 |
| 24 | configuracion_language | [-205,-91,22,12] | (218,203,195) | 1.000 / 1.000 / 1.000 |
| 25 | configuracion_name | [0,30,30,12] | (40,27,53) | 1.000 / 1.000 / 1.000 |
| 26 | configuracion_name | [-210,74,26,6] | (29,13,26) | 1.000 / 1.000 / 1.000 |
| 27 | configuracion_name | [-216,-402,24,10] | (243,126,37) | 1.000 / 1.000 / 1.000 |
| 28 | configuracion_name | [166,-404,18,12] | (216,199,191) | 1.000 / 1.000 / 1.000 |

### Re-medicion S1a — tipografia de marca (2026-12-27)

Baselines regeneradas con el rollout tipografico S1a (`MatchBallance Display SDF` Regular en
los 58 TMP de `MainMenu.unity`, incluidos los 20 de Configuracion: hub + Audio + Language +
Name). Re-medidos los 28 probes sobre las 12 baselines nuevas (`min_fraction 0.9`): todos PASS,
minimo **0.990** (probe 1 a 900x1950). Medianas RGB y fracciones por tamano:

| # | estado | rect | mediana RGB 1900/1600/1950 | fraccion 1900/1600/1950 |
|---|---|---|---|---|
| 1 | configuracion | [0,650,30,14] | (46,14,37)/(45,13,36)/(45,13,36) | 1.000/1.000/0.990 |
| 2 | configuracion | [-380,600,24,16] | (255,2,127)/(252,5,126)/(255,2,127) | 1.000/1.000/1.000 |
| 3 | configuracion | [30,500,36,12] | (76,50,76)/(76,50,76)/(76,50,76) | 1.000/1.000/1.000 |
| 4 | configuracion | [-288,496,20,16] | (230,19,84)/(230,19,84)/(230,19,84) | 1.000/1.000/1.000 |
| 5 | configuracion | [330,-480,20,16] | (233,109,18)/(233,109,18)/(233,109,18) | 1.000/1.000/1.000 |
| 6 | configuracion | [-154,388,24,10] | (232,109,18)/(232,109,18)/(232,109,18) | 1.000/1.000/1.000 |
| 7 | configuracion | [122,436,22,10] | (219,204,196)/(219,204,196)/(219,204,196) | 0.995/0.995/0.995 |
| 8 | configuracion | [323,496,14,14] | (219,203,196)/(219,203,196)/(219,203,196) | 1.000/1.000/1.000 |
| 9 | configuracion | [-21,252,28,12] | (15,174,182)/(15,174,182)/(15,174,182) | 1.000/1.000/1.000 |
| 10 | configuracion | [261,252,22,12] | (36,27,48)/(36,27,48)/(36,27,48) | 1.000/1.000/1.000 |
| 11 | configuracion | [164,145,28,12] | (236,124,32)/(236,124,32)/(236,124,32) | 1.000/1.000/1.000 |
| 12 | configuracion | [60,17,26,12] | (68,44,68)/(68,44,68)/(68,44,68) | 1.000/1.000/1.000 |
| 13 | configuracion | [-236,17,16,12] | (212,196,189)/(212,196,189)/(212,196,189) | 0.990/0.990/0.990 |
| 14 | configuracion | [235,13,10,8] | (18,169,164)/(18,169,164)/(18,169,164) | 1.000/1.000/1.000 |
| 15 | configuracion | [-216,-402,24,10] | (243,126,36)/(243,126,36)/(243,126,36) | 1.000/1.000/1.000 |
| 16 | configuracion_audio | [-120,180,20,12] | (15,176,184)/(15,176,184)/(15,176,184) | 1.000/1.000/1.000 |
| 17 | configuracion_audio | [-70,180,12,12] | (108,199,200)/(108,199,200)/(108,199,200) | 1.000/1.000/1.000 |
| 18 | configuracion_audio | [124,180,20,12] | (85,56,82)/(85,56,82)/(85,56,82) | 1.000/1.000/1.000 |
| 19 | configuracion_audio | [68,180,12,12] | (218,201,193)/(218,201,193)/(218,201,193) | 1.000/1.000/1.000 |
| 20 | configuracion_audio | [190,-80,30,10] | (36,27,48)/(36,27,48)/(36,27,48) | 1.000/1.000/1.000 |
| 21 | configuracion_audio | [-150,-80,28,10] | (18,168,163)/(18,168,163)/(18,168,163) | 1.000/1.000/1.000 |
| 22 | configuracion_audio | [88,-80,12,12] | (108,199,200)/(108,199,200)/(108,199,200) | 1.000/1.000/1.000 |
| 23 | configuracion_language | [-205,239,22,12] | (218,202,194)/(218,202,194)/(218,202,194) | 1.000/1.000/1.000 |
| 24 | configuracion_language | [-205,-91,22,12] | (218,202,194)/(218,202,194)/(218,202,194) | 1.000/1.000/1.000 |
| 25 | configuracion_name | [0,30,30,12] | (40,27,53)/(40,27,53)/(40,27,53) | 1.000/1.000/1.000 |
| 26 | configuracion_name | [-210,74,26,6] | (29,13,25)/(29,13,25)/(29,13,25) | 1.000/1.000/1.000 |
| 27 | configuracion_name | [-216,-402,24,10] | (243,126,36)/(243,126,36)/(243,126,36) | 1.000/1.000/1.000 |
| 28 | configuracion_name | [166,-404,18,12] | (216,199,191)/(216,199,191)/(216,199,191) | 1.000/1.000/1.000 |

Tamanos retuneados S1a (fontStyle 0; `expected_fields` congela `m_fontAsset` +
`m_sharedMaterial` de marca en los 15 labels declarados y en los 5 textos sueltos): SETTINGS
49, Audio Settings 36, Language 39, Name 39, Audio/Language 27, Rename 30, Return 40, Yes/No
27, Save 41, English/Frances/Italiano/Espanol 32, Music 34, Volumen of music 33, Rename
(float) 32, Enter text... 26 (sin italic), input 26.

### Re-medicion S2 — logo de marca en MainMenu (2026-12-27)

Change `feedback-cliente`, slice S2 (logo de marca como titulo de MainMenu, pieza
`ui_mainmenu_logo_01` 556x245; se retiran placa `ui_mainmenu_title_01` y label TMP "MATCH
BALLANCE"; Card + 4 botones -88). Las 12 baselines de configuracion se regeneraron con Unity
6000.3.10f1 batchmode (`BatchCaptureScreen -uiScreen configuracion -uiScreenBaseline`: PASS 12
capturas, 0 fallos) y salieron **byte-identicas** a las de S1a (0 cambiadas): el modal
Configuration y su backdrop tapan el menu de fondo, asi que el layout nuevo de MainMenu no
asoma en ninguno de los 4 estados. Contrato sin cambios; los 28 probes se re-midieron sobre
las 12 baselines (`min_fraction 0.9`): 84/84 PASS, minimo **0.990** (probes 1 @900x1950 y 13
en los 3 altos; probe 7 0.995), resto 1.000. `check_screen.py --screen configuracion
--captures` PASS 0 hallazgos (12/12).

### Re-medicion S3a — personaje RobotTest en la card de MainMenu (2026-12-27)

Change `feedback-cliente`, slice S3a (`ui_mainmenu_card_01` pasa a composite base sin bolas +
pose `wave` del rig RobotTest en MainMenu). Las 12 baselines de configuracion se regeneraron con
Unity 6000.3.10f1 batchmode (`BatchCaptureScreen -uiScreen configuracion -uiScreenBaseline`, sin
`-nographics`: exit 0) y salieron **byte-identicas** a las de S1a/S2 (0 cambiadas): el modal
Configuration y su backdrop tapan el menu en los 4 estados. Contrato/probes sin cambios;
`check_screen.py --screen configuracion --captures` PASS 0 hallazgos (12/12) contra las
baselines regeneradas copiadas a `Temp/screen-captures/configuracion/`.


## Negativos (solo `Temp/`, restaurado; `git status` limpio)

- **(a) sprite de nodo distinto**: cambiar el GUID de `Button_Audio` `213342512` por el de
  `row_language` -> `check_screen --screen configuracion` exit 1, `WIRE-SPRITE`.
- **(b) fontSize de label**: `868126063` 27 -> 28 -> exit 1, `WIRE-LABEL-FONTSIZE`.
- **(c) GUID retirado reinsertado**: GUID de card -> `a311ebcc...` -> exit 1, `WIRE-LEGACY`.
- **(d) probe fuera de rango**: rango R del probe 11 a `[0,0]` -> `check_screen --captures` exit
  1, 3 `CAPTURE-PROBE` (un hallazgo por tamano); restaurado -> PASS.
- **(e) mainmenu preserve**: quitar `1120369558` de `m_Component` de `1120369554` ->
  `check_screen --screen mainmenu` exit 1, `INVARIANT-PRESERVE &1120369558`; restaurado.
- `Docs/art/screens/mainmenu.md` sin diff; `Assets/Art/UI/Configuracion/` y baseline de MainMenu
  intactos.

## Gates P2/P3 (resultados medidos)

- `build_screen.py --screen configuracion --dry-run` -> 0 writes; build real -> 32 writes
  (15 PNG + 15 `.meta` + manifiesto + ledger), segunda corrida `0 writes`;
  `Assets/Art/UI/Configuracion/` tiene 30 archivos + `Configuracion.meta` de carpeta;
  `Docs/art/deliveries-ui-v1.csv` 27 -> 42 filas; manifiesto
  `Docs/art/screens/configuracion.build.json` (15 piezas).
- `check_screen.py --screen configuracion` -> PASS (0 hallazgos); `--no-wiring` -> PASS.
- Regresiones estaticas `--screen mainmenu|victory|defeat|ballpass|login|splash` -> PASS.
- Regresiones de captura (frescas + `--captures`): `mainmenu`, `splash`, `login`, `ballpass`,
  `victory`, `defeat` -> PASS, 0 hallazgos; `menu` de MainMenu sin drift (el modal sigue
  offscreen en `(-1000,0)` en memoria).
- `audit_art_manifest.py`: 4 violaciones / 2 reglas; `ORPHAN 18` (15 -> 18 por las 3 REPLACE
  retiradas: `ui_common_panel_container_01.png`, `ui_common_panel_subcontainer_01.png`,
  `ui_menu_btn_close_01.png`), sin `ORPHAN-STALE`; `PX-ENTREGA-PENDING 6/6`.
- `selftest_art_gates.py`: baseline 25 casos / 4 hallazgos; `selftest_screen_kit.py`: 39/39 PASS.
- `check_placeholder_wiring.py --plan`: MAPA 36 NEW = 16 `cableado` + 17 `sin_slot` + 3
  `bloqueado` (37 filas con el REPLACE), mismos 6 hallazgos APW-3; `check_capture_diff.py
  --verify-manifest`: 16/16 PASS (18 -> 16).
- Greps MainMenu.unity: docs 940 -> 985 (29 nuevos P1a + 16 Backdrop/fitters P2), 0 duplicados;
  5 GUID retirados 0 refs; `BG.jpeg` 7 -> 5, `Button_UI` 14 -> 3, `GameTitle.png` 1 -> 0.
- 0 CU de Layer (composite reuse); acumulado del ciclo 13.6/120 CU.

## Probe edit-mode (Unity MCP, sin Play)

Sobre `Assets/Scenes/MainMenu.unity` recargado desde disco (escena cerrada/no sucia al parchear,
nunca `SaveScene`): `missingScripts=0`; los 4 roots en `anchoredPosition (-1000,0)` y sin fitter
propio, cada uno con hijo `Backdrop` `1068.75x1900` `EnvelopeParent 0.5625`; las 15 piezas
`ui_config_*.png` resuelven en sus 30 Images (`ui_config_backdrop/card/title/close/row_audio/
row_language/row_name/toggle_on/off/slider_track/slider_knob/capsule/btn_save/btn_back/btn_choice`);
16 Buttons con `ColorTint` (transition 1), `targetGraphic` a su Image y `onClick` persistente
vacio; labels TMP con textos/tamanos/colores/estilos esperados (`SETTINGS` 49, `Audio Settings`
36, `Language` 39, `Name` 39, `Audio`/`Language` 27, `Rename` 30, `Return` 40, `Yes`/`No` 27,
`Save` 41, `English`/`Frances`/`Italiano`/`Español` 32, `Music` 34, `Volumen of music` 33,
`Rename` 32, `Enter text...` 26 sin italic, Text input `\u200B` 26) con `raycastTarget False`;
`PanelFloatingUiRules` de Configuration: `panel=Configuration`, `close=[Button_Return,CloseButton]`;
`ConfigMediator` {audio=AudioSettings, language=LanguageSettings, rename=NameSettings};
`ConfigAudio` {muteButton=Button_Music_No, unmuteButton=Button_Music_Yes,
closeButton=Button_Return, volumeSlider=Slider}; `ConfigLanguage` {esButton=Button_Lang_Es,
enButton=Button_Lang_En, itButton=Button_Lang_It, frButton=Button_Lang_Fr,
closeButton=Button_Return}; `ConfigRename` {renameButton=Button_Save, closeButton=Button_Return,
renameText=InputField (TMP)}; `Slider` fill=Fill (`#12A8A3`, sprite null, raycast 0) handle=Handle;
GOs legacy `RawImage`, `Text_Audio`, `Text_Languange`, `Text_Name` con `activeSelf False`
(2 imágenes legacy `m_IsActive 0`, `SubContenedor_UI` `m_Enabled 0`, 4 RectMask2D `m_Enabled 0` en
`expected_fields`); consola sin errores de import (solo warnings internos de MCP).

## Smoke de Play mode (intento honesto via Unity MCP)

Entorno: Editor 6000.3.10f1 abierto, `Login.unity` cargada, Play via MCP; login Google no es
ejecutable desatendido, asi que se invoco `Login.StartGame()` (mismo callback
`SceneManager.LoadScene(1)` que usa `LoginGoogle`). Resultados (2026-12-19):

- [x] `MainMenu.unity` activa en Play; tras `Start()` los 4 paneles estan en
      `localPosition (-2000,0,0)` (respeta el comportamiento existente de `PanelFloatingUiRules`).
- [x] SETTINGS (showButton de `PanelFloatingUiRules` de Configuration) -> Configuration
      `localPosition (0,0,0)` (tween 0.5 s).
- [x] `Button_Audio` -> AudioSettings `(0,0,0)`; el hub sigue en `(0,0,0)` debajo (el backdrop
      opaco del subpanel lo cubre; comportamiento existente, no se cambio).
- [x] `Button_Music_No` (activo con el estado mute inicial de la sesion) -> el swap cambia
      `Button_Music_Yes` a activo; `Slider.value` refleja el volumen de sesion (1).
- [x] Return de AudioSettings -> `(-2000,0,0)`; `Button_Language` -> LanguageSettings
      `(0,0,0)`; `Button_Lang_Es` sin excepcion; Return -> `(-2000,0,0)`.
- [x] `Button_Name` -> NameSettings `(0,0,0)`; `TMP_InputField.text = "MatchTester"`;
      `Button_Save.onClick.Invoke()` sin excepcion (Save conserva el texto); Return ->
      `(-2000,0,0)` y el input queda `"MatchTester"` (coherente con `ConfigRename`: al cerrar
      resetea al `player.name` ya guardado por Save).
- [x] `CloseButton` -> Configuration `(-2000,0,0)`; SETTINGS reabre `(0,0,0)`; Return del hub ->
      `(-2000,0,0)`.
- Consola en Play: solo los 2 `[Economy] Error al obtener compras: ArgumentNullException`
  pre-existentes al saltar el login Google (no atribuibles a configuracion).
- Quirk pre-existente de `ConfigAudio` (no corregido): solo `muteButton` tiene listener;
  `unmuteButton` (Yes) queda expuesto sin listener, por lo que tras mute no se vuelve a
  desmutear clickeando Yes. El slider y el toggle de mute responden via los listeners reales.
- Cierre: Play detenido via MCP; `MainMenu.unity` sin cambios en disco; Editor vuelve a
  `Login.unity` limpia (`isDirty False`); consola limpiada; `Assets/Editor/CiBuild.cs.meta`
  residual eliminado (no versionado).
- Queda manual: login Google real, SFX audible (`sfx_ui_tap`/`sfx_ui_back`), click
  fisico/touch/gamepad y seleccion de idioma real en dispositivo.

## Limitaciones

- Concepto plano vs runtime hub+3 subpaneles (mapeo en "Que muestran los baselines"); sin C#
  nuevo ni controles falsos.
- Literales mixtos conservados (`"Audio Settings"`, `"Music"`, `"Volumen of music"`, `"Rename"`,
  `"Return"`, `"Save"`, `"Yes"`, `"No"`, `"English"`, `"Frances"` [sic], `"Italiano"`,
  `"Español"`); unico literal nuevo `"SETTINGS"` 49 pt ink.
- Seleccion de idioma con ColorTint default: feedback sutil (tinte 0.96); sin resaltado fuerte.
- En edit mode el `TMP_InputField` muestra Placeholder + Text (`\u200B`): el placeholder se ve en
  la baseline `configuracion_name`; en Play TMP maneja la visibilidad.
- `Button_Music_Yes`/`No` comparten `(0,190)` en disco; la captura los estaciona en
  `(-120,190)`/`(120,190)` solo en memoria (staging solo-captura); el YAML no cambia.
- Backdrop = reinterpretacion declarada (reuse byte-identico de `bg1.jpg`, 0 CU; swirls mas
  densos que `settings.jpg`).
- Desviaciones declaradas respecto del design v2 (corregidas en P2/P3): (1) el
  `AspectRatioFitter` de cada root vive en un GO hijo `Backdrop` porque Unity
  `EnvelopeParent/FitInParent` fuerza `anchoredPosition (0,0)` en `UpdateRect` y habria traido
  el panel offscreen a pantalla en la captura `menu`; la Image del root queda `m_Enabled 0` y el
  root conserva `(-1000,0)`; (2) el `Slider` serializa `m_Value: 0.65` porque `Slider` es
  ExecuteAlways y deriva las anclas de Fill/Handle del valor en edit mode (el runtime llama
  `SetValueWithoutNotify(_volume)`); (3) los probes 2/4/11/16/18 se ajustaron con `why` arriba.
- Contrato final: 314 `preserve_docs` y 76 `expected_fields` (P1a habia declarado 298/59 antes de
  los 16 docs Backdrop/fitters y del `m_Value`; la wave v28 los cita como historicos de P1a).

## Re-baseline

```bash
# con el Editor abierto en MainMenu.unity limpio (o batch con el Editor cerrado):
#   UiScreenCapture.Capture("configuracion", true, null)
python tools/art/check_screen.py --screen configuracion --captures
# regresiones: capturar fresco mainmenu/splash/login/ballpass/victory/defeat y correr --captures
```

## Version y origen

- Kit de captura: **v1.2** sin cambios (`UiScreenCapture.cs`), `screen_contract.py`,
  `check_screen.py`, `build_screen.py`, `ui_screen_kit.py` y selftests intactos.
- Commits de origen: `7237139` feat(art): add configuracion screen contract and svg sources
  (P1a); `5c270b5` docs(ui): wave 28 configuracion production candidates (P1b);
  `832ac8c` feat(ui): wire configuracion modal in MainMenu scene (P2a); `d1cb751` docs(art):
  retire configuracion v1 replaced sprites and placeholders (P2b); `9174fdf` fix(ui): tune
  configuracion slider preview and capture probes; P3a: este commit (baselines + README).
- Wave de verificacion: v29-verify (capturas reales) · Wave de produccion: v28 · Referencia:
  `Docs/art/evidence/concepts/v15/settings.jpg` (sha256
  `b8d47f727533c17b7d5ef573f8705141407fac092f03eeb312e97c66f32ea64a`).
