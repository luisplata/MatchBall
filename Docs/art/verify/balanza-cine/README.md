# Verify — cinemática de balanza por causa (`balanza-cine`)

Evidencia de verificación de `BalanceResultCinematics` (P2) y de su hook en `GameManager`.
Estado de este run: **Play smoke PENDIENTE** — en esta sesión no hay Editor/MCP de Unity expuesto
como herramienta (sólo procesos `Unity.exe`/`mcp-for-unity.exe` ajenos a la sesión; no se condujo el
Editor vivo por un canal no autorizado ni se llamó `AssetDatabase.Refresh`). Lo que sigue distingue
siempre **verificado offline** de **pendiente en Play**.

## 1. Archivos P2 (código)

| Archivo | Acción | Líneas |
|---|---|---|
| `Assets/Scripts/Presentation/Game/BalanceResultCinematics.cs` | nuevo | 283 |
| `Assets/Scripts/Presentation/Game/BalanceResultCinematics.cs.meta` | nuevo | 3 (guid `3f8a1c6e9d2b4b7a8e5c1f0d2a4b6c8e`, escrito a mano como el de P1) |
| `Assets/Scripts/Spaguetti/Game/GameManager.cs` | editado | +77 / −14 |

Código cambiado en P2: **374 líneas** (283 + 91; additions+deletions, `.meta` excluido). Bajo el
presupuesto de 400 sin partir el bloque `Rig` en otro archivo.

Git diff de P2 acotado a: `Assets/Scripts/Presentation/Game/BalanceResultCinematics.cs(+.meta)`,
`Assets/Scripts/Spaguetti/Game/GameManager.cs`. Escenas, arte, contratos, baselines y placeholders:
sin cambios (`git status` sin modificaciones en `Assets/Scenes`, `Assets/Art`, `Docs/art/screens`,
`tools/art`; sólo WIP ajeno preexistente en `Assets/Art/Characters/`, `tools/art/check_character_rig.py`, etc.).

## 2. Verificación estática hecha (offline, real)

### 2.1 Compilación Roslyn (receta #4920)
- Copia de `Assembly-CSharp.csproj` a `.p2check.csproj` temporal con `Compile Include` para
  `Assets\Scripts\Presentation\Game\BalanceResultCinematics.cs` y
  `Assets\Scripts\Spaguetti\Game\GameOverCause.cs`; `dotnet build .p2check.csproj -t:Rebuild`
  contra los refs de Unity 6000.3.10f1 (`E:\Unity\6000.3.10f1`); temp csproj borrado.
- Resultado: **0 errores**, **43 warnings CS únicos = baseline** (los 43 preexistentes en archivos
  no tocados). `BalanceResultCinematics.cs`: **0 warnings**. El único warning en `GameManager.cs` es
  el `CS4014` preexistente de `ShowSplashScreen(...).Forget` implícito (misma llamada que en
  `ResolveGameOver` antes del cambio, ahora en `PlayBalanceThenPvPAsync` L384).
- No compilado dentro del Editor de Unity en esta sesión (sin MCP).

### 2.2 Gates Python
| Gate | Resultado | Nota |
|---|---|---|
| `selftest_screen_kit.py` | **PASS 43/43** | sin cambios |
| `check_screen.py --screen <s>` (17 pantallas) | **PASS 17/17** (0 hallazgos) | static |
| `check_screen.py --screen <s> --captures` (17) | **PASS 17/17** (0 hallazgos) | capturas vs baseline |
| `check_capture_diff.py --verify-manifest` | **PASS** (0 hallazgos) | manifiesto versionado |
| `check_placeholder_wiring.py --plan` | **PASS** (0 hallazgos) | 283 YAML escaneados |
| `selftest_art_gates.py` | FAIL (25 casos, 4 hallazgos) | **preexistente, ajeno**: ledger de arte (p. ej. `ball_normal_*_01.png` sha disco≠ledger, `REPLACE-SHA`, `APW-6 .cs` contra mapa base `5014093`). Ningún hallazgo nombra `BalanceResultCinematics.cs`; `GameManager.cs` sólo aparece en la lista genérica de `.cs` del mapa de cambios viejo, igual que decenas de scripts no tocados. |
| `audit_art_manifest.py` | FAIL | **preexistente, ajeno**: `FORMAT-JPG` (3 piezas), `MODE-TARGET` (`ball_shadow_01.png`); arte no tocado. |
| `check_placeholders.py` | FAIL (2 hallazgos) | **preexistente, ajeno**: `game_board_zone_veil_01.png` RGB (no RGBA); archivo rastreado sin modificar en este diff. |

