# v54 — GameOptions: produccion aprobada (Screen Kit v1.4)

- Cambio SDD: `gameoptions` (pantalla `gameoptions`, `art_dir "GameOptions"`, escena
  `Assets/Scenes/MainMenu.unity`, panel `Canvas/GameOptions` GO `1145341975` / RT
  `1145341976`). Fecha: 2026-12-20. Rama `main`. Wave v54 (produccion; v53 = concepto
  compuesto, v52 ocupada por `pvp-result`, v55-verify = capturas reales).
- Presupuesto: **0 CU** (`estimated_cu 0`, `cap_cu 0`, `spent_cu 0`); sin llamadas Layer.
  7 piezas: 1 backdrop composite (copia byte-identica de `Docs/art/ui/bg/bg1.jpg`, sha256
  `238e61942785554e9ddd7aa1e5335788c4d33f206fea17d06ded2d624911339b`, 1088x1920) + 2 pills
  composite (copias byte-identicas de `Docs/art/ui/btn/norm/orange.png` sha256
  `dd631abdabb0b313cde55c32d81eab635e7c0560e8f98e32861514f2c973b169` y `norm/teal.png` sha256
  `7671e3338bbbb77048d346e120ea8c3019707a7eb54d67d0b2a4f7f78aeec466`, 500x210) + 4 SVG
  rasterizados @2x con Google Chrome 159.0.8154.112 headless (0 CU).
- Aprobacion: `maintainer (auto-delegated)`, **2026-12-20** por pieza. Contrato:
  `Docs/art/screens/gameoptions.md` (7 piezas, 7 nodos, 170 `preserve_docs`, 16 probes).
  Concepto: <https://luisplata.github.io/MatchBall/v53/index.html>.

## Contenido (copias byte a byte del aprobado en `Docs/art/ui/gameoptions/approved/`)

| Archivo v54 | Pieza | px entrega | @2x / fuente | GUID | sha256 |
|---|---|---|---|---|---|
| `gameoptions_backdrop_preview.png` | `ui_gameoptions_backdrop_01` | 1080x1920 opaco | jpg bg1 1088x1920 (preview = conversion PNG del jpg aprobado; el sha de abajo es el del jpg aprobado) | `de8e44ec-966e-2a97-dd25-ea31571e4ccc` | `238e61942785554e9ddd7aa1e5335788c4d33f206fea17d06ded2d624911339b` |
| `gameoptions_title_preview_2x.png` | `ui_gameoptions_title_01` | 760x148 cutout | SVG 1520x296 | `eadfc693-8309-624f-e364-f5ab2a37574b` | `82159b3578f05c11bd346a9f8b12ebc4e8d883d9092367bf9ef034c3970e4a9c` |
| `gameoptions_card_single_preview_2x.png` | `ui_gameoptions_card_single_01` | 820x480 cutout | SVG 1640x960 | `dce3614f-1f53-7a55-787f-78461d441392` | `fcf09d8aaf3c48e0736b424eed3a149e0410e07d639df73038125ddd6d3e62d3` |
| `gameoptions_card_multi_preview_2x.png` | `ui_gameoptions_card_multi_01` | 820x480 cutout | SVG 1640x960 | `190a3235-7c89-eda4-6924-b17b80c9dd6b` | `13d7bb758d664d4932e55f4bace6900183af6824b6c78825849519ce3cc5eda5` |
| `gameoptions_btn_play_single_preview.png` | `ui_gameoptions_btn_play_single_01` | 340x143 cutout | png norm/orange 500x210 | `ec2a80d1-61ef-41f8-38dd-c6f20ce48c6e` | `dd631abdabb0b313cde55c32d81eab635e7c0560e8f98e32861514f2c973b169` |
| `gameoptions_btn_play_multi_preview.png` | `ui_gameoptions_btn_play_multi_01` | 340x143 cutout | png norm/teal 500x210 | `80fdee4a-bcee-cd4d-ea6b-7530dc8f1e11` | `7671e3338bbbb77048d346e120ea8c3019707a7eb54d67d0b2a4f7f78aeec466` |
| `gameoptions_btn_back_preview_2x.png` | `ui_gameoptions_btn_back_01` | 215x95 cutout | SVG 430x190 | `54bd2c22-de88-5c43-5c00-378c996778f9` | `7949c70069f32292dc4ea84e2c7443de706f255ece928e94ddd8b4bfc7679501` |

- `gameoptions_backdrop_preview.png` es una conversion PNG (1088x1920) del jpg aprobado
  `ui_gameoptions_backdrop_01.jpg` (el jpg no se renombra a .png para no publicar un JPEG con
  extension PNG); las otras 6 previews son copias byte a byte del archivo aprobado.
- Los `review_url` del contrato apuntan a `https://luisplata.github.io/MatchBall/v54/<archivo>`.
- Tras `python tools/art/build_screen.py --screen gameoptions` (P2a): 7 PNG + 7 `.meta` en
  `Assets/Art/UI/GameOptions/` (GUID `md5("darkvoid.screenkit/v1:gameoptions:<id>")`),
  manifiesto `Docs/art/screens/gameoptions.build.json` y 7 filas nuevas en
  `Docs/art/deliveries-ui-v1.csv`; segunda corrida `0 writes`.
- Sin retiro v1: `Container` legacy (`859516042`) queda inactivo con su subarbol y refs
  (`title.png`, `VS.png`, `Button_UI.png`, `group.png`, personajes); `BG.jpeg` sigue en
  Heroes/Profile/Instruccions/BallPass/Game/ExampleToPass (refs en MainMenu 4 -> 3).
- Fuentes: `Docs/art/ui/gameoptions/src/`; approved: `Docs/art/ui/gameoptions/approved/`.
