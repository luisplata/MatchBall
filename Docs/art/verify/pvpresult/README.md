# PvPResult — gate de captura horizontal (2 estados, kit v1.4, escena nueva `PvPResult.unity`)

Change: **pvp-result** (pantalla `pvpresult`, `art_dir "PvpResult"`, escena nueva
`Assets/Scenes/PvPResult.unity`, buildIndex 7; waves v50 concepto / v51 produccion /
**v52-verify** capturas). Pantalla **Resultado PvP local** en **HORIZONTAL**: dos jugadores
enfrentados (card izq P1 naranja / card der P2 teal) y ganador marcado sin ambiguedad con glow
dorado + corona sobre la card ganadora y velo dim sobre la perdedora. Referencia: design
`sdd/pvp-result/design` (no hay jpg de concepto horizontal previo; el concepto compuesto es
`Docs/art/evidence/concepts/v50/pvpresult_horizontal_concept.png`).
Target: `Assets/Scenes/PvPResult.unity` (modo escena, **135 docs** = 123 + 12 del change
`resultados` en P2a: `TitleText` headline `WINNER` + `BadgeLeft`/`BadgeRight`; escena nueva, 0
altas/bajas en escenas existentes). Contrato: `Docs/art/screens/pvpresult.md` (bloque `capture`:
3 tamanos horizontales, 2 estados, diff 16/0.005/2.0, **34 probes / 50 entradas**; 12 piezas, 16
nodos, 135 `preserve_docs`, 95 `expected_fields`, `canvases` scaler `[1900, 900, 0]`).
Herramienta: `Assets/Editor/ArtContract/UiScreenCapture.cs` (**sin cambios de C#**; kit v1.4 =
delta Python en `check_screen.py`/`screen_contract.py`; `selftest_screen_kit.py` 43/43).
Gate: `python tools/art/check_screen.py --screen pvpresult --captures`.

Baselines congelados: `Docs/art/verify/pvpresult/capture/` (6 PNG RGBA 1900x900 / 1600x900 / 1950x900):

| Estado | 1900x900 | 1600x900 | 1950x900 |
|---|---|---|---|
| `pvpresult_left_wins` | `pvpresult_left_wins_1900x900.png` sha256 `b7a77d30d63114af6150077afe138bfd67fa1cb4a9963d2debed81b1a2282bae` | `pvpresult_left_wins_1600x900.png` sha256 `4cf5680dd6dcb172fdb6208e081130c39cf7c44e00f23e09f9abfbc686af15e1` | `pvpresult_left_wins_1950x900.png` sha256 `0a08e14a34d25cb272b67984d61a75cbce23f4e5189b781cf2f04f604bd32e7a` |
| `pvpresult_right_wins` | `pvpresult_right_wins_1900x900.png` sha256 `e951b7700c9c40e2f5b19cc29da63c0d55c947642298ae032314d20b45edf075` | `pvpresult_right_wins_1600x900.png` sha256 `28ff7642756840cc4a0c60dffb096155365923974c81978ee2b4a6428ddf6441` | `pvpresult_right_wins_1950x900.png` sha256 `33f800c0edfac8ae5c28e4028ea088a511b55f08d6bb97414f35396ba2c37b0c` |

**Refresh 2026-12-21 (change `resultados`)**: las 12 piezas NO cambian; `PvPResult.unity` suma 12
docs TMP (`TitleText` `"WINNER"` 64 pt bone-light en `TitlePlate` + `BadgeLeft`/`BadgeRight`
`"WINNER"` 40 pt ink dentro de `WinnerLeft`/`WinnerRight`, brand font `MatchBallance Display
SDF`) y `PvPResultScreen.cs` suma reveal/guard (0 serializados nuevos). Las 6 baselines se
re-capturaron con `Capture("pvpresult", true, null)` el 2026-12-21 y las 6 frescas
`Capture("pvpresult", false, null)` de la misma sesion quedaron byte-identicas.

Capturas frescas: `Temp/screen-captures/pvpresult/` (ignorado por git). `Capture("pvpresult",
false, null)` = exit 0; los 6 PNG quedaron **byte-identicos** a los baselines (mismos sha256,
diff 0.00%). Sin hashes de captura en el contrato (DRL-4): la evidencia es tolerancia de diff +
probes. Capturas de Play (evidencia no gated): `Docs/art/verify/pvpresult/play-smoke/`
(`01_left_wins.png`, `02_right_wins.png`, `03_after_continue_ballpass.png`,
`04_default_left.png`, `05_p2_via_gamemanager.png`, 900x1900).

## Metodo (kit v1.4: escena horizontal, probes en espacio de canvas del contrato)

1. `check_screen.py` v1.4 deriva el espacio de probes de `invariants.canvases[0].scaler =
   [1900, 900, 0]`: `s = W/1900` = 1.000 (1900x900), 0.842105 (1600x900), 1.026316 (1950x900);
   `left = round(W/2 + (x - w/2)*s)`, `top = round(H/2 - (y + h/2)*s)`. Todos los rects caen
   dentro del canvas visible en los 3 tamanos (x minimo -920, maximo 910; y minimo -432, maximo
   427; safe core 1950x900 -> x +-950, y +-438.46).
2. `UiScreenCapture.Capture("pvpresult", true, null)` / `Capture("pvpresult", false, null)` via
   Unity MCP `execute_code` en edit mode con `PvPResult.unity` limpia (PNG importadas por
   `refresh_unity`): por estado aplica `show/hide` (`pvpresult_left_wins`: show `[1077409266,
   2084700151]`, hide `[2084700191]`; `pvpresult_right_wins`: show `[1077409266, 2084700191]`,
   hide `[2084700151]`), por tamano crea RenderTexture `WxH` enlazada a la camara `1031605171`
   (ScreenSpaceCamera), `ForceUpdateCanvases`, rebuild, verifica el `AspectRatioFitter` activo
   (`2084700005` EnvelopeParent 1.7777778 sobre `BG`; 1900x1068.75 / 1600x900 / 1950x1096.875,
   sin `FITTER-NOT-UPDATED`) y `camera.Render()` -> `ReadPixels` -> PNG `<state>_<W>x<H>.png`.
   Nunca `SaveScene`.
3. Baseline: `Capture("pvpresult", true, null)` = **exit 0** (6 PNG). Fresca:
   `Capture("pvpresult", false, null)` = **exit 0**; los 6 PNG quedaron **byte-identicos** a los
   baselines. `check_screen --screen pvpresult --captures` = **PASS** (6/6, diff 0.00%, 28/28
   probes por tamano = 42/42 entradas). Sin `FITTER-NOT-UPDATED` ni PNG uniformes.

### Commands

```bash
# En el Editor abierto (Unity 6000.3.10f1) via Unity MCP execute_code:
#   DarkVoid.ArtContract.UiScreenCapture.Capture("pvpresult", true, null)   -> baseline (exit 0)
#   DarkVoid.ArtContract.UiScreenCapture.Capture("pvpresult", false, null)  -> frescas (exit 0)
# Gate (estatico + capturas):
python tools/art/check_screen.py --screen pvpresult --captures
```

