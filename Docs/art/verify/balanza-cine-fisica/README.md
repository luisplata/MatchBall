# Verify — cinemática de balanza física y derrame (`balanza-cine-fisica`)

Evidencia de `balanza-cine-fisica` (delta de `resultados-claros`): beat de balanza más largo con
física 2D runtime real para las causas de derrame, handle de restauración diferida y hook en
`GameManager`.

> **Estado de este run (apply P2+P3): Play smoke completo R1–R7 y capturas ≥16 PENDIENTES → los
> ejecuta y completa `sdd-verify`.**
> Este README deja: contrato implementado, matriz de causas/tiempos nominal, evidencia estática
> (compilación Editor, reflexión, gates, sha256), chequeo offline de curvas (`previews/`, **no**
> capturas) y **dos corridas Play reales de sanidad** (PvE Overflow, P1 pierde) hechas en el apply
> con su log fuera del repo (`%TEMP%/opencode/balanza-fisica/sanity*.log`). No hay capturas Play en
> `captures/` todavía: no se fabrican.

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

### 2.5 `BalancePhysicsSpill` y `BallanceControllerArt` (P1, sin cambios en P2)

Ver commit `08cbbf4` y design #4927 §6–§7: bolas reutilizan `Rigidbody2D` (gravityScale 2.2,
damping 0.05/0.25, Interpolate, Continuous) y `CircleCollider2D` (enabled, no-trigger, material
runtime 0.35/0.40); plato con `Rigidbody2D` (mass 1.2, gs 2.0, damping 0.05/0.1) + `BoxCollider2D`
del sprite `Square (2)` ×0.92; piso `BalanceSpillFloor` 10.4×0.5 en
`y = min(−8.6, panY − 1.5)` bajo `owner.transform`; impulsos por causa con
`outward = (spillLeft ? −1 : +1)·sign(root.right.x)`; `Release()` idempotente restaura campo a campo
y destruye RB/BoxCollider2D/piso/material. `BallanceControllerArt.SetSuspended(bool)` +
early-return en `UpdatePositions()`.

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

## 7. Play smoke pendiente para `sdd-verify` (R1–R7 + capturas ≥16)

Harness base: `%TEMP%/opencode/balanza/` (`gen_harness.py`, `template.cs`, `exec_code.py`,
`run_smoke2.sh`, `mcp.py`, `state.py`, `stop_play.sh`, `h_R*.cs`) construido para `balanza-cine`.

### 7.1 Corridas (design #4927 §10.2)

| # | Modo | Causa | Disparo | Esperado |
|---|---|---|---|---|
| R1 | PvE | Imbalance | L225 en P1 (4 bolas en 28/30/32/34 + `right._counterBalance=4` + `BalanceBothPaths()`) | P1 pierde → DEFEAT; beat 1.50 s; plato izq + 4 bolas caen; release a fade 0.18 s; armado ≈2.60 s |
| R2 | PvE | Overflow | L81 en P1 (bolas 28/30/32 + `ballQueue[34]` + `TryBall`) | DEFEAT; beat 1.40 s; plato izq + 4 bolas; release a 0.18 s; armado ≈2.50 s |
| R3 | PvE | Imbalance | L225 en P2 (IA) | VICTORY; protagonista tablero P2 (x=5.35), `outward` hacia +x mundo; armado ≈2.55 s |
| R4 | PvE | Objective | regla en P1 (`AddPoints(100)` o `_elapsedGameTime=61`+`AddPoints`) | VICTORY; beat 1.00 s sin física ni handle; restaurado al fin del beat; armado ≈2.05 s |
| R5 | PvP local | Overflow | L81 en P2 (`PlayerPrefs LocalPvP="1"`) | `PvPWinner="1"`; beat 1.40 s en P2 flip; sin release visible; splash; `WinnerLeft`; armado ≈5.80 s @60fps |
| R6 | PvP local | Imbalance | L225 en P2 | `PvPWinner="1"`; beat 1.50 s; armado ≈5.90 s @60fps |
| R7 | PvP local | Objective | regla en P2 | `PvPWinner="2"`; beat 1.00 s; `WinnerRight`; armado ≈5.40 s @60fps |

**Estado sintético por los sitios reales** (documentar en §8 al completar): Imbalance L225 con 4
bolas de colores distintos en índices **alternos 28/30/32/34** (separación ≈1.24 u > diámetro 1.2 u)
+ `rightPath._counterBalance = 4` + `Balance.BalanceBothPaths()`; Overflow L81 con 3 bolas en
28/30/32 + `left.ballQueue[34] = ball` en `pathPoints[34]` (`nextFree=36` ⇒ `HaveSpace()==false`) +
`Balance.TryBall(ball, Left)`; Objective por la regla ganadora; **en ambos casos llamar
`Balance.BallancesControllerArtUpdatePositions()` después de inyectar y antes de capturar PRE**
(ver §6). PvP local: `PlayerPrefs LocalPvP="1"` antes de Play; P2 = `HumanP2Player`, root
(−0.73,0,0) rot 180°.

### 7.2 Campos nuevos a muestrear (además de los de `balanza-cine`)

Por frame/escalado (`Time.captureFramerate = 60`, reloj unscaled `du` + `f/60`):
- `_beatHandle != null` (reflexión `GameManager._beatHandle`);
- del plato del lado derramado: `pan.GetComponent<Rigidbody2D>()` (`gravityScale`, `simulated`,
  `linearVelocity`, `angularVelocity`, `position`), `pan.GetComponent<BoxCollider2D>()`, delta de
  `eulerAngles.z`, desplazamiento acumulado desde el desprendimiento;
