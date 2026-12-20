# v26 — Derrota produccion (Screen Kit v1.2) — notas de reuso y aprobacion

- Contrato: `Docs/art/screens/defeat.md` (`reference.wave = "v14"`, `art_dir = "Defeat"`,
  escena `Assets/Scenes/Game.unity`, 6 piezas, 6 nodos, 1 estado de captura `defeat` con kit
  v1.2 — show/hide de cualquier GameObject + `place` no-op sobre el RT `1796818362` —, 14 probes,
  52 `preserve_docs`, 25 docs en `expected_fields`). El contrato se valida recien tras el parche
  P2 de la escena (nodos nuevos `1877100041/051/060`).
- Concepto de referencia: `Docs/art/evidence/concepts/v14/defeat.jpg` (562x1000), sha256
  `8979239e44fe0f7a9b0df15dfdcdf59e59c02ce26763d169669669aedcbd9f1b`. Escala uniforme
  `s = 900/562 = 1.601423` (`x = (px - 281) * s`, `y = (500 - py) * s`) que mapea el concepto al
  safe core 900x1600 centrado con anclas/pivot (0.5, 0.5) en todos los nodos. Geometria re-medida
  en P1a (Pillow) y coincide con el design dentro de +-2 px: placa magenta x[40,521] y[53,233]
  con rim hot-pink `#EC1853`, contorno ink `#1E0E12`, gloss `#EC9FB7`, motivos teal `#1E9C9E` y
  naranja `#F66D25`; barra bone `#E0D6CD` 150..411 x 117..144 (local 195..613 x 112..155);
  medallon con 4 anillos ink (r 262.5..273.5, 287..295, 299..309, 320..330) y disco swirl teal
  `#1E9C9E`; 3 fichas grises `#9C8688` con contorno `#201013`, agujeros `#5A3350` y barras bone
  embebidas (centros concepto (161.5,711.5) (280.5,709.5) (399,711.5), d~88); pill primaria
  magenta cuerpo 130..431 x 794..879; pill secundaria gris-teal cuerpo 196..366 x 903..953.
  Sin personaje y sin texto horneado en imagenes.
- Presupuesto: **6.8 CU** de un cap de **24 CU** (`estimated_cu: 6.8`, `cap_cu: 24`,
  `spent_cu: 6.8`): 1 fondo Layer (6.8 CU reales, 1 corrida de 4 variantes) + 5 piezas SVG
  (**0 CU**). Balance del workspace Layer `f961d473-cc56-4193-aad7-e2a65c0d24f4`:
  **326.63 -> 319.83 CU** (319.83363 tras la corrida).