Los tres FAIL anteriores son deriva de arte/ledger en el árbol actual (WIP ajeno y estado de arte
preexistente), no efectos de este cambio: el diff de P2 sólo contiene C# y ningún hallazgo los
involucra. Deben re-evaluarse en un árbol limpio antes de mergear (fuera de este alcance).

### 2.3 sha256 de referencia (al cierre de P2/P3; sin cambios en este diff)
```
187d2637e164add8c0676c17f33b8ce1e0de22e7aba8bcef034e68b5ac096bbc  Assets/Scenes/Game.unity
6f3e08a106c245dda90b213fd881fc9225dca291ad5642b1657fb6032729ff58  Assets/Scenes/PvPResult.unity
```
Contratos `Docs/art/screens/*.md` (17): primeros 16 hex de sha256, en orden alfabético:
`ballpass 94f0e26ff8ce9669`, `ballpassreward d47eb73e616bc1f8`, `configuracion 8aa7c20ba5b4e8b2`,
`defeat 40114f39829bd3c9`, `gameoptions 61a0cd9f8d931e51`, `instrucciones a6c06612567e402e`,
`lobby 5fb54520f5d0b08c`, `login 472f592a47db603a`, `mainmenu 11a6d3b7a4bb1ae8`,
`matching fe3147bc463f7373`, `matchintro 351088e0f2103d76`, `partida 8fb35758f0007278`,
`powerups 5513fb3dda4c225a`, `pvpresult 909dcfa841eb07aa`, `splash 51a5d90905741e96`,
`store 8503c6851919848a`, `victory 9020e239d82d9224`.
(`git status` no muestra cambios en `Assets/Scenes` ni `Docs/art/screens`, así que son también los
sha256 del inicio de este run.)

## 3. Contrato implementado (resumen para verificación)

- `GameManager.ResolveGameOver`: fija en el mismo frame `_isGameOver`, `DisableControls`, `StopMusic`,
  `SfxMatchEnd`; calcula `playerWon`, `cause = ResolveCause(result)` y
  `featured = cause == Objective ? Winner : Loser` **antes** de cualquier `GameOver()`; incrementa
  `_resultBeatGeneration`; llama síncrono `player2.GetPlayer()?.GameOver()`; rama `_isLocalPvP`
  guarda `PvPWinner/PvPScoreLeft/Right`, `PlayMusic`, `Player1.GameOver()`, y difiere
  `LandscapeLeft` + `ShowSplashScreen(...LoadScene("PvPResult"))` tras el beat; rama PvE difiere
  `ShowResultPanel(youWinPanel|gameOverPanel)` + `PlayMusic` + `AddExperience(playerWon)` tras el
  beat. `PlayReveal/ShowResultPanel/ArmResultPanelAsync/Finish` sin diff.
- `ResolveCause`: `Loser.IsGameOver()` → `Overflow` si `LastGameOverCause == Overflow`, si no
  `Imbalance` (fallback `Unknown`→`Imbalance`); sin `IsGameOver()` → `Objective`.
