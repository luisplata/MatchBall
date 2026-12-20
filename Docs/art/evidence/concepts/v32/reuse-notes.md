# v32 — Partida produccion (Screen Kit v1.2) — notas de reuso y aprobacion

- Contrato: `Docs/art/screens/partida.md` (`screen "partida"`, `art_dir "Partida"`, escena
  `Assets/Scenes/Game.unity`, 5 piezas, 5 nodos, 106 `preserve_docs`, 46 docs en
  `expected_fields`, 1 estado de captura `partida` con kit v1.2 — `show: [1002574008]`,
  `hide: [1594678063, 413823414]`, sin `place` —, 14 probes). El contrato se valida recien tras el
  parche P2 de la escena (nodos nuevos `1877100071/081/091/101` + docs nuevos).
- Concepto de referencia: `Docs/art/evidence/concepts/v14/game.jpg` (562x1000, "Partida (solo los
  elementos de UI)"), sha256 `c8d95c9116c2c02257b7293bf8d04dfda430d08f96e82222e3b59978d82c6801`.
  Escala `s = 900/562 = 1.601423`; geometria del design re-medida con Pillow en P1a (placas
  x39..241 / x321..523 y66..154; medallones (82,110)/(480,110) r44; sello (258,89)-(304,127);
  boton power-up (447,880)-(529,962); paleta bone/plum/teal/gris/magenta/burst). Sin personaje y
  sin texto horneado en imagenes.
- Presupuesto: **6.8 CU** de un cap de **24 CU** (`estimated_cu: 6.8`, `cap_cu: 24`, `spent_cu:
  6.8`): 1 fondo Layer (6.8 CU reales, 1 corrida de 4 variantes) + 4 piezas SVG (**0 CU**, Chrome
  headless). Balance del workspace Layer `f961d473-cc56-4193-aad7-e2a65c0d24f4`:
  **319.83363 -> 313.03363 CU** (313.03363 tras la corrida; `actual_price_creative_units` 6.8).
- Aprobacion: `maintainer (auto-delegated)`, fecha **2026-12-19** (valor bloqueado en el design;
  la corrida/registro se ejecuto el 2026-12-20), `state = approved` en cada pieza. Pagina de
  revision: <https://luisplata.github.io/MatchBall/v32/index.html>.

## Fondo Layer — 4 candidatos (1 corrida `run_model`, 1080x1920)

Workspace `f961d473-cc56-4193-aad7-e2a65c0d24f4`, reference set
`9c9955ea-f521-4fe1-b43e-9f11f699709d` (`matchballance-style-v1`, LoRA sobre flux), base model
`flux` auto-picked, modalidad image, `batch_size 4`, session
`c18b1e5d-f6e1-4b52-b6bb-0a737a5d528c`, inference
`a20ea797-2104-4b1c-8878-be53ba75a006`, costo real **6.8 CU** (estimado 6.8; sin
`parameters_adjusted`). Sin guidance file (el reference set entrenado aporta el estilo).

Prompt exacto:

