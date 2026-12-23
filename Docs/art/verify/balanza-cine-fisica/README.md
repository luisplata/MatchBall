# Verify — cinemática de balanza física y derrame (`balanza-cine-fisica`)

Evidencia de `balanza-cine-fisica` (delta de `resultados-claros`): beat de balanza más largo con
física 2D runtime real para las causas de derrame, handle de restauración diferida y hook en
`GameManager`.

> **Estado de este run (sdd-verify, re-verificación ronda de tuning 2 sobre `3e8445f`): Play smoke
> R1–R7 RE-EJECUTADO** (Editor 6000.3.10f1 + Unity MCP, `Game.unity`, `Time.captureFramerate=60`,
> reloj unscaled). **27** capturas Play reales 900×1900 en `captures/` (abajo §7.4; se retiró
> `10_overflow_spill_late` y se renumeró 11..28 → 10..27; los 27 PNG son de esta ronda). Física,
> restore exacto, release diferido, armado y flujos medidos en §7; hallazgos y límites honestos en
> §7.5. Evidencia previa del apply (compilación, reflexión, gates, sha256, curvas offline en
> `previews/` — **no** capturas — y 2 corridas de sanidad) queda en §4–§6.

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
`BalanceSpillFloor` **26×0.5** con borde superior `= lowest − 1.0` (`lowest = min(panY, ballY − radio)`
de las bolas del derrame) bajo `owner.transform`; impulsos en espacio mundo: eje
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

Re-corridos en `sdd-verify` (post smoke R1–R7 y de nuevo en la re-verificación ronda 2 sobre
`3e8445f`): mismos resultados exactos (kit 43/43; `check_screen` static 17/17 y `--captures`
17/17 PASS 0 hallazgos; `check_capture_diff --verify-manifest` PASS; `check_placeholder_wiring
--plan` PASS 283 YAML; FAIL preexistentes `selftest_art_gates` 25 casos/4 hallazgos,
`audit_art_manifest`, `check_placeholders` 2 hallazgos); sha256 de §4.4 re-verificados idénticos
tras el smoke. La consola del Editor y `Editor.log` de las corridas nuevas no tuvieron
errores/warnings del código nuevo (§7.5).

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

## 7. Play smoke R1–R7 — RE-EJECUTADO en `sdd-verify` ronda 2 (`3e8445f`; Editor 6000.3.10f1 + Unity MCP, 7 corridas reales)

> Estado: **smoke re-capturado con la ronda de tuning 2** (verificado sobre `main` @ `3e8445f`:
> 7 corridas Play reales, partida fresca cada una), **27 capturas PNG 900×1900** en `captures/`.
> Los números de §7.2–§7.5 reemplazan a los del smoke 1 (commit `ec8e478`, magnitudes viejas:
> gs 2.2/2.0, material 0.35/0.40, piso 10.4×0.5, sin `bringIn`, collider de plato 1.44×0.70).
> Cambios de capturas: se retiró `10_overflow_spill_late.png` (en R2 el derrame no alcanza
> `spillDisp ≥ 3.0`: el piso queda a 1.0 u de la pieza más baja y el desplazamiento máximo es
> 1.44 u) y se renumeró 11..28 → 10..27 (mismos archivos, 27 PNG). Harness/evidencia fuera del repo
> en `%TEMP%/opencode/balanza-fisica/` (`template.cs` con diagnóstico de encuadre, `gen_harness.py`,
> `h_R1..R7.cs`, `run_one.sh`, `run_all.sh`, `mcp.py`, `exec_code.py`, `state.py`, `analyze2.py`,
> `summ.py`, logs `run-R*.log`; la primera corrida de R3, `run-R3-bad.log`, se descartó: la IA
> había jugado durante el arranque lento del Editor — `p2=coins 3`, `R.only=1` — y `BalanceBothPaths`
> no resolvió (`featuredOver=False`), derivando en un Overflow natural a f13; se re-corrió con
> limpieza previa de las bolas de la IA, `R3_CLEAN clearedL=0 clearedR=1`, y se verificó el
> escenario Imbalance). La consola del Editor y `Editor.log` de las corridas nuevas no registraron
> ningún error/warning del código nuevo (§7.5).

### 7.1 Método exacto

- **Acceso**: `mcp-for-unity` (stdio, `mcpforunityserver==10.2.0`) contra el Editor vivo
  (`Assets/Scenes/Game.unity` en edit mode tras `refresh_unity` force/all/request: `compiling=False`,
  consola 0 errores); `manage_editor play` → prelude `DevGame` → `Game`; `execute_code` instala el
  harness en Play; `manage_editor stop` tras cada corrida (`mcp.py`/`exec_code.py`/`state.py`/
  `run_one.sh`). El bridge devolvió `No Unity Editor instances found` de forma intermitente al
  inicio: se reintentó (wrapper `call.sh`) y se completó sin cambios de código.
- **Reloj**: `Time.timeScale = 1`; `Time.captureFramerate = 60` al quedar `ArePlayersReady()`;
  disparo 0.45 s escalados después; muestreo por frame escalado (`f`, `ds = Time.time - ts0`) y por
  `DOVirtual.DelayedCall(..., ignoreTimeScale: true)` en la ventana del release (`u1.36..u2.26`).
  En el Editor sin foco el tiempo real (`du = Time.unscaledTime - t0`) avanzó ~1.13–1.30× el
  escalado (`ds`): beat/armado (unscaled) y física/fades (escalados) se reportan en ambas unidades;
  a 60 fps reales `du == ds`.
- **Muestreo de encuadre**: cada muestra `PHYS` registra `pan(x,y)` (además de `v,w,z,d,bc`) y
  `INF(pan=bool,n=k/4)` con el **centro** dentro de `|x| ≤ 4.737, |y| ≤ 10.0` (900×1900, cámara
  ortográfica size 10; radio de bola 0,6 u no descontado). `[floor]` registra `y/top/width` al
  primer sample con piso. `SUMMARY_FRAME` cuenta `panIn`, `allIn` y `ballsIn[0..3]` sobre todas las
  muestras con física; `SUMMARY_BALL[i]` da `maxV/maxW/maxDisp/bounce` por bola (`bounce` = flips
  `vy < −0.5 → vy > +0.4` entre muestras; muestreo ~0.017–0.05 s ⇒ subcuenta contactos breves).
