# v61 — BallPass Reward: produccion (Screen Kit v1.3, target .prefab)

- Cambio SDD: `ballpass-rewards` (pantalla `ballpassreward`, `art_dir "BallPassReward"`, scene
  `Assets/Prefabs/BallPass/ExampleToPass.prefab` guid `7559f650bd35eb94ea8da74481a5f793`,
  58 docs; lo instancia `ListOfRewards` en `Assets/Scenes/BallPass.unity`, que NO se toca).
  Fecha: 2026-12-20. Rama `main`. Wave **v61** (produccion; sin wave de concepto separada:
  concepto v15 compuesto, 0 CU y 0 arte IA nuevo; el tope real era `v60-typography` del
  workstream ajeno de tipografia -> se tomo la siguiente libre: **v61**; verificacion =
  **v62-verify**).
- Presupuesto: **0 CU** (`estimated_cu 0`, `cap_cu 0`, `spent_cu 0`); sin llamadas Layer.
  6 piezas: 1 backdrop composite (copia byte-identica de
  `Docs/art/ui/ballpass/approved/ui_ballpass_backdrop_01.png`, sha256
  `82db7c517ad6eb20a06e8f58f3d3a3b2383d8011cad0531abf3541ae9bc168c3`, 1080x1920) + 5 SVG
  rasterizados @2x con Google Chrome 159.0.8154.112 headless (0 CU).
- Concepto de referencia: `Docs/art/evidence/concepts/v15/ballpass.jpg` (lenguaje de cards de
  la lista de premios: card plum con candado, card maroon con rim naranja y check teal, card
  reclamada con velo/check magenta, riel oscuro). Se reinterpreta en horizontal a la geometria
  real de la fila runtime: celda 900x350 de `GridLayoutGroup`, card 860x310 centrada (20 px de
  margen lateral), riel vertical de 350x25 sobre el borde izquierdo. **Supersede** el look
  legacy de las filas (`BG.jpeg` recortado + overlay negro + `Separador_ballpass_levels.png` +
  `Check.png` v1), que se retiran del prefab en P2 (0 referencias por GUID).
- Aprobacion: `maintainer (auto-delegated)`, **2026-12-20** por pieza. Contrato:
  `Docs/art/screens/ballpassreward.md` (6 piezas, 4 nodos, 58 `preserve_docs`, 37 docs en
  `expected_fields`, 1 `sprite_fields`, 16 probes). Verificacion:
  <https://luisplata.github.io/MatchBall/v62-verify/index.html>.

## Contenido (copias byte a byte del aprobado en `Docs/art/ui/ballpassreward/approved/`)

| Archivo v61 | Pieza | px entrega | @2x / fuente | GUID | sha256 |
|---|---|---|---|---|---|
| `ballpassreward_backdrop_preview.png` | `ui_ballpassreward_backdrop_01` | 1080x1920 opaco | copia de `ui_ballpass_backdrop_01.png` (1080x1920 RGB) | `e84987e0-cab7-6331-4f4e-421225399674` | `82db7c517ad6eb20a06e8f58f3d3a3b2383d8011cad0531abf3541ae9bc168c3` |
| `ballpassreward_card_preview_2x.png` | `ui_ballpassreward_card_01` | 860x310 cutout | SVG 1720x620 | `66837851-a052-37a8-15d3-53738809af3e` | `49bd9e915a9d3c56ec7aed0fd4eb26eab3ce88b8c54db232ec645c0a8d7747ca` |
| `ballpassreward_card_cleared_preview_2x.png` | `ui_ballpassreward_card_cleared_01` | 860x310 cutout | SVG 1720x620 | `c414f98f-671d-6002-489d-e491dadcabfa` | `44deb02849c345f0c088ed5ebd9c746fa5ce070dcb2edf1b9b78705ea7ddce8d` |
| `ballpassreward_claimed_preview_2x.png` | `ui_ballpassreward_claimed_01` | 860x310 cutout | SVG 1720x620 | `2a6eec62-8321-3ab1-ed26-83d604538114` | `24b9429bf5fd311db00a41400cb09c6e7ee637b4ff0fdc7489ec0106ca0d968c` |
| `ballpassreward_rail_preview_2x.png` | `ui_ballpassreward_rail_01` | 350x25 cutout | SVG 700x50 | `3112ef7c-63a7-a6a5-40ab-33e7bc5d474a` | `199342a388a6005f2903b9bfbf712a49a02974ebf104e22a66502db02cb17da9` |
| `ballpassreward_rail_fill_preview_2x.png` | `ui_ballpassreward_rail_fill_01` | 320x14 cutout | SVG 640x28 | `650bb944-b74f-cdfa-4771-5383ae6478c6` | `e3ce278a75bca8c286a7e09ab26270ccc356a9d8814a11d6fe81685b96295322` |

