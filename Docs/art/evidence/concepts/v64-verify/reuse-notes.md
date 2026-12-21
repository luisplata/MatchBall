# v64-verify — Resultados en Unity: capturas reales (victory, defeat, pvpresult)

- Cambio SDD: `resultados` (pantallas `victory`/`defeat` en `Assets/Scenes/Game.unity` y
  `pvpresult` en `Assets/Scenes/PvPResult.unity`). Fecha: 2026-12-21. Rama `main`.
  Wave **v64-verify** (verificacion; produccion = **v63**; el tope al iniciar el apply era
  `v62-verify`, asi que P = v63 y P+1 = v64-verify).
- Contenido: **12 JPG** (520 px de ancho, calidad 86) de las 12 baselines reales nuevas
  (`victory` 3, `defeat` 3, `pvpresult` 6) + **9 JPG** del smoke Play
  (`Docs/art/verify/resultados/play-smoke/`) + `index.html` + este `reuse-notes.md`.
- Capturas: `UiScreenCapture` v1.4 sin cambios, `Capture("<screen>", true, null)` el 2026-12-21
  sobre las escenas limpias; `Capture("<screen>", false, null)` de la misma sesion quedo
  **byte-identica** a las 12 baselines.
- Gates en el arbol real: `check_screen.py --screen victory|defeat|pvpresult --captures` ->
  **PASS** (3/3, 3/3, 6/6; 15 / 15 / 34 probes (50 entradas)); estatico y `--no-wiring` PASS.
  Las otras 14 pantallas: `--captures` PASS y **72/72** PNG frescos byte-identicos a sus
  baselines. `selftest_screen_kit.py` 43/43; `selftest_art_gates.py` FAIL (25 casos, 4
  hallazgos) = baseline; `audit_art_manifest.py` VIOLACIONES 4 / 2 reglas, ORPHAN 25, PX 6/6 =
  baseline; `check_placeholder_wiring.py --plan` y `--require-captures` PASS;
  `check_placeholders.py` 33 GENERATED / 3 bloqueadas / 2 hallazgos = baseline;
  `check_capture_diff.py --verify-manifest` PASS. Negativos en `Temp/neg-resultados/`
  (m_text WIN, fontSize 48, fontSizeBase 48, rgba, font GUID, padre del badge, doc borrado,
  legacy GUID, probes movidos, estado espejo) -> todos fallan nombrando fileID/probe; sandbox
  restaurado -> PASS.
- Revision visual de las 12 baselines: "VICTORY" 60 pt ink sobre el slab naranja, "DEFEAT" 56 pt
  blanco sobre el slab magenta y "WINNER" 64 pt bone-light en la placa PvP, todos con la brand
  font `MatchBallance Display SDF` renderizada en TMP (sin tofu; no hizo falta el fallback
  LiberationSans); sin restos de la barra bone; badges "WINNER" 40 pt ink solo sobre la tarjeta
  ganadora (`left_wins` -> izquierda; `right_wins` -> derecha); el lado perdedor queda velado /
  con ground; sin recortes ni solapes nuevos; `Continue`/labels/medallones intactos.
- Contraste medido en baselines: VICTORY ink `#1A0E10` sobre `#F17B10` 6.79:1; DEFEAT blanco
  sobre magenta central `#D7174F` 5.1:1 (bordes `#B81545` 6.2:1); WINNER bone-light sobre plum
  `#32202F` 12.8:1; badge ink sobre la banda del aura ~3.0-3.2:1 medio (umbral AA texto grande
  3:1; 40 pt bold), ~5.4:1 en el cuarto claro y ~9:1 en el 20% mas claro, franja superior del
  glifo sobre la zona oscura de la banda (p25 ~1.4:1) — se mantiene ink segun design R4 y se
  documenta.
- Smoke Play (detalle y mediciones en `Docs/art/verify/resultados/play-smoke/smoke-log.md`,
  `Time.captureFramerate=60` para frames deterministas via Unity MCP):
  PvE victoria: `WinPanel` activo con alpha 0 / botones bloqueados en t=0; alpha 0.606 a 0.10 s;
  1.000 a 0.32 s; clicks Continue a 0.32 s y 0.73 s ignorados; armado a 0.82 s (guarda 0.75 s);
  Duplicate desactiva el boton a 1.35 s; Continue a 1.35 s -> BallPass a ~2.9 s con GOLD
  +37 (=37 monedas x1). PvE derrota: `GameOverPanel` alpha 0.604 a 0.13 s, 1.000 a 0.35 s;
  clicks a 0.35 s ignorados; guarda vencida a 0.752 s; Duplicate -> boton off y `_multiplier=2`
  del rewarded mock; Continue -> BallPass, GOLD +46 (23 x2). PvP izquierda gana: PvPResult
  cargado ~1.55-2.07 s desde ResolveGameOver con `WinnerLeft` + `BadgeLeft` activos,
  `WinnerRight`/`BadgeRight` inactivos, alpha 0 y Continue no interactable; click a r=2.33
  ignorado; fade 0.107/0.549/0.846 a r=3.64/3.75/3.85; alpha 1.000 y click a r=4.11 ignorado
  (guarda); armado a r=4.75-4.77 (<=2.7 s desde la carga, objetivo ~2.2 s = 1.5 splash + 0.35
  fade + 0.35 guarda); click -> BallPass; GOLD sin cambio. PvP derecha gana: `WinnerRight` +
  `BadgeRight` activos, `WinnerLeft`/`BadgeLeft` inactivos; mismo timeline (fade 0.071/0.538/
  0.842 a r=3.65/3.75/3.85; bloqueado a 4.10; armado 4.75; BallPass; GOLD sin cambio).
  Consola: sin errores de `GameManager`/`PvPResultScreen`; solo ruido conocido del prelude
  (`IRewardFactoryService not found`, `ICommandQueue not found` al cargar BallPass directo).
