# Lobby — gate de captura vertical (2 estados, kit v1.4, escena Lobby.unity)

Change: **lobby-pve** (pantalla `lobby`, P3; corrige el layout horizontal del change `lobby`,
waves v42/v43/v44-verify, que quedan como historia). Lobby es PvE-only y se compone en
**VERTICAL** segun el concepto aprobado `Docs/art/evidence/concepts/v13/lobby.jpg` (562x1000,
sha256 `76e2a6f838421bd5603cdfb79a4f5996a2875f669e2aff6d31b641177d486a78`).
Target: `Assets/Scenes/Lobby.unity` (escena, modo v1.2/v1.4; **147 docs** tras P2, 0 altas/bajas)
+ instancia embebida `7700000300` de la **nueva variante vertical**
`Assets/Prefabs/PowerUp/PowerUpsSelectorPanelPortrait.prefab` (guid
`c7f2a4d81b6e4a93b0d5e2f7a8c1d394`; override unico `{2128185475 m_Enabled 0}`). El prefab
horizontal `PowerUpsSelectorPanel.prefab`, `PowerUpSelector.prefab` y `PvPPowerUps.unity` no se
tocaron (0 diff; powerups PASS byte-identico).
Contrato: `Docs/art/screens/lobby.md` (bloque `capture`: 3 tamanos verticales, 2 estados, diff
16/0.005/2.0, **16 probes / 27 entradas**; 11 piezas, 10 nodos + 1 `sprite_fields`, 145
`preserve_docs`, `canvases` scaler `[900, 1900, 0]`).
Herramienta: `Assets/Editor/ArtContract/UiScreenCapture.cs` (**sin cambios de C#**; kit v1.4 =
delta Python en `check_screen.py`/`screen_contract.py` para mapear probes con el escaler del
contrato; `selftest_screen_kit.py` 43/43).
Gate: `python tools/art/check_screen.py --screen lobby --captures`.

Baselines congelados: `Docs/art/verify/lobby/capture/` (6 PNG RGBA 900x1600/900x1900/900x1950):

| Estado | 900x1900 | 900x1600 | 900x1950 |
|---|---|---|---|
| `lobby_profile` | `lobby_profile_900x1900.png` sha256 `12c49a8ea49c50d86eb19788740c1ae496ff2f7afe3ed28c78411ed0fabc02b6` | `lobby_profile_900x1600.png` `e1b5da75f5fefa1ebfbf8e03e6e86dcb4a6c7acfd7edc526fbe5652d00be0d70` | `lobby_profile_900x1950.png` `a47774a0df07eda3992ace3be5b4d78d37e1ddf1a16df24fdd22772a0d4cf5f6` |
| `lobby_countdown` | `lobby_countdown_900x1900.png` `c573bb88998298c739f2bd450fd19437adabfcfd076d53e41473c6d8a66ce5fe` | `lobby_countdown_900x1600.png` `2cc3df70f828f951245d27ed09205a3dcfd8af9291fbe9aeddf1120ea2b56927` | `lobby_countdown_900x1950.png` `8b6841819aa1b9511eba56a8033a4b1b64391a68c779d0eb28840aec8c580ad3` |

Capturas frescas: `Temp/screen-captures/lobby/` (ignorado por git). Sin hashes de captura en
el contrato (DRL-4): la evidencia es tolerancia de diff + probes. Las 6 baselines horizontales
`lobby_*_{1900x900,1600x900,1950x900}.png` se borraron en P3a (supersede). Capturas de Play
(evidencia no gated): `Docs/art/verify/lobby/play-smoke/` (`01_profile.png`,
`02_selector.png`, `03_selector_fill.png`, 900x1900).

## Metodo (kit v1.4: escena vertical, probes en espacio de canvas del contrato)

1. `check_screen.py` v1.4 deriva el espacio de probes de `invariants.canvases[0].scaler =
   [900, 1900, 0]`: `s = W/900 = 1.000` en los 3 tamanos; `left = round(W/2 + x - w/2)`,
   `top = round(H/2 - y - h/2)`. Todos los probes caen dentro del canvas (x `+-450`,
   y `+-800`, safe core 900x1600).
2. `UiScreenCapture.Capture("lobby", true, null)` / `Capture("lobby", false, null)` via Unity
   MCP `execute_code` en edit mode con `Lobby.unity` abierta y limpia (importadas las 7 PNG
   nuevas con `AssetDatabase.ImportAsset(ForceUpdate)`): por estado aplica `show/hide`
   (`lobby_profile`: show `[1077409266, 333017793]`; `lobby_countdown`: show `[1077409266]`,
   hide `[333017793]`), por tamano crea RenderTexture `WxH` enlazada a la camara `1031605171`
   (ScreenSpaceCamera), `ForceUpdateCanvases`, rebuild, verifica TODOS los `AspectRatioFitter`
   activos (backdrop `2084200051` EnvelopeParent 0.5625 en `BG`; **Page del prefab Portrait**
   `6472131163903149296` FitInParent 0.47368422 -> 900x1900 / 757.9x1600 / 900x1900, sin
   `FITTER-NOT-UPDATED`), y `camera.Render()` -> `ReadPixels` -> PNG `<state>_<W>x<H>.png`.
   Nunca `SaveScene`.