- Aprobacion: `maintainer (auto-delegated)`, fecha **2026-12-19**, `state = approved` en cada
  pieza. Pagina de revision: <https://luisplata.github.io/MatchBall/v26/index.html>
  (backdrop: <https://luisplata.github.io/MatchBall/v26/bg_candidate_a_1b6b1462.png>;
  SVG: <https://luisplata.github.io/MatchBall/v26/defeat_title_preview_2x.png>,
  <https://luisplata.github.io/MatchBall/v26/defeat_medallion_preview_2x.png>,
  <https://luisplata.github.io/MatchBall/v26/defeat_tokens_preview_2x.png>,
  <https://luisplata.github.io/MatchBall/v26/defeat_btn_primary_preview_2x.png>,
  <https://luisplata.github.io/MatchBall/v26/defeat_btn_secondary_preview_2x.png>).

## Fondo Layer — 4 candidatos (1 corrida `run_model`, 1080x1920)

Workspace `f961d473-cc56-4193-aad7-e2a65c0d24f4`, reference set
`9c9955ea-f521-4fe1-b43e-9f11f699709d` (`matchballance-style-v1`, LoRA sobre flux), base model
`flux` auto-picked, modalidad image, `batch_size 4`, prompt exacto del contrato (seccion
Referencia y aprobacion), session `a815319d-36fd-4c90-b937-e30165381f3d`, inference
`38b0420a-c001-4b45-bd53-f251868ff977`, costo real **6.8 CU** (estimado 6.832; sin
`parameters_adjusted`). Sin guidance file (el reference set entrenado aporta el estilo;
`FLUX.1 [dev]` no acepta reference images de edicion).

| Slot | UUID | Archivo v26 | sha256 | Metricas (centro 40% RGB/lum; esquinas; blob; MAD vs concepto) | Estado |
|---|---|---|---|---|---|
| a | `1b6b1462-aa79-4d9f-9039-a79fc98d81a1` | `bg_candidate_a_1b6b1462.png` | `e193cee5fcac5b8e5db657862cbce13e3536e61ec34c51ec807ed1a10d663f00` | centro (73.6,33.6,70.3) lum 49.8; esquinas (61.7,55.4,82.2); blob 0.087; banda inferior blob 0.249; MAD 40.06 | **aprobado** |
| b | `7ae0506b-bdfa-4050-8c74-0ab08c954478` | `bg_candidate_b_7ae0506b.png` | `972a20c3c80fcc00b139e7cf0f7a675db72d358fcf49244a9d4556b6d795208b` | centro (92.4,60.7,101.8) lum 74.8; esquinas (54.2,48.3,71.5); blob 0.599; banda inferior blob 0.318; MAD 42.45 | candidato |
| c | `33d2881f-b2bc-4feb-bbef-ad211e0c9497` | `bg_candidate_c_33d2881f.png` | `d2174d6e19239fdda45cdd71674386c52c0cedb64926f7e022bb0db983e42b6e` | centro (76.3,46.8,83.8) lum 59.9; esquinas (55.4,31.3,58.5); blob 0.014; banda inferior blob 0.033; MAD 38.1 | candidato |
| d | `d1af2af4-33aa-4910-9c78-fe5d05ba4522` | `bg_candidate_d_d1af2af4.png` | `26dd9d30342001330eeef04d4bcabab11e0dd7cdb153fefc0ed0edbf7ebfe6a1` | centro (82.5,45.5,88.6) lum 61.5; esquinas (55.4,34.8,60.0); blob 0.030; banda inferior blob 0.084; MAD 38.62 | candidato |

Elegido el candidato **A** (`1b6b1462-aa79-4d9f-9039-a79fc98d81a1`): ground plum calmo y oscuro
(centro RGB ~(74,34,70), lum 49.8) con olas slate/teal subiendo del borde inferior, blobs oscuros
en las esquinas inferiores y specks teal/naranja/magenta dispersos; centro 70% libre para el chrome
y sin chrome, texto ni personaje. B tiene dos soles naranja/magenta brillantes (parecen chrome);
C tiene una criatura con cuernos (personaje); D tiene un bowl ink con llamas magenta y una
pequena squiggle teal-naranja que parece una criatura, ademas de un centro mas claro (lum 61.5).
Copia aprobada byte a byte en `Docs/art/ui/defeat/approved/ui_defeat_backdrop_01.png`
(sha256 `e193cee5fcac5b8e5db657862cbce13e3536e61ec34c51ec807ed1a10d663f00`). PNG 1080x1920 RGB
(opaco, alfa 255 implicito), sin chunks iCCP/gAMA ni caBX. Los 4 candidatos se copian byte a byte
a esta carpeta como `bg_candidate_<slot>_<id8>.png`. Nota A3: el fondo no tiene las cuñas ink de
esquinas que pedia el prompt (Layer produjo blobs slate/teal y un ground plum mas claro que el
concepto); se acepta como reinterpretacion de paleta/composicion.

## 5 fuentes SVG (sin `<text>` ni `<image>`; raster @2x con Chrome 159.0.8154.112 headless)

| Pieza | Fuente SVG | viewBox | Raster aprobado @2x | sha256 raster | px entrega |
|---|---|---|---|---|---|
| `ui_defeat_title_01` | `Docs/art/ui/defeat/src/ui_defeat_title_01.svg` | `0 0 810 327` | `ui_defeat_title_01@2x.png` 1620x654 | `36acb1553b9c1448ccfd2c32489e07e4fb1aca02f7fefa46c9a7e3e83df9340c` | 810x327 (cover) |
| `ui_defeat_medallion_01` | `Docs/art/ui/defeat/src/ui_defeat_medallion_01.svg` | `0 0 660 660` | `ui_defeat_medallion_01@2x.png` 1320x1320 | `7498e796ac9b6286806866d0fa2a592723058fe82b74b43b7a022ef3fed4845c` | 660x660 (cover) |
| `ui_defeat_tokens_01` | `Docs/art/ui/defeat/src/ui_defeat_tokens_01.svg` | `0 0 530 160` | `ui_defeat_tokens_01@2x.png` 1060x320 | `f1be1a733a33159d616d25f41c9f5b88e9ae3ff3f45c645d20e10606435c71c6` | 530x160 (cover) |
| `ui_defeat_btn_primary_01` | `Docs/art/ui/defeat/src/ui_defeat_btn_primary_01.svg` | `0 0 522 205` | `ui_defeat_btn_primary_01@2x.png` 1044x410 | `bda83fafe0094060528901ec40830c2c8d703de939f52557d383d666b1b8f356` | 522x205 (cover) |
| `ui_defeat_btn_secondary_01` | `Docs/art/ui/defeat/src/ui_defeat_btn_secondary_01.svg` | `0 0 304 128` | `ui_defeat_btn_secondary_01@2x.png` 608x256 | `c2b38abd37c65c6d41dada7f9f35120c755c7cbf11c4cf257ada6bef089d51d2` | 304x128 (cover) |

Rasters producidos con Chrome headless (`--screenshot`, `--default-background-color=00000000`,
`--force-device-scale-factor=1`, viewport = approved_px exacto, wrapper HTML con `img` al tamano
completo del viewport @2x). Verificacion P1a: RGBA8, tamano exacto, 4 esquinas alpha 0, bbox opaco
>= 20% (cobertura 0.7865 / 0.6724 / 0.5544 / 0.8257 / 0.7451; bbox 0.995x0.969 / 1.000x1.000 /
0.965x0.919 / 0.958x0.902 / 0.954x0.836). Los previews de esta carpeta (`defeat_*_preview_2x.png`)
son copia byte a byte de los aprobados en `Docs/art/ui/defeat/approved/`.

Contenido: placa slab magenta ondulada (gradiente `#E2386B -> #D7174F -> #C91A4C -> #B81545`) con
contorno ink, rim hot-pink `#EC1853`, banda gloss `#EC9FB7`, 2 espirales teal + dots y 2 splats
naranja + dots, 2 blobs laterales y 2 drips inferiores, barra bone `#E0D6CD` 418x43 rx14 (slot
title); medallon con 4 anillos ink `#1D0E13` y disco swirl teal `#1E9C9E` con blobs naranja
`#EE761F`, magenta `#D7174F`/`#EC1853`, grietas ink `#1D1012` y dots; 3 fichas grises `#9C8688`
(disco, ameba, escudo) con contorno `#201013`, gloss `#CDC2BC`, agujeros `#5A3350` y barras bone
embebidas; pill primaria hot-magenta glossy (gradiente `#FF739B -> #F0356B -> #EA1450 -> #B7164C`)
con contorno ink y sombra; pill secundaria gris-teal glossy (gradiente `#A1BDC0 -> #7A9E9E ->
#6C9296 -> #547A7D`) con contorno ink y sombra.

## GUIDs de pieza (`md5("darkvoid.screenkit/v1:defeat:<piece_id>")`)

| Pieza | GUID 8-4-4-4-12 | Hex 32 |
|---|---|---|
| `ui_defeat_backdrop_01` | `28bcc1b7-4d01-a482-b2a9-618b30fbc288` | `28bcc1b74d01a482b2a9618b30fbc288` |
| `ui_defeat_title_01` | `759b614a-73bf-e44a-d402-be2b441757b9` | `759b614a73bfe44ad402be2b441757b9` |
| `ui_defeat_medallion_01` | `ee418406-0f9d-f45e-864e-4a1c878fffd2` | `ee4184060f9df45e864e4a1c878fffd2` |
| `ui_defeat_tokens_01` | `a7143b57-8831-2d32-2b81-846d2fa31222` | `a7143b5788312d322b81846d2fa31222` |
| `ui_defeat_btn_primary_01` | `4fbed11a-264c-6618-c17c-53cabf6bf387` | `4fbed11a264c6618c17c53cabf6bf387` |
| `ui_defeat_btn_secondary_01` | `7945b35b-9e14-5f28-c129-449ea272c485` | `7945b35b9e145f28c129449ea272c485` |

## Mapeo en la escena (`Assets/Scenes/Game.unity`, P2)

Subarbol `GameOverPanel` (`1796818361`, `m_IsActive: 0`):

| Nodo | GO | RT | Image | pieza |
|---|---|---|---|---|
| Backdrop | `1796818361` | `1796818362` (full-stretch 0/0/0/0) + fitter `1877100060` (EnvelopeParent 0.5625) | `1796818363` | `ui_defeat_backdrop_01` |
| TitlePlate (nuevo) | `1877100041` | `1877100042` pos (0, 562.1) size 810x327 | `1877100044` | `ui_defeat_title_01` |
| Image | `1974334986` | `1974334987` pos (0, 94.5) size 660x660 | `1974334988` | `ui_defeat_medallion_01` |
| Tokens (nuevo) | `1877100051` | `1877100052` pos (0, -336.3) size 530x160 | `1877100054` | `ui_defeat_tokens_01` |
| Continue | `1096598809` | `1096598810` pos (0, -550.9) size 522x205 | `1096598812` | `ui_defeat_btn_primary_01` |
| Duplicate | `884172399` | `884172400` pos (0, -691.8) size 304x128 | `884172402` | `ui_defeat_btn_secondary_01` |

Labels TMP: `1616301572` "Continue" 50 pt ink `#1A0E10`; `1094079064` "Duplicate coins" 32 pt ink
`#1A0E10` (corrige W-03 de victory). Botones sin bloque `button` en el contrato: OnClicks
persistentes congelados por `expected_fields` + probe edit-mode. Ajustes de apertura para
respetar los locks de probe: punto derecho de la ficha R en (486,74) r4.8 (y 69.2..78.8, debajo
del lock 52.2..66.2); lagrima de la ficha C en x 292..305; lagrima de la ficha R en y 91.5..106
(fuera de las barras bone embebidas).

## Notas de captura (P3)

Baselines: `Docs/art/verify/defeat/capture/defeat_900x{1900,1600,1950}.png`; frescas:
`Temp/screen-captures/defeat/`; estado `defeat` (show `[1564453749, 1796818361]`, hide 11 raices
visuales, place no-op sobre el RT `1796818362`). Probes 1-3 de backdrop medidos en P1a sobre el
candidato aprobado; probe 3 movido a `[-390,-560,30,16]` (el tercio inferior con olas teal/slate
no es invariante entre tamanos); probes 4-14 medidos sobre los rasters @2x. Ver
`Docs/art/verify/defeat/README.md` para la tabla final y resultados.