- `PlayAsync`: null-safe (`featured`/`owner`/`GetBalance()`/root → return); espera acotada a
  `Balance.IsBalancing` (≤0.35 s, `UniTask.Yield(PlayerLoopTiming.Update, token)`);
  `BalanceDangerShakeView.StopImmediately()`; `Rig.Capture` por nombres (`SplitBalance`/
  `SplitBalance (1)`, `BalanceLeftArt`, `BalanceRightArt`, `Line`, `LineaBase` + sus
  `LineRenderer` descendientes convertidos a `useWorldSpace=false`, bolas de `GetLeftPath()` +
  `GetRightPath()`); 1 `DOTween.To` Lineal `SetUpdate(true).SetLink(owner.gameObject)` con
  `Evaluate`; reloj `UniTask.Delay(TimeSpan, UnscaledDeltaTime, token)`; `OperationCanceledException`
  silencioso; otra excepción → warning; `finally rig.Finish()` idempotente (`Kill(false)`, restaura
  targets y luego líneas en orden inverso, borra la lista).
- Rig no toca el board root ni campos serializados; ejes y pivot se capturan del snapshot
  (`pivot` = medio de panes; `sign` = `GetOnlyBalls()` izq ≥ der → +1).
- `Finish` restaura `worldPos/worldRot/localScale` exactos y `useWorldSpace` + posiciones world
  (o locales si no era world-space) de cada `LineRenderer`.

### 3.1 Matriz causa → protagonista → tiempos nominales
| Causa (origen) | Protagonista | Pre-beat | PvE victoria | PvE derrota | PvP local (en PvPResult) |
|---|---|---|---|---|---|
| Objective (`_winCondition`) | Winner | 0.75 s | 1.80 s | 1.85 s | 3.65 s |
| Overflow (`_fullBalanceCondition`) | Loser | 0.80 s | 1.85 s | 1.90 s | 3.70 s |
| Imbalance (`_fullBalanceCondition`) | Loser | 0.85 s | 1.90 s | 1.95 s | 3.75 s |
(PvE = beat + revelado 1.05/1.10 s; PvP = beat + splash 1.5 s + revelado 1.40 s; la espera de
asentamiento suma ≤0.35 s sólo si `IsBalancing` seguía en true.)

## 4. Curvas: muestras calculadas offline (`previews/`, NO capturas Play)

`preview_frames.py` porta `Evaluate()`/`Rig.Apply()` del C# a Python, verifica los valores de
referencia del design §6.4, los extremos exactos (p=0 y p=1 → 0°/1/1/0/0) y la continuidad a paso
0.001, y renderiza **frames esquemáticos** del rig (stem, barra, platos, bolas) en el frame del
tablero. Son **previews analíticos offline**, sin arte/cámara/HUD del juego: sirven para revisar
las curvas, no sustituyen las capturas Play.

| Frame (`previews/`) | causa | p | t (s) | angle° | sx | sy | dx | dy |
|---|---|---|---|---|---|---|---|---|
| `01_imbalance_p0.06_anticipation` | Imbalance | 0.06 | 0.051 | −3.750 | 1.000 | 1.000 | 0 | 0 |
| `02_imbalance_p0.30_fall` | Imbalance | 0.30 | 0.255 | +13.000 | 1.000 | 1.000 | 0 | −0.3125 |
| `03_imbalance_p0.48_hold` | Imbalance | 0.48 | 0.408 | +67.000 | 1.000 | 1.000 | 0 | −1.2500 |
| `04_imbalance_p0.55_hold` | Imbalance | 0.55 | 0.468 | +67.000 | 1.000 | 1.000 | 0 | −1.2500 |
| `05_imbalance_p0.80_recover` | Imbalance | 0.80 | 0.680 | +18.560 | 1.000 | 1.000 | 0 | −0.3463 |
| `06_overflow_p0.08_swell` | Overflow | 0.08 | 0.064 | 0 | 0.9867 | 1.0267 | 0 | +0.0444 |
| `07_overflow_p0.30_squash` | Overflow | 0.30 | 0.240 | 0 | 1.0160 | 0.9515 | −0.0168 | −0.1566 |
| `08_overflow_p0.48_hold_rattle` | Overflow | 0.48 | 0.384 | 0 | 1.0600 | 0.8400 | +0.0355 | −0.4500 |
| `09_overflow_p0.70_rebound` | Overflow | 0.70 | 0.560 | 0 | 1.0068 | 1.0148 | −0.0055 | −0.0506 |
| `10_overflow_p0.92_settle` | Overflow | 0.92 | 0.736 | 0 | 1.0000 | 0.9800 | 0 | 0 |
| `11_objective_p0.25_lift` | Objective | 0.25 | 0.188 | +4.243 | 1.0354 | 1.0636 | 0 | +0.3889 |
| `12_objective_p0.50_top` | Objective | 0.50 | 0.375 | 0.000 | 1.0500 | 1.0900 | 0 | +0.5500 |
| `13_objective_p0.75_landing` | Objective | 0.75 | 0.562 | −4.243 | 1.0354 | 1.0636 | 0 | +0.2707 |

