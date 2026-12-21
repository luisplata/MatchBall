# Smoke Play — cinemática de resultado (`resultados-cinematica`)

Evidencia no gated del revelado de `GameManager.ShowResultPanel`/`PlayReveal`/`ArmResultPanelAsync`
(PvE) y `PvPResultScreen.SetupReveal`/`PlayReveal`/`Finish`/`RevealAsync` (PvP). Las capturas
edit-mode (`check_screen --captures`) son estáticas y no corren `Awake`/`Start`/`ResolveGameOver`;
este smoke es la única verificación en Play de la timeline, la guarda ampliada y la restauración.

Esta timeline **reemplaza** las duraciones viejas que aún dicen los contratos
`Docs/art/screens/{victory,defeat,pvpresult}.md` y los READMEs de `Docs/art/verify/{victory,defeat,pvpresult}`
(fade 0.25 s / guarda 0.75 s / fade 0.35 s / ~2.2 s): esa prosa quedó fuera de alcance y es drift
documentado (seguimiento opcional).

## Método exacto (Unity Editor 6000.3.10f1 + Unity MCP `execute_code`)

- Editor en edit mode con `Assets/Scenes/Game.unity` activa y limpia (`dirty=False`, 0 errores de
  compilación). Play vía `EditorApplication.isPlaying = true`: el prelude `Tools/MatchBall/Dev`
  arranca `DevGame` y carga `Game` automáticamente (no se llama `LoadScene("Game")`).
- Reloj: `Time.captureFramerate = 60` y `Time.timeScale = 1`. Bajo captura, `Time.deltaTime` queda
  fijo en 1/60 por frame renderizado; `Time.unscaledDeltaTime` es el tiempo real del frame (en estas
  corridas ~16.5 ms estable, salvo el primer frame tras `LoadScene("PvPResult")`, que absorbió
  ~0.78 s reales). La secuencia (`SetUpdate(true)`) y la guarda (`UniTask.Delay(...UnscaledDeltaTime)`)
  corren en unscaled; el splash de `TransitionService` (ajeno) corre en scaled (1.5 s = 90 frames).
- PvE: trigger a 0.25 s escalado vía `DOVirtual.DelayedCall(..., false)`; se sembraron
  `Player._coins` por reflexión (37/12 en victoria, 23/41 en derrota) y se invocó
  `GameManager.ResolveGameOver(new WinResult(p1, p2))` por reflexión (misma función que llama
  `FixedUpdate`). Muestras y clicks con `DOVirtual.DelayedCall(..., true)`; cada línea registra
  `t` (demora programada) y `el` (`Time.unscaledTime - t0` medido). Logs `[SmokeCinematica]`.
- PvP: `PlayerPrefs LocalPvP="1"` antes de Play (el prelude carga `Game` ya en modo PvP; se verificó
  `IsLocalPvP=True`, `P2type=HumanP2Player`). Trigger a 1.7 s escalados (tras el `HideSplashScreen`
  propio de `Game`, que configura a los jugadores a 1.5 s); `ResolveGameOver` real por reflexión
  (rama `_isLocalPvP`: escribe `PvPWinner`/`PvPScoreLeft/Right`, splash 1.5 s, `LoadScene("PvPResult")`).
  El handler de `SceneManager.sceneLoaded` ancla la medición a la carga de `PvPResult`, detecta
  `PlayReveal` por `_reveal != null` (poll 0.02 s; `r=0` = primera muestra con `_reveal` activo,
  ≤1 frame después de `PlayReveal`) y muestrea relativo a ese instante.
- Clicks: `PointerEventData` + `ExecuteEvents.Execute(go, ped, pointerClickHandler)` (respeta
  `Selectable.IsInteractable`, igual que un tap). Se registra `intBefore`, `handled` y
  `_isNavigating` después.
- Capturas: `ScreenCapture.CaptureScreenshot` (Game view 900x1900). En PvP el `LetterBoxer` del
  Editor deja la banda horizontal 19:9 letterboxeada, como en el smoke anterior.
- `Screen.orientation` es no-op en el Editor de Windows (ya documentado); `director`/Timeline no
  participa (no-op en este flujo). Audio no audible vía MCP.

## PvE victoria (`WinPanel`, `VICTORY`) — armado nominal 1.05 s

