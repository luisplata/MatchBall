# v50-logo — Logo ronda 2: monograma "M", bola gloss y wordmark (candidatos Layer)

- Cambio: `game-logo` (exploracion `sdd/explore/game-logo-store-screens`, #4851). Wave de
  **revision de candidatos** (ronda 2) pedida por el usuario: disenos nuevos, sin atarse al
  icono de compliance (verde #22B14C + dos circulos rojo/azul, usado solo para pasar
  revisiones) ni al wordmark cian previo. No toca `Docs/art/screens/*.md`, `Assets/`,
  contratos, gates ni ledger.
- Fecha: 2026-12-20. Repo `D:/Unity/MatchBall`, rama `main`.
- Ronda 1 (dos bolas sobre balancin, 4 emblemas + 4 wordmarks): `Docs/art/evidence/concepts/v47/`.

## Presupuesto y trazabilidad Layer

- Workspace: `f961d473-cc56-4193-aad7-e2a65c0d24f4` (`curious-scrupulous-guan`).
- Reference set de estilo: `9c9955ea-f521-4fe1-b43e-9f11f699709d` (`matchballance-style-v1`,
  LoRA sobre `flux`, `weight 1.0`; `lora_applied: true`, sin degradacion).
- Base model: `flux` (FLUX.1 [dev]). Sin guidance files. Salida: JPEG 1024x1024 RGB.
- **Gasto de esta wave: 10.2 CU reales** (3 corridas `run_model` x 4 variantes = 3.4 + 3.4 + 3.4;
  `actual_price_creative_units` 3.4 en cada una; sin `parameters_adjusted`).
- Balance del workspace: **279.03363** al terminar v47; al cierre de esta wave
  **255.23363** (la diferencia incluye 13.6 CU de otras corridas concurrentes del mismo
  workspace ajenas a esta wave; esta wave gasto 10.2 CU).

## A — Monograma "M" liquido (1024x1024, sin otro texto)

- `inference_id`: `610d60e1-45d7-4ac7-9fa1-74451603d0c0`
- `session_id`: `ab43eb00-c24c-45f9-93e4-706f8770053e`
  (<https://layer.ai/curious-scrupulous-guan/sessions/ab43eb00-c24c-45f9-93e4-706f8770053e>)
- Parametros: `base_model_id "flux"`, `aspect_ratio "1:1"`, `batch_size 4`.
- Prompt exacto:

> Mobile game app icon emblem: a bold monogram of the single letter M built from thick glossy liquid ribbons, the left stroke tangerine orange (#F17B10), the middle V hot magenta (#EC0E4D), the right stroke teal (#09A9B0), each stroke with a thick deep-ink (#1A0E10) outline, bright bone-white (#C6BBBE) gloss highlights and a chunky ink drop shadow; orange, magenta and teal paint splashes and a few star sparkles burst behind the letter, deep plum (#46324F) background. Bold flat vector style, clean simple silhouette, centered with generous empty margin for an adaptive icon safe zone. Only the letter M, no other text, no character, no face, no frame, no border.

| Candidato | Archivo | asset id (file_id) | sha256 | Observacion |
|---|---|---|---|---|
| A | `monogram_candidate_a_d63b2d44.jpg` | `d63b2d44-e040-4689-9b00-16433b3ed957` | `0900882ccb854021c6b4b20001eea3bfda72bb1e51ea0c106698cbb3dac06d3e` | M liquida naranja/magenta/violeta sobre marco cuadrado oscuro; sello rojo minimo abajo al centro (recortable). Fondo violeta. |
| B | `monogram_candidate_b_6aebe471.jpg` | `6aebe471-f400-4408-8474-8fab35bf90b7` | `2e39c04cd83a8d88340e61e9afea66a3053aeb583d37476f46ec9db2c2ec2272` | Icono redondeado (esquinas fuera del radio): M gloss naranja + salpicaduras magenta/teal/violeta; fondo plum. |
| C | `monogram_candidate_c_39415759.jpg` | `39415759-3c78-4661-9468-24bf914264d7` | `a035858aead737d4545b07d0a645666da1406e366d51e8ae81b415a46d385751` | M liquida (trazo izq naranja; trazo der magenta/violeta con teal), gotas; fondo plum; sin marco. |
| D | `monogram_candidate_d_9a17cad8.jpg` | `9a17cad8-30af-4b84-a22e-a81091cb8250` | `81eb9aae69c005582dfb63b05ed9f8914bdcf0fa7c9b869261451381773c03ee` | No es una M: remolino liquido naranja/magenta/teal con forma de corazon/llama; abstracto. |

## B — Una sola bola gloss (1024x1024, sin texto)

- `inference_id`: `24518bc1-baf8-4800-8374-979577fe4c69`
- `session_id`: `fd3e191d-4109-4949-abb9-d67cbf0cb670`
  (<https://layer.ai/curious-scrupulous-guan/sessions/fd3e191d-4109-4949-abb9-d67cbf0cb670>)
- Parametros: `base_model_id "flux"`, `aspect_ratio "1:1"`, `batch_size 4`.
- Prompt exacto:

> Mobile game app icon emblem: one single big glossy round ball with swirling flat liquid bands of hot magenta (#EC0E4D), tangerine orange (#F17B10), teal (#09A9B0) and deep plum (#46324F), a thick deep-ink (#1A0E10) outline and a bright bone-white (#C6BBBE) gloss highlight; a teal lightning zigzag spark and a thin teal swoosh ring orbit around the ball, small orange droplets and star sparkles around it, deep plum (#46324F) background. Bold flat vector style, thick ink outlines, flat fills, clean simple silhouette, centered with generous empty margin for an adaptive icon safe zone. No face, no character, no text, no letters, no numbers, no frame, no border.

| Candidato | Archivo | asset id (file_id) | sha256 | Observacion |
|---|---|---|---|---|
| A | `orb_candidate_a_75a6be0c.jpg` | `75a6be0c-0f3e-4870-8450-321df5a1dcdf` | `3ae47c06049ba8ea92fa0391b4fda21e56389ec594e12cbc70f8e15a4c1d5ac2` | Bola globo con bandas liquidas magenta/naranja/teal/violeta sobre disco oscuro; llamas/splash y estrella; fondo plum. |
| B | `orb_candidate_b_b57177f8.jpg` | `b57177f8-5d1d-4d93-9b4a-c6292d579cd0` | `bc0141a7e8ce0e7246b990a00853c9d529d6e4887594027b990083e5b109b4e3` | Bola liquida con anillo orbital teal estilo Saturno, disco oscuro detras, gotas; fondo plum a magenta. |
| C | `orb_candidate_c_485b6841.jpg` | `485b6841-ee27-44c2-aba6-78749428b4d6` | `3f5d9ce1c4d165bf1ca0c781894fd268aabe3776cf7f144edc504bdcfd5e2ebd` | Formato icono redondeado (esquinas blancas): bola liquida + cintas orbitales naranja/teal y goteo; fondo plum a magenta. |
| D | `orb_candidate_d_01c5d1c1.jpg` | `01c5d1c1-7799-40ec-a867-c2d17806ab8e` | `78dfb0d18b25c858c749bac672f1989042c1e2b353339320f6729aa9d047feb9` | Bola naranja con cinta liquida teal orbital y salpicaduras; bandas verticales magenta/plum en los bordes laterales (recortables). |

## C — Wordmark "MATCHBALLANCE" (1024x1024)

- `inference_id`: `a24d6b60-8658-4980-a02d-9e95509857dd`
- `session_id`: `61a01d57-d2f1-4b5e-addd-b06ace88dc70`
  (<https://layer.ai/curious-scrupulous-guan/sessions/61a01d57-d2f1-4b5e-addd-b06ace88dc70>)
- Parametros: `base_model_id "flux"`, `aspect_ratio "1:1"`, `batch_size 4`.
- Prompt exacto:

> Mobile game logo title, the word "MATCHBALLANCE" in one single word in huge ultra-bold chunky bubble letters: letters filled with a glossy gradient from tangerine orange (#F17B10) to hot magenta (#EC0E4D), bright bone-white (#C6BBBE) top gloss highlights, thick teal (#09A9B0) outer contour and deep-ink (#1A0E10) chunky drop shadow; one glossy teal-and-orange ball sits above the middle of the word, orange and magenta liquid paint splashes and star sparkles burst behind the lettering, deep plum (#46324F) background. Flat vector arcade logo style, clean correct legible lettering, centered horizontal lockup. No other text, no frame, no border, no character.

| Candidato | Archivo | asset id (file_id) | sha256 | Observacion |
|---|---|---|---|---|
| A | `wordmark_candidate_a_8996b4ff.jpg` | `8996b4ff-3239-4c9e-ac69-c6f830dbeaef` | `e533c7fea664ea99829679c783d5b90eb7a3b30e0c1c48478cc4f4239cbeccab` | "MATCHBALLANCE" en una palabra, legible: letras naranja gloss con contorno teal, banda liquida teal detras y bola arriba. **Texto correcto.** |
| B | `wordmark_candidate_b_80f2e842.jpg` | `80f2e842-5c32-44d9-ab49-0276b0c64f58` | `250e0453ae9ede766c178893584ddb910f01440b695c441c23cca032f17719b8` | "MATCH" arriba + "BALLANCE" abajo; la bola tapa la T de MATCH (la bola hace de T). **Texto correcto.** |
| C | `wordmark_candidate_c_d52d04f3.jpg` | `d52d04f3-dd75-484c-a265-feef4bc09ec1` | `1e334f3193e2449bf25b44e7d1ea67269e746ed379d18c37ba0ddb2e7581fbe0` | "MATCH" / "BALL[bala]ANCE": la bola reemplaza una A de BALLANCE; se lee con la bola de pie, palabra abreviada por la bola. |
| D | `wordmark_candidate_d_a44ff18e.jpg` | `a44ff18e-03c6-441a-88f5-7c9f8aa81682` | `37357ed66251557098cf47653d90524430c8555437b65d9a53db20807c201b3e` | "MATCH" naranja arriba + "BALLANCE" teal abajo, limpio; bola arriba; splash magenta/teal. **Texto correcto.** |

## Pagina y publicacion

- Pagina de la wave: <https://luisplata.github.io/MatchBall/v50-logo/index.html>
- Galeria general: <https://luisplata.github.io/MatchBall/?v=50>
- Candidatos en JPEG (salida directa de Layer), sin post-proceso; copia byte a byte de
  `media.app.layer.ai`.
- Commit `docs(ui): wave v50-logo logo round 2 candidates` + push a `main`
  (`.github/workflows/pages.yml`).