Notas de implementación de las curvas:
- **Reposo exacto** en p≤0 y p≥1: `Evaluate` devuelve `{sx=1, sy=1}` sin pasar por `sin(π)` (evita
  el `~1e-7` de `Mathf.Sin(Mathf.PI)`); además `Finish()` restaura los originales capturados.
- **Imbalance**: sólo el ángulo lleva `sign`; `dy = −1.25·…` es descenso local (a lo largo de
  `−root.up`) sin signo, según spec ("descenso local 1.25 u") y tasks 2.4 ("±67° y −1.25 u"). En el
  tablero P2 de PvP (root rotado 180° sobre Z) esto se ve como un descenso en el frame del tablero
  de P2 (para el observador P1 se ve rotado 180°, coherente con todo el tablero de P2).
- **Overflow**: `dx = sin(p·80)·rattle` (≈16 Hz a 60 fps), `rattle` máx 0.055 (sostén).
- **Objective**: `w = sin(πp)`, `sy = 1+0.09w`, `sx = 1+0.05w`, `dy = 0.55w − 0.12·sin(π·v)` para
  `p>0.55` con `v=(p−0.55)/0.45`, `angle = 6·sin(2πp)·w`.

## 5. Play smoke — PENDIENTE (plan y checklist exactos)

No ejecutado en este run: **sin Unity Editor/MCP accesible desde la sesión**. No hay capturas Play
en `captures/`; cuando se corra el smoke, guardar allí las capturas reales (900x1900) y reemplazar
esta sección por las tablas medidas (poses por sample, armado medido, clicks, restore, GOLD/XP/
`PvPWinner`/scores, consola).

Método (precedente `Docs/art/verify/resultados-cinematica/README.md`):
- Editor 6000.3.10f1, `Game.unity` activa/limpia; Play con prelude (auto carga `Game`); Unity MCP
  `execute_code`. `Time.captureFramerate = 60`, `Time.timeScale = 1`; muestreo con
  `Time.unscaledTime`; clicks con `PointerEventData` + `ExecuteEvents.Execute`; capturas con
  `ScreenCapture.CaptureScreenshot` (900x1900); logs `[SmokeBalanza]`.
- Capturar `ORIG` (poses de stem `SplitBalance`/`SplitBalance (1)`, `BalanceLeftArt`,
  `BalanceRightArt`, `Line`, `LineaBase`, 2–3 bolas; `useWorldSpace`/`positionCount`/`GetPosition`
  de `Line`/`LineaBase`/`Sombra`/`LineaBaseSombra`) de ambos tableros.
- Inyecciones por el sitio REAL (estado sintético, declararlo en README):
  - **Overflow L76**: `leftPath.ballQueue[34] = ball`; `balance.TryBall(ball, PathType.Left)`.
  - **Imbalance L219**: `leftPath.ballQueue[28..31] = 4 Ball` de colores distintos reposicionadas
    en `pathPoints[i]`; `rightPath._counterBalance = 4`; `balance.BalanceBothPaths()`.
  - **Objective**: `_winCondition` por reflexión; `FirstTo100PointsRule` →
    `((IMediatorBalance)jugador).AddPoints(100)`; `TimeAttackRule` → `_elapsedGameTime = 61f` +
    `AddPoints(5)`.
  - **PvP local**: `PlayerPrefs LocalPvP="1"` antes de Play.

