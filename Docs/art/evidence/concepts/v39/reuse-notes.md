# v39 — Power-ups concepto horizontal (Screen Kit v1.4) — notas de reuso y aprobacion

- Cambio SDD: `powerups` (pantalla `powerups`, `art_dir "PowerUps"`, escena
  `Assets/Scenes/PvPPowerUps.unity` + prefabs compartidos `PowerUpsSelectorPanel.prefab` /
  `PowerUpSelector.prefab`). Regla cliente 2026-12-15: el flujo PvP se compone en HORIZONTAL.
  Concepto de lenguaje: `Docs/art/evidence/concepts/v13/powerups.jpg` (562x1000, sha256
  `dcf3efabaf2523444a77fc56ccff40a20abbae0a0e2e1662ae99ffac13706d39`), vertical.
- Composicion horizontal **compuesta** (definida por el design, no una corrida AI previa):
  `powerups_horizontal_concept.png` 1920x1080 = backdrop Layer (candidato A) + 4 piezas SVG +
  logo compartido `GameTitle` 190x38 en (-300,342), mapeados con `s = 1920/1900 = 1.010526`
  sobre el canvas visible 1900x1068.75 centrado en 1920x1080 (`px = (960 + x*s, 540 - y*s)`,
  tamano `(w*s, h*s)`). Estado **profile** (piezas del contrato en el layout de la escena):
  RowHalo (0,30) 1400x420, TitlePlate (0,342) 840x150, GameTitle (-300,342) 190x38,
  PlayerPanelLeft (-375,0) 700x400, PlayerPanelRight (375,0) 700x400, VsBurst (0,0) 190x190.
  `powerups_horizontal_concept_selector.png` 1920x1080 muestra el estado **selector** (mismas
  piezas de escena sin paneles ni burst: backdrop + placa + logo + halo). Sin texto nuevo en
  la imagen: el unico texto de la pantalla es el TMP vivo "Elegí tus power-ups" (prefab) y
  "Player"/"Player 2"/"Vs" (escena); el interior del selector (H1, tiles runtime, pills
  Listo/Volver) vive en el prefab instanciado, no se dibuja en edit-mode y se revisa en el
  smoke Play (v41-verify).
- Presupuesto: **6.8 CU** de un cap de **24 CU** (`estimated_cu 6.8`, `cap_cu 24`, `spent_cu
  6.8`): 1 corrida Layer de 4 variantes, 0 CU de SVG (Chrome headless). Balance del workspace
  `f961d473-cc56-4193-aad7-e2a65c0d24f4`: **306.23363 -> 299.43363 CU**.
- Aprobacion: `maintainer (auto-delegated)`, **2026-12-20**: concepto horizontal compuesto
  (profile y selector) y candidato A como backdrop de produccion (`ui_powerups_backdrop_01`).
  Pagina de revision: <https://luisplata.github.io/MatchBall/v39/index.html>; piezas @2x y
  backdrop en <https://luisplata.github.io/MatchBall/v40/index.html>.

## Backdrop Layer — 4 candidatos (1 corrida `run_model`, 1920x1080)

Workspace `f961d473-cc56-4193-aad7-e2a65c0d24f4`, reference set
`9c9955ea-f521-4fe1-b43e-9f11f699709d` (`matchballance-style-v1`, LoRA sobre flux), base model
`flux` auto-picked, modalidad image, `batch_size 4`, session
`8c659111-d002-4776-b0ae-726c550072d3`, inference
`6aea4091-ec55-4970-a1c1-b97900612c09`, costo real **6.8 CU** (estimado 6.8; sin
`parameters_adjusted`). Sin guidance file (v22 reuse-notes: flux rechaza la imagen de concepto
como reference_image; la corrida es solo prompt + reference_sets).

Prompt exacto:

