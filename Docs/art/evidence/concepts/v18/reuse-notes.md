# v18 — MainMenu produccion (Screen Kit v1.1) — notas de reuso y aprobacion

- Contrato: `Docs/art/screens/mainmenu.md` (`reference.wave = "v18"`, `art_dir = "MainMenu"`).
- Concepto de referencia: `Docs/art/ui/menu.svg` (1080x1920), sha256
  `cfc4736163dd4b1f8d3b5693d081ba2b7f2a084127fa1967510fcc45248ef098`.
- Presupuesto: **0 CU** (`estimated_cu: 0`, `cap_cu: 0`, `spent_cu: 0`). 5 reusos byte-identicos +
  2 SVG extraidos de `menu.svg`.
- Aprobacion: `maintainer (auto-delegated)`, fecha **2026-12-17**, `state = approved` en cada pieza.
  Pagina de revision: <https://luisplata.github.io/MatchBall/v18/index.html>
  (title/card: <https://luisplata.github.io/MatchBall/v18/mainmenu_title_preview_2x.png> y
  <https://luisplata.github.io/MatchBall/v18/mainmenu_card_preview_2x.png>).

## Reusos byte-identicos (5)

| Pieza | Insumo | sha256 insumo | px entrega | fit |
|---|---|---|---|---|
| `ui_mainmenu_bg_01` | `Docs/art/ui/bg/bg1.jpg` | `238e61942785554e9ddd7aa1e5335788c4d33f206fea17d06ded2d624911339b` | 1080x1920 | cover |
| `ui_mainmenu_btn_play_01` | `Docs/art/ui/btn/norm/orange.png` | `dd631abdabb0b313cde55c32d81eab635e7c0560e8f98e32861514f2c973b169` | 400x168 | stretch |
| `ui_mainmenu_btn_shop_01` | `Docs/art/ui/btn/norm/teal.png` | `7671e3338bbbb77048d346e120ea8c3019707a7eb54d67d0b2a4f7f78aeec466` | 400x175 | stretch |
| `ui_mainmenu_btn_ballpass_01` | `Docs/art/ui/btn/norm/magenta.png` | `ee787bff5ef2cbb965d8c4581cd8290e4b9440adbd1aa04f232742ee7e6db75f` | 400x167 | stretch |
| `ui_mainmenu_btn_settings_01` | `Docs/art/ui/btn/norm/bone.png` | `54724c8cbdd385c8f299e6f96915523cd09832ce8d04f54a103f23cf5a0c9825` | 400x175 | stretch |

Los 4 botones reusan las imagenes normales del kit (500x210 -> px de entrega con `fit stretch`,
porque el concepto usa `preserveAspectRatio="none"`). El builder solo baja el raster aprobado con
LANCZOS.

## 2 SVG extraidos de `menu.svg` (sin `<text>`; raster @2x con Chrome 159.0.8154.108 headless)

| Pieza | Fuente SVG | viewBox | Raster aprobado @2x | sha256 raster | px entrega |
|---|---|---|---|---|---|
| `ui_mainmenu_title_01` | `Docs/art/ui/mainmenu/src/ui_mainmenu_title_01.svg` | `54 20 972 276` | `ui_mainmenu_title_01@2x.png` 1944x552 | `95bb6ba5443c0f62a5f4585a96568c358870c7de37d9911066d5bdc74a593c2e` | 810x230 (cover) |
| `ui_mainmenu_card_01` | `Docs/art/ui/mainmenu/src/ui_mainmenu_card_01.svg` | `132 190 816 720` | `ui_mainmenu_card_01@2x.png` 1632x1440 | `dd5f9afa43b4739ea15d8c3403a3d29aadadfd7a9ad6b417f33f0945fa0a9cc0` | 680x600 (cover) |

Los rasters aprobados viven en `Docs/art/ui/mainmenu/approved/`. Ninguno contiene texto: los 6
labels son TMP nuevos en Unity (`MATCH BALLANCE`, `EQUILIBRA LAS BOLAS`, `PLAY`, `SHOP`,
`BALLPASS`, `SETTINGS`).

## Piezas construidas (`Assets/Art/UI/MainMenu/`)

| id | px | GUID (contrato 8-4-4-4-12) | GUID .meta (32 hex) | sha256 construido |
|---|---|---|---|---|
| `ui_mainmenu_bg_01` | 1080x1920 | `2fe3b924-1779-f53f-3bf9-7e000ad1b1df` | `2fe3b9241779f53f3bf97e000ad1b1df` | `91f701ef6a4be0f7e428f5e5e84194a08f77531b16831fa229a54a969c81468a` |
| `ui_mainmenu_title_01` | 810x230 | `7a7aebc4-89a6-1657-5018-2cc483510e0e` | `7a7aebc489a6165750182cc483510e0e` | `15d6e9f1cdc9cfecb3fc98de596d47dc3e99ae379aa10d9d1b3634e565f4f3fd` |
| `ui_mainmenu_card_01` | 680x600 | `dbb1744a-ff3d-f388-487a-4d36d6bd883b` | `dbb1744aff3df388487a4d36d6bd883b` | `0a9666f2d646e4067726cbd6613e3d51d88c149d50fa1a6240471edcae0fd3b2` |
| `ui_mainmenu_btn_play_01` | 400x168 | `6635985b-f8c3-43b1-d5ed-b5ad07705288` | `6635985bf8c343b1d5edb5ad07705288` | `9d6ff8f53a0164de40f8e390ca2db83c995ef65d2c90af55c1550ae2328cd15c` |
| `ui_mainmenu_btn_shop_01` | 400x175 | `a420ca45-f35a-7c73-8738-9fb008145e80` | `a420ca45f35a7c7387389fb008145e80` | `f1dc883b135874b1aecde6567d65da522da00fe07e3d15ca49bbc26ceaa9e2b3` |
| `ui_mainmenu_btn_ballpass_01` | 400x167 | `ee99df79-e4be-83f4-e38a-cc9b2a252f31` | `ee99df79e4be83f4e38acc9b2a252f31` | `46c7148c551aa7490bfb3d0e4205c62d964e14eea789f8ebac43fc3c6aa24910` |
| `ui_mainmenu_btn_settings_01` | 400x175 | `84665398-30cc-8f69-a4bf-eaab2b954cfa` | `8466539830cc8f69a4bfeaab2b954cfa` | `b11b507926d25cb11ee3ceb174f22706748910ffc91f5700685e11aae3f87921` |

GUID deterministico = `md5("darkvoid.screenkit/v1:mainmenu:<piece_id>")`.

## Previews publicados en `v18/`

| Archivo | px | Contenido | sha256 |
|---|---|---|---|
| `mainmenu_composed_preview.png` | 1080x1920 | Render Chrome headless de `Docs/art/ui/menu.svg` completo (textos de referencia del concepto) | `ad652380fb072505c912b4e7a5443f40b25e46197d40e996871a5b29f1d73276` |
| `mainmenu_title_preview_2x.png` | 1944x552 | Copia byte-identica del raster aprobado `ui_mainmenu_title_01@2x.png` (placa oscura, sin texto) | `95bb6ba5443c0f62a5f4585a96568c358870c7de37d9911066d5bdc74a593c2e` |
| `mainmenu_card_preview_2x.png` | 1632x1440 | Copia byte-identica del raster aprobado `ui_mainmenu_card_01@2x.png` (card magenta + 3 bolas + pill, sin texto) | `dd5f9afa43b4739ea15d8c3403a3d29aadadfd7a9ad6b417f33f0945fa0a9cc0` |

Estado de las piezas: **aprobado** (`maintainer (auto-delegated)`, 2026-12-17). Ledger:
`Docs/art/deliveries-ui-v1.csv`, manifiesto: `Docs/art/screens/mainmenu.build.json`.
