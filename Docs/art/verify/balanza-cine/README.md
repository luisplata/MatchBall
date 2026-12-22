# Verify — cinemática de balanza por causa (`balanza-cine`)

Evidencia de verificación de `BalanceResultCinematics` (P2) y de su hook en `GameManager`.
Estado de este run: **Play smoke EJECUTADO** (Editor 6000.3.10f1 vivo vía MCP `execute_code` +
`refresh_unity`, `Game.unity`; ver §5). Los 16 PNG de `captures/` son capturas **Play reales**
900×1900 (`ScreenCapture.CaptureScreenshot`); las de `previews/` (§4) siguen siendo previews
analíticos offline del rig, claramente rotulados como tales.

## 1. Archivos P2 (código)

| Archivo | Acción | Líneas |
|---|---|---|
| `Assets/Scripts/Presentation/Game/BalanceResultCinematics.cs` | nuevo | 283 |
| `Assets/Scripts/Presentation/Game/BalanceResultCinematics.cs.meta` | nuevo | 3 (guid `3f8a1c6e9d2b4b7a8e5c1f0d2a4b6c8e`, escrito a mano como el de P1) |
| `Assets/Scripts/Spaguetti/Game/GameManager.cs` | editado | +77 / −14 |

P1 (commit `da6d9d5`): `GameOverCause.cs`(+`.meta`), `IPlayer.cs`, `IMediatorBalance.cs`,
`Player.cs`, `HumanP2Player.cs`, `MachinePlayer.cs`, `Balance.cs`, `BalanceDangerShakeView.cs`.
Código P1+P2 cambiado: **~439 líneas** (`426 insertions / 19 deletions` incluyendo `.meta`);
P2 solo: 374 líneas (bajo 400, sin split).

## 2. Verificación estática (offline + Editor)