ORIG (antes del trigger): `WinPanel` inactivo; `Continue (0,-568.5)`, `Duplicate (0,-709.4)`,
`WinImage (0,86.5) sc 1.000`, `TitlePlate (0,559.0)`, `TitleText local (0,10) sc 1.000 "VICTORY"`,
`Coins (0,-365.0)`; sin CanvasGroup (alpha efectivo 1).

| t prog. | el medido | Estado observado |
|---|---|---|
| 0.00 | 0.000 | activo; panel `alpha 0.000 int False blocks True`; `Continue (0,-596.5) cg 0.000 isInt False`; `Duplicate (0,-737.4) cg 0.000`; `WinImage sc 0.550`; `TitlePlate (0,649.0) cg 0.000`; `TitleText sc 1.350`; `Coins (0,-405.0) cg 0.000` (estados iniciales exactos: offset +90/−28/−40) |
| 0.10 | 0.170 | panel `alpha 0.910` (fade 0.15 en curso); `WinImage sc 0.734` |
| 0.20 | 0.279 | panel `alpha 1.000`; `WinImage sc 0.954`; placa/tokens/botones aún en estado inicial |
| 0.35 | 0.432 | `WinImage sc 1.045` (overshoot OutBack); `TitlePlate (0,583.5) cg 0.870`; click Continue → `isIntBefore False handled True`, sigue `scene=Game`, panel activo (**ignorado**) |
| 0.50 | 0.605 | `WinImage 1.011`; `TitlePlate (0,560.2) cg 1.000`; `TitleText sc 1.160`; `Coins (0,-375.1) cg 0.815` |
| 0.65 | 0.738 | `WinImage 1.000`; `TitleText 0.992`; `Coins (0,-365.6) cg 1.000`; `Continue (0,-591.3) cg 0.165`; `Duplicate (0,-732.2) cg 0.165` |
| 0.80 | 0.894 | `Continue (0,-569.6) cg 0.980`; `Duplicate (0,-710.5) cg 0.980`; resto final |
| 0.95 | 1.034 | todo restaurado exacto (= ORIG); `int False`, botones `isInt False`; click Continue → **ignorado** (`scene=Game`, panel activo) |
| 1.05 | 1.151 | `int True`, `Continue/Duplicate isInt True` (**armado entre el 1.034 y el 1.151 medidos; nominal 1.05**) |
| 1.15 | 1.254 | estado final; click Duplicate → `handled True activeAfter False`; click Continue → `scene=Game` (splash) |
| 1.25 | 1.404 | `Duplicate active=False`; resto del panel restaurado; `int True` |
| END | +3.5 | `scene=BallPass`; `GOLD 2029 → 2066` (+37 = 37 × mult 1) |

## PvE derrota (`GameOverPanel`, `DEFEAT`, variante pesada) — armado nominal 1.10 s

ORIG: `GameOverPanel` inactivo; `Continue (0,-550.9)`, `Duplicate (0,-691.8)`, `Image (0,94.5) sc 1.000`,
`TitlePlate (0,562.1)`, `TitleText local (0,30) sc 1.000 "DEFEAT"`, `Tokens (0,-336.3)`.