| # | Modo | Causa | Disparo | Protagonista | Verifica | Capturas Play (pendientes) |
|---|---|---|---|---|---|---|
| R1 | PvE | Overflow | L76 en P1 | P1 | `LastGameOverCause=Overflow`; panel inactivo durante beat; DEFEAT; armado ≈1.90 s; clicks ignorados/operativos; restore exacto; P2==ORIG; GOLD/XP | `01_overflow_0.10`, `02_overflow_0.30`, `03_overflow_0.55`, `04_pve_defeat_reveal` |
| R2 | PvE | Imbalance | L219 en P2 (IA) | P2 | VICTORY con P2 desbalanceado; `MachinePlayer.LastGameOverCause=Imbalance`; inclinación/caída en tablero derecho; armado ≈1.90 s; restore exacto; P1==ORIG; XP/oro victoria | `05_imbalance_0.20`, `06_imbalance_0.45`, `07_imbalance_0.55`, `08_pve_victory_reveal` |
| R3 | PvE | Objective | `_winCondition` P1 | P1 | `ResolveCause=Objective`; celebración; VICTORY; armado ≈1.80 s; restore exacto; flujos | `09_objective_0.25`, `10_objective_0.50`, `11_pve_objective_reveal` |
| R4 | PvP local | Overflow | L76 en P2 | P2 (flip 180°) | `PvPWinner="1"`; beat 0.80 s; recién después `LandscapeLeft` + splash 1.5 s; `WinnerLeft`; armado ≈3.70 s; GOLD igual; restore exacto | `12_pvp_overflow_0.30`, `13_pvp_splash`, `14_pvpresult_left_reveal` |
| R5 | PvP local | Objective | `_winCondition` P2 | P2 (flip 180°) | `PvPWinner="2"`; beat 0.75 s; `WinnerRight`; armado ≈3.65 s; restore exacto | `15_pvp_objective_0.30`, `16_pvpresult_right_reveal` |
| R6 (opcional) | PvP local | Imbalance | L219 en P2 | P2 (flip 180°) | armado ≈3.75 s; `PvPWinner="1"` | — |

Samples por corrida: 0.00/0.15/0.30/0.45/0.60/fin-beat (0.75/0.80/0.85) y, en PvE,
+0.20/+0.50/+armado; en PvP además detección de `_reveal != null` en `PvPResult`. Restore exacto
contra `ORIG` (≤1e-6) al final del beat y tras el armado; tablero no protagonista == `ORIG` en todo
sample; clicks Continue en beat/revelado ignorados (`scene=Game`), tras armado → BallPass/PvPResult.

## 6. Límites honestos y pendientes

- **Play smoke no ejecutado** (sin MCP/Editor en la sesión): todo lo de §5 queda pendiente. La
  evidencia de §2–§4 es offline (compilación Roslyn, gates, curvas analíticas).
- No verificado en Play: tiempos de armado reales, restauración exacta en runtime, clicks
  ignorados/operativos, flujos GOLD/XP/`PvPWinner`/scores, consola sin errores nuevos, y que
  `Balance.IsBalancing`/`StopImmediately()`/`Line`+`Sombra` se comporten como espera el diseño.
- `BalanceResultCinematics.cs.meta` fue escrito a mano (Unity no corrió); guid válido y único;
  Unity puede reescribir `timeCreated` pero no el guid.
- `Screen.orientation = LandscapeLeft` es no-op en Editor Windows; audio no audible vía MCP;
  estado inyectado sintético; QA en dispositivo real pendiente.
- La prosa de timings totales en `Docs/art/screens/{victory,defeat,pvpresult}.md` y READMEs viejos
  sigue describiendo sólo el revelado; el pre-beat y los totales viven en esta evidencia (seguimiento
  opcional, fuera de alcance).
- Tuning visual (ángulos/offsets/escalas) es la primera propuesta del design; validar legibilidad
  en Play y registrar valores finales acá si cambia.
- En el tablero P2 de PvP local el beat se aplica en el frame del tablero (rotado 180°): se ve
  rotado 180° desde el asiento de P1, coherente con el tablero de P2.
