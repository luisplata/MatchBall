# Verify — divisor central `SlipScreen` al look v72 A (`balanza-divisor`)

Fecha 2026-12-31. Unity 6000.3.10f1 (URP), `Assets/Scenes/Game.unity`, Editor vivo. Change:
`sdd/balanza-divisor/{explore,proposal,spec,design,tasks,apply-progress}` (engram, proyecto `matchball`).
Precedente: `balanza-art` (v72 A, P3 + fix round `1c8cc25`). Follow-up: el cliente reportó que tras
`balanza-art` "cambiaron las 2 barras menos la del medio": las columnas `SplitBalance` ya usaban
`balance_column_01.png`, pero la barra central (`SlipScreen`, 1 por raíz `Player (1)` / `Player (2)`)
seguía con el `Square` blanco builtin estirado a (0.1, 14.82).

**CU: 0** (Pillow + Editor; sin Layer, sin builds de player). Un solo commit (slice único).

## 1. Asset `balance_divider_01.png`

| Campo | Valor |
|---|---|
| Archivo | `Assets/Sprites/Balance/balance_divider_01.png` (+ `.meta`) — nuevo |
| Tamaño / modo | **64×1408** RGBA (1:22 = 0.64×14.08 u @ PPU100), 3348 bytes |
| sha256 | `f3d1d0a42ba44aa7ec5839599e22570e490a760383925a8cfc0f0b1ae3442298` (2 corridas idénticas) |
| Generador | `python tools/art/balanza_pieces.py divider <out>` → `redraw_divider()` (Pillow 0 CU, supersample 4×, Lanczos, `compress_level=9`, `optimize=False`) |
| Perfil | mismo perfil horizontal que `balance_column_01` (60 px opacos de 64): contorno ink 4 px, **teal 6 px a la izquierda**, brillo 4 px, cuerpo `#393645`, sombra `#2B2330`, contorno ink 4 px a la derecha; extremos redondeados (ink r 14 px / interior r 10 px) |
| Paleta | ink `#1A0A14`, teal `#30D4E3`, highlight `#6D6E7D`, body `#393645`, shade `#2B2330` — **sin** `#F5156F`/`#FF821F` (0 px cálidos) |
| Métricas | bbox opaco (2,0,62,1408) = **60×1408**, center_dx 0.0, teal 6 px en la fila media, body 46198 px, warm 0 |
| GUID | `d19757589a94b0544af22b3420c21eca` (= sha256 del path, 32 hex; sin colisión) |
| `.meta` | idéntico a `balance_column_01.png.meta` salvo el guid: Single (spriteMode 1), PPU 100, pivot (0.5,0.5), FullRect (meshType 0), sin mips, Bilinear, Clamp, `alphaIsTransparency 1`, maxTextureSize 2048, spriteID `5e97eb03…` |
| Import en Unity | `AssetDatabase.ImportAsset(ForceUpdate)` → `sprite=balance_divider_01 rect=64x1408 ppu=100 pivot=(32,704) bounds=(0.64,14.08) filter=Bilinear mips=1` |
| Prueba Pillow | `proof_divider.png` (nativo, zoom ×3 tope/medio/fondo, columna vs divisor a escala de juego, paleta, determinismo) |
| Manifest / deliveries | **sin filas nuevas**: el sprite anterior era el `Square` builtin (no es asset del repo); como `balance_column_01` (P2), ningún CSV de `Docs/art/` lista sprites Pillow de `Assets/Sprites/Balance/`. Confirmado por grep y por paridad de gates |

## 2. Wiring en `Assets/Scenes/Game.unity` — 5 líneas (+5/−5)

| Bloque (GO / componente) | Antes | Después |
|---|---|---|
| P1 `SlipScreen` SpriteRenderer `541326007` | `m_Sprite: {fileID: 7482667652216324306, guid: 311925a002f4447b3a28927169b83ea6, type: 3}` | `m_Sprite: {fileID: 21300000, guid: d19757589a94b0544af22b3420c21eca, type: 3}` (orden 1, color blanco intactos) |
| P1 `SlipScreen` Transform `541326008` | `m_LocalScale: {x: 0.1, y: 14.82, z: 1}` | `m_LocalScale: {x: 1.052557, y: 1.052557, z: 1}` (pos (0,−1.3,0) intacta) |
| P2 `SlipScreen` Transform `1393882835` | `m_LocalScale: {x: 0.1, y: 14.82, z: 1}` | `m_LocalScale: {x: 1.052557, y: 1.052557, z: 1}` (pos (1.27,−1.3,0) intacta) |
| P2 `SlipScreen` SpriteRenderer `1393882836` | ídem `Square` blanco | ídem sprite nuevo (orden 0, color blanco intactos) |
| P1 `SlipScreen/sombra mas corta 2_0` Transform `153151425` | `m_LocalScale: {x: 10, y: 0.074, z: 1}` | `m_LocalScale: {x: 0.950066, y: 1.041921, z: 1}` |