3. Baseline: `Capture("lobby", true, null)` = **exit 0** (6 PNG). Fresca:
   `Capture("lobby", false, null)` = **exit 0**; los 6 PNG quedaron **byte-identicos** a los
   baselines (mismos sha256, tabla arriba). `check_screen --captures` = **PASS** (6/6, diff
   0.00% en los 6, 16/16 probes por tamano = 27/27 entradas). Sin `FITTER-NOT-UPDATED` ni PNG
   uniformes.

### Commands

```bash
# En el Editor abierto (Unity 6000.3.10f1) via Unity MCP execute_code:
#   DarkVoid.ArtContract.UiScreenCapture.Capture("lobby", true, null)   -> baseline (exit 0)
#   DarkVoid.ArtContract.UiScreenCapture.Capture("lobby", false, null)  -> frescas (exit 0)
# Gate (estatico + capturas):
python tools/art/check_screen.py --screen lobby --captures
```

## Estados y tamanos

| Estado | Que muestra (edit mode) | Baselines |
|---|---|---|
| `lobby_profile` | Backdrop `ui_lobby_backdrop_01` full-bleed (Layer candidato B, EnvelopeParent 1080/1920=0.5625), logo `GameTitle` (-300,710) 190x38 + placa `ui_lobby_title_plate_01` (0,710) 840x150, halo `ui_lobby_row_halo_01` (0,70) 820x1100 detras, 2 cards `ui_lobby_player_card_left_01` / `_right_01` 336x520 (GridLayout 2 cols, celdas 336x520 spacing 52x0, MiddleCenter; centros reales x -192.5 / +195.5, y 370), avatares `ui_lobby_avatar_left_01` / `_right_01` 224x224 en card-local (0,110) (aros naranja/teal, plasma), TMPs "Player"/"NPC" 44pt plum oscuro en card-local (0,-50) sobre panel bone, burst `ui_lobby_vs_01` 190x190 en (0,320) con TMP "Vs" 80 bone-light encima, countdown rail `ui_lobby_countdown_rail_01` (0,-580) 560x56 + fill sliced `ui_lobby_countdown_fill_01` al 0.65 authored, ready pill `ui_lobby_ready_pill_01` (0,-690) 480x104; velo dim `Filter` Image deshabilitado; sin BG.jpeg/BGProfile/PlayerAvatar/NpcAvatar | `lobby_profile_{900x1900,900x1600,900x1950}.png` |
| `lobby_countdown` | Backdrop, logo + placa, halo completo (sin cards ni burst: `ShowProfile` oculto), rail + fill (0.65) y ready pill. El interior del prefab Portrait (TMP H1 "Elegí tus power-ups", bloque 2x2 de 4 tiles) tiene CanvasGroup alpha 0 serializado y 0 tiles en edit-mode: **no se dibuja** (declarado, AD-15) | `lobby_countdown_{900x1900,900x1600,900x1950}.png` |

| Tamano | Canvas visible (match 0) | Escala | BG rect (fitter) | Probes |
|---|---|---|---|---|
| `900x1900` (authoring, 9:19) | 900 x 1900 | s 1.000000 | 1068.75 x 1900 (recorte lateral 84.375/side) | 16/16 PASS (27/27 entradas) |
| `900x1600` (9:16, safe core) | 900 x 1600 | s 1.000000 | 900 x 1600 (encaje exacto) | 16/16 PASS |
| `900x1950` (9:19.5) | 900 x 1950 | s 1.000000 | 1096.875 x 1950 (recorte lateral 98.4375/side) | 16/16 PASS |

## Que muestran las baselines (inspeccion visual vs `v13/lobby.jpg`)

- `lobby_profile` 1900x1900: backdrop full-bleed con ground plum/ink, swirls/splats
  naranja/magenta/teal en bordes y 4 esquinas, columna central libre (blob 0.015); placa plum
  con contorno ink, acentos magenta (izq) / teal (der) en esquinas bajas y logo
  `MATCHBALLANCE` a la izquierda; halo de elipses punteadas teal/magenta/bone y corchetes
  laterales asomando entre las cards y el bloque selector; dos cards verticales 336x520
  (x -362..-26 / +26..+362, y +110..+630) con capsula plum, rim naranja (izq) / teal (der),
  panel inferior bone con domo curvo, avatar plasma 224x224 en la zona oscura superior y
  nombre "Player" / "NPC" 44pt plum oscuro sobre el panel bone; burst VS naranja/ink en
  (0,320) con el TMP "Vs" 80pt bone-light encima; rail oscuro con rim teal y fill teal/mint al
  0.65 (364u) debajo en (0,-580); ready pill naranja glossy 480x104 con barra placeholder bone
  240x28 en (0,-690). Coincide con la composicion del concepto v13 (mismas piezas y jerarquia;
  el jpg trae "VS" y textos horneados que aqui son TMP vivos; el concepto no tiene panel bone
  en las cards: desviacion declarada para contraste de nombres).