> Vertical 9:16 mobile game HUD background, MatchBallance style. Flat vector liquid blobs framing
> the edges on a deep plum ground (#3E2C44). Top-left: hot magenta-red blob (#EB1052). Top-right:
> tangerine orange blob (#F36F0B) with a teal (#0EA2A6) corner wedge. Left edge: a diagonal
> striped candy ribbon of teal, orange and magenta bands running down the border. Bottom-left:
> orange blob (#F36F0B). Bottom-right: strong pink-red blob (#EB1052 / #DD6B8C). Small dark ink
> blobs (#211118) tucked between the colored blobs. Keep the central 70% plain dark plum ground
> completely free for HUD chrome. No character, no text, no letters, no logo, no UI, no plates, no
> pills, no buttons, no star, no board, no rails, no balls, no icons, no frame, no border.

| Slot | UUID | Archivo v32 | sha256 | Metricas (centro 70% RGB/lum; esquinas TL; blobs centro; MAD vs concepto) | Estado |
|---|---|---|---|---|---|
| a | `67af476a-684c-4f20-be2b-031f572055a3` | `bg_candidate_a_67af476a.png` | `f300c337f0e35069cd096c7cc43abbff5025ed5905a5882d139ba06d2d44e879` | centro (56.3,27.5,58.4) lum 35.9; esquinas (220.4,18.0,72.3); blob 0.007; MAD 40.96 | **aprobado** |
| b | `09975ed1-dc83-42a3-8910-6b4515ef7a29` | `bg_candidate_b_09975ed1.png` | `0e718acb93e5bb7262a882e2ea298aeeb421331bca4394111b92092807e34a34` | centro (52.1,15.2,53.6) lum 25.8; esquinas (17.3,163.8,176.6); blob 1.000; MAD 45.71 | candidato |
| c | `826ceca0-5270-4de2-971b-9f558df41c86` | `bg_candidate_c_826ceca0.png` | `257f68ace5719fee002974d5d6e3295ebd9dbdeffc2aa72e1228dae5dfeeafa3` | centro (57.5,11.0,51.7) lum 23.8; esquinas (34.0,140.5,152.3); blob 1.000; MAD 48.28 | candidato |
| d | `f734c485-8fe8-444e-81d1-61b8c3ba3d96` | `bg_candidate_d_f734c485.png` | `aaef8cc79bd7e67bbaedd72d3a4e574c041f92f1a2ae7728b844a857face3a7f` | centro (61.4,19.7,53.7) lum 31.0; esquinas (13.5,158.9,174.6); blob 0.926; MAD 50.36 | candidato |

Elegido el candidato **A** (`67af476a-684c-4f20-be2b-031f572055a3`): ground plum calmo y oscuro
(centro ~(56,27,58), blobs 0.007) con blobs naranja/magenta/teal enmarcando los 4 bordes (TL
naranja/magenta, TR teal/naranja, BL naranja/rosa, BR rosa/naranja) y specks dispersos; centro
70% libre para probes 1-3 y chrome. Es una reinterpretacion declarada del concepto (A3: sin cinta
diagonal rayada en el borde izq; ground mas oscuro que el `#3E2C44` del concepto). B y C tienen
centro oscuro pero menos encuadre en bordes; D tiene ground en gradiente diagonal (blobs 0.926).
Copia aprobada byte a byte en `Docs/art/ui/partida/approved/ui_partida_backdrop_01.png`
(sha256 `f300c337...`; PNG RGB 1080x1920, sin chunks de color). Los 4 candidatos se copian byte a
byte a esta carpeta como `bg_candidate_<slot>_<id8>.png`.

## 4 fuentes SVG (sin `<text>` ni `<image>`; raster @2x con Chrome 159.0.8154.112 headless)

| Pieza | Fuente SVG | viewBox | Raster aprobado @2x | sha256 raster | px entrega | cobertura opaca |
|---|---|---|---|---|---|---|
| `ui_partida_plate_left_01` | `Docs/art/ui/partida/src/ui_partida_plate_left_01.svg` | `0 0 325 141` | `ui_partida_plate_left_01@2x.png` 650x282 | `1babea3243deac73bc594c7163e13a87463e7b2a64df4f186e5cc8cd47f6e75d` | 325x141 (cover) | 90.4% |
| `ui_partida_plate_right_01` | `Docs/art/ui/partida/src/ui_partida_plate_right_01.svg` | `0 0 325 141` | `ui_partida_plate_right_01@2x.png` 650x282 | `cc25c28786b0f73ee0e524236e4d4e166452e97d9a5770787ed0934d4279ce66` | 325x141 (cover) | 90.4% |
| `ui_partida_star_badge_01` | `Docs/art/ui/partida/src/ui_partida_star_badge_01.svg` | `0 0 80 80` | `ui_partida_star_badge_01@2x.png` 160x160 | `2821c677a75654a389710a9c1937cf64894c766b07c3de79b12f35af72d32bd1` | 80x80 (cover) | 77.7% |
| `ui_partida_powerup_ornament_01` | `Docs/art/ui/partida/src/ui_partida_powerup_ornament_01.svg` | `0 0 240 240` | `ui_partida_powerup_ornament_01@2x.png` 480x480 | `36d8eb60a10aed34e1d45de0913e9ff450afab108688e2dc871c5865f553f27e` | 240x240 (cover) | 23.9% |

Raster: wrapper HTML en `Temp/svg-raster-partida/` con `<img>` a tamano exacto y
`chrome.exe --headless=new --disable-gpu --hide-scrollbars --no-sandbox
--force-device-scale-factor=1 --default-background-color=00000000 --window-size=W,H --screenshot`.
Verificado con Pillow: RGBA8, tamano exacto @2x, 4 esquinas alpha 0, cobertura opaca >= 20%.
Paleta: bone `#E0D5D1`, ink `#22141C`, plum `#3E2C44`, teal `#0EA2A6`, gris `#C5B7B6`, magenta
`#DE1C50`, hueco `#2A1726`, sello `#E6D4D2`->`#D4B6BA`, crema `#F4C4B0`->`#FBF1E9`, halo
`#FF9A8A`->`#F25C86`, burst `#3A2546`.

- `plate_left` (325x141): estadio bone `(0,0)-(325,141) rx 70.5` con contorno ink w 5 dentro del
  borde; medallon `(70.5,70.5)` anillo bone r 59.5..68 + linea ink r 57.5 w 4 + hueco ink r 56
  (detras del avatar vivo BALLPASS0 d 112); name pill plum `(136,20)-(260,60) rx 20`; fila score
  `y 79..119`: acento teal `(156,79)-(198,119) rx 20` + pill score plum `(200,79)-(282,119) rx 20`.
- `plate_right` (325x141): espejo con medallon `(254.5,70.5)`; name pill plum `(65,20)-(189,60)
  rx 20`; pill score plum `(43,79)-(125,119) rx 20`, acento gris `(127,79)-(169,119) rx 20`, punto
  magenta `(177,99)` r 7.5.
- `star_badge` (80x80): sello festoneado de 8 lobulos bone-rosa (grad `#E6D4D2`->`#D4B6BA`, radio
  exterior ~39.5, contorno ink w 3) con estrella de 5 puntas plum `#3E2C44` (r 19).
- `powerup_ornament` (240x240): halo radial r 118 (`#FF9A8A` alpha .85 -> `#F25C86` alpha .45 a
  r~78 -> alpha 0), boton circular r 66.5 crema radial (`#F4C4B0`->`#FBF1E9`, sin contorno ink),
  burst ink `#3A2546` (4 puntas, brazo inferior-izq 40 px, resto 24-27 px) + 5 ticks.

## Nodos aprobados y probes (contrato `partida.md`)

Nodos: N1 `Canvas_BG/bg` (`193576574`/`193576576`, sprite `6374eb32...`); N2
`Canvas_UI_In_Game/UI/Player (1)/Profile/HudPlate` (`1877100071`/`1877100074`, sprite
`98f52ef4...`); N3 `.../Player (2)/Profile/HudPlate` (`1877100081`/`1877100084`, sprite
`12fdb8c7...`); N4 `Canvas_UI_In_Game/StarBadge` (`1877100091`/`1877100094`, sprite
`3df5bc30...`); N5 `Canvas_UI_In_Game/PowerUpOrnament` (`1877100101`/`1877100104`, sprite
`2ff6ed7e...`). Todos `Image`/`m_Sprite` con color blanco y `preserveAspect 1`; raycast 0 salvo
N1 (raycast 1).

Probes medidos en P1a: 1-3 sobre candidato A (ground medido 56,27,58; rangos R[44,70] G[15,40]
B[46,71], +-12, documentado en `why` porque el Layer es mas oscuro que el nominal del concepto);
4-14 sobre rasters @2x (mediana +-12): p4/p8 bone (224,213,209); p5/p7/p9 plum (62,44,68); p6
teal (14,162,166); p10 gris (197,183,182); p11 magenta (222,28,80); p12 sello (225,203,203); p13
crema (228,193,182); p14 burst (58,37,70). Todos fraccion 1.000 en P1a; se confirman sobre las 3
baselines de captura en P3.

## Reuso y alcance

- 0 retiro v1: `BG.jpeg` sigue en el velo inactivo de TimeLineToStart (+5 escenas); `BALLPASS0`
  (Picture P1 + addressable BallPass) y `BALLPASS11` (Picture P2) siguen referenciados. ORPHAN 20;
  audit 4 hallazgos/2 reglas; PX 6/6; placeholders MAPA 16/17/3 + 6 hallazgos; capture_diff 16/16.
- 0 CU en SVG; 0 archivos de kit/C# en el change; sin P0 (kit v1.2 ya en main).
- El tablero/bolas del concepto son ilustrativos: el arte v1 del mundo (`game_board_*` + 6 bolas)
  queda intacto y fuera de alcance (A1). Ornamento decorativo sin Button (A4). Detalle de
  limitaciones A1-A8 en el contrato y en `Docs/art/verify/partida/README.md` (P3).