| t prog. | el medido | Estado observado |
|---|---|---|
| 0.00 | 0.000 | activo; `alpha 0.000 int False blocks True`; `Continue (0,-578.9) cg 0.000`; `Duplicate (0,-719.8) cg 0.000`; `Image sc 0.620`; `TitlePlate (0,672.1) cg 0.000` (+110); `TitleText sc 1.350`; `Tokens (0,-358.3) cg 0.000` (−22) |
| 0.12 | 0.195 | `alpha 0.934` (fade 0.18); `Image sc 0.737` (OutCubic) |
| 0.30 | 0.376 | `alpha 1.000`; `Image sc 0.914`; `TitlePlate (0,627.2) cg 0.502` |
| 0.40 | 0.476 | `Image sc 0.964`; `TitlePlate (0,588.2) cg 0.909`; `Tokens (0,-358.3) cg 0.000`; click Continue → **ignorado** (`isIntBefore False`, `scene=Game`) |
| 0.45 | 0.557 | `Image sc 0.985`; `TitlePlate (0,572.3) cg 1.000`; `Tokens (0,-351.6) cg 0.311` |
| 0.65 | 0.738 | `Image sc 1.000` (sin overshoot); `TitleText sc 1.056`; `Tokens (0,-337.6) cg 0.993`; botones aún abajo |
| 0.80 | 0.888 | `Image pos (4.8, 94.5) sc 1.000` (**punch activo** en anchoredPosition); `Continue (0,-554.7) cg 0.864`; `Duplicate (0,-695.6) cg 0.864` |
| 0.95 | 1.035 | `Image (0,94.5) 1.000`; botones `(0,-550.9)/(0,-691.8) cg 1.000`; todo = ORIG; `int False` |
| 1.00 | 1.098 | restaurado; click Continue → **ignorado** (`isIntBefore False`, `scene=Game`) |
| 1.10 | 1.210 | `int True` (**armado entre el 1.098 y el 1.210 medidos; nominal 1.10**) |
| 1.15 | 1.252 | click Duplicate → `activeAfter False`; click Continue → `scene=Game` (splash) |
| 1.25 | 1.355 | `Duplicate active=False`; `int True`; resto restaurado |
| END | +3.5 | `scene=BallPass`; `GOLD 2066 → 2089` (+23 = 23 × mult 1) |

## PvP local izquierda gana (`WinnerLeft`, `PvPWinner=1`, scores 100/40)

`LOADED` (r=0 tras `sceneLoaded`): `winL=True`; `Continue (0,-356.0) int False isInt False`;
`LeftCard (-500,0) sc 1 cg 0.000`, `RightCard (500,0) sc 1 cg 0.000`; `VsBurst (0,60) sc 1 rotZ 0 cg 0.000`;
`TitleText (80,0) sc 1 cg 0.000 "WINNER"`; `GlowLeft (-500,0) cg 0`; `CrownLeft (-500,262) cg 0`;
`DimRight (500,0) cg 0`; `BadgeLeft (-500,-286) sc 1 cg 0`; `master 0.000`; `scores 100/40`.
`REVEAL` detectado a `elFromLoad=2.383 s` / **92 frames** tras la carga (1.5 s de splash scaled =
90 frames; el `el` unscaled incluye el frame de carga que absorbió ~0.8 s reales, ver Notas).

| r prog. | el medido | Estado observado |
|---|---|---|
| 0.00 | 0.000 | `rev=True master 1.000`; `Left/RightCard pos ∓816.3 cg 0.152` (offsets ∓360); `VsBurst sc 0.720 rotZ 348.0 (−12°) cg 0.000`; `TitleText sc 1.350 cg 0.000`; `CrownLeft (-500,352.0) cg 0` (+90); `BadgeLeft sc 1.300 cg 0`; `Glow/Dim cg 0`; `scores 0/0`; `int False` |
| 0.10 | 0.127 | cartas `∓605.3 cg 0.863`; scores `7/3` (count-up en curso desde 0.14) |
| 0.20 | 0.217 | cartas `∓538.0 cg 1.000`; scores `51/20` |
| 0.30 | 0.331 | cartas `∓504.1`; scores `84/33`; VS aún `0.720 rotZ 348 cg 0` |
| 0.45 | 0.472 | cartas `-500/+500`; `VsBurst sc 1.078 cg 0.981 rotZ 358.2`; scores `98/39` |
| 0.60 | 0.622 | `LeftCard (winner) sc 1.028`; `RightCard sc 0.989 cg 0.963`; `VsBurst sc 1.118 cg 1.000 rotZ 0`; `TitleText sc 1.041 cg 0.538`; `GlowLeft cg 0.313`; `CrownLeft (-500,305.7) cg 0.538`; `DimRight cg 0.137`; `BadgeLeft sc 1.035 cg 0.672`; scores `100/40`; click Continue → **ignorado** (`isIntBefore False navAfter False scene PvPResult`) |
| 0.75 | 0.788 | `LeftCard 1.004`; `RightCard 0.971 cg 0.903`; `Glow 0.908`; `Crown (-500,254.2) cg 1.000` (overshoot); `Dim 0.837`; `TitleText sc 1 cg 1`; `Badge sc 1 cg 1`; `VsBurst 1.000` |
| 0.90 | 0.953 | `LeftCard 1.000`; `RightCard 0.981 cg 0.938`; `Crown 261.9`; glow/title/dim/badge `1.000` |
| 1.00 | 1.041 | `RightCard 1.000 cg 0.999`; resto final |
| 1.05 | 1.090 | `rev=False`; **todo restaurado exacto** (= LOADED en pos/escala/rot/alpha y scores `100/40`); `int False` |
| 1.20 | 1.243 | sin cambios; `int False` |
| 1.30 | 1.344 | `int False`; click Continue → **ignorado** (`isIntBefore False navAfter False scene PvPResult`) |
| 1.32 | 1.376 | `int True isInt True` (**armado entre el 1.344 y el 1.376 medidos; nominal 1.40 desde `PlayReveal`**) |
| 1.42 / 1.50 / 1.60 | 1.467 / 1.551 / 1.649 | `int True`; estado restaurado |
| 1.64 | 1.687 | click Continue → `isIntBefore True handled True navAfter True` (splash) |
| END | +3.8 | `scene=BallPass`; `GOLD 2089 → 2089` (PvP no acredita); `PvPWinner/PvPScoreLeft/PvPScoreRight` consumidos (`''`) |

