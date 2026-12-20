# v52-verify — Resultado PvP en Unity (capturas reales horizontales, kit v1.4)

- Cambio SDD: `pvp-result` (pantalla nueva `pvpresult`, escena nueva
  `Assets/Scenes/PvPResult.unity`, buildIndex 7; contrato `Docs/art/screens/pvpresult.md`).
  README con metodo, probes, negativos, limitaciones y regresiones:
  `Docs/art/verify/pvpresult/README.md`.
- Capturas edit-mode (`UiScreenCapture`, kit v1.4 sin cambios): **2 estados**
  (`pvpresult_left_wins`, `pvpresult_right_wins`) x **3 tamanos** horizontales (`1900x900`,
  `1600x900`, `1950x900`) = **6 baselines** en `Docs/art/verify/pvpresult/capture/`; frescas
  **byte-identicas** (diff 0.00%, 28/28 probes = 42/42 entradas por tamano).
- Capturas de Play (evidencia no gated, `Docs/art/verify/pvpresult/play-smoke/`, 900x1900
  Game view del Editor; el Editor NO rota el dispositivo: `Screen.orientation` es no-op en
  Editor, el LetterBoxer encaja el canvas 19:9 como banda horizontal centrada): 5 PNG.
- Copias JPG de esta wave (520 px de ancho, calidad 86):

| Archivo v52-verify | Origen | px | sha256 |
|---|---|---|---|
| `pvpresult_left_wins_1900x900.jpg` | baseline `pvpresult_left_wins_1900x900.png` | 520x246 | `205bdf07623958b5ec62ea3ae1757c8463de5f2c4e138651e51a50b13889360c` |
| `pvpresult_left_wins_1600x900.jpg` | baseline `pvpresult_left_wins_1600x900.png` | 520x292 | `0de461ce3e708640ba072a69374c1a4420205736a50b014daff74e23428f3fb1` |
| `pvpresult_left_wins_1950x900.jpg` | baseline `pvpresult_left_wins_1950x900.png` | 520x240 | `f8eadecc28e4210e96c70836ee4dc36ef1f7ebad70230ede12222a97871b86c2` |
| `pvpresult_right_wins_1900x900.jpg` | baseline `pvpresult_right_wins_1900x900.png` | 520x246 | `8b75ffc5eb464f578b21242dfe28fdcd6d17bbcb527d53dc59aa0d70e295c803` |
| `pvpresult_right_wins_1600x900.jpg` | baseline `pvpresult_right_wins_1600x900.png` | 520x292 | `4200d997377a3650032ef300252867614d098d5f6ab63ccf7a2551bc54e0fada` |
| `pvpresult_right_wins_1950x900.jpg` | baseline `pvpresult_right_wins_1950x900.png` | 520x240 | `6262cb719b1e60ebeeecd90d157d208c7b3a581460fd85b350d6bfb761d9bf5c` |
| `pvpresult_play_left_wins.jpg` | play-smoke `01_left_wins.png` | 520x1098 | `6f206d64b190cf4c7246c8abee4510cdf8e1a85604b04b89fbd0c6cc958aa7c5` |
| `pvpresult_play_right_wins.jpg` | play-smoke `02_right_wins.png` | 520x1098 | `3decb0cea756c400250b56b7921caeccd152d7feef03df12597a3d08d979f776` |
| `pvpresult_play_after_continue_ballpass.jpg` | play-smoke `03_after_continue_ballpass.png` | 520x1098 | `4bbf2b7a868454859ab1379293c546db4e6bf8e7284709b36cc3f8365525b0f1` |
| `pvpresult_play_default_left.jpg` | play-smoke `04_default_left.png` | 520x1098 | `1a41f9ecfb2082e1514193eb7723d423152f7e3c75083c9d8e9061e4dcd14751` |
| `pvpresult_play_p2_via_gamemanager.jpg` | play-smoke `05_p2_via_gamemanager.png` | 520x1098 | `e5e21d50e8a59863c239ee56941fc11f80fd7caad6888ad99bd42f7c56088d94` |

- Smoke Play: flujo real `ResolveGameOver` P1 gana (PvPWinner="1", scores 100/40, paneles
  Win/GameOver inactivos, splash -> PvPResult, WinnerLeft activo, `Player` fallback / `Player 2`,
  scores 100/40, claves limpias), `Continue` (doble toque ignorado por `_isNavigating`,
  splash -> BallPass activo, sin monedas/XP), `PvPWinner="2"` directo (WinnerRight activo,
  scores 13/27, claves limpias), sin flags (izquierda por defecto, scores 0/0) y P2 gana via
  GameManager (PvPWinner="2", scores 7/9, `music_lose` pedida, WinnerRight activo). Ademas
  `PvPPowerUpsScreen` en Play: `Start` corre y `GoTo("MainMenu")` (Cancel) navega via splash a
  MainMenu con guard `_isNavigating`. Limitacion: `Screen.orientation` en Editor siempre lee
  Portrait (setter no-op; verificado antes/despues de asignar LandscapeLeft) -> lock landscape
  y restauracion Portrait quedan para verificacion manual en dispositivo.
- Pagina de revision: <https://luisplata.github.io/MatchBall/v52-verify/index.html>.
  Produccion: <https://luisplata.github.io/MatchBall/v51/index.html>. Concepto:
  <https://luisplata.github.io/MatchBall/v50/index.html>.
