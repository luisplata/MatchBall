# v49-verify — Lobby en Unity (capturas reales verticales, kit v1.4)

- Cambio SDD: `lobby-pve` (pantalla `lobby`, escena `Assets/Scenes/Lobby.unity`). Corrige el
  layout horizontal del change `lobby` (v42/v43/v44-verify): Lobby es PvE-only y se compone en
  **VERTICAL** segun `Docs/art/evidence/concepts/v13/lobby.jpg` (referencia contractual,
  `reference.wave = "v13"`). Contrato: `Docs/art/screens/lobby.md`. README con metodo, probes,
  negativos, limitaciones y regresiones: `Docs/art/verify/lobby/README.md`.
- Capturas edit-mode (`UiScreenCapture`, 0 cambios de C#, kit v1.4 sin cambios): 2 estados
  (`lobby_profile`, `lobby_countdown`) x 3 tamanos (900x1900, 900x1600, 900x1950) = 6 baselines
  en `Docs/art/verify/lobby/capture/`; frescas byte-identicas (diff 0.00%, 16/16 probes por
  tamano, 27/27 entradas). Capturas de Play (evidencia no gated,
  `Docs/art/verify/lobby/play-smoke/`, 900x1900): `01_profile.png`, `02_selector.png`,
  `03_selector_fill.png` (selector Portrait 2x2 con fill creciendo; auto-avance a Game).
- Copias JPG de esta wave (520 px de ancho, calidad 86):

| Archivo v49-verify | Origen | px | sha256 |
|---|---|---|---|
| `lobby_profile_900x1900.jpg` | baseline `lobby_profile_900x1900.png` (sha `12c49a8e...`) | 520x1098 | `0fc4caac07e8e1bbfbd7ad7c4db41d28f7e65b3fb9b1e38f5e4f3760c1c52321` |
| `lobby_profile_900x1600.jpg` | baseline `lobby_profile_900x1600.png` (sha `e1b5da75...`) | 520x924 | `bc9f3374f299e9527404085b4d8b8425912782862f5eb2fb4c49a0cc6048c6ff` |
| `lobby_profile_900x1950.jpg` | baseline `lobby_profile_900x1950.png` (sha `a47774a0...`) | 520x1127 | `4c2000edb2396e6e2fb57cb83cd06f743058b57ebf3eab8efe199f46a8e5bc55` |
| `lobby_countdown_900x1900.jpg` | baseline `lobby_countdown_900x1900.png` (sha `c573bb88...`) | 520x1098 | `aae32b025935dfd6eb08c68366a78faca5b890b26e728f8db9dea160dd5b60fe` |
| `lobby_countdown_900x1600.jpg` | baseline `lobby_countdown_900x1600.png` (sha `2cc3df70...`) | 520x924 | `081ab279b433f94c4923029dc4bd22c2b773a13669081e005c758a538b1458b5` |
| `lobby_countdown_900x1950.jpg` | baseline `lobby_countdown_900x1950.png` (sha `8b684181...`) | 520x1127 | `a93ff04a74a663d0cac5653dc8941f83faaba7b42b037e28ebe2afbfdc42b141` |
| `lobby_play_profile.jpg` | `play-smoke/01_profile.png` (sha `8d05c25f...`) | 520x1098 | `fff94ca822c9720ef8266baa1ba93e3512f9cfd6f3aebf6a5ecbb3c0dbbd2024` |
| `lobby_play_selector.jpg` | `play-smoke/02_selector.png` (sha `b39bc5ab...`) | 520x1098 | `b5e401bcf7fbabf6f5eb1322e31af16dd85902e4046af5231d7a698a06557d2e` |
| `lobby_play_selector_fill.jpg` | `play-smoke/03_selector_fill.png` (sha `07bc2891...`) | 520x1098 | `1c55617ed46160ab0bd8217cdaa365549d742e63ee509e50022dc7613bc6eda0` |

- Smoke Play: Editor en Play via prelude dev (`Tools/MatchBall/Dev/Play From Prelude` ->
  `DevGame`) -> `Time.timeScale=0.25` + `SceneManager.LoadScene("Lobby")` en t=19.85. Perfil:
  `ShowProfile` alpha 1.00, selector alpha 0.00, slider 0.650 authored; captura
  `01_profile.png` (t=42.02, congelado). Selector: `ShowProfile` alpha 0.00, selector alpha
  1.00, Page 900x1900, H1 "Elegí tus power-ups" 46pt en (80,710), 4 tiles 240x330 en bloque
  2x2 (Content 620x690; x3/x3/x3/x2), Confirm/Cancel inactivos; `02_selector.png` en slider
  0.588 (t=74.87), `03_selector_fill.png` en slider 0.750 fill 419.9u (t=101.94) con
  `timeScale=0`; reanudado `timeScale=1` en t=117.50 y escena `Game` activa en t=123.28
  (auto-avance intacto). Consola: 1 x `Exception: Service Commander.ICommandQueue not found`
  (ruido conocido del prelude dev al cargar escenas directo; ajeno al change, 0 C#). Salida:
  edit mode, `timeScale=1`, `Lobby.unity` abierta limpia (`dirty=False`), `git status` de
  `Assets/` sin cambios. La latencia entre llamadas MCP (~5 s) dejo los valores reales 0.588 /
  0.750 (nominal 0.115 / 0.809); se registra lo medido.
- Limitaciones declaradas: interior del selector Portrait no capturable en edit-mode (alpha 0
  + tiles runtime; cubierto por invariantes/prefab + smoke); slider 0.65 authored en fase
  perfiles (W1); ready pill decorativa; sin stats; panel bone en cards (desviacion declarada);
  0 C# (sin lock de orientacion); backdrop recortado lateralmente en 900x1900/900x1950;
  `PowerUpsSelectorPanelPortrait.prefab` sin contrato de prefab propio; horizontal
  `PowerUpsSelectorPanel.prefab`/`PvPPowerUps.unity` intactos (0 diff).
- No ejercitado (honesto): ruta Login -> MainMenu -> Play -> Matching -> Lobby (backend de
  login; se entro por prelude dev + load directo); click en tiles/sfx; interstitial real de
  ads; orientacion fisica de dispositivo; boton Listo (no existe).
- Pagina de revision: <https://luisplata.github.io/MatchBall/v49-verify/index.html>.
  Produccion: <https://luisplata.github.io/MatchBall/v48/index.html>. Waves previas del
  change `lobby` (historia): v42, v43, v44-verify.