- `lobby_countdown` 1900x1900: backdrop + placa con logo + halo completo (elipses punteadas y
  corchetes laterales magenta/teal) + rail/fill (0.65) + ready pill; sin cards, sin VS, sin
  texto de escena (en edit-mode). Interior del selector Portrait no se dibuja (declarado).
- 900x1600: mismo layout centrado (s 1.000); backdrop 1080x1920 encaja exacto en 900x1600
  (1.2 px fuente/u); placa, halo, cards, avatares, VS, rail/fill y pill dentro del safe core
  (extremos x -420..420, y -742..785; margen >= 30 horizontal, 58 abajo, 15 arriba).
- 900x1900: backdrop recorta 84.375 px por lado (se ve 84.2% del ancho fuente); contenido con
  el mismo tamano en canvas.
- 900x1950: backdrop recorta 98.4375 px por lado (82.1% del ancho); layout centrado; pill a
  ~58u del borde inferior del safe core.
- Fondo/contraste medido: ground (31,8,36) en la banda libre entre halo y rail; blob lateral
  naranja (248,107,8); placa cuerpo (60,38,54); acento magenta (217,19,85); acento teal
  (8,168,176); halo arco teal (19,111,124); rail (35,16,29); fill (44,184,188); ready pill
  (241,121,16) y barra bone (251,230,211); rim cards (244,119,21) / (8,168,176); aros avatar
  (244,118,21) / (10,169,176); VS borde (207,105,17); "Player"/"NPC" plum oscuro
  `(0.176,0.102,0.169)` rgba 4281014829 sobre bone; "Vs" bone-light.

## Probes (16; 27 entradas) y afinado P3

Rect en unidades de canvas centradas; `s = W/900 = 1.000`, asi que los valores son identicos
en los 3 tamanos. Fraccion medida = 900x1900 / 900x1600 / 900x1950.

| # | Estado | Que | rect | rgb | min | fraccion baseline |
|---|---|---|---|---|---|---|
| 1 | both | backdrop ground L (banda libre halo-rail) | `[-220,-520,20,10]` | r 24..64, g 0..28, b 24..56 | 0.80 | 1.000 / 1.000 / 1.000 |
| 2 | both | backdrop ground R (banda libre halo-rail) | `[220,-520,20,10]` | r 24..64, g 0..28, b 24..56 | 0.80 | 1.000 / 1.000 / 1.000 |
| 3 | both | backdrop blob lateral izq naranja | `[-430,520,16,20]` | r 200..255, g 55..130, b 0..45 | 0.80 | 1.000 / 1.000 / 1.000 |
| 4 | both | placa cuerpo central (plum+gloss) | `[-60,758,20,8]` | r 36..70, g 20..50, b 32..64 | 0.90 | 1.000 / 1.000 / 1.000 |
| 5 | both | placa acento magenta esquina baja izq | `[-369,652,14,6]` | r 190..255, g 5..45, b 60..115 | 0.90 | 1.000 / 1.000 / 1.000 |
| 6 | both | placa acento teal esquina baja der | `[368,652,12,6]` | r 0..40, g 140..195, b 145..200 | 0.90 | 1.000 / 1.000 / 1.000 |
| 7 | both | halo arco teal punteado, columna central | `[0,590,20,8]` | r 0..60, g 105..185, b 120..195 | 0.40 | 0.738 / 0.738 / 0.738 |
| 8 | both | rail track oscuro | `[200,-580,24,12]` | r 22..48, g 8..28, b 18..42 | 0.90 | 1.000 / 1.000 / 1.000 |
| 9 | both | fill teal (valor 0.65 authored) | `[-150,-580,24,12]` | r 20..150, g 160..215, b 165..215 | 0.90 | 1.000 / 1.000 / 1.000 |
| 10 | both | ready pill cuerpo naranja (fuera de barra) | `[-180,-690,24,12]` | r 215..255, g 95..150, b 0..45 | 0.90 | 1.000 / 1.000 / 1.000 |
| 11 | both | ready pill barra bone (fuera de highlight) | `[0,-693,40,8]` | r 230..255, g 210..245, b 190..230 | 0.90 | 1.000 / 1.000 / 1.000 |
| 12 | profile | card rim izq naranja | `[-355,400,6,16]` | r 200..255, g 90..150, b 0..45 | 0.65 | 1.000 / 1.000 / 1.000 |
| 13 | profile | card rim der teal | `[355,400,6,16]` | r 0..45, g 140..195, b 145..200 | 0.65 | 1.000 / 1.000 / 1.000 |
| 14 | profile | avatar ring izq naranja (r visible 96..108) | `[-193,581,16,6]` | r 200..255, g 90..150, b 0..47 | 0.80 | 0.990 / 0.990 / 0.990 |
| 15 | profile | avatar ring der teal (r visible 96..108) | `[194,581,16,6]` | r 0..45, g 140..200, b 145..205 | 0.80 | 0.979 / 0.979 / 0.979 |
| 16 | profile | VS borde naranja punta superior | `[0,402,10,8]` | r 200..255, g 90..160, b 0..60 | 0.55 | 0.787 / 0.787 / 0.787 |

