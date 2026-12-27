# v67-feedback-cliente — logo de marca como titulo de MainMenu (S2)

- Fecha: 2026-12-27. Repo `D:/Unity/MatchBall`, rama `main`. Change `feedback-cliente`, slice S2
  (el slice S1, rollout de tipografia de marca en 127 TMP, ya esta en `main`: `3c45839`,
  `684d22c`, `6577a76`).
- Costo: **0 CU** (sin Layer ni generacion IA).

## Pieza

- `ui_mainmenu_logo_01` 556x245 cutout, GUID
  `9b8c514c-e8df-9062-62bb-285e7c615786` (`md5("darkvoid.screenkit/v1:mainmenu:ui_mainmenu_logo_01")`).
- Fuente: `Docs/art/brand/export/logo_primary_transparent_2200x1300.png` (sha256
  `a077d952d5da74f82ad021407b84308f1067eb0fb12395d845c29d8621a0fd6b`, RGBA 2200x1300, export de
  `Docs/art/brand/src/logo_primary.svg`).
- Receta: alpha-crop al bbox del canal alfa (50,263..2152,1190 -> 2102x927, aspecto 2.2675) +
  resize LANCZOS a 1112x490 (`Docs/art/ui/mainmenu/approved/ui_mainmenu_logo_01@2x.png`, sha256
  `c5787d3b99f54a00cf03606d7d3eaf2ede964324d036a8708f012b9b3f6a5cd6`); build `op: fit`, `fit:
  cover`, `resample: lanczos`, `to: [556, 245]` (2:1 exacto, sin recorte).
- Aprobacion: `maintainer (auto-delegated)`, 2026-12-27, `review_url`
  `https://luisplata.github.io/MatchBall/v67-feedback-cliente/index.html`.
- Excepcion: **unica pieza con texto horneado** del pipeline de pantallas (logo de marca "MATCH
  BALLANCE"). Registrada en `Docs/art/screens/mainmenu.md` y
  `Docs/art/pipeline-ui-screens-v1.md`. MainMenu no tiene titulo localizable.

## Retiros

- `ui_mainmenu_title_01` (placa 810x230, SVG + approved @2x, GUID
  `7a7aebc4-89a6-1657-5018-2cc483510e0e`): fuera del contrato, manifiesto y ledger UI; PNG +
  `.meta` y `Docs/art/ui/mainmenu/{src,approved}/` se conservan sin referencias (precedente
  `login`/`splash`).
- Label TMP "MATCH BALLANCE": GO `1985000101`, RT `1985000102`, CR `1985000103`, TMP
  `1985000104` borrados de `MainMenu.unity`; `expected_fields["1985000104"]` eliminado.

## Layout

- Title (logo) RT `98294574`: pos `[0, 676.5]`, sizeDelta `[556, 245]`, `m_Children: []`.
- Card `1667539687` `[0, 253.67]`; botones `686077422` `[0,-147.17]`, `244726869`
  `[0,-333.83]`, `1295401739` `[0,-521.33]`, `202596975` `[0,-708.83]` (todos -88).
- Safe core 900x1600: logo arriba 799 (1 px del borde), SETTINGS abajo -796.33 (3.7 px).

## Archivos de esta pagina

- `ui_mainmenu_logo_01@2x.png` — approved @2x (copia para la galeria).
- `mainmenu_before_900x{1600,1900,1950}.jpg` — baselines previos (placa + TMP).
- `mainmenu_after_900x{1600,1900,1950}.jpg` — baselines S2 (logo).

---

# S3a — personaje RobotTest en la card de MainMenu (2026-12-27)

- Fecha: 2026-12-27. Change `feedback-cliente`, slice S3a. Costo: **0 CU** (sin Layer ni IA).
- Pieza `ui_mainmenu_card_01` (680x600, mismos id/px/GUID `dbb1744a-ff3d-f388-487a-4d36d6bd883b`):
  `provenance.source` pasa de `svg` a `composite`.
  - Inputs: `Docs/art/ui/mainmenu/approved/ui_mainmenu_card_01_base@2x.png` (1632x1440, sha256
    `d6147295b6fbb0a3a12fcd903fbac404b398f3eb824567a85ce035ef91de62e3`, raster Chrome headless de
    `Docs/art/ui/mainmenu/src/ui_mainmenu_card_01_base.svg`, card magenta + highlight + pill sin
    bolas ni texto; identico a la card v1 fuera de las bolas) + `Docs/art/characters/robot_test/pose_wave.png`
    (887x1182, sha256 `b9ce76707ba437d2d17184c31721627a967d2f44216eaa91da7302316f3a9d8e`, pose
    `wave` del rig `RobotTest` renderizada con `tools/art/render_character_pose.py`).
  - Build `op: composite`, `to: [680, 600]`, layers: base `rect [0,0,680,600]` + pose
    `rect [118,2,440,586]` (pies apoyados en el borde superior de la pill de tagline).
  - Approved @2x: `Docs/art/ui/mainmenu/approved/ui_mainmenu_card_01@2x.png` 1360x1200 (mismas
    capas a 2x, compuesta con `ui_screen_kit.op_composite`), sha256
    `089cd95eebefd428adcb3b0946bd47d2daad89c014a602adc65c146c5cb957d3`. Approval maintainer
    (auto-delegated) 2026-12-27.
- Poses (`Assets/Art/Characters/RobotTest/poses.json`, 887x1182 RGBA, deterministicas):
  `home` (0 grados; reproduce la evidencia `Docs/art/evidence/character-rig-reassembled.png`:
  max_abs 0, 0 px distintos), `wave` (brazo derecho levantado, brazo izquierdo relajado, cabeza
  -6 grados), `cheer` (brazo izquierdo levantado, pierna separada; reservada para CardMulti S3b).
- Probes 3-5 (canvas 900x1900 centrado): 3 cabeza azul claro `[-30,405,18,18]` mediana
  (196,215,230); 4 visor teal `[0,360,20,20]` mediana (85,118,145); 5 torso azul medio
  `[-30,254,20,20]` mediana (139,167,189); fraccion 1.000 en los 3 tamanos.
- Baselines: mainmenu 3 regeneradas (diff bbox dentro de la card: `248,505..650,877` @1900);
  configuracion 12 regeneradas byte-identicas (el modal tapa el menu).
- Sintesis de aprobacion: mismo lenguaje visual que S2 (card magenta + pill), personaje del rig
  aprobado (U0), sin texto horneado nuevo, sin cambios de escena.