## Estados y tamanos

| Estado | Que muestra (edit mode) | Baselines |
|---|---|---|
| `pvpresult_left_wins` | Backdrop `ui_pvpresult_backdrop_01` EnvelopeParent (Layer D), LeftCard `ui_pvpresult_player_card_left_01` 440x520 en (-500,0) con rim naranja, AvatarLeft 200x200 en (0,118), NameLeft "Player" 36pt bone-light, ScorePillLeft 240x90 en (0,-180) con ScoreLeft "0" 44pt; RightCard `_right_01` 440x520 en (500,0) con rim teal, AvatarRight, NameRight "Player 2", ScorePillRight "0"; VsBurst `ui_pvpresult_vs_01` 190x190 en (0,60) con TMP "Vs" 80pt; TitlePlate `ui_pvpresult_title_plate_01` 840x150 en (0,352) + logo `GameTitle` 190x38 en (-300,342); Continue `ui_pvpresult_btn_primary_01` 520x140 en (0,-356) con label "Continue" 50pt ink; `WinnerLeft` activo: GlowLeft `ui_pvpresult_winner_glow_01` 600x680 en (-500,0), CrownLeft `ui_pvpresult_crown_01` 150x104 en (-500,262), DimRight `ui_pvpresult_card_dim_01` 440x520 en (500,0). `WinnerRight` oculto | `pvpresult_left_wins_{1900x900,1600x900,1950x900}.png` |
| `pvpresult_right_wins` | Espejo: `WinnerRight` activo con GlowRight 600x680 en (500,0), CrownRight 150x104 en (500,262) y DimLeft 440x520 en (-500,0); `WinnerLeft` oculto. Resto identico | `pvpresult_right_wins_{1900x900,1600x900,1950x900}.png` |

| Tamano | Canvas visible (match 0, s = W/1900) | Escala | BG rect (fitter 1.7777778) | Probes |
|---|---|---|---|---|
| `1900x900` (authoring, 19:9) | 1900 x 900 | s 1.000000 | 1900 x 1068.75 (recorte 84.375 arriba/abajo) | 28/28 PASS (42/42 entradas) |
| `1600x900` (16:9, safe core) | 1900 x 1068.75 | s 0.842105 | 1600 x 900 (encaje exacto) | 28/28 PASS |
| `1950x900` (19.5:9) | 1900 x 876.92 | s 1.026316 | 1950 x 1096.875 (recorte 98.44 arriba/abajo) | 28/28 PASS |

## Que muestran las baselines (inspeccion visual vs `v50/pvpresult_horizontal_concept.png`)

- **Headline y badge (2026-12-21)**: encima de la placa, a la derecha del logo, el TMP **"WINNER"**
  64 pt bone-light `#FBE6D3` (brand font; glifo ~233x45u centrado en canvas `(80, 352)`, dentro
  de la zona libre px 230..770, contraste 12.8:1 sobre plum); sobre la tarjeta ganadora, el badge
  TMP **"WINNER"** 40 pt ink `#1A0E10` en `(+-500, -286)` (dentro de `WinnerLeft`/`WinnerRight`):
  solo el lado ganador lo muestra; el lado perdedor queda con backdrop ground en esa zona (sin
  badge). Contraste medido del badge sobre la banda del aura (medicion P3, baselines 1900/1600/
  1950): ink `(27,14,16)` vs fondo en la banda del glifo: medio ~3.0-3.2:1 (umbral AA de texto
  grande = 3:1; 40 pt bold), ~5.4:1 en el cuarto claro (p75) y ~9:1 en el 20% mas claro; la
  franja superior del glifo toca la zona oscura de la banda (p25 ~1.4:1). Se mantiene ink segun
  design R4 (large/bold 40 pt sobre aura) y se documenta la medicion; legible en las 6 baselines.
- `pvpresult_left_wins` 1900x900: backdrop D full-bleed (ground plum/ink, swirls magenta/
  naranja/teal/plum-violeta en bordes y esquinas; centro calmo), placa plum con acentos magenta
  (izq) / teal (der), logo `MATCHBALLANCE` cian a la izquierda y TMP "WINNER" 64 pt bone-light a
  la derecha; card izq 440x520 con rim naranja,
  interior oscuro plano, avatar plasma 200x200 con aro naranja, TMP "Player" bone-light 36pt y
  score pill oscura con rim bone y digito "0"; card der con rim teal, aro teal, "Player 2" y "0"
  bajo velo dim (se ve oscurecida, ~alpha 0.62); burst VS 190x190 ink/borde naranja/nucleo
  naranja-magenta con slashes bone y TMP "Vs" 80pt bone-light encima; aura dorada en marco
  alrededor de la card izq (banda + rayos + rim `#FFE27A`) con corona dorada (3 puntas + bolas,
  banda y gemas) sobre el borde superior de la card izq; pill naranja glossy "Continue" 50pt
  ink al pie. El ganador es inequivoco: card izq encendida con corona/aura, card der velada.
- `pvpresult_right_wins` 1900x900: espejo exacto (corona/aura sobre la card der, velo sobre la
  izq; rim teal encendido en la der, rim naranja oscurecido en la izq; badge "WINNER" dentro de
  `WinnerRight` en `(500, -286)` y sin badge en la izq).
- 1600x900: backdrop encaja exacto; layout centrado (s 0.842).
- 1900x900 / 1950x900: backdrop recorta 84.4 / 98.4 unidades arriba y abajo (EnvelopeParent
  cover); el contenido cabe en el safe core (x -800..800, y -426..427; margen vertical >= 11.46,
  horizontal >= 150).
- Textos vivos (TMP): "Player", "Player 2", "0", "0", "Vs", "Continue", logo GameTitle; ningun
  texto horneado en piezas.
- Orden z verificado en baseline: la placa tapa el aura en el solape (x -420..-200, y 277..340)
  y el logo queda legible sobre la placa; el velo tapa toda la card perdedora.
- Comparado con el concepto compuesto v50: mismas piezas, posiciones y estado `left_wins`; la
  compuesta no dibuja TMP (se revisan aqui y en el smoke) y coincide en glow/corona/velo.

## Probes (34; 50 entradas) y afinado P3

Rect en unidades de canvas centradas (`s = W/1900`); fraccion medida = minimo entre los estados
que evalua cada probe ("both" = ambos estados) para cada tamano (1900 / 1600 / 1950). Probes
1-28 = pvp-result (2026-12-20, sin cambios de rect/rango tras el refresh: re-medidos en las
baselines nuevas y dan los mismos valores); probes 29-34 = `resultados` (2026-12-21, tabla 2).