### 2.1 Compilación
- **Roslyn offline** (receta #4920, apply): 0 errores, 43 warnings CS únicos = baseline; 0 en
  `BalanceResultCinematics.cs`; único warning de `GameManager.cs`: `CS4014` preexistente de
  `ShowSplashScreen(...)` fire-and-forget (misma llamada, movida a `PlayBalanceThenPvPAsync`).
- **Compilación dentro del Editor Unity 6000.3.10f1 (este verify)**: `refresh_unity`
  (`mode=force, scope=all, compile=request`) → compiló los 12 archivos reales: **0 `error CS`**
  (Editor.log: 0 líneas `error CS` tras el refresh; 42 previas eran del primer compile antes del
  refresh porque `GameOverCause.cs` no estaba importado aún). Único `warning CS` en archivos
  tocados: `GameManager.cs(384,9): CS4014` (la misma llamada preexistente).
- **Reflexión en el Editor en Play** (codedom sobre `Assembly-CSharp`): `GameOverCause`
  (namespace `Spaguetti.Game`), `Presentation.Game.BalanceResultCinematics`, `Balance.IsBalancing`,
  `Presentation.Game.BalanceDangerShakeView.StopImmediately()` presentes y usados en runtime.

### 2.2 Gates Python (paridad con baseline, re-corridos tras el smoke)
| Gate | Resultado | Nota |
|---|---|---|
| `selftest_screen_kit.py` | **PASS 43/43** | igual que baseline |
| `check_screen.py --screen <s>` (17 pantallas) | **PASS 17/17** (0 hallazgos) | static |
| `check_screen.py --screen <s> --captures` (17) | **PASS 17/17** (0 hallazgos) | capturas vs baseline |
| `check_capture_diff.py --verify-manifest` | **PASS** (0 hallazgos) | manifiesto versionado |
| `check_placeholder_wiring.py --plan` | **PASS** (0 hallazgos; 283 YAML) | 1 captura sin declarar = gate `--require-captures` |
| `selftest_art_gates.py` | FAIL (25 casos, 4 hallazgos) | **preexistente/ajeno**: mapa de cambios viejo base `5014093` + ledger de arte; ningún hallazgo involucra `balanza-cine` |
| `audit_art_manifest.py` | FAIL | **preexistente/ajeno** (`FORMAT-JPG`, `MODE-TARGET ball_shadow_01.png`) |
| `check_placeholders.py` | FAIL (2 hallazgos) | **preexistente/ajeno** (`game_board_zone_veil_01.png` RGB≠RGBA) |

Los 3 FAIL son la misma deriva de arte/ledger documentada en el apply (WIP ajeno +
`Assets/Art/UI/**` no commiteado); ninguno nombra un archivo de este cambio y el diff
`da6d9d5^..HEAD` fuera de la evidencia sólo toca C# (12 archivos).

### 2.3 sha256 de referencia (sin cambios; idénticos a los del apply)
```
187d2637e164add8c0676c17f33b8ce1e0de22e7aba8bcef034e68b5ac096bbc  Assets/Scenes/Game.unity
6f3e08a106c245dda90b213fd881fc9225dca291ad5642b1657fb6032729ff58  Assets/Scenes/PvPResult.unity
```
17 contratos `Docs/art/screens/*.md` (primeros 16 hex), idénticos a los registrados en el apply:
`ballpass 94f0e26ff8ce9669`, `ballpassreward d47eb73e616bc1f8`, `configuracion 8aa7c20ba5b4e8b2`,
`defeat 40114f39829bd3c9`, `gameoptions 61a0cd9f8d931e51`, `instrucciones a6c06612567e402e`,
`lobby 5fb54520f5d0b08c`, `login 472f592a47db603a`, `mainmenu 11a6d3b7a4bb1ae8`,
`matching fe3147bc463f7373`, `matchintro 351088e0f2103d76`, `partida 8fb35758f0007278`,
`powerups 5513fb3dda4c225a`, `pvpresult 909dcfa841eb07aa`, `splash 51a5d90905741e96`,
`store 8503c6851919848a`, `victory 9020e239d82d9224`.

## 3. Contrato implementado (resumen para verificación)

- `GameManager.ResolveGameOver`: estado síncrono intacto (`_isGameOver`, `DisableControls`,
  `StopMusic`, `SfxMatchEnd`); calcula `playerWon`, `cause = ResolveCause(result)` y
  `featured = cause == Objective ? Winner : Loser` **antes** de todo `GameOver()`; incrementa
  `_resultBeatGeneration`; `player2.GetPlayer()?.GameOver()` genérico síncrono en el header;
  rama `_isLocalPvP` guarda `PvPWinner/PvPScoreLeft/Right` + `PlayMusic` + `Player1.GameOver()` y
  difiere `LandscapeLeft` + `ShowSplashScreen(...LoadScene("PvPResult"))` tras el beat; rama PvE
  difiere `ShowResultPanel(youWinPanel|gameOverPanel)` + `PlayMusic` + `AddExperience(playerWon)`
  tras el beat. `ShowResultPanel/PlayReveal/ArmResultPanelAsync/Finish` sin diff.
- `ResolveCause`: `Loser.IsGameOver()` → `Overflow` si `LastGameOverCause == Overflow`, si no
  `Imbalance` (fallback `Unknown`→`Imbalance`); sin `IsGameOver()` → `Objective`.
- `Balance.cs`: L81 (`TryBall !HaveSpace`) → `Overflow`; L158 (counter negativo) → `Unknown`;
  L218 (`IsTheLastPositionFulled`) → `Overflow`; L225 (`|onlyBalls L−R| > 3`) → `Imbalance`;
  `Path.TryGetBallInPosition` conserva `GameOver()` genérico (L150). `_isBalancing` true primera
  línea de `BalanceBothPaths` (L147), false justo antes del `foreach` final de `UpdatePositions`
  (L252); `IsBalancing` público.
- Implementadores (`Player`, `HumanP2Player`, `MachinePlayer`): `GameOver(GameOverCause)` registra
  causa ≠ `Unknown` y ejecuta el cuerpo de fin; `GameOver()` genérico **no** limpia la causa.
- `BalanceDangerShakeView.StopImmediately() { StopPulse(); }`.
- `PlayAsync`: null-safe; espera acotada a `IsBalancing` (≤0.35 s); `StopImmediately()`;
  `Rig.Capture` por nombres (`SplitBalance`/`SplitBalance (1)`, `BalanceLeftArt/RightArt`,
  `Line`/`LineaBase` + `LineRenderer` descendientes convertidos a `useWorldSpace=false`, bolas de
  ambos paths); 1 `DOTween.To` Lineal `SetUpdate(true).SetLink(owner)`; reloj
  `UniTask.Delay(UnscaledDeltaTime)`; `OperationCanceledException` silencioso; otra excepción →
  warning; `finally rig.Finish()` idempotente (kill tween, restaura targets y luego líneas en
  orden inverso). No toca board root ni serializados.

### 3.1 Matriz causa → protagonista → tiempos (medido en Play, §5)
| Causa (origen) | Protagonista | Pre-beat | PvE victoria | PvE derrota | PvP local (armado en PvPResult) |
|---|---|---|---|---|---|
| Objective (`_winCondition`) | Winner | 0.75 s | 1.80–1.85 s | 1.85–1.90 s | **~5.15 s** (0.75 + 1.50 + 1.50 + 1.40) |
| Overflow (`_fullBalanceCondition`) | Loser | 0.80 s | 1.85–1.90 s | 1.90–1.95 s | **~5.20 s** (0.80 + 1.50 + 1.50 + 1.40) |
| Imbalance (`_fullBalanceCondition`) | Loser | 0.85 s | 1.90–1.95 s | 1.95–2.00 s | **~5.25 s** (0.85 + 1.50 + 1.50 + 1.40) |

**Corrección al nominal del design §5.3/spec (3.65–3.75 s)**: el flujo PvP real e inmutable tiene
**dos** fades de 1.5 s, no uno: `TransitionService.ShowSplashScreen` (fade-in 1.5 s antes de
`LoadScene("PvPResult")`) y, ya en `PvPResultScreen.RevealAsync`, `HideSplashScreen()` (fade-out
1.5 s antes de `PlayReveal`). El propio baseline `resultados-cinematica` midió `REVEAL` a ~92
frames (1.53 s) tras la carga. Por eso el total real es `beat + 1.5 + 1.5 + 1.05 + 0.35` =
5.15–5.25 s a 60 fps (medido: armado a 5.0–5.2 s escalados / 5.7–6.2 s reales en Editor para
R4/R5/R6), y no `beat + 1.5 + 1.40`. El código cumple el MUST "splash y revelado sin cambios";
el número nominal de 3.65–3.75 del design/spec (y de la tabla anterior del README) omitía el
fade-out de 1.5 s de `PvPResult` → hallazgo de documentación (WARNING), no de implementación.

## 4. Curvas: muestras calculadas offline (`previews/`, NO capturas Play)

`preview_frames.py` porta `Evaluate()`/`Rig.Apply()` del C# a Python, verifica los valores de
referencia del design §6.4, los extremos exactos (p=0 y p=1 → 0°/1/1/0/0) y la continuidad a paso
0.001, y renderiza 13 frames esquemáticos del rig. Son **previews analíticos offline** (sin
arte/cámara/HUD); las capturas Play están en `captures/` (§5).

## 5. Play smoke — EJECUTADO (Editor 6000.3.10f1 + Unity MCP)

### 5.1 Método exacto
- **Acceso**: `mcp-for-unity` (stdio, `uvx --from mcpforunityserver==10.2.0`) contra el Editor vivo
  (`refresh_unity` una vez para importar `GameOverCause.cs`/`BalanceResultCinematics.cs`; luego
  `execute_code` con C# codedom para instalar el harness; `manage_editor play/stop`;
  `mcpforunity://editor/state` para esperar estados; `read_console` para la consola).
- **Arranque**: `Game.unity` activa en edit mode → `manage_editor play` → prelude
  `Tools/MatchBall/Dev` (DevGame → carga `Game`; `DevBootstrap ready ... session=prelude`).
  El harness se instala en Play y hace poll de `GameManager.ArePlayersReady()` cada 0.05 s; al
  quedar listo fija `Time.timeScale = 1` y `Time.captureFramerate = 60`, y dispara **0.45 s
  escalados** después con estado limpio (en todas las corridas finales: `isOver=False`,
  ambos jugadores `over=False cause=Unknown`, `gen=0`).
- **Reloj**: bajo `captureFramerate=60` el `Time.deltaTime` escalado queda fijo en 1/60 por frame
  (los `DOVirtual.DelayedCall(..., ignoreTimeScale:false)` usados para muestrear son exactos por
  frame: p.ej. 0.30 s = 18 frames). En cambio `Time.unscaledDeltaTime` sigue siendo el tiempo
  **real** del frame en el Editor sin foco (~16.7–22 ms; con stalls puntuales por capturas/carga).
  El beat/reveal/guardas corren en **unscaled** (`DOTween SetUpdate(true)`, `UniTask.Delay(...,
  UnscaledDeltaTime)`), así que la métrica fiel para ellos es `du = Time.unscaledTime - t0`; `f/60`
  da el equivalente a 60 fps (frames escalados).
- **Muestreo**: callbacks programados en frames escalados (1..12 cada frame; luego cada 3 hasta
  150; cada 6 hasta 300; cada 12 hasta 540; cada 30 hasta 810) que escriben a un log fuera del
  repo (`%TEMP%/opencode/balanza/run-R*.log`): `du`, `f`, escena, `gm.IsGameOver()`, `gen`,
  paneles (`activeSelf`, `CanvasGroup.alpha/interactable`, `Continue.IsInteractable`), estado de
  ambos jugadores (`coins/over/cause`), `GOLD`, `playerBallPass` (len), `PvPWinner/Scores`,
  pose del tablero protagonista relativa a la captura PRE (stem: ángulo firmado alrededor de
  `root.forward`, `dx/dy` en ejes del root, `sy`; panes: `dx/dy/sx/sy`; root: `dp/dr`; bolas:
  desplazamiento máx.; `LineRenderer`: `useWorldSpace` + delta world máx. de cada punto;
  `rest`: máx. desvío de targets y bolas vs PRE) y lo mismo para el tablero NO protagonista
  (`OTHER`). Nota: el callback de muestreo se crea antes que el tween del beat en DOTween, por lo
  que la pose leída va ~1 frame atrasada; los estados de panel/causa son del frame.
- **Capturas**: `ScreenCapture.CaptureScreenshot` a `captures/` (900×1900, PNG). Las capturas de
  fase dentro del beat se disparan por **umbral de pose** (se captura la primera muestra que cruza
  el umbral: p.ej. `panSy < 0.945` para el aplaste, `stemAng ≥ 65.5°` para el sostén), de modo que
  el nombre coincide con la fase aunque el Editor comprima frames; las de revelado/splash van por
  frame programado o por detección de `_reveal`. `Time.captureFramerate=60` no elimina los stalls
  de `CaptureScreenshot` (~0.05–0.1 s reales por captura), que se ven como saltos de `du`.
- **Clicks**: `PointerEventData` + `ExecuteEvents.Execute(go, ped, pointerClickHandler)` sobre el
  botón `Continue` real (respeta `Selectable.IsInteractable`, igual que un tap). Se registra
  `isIntBefore`, `handled` y la escena después. `handled=True` con el botón deshabilitado no
  navega (el handler de `Button` sale por `IsInteractable()`).
- **Causas forzadas por el sitio REAL** (estado sintético, documentado): Overflow L76 =
  `left.ballQueue[34] = ball` (Ball instanciada de `Assets/Prefabs/Ball/BallBlue.prefab`,
  reposicionada en `pathPoints[34]`; `HaveSpace()==false` ⇒ `nextFree=36`) + `Balance.TryBall(ball, Left)`;
  Imbalance L219 = `left.ballQueue[28..31] = 4 Ball` de colores distintos (`BallBlue/Green/Orange/Purple`
  en `pathPoints[i]`) + `right._counterBalance = 4` + `Balance.BalanceBothPaths()`; Objective =
  `AddPoints(100)` al ganador cuando `_winCondition` es `FirstTo100PointsRule` (o
  `_elapsedGameTime = 61` + `AddPoints(5/9)` si fuera `TimeAttackRule`; en las corridas finales fue
  FirstTo100 en R3/R5/R6/R7 y TimeAttack en R1/R4); R7 (extra) = `((IPlayer)p1).GameOver()` genérico
  (causa queda `Unknown`) para el fallback `ResolveCause → Imbalance`.
- **Monedas**: se sembró `_coins` por reflexión para los flujos de GOLD (23 derrota R1, 37 victoria
  R2) y scores PvP (100/40 en R4-R6; 7/0 en R5; 7 en R5). En PvE `FirstTo100` fija el score por sí
  mismo (`R3`: 100).
- **PvP local**: `PlayerPrefs LocalPvP="1"` antes de Play; `IsLocalPvP=True`, P2 = `HumanP2Player`,
  tablero P2 con `pos=(-0.73,0,0)` y `rot=(0,0,180)` (flip 180°) confirmado en el trigger.
- **Limitación de plataforma**: en el Editor, `Time.unscaledDeltaTime` es tiempo real; por eso en
  PvP las duraciones del beat/guarda (unscaled) y los fades de splash (scaled) avanzan a ratios
  distintos (p.ej. 1.5 s de fade = 90 frames ≈ 1.75 s reales con frames de ~19.5 ms). Los totales
  se reportan en ambas unidades.

### 5.2 Resultados por corrida

Todas las corridas finales: partida fresca, disparo a los 0.45 s escalados de `ArePlayersReady`,
`gen=0` y nadie `GameOver` antes del disparo. `trigger` = `t0`.

**R1 — PvE Overflow, P1 pierde (L76) → DEFEAT**
- Trigger f402 (`Time.time=7.090`), `gold=2204`, `p1=Player(0,over=False,Unknown)`,
  `p2=MachinePlayer(0,over=False,Unknown)`; `WC=TimeAttackRule`.
- Inyección: `left.ballQueue[34]=blue` en `pathPoints[34]=(-3.55,2.68)`, `haveSpace L=False/R=True`,
  `nextFreeL=36`; `TryBall` → `Succeeded` síncrono, `p1 over=True cause=Overflow`.
- Resolve (primer `gmOver=True`): **f1 `du=0.027`**. Pose samples (du / stem ang, `panL dy`, `panL sx/sy`, `stem sy`):
  swell **du 0.093**: sy 1.022 / sx 0.989 / dy +0.037 (cap `01`); squash **du 0.286→0.339**: sy 0.949→0.890,
  sx 1.017→1.040, dy −0.162→−0.319 (cap `02` a du 0.339); sostén **du 0.460**: sy 0.840, sx 1.060,
  dy −0.450, stem ang 0.00 (sin rotación), stem dy −1.361, `panL dx −0.041 / panR dx +0.103`
  (rattle horizontal); rebote **du 0.577**: sy 0.993, sx 1.018, dy −0.134; asentamiento
  **du 0.745**: sy 0.993; **du 0.796**: sy 0.980 (p≈0.92, `rest` 0.204) con panel aún inactivo.
- Fin de beat / panel: primer sample con `GameOverPanel` ACTIVE **f33 `du=0.875`**
  (`cg=0.466`, `int=False`, `contIsInt=False`); anterior f30 `du=0.796` inactivo →
  **beat ≈ 0.80–0.85 s** (nominal 0.80). Al mismo sample: `rest=0.0000`, `balls maxd=0.000`,
  `lines ws=True maxd=0.000`, `OTHER` todo 0.0000.
- Revelado: `cg` 0.466 (f33) → 0.783 (f36) → 0.965 (f39) → 1.000 (f42); `reveal=True` desde f33.
- Guarda/armado: `contIsInt=False` hasta f91 `du=1.900` (también en f78 `du=1.697`);
  `int=True/contIsInt=True` en **f94 `du=1.953`** (`cg=1.000`) → **armado ∈ (1.900, 1.953] s**
  (nominal 0.80 + 1.10 = 1.90).
- Clicks: f24 `du=0.695` (beat, sin panel) → `noTarget`; f79 `du=1.697` (guarda) →
  `isIntBefore=False handled=True sceneAfter=Game` (**ignorado**); f127 `du=2.505` (tras armado) →
  `isIntBefore=True handled=True` (**aceptado**, `RestartApplication`).
- Cierre: `END du=15.040 scene=BallPass gold=2227` (+23 = 23 coins × mult 1), `passLen 1593→1593`.
- `OTHER` (P2 IA): desvío máximo en toda la corrida **0.000000**.
- Capturas: `01_overflow_0.10` (du .093), `02_overflow_0.30` (du .339), `03_overflow_0.55`
  (du .577), `04_pve_defeat_reveal` (f70 `du=1.491`, panel DEFEAT a mitad de revelado).

**R2 — PvE Imbalance, P2 (IA) pierde (L219) → VICTORY (protagonista = tablero P2)**
- Trigger f388: `p1=Player(0)`, `p2=MachinePlayer(0)`; `WC=FirstTo100PointsRule`;
  `featured=p2 root=Player (2)` en `(5.35,0,0)`.
- Inyección L219: `left[28..31]=blue,green,orange,purple`, `right.cb=4`, `L.only=4 R.only=0`,
  `L.count=4 R.count=4`; `BalanceBothPaths` → `Succeeded`, `isBalancing=False`,
  `p2 over=True cause=Imbalance`.
- Resolve **f1 `du=0.039`**. Secuencia de ángulo del stem del tablero P2 (design §6.4):
  anticipación **du 0.069: −1.97°**; caída **du 0.287: +7.10°** (cap `05`), **du 0.458: +61.55°**
  (cap `06`); sostén **du 0.583: +67.00°** exacto (cap `07`; `panL dy −3.441`, `stem dy −2.128`);
  recuperación: f36 `du 0.846: +3.49°`; `rest=0.00` y `lines ws=True maxd=0` en f39.
- Panel: `WinPanel` ACTIVE **f39 `du=0.900`** (`cg=0.000`), anterior f36 `du=0.846` inactivo →
  **beat ≈ 0.85 s** (nominal 0.85). `cg` 0.000→0.712 (f42)→1.000 (f48). `reveal=True` desde f39.
- Armado: `contIsInt=False` en f94 `du=1.922`; `True` en **f96/f97 `du=1.971`** →
  **armado ∈ (1.922, 1.971] s** (nominal 0.85+1.05 = 1.90).
- Clicks: f24 (beat, sin panel) `noTarget`; f79 `du=1.600` (guarda) `isIntBefore=False` ignorado;
  f127 `du=2.475` aceptado.
- Cierre: `END scene=BallPass gold=2301` (+37), `passLen 1593→1594` (AddExperience persistió el doc).
- `OTHER` (P1): desvío máximo **0.000000** en toda la corrida.
- Nota de causa: el header llama `player2.GetPlayer()?.GameOver()` genérico tras `ResolveCause`;
  los samples muestran `p2 cause=Imbalance` antes y después ⇒ `GameOver()` genérico **no** pisa la causa.
- Capturas: `05_imbalance_0.20` (du .287), `06_imbalance_0.45` (du .458), `07_imbalance_0.55`
  (du .583, sostén 67°), `08_pve_victory_reveal` (f79 `du=1.600`, VICTORY a mitad de revelado).

**R3 — PvE Objective, P1 gana (`_winCondition` FirstTo100) → VICTORY**
- Trigger f403: `WC=FirstTo100PointsRule`, `featured=p1`. Inyección `AddPoints(p1,100)` →
  `p1 coins=100`; sin `GameOver` de jugador.
- Resolve **f2 `du=0.046`** (el `FixedUpdate` evalúa `_fullBalanceCondition` → inválido y luego
  `_winCondition` → `WinResult(P1,P2)`; `ResolveCause=Objective`; `featured=Winner=P1`; en log del
  Editor: `[GameOver] cause=Objective, featured=1`).
- Pose de celebración (tablero P1): **du 0.266**: `stemAng +4.51°`, `panSy 1.069`, `panSx 1.038`,
  `panDy +0.321` (cap `09`, p≈0.24); **du 0.445**: `stemAng −0.04°`, `panSy 1.090`, `panSx 1.050`,
  `panDy +0.551` (cap `10`; top exacto del design: p=0.5 → 1.09/1.05/0.55); `panSy` mín 1.000 en
  reposo; sin rotación residual.
- Panel: `WinPanel` ACTIVE **f39 `du=0.873`**, anterior f36 `du=0.794` inactivo → **beat ≈ 0.75 s**
  (+ latencia de resolve 0.046). `cg=0.635` en f39 → 1.000 luego. `rest=0.0000`, `lines ws=True
  maxd=0` desde f39.
- Armado: `contIsInt=False` en f94 `du=1.858`; `True` en **f96/97 `du=1.905`** →
  **armado ∈ (1.858, 1.905] s** (nominal 0.75+1.05 = 1.80; +resolve ≈1.846).
- Clicks: f24 `noTarget`; f73 `du=1.508` `isIntBefore=False` ignorado; f121 `du=2.307` aceptado.
- Cierre: `END scene=BallPass gold=2401` (+100 = 100 puntos × mult 1), `passLen 1594→1593`.
- `OTHER` (P2 IA): **no quedó intacto**: 1 bola que la IA ya tenía en vuelo al disparo terminó su
  comando (`TryBall`) durante el beat (bola `maxd 12.19`, `struct p 0.604`, `lmaxd 0.604` en f36;
  luego estático). No es el rig (sus targets son sólo del tablero protagonista): es el comando de
  IA en curso, comportamiento preexistente; el resultado/causa no cambian (ver §6).
- Capturas: `09_objective_0.25` (du .266), `10_objective_0.50` (du .445), `11_pve_objective_reveal`
  (f71 `du=1.402`).

**R4 — PvP local Overflow, P2 (humano) pierde (L76) → `PvPWinner="1"` (WinnerLeft)**
- Trigger f388: `localPvP=True`, `p2=HumanP2Player(0)`, P2 root `(-0.73,0,0) rot(0,0,180)`;
  `featured=p2`; seeds `p1=100, p2=40`; `WC=TimeAttackRule`.
- Inyección L76 en el tablero P2: `ballQueue[34]=blue` en `(3.50,-2.67)`; `TryBall` →
  `p2 over=True cause=Overflow`. Resolve **f1 `du=0.028`**.
- Beat Overflow en P2 (frame del tablero rotado 180°): `stemAng=0.00` siempre; `panSy` máx 1.030
  (f7 `du=0.136`), aplaste **f18 `du=0.327`: `panSy 0.912, panSx 1.032, panDy −0.262`** (cap `12`),
  sostén `panSy 0.840, panSx 1.060, panDy −0.450` en f21 `du=0.443`; restaurado (`rest=0.0000`,
  `lines ws=True maxd=0`) antes de salir de escena. `OTHER` (P1) desvío máximo **0.000000**.
- Splash: captura `13_pvp_splash` en f86 `du=1.524` (`scene=Game`, tablero P2 congelado bajo el
  splash oscureciéndose). Cambio a `PvPResult`: primer sample **f136 `du=2.418` (`f/60=2.267`,
  igual que R5)**; `screen.orientation = LandscapeLeft` no es observable en Editor (no-op).
- `PvPResult`: primer sample f136 → `winL=True winR=False scores=100/40`; `_reveal` detectado por
  primera vez **f229 `du=4.546` (`f/60=3.817`)** (poll de samples cada 6 frames, ±0.1 s);
  `wgAlpha` 0.000→1.000 al iniciar; `scores` cuentan 0/0→100/40; cap `14_pvpresult_left_reveal` en
  f241 `du=4.745` (scores 53/21 en pleno count-up, tarjeta izquierda resaltada).
- Armado: `contInt=False` en f300 `du=5.780` (`f/60=5.000`), `True` en **f312 `du=5.978`
  (`f/60=5.200`)** → **armado ∈ (5.780, 5.978] s reales / (5.000, 5.200] s a 60 fps**
  (flujo real: 0.80 + 1.50 + 1.50 + 1.40 = 5.20; el nominal 3.70 del design omitía el fade-out).
- Clicks: f24 (beat) `noTarget`; f201 `du=4.079` (fade-out del splash en `PvPResult`, ya con
  `continueButton` deshabilitado en `Awake`) `isIntBefore=False handled=True sceneAfter=PvPResult`
  (**ignorado**); f320 `du=6.111` `isIntBefore=True` **aceptado**.
- Cierre: `END scene=BallPass gold=2401→2401` (PvP no acredita), `pvpPrefs W='' L='' R=''`
  (consumidos por `PvPResultScreen.Awake`), `passLen 1593→1593`.
- Log Editor: `Game Over! Winner: Player, Loser: HumanP2Player` + `[GameOver] cause=Overflow, featured=2`.

**R5 — PvP local Objective, P2 gana (`_winCondition` FirstTo100) → `PvPWinner="2"` (WinnerRight)**
- Trigger f424: `localPvP=True`, `p2=HumanP2Player`, P2 root `(-0.73,0,0) rot(0,0,180)`,
  `featured=p2`; seeds `p1=7`; `WC=FirstTo100PointsRule`; `AddPoints(p2,100)` → `p2 coins=100
  p1 coins=7`. Resolve **f2 `du=0.042`**; Editor log: `[GameOver] cause=Objective, featured=2`.
- Beat Objective en P2 (flip 180°): **f15 `du=0.271` `stemAng +4.51°, panSy 1.069, panSx 1.038,
  panDy +0.322`** (cap `15`); pico `panDy 0.577` en f24 `du=0.486`; `panSy` máx 1.090; restaurado
  (`rest=0.0000`, `lines ws=True maxd=0`) antes de `LoadScene` (f135/f136). `OTHER` (P1) **0.000000**.
- `PvPResult` (primer sample f136; `du=2.939` por un stall real de ~0.5 s en la carga; en frames
  `f/60=2.267`, idéntico a R4): `winL=False winR=True scores` 7/100 (count-up 0/0→7/100);
  `_reveal` **f229 `du=4.485` (`f/60=3.817`)**; cap `16_pvpresult_right_reveal` en f241 `du=4.686`
  (scores 4/60 en count-up, tarjeta derecha resaltada).
- Armado: `contInt=False` en f300 `du=5.717` (`5.000`), `True` en **f312 `du=5.919` (`5.200`)** →
  **armado ∈ (5.717, 5.919] s / (5.000, 5.200] s a 60 fps** (0.75+1.50+1.50+1.40 = 5.15).
- Clicks: f18 (beat) `noTarget`; f201 `du=4.022` `isIntBefore=False` **ignorado**; f316 `du=5.982`
  `isIntBefore=True` **aceptado**.
- Cierre: `END scene=BallPass gold=2401→2401`, `pvpPrefs` consumidos `''`, `passLen 1593→1593`.

**R6 (opcional) — PvP local Imbalance, P2 pierde (L219) → P1 gana**
- Trigger f430: `localPvP=True`, `featured=p2` (flip 180°), seeds 100/40; `FirstTo100`;
  inyección L219 (`left[28..31]=blue,green,orange,purple`, `right.cb=4`, `L.count=R.count=4`) →
  `p2 over=True cause=Imbalance`. Resolve **f2 `du=0.053`**; Editor log:
  `[GameOver] cause=Imbalance, featured=2`.
- Beat Imbalance en P2 (frame del tablero rotado): `stemAng` máx **+67.00°** en f30 `du=0.524`;
  `panDy` mín −3.809; restaurado (`rest=0.0000`, `lines ws=True maxd=0`) antes de la carga;
  `OTHER` (P1) **0.000000**.
- `PvPResult`: primer sample f145 (`f/60=2.417`); `_reveal` **f235 `du=4.632` (`f/60=3.917`)**;
  armado ∈ **(5.967, 6.164] s reales / (5.200, 5.400] s a 60 fps** (0.85+1.50+1.50+1.40 = 5.25).
- Clicks: f30 (beat) `noTarget`; f201 `du=4.055` `isIntBefore=False` ignorado; f330 `du=6.264`
  `isIntBefore=True` aceptado. `END scene=BallPass gold=2401→2401`, `pvpPrefs=''`.
- Sin capturas dedicadas (R6 es opcional y el set documentado es de 16 PNG).

**R7 (extra) — PvE fallback `Unknown → Imbalance` (causa Unknown) → DEFEAT**
- Trigger f459: `WC=TimeAttackRule`, `featured=p1`; inyección `((IPlayer)p1).GameOver()` genérico →
  `p1 over=True cause=Unknown` (genérico no registra causa). Resolve **f1 `du=0.025`**:
  `ResolveCause` → `Imbalance` (`featured=loser=p1`); Editor log: `[GameOver] cause=Imbalance, featured=1`.
- Beat Imbalance en P1 (sin bolas; `sign` por defecto +1): `stemAng` −0.51° (f12) → +6.41 (f15) →
  +17.63 (f18) → +32.84 (f21) → +49.57 (f24) → **+67.00 (f27–f33)** → recuperación 52.74 (f36),
  35.36 (f39), 21.80 (f42)…; `panSy=1.000`, `rest` de pose coherente; `lines ws=False` durante el
  beat y restaurado (`rest=0.0000`, `lines ws=True maxd=0`).
- Panel `GameOverPanel` ACTIVE **f51/f52 `du=0.890`** (nominal 0.85 + 0.025); armado:
  `contIsInt=False` en f115 `du=1.967`, `True` en **f117/118 `du=2.019`** → **∈ (1.967, 2.019] s**
  (nominal 0.85+1.10 = 1.95).
- Clicks: f24 `noTarget`; f101 `du=1.733` `isIntBefore=False` ignorado; f136 `du=2.321` aceptado.
  `END scene=BallPass gold=2401→2401` (coins 0 ⇒ +0).
- `OTHER` (P2 IA): 1er tap de la IA en vuelo justo en el disparo (bola `maxd 0.504`, `struct`
  0.504 en f11; luego estático) — misma causa preexistente que R3, no el rig.

### 5.3 Restauración exacta y no-protagonista (resumen)
- En las 6 corridas con panel/reveal (R1–R5, R7): a partir del primer sample con panel activo o
  `PvPResult`, **0 violaciones** de restauración: `rest(p,r,s) = 0.0000/0.00/0.0000`, bolas
  `maxd=0.000`, `LineRenderer` `useWorldSpace=True` y `maxd=0.000` en todos los samples (hasta el
  final de la corrida / cambio de escena). Antes del panel, en el beat, se observó la conversión
  temporal `useWorldSpace=False` con las líneas siguiendo a `Line`/`LineaBase`.
- Tablero no protagonista: desvío máximo **0.000000** en R1, R2, R4, R5, R6 (toda la corrida).
  En R3 (P2 IA: bola en vuelo 12.19 u + asentamiento 0.60) y R7 (P2 IA: 0.50) el tablero de la IA
  se movió una vez por su propio comando `TryBall` ya encolado al resolver; después quedó fijo y
  nunca fue tocado por el rig (los targets del rig son del protagonista; el root nunca se movió:
  `root dp=0, dr=0` en ambos tableros en todos los samples).
- `BalanceDangerShakeView`: en todas las corridas el riesgo de P1 estaba en `Safe`/sin vibración
  activa (no se forzó un beat con shake activo); `StopImmediately()` se ejecuta siempre en
  `PlayAsync` (código) y el `LateUpdate` con `IsGameOver()==true` deja `Safe`; no se observó
  conflicto de poses (root en 0).

### 5.4 Índice de capturas Play (`captures/`, 900×1900, 16 PNG)
| Archivo | Disparo | Momento medido | Qué se ve |
|---|---|---|---|
| `01_overflow_0.10.png` | umbral swell | du 0.093 (f4) | tablero P1: balanza hinchada (+2.2 % sy, −1.1 % sx) |
| `02_overflow_0.30.png` | umbral aplaste | du 0.339 (f15) | P1 aplastada (sy 0.890, sx 1.040) hundida (dy −0.319) |
| `03_overflow_0.55.png` | umbral rebote | du 0.577 (f21) | P1 rebotando (sy 0.993, dy −0.134) |
| `04_pve_defeat_reveal.png` | frame 69 | du 1.491 (f70) | panel DEFEAT a mitad de revelado (placa+medallón+tokens) |
| `05_imbalance_0.20.png` | umbral caída | du 0.287 (f15) | P2 (IA) inclinada +7.10° con las 4 bolas inyectadas |
| `06_imbalance_0.45.png` | umbral caída tardía | du 0.458 (f21) | P2 inclinada +61.55°, platos y bolas acompañando |
| `07_imbalance_0.55.png` | umbral sostén | du 0.583 (f24) | P2 a +67.00° / dy −3.44 (sostén) |
| `08_pve_victory_reveal.png` | frame 78 | du 1.600 (f79) | panel VICTORY a mitad de revelado |
| `09_objective_0.25.png` | umbral lift | du 0.266 (f15) | P1 celebrando: +4.51°, sy 1.069, dy +0.321 (score 100) |
| `10_objective_0.50.png` | umbral top | du 0.445 (f21) | P1 en el tope: sy 1.090, sx 1.050, dy +0.551, ang 0° |
| `11_pve_objective_reveal.png` | frame 70 | du 1.402 (f71) | VICTORY a mitad de revelado |
| `12_pvp_overflow_0.30.png` | umbral aplaste | du 0.327 (f18) | P2 (tablero flip 180°): balanza aplastada en su frame |
| `13_pvp_splash.png` | frame 85 | du 1.524 (f86) | Game tras el beat, splash oscureciendo (P2 congelado) |
| `14_pvpresult_left_reveal.png` | `_reveal`+12f | du 4.745 (f241) | PvPResult WinnerLeft, scores 53/21 contando (→100/40) |
| `15_pvp_objective_0.30.png` | umbral lift | du 0.271 (f15) | P2 flip: celebración +4.51°, sy 1.069, dy +0.322 |
| `16_pvpresult_right_reveal.png` | `_reveal`+12f | du 4.686 (f241) | PvPResult WinnerRight, scores 4/60 contando (→7/100) |

### 5.5 Consola, compilación y cierre
- Consola (MCP `read_console`, errores+warnings) tras las corridas: sólo ruido preexistente del
  dev prelude/BallPass (`Service Commander.ICommandQueue not found`, `Error getting rewards, load
  dummys: Service IRewardFactoryService not found`) y un aviso del bridge MCP. **Ningún** error ni
  warning de `GameManager`, `BalanceResultCinematics`, `BalanceDangerShakeView` ni
  `PvPResultScreen`; ninguna línea `[BalanceResultCinematics]`/`balance beat failed`/`result reveal
  failed` en Editor.log.
- Editor.log: `[GameOver] cause=.../featured=...` de cada corrida coincide con la matriz
  (R1 Overflow/1, R2 Imbalance/Machine, R3 Objective/1, R4 Overflow/2, R5 Objective/2,
  R6 Imbalance/2, R7 Imbalance/1). Además, corridas naturales no controladas (harness instalado
  tarde) resolvieron solas con el código nuevo: `cause=Imbalance, featured=Machine` y
  `cause=Overflow, featured=1`.
- GOLD (PlayerPrefs, cambia con Continue en PvE): 2089 al inicio del verify → 2227 (R1 +23) →
  2264 (R2 intento) → 2301 (R2 final, +37) → 2401 (R3, +100); PvP y R7 no lo tocaron. Los primeros
  intentos descartados (R1 ×2) sumaron +69 y +46 por clicks de prueba mal cronometrados durante el
  ajuste del harness; se documenta como drift de PlayerPrefs del smoke (igual que smokes previos).
- XP: no se parseó el valor de experiencia; sí se verificó que `AddExperience` corre y persiste:
  el doc `playerBallPass` cambió de longitud 1593→1594 en R2 y 1594→1593 en R3; el bloque de
  `PlayBalanceThenPvEAsync` es byte-idéntico al anterior (sólo se movió).
- Cierre: Play detenido (`manage_editor stop`), Editor en edit mode, `Game.unity` activa; sin
  cambios en `Assets/`/escenas/contratos por el smoke (`git status` sólo muestra `captures/` nuevo
  bajo `Docs/art/verify/balanza-cine/` más el WIP ajeno preexistente).

## 6. Hallazgos y límites honestos

- **WARNING (documentación, no código)**: el nominal PvP del design §5.3/spec ("3.65–3.75 s") y de
  la tabla §3.1 del apply omitía el fade-out de 1.5 s de `PvPResultScreen.RevealAsync`
  (`HideSplashScreen`), que es parte del flujo sin cambios; el total real es beat + 1.5 + 1.5 +
  1.40 ≈ **5.15–5.25 s a 60 fps** (medido R4/R5/R6) y el comportamiento del código es correcto.
  Corregir la tabla en spec/design/README si se quiere precisión.
- **Observación (preexistente, no del cambio)**: en R3/R7 el comando `TryBall` de la IA ya estaba
  en vuelo cuando `ResolveGameOver` marcó `GameOver` a P2; el comando termina igual (bola y
  asentamiento del tablero IA) durante el beat. No afecta resultado, causa, beat ni restore.
- **Límites del smoke**: `Screen.orientation` es no-op en Editor (no verificable ahí);
  audio no audible vía MCP; el reloj unscaled del Editor (~19 ms/frame) comprime el beat en frames
  (los tiempos reales `du` coinciden con el nominal; `f/60` no es comparable 1:1 con `du` en PvP
  por los fades scaled); la pose muestreada va ~1 frame atrasada respecto del estado; el harness
  inyecta estado sintético por los sitios reales; el fallback de beat con `IsBalancing=true`
  (espera ≤0.35 s) y los caminos "nodos faltantes / tween muerto / escena descargada a mitad" no
  tuvieron una corrida dedicada (cubiertos por código, §3); no hay test automatizado de timing;
  dispositivo real 60 fps pendiente.
- `BalanceResultCinematics.cs.meta`/`GameOverCause.cs.meta` fueron escritos a mano en el apply;
  Unity los importó sin objeciones (compiló y corrió con esos scripts), `timeCreated` puede variar.
- La prosa vieja de `Docs/art/screens/{victory,defeat,pvpresult}.md` sigue describiendo sólo el
  revelado (drift ya documentado en `resultados-cinematica`); este cambio no los toca.