Sin cambios de C#, nombres, jerarquía, posiciones, sortOrders, materiales, color, stragglers.

**Matemática de escala.** S = 14.82 / 14.08 = **1.052557** (uniforme: 0.64×14.08 u → **0.6736×14.82 u**;
mismo alto que el span viejo +6.11..−8.71, ancho 0.982× el de la columna 0.6856 u). Sombra hija: mundo viejo
= padre (0.1, 14.82) × local (10, 0.074) = (1.0, 1.09668); local nuevo = (1.0, 1.09668) / 1.052557 =
**(0.950066, 1.041921)**; chequeo 1.052557×0.950066 = 1.000000, 1.052557×1.041921 = 1.096680.
`m_ConstrainProportionsScale` queda 0.

**Verificación en el Editor (escena reabierta, edit mode):**

- `Player (1)/SlipScreen`: world (0, −1.3, 0), localScale (1.05, 1.05, 1) lossy (1.052557, 1.052557, 1),
  sprite `balance_divider_01` 64×1408, order 1, color blanco; bounds **0.6736 × 14.82**, min (−0.3368, −8.71),
  max (0.3368, 6.11).
- `Player (2)/SlipScreen`: world (6.62, −1.3, 0) (fuera de cuadro en PvE 900×1900, x∈[−4.74, +4.74]),
  mismo sprite/escala, order 0; bounds x 6.2832..6.9568.
- Hijo `sombra mas corta 2_0`: localScale (0.95, 1.04, 1), lossy (1.0, 1.09668), world bounds
  **0.58 × 15.4851** centrado (0, −1.3), sprite `sombra mas corta 2_0` (rect 58×1412 px = 0.58×14.12 u @ PPU100),
  order 0, color blanco, sin cambios de refs.
- `PlayerBoardView` de `Player (2)`: `screenSpaceStragglers` = **1** → `SlipScreen` hijo de `Player (2)`
  (activo en edit; lo desactiva `ApplyOrientation(true)` en PvP).
- Columnas de referencia: `SplitBalance`/`SplitBalance (1)` `balance_column_01` bounds **0.6856 × 10.9701**, order 1.
- Consola: **0 errores** (`error CS` = 0; compilación limpia).

## 3. Evidencia Play (Editor vivo, 900×1900, cámara→RenderTexture)

Método (mismo que `balanza-art` P3): Play real desde `Game.unity` (el prelude `DevGame.unity` arma los
servicios), `Time.timeScale = 0` + `ClearCommands()` del `MachinePlayer` para congelar el tablero en reposo,
render `Camera.main` (ortho size 10, aspect 0.4737 → 95 px/u, centro (450, 950)) → RT ARGB32 900×1900 → PNG.

| Evidencia | Qué muestra | Medido |
|---|---|---|
| `p1-rest.png` (sha256 `b00a251c37a8231e06e94f312cbffe9fd7b9dfafa33adacf4dfd69a99cd519fa`) | **PvE reposo, look final**: divisor central oscuro con borde teal a la izquierda, extremos redondeados, mismo grosor que las columnas, del badge estrella a la viga | ver probes abajo |
| `p2-rest-pvp-flipped.png` (sha256 `9624844b1a875fe3d7b60147877840174adc28dd69d21d3ffa1f21259b9bb8bb`) | **PvP local real** (`PlayerPrefs LocalPvP=1` → `DevGame` → `Game`; `IsLocalPvP=True`, P2 flipeado 180° en (−0.73, 0, 0)): **un solo divisor**, el de P1 en x centro; P2 `SlipScreen` desactivado por el straggler | `Player (2)` `SlipScreen` activeSelf=**False**; `Player (1)` `SlipScreen` activo en (0, −1.3); P2 `SplitBalance` rot 180 en (2.27, 1.83); mismos probes que PvE |
| `divider-detail.png` | Recortes ×3: A tope/badge, B cap/viga, C columna vs D divisor a escala de juego, E/F asset (fondo sin pie naranja) | — |
| `divider-before-after.png` | Región del divisor (x 380..520, y 340..1820) **antes** (`balanza-art/p1-rest.png`, `p2-rest-pvp-flipped-final.png`) vs **después**, PvE y PvP + zoom ×3 | antes: línea blanca `Square` x 445..454; después: `balance_divider_01` |
| `proof_divider.png` | Prueba Pillow del sprite (nativo, zoom ×3, columna vs divisor a 95 px/u, paleta, determinismo) | — |