| # | Estado | Que (why) | rect (canvas) | rgb (min..max por canal) | min_fraction | fraccion medida (1900 / 1600 / 1950) |
|---|---|---|---|---|---|---|
| 1 | both | backdrop ground plum-ink entre card izq y VS (medido (31,6,36) sd 1 en ambos estados) | `[-150, 100, 30, 12]` | `[[25, 39], [3, 11], [29, 44]]` | 0.9 | 1.000 / 1.000 / 1.000 |
| 2 | both | backdrop ground plum-ink entre VS y card der (medido (31,6,36)) | `[150, 100, 30, 12]` | `[[25, 39], [3, 11], [29, 44]]` | 0.9 | 1.000 / 1.000 / 1.000 |
| 3 | both | backdrop ground plum-ink entre VS y Continue (medido (31,6,36)) | `[0, -110, 40, 20]` | `[[25, 39], [3, 11], [29, 44]]` | 0.9 | 1.000 / 1.000 / 1.000 |
| 4 | both | backdrop esquina sup-izq naranja (medido (244,115,13) sd 7) | `[-920, 415, 20, 14]` | `[[215, 255], [85, 145], [0, 40]]` | 0.85 | 0.982 / 0.989 / 0.993 |
| 5 | both | backdrop esquina sup-der plum-violeta (medido (103,61,124) sd 1) | `[900, 420, 20, 12]` | `[[85, 125], [45, 80], [100, 145]]` | 0.9 | 1.000 / 1.000 / 1.000 |
| 6 | both | backdrop esquina inf-izq teal (medido (12,127,141) sd 6) | `[-900, -425, 20, 10]` | `[[0, 45], [95, 160], [105, 175]]` | 0.85 | 1.000 / 1.000 / 1.000 |
| 7 | both | placa titulo cuerpo plum central (medido (50,32,47) sd 1) | `[-60, 352, 30, 12]` | `[[40, 62], [22, 42], [36, 58]]` | 0.9 | 1.000 / 1.000 / 1.000 |
| 8 | both | placa acento magenta izq (medido (217,20,86) sd 1) | `[-390, 293, 24, 4]` | `[[190, 245], [8, 40], [65, 110]]` | 0.9 | 1.000 / 1.000 / 1.000 |
| 9 | both | placa acento teal der (medido (8,170,177) sd 2) | `[380, 293, 24, 4]` | `[[0, 35], [145, 195], [150, 200]]` | 0.9 | 1.000 / 1.000 / 1.000 |
| 10 | both | score pill izq cuerpo oscuro plano fuera del digito (medido (36,20,31) sd 1) | `[-560, -180, 30, 14]` | `[[26, 46], [12, 30], [22, 40]]` | 0.9 | 1.000 / 1.000 / 1.000 |
| 11 | both | score pill der cuerpo oscuro plano fuera del digito (medido (35,21,30) sd 1) | `[530, -180, 30, 14]` | `[[26, 46], [12, 30], [22, 40]]` | 0.9 | 1.000 / 1.000 / 1.000 |
| 12 | both | VS burst punta superior borde naranja (medido (219,108,16)) | `[0, 142, 10, 8]` | `[[185, 255], [75, 155], [0, 45]]` | 0.45 | 0.850 / 0.857 / 0.850 |
| 13 | both | Continue pill cuerpo naranja (medido (234,112,12) sd 2) | `[-180, -356, 30, 16]` | `[[210, 255], [92, 132], [2, 30]]` | 0.9 | 1.000 / 1.000 / 1.000 |
| 14 | both | Continue pill gloss bone superior (medido (248,172,94) sd 18/32) | `[-170, -320, 30, 8]` | `[[225, 255], [135, 200], [55, 130]]` | 0.55 | 0.846 / 0.834 / 0.835 |
| 15 | pvpresult_left_wins | card izq rim naranja encendido (medido (243,117,21) sd 2/1/0) | `[-712, 0, 4, 14]` | `[[215, 255], [95, 140], [5, 40]]` | 0.9 | 1.000 / 1.000 / 1.000 |
| 16 | pvpresult_left_wins | avatar izq aro naranja encendido (medido (243,116,24) sd 6/2/3) | `[-594, 116, 6, 8]` | `[[215, 255], [95, 140], [8, 45]]` | 0.85 | 1.000 / 1.000 / 1.000 |
| 17 | pvpresult_left_wins | glow ganador izq banda dorada superior (medido (212,162,52) sd 29/25/3; en right_wins ground (33,7,37)) | `[-650, 300, 30, 16]` | `[[170, 255], [120, 200], [15, 90]]` | 0.6 | 0.875 / 0.923 / 0.907 |
| 18 | pvpresult_left_wins | corona dorada sobre card izq (medido (250,186,44) sd 1; en right_wins velada (112,54,20)) | `[-514, 250, 28, 10]` | `[[225, 255], [160, 210], [20, 70]]` | 0.9 | 1.000 / 0.991 / 0.994 |
| 19 | pvpresult_left_wins | velo dim sobre card der: rim teal oscurecido (medido (27,73,80) sd 8/5/5; sin velo (8,169,176)) | `[712, 0, 4, 14]` | `[[15, 42], [55, 92], [62, 100]]` | 0.8 | 1.000 / 1.000 / 1.000 |
| 20 | pvpresult_left_wins | velo dim sobre card der: cuerpo oscurecido (medido (31,16,24) sd 0; sin velo (38,23,37)) | `[640, 190, 30, 16]` | `[[27, 34], [13, 19], [20, 28]]` | 0.9 | 1.000 / 1.000 / 1.000 |
| 21 | pvpresult_left_wins | digito bone '0' en score pill izq (TMP 44pt bone-light; bbox glifo 20x31u en (-500,-180), medido ~0.23) | `[-501, -180, 26, 36]` | `[[185, 255], [165, 245], [145, 235]]` | 0.18 | 0.235 / 0.239 / 0.243 |
| 22 | pvpresult_right_wins | card der rim teal encendido (medido (8,169,176) sd 0/0/0) | `[710, 0, 4, 14]` | `[[0, 35], [145, 195], [150, 200]]` | 0.9 | 1.000 / 1.000 / 1.000 |
| 23 | pvpresult_right_wins | avatar der aro teal encendido (medido (9,169,176) sd 1/2/2) | `[594, 116, 6, 8]` | `[[0, 35], [145, 195], [150, 200]]` | 0.85 | 1.000 / 1.000 / 1.000 |
| 24 | pvpresult_right_wins | glow ganador der banda dorada superior (espejo; medido igual que el izq) | `[650, 300, 30, 16]` | `[[170, 255], [120, 200], [15, 90]]` | 0.6 | 0.875 / 0.923 / 0.923 |
| 25 | pvpresult_right_wins | corona dorada sobre card der (medido (250,186,44) sd 1) | `[514, 250, 28, 10]` | `[[225, 255], [160, 210], [20, 70]]` | 0.9 | 1.000 / 0.991 / 0.994 |
| 26 | pvpresult_right_wins | velo dim sobre card izq: rim naranja oscurecido (medido (110,55,26) sd 5/6/7; sin velo (243,117,21)) | `[-712, 0, 4, 14]` | `[[90, 135], [35, 80], [8, 45]]` | 0.8 | 1.000 / 1.000 / 1.000 |
| 27 | pvpresult_right_wins | velo dim sobre card izq: cuerpo oscurecido (medido (32,16,24) sd 0; sin velo (40,23,36)) | `[-670, 190, 30, 16]` | `[[28, 35], [13, 20], [20, 28]]` | 0.9 | 1.000 / 1.000 / 1.000 |
| 28 | pvpresult_right_wins | digito bone '0' en score pill der (TMP 44pt bone-light; bbox glifo 20x31u en (500,-180), medido ~0.23) | `[501, -180, 26, 36]` | `[[185, 255], [165, 245], [145, 235]]` | 0.18 | 0.235 / 0.236 / 0.242 |