Afinado P3 sobre las baselines reales (sin tocar escena ni piezas) respecto del nominal de P1a:

- Probe 1/2 (backdrop ground): el rect nominal `[-+300,-740]` cae sobre los swirls de la
  esquina inferior del candidato B (`0.000` en 900x1600/900x1950); se movio a la banda libre de
  chrome entre halo y rail (`y -520`, `x +-220`, fondo plum `(31,8,36)`) donde el ground es
  estable en ambos estados y los 3 tamanos.
- Probe 3: rango medido sobre candidato B `r 200..255, g 55..130, b 0..45` (mean (248,107,8)).
- Probe 4: rango ampliado a `r 36..70, g 20..50, b 32..64` (la fila superior del rect toca el
  gloss bone .06 y mide (67,45,59); el centro (56,34,51)).
- Probe 5/6: rect movido al interior solido de los acentos (`[-369,652,14,6]` /
  `[368,652,12,6]`) fuera del mini-gloss y de las esquinas redondeadas rx 6 del SVG; el
  nominal `[-403,647]` daba 0.562/0.646 (mezclaba el borde inferior y el gloss).
- Probe 10: rect movido a `[-180,-690,24,12]` fuera de la barra bone; el nominal
  `[-120,-690]` solapaba la barra (0.507).
- Probe 11: rect `[0,-693,40,8]` por debajo del highlight blanco de la barra (1.000; el
  nominal `[0,-690,40,10]` daba 0.900 justo en el borde).
- Probe 12/13: rect `[-+355,400,6,16]` centrado en la banda solida del rim (1.000; el nominal
  `-356/350` daba 0.625 en el rim teal por incluir cuerpo plum).
- Probe 14/15: el SVG del avatar pinta el aro `r 98 w 20` (88..108) y el disco plasma r 96
  encima: el aro visible es `r 96..108`. Probe movido a y 581 (centro del aro visible, 6u) en
  los centros reales de avatar (-192.5/+195.5, 478.5); el nominal `[-+194,575,16,8]` daba
  0.297/0.312 bordeando el plasma.

### Re-medicion S1c — tipografia de marca (2026-12-27)

Baselines regeneradas (3 PNG de `lobby_profile`; `lobby_countdown` x3 queda byte-identica: no
tiene TMPs) tras el rollout tipografico S1c: los 3 TMP de `Lobby.unity` ("Player"
`1619928936` 44pt, "NPC" `2019718525` 44pt, "Vs" `2108906710` 80pt) pasan a `MatchBallance
Display SDF` Regular (`m_fontAsset` `{fileID: 11400000, guid: e8d387e46e6028b44be7d3f70cf99724,
type: 2}`, `m_sharedMaterial` default de marca `{fileID: 2606188074476775290, guid:
e8d387e46e6028b44be7d3f70cf99724, type: 2}`, `m_fontStyle 0` ya era 0), tamanos SIN retune
(44/44/80). El prefab `PowerUpsSelectorPanelPortrait.prefab` (alpha 0, no dibujado en
edit-mode) recibe el mismo swap en sus 3 TMP (46pt). `expected_fields` congela `m_fontAsset` +
`m_sharedMaterial` de marca en los 3 TMP de escena. Re-medidos los 27 probes (81 evaluaciones:
11 "both" x 2 estados + 5 solo profile, x 3 tamanos) sobre las 6 baselines (`min_fraction` por
probe): todos PASS; minimo **0.738** (probes 7 y 18, `min 0.40`); no-1.000: 7/18 = 0.738, 25 =
0.990, 26 = 0.979, 27 = 0.787; los demas 1.000. La tabla de P3 de arriba sigue vigente.

Gate: `check_screen.py --screen lobby --captures` -> `CAPTURES checked (6/6 archivos | 2
estado(s) x 3 tamano(s))`, `RESULTADO PASS (0 hallazgos)`, exit 0.

Glifos (900x1900): "Player" 127x39 px (antes 119x40) y "NPC" 74x30 px (antes 86x30) centrados
en las cards 336x520; "Vs" ocupa el centro del burst como antes; el diff contra la baseline
previa se limita a x 192..688, y 613..678 (nombres + Vs; cards, avatares, halo, slider y pills
identicos). Sin recorte en los 3 altos.

## Negativos (todos fallan como se espera; sandboxes `Temp/lobby-pve/neg` y `negcap` con
`--root`; archivos reales intactos)

### Estaticos (P2; `Temp/lobby-pve/neg/`)

