# Smoke Play — change `resultados` (2026-12-21)

Evidencia no gated del timing de `GameManager.ShowResultPanel` (PvE) y `PvPResultScreen.RevealAsync`
(PvP). Las capturas edit-mode (`check_screen --captures`) son estaticas y no corren `Awake`/`Start`/
`ResolveGameOver`; este smoke es la unica verificacion del reveal y la guarda.

## Metodo exacto (Unity Editor 6000.3.10f1 + Unity MCP `execute_code`)

- Editor en edit mode con `Assets/Scenes/Game.unity` limpia (`dirty=False`, 0 errores de compilacion).
  Play via `EditorApplication.isPlaying = true`: `Tools/MatchBall/Dev` (prelude por defecto) arranca
  `Assets/Scenes/Dev/DevGame.unity` (`[DevBootstrap] ready config=ok ... session=prelude
  transition=prelude`) y carga `Game` automaticamente.
- El Editor sin foco corre a ~0.5 fps por frame (delta real ~1.8 s al compilar cada snippet MCP), lo
  que hacia expirar fade+guarda en un solo frame. Para medir el timing real se fijo
  `Time.captureFramerate = 60` (delta escalado y unscaled ~1/60 por frame; verificado:
  `dt=0.0167 udt≈0.0169`, frames reales ~15 ms) y se disparo la accion 0.25 s despues (DelayedCall
  escalado) para que la compilacion MCP no cayera dentro de la ventana medida. Los samples y clicks
  se programaron con `DOVirtual.DelayedCall(..., ignoreTimeScale: true)` y se registraron con
  `Debug.Log("[SmokeResultados] ...")` (`Time.realtimeSinceStartup` y `Time.unscaledTime`).
- Clicks: se envio un `PointerEventData` real por `ExecuteEvents.Execute(go, ped,
  pointerClickHandler)` (respeta `Selectable.IsInteractable`, igual que un tap). `onClick.Invoke()`
  directo NO se uso porque saltea la guarda.
- PvE: `GameManager.ResolveGameOver(WinResult)` por reflexion (misma funcion que llama FixedUpdate
  al ganar/perder). Se sembraron `Player._coins` por reflexion (37 en victoria, 23 en derrota) y se
  midio `PlayerPrefs["GOLD"]` antes/despues. PvP: `PlayerPrefs LocalPvP=1` + `LoadScene("Game")` +
  `ResolveGameOver` real (rama `_isLocalPvP`: escribe `PvPWinner`/`PvPScores`, splash 1.5 s,
  `LoadScene("PvPResult")`); P1 gana con monedas 100/40 y P2 gana con 7/9.
- Capturas de Play: `ScreenCapture.CaptureScreenshot` (Game view 900x1900; en PvP el `LetterBoxer`
  del Editor deja la banda horizontal 19:9 letterboxeada, como en el smoke de pvp-result).

## PvE victoria (`WinPanel`, `VICTORY`) — medido

| Momento | Estado observado |
|---|---|
| t=0.000 | `WinPanel` activo, `CanvasGroup.alpha 0.000`, `interactable False`, `Continue.IsInteractable False`, `Duplicate False` |
| t=0.102 | alpha **0.606** (fade en curso), ambos botones False (`01_pve_win_fade_0.10s.png`: panel semitransparente sobre el tablero congelado + HUD) |
| t=0.220 | alpha 0.973, botones False |
| t=0.323 | alpha 1.000, botones False; click Continue -> **ignorado** (sigue `Game`, panel activo) |
| t=0.523 / t=0.726 | botones False; click Continue a 0.726 -> **ignorado** |
| t=0.822 | `cg.interactable True`, Continue/Duplicate `IsInteractable True` (guarda 0.75 s vencida entre 0.73 y 0.82) |
| t=1.025 | armado (`02_pve_win_full_1.00s.png`: panel opaco) |
| t=1.109 -> 1.347 | click Duplicate -> `Duplicate.activeSelf False` (OnClick persistente `SetActive(false)`; rewarded mock) |
| t=1.347 -> 3.60 | click Continue -> splash 1.5 s (`t2.044`: sigue `Game`) -> `BallPass`; `GOLD 1946 -> 1983` (+37 = 37 monedas x multiplicador 1) |

## PvE derrota (`GameOverPanel`, `DEFEAT`) — medido

| Momento | Estado observado |
|---|---|
| t=0.000 | `GameOverPanel` activo, `WinPanel` inactivo, alpha 0.000, botones False |
| t=0.126 | alpha **0.604**, botones False (`03_pve_lose_fade_0.13s.png`) |
| t=0.350 | alpha 1.000, botones False; clicks Continue y Duplicate -> **ignorados** (`Duplicate.activeSelf True`, sin navegacion) |
| t=0.752 | guarda vencida (`cgInt True`); en ese frame los clicks del callback (que debia correr a 0.70) si actuaron: Duplicate -> `activeSelf False`, Continue -> splash |
| t=2.056 -> 3.60 | sigue `Game` en splash -> `BallPass`; `GOLD 1983 -> 2029` (+46 = 23 monedas x multiplicador 2: el callback del rewarded mock fijo `_multiplier=2` en esta corrida) (`04_pve_lose_full_1.00s.png`) |