## PvP local derecha gana (`WinnerRight`, `PvPWinner=2`, scores 7/9)

`LOADED`: `splash=1.000`; `winL=False`; `Continue int False`; `LeftCard (-500,0) cg 0`,
`RightCard (500,0) cg 0`; `VsBurst (0,60) sc 1 rotZ 0 cg 0`; `TitleText (80,0) sc 1 cg 0 "WINNER"`;
`GlowRight (500,0) cg 0`; `CrownRight (500,262) cg 0`; `DimLeft (-500,0) cg 0`;
`BadgeRight (500,-286) sc 1 cg 0`; `master 0.000`; `scores 7/9`.
`REVEAL` detectado a `elFromLoad=2.306 s` / **92 frames** tras la carga.

| r prog. | el medido | Estado observado |
|---|---|---|
| 0.00 | 0.000 | `rev=True master 1.000`; cartas `∓816.4 cg 0.152`; `VsBurst sc 0.720 rotZ 348.0 cg 0`; `TitleText sc 1.350 cg 0`; `CrownRight (500,352.0) cg 0`; `BadgeRight sc 1.300 cg 0`; `scores 0/0` |
| 0.10 | 0.120 | cartas `∓612.2 cg 0.843`; scores `0/0` |
| 0.20 | 0.223 | cartas `∓536.0 cg 1.000`; scores `4/5` |
| 0.30 | 0.320 | cartas `∓506.0`; scores `6/7`; VS `0.720 rotZ 348 cg 0` |
| 0.45 | 0.474 | cartas `±500`; `VsBurst sc 1.079 cg 0.983 rotZ 358.3`; scores `7/9` |
| 0.60 | ~0.62 | `RightCard (winner) sc 1.029`; `LeftCard sc 0.989 cg 0.962`; `VsBurst 1.115 cg 1 rotZ 0`; `TitleText sc 1.036 cg 0.553`; `GlowRight 0.322`; `CrownRight (500,304.5) cg 0.553`; `DimLeft 0.148`; `BadgeRight sc 1.030 cg 0.688`; click Continue → **ignorado** (`isIntBefore False navAfter False`) |
| 0.75 | 0.780 | `RightCard 1.009`; `LeftCard 0.971 cg 0.904`; `Glow 0.884`; `Crown (500,254.7)`; `Dim 0.807`; `TitleText 1.000`; `Badge 1.000`; `VsBurst 1.000` |
| 0.90 | 0.953 | `RightCard 1.000`; `LeftCard 0.980 cg 0.935`; `Crown 261.9` |
| 1.00 | 1.046 | `LeftCard 1.000 cg 0.999` |
| 1.05 | 1.097 | `rev=False`; **todo restaurado exacto** (= LOADED; scores `7/9`); `int False` |
| 1.20 | 1.251 | `int False` |
| 1.30 | (click) | click Continue → **ignorado** (`isIntBefore False navAfter False scene PvPResult`) |
| 1.32 | 1.385 | `int True isInt True` (**armado entre el click de 1.30 y el 1.385; nominal 1.40**) |
| 1.42 / 1.50 / 1.60 | 1.472 / 1.558 / 1.650 | `int True`; restaurado |
| 1.64 | (click) | click Continue → `isIntBefore True handled True navAfter True` (splash) |
| END | +3.8 | `scene=BallPass`; `GOLD 2089 → 2089`; `PvPWinner/PvPScoreLeft/PvPScoreRight` consumidos (`''`) |