- No cubierto: test automatizado de timing (solo smoke manual con captureFramerate); toque
  fisico (se envio PointerEventData por ExecuteEvents, mismo `IsInteractable`); audio audible;
  empates/draw (no existe estado).

## Archivos de la wave (px y sha256)

| Archivo | Origen | px | sha256 |
|---|---|---|---|
| `victory_900x1900.jpg` | `Docs/art/verify/victory/capture/victory_900x1900.png` | 520x1098 | `700ec0cf550ac0492374eb7b2bb2affdacd5724c20b5b8ded4a07dcaf9fbd598` |
| `victory_900x1600.jpg` | `.../victory_900x1600.png` | 520x924 | `92a8d189ef9d3cb30fb3715cfb1089edf23441d5ef81fb04174a98d64c07f6dc` |
| `victory_900x1950.jpg` | `.../victory_900x1950.png` | 520x1127 | `54e165371c0a1ed3dbcc1066c053f9b644ec886b1097c2e5caae51fa5240ceb3` |
| `defeat_900x1900.jpg` | `Docs/art/verify/defeat/capture/defeat_900x1900.png` | 520x1098 | `2b5a783b60092f520e456df350bef80c1ce276017462f7e0e60c8176340fbcf4` |
| `defeat_900x1600.jpg` | `.../defeat_900x1600.png` | 520x924 | `a8023d0b1cebadc1ddffa01f9433da5eac7b63f1fc160136ddeca8f84a2d9243` |
| `defeat_900x1950.jpg` | `.../defeat_900x1950.png` | 520x1127 | `1d81d7a64f201135533976ad757b1cc7711ec741b3dd8336579c29c4ed679c66` |
| `pvpresult_left_wins_1900x900.jpg` | `Docs/art/verify/pvpresult/capture/pvpresult_left_wins_1900x900.png` | 520x246 | `0adfaf59f49dc5498dd49d0f99d8ece11c00bea4eb568ae41c47c7eecba73231` |
| `pvpresult_left_wins_1600x900.jpg` | `.../pvpresult_left_wins_1600x900.png` | 520x292 | `f45e95a598605cfb97b959ccd3754cd447d7aa71230ac162225d5b0cc7855295` |
| `pvpresult_left_wins_1950x900.jpg` | `.../pvpresult_left_wins_1950x900.png` | 520x240 | `afa3b985a592e086bab90aee00979f9e4a4ff5bb95a1c50aac0a8616ff0ab980` |
| `pvpresult_right_wins_1900x900.jpg` | `.../pvpresult_right_wins_1900x900.png` | 520x246 | `8f2af4e3771890e0430380a92657718c183f848687116680b8dd44901251c3b6` |
| `pvpresult_right_wins_1600x900.jpg` | `.../pvpresult_right_wins_1600x900.png` | 520x292 | `048952665d2ad19fb50cfe9e6bf622809c3c31beaca9fa3aacc874cf940aeaa3` |
| `pvpresult_right_wins_1950x900.jpg` | `.../pvpresult_right_wins_1950x900.png` | 520x240 | `cc533789704433f42b2c65834978e3cb81e0cebe5cfffadf47470799ccb1ea0a` |
| `01_pve_win_fade_0.10s.jpg` | `Docs/art/verify/resultados/play-smoke/01_pve_win_fade_0.10s.png` | 520x1098 | `5ede559a8920086209c656725efaf52557870323a9da2f0bdf9d85f71811a57b` |
| `02_pve_win_full_1.00s.jpg` | `.../02_pve_win_full_1.00s.png` | 520x1098 | `cfc169cf66bd2de642304d7e7c53cf4a8c6f94d08dfa79c652136652a04c479a` |
| `03_pve_lose_fade_0.13s.jpg` | `.../03_pve_lose_fade_0.13s.png` | 520x1098 | `dac226891da28d5b38c5af8e6648481b278b85403adcfe3409a7f64dfc218492` |
| `04_pve_lose_full_1.00s.jpg` | `.../04_pve_lose_full_1.00s.png` | 520x1098 | `aeeebee1f6ae389060a06f8990f9ce4d3ad65618c8c7bd9e795caffb3723f3d2` |
| `05_pvp_left_splash_1.0s.jpg` | `.../05_pvp_left_splash_1.0s.png` | 520x1098 | `60cdee7835b4a8343fa86ba7772fb71739dae252d52f3dd7313fb1e76f873a2f` |
| `06_pvp_left_reveal_3.73s.jpg` | `.../06_pvp_left_reveal_3.73s.png` | 520x1098 | `cc160a1ca71892655918f794818c6e35c8eb63e17b41eeb9b37b201782a9f5e5` |
| `07_pvp_left_complete_4.77s.jpg` | `.../07_pvp_left_complete_4.77s.png` | 520x1098 | `6847b42864a054c2e3aa7bda0752523d870fe85333c12f0fd517dd894c4987d2` |
| `08_pvp_right_reveal_3.74s.jpg` | `.../08_pvp_right_reveal_3.74s.png` | 520x1098 | `a8e0c9496cac5a7c00336342c73392c6ec9035d43df7f5bea64c05ca7f192dc5` |
| `09_pvp_right_complete_4.80s.jpg` | `.../09_pvp_right_complete_4.80s.png` | 520x1098 | `9c225ed2358ad8bba5ec4a1326b20c6f109a4438a08410d79d341fc2bd21d74a` |

Nota: los sha del smoke (08) se copian de la generacion; el valor exacto por archivo se puede
re-verificar con `sha256sum Docs/art/evidence/concepts/v64-verify/*.jpg`.
