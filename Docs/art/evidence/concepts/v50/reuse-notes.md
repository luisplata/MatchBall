# v50 — Resultado PvP horizontal: concepto compuesto + candidatos Layer (Screen Kit v1.4)

- Cambio SDD: `pvp-result` (pantalla `pvpresult`, `art_dir "PvpResult"`, escena nueva
  `Assets/Scenes/PvPResult.unity`, buildIndex 7). Regla cliente 2026-12-15: el resultado PvP se
  compone en **HORIZONTAL** con los dos jugadores enfrentados y el ganador marcado sin
  ambiguedad. Referencia de lenguaje: `Docs/art/evidence/concepts/v13/lobby.jpg` (vertical,
  aprobado) + familia `v42/v43` (placa, cards, avatares, VS, pills) + `ui_victory_btn_primary_01`
  (pill primaria). **No existe un jpg de concepto horizontal previo para esta pantalla**: la
  composicion horizontal es la definida por el design (`sdd/pvp-result/design`), no una corrida
  AI previa.
- Waves: el design/tasks nombraron v49/v50/v51-verify; al arrancar el apply el top real era
  **v49** (v47 logos, v48/v49-verify lobby vertical), asi que el change usa **v50** (esta wave,
  concepto), **v51** (produccion) y **v52-verify** (capturas).
- Fecha: 2026-12-20. Repo `D:/Unity/MatchBall`, rama `main`.
- Composicion horizontal **compuesta** `pvpresult_horizontal_concept.png` (1920x1080 RGB,
  estado `left_wins`): backdrop Layer candidato D + 11 piezas SVG + logo compartido `GameTitle`
  190x38 en (-300, 342), mapeados con `s = 1920/1900 = 1.010526` sobre el canvas visible
  1900x900 centrado en 1920x1080 (`px = (960 + x*s, 540 - y*s)`, tamano `(w*s, h*s)`). Orden
  back->front: LeftCard (-500,0) 440x520 + AvatarLeft (-500,118) 200x200 + ScorePillLeft
  (-500,-180) 240x90, RightCard (500,0) 440x520 + AvatarRight (500,118) 200x200 + ScorePillRight
  (500,-180) 240x90, VsBurst (0,60) 190x190, GlowLeft (-500,0) 600x680 + CrownLeft (-500,262)
  150x104 + DimRight (500,0) 440x520 (estado `left_wins`; WinnerRight oculto), TitlePlate
  (0,352) 840x150, GameTitle (-300,342) 190x38, Continue (0,-356) 520x140. **Sin texto nuevo en
  la imagen**: los TMP vivos (nombres, scores, "Vs", "Continue") se revisan en las capturas
  v52-verify y en el smoke Play; el concepto no hornea labels.
- Presupuesto: **6.8 CU** de un cap de **24 CU** (`estimated_cu 6.8`, `cap_cu 24`, `spent_cu
  6.8`): 1 corrida Layer de 4 variantes, 0 CU de SVG (Chrome headless). Balance del workspace
  `f961d473-cc56-4193-aad7-e2a65c0d24f4`: **272.23363 -> 265.43363 CU**.
- Aprobacion: `maintainer (auto-delegated)`, **2026-12-20**: concepto horizontal compuesto y
  candidato **D** como backdrop de produccion (`ui_pvpresult_backdrop_01`). Pagina de revision:
  <https://luisplata.github.io/MatchBall/v50/index.html>; produccion:
  <https://luisplata.github.io/MatchBall/v51/index.html>.

## Backdrop Layer — 4 candidatos (1 corrida `run_model`, 1920x1080)

Workspace `f961d473-cc56-4193-aad7-e2a65c0d24f4`, reference set
`9c9955ea-f521-4fe1-b43e-9f11f699709d` (`matchballance-style-v1`, LoRA sobre flux), base model
`flux` auto-picked, modalidad image, `1920x1080`, `batch_size 4`, session
`48115e92-9339-42ae-8c03-095d9cec852b`, inference `a7892285-eb2f-4b7d-a98f-01280b5ede3d`,
costo real **6.8 CU** (estimado 6.8; sin `parameters_adjusted`; LoRA aplicado). Sin guidance
files (v22 reuse-notes: la corrida es prompt + reference_sets). Prompt exacto:

