# v53 — GameOptions: concepto compuesto (Screen Kit v1.4)

- Cambio SDD: `gameoptions` (pantalla `gameoptions`, `art_dir "GameOptions"`, escena
  `Assets/Scenes/MainMenu.unity`, panel `Canvas/GameOptions` GO `1145341975` / RT
  `1145341976`). Fecha: 2026-12-20. Rama `main`. Wave v53 (concepto compuesto; la wave v52
  esta ocupada por `pvp-result`).
- Sin concepto previo aprobado para esta pantalla: la referencia contractual es esta
  composicion **v53** (`gameoptions_concept_900x1900.png`), generada con Pillow a partir del
  backdrop `bg1` simulado con el fitter `EnvelopeParent 0.5625` + las 7 piezas de este
  contrato en sus rects + barras bone placeholder en las zonas TMP (sin `<text>` horneado en
  las piezas). Aprobacion: `maintainer (auto-delegated)`, **2026-12-20** por pieza.
- Contrato: `Docs/art/screens/gameoptions.md` (7 piezas, 7 nodos, 170 `preserve_docs`, 36
  docs en `expected_fields`, escaler `[900, 1900, 0]`, 1 estado `gameoptions` x 3 tamanos).
- Presupuesto: **0 CU** (`estimated_cu 0`, `cap_cu 0`, `spent_cu 0`); sin llamadas Layer:
  backdrop = copia byte-identica de `Docs/art/ui/bg/bg1.jpg` (sha256
  `238e61942785554e9ddd7aa1e5335788c4d33f206fea17d06ded2d624911339b`, 1088x1920), pills =
  copias byte-identicas de `Docs/art/ui/btn/norm/orange.png` (`dd631abd...`) y
  `norm/teal.png` (`7671e333...`), 500x210.
- Piezas (GUID = md5 `darkvoid.screenkit/v1:gameoptions:<id>`):

| Pieza | px | @2x / fuente | GUID | sha256 approved |
|---|---|---|---|---|
| `ui_gameoptions_backdrop_01` | 1080x1920 opaco | jpg bg1 (1088x1920) | `de8e44ec-966e-2a97-dd25-ea31571e4ccc` | `238e61942785554e9ddd7aa1e5335788c4d33f206fea17d06ded2d624911339b` |
| `ui_gameoptions_title_01` | 760x148 cutout | SVG 1520x296 | `eadfc693-8309-624f-e364-f5ab2a37574b` | `82159b3578f05c11bd346a9f8b12ebc4e8d883d9092367bf9ef034c3970e4a9c` |
| `ui_gameoptions_card_single_01` | 820x480 cutout | SVG 1640x960 | `dce3614f-1f53-7a55-787f-78461d441392` | `fcf09d8aaf3c48e0736b424eed3a149e0410e07d639df73038125ddd6d3e62d3` |
| `ui_gameoptions_card_multi_01` | 820x480 cutout | SVG 1640x960 | `190a3235-7c89-eda4-6924-b17b80c9dd6b` | `13d7bb758d664d4932e55f4bace6900183af6824b6c78825849519ce3cc5eda5` |
| `ui_gameoptions_btn_play_single_01` | 340x143 cutout | png norm/orange (500x210) | `ec2a80d1-61ef-41f8-38dd-c6f20ce48c6e` | `dd631abdabb0b313cde55c32d81eab635e7c0560e8f98e32861514f2c973b169` |
| `ui_gameoptions_btn_play_multi_01` | 340x143 cutout | png norm/teal (500x210) | `80fdee4a-bcee-cd4d-ea6b-7530dc8f1e11` | `7671e3338bbbb77048d346e120ea8c3019707a7eb54d67d0b2a4f7f78aeec466` |
| `ui_gameoptions_btn_back_01` | 215x95 cutout | SVG 430x190 | `54bd2c22-de88-5c43-5c00-378c996778f9` | `7949c70069f32292dc4ea84e2c7443de706f255ece928e94ddd8b4bfc7679501` |

