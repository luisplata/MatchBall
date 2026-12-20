# v47 — Candidatos de logo (game-logo): emblema/icono + wordmark generados en Layer

- Cambio: `game-logo` (exploracion `sdd/explore/game-logo-store-screens`, #4851). Sin SDD de
  pantalla todavia: esta wave es solo **revision de candidatos** para que el cliente/usuario
  elija uno. No toca `Docs/art/screens/*.md`, `Assets/`, contratos, gates ni ledger.
- Fecha: 2026-12-20. Repo `D:/Unity/MatchBall`, rama `main`.

## Presupuesto y trazabilidad Layer

- Workspace: `f961d473-cc56-4193-aad7-e2a65c0d24f4` (`curious-scrupulous-guan`).
- Reference set de estilo: `9c9955ea-f521-4fe1-b43e-9f11f699709d` (`matchballance-style-v1`,
  LoRA sobre `flux`, `weight 1.0`; `lora_applied: true`, sin degradacion).
- Base model: `flux` (FLUX.1 [dev]). Sin guidance files.
- **Presupuesto: 6.8 CU reales** (2 corridas `run_model` x 4 variantes = 3.4 CU + 3.4 CU;
  estimado 3.4 + 3.4; sin `parameters_adjusted`).
  Balance del workspace: **285.83363 -> 279.03363 CU** (verificado con `get_workspace`).
- Nota: los modelos con mejor render de texto (`nano-banana-3`, `seedream-5.5`,
  `gpt-image-2.6-flare`, etc.) se estimaron (8-27 CU por 4 variantes) y su LoRA es
  incompatible (`mapped_asset_count` como referencias); se mantuvo `flux` + LoRA por
  consistencia de estilo y costo.

## Lote 1 — Emblema / icono de app (1024x1024, sin texto)

- `inference_id`: `ef18802d-cd5d-484e-896e-2e303ab8d344`
- `session_id`: `ecb4634c-d0b1-4765-ae69-f8e33caeb738`
  (<https://layer.ai/curious-scrupulous-guan/sessions/ecb4634c-d0b1-4765-ae69-f8e33caeb738>)
- Parametros: `base_model_id "flux"`, `aspect_ratio "1:1"`, `batch_size 4`.
- Prompt exacto:

> Mobile game app icon emblem for a puzzle game called MatchBallance, bold flat vector style. Centered symbol on a deep ink-plum background (#1A0E10 to #46324F): two glossy round balls, one hot magenta (#EC0E4D) and one teal (#09A9B0), each with a thick ink-black outline and a bright bone-white (#C6BBBE) gloss highlight, balanced on a tilted bone-colored seesaw beam with an orange (#F17B10) liquid splash ring behind them. Thick ink outlines, flat fills, liquid splats, star sparkles, high contrast, clean simple silhouette, generous empty margin around the symbol for an adaptive icon safe zone. No text, no letters, no numbers, no face, no character, no scenery, no frame, no border.

| Candidato | Archivo | asset id (file_id) | px | sha256 | Observacion |
|---|---|---|---|---|---|
| A | `emblem_candidate_a_378d60da.jpg` | `378d60da-cd4e-4e37-8582-ac2e856a04f4` | 1024x1024 RGB JPEG | `3da1235be8950ce7d7f7d15b172d9333eff29e2a85fa1be8ac4266448d4b33bf` | Dos bolas (magenta manchada; teal con carita) sobre balancin oscuro, charco naranja/magenta; marco oscuro fino y marca circular minima abajo-derecha. |
| B | `emblem_candidate_b_5d20b47f.jpg` | `5d20b47f-06ee-4056-bb51-8811074be354` | 1024x1024 RGB JPEG | `d1ac3dd83a54c85d82c7f4845f6d1fd9e30fc39e1da2aed063da3107d4f8a41e` | Icono redondeado (esquinas blancas): dos bolas personaje con caritas, balancin naranja, splats/estrellas. |
| C | `emblem_candidate_c_8eb8b15f.jpg` | `8eb8b15f-a494-4d50-a86c-b709157bb432` | 1024x1024 RGB JPEG | `362d057d0bd7f1d2eae6f1e6fc8ddcbba90485429d4373004c956d95a074fce9` | Bola magenta con carita + bola teal con pelo/llamas y carita, balancin naranja, charco magenta. |
| D | `emblem_candidate_d_8dbe4b98.jpg` | `8dbe4b98-8f78-460c-ad20-aa09ecd31c0a` | 1024x1024 RGB JPEG | `f499b1a15a1fd40ead797b75f6585f93d67d3f784fffa1d2f82ef8cf8f636be8` | Dos bolas de vidrio sin caras sobre balancin naranja con base y explosion de tinta; nubes en las esquinas. |

## Lote 2 — Wordmark "MATCHBALLANCE" (1024x1024)

- `inference_id`: `588fc771-5332-4c82-b911-217dfa119116`
- `session_id`: `56c9abf6-f842-4c34-ab36-1e5d84966778`
  (<https://layer.ai/curious-scrupulous-guan/sessions/56c9abf6-f842-4c34-ab36-1e5d84966778>)
- Parametros: `base_model_id "flux"`, `aspect_ratio "3:2"` (flux devolvio **1024x1024**),
  `batch_size 4`.
- Prompt exacto:

> Mobile game logo wordmark for a puzzle game, the title "MATCHBALLANCE" in one word, large chunky rounded cartoon lettering centered horizontally: letters in hot magenta (#EC0E4D), tangerine orange (#F17B10) and teal (#09A9B0) with thick deep-ink (#1A0E10) outlines, bone-white (#C6BBBE) gloss highlights and a chunky ink drop shadow; a glossy striped ball sits above the lettering as the brand mark, small liquid splash blobs and star sparkles around the word, deep plum (#46324F) background. Bold flat vector style, clean legible lettering, horizontal centered lockup. No other text, no frame, no border, no character.

| Candidato | Archivo | asset id (file_id) | px | sha256 | Observacion |
|---|---|---|---|---|---|
| A | `wordmark_candidate_a_011d3195.jpg` | `011d3195-0cdf-4b9f-9410-29fd0403427c` | 1024x1024 RGB JPEG | `a66d4a468d08bfd4026807f562c9e5c89d824f9bd97fe431763bb79d945ea233` | "MATCH" naranja + "BALLANCE" teal, una palabra, legible; bola-splash detras de BALL y bola arriba; halo circular plum. **Texto correcto.** |
| B | `wordmark_candidate_b_9684956f.jpg` | `9684956f-0891-4109-a2f4-ac90baaf5bc0` | 1024x1024 RGB JPEG | `9b387ed86d409f2574266ddbd2652f4a94ee42831c44d470809ab2003db53fb2` | Letras deformadas por los splats; no se lee la palabra. **Ilegible.** |
| C | `wordmark_candidate_c_560ca638.jpg` | `560ca638-c3f9-43be-9cb1-77922b5e927c` | 1024x1024 RGB JPEG | `14f4ecdf0821e6d6db989c5cf31aa0cd59a3b911e43a3f1f917a9fffe8ff59e8` | Dice "MALLANCE" (faltan MATCHB). **Texto incorrecto.** |
| D | `wordmark_candidate_d_be988ebf.jpg` | `be988ebf-d515-42b6-90c4-ed55af1c79cf` | 1024x1024 RGB JPEG | `631890def7ee7735a63a4cb33517f7ddd9bc022a7f866ae6a228ce4e07612056` | Lockup en dos lineas: "MATCH" naranja grande + "Ballance" en script teal; bola arriba y bola-punto. **Texto correcto** (dos palabras). |

## Referencia incluida

- `current_app_icon_512.png` = copia byte a byte de
  `Docs/release/assets/store-icon-512.png` (512x512 RGBA, sha256
  `2f49c5df5cae848547c80b7ca982c620bb118eb99b99522e28e068cd23b850b4`), el icono actual de
  cumplimiento (verde #22B14C + circulos rojo/azul). Solo comparacion en la pagina.

## Pagina y publicacion

- Pagina de la wave: <https://luisplata.github.io/MatchBall/v47/index.html>
- Galeria general: <https://luisplata.github.io/MatchBall/?v=47>
- Candidatos en JPEG (salida directa de Layer), sin post-proceso; los `.jpg` son los
  originales byte a byte descargados de `media.app.layer.ai`.
- Commit `docs(ui): wave v47 game logo candidates` + push a `main` (`.github/workflows/pages.yml`).