> Horizontal 16:9 mobile game PvP result screen background, MatchBallance style. Deep plum and
> ink ground (#1A0A0F, #251720, #382739, #462D4B). Neon liquid swirls, swirl line-art and splats
> concentrated on the left and right edges and in the four corners: hot magenta (#D91456,
> #EC0E4D), tangerine orange (#F47615, #F17B10), teal (#09A9B0, #6FC8C7), plum-violet blobs,
> sparkles and specks. Keep the central wide horizontal band (middle 70% height across the full
> width) dark and free for chrome: two facing player cards, a versus burst and buttons. No
> character, no people, no faces, no text, no letters, no logo, no UI, no cards, no orbs, no
> rings, no avatars, no VS burst, no pill, no buttons, no frame, no border.

Metricas (Pillow: `content` = caja x 200..1720, y 230..850; `band` = banda central 70% de alto
(y 162..918) a ancho completo; blob = `(max-min)/max > 0.45` con max > 90; esquinas = 4 cajas
25% x 28%; bordes = tiras laterales 12%; contraste = std de luminancia):

| Slot | Asset id | Archivo v50 | content mean / blob | band blob | Esquinas TL/TR/BL/BR | Bordes L/R | Veredicto |
|---|---|---|---|---|---|---|---|
| A | `fbc62884-2da4-41bb-a768-617e9fb72ca2` | `bg_candidate_a_fbc62884.png` | 17.9 / 5.7% | 19.6% | 0.717/0.490/0.698/0.786 | 0.697/0.618 | descartado: orbe naranja en el tercio inferior |
| B | `abdc91e3-9501-40a3-9072-67efc384fa61` | `bg_candidate_b_abdc91e3.png` | 23.1 / 4.7% | 15.9% | 0.351/0.611/0.690/0.352 | 0.561/0.544 | descartado: esquinas TL/BR flojas |
| C | `3759cc89-9404-424e-b706-0db94bd1f39d` | `bg_candidate_c_3759cc89.png` | 23.7 / 2.3% | 17.8% | 0.352/0.497/0.369/0.342 | 0.473/0.543 | descartado: bandas planas oscuras arriba/abajo (~95 px) |
| D | `83772444-9078-4451-93f3-f44144de5254` | `bg_candidate_d_83772444.png` | 15.8 / 1.9% | 13.7% | 0.587/0.616/0.491/0.762 | 0.563/0.630 | **APROBADO** |

- **Elegido D**: full-bleed (sin bandas planas), centro mas calmo y oscuro (content blob 1.9%,
  mean 15.8), 4 esquinas saturadas (magenta/naranja/teal/plum-violeta) y bordes densos, contraste
  14.1. A tiene un orbe naranja con pinchos en el tercio inferior derecho; B deja TL/BR oscuras;
  C trae bandas planas oscuras arriba/abajo (~95 px, defecto de letterboxing de la generacion).
- Copia byte a byte en `Docs/art/ui/pvpresult/approved/ui_pvpresult_backdrop_01.png` (PNG RGB
  1920x1080; sha256 `d2753e5bae63a1006996bab82dbb516c39065818c7e33b05be28e2d8ca3f8e71`), y
  `pvpresult_backdrop_preview.png` en `v51/` (mismos bytes).

## Piezas SVG (11 fuentes, 0 CU; previews @2x)

11 fuentes en `Docs/art/ui/pvpresult/src/` sin `<text>` ni `<image>`, rasterizadas @2x con
Google Chrome 159.0.8154.112 headless (fondo transparente, viewport exacto 2x), validadas
RGBA8, tamano exacto, 4 esquinas alpha 0, opaque/bbox: title_plate 96.9%/98.4%, cards
99.5%/100%, avatares 75.0%/96.0%, vs 35.5%/92.8%, score_pill 90.0%/97.0%, winner_glow 3.6%/100%
(alpha>0 39.8%), crown 52.7%/89.9%, card_dim 0%/99.6% (alpha>0 99.2%), btn_primary 85.9%/96.4%.
Aprobadas 2026-12-20 y publicadas como `pvpresult_<piece>_preview_2x.png` (copia byte a byte del
raster aprobado en `Docs/art/ui/pvpresult/approved/`):

| Preview v50 | Pieza | @2x | sha256 |
|---|---|---|---|
| `pvpresult_title_plate_preview_2x.png` | `ui_pvpresult_title_plate_01` | 1680x300 | `eec756dd76cdec987c09b169d059d472792b1b16c9bf22678e9abe951c890771` |
| `pvpresult_player_card_left_preview_2x.png` | `ui_pvpresult_player_card_left_01` | 880x1040 | `89f07c8b77c64b4bf147d0e9d78788f10dfcf894d5182a67140d9f57fb42d2fc` |
| `pvpresult_player_card_right_preview_2x.png` | `ui_pvpresult_player_card_right_01` | 880x1040 | `4c9a9167551f8719650b16ffd5d719cae95f39e357a6a18fac156e6a6ba01591` |
| `pvpresult_avatar_left_preview_2x.png` | `ui_pvpresult_avatar_left_01` | 400x400 | `65f67b6972e825f56141bd28e20e21bc0234f4e816241f3a3260926146ad073d` |
| `pvpresult_avatar_right_preview_2x.png` | `ui_pvpresult_avatar_right_01` | 400x400 | `44ddd24c0d60a1f88ac7556ce6727f9eef0b27a76e40c632e266ec45d9ef456a` |
| `pvpresult_vs_preview_2x.png` | `ui_pvpresult_vs_01` | 380x380 | `ba066a2885bd84df2a4147031811ab82a75e487b71d48c056371de5278c7ac56` |
| `pvpresult_score_pill_preview_2x.png` | `ui_pvpresult_score_pill_01` | 480x180 | `8b7437c3f608795d4018aa5c313de8312d3d17195a757c419ea8ab0f2a2265de` |
| `pvpresult_winner_glow_preview_2x.png` | `ui_pvpresult_winner_glow_01` | 1200x1360 | `a0dfb85c68640efb56e38da232a145e9ead1331acec74f206cc0a6d139e59993` |
| `pvpresult_crown_preview_2x.png` | `ui_pvpresult_crown_01` | 300x208 | `6af68cc4ae02039c580fcd5e8934cdad6c49aacdd79b1706e372c0ef6cf2107a` |
| `pvpresult_card_dim_preview_2x.png` | `ui_pvpresult_card_dim_01` | 880x1040 | `8a0a6a3c1c2f417ce9c465c1020c57c7d504f754b7c6495f1078b48cfaa6b224` |
| `pvpresult_btn_primary_preview_2x.png` | `ui_pvpresult_btn_primary_01` | 1040x280 | `9df8c9aec7dcd4f91bb18447c5c21811c1e0320d5b0cd8ab757d5090f87088c7` |

Los sha256 de esta tabla son los del raster aprobado en `Docs/art/ui/pvpresult/approved/`
(iguales a `approved_sha256` del contrato).

## Nota de reuso

- `ui_pvpresult_vs_01` comparte la geometria exacta de `ui_powerups_vs_01` (190x190, burst ink
  8 puntas con borde naranja y slashes bone, sin letras); su GUID es propio de la pantalla
  (`pvpresult`).
- `ui_pvpresult_btn_primary_01` (520x140) es la misma familia glossy naranja de
  `ui_victory_btn_primary_01` (552x157) re-escalada a la pieza de 520x140.
- `ui_pvpresult_title_plate_01`, cards, avatares y score pill derivan del lenguaje de
  `v42/v43` (placa plum con acentos magenta/teal, cards con rim naranja/teal, avatares plasma,
  burst VS, pills oscuras con rim bone); glow, corona y velo son piezas nuevas para el ganador.
- `GameTitle` (`Assets/Sprites/GameTitle.png`, guid `da6c5630...`) se reutiliza compartido, sin
  copia en `Docs/art/ui/pvpresult/`.
