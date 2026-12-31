# Verify — integración balanza v72 A en `Game.unity` (`balanza-art`, slice P3 / S3)

Fecha 2026-12-31. Unity 6000.3.10f1, `Assets/Scenes/Game.unity`, Editor vivo vía `mcp-for-unity` (10.3.0).
Change: `sdd/balanza-art/{spec,design,tasks,apply-progress}` (engram, proyecto `matchball`). Slices previos:
P1 opciones (v71 `5719964`, M1r v72 `2b1cb56`), P2 piezas (`23b3e5e`). Este README cubre **P3**.

## 1. Wiring final (sólo bloques balanza, ambos boards)

`Assets/Scenes/Game.unity` — **18 líneas cambiadas (+18/−18), 9 bloques**. Sin nombres, jerarquía,
posiciones, sortingOrder ni otros objetos tocados (el WIP ajeno de la escena no existe; `2800783` no se tocó).

| Bloque (GO / componente) | Antes | Final |
|---|---|---|
| `SplitBalance` (Player (2) 413823414) Transform `2113839500` | localScale (0.1, 10.97, 1) | **(1.0713, 1.0713, 1)** |
| `SplitBalance (1)` (Player (1) 1594678063) Transform `2024756315` | localScale (0.099999994, 10.969999, 1) | **(1.0713, 1.0713, 1)** |
| `SplitBalance` SpriteRenderer `2113839501` / `SplitBalance (1)` `2024756316` | sprite blanco builtin `311925a0…` (fileID 7482667652216324306) | `{fileID: 21300000, guid: 6ad9e7062bde50ffafe8314f4fababaf}` (`balance_column_01`, 64×1024, pivot .5/.5) |
| `SplitBalance/sombra mas corta 2_0` Transform `1564846703` / `SplitBalance (1)/…` `468850662` | localScale (10, 0.074, 1) | **(0.9334, 0.7577, 1)** — ver §3 |
| `Balance/Line` LR (Player (1) `46015778`, Player (2) `299161390`) | mat `0c1d1b8d…` (`BalanceLine.mat`), width 0.08, textureMode 0 (Stretch), textureScale (1,1) | mat **`8bfa5ef0…` (`BalanceBeam.mat`)**, widthCurve **0.22** (widthMultiplier 1), textureMode **1 (Tile)**, textureScale **(1, −1)** |
| `Balance/LineaBase` LR (`81930840`, `1356113050`) | mat `0c1d1b8d…`, width 0.08, Stretch | mat **`e5f082d3…` (`BalanceMast.mat`)**, widthCurve **0.25**, Stretch (textureScale (1,1)) |
| `Balance/Line/Sombra` LR + `LineaBase/LineaBaseSombra` LR | `BalanceLineSombra.mat` `f8701694…`, width 0.48112488, Stretch | sin cambio (retint P2 `_BaseColor` (0.18, 0.08, 0.16, 0.55) ya aplicado) |
| `Square (2)` (pan) y `Square` (varilla) | `balanza 3.png` `9121157b…` / `balanza 2.png` `9d377ee7…` | sin cambio de refs (bytes in-place de P2) |

Verificado en el Editor tras reabrir la escena: `Line mat=BalanceBeam w=0,22 mode=Tile scale=(1.00,-1.00)`,
`LineaBase mat=BalanceMast w=0,25 mode=Stretch scale=(1.00,1.00)`, `SplitBalance sprite=balance_column_01
scale=(1.07,1.07)`, `SplitBalance (1) sprite=balance_column_01 scale=(1.07,1.07)`, sombra hija
`localScale=(0.93,0.76)`. Consola/compilación: **0 errores**.

## 2. Calibración P3 (valores elegidos y por qué)

1. **V de la viga invertida (`LineRenderer.textureScale.y = −1`) — CALIBRADO EN PLAY.** Con
   `textureScale (1,1)` Unity mapea la tira 512×128 al revés en V: la franja magenta con gotas quedaba en el
   borde de ARRIBA y el teal abajo (`calib-beam-v-before.png`), al contrario de v72 A / mockup P2. Con
   `textureScale = (1, −1)` (misma escala U; no toca el material) queda **teal en el borde superior y gotas
   magenta colgando abajo** (`calib-beam-v-after.png`, `p1-rest-detail-b1.png`). Sólo en `Line` (viga), ambos
   boards. El mástil (casi simétrico en V) y las columnas (sprites) no lo necesitan.
2. **Largo de tile de la viga: 0.88 u — CONFIRMADO** con `textureScale.x = 1`: sobre una viga real de
   2.6 u (~248 px @95 px/u) se ven ~3 repeticiones del patrón de gotas = 0.88 u/tile = `1/1.136364`
   (material `_BaseMap`/`_MainTex` scale.x ya de P2). No se cambió tiling del material. Costura no visible.