> Horizontal 16:9 mobile game power-up selection screen background, MatchBallance style. Deep
> plum and ink ground (#1A0A0F, #251720, #432C46). Neon liquid swirl line-art and splats
> concentrated on the left and right edges and the four corners: hot magenta (#D91456),
> tangerine orange (#F17B10), teal (#09A9B0, #6FC8C7), plum-violet blobs, sparkles and specks.
> Keep the central 70% (wide horizontal band across the middle) dark and free for chrome. No
> character, no text, no letters, no logo, no UI, no cards, no orbs, no plate, no ring, no
> buttons, no frame, no border.

Metricas (Pillow; centro = banda central 70% x 50%; blob = pixeles saturados; bordes = tiras
laterales 12%; esquinas = 160x160 en cada punta):

| Slot | UUID | Archivo v39 | sha256 | Centro RGB | blob centro | bordes | Esquinas TL/TR/BL/BR | Estado |
|---|---|---|---|---|---|---|---|---|
| a | `4ea9b49a-b1e3-4899-b047-4a0bc645f17f` | `bg_candidate_a_4ea9b49a.png` | `5db657bb13a56e1263c2a68cce2a81240fe46ec92a75c94d447694880dce0ef5` | (46.8,13.1,50.0) | 0.009 | 0.471 | naranja/magenta/teal/violeta | **aprobado** |
| b | `c250a2bf-4c75-4f52-b474-68f1d33301ff` | `bg_candidate_b_c250a2bf.png` | `b83e9f047983a111dae0ab2d7ea43e8473065747628a9b928743a562dc2e0b6b` | (43.0,12.6,42.6) | 0.004 | 0.424 | naranja/teal/teal/naranja | candidato |
| c | `de45588d-8f50-4523-8ec4-c7d0555b319e` | `bg_candidate_c_de45588d.png` | `6ce981a8e5af5ad5c67e4ca3498be11fbfea1d2b400a5ac3ad612aa88a59dc1b` | (74.9,22.7,49.8) | 0.234 | 0.314 | ink/ink/ink/ink | candidato (salpicadura cruza el centro) |
| d | `fc371b54-95e9-44bb-a1e3-8dbd74e06c9c` | `bg_candidate_d_fc371b54.png` | `ce2d4c818c117318e3c795307f7fb7bec946fc746179e686630a577e255fe00e` | (48.2,13.2,53.2) | 0.040 | 0.508 | mixto/ink/ink/magenta | candidato |

Elegido el candidato **A** (`4ea9b49a-b1e3-4899-b047-4a0bc645f17f`): centro 70% calmo y oscuro
(46.8,13.1,50.0; sin blobs ni anillos en el ground), densidad en bordes y las 4 esquinas,
ground estable en las probes inferiores (47,13,52) y (54,10,60) y blob magenta en la esquina
sup-der (128,20,69). Copia aprobada byte a byte en
`Docs/art/ui/powerups/approved/ui_powerups_backdrop_01.png` (PNG RGB 1920x1080; sha256
`5db657bb13a56e1263c2a68cce2a81240fe46ec92a75c94d447694880dce0ef5`).

## Composicion horizontal compuesta

`powerups_horizontal_concept.png` (1920x1080 RGB, estado profile): backdrop cover exacto 16:9;
orden back->front: RowHalo (0,30) 1400x420, TitlePlate (0,342) 840x150, GameTitle (-300,342)
190x38, PlayerPanelLeft (-375,0) 700x400, PlayerPanelRight (375,0) 700x400, VsBurst (0,0)
190x190. `powerups_horizontal_concept_selector.png` (1920x1080 RGB, estado selector): backdrop
+ RowHalo + TitlePlate + GameTitle (sin paneles ni burst). La compuesta no dibuja texto nuevo:
los TMP vivos ("Player", "Player 2", "Vs"; "Elegí tus power-ups" del prefab) se revisan en las
capturas v41-verify y en el smoke.

## Piezas SVG (0 CU; previews @2x en v39 y v40)

4 fuentes en `Docs/art/ui/powerups/src/` sin `<text>` ni `<image>`, rasterizadas @2x con
Google Chrome 159.0.8154.112 headless (fondo transparente), aprobadas el 2026-12-20 y
publicadas como previews @2x en `v39/` (copia byte a byte del raster aprobado) y en `v40/`
junto con el backdrop aprobado:

| Pieza | px entrega | @2x | Contenido |
|---|---|---|---|
| `ui_powerups_title_plate_01` | 840x150 cutout | 1680x300 | placa plum redondeada rx 42, contorno ink, gloss, rim; acentos magenta (izq) y teal (der) en esquinas bajas; zonas planas para logo (px 25..215) y TMP (px 230..770) |
| `ui_powerups_row_halo_01` | 1400x420 cutout | 2800x840 | arcos punteados concentricos teal/magenta/bone + corchetes laterales magenta/teal + destellos; centro transparente |
| `ui_powerups_player_panel_01` | 700x400 cutout | 1400x800 | panel plum redondeado rx 34, contorno ink, rim interno teal, bokeh suave en esquinas, recuadro interno plano oscuro para avatar/nombre |
| `ui_powerups_vs_01` | 190x190 cutout | 380x380 | burst 8 puntas ink con borde naranja + nucleo radial naranja/magenta + 2 slashes cruzados bone; sin letras |

Previews en esta wave (`*_preview_2x.png`): `powerups_title_plate_preview_2x.png` (1680x300),
`powerups_row_halo_preview_2x.png` (2800x840), `powerups_player_panel_preview_2x.png`
(1400x800), `powerups_vs_preview_2x.png` (380x380). El backdrop aprobado se publica en
`v40/powerups_backdrop_preview.png`.

Decisiones de diseno: VS sin letras (el TMP "Vs" va encima); halo siempre activo detras de
perfil y selector; placa+logo visibles en ambas fases; 0 C# (sin lock landscape de
dispositivo, documentado como limitacion manual); 4 cartas reales vs 5 del concepto (shell no
configurado en AllPowerUps.asset).