- **Capturas**: `ScreenCapture.CaptureScreenshot` (900×1900 PNG) disparadas por **estado/pose**
  (umbral de pose o primer frame con `panRB`/`spillDisp`/`bounce`/`mCgInt`/handle), no por tiempo
  fijo; `[autocap ...]` en el log registra el instante real de cada PNG (§7.4).
- **Clicks**: `ExecuteEvents.Execute(Continue, PointerEventData, pointerClickHandler)` sobre el
  botón real; 1 click programado en pleno beat (`f24`, sin panel → `noTarget`) y clicks
  **guiados por estado**: durante el fade (`0.02 < cg < 0.98`), en guarda (`cg=1, !interactable`) y
  tras armado (`interactable` en el `CanvasGroup`); en `PvPResult` cuando `continueButton` está
  deshabilitado y cuando pasa a interactable.
- **Inyección sintética por los sitios reales** (§7.2): tras inyectar `ballQueue`/`_counterBalance`
  se llama `fb.BallancesControllerArtUpdatePositions()` **antes** de capturar PRE y de disparar la
  acción (hallazgo #4930). PRE = pose de stem/panes/Line/LineaBase/bolas, LRs (ws+puntos), firma de
  física de cada bola (componentes/campos) y del plato, `_suspended`, piso/material ausentes,
  paneles inactivos. La acción real se ejecuta después: `TryBall` (Overflow L81), `BalanceBothPaths`
  (Imbalance L225), `AddPoints`/`_elapsedGameTime=61` (Objective). En R3 el harness limpia primero
  las bolas que la IA pudo colocar durante el arranque de Play (`ballQueue` ajeno a 28/30/32/34 →
  null + GO desactivado; `_counterBalance` 0/0) para reproducir el estado fresco (en la re-corrida:
  `clearedL=0 clearedR=1`, `L.only=4 R.only=0 L.count=R.count=4`).

### 7.2 Estado sintético inyectado y reglas activas

| # | WC (log) | Seed monedas | Inyección (pre) + acción (post-PRE) | Resolve (du) |
|---|---|---|---|---|
| R1 | FirstTo100PointsRule | `p1._coins=23` | `left.ballQueue[28/30/32/34]=BallBlue/Green/Orange/Purple` en `pathPoints[i]`, `right._counterBalance=4`, `L.only=4 R.only=0 L.count=R.count=4, lastFulled=False`; acción `BalanceBothPaths()` → `Succeeded, over=True cause=Imbalance` | f1 0.051 |
| R2 | TimeAttackRule | `p1._coins=23` | `left.ballQueue[28/30/32]=B/G/O`, `[34]=BallPurple`; `L.haveSpace=False nextFree=36, R.haveSpace=True`; acción `TryBall(bb, Left)` → `Succeeded, over=True cause=Overflow` | f1 0.039 |
| R3 | TimeAttackRule | `p1._coins=37` | `R3_CLEAN clearedL=0 clearedR=1 L.cb=0 R.cb=0`; luego igual a R1 sobre la balanza de **P2 (MachinePlayer, root `Player (2)` en (5.35,0,0) rot 0, right=(+1,0,0))**; `BalanceBothPaths()` → `Succeeded, p2 over=True cause=Imbalance` | f1 0.044 |
| R4 | TimeAttackRule | — | sin inyección; `_elapsedGameTime=61; AddPoints(p1,5)` → `p1=5 p2=0` | f1 0.033 |
| R5 | FirstTo100PointsRule | `p1=100, p2=40` | Overflow (como R2) sobre P2 humano **flip 180°** (root `Player (2)` en (−0.73,0,0) rot 180, right=(−1,0,0)); `TryBall` → `p2 over=True cause=Overflow` | f1 0.043 |
| R6 | FirstTo100PointsRule | `p1=100, p2=40` | Imbalance (como R1) sobre P2 flip; `BalanceBothPaths()` → `p2 over=True cause=Imbalance` | f1 0.046 |
| R7 | FirstTo100PointsRule | — | sin inyección; `AddPoints(p2,100)` → `p2=100 p1=0` | f1 0.028 |

Lado derramado en R1–R7: **izquierda** (`L.only=4 ≥ R.only=0` ⇒ `_spillLeft=true`,
`spillPath=leftPath`, `pan=BalanceLeftArt`). `outward = (spillLeft ? −1 : +1)·sign(root.right.x)`:
R1–R4 (right=+1) → `outward=−x`, `inward=+x`; R5/R6 (right=−1, flip 180°) → `outward=+x`,
`inward=−x`. Con el tuning 2 las **velocidades** usan `inward` (hacia el eje del tablero) y
`outward` queda sólo para el signo de giro del plato (`ω = outward·140°/s`): verificado por las `v`
iniciales (R1 pan `v (7.19,0.32)`/`w −139.7`, bolas `vx +7.99`; R5 pan `v (−0.80,0.42)`/`w +139.7`,
bolas `vx −1.09..−1.37`; R6 pan `v (−7.20,0.32)`/`w +139.7`, bolas `vx −7.99`).

### 7.3 Resultados por corrida (medidos)

Tiempos como `du` (reloj real del Editor) y `ds`/`f÷60` (frame escalado). Nominal = design §4.2.

**R1 — PvE Imbalance, P1 pierde → DEFEAT (ámbar `GameOverPanel`)**
- Resolve f1 `du=0.051`. Tilt: cap `01` `du=0.319` (stem 9.39°); **detach** primer `panRB=True`
  f23 `du=0.554` (nominal beat-rel 0.45 + resolve); sostén stem `67.00°`, `panL dy −3.435`; cap `02` `du=0.554`.
- Handle `_beatHandle != null` primera muestra `u1.42 du=1.563`; última `u1.60 du=1.768`;
  **release ∈ (1.768, 1.789] s** = panel `cg=1.000` en `f69 du=1.789` (nominal beat 1.50 + fade
  0.18 + resolve 0.05 = 1.73; `releaseDu=1.789`); panel `cg` 0→1 durante el fade; clicks en fade
  `du=1.635` y guarda `du=1.789` `isIntBefore=False handled=True sceneAfter=Game` (ignorados);
  **armado** `int=True` entre `f117 du=2.660` y `f120 du=2.707` (nominal 2.60); click accepted →
  `BallPass`.
- Física (piso `BalanceSpillFloor` `y=−6.59 top=−6.34 width 26.00`): plato `gs=1.40 sim=True`,
  `v` init `(7.19,0.32)`/`w −139.7`, `maxV 8.15 maxW 1019.0°/s maxDisp 5.79 maxRot 90.4°`, flips
  de `vy` muestreados 1; bolas (4, `gs=1.20 trig=False en=True mat=BalanceSpill`), detach en
  `(−4.92,−4.72) (−6.02,−4.25) (−7.13,−3.78) (−8.23,−3.31)` (las 4 nacen fuera de cuadro: x −4.92..−8.23),
  `v` init `(7.99,1.76)` (hacia adentro +x, arriba), `w ±143..358°/s`, `maxV 9.24`,
  `maxW 149–443°/s`, `maxDisp 5.98–6.29`, `minSep 1.20 pairClose 56`.
  **Encuadre** (32 muestras post-detach `ds 0.383..1.150` = 0.767 s hasta el release): plato
  **32/32 (100 %)**; bolas **93/68/43/34 %** — entran al cuadro en `ds 0.417/0.550/0.700/0.867` y
  las 4 quedan juntas en cuadro 11/32 muestras (`ds ≈ 0.87–1.15`); **rebotes muestreados: bola1=1,
  bola2=1** (bola0/bola3=0 por RNG; el plato rebota con cambio de signo de `vy`).
- Restore: desde `f69 du=1.789` `restOk=True` en las 49 muestras restantes (`rest p=0.0000 r=0.00
  s=0.0000`, `lines ws=True maxd=0.0000`, `sigDiff=0`, `panSigOk=True rb=0 bc=0 cols=0 childs=2`,
  `floor=False mat=0 susp=0`); `[postrelease-resume] du=1.789 called=1 dAfter=0.00000
  lrAfter=0.00000 suspAfter=0`.
- `OTHER` (P2 IA): máx `0.000000`. Fin: `END scene=BallPass gold=2816` (2793+23), `passLen
  1593→1593`.

**R2 — PvE Overflow, P1 pierde → DEFEAT**
- Resolve f1 `du=0.039`. Squash: cap `07` `du=0.304` (`panSy 0.957 panSx 1.014 panDy −0.271`);
  sostén `1.060/0.840/−0.450`; **detach** f16 `du=0.437`; cap `08` `du=0.437`.
- Handle `u1.36 du=1.457` → última `1.644`; **release ∈ (1.644, 1.681] s** (panel `cg=1.000` en
  `f69 du=1.681`); clicks fade `du=1.538` y guarda `du=1.681` ignorados; **armado** entre
  `f111 du=2.525` y `f114 du=2.578` (nominal 2.50); accepted → `BallPass`.
- Física (piso `y=−3.83 top=−3.58 width 26.00`): plato `gs=1.40`, `v` init `(0.80,0.70)`/`w −140.0`,
  `maxV 3.22 maxW 412.2°/s maxDisp 1.44 maxRot 38.5°`, flips de `vy` 2; bolas detach en
  `x=−3.62, y −1.95..1.08`, `v` init `(1.13..1.25, 2.22..2.74)`, `w 180–491°/s`, `maxV 3.74–3.99`,
  `maxDisp 0.82–1.30`, `bounce bola1=1 bola2=1` (total 2), `minSep 1.01 pairClose 53` (el aplaste
  0.84 solapa la columna, ver §7.5). **Encuadre: 100 %** — plato 37/37 y las 4 bolas 37/37 durante
  todo el beat (la columna ya cae dentro del cuadro; el piso está 1.0 u bajo la pieza más baja).
  El desplazamiento queda bajo 1.5 u (ver §7.5, delta de spec).
- Restore: desde `f69 du=1.681` `restOk=True` (50 muestras), `sigDiff=0 panSigOk=True floor=False
  mat=0 susp=0`; `[postrelease-resume] du=1.681 dAfter=0.00000 lrAfter=0.00000`. `OTHER` 0.0. Fin:
  `gold=2839` (+23), `passLen 1593`.

**R3 — PvE Imbalance, P2 (IA) pierde → VICTORY (protagonista `Player (2)` en (5.35,0,0))**
- Resolve f1 `du=0.044`; `R3_CLEAN clearedL=0 clearedR=1`; tilt cap `12` `du=0.374`
  (stem 22.28°); **detach** f21 `du=0.536`; sostén `67.00°`; pan en `(0.20,−4.97)` `v (1.22,0.32)`
  `w −139.7`.
- Handle `u1.42 du=1.608` → última `1.731`; **release ∈ (1.731, 1.765] s** (panel `cg=1.000` en
  `u1.60 du=1.765`); clicks fade `du=1.608` y guarda `du=1.765` ignorados; **armado** entre
  `f135 du=2.582` y `f138 du=2.629` (nominal 2.55 + resolve 0.044 = 2.59 ✓); accepted → `BallPass`.
- Física (**visible y legible**, derrame hacia el centro): piso `y=−6.59 top=−6.34 width 26.00`;
  plato `gs=1.40 v init (1.26,0.32) w −139.7 maxV 4.47 maxW 222.4°/s maxDisp 4.18 maxRot 66.5°`,
  flips `vy` 2; bolas detach en `(−0.36,−4.73) (−1.47,−4.26) (−2.57,−3.79) (−3.67,−3.32)`,
  `v init (1.35,1.76)`, `w 262–354°/s`, `maxV 4.96–6.85`, `maxDisp 1.75–2.47`, **rebotes: bola0=2,
  bola1=1, bola2=1, bola3=1 (total 5)**, `minSep 1.19 pairClose 55`. **Encuadre: 100 %** (plato
  39/39, 4 bolas 39/39, 106/106 en `SUMMARY_FRAME`).
- Restore: desde `u1.60 du=1.765` `restOk=True` (47 muestras), `sigDiff=0 panSigOk=True floor=False
  mat=0 susp=0`; `[postrelease-resume] du=1.765 dAfter=0.00000 lrAfter=0.00000`. `OTHER` (P1)
  0.0. Fin: `gold=2918` (2881+37), `passLen 1593→1594`.

**R4 — PvE Objective, P1 gana → VICTORY (sin física ni handle)**
- Resolve f1 `du=0.033`; cap `15` `du=0.327` (`stemAng 4.41°, panSy 1.066, panSx 1.037,
  panDy 0.310`); `_beatHandle` **nunca** no-null (`handleFirstDu=-1`), `panRB/panBC/floor/mat`
  nunca presentes (`physSamples 101`, `floorSamples 0`); **restaurado al fin del beat**:
  `restOk=True` desde `f51 du=1.037` (58 muestras, `sigDiff=0`).
- Panel `WinPanel` activo; clicks fade `du=1.135` y guarda `du=1.205` ignorados; **armado** entre
  `f108 du=2.054` y `f111 du=2.108` (nominal 2.05); accepted → `BallPass`.
- `OTHER` (P2 IA en juego): **máx 1.7078 u** — el tablero de la IA estaba activo durante el beat
  (READY con `time=10.7 s`; su propia colocación/`BalanceBothPaths` mueve su arte mientras corre
  el beat de P1; en smoke 1 fue 0.6036 por una bola IA en vuelo). No es efecto del rig
  protagonista. Fin: `gold=2881` (2876+5), `passLen 1594→1593`.

**R5 — PvP local Overflow, P2 humano pierde (tablero flip 180°) → `PvPWinner="1"`, WinnerLeft**
- Resolve f1 `du=0.043`; squash cap `17` `du=0.321` (`panSy 0.944 panSx 1.019 panDy −0.376`);
  **detach** f16 `du=0.435`; `pvpPrefs(W='1',L='100',R='40')` en las 95 muestras `Game`;
  `gold=2881 passLen=1593` intactos.
- Handle `u1.36 du=1.526` vivo hasta `f163 du=3.046` (última muestra `Game`); `releaseDu=-1`;
  `PvPResult` primer sample `f168 du=3.848`: `winL=True winR=False scores=100/40 floor=False
  spillMat=0`; `revealFirst f264 du=5.524 ds=4.400`; **armado** `contInt=True` entre
  `f338 ds=5.633` y `f340 ds=5.667` (`du 6.817→6.849`; nominal 5.80 @60fps; en Editor `ds/du≈0.83`);
  click bloqueado `du=3.848` (`isIntBefore=False handled=True sceneAfter=PvPResult`) y accepted
  `du=6.849` → `BallPass`.
- Física (piso `y=−3.05 top=−2.80 width 26.00`): plato `gs=1.40 v init (−0.80,0.42..0.70)
  w +139.7` (`outward=+x`, movimiento hacia adentro −x), `maxV 9.07 maxW 675.4°/s maxDisp 3.64
  maxRot 175.2°`; bolas detach en `x=3.57, y 1.97/0.91/−0.15/−1.21`, `v init (−1.09..−1.37,
  2.16..2.31)`, `w 192–535°/s`, `maxV 5.20–6.33`, `maxDisp 1.94–7.23`, **rebotes 8** (bola0=3,
  bola1=2, bola2=3, bola3=0), `minSep 1.06 pairClose 3`.
  **Encuadre** (80 muestras post-detach `ds 0.267..2.717`): bolas **100/100/91/100 %** (sobre las
  95 muestras `Game`: 95/95/88/95); plato **54/80 = 67 %** (en cuadro durante el beat visible;
  sale por el borde der. bajo el splash hasta `x=6.09`); las 4 bolas juntas en cuadro 73/80.
  Caps `17/18/19`; PvPResult cap `20`.

**R6 — PvP local Imbalance, P2 humano pierde (flip 180°) → `PvPWinner="1"`, WinnerLeft**
- Resolve f1 `du=0.046`; tilt cap `21` `du=0.354` (16.22°); **detach** f23 `du=0.545`;
  `pvpPrefs(W='1',L='100',R='40')` en las 96 muestras `Game`; `gold=2881 passLen=1593` intactos.
- Handle `f78 du=1.546` hasta `f169 du=3.114`; `releaseDu=-1`; `PvPResult` primer sample `f174
  du=3.824`: `winL=True winR=False scores=100/40 floor=False spillMat=0`; `revealFirst f264
  du=5.345 ds=4.400`; **armado** entre `f340 ds=5.667` y `f342 ds=5.700` (`du 6.661→6.693`;
  nominal 5.90 @60fps); bloqueado `du=3.824`; accepted `du=6.693` → `BallPass`.
- Física (piso `y=+1.11 top=+1.36 width 26.00`): plato `gs=1.40 v init (−7.20,0.32) w +139.7
  maxV 10.27 maxW 1139.4°/s maxDisp 11.18 maxRot 178.5°`, flips `vy` 6; bolas detach en
  `x 4.34/5.44/6.55/7.65, y 4.39/3.92/3.45/2.98` (3 de 4 nacen fuera de cuadro), `v init
  (−7.99,1.76)` (hacia adentro −x), `w 247–356°/s`, `maxV 9.24–11.39`, `maxDisp 13.23–17.61`,
  **rebotes 13** (bola0=3, bola1=3, bola2=4, bola3=3), `minSep 1.19 pairClose 22`.
  **Encuadre**: bolas dentro del cuadro por intervalo `ds 0.383–1.517 / 0.483–1.883 / 0.617–2.317 /
  0.767–2.617` (40/48/53/53 de 74 muestras post-detach = 54/65/72/72 %), las 4 juntas 21/74; plato
  51/74 (68 %); al final de la ventana (`ds 2.817`, bajo el splash) las bolas cruzaron el cuadro y
  salen por el borde izq. (`x −13.10..−5.54`), el plato en `x −7.64`. Caps `21/22/23`; PvPResult
  cap `24`.

**R7 — PvP local Objective, P2 gana → `PvPWinner="2"`, WinnerRight (sin física/handle)**
- Resolve f1 `du=0.028`; cap `25` `du=0.318` (`stemAng 4.42°, panSy 1.067, panSx 1.037,
  panDy 0.312`); cap `26` splash `du=1.708 ds=1.567` (restaurado `rest=0.0000`); `_beatHandle`
  nunca presente (`handleFirstDu=-1`), `panRB/floor/mat` nunca (`physSamples 90`); `restOk=True`
  desde `f54 du=1.054` (46 muestras, `sigDiff=0`); `pvpPrefs(W='2',L='0',R='100')` en las 91
  muestras `Game`; `gold=2881 passLen=1593` intactos.
- `PvPResult` primer sample `f144 du=2.619`: `winL=False winR=True scores=0/100 floor=False
  spillMat=0`, `revealFirst f241 du=4.830 ds=4.017`; **armado** entre `f314 ds=5.233` y
  `f316 ds=5.267` (`du 6.103→6.136`; nominal 5.40 @60fps); bloqueado `du=2.619`; accepted
  `du=6.136` → `BallPass`. `OTHER` (P1): 0.0.

**Restore — resumen (R1–R4, R7)**: en TODAS las muestras posteriores al release/fin de beat
(R1 49, R2 50, R3 47, R4 58, R7 46 muestras): `rest(p,r,s) = 0.0000 / 0.00 / 0.0000`,
`LineRenderer` `useWorldSpace=True` y `maxd=0.0000` (el corte del haz y el espacio local se
deshacen), bolas con `gravityScale=0.00`, velocidad 0, campos originales (`sigDiff=0`: firma por
bola igual a PRE: `rb=1 col=1 gs=0.0000 ld=0.0000 ad=0.0500 ip=0 cd=0 sim=True cEn=True
trig=True mat=null`), plato sin `Rigidbody2D`/`BoxCollider2D` (`panSig rb=0 bc=0 cols=0 childs=2`),
`BalanceSpillFloor` ausente, `PhysicsMaterial2D "BalanceSpill"` ausente (`mat=0`),
`BallanceControllerArt._suspended=0`, y la pasada `UpdatePositions()` tras el release es no-op
en R1–R3 (`[postrelease-resume] dAfter=0.00000 lrAfter=0.00000 suspAfter=0`; en R4/R7 no hay
handle/física ⇒ el harness no re-invoca `UpdatePositions`, `resumeChecked=False`). Sin pop
visible: el release ocurre con el panel ya opaco (`cg=1.000`, R1–R4) o nunca (PvP, `Abandon` en
descarga; `PvPResult` `floor=False spillMat=0` en R5/R6/R7).

### 7.4 Índice de capturas Play (`captures/`, **27** PNG 900×1900 re-capturados en la ronda 2; instante real de `[autocap]`)

| # | Archivo | Corrida | du / ds / f | Qué se ve |
|---|---|---|---|---|
| 1 | `01_imbalance_tilt.png` | R1 | 0.319 / 0.233 / 14 | P1 inclinándose: stem 9.39°, `panL dy −0.470`; 4 bolas de colores en el borde izq. |
| 2 | `02_imbalance_detach.png` | R1 | 0.554 / 0.383 / 23 | desprendimiento: stem 67.00°, `pan dy −3.435`; plato izq. + bolas saliendo del borde izq. (`panDisp 3.53`) |
| 3 | `03_imbalance_spill_early.png` | R1 | 0.730 / 0.483 / 29 | plato/bolas entrando al cuadro (`panDisp 3.53`, `spillDisp 0.80`) |
| 4 | `04_imbalance_spill_late.png` | R1 | 1.094 / 0.767 / 46 | **derrame en cuadro**: 4 bolas (naranja/verde/azul/rojo) y plato visibles a la izq.-centro (`spillDisp 3.04`) |
| 5 | `05_imbalance_settle_late.png` | R1 | 1.342 / 0.917 / 55 | las 4 bolas juntas en cuadro junto al plato desprendido (`spillDisp 4.27`); fin del beat |
| 6 | `06_pve_defeat_imbalance_panel.png` | R1 | 2.707 / 2.017 / 121 | panel DEFEAT completo (armado, cg=1.000, Continue/Duplicate activos) |
| 7 | `07_overflow_squash.png` | R2 | 0.304 / 0.217 / 13 | P1 aplastándose: `panSy 0.957 panSx 1.014 dy −0.271` |
| 8 | `08_overflow_detach.png` | R2 | 0.437 / 0.267 / 16 | sostén `1.060/0.840/−0.450` + detach: plato y 4 bolas (columna izq., en cuadro) desprendidos |
| 9 | `09_overflow_spill_early.png` | R2 | 0.904 / 0.650 / 39 | plato/bolas cayendo dentro del cuadro (`panDisp 1.43`, `spillDisp 0.73`) |
| 10 | `10_overflow_settle_late.png` | R2 | 1.153 / 0.817 / 49 | bolas rebotando en el piso en cuadro (`spillDisp 1.20`, `bounce=2`), plato girado |
| 11 | `11_pve_defeat_overflow_panel.png` | R2 | 2.578 / 1.917 / 115 | panel DEFEAT completo (armado) |
| 12 | `12_pve_victory_imbalance_tilt.png` | R3 | 0.374 / 0.283 / 17 | P2 (IA) inclinándose 22.28° sobre el centro-derecha |
| 13 | `13_pve_victory_imbalance_spill.png` | R3 | 1.202 / 1.017 / 61 | **derrame visible**: 4 bolas (violeta/naranja/verde/azul) girando en cuadro con el plato desprendido y el haz cortado |
| 14 | `14_pve_victory_imbalance_panel.png` | R3 | 2.629 / 2.317 / 139 | panel VICTORY completo (armado) |
| 15 | `15_objective_mid.png` | R4 | 0.327 / 0.250 / 15 | P1 celebrando: stem 4.41°, `panSy 1.066 dy 0.310` |
| 16 | `16_pve_objective_panel.png` | R4 | 2.108 / 1.867 / 112 | panel VICTORY completo (armado) |
| 17 | `17_pvp_overflow_squash.png` | R5 | 0.321 / 0.233 / 14 | P2 flip aplastándose: `panSy 0.944 panSx 1.019 dy −0.376` |
| 18 | `18_pvp_overflow_spill.png` | R5 | 1.433 / 1.267 / 76 | P2 flip: 4 bolas (azul/verde/naranja/violeta) en cuadro a la der. y plato desprendido en el borde der. (`panDisp 2.85`, `spillDisp 1.61`) |
| 19 | `19_pvp_overflow_splash.png` | R5 | 1.999 / 1.750 / 105 | splash empezando sobre el Game: plato y bolas aún en cuadro (`panDisp 2.92`, `spillDisp 3.48`); handle vivo |
| 20 | `20_pvpresult_winner_left.png` | R5 | 5.726 / 4.600 / 276 | PvPResult WinnerLeft: tarjeta izq. resaltada, scores 100/40 |
| 21 | `21_pvp_imbalance_tilt.png` | R6 | 0.354 / 0.267 / 16 | P2 flip inclinándose 16.22° (arriba-centro) |
| 22 | `22_pvp_imbalance_spill.png` | R6 | 0.738 / 0.583 / 35 | P2 flip a 67°: plato en el borde der. y primeras bolas entrando (`panDisp 4.05`, `spillDisp 1.59`) |
| 23 | `23_pvp_imbalance_splash.png` | R6 | 1.997 / 1.767 / 106 | bajo el splash: 4 bolas (verde/naranja/violeta/azul) en cuadro a la izq.-centro con el plato desprendido y el haz cortado (`spillDisp 10.84`, `bounce=8`) |
| 24 | `24_pvpresult_winner_left_imbalance.png` | R6 | 5.543 / 4.600 / 276 | PvPResult WinnerLeft (scores 100/40) |
| 25 | `25_pvp_objective_mid.png` | R7 | 0.318 / 0.250 / 15 | P2 flip celebrando: stem 4.42°, `panSy 1.067 dy 0.312` |
| 26 | `26_pvp_objective_splash.png` | R7 | 1.708 / 1.567 / 94 | splash sobre el Game ya restaurado (sin física) |
| 27 | `27_pvpresult_winner_right.png` | R7 | 5.030 / 4.217 / 253 | PvPResult WinnerRight: tarjeta der. resaltada, scores 0/100 |

### 7.5 Hallazgos y límites honestos del smoke (ronda 2)

- **W1 (derrame fuera de cuadro / sin rebote en P1 y PvP flip) — RESUELTO por el tuning 2,
  verificado en Play**: en los 5 escenarios con física el plato y las bolas están en cuadro y hay
  contacto con el piso evidenciado por cambios de signo de `vy`:
  - R1 (P1 Imbalance): plato **32/32 = 100 %**; bolas **93/68/43/34 %** del tramo post-detach
    (entran en `ds 0.417/0.550/0.700/0.867`; las 4 juntas 11/32 muestras, `ds ≈ 0.87–1.15` del
    tramo `0.383–1.150`); **rebotes muestreados 2** (bola1=1, bola2=1) + 1 flip de `vy` del plato.
  - R2 (P1 Overflow): plato y 4 bolas **100 %** (`37/37`), **rebotes 2** (bola1, bola2), plato
    gira 38.5°.
  - R3 (P2 Imbalance PvE): plato y 4 bolas **100 %** (`39/39`), **rebotes 5** (2/1/1/1).
  - R5 (PvP Overflow flip): bolas **100/100/91/100 %** (`95/95/88/95` sobre `Game`), plato
    **54/80 = 67 %** post-detach (sale de cuadro recién bajo el splash), **rebotes 8** (3/2/3/0).
  - R6 (PvP Imbalance flip): bolas en cuadro `ds 0.383–1.517 / 0.483–1.883 / 0.617–2.317 /
    0.767–2.617` (40/48/53/53 de 74 post-detach; las 4 juntas 21/74), plato **51/74 = 68 %**,
    **rebotes 13** (3/3/4/3), piso en `y +1.36` (arriba del centro, en cuadro).
  - **Límites honestos de W1**: en R1 las bolas 2–3 nacen fuera (`x −7.13/−8.23`) y recién entran
    a `ds 0.70/0.87` de un tramo de 0.77 s (release en `ds 1.17`); en R6 las bolas cruzan todo el
    cuadro y salen por el borde izq. (`x −13.1..−5.5`) al final de la ventana, bajo el splash; el
    plato PvP queda fuera de cuadro después del beat. El conteo de rebotes es por muestreo
    (~0.05 s máximo) y por RNG: R1 dio 2 rebotes (bola0/bola3=0), corridas previas del tuning
    dieron 3.
- **W2 (nuevo; delta de magnitudes/redacción del spec #4926, pendiente de aplicar en archive)**:
  el código cumple la intención del beat físico pero el texto de #4926 quedó con las magnitudes
  del tuning 1. Deltas exactos: (1) bolas `gravityScale` **2.2 → 1.2** (damping 0.05/0.25,
  Interpolate, Continuous sin cambio); (2) plato `gravityScale` **2.0 → 1.4** (mass 1.2,
  damping 0.05/0.1 sin cambio); (3) `BoxCollider2D` del plato: **derivado del sprite ×0.92 →
  caja fija 0.64×0.52** con `offset = (centerX, −ballSide·0.40)` del lado opuesto a la primera
  bola en reposo + `Physics2D.IgnoreCollision(panCollider, col, true)` para las bolas del derrame
  (deshecho con `false` en `Release()` antes de destruir los colliders); (4) piso:
  **10.4×0.5 en `y = min(−8.6, panY − 1.5)` → 26×0.5 con borde superior = pieza más baja
  desprendida (plato o `ballY − radio`) − 1.0**, centrado en x=0 (sigue bajo `owner`); (5)
  material: **bounciness 0.35 / friction 0.40 → 0.55 / 0.25**; (6) impulsos: `outward` queda sólo
  para el signo de `ω` del plato; las velocidades usan `inward = −outward` y un `bringIn` ligado
  al encuadre real (`Camera.main` ortográfica, fallback ±4.74): `bringIn = clamp((maxOutside +
  0.5) / (0.6·t_vuelo), 0, 8)` con `t_vuelo` balístico (lift 2.0 Imb / 3.0 Ovf, g 9.81·1.2); bolas
  Imb `v = (inward·max(0.6, bringIn), 2.0)` (ω ±U(120,360) sin cambio); plato Imb
  `v = (inward·max(0.6, 0.9·bringIn), 0.6)`, `ω = outward·140`; bolas Ovf
  `v = (inward·max(U(0.8,1.6), bringIn), U(2.0,3.0))` (ω ±U(180,540) sin cambio); plato Ovf
  `v = (inward·0.8, 0.7)`, `ω = outward·140`; (7) escenario "Física de derrame runtime": `gs
  2.0/2.2 → 1.4/1.2`, "aceleración ~21.6 u/s² → **~11.8 u/s²**", "desplazamiento ≥1.5 u" →
  medido **R1 5.98–6.29 / R3 1.75–2.47 / R5 1.94–7.23 / R6 13.23–17.61** (≥1.5) pero **R2
  (Overflow centrado) 0.82–1.30 u en bolas y 1.44 u en el plato (<1.5)**: con el piso a 1.0 u de
  la pieza más baja y lift 2–3, las bolas aterrizan/rebotan en ~0.4–0.6 s y el desplazamiento
  neto es ~1 u. El delta debe bajar el umbral (p. ej. ≥0.8 u para Overflow centrado) o fijar
  ≥1.0 u; (8) redacción "impulsos hacia afuera/arriba" (Overflow) y "outward = …" como dirección
  de impulso → **hacia adentro (eje del tablero) y arriba**, con arco; (9) el resto (curvas 67°/
  0.84, duraciones 1.50/1.40/1.00, detach 0.30/0.25, handle, release diferido, Abandon en
  descarga, restore, preservación) sin cambios y verificado.
- **S1 (collider del plato) — RESUELTO**: caja 0.64×0.52 + `IgnoreCollision` plato↔bolas; se
  eliminó el puntapié a la pila al desprender (R5/R6 ya no hay `+7 u/s` a bola1 por el plato).
  Queda el solapamiento propio de Overflow (`minSep 1.01` en R2: el aplaste 0.84 comprime la
  columna y los círculos se depenetran entre sí al desprender; sin efecto sobre el encuadre).
- **Reloj del Editor (`captureFramerate=60`)**: `du` (real, unscaled) avanzó **1.13–1.30×** `ds`
  (escalado). Beat/armado corren unscaled (`du`) y la física/fades scaled (`ds`): la ventana de
  física en el beat es `ds` 0.767 s (R1) / 0.866 s (R2) / 1.067 s (R3) en vez de 1.05 s, y en PvP
  la simulación sigue 2.45 s mientras el splash/subida se escalan. PvE armado en `du`: R1
  `(2.660,2.707]`, R2 `(2.525,2.578]`, R3 `(2.582,2.629]` (con resolve 0.04), R4 `(2.054,2.108]` vs
  nominal 2.60/2.50/2.55/2.05 (+latencia de muestreo). PvP armado en `ds`/f÷60: R5 `(5.633,5.667]`,
  R6 `(5.667,5.700]`, R7 `(5.233,5.267]` vs nominal 5.80/5.90/5.40 @60fps reales (se reporta la
  distorsión, no se oculta).
- **RNG**: `UnityEngine.Random.Range` ⇒ velocidades/ángulos/trayectorias varían por corrida
  (p. ej. R1 `bounce` 2 aquí vs 3 en el tuning; R6 `maxDisp` 13.2–17.6); se verifican rangos,
  signos y cotas, no instantáneas. Rebotes contados por muestreo (~3 frames) ⇒ subcuenta
  contactos breves.
- **No ejercitado en Play** (sólo código/estático): derrame por el lado **derecho** (`right` con
  más `GetOnlyBalls()`; empate → izquierda), `Abandon()` por generación vieja, fallo de `Detach`
  (catch → warning + release parcial), nodos faltantes/`null` handle, espera acotada de
  `IsBalancing` (≤0.35 s), `panel == null`, `PlayReveal` catch; `OnDestroy → Abandon` es
  implícito en R5/R6 (handle vivo hasta la descarga, sin restore visible, `PvPResult` limpio).
  El `UpdatePositions()` post-release sólo se re-invocó en R1–R3 (R4/R7 no tienen handle/física;
  Objective restaura en el fin del beat sin pasar por `Release`). Clics "durante fade" se
  dispararon en R1/R2/R3/R4 (en R3 el click de fade salió en `f78 du=1.608` con `cg=0.559`,
  `isIntBefore=False handled=True`; la guarda en `du=1.765`).
- **R3 y el arranque lento de Play**: el Editor tardó ~40 s en entrar a Play en dos corridas; la
  IA (MachinePlayer) alcanzó a colocar bolas antes de que el harness se instalara (`READY` con
  `time=10.7–12.3 s`). La primera R3 se descartó (Overflow natural de la IA; `run-R3-bad.log`); la
  re-corrida limpió 1 bola de la IA (`clearedR=1`), inyectó el estado fresco y resolvió Imbalance
  (`featuredOver=True`). En `Editor.log` apareció **una** `System.IndexOutOfRangeException` en
  `Path.TryGetBallInPosition` llamada desde `AiSnapshotBuilder.ToLane(Path)` (bug preexistente
  cuando `GetNextFreeIndex() == 36` en el path lleno de la propia IA), durante la R3 descartada;
  no ocurrió en la re-corrida (consola final limpia) ni la toca este cambio.
- **R4 `OTHER`**: 1.7078 u (la IA jugaba en su tablero durante el beat de P1; en R1/R2/R3/R5/R6/R7
  `OTHER` = 0.0000). Sin relación con el rig protagonista.
- **Límites de plataforma**: `Screen.orientation` es no-op en Editor; audio no audible vía MCP;
  física 2D a 50 Hz (`fixedDeltaTime 0.02`) bajo captura; QA en dispositivo 60 fps pendiente.
- **Consola / logs (corridas nuevas)**: `read_console` (error+warning, 8 entradas): 6 warnings
  `MCP-FOR-UNITY` ("Suppressed duplicate command resent on a new connection", bridge del harness
  por reintentos), 1 `Exception: Service Commander.ICommandQueue not found` y 1 `Error getting
  rewards, load dummys: Service IRewardFactoryService not found` (ruido preexistente del prelude
  dev); **0** de `GameManager`/`BalanceResultCinematics`/`BalancePhysicsSpill`/
  `BallanceControllerArt` (0 `NullReference`, 0 `detach failed`). `Editor.log` posterior a las
  corridas: 0 líneas de `BalancePhysicsSpill|BalanceResultCinematics|balance beat failed|detach
  failed` (sí un `[SpillDbg]` de una sesión de tuning previa al commit, fuera de las corridas
  nuevas).
- **Gates re-corridos en la ronda 2** (idénticos al apply/verify anterior):
  `selftest_screen_kit` PASS 43/43; `check_screen` static 17/17 PASS y `--captures` 17/17 PASS (0
  hallazgos); `check_capture_diff --verify-manifest` PASS (0 hallazgos); `check_placeholder_wiring
  --plan` PASS (283 YAML); FAIL preexistentes ajenos sin cambio: `selftest_art_gates` (25 casos, 4
  hallazgos), `audit_art_manifest`, `check_placeholders` (2 hallazgos
  `game_board_zone_veil_01.png`); sha256 de `Game.unity`, `PvPResult.unity`,
  `Physics2DSettings.asset`, `TimeManager.asset` y los 17 contratos idénticos a §4.4.

## 8. Checklist de prueba de restore — verificado en Play (ronda 2, §7.3)

- [x] PvE Imbalance/Overflow (R1–R3), tras el release al completarse el fade (panel `cg=1.000`):
      transforms de stem, panes, `Line`, `LineaBase`, bolas == PRE (`p=0.0000 r=0.00 s=0.0000` en
      todas las muestras post-release; R1 desde `du 1.789`, R2 `1.681`, R3 `1.765`).
- [x] `LineRenderer` de `Line`+sombra y `LineaBase`+sombra: `useWorldSpace == true` y puntos
      originales (`ws=True maxd=0.0000`; el corte del haz se deshace).
- [x] Bolas del tablero: `Rigidbody2D.gravityScale == 0`, `linearVelocity == 0`,
      `angularVelocity == 0`, `interpolation`/`collisionDetectionMode` originales;
      `CircleCollider2D.enabled/isTrigger/sharedMaterial` originales; sin componentes nuevos en
      bolas (`sigDiff=0` en todas las muestras post-release).
- [x] Plato: sin `Rigidbody2D`, sin `BoxCollider2D` (`panSig rb=0 bc=0 cols=0 childs=2`); la
      exclusión `Physics2D.IgnoreCollision(panCollider, bola, true)` se deshace con `false` en
      `Release()` antes de destruir los colliders (verificado en código, `BalancePhysicsSpill.cs`
      :121; en runtime el par desaparece con el collider destruido y la firma de las bolas vuelve a
      `mat=null`).
- [x] `GameObject.Find("BalanceSpillFloor") == null`; sin `PhysicsMaterial2D("BalanceSpill")`
      residual (`mat=0`); en `PvPResult` de R5/R6/R7 `floor=False spillMat=0`.
- [x] `BallanceControllerArt._suspended == false` en todos (`ctrls=2/susp=0`); invocar
      `UpdatePositions()` no mueve nada (`[postrelease-resume] dAfter=0.00000 lrAfter=0.00000
      suspAfter=0` en R1 `du=1.789`, R2 `1.681`, R3 `1.765`). En R4/R7 (Objective, sin
      handle/física) el harness no re-invoca `UpdatePositions` (`resumeChecked=False`): el restore
      al fin del beat se verifica por `restOk=True` (R4 desde `du 1.037`, R7 `1.054`).
- [x] Release ocurrió al completarse el fade del panel (`beat + 0.15 s` victoria / `0.18 s`
      derrota) y `_beatHandle` quedó null: R1 `∈(1.768,1.789]` (esperado 1.50+0.05 resolve+0.18 =
      1.73), R2 `∈(1.644,1.681]` (esperado 1.62), R3 `∈(1.731,1.765]` (esperado 1.50+0.04+0.15 =
      1.69), con latencia de muestreo/frame; el fallback de armado no dispara un segundo restore
      visible.
- [x] PvP (R5–R6): sin restore visible (`releaseDu=-1`, handle vivo hasta la descarga);
      `BalanceSpillFloor` y componentes runtime desaparecen con la descarga de escena
      (`PvPResult` `floor=False spillMat=0`); `_beatHandle` abandonado en `OnDestroy` (observado
      indirectamente: sin restore en `Game` y escena vieja destruida; campo no muestreable tras
      destruir GameManager).
- [x] Objective (R4/R7): sin `Rigidbody2D`/piso añadidos en ningún sample (`panRB/floor/mat`
      nunca; `physSamples 101/90`); restaurado exacto al final del beat (`restOk` desde `du 1.037`
      R4 / `1.054` R7); `_beatHandle == null` siempre (`handleFirstDu=-1`).
- [x] `OTHER` == PRE en todos los samples de R1/R2/R3/R5/R6/R7 (`0.000000`); R4 `1.7078 u` = la
      IA jugando en su propio tablero durante el beat de P1 (actividad preexistente de
      `AiMachine`, no del rig protagonista; en smoke 1 fue 0.6036 u por una bola IA en vuelo).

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

- **Tuning visual ronda 2 (verificado en el smoke re-ejecutado, §7.3–§7.5)**: el derrame quedó
  **dentro del cuadro y con rebote en el piso** en los cinco escenarios con física (R1: plato
  32/32 = 100 % post-detección y bolas 93/68/43/34 % del tramo post-detección, las 4 juntas
  11/32, 2 rebotes; R2: plato y 4 bolas 100 %, 2 rebotes; R3: 100 %, 5 rebotes; R5: bolas
  100/100/91/100 % y plato 54/80 = 67 % post-detección, 8 rebotes; R6: plato 51/74 = 68 % y bolas
  54/65/72/72 % post-detección con 13 rebotes). Persiste un delta de **magnitudes/redacción del
  spec #4926** (gs 1.2/1.4, material 0.55/0.25, piso 26×0.5, impulsos `inward`/lift,
  `IgnoreCollision` plato↔bolas) y en Overflow centrado (R2) el desplazamiento es 0.82–1.44 u
  (<1.5 u del texto viejo) — lista exacta de deltas en §7.5.
- **RNG** (`UnityEngine.Random.Range`) no determinista ⇒ el smoke verifica rangos/desplazamientos
  mínimos, no trayectorias exactas.
- **PvP local** (handle vivo bajo el splash + `Abandon` en `OnDestroy`): **verificado en Play**
  R5–R6 (§7.3): handle vivo hasta la descarga, sin `Release()`, `PvPResult` limpio (`floor=False
  spillMat=0`). `OnDestroy` en sí no es muestreable (GameManager destruido); queda la evidencia
  indirecta de que no hubo restore visible y de que nada runtime sobrevivió a la carga de escena.
- **Inyección sintética y resync**: ver §6 (llamar `UpdatePositions` tras inyectar antes del PRE).
- **Colisión del plato (ronda 2)**: caja fija 0.64×0.52 con offset del lado opuesto a la primera
  bola en reposo + `Physics2D.IgnoreCollision` plato↔bolas del derrame (deshecho en `Release()`);
  ya no hay puntapié del plato a su pila (S1 resuelto). En Overflow la columna queda comprimida por
  el aplaste 0.84 (`minSep 1.01`) y los círculos se depenetran entre sí al desprender — sin efecto
  sobre el encuadre.
- **Borde conocido**: si una bola del protagonista estuviera en un `DOMove` de un comando en vuelo al
  desprenderse, DOTween y la física pelearían por su transform; en juego real el path ya está
  asentado. Documentado, sin manejo extra.
- **Camino `Abandon()` por generación vieja** (`PlayBalanceThenPvEAsync`/`PvPAsync`): defensivo,
  efectivamente inalcanzable tras `_isGameOver`; no se ejercitó.
- **Límites del smoke**: orientación no-op en Editor; audio no audible vía MCP; física 50 Hz vs
  beat unscaled (reportar `du` y `f/60`); QA en dispositivo pendiente.
- La prosa vieja de `Docs/art/screens/{victory,defeat,pvpresult}.md` no se toca (fuera de alcance).
