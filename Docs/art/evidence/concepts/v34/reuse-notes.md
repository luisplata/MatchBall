# v34 — Instrucciones produccion (Screen Kit v1.3) — notas de reuso y aprobacion

- Contrato: `Docs/art/screens/instrucciones.md` (`reference.wave = "v15"`, `art_dir =
  "Instrucciones"`, target **prefab** `Assets/Prefabs/UI/TutorialOverlay.prefab`, kit **v1.3**:
  `capture.stage`, estados `show`/`hide`/`place` por path, `invariants.sprite_fields`,
  `canvases: []`; 12 piezas, 13 nodos, 143 `preserve_docs`, 20 docs en `expected_fields`, 4
  estados de captura `step_drop`/`step_balance`/`step_close`/`retry`, 17 probes, 0 C# runtime,
  0 cambios en `Game.unity`). El contrato se valida contra el YAML del prefab en P1a
  (`load_contract` OK); el gate completo (`check_screen.py --screen instrucciones`) se corre
  recien tras el parche P2 del prefab (antes los sprites/tintas/labels siguen en v1).
- Concepto de referencia: `Docs/art/evidence/concepts/v15/tutorial.jpg` (562x1000), sha256
  `188a68b9fe7add0514aa9f28306601fe856a6151876a2bb2f00f38fe9f7272d9`. Alcance **A+**: se
  transporta el lenguaje visual v15 (plum/ink, marco negro, pantalla interna con bokeh, mano
  teal, dots naranja/magenta/teal, pill naranja glossy, skip capsula bone + knob naranja) a la
  geometria real de la burbuja 400x520 (compacta 320x240) del `TutorialOverlay`; el concepto es
  un panel full-page ilustrativo (784x1111) que no se replica literal (ver desviaciones en el
  contrato D1-D7). Sin personaje y sin texto horneado.
- Presupuesto: **0 CU** (`estimated_cu: 0`, `cap_cu: 0`, `spent_cu: 0`); sin corridas Layer;
  acumulado del ciclo sin cambios. 11 piezas SVG rasterizadas @2x con Google Chrome
  159.0.8154.112 headless (`--screenshot --default-background-color=00000000
  --force-device-scale-factor=1`, viewport exacto 2x, wrapper HTML con `img` a tamano
  completo); 0 costo Layer.
- Backdrop `ui_instrucciones_backdrop_01`: **composite reuse** 0 CU — copia byte-identica de
  `Docs/art/ui/ballpass/approved/ui_ballpass_backdrop_01.png` (1080x1920, sha256
  `82db7c517ad6eb20a06e8f58f3d3a3b2383d8011cad0531abf3541ae9bc168c3`) en
  `Docs/art/ui/instrucciones/approved/ui_instrucciones_backdrop_01.png`; receta `fit cover
  lanczos` 1080x1920 -> 1080x1920 (identidad). Reinterpretacion declarada: fondo plum con blobs
  magenta/teal/naranja en las esquinas, familia mas cercana a `tutorial.jpg`; se usa solo como
  `capture.stage.backdrop_piece` (no cableado al prefab; en juego el overlay vive sobre el
  tablero).
- Aprobacion: `maintainer (auto-delegated)`, fecha **2026-12-19**, `state = approved` en cada
  pieza. Pagina de revision: https://luisplata.github.io/MatchBall/v34/index.html.
- Waves: produccion **v34** (esta), verificacion **v35-verify**; par fijado al aplicar porque el
  tope real era `v33-verify` (partida v32/v33; la reserva PvP v34/v35 no se habia usado).

## Piezas (11 SVG + 1 backdrop)