- Decisiones de copy y cards: unico literal nuevo TMP "SELECT MODE" (46pt bold blanco sobre
  placa ink; ASCII, consistente con el copy ingles de la pantalla y con "SETTINGS" de
  configuracion); se conservan sin tocar `m_text` los 4 TMP existentes ("Single Player",
  "Multiplayer local", "Play" x2). 2 cards de modo sin personajes: CardSingle magenta con
  medallon de 3 bolas (naranja/magenta/teal); CardMulti plum con 2 bolas + badge VS (rayo
  bone, sin letras) y liquidos teal TL/BR. La card muerta "Play With Friends" queda dormida
  en `Container` (`m_IsActive 0`): no se renderiza ni se crea card fantasma.
- Composicion v53: backdrop `bg1` con fitter `EnvelopeParent 0.5625` a 900x1900
  (1068.75x1900, crop lateral) + TitlePlate `(0,640)` 760x148 + CardSingle `(0,255)` 820x480
  + CardMulti `(0,-255)` 820x480 + Play pills 340x143 en `(0,105)` y `(0,-405)` + ButtonBack
  `(0,-670)` 215x95; barras bone placeholder (360x30, 300x26, 420x26, 100x26 x2) en las zonas
  TMP. Todo el contenido interactivo dentro del safe core 900x1600.
- Probes nominales medidos en P1a sobre simulacion de los 3 tamanos (la wave v54 y el
  contrato llevan los rangos finales; P3 los confirma sobre capturas reales):

| # | rect | objetivo | mediana RGB 1900/1600/1950 | fraccion 1900/1600/1950 |
|---|---|---|---|---|
| 1 | `[-348, 727, 24, 14]` | backdrop magenta sup-izq | (156,21,97)/(156,21,97)/(157,21,97) | 0.973/0.982/1.000 |
| 2 | `[-340, 0, 20, 10]` | backdrop plum izq-medio | (44,15,35)/(46,15,36)/(44,15,35) | 1.000/1.000/1.000 |
| 3 | `[40, -775, 20, 10]` | backdrop teal inferior | (25,187,171)/(23,185,171)/(27,183,169) | 0.965/1.000/0.945 |
| 4 | `[432, -23, 24, 14]` | backdrop plum der-medio | (53,18,42)/(44,15,35)/(53,18,42) | 1.000/0.914/1.000 |
| 5 | `[-300, 632, 30, 14]` | title placa ink | (27,15,17) | 1.000 |
| 6 | `[-350, 692, 14, 10]` | title drip teal TL | (12,172,178) | 1.000 |
| 7 | `[-350, 596, 16, 10]` | title drip naranja BL | (246,118,19) | 1.000 |
| 8 | `[-352, 323, 24, 14]` | CardSingle body magenta | (209,27,82) | 1.000 |
| 9 | `[-12, 269, 24, 16]` | CardSingle bola teal | (9,169,176) | 1.000 |
| 10 | `[-116, 247, 24, 16]` | CardSingle bola naranja | (241,123,16) | 1.000 |
| 11 | `[-90, 96, 24, 12]` | Play single pill naranja | (235,100,8) | 1.000 |
| 12 | `[-352, -197, 24, 14]` | CardMulti body plum | (73,48,75) | 1.000 |
| 13 | `[-110, -261, 24, 16]` | CardMulti bola naranja | (241,123,16) | 1.000 |
| 14 | `[86, -259, 24, 16]` | CardMulti bola magenta | (236,14,77) | 1.000 |
| 15 | `[-90, -414, 24, 12]` | Play multi pill teal | (15,155,158) | 1.000 |
| 16 | `[-12, -670, 14, 8]` | ButtonBack asta flecha bone | (226,212,206) | 1.000 |

- Archivos de esta wave: `gameoptions_concept_900x1900.png` (concepto compuesto),
  `gameoptions_pieces_sheet.png` (contacto de las 7 piezas aprobadas sobre plum), este
  `reuse-notes.md` e `index.html`. Produccion en v54; capturas reales en v55-verify;
  evidencia en `Docs/art/verify/gameoptions/README.md`.
