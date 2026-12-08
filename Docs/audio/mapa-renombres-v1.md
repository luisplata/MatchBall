# Mapa de renombres de audio v1 — invertible

**Cambio**: audio para el juego · **Slice que lo aplica**: S2b (tarea 5.6–5.11) · **Slice que lo documenta**: S1b (tarea 2.8)
**Estado**: **NO aplicado**. En S1b el juego sigue sonando con los nombres viejos; ningún string cambió.
**Fuente de verdad**: design D5. Cada fila cita `archivo:línea` medida con `grep -n` sobre `main` el 2026-12-08.
**Contrato de IDs**: `Assets/Scripts/Infra/UnityAudio/AudioCatalog.cs` (32 IDs). Un nombre nuevo que no esté ahí es un bug.

## Reglas de aplicación

1. **Swap atómico (D5)**: (1) entran los clips nuevos al prefab junto a los viejos, (2) G2 en warn confirma catálogo,
   (3) **un solo commit** con literales + strings serializados, (4) se quitan los clips viejos del prefab y se borran
   sus assets, (5) G2 en fail queda verde. Nunca borrar un clip antes del paso 3.
2. **`pop` es bifronte**: en botones de UI → `sfx_ui_tap`; en `Balance/Rules` → `sfx_match_pop`. Nunca al revés.
3. **`pop2` de botones back/close** (cerrar panel de configuración, ayuda) → `sfx_ui_back`; el resto → `sfx_ui_tap`.
4. **`StoreElement.prefab:306`** (`Tick`) no se renombra: su `SfxControllerClickDown` **se borra** (doble disparo con el
   `Click` del mismo GameObject, `:293`).
5. `sfx_ball_bounce` se reproduce con variante aleatoria `_01.._03`; el call site escribe el ID base.

## 1. Música (3 sitios)

| Archivo:línea | Viejo | Nuevo | Notas |
|---|---|---|---|
| `Assets/Scripts/Spaguetti/Login/Login.cs:24` | `Mystery` | `music_menu` | `PlayMusic` |
| `Assets/Scripts/Spaguetti/Menu/MainMenuRules.cs:37` | `Mystery` | `music_menu` | `PlayMusic` |
| `Assets/Scenes/Game.unity:19670` | `Happy` | `music_game` | campo `GameManager.music` (string serializado) |

Además, `GameManager.cs:265` y `:271` dejan de ser SFX y pasan a `PlayMusic`:

| Archivo:línea | Viejo | Nuevo | Notas |
|---|---|---|---|
| `Assets/Scripts/Spaguetti/Game/GameManager.cs:265` | `PlaySfx("Win")` | `PlayMusic("music_win")` | cambia el método, no sólo el string |
| `Assets/Scripts/Spaguetti/Game/GameManager.cs:271` | `PlaySfx("Lose")` | `PlayMusic("music_lose")` | idem |

## 2. SFX desde código (19 literales medidos)

| Archivo:línea | Viejo | Nuevo |
|---|---|---|
| `AI/MachinePlayer.cs:44` | `FeedPowerUp` | `sfx_powerup_spawn` |
| `Balance/Balance.cs:110` | `PowerUpRay` | `sfx_powerup_use` |
| `Balance/Path.cs:45` | `CollisionBalls` | `sfx_ball_bounce` |
| `Balance/Rules/HimselfRule.cs:25` | `pop` | `sfx_match_pop` |
| `Balance/Rules/HimselfRule.cs:40` | `pop` | `sfx_match_pop` |
| `Balance/Rules/HorizontalPairRule.cs:25` | `pop` | `sfx_match_pop` |
| `Balance/Rules/LOrNRule.cs:142` | `pop` | `sfx_match_pop` |
| `Balance/Rules/VerticalPairRule.cs:30` | `pop` | `sfx_match_pop` |
| `BallZone/BallZone.cs:37` | `Feed3Balls` | `sfx_match_start` |
| `BallZone/BallZone.cs:124` | `FeedOneBall` | `sfx_ball_drop` |
| `Commander/Commands/AddPowerUpJokerInQueue.cs:31` | `PowerUpJoker` | `sfx_ball_joker` |
| `Commander/Commands/ShowMessageInScreenCommand.cs:18` | `PowerUpIce` | `sfx_ball_freeze` |
| `Game/GameManager.cs:265` | `Win` | `music_win` (ver §1) |
| `Game/GameManager.cs:271` | `Lose` | `music_lose` (ver §1) |
| `Login/Login.cs:24` | `Mystery` | `music_menu` (ver §1) |
| `Menu/MainMenuRules.cs:37` | `Mystery` | `music_menu` (ver §1) |
| `Player/HumanP2Player.cs:220` | `FeedPowerUp` | `sfx_powerup_spawn` |
| `Player/Player.cs:173` | `FeedPowerUp` | `sfx_powerup_spawn` |
| `Services/Messages/MessageService.cs:91` | `notification_up` | `sfx_panel_open` |