Honesto: en la derrota el callback de 0.70 s se ejecuto a 0.752 s (jitter de frame), por lo que el
click "durante la guarda" con evidencia limpia es el de t=0.350; la victoria tiene clicks bloqueados
a 0.323 y 0.726 y armado a 0.822. La guarda es 0.75 s desde `ResolveGameOver` (0.25 s de fade + 0.5 s
de espera restante).

## PvP local izquierda gana (`WinnerLeft`, badge `BadgeLeft`) — medido

r = tiempo real desde `ResolveGameOver` (trigger). Trigger -> `Game` con splash 1.5 s -> `PvPResult`.

| r | Estado observado |
|---|---|
| ~1.55-2.07 | carga `PvPResult`: `WinnerLeft True`, `WinnerRight False`, `BadgeLeft` activo en jerarquia, `BadgeRight` inactivo, `_winnerGroup.alpha 0.000`, `continueButton.interactable False` (`IsInteractable False`); `PvPWinner` consumido = "1"; scores 100/40 |
| 2.335 | click Continue durante el splash -> **ignorado** (`contIs False`) |
| 2.07..3.55 | alpha 0.000 (splash `HideSplashScreen` 1.5 s desde `Start`) (`05_pvp_left_splash_1.0s.png` = splash en `Game`) |
| 3.643 / 3.753 / 3.845 | alpha **0.107 / 0.549 / 0.846** (fade del ganador 0.35 s; `06_pvp_left_reveal_3.73s.png`) |
| 4.110 | alpha 1.000, `contInt False` (guarda); click Continue a 4.111 -> **ignorado** |
| 4.770 | `contInt True`, `contIs True` (armado; entre 4.11 y 4.77); click a 4.773 -> **aceptado** (`07_pvp_left_complete_4.77s.png`) |
| ~6.3-6.6 | `BallPass` activo (confirmado en el estado siguiente); `GOLD 2029 -> 2029` (PvP no acredita) |

Segunda corrida (v1, sin bloqueo): alpha 0.100 a r=3.653, 0.716 a 3.805, 0.990 a 3.958, 1.000 a
4.123; click a r=3.705 bloqueado. Timeline desde la carga de `PvPResult` (~1.55-2.05): 1.5 s splash +
0.35 s fade + 0.35 s guarda = **~2.2 s** hasta Continue habilitado (medido: armado entre 2.1 y 2.7 s
segun frame de carga; primer click aceptado a r=4.77 desde el trigger).

## PvP local derecha gana (`WinnerRight`, badge `BadgeRight`) — medido

| r | Estado observado |
|---|---|
| 2.084 | `PvPResult` detectado: `WinnerRight True`, `WinnerLeft False`, `BadgeRight` activo, `BadgeLeft` inactivo, alpha 0.000, Continue False (scores 7/9) |
| 2.320 | click Continue -> **ignorado** |
| 3.654 / 3.753 / 3.853 | alpha 0.071 / 0.538 / 0.842 (`08_pvp_right_reveal_3.74s.png`) |
| 4.103 | alpha 1.000, `contInt False`; click a 4.104 -> **ignorado** |
| 4.751 | `contInt True`; click a 4.752 -> **aceptado** (`09_pvp_right_complete_4.80s.png`) |
| despues | `BallPass` activo; `GOLD 2029 -> 2029` (sin credito) |

## Consola y cierre

- Errores/ruido observado en Play (prelude dev, preexistente): `Error getting rewards, load dummys:
  Service IRewardFactoryService not found` (x6) y `Exception: Service Commander.ICommandQueue not
  found` (x3) al cargar `BallPass` directo sin Lobby; `[CommandQueue] ... MissingReferenceException`
  de bots al cambiar de escena a mitad de partida. **Ningun error de `GameManager.ShowResultPanel`/
  `ArmResultPanelAsync` ni de `PvPResultScreen.RevealAsync`.** Las lineas "Game Over! Winner: ..."
  son `Debug.Log` normales de `ResolveGameOver` (el lector MCP las lista junto a errores).
- `Screen.orientation` sigue siendo no-op en el Editor de Windows (ya documentado en
  `pvpresult/README.md`); no se re-midio en este smoke.
- Cierre: Play detenido (`manage_editor stop`); Editor en edit mode, `Game.unity` activo
  `dirty=False`, `Time.captureFramerate=0`, `Time.timeScale=1`, sin compilacion pendiente; sin
  cambios en disco por el smoke (solo estos PNG + log).

## No cubierto (honesto)

- Sin test automatizado de timing: la evidencia es este smoke con `Time.captureFramerate=60`; el
  dispositivo real (60 fps estables) y el reloj real de un player no se probaron aqui.
- Click fisico de puntero: se envio el evento UI por `ExecuteEvents` (mismo `IsInteractable` que un
  tap real), no un toque de hardware.
- Audio (`music_win`/`music_lose`/`SfxMatchEnd`/`SfxCoinGain`) no es audible via MCP.
- Duplicate en PvE: el rewarded mock no siempre completa su callback en el mismo frame (en la
  victoria `_multiplier` quedo 1; en la derrota si llego a 2). El boton si se desactiva siempre
  (`SetActive(false)` persistente).
- Empates/draw: no existe estado (TimeAttack empata a P1; `PvPWinner` faltante => izquierda gana).