| id | mutacion | resultado |
|---|---|---|
| N1 | GUID v1 BG.jpeg `ed2b35ab...` reinyectado en `BG` Image `1715925115` | exit 1, `WIRE-SPRITE` + `WIRE-LEGACY` + `INVARIANT-EXPECTED &1715925115` |
| N2 | `m_ReferenceResolution {x: 1900, y: 900}` en `1077409270` | exit 1, `INVARIANT-EXPECTED &1077409270` + `INVARIANT-SCALER &1077409266` |
| N3 | sprite de `TitlePlate` (`2084200004`) cambiado al guid del halo | exit 1, `WIRE-SPRITE` + `INVARIANT-EXPECTED &2084200004` |
| N4 | TMP `Vs` (`2108906710`) `m_text: VS` | exit 1, `INVARIANT-EXPECTED &2108906710: m_text` |
| N5 | doc GO `ReadyPill` (`2084200031`) removido de la escena | exit 2, `CONTRACT ... nodes[9].go: GameObject fileID 2084200031 not found in scene` |
| N6 | fill Image `1145754623` `m_Type 1 -> 0` | exit 1, `INVARIANT-EXPECTED &1145754623: m_Type` |
| N7 | GUID v1 BGProfile `72ed9a9c...` reinyectado en card Image `887745631` | exit 1, `WIRE-SPRITE` + `WIRE-LEGACY` + `INVARIANT-EXPECTED &887745631` |
| N8 | `GridLayoutGroup 820838897` `m_ConstraintCount 2 -> 1` | exit 1, `INVARIANT-EXPECTED &820838897: m_ConstraintCount` |
| N9 | guid horizontal `59062c26...` reinyectado en PrefabInstance/stripped (`7700000300/301/302`) | exit 1, `INVARIANT-EXPECTED &7700000300: m_SourcePrefab` + `&7700000301/302: m_CorrespondingSourceObject` |
| N10 | sandbox restaurado | exit 0, `PASS` (0 hallazgos) |

### Captura (P3; `Temp/lobby-pve/negcap/`)

| id | mutacion | resultado |
|---|---|---|
| NC1 | probe 1 con rect `[-220,-1000,20,10]` (fuera de los 3 tamanos) | exit 1, `CAPTURE-PROBE lobby_profile {900x1900,900x1600,900x1950} ... falls outside the ... capture` |
| NC2 | probe 7 (halo) con rgb `[[0,5],[0,5],[0,5]]` | exit 1, `CAPTURE-PROBE ... halo ... actual 0.000` (6 entradas, 3 tamanos x 2 estados) |
| NC3 | fresco `lobby_profile 900x1900` con rect verde 400x400 | exit 1, `CAPTURE-DIFF lobby_profile 900x1900: bad ratio 0.09404 (max 0.0050) | mean abs 7.411 (max 2.00)` |
| NC4 | sandbox restaurado | exit 0, `PASS` (0 hallazgos) |

## Probe edit-mode via MCP (sin Play)

`execute_code` sobre `Lobby.unity` abierta y limpia tras P2 (`AssetDatabase.Refresh` +
`ImportAsset(ForceUpdate)` de las 7 PNG nuevas; `dirty=False`, nunca `SaveScene`):

- `CanvasScaler`: referenceResolution (900, 1900), matchWidthOrHeight 0,
  ScaleWithScreenSize. `Canvas`: ScreenSpaceCamera, Main Camera, plane 100, order 1.
  `LetterBoxer` en YAML `x: 9`, `y: 19` (`referenceMode 0`).
- `BG`: sprite `ui_lobby_backdrop_01`, raycastTarget false, type Simple, preserveAspect true;
  `AspectRatioFitter` EnvelopeParent / 0.5625 / enabled; RT full-stretch.
- `Filter`: Image enabled false; hijos RowHalo, TitlePlate, ShowProfile,
  `PowerUpsSelectorPanelPortrait`, ReadyPill presentes. `Title` es hijo de `Canvas`
  (`GameTitle`, pos (-300,710), 190x38, raycast false).
- `TitlePlate` (0,710) 840x150 `ui_lobby_title_plate_01`; `RowHalo` (0,70) 820x1100
  `ui_lobby_row_halo_01`; `ReadyPill` (0,-690) 480x104 `ui_lobby_ready_pill_01`, sin Button.
- `ShowProfile`: RT full-stretch; `Scroll View` RT (0,370) 780x540 anchors .5;
  `GridLayoutGroup` Horizontal/MiddleCenter, celdas 336x520, spacing 52x0, FixedColumnCount 2,
  padding 50. `Canvas.ForceUpdateCanvases()` en edit mode: Content rect 783x543 (el ancho 783 =
  ScrollRect `m_VerticalScrollbarSpacing -3` pre-existente del prefab legacy: viewport 780+3),
  celdas 336x520 en Content-local (197.5,-271.5) / (585.5,-271.5) -> centros de canvas
  **(-192.5, 368.5) / (+195.5, 368.5)** (offset +1.5 del centro del Content por el ancho 783).