Afinado P3 sobre las baselines reales (sin tocar escena ni piezas):

- Probe 8/9 (acentos de placa): rect nominal y 294/6 tocaba el borde inferior del rect del
  acento (sd g 33) -> movido a y 293 h 4 (solido `(217,20,86)` / `(8,170,177)`).
- Probe 12 (VS): tip del burst en (0,142) 10x8 (misma geometria que el probe de VS de
  lobby/matching a y 402 con burst en 320); fraccion 0.85 por el polygon estrellado.
- Probe 14 (gloss Continue): 0.834-0.846 por el degrade del gloss; min 0.55.
- Probe 17/24 (glow): banda dorada superior del aura fuera de la placa: `[-+650, 300, 30, 16]`
  (medido `(212,162,52)` en el estado ganador; `(33,7,37)` en el otro estado, por lo que
  distingue el estado ganador) — min 0.60.
- Probe 19/26 (velo sobre rim): en el estado perdedor el rim teal medido es `(27,73,80)` y el
  naranja `(110,55,26)` (vs `(8,169,176)` / `(243,117,21)` sin velo); distingue el velo.
- Probe 20/27 (velo sobre cuerpo): cuerpo oscurecido `(31,16,24)` vs `(38,23,37)` sin velo.
- Probe 21/28 (digito): el glifo "0" 44pt cubre 20x31u en (-500,-180); rect 26x36 centrado en
  el glifo da ~0.235 de pixeles bone (min 0.18). El probe 1-3 (ground) usa la banda central
  libre `(31,6,36)`.

Probes de `resultados` (2026-12-21; rects provisionales de P2a, `min_fraction` fijado en P3 =
minimo medido - 0.08):

| # | Estado | Que (why) | rect (canvas) | rgb (min..max por canal) | min_fraction | fraccion medida (1900 / 1600 / 1950) |
|---|---|---|---|---|---|---|
| 29 | both | placa titulo cuerpo plum en la zona libre px 230..770 a la derecha del headline (sin glifos; medido del raster (50,32,47) sd 1) | `[250, 352, 40, 16]` | `[[40, 62], [22, 43], [37, 58]]` | 0.9 | 1.000 / 1.000 / 1.000 |
| 30 | both | cobertura de tinta bone-light `#FBE6D3` del headline TMP `"WINNER"` 64 pt (glifo ~233x45u en (80,352)) | `[80, 352, 300, 60]` | `[[239, 255], [218, 242], [199, 223]]` | 0.20 | 0.2882 / 0.2801 / 0.2850 |
| 31 | pvpresult_left_wins | cobertura de tinta ink `#1A0E10` del badge TMP `"WINNER"` 40 pt en `WinnerLeft` (-500,-286) sobre la banda del aura (glifo ~146x29u) | `[-500, -286, 300, 36]` | `[[14, 38], [2, 28], [4, 28]]` | 0.09 | 0.1829 / 0.1802 / 0.1794 |
| 32 | pvpresult_right_wins | cobertura de tinta ink del badge `"WINNER"` en `WinnerRight` (500,-286) (espejo) | `[500, -286, 300, 36]` | `[[14, 38], [2, 28], [4, 28]]` | 0.09 | 0.1820 / 0.1806 / 0.1789 |
| 33 | pvpresult_left_wins | lado perdedor (der) sin badge: backdrop ground plum-ink en (500,-286) (el ink (26,14,16) queda fuera del rango por B=16 < 26) | `[500, -286, 60, 16]` | `[[21, 42], [0, 17], [26, 46]]` | 0.9 | 1.000 / 1.000 / 1.000 |
| 34 | pvpresult_right_wins | lado perdedor (izq) sin badge: backdrop ground plum-ink en (-500,-286) | `[-500, -286, 60, 16]` | `[[21, 42], [0, 17], [26, 46]]` | 0.9 | 1.000 / 1.000 / 1.000 |

- El probe 31/32 (badge) usa solo la banda del glifo bajo la tarjeta (`y -304..-268`, 36u de
  alto): el rect completo 360x72 incluiria el contorno ink de la tarjeta y mezclaria senales.
  El 33/34 elige 60x16 en el centro del badge ausente: ground `(31,7,36)` (rango +-10..11) que
  excluye el ink del badge; con el estado espejo (badge en el lado equivocado) ese rect ve glow
  dorado + ink y falla (ver negativos N10).
- El probe 7 viejo (`[-60, 352, 30, 12]`, plum de la placa) sigue a la izquierda del glifo (el
  glifo arranca en x ~-40) y da 1.000 en ambos estados; el 29 lo complementa del lado derecho.
- Los probes 1-28 se re-midieron sobre las 6 baselines nuevas: mismos valores que la tabla 1
  (probe 4/24 0.9821-0.9929, 12 0.850-0.857, 14 0.834-0.846, 17/24 0.875-0.923, 18/25 0.991-
  0.994, 21/28 0.235-0.243, resto 1.000).

### Re-medicion S1b — tipografia de marca (2026-12-27)

Baselines regeneradas (6 PNG) tras el rollout tipografico S1b: los 6 TMP de `PvPResult.unity`
pasan a `MatchBallance Display SDF` Regular (`m_fontAsset` `{fileID: 11400000, guid:
e8d387e46e6028b44be7d3f70cf99724, type: 2}`, `m_sharedMaterial` default de marca `{fileID:
2606188074476775290, guid: e8d387e46e6028b44be7d3f70cf99724, type: 2}`, `m_fontStyle 0`).
`expected_fields` congela `m_fontAsset` + `m_sharedMaterial` de marca en `2084700074`/`0064`/
`0124`/`0114`/`0244`/`0144`; los 3 TMP de `resultados` (`2084700304`/`0314`/`0324`) ya eran de
marca y no cambian. Tamanos 36/44/36/44/80/50 y autoajuste sin retune. Re-medidos los 34 probes
sobre las 6 baselines nuevas: todos PASS (holgura minima +0.080 sobre `min_fraction`, probe 30
a 1600x900). Las tablas 1/2 siguen vigentes salvo los probes del digito: 21 = 0.427/0.421/
0.423 y 28 = 0.427/0.425/0.424 (antes 0.235-0.243) porque el "0" de marca es mas grueso (glifo
23x33 u en (500,-180)); `min_fraction 0.18` se mantiene. Resto de probes sin cambio (4 =
0.982/0.989/0.993, 12 = 0.850/0.857/0.850, 14 = 0.846/0.834/0.835, 17/24 0.875-0.923, 18/25
0.991-0.994, 30-32 = 0.288/0.280/0.285 y 0.183/0.180/0.179, resto 1.000).

