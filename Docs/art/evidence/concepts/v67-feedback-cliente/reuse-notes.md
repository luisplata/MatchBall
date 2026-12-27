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

---

## Archivos S3b (2026-12-27)

- `ui_gameoptions_card_single_01@2x.png` — approved @2x del composite (copia para la galeria).
- `ui_gameoptions_card_multi_01@2x.png` — approved @2x del composite (copia para la galeria).
- `gameoptions_before_900x1900.jpg` / `gameoptions_after_900x1900.jpg` — baseline S1a (bolas) vs
  S3b (personajes) a 450x950.

# S3b — personajes RobotTest en las cards de GameOptions (2026-12-27)

- Fecha: 2026-12-27. Change `feedback-cliente`, slice S3b. Costo: **0 CU** (sin Layer ni IA).
- Piezas `ui_gameoptions_card_single_01` (820x480, GUID `dce3614f-1f53-7a55-787f-78461d441392`) y
  `ui_gameoptions_card_multi_01` (820x480, GUID `190a3235-7c89-eda4-6924-b17b80c9dd6b`):
  `provenance.source` pasa de `svg` a `composite`; mismos id/px/GUID; la escena no cambia.
  - CardSingle inputs: `Docs/art/ui/gameoptions/approved/ui_gameoptions_card_single_01_base@2x.png`
    (1640x960, sha256 `09333969329c65be059653dc753a3de7635891094e1ab636141bf9bb8f1733cd`, raster
    Chrome headless de `Docs/art/ui/gameoptions/src/ui_gameoptions_card_single_01_base.svg`, card
    magenta + highlight + blobs sin bolas) + `Docs/art/characters/robot_test/pose_wave.png`
    (sha256 `b9ce76707ba437d2d17184c31721627a967d2f44216eaa91da7302316f3a9d8e`).
    Build `op: composite`, `to: [820, 480]`, layers: base `rect [0,0,820,480]` + pose_wave
    `rect [298,64,225,300]` (centrado entre label y Play).
  - CardMulti inputs: `Docs/art/ui/gameoptions/approved/ui_gameoptions_card_multi_01_base@2x.png`
    (1640x960, sha256 `301c02fa9d0c7df4c38fbef7ba15ab14ed58cfbca3bfc6c6a7b9d05877678b17`, raster
    Chrome headless de `..._card_multi_01_base.svg`, card plum + liquidos teal + badge VS sin
    bolas) + `pose_wave.png` + `Docs/art/characters/robot_test/pose_cheer_mirror.png` (887x1182,
    sha256 `b6c86c174db9209f66cdbce302eebfd007344aef5cfb9bdcebcff6c44a285a44`; pose `cheer_mirror`
    en `Assets/Art/Characters/RobotTest/poses.json`: `inherits: cheer` + `mirror: true`).
    Build `op: composite`, `to: [820, 480]`, layers: base `rect [0,0,820,480]` + pose_wave
    `rect [142,84,195,260]` (robot A, izquierda) + pose_cheer_mirror `rect [482,84,195,260]`
    (robot B, derecha); rects simetricos respecto de x=410 (badge VS al centro).
  - Rects mayores que los nominales del design (`[335,115,150,200]`, `[230,115,150,200]`,
    `[450,115,150,200]`): el canvas de la pose (887x1182) tiene 226/227 px vacios arriba/abajo y
    el contenido mide 61.7% del alto; el rect nominal dejaba el personaje en ~123 px. Con los
    rects finales el contenido mide ~185 px (single) / ~160 px (multi), con ~10-12 px de margen
    al label y al Play.
  - Approved @2x: `Docs/art/ui/gameoptions/approved/ui_gameoptions_card_single_01@2x.png` 1640x960
    sha256 `ac46aab69adff4fcdc13cf175444d395fcfcad54443aaa27712baa1ae48207c8`;
    `..._card_multi_01@2x.png` sha256 `ca4d2f3a80469d606a796223e95419e13b9f2882e758e8be48595105832f42b3`
    (mismas capas a 2x con `ui_screen_kit.op_composite`). Approval maintainer (auto-delegated)
    2026-12-27; review_url este page.