3. **Anchos:** viga 0.22 u (21 px) y mástil 0.25 u (24 px) como el design; el mástil nace en el punto medio
   de la viga y baja 3 u → en reposo el pie (24 px, en el extremo índice 1) queda fuera de cuadro (igual que
   el mockup P2); se ve en la pose de tilt/derrame y en el board PvP flipeado 180° (apunta hacia arriba).
4. **Sombra hija `sombra mas corta 2_0` de `SplitBalance`: arreglada.** Con el scale uniforme nuevo
   (1.0713, 1.0713) la escala local vieja (10, 0.074) convertía la sombra (sprite 0.58×14.12 u) en una
   **banda horizontal oscura de 6.2 × 1.12 u** cruzando todo el tablero a la altura del centro de la columna
   (medido: píxel de fondo (56,27,58) → (41,19,42) en y≈1100–1160). Se cambió la escala local hija a
   **(0.9334, 0.7577, 1)** para conservar el footprint original: 0.58 u de ancho × 11.46 u de alto (tira
   vertical suave) — con la columna nueva (0.686 u) queda detrás de la columna y no se ve la banda
   (verificado: fondo (55,27,57) en y=1120 en `p1-rest.png`). Sin cambio de tint/refs.
5. **Sombra de viga/mástil (`BalanceLineSombra`):** se mantiene width 0.481, Stretch, tint plum
   (0.18,0.08,0.16,0.55); se lee como banda oscura sutil bajo la viga gruesa — sin cambio.
6. **PvP 180°:** las LR usan puntos en world space calculados por `BallanceControllerArt`; el flip V es
   consistente con la pantalla también en P2 flipeado (teal arriba / magenta abajo en pantalla) mientras
   columnas, panes, varillas y mástil rotan con el board. Aceptado (sin cambio de código; el design
   preveía “drips invert with it” para el mástil, que sí rota).

## 3. Smoke en Play (Editor vivo, 900×1900, cámara ortho size 10, aspect 0.4737)

Método: captura = `Camera.main` → RenderTexture 900×1900 → PNG (mundo; el overlay de UI no entra);
estado congelado con `Time.timeScale = 0` + AI suspendida (`MachinePlayer.ClearCommands`) al quedar el
board listo; `BalanceResultCinematics.PlayAsync(featured, cause, GameManager)` real y/o `Rig.Capture` +
`Apply(progress)`/`Release()` directos para poses deterministas; física real en tiempo real
(`Time.timeScale = 1`, handle `Release`).

| Evidencia | Qué muestra | Medido |
|---|---|---|
| `p1-rest.png` (+ `p1-rest-detail-b1/b2.png`) | PvE reposo, look final, ambos boards | columnas x=225/672, tope y≈603, foot naranja/magenta abajo; vigas horizontales con teal arriba y gotas magenta abajo; panes con aro teal/magenta; sin banda oscura |
| `p1-overflow-spill-settled.png` | Overflow real (`PlayAsync`, física real 8 s): pose aplastada sx 1.06 / sy 0.84 + pan izquierdo desprendido | columna `(-2.34, -3.19)` scale `(1.136, 0.900)`; pan derramado (L, rb+BoxCollider2D 0.64×0.52) apoyado en el piso (`floor y = -9.22`, `L y = -8.40`) **dentro de cuadro**; bola roja (340,1600) y teal (105,1580) también en cuadro; viga cortada en el punto medio; P2 intacto |
| `p1-rest.png` / `p1-rest-detail-b2.png` | P2 (AI) con 2–3 bolas por pan: viga inclinada sigue a `leftBase/rightBase`, mástil al punto medio | viga 2.6 u → 3 tiles de 0.88 u |
| `p2-rest-pvp-flipped.png` | P2 flipeado 180° con `PlayerBoardView.ApplyOrientation(true)` (root `(-0.73,0,0)` rot 180): columna, panes (bocas abajo), varillas, viga y mástil (pie arriba, visible) rotan con el board | *(captura tomada durante calibración: la viga aún se veía sin el flip V y con la banda de sombra; look final = `p1-rest.png`)* |
| `p1-imbalance-hold.png` | `PlayAsync(Imbalance)` real en P1: pose sostenida 67° | columna `(2.89, -6.55)` rot 293° (gira con el rig), panes 293°, viga cortada al medio; *(sesión con reloj congelado: el hand-off creó piso `-11.73` y rb/box pero la física no avanzó; P2 estaba flipeado; captura previa al flip V/sombra — usar como pose, no como spill)* |
| `p1-objective-mid-1.png`, `p1-objective-mid-2.png`, `p1-objective-late.png` | `Rig` Objective p=0.35 / 0.65 / 0.90 en P1 | columna escala `1.119×1.157`, rot ±4.3°, pos retorna exacta `(-2.34,-1.83)` rot 0 scale `1.0713`; *(capturas de pose previas al fix de sombra: banda visible en P2; pose válida)* |

