# Lobby portrait — el titulo del selector ya no pisa el logo del cliente (`lobby-titulo`, 2026-12-31)

Bug de cliente/QA: en la fase de power-ups del Lobby portrait el TMP "Elegí tus power-ups"
(`PowerUpsSelectorPanelPortrait.prefab`, TMP `1106683360`) se imprimia encima de la placa
`MATCH BALLANCE` (`TitlePlate`, RT de escena `2084200002`, y 636..792, x -143..143).

Fix (solo prefab, 3 escalares, 0 C#, 0 cambio de escena, 0 baselines regeneradas):

| Campo | Antes | Despues |
|---|---|---|
| RT `1106683359` `m_AnchoredPosition` | `(80, 710)` | **`(0, 615)`** |
| TMP `1106683360` `m_fontSize` / `m_fontSizeBase` | `46` / `46` | **`32`** / **`32`** |

Sin cambio: `m_text` ("Elegí tus power-ups"), `sizeDelta` 540x90, anchors/pivot `.5/.5`,
brand font `MatchBallance Display SDF` (`e8d387e4…`) + material `2606188074476775290`,
`m_fontColor` bone-light (rgba 4226208767 / `FBE6D3FF`), `m_HorizontalAlignment 2`,
`m_VerticalAlignment 512`, `m_raycastTarget 0`, `m_enableAutoSizing 0`, `m_overflowMode 0`.
Los TMP de `ConfirmButton` ("Listo" `7700000203`) y `CancelButton` ("Volver" `7700000213`,
inactivos en Lobby) siguen a 46pt. `Lobby.unity`, `PowerUpsSelectorPanel.prefab` (horizontal),
`PowerUpSelector.prefab` y `PvPPowerUps.unity`: 0 diff.

## Por que (0, 615) y 32pt

| Elemento | Extension (canvas 900x1900, origen centro, y arriba) |
|---|---|
| `TitlePlate` del cliente | y **636..792**, x -143..143 |
| Arco teal exterior del halo (`ui_lobby_row_halo_01.png`) | tope solido y **588..593** en x=0 (cae a 581..587 en x=50, 562..569 en x=100) |
| Banda libre placa <-> arco | **48u** |
| Tinta del titulo a 46pt (medida en la captura BEFORE) | y **686..728** (41.4u), x -133..292 -> sobre el logo |
| Tinta del titulo a 32pt en (0,615) (medida en la captura AFTER) | y **599..626** (27u), x -147..146 (293u) |

32pt es el mayor tamano que deja margenes holgados en la banda de 48u: **10.0u** a la placa
(636 - 626) y **11.0u** al tope del arco (599 - 588). El ancho de tinta (293u) es ~= la placa
(286u) y queda centrado bajo ella: lee como logo + subtitulo. 46pt en la banda daba <= 3u de
margen y rozaba el arco (rechazado); sobre los arcos del halo el arco bone (mismo color que
el texto) cruzaba los glifos (rechazado); debajo de los tiles quedaba bajo su propio
contenido y a 28u del slider (rechazado); ocultarlo perdia el unico texto de instruccion
(rechazado).

## Evidencia Play (Lobby real, fase power-ups, 900x1900)

- `before_powerups_900x1900.png` — Lobby con el prefab sin tocar: "Elegí tus power-ups" 46pt
  en (80,710) sobre la placa (tinta y 686..728, x -133..292).
- `after_powerups_900x1900.png` — mismo camino con el prefab editado: "Elegí tus power-ups"
  32pt en (0,615), centrado debajo de la placa, sin tocar placa ni halo; 1 sola linea.
- `title_zone_before.png` / `title_zone_after.png` — recorte x 200..700 px, py 150..420 px
  (canvas y 800..530) de ambas capturas.

### Procedimiento (Unity 6000.3.10f1, Editor abierto, Game view 900x1900, sin login)

1. `Game.unity` abierta limpia -> menu `Tools/MatchBall/Dev/Play From Prelude` (bridge MCP
   `execute_code`; mismo precedente dev que `../lobby/README.md` §Smoke Play).
2. En Play (~20 s reales tras el arranque del prelude): `Time.timeScale = 0.25` y
   `SceneManager.LoadScene("Lobby")`.
3. Poll hasta `ShowPowerUpsInLobby.powerUpsCanvasGroup.alpha >= 0.99` con 4 tiles en
   `powerUpsContainer` y `ShowProfile` inactivo (fase selector). Congelar con
   `Time.timeScale = 0` y `ScreenCapture.CaptureScreenshot(<png>)` (900x1900, RGB).
4. BEFORE: pasos 1-3 con el prefab original (tiempo 0.25; alpha 1.00 al capturar).
5. Editar el prefab (YAML, 3 lineas), `AssetDatabase.Refresh()`, probe edit-mode (abajo).
6. AFTER: pasos 1-3 repetidos con `Time.timeScale = 0.1` (fase mas larga: la captura se
   congela a `slider.value = 0.162`, alpha 1.00, `transitionShowing = False`,
   `showProfile = inactivo`; el primer intento a 0.25 se congelo durante el fade de
   `TransitionService` y se descarto por negro).
7. `manage_editor stop`, `Time.timeScale = 1`; Editor reabierto en `Assets/Scenes/BallPass.unity`
   limpia (`playing=False`, `dirty=False`). `git status Assets/`: solo el prefab.

### Probe edit-mode (post-fix, `AssetDatabase.LoadAssetAtPath`)

`root=PowerUpsSelectorPanelPortrait missing=0`; TMP titulo `Text (TMP) (1)`: `fs=32`,
`autoSize=False`, `align=Center/Middle`, `raycast=False`, `color=FBE6D3FF`, font
`MatchBallance Display SDF` (guid `e8d387e46e6028b44be7d3f70cf99724`), material
`MatchBallance Display SDF Material`, RT `pos=(0, 615) size=540x90 anchorMin=anchorMax=0.5
pivot=0.5 father=Filter`; `Listo` y `Volver` siguen `fs=46`. Runtime Play: el TMP reporta
`fs=32 pos=0,615 size=540x90 color=FBE6D3FF active=True`. Consola: 0 errores.

### Medicion de tinta (Pillow, script fuera del repo)

Ventana de la AFTER: px x 250..650 (canvas x -200..200), py 315..356 (canvas y 635..594;
la placa termina en py 314 y el arco solido arranca en py 357 al centro). Tinta = bone-light
`r>200, g>180, b>160, |r-g|<45`; `canvasY = 950 - py`, `canvasX = x - 450`.

| Medida | Prediccion (design) | Medido AFTER | Aceptado |
|---|---|---|---|
| Tinta y (canvas) | 598.0..626.8 | **599..626** (py 324..351, 28 filas) | 596..632 |
| Tinta x (canvas) | -149.5..149.5 | **-147..146** (px 303..596) | dentro de +-160 |
| Bandas de filas | 1 | **1** (sin wrap) | 1 |
| Margen a la placa (636) | 9.2u | **10.0u** | >= 4u |
| Margen al arco solido (588) | 10.0u | **11.0u** | >= 8u |
| Tinta px | - | 2223 px en 28 filas | - |

Scan fuera de ventana (x 250..650, py 150..420): grupos de filas bone-like en la AFTER =
`[191..226]` y `[235..271]` (logo de la placa, presentes igual en la BEFORE), `[324..351]`
(titulo) y `[416..420]` (guion del arco bone, presente igual en la BEFORE). Ninguna fila de
tinta nueva dentro de la placa (py 158..314) ni en la zona de arcos/tiles (py 357..620).

Diff BEFORE vs AFTER (umbral suma RGB > 24): solo 3 grupos de filas —
`py 222..264` (canvas y 686..728, x -133..292: titulo 46pt de la BEFORE sobre la placa),
`py 323..351` (canvas y 599..627, x -148..147: titulo 32pt de la AFTER) y
`py 1503..1556` (canvas y -606..-553: fill del slider, dependiente del instante congelado).
Diff en la zona de arcos/tiles (py 357..620): **0 px**. Diff en la banda de placa
(py 150..314): 6327 px = exactamente la tinta del titulo 46pt que se fue.

## Gates (paridad con la baseline; ejecutados desde la raiz del repo)

| Gate | Resultado |
|---|---|
| `python tools/art/check_screen.py --screen lobby` | PASS (0 hallazgos) |
| `python tools/art/check_screen.py --screen lobby --captures` | PASS 6/6, diff 0.00%; las 6 frescas (`UiScreenCapture.Capture("lobby", false, null)`, exit 0) **byte-identicas** a `Docs/art/verify/lobby/capture/` (sha256 iguales) |
| `python tools/art/check_screen.py --screen powerups` | PASS (0 hallazgos) |
| `python tools/art/check_screen.py --screen powerups --captures` | PASS 6/6 (`Capture("powerups", false, null)`, exit 0) |
| `check_screen.py --screen <los 17 contratos>` | 17/17 PASS |
| `python tools/art/selftest_screen_kit.py` | PASS 47/47 |
| `python tools/art/selftest_art_gates.py` | 25 casos / 6 hallazgos (= baseline) |
| `python tools/art/check_placeholders.py` | 33 GENERATED / 3 bloqueadas / 36 filas / 2 hallazgos (= baseline) |
| `python tools/art/check_placeholder_wiring.py --plan` | PASS (0 hallazgos; 286 YAML escaneados) |
| `python tools/art/audit_art_manifest.py` | VIOLACIONES 5 en 3 reglas (= baseline; FORMAT-JPG 3, MODE-TARGET 1, PX-ENTREGA 1) |
| `python tools/art/check_capture_diff.py --verify-manifest` | PASS (0 hallazgos) |
| `python tools/art/check_typography_rollout.py` | PASS (126/126 TMP de marca, 0 no-marca) |
| `python tools/art/build_screen.py --screen lobby --dry-run` | 0 writes (manifest/ledger sin cambio) |
| `python tools/art/build_screen.py --screen powerups --dry-run` | 0 writes |
| `git diff --stat` (prefab) | 3 insertions / 3 deletions (lineas 303, 304, 364) |

## Limites honestos (declarado)

- La fase de power-ups es solo runtime (selector con CanvasGroup alpha 1 + 4 tiles): no es un
  estado del contrato de captura, asi que no hay baseline que la cubra ni diff de gate; la
  evidencia es esta captura Play antes/despues.
- El contrato de escena no lee valores internos de `PowerUpsSelectorPanelPortrait.prefab`
  (sigue sin contrato de prefab propio; ver `../lobby/README.md` §Limitaciones). La
  proteccion contra regresion de estos 3 escalares es el probe edit-mode + la captura Play +
  este README; agregar un gate que lea internos del prefab quedaba fuera de alcance.
- La BEFORE se capturo con `Time.timeScale = 0.25` (fase a ~1.0 de alpha) y la AFTER a
  `0.1` (fase a `slider.value = 0.162`): por eso el diff incluye el fill del slider; no
  afecta titulo, placa ni halo (diff 0 px en la zona de arcos/tiles).
- Shader/texto renderizado con el TMP de marca en el Editor: no se probo en dispositivo
  fisico (0 C# runtime tocado).