Gate: `check_screen.py --screen pvpresult --captures` -> `CAPTURES checked (6/6 archivos | 2
estado(s) x 3 tamano(s))`, `RESULTADO PASS (0 hallazgos)`, exit 0.

Glifos medidos en 1900x900 (antes con LiberationSans): "Player" 106x35 u (centro 449.5,523),
"Player 2" 138x35 u (1449.5,523), "0" 23x33 u (449,629 / 1449,629), "Continue" 200x38 u
(949.5,805.5), "Vs" 85x59 u (948,389); el autoajuste queda en 36 (nombres) y 44 (scores), sin
reduccion ni desborde en los 3 tamanos horizontales.

## Negativos (todos fallan como se espera; sandboxes `Temp/pvp-result/neg` y `negcap` con `--root`; archivos reales intactos)

### Estaticos (P2; `Temp/pvp-result/neg/`)

| id | mutacion | resultado |
|---|---|---|
| N1 | GUID v1 `BG.jpeg` `ed2b35ab...` reinyectado en BG Image `2084700004` | exit 1, `WIRE-SPRITE` + `WIRE-LEGACY` + `INVARIANT-EXPECTED &2084700004` |
| N2 | `m_ReferenceResolution {x: 900, y: 1900}` en `1077409270` | exit 1, `INVARIANT-SCALER &1077409266` + `INVARIANT-EXPECTED &1077409270` |
| N3 | sprite de TitlePlate `2084700024` cambiado al guid de VS | exit 1, `WIRE-SPRITE` + `INVARIANT-EXPECTED &2084700024` |
| N4 | TMP VsText `2084700144` `m_text: Vs` -> `VS` | exit 1, `INVARIANT-EXPECTED &2084700144: m_text` |
| N5 | doc GO Continue `2084700231` removido de la escena | exit 2, `CONTRACT ... nodes[15].go: GameObject fileID 2084700231 not found in scene` |
| N6 | LetterBoxer `1031605174` `x: 19` -> `9` | exit 1, `INVARIANT-EXPECTED &1031605174: x` |
| N7 | GUID v1 `BGProfile` `72ed9a9c...` reinyectado en card izq Image `2084700034` | exit 1, `WIRE-LEGACY` + `WIRE-SPRITE` + `INVARIANT-EXPECTED &2084700034` |
| N8 | `WinnerLeft` `2084700151` `m_IsActive: 0` -> `1` | exit 1, `INVARIANT-INACTIVE &2084700151` + `INVARIANT-EXPECTED` |
| N9 | Button `2084700235` targetGraphic `2084700234` -> `2084700232` | exit 1, `WIRE-BUTTON-TARGET` + `INVARIANT-EXPECTED` |
| N10 | TMP Label `2084700244` `m_fontSize: 50` -> `60` | exit 1, `WIRE-LABEL-FONTSIZE` + `INVARIANT-EXPECTED` |
| N11 | sandbox restaurado | exit 0, `PASS` (0 hallazgos) |

### Captura (P3; `Temp/pvp-result/negcap/`)

| id | mutacion | resultado |
|---|---|---|
| NC1 | probe 1 con rect `[-2000, 100, 100, 12]` | exit 1, `CAPTURE-PROBE pvpresult_left_wins {1900x900,1600x900,1950x900} ... falls outside the ... capture` |
| NC2 | probe 8 (placa magenta) con rgb `[[0,5],[0,5],[0,5]]` | exit 1, `CAPTURE-PROBE ... actual 0.000` |
| NC3 | fresco `pvpresult_left_wins 1900x900` con rect verde 400x400 | exit 1, `CAPTURE-DIFF pvpresult_left_wins 1900x900: bad ratio 0.01173 (max 0.0050) | mean abs 0.948 (max 2.00)` |
| NC4 | sandbox restaurado | exit 0, `PASS` (0 hallazgos) |

### Negativos `resultados` (2026-12-21; sandbox `Temp/neg-resultados/` con `--root`; archivos reales intactos)

| id | mutacion | resultado |
|---|---|---|
| NR1 | TMP headline `2084700304` `m_fontAsset` brand SDF `e8d387...` -> LiberationSans `8f586378...` | exit 1, `INVARIANT-EXPECTED &2084700304: m_fontAsset expected {fileID: 11400000, guid: e8d387...}, actual {fileID: 11400000, guid: 8f586378...}` |
| NR2 | RT `BadgeLeft` `2084700312` `m_Father` `2084700152` (WinnerLeft) -> `2084700192` (WinnerRight) | exit 1, `INVARIANT-EXPECTED &2084700312: m_Father expected {fileID: 2084700152}, actual {fileID: 2084700192}` |
| NR3 | GUID legacy `ed2b35ab...` (BG.jpeg) reinyectado en `PvPResult.unity` | exit 1, `WIRE-LEGACY: forbidden legacy guid ed2b35ab... expected 0 occurrences ... actual 1` |
| NR4 | probe 29 (cuerpo plum a la derecha del headline) movido a `[80,352,40,16]` (encima de los glifos) | exit 1, 6 `CAPTURE-PROBE` (both x 3 tamanos; `actual` < 0.9) |
| NR5 | frescas `left_wins` reemplazadas por las `right_wins` (badge en el lado equivocado) | exit 1, 30 hallazgos: `CAPTURE-DIFF` (`bad ratio 0.246 | mean abs 15.9`) + `CAPTURE-PROBE` (badge izq 0.000, ground perdedor, etc.) |
| NR6 | sandbox restaurado | exit 0, `PASS` (0 hallazgos) en los 3 screens |

## Probe edit-mode via MCP (sin Play)

`execute_code` sobre `PvPResult.unity` abierta y limpia tras P2:
`CanvasScaler` ScaleWithScreenSize res (1900,900) match 0; `Canvas` ScreenSpaceCamera camara
"Main Camera" plane 100 order 1; `LetterBoxer` x 19 y 9; EventSystem con 3 componentes;
`Rules` con `PvPResultScreen` y referencias resueltas: `continueButton=Continue`,
`winnerLeft=WinnerLeft`, `winnerRight=WinnerRight`, `nameLeft=NameLeft`, `scoreLeft=ScoreLeft`,
`scoreRight=ScoreRight`; TMPs NameLeft "Player" 36 autosize 20..36 raycast false bone-light,
NameRight "Player 2" idem, VsText "Vs" 80 raycast false bone-light, Label "Continue" 50 ink;
`WinnerLeft`/`WinnerRight` inactivos con 3 hijos cada uno; `Title` pos (-300,342) sprite
GameTitle; `Continue` Button targetGraphic Continue, 0 persistent calls, Image raycast true,
pos (0,-356); `m_Children` de Canvas: `BG,LeftCard,RightCard,VsBurst,WinnerLeft,WinnerRight,
TitlePlate,Title,Continue`; `missingComponents=0`; escena `dirty=False`; buildIndex 7.