- Las 6 previews son copias byte a byte del archivo aprobado (backdrop = PNG RGB 1080x1920
  copiado de BallPass; las 5 SVG = rasters @2x).
- Los `review_url` del contrato apuntan a `https://luisplata.github.io/MatchBall/v61/<archivo>`
  (backdrop: `ballpassreward_backdrop_preview.png`; SVG: `ballpassreward_<nombre>_preview_2x.png`).
- Geometria SVG (coords top-left; canvas x = sx - 430, y = 155 - sy; card 860x310 centrada en
  la celda 900x350):
  - `card_01`: contorno ink `#1E0E11` rx42; cuerpo plum marmol `#543660 -> #472F49 -> #382240`
    inset 11 rx32; canal de riel x16..44; well `x 58..802 y 24..288` rx30 `#2C1731 -> #1D0D1A`
    con marmol alpha 0.22 y specks; pestana de nivel `x 54..142 y 8..84` rx18 con barra plum
    `#8A6A95`; medallon con candado bone `#DFCBC2` (cuerpo x778..812 y52..78) en (795,55).
  - `card_cleared_01`: borde ink + rim naranja `#FFA23F -> #F17B10 -> #D95C08` inset 8 rx34;
    panel maroon `#8F2759 -> #7D2452 -> #651B42` inset 16 rx28 con marmol; well
    `#3A1330 -> #260B1E` con rim naranja alpha 0.25; pestana con barra teal `#109DA0`;
    medallon teal `#3EC2C4 -> #0E8F95` r31 con check bone `#F4E8DC` w9 y sombra ink.
  - `claimed_01`: velo `#1A0B14` alpha 0.44 en rect inset 16 rx28 (margen transparente ->
    cutout), rim magenta `#E81356` w4 alpha 0.85, disco `#1E0A16` r62 alpha 0.55 en (440,128),
    check grande `(385,128)-(420,165)-(495,85)` contorno ink w30 + magenta w20, brillo bone,
    glint y 3 specks. No tapa la zona de texto (solo velo).
  - `rail_01`: capsula 350x25 rx12.5 ink; ranura interior inset 3 rx9.5 `#2A152E -> #1A0A14`,
    linea de sombra superior y highlight bone inferior alpha 0.10.
  - `rail_fill_01`: capsula 320x14 rx7 `#FFB05C 0% -> #F17B10 45% -> #D95C08 100%`, gloss bone
    alpha 0.45 w1.5; `sprite.border [7,0,7,0]` para `m_Type 1` Sliced en el prefab.
- Rasters @2x: RGBA8 tamano exacto, 4 esquinas alpha 0; alpha>0 99.5/99.5/86.1/98.7/99.3%,
  bbox opaco 100/100/86.3/100/100% del canvas. Sin `<text>` ni `<image>` en los SVG.
- Contrato `Docs/art/screens/ballpassreward.md`: 6 piezas (GUID deterministas
  `md5("darkvoid.screenkit/v1:ballpassreward:<id>")`), 4 nodos Image (`Card`,
  `content/level`, `content/Claim`, `content/Slider/Background`), `sprite_fields`
  `2274838533517890707.m_Sprite -> ui_ballpassreward_rail_fill_01`, 3 estados de captura
  (`reward_locked` / `reward_claimable` / `reward_claimed`) x 3 tamanos (900x1900/1600/1950).
- Mapa zero-C#: `Card` = `card_01` (bloqueado/en curso, siempre debajo); `level` =
  `claimedIcon` del script = `card_cleared_01` (reclamable); `Claim` = `claimed_01` (velo+check
  al reclamar). Sin C#, sin GOs nuevos; `Reward`/`Button`/iconos Addressables intactos.
- Fuentes: `Docs/art/ui/ballpassreward/src/`; approved: `Docs/art/ui/ballpassreward/approved/`.
- Ver `Docs/art/screens/ballpassreward.md` y `Docs/art/verify/ballpassreward/README.md`.