## Restauración exacta (estado final vs original)

En las 4 corridas el estado tras la secuencia (PvE muestras 0.95/1.10+; PvP r=1.05..1.60) coincide
con el original capturado antes del trigger / en `LOADED`:

| Nodo | Original | Final medido |
|---|---|---|
| PvE `Continue` / `Duplicate` | `(0,-568.5)` / `(0,-709.4)` (win); `(0,-550.9)` / `(0,-691.8)` (lose); sin CG | pos exacta, `sc 1.000`, `cg 1.000`, `isInt True` tras armado |
| PvE `WinImage` / `Image` | `(0,86.5) sc 1.000` / `(0,94.5) sc 1.000` | `sc 1.000`, `pos` exacta (punch vuelve a `x=0`); sin overshoot residual |
| PvE `TitlePlate` / `TitleText` | `(0,559.0)` sc 1 "VICTORY" / `(0,562.1)` sc 1 "DEFEAT"; headline local `(0,10)`/`(0,30)` sc 1 | pos/sc/alpha 1.000 exactos; textos intactos |
| PvE `Coins` / `Tokens` | `(0,-365.0)` / `(0,-336.3)` | pos exacta, `cg 1.000` |
| PvP cartas | `∓500,0` sc 1, alpha efectivo 1 | `∓500,0`, `sc 1.000`, `cg 1.000` (vencedora y perdedora) |
| PvP `VsBurst` | `(0,60)` sc 1 rotZ 0 | `sc 1.000`, `rotZ 0.0`, `cg 1.000` |
| PvP `TitleText` | `(80,0)` sc 1 | `sc 1.000`, `cg 1.000`, texto "WINNER" |
| PvP `Glow` / `Crown` / `Dim` / `Badge` | `(±500,0)` / `(±500,262)` / `(∓500,0)` / `(±500,-286)` sc 1 | pos exacta (corona vuelve a `y=262.0`), `sc 1.000`, `cg 1.000` |
| PvP scores | `"100"/"40"` / `"7"/"9"` | texto final restaurado exacto (count-up reemplazado en `Finish`) |
| `_winnerGroup` maestro | alpha 0 en `Awake` | alpha 1.000 desde el inicio del reveal; `Finish` lo fuerza a 1 |

## Índice de capturas (`captures/`, 900x1900)

| Archivo | Momento | Qué se ve |
|---|---|---|
| `01_pve_win_0.35.png` | trigger +0.35 s | placa VICTORY cayendo con medallón en pop temprano; sin tokens ni botones aún |
| `02_pve_win_0.70.png` | +0.70 s | headline estampado, tokens subiendo, botones apareciendo con fade/offset |
| `03_pve_win_1.20.png` | +1.20 s | panel final armado (opaco, Continue/Duplicate visibles y activos) |
| `04_pve_lose_0.40.png` | +0.40 s | placa DEFEAT bajando, medallón en settle OutCubic, tokens/botones ausentes |
| `05_pve_lose_0.80.png` | +0.80 s | punch del medallón en curso, tokens y botones apareciendo |
| `06_pve_lose_1.25.png` | +1.25 s | panel final armado |
| `07_pvp_left_r0.20.png` | reveal +0.20 s | cartas entrando desde los costados con scores contando (51/20), sin VS todavía |
| `08_pvp_left_r0.85.png` | reveal +0.85 s | beat izquierdo: glow/corona/badge/headline, carta derecha atenuada, VS visible |
| `09_pvp_left_r1.52.png` | reveal +1.52 s | estado final armado izquierdo (Continue activo) |
| `10_pvp_right_r0.20.png` | reveal +0.20 s | cartas entrando con scores 4/5 |
| `11_pvp_right_r0.85.png` | reveal +0.85 s | beat derecho: glow/corona/badge derechos, izquierda atenuada |
| `12_pvp_right_r1.52.png` | reveal +1.52 s | estado final armado derecho |