| Pieza | Preview | Tamano del preview | GUID | sha256 approved | review_url |
|---|---|---|---|---|---|
| `ui_instrucciones_backdrop_01` | `instrucciones_backdrop_preview.png` | 1080x1920 | `ac8fd19a-cd6f-4059-8aa4-dff15ba42429` | `82db7c517ad6eb20a06e8f58f3d3a3b2383d8011cad0531abf3541ae9bc168c3` | `https://luisplata.github.io/MatchBall/v34/instrucciones_backdrop_preview.png` |
| `ui_instrucciones_panel_01` | `instrucciones_panel_preview_2x.png` | 800x1040 | `b34cb45b-7862-c690-368e-c2bc9dfc15b2` | `7fbd42aefc782b76f7bba8536a68f1d89f3b7c9815e2ed415b3d82ba80b5790c` | `https://luisplata.github.io/MatchBall/v34/instrucciones_panel_preview_2x.png` |
| `ui_instrucciones_panel_retry_01` | `instrucciones_panel_retry_preview_2x.png` | 1560x840 | `3b1ba221-4c72-fcf3-bcc3-48b78e40128a` | `cf48fd6bcc0363475fdd00c29c3e12c5bdfafffaf8399dbb5a375848127b7078` | `https://luisplata.github.io/MatchBall/v34/instrucciones_panel_retry_preview_2x.png` |
| `ui_instrucciones_dim_01` | `instrucciones_dim_preview_2x.png` | 128x128 | `769fd68d-c7e8-6409-3f47-52d5f5d727f6` | `00cd6d5e87e4d580ac2524d55267889a04943eafe5cd46c96506e559c5370846` | `https://luisplata.github.io/MatchBall/v34/instrucciones_dim_preview_2x.png` |
| `ui_instrucciones_hand_left_01` | `instrucciones_hand_left_preview_2x.png` | 320x400 | `2073a715-ae6f-3a2e-92ae-d59691714c88` | `d621ed7b9758f4851c95ae651b862a857fc61c38503ae4f0ef3da2077ffc8657` | `https://luisplata.github.io/MatchBall/v34/instrucciones_hand_left_preview_2x.png` |
| `ui_instrucciones_hand_right_01` | `instrucciones_hand_right_preview_2x.png` | 320x400 | `7499121f-f853-53b9-e59f-38008d7efaf8` | `20434f4a324e59b9a31e01a88a62a89c33f69c4fc3bea6ce475ee583360a8f2b` | `https://luisplata.github.io/MatchBall/v34/instrucciones_hand_right_preview_2x.png` |
| `ui_instrucciones_dot_done_01` | `instrucciones_dot_done_preview_2x.png` | 56x56 | `e9463540-3e55-8b48-e30d-5b102bc6a4fe` | `c471fa970b93fe1f6c53ba862fedcd2356f83a149deedd7136840f933820a738` | `https://luisplata.github.io/MatchBall/v34/instrucciones_dot_done_preview_2x.png` |
| `ui_instrucciones_dot_active_01` | `instrucciones_dot_active_preview_2x.png` | 56x56 | `ad83e233-2a8c-1de9-d7a3-eff8185f74b2` | `10aef0628817130e2e96a0e9fdc7ac4d7938b85539fe86aaf2d27083069946a1` | `https://luisplata.github.io/MatchBall/v34/instrucciones_dot_active_preview_2x.png` |
| `ui_instrucciones_dot_normal_01` | `instrucciones_dot_normal_preview_2x.png` | 56x56 | `ba9c759f-57f9-396c-2b60-1e40d7ed8d12` | `9c401eb5d53f1913c7c6335e4fe2d74a590558d06db1a3cc012df9ad0895eb94` | `https://luisplata.github.io/MatchBall/v34/instrucciones_dot_normal_preview_2x.png` |
| `ui_instrucciones_btn_primary_01` | `instrucciones_btn_primary_preview_2x.png` | 560x168 | `63d7f0e0-f9df-fbbb-51df-c8edb1fa61d0` | `90eb10c5e80fad13ad7bad9ce65a2cd85aff73747fdc0081640a44729af5d405` | `https://luisplata.github.io/MatchBall/v34/instrucciones_btn_primary_preview_2x.png` |
| `ui_instrucciones_btn_skip_01` | `instrucciones_btn_skip_preview_2x.png` | 240x112 | `458d8fb9-ca5d-8f94-ec59-d0eae35f1f50` | `28ff7ea549b5b674d7b1609d1ef90ebde9ebea10d02a5330103f123d3197fd50` | `https://luisplata.github.io/MatchBall/v34/instrucciones_btn_skip_preview_2x.png` |
| `ui_instrucciones_danger_strip_01` | `instrucciones_danger_strip_preview_2x.png` | 704x88 | `d164da24-22db-2665-feee-f4c90d3b2c6a` | `4d4c2bdbcfd083b5b98e0de941c714f02783d8b3cd43d914d0d6636767b2e464` | `https://luisplata.github.io/MatchBall/v34/instrucciones_danger_strip_preview_2x.png` |

## Verificacion de rasters P1a

Tamano exacto 2x, 4 esquinas alpha 0 (salvo `dim_01` opaco a proposito), bbox opaco >= 20%:

- `ui_instrucciones_panel_01` 400x520 -> 800x1040, cobertura 1.000 (cuerpo plum redondeado
  rx 26, marco ink inset 6 rx 22, pantalla interna 368x488 rx 14 con 29 ovals bokeh en blur
  std 9 alpha 0.20..0.30 y rim ink alpha 0.35).
- `ui_instrucciones_panel_retry_01` 780x420 -> 1560x840, cobertura 1.000 (cuerpo plum rx 36,
  marco ink inset 8, pantalla interna inset 22 rx 20 con bokeh perimetral, centro libre).
- `ui_instrucciones_dim_01` 64x64 -> 128x128 RGB opaco `#1A0F13` (alpha opaque; la Image lo
  tinta blanco x 0.8).
- `ui_instrucciones_hand_left_01` / `_right_01` 160x200 -> 320x400, cobertura 0.532 (guante
  teal `#0E9EA6/#1696A1` con contorno ink 5u, indice apuntando a la izquierda/derecha,
  pulgar arriba y muneca abajo-derecha/izquierda; la derecha es espejo real dibujado con
  geometria espejada, nunca `scale.x=-1`; ocupan y 8..146 del viewBox).
- `ui_instrucciones_dot_done_01` / `_active_01` / `_normal_01` 28x28 -> 56x56, cobertura
  0.862/1.000/0.862 (naranja `#E58242` r 12, magenta `#D21F5B` r 13 con gloss, teal `#369AA3`
  r 12; rim ink 2u; esquinas alpha 0).
