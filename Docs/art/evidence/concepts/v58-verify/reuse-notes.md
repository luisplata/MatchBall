# v58-verify — MatchIntro: capturas reales en Unity (Screen Kit v1.4)

- Cambio SDD: `matchintro` (pantalla `matchintro`, `art_dir "MatchIntro"`, escena
  `Assets/Scenes/Game.unity`, overlay `TimeLineToStart/Canva/Canvas/Image`, GO `1742248663` /
  RT `1742248664`, order 20). Fecha: 2026-12-20. Rama `main`. Wave **v58-verify** (capturas
  de verificacion; v57 = produccion / concepto compuesto, v58-verify ocupaba el siguiente
  numero libre tras v56-logo-match-b / v57). Sin corridas Layer, 0 CU.
- Baselines: `Docs/art/verify/matchintro/capture/matchintro_900x{1900,1600,1950}.png` (3 PNG
  RGBA8 900xH, alpha 255 en el 100% de los pixeles), congelados con
  `UiScreenCapture.Capture("matchintro", true, null)` via Unity MCP (Editor 6000.3.10f1, edit
  mode, MainMenu.unity abierto) y frescas `Capture("matchintro", false, null)` **byte-identicas**
  a los 3 baselines. Gate: `python tools/art/check_screen.py --screen matchintro --captures`
  PASS (0 hallazgos; 18 probes x 3 tamanos, minimo 0.969).
- Estado unico `matchintro`: `show [1742248663, 191536821]` (contenedor + conteo "Start
  in\n3"), `hide [1594678063, 413823414, 1144126792, 1090185517, 102088792, 662015719]`
  (roots del mundo `Player (1)`/`Player (2)` + otros 4 conteos). Sin `place`. El HUD de
  `partida` (`Canvas_UI_In_Game 1002574008`, order 50) queda activo en disco y se compone
  encima del overlay (order 50 > 20); `Canvas_BG` (order -1) queda tapado.
- Que se ve en cada tamano:
  - `matchintro_900x1900.jpg` (authoring 9:19): backdrop full-bleed `ui_matchintro_backdrop_01`
    (copia de Partida, recorte lateral ~84 px/lado); HUD Partida arriba (placas Player/AI,
    avatares BALLPASS0/11, scores 0, sello StarBadge); mode plate plum centrada en (0,295)
    con pills teal/magenta y TMP vivo de preview **"Game Mode: First to 100 points win"**
    (36pt bone-light, 1 linea); burst halo peach/pink con ticks teal izq / magenta der / bone
    abajo y dots del abanico; placa de conteo plum 440x300 con tick teal, dots magenta y TMP
    vivo **"Start in\n3"** (64pt bone-light, 2 lineas); ornamento power-up bottom-right del
    HUD.
  - `matchintro_900x1600.jpg` (safe core 9:16): backdrop exacto 900x1600; mismo chrome
    center-anchored (mode plate, burst, placa, conteo) a s=1; HUD top-anchored a 325 px del
    top (placas y mode plate quedan proximas pero sin solaparse).
  - `matchintro_900x1950.jpg` (9:19.5): backdrop 1096.875x1950 (recorte lateral ~98 px/lado);
    mismo chrome centrado.
- Sin arte legacy: 0 referencias a `BG.jpeg` (`ed2b35ab...`) ni al velo
  `game_board_zone_veil_01.png` (`90a5caf1...`) en `Game.unity`; sin velo negro ni fondo JPEG.
- Probes: 18 `min_fraction 0.9` (6 backdrop ground + 5 placa de conteo + 4 mode plate + 3
  burst), todos PASS en los 3 tamanos; minimo 0.969 (probe 11, dot magenta der), resto 1.000.
  Detalle en `Docs/art/verify/matchintro/README.md`.
- Smoke Play honesto (Unity MCP, Play directo de `Game.unity` con prelude dev): sampler en
  `EditorApplication.update` -> frame 3 (t=0.12 s) `Game` cargada con contenedor activo y
  `[Backdrop,Burst,Image,count,ModePlate,GameMode]`; conteos 5->4->3->2->1 en t=1.04 / 2.11 /
  3.03 / 4.03; contenedor inactivo en t=5.01 y sigue inactivo hasta t=25.92 (frame 1500);
  GameMode con texto real "Game Mode: Time Attack (60 seg): Player with the most points when
  time runs out wins." (modo sorteado TimeAttack); gameplay continua (score AI 0 -> 9 a
  t=23.4 s). Limitaciones: sin captura del Game view, sin instrumentacion de tiempos exactos,
  tutorial y PvP local no ejercitados. Detalle en el README de verify.
- Regresiones: `check_screen --captures` PASS en `matchintro` + las 15 pantallas previas;
  frescas de `partida`, `victory` y `defeat` (Game.unity) byte-identicas a sus baselines.
- Aprobacion: `maintainer (auto-delegated)`, 2026-12-20 (contrato
  `Docs/art/screens/matchintro.md`). Notas de produccion: `../v57/reuse-notes.md`.