## Notas de medición y límites honestos

- **Reloj**: bajo `Time.captureFramerate=60`, `Time.deltaTime` queda fijo en 1/60 por frame; el
  `Time.unscaledDeltaTime` real fue ~16.5 ms estable (dt≈udt≈1/60, como asumía el método), pero el
  primer frame tras `LoadScene("PvPResult")` absorbió ~0.78 s reales (probe `LOADPROBE`: `fr=0→1`
  con `el=0.778`), y el frame de cada llamada MCP absorbe el stall de compilación (~1.7 s). Por eso
  el `el` unscaled de `REVEAL` es ~2.3 s (92 frames = 1.5 s scaled de splash + 1 frame) y el armado
  unscaled queda ~3.8 s tras la carga, mientras que en frames/tiempo de juego la timeline es la
  nominal: 1.5 s splash (90 frames) + 1.05 s reveal + 0.35 s guarda = **2.90 s desde `Start`**
  (2.30 s medidos desde carga a `PlayReveal` = 92 frames ≈ 1.53 s; armado 1.376–1.385 s unscaled
  tras la detección ≈ 1.40 s nominal).
- **Timing PvP**: la ventana de armado medida (int False → True) estuvo en 1.344 → 1.376 (izq) y
  ~1.30 → 1.385 (der) relativo a la detección de `PlayReveal` (≤1 frame después), compatible con
  `RevealSeconds + ContinueGuardSeconds = 1.40 s`; el jitter es de frame (~±0.02 s).
- **PvE**: armado victoria entre `el 1.034` (False) y `1.151` (True) (nominal 1.05); derrota entre
  `1.098` (False) y `1.210` (True) (nominal 1.10). Las demoras `el` de sample incluyen el frame de
  callback (~±0.03 s); los clicks de 0.35/0.95 (win) y 0.40/1.00 (lose) fueron ignorados.
- **PvP primera corrida (descartada)**: en el primer intento el partido PvP real resolvió por su
  cuenta (auto-placement + reglas) antes de que el harness disparara `ResolveGameOver`, produciendo
  dos `LoadScene("PvPResult")` (el segundo sin flags → 0/0). Se corrigió el harness (captura de
  reloj y trigger dentro de 1.7 s desde la detección de `Game`); la corrida limpia de izquierda
  (arriba) reemplazó a la descartada. No es un defecto del código de la cinemática: `ResolveGameOver`
  no valida `_isGameOver` (pre-existente) y sólo es alcanzable una vez por partida en flujo real.
- **No cubierto en Play**: test automatizado de timing; click físico (se usó `ExecuteEvents`, mismo
  `IsInteractable` que un tap); audio (`music_win/lose`, `SfxMatchEnd`, `SfxCoinGain`) no audible;
  `Screen.orientation` no-op en Editor Windows; nodos faltantes/renombrados y re-llamada de
  `ShowResultPanel` (fallbacks `Finish` idempotente, omisión de targets null y `Kill(false)`)
  verificados por código, no por una corrida dedicada; dispositivo real 60 fps pendiente.
- **Consola**: sin errores ni warnings de `GameManager`/`PvPResultScreen` (ni del mensaje
  `result reveal failed`). Sólo ruido pre-existente del prelude/BallPass (`IRewardFactoryService`
  not found, `ICommandQueue` not found al cargar BallPass directo, `MissingReferenceException` de
  bots al cambiar de escena, `[HumanP2Player] P2 has no concrete BallZone`); "Game Over!" es el
  `Debug.Log` normal de `ResolveGameOver`.
- **Cierre**: Play detenido; Editor en edit mode, `Game.unity` activo `dirty=False`,
  `Time.captureFramerate=0`, `Time.timeScale=1`, sin cambios en `Assets/` por el smoke; escenas y
  contratos con sha256 idéntico al inicio. `GOLD` de `PlayerPrefs` cambió por las corridas PvE
  (2029→2066→2089), igual que en el smoke previo; PvP no lo tocó (2089→2089).
- **Alcance**: sólo se tocaron `GameManager.cs` y `PvPResultScreen.cs` (+ esta evidencia). Sin
  archivos nuevos de script, sin `.meta`, sin escenas/contratos/baselines/kit/waves.
