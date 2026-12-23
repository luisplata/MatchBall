# Verify — cinemática de balanza física y derrame (`balanza-cine-fisica`)

Evidencia de `balanza-cine-fisica` (delta de `resultados-claros`): beat de balanza más largo con
física 2D runtime real para las causas de derrame, handle de restauración diferida y hook en
`GameManager`.

> **Estado de este run (sdd-verify): Play smoke R1–R7 EJECUTADO** (Editor 6000.3.10f1 + Unity MCP,
> `Game.unity`, `Time.captureFramerate=60`, reloj unscaled). 28 capturas Play reales 900×1900 en
> `captures/` (abajo §7.4). Física, restore exacto, release diferido, armado y flujos medidos en §7;
> hallazgos y límites honestos en §7.5. Evidencia previa del apply (compilación, reflexión, gates,
> sha256, curvas offline en `previews/` — **no** capturas — y 2 corridas de sanidad) queda en §4–§6.

## 1. Slices, commits y archivos

| Slice | Commit | Archivos | Líneas |
|---|---|---|---|
| P1 | `08cbbf4` `feat(game): add runtime physics spill for balance pans and balls` | `Assets/Scripts/Presentation/Game/BalancePhysicsSpill.cs` (+`.meta`), `Assets/Scripts/Spaguetti/Balance/BallanceControllerArt.cs` | +223 / −1 (helper 211 + meta 3 + `SetSuspended` 9) |
| P2 | `6db2d69` `feat(game): make the balance beat tip and spill with physics` | `Assets/Scripts/Presentation/Game/BalanceResultCinematics.cs`, `Assets/Scripts/Spaguetti/Game/GameManager.cs` | +300 / −79 (379 líneas cambiadas; cinematics 252/73, GameManager 48/6) |
| P3 | este commit `docs(game): add balance physics cinematic verification notes and offline previews` | `Docs/art/verify/balanza-cine-fisica/**` | 0 código |

Código P1+P2 cambiado: **+523 / −80 = 603 líneas** (P2 solo 379, bajo el presupuesto de 400 por PR;
el total supera 400 como preveía el forecast → 2 PRs encadenados). Sin `Co-Authored-By`.

`BalanceResultCinematics.cs` pasó de 283 → 462 líneas; `GameManager.cs` 842. Sin `[SerializeField]`
nuevos, sin YAML, sin arte/contratos/baselines/kit/ProjectSettings.

## 2. Contrato implementado (resumen para verificación)

### 2.1 Constantes y timeline (`BalanceResultCinematics`)

`ImbalanceSeconds = 1.50f`, `OverflowSeconds = 1.40f`, `ObjectiveSeconds = 1.00f`,
`TiltSeconds = 0.45f`, `SquashSeconds = 0.35f`, `SettleTimeoutSeconds = 0.35f`.
`DetachProgress = Imbalance TiltSeconds/ImbalanceSeconds = 0.30 (0.45 s)`, `Overflow SquashSeconds/
OverflowSeconds = 0.25 (0.35 s)`, `Objective 1`.

| Fase | Imbalance (1.50 s) | Overflow (1.40 s) | Objective (1.00 s) |
|---|---|---|---|
| A: DOTween rig completo | p 0–0.30 (0–0.45 s): anticipación −5° y caída a ±67° / dy −1.25 | p 0–0.25 (0–0.35 s): hinchazón +3 % y aplaste sx 1.06 / sy 0.84 / dy −0.45 con rattle `sin(p·140)` | p 0–1 (0–1.00 s): curva actual |
| Desprendimiento | p = 0.30 (0.45 s) | p = 0.25 (0.35 s) | — |
| B: sostén + física | 0.45–1.50 s | 0.35–1.40 s | — |
| Fin del beat | `Hold()`: tween muerto, sostén exacto, handle devuelto | idem | `Finish()`: restore exacto, devuelve `null` |
| Restore PvE | `OnComplete` del `DOFade` del panel: +0.15 s victoria / +0.18 s derrota | idem | al final del beat |

Curvas exactas: design #4927 §4.3 (`p=0` ⇒ reposo exacto en las tres; Imbalance sostén 67°/−1.25
sin recuperación; Overflow sostén 1.06/0.84/−0.45/dx 0 sin rebote; Objective sin cambios y
`sin(π)=0` en `p=1`). Verificado offline en §5.

### 2.2 `PlayAsync` y `BalanceBeatHandle`

`PlayAsync(IPlayer featured, GameOverCause cause, MonoBehaviour owner) : UniTask<BalanceBeatHandle>`:
null-safe; espera acotada a `IsBalancing` (≤0.35 s); `BalanceDangerShakeView.StopImmediately()`;
`Rig.Capture(balance, root, cause, owner)`; un `DOTween.To` lineal `SetUpdate(true).SetLink(owner)`;
reloj `UniTask.Delay(Duration, UnscaledDeltaTime, token)`; Objective → `rig.Finish(); return null;`;
Imbalance/Overflow → `rig.Hold(cause)` y `new BalanceBeatHandle(rig)`; `OperationCanceledException`
→ null; otra excepción → warning + null; `finally { if (!handedOver) rig?.Cancel(); }`
(`Cancel()`: owner vivo → `Release()`, owner destruido → `Abandon()`).

`BalanceBeatHandle` (público, `Presentation.Game`, mismo archivo): `IsActive`, `Release()`
(idempotente: kill tween → `_spill.Release()` → restaurar targets → restaurar líneas → reanudar
controllers con una pasada `UpdatePositions()` en try/catch), `Abandon()` (idempotente: kill tween
y limpia listas sin restaurar; la descarga de escena limpia los objetos runtime).

### 2.3 `Rig` extendido

- Targets con `role` (`Stem`, `PanLeft`, `PanRight`, `LineRoot`, `Ball`), `leftSide`, `detached`.
  Lado que se derrama: el de más `GetOnlyBalls()` (empate → izquierda) = `_sign > 0` = `_spillLeft`.
- `Capture`: guarda paths, panes, `_sign`, `_spillLeft`, `_owner`, `_root`, `_cause`,
  `_detachProgress`; suspende todos los `BallanceControllerArt` del balance (`SetSuspended(true)`).
- `Apply`: saltea `detached`; al cruzar `Progress >= _detachProgress` llama `Detach()` (una vez).
- `Detach`: `mid = 0.5·(panL + panR)` (pose de sostén); en cada `LineState.beam` (`Line` y su
  sombra) corta el extremo `_spillLeft ? 0 : 1` a `InverseTransformPoint(mid)`; llama
  `BalancePhysicsSpill.Launch(pan, pathDelLado, _root, owner, _cause, _spillLeft)`; marca
  `detached` al pan y las bolas del lado derramado. `LineaBase` y el stem quedan con el rig.
  Un fallo en el handoff se loguea (`[BalanceResultCinematics] detach failed`) y no propaga (ver §9).
- `Hold`: `Tween.Kill(false)`, `Progress = 1`, `Apply(cause)` (hold exacto; dispara Detach si faltó).
- `Finish` (Objective) y `Release`: kill tween, física liberada antes de tocar transforms, targets
  exactos, `RestoreLines()` (orden inverso, `useWorldSpace` + puntos world), `ResumeControllers()`
  (`SetSuspended(false)` + `UpdatePositions()` por controller en try/catch), limpieza.

### 2.4 `GameManager` (release diferido)

- Campo runtime `BalanceBeatHandle _beatHandle` + helper idempotente `ReleaseBeatHandle()`
  (toma el handle, lo anula y llama `Release()`).
- `PlayBalanceThenPvEAsync`: `handle = await PlayAsync(...)`; si `this == null ||
  generation != _resultBeatGeneration` → `handle?.Abandon(); return;`; si no `_beatHandle = handle;`
  y sigue el bloque panel/música/XP sin cambios.
- `PlayBalanceThenPvPAsync`: idem; `_beatHandle = handle;` y siguen `Screen.orientation =
  LandscapeLeft` + `ShowSplashScreen(() => LoadScene("PvPResult"))` sin cambios (el handle queda
  vivo bajo el splash; `OnDestroy` lo abandona, sin restore visible).
- Puntos de `ReleaseBeatHandle()`: (1) `OnComplete(ReleaseBeatHandle)` en el `DOFade(1f,
  won ? 0.15f : 0.18f)` del panel en `PlayReveal`; (2) `ArmResultPanelAsync` tras
  `Finish(); group.alpha = 1f; group.interactable = true;`; (3) catch de `PlayReveal` antes de
  `Finish()`; (4) `ShowResultPanel` si `panel == null` antes del return.
- `OnDestroy`: primer bloque `var beat = _beatHandle; _beatHandle = null; if (beat != null)
  beat.Abandon();`. Nunca `Release()` en descarga.