Refresh `resultados` (P2a/P3a, 2026-12-21; verificado por los gates y las capturas): `TitleText`
(`2084700301-304`) hijo de `TitlePlate` RT `2084700022` (`m_Children [2084700302]`) en
`(80,0)` 520x110, TMP `"WINNER"` 64 pt bone-light brand SDF autosizing 0 raycast 0;
`BadgeLeft`/`BadgeRight` (`2084700311-314` / `2084700321-324`) hijos de `WinnerLeft`/
`WinnerRight` en `(-+500,-286)` 360x72, TMP `"WINNER"` 40 pt ink brand SDF; `WinnerLeft`/
`WinnerRight` siguen `m_IsActive 0` en disco (badges `m_IsActive 1`, heredan el apagado);
`continueButton` interactable 1 en el YAML (solo `Awake` lo apaga en runtime); doc `2084700253`
`PvPResultScreen` con sus 6 refs intactas (0 serializados nuevos); 135 docs, 0 scripts faltantes,
escena `dirty=False` tras las capturas.

## Smoke Play (honesto: que se observo y que no)

Ruta usada (precedente dev prelude, sin login real): escena `Game.unity` abierta limpia ->
`Tools/MatchBall/Dev/Play From Prelude` -> Enter Play sobre `DevGame` (servicios compuestos)
-> desde `execute_code` en Play con `Time.realtimeSinceStartup`.

1. **PvPPowerUps en Play**: `SceneManager.LoadScene("PvPPowerUps")` (t=30.02). Start corre
   `Screen.orientation = LandscapeLeft` y la presentacion (perfil -> selector); boton
   `Cancel` por su camino real: `GoTo("MainMenu")` por reflexion -> `_isNavigating=True`,
   llama `Screen.orientation = Portrait`, splash 1.5 s y a t=69.08 la escena activa es
   `MainMenu`. (El boton fisico no se clickeo; `GoTo` es el mismo metodo publico que usan
   Confirm y Cancel.)
2. **P1 gana, flujo real `ResolveGameOver`**: `PlayerPrefs LocalPvP="1"` + load `Game` ->
   `gm.IsLocalPvP()=True`, `LocalPvP` limpiado (`''`), P1=`Player`, P2=`HumanP2Player`,
   `orientation=Portrait`. Monedas sembradas 100/40 (`_coins` por reflexion) ->
   `ResolveGameOver(new WinResult(p1,p2))`: `PvPWinner='1'`, `PvPScoreLeft='100'`,
   `PvPScoreRight='40'`, `LocalPvP=''`, `gameOverPanel/youWinPanel active=False`,
   `_isGameOver=True`, splash -> `PvPResult` activa (t=56.06): claves consumidas y limpiadas
   (`''`), `WinnerLeft` activo / `WinnerRight` inactivo, `nameL='Player'` (fallback de
   `session.playerName` vacio en prelude), `nameR='Player 2'`, scores `100` / `40`
   (`01_left_wins.png`).
3. **Continue**: `continueButton.onClick.Invoke()` x2 -> `_isNavigating=True` (segundo toque
   ignorado), splash 1.5 s y a t=88.86 la escena activa es **`BallPass`** (`03_after_continue_
   ballpass.png`), claves vacias; sin `AddMatchGold` ni `AddExperience` (el codigo de
   `PvPResultScreen` no los referencia; la billetera no cambia).
4. **PvPWinner="2" directo**: `PlayerPrefs PvPWinner=2, PvPScoreLeft=13, PvPScoreRight=27` +
   load `PvPResult`: `WinnerRight` activo / `WinnerLeft` inactivo, scores `13` / `27`, claves
   limpiadas (`02_right_wins.png`).
5. **Sin flags (default)**: load `PvPResult` con claves vacias: `WinnerLeft` activo,
   `WinnerRight` inactivo, scores authored `0` / `0` (`04_default_left.png`).
6. **P2 gana via GameManager**: `LocalPvP="1"` + load `Game`, monedas 7/9,
   `ResolveGameOver(new WinResult(p2,p1))`: `PvPWinner='2'`, scores `7` / `9`, paneles
   inactivos, `PlayMusic("music_lose")` pedida; a t=175.36 `PvPResult` con `WinnerRight` activo
   y scores `7` / `9` (`05_p2_via_gamemanager.png`).
7. **Hallazgo corregido en P3**: la primera version de `PvPResultScreen` no levantaba el
   splash opaco con el que `GameManager.ResolveGameOver` carga la escena (todos los destinos
   de `ShowSplashScreen` llaman `HideSplashScreen` en su arranque: PvPPowerUps/ LobbyRules/
   MatchingScene/ BallPassRules/ GameManager/ MainMenuRules). El primer smoke mostro la pantalla
   tapada; se agrego `Start { HideSplashScreen(); }` (commit `fix(ui): lift splash on PvP result
   screen`) y el smoke se repitio completo (observaciones de arriba).
8. **Orientacion (honesto)**: en el Editor de Windows `Screen.orientation` es no-op: se
   verifico `before=Portrait`, asignar `LandscapeLeft` y leer `afterLandscape=Portrait`. Por
   eso el lock LandscapeLeft en `PvPPowerUpsScreen.Start`, `GameManager.ResolveGameOver` y
   `PvPResultScreen.Awake`, y la restauracion `Portrait` en `GoTo` y `OnContinue`, se verifican
   por codigo/compilacion y quedan como **prueba manual en dispositivo**. El Game view del
   Editor (900x1900) muestra la escena horizontal como banda 19:9 letterboxeada por el
   `LetterBoxer` (capturas de smoke).
9. Consola en Play: ruido conocido del prelude dev (`Service Commander.ICommandQueue not
   found`, `Error getting rewards, load dummys: Service IRewardFactoryService not found` al
   cargar `BallPass` directo) y `[MachinePlayer] ...`; ningun error de `PvPResultScreen` ni de
   `PvPPowerUpsScreen`/`GameManager` nuevo. Salida: edit mode, `timeScale=1`, escena `Game`
   abierta limpia (`dirty=False`), `git status` de `Assets/` solo con los archivos del change.

No ejercitado en el smoke (honesto): ruta completa Login -> MainMenu -> PlayLocalPvP ->
PvPPowerUps -> Confirm -> Game (requiere backend de login; se entro por prelude dev y se
ejercitaron `GoTo`, `ResolveGameOver` y `PvPResultScreen` reales); click fisico de puntero
sobre Continue (se invoco `onClick` del Button); rotacion real del dispositivo; audio audible
(`music_win`/`music_lose`/`sfx` via MCP no se oye); interstitial/ads; `Duplicate` (no existe
en PvP).

## Refresh `resultados` (2026-12-21) — capturas, probes, gates y negativos

- `check_screen.py --screen pvpresult [--captures]` y `--no-wiring` -> PASS (0 hallazgos; 6/6
  archivos, 2 estados x 3 tamanos, 34 probes / 50 entradas). `Capture("pvpresult", false, null)`
  byte-identico a las 6 baselines nuevas `Capture("pvpresult", true, null)`.
