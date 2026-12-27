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