Prefijo `Assets/Scripts/Spaguetti/` omitido en la primera columna.

**Los 3 call sites de `FeedPowerUp` son *spawn*, no *select***: viven en `OnGetPoints()` justo antes de
`ballZone.CreatePowerUp()`. Por eso van a `sfx_powerup_spawn` y no a `sfx_powerup_select`.

## 3. Strings serializados (39 `sfxName` medidos)

### `Assets/Scenes/MainMenu.unity` — 31 sitios

| Líneas | Viejo | Nuevo |
|---|---|---|
| 871, 1247, 2047, 2182, 2392, 2501, 2653, 3705, 5152, 9910, 10631, 11111 | `pop` | `sfx_ui_tap` |
| 680, 1021, 3063, 4076, 5446, 7066, 8162, 11366, 12159, 12542, 12732, 17871, 18309, 19507, 19767, 20330, 20954 | `pop2` | `sfx_ui_tap` (back/close → `sfx_ui_back`) |
| 5018, 13716 | `Tick` | `sfx_ui_tap` |

### `Assets/Scenes/Login.unity` — 2 sitios

| Líneas | Viejo | Nuevo |
|---|---|---|
| 1226 | `pop` | `sfx_ui_tap` |
| 1418 | `pop2` | `sfx_ui_tap` |

### `Assets/Scenes/BallPass.unity` — 2 sitios

| Líneas | Viejo | Nuevo |
|---|---|---|
| 1449 | `pop2` | `sfx_ui_tap` |
| 1688 | `Tick` | `sfx_ui_tap` |

### `Assets/Prefabs/Store/StoreElement.prefab` — 2 sitios

| Línea | Viejo | Nuevo |
|---|---|---|
| 293 | `pop2` | `sfx_ui_tap` |
| 306 | `Tick` | **borrar el componente** `SfxControllerClickDown` (no renombrar) |

### `Assets/Prefabs/PowerUp/PowerUpsSelectorPanel.prefab` — 2 sitios

| Líneas | Viejo | Nuevo |
|---|---|---|
| 1318, 1590 | `pop2` | `sfx_ui_tap` |

## 4. Inversa (para revertir el swap)

| Nuevo | Viejos que lo alimentan |
|---|---|
| `music_menu` | `Mystery` (`Login.cs:24`, `MainMenuRules.cs:37`) |
| `music_game` | `Happy` (`Game.unity:19670`) |
| `music_win` | `Win` (`GameManager.cs:265`) |
| `music_lose` | `Lose` (`GameManager.cs:271`) |
| `sfx_match_pop` | `pop` en `Balance/Rules/*` (5 sitios) |
| `sfx_ui_tap` | `pop`/`pop2`/`Tick` serializados (38 sitios) |
| `sfx_ui_back` | subconjunto de `pop2` de back/close (se decide en S2b por botón) |
| `sfx_ball_bounce` | `CollisionBalls` (`Path.cs:45`) |
| `sfx_ball_drop` | `FeedOneBall` (`BallZone.cs:124`) |
| `sfx_match_start` | `Feed3Balls` (`BallZone.cs:37`) |
| `sfx_ball_joker` | `PowerUpJoker` (`AddPowerUpJokerInQueue.cs:31`) |
| `sfx_ball_freeze` | `PowerUpIce` (`ShowMessageInScreenCommand.cs:18`) |
| `sfx_powerup_spawn` | `FeedPowerUp` (`Player.cs:173`, `HumanP2Player.cs:220`, `MachinePlayer.cs:44`) |
| `sfx_powerup_use` | `PowerUpRay` (`Balance.cs:110`) |
| `sfx_panel_open` | `notification_up` (`MessageService.cs:91`) |

## 5. Diferencias con el conteo de design

- Design D5 dice "21 literales"; medí **19** líneas con literal en `Assets/Scripts` (más las 4 llamadas indirectas de
  fachada: `MusicController.cs:31/36` y `SfxController.cs:13`, que pasan una variable y no un string).
- El total de sitios a tocar en el paso 3 del swap es **19 literales + 39 serializados + 1 música = 59**.
- Los otros clips asignados en `Music.prefab` (`SamplePowerUpSFX`, `StartGame`, `Electronic sparkle`, `pizzicato *`)
  no tienen call site: se quitan en el paso 4 (5.11), no se renombran.