- `ShowResultPanel`/`PlayReveal` (salvo el `OnComplete` y el catch)/`Finish`/Continue/Duplicate/
  NextScene/oro/XP/música/flags PvP sin cambios.

### 2.5 `BalancePhysicsSpill` y `BallanceControllerArt` (P1; magnitudes re-calibradas en la ronda de tuning 2)

Ver design #4927 §6–§7 y §7.5 (ronda de tuning 2): bolas reutilizan `Rigidbody2D` (gravityScale
1.2, damping 0.05/0.25, Interpolate, Continuous) y `CircleCollider2D` (enabled, no-trigger,
material runtime 0.55/0.25); plato con `Rigidbody2D` (mass 1.2, gs 1.4, damping 0.05/0.1,
ω `outward·140°/s`) + `BoxCollider2D` de diseño **0.64×0.52** apoyado del lado opuesto a la primera
bola en reposo (`offset y = −ballSide·0.40`) y `Physics2D.IgnoreCollision` plato↔bolas del derrame
(el plato queda entre las bolas en el tablero PvP flip 180°; se deshace en `Release()`); piso
`BalanceSpillFloor` **26×0.5** con borde superior `= lowest − 1.0` (`lowest` = pieza más baja
entre plato y bolas) bajo `owner.transform`; impulsos en espacio mundo: eje
`outward = (spillLeft ? −1 : +1)·sign(root.right.x)` e `inward = −outward`, velocidad lateral
`bringIn = clamp((fueraDeCuadro + 0.5)/(0.6·t_caída), 0, 8)` (vista ortográfica de `Camera.main`;
fallback `±4.74`) aplicada a todo el cúmulo (Imbalance lateral `bringIn`, lift 2.0; Overflow
lateral `max(U(0.8,1.6), bringIn)`, lift `U(2,3)`) y al plato (`0.9·bringIn`, mín 0.6; Overflow
0.8). `Release()` idempotente restaura campo a campo (y deshace `IgnoreCollision`) y destruye
RB/BoxCollider2D/piso/material. `BallanceControllerArt.SetSuspended(bool)` + early-return en
`UpdatePositions()`.

## 3. Matriz causa → protagonista → tiempos

| Causa | Protagonista (`featured`) | Lado que se derrama | Beat | PvE victoria (beat+1.05) | PvE derrota (beat+1.10) | PvP local @60fps (beat+1.50+1.50+1.40) |
|---|---|---|---|---|---|---|
| Objective (`_winCondition`, nadie `IsGameOver`) | Winner | — (sin física) | 1.00 s | **2.05 s** | **2.10 s** | **5.40 s** |
| Overflow (`GameOver(Overflow)`) | Loser | más `GetOnlyBalls()` (empate izq.) | 1.40 s | **2.45 s** | **2.50 s** | **5.80 s** |
| Imbalance (`GameOver(Imbalance)` / fallback `Unknown`) | Loser | más `GetOnlyBalls()` (empate izq.) | 1.50 s | **2.55 s** | **2.60 s** | **5.90 s** |

Notas: PvE = beat + revelado existente (victoria `WinRevealSeconds 1.05`, derrota
`LoseRevealSeconds 1.10`) + espera acotada ≤0.35 s si `IsBalancing`. PvP = beat + fade-in splash
1.50 + fade-out `PvPResultScreen.HideSplashScreen` 1.50 + revelado+guarda 1.40 (el flujo sin
cambios; ver `Docs/art/verify/balanza-cine/README.md` §3.1).

## 4. Verificación estática (auto)

### 4.1 Compilación en Unity Editor 6000.3.10f1 (apply P2)

- Trigger: MCP `refresh_unity` (`mode=force, scope=all, compile=request`); el primer wait expiró a
  60 s con `compiling=True`; a los ~18 s `compiling=False`, `scriptCompilationFailed=False`,
  escena activa `Assets/Scenes/Game.unity`.
- Consola MCP (`read_console`, `types=error`): **0 entradas** ⇒ **0 `error CS`**.
- Warnings en archivos tocados: sólo `Assets\Scripts\Spaguetti\Game\GameManager.cs(412,9): warning
  CS4014` (la llamada preexistente `ShowSplashScreen(...)`, misma que `balanza-cine` documentó en
  `GameManager.cs(384,9)`). **0** warnings de `BalanceResultCinematics.cs`, `BalancePhysicsSpill.cs`
  o `BallanceControllerArt.cs`.
- P1 se compiló offline con Roslyn (0 errores, 43 warnings únicos = baseline).

### 4.2 Reflexión en el Editor (MCP `execute_code`, `Assembly-CSharp`)