**Probes de píxeles (región del divisor x 418..482, y 372..1776 — excluye badge y viga):**

| Probe | Antes (`balanza-art/p1-rest.png` y `…pvp-flipped-final.png`) | Después (`p1-rest.png`) | Después PvP (`p2-rest-pvp-flipped.png`) |
|---|---|---|---|
| blanco ≥200 (R,G,B) | **14040** (todos en la línea vieja x 445..454) | **0** | **0** |
| teal (≈#30D4E3, tol 50) | 0 | **8348** | **8348** |
| cuerpo #393645 (tol 18) | 0 | **46175** | **46175** |
| magenta/naranja (tol 60/50) | 0 | **0** | **0** |

- Fila media y=1000 (después): ink 420..423, **teal 424..429**, highlight 430..433, body 434..466, shade 467..475,
  ink 476..479 → caja 418..482 = **64 px** (0.6736 u), opaco 60 px. Antes: blanco puro 445..454 (10 px) + halo oscuro.
  Columna (fila y=1300): caja ~65 px (0.6856 u), opaco 61 px → divisor 0.982× el ancho de la columna.
- Vertical: ink superior empieza en y=370 justo debajo del badge (el badge termina en y=369); ink inferior hasta
  y≈1777; el shadow continúa hasta ~y=1809 (0.33 u).
- **Sombra**: sin banda oscura. El shadow (0.58 u) es más angosto que la barra nueva (0.6736 u) → sin franjas
  laterales; sólo asoma 0.33 u arriba (detrás del badge: y 338..369, idéntico antes/después: p.ej. y=352 centro
  (218,193,195) en ambos) y 0.33 u abajo: y=1778 centro (31,15,30) vs antes (32,15,30); y=1782 (36,13,29) vs
  (37,13,30); y≥1790 es el splash magenta de fondo oscurecido igual que antes (y=1790: (78,14,41) vs (80,14,44)).
  Footprint preservado: 0.58 × 15.485 u (antes 0.58×14.12 × (1.0,1.09668) = igual).
- **Orden de dibujo**: SlipScreen order 1 (P1) / 0 (P2) sin cambios; las bolas (order mayor) siguen delante;
  el divisor no solapa columnas (±2.34 u), panes ni viga (tope en −8.71).

**Restore del Editor:** `BallPass.unity`, edit mode, `dirty=False`; `PlayerPrefs LocalPvP` borrado (`<unset>`),
`TutorialMode` vacío. Sin cambios guardados en `Game.unity` desde el Editor (las 5 líneas son las del commit).

## 4. Gates (baseline vs post-cambio; logs `%TEMP%/opencode/balanza-divisor/{baseline_,}gates.log`)

| Gate | Baseline (inicio apply, HEAD `7518c03`) | Post-cambio | Paridad |
|---|---|---|---|
| `selftest_screen_kit.py` | PASS 47/47 | PASS 47/47 | = |
| `check_screen.py --screen <s>` (17 estáticas) | PASS 17/17 | PASS 17/17 | = |
| `check_screen.py --captures` partida/matchintro/victory/defeat (`--fresh <baseline>`) | PASS ×4 | PASS ×4 | = (UI oculta mundo; baseline no cambia) |
| `check_capture_diff.py --verify-manifest` | PASS 0 hallazgos | PASS 0 hallazgos | = |
| `check_placeholder_wiring.py --plan` | PASS 0 (286 YAML) | PASS 0 (286 YAML) | = |
| `audit_art_manifest.py` | FAIL 5 violaciones / 3 reglas | FAIL 5 violaciones / 3 reglas | = |
| `selftest_art_gates.py` | FAIL 25 casos / 6 hallazgos | FAIL 25 casos / 6 hallazgos | = |
| `check_placeholders.py` | FAIL 33 GENERATED / 3 bloqueadas / 36 filas / 2 hallazgos (`game_board_zone_veil_01.png`, ajeno) | FAIL 33 / 3 / 36 / 2 | = |
| `balanza_pieces.py selftest` | PASS | **PASS** (nuevo caso divider: 64×1408, opaco 60×1408, teal, 0 cálidos, determinismo) | = |
| `balanza_art.py selftest` | PASS 5/5 | PASS 5/5 | = |
| `build_screen.py --dry-run` (17) | 0 writes | 0 writes | = |
| Compilación Unity | — | 0 `error CS`, consola 0 errores | — |

## 5. Archivos del slice

| Archivo | Acción | Qué |
|---|---|---|
| `tools/art/balanza_pieces.py` | modificado | `DIVIDER_SIZE=(64,1408)`, `DIVIDER_MIN_W/MAX_W`, `_warm_px`, `_teal_px`, `divider_stats`, `redraw_divider`, CLI `divider OUT`, docstring, caso en `_selftest` |
| `Assets/Sprites/Balance/balance_divider_01.png` | nuevo | sprite 64×1408 RGBA (Pillow, sha256 `f3d1d0a4…`) |
| `Assets/Sprites/Balance/balance_divider_01.png.meta` | nuevo | copia del meta de la columna con guid `d19757589a94b0544af22b3420c21eca` |
| `Assets/Scenes/Game.unity` | modificado | +5/−5 líneas (§2) |
| `Docs/art/verify/balanza-divisor/README.md` | nuevo | este documento |
| `Docs/art/verify/balanza-divisor/p1-rest.png`, `p2-rest-pvp-flipped.png`, `divider-detail.png`, `divider-before-after.png`, `proof_divider.png` | nuevos | evidencia Play + crops + prueba Pillow |
| `Docs/art/vfx/balanza/README.md` | modificado | §5 follow-up `balanza-divisor` |
| `Docs/art/verify/balanza-art/README.md` | modificado | nota del follow-up `balanza-divisor` |

## 6. Desvíos / notas

1. **Tamaño real del sprite de sombra**: el explore estimó `sombra mas corta 2.png` 60×1475 px (0.60×14.75 u);
   el Sprite real mide **58×1412 px** (0.58×14.12 u @ PPU100) → footprint mundo 0.58×15.4851 u. La escala hija
   calculada en el design ((0.950066, 1.041921)) conserva exactamente el footprint viejo
   (0.1×10 = 1.0, 14.82×0.074 = 1.09668 → 0.58×1.0, 14.12×1.09668 = 0.58×15.485). Sin cambio de valores.
2. **Log preexistente al salir de Play (Editor)**: `Exception: Service Commander.ICommandQueue not found`
   en `GameManager.OnDestroy()` L703 (`ServiceLocator.Instance.GetService<ICommandQueue>()` cuando los
   servicios ya se desmontaron al salir de Play; la línea siguiente L711 sí usa `TryGetService` con comentario
   al respecto). Código no tocado por este change; no es `error CS` ni ocurre durante Play; consola 0 errores
   en edit mode/import. No se corrigió (fuera de alcance: sin cambios de C#).
3. **Bridge MCP del Editor**: tras salir de Play la sesión MCP de MatchBall se cayó del broker
   (`SocketException` en `StdioBridgeHost.ReadExactAsync` durante el domain reload) y el broker quedó viendo
   sólo otra instancia (`Topor`). Las comprobaciones finales del Editor (limpieza de `PlayerPrefs`, apertura de
   `BallPass.unity`, consola) se hicieron contra el listener stdio del propio Editor MatchBall
   (127.0.0.1:6401, `~/.unity-mcp/unity-mcp-port-19c0eb76.json`, framing `WELCOME UNITY-MCP 1 FRAMING=1`,
   comando `{"type":"execute_code","params":{…}}`). Cero impacto en el repo.
4. **Commit**: `fix(balance): restyle the centre divider bar to the v72 A look` (el task 4.3 sugería
   `feat(balance): restyle the middle divider with v72 A art`; se sigue el mensaje del orquestador).
5. **Alcance**: `BallsZone` (usa `Square` blanco pero su SpriteRenderer está deshabilitado) queda fuera, igual
   que en el design; sin cambios en `deliveries-v1.csv`, `provenance-v1.csv`, manifiesto, `ProjectSettings/*`,
   Adaptive Performance, `_Recovery`, `tools/dev/` (WIP ajeno intacto, no stageado).
