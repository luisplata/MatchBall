# v36 — Matching concepto horizontal (Screen Kit v1.4) — notas de reuso y aprobacion

- Cambio SDD: `matching` (pantalla `matching`, `art_dir "Matching"`, escena
  `Assets/Scenes/Matching.unity`). Regla cliente 2026-12-15: el flujo PvP se compone en
  HORIZONTAL. Concepto de lenguaje: `Docs/art/evidence/concepts/v13/matching.jpg` (562x1000,
  sha256 `038be25e59840c651fc3a4025bf1e430f1860ba5f510b832971568b7b6331dbe`), vertical.
- Composicion horizontal **compuesta** (definida por el design, no una corrida AI previa):
  `matching_horizontal_concept.png` 1920x1080 = backdrop Layer (candidato C) + 6 piezas SVG en
  las posiciones del contrato (`Docs/art/screens/matching.md`) mapeadas con `s = 1920/1900`
  sobre el canvas visible 1900x1068.75 + logo compartido `GameTitle` 302x56 en (0,372). Sin
  texto nuevo en la imagen (el TMP vivo "LOOKING FOR RIVAL" se anota fuera de imagen).
- Presupuesto: **6.8 CU** de un cap de **24 CU** (`estimated_cu 6.8`, `cap_cu 24`, `spent_cu
  6.8`): 1 corrida Layer de 4 variantes, 0 CU de SVG (Chrome headless). Balance del workspace
  `f961d473-cc56-4193-aad7-e2a65c0d24f4`: **313.03363 -> 306.23363 CU**.
- Aprobacion: `maintainer (auto-delegated)`, **2026-12-20**: concepto horizontal compuesto y
  candidato C como backdrop de produccion (`ui_matching_backdrop_01`). Pagina de revision:
  <https://luisplata.github.io/MatchBall/v36/index.html>; piezas @2x y backdrop en
  <https://luisplata.github.io/MatchBall/v37/index.html>.

## Backdrop Layer — 4 candidatos (1 corrida `run_model`, 1920x1080)

Workspace `f961d473-cc56-4193-aad7-e2a65c0d24f4`, reference set
`9c9955ea-f521-4fe1-b43e-9f11f699709d` (`matchballance-style-v1`, LoRA sobre flux), base model
`flux` auto-picked, modalidad image, `batch_size 4`, session
`32c3d201-1d97-4c45-8149-624b578f1990`, inference
`e27bcba5-5e6a-4ffa-972f-7b8688be6a0b`, costo real **6.8 CU** (estimado 6.8; sin
`parameters_adjusted`). Sin guidance file (v22 reuse-notes: flux rechaza la imagen de concepto
como reference_image; la corrida es solo prompt + reference_sets).

Prompt exacto:

> Horizontal 16:9 mobile game matchmaking screen background, MatchBallance style. Deep ink-plum
> ground (#230910, #3B2539, #462D4B). Bold flat vector liquid splats concentrated on left and
> right edges and the four corners: hot magenta (#EC0E4D), tangerine orange (#F17B10), teal
> (#09A9B0), dark plum-violet blobs, stars, diamonds, rays and specks. Keep the central 70%
> (wide horizontal band across the middle) dark and free for chrome. No character, no text, no
> letters, no logo, no UI, no plate, no ring, no medallion, no dots, no pill, no buttons, no
> frame, no border.

Metricas (Pillow; centro = banda central 70% x 50%; blob = pixeles saturados; bordes = tiras
laterales 12%):

| Slot | UUID | Archivo v36 | sha256 | Centro RGB | blob centro | bordes | Esquinas TL/TR/BL/BR | Estado |
|---|---|---|---|---|---|---|---|---|
| a | `5b35de6d-83f6-48dd-adb5-777e7ae05dbe` | `bg_candidate_a_5b35de6d.png` | `c743df61105b878319190eb1d36ac5af7d4991c6698d57c7211ed55b84631017` | (61.2,15.9,61.9) | 0.000 | 0.418 | naranja/teal/naranja/plum | candidato |
| b | `0f915371-7440-4285-b236-6e017c838899` | `bg_candidate_b_0f915371.png` | `727d1734b9adf3c09cb3be0d6a604ed9cedc3139c1330e60d56b3ac77d1c8095` | (65.7,24.3,69.1) | 0.005 | 0.466 | naranja/naranja/rosa/teal | candidato |
| c | `69cb6c84-0eef-4abe-8ac7-29f7cea999b0` | `bg_candidate_c_69cb6c84.png` | `7b575e0d6afe7672747d3ea737feaab1291ae7a4e3b2158f9e9b2691effd8e0a` | (48.5,16.6,55.6) | 0.000 | 0.419 | naranja/naranja/rosa/naranja | **aprobado** |
| d | `2c9b3242-9efe-41bb-9914-f403a84f586d` | `bg_candidate_d_2c9b3242.png` | `81c7ed927317c3cfee3d52413791a45829e82c2f1842ad74e3c6abd63304f3c6` | (45.6,9.5,39.7) | 0.005 | 0.334 | plum/rojo/naranja/ink | candidato |

Elegido el candidato **C** (`69cb6c84-0eef-4abe-8ac7-29f7cea999b0`): centro 70% calmo y oscuro
(48.5,16.6,55.6; sin blobs ni anillos en el ground), densidad en bordes y las 4 esquinas, y
zona inferior central libre para el pill. Copia aprobada byte a byte en
`Docs/art/ui/matching/approved/ui_matching_backdrop_01.png` (PNG RGB 1920x1080; sha256
`7b575e0d6afe7672747d3ea737feaab1291ae7a4e3b2158f9e9b2691effd8e0a`).

## Composicion horizontal compuesta

`matching_horizontal_concept.png` (1920x1080 RGB): backdrop cover exacto 16:9; piezas @2x
escaladas con `s = 1920/1900 = 1.010526` (canvas visible 1900x1068.75 centrado en 1920x1080;
`px = (960 + x*s, 540 - y*s)`; tamano `(w*s, h*s)`), orden back->front: SearchHalo (0,-166)
580x244, Loading (0,-166) 230x230, RingLeft (-560,45) 340x340, RingRight (560,45) 340x340,
VsBurst (0,45) 150x150, CancelPill (0,-360) 400x126, Title/GameTitle (0,372) 302x56. El TMP
"LOOKING FOR RIVAL" (0,272) 700x130 no se dibuja en la imagen: es el unico texto de la escena
y se revisa en la captura v38-verify (no se inventa texto).

## Piezas SVG (0 CU; previews @2x en v37)

6 fuentes en `Docs/art/ui/matching/src/` sin `<text>` ni `<image>`, rasterizadas @2x con
Google Chrome 159.0.8154.112 headless (fondo transparente), aprobadas el 2026-12-20 y
publicadas como previews en `v37/` junto con el backdrop aprobado:

| Pieza | px entrega | @2x | Contenido |
|---|---|---|---|
| `ui_matching_ring_left_01` | 340x340 cutout | 680x680 | aro magenta grueso (r 120..164, contorno ink, gloss) + disco plasma swirl abstracto |
| `ui_matching_ring_right_01` | 340x340 cutout | 680x680 | idem aro teal + swirl naranja/magenta/teal |
| `ui_matching_vs_01` | 150x150 cutout | 300x300 | burst 8 puntas ink con borde naranja + 2 slashes cruzados bone; sin letras |
| `ui_matching_halo_01` | 580x244 cutout | 1160x488 | anillos punteados concentricos teal/magenta/bone + corchetes laterales; centro libre |
| `ui_matching_loader_01` | 230x230 cutout | 460x460 | aro fino teal r 100 + 3 dots glow r 14 (teal/mint/cream) sobre r 92 a 90/210/330 grados; simetria rotacional |
| `ui_matching_cancel_pill_01` | 400x126 cutout | 800x252 | pill glossy hot-magenta con contorno/sombra ink + barra placeholder bone 220x34; sin texto |

Decisiones de diseno: VS sin letras (regla sin texto nuevo; sin TMP nuevo); pill de cancelar
decorativa (sin Button ni handler; Matching avanza solo ~5 s tras el interstitial); loader
radialmente simetrico para que el giro z de `MatchingScene` (200 grados/s) no delate un punto
fijo; AD-10 omitido (0 C#): sin lock landscape de dispositivo, documentado como limitacion
manual.