**Restore:** tras `handle.Release()` del Overflow real: columna de vuelta a `(-2.34, -1.83)`, rot 0,
scale `(1.0713, 1.0713, 1)` **exacto**; LR de vuelta a `useWorldSpace = true`; piso y `Rigidbody2D`/
`BoxCollider2D` del pan destruidos al fin del frame. Los panes los re-ancla el controlador a la última bola
viva de su path (`UpdatePositions`): en el smoke la partida siguió alimentando bolas después del disparo
(la AI estaba suspendida pero la cola de P1 siguió cayendo), así que el pan quedó donde correspondía a las
bolas nuevas; en un game-over real el path está quieto (comportamiento preexistente, no se tocó código).
`BalancePhysicsSpill` lee `Square (2).localBounds` (centro 0): el pan conserva 223×109 @0.7 = 1.561×0.763 u
y `centerX = 0` (sin cambio de geometría ni constantes 0.64/0.52/0.14).

**Límites honestos del smoke**
- El smoke se hizo lanzando el beat real (`PlayAsync`) o el `Rig` sobre partidas PvE en curso, no sobre el
  guion de 7 corridas sintéticas de `balanza-cine-fisica` (su harness vive en `%TEMP%` y ya no está). Por
  eso: (a) el Imbalance real de P1 con las bolas en la cola en vuelo gira también esas bolas (comportamiento
  preexistente del Rig, no del arte); (b) el Imbalance sobre un pan ya hundido a −9.3 deja el pan
  derramado por debajo del borde inferior (el piso se pone a 1 u de la pieza más baja); el Overflow real
  sí aterrizó dentro de cuadro; (c) el frame-rate del Editor entre llamadas MCP es a ráfagas (los callbacks
  `DOVirtual` pueden caer en el mismo frame) → para poses se usó `Rig.Apply(p)` síncrono, no tiempos.
- No hubo capturas UI frescas (`Temp/screen-captures/` no existe): ver §4.

## 4. Gates (estado post-P3 vs baseline)

| Gate | Resultado | vs baseline |
|---|---|---|
| `audit_art_manifest.py` | FAIL, **5 violaciones en 3 reglas** | = baseline (P2: 5/3); sin hallazgos nuevos |
| `selftest_art_gates.py` | FAIL, **25 casos / 6 hallazgos** | = baseline (mismos 6) |
| `check_placeholder_wiring.py --plan` | **PASS (0 hallazgos)**, 286 YAML | = baseline; PENDIENTE 1 captura sin declarar (`--require-captures`) |
| `check_placeholders.py` | FAIL (33 GENERATED, 3 bloqueadas; 36 filas; **2 hallazgos** `game_board_zone_veil_01.png` RGB/no-RGBA) | ajeno al cambio (placeholders no tocados) |
| `selftest_screen_kit.py` | **PASS 47/47** | = |
| `check_capture_diff.py --verify-manifest` | **PASS (0 hallazgos)** | = |
| `balanza_pieces.py selftest` | **PASS** | = |
| `check_screen.py --screen <s>` (17 pantallas, estático) | **PASS 17/17** (0 hallazgos) | = |
| `check_screen.py --captures` partida/matchintro/victory/defeat | PASS (0 hallazgos) **con `--fresh <baseline_dir>`**: no hay capturas frescas de UI; se validó probes+comparación sobre el set baseline | UI hides world → baseline no cambia por arte de mundo; **no re-capturado** |
| `build_screen.py --dry-run` (17) | **0 writes** en las 17 (manifest/ledger unchanged) | = |

Nota: `matchintro` tenía una captura stale preexistente por el trabajo ajeno `2800783`; no se tocó.

## 5. Archivos del slice (S3)

| Archivo | Acción | Qué |
|---|---|---|
| `Assets/Scenes/Game.unity` | modificado | +18/−18 líneas, 9 bloques balanza (§1) |
| `Docs/art/verify/balanza-art/README.md` | nuevo | este documento |
| `Docs/art/verify/balanza-art/*.png` | nuevos | 11 capturas (900×1900 salvo crops 1140×960/1020) |
| `Docs/art/vfx/balanza/README.md` | modificado | §4 final (wiring, calibración, evidencia, gates) |

CU del change: **22.0 / 24** (P1 8 + P2 14), saldo workspace **207.84963** — P3 no gastó CU.
Sin cambios de código `.cs`, sin assets nuevos de P2 tocados (sólo escena + docs/evidencia).
