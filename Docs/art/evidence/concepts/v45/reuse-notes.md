# v45 — Matching produccion vertical (Screen Kit v1.4) — candidatos Layer, previews @2x y backdrop aprobado

- Cambio SDD: `matching-pve` (pantalla `matching`, `art_dir "Matching"`, escena
  `Assets/Scenes/Matching.unity`). Corrige el layout horizontal del change `matching`
  (waves v36/v37/v38-verify): Matching es PvE-only y se compone en **VERTICAL** segun el concepto
  aprobado `Docs/art/evidence/concepts/v13/matching.jpg` (562x1000, sha256
  `038be25e59840c651fc3a4025bf1e430f1860ba5f510b832971568b7b6331dbe`), que es la referencia
  contractual (`reference.wave = "v13"`). Sin wave de concepto: v13 ya estaba aprobado.
- Contrato: `Docs/art/screens/matching.md` (7 piezas, 7 nodos, 71 `preserve_docs`, 12 probes,
  captura `matching_search` en 900x1900 / 900x1600 / 900x1950, frame 900x1900 match 0,
  safe_core 900x1600).
- Presupuesto: **6.8 CU** de un cap de **24 CU** (`estimated_cu 6.8`, `cap_cu 24`, `spent_cu
  6.8`): 1 corrida Layer de 4 variantes, 0 CU de SVG (Chrome headless). Balance del workspace
  `f961d473-cc56-4193-aad7-e2a65c0d24f4`: **292.63363 -> 285.83363 CU**.
- Aprobacion: `maintainer (auto-delegated)`, **2026-12-20**: candidato A como backdrop de
  produccion (`ui_matching_backdrop_vertical_01`) + halo y pill verticales. Las 4 piezas
  cuadradas reusadas conservan su aprobacion y `review_url` de **v37**. Pagina de revision:
  <https://luisplata.github.io/MatchBall/v45/index.html>; piezas @2x reusadas en
  <https://luisplata.github.io/MatchBall/v37/index.html>.

## Contenido (cada archivo es copia byte a byte del raster aprobado en `Docs/art/ui/matching/approved/`)

| Archivo v45 | Pieza | px entrega | @2x / fuente | sha256 |
|---|---|---|---|---|
| `matching_backdrop_preview.png` | `ui_matching_backdrop_vertical_01` | 1080x1920 opaco | Layer candidato A `ee76c4ba-3203-4de0-bdd5-938ede657aa6` | `fb4643aba56812845ca11ee58f8b9904ee655cb96497f74dfb4c71f1ed5ee007` |
| `matching_halo_vertical_preview_2x.png` | `ui_matching_halo_vertical_01` | 448x320 cutout | SVG 896x640 | `e9ae4c3fd7ea059cd7f2d7fe94a3b1209ba18c1d31b2a787d7ff9a47eb7f4b14` |
| `matching_cancel_pill_vertical_preview_2x.png` | `ui_matching_cancel_pill_vertical_01` | 424x156 cutout | SVG 848x312 | `538c19bc63e14d93102d2eee4ace0ee6219c1f8174f005ebf9bf74e594550085` |

- Los `review_url` del contrato apuntan a estos archivos:
  `https://luisplata.github.io/MatchBall/v45/<archivo>`.
- **4 piezas reusadas sin cambio** (v37, mismo id/px/GUID/sha/aprobacion; ver
  `Docs/art/evidence/concepts/v37/`): `ui_matching_ring_left_01` (340x340), `ui_matching_ring_right_01`
  (340x340), `ui_matching_vs_01` (150x150), `ui_matching_loader_01` (230x230).
- **3 piezas horizontales retiradas** (supersede, siguen en `approved/`/`src/`/`Assets` como
  historia sin referencia): `ui_matching_backdrop_01` (1920x1080), `ui_matching_halo_01` (580x244),
  `ui_matching_cancel_pill_01` (400x126).
- Rasters @2x nuevos: Google Chrome 159.0.8154.112 headless, fondo transparente, viewport exacto
  @2x; RGBA8; 4 esquinas alpha 0; bbox no vacio 91.0% (halo, alpha max 246, 0.0% alpha 255) /
  96.1% (pill, alpha 255 = 88.5%). Sin `<text>` ni `<image>` en las fuentes; VS sin letras; pill
  decorativa sin texto ni icono.

## Backdrop Layer — 4 candidatos verticales (1 corrida `run_model`, 1080x1920)