- Cards: `ui_lobby_player_card_left_01` / `_right_01` (preserveAspect false, raycast false);
  avatares (`Profile/Image`) card-local (0,110) 224x224 `ui_lobby_avatar_left_01` /
  `_right_01` (conserva `scaleX=-1`); TMPs "Player" / "NPC" 44pt plum oscuro
  RGBA(0.176,0.102,0.169,1.000) (rgba 4281014829) card-local (0,-50) 300x64 raycast false.
- `VsBurst` (0,320) 190x190 `ui_lobby_vs_01`; TMP "Vs" 80pt bone-light RGBA(0.984,0.902,0.827)
  (0,320) 200x50 raycast false.
- `Slider` (0,-580) 560x56, value 0.65, fill `Fill`, handle `Handle` inactivo; `Fill` anchors
  (0,0)-(0.65,1), `ui_lobby_countdown_fill_01` type **Sliced**; `Background`
  `ui_lobby_countdown_rail_01`.
- Instancia `PowerUpsSelectorPanelPortrait` (hijo de Filter): CanvasGroup alpha 0, 0 tiles
  runtime, TMP "Elegí tus power-ups" presente; `LobbyRules` (1) con `slider` y
  `showPowerUpsInLobby` resueltos; `missingComponents=0`.
- `git status` de `Assets/` sin cambios por abrir/leer; consola sin errores nuevos al abrir.

## Prefab Portrait — probe edit-mode (P2a, sin Play)

`AssetDatabase.LoadAssetAtPath` sobre `PowerUpsSelectorPanelPortrait.prefab` (sin abrir escena;
`missing=0`): root `PowerUpsSelectorPanelPortrait`; CanvasScaler 900x1900 match 0
ScaleWithScreenSize; CanvasGroup alpha 0; Page FitInParent ratio 0.47368422; TMP titulo
"Elegí tus power-ups" **32pt en (0,615) 540x90** raycast false (lobby-titulo 2026-12-31; antes
46pt en (80,710)); `PowerUpsSelector` (0,-50)
620x760; `ScrollRect` vertical=true horizontal=false content=Content; `Content` anchors
(0,1)-(1,1) pivot (0,1); `GridLayoutGroup` Horizontal/MiddleCenter FixedColumnCount count 2,
cell 240x330 spacing 30x30 padding 0; `ConfirmButton` inactivo (225,-448) 340x110 con Button;
`CancelButton` inactivo (-180,-448) 340x110 con Button. `PowerUpsSelectorPanel.prefab`,
`PowerUpSelector.prefab` y `PvPPowerUps.unity`: 0 diff (byte-identicos).

## Smoke Play (honesto: que se observo y que no)

Ruta usada (precedente dev prelude, sin login real): escena `Game.unity` abierta limpia ->
`Tools/MatchBall/Dev/Play From Prelude` -> Enter Play sobre `DevGame` (servicios compuestos) ->
desde `execute_code` en Play: `Time.timeScale = 0.25` y `SceneManager.LoadScene("Lobby")`
(t=19.85 real). Game view del Editor: 900x1900 (portrait) -> canvas 900x1900 == pixelRect
(cam.rect 0,0,1,1): pantalla vertical full-bleed sin banda LetterBoxer.

Observado (tiempo real `Time.realtimeSinceStartup`):

- **Perfil** (`01_profile.png`, t=42.02 congelado a `timeScale=0` tras poll a t=35.34):
  `ShowProfile` activo alpha **1.00**, selector alpha 0.00, 4 tiles runtime ya instanciados en
  Content, TMP H1 "Elegí tus power-ups" presente, `slider.value = 0.650` (valor authored: el
  loop de `LobbyRules` aun no arranca; preview W1). Captura 900x1900: mismo layout que el
  baseline `lobby_profile` (backdrop B, placa + logo, halo, cards/avatares/nombres, VS "Vs",
  rail/fill 0.65 y ready pill).
- **Selector** (`02_selector.png`, t=74.87 congelado): `ShowProfile` inactivo alpha 0.00,
  selector alpha **1.00**, `slider.value = 0.588`, `Fill` anchorMax.x 0.588 (329.4u). En
  runtime: Canvas RT 900x1900, **Page 900x1900** (== canvas), TMP "Elegí tus power-ups" 46pt
  en (80,710) 540x90 sobre la placa (captura de P2a; el 2026-12-31 `lobby-titulo` lo pasa a
  **32pt en (0,615) debajo de la placa**, ver `Docs/art/verify/lobby-titulo/`), **4 tiles**
  240x330 en bloque **2x2** (Content 620x690;
  `anchoredPosition` en Content (175,-165) / (445,-165) / (175,-525) / (445,-525)) con
  contadores **x3 / x3 / x3 / x2** (cubos/bolas de gameplay), `Button` activo en los 4 tiles;
  `ConfirmButton` / `CancelButton` inactivos (`activeInHierarchy=False`); halo, placa+logo y
  ready pill visibles; rail + fill teal/mint creciendo con el slider; sin
  BG.jpeg/BGProfile/PlayerAvatar/NpcAvatar.