- Gates de arte: `selftest_screen_kit.py` PASS 43/43; `selftest_art_gates.py` FAIL (25 casos, 4
  hallazgos) = baseline; `audit_art_manifest.py` VIOLACIONES 4 en 2 reglas, ORPHAN 25, PX 6/6 =
  baseline; `check_placeholder_wiring.py --plan` y `--require-captures` PASS;
  `check_placeholders.py` 33 GENERATED / 3 bloqueadas / 2 hallazgos = baseline;
  `check_capture_diff.py --verify-manifest` PASS. Otras 14 pantallas con frescas nuevas: 72/72
  PNG byte-identicos a sus baselines.
- Negativos `resultados` (NR1-NR6, tabla de arriba): font guid, padre del badge, legacy guid,
  probe de cuerpo movido sobre glifos, estado espejo con badge en el lado equivocado; todos
  fallan con el fileID/probe nombrado y el sandbox restaurado vuelve a PASS.
- Revision visual de las 6 baselines: "WINNER" 64 pt bone-light legible en la placa (brand SDF
  sin tofu, sin fallback); badge "WINNER" ink sobre la banda del aura solo en la tarjeta ganadora
  (`left_wins` -> izq; `right_wins` -> der), lado perdedor velado sin badge; sin recortes ni
  solapes nuevos; `Continue`/labels/medallas intactos.
- Limitaciones de este refresh: (1) el timing reveal/guard (fade 0.35 s + guarda 0.35 s tras
  1.5 s de splash = ~2.2 s) solo se verifica por Play smoke; las capturas edit-mode son estaticas
  (no corren `Awake`/`Start`/DOTween); (2) el badge ink sobre la banda del aura mide ~3.0-3.2:1
  medio (large text AA 3:1, 40 pt bold), ~5.4:1 en el cuarto claro y ~9:1 en el 20% mas claro;
  la franja superior del glifo toca la zona oscura de la banda (p25 ~1.4:1) — se mantiene ink
  segun design R4 y se documenta; (3) sin estado `DRAW`/empates (diferido: TimeAttack empata a
  P1, `PvPWinner` faltante => izquierda gana); (4) mocks v63 con la brand TTF no son baseline
  (la baseline es la captura Unity TMP).
- Nota de desviacion: `WinnerLeft`/`WinnerRight` no cambiaron; el badge se anexa al final de su
  `m_Children` (despues de Glow/Crown/Dim) y `TitleText` a `m_Children` de `TitlePlate`. El
  design ya pedia `(80,0)` y `(+-500,-286)`; sin desviacion de geometria en pvpresult.

## Smoke Play — reveal + guarda `resultados` (2026-12-21)

Evidencia y metodo en `Docs/art/verify/resultados/play-smoke/smoke-log.md`; capturas
`05_pvp_left_splash_1.0s.png`, `06_pvp_left_reveal_3.73s.png`, `07_pvp_left_complete_4.77s.png`,
`08_pvp_right_reveal_3.74s.png`, `09_pvp_right_complete_4.80s.png`. Play via prelude dev,
`Time.captureFramerate = 60`, flujo real `LocalPvP=1` + `LoadScene("Game")` +
`ResolveGameOver(WinResult)` (P1 gana con monedas 100/40; P2 gana con 7/9); clicks con
`PointerEventData` por `ExecuteEvents`.

- **Izquierda gana**: `PvPResult` cargado ~1.55-2.07 s tras el trigger con `WinnerLeft` y
  `BadgeLeft` activos, `WinnerRight`/`BadgeRight` inactivos, `_winnerGroup.alpha 0.000`,
  `continueButton.interactable False`; click Continue a r=2.335 (splash) ignorado; alpha 0.000
  hasta r~3.55 (splash `HideSplashScreen` 1.5 s), fade 0.107 / 0.549 / 0.846 a r=3.643 / 3.753 /
  3.845, alpha 1.000 a r=4.110 con `contInt False` (guarda) y click a r=4.111 ignorado; armado a
  r=4.750-4.770 (<=2.7 s desde la carga; objetivo ~2.2 s = 1.5 + 0.35 + 0.35), click a r=4.773 ->
  `BallPass` (~r 6.4-6.6); `GOLD 2029 -> 2029` (sin credito). v1: alpha 0.100/0.716/0.990/1.000
  a r=3.653/3.805/3.958/4.123, click a r=3.705 bloqueado.
- **Derecha gana**: `WinnerRight` y `BadgeRight` activos, `WinnerLeft`/`BadgeLeft` inactivos;
  alpha 0.071 / 0.538 / 0.842 a r=3.654 / 3.753 / 3.853; alpha 1.000 y click a r=4.103/4.104
  ignorado; armado a r=4.751, click a 4.752 -> `BallPass`; `GOLD 2029 -> 2029`.
- Consola: sin errores de `PvPResultScreen` (solo ruido conocido del prelude al cargar BallPass
  directo). No cubierto: timing en dispositivo real, toque fisico, audio audible.

## Limitaciones declaradas

- **Orientacion en dispositivo**: el Editor no rota; `Screen.orientation` no-op verificado.
  Lock/restauracion por codigo, prueba manual en dispositivo (device QA). En el Editor el Game
  view portrait letterboxea la banda horizontal.
- **Concepto horizontal compuesto** (v50): no hay jpg AI previo de resultado PvP horizontal;
  la composicion deriva del design y del lenguaje v13/v42/v43. El concepto no hornea TMP.