Workspace `f961d473-cc56-4193-aad7-e2a65c0d24f4`, reference set
`9c9955ea-f521-4fe1-b43e-9f11f699709d` (`matchballance-style-v1`, LoRA sobre flux), base model
`flux` auto-picked, modalidad image, `1080x1920`, `batch_size 4`, session
`5a42acd8-fbc4-41c6-ad38-e98f5054b121`, inference `a5a58353-eb51-4c84-86e9-58e965a9fad6`,
costo real **6.8 CU** (estimado 6.8; sin `parameters_adjusted`; LoRA aplicado). Sin guidance
file (v22 reuse-notes: flux rechaza la imagen de concepto como reference_image; la corrida es
solo prompt + reference_sets). Prompt exacto:

> Vertical 9:16 mobile game matchmaking screen background, MatchBallance style. Deep ink-plum
> ground (#230910, #3B2539, #462D4B). Bold flat vector liquid splats concentrated on the left
> and right edges and the four corners: hot magenta (#EC0E4D), tangerine orange (#F17B10), teal
> (#09A9B0), dark plum-violet blobs, stars, diamonds, rays and specks. Keep the central 70%
> (tall vertical column across the middle) dark and free for chrome. No character, no text, no
> letters, no logo, no UI, no plate, no ring, no medallion, no dots, no pill, no buttons, no
> frame, no border.

Metricas (Pillow sobre la ventana visible 900x1600: columna central = 70% de ancho x 50% de alto
centrada; blob = pixeles con `(max-min)/max > 0.45` y max > 90; bordes = tiras laterales de 16%
izq/der; esquinas = 4 cajas de 30% x 18%; contraste = std de luminancia; zona Title = caja
302x56, zona glifos TMP = caja 440x130):

| Candidato | Archivo | asset id | Columna central RGB / blob | Bordes | Esquinas TL/TR/BL/BR | Contraste | Title / TMP | Veredicto |
|---|---|---|---|---|---|---|---|
| A | `bg_candidate_a_ee76c4ba.png` | `ee76c4ba-3203-4de0-bdd5-938ede657aa6` | (38.0,5.5,36.4) / 0.000 | 0.318 | 0.379 / 0.356 / 0.459 / 0.669 | 26.4 | 3.1% / 0.0% | **APROBADO** |
| B | `bg_candidate_b_0c2c0e4b.png` | `0c2c0e4b-db44-4291-8183-e61e24956dea` | (46.2,7.9,39.8) / 0.001 | 0.344 | 0.301 / 0.558 / 0.491 / 0.225 | 30.1 | drip magenta detras del centro del Title (pixel (540,56) = 175,5,66) | descartado |
| C | `bg_candidate_c_cb7bfbe8.png` | `cb7bfbe8-3fec-45fc-b6da-7e1ed20301bb` | (40.2,8.7,41.8) / 0.001 | 0.460 | 0.385 / 0.639 / 0.578 / 0.347 | 32.8 | Title 13.6% (blob magenta x +80..+151) / 2.3% | descartado |
| D | `bg_candidate_d_63858ad1.png` | `63858ad1-b2f7-4da6-8c91-f69370db609d` | (46.4,7.4,47.7) / 0.002 | 0.464 | 0.367 / 0.922 / 0.674 / 0.607 | 38.6 | Title 44.9% | descartado |

- **Elegido A**: columna central libre (blob 0.000, mean (38.0,5.5,36.4)), zona Title/TMP limpia
  (3.1% / 0.0%), esquinas y bordes con splats (BR magenta 0.669, BL teal 0.459, TL plum 0.379,
  TR naranja 0.356; bordes 0.318) y contraste 26.4; MAD de A contra B/C/D = 22.5 / 21.6 / 28.1.
  `matching_backdrop_preview.png` es copia byte a byte del candidato A (PNG RGB 1080x1920). C
  tenia mas densidad en bordes/contraste pero su blob magenta superior-der invadia el extremo
  derecho del Title (x +80..+151); B y D traen blobs en el centro/Title.
- Copia byte a byte como `Assets/Art/UI/Matching/ui_matching_backdrop_vertical_01.png` (build
  `op fit cover lanczos` a 1080x1920 -> sha256 `76c54c10a780d4254e0f58451be6100a6f9d6bdcfecfe73f0e301a7acb50662c`,
  GUID `74088d2a-cc7f-c350-1a5c-53e23f147ed5`).