- de cada bola del lado derramado: `Rigidbody2D` existente (`gravityScale`, `linearVelocity`
  magnitud, `angularVelocity`), `CircleCollider2D` (`isTrigger`, `enabled`, `sharedMaterial`),
  desplazamiento máximo, contacto (cambio de signo de `vy` / reposo cerca del piso);
- `GameObject.Find("BalanceSpillFloor")` (presente durante el beat, ausente tras release);
- `BallanceControllerArt._suspended` (reflexión privada) en los controllers del balance;
- línea del haz: punto del extremo cortado (delta world) mientras está en local;
- restore tras release: desvío máx de transforms/bolas vs PRE (≤1e-6), `useWorldSpace` + puntos
  de los LRs, plato sin `Rigidbody2D`/`BoxCollider2D`, piso ausente, bolas `gravityScale == 0`,
  velocidad 0, `isTrigger`/`enabled`/`sharedMaterial` originales, controllers no suspendidos y una
  pasada de `UpdatePositions()` reescribe (pan == PRE);
- tablero no protagonista (`OTHER`) == PRE (salvo bola IA en vuelo, ya conocida);
- flujos: clicks en beat/fade/guarda/armado, `Continue` → `BallPass` (GOLD/XP; PvP sin GOLD),
  `PvPWinner`/scores, consola limpia.

### 7.3 Capturas a producir (≥16 PNG 900×1900; nombres indicativos, registrar instante real)

`01_imbalance_tilt_0.25`, `02_imbalance_detach_0.50`, `03_imbalance_spill_0.70`,
`04_imbalance_spill_0.95`, `05_imbalance_settle_1.35`, `06_pve_imbalance_panel`,
`07_overflow_squash_0.20`, `08_overflow_detach_0.40`, `09_overflow_spill_0.65`,
`10_overflow_spill_0.95`, `11_overflow_settle_1.25`, `12_pve_overflow_panel`,
`13_objective_0.50`, `14_pve_objective_panel`, `15_pvp_imbalance_spill_0.70`,
`16_pvp_imbalance_splash`, `17_pvpresult_winner_left`, `18_pvp_overflow_spill_0.65`,
`19_pvp_objective_0.50`, `20_pvpresult_winner_right`.

Al cerrar el smoke, extender este README: tablas de timeline por corrida con `du` y `f/60`
(desprendimiento, beat, panel, release, armado; nominal vs medido), físicas por corrida (v
iniciales, `max|v|`, desplazamiento, giro, contactos), restore por corrida, flujos, índice de
capturas y límites honestos (orientación no-op en Editor; audio no audible vía MCP; física 50 Hz
bajo captura; RNG no determinista ⇒ rangos; estado sintético; QA en dispositivo pendiente).

## 8. Checklist de prueba de restore (para `sdd-verify`)

- [ ] PvE Imbalance/Overflow (R1–R3), tras el release al completarse el fade (panel `cg=1.000`):
      transforms de stem, panes, `Line`, `LineaBase`, bolas == PRE (≤1e-6).
- [ ] `LineRenderer` de `Line`+sombra y `LineaBase`+sombra: `useWorldSpace == true` y puntos
      originales (el corte del haz se deshace).
- [ ] Bolas del tablero: `Rigidbody2D.gravityScale == 0`, `linearVelocity == 0`,
      `angularVelocity == 0`, `interpolation`/`collisionDetectionMode` originales;
      `CircleCollider2D.enabled/isTrigger/sharedMaterial` originales; sin componentes nuevos en
      bolas.
- [ ] Plato: sin `Rigidbody2D`, sin `BoxCollider2D`.
- [ ] `GameObject.Find("BalanceSpillFloor") == null`; sin `PhysicsMaterial2D("BalanceSpill")`
      residual en escena.
- [ ] `BallanceControllerArt._suspended == false` en todos; invocar `UpdatePositions()` no mueve
      nada (pan == PRE).
- [ ] Release ocurrió en `beat + 0.15 s` (victoria) / `beat + 0.18 s` (derrota) y `_beatHandle`
      quedó null; fallback de armado no dispara un segundo restore visible.
- [ ] PvP (R5–R6): sin restore visible; `BalanceSpillFloor` y componentes runtime desaparecen con
      la descarga de escena (`LoadScene("PvPResult")`); `_beatHandle` abandonado en `OnDestroy`.
- [ ] Objective (R4/R7): sin `Rigidbody2D`/piso añadidos en ningún sample; restaurado exacto al
      final del beat; `_beatHandle == null` siempre.
- [ ] `OTHER` == PRE en todos los samples (salvo la bola IA en vuelo preexistente).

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

- **Tuning visual**: impulsos/gravedad/material/piso sólo se observaron en Play para Overflow P1
  derrota (§6); Imbalance y PvP local no se corrieron en el apply. Ajustar magnitudes (no
  duraciones) si el smoke lo pide, y anotar valores finales aquí.
- **RNG** (`UnityEngine.Random.Range`) no determinista ⇒ el smoke verifica rangos/desplazamientos
  mínimos, no trayectorias exactas.
- **PvP local** (handle vivo bajo el splash + `Abandon` en `OnDestroy`) sólo verificado por código y
  reflexión; R5–R7 pendientes.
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