- `ui_instrucciones_btn_primary_01` 280x84 -> 560x168, cobertura 0.862 (contorno ink rx 34,
  cuerpo naranja glossy `#FB7A1E->#F27211->#D95306`, gloss `#FDA462` + 2 burbujas, sombra ink
  abajo; sin barra).
- `ui_instrucciones_btn_skip_01` 120x56 -> 240x112, cobertura 0.898 (contorno ink, capsula
  bone `#D9CFD2`, zona izquierda plana, knob naranja `#F27211` en (99,28) r 15.5 con gloss
  y rim ink).
- `ui_instrucciones_danger_strip_01` 352x44 -> 704x88, cobertura 0.976 (capsula plum-ink
  `#3A2330` con borde ambar `#F5B233` 3u, brillo interno sutil, zona central plana).
- Ningun SVG contiene elementos `text` ni `image`: rects/paths/elipses/gradientes/clips/
  filtros de blur.

## Probes P1a (17; pre-medidos por simulacion de la composicion sobre los rasters @2x)

Rangos y rects en `Docs/art/screens/instrucciones.md` (bloque `capture.probes`); P3 los mide
sobre las 12 baselines reales y ajusta si hace falta. Descartados en P1a: backdrop plum
superior y blob superior derecho (el encuadre EnvelopeParent cambia entre tamanos) y Skip
(RT anclado abajo-izq: su y cambia con la altura del canvas).


| 1 | `step_drop` | `[-365, 680, 70, 70]` | `[[150, 255], [0, 120], [30, 115]]` | 0.9 | backdrop composite magenta blob top-left (stage backdrop visible around the bubble) |
| 2 | `step_drop` | `[211, 33, 160, 8]` | `[[15, 40], [8, 25], [10, 30]]` | 0.9 | panel ink frame band on top of the bubble (#1A0F13) |
| 3 | `step_drop` | `[211, 41, 80, 3]` | `[[45, 75], [30, 55], [45, 78]]` | 0.9 | panel outer plum body (#382739-ish) above the ink frame |
| 4 | `step_drop` | `[75, 0, 60, 32]` | `[[45, 85], [30, 62], [46, 82]]` | 0.9 | inner plum screen with soft bokeh, left of the dots and above the copy |
| 5 | `step_drop` | `[153, 2, 12, 12]` | `[[180, 235], [10, 45], [60, 115]]` | 0.9 | Dot_0 active sprite (magenta #D21F5B) in edit mode (no TutorialStepDots override) |
| 6 | `step_drop` | `[191, 6, 16, 16]` | `[[45, 80], [75, 120], [88, 135]]` | 0.9 | Dot_1 normal sprite (teal #369AA3) tinted alpha 0.45 over the plum screen |
| 7 | `step_drop` | `[271, 6, 16, 16]` | `[[45, 80], [75, 120], [88, 135]]` | 0.9 | Dot_3 normal sprite (teal #369AA3) tinted alpha 0.45 over the plum screen |
| 8 | `step_drop` | `[-320, -162, 20, 12]` | `[[8, 45], [130, 180], [140, 185]]` | 0.9 | left hand palm teal (#1696A1) inside CalloutLeft placed at [-320,-150] |
| 9 | `step_balance` | `[320, -162, 20, 12]` | `[[8, 45], [130, 180], [140, 185]]` | 0.9 | right hand palm teal (real mirror piece) inside CalloutRight placed at [320,-150] |
| 10 | `step_balance` | `[320, -298, 80, 8]` | `[[14, 34], [14, 34], [24, 48]]` | 0.9 | caption pill plum strip (bottom band below the amber label glyphs) |
| 11 | `step_close` | `[-365, 680, 70, 70]` | `[[40, 95], [2, 35], [12, 55]]` | 0.9 | dim ink veil (alpha 0.8) over the backdrop magenta blob |
| 12 | `step_close` | `[310, -350, 32, 44]` | `[[200, 255], [80, 160], [0, 70]]` | 0.9 | orange glossy Continue pill right side (outside the ink label glyphs) |
| 13 | `retry` | `[-365, 680, 70, 70]` | `[[40, 95], [2, 35], [12, 55]]` | 0.9 | dim ink veil over the backdrop magenta blob in the retry state |
| 14 | `retry` | `[0, 195, 200, 10]` | `[[15, 40], [8, 25], [10, 30]]` | 0.9 | retry modal ink frame top band (#1A0F13) |
| 15 | `retry` | `[-330, 60, 60, 40]` | `[[45, 80], [30, 58], [46, 80]]` | 0.9 | retry modal inner plum screen with soft bokeh, top-left area |
| 16 | `retry` | `[96, -152, 36, 44]` | `[[200, 255], [80, 160], [0, 70]]` | 0.9 | orange glossy Reintentar pill right side |
| 17 | `retry` | `[-112, -152, 40, 48]` | `[[200, 255], [80, 160], [0, 70]]` | 0.9 | orange glossy Reintentar pill left side (outside the ink glyphs) |