```
consts=1,5/1,4/1/0,45/0,35/0,35
PlayAsync=Cysharp.Threading.Tasks.UniTask`1[Presentation.Game.BalanceBeatHandle]
handle=yes methods=get_IsActive,Release,Abandon, IsActive=Boolean
spill=yes Launch=BalancePhysicsSpill(6) Release=Void
art=yes SetSuspended=yes
gmField=BalanceBeatHandle gmRelease=yes
```
(`ImbalanceSeconds/OverflowSeconds/ObjectiveSeconds/TiltSeconds/SquashSeconds/SettleTimeoutSeconds`;
`BalanceBeatHandle.IsActive/Release/Abandon`; `BalancePhysicsSpill.Launch(6)/Release`;
`BallanceControllerArt.SetSuspended`; `GameManager._beatHandle` + `ReleaseBeatHandle`.)

### 4.3 Gates Python (re-corridos en P2)

| Gate | Resultado | Nota |
|---|---|---|
| `selftest_screen_kit.py` | **PASS 43/43** | igual que baseline |
| `check_screen.py --screen <s>` (17 pantallas) | **PASS 17/17** (exit 0) | static |
| `check_screen.py --screen <s> --captures` (17) | **PASS 17/17** (exit 0) | capturas vs baseline |
| `check_capture_diff.py --verify-manifest` | **PASS** (0 hallazgos) | manifiesto versionado |
| `check_placeholder_wiring.py --plan` | **PASS** (0 hallazgos; 283 YAML) | 1 captura sin declarar = gate `--require-captures` |
| `selftest_art_gates.py` | FAIL (25 casos, 4 hallazgos) | **preexistente/ajeno** (mapa base viejo + ledger); ningún hallazgo nombra este cambio |
| `audit_art_manifest.py` | FAIL | **preexistente/ajeno** (`FORMAT-JPG`, `MODE-TARGET ball_shadow_01.png`) |
| `check_placeholders.py` | FAIL (2 hallazgos) | **preexistente/ajeno** (`game_board_zone_veil_01.png` RGB≠RGBA) |

Re-corridos en `sdd-verify` (post smoke R1–R7): mismos resultados exactos (kit 43/43;
`check_screen` static 17/17 y `--captures` 17/17 PASS 0 hallazgos; `check_capture_diff
--verify-manifest` PASS; `check_placeholder_wiring --plan` PASS 283 YAML; FAIL preexistentes
`selftest_art_gates` 25 casos/4 hallazgos, `audit_art_manifest`, `check_placeholders` 2 hallazgos);
sha256 de §4.4 re-verificados idénticos tras el smoke. La consola del Editor y `Editor.log` no
tuvieron errores/warnings del código nuevo (§7.5).

### 4.4 sha256 de referencia (sin cambios)

```
187d2637e164add8c0676c17f33b8ce1e0de22e7aba8bcef034e68b5ac096bbc  Assets/Scenes/Game.unity
6f3e08a106c245dda90b213fd881fc9225dca291ad5642b1657fb6032729ff58  Assets/Scenes/PvPResult.unity
5cdca2da0c015869216c9976a233c888e636718457729b0c74e6d4032d3576c1  ProjectSettings/Physics2DSettings.asset
04c070e2f9716503b8014933b8603d21edbf3784afb00e32a2633a0ecee075f2  ProjectSettings/TimeManager.asset
```
17 contratos `Docs/art/screens/*.md` (primeros 16 hex, idénticos a `balanza-cine`):
`ballpass 94f0e26ff8ce9669`, `ballpassreward d47eb73e616bc1f8`, `configuracion 8aa7c20ba5b4e8b2`,
`defeat 40114f39829bd3c9`, `gameoptions 61a0cd9f8d931e51`, `instrucciones a6c06612567e402e`,
`lobby 5fb54520f5d0b08c`, `login 472f592a47db603a`, `mainmenu 11a6d3b7a4bb1ae8`,
`matching fe3147bc463f7373`, `matchintro 351088e0f2103d76`, `partida 8fb35758f0007278`,
`powerups 5513fb3dda4c225a`, `pvpresult 909dcfa841eb07aa`, `splash 51a5d90905741e96`,
`store 8503c6851919848a`, `victory 9020e239d82d9224`.

## 5. Chequeo offline de curvas (`previews/`, NO capturas Play)

`preview_curves.py` (en esta carpeta) porta `Evaluate()`/`DetachProgress()` del C# a Python,
verifica las referencias del design #4927 §4.3, reposo exacto en `p=0`, sostén en `p=1` de
Imbalance/Overflow, reposo en `p=1` de Objective, espejo de signo y continuidad a paso 0.001.
Salida en `previews/curve_checks.txt` (**RESULT: PASS**, 70 checks) y 6 frames esquemáticos
(`previews/01..06_*.png`) del **rig DOTween**; en los frames de desprendimiento el lado derramado se
dibuja punteado con la leyenda "detached side: pan + its balls are owned by Physics2D from here
on" (la trayectoria física no se simula acá). Son previews analíticos offline, claramente rotulados
"NOT a Play capture". Los armados cubren el código C# real (no `Mathf.Lerp` ni colisiones).

Valores verificados: Imbalance p=0.045 ⇒ −5°/0; p=0.15 ⇒ +7.208°/−0.212; p=0.30/0.5/1 ⇒ 67°/−1.25.
Overflow tp=0.15 (p=0.0375) ⇒ 0.985/1.03/+0.05; p=0.125 ⇒ 0.9977/0.9978/−0.0348 rattle −0.0083;
p=0.25/0.5/1 ⇒ 1.06/0.84/−0.45/0. Objective p=0.25 ⇒ sy 1.0636/dy 0.3889/ang 4.24°; p=0.5 ⇒
1.09/0.55/0°; p=1 ⇒ reposo.

## 6. Play sanity del apply — EJECUTADO (2 corridas reales, no es el smoke R1–R7)

Método: Unity Editor 6000.3.10f1 + MCP `manage_editor play/stop`; `Game.unity` activa; prelude del
proyecto (`DevGame` → `Game`); harness C# mínimo por `execute_code` (`%TEMP%/opencode/balanza-fisica/
sanity.cs`, `sanity2.cs`; logs `sanity.log`, `sanity2.log`): polling de `GameManager.ArePlayersReady()`
cada 0.05 s, disparo a los 0.45 s escalados, `Time.timeScale = 1` (sin `captureFramerate`), muestreo
por `DOVirtual.DelayedCall` escalado + unscaled para la ventana de release. Inyección Overflow L81
real: `left.ballQueue[34] = blue` en `pathPoints[34]` (`HaveSpace()==false`, `nextFree=36`) +
`Balance.TryBall(ball, Left)` → `Succeeded`, `p1 over=True cause=Overflow`, `balancing=False`.

**Resultado (sanity2, PRE sincronizado) — PvE Overflow, P1 pierde → DEFEAT:**

| Medición | Valor medido | Nominal |
|---|---|---|
| Suspend de arte | `ctrls=2/susp=2` durante todo el beat; `susp=0` tras release | — |
| Swell/aplaste | du 0.065: panL sy 1.029; du 0.167: 1.015; du 0.251: 0.969; du 0.333: 0.895 | hinchazón +3 % → 1.06/0.84/−0.45 |
| Desprendimiento (primer `panRB=True`) | entre du 0.333 y du 0.401 (panL sy 0.840, `floor=True`) | 0.35 s |
| Física plato | `Rigidbody2D gs=2.0`; v inicial (−1.04, 0.01), ω −139.7°/s; cae a y −9.61 y reposa (gs 2.0, `floor` top ≈ −10.07); giro > 20° | gs 2.0; v (outward·0.9, 0.4), ω outward·140 |
| Física bolas (2 en `leftPath`) | `grav=2`, `trig=0`, maxV 1.40 → 17.19, maxDisp hasta 13.29 u; contacto con piso (cambio de signo / reposo) | gs 2.2, v (outward·U(1.2,2.4), U(0.5,1.4)) |
| Beam cortado | `lrMaxd=1.8874` con `lrWs=False` durante el beat (extremo izq. del haz al punto medio) | corte al desprendimiento |
| Handle | `handle=True` desde du 1.42/1.435 (panel `cg=0.000`) | al terminar el beat |
| Fade del panel | `cg` 0.000 (du 1.435) → 0.419 (1.472) → 0.608 (1.500) → 0.810 (1.539) → 0.951 (1.575) → 0.982 (1.593) → 1.000 + release | 0.18 s (derrota) |
| Release | entre du 1.593 y 1.628 (`handle=False`, `panRB=False`, `floor=False`, `cg=1.000`) | beat 1.40 + 0.18 = 1.58 s |
| Restore | `rest(maxd=0.0000, maxrot=0.00, lrWs=True, lrMaxd=0.0000)`; bolas `grav=0, trig=2`; pan sin RB/BC; piso ausente; `susp=0`; `sy=1.000`; estable hasta du 4.0 | exacto |
| Panel | `lose=ACTIVE(cg=1.000)` en el primer sample post-release; `win=inactive` | DEFEAT |

**Hallazgo del harness (importante para R1–R7):** en la primera corrida (`sanity.log`) el PRE se
capturó con el path vacío antes de inyectar la bola; tras el release el `UpdatePositions()` obligatorio
de `Release()` resincronizó el pan/haz a la última bola inyectada (salto de 9.6 u leído como
`rest=9.5964`). En el flujo real, la `TryBall` exitosa anterior ya corrió
`BalanceBothPaths → UpdatePositions`, así que el estado real tiene el pan en la última bola. La
segunda corrida (`sanity2`) llamó `Balance.BallancesControllerArtUpdatePositions()` tras la
inyección y antes de capturar PRE/llamar `TryBall`: restore exacto (`0.0000`). **El harness de
`sdd-verify` debe sincronizar el arte tras la inyección sintética** (o capturar PRE después de
sincronizar); de lo contrario verá un resync legítimo, no un fallo de restore.

Otras observaciones de las corridas: la física corre a 50 Hz mientras el beat es unscaled; en el
Editor hubo un stall real de ~0.3 s entre du 1.353 y 1.679 en `sanity.log`; los stalls pueden
saltear la ventana `handle=True` (~0.18 s) ⇒ muestrear la ventana de release con `DOVirtual.
DelayedCall(..., ignoreTimeScale: true)` como en `sanity2`. Consola MCP tras ambas corridas: **0
errores**, 0 entradas de `BalanceResultCinematics`/`BalancePhysicsSpill`/`GameManager`; Play
detenido, Editor en edit mode, `Game.unity` activa.

## 7. Play smoke R1–R7 — EJECUTADO en `sdd-verify` (Editor 6000.3.10f1 + Unity MCP, 7 corridas reales)

> Estado: **R1–R7 ejecutados** (7 corridas Play reales, partida fresca cada una), **28 capturas PNG
> 900×1900** en `captures/`. El harness/evidencia del verify vive fuera del repo en
> `%TEMP%/opencode/balanza-fisica/` (`template.cs`, `gen_harness.py`, `h_R1..R7.cs`, `run_one.sh`,
> `mcp.py`, `exec_code.py`, `state.py`, `analyze.py`, `report.py`, logs `run-R*.log`). La consola
> del Editor y `Editor.log` no registraron ningún error/warning del código nuevo (§7.5).

### 7.1 Método exacto

- **Acceso**: `mcp-for-unity` (stdio, `mcpforunityserver==10.2.0`) contra el Editor vivo
  (`Assets/Scenes/Game.unity` en edit mode); `manage_editor play` → prelude `DevGame` → `Game`;
  `execute_code` instala el harness en Play; `manage_editor stop` tras cada corrida
  (`mcp.py`/`exec_code.py`/`state.py`/`run_one.sh`).
- **Reloj**: `Time.timeScale = 1`; `Time.captureFramerate = 60` al quedar `ArePlayersReady()`;
  disparo 0.45 s escalados después; muestreo por frame escalado (`f`, `ds = Time.time - ts0`) y por
  `DOVirtual.DelayedCall(..., ignoreTimeScale: true)` en la ventana del release (`u1.36..u2.26`).
  En el Editor sin foco el tiempo real (`du = Time.unscaledTime - t0`) avanza ~1.15–1.28× el
  escalado (`ds`): el beat/armado (unscaled) y la física/fades (escalados) se reportan en ambas
  unidades; a 60 fps reales `du == ds`.
- **Capturas**: `ScreenCapture.CaptureScreenshot` (900×1900 PNG) disparadas por **estado/pose**
  (umbral de pose o primer frame con `panRB`/`spillDisp`/`mCgInt`/handle), no por tiempo fijo;
  `[autocap ...]` en el log registra el instante real de cada PNG.
- **Clicks**: `ExecuteEvents.Execute(Continue, PointerEventData, pointerClickHandler)` sobre el
  botón real; 1 click programado en pleno beat (`f24`, sin panel → `noTarget`) y 3/2 clicks
  **guiados por estado**: durante el fade (`0.02 < cg < 0.98`), en guarda (`cg=1, !interactable`) y
  tras armado (`interactable` en el `CanvasGroup`); en `PvPResult` cuando `continueButton` está
  deshabilitado y cuando pasa a interactable.
- **Inyección sintética por los sitios reales** (§7.2): tras inyectar `ballQueue`/`_counterBalance`
  se llama `fb.BallancesControllerArtUpdatePositions()` **antes** de capturar PRE y de disparar la
  acción (hallazgo #4930). PRE = pose de stem/panes/Line/LineaBase/bolas, LRs (ws+puntos), firma de
  física de cada bola (componentes/campos) y del plato, `_suspended`, piso/material ausentes,
  paneles inactivos. La acción real se ejecuta después: `TryBall` (Overflow L81), `BalanceBothPaths`
  (Imbalance L225), `AddPoints`/`_elapsedGameTime=61` (Objective).

### 7.2 Estado sintético inyectado y reglas activas

| # | WC (log) | Seed monedas | Inyección (pre) + acción (post-PRE) | Resolve (du) |
|---|---|---|---|---|
| R1 | FirstTo100PointsRule | `p1._coins=23` | `left.ballQueue[28/30/32/34]=BallBlue/Green/Orange/Purple` en `pathPoints[i]`, `right._counterBalance=4`, `L.only=4 R.only=0 L.count=R.count=4, lastFulled=False`; acción `BalanceBothPaths()` → `Succeeded, over=True cause=Imbalance` | f1 0.046 |
| R2 | TimeAttackRule | `p1._coins=23` | `left.ballQueue[28/30/32]=B/G/O`, `[34]=BallPurple`; `L.haveSpace=False nextFree=36, R.haveSpace=True`; acción `TryBall(bb, Left)` → `Succeeded, over=True cause=Overflow` | f1 0.035 |
| R3 | TimeAttackRule | `p1._coins=37` | igual a R1 sobre la balanza de **P2 (MachinePlayer, root `Player (2)` en (5.35,0,0) rot 0, right=(+1,0,0))**; `BalanceBothPaths()` → `p2 over=True cause=Imbalance` | f1 0.080 |
| R4 | TimeAttackRule | — | sin inyección; `_elapsedGameTime=61; AddPoints(p1,5)` → `p1=5 p2=0` | f1 0.034 |
| R5 | FirstTo100PointsRule | `p1=100, p2=40` | Overflow (como R2) sobre P2 humano **flip 180°** (root `Player (2)` en (−0.73,0,0) rot 180, right=(−1,0,0)); `TryBall` → `p2 over=True cause=Overflow` | f1 0.036 |
| R6 | FirstTo100PointsRule | `p1=100, p2=40` | Imbalance (como R1) sobre P2 flip; `BalanceBothPaths()` → `p2 over=True cause=Imbalance` | f1 0.045 |
| R7 | FirstTo100PointsRule | — | sin inyección; `AddPoints(p2,100)` → `p2=100 p1=0` | f1 0.029 |

Lado derramado en R1–R7: **izquierda** (`L.only=4 ≥ R.only=0` ⇒ `_spillLeft=true`,
`spillPath=leftPath`, `pan=BalanceLeftArt`). `outward = (spillLeft ? −1 : +1)·sign(root.right.x)`:
R1–R4 (right=+1) → −x mundo; R5/R6 (right=−1, flip 180°) → **+x mundo** (sale del lado exterior de
su plato, verificado por velocidades iniciales `pan v=(0.96,−11.84)`/`w=+73°/s` y bolas `v≈(+1.2..+2.1, +0.5)`).

### 7.3 Resultados por corrida (medidos)

Tiempos como `du` (reloj real del Editor) y `ds`/`f÷60` (frame escalado). Nominal = design §4.2.

**R1 — PvE Imbalance, P1 pierde → DEFEAT (ámbar `GameOverPanel`)**
- Resolve f1 `du=0.046`. Tilt: cap `01` `du=0.316` (stem 8.80°); **detach** primer `panRB=True` f24
  `du=0.548` (nominal beat-rel 0.45; beat arrancó ≈0.08–0.10 s tras el trigger medido por el fin
  `1.55−1.50`); stem exacto `67.00°`, `panL dy=−3.509`, `panMaxDisp 6.62`, `panMaxRot 66.2°`.
- Handle `_beatHandle != null`: primera muestra `u1.42 du=1.553` (= beat 1.50 + latencia resolve)
  hasta `f75 du=1.751`; **release ∈ (1.751, 1.765] s** = panel visible (1.553) + fade 0.18 (≈1.73)
  + muestreo; panel `cg` 0→1 durante el fade; click en fade `du=1.614` y guarda `du=1.751`
  `isIntBefore=False handled=True sceneAfter=Game` (ignorados); **armado** `int=True` entre
  `f126 du=2.618` y `f129 du=2.671` (nominal 2.60); click accepted → `BallPass`.
- Física: plato `Rigidbody2D gs=2.00 simulated=True`, `v` inicial `(−0.64,−0.28)`/`w=−79.8°/s`
  (nominal `(−0.70,−0.20)`, ω −80°), `BoxCollider2D 1.44×0.70 @(0,−0.07)` (bounds reales del sprite
  `Square (2)` ×0.92, no 0.64×0.64), `maxV 9.49`, `maxW 252°/s`, `maxDisp 6.62`, `maxRot 66.2°`;
  **contacto plato-piso/bolas a `du≈1.22`** (`y≈−7.79`, `v` salta `(−0.63,−5.34)→(3.21,+1.41)`:
  **cambio de signo de `vy`** +ω −47, `dw −25`); bolas (4, `gs=2.20, isTrigger=False, enabled=True,
  mat=BalanceSpill`), detach en `(−5.05,−4.74) (−6.15,−4.28) (−7.26,−3.80) (−8.36,−3.33)`, `v` init
  `1.09–1.48`, `maxV 9.7–18.5`, `maxW 128–567°/s`, `maxDisp 4.78–7.97 u`; contactos pelota-pelota
  persistentes (`minSep 1.19` ≤ diámetro 1.2, `pairClose 92` muestras) y pelota-plato/bolas a
  `du≈1.22` (bola0 `vy` salta `dvy_exc +8.7`, `w −220→+567`; bola1 `dvx −4.35`); `floorSamples 33`
  (`floorY=−8.85`, superficie `−8.60`). **Ninguna bola toca el piso** (`bounce=0`): caen por
  `x ≤ −5.7`, fuera del ancho del piso (±5.2) y del frame (±4.74) → ver §7.5.
- Restore: `f75 du=1.765` en adelante `restOk=True` en las 48 muestras restantes (`rest
  p=0.0000 r=0.00 s=0.0000`, `lines ws=True maxd=0.0000`, `sigDiff=0`, `panSigOk=True`
  `rb=0 bc=0 cols=0 childs=2`, `floor=False`, `mat=0`, `susp=0`); pasada obligatoria de
  `UpdatePositions()`: `dAfter=0.00000 lrAfter=0.00000 suspAfter=0` (`[postrelease-resume]`).
- `OTHER` (P2 IA): desvío máximo **0.000000**. Fin: `END scene=BallPass gold=2470` (2447+23 =
  23 coins × mult 1), `passLen 1593→1593`.

**R2 — PvE Overflow, P1 pierde → DEFEAT**
- Resolve f1 `du=0.035`. Squash: cap `07` `du=0.291` (`panSy 0.963, panSx 1.012, panDy −0.240`);
  sostén `panSy 0.840 panSx 1.060 dy −0.450` (cap `08`); **detach** f19 `du=0.439` (nominal 0.35 +
  latencia/resolve).
- Handle `u1.36 du=1.436` → `f72 du=1.597`; **release ∈ (1.597, 1.643] s** = 1.436 + fade 0.18
  (1.62) ✓; clicks fade `du=1.495` y guarda `du=1.643` ignorados (`isIntBefore=False handled=True
  sceneAfter=Game`); **armado** entre `f123 du=2.502` y `f126 du=2.551` (nominal 2.50); click
  accepted → `BallPass`.
- Física: plato `gs=2.00`, `v` init `(−1.04,0.01)`/`w −139.7°/s` (nominal `(−0.90,+0.40)`/ω −140),
  `maxV 12.97`, `maxW 846°/s` (giro por colisiones), `maxDisp 7.35`, `maxRot 51.2°`; **múltiples
  contactos del plato** `du 1.418–1.597` (`y −7.71..−8.52`: `v` salta `(−1.52,−12.88)→
  (−7.98,−4.65)` con `dw +464`, luego `(−5.89,−3.66) w +846` — piso/bordes de bolas); bolas (4)
  detach en `x=−3.63..−3.64, y −2.13..1.18`, `v` init `1.39–2.06`, `maxV 12.7–14.8`, `maxDisp
  5.85–6.94`; contactos pelota-pelota (`minSep 1.10`, `pairClose 54`) y pelota-plato a
  `du≈1.42` (bola0 `dvx +2.84 dvy_exc +6.76`, `w −178→−665`; bola1 `dvy_exc +4.0`) y `du≈1.60`
  (bola1 `dvx −5.76 dvy_exc +10.83`, bola2/3 `dvy_exc +7.0`); `floorSamples 35`. Ninguna bola llega
  a asentarse: al release (`du 1.62`, física escalada ≈0.85 s) están en `y −4.5..−7.9, x −4.4..−5.8`.
- Restore: desde `f72 du=1.643` `restOk=True` en las 51 muestras restantes; `sigDiff=0 panSigOk=True
  floor=False mat=0 susp=0`; `[postrelease-resume] dAfter=0.00000 lrAfter=0.00000 suspAfter=0`.
- `OTHER` (P2 IA): `0.6036 u` en f30 (bola IA en vuelo preexistente, igual a `balanza-cine` R3/R7;
  root 0.0000). Fin: `BallPass gold=2493` (+23), `passLen 1593→1593`.

**R3 — PvE Imbalance, P2 (IA) pierde → VICTORY (protagonista `Player (2)` en (5.35,0,0))**
- Resolve f1 `du=0.080`; tilt cap `13` `du=0.422` (stem 21.38°); **detach** f20 `du=0.584`
  (nominal 0.45 + resolve 0.08 + muestreo).
- Handle `u1.42 du=1.580`; **release ∈ (1.580, 1.774] s** (stall del Editor de ~0.1 s entre muestras;
  esperado 1.58 + fade 0.15 = 1.73); clicks en guarda `du=1.774` ignorado; **armado** entre
  `f123 du=2.601` y `f126 du=2.644` (nominal 2.55 + resolve 0.08 = 2.63 ✓); accepted → `BallPass`.
- Física (**visible y legible**: tablero P2 derrama hacia el centro de la pantalla): plato
  `gs=2.00 v (−0.63,−0.28) w −79.8`; `maxV 9.95 maxW 265.5°/s maxDisp 6.58 maxRot 66.7°`; **bounce
  del plato** a `du=1.211` (`y≈−7.78`: `v (−0.45,−8.76)→(3.15,+1.20)`) ✓ signo de `vy`; bolas
  detach en `(−0.37,−4.74) (−1.47,−4.27) (−2.58,−3.80) (−3.68,−3.33)`, `maxV 10.0–13.2`, `maxDisp
  3.33–5.10`, **rebotes en piso contados por signo de `vy`: bola0=2, bola1=2, bola3=1** (bola2=0,
  frena en colisión), `minSep 1.19 pairClose 86`, `floorSamples 36`.
- Restore: desde `u1.60 du=1.774` `restOk=True` en las 49 muestras restantes; `sigDiff=0
  panSigOk=True floor=False mat=0 susp=0`; `[postrelease-resume] dAfter=0.00000 lrAfter=0.00000`.
- `OTHER` (P1): **0.000000**. Fin: `BallPass gold=2530` (2493 + 37 = 37 coins × mult 1),
  `passLen 1593→1594` (`AddExperience(true)` persistió el doc).

**R4 — PvE Objective, P1 gana → VICTORY (sin física ni handle)**
- Resolve f1 `du=0.034`; celebración: cap `16` `du=0.321` (`stemAng 4.34°, panSy 1.065, panSx 1.036,
  panDy 0.304`, p≈0.25–0.30; curva actual); `_beatHandle` **nunca** no-null, `panRB/panBC/floor/
  mat` nunca presentes (`physSamples 102`, `floorSamples 0`); **restaurado al fin del beat**:
  `restOk=True` desde `f54 du=1.046` (panel activo) en las 58 muestras restantes.
- Panel `WinPanel` activo en `f54 du=1.046` (beat 1.0 + resolve); click en fade `du=1.122` y guarda
  `du=1.229` ignorados; **armado** entre `u1.96 du=2.094` y `f117 du=2.129` (nominal 2.05 + paso de
  frame); accepted → `BallPass`.
- `OTHER` (P2 IA): `0.6036 u` (bola IA en vuelo, preexistente). Fin: `gold=2535` (2530 + 5 =
  `AddPoints(p1,5)` × mult 1), `passLen 1594→1593`.

**R5 — PvP local Overflow, P2 humano pierde (tablero flip 180°) → `PvPWinner="1"`, WinnerLeft**
- Resolve f1 `du=0.036`; squash cap `18` `du=0.312` (`panSy 0.948 panSx 1.017 panDy −0.355`);
  **detach** f19 `du=0.432`; `pvpPrefs(W='1',L='100',R='40')` en las 95 muestras de `Game`;
  `gold=2535` y `passLen 1593` intactos.
- Handle: `f75 du=1.454` (beat 1.40 + resolve) y **sigue vivo** en todas las muestras `Game` hasta
  `f162 du=2.987` (última del escenario); `releaseDu=-1` (nunca `Release()`); `PvPResult` primer
  sample `f168 du=4.450` (la carga de escena consumió ~1.4 s reales): `floor=False spillMat=0`
  (piso/material/componentes runtime destruidos con la descarga; `OnDestroy → Abandon`),
  `winL=True winR=False scores=0/0→100/40`, `reveal` (fade-out splash 1.5 s escalado) primera
  detección `f258 du=5.940 ds=4.300`; **armado** `contInt=True` entre `f336 ds=5.600` y `f338
  ds=5.633` (f÷60) (nominal 5.80 @60fps; en Editor `ds/du≈0.87` por el ratio escalado/unscaled);
  click bloqueado en `PvPResult` `du=4.450` (`isIntBefore=False handled=True sceneAfter=PvPResult`)
  y accepted tras armado `du=7.321` → `BallPass`.
- Física (frame flip): plato `gs=2.00 v (+0.96,−0.28→) init (1.08,·) w +145.6°/s` (signo **+**
  coherente con `outward=+x`), `maxV 34.68 maxW 657°/s maxDisp 37.2 maxRot 102.5°`; bolas detach en
  `(3.58, 1.97/0.92/−0.14/−1.20)` (a la derecha del centro), `v` init `1.48–2.09`, contactos
  plato↔bola1/bola2 a `du≈1.16` (`bola1 dvx +6.96 dvy_exc +4.22`, `bola2 dvx +2.74`; plato `dw
  −122`) los desvían a `x +5.5..+8.7`; bola3 toca el **borde derecho del piso** (`du≈1.356`, `x
  5.27`, `vy −13.9→+5.43`, `bounce=1`); el resto cae fuera del piso (`x>5.2`) y **sigue cayendo
  bajo el splash** (`maxDisp 35–55 u`, `maxV 34–46 u/s` a `du 2.99`; `20_pvp_overflow_splash` los
  muestra ya fuera de cuadro).

**R6 — PvP local Imbalance, P2 humano pierde (flip 180°) → `PvPWinner="1"`, WinnerLeft**
- Resolve f1 `du=0.045`; tilt cap `22` `du=0.358` (16.58°); **detach** f25 `du=0.548`; stem 67.00°;
  `pvpPrefs(W='1',L='100',R='40')` en las 96 muestras `Game`; `gold/passLen` intactos.
- Handle `f78 du=1.551` vivo hasta `f168 du=3.110`; `releaseDu=-1`; `PvPResult` primer sample
  `f174 du=3.799`: `floor=False spillMat=0`, `winL=True winR=False`, `revealFirst f264 du=5.286
  ds=4.400`; **armado** entre `f340 ds=5.667` y `f342 ds=5.700` (f÷60; nominal 5.90 @60fps);
  blocked click `du=3.799` ignorado; armed `du=6.638` → `BallPass`.
- Física: plato `v init (0.63,0.28) w +79.8°/s maxV 44.38 maxW 494.8°/s maxDisp 51.01 maxRot
  179.7°`; bolas detach en `(4.14,4.50) (5.55,3.90) (6.65,3.43) (7.75,2.96)` (ya fuera de cuadro
  salvo la primera), `minSep 1.19 pairClose 46`, contacto plato↔bola0 `du≈1.602` (`dvx +5.75
  dvy_exc +17.31`, `w −110→−969`; plato `dvx +3.12 dw −524`); `bounce=0` (todas caen fuera del piso
  `x>5.2`), `maxV 33–49 u/s`, `maxDisp 35–61 u` al final del splash.

**R7 — PvP local Objective, P2 gana → `PvPWinner="2"`, WinnerRight (sin física/handle)**
- Resolve f1 `du=0.029`; `ACT FirstTo100 AddPoints(p2,100)`; cap `26` `du=0.322` (`stemAng 4.40°,
  panSy 1.066, panSx 1.037, panDy 0.310`); cap `27` splash `du=1.710 ds=1.600` (restaurado
  `rest=0.0000`, ya bajo el splash); `_beatHandle` nunca presente; `panRB/floor/mat` nunca;
  `restOk=True` desde `f57 du=1.075` en las 46 muestras; `pvpPrefs(W='2',L='0',R='100')` en las 91
  muestras `Game`; `gold=2535 passLen=1593` intactos.
- `PvPResult` primer sample `f147 du=3.201 ds=2.467`: `floor=False spillMat=0`, `winL=False
  winR=True scores=0/0→0/100`, `revealFirst f240 du=4.763 ds=4.017`; **armado** entre `f318
  ds=5.300` y `f320 ds=5.333` (f÷60; nominal 5.40 @60fps); blocked click `du=3.201` ignorado;
  armed `du=6.128` → `BallPass`.
- `OTHER` (P1): **0.000000**.

**Restore — resumen (R1–R4, R7)**: en TODAS las muestras posteriores al release/fin de beat:
`rest(p,r,s) = 0.0000 / 0.00 / 0.0000`, `LineRenderer` `useWorldSpace=True` y `maxd=0.0000` (el
corte del haz y el espacio local se deshacen), bolas con `gravityScale=0.00`, velocidad 0,
`interpolation/collisionDetectionMode/angularDamping/interpolation` originales (`sigDiff=0`:
firma por bola igual a PRE: `rb=1 col=1 gs=0.0000 ld=0.0000 ad=0.0500 ip=0 cd=0 sim=True cEn=True
trig=True mat=null`), plato sin `Rigidbody2D`/`BoxCollider2D` (`panSig rb=0 bc=0 cols=0 childs=2`),
`BalanceSpillFloor` ausente, `PhysicsMaterial2D "BalanceSpill"` ausente (`mat=0`),
`BallanceControllerArt._suspended=0` en ambos controllers, y la pasada `UpdatePositions()` tras el
release es no-op (`dAfter=0.00000 lrAfter=0.00000`). Sin pop visible: el release ocurre con el
panel ya opaco (`cg=1.000`, R1–R4) o nunca (PvP, `Abandon` en descarga).

### 7.4 Índice de capturas Play (`captures/`, 28 PNG 900×1900; instante real de `[autocap]`)

| # | Archivo | Corrida | du / ds / f | Qué se ve |
|---|---|---|---|---|
| 1 | `01_imbalance_tilt.png` | R1 | 0.316 / 0.250 / 15 | P1 inclinándose: stem 8.80°, `panL dy −0.444`; las 4 bolas de colores en el borde izq. |
| 2 | `02_imbalance_detach.png` | R1 | 0.548 / 0.400 / 24 | desprendimiento: stem 67.00°, `pan dy −3.509`; plato izq. + bolas saliendo del borde izq. |
| 3 | `03_imbalance_spill_early.png` | R1 | 0.861 / 0.633 / 38 | plato/bolas cayendo (`panDisp 4.22`, `spillDisp 0.71`); plato a media caída en borde izq. |
| 4 | `04_imbalance_spill_late.png` | R1 | 1.221 / 0.917 / 55 | plato abajo-izq (`panDisp 6.33`), bolas ya fuera de cuadro (`spillDisp 3.04`) — ver §7.5 |
| 5 | `05_imbalance_settle_late.png` | R1 | 1.338 / 0.967 / 58 | fin del beat (`panDisp 6.33`, `spillDisp 3.62`); plato casi saliendo por abajo-izq. |
| 6 | `06_pve_defeat_imbalance_panel.png` | R1 | 2.671 / 2.167 / 130 | panel DEFEAT completo (armado, cg=1.000, Continue/Duplicate activos) |
| 7 | `07_overflow_squash.png` | R2 | 0.291 / 0.250 / 15 | P1 aplastándose: `panSy 0.963 panSx 1.012 dy −0.240` |
| 8 | `08_overflow_detach.png` | R2 | 0.439 / 0.317 / 19 | sostén `1.060/0.840/−0.450` + detach: plato y 4 bolas (borde izq.) desprendidos |
| 9 | `09_overflow_spill_early.png` | R2 | 0.725 / 0.533 / 32 | plato/bolas cayendo (`panDisp 2.30`, `spillDisp 0.72`) |
| 10 | `10_overflow_spill_late.png` | R2 | 1.128 / 0.867 / 52 | bolas alineadas en el borde izq. (parcialmente cortadas), plato abajo-izq. |
| 11 | `11_overflow_settle_late.png` | R2 | 1.249 / 0.917 / 55 | fin del beat: plato en `−8.0`, bolas cayendo en borde izq. |
| 12 | `12_pve_defeat_overflow_panel.png` | R2 | 2.551 / 2.117 / 127 | panel DEFEAT completo (armado) |
| 13 | `13_pve_victory_imbalance_tilt.png` | R3 | 0.422 / 0.250 / 15 | P2 (IA) inclinándose 21.38° sobre el centro-derecha |
| 14 | `14_pve_victory_imbalance_spill.png` | R3 | 0.956 / 0.700 / 42 | **derrame visible**: 4 bolas desparramadas en el aire (centro-izq.) y plato de P2 cayendo |
| 15 | `15_pve_victory_imbalance_panel.png` | R3 | 2.644 / 2.117 / 127 | panel VICTORY completo (armado) |
| 16 | `16_objective_mid.png` | R4 | 0.321 / 0.267 / 16 | P1 celebrando: stem 4.34°, `panSy 1.065 dy 0.304` |
| 17 | `17_pve_objective_panel.png` | R4 | 2.129 / 1.967 / 118 | panel VICTORY completo (armado) |
| 18 | `18_pvp_overflow_squash.png` | R5 | 0.312 / 0.267 / 16 | P2 flip aplastándose: `panSy 0.948 panSx 1.017 dy −0.355` |
| 19 | `19_pvp_overflow_spill.png` | R5 | 0.735 / 0.617 / 37 | P2 flip: plato desprendido arriba-der. (`panDisp 1.09`), bolas saliendo por der. |
| 20 | `20_pvp_overflow_splash.png` | R5 | 1.905 / 1.717 / 103 | splash oscureciendo el Game: plato volando arriba-centro; bolas ya fuera de cuadro |
| 21 | `21_pvpresult_winner_left.png` | R5 | 6.138 / 4.500 / 270 | PvPResult WinnerLeft: tarjeta izq. resaltada, scores contando (53/21 → 100/40) |
| 22 | `22_pvp_imbalance_tilt.png` | R6 | 0.358 / 0.300 / 18 | P2 flip inclinándose 16.58° (arriba-centro) |
| 23 | `23_pvp_imbalance_spill.png` | R6 | 0.954 / 0.817 / 49 | P2 flip a 67°: plato/bolas ya hacia el borde der. (`spillDisp 1.90`) |
| 24 | `24_pvp_imbalance_splash.png` | R6 | 2.047 / 1.817 / 109 | splash sobre P2 inclinado; plato cayendo al borde der. (`panDisp 15.6`) |
| 25 | `25_pvpresult_winner_left_imbalance.png` | R6 | 5.485 / 4.600 / 276 | PvPResult WinnerLeft (scores contando; → 100/40) |
| 26 | `26_pvp_objective_mid.png` | R7 | 0.322 / 0.283 / 17 | P2 flip celebrando: stem 4.40°, `panSy 1.066 dy 0.310` |
| 27 | `27_pvp_objective_splash.png` | R7 | 1.710 / 1.600 / 96 | splash sobre el Game ya restaurado (sin física) |
| 28 | `28_pvpresult_winner_right.png` | R7 | 4.964 / 4.217 / 253 | PvPResult WinnerRight: tarjeta der. resaltada, scores contando (→ 0/100) |

### 7.5 Hallazgos y límites honestos del smoke

> **Ronda de tuning 2 (post-verify #4932; sólo `BalancePhysicsSpill.cs`, mismas duraciones/handle/restore).**
> Corrige el WARNING 1 (derrame fuera de cuadro / sin rebote en P1 y PvP flip) y la SUGGESTION 2
> (collider del plato 1.44×0.70 que pateaba la pila): bolas con gravedad 1.2, arco ascendente
> (lift 2.0 Imb; Overflow 2–3) y velocidad lateral calculada contra el borde horizontal real de la
> cámara (`bringIn`: la bola más afuera entra al cuadro al 60 % de su tiempo de caída; mismo empuje
> al plato 0.9·`bringIn`); plato con caja 0.64×0.52 del lado opuesto a las bolas +
> `Physics2D.IgnoreCollision` plato↔bolas (deshecho en `Release`); piso 26×0.5 con borde
> `lowest − 1.0` (sigue al derrame, no un y fijo); rebote 0.55 / fricción 0.25; las velocidades se
> escriben al final de `Build` (configurar colliders hace que Physics2D resuelva solapamientos al
> instante). Play sanity 5 corridas (mismos escenarios R1/R2/R3/R5/R6, 900×1900, ventana de física
> ds): R1 Imb P1: plato 100 % en cuadro, bolas 93/65/51/41 % en cuadro (1.03 s), las 4 caen al piso
> en cuadro (`bounce` muestreado 4; bola0 rueda, 1–3 rebotan); R2 Ovf P1: plato y 4 bolas 100 % en
> cuadro todo el beat, rebotes en cuadro (bola0 0.6 s; bola3 ~1.08 s); R3 Imb P2: 100 % plato y
> bolas, 4 rebotes; R5 Ovf PvP flip: bolas 100 % en cuadro (2.35 s), plato en cuadro durante todo
> el beat visible (~1.5 s), 10 rebotes muestreados; R6 Imb PvP flip: las 4 bolas en cuadro juntas
> entre ~0.45 y ~1.05 s post-detención (entran desde x 7.7), 13 rebotes muestreados, plato en
> cuadro ~1.4 s. Restore exacto en R1–R3 (`dAfter=0.00000 lrAfter=0.00000 suspAfter=0 sigDiff=0
> floor=False mat=0`), PvPResult sin piso/material. Los números de este §7.3–§7.4 corresponden al
> smoke 1 (commit `ec8e478`, magnitudes viejas) y deben re-capturarse en verify con este tuning.

- **WARNING (legibilidad visual / encuadre y cobertura del piso; magnitudes fijadas por el spec,
  no desviación de código)** *(smoke 1; resuelto en la ronda de tuning 2 — ver nota arriba)*:
  - En el tablero **P1** (root x=0, R1/R2) el sostén Imbalance a 67° (pivote = punto medio de los
    platos, según design §5.3) lleva el plato a `x≈−4.4` y sus 4 bolas se desprenden en
    `x −5.05..−8.36` (mitad-ancho visible 4.74 en 900×1900): 3–4 bolas ya nacen fuera de cuadro y
    el plato queda medio cortado; el piso `BalanceSpillFloor` mide 10.4 de ancho (`x ∈ [−5.2,5.2]`)
    y las 4 bolas caen por `x ≤ −5.7` ⇒ **ninguna toca el piso** (`bounce=0` en R1; en R2 el plato
    sí colisiona cerca de `y −7.7..−8.5`, pero las bolas se desvían a `x −4.4..−5.8` y sólo rozan
    el borde). En Overflow el aplaste no rota, así que las bolas salen de `x≈−3.6` y son algo más
    visibles (R2 `10_overflow_spill_late`: parcialmente cortadas en el borde).
  - En **PvP** (P2 flip 180° en `−0.73`) el derrame sale hacia **+x**: el plato desprende en
    `x≈+3.5` y las bolas en `x +3.6..+7.75` (R6) o son desviadas por el plato a `+5..+8.7` (R5);
    sólo las capturas `19/23` los muestran un instante antes de salir; luego caen fuera del piso
    (`x>5.2`; sólo bola3 de R5 toca el borde y rebota) y **siguen cayendo ~3 s bajo el splash**
    (hasta `y −20..−30`, `v 34–49 u/s`, lejos de cuadro).
  - Único derrame **plenamente visible y legible**: **R3** (tablero P2 de PvE en `x=5.35` derrama
    hacia el centro): `14_pve_victory_imbalance_spill` muestra las 4 bolas girando en el aire y
    luego rebotando en el piso (bola0/1/3, `bounce 2/2/1`; plato rebota en `y −7.78`).
  - Sugerencias concretas para otra ronda de **tuning (sólo magnitudes; las duraciones no se
    tocan)**: (1) ampliar `FloorWidth` p.ej. a 24–28 centrado en 0 (o centrarlo bajo el lado que
    derrama al construir el piso) para que todo lo que cae aterrice dentro del piso; (2) reducir el
    impulso horizontal `outward` (Imb `U(0.6,1.5)→~U(0.2,0.6)`; Ovf `U(1.2,2.4)→~U(0.4,1.0)`) y/o
    la velocidad del plato para que las bolas caigan más cerca del eje y dentro del cuadro; (3) si
    se quiere payoff visible en P1/PvP, revisar en design el ángulo de sostén (67° con pivote en el
    medio de los platos saca el plato del cuadro en tableros centrados/rotados) o un encuadre/cámara
    de beat; (4) opcional: acotar la física PvP durante el splash (p.ej. desactivar simulación al
    completarse el fade-in) para no acelerar cuerpos en el vacío.
  - El spec fija la fórmula `outward`, la curva 67° y el piso 10.4×0.5 ⇒ el código **cumple** el
    contrato; esto es una observación de legibilidad/ajuste, no un FAIL de conformidad.
- **Nota de tuning del collider del plato**: el `BoxCollider2D` runtime mide **1.44×0.70**
  (`offset (0,−0.07)`), derivado de `SpriteRenderer.localBounds × localScale × 0.92` reales de
  `Square (2)` (el design estimaba ~0.64×0.64). Con las bolas apoyadas sobre el plato al
  desprender, el plato ancho colisiona con su propia pila y produce los desvíos fuertes de R5
  (`+7 u/s` a bola1). Física válida; si se quiere un derrame más limpio, considerar margen menor o
  no colisionar plato↔bolas durante los primeros ~0.1 s.
- **Reloj Editor (`captureFramerate=60`)**: `du` (real, unscaled) avanza 1.15–1.28× `ds`
  (escalado). El beat/armado corren unscaled (du) y la física y los fades scaled (ds): en el Editor
  el beat contiene ~0.8–0.9 s de simulación en vez de 1.05 s y los aterrizajes caen al final del
  beat (R1 contacto `du 1.22`, release `1.76`; R3 rebotes antes del release). A 60 fps reales
  (`du == ds`) el armado PvP = beat + 1.5 + 1.5 + 1.40 nominal (5.80/5.90/5.40) y la física tiene
  1.05 s completos; medido en frames escalados en el Editor: R5 `(5.600, 5.633]`, R6
  `(5.667, 5.700]`, R7 `(5.300, 5.333]` (≈ nominal × ds/du + 3.0 fades) — se reporta la distorsión,
  no se oculta. PvE armado en `du`: R1 `(2.618,2.671]`, R2 `(2.502,2.551]`, R3 `(2.601,2.644]`
  (incluye 0.08 de resolve), R4 `(2.094,2.129]` vs nominal 2.60/2.50/2.55/2.05.
- **RNG**: `UnityEngine.Random.Range` ⇒ velocidades y trayectorias varían por corrida (R1 se
  observó 3 veces: detach `0.542/0.548/0.566`, `maxDisp 4.8–8.0`); se verifican rangos, signos y
  cotas, no instantáneas. Fricción/rebote `0.35/0.40` aplicados vía `sharedMaterial`; el conteo de
  rebotes es por muestreo (paso 3 frames ≈ 0.05 s) y puede subestimar contactos breves.
- **No ejercitado en Play** (sólo código/estático): derrame por el lado **derecho** (`right` con más
  `GetOnlyBalls()`; empate → izquierda verificado por `_sign >=`), `Abandon()` por generación vieja,
  fallo de `Detach` (catch → warning + release parcial), nodos faltantes/`null` handle, espera
  acotada de `IsBalancing` (≤0.35 s), `panel == null`, `PlayReveal` catch; `OnDestroy → Abandon`
  es implícito en R5/R6 (handle vivo hasta la descarga, sin restore visible, `PvPResult` sin piso ni
  material runtime), el campo `_beatHandle` post-`OnDestroy` no es muestreable (GameManager
  destruido). Clics "durante fade" sólo se dispararon en R1/R2/R4 (en R3 el fade quedó entre
  muestras por stall; la guarda sí).
- **Límites de plataforma**: `Screen.orientation` es no-op en Editor; audio no audible vía MCP;
  física 2D a 50 Hz (`fixedDeltaTime 0.02`) bajo captura; QA en dispositivo 60 fps pendiente.
- **Consola / logs**: `read_console` (error+warning, 6 entradas): 4 warnings `MCP-FOR-UNITY`
  (bridge del harness), 1 `Exception: Service Commander.ICommandQueue not found` y 1 `Error getting
  rewards, load dummys: Service IRewardFactoryService not found` (ruido preexistente del prelude
  dev, igual a `balanza-cine`); **0** de `GameManager`/`BalanceResultCinematics`/
  `BalancePhysicsSpill`/`BallanceControllerArt`. `Editor.log`: 0 líneas con
  `BalanceResultCinematics|BalancePhysicsSpill|balance beat failed|detach failed`.
- **Gates re-corridos en verify** (idénticos al apply): `selftest_screen_kit` PASS 43/43;
  `check_screen` static+captures 17/17 PASS; `check_capture_diff --verify-manifest` PASS (0
  hallazgos); `check_placeholder_wiring --plan` PASS (283 YAML); FAIL preexistentes ajenos sin
  cambio: `selftest_art_gates` (25 casos, 4 hallazgos), `audit_art_manifest`, `check_placeholders`
  (2 hallazgos `game_board_zone_veil_01.png`); sha256 de `Game.unity`, `PvPResult.unity`,
  `Physics2DSettings.asset`, `TimeManager.asset` y los 17 contratos idénticos a §4.4.

## 8. Checklist de prueba de restore — verificado en Play (§7.3)

- [x] PvE Imbalance/Overflow (R1–R3), tras el release al completarse el fade (panel `cg=1.000`):
      transforms de stem, panes, `Line`, `LineaBase`, bolas == PRE (`p=0.0000 r=0.00 s=0.0000` en
      todas las muestras post-release; R1 desde `du 1.765`, R2 `1.643`, R3 `1.774`).
- [x] `LineRenderer` de `Line`+sombra y `LineaBase`+sombra: `useWorldSpace == true` y puntos
      originales (`ws=True maxd=0.0000`; el corte del haz se deshace).
- [x] Bolas del tablero: `Rigidbody2D.gravityScale == 0`, `linearVelocity == 0`,
      `angularVelocity == 0`, `interpolation`/`collisionDetectionMode` originales;
      `CircleCollider2D.enabled/isTrigger/sharedMaterial` originales; sin componentes nuevos en
      bolas (`sigDiff=0` en todas las muestras post-release).
- [x] Plato: sin `Rigidbody2D`, sin `BoxCollider2D` (`panSig rb=0 bc=0 cols=0 childs=2`).
- [x] `GameObject.Find("BalanceSpillFloor") == null`; sin `PhysicsMaterial2D("BalanceSpill")`
      residual (`mat=0`); en `PvPResult` de R5/R6/R7 `floor=False spillMat=0`.
- [x] `BallanceControllerArt._suspended == false` en todos (`ctrls=2/susp=0`); invocar
      `UpdatePositions()` no mueve nada (`[postrelease-resume] dAfter=0.00000 lrAfter=0.00000`).
- [x] Release ocurrió en `beat + 0.15 s` (victoria) / `beat + 0.18 s` (derrota) y `_beatHandle`
      quedó null (R1 `∈(1.751,1.765]` = 1.553+0.18; R2 `∈(1.597,1.643]` = 1.436+0.18; R3
      `∈(1.580,1.774]` = 1.580+0.15 + stall de muestreo; fallback de armado no dispara un segundo
      restore visible).
- [x] PvP (R5–R6): sin restore visible (`releaseDu=-1`, handle vivo hasta la descarga);
      `BalanceSpillFloor` y componentes runtime desaparecen con la descarga de escena
      (`PvPResult` `floor=False spillMat=0`); `_beatHandle` abandonado en `OnDestroy` (observado
      indirectamente: sin restore en `Game` y escena vieja destruida; campo no muestreable tras
      destruir GameManager).
- [x] Objective (R4/R7): sin `Rigidbody2D`/piso añadidos en ningún sample (`panRB/floor/mat`
      nunca; `physSamples 102/91`); restaurado exacto al final del beat (`restOk` desde `du 1.046`
      R4 / `1.075` R7); `_beatHandle == null` siempre (`handleFirstDu=-1`).
- [x] `OTHER` == PRE en todos los samples (R1/R3/R5/R6/R7 `0.000000`; R2/R4 `0.6036 u` = bola IA
      en vuelo preexistente, igual a `balanza-cine` R3/R7).

## 9. Desviaciones del design y notas de implementación (apply P2)

1. **`Rig` internal**: el design lo llama "privado anidado" y a `BalanceBeatHandle` top-level; en
   C# un top-level no accede a un tipo privado anidado ajeno, así que `Rig` es `internal sealed
   class` dentro de `BalanceResultCinematics` y `BalanceBeatHandle` tiene ctor `internal`.
   `BalanceBeatHandle` no guarda `Owner`: el `Rig` conserva el `MonoBehaviour` para `Cancel()`.
2. **`Rig.Capture(balance, root, cause, owner)`**: recibe el owner como 4.º parámetro para poder
   lanzar la física y decidir `Cancel()` (Release vs Abandon).
3. **`Detach()` captura sus propias excepciones**: loguea warning `[BalanceResultCinematics] detach
   failed` y libera el spill parcial en vez de relanzar. En el camino normal `Detach` corre dentro
   del callback de `DOTween.To`, desde donde un rethrow no llega al `try/catch` de `PlayAsync` (lo
   atraparía Unity al actualizar DOTween y ensuciaría la consola). La spec exige "no lanzar y el
   flujo de resultado continúa a tiempo"; el resultado es equivalente y más seguro.
4. **`Evaluate` sólo retorna reposo para `p <= 0`**: el viejo early-return de `p >= 1` daba reposo
   al final; los beats de derrame ahora sostienen la pose en `p = 1` (Objective vuelve a reposo por
   su propia curva: `sin(π) = 0`). Se eliminaron los helpers `OutCubic`/`OutBack` que quedaron sin
   uso.
5. **`PlayAsync` Objective**: `rig.Finish(); return null;` y el `finally` llama `rig?.Cancel()`, que
   es no-op porque `Finish()` ya marcó `_restored` (se mantuvo el `finally` del design literal).
6. **Tamaño de P2**: 379 líneas cambiadas (no ~216): el rework de `Rig` con handle, `Release`,
   `Detach` y reanudación de controllers llevó `BalanceResultCinematics.cs` a 462 líneas. P2 solo
   queda bajo 400; el total del cambio (P1+P2) es 603 líneas → PRs encadenados.

## 10. Riesgos y límites abiertos

- **Tuning visual (actualizado tras el smoke R1–R7, §7.5)**: el derrame es visible y legible
  cuando el tablero protagonista derrama hacia el centro (R3, tablero P2 de PvE en x=5.35: 4 bolas
  girando y rebotando en el piso). En el tablero P1 centrado (R1/R2) y en PvP flip 180° (R5/R6) el
  sostén a 67° + impulso `outward` sacan plato y bolas del cuadro 900×1900 y del piso de 10.4 de
  ancho ⇒ las bolas no rebotan/asientan en pantalla (sugerencias de magnitudes en §7.5). El plato
  mide 1.44×0.70 real (no ~0.64×0.64) y colisiona con su pila de bolas al desprender (desvíos de
  hasta +7 u/s en R5). No es desviación del spec (fórmulas/curvas fijadas); es ajuste pendiente.
- **RNG** (`UnityEngine.Random.Range`) no determinista ⇒ el smoke verifica rangos/desplazamientos
  mínimos, no trayectorias exactas.
- **PvP local** (handle vivo bajo el splash + `Abandon` en `OnDestroy`): **verificado en Play**
  R5–R6 (§7.3): handle vivo hasta la descarga, sin `Release()`, `PvPResult` limpio (`floor=False
  spillMat=0`). `OnDestroy` en sí no es muestreable (GameManager destruido); queda la evidencia
  indirecta de que no hubo restore visible y de que nada runtime sobrevivió a la carga de escena.
- **Inyección sintética y resync**: ver §6 (llamar `UpdatePositions` tras inyectar antes del PRE).
- **Colisión del aplaste**: el `BoxCollider2D` del plato se derivó del sprite con la escala local
  del arte; durante el sostén Overflow la escala del pan (1.06/0.84) multiplica el collider en mundo
  (≈0.68×0.54) — aceptado en P1.
- **Borde conocido**: si una bola del protagonista estuviera en un `DOMove` de un comando en vuelo al
  desprenderse, DOTween y la física pelearían por su transform; en juego real el path ya está
  asentado. Documentado, sin manejo extra.
- **Camino `Abandon()` por generación vieja** (`PlayBalanceThenPvEAsync`/`PvPAsync`): defensivo,
  efectivamente inalcanzable tras `_isGameOver`; no se ejercitó.
- **Límites del smoke**: orientación no-op en Editor; audio no audible vía MCP; física 50 Hz vs
  beat unscaled (reportar `du` y `f/60`); QA en dispositivo pendiente.
- La prosa vieja de `Docs/art/screens/{victory,defeat,pvpresult}.md` no se toca (fuera de alcance).
