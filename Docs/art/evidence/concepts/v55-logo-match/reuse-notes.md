# v55-logo-match — Ronda 3 de logo: dos bolas haciendo match (candidatos Layer)

- Cambio: `game-logo` (exploracion `sdd/explore/game-logo-store-screens`, #4851). Wave de
  **revision de candidatos** (ronda 3) pedida por el usuario: "otra tanda donde aparezcan dos
  bolas haciendo match". No toca `Docs/art/screens/*.md`, `Assets/`, contratos, gates ni ledger.
- Fecha: 2026-12-20. Repo `D:/Unity/MatchBall`, rama `main`.
- Rondas previas: `Docs/art/evidence/concepts/v47/` (dos bolas sobre balancin + wordmark) y
  `Docs/art/evidence/concepts/v50-logo/` (monograma M, una bola gloss, wordmark).

## Presupuesto y trazabilidad Layer

- Workspace: `f961d473-cc56-4193-aad7-e2a65c0d24f4` (`curious-scrupulous-guan`).
- Reference set de estilo: `9c9955ea-f521-4fe1-b43e-9f11f699709d` (`matchballance-style-v1`,
  LoRA sobre `flux`, `weight 1.0`; `lora_applied: true`, sin degradacion).
- Base model: `flux` (FLUX.1 [dev]). Sin guidance files. Salida: JPEG 1024x1024 RGB.
- **Gasto de esta wave: 10.2 CU reales** (3 corridas `run_model` x 4 variantes = 3.4 + 3.4 + 3.4;
  `actual_price_creative_units` 3.4 en cada una; sin `parameters_adjusted`).
  Balance del workspace: **255.23363 -> 245.03363 CU** (verificado con `get_workspace`).

## A — Dos bolas chocando con chispa (1024x1024, sin texto)

- `inference_id`: `446c364c-e9d6-4346-b05b-2f62937b682f`
- `session_id`: `ff970ddc-5713-4046-89c7-25b0cdb60c83`
  (<https://layer.ai/curious-scrupulous-guan/sessions/ff970ddc-5713-4046-89c7-25b0cdb60c83>)
- Parametros: `base_model_id "flux"`, `aspect_ratio "1:1"`, `batch_size 4`.
- Prompt exacto:

> Mobile game app icon emblem: two glossy round balls, one tangerine orange (#F17B10) with flat magenta (#EC0E4D) liquid swirls and one teal (#09A9B0) with orange swirls, colliding face to face in mid-air in the center and touching at one point where a bright orange-and-bone star spark bursts between them; both balls have thick deep-ink (#1A0E10) outlines, bright bone-white (#C6BBBE) gloss highlights, small liquid droplets, star sparkles and magenta/teal paint splashes around them, deep plum (#46324F) background. Bold flat vector style, thick ink outlines, flat fills, clean bold simple silhouette, centered, generous empty margin for an adaptive icon safe zone. No face, no character, no text, no letters, no numbers, no frame, no border.

| Candidato | Archivo | asset id (file_id) | sha256 | Observacion |
|---|---|---|---|---|
| A | `collide_candidate_a_72c7a95b.jpg` | `72c7a95b-b0e2-4987-9034-914be33c2a2d` | `9927aa15acacc87b33aa539511aa622f87cefe52ffe1e8a4ff81a8fc1ae7ed67` | Bolas dentro de aros oscuros (naranja/violeta y teal/violeta) con estallido amarillo-naranja; salpicaduras; halo plum. Traen caritas (ojos simples). |
| B | `collide_candidate_b_20b28b9e.jpg` | `20b28b9e-c082-484a-b768-08d83d7a733d` | `ce3c8edbc70ed329cf60537b73b0cf16d42241f93bc04af88ce5cc5887710cb6` | Bola naranja/magenta izq. y teal/naranja der. con contorno tinta, chispa amarilla-naranja al centro; caras minimas (ojos cerrados). |
| C | `collide_candidate_c_ca8d2397.jpg` | `ca8d2397-6553-4372-9f88-399028e1b30a` | `d8496462617664abb3ec0bac1c45fa4a5891ec59b1f73023fe0b245f22271fd0` | Bola naranja en aro magenta y bola teal/violeta con caritas sonrientes, estallido al centro; fondo plum. |
| D | `collide_candidate_d_aee8c9d7.jpg` | `aee8c9d7-e7ac-438c-95c8-5617be68ad25` | `a5c06720ddf235e64f34d57889a595ca5b55a77751078ea17c6fbea767bc8e51` | Formato icono redondeado (esquinas blancas): bolas teal/naranja y magenta/naranja chocando con estallido y salpicaduras; caritas (ojos). |

## B — Dos bolas encajando como piezas (1024x1024, sin texto)

- `inference_id`: `7bcde914-3f8d-407c-b0ed-990e25184a5b`
- `session_id`: `3d978cb4-e85c-4dc3-a81d-3b1ce991ca5a`
  (<https://layer.ai/curious-scrupulous-guan/sessions/3d978cb4-e85c-4dc3-a81d-3b1ce991ca5a>)
- Parametros: `base_model_id "flux"`, `aspect_ratio "1:1"`, `batch_size 4`.
- Prompt exacto:

> Mobile game app icon emblem: two glossy round balls side by side that fit together like matching puzzle pieces: the left ball is hot magenta (#EC0E4D) with an orange (#F17B10) zigzag cut, the right ball is teal (#09A9B0) with a matching orange zigzag edge, clicking together at the center with a thin bright bone-white (#C6BBBE) seam and a small orange spark where they meet; thick deep-ink (#1A0E10) outlines, bright bone gloss highlights, small liquid droplets and colorful confetti sparkles around them, deep plum (#46324F) background. Bold flat vector style, thick ink outlines, flat fills, clean bold simple silhouette, centered, generous empty margin for an adaptive icon safe zone. No face, no character, no text, no letters, no frame, no border.

| Candidato | Archivo | asset id (file_id) | sha256 | Observacion |
|---|---|---|---|---|
| A | `match_candidate_a_ddb5cab2.jpg` | `ddb5cab2-4e33-4468-942c-2020390873ce` | `4f26d9218e330f5cef771cd02e4cb942997762129e24fa3311784fd0f6c48d62` | Bola magenta izq. y teal der. con contorno tinta, unidas por estrella/estallido naranja al centro y gotas; halo circular plum. Sin caras. |
| B | `match_candidate_b_9bd48a29.jpg` | `9bd48a29-d5c3-4556-abfb-8fc9e3187842` | `c83787cfe270d4e770d2aa56890c3e50e1162038941297360cb5f900912edc32` | Dos bolas con contorno tinta grueso unidas por salpicadura naranja tipo pieza encajada al centro; gotas; fondo plum. Sin caras. |
| C | `match_candidate_c_bde360c6.jpg` | `bde360c6-51a3-4665-bb7d-bf1f053d783c` | `68a063b4e552c4804821aac3a8e8f70bdaf9a2a82328caa7bf6c33772a7a4e08` | Bolas magenta/violeta y teal chocando con estallido naranja grande al centro y gotas; halo plum. Sin caras. |
| D | `match_candidate_d_4afe6ebb.jpg` | `4afe6ebb-1a22-4cea-b5d1-2c43cd1c252c` | `f74969688ef9ad7f8b4e761b951d2325eb0919064a2ec1dbd7517669b073a5cc` | Bolas magenta y teal con caritas sonrientes chocando con salpicadura naranja; viola "sin personaje". |

## C — Wordmark "MATCHBALLANCE" con dos bolas haciendo match (1024x1024)

- `inference_id`: `0224380a-a8f1-4206-9771-5d5b2e225112`
- `session_id`: `0aed5358-4871-4b8c-9831-b8e53b29f2ae`
  (<https://layer.ai/curious-scrupulous-guan/sessions/0aed5358-4871-4b8c-9831-b8e53b29f2ae>)
- Parametros: `base_model_id "flux"`, `aspect_ratio "1:1"`, `batch_size 4`.
- Prompt exacto:

> Mobile game logo title, the word "MATCHBALLANCE" in one single word in huge ultra-bold chunky bubble letters: glossy tangerine orange (#F17B10) letters with thick deep-ink (#1A0E10) outlines, bone-white (#C6BBBE) top gloss highlights and a hot magenta (#EC0E4D) chunky drop shadow; above the middle of the word two glossy balls, one orange and one teal (#09A9B0), bump into each other with a bright orange-and-bone star spark and liquid splashes bursting where they touch; magenta and teal paint splashes behind the lettering, deep plum (#46324F) background. Flat vector arcade logo style, clean correct legible lettering, centered horizontal lockup. No other text, no frame, no border, no character.

| Candidato | Archivo | asset id (file_id) | sha256 | Observacion |
|---|---|---|---|---|
| A | `wordmark_candidate_a_cedfbd11.jpg` | `cedfbd11-304f-42fc-8f8c-2faaf7db4a92` | `e289490c1f5f12c711e18adb5f1c0fbb5e0d7e62d82254286568c10b652e3713` | "MATCHBALLANCE" en una palabra, legible, naranja con contorno teal/violeta; dos bolas (naranja y magenta) arriba al centro con splash. **Texto correcto.** |
| B | `wordmark_candidate_b_e7e5b732.jpg` | `e7e5b732-776a-41f5-bad6-a413e7bbe127` | `67d2ab3203efa893aa477febbd8cf8a58e0453b952852450b926425b624f9c83` | Se lee "MATCH ... NCE": el bloque de bolas tapa "BALLA"; palabra incompleta. **Texto incorrecto.** |
| C | `wordmark_candidate_c_2dc5f9a1.jpg` | `2dc5f9a1-9918-430a-98ca-b9a645b40b34` | `410ac82c9f3f306f043a1291e9a15a8dcaca88df60844e5b893e2a0152ef6025` | "Match" arriba (la "t" es el estallido de la colision) + "BALLANCE" abajo; bola magenta izq. y teal der. Legible; la "t" de Match queda sustituida por el estallido. |
| D | `wordmark_candidate_d_c22bc136.jpg` | `c22bc136-56be-4f6f-9ba8-d79d57d3cf87` | `c7c6c661b3ffff9cb04b698630ef124a8ed09c8043cd5e43345373a74677a55a` | "MATCH" arriba + "BALLANCE" abajo, limpio; dos bolas (naranja y teal) chocando arriba al centro con chispa; splash magenta/teal. **Texto correcto.** |

## Pagina y publicacion

- Pagina de la wave: <https://luisplata.github.io/MatchBall/v55-logo-match/index.html>
- Galeria general: <https://luisplata.github.io/MatchBall/?v=55>
- Candidatos en JPEG (salida directa de Layer), sin post-proceso; copia byte a byte de
  `media.app.layer.ai`.
- Commit `docs(ui): wave v55-logo-match two balls match candidates` + push a `main`
  (`.github/workflows/pages.yml`).