- Build: `build_screen.py --screen gameoptions --ack-sha ui_gameoptions_card_single_01
  ui_gameoptions_card_multi_01` -> 4 writes (2 PNG + manifiesto + ledger); ledger autor
  `composite`, fecha 2026-12-27; segunda corrida 0 writes.
- Probes 9, 10, 13, 14 (canvas 900x1900 centrado, 10x10): 9 visor CardSingle `[4,338,10,10]`
  mediana (85,118,145); 10 torso CardSingle `[12,285,10,10]` (143,169,190); 13 visor robot A
  CardMulti `[-170,-178,10,10]` (85,118,145); 14 torso robot B CardMulti `[175,-224,10,10]`
  (142,169,190); fraccion 1.000 en los 3 tamanos. Nota: A usa visor (no light head) porque la
  corona clara no tiene mancha solida de 10x10.
- Baselines: gameoptions 3 regeneradas (Unity 6000.3.10f1 batchmode sin `-nographics`, PASS 3/0,
  exit 0); diff vs S1a: bad ratio 0.0420/0.0498/0.0409, mean abs 2.577/3.060/2.510, bbox
  `204,577..683,1260` @1900 (solo interior de las 2 cards).
- Sintesis de aprobacion: mismo lenguaje visual (cards existentes), personaje del rig aprobado
  (U0), sin texto horneado nuevo, sin cambios de escena; prosa del contrato deja de decir "sin
  personajes".

# Cierre — verificacion 3.4 y Phase 4 (2026-12-27)

- Gates tras S3b (todo local, sin builds de Unity):
  - `check_screen.py --screen gameoptions --captures`: PASS 0 hallazgos (3/3 archivos, 16 probes x
    3 tamanos).
  - 17/17 pantallas en `check_screen.py` estatico: PASS 0 hallazgos.
  - `--captures` en las 17 pantallas (frescas = baselines actuales copiadas a
    `Temp/screen-captures/<s>/`): PASS 0 hallazgos en las 17; 2/3/12 baselines de mainmenu,
    gameoptions y configuracion incluidas.
  - `selftest_screen_kit.py`: PASS 43/43.
  - `check_capture_diff.py --verify-manifest`: PASS 0 hallazgos.
  - `check_typography_rollout.py`: 143 archivos, 126 TMP de juego, 126 en marca, 0 fuera de
    marca, fallback OK -> PASS (exit 0).
  - `check_character_rig.py Assets/Art/Characters/RobotTest`: PASS 0 hallazgos.
  - `build_screen.py --screen gameoptions --dry-run`: 0 writes; mainmenu/configuracion dry-run:
    0 writes; solo `--ack-sha` de las 2 cards reescribio PNG+manifiesto+ledger.
  - Paridad pre-existente (sin cambios): `selftest_art_gates.py` 25 casos / 4 hallazgos;
    `audit_art_manifest.py` VIOLACIONES 4 en 2 reglas + ORPHAN 25 + PX-ENTREGA-PENDING 6/6 +
    PX-ENTREGA-TBD 2; `check_placeholders.py` 33 GENERATED / 3 bloqueadas / 2 hallazgos;
    `check_placeholder_wiring.py` PASS 0 (PENDIENTE 1).
- Smoke de consola (honesto): no hubo sesion Play interactiva (Editor cerrado, solo batchmode).
  El batch de captura de `gameoptions` abrio `MainMenu.unity` con 0 excepciones y 0 avisos de
  glifo faltante TMP en `Editor.log`; el fallback `LiberationSans SDF` esta configurado en
  `TMP Settings.asset`; la revision visual de las capturas de las 17 pantallas (S1a/S1b/S1c/S2/
  S3a/S3b) no muestra cajas de glifo faltante. Play mode con nombres de jugador con `# @ ^ { } ~`
  sigue siendo el chequeo manual pendiente para el verify.
- `git status`: WIP ajeno pre-existente NO tocado ni staged (`ProjectSettings/*`,
  `Assets/Adaptive Performance/*`, `Assets/_Recovery*`, `tools/dev/`); el commit solo incluye
  archivos de S3b/3.4 listados en apply-progress.