- **Z-order**: desviacion declarada respecto de la lista del design ("BG, Title, TitlePlate,
  LeftCard, RightCard, VsBurst, WinnerLeft, WinnerRight, Continue"): `TitlePlate` y `Title`
  (logo) se dibujan despues de `WinnerLeft`/`WinnerRight` para que el logo quede visible sobre
  la placa y el aura dorada no tape el acento magenta de la placa (solape x -420..-200, y
  277..340); el resto del orden relativo se conserva (BG fondo, cards antes de VS, Winner
  despues de las cards, Continue al frente). `Rules` es raiz hermana.
- **VsText**: TMP "Vs" 80pt en `(0, 0)` hijo de `VsBurst` (centro canvas `(0, 60)` = centro
  del burst); el design lo nombro "en (0, 60) hijo de VsBurst" (posicion canvas).
- **Backdrop Layer D**: sin bandas planas (C fue descartado por bandas oscuras ~95 px);
  esquina sup-der de D es plum-violeta `(103,61,124)` (no naranja como el ejemplo del design);
  los probes miden lo real. Recorte vertical del backdrop en 1900x900/1950x900 (84.4 / 98.4
  por lado) por EnvelopeParent.
- **Score pill**: el TMP "0" 44pt tapa ~23% del rect del glifo; probes de digito con
  `min_fraction 0.18` (medido 0.235-0.243). En el estado perdedor el digito queda bajo el velo.
- **`Screen.orientation` en `PvPPowerUpsScreen.GoTo`**: se fija Portrait tambien en Cancel ->
  MainMenu (el proyecto es portrait por defecto y MainMenu no fija orientacion); `GoTo` cubre
  Confirm y Cancel con el mismo guard.
- **Nombres**: `nameLeft` usa `session.playerName` si existe; en el prelude dev la sesion no
  tiene nombre y se observa el fallback authored "Player" (no se pudo probar un nombre real de
  cuenta sin login).
- **Musica**: no se verifico de oido; `music_win`/`music_lose` se piden en
  `ResolveGameOver` como hoy y `PvPResultScreen` no llama `StopMusic` (el controlador es
  `DontDestroyOnLoad`).
- **Waves**: v50/v51/v52-verify (design/tasks nombraron v49/v50/v51-verify; al iniciar el
  apply el top real era v49 y luego se publico v50-logo de otro change, que se preserva).
- **Rebuild de player**: `CiBuild.Scenes()` lee `EditorBuildSettings` (incluye la escena nueva
  indice 7) y `DevPreludeScenes()` la incluye; los builds WebGL/Android dev deben regenerarse.

## Regresiones finales

- `python tools/art/selftest_screen_kit.py` -> **PASS 43/43** (kit v1.4 sin cambios).
- `python tools/art/check_screen.py --screen pvpresult --captures` -> **PASS** (0 hallazgos;
  6/6 capturas, diff 0.00%, 28/28 probes por tamano = 42/42 entradas).
- `python tools/art/check_screen.py --screen <s>` para splash, login, mainmenu, ballpass, store,
  victory, defeat, partida, configuracion, instrucciones, matching, lobby y powerups -> **PASS**
  en estatico (13/13) y con capturas frescas (`UiScreenCapture.Capture(<s>, false, null)` en sus
  escenas) las 13 dieron **PASS** con PNG frescos **byte-identicos** a sus baselines (69/69
  baselines de las 14 pantallas identicos; victory/defeat/partida/Game.unity sin cambios).
- `python tools/art/audit_art_manifest.py` -> **4 violaciones / 2 reglas** (FORMAT-JPG 3,
  MODE-TARGET 1), **ORPHAN 23** (sin cambios; ningun sprite v1 pierde consumidor), **PX 6/6**
  pending sin drift; sin ORPHAN-STALE.
- `python tools/art/selftest_art_gates.py` -> **25 casos / 4 hallazgos** (baseline).
- `python tools/art/check_placeholder_wiring.py` -> **PASS** (0 hallazgos); `--plan` -> **PASS**.
- `python tools/art/check_placeholders.py` -> **33 GENERATED, 3 bloqueadas**, 36 filas, **2
  hallazgos** preexistentes; sin filas de pvpresult.
- `python tools/art/check_capture_diff.py --verify-manifest` -> **PASS**.
- `git diff` acotado: contrato pvpresult, `Docs/art/ui/pvpresult/{src,approved}`, piezas
  `Assets/Art/UI/PvpResult`, `Assets/Scenes/PvPResult.unity`, `PvPResultScreen.cs`,
  `GameManager.cs`, `PvPPowerUpsScreen.cs`, `PlayerSession.cs`, `CiBuild.cs`,
  `EditorBuildSettings.asset`, `verify/pvpresult`, waves v50/v51/v52-verify,
  `concepts/index.html`, `pvpresult.build.json`, `deliveries-ui-v1.csv` (12 filas pvpresult);
  `Game.unity`, `PvPPowerUps.unity`, `Lobby.unity`, `Matching.unity`, prefabs y kit: 0 diff.

## Wave de verificacion

Change `resultados` (2026-12-21): **v63** produccion (previews de las placas victory/defeat sin
barra + 3 mocks compuestos con la brand TTF; `Docs/art/evidence/concepts/v63/`) y
**v64-verify** (`Docs/art/evidence/concepts/v64-verify/`: 12 JPG de las baselines nuevas
victory/defeat/pvpresult + 9 JPG del smoke Play + `index.html` + `reuse-notes.md` +
`play-smoke-log.md`; seccion nueva al tope de `concepts/index.html`, `?v=64`), preservando
v50/v51/v52-verify.

`Docs/art/evidence/concepts/v52-verify/` (`?v=52` en `concepts/index.html`): 6 JPG de baselines
+ 5 JPG de smoke (520 px de ancho, calidad 86) + `index.html` + `reuse-notes.md`. Produccion:
v51. Concepto: v50.

| Archivo v52-verify | Origen | px | sha256 |
|---|---|---|---|
| `pvpresult_left_wins_1900x900.jpg` | baseline `pvpresult_left_wins_1900x900.png` | 520x246 | `205bdf07623958b5ec62ea3ae1757c8463de5f2c4e138651e51a50b13889360c` |
| `pvpresult_left_wins_1600x900.jpg` | baseline `pvpresult_left_wins_1600x900.png` | 520x292 | `0de461ce3e708640ba072a69374c1a4420205736a50b014daff74e23428f3fb1` |
| `pvpresult_left_wins_1950x900.jpg` | baseline `pvpresult_left_wins_1950x900.png` | 520x240 | `f8eadecc28e4210e96c70836ee4dc36ef1f7ebad70230ede12222a97871b86c2` |
| `pvpresult_right_wins_1900x900.jpg` | baseline `pvpresult_right_wins_1900x900.png` | 520x246 | `8b75ffc5eb464f578b21242dfe28fdcd6d17bbcb527d53dc59aa0d70e295c803` |
| `pvpresult_right_wins_1600x900.jpg` | baseline `pvpresult_right_wins_1600x900.png` | 520x292 | `4200d997377a3650032ef300252867614d098d5f6ab63ccf7a2551bc54e0fada` |
| `pvpresult_right_wins_1950x900.jpg` | baseline `pvpresult_right_wins_1950x900.png` | 520x240 | `6262cb719b1e60ebeeecd90d157d208c7b3a581460fd85b350d6bfb761d9bf5c` |
| `pvpresult_play_left_wins.jpg` | play-smoke `01_left_wins.png` | 520x1098 | `6f206d64b190cf4c7246c8abee4510cdf8e1a85604b04b89fbd0c6cc958aa7c5` |
| `pvpresult_play_right_wins.jpg` | play-smoke `02_right_wins.png` | 520x1098 | `3decb0cea756c400250b56b7921caeccd152d7feef03df12597a3d08d979f776` |
| `pvpresult_play_after_continue_ballpass.jpg` | play-smoke `03_after_continue_ballpass.png` | 520x1098 | `4bbf2b7a868454859ab1379293c546db4e6bf8e7284709b36cc3f8365525b0f1` |
| `pvpresult_play_default_left.jpg` | play-smoke `04_default_left.png` | 520x1098 | `1a41f9ecfb2082e1514193eb7723d423152f7e3c75083c9d8e9061e4dcd14751` |
| `pvpresult_play_p2_via_gamemanager.jpg` | play-smoke `05_p2_via_gamemanager.png` | 520x1098 | `e5e21d50e8a59863c239ee56941fc11f80fd7caad6888ad99bd42f7c56088d94` |
