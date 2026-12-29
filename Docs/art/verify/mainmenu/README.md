# MainMenu — gate de captura de un estado (P3)

Change: **implementa el menu principal** (tarea 6.x / PR P3).
Contrato: `Docs/art/screens/mainmenu.md` (bloque `capture`).
Herramienta: `Assets/Editor/ArtContract/UiScreenCapture.cs`.
Gate: `python tools/art/check_screen.py --screen mainmenu --captures`.

Baselines congelados: `Docs/art/verify/mainmenu/capture/menu_<W>x<H>.png` (3 PNG).
Capturas frescas: `Temp/screen-captures/mainmenu/` (ignorado por git).

## Metodo

`UiScreenCapture` (namespace `DarkVoid.ArtContract`) renderiza la escena real del contrato a una
`RenderTexture` WxH ARGB32 depth 24 por la camara del canvas (`Canvas.worldCamera` `180168347`,
root `Canvas` `1765404667`): nada de `ScreenCapture` ni del Game view, la resolucion la manda el
contrato.

1. Lee `Docs/art/screens/mainmenu.md` (unico bloque cercano ```` ```json ````) con `JsonUtility`
   sobre un subconjunto minimo: `scene`, `capture.sizes` (`"900x1900"`), `capture.states`
   (`[{id, show[], hide[]}]`), `capture.fresh_dir`, `capture.baseline_dir`. Los `probes` los
   evalua el gate Python.
2. Abre `Assets/Scenes/MainMenu.unity` en `Single` y resuelve los roots `show`/`hide` por fileID
   (`GlobalObjectId.targetObjectId` == fileID del YAML).
3. Estado unico `menu` (`show: [1765404667]`, `hide: []`): prende el root Canvas (ya activo; no
   oculta nada; `CanvasDialog` `1626486999` queda inactivo en disco y fuera de alcance). Por
   tamano: `RenderTexture.GetTemporary(W, H, 24, ARGB32)` en `camera.targetTexture`,
   `Canvas.ForceUpdateCanvases()` + `LayoutRebuilder.ForceRebuildLayoutImmediate(canvasRect)`,
   verifica cada `AspectRatioFitter` activo (BG `138677711`, EnvelopeParent `0.5625`: si el rect
   no cumple el aspecto +-0.01 lo re-habilita en memoria; si sigue mal falla
   `FITTER-NOT-UPDATED menu <W>x<H>` y no escribe esa captura), `camera.Render()`, `ReadPixels` a
   `Texture2D` RGBA32, `EncodeToPNG`.
4. Escribe `menu_<W>x<H>.png` en `capture.fresh_dir` (menu / corrida fresca) o en
   `capture.baseline_dir` (`-uiScreenBaseline`).
5. `finally`: restaura `activeSelf`/`enabled` en memoria y reabre la escena de origen desde disco.
   Nunca `SaveScene` ni `AssetDatabase.SaveAssets`: `Assets/` queda intacto.

Negativas duras: no corre en play mode, compilando ni con escena sucia (exit 3); un PNG uniforme
(< 2 colores) es fallo (exit 1).

### Commands

```bash
# Frescas en el Editor abierto:
#   Tools > Art Contract > Screen capture > Capture screens (fresh)
#   (recorre todos los Docs/art/screens/*.md: splash + mainmenu; escribe a cada fresh_dir)
#   o llamar UiScreenCapture.Capture("mainmenu", false, null).
# Frescas / baseline por batch (Editor cerrado):
Unity.exe -batchmode -quit -executeMethod DarkVoid.ArtContract.UiScreenCapture.BatchCaptureScreen \
    -uiScreen mainmenu
Unity.exe -batchmode -quit -executeMethod DarkVoid.ArtContract.UiScreenCapture.BatchCaptureScreen \
    -uiScreen mainmenu -uiScreenBaseline

# Gate (estatico + capturas):
python tools/art/check_screen.py --screen mainmenu --captures
```

Exit codes de `UiScreenCapture`: `0` PASS / `1` error de captura (contrato, root, camara, fitter,
uniforme, E/S) / `3` estado del editor (play mode, compilando, escena sucia) / `5` excepcion.
`-uiScreenSizes "900x1900,900x1600,900x1950"` pisa `capture.sizes` para una corrida puntual.

En esta sesion el Editor estaba abierto (el batch no puede tomar el lock del proyecto): los
baselines se generaron llamando a `UiScreenCapture.Capture("mainmenu", true, null)` desde el
Editor abierto sobre `MainMenu.unity` limpio, y las frescas con `Capture("mainmenu", false, null)`.
El menu generico `Capture screens (fresh)` y el batch quedan para CI / Editor cerrado.

## Estados y tamanos

Escena: `Assets/Scenes/MainMenu.unity` (canvas unico `Canvas` GO `1765404667`, Canvas `1765404670`
ScreenSpaceCamera, camara `180168347`, plane 100, sorting order 0; `CanvasScaler` 900x1900 match 0
-> 1 unidad = 1 px a ancho 900).

| Estado | show | hide | Que se ve |
|---|---|---|---|
| `menu` | `1765404667` (Canvas) | `[]` | Menu completo: BG full-bleed + logo de marca (titulo) + card con personaje RobotTest + 4 botones + 5 labels TMP (S2/S3a) |

| Tamano | Rol | Archivos |
|---|---|---|
| `900x1900` | authoring (`frame.authoring`) | `menu_900x1900.png` |
| `900x1600` | safe core (9:16) | `menu_900x1600.png` |
| `900x1950` | pantalla 9:19.5 | `menu_900x1950.png` |

La captura es en **edit mode** (el editor no bombea frames): el layout es el estatico del estado
`menu`. Los paneles legacy que abren los botones (`Store` `526794096`, `GameOptions` `1145341975`,
`Configuration` `1120369554`, `Profile` `988236329`, `Heroes` `328980549`) estan en
`anchoredPosition.x = -2000` (fuera de pantalla, fijado en `expected_fields`); el chrome legacy
(`Home`, `ProfilePicture`, `Cups`, `Currenci`, `Help`, `filter`) esta con `m_IsActive 0`; el filtro
oscuro y la barra del Menu estan apagados (`m_Enabled 0`). Los contadores vivos de copas/monedas
siguen activos y actualizandose en TMP inactivo (nunca se hornean ni se capturan).

## Que muestran los baselines (inspeccion visual)

Los 3 PNG son RGBA8 900x1900 / 900x1600 / 900x1950; alfa 255 en el 100% de los pixeles (0 px con
alfa != 255): fondo edge-to-edge sin barras ni costuras.

- Fondo de blobs full-bleed (bg `ui_mainmenu_bg_01`, cover 1080x1920 con AspectRatioFitter
  EnvelopeParent 0.5625), sin oscurecimiento del filtro legacy ni chrome/counters/paneles.
- Titulo = logo del cliente MB `ui_mainmenu_logo_01` (448x245, 2x desde el approved @2x
  896x490, 2026-12-28): wordmark "MATCH / BALLANCE" blanco con contorno magenta/plum, rayo teal
  en la A y splash naranja/magenta, centrado en `[0, 676.5]`. Reemplazo al logo de marca v67
  (556x245, "MATCH" naranja + "BALL" [bola] "ANCE" teal) y este a su vez a la placa oscura
  `#2A1524` + label TMP "MATCH BALLANCE" de S2. Es la unica pieza con texto horneado del
  pipeline (excepcion declarada).
- **Mascota del cliente MB** (2026-12-28: personaje cyan con cuernos, capucha violeta y
  zapatillas; reemplaza a la pose RobotTest `wave` de S3a y a las 3 bolas v1 naranja 241,123,16
  / teal 9,169,176 / magenta 236,14,77) **flotando sobre el fondo del menu** (2026-12-29: se
  retiro la placa magenta con gradiente que estaba detras, medida ~RGB 237..239 / 22..29 /
  83..88 en la zona superior), con la tagline "EQUILIBRA LAS BOLAS" blanca centrada sobre la
  pill oscura semi-transparente del pie (`#1A0E10` al 40%).
- 4 botones glossy con su color de concepto y label TMP centrado: PLAY naranja (blanco outlined),
  SHOP teal (blanco outlined), BALLPASS magenta (blanco outlined), SETTINGS bone (fill oscuro
  `#1A0E10`, sin outline). Labels legibles y sin recorte; BALLPASS/SETTINGS ocupan casi todo el
  ancho del boton (44.4% = 400 px, igual que el concepto).
- Centrado uniforme en los 3 altos (sin estirar verticalmente): en 900x1600 el contenido entra
  completo dentro del safe core (S2: logo visible desde 1 px del borde superior, y 799; boton
  SETTINGS termina a ~3.7 px del borde inferior, -796.33; ambos dentro de +-800; en S1 era
  placa desde ~67 px y SETTINGS a ~92 px); en 900x1900 y 900x1950 conserva el mismo centro.
- Tipografia de marca **MatchBallance Display SDF Regular** (`m_fontAsset` guid `e8d387e4...`,
  `m_fontStyle 0`; 142 glifos) + outline via material preset TMP (`mainmenu_label_outline_020`
  / `_015`, reapuntados en S1a al atlas de marca 2048x2048, keyword `OUTLINE_ON`), no Arial
  Black: glifos bubble redondeados; el ancho de mayusculas es ~0.88x LiberationSans Bold a igual
  tamano, por eso S1a retuno los tamanos 64 / 26 / 64 / 62 / 47 / 49 (+4-6% sobre los previos
  61.67 / 25 / 61.67 / 58.33 / 45 / 46.67). Ver "Re-medicion S1a" en Probes.

Ajustes hechos en la revision visual de P3 (escena + contrato + baselines regenerados):

- La tagline quedaba centrada en la card sobre las bolas y la pill vacia; se movio el TR
  `1985000112` a `m_AnchoredPosition {x: 0, y: -198.33}` (centro canvas y 143.33 = pill del
  concepto svg y 788) y se fijo en `expected_fields`.
- La placa de titulo se capturaba a ~50% de opacidad con los blobs del fondo transparentandose:
  el `Button` inerte del Title (`98294576`, `m_Interactable 0`, `m_Transition 1`, target la Image
  de la placa) aplicaba su `m_DisabledColor` default (`0.784,0.784,0.784,0.502`) al
  `CanvasRenderer`. Se seteo `m_DisabledColor {r: 1, g: 1, b: 1, a: 1}` en la escena y se fijo en
  `expected_fields`; el boton sigue deshabilitado y sin onClick.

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
- Tamper de bloque 300x300 en `900x1950` (negativo C2): bad ratio 0.05125 (> 0.005), mean abs
  2.860 (> 2.0) -> `CAPTURE-DIFF`; un tamper de solo 576 px sobre un probe (negativo C3) no
  alcanza el diff pero cae por `CAPTURE-PROBE`.

## Probes (`capture.probes` del contrato)

`rect` = `[x, y, w, h]` en unidades de canvas 900x1900 centrado (centro 0,0, y hacia arriba);
mapeo a pixel del PNG de alto H: `left = 450 + x - w/2`, `top = H/2 - y - h/2`,
`right = left + w`, `bottom = top + h`. Todos los probes son `state: menu` y fallan
`CAPTURE-PROBE` si la fraccion de pixeles dentro de los 3 rangos RGB es menor que
`min_fraction` (0.90).

| Probe | rect (canvas) | px en 1900 / 1600 / 1950 | rgb (min..max por canal) | Medido (RGB min..max, fraccion) |
|---|---|---|---|---|
| Placa de titulo oscura (debajo del label) | `[-300, 630, 80, 20]` | (110,310..190,330) / (110,160..190,180) / (110,335..190,355) | R 20..70, G 5..45, B 15..55 | R 39..48, G 18..25, B 33..39 — **1.000** en 3 alturas |
| Cuerpo magenta de la card | `[-200, 466.67, 30, 24]` | (235,471..265,495) / (235,321..265,345) / (235,496..265,520) | R 180..255, G 0..90, B 30..130 | R 237..239, G 22..29, B 83..88 — **1.000** en 3 alturas |
| Bola naranja en la card | `[-112.5, 241.67, 24, 24]` | (326,696..350,720) / (326,546..350,570) / (326,721..350,745) | R 180..255, G 70..170, B 0..80 | 241, 123, 16 — **1.000** en 3 alturas |
| Bola teal en la card | `[16.67, 275, 24, 24]` | (455,663..479,687) / (455,513..479,537) / (455,688..479,712) | R 0..80, G 120..220, B 130..230 | 9, 169, 176 — **1.000** en 3 alturas |
| Bola magenta en la card | `[133.33, 250, 24, 24]` | (571,688..595,712) / (571,538..595,562) / (571,713..595,737) | R 215..252, G 0..45, B 55..100 | 236, 14, 77 — **1.000** en 3 alturas |
| Franja naranja de PLAY (arriba del label) | `[0, 0.83, 80, 12]` | (410,943..490,955) / (410,793..490,805) / (410,968..490,980) | R 200..255, G 80..190, B 0..90 | R 240..249, G 124..173, B 22..62 — **1.000** en 3 alturas |
| Franja teal de SHOP (arriba del label) | `[0, -185.83, 80, 12]` | (410,1130..490,1142) / (410,980..490,992) / (410,1155..490,1167) | R 40..200, G 150..255, B 150..255 | R 76..157, G 184..235, B 183..231 — **1.000** en 3 alturas |
| Franja magenta de BALLPASS (arriba del label) | `[0, -376, 80, 12]` | (410,1320..490,1332) / (410,1170..490,1182) / (410,1345..490,1357) | R 180..255, G 40..180, B 90..200 | R 226..242, G 86..137, B 135..175 — **1.000** en 3 alturas |
| Franja bone de SETTINGS (arriba del label) | `[0, -560.83, 80, 12]` | (410,1505..490,1517) / (410,1355..490,1367) / (410,1530..490,1542) | R 180..255, G 170..255, B 170..255 | R 218..250, G 209..238, B 207..236 — **1.000** en 3 alturas |
| Fondo oscuro lateral izquierdo | `[-370, 140, 20, 40]` | (70,790..90,830) / (70,640..90,680) / (70,815..90,855) | R 15..80, G 0..55, B 10..70 | 1900: 52..53/17..18/41..42; 1600: 42..46/14..17/33..37; 1950: 51..53/17..19/40..43 — **1.000** en 3 alturas |

Los rangos tienen margen sobre lo medido y respetan la semantica de cada region. En la primera
medicion contra los baselines iniciales (antes de los ajustes de P3) tres probes fallaban o
quedaban justos: la placa de titulo en `[-320, 668.33, 30, 24]` caia fuera del label/placa al
fijo ~50% de opacidad, BALLPASS en `y -373.33` daba 0.9542 (borde oscuro del gloss), y el fondo
en `[-420, 0, 20, 40]` daba 0.876 a 900x1600 / 0.934 a 900x1950 (el crop horizontal del BG cambia
con el alto). Se movieron los rects a las zonas medidas de arriba; si cambia el arte o el layout,
re-medir y re-tunear rangos/rects en el contrato (mismos `why` y semantica).

### Re-medicion S1a — tipografia de marca (2026-12-27)

Baselines regeneradas con el rollout tipografico S1a (`MatchBallance Display SDF` Regular en
los 58 TMP de `MainMenu.unity`; contratos/probes sin mover rects). Re-medidos los 10 probes
sobre las 3 baselines nuevas (`min_fraction 0.9`): todos PASS, minimo **1.000**. Medianas RGB y
fracciones por tamano (900x1900 / 900x1600 / 900x1950):

| # | estado | rect | mediana RGB 1900/1600/1950 | fraccion 1900/1600/1950 |
|---|---|---|---|---|
| 1 | menu | [-300,630,80,20] | (48,18,37)/(45,19,36)/(48,18,37) | 1.000/1.000/1.000 |
| 2 | menu | [-200,466.67,30,24] | (238,26,85)/(238,26,85)/(238,26,85) | 1.000/1.000/1.000 |
| 3 | menu | [-112.5,241.67,24,24] | (241,123,16)/(241,123,16)/(241,123,16) | 1.000/1.000/1.000 |
| 4 | menu | [16.67,275,24,24] | (9,169,176)/(9,169,176)/(9,169,176) | 1.000/1.000/1.000 |
| 5 | menu | [133.33,250,24,24] | (236,14,77)/(236,14,77)/(236,14,77) | 1.000/1.000/1.000 |
| 6 | menu | [0,0.83,80,12] | (243,132,30)/(243,132,30)/(243,132,30) | 1.000/1.000/1.000 |
| 7 | menu | [0,-185.83,80,12] | (92,193,193)/(92,193,193)/(92,193,193) | 1.000/1.000/1.000 |
| 8 | menu | [0,-376,80,12] | (230,94,141)/(230,94,141)/(230,94,141) | 1.000/1.000/1.000 |
| 9 | menu | [0,-560.83,80,12] | (225,215,213)/(225,215,213)/(225,215,213) | 1.000/1.000/1.000 |
| 10 | menu | [-370,140,20,40] | (53,18,42)/(44,15,35)/(53,18,42) | 1.000/1.000/1.000 |

La tipografia no invade ninguna region de probe (placa de titulo debajo del label, card, 3
bolas, 4 franjas superiores de botones y fondo lateral). Tamanos retuneados S1a (fontStyle 0):
titulo 64, tagline 26, PLAY 64, SHOP 62, BALLPASS 47, SETTINGS 49; labels sin recorte en los 3
altos.

### S2 — logo de marca como titulo (2026-12-27)

Change `feedback-cliente`, slice S2: el titulo de MainMenu es el logo de marca
`ui_mainmenu_logo_01` (556x245, approved @2x 1112x490, alpha-crop del export de marca
`logo_primary_transparent_2200x1300.png`, 0 CU) en el mismo GO Title `98294573` / Image
`98294577` (RT `98294574` a `pos [0, 676.5]`, `sizeDelta [556, 245]`, `m_Children []`). Se
borraron el GO `TitleLabel` `1985000101`, RT `1985000102`, CR `1985000103` y TMP `1985000104`
("MATCH BALLANCE") y la pieza `ui_mainmenu_title_01` salio del contrato/manifiesto/ledger (su
PNG + `.meta` y `src`/`approved` se conservan sin referencias). Card y 4 botones bajan 88
unidades (Card `[0, 253.67]`; PLAY `[0, -147.17]`, SHOP `[0, -333.83]`, BALLPASS `[0, -521.33]`,
SETTINGS `[0, -708.83]`). El logo es la unica pieza con texto horneado (excepcion declarada en
`Docs/art/screens/mainmenu.md` y `Docs/art/pipeline-ui-screens-v1.md`); los 5 labels restantes
(tagline + 4 botones) siguen en TMP de marca.

Baselines `menu_900x{1900,1600,1950}.png` regeneradas con Unity 6000.3.10f1 batchmode
(`BatchCaptureScreen -uiScreen mainmenu -uiScreenBaseline`, sin `-nographics`: PASS 3
capturas, 0 fallos). Revision visual: logo legible como titulo (MATCH naranja / BALL+bola+ANCE
teal) sin placa ni texto TMP duplicado; en 900x1600 logo arriba en `y 799` (1 px del borde) y
SETTINGS abajo en `-796.33` (~3.7 px del borde), todo dentro de +-800; card y botones centrados
en los 3 altos.

Probes re-medidos sobre las 3 baselines nuevas (`min_fraction 0.9`): 10/10 PASS, minimo
**1.000**. Probes 2-9 corrieron su `y` -88 (card/bolas/franjas acompanan el layout); el probe 1
cambio de la placa al relleno naranja solido de las letras `MATCH` del logo
(`[-62, 744, 40, 14]`, medido RGB 239..245 / 120..130 / 13..22, mediana 242,123,18); el probe
10 (fondo lateral) no cambio. Rango `rgb` del probe 1: R 225..255, G 105..141, B 0..36.

| # | estado | rect | mediana RGB 1900/1600/1950 | fraccion 1900/1600/1950 |
|---|---|---|---|---|
| 1 | menu | [-62,744,40,14] | (242,123,18)/(242,123,18)/(242,123,18) | 1.000/1.000/1.000 |
| 2 | menu | [-200,378.67,30,24] | (238,26,85)/(238,26,85)/(238,26,85) | 1.000/1.000/1.000 |
| 3 | menu | [-112.5,153.67,24,24] | (241,123,16)/(241,123,16)/(241,123,16) | 1.000/1.000/1.000 |
| 4 | menu | [16.67,187,24,24] | (9,169,176)/(9,169,176)/(9,169,176) | 1.000/1.000/1.000 |
| 5 | menu | [133.33,162,24,24] | (236,14,77)/(236,14,77)/(236,14,77) | 1.000/1.000/1.000 |
| 6 | menu | [0,-87.17,80,12] | (243,132,30)/(243,132,30)/(243,132,30) | 1.000/1.000/1.000 |
| 7 | menu | [0,-273.83,80,12] | (92,194,193)/(92,194,193)/(92,194,193) | 1.000/1.000/1.000 |
| 8 | menu | [0,-464,80,12] | (230,94,141)/(230,94,141)/(230,94,141) | 1.000/1.000/1.000 |
| 9 | menu | [0,-648.83,80,12] | (225,215,213)/(225,215,213)/(225,215,213) | 1.000/1.000/1.000 |
| 10 | menu | [-370,140,20,40] | (53,18,42)/(44,15,35)/(53,18,42) | 1.000/1.000/1.000 |

Gate: `check_screen.py --screen mainmenu --captures` PASS 0 hallazgos (3/3) con las baselines
regeneradas copiadas a `Temp/screen-captures/mainmenu/`; `build_screen.py --screen mainmenu
--dry-run` 0 writes; `configuracion` (12 baselines regeneradas, byte-identicas) PASS 0.

### S3a — personaje RobotTest en la card (2026-12-27)

Change `feedback-cliente`, slice S3a: `ui_mainmenu_card_01` (680x600, mismos id/px/GUID
`dbb1744a-ff3d-f388-487a-4d36d6bd883b`) pasa de `source: svg` (card + 3 bolas) a
`source: composite`: base SVG sin bolas `ui_mainmenu_card_01_base.svg` rasterizada @2x
(`ui_mainmenu_card_01_base@2x.png` 1632x1440) + `Docs/art/characters/robot_test/pose_wave.png`
(pose `wave` del rig `RobotTest`, 887x1182, render Pillow 0 CU con
`tools/art/render_character_pose.py` desde `parts.json` + `poses.json`). Capas del build a
680x600: base `[0,0,680,600]`, pose `[118,2,440,586]` (pies apoyados en el borde superior de la
pill de tagline). Ya no quedan bolas circulares; la pose neutra (`home`) reproduce la
evidencia `Docs/art/evidence/character-rig-reassembled.png` (max_abs 0, 0 px distintos). La
escena no cambio (mismo Image `1667539688` / mismo sprite GUID), por eso no hay cambios de
wiring; solo se re-baselineo la imagen de la card.

Baselines `menu_900x{1900,1600,1950}.png` regeneradas con Unity 6000.3.10f1 batchmode
(`BatchCaptureScreen -uiScreen mainmenu -uiScreenBaseline`, sin `-nographics`: PASS, exit 0) y
volcadas a `Temp/screen-captures/mainmenu/`. Diff vs baselines S2: confinado al interior de la
card (`bbox 248,505..650,877` a 1900; `248,355..650,727` a 1600; `248,530..650,902` a 1950);
bad ratio 0.0464 / 0.0551 / 0.0452 y mean abs 2.851 / 3.385 / 2.778 (cambio legitimo de arte,
re-baselinado). Revision visual: el personaje lee bien (cabeza claro con cresta, visor teal con
ojos cyan y sonrisa, torso azul medio, brazos/guantes, botas), saluda con la mano derecha
levantada junto a la cabeza, la otra mano baja a un costado, los pies apoyan en la pill;
etiqueta "EQUILIBRA LAS BOLAS" legible sin solape; en los 3 altos la card queda centrada.

Probes re-medidos sobre las 3 baselines nuevas (`min_fraction 0.9`): 10/10 PASS, minimo
**1.000**. Probes 3-5 cambian de las 3 bolas al personaje: 3 = cresta/cabeza azul claro de la
pose wave (`[-30, 405, 18, 18]`, medido RGB 191..200 / 211..218 / 225..237, mediana 196,215,230);
4 = visor teal oscuro entre los ojos (`[0, 360, 20, 20]`, medido RGB 83..88 / 114..121 / 141..147,
mediana 85,118,145); 5 = placa de pecho azul medio (`[-30, 254, 20, 20]`, medido RGB 131..147 /
159..172 / 182..197, mediana 139,167,189). Rangos `rgb`: probe 3 R 172..220, G 191..239,
B 206..254; probe 4 R 61..109, G 94..142, B 121..169; probe 5 R 115..163, G 143..191, B 165..213.
Probes 1, 2, 6-10 sin cambios.

| # | estado | rect | mediana RGB 1900/1600/1950 | fraccion 1900/1600/1950 |
|---|---|---|---|---|
| 1 | menu | [-62,744,40,14] | (242,123,18)/(242,123,18)/(242,123,18) | 1.000/1.000/1.000 |
| 2 | menu | [-200,378.67,30,24] | (238,26,85)/(238,26,85)/(238,26,85) | 1.000/1.000/1.000 |
| 3 | menu | [-30,405,18,18] | (196,215,230)/(196,215,230)/(196,215,230) | 1.000/1.000/1.000 |
| 4 | menu | [0,360,20,20] | (85,118,145)/(85,118,145)/(85,118,145) | 1.000/1.000/1.000 |
| 5 | menu | [-30,254,20,20] | (139,167,189)/(139,167,189)/(139,167,189) | 1.000/1.000/1.000 |
| 6 | menu | [0,-87.17,80,12] | (243,132,30)/(243,132,30)/(243,132,30) | 1.000/1.000/1.000 |
| 7 | menu | [0,-273.83,80,12] | (92,193,193)/(92,193,193)/(92,193,193) | 1.000/1.000/1.000 |
| 8 | menu | [0,-464,80,12] | (230,94,141)/(230,94,141)/(230,94,141) | 1.000/1.000/1.000 |
| 9 | menu | [0,-648.83,80,12] | (225,215,213)/(225,215,213)/(225,215,213) | 1.000/1.000/1.000 |
| 10 | menu | [-370,140,20,40] | (53,18,42)/(44,15,35)/(53,18,42) | 1.000/1.000/1.000 |

Gate: `check_screen.py --screen mainmenu --captures` PASS 0 hallazgos (3/3);
`build_screen.py --screen mainmenu --ack-sha ui_mainmenu_card_01` 3 writes (PNG card, manifiesto,
fila de ledger), segunda corrida 0 writes; `configuracion` (12 baselines regeneradas,
byte-identicas: el modal tapa el menu) PASS 0.

### Cliente MB - logo y personaje en MainMenu (2026-12-28)

Arte entregada por el cliente en `MB/LOGO` (`1798487379172.png`, wordmark 2624x1534;
`1798487713716.png`, mascota 1986x1984). Copias versionadas:
`Docs/art/brand/export/logo_cliente_mb_2624x1534.png` (cruda),
`Docs/art/characters/cliente_mb/mascota_1986x1984.png` (cruda) y
`Docs/art/characters/cliente_mb/mascota_recorte.png` (alpha-crop 1597x1939).

- `ui_mainmenu_logo_01` (mismo id/GUID `9b8c514c-...`) pasa de 556x245 a 448x245: alpha-crop
  del logo del cliente (bbox 97,45..2562,1388 -> 2465x1343, aspecto 1.835) + resize LANCZOS al
  approved @2x 896x490; el builder baja 2:1 exacto (`fit cover`) a 448x245. La escena solo
  cambia el `sizeDelta` del Title (`98294574`: `[556, 245]` -> `[448, 245]`, mismo
  `pos [0, 676.5]`): el borde superior sigue en y 799 (900x1600) y el inferior queda a ~12 px
  de la card. Card y botones no se mueven.
- `ui_mainmenu_card_01` (mismo id/GUID `dbb1744a-...`, 680x600, misma base
  `ui_mainmenu_card_01_base@2x.png`) reemplaza la pose RobotTest `wave` por
  `Docs/art/characters/cliente_mb/mascota_recorte.png` en `rect [150, 41, 352, 428]` (2x:
  `[300, 82, 704, 856]`): la mascota queda dentro de la card (cuernos bajo el borde superior 40,
  patas sobre la pill 473) sin tapar la tagline TMP.
- Contrato: `Docs/art/screens/mainmenu.md` (px, inputs/sha, recipe, `approval.approved_by =
  "cliente (MB)"`, fecha 2026-12-28, `review_url` v69, nodo Title `sizeDelta`, probes 1/3/4/5).
  Manifiesto y ledger regenerados con `build_screen.py --screen mainmenu --ack-sha
  ui_mainmenu_logo_01 ui_mainmenu_card_01` (4 writes; segunda corrida 0 writes).
  `check_screen.py --screen mainmenu` PASS.

Baselines `menu_900x{1900,1600,1950}.png` regeneradas en el Editor abierto (Unity 6000.3.10f1,
escena activa `Game.unity` limpia, sin play mode) con `UiScreenCapture.Capture("mainmenu", true,
null)` (exit 0); frescas con `Capture("mainmenu", false, null)`, byte-identicas a las baselines
(gate PASS 0 hallazgos). Diff vs baselines S3a: confinado a logo + card (`bbox 172,151..728,877`
a 1900; `172,1..728,727` a 1600; `172,176..728,902` a 1950); bad ratio 0.1034 / 0.1244 / 0.1008
y mean abs 7.371 / 8.751 / 7.201 (cambio legitimo de arte, re-baselinado). Revision visual:
wordmark legible en una linea con rayo teal y splash, sin placa ni TMP duplicado; mascota entera
dentro de la card y tagline "EQUILIBRA LAS BOLAS" legible; botones y fondo sin cambios.

Probes re-medidos sobre las 3 baselines (`min_fraction 0.9`): 10/10 PASS, minimo **0.9917**
(probe 1). Probes 1, 3-5 cambiaron; 2 y 6-10 sin cambios.

| # | estado | rect | mediana RGB 1900/1600/1950 | fraccion 1900/1600/1950 |
|---|---|---|---|---|
| 1 | menu | [-182,649,24,10] | (253,253,253)/(253,253,253)/(253,253,253) | 0.9917/0.9917/0.9917 |
| 2 | menu | [-200,378.67,30,24] | (238,26,85)/(238,26,85)/(238,26,85) | 1.000/1.000/1.000 |
| 3 | menu | [-40,412,20,20] | (38,183,191)/(38,183,191)/(38,183,191) | 1.000/1.000/1.000 |
| 4 | menu | [93,323,16,16] | (90,46,101)/(90,46,101)/(90,46,101) | 1.000/1.000/1.000 |
| 5 | menu | [5,255,20,20] | (122,211,214)/(122,211,214)/(122,211,214) | 1.000/1.000/1.000 |
| 6 | menu | [0,-87.17,80,12] | (243,132,30)/(243,132,30)/(243,132,30) | 1.000/1.000/1.000 |
| 7 | menu | [0,-273.83,80,12] | (92,193,193)/(92,193,193)/(92,193,193) | 1.000/1.000/1.000 |
| 8 | menu | [0,-464,80,12] | (230,94,141)/(230,94,141)/(230,94,141) | 1.000/1.000/1.000 |
| 9 | menu | [0,-648.83,80,12] | (225,215,213)/(225,215,213)/(225,215,213) | 1.000/1.000/1.000 |
| 10 | menu | [-370,140,20,40] | (53,18,42)/(44,15,35)/(53,18,42) | 1.000/1.000/1.000 |

Rangos `rgb` de los probes nuevos: probe 1 R 200..255, G 200..255, B 200..255 (relleno blanco
de una letra del wordmark, medido 253,253,253; el pixel mas oscuro del rect es borde antialias
91,70,99 que queda fuera de rango pero la fraccion 0.9917 supera el 0.9); probe 3 R 15..60,
G 160..210, B 170..215 (cabeza cyan, medido 36..39/180..184/189..193); probe 4 R 65..115,
G 25..70, B 78..125 (manga de capucha violeta, medido 88..91/44..48/99..102); probe 5 R 95..150,
G 188..235, B 190..235 (panza cyan claro, medido 120..125/210..215/212..217).

### Placa magenta retirada (2026-12-29)

Change `menu-pvp-vertical`, PR1. Feedback del cliente: el "cuadrado" detras del personaje es
la placa magenta de la card. `ui_mainmenu_card_01_base.svg` pasa a tener solo la pill de
tagline (sin `<defs>`, sin `cardGrad`/`soft`, sin placa magenta, sombra ni highlight; mismo
viewBox `132 190 816 720`); se rasteriza con Chrome headless @2x 1632x1440 (solo pill, bbox
206..1425 x 1132..1259, alfa max 102) y se recompone el approved @2x 1360x1200 con la misma
mascota en `[300,82,704,856]`. Build `--ack-sha ui_mainmenu_card_01` (3 writes: PNG card,
`mainmenu.build.json`, fila `ui_mainmenu_card_01.png` del ledger; segunda corrida 0 writes).
Misma pieza/id/px/GUID `dbb1744a-ff3d-f388-487a-4d36d6bd883b`; `MainMenu.unity` no cambia.

Contrato `Docs/art/screens/mainmenu.md`: probe 2 (`[-200, 378.67, 30, 24]`, mismo rect) pasa de
cuerpo magenta a fondo del menu; se agrega el probe 11 `[230, 55, 20, 12]` (pill de tagline a
la derecha de la mascota). Total 11 probes.

Baselines `menu_900x{1900,1600,1950}.png` regeneradas en el Editor abierto (Unity 6000.3.10f1,
escena activa `BallPass.unity` limpia, sin play mode) con `UiScreenCapture.Capture("mainmenu",
true, null)` (exit 0); frescas con `Capture("mainmenu", false, null)`, byte-identicas a las
baselines (gate PASS 0 hallazgos). Revision visual: el cuadrado magenta desaparecio; la
mascota queda flotando sobre el fondo de blobs con las patas apoyadas en la pill; la tagline
"EQUILIBRA LAS BOLAS" se lee centrada sobre la pill; logo, botones y fondo sin cambios.

Probes re-medidos sobre las 3 baselines (`min_fraction 0.9`): 11/11 PASS, minimo **0.9917**
(probe 1). Probes 1, 3-10 sin cambios; 2 cambio de rango (fondo) y 11 es nuevo.

| # | estado | rect | mediana RGB 1900/1600/1950 | fraccion 1900/1600/1950 |
|---|---|---|---|---|
| 1 | menu | [-182,649,24,10] | (253,253,253)/(253,253,253)/(253,253,253) | 0.9917/0.9917/0.9917 |
| 2 | menu | [-200,378.67,30,24] | (53,18,42)/(44,13,36)/(53,18,42) | 1.000/1.000/1.000 |
| 3 | menu | [-40,412,20,20] | (38,183,191)/(38,183,191)/(38,183,191) | 1.000/1.000/1.000 |
| 4 | menu | [93,323,16,16] | (90,46,101)/(90,46,101)/(90,46,101) | 1.000/1.000/1.000 |
| 5 | menu | [5,255,20,20] | (122,211,214)/(122,211,214)/(122,211,214) | 1.000/1.000/1.000 |
| 6 | menu | [0,-87.17,80,12] | (243,132,30)/(243,132,30)/(243,132,30) | 1.000/1.000/1.000 |
| 7 | menu | [0,-273.83,80,12] | (92,193,193)/(92,193,193)/(92,193,193) | 1.000/1.000/1.000 |
| 8 | menu | [0,-464,80,12] | (230,94,141)/(230,94,141)/(230,94,141) | 1.000/1.000/1.000 |
| 9 | menu | [0,-648.83,80,12] | (225,215,213)/(225,215,213)/(225,215,213) | 1.000/1.000/1.000 |
| 10 | menu | [-370,140,20,40] | (53,18,42)/(44,15,35)/(53,18,42) | 1.000/1.000/1.000 |
| 11 | menu | [230,55,20,12] | (42,17,31)/(42,17,31)/(42,17,31) | 1.000/1.000/1.000 |

Rango `rgb` del probe 2: R 0..175, G 0..60, B 0..115. Medido: a 1900 R 43..111/G 3..22/B 38..64;
a 1950 R 35..77/G 9..27/B 41..43; a 1600 el rect cae sobre el fondo oscuro (44,13,36) y una
franja del blob rosa (R 149..164, G 18..47, B 91..103) -> el rango cubre ambos y excluye el
magenta viejo de la placa (238,26,85). Rango del probe 11: R 30..60, G 5..32, B 20..48; medido
pill `#1A0E10` al 40% sobre el fondo: 1900/1950 (42,17,31) exacto, 1600 (40..51, 15..26, 29..41).

## Que verifica el gate (`check_screen.py --captures`)

Por estado x tamano (3 pares): `CAPTURE-MISSING` (falta fresco o baseline, naming cual),
`CAPTURE-DECODE`, `CAPTURE-SIZE` (fresco o baseline no mide WxH, naming esperado vs actual),
`CAPTURE-UNIFORM`, `CAPTURE-DIFF` (bad ratio o mean abs fuera de tolerancia), `CAPTURE-PROBE`
(fraccion < `min_fraction`, o rect fuera de la imagen). Exit 0 PASS / 1 hallazgos / 2 contrato
ilegible. `--fresh DIR` / `--baseline DIR` pisan los directorios del contrato (requieren
`--captures`).

## Negativos (solo `Temp/`; ningun PNG versionado se toca)

En `tools/art/selftest_screen_kit.py` (sandbox `Temp/screen-kit-selftest/`, 37 casos):

- `check-captures-clean`: 2 estados x 2 tamanos sinteticos -> PASS; regenerar las frescas
  identicas y volver a correr -> PASS.
- `check-captures-swap`: invertir opening/login -> exit 1 con `CAPTURE-PROBE`.
- `check-captures-diff`: bloque cambiado fuera de los probes -> exit 1 con `CAPTURE-DIFF`
  (mean abs) y sin `CAPTURE-PROBE`.
- `check-captures-missing`: borrar un tamano -> exit 1 `CAPTURE-MISSING <estado> <tamano>` fresh.
- `check-captures-baseline-size`: baseline de 600x1200 -> exit 1 `CAPTURE-SIZE ... baseline`.
- `check-captures-fresh-size`: fresco de 900x1901 -> exit 1 `CAPTURE-SIZE ... 900x1901`.
- `check-captures-missing-baseline`: borrar un baseline -> exit 1 `CAPTURE-MISSING ... baseline`.
- `check-captures-uniform`: PNG de un color -> exit 1 `CAPTURE-UNIFORM` (+ `CAPTURE-PROBE`).
- `check-captures-override`: `--fresh DIR` / `--baseline DIR` se respetan.

Comprobados ademas sobre los baselines reales (copias en `Temp/opencode/p3-neg/`, ya borradas):

- (a) fresco `menu_900x1900.png` de 900x1901 -> exit 1
  `CAPTURE-SIZE menu 900x1900: expected 900x1900, actual 900x1901`.
- (b) borrar `menu_900x1600.png` fresco -> exit 1 `CAPTURE-MISSING menu 900x1600 ... fresh`.
- (c1) copiar el fresco 900x1600 sobre `menu_900x1900.png` -> exit 1
  `CAPTURE-SIZE menu 900x1900: expected 900x1900, actual 900x1600`.
- (c2) bloque gris 300x300 sobre el fresco 900x1950 -> exit 1
  `CAPTURE-DIFF menu 900x1950: bad ratio 0.05125 ... mean abs 2.860`.
- (c3) pintar de azul solo el rect del probe de la bola naranja (900x1900) -> exit 1
  `CAPTURE-PROBE menu 900x1900 [menu] orange ball ... actual 0.000` (sin `CAPTURE-DIFF`).
- (d1) baseline `menu_900x1600.png` de 600x1200 -> exit 1
  `CAPTURE-SIZE menu 900x1600: baseline ... expected 900x1600, actual 600x1200`.
- (d2) borrar baseline `menu_900x1950.png` -> exit 1 `CAPTURE-MISSING menu 900x1950 ... baseline`.
- (e) contrato temporal con el rango del probe de placa de titulo en R 0..1 -> exit 1 con 3
  `CAPTURE-PROBE` (una por tamano) nombrando el probe; contrato restaurado byte a byte.
- (f) DRL-4: este README no contiene ningun hash 64-hex; el contrato solo guarda los sha256 de
  provenance de piezas/insumos aprobados (no de capturas); ningun baseline se referencia por hash.

## Re-baseline

```bash
Unity.exe -batchmode -quit -executeMethod DarkVoid.ArtContract.UiScreenCapture.BatchCaptureScreen \
    -uiScreen mainmenu -uiScreenBaseline
python tools/art/check_screen.py --screen mainmenu --captures   # exit 0
git add Docs/art/verify/mainmenu/capture && git commit -m "docs(ui): refresh mainmenu capture baselines"
```

O desde el Editor abierto: `UiScreenCapture.Capture("mainmenu", true, null)` (el menu solo tiene
"Capture screens (fresh)" para frescas). Re-baseline solo cuando un cambio **legitimo** de
contrato/escena/arte cambia la imagen esperada (y en el mismo PR se actualizan probes/README si
hace falta). Si el diff falla sin cambio de codigo, primero mirar la captura fresca: un layout
roto no se "arregla" re-baselinando.

## Maquina / version

- Unity **6000.3.10f1** (Unity 6.3 LTS), Windows Editor, DX12, proyecto MatchBall.
- Baselines generados 2026-12-17 desde el Editor abierto sobre `Assets/Scenes/MainMenu.unity`
  (commit base P2 `f1cb727` + ajustes P3 de tagline/tint) con `Capture("mainmenu", true, null)`;
  PNG RGBA8 900xW.
- Los pixeles de UI renderizada pueden variar levemente entre GPU/driver/version de Unity: por
  eso el gate usa tolerancia (0.5% pixeles malos, mean abs <= 2.0) + probes, no hashes. Si otra
  maquina da drift sistematico, re-baselinar ahi y anotar la maquina en este README.

## Limites declarados

- La captura es edit-mode: no prueba play mode (clicks, tweens de `PanelFloatingUiRules`, splash
  de `TransitionService`, audio, actualizacion real del perfil). Eso vive en el checklist de play
  mode de abajo.
- Estado unico `menu`: no hay estado de captura para Configuration/Store/GameOptions abiertos; los
  paneles legacy quedan fuera de pantalla (`x = -2000`) y conservan sus visuales legacy (fuera de
  alcance de este change).
- `Home` queda oculta (`m_IsActive 0`): Store se cierra solo via BALLPASS (carga de escena) y
  GameOptions solo via SHOP -> Store o BALLPASS; Configuration conserva su boton Return.
- Quedan ocultas las entradas a Help/Instruccions/Tutorial, Profile panel, Heroes y los contadores
  vivos de copas/monedas (siguen activos y actualizandose en TMP inactivo; nunca se hornean).
  Tutorial sigue alcanzable via GameOptions cuando `TutorialCompleted != true`.
- Tipografia de marca MatchBallance Display SDF Regular (S1a) en vez de Arial Black, con outline
  por material preset TMP (`OUTLINE_ON`, `_OutlineWidth`, `_OutlineColor`) en vez de campos del
  componente que TMP no serializa. S2 reemplazo el wordmark TMP "MATCH BALLANCE" por el logo de
  marca `ui_mainmenu_logo_01` (unica pieza con texto horneado, excepcion declarada; ya no hay
  label TMP de titulo). Glifos fuera del set de marca (142) caen al fallback
  LiberationSans SDF declarado en `TMP Settings.m_fallbackFontAssets`.
- Ancho de boton 400 (44.4% de 900) siguiendo al concepto por encima de la guia de 1/3.
- Placeholder wordmark no aplica (desde S2 el titulo es el logo de marca
  `ui_mainmenu_logo_01`, texto horneado de marca como excepcion declarada).
- El diff por tolerancia deja pasar cambios localizados chicos (< 0.5% de pixeles con |delta| >
  16 y mean abs <= 2.0): los probes cubren las regiones semanticas (logo, card, personaje
  RobotTest: cabeza/visor/torso, 4 franjas de botones, fondo lateral); un cambio de arte fuera de
  esas regiones se juzga en review de la captura.
- Los probes asumen ancho de canvas 900 (`CanvasScaler` 900x1900 match 0); si el contrato cambia
  el frame de authoring, hay que re-mapear rects.

## Smoke de Play mode (manual + lo verificado via Unity MCP)

Resultado 2026-12-17, Unity 6000.3.10f1, Editor abierto via MCP:

- Flujo real con login Google no es ejecutable desatendido (requiere red/OAuth). Se abrio
  `Assets/Scenes/Login.unity`, se entro a Play (~7 s, `Configure()` visible) y se llamo
  `Login.StartGame()` —el mismo callback `SceneManager.LoadScene(1)` que usa `LoginGoogle` tras
  autenticar— para entrar a `MainMenu.unity` con `TransitionService` (DontDestroyOnLoad) activo.
  Probar Play directo desde `MainMenu.unity` no es representativo (falta `TransitionService`).
- Verificado en Play mode (invocando `Button.onClick.Invoke()` sobre los botones reales):
  - [x] Menu visible con layout de concepto: 4 botones y 6 labels TMP activos con textos/tamanos/
        materiales esperados (`mainmenu_label_outline_020`/`_015` con `OUTLINE_ON`; SETTINGS
        material default), paneles en `x = -2000`, chrome oculto `activeSelf False`.
  - [x] PLAY (`Button_Play` `686077423`) -> GameOptions `localPosition (0,0)` (modal legacy abre).
  - [x] SHOP (`244726872`) -> Store `(0,0)` y GameOptions vuelve a `(-2000,0)` (cierra via
        SHOP -> Store).
  - [x] BALLPASS (`1295401742`) con Store abierto -> splash fade 1.5 s -> escena activa
        `Assets/Scenes/BallPass.unity`.
  - [x] Volver a `MainMenu` (LoadScene(1)) y SETTINGS (`202596978`) -> Configuration `(0,0)`.
  - [x] `Button_Return` de Configuration -> Configuration vuelve a `(-2000,0)` (cierra).
  - [x] Contadores ocultos actualizados: `CurrenciCounter` TMP "1150" y `CupCounter` "0" con
        `activeInHierarchy False`; siguen inactivos.
  - [x] Sin errores de consola atribuibles a este change (labels, botones, materiales, sprites).
        Se repiten 2 `[Economy] Error al obtener compras: ArgumentNullException` por carga de
        MainMenu (pre-existentes: `EconomyLocal`/`UnityEconomyStoreRepository` los catchean cuando
        no hay sesion/datos de economia porque se salteo el login Google; no son de este diff).
- Queda para verificacion manual con login real / dispositivo:
  - [ ] Login Google real -> splash -> MainMenu en Game view (pixel-perfect vs baseline).
  - [ ] Click fisico/touch/gamepad en los 4 botones; SFX tap (`SfxControllerClick`) audible.
  - [ ] Estado pressed/normal ColorTint visible en botones (transicion 1, pressed sprite vacio).
  - [ ] Compra/actualizacion de perfil: contadores ocultos reflejan datos reales al volver de
        Store; cerrar Store via BALLPASS carga BallPass; cerrar GameOptions via SHOP -> Store o
        BALLPASS.
  - [ ] Configuration: Audio/Language/Name y Return en dispositivo; Tutorial alcanzable via
        GameOptions cuando `TutorialCompleted != true`.
- Estado del Editor tras el smoke: play mode detenido, `MainMenu.unity` reabierta desde disco
  (`isDirty False`), sin escenas modificadas, sin `CiBuild.cs.meta` residual.
