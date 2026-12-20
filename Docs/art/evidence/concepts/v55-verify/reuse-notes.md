# v55-verify — GameOptions en Unity: capturas reales de MainMenu.unity

- Cambio SDD: `gameoptions` (pantalla `gameoptions`, `art_dir "GameOptions"`, escena
  `Assets/Scenes/MainMenu.unity`, panel `Canvas/GameOptions` GO `1145341975` / RT
  `1145341976`). Fecha: 2026-12-20. Rama `main`. Wave v55-verify (v53 = concepto compuesto,
  v54 = produccion aprobada; v52-verify es de `pvp-result` y v55-logo-match de otro change,
  ambos preservados).
- Aprobacion: `maintainer (auto-delegated)`, 2026-12-20. Presupuesto **0 CU** (`estimated_cu
  0`, `cap_cu 0`, `spent_cu 0`); sin llamadas Layer.
- Contrato: `Docs/art/screens/gameoptions.md` (7 piezas, 7 nodos, 1 estado `gameoptions`,
  16 probes, 170 `preserve_docs`, 36 docs en `expected_fields`). Kit de captura **v1.4** sin
  cambios (selftest_screen_kit 43/43).
- Capturas edit-mode reales de `UiScreenCapture.Capture("gameoptions", true, null)` (baselines
  en `Docs/art/verify/gameoptions/capture/`, frescas byte-identicas en
  `Temp/screen-captures/gameoptions/`): estado `gameoptions` x 3 tamanos = 3 baselines
  `gameoptions_900x{1900,1600,1950}.png` (RGBA8; diff 0.0/0.0; 16 probes x 3 tamanos PASS,
  minimo 0.938). Este wave publica los JPG de revision (520 px de ancho, q86) de esas 3
  capturas.

| Archivo v55-verify | Origen | Que muestra |
|---|---|---|
| `gameoptions_900x1900.jpg` | baseline `gameoptions_900x1900.png` (900x1900) | estado `gameoptions` a 900x1900: backdrop bg1 full-bleed (`1068.75x1900`), placa ink "SELECT MODE", CardSingle magenta con 3 bolas + "Single Player" + Play pill naranja, CardMulti plum con 2 bolas + badge VS + "Multiplayer local" + Play pill teal, ButtonBack teal con flecha izquierda |
| `gameoptions_900x1600.jpg` | baseline `gameoptions_900x1600.png` (900x1600, safe core) | backdrop encaje exacto `900x1600`; mismo layout centrado, todo el contenido dentro del safe core |
| `gameoptions_900x1950.jpg` | baseline `gameoptions_900x1950.png` (900x1950) | backdrop `1096.875x1950`; mismo contenido centrado, sin bandas |
| `gameoptions_play_open.jpg` | Game view 900x1900 en Play (smoke via Unity MCP) | PLAY (`Button_Play` `686077423`) -> `GameOptions.localPosition (0,0,0)`; mismo panel con TMP vivos, ultimo hijo del Canvas |
| `gameoptions_play_multi_pvppowerups.jpg` | Game view 900x1900 en Play (smoke) | Multiplayer local (`554628201`) -> consola `Play Local PvP` -> escena `PvPPowerUps` (buildIndex 6); en el Editor `Screen.orientation` es no-op (portrait), la banda horizontal va letterboxeada como documenta `pvp-result` |

- Evidencia completa (metodo, tabla de 16 probes, probe edit-mode, negativos, smoke honesto,
  limitaciones, re-baseline y gates): `Docs/art/verify/gameoptions/README.md`.
- `gameoptions_play_open.jpg` / `gameoptions_play_multi_pvppowerups.jpg` son capturas de Game
  view del smoke real de Play (no baselines del gate); los PNG originales quedaron solo en
  `Temp/` y `Assets/Screenshots/` del smoke se borro del proyecto.
