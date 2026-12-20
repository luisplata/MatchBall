# v62-verify — BallPass Reward: capturas reales en Unity (Screen Kit v1.3, target .prefab)

- Cambio SDD: `ballpass-rewards` (pantalla `ballpassreward`, contrato
  `Docs/art/screens/ballpassreward.md`; prefab `Assets/Prefabs/BallPass/ExampleToPass.prefab`,
  `BallPass.unity` sin diff). Fecha: 2026-12-20. Rama `main`. Wave **v62-verify** (el tope real
  de produccion era `v61`, siguiente libre; verificacion = max+2).
- Contenido: 9 baselines edit-mode `reward_locked` / `reward_claimable` / `reward_claimed` x
  900x1900 / 900x1600 / 900x1950 (jpg 520 px q86 desde los PNG RGBA de
  `Docs/art/verify/ballpassreward/capture/`) + 3 screenshots de Play 900x1900 (jpg 520 q86
  desde `Docs/art/verify/ballpassreward/play-smoke/`): `01_top` (filas 1-4 claimable +
  fila 2 claimed), `02_current_locked` (fila 5 actual slider 0.30 fill 96x14 + filas 6-8
  bloqueadas), `03_claimed` (fila 3 tras claim: velo + check magenta).
- Gate: `check_screen.py --screen ballpassreward --captures` -> PASS (9/9, diff 0.000000,
  15/15 probes x 3 tamanos, fraccion 1.000). Detalle, probes, negativos, smoke y regresiones en
  `Docs/art/verify/ballpassreward/README.md`.
- Smoke: Editor abierto via Unity MCP, Login -> `Login.StartGame()` -> MainMenu -> boton
  `Ballpass` (`onClick.Invoke()`) -> BallPass; perfil local respaldado (level 12/exp 0/claimed
  1/10) y smoke con doc QA level 5/exp 30/claimed fila 2, restaurado verbatim al salir; 10
  filas con cards/riel/iconos Addressables nuevos, animacion secuencial, drag de scroll
  (vnp 1.000 -> -0.530, content y 3372.19), claim fila 3 (`Reward powerup claimed`); consola
  solo con el error preexistente `[Economy] Error al obtener compras`.
- Aprobacion del arte: `maintainer (auto-delegated)`, 2026-12-20 (piezas en `v61/`).
