# v56-logo-match-b — Variantes de Match B (candidatos Layer, img2img)

- Cambio: `game-logo` (exploracion `sdd/explore/game-logo-store-screens`, #4851). Wave de
  **revision de candidatos**: el usuario eligio **Match B** de la ronda 3
  (`Docs/art/evidence/concepts/v55-logo-match/match_candidate_b_9bd48a29.jpg`, file_id
  `9bd48a29-d5c3-4556-abfb-8fc9e3187842`) y pidio "algunas mas para ver otras variantes de esa".
- Fecha: 2026-12-20. Repo `D:/Unity/MatchBall`, rama `main`.
- No toca `Docs/art/screens/*.md`, `Assets/`, contratos, gates ni ledger.

## Presupuesto y trazabilidad Layer

- Workspace: `f961d473-cc56-4193-aad7-e2a65c0d24f4` (`curious-scrupulous-guan`).
- Reference set de estilo: `9c9955ea-f521-4fe1-b43e-9f11f699709d` (`matchballance-style-v1`,
  LoRA sobre `flux`, `weight 1.0`; `lora_applied: true`, sin degradacion).
- Base model: `flux` (FLUX.1 [dev]). Guidance: `init_image` = Match B original
  `9bd48a29-d5c3-4556-abfb-8fc9e3187842` (el archivo ya estaba en el workspace; sin upload).
- **Gasto de esta wave: 6.8 CU reales** (2 corridas `run_model` x 4 variantes = 3.4 + 3.4;
  `actual_price_creative_units` 3.4 en cada una; sin `parameters_adjusted`).
  Balance del workspace: **245.03363 -> 238.23363 CU** (verificado con `get_workspace`).
- Salida: PNG 1024x1024 RGB (con `init_image` flux devolvio PNG; las corridas solo-texto dieron JPEG).

## Base — img2img con el prompt original (4)

- `inference_id`: `44304fa7-f475-45c4-9b7f-310c549fa3a2`
- `session_id`: `32e019e1-a3ad-4441-b4e8-6c0d9840e7a9`
  (<https://layer.ai/curious-scrupulous-guan/sessions/32e019e1-a3ad-4441-b4e8-6c0d9840e7a9>)
- Parametros: `base_model_id "flux"`, `aspect_ratio "1:1"`, `batch_size 4`,
  `guidance_files [{"file_id":"9bd48a29-d5c3-4556-abfb-8fc9e3187842","type":"init_image"}]`.
- Prompt exacto (mismo de Match B en v55):

> Mobile game app icon emblem: two glossy round balls side by side that fit together like matching puzzle pieces: the left ball is hot magenta (#EC0E4D) with an orange (#F17B10) zigzag cut, the right ball is teal (#09A9B0) with a matching orange zigzag edge, clicking together at the center with a thin bright bone-white (#C6BBBE) seam and a small orange spark where they meet; thick deep-ink (#1A0E10) outlines, bright bone gloss highlights, small liquid droplets and colorful confetti sparkles around them, deep plum (#46324F) background. Bold flat vector style, thick ink outlines, flat fills, clean bold simple silhouette, centered, generous empty margin for an adaptive icon safe zone. No face, no character, no text, no letters, no frame, no border.

| Candidato | Archivo | asset id (file_id) | sha256 | Observacion |
|---|---|---|---|---|
| A | `matchb_base_a_3edce65d.png` | `3edce65d-a6c2-43b8-bfff-b73099ba457d` | `95d9d3cb07c9b789ffd43469d6161463c198684f8f99c038a053437cb5043d88` | Match B mas grande y limpia: magenta con mancha naranja/violeta, teal con brillo bone, broche naranja al centro, gotas. Sin caras. |
| B | `matchb_base_b_1dce944f.png` | `1dce944f-2529-41ff-9086-cf66951d5a99` | `186b6d0d3c21890162466bd9b86cb830a48261da5d4a24647d1d46c6b0a73075` | Casi identica a la original; variacion sutil de manchas. Sin caras. |
| C | `matchb_base_c_57ac3eed.png` | `57ac3eed-bfa1-4209-b314-83f48cfc519e` | `530faa61c5cf6c8276461226cc5e270fd97289807f07d3e7aadc275246588279` | Igual pero con un disco naranja gloss extra en el centro del broche. Sin caras. |
| D | `matchb_base_d_da729482.png` | `da729482-19d8-46bc-a9a2-7d40762856da` | `de9313a5e6bdb30fc9e8d87e496ca65a75bbd10f564555c7df1fd2a40b985be7` | Broche naranja mas estrellado, mas gotas y confeti; manchas violetas/bone. Sin caras. |

## Alt — img2img con prompt variante (4)

- `inference_id`: `a95c8a09-f83c-4d52-b973-03c61815f2f1`
- `session_id`: `a9c22c7d-6cb7-437b-8789-1fb3a3deb7b2`
  (<https://layer.ai/curious-scrupulous-guan/sessions/a9c22c7d-6cb7-437b-8789-1fb3a3deb7b2>)
- Parametros: `base_model_id "flux"`, `aspect_ratio "1:1"`, `batch_size 4`,
  `guidance_files [{"file_id":"9bd48a29-d5c3-4556-abfb-8fc9e3187842","type":"init_image"}]`.
- Prompt exacto (variante):

> Mobile game app icon emblem: two glossy round balls, hot magenta (#EC0E4D) and teal (#09A9B0), snugly joined by a chunky orange (#F17B10) zigzag liquid clasp shaped like interlocking puzzle teeth between them, orange paint dripping from the clasp, thick deep-ink (#1A0E10) outlines, bright bone-white (#C6BBBE) moon-shaped gloss highlights on each ball, magenta and teal confetti sparks and small droplets around, deep plum (#46324F) background. Bold flat vector style, thick ink outlines, flat fills, clean bold simple silhouette, centered, generous empty margin for an adaptive icon safe zone. No face, no character, no text, no letters, no frame, no border.

| Candidato | Archivo | asset id (file_id) | sha256 | Observacion |
|---|---|---|---|---|
| A | `matchb_alt_a_4b2e5ef4.png` | `4b2e5ef4-9974-459a-89a3-05ccd0e1598d` | `14f4d52a6ee805aaacc6fc3b01ef14813e166e815567633d86d437c7d8312c8e` | Trae caritas (ojos y boca) en ambas bolas; rompe "sin personaje". |
| B | `matchb_alt_b_fc78919b.png` | `fc78919b-75f0-409d-9243-c7dcd1897441` | `390bf71509efab9d6da14ad63787248a60be393033606bf64cdd7796237dd928` | Caritas minimas (ojos cerrados y sonrisa); rompe "sin personaje". |
| C | `matchb_alt_c_2f92afa9.png` | `2f92afa9-9039-467b-89f7-1b472532542d` | `3baafbfc528d4360a04f6c125ca69ffb2c9f8731fb4e4f0c1424e8def70356e4` | Cara sonriente grande en la teal y ojito en la magenta; rompe "sin personaje". |
| D | `matchb_alt_d_9dc337ab.png` | `9dc337ab-94b3-45d5-b21a-641c66417c13` | `a5db412a2192cd3cafc8b15381138224dbdaea501874391ec33412fec4184b5b` | Sin caras: magenta con mancha naranja gloss, teal con brillo bone, broche naranja y goteo naranja/magenta. |

## Referencia incluida

- `matchb_original_9bd48a29.jpg` = copia byte a byte de
  `Docs/art/evidence/concepts/v55-logo-match/match_candidate_b_9bd48a29.jpg` (JPEG 1024x1024,
  sha256 `c83787cfe270d4e770d2aa56890c3e50e1162038941297360cb5f900912edc32`), el Match B elegido.

## Pagina y publicacion

- Pagina de la wave: <https://luisplata.github.io/MatchBall/v56-logo-match-b/index.html>
- Galeria general: <https://luisplata.github.io/MatchBall/?v=56>
- Candidatos en PNG (salida directa de Layer), sin post-proceso; copia byte a byte de
  `media.app.layer.ai`.
- Commit `docs(ui): wave v56-logo-match-b match B variants` + push a `main`
  (`.github/workflows/pages.yml`).