- **Fill** (`03_selector_fill.png`, t=101.94 congelado a `timeScale=0` con `slider.value =
  0.750`, `Fill` ancho 419.9u): el fill teal/mint crece con el slider; tile layout 2x2 igual.
- **Auto-avance -> Game**: reanudado `timeScale=1` en t=117.50; a t=123.28 la escena activa es
  `Game` (el loop del slider llego a 1, splash y `LoadScene(5)`); sin intervencion.
- Consola durante Play: **1 x `Exception: Service Commander.ICommandQueue not found`** (ruido
  conocido del prelude dev al cargar Lobby directo; servicio no compuesto por el prelude; ya
  observado en los smokes de lobby/powerups/matching, ajeno a este change, 0 C# tocado); sin
  otros errores en la cola leida tras detener Play. El tiempo real entre llamadas MCP (~5 s
  por `execute_code`) hizo que `02_selector` se congelara en 0.588 y `03_selector_fill` en
  0.750 (en vez de 0.115 y 0.809 nominales): ambas siguen en la fase selector con fill
  creciente visible; se registra el valor real medido.
- Salida de Play: `manage_editor stop`; Editor en edit mode (`playing=False`, `timeScale=1`,
  `Game.unity` dirty=False; luego reabierta `Lobby.unity` limpia para regresiones);
  `git status` de `Assets/` sin cambios. `CiBuild.cs.meta` ya estaba trackeado en main
  (6919b1e); no se toco.

No ejercitado en el smoke (honesto): ruta completa Login -> MainMenu -> Play ->
Matching -> Lobby (requiere backend de login; se entro por prelude dev + load directo, como
matching/powerups); click en tiles/sfx (los tiles son Button activos, seleccion ya cubierta
por powerups sobre el mismo prefab; el Sfx no es audible via MCP); lock de orientacion fisico
(0 C#); countdown numerico (no existe); boton Listo (no existe: ready pill decorativa);
interstitial real de ads (stub del prelude).

## Limitaciones declaradas

- **0 C# runtime**: sin `Screen.orientation`; layout vertical por CanvasScaler 900x1900 match
  0 + LetterBoxer x9 y19 (coincide con el default portrait 900x1900 del Game view -> sin
  banda; en un dispositivo landscape real quedaria el matte del LetterBoxer: limitacion manual
  documentada, 0 C#).
- **Interior del selector fuera de baselines**: el prefab instanciado tiene CanvasGroup alpha
  0 serializado, Confirm/Cancel inactivos y 0 tiles en edit-mode; las baselines cubren
  backdrop, placa+logo, halo, perfil/VS, rail/fill y ready pill. El selector Portrait se
  verifico por invariantes/probe del prefab + smoke Play con capturas.
- **Internos del prefab sin gate**: el contrato de escena no lee valores dentro de
  `PowerUpsSelectorPanelPortrait.prefab`; la colocacion del titulo (32pt en (0,615)) se
  verifico por probe edit-mode + captura Play antes/despues en
  `Docs/art/verify/lobby-titulo/` (no hay gate automatico de esos campos; declarado).
- **Selector Portrait ungated**: el contrato de escena no declara nodos dentro del prefab
  (`targetPrefabId != 0`); `PowerUpsSelectorPanelPortrait.prefab` no tiene contrato de prefab
  propio (precedente powerups). Su estructura queda congelada por `expected_fields` (guids en
  PrefabInstance/stripped docs) y el probe edit-mode/smoke.
- **Slider authored 0.65**: preview de captura (baselines y fase de perfiles, W1). En runtime
  `LobbyRules` escribe `slider.value = delta/5` (0 -> 1) al entrar en la fase de selector;
  durante los 5 s de perfiles el slider muestra 0.65 (observado en `01_profile.png`).
  Cambiarlo a 0 exigiria C#.
- **Ready pill decorativa**: sin boton "Listo" ni countdown numerico; avance automatico 5 s +
  5 s. Desviacion declarada respecto del boton grande del concepto.
- **Sin stat rows**: las cards tienen avatar + nombre; Lobby no tiene stats.
- **Panel bone en cards**: desviacion declarada vs el jpg v13 (cards plum completas) para
  contraste de los nombres TMP vivos: seccion superior plum con zona oscura para el avatar y
  panel inferior bone con domo curvo; nombres en plum oscuro 44pt (~9:1 sobre bone).
- **Aro de avatar visible r 96..108**: el SVG pinta el aro r 98 w 20 y el disco plasma r 96
  encima (el aro queda de 12u visibles); mismo orden que el diseño AD-9.
- **Grid offset +1.5**: el `ScrollRect` legacy trae `m_VerticalScrollbarSpacing -3`, asi que el
  Content mide 783 de ancho (viewport 780+3) y las celdas quedan en x -192.5 / +195.5 en vez
  de -194/+194; se afinaron los probes a los centros reales sin tocar la escena.
- **Fill en `sprite_fields`** (10 nodos + 1 `sprite_fields`, no 11 nodos): Image `1145754623`
  es `m_Type 1` (sliced 28/0/28/0) y `WIRE-TYPE` exige `m_Type 0` en nodos; se declara en
  `invariants.sprite_fields` (pieza referenciada + `INVARIANT-EXPECTED` congela m_Type,
  preserveAspect, raycast y sprite).
- **Backdrop recortado lateralmente** en 900x1900/900x1950 por EnvelopeParent (84.4 / 98.4 px
  por lado); en 900x1600 encaja exacto.
- **Concepto v13**: jpg vertical 562x1000 con textos/"VS" horneados; las piezas son SVG sin
  texto y los TMP vivos ("Player", "NPC", "Vs" y el H1 del prefab) se revisan en baselines y
  smoke.
- **Prefab horizontal**: `PowerUpsSelectorPanel.prefab`, `PowerUpSelector.prefab` y
  `PvPPowerUps.unity` no se tocan (0 diff); la instancia `7700000300` conserva su unico
  override `{2128185475 m_Enabled 0}`.
- **Waves**: v42/v43/v44-verify se preservan como historia; v48 (produccion) y v49-verify
  (capturas) son las waves de este change.

## Regresiones finales

- `python tools/art/selftest_screen_kit.py` -> **PASS 43/43** (kit v1.4 sin cambios).
- `python tools/art/check_screen.py --screen lobby --captures` -> **PASS** (0 hallazgos; 6/6
  capturas, diff 0.00%, 16/16 probes por tamano).
- `python tools/art/check_screen.py --screen <s>` para splash, login, mainmenu, ballpass,
  store, victory, defeat, partida, configuracion, instrucciones, matching y powerups ->
  **PASS** en estatico (12/12); con capturas frescas (`UiScreenCapture.Capture(<s>, false,
  null)` en sus escenas) las 12 dieron **PASS** con PNG frescos **byte-identicos** a sus
  baselines (powerups 6/6 y matching 3/3 verificados ademas por sha256).
- `python tools/art/audit_art_manifest.py` -> **4 violaciones / 2 reglas** (FORMAT-JPG 3,
  MODE-TARGET 1), **ORPHAN 23** (sin cambios; ningun sprite v1 pierde consumidor), **PX 6/6**
  pending sin drift; sin ORPHAN-STALE.
- `python tools/art/selftest_art_gates.py` -> **25 casos / 4 hallazgos** (baseline).
- `python tools/art/check_placeholder_wiring.py` -> **PASS** (0 hallazgos); `--plan` ->
  **PASS**.
- `python tools/art/check_placeholders.py` -> **33 GENERATED, 3 bloqueadas**, 36 filas, **2
  hallazgos** preexistentes (`game_board_zone_veil_01` RGB vs RGBA); sin filas de lobby.
- `python tools/art/check_capture_diff.py --verify-manifest` -> **PASS** (manifiesto 1/1).
- `git diff` acotado: contrato lobby, `Docs/art/ui/lobby/{src,approved}`, piezas
  `Assets/Art/UI/Lobby`, `Assets/Prefabs/PowerUp/PowerUpsSelectorPanelPortrait.prefab(.meta)`,
  `Assets/Scenes/Lobby.unity`, `verify/lobby`, waves v48/v49-verify, `concepts/index.html`,
  `lobby.build.json`, `deliveries-ui-v1.csv` (11 filas lobby); 0 `.cs`, 0 kit, 0
  ProjectSettings, 0 cambios en `PowerUpsSelectorPanel.prefab`/`PowerUpSelector.prefab`/
  `PvPPowerUps.unity` ni otras escenas.

## Wave de verificacion

`Docs/art/evidence/concepts/v49-verify/` (`?v=49` en `concepts/index.html`):
`lobby_profile_900x1900.jpg` (520x1098), `lobby_profile_900x1600.jpg` (520x924),
`lobby_profile_900x1950.jpg` (520x1127), `lobby_countdown_900x1900.jpg`,
`lobby_countdown_900x1600.jpg`, `lobby_countdown_900x1950.jpg`, `lobby_play_profile.jpg`,
`lobby_play_selector.jpg`, `lobby_play_selector_fill.jpg` (520x1098) + `index.html` +
`reuse-notes.md`. Produccion: v48 (`Docs/art/evidence/concepts/v48/`).

### Actualizacion 2026-12-28 (logo del cliente MB)

`ui_lobby_title_plate_01` 286x156 en `[0, 714]` (logo del cliente); GO legacy `Title`
`1080928503` (`GameTitle`) oculto (`inactive_gos`). Baselines de `lobby_profile` y
`lobby_countdown` (6/6) regeneradas; frescas byte-identicas; gate PASS. Probes de placa
retuneados en ambos estados: blanco `[43,704,12,8]` (254,255,254; 1.000), magenta
`[-98,734,12,8]` (242,33,100; 1.000), naranja `[102,748,12,8]` (252,123,24; 0.938).
