# balanza-art — P2 piezas (slice S2), look aprobado **v72 A** (2D flat cartoon)

Fecha 2026-12-31 · Layer workspace "Curious Scrupulous Guan" (`f961d473-cc56-4193-aad7-e2a65c0d24f4`) · sesión Layer `ca91b48f-44a3-4f2a-961c-3066a8ee063c` (`balanza-art`, la de M1r) · modelo `seedream-5.5` · **P2 = 14.0 CU** (5 batches x 2 imgs x 1.4 CU) · acumulado change **22.0 CU** de tope 24 · saldo 221.84963 → **207.84963 CU**.

Elección del usuario (2026-12-31): **v72 A** (composite mostrado por el cliente con estilo v72-A). `raw_A.png` copiado a `../v72-balanza-options/pick.png` (sha256 `96e26505546109712ba71db9899dd77167a1393bf2290b8e29772e6c9c65a20d`, idéntico a raw_A). Archivo de referencia de estilo en Layer: `a690a26b-8f79-45c2-bcb2-32b0a44a4444` (A de M1r), `reference_image` weight 0.85 en los 5 batches.

## 1. Ledger Layer (P2)

| # | Llamada | Params | Est CU | Real CU | inference_id | salidas (file_id) | resultado |
|---|---|---|---|---|---|---|---|
| M2-A | estimate + run batch 2 | `seedream-5.5`, `SQUARE_2K`, `transparency:true`, ref raw_A w0.85, prompt pan | 2.8 | 2.8 | `e745c6e1-d3f6-4897-afe9-d70b52a24fd4` | A `a79239b9-4844-4871-bfdc-c883bb61081d`, B `88ff84a7-710e-4038-8f4a-13b7f0cf74ba` | 2 PNG 1440x1440 RGBA (alfa real). **Pick A** |
| M2-B | estimate + run batch 2 | `seedream-5.5`, `PORTRAIT_9_16_2K`, `transparency:true`, ref raw_A w0.85, prompt columna v1 | 2.8 | 2.8 | `cd9af259-aac3-445a-b15b-88f46263fa23` | A `fe179a42-4059-4ea9-a7db-a7789f4b2704`, B `25a17ad7-94dd-46d8-9d0e-b9c80496862d` | 2 PNG 1080x1920 RGBA. Aspecto 1:7 (no 1:16); no se usó (ver M2-Br y fallback) |
| M2-Br | estimate + run batch 2 | `seedream-5.5`, `width:480 height:1920` (custom 1:4), `transparency:true`, ref raw_A w0.85, prompt columna v2 ("one quarter of the frame width") | 2.8 | 2.8 | `d3f321ea-3e12-40a6-988d-6036dc741061` | C `d86685f3-4af6-426e-b66d-e8e31c6db8a6`, D `4e8c7887-e209-4bf6-83fb-0fa590df10dc` | 2 PNG 480x1920 RGBA. Aspecto 1:7.2 y 1:4.2: siguen sin dar 1:16; **fallback Pillow redraw 0 CU** (ver §3) |
| M2-C | estimate + run batch 2 | `seedream-5.5`, `width:1920 height:480` (custom 4:1), `transparency:true`, ref raw_A w0.85, prompt viga | 2.8 | 2.8 | `b95088c3-8497-45d4-bdec-d4597eee4d53` | A `feb5c957-ced6-40bf-828f-e7e56204d62f`, B `c6f1829c-ebd5-479a-a1d9-d2d251fddad5` | 2 PNG 1920x480 RGBA. **Pick B** (barra cortada a ambos lados, sin topes) |
| M2-D | estimate + run batch 2 | `seedream-5.5`, `width:3840 height:320` (custom 12:1), `transparency:true`, ref raw_A w0.85, prompt mástil | 2.8 | 2.8 | `4df31d69-87df-45e2-8d68-a40c038d57d0` | A `f53a44f2-932d-4a7b-9ab6-76f3328abe61`, B `fbb48bd4-3040-4d59-a6ef-553878b80abf` | 2 PNG 3840x320 RGBA. **Pick A** (palo sin tope izquierdo + splash) |

- Precios reales (estimate_model_run_price, todos `needs_confirmation:false`, `parameters_adjusted:false`): prompt-only batch 4 = 4.0 CU; **con `reference_image` el precio es 1.4 CU/imagen** (batch 2 = 2.8, batch 4 = 5.6). Batch 4 con referencia (5.6) x 4 habría dado 22.4 CU > tope P2 de 16; por eso **batch 2 con referencia** (2.8/batch). Custom `width/height` van al nivel superior, al lado de `parameters` (no dentro). 12:1 existe como size custom (0.92 MP mínimo: 3840x320 = 1.23 MP; 3072x256 se ajusta a 3326x278, no se usó).
- Saldos: antes de P2 221.84963 → tras M2-A/B 216.24963 → tras M2-C 213.44963 → tras M2-D 210.64963 → tras M2-Br **207.84963** (`get_workspace` final confirmado). Suma real 14.0 CU = estimado.
- `batch_size:2` en los 4 diseños + retry de columna; no hay más margen dentro del tope P2 (16): 14.0 + 2.8 = 16.8 > 16.

## 2. Prompts (verbatim)

Bloque de estilo común (idéntico en los 5, cambia sólo la pieza):
`Image 1 is a style reference only: match its flat 2D cartoon style, bold dark-ink outlines, cel shading with 2 or 3 flat tones and its palette of dark charcoal, teal, hot magenta and orange; do not copy the whole balance, draw only the single piece described.`

- **M2-A pan** (`SQUARE_2K`, `transparency:true`):
`[común] A single isolated game sprite: the empty bowl cradle of a balancing scale, front view, centered and symmetric, filling most of the frame. A wide shallow rounded cup with a dark charcoal-ink body, one flat grey crescent highlight on its lower left, a thick rounded rim lip around the open top with the left half of the lip flat electric teal and the right half flat hot magenta, and a bold dark-ink outline around the whole silhouette and between the lip and the bowl. The open hollow inside is plain dark charcoal with a simple back rim line, empty, no balls. Sticker-like flat cartoon game prop, crisp clean shapes, minimal smooth gradient. A single isolated object with clean edges, no ground, no shadow, no beam, no mast, no balls, no text, no letters, no numbers, no logo, no watermark, no frame.`
- **M2-B columna v1** (`PORTRAIT_9_16_2K`, `transparency:true`):
`[común] A single isolated game sprite: one tall straight vertical column leg of a balancing scale, front view, centered: a long narrow straight shaft that fills the full height of the frame from the top edge to the bottom edge with the same uniform thickness all the way, about one sixteenth of its length. Dark charcoal-ink shaft with a bold dark-ink outline on both sides, one flat grey vertical highlight stripe near its left edge, a thin flat electric teal stripe running along the left side, a subtle flat hot magenta glow band along the bottom end, rounded bottom corners. Sticker-like flat cartoon game prop, crisp clean shapes, minimal smooth gradient. A single isolated object with clean edges, no ground, no shadow, no pans, no beam, no balls, no text, no letters, no numbers, no logo, no watermark, no frame.`
- **M2-Br columna v2** (`width:480 height:1920`, `transparency:true`): misma pieza, cambia la frase de proporción:
`... centered horizontally and filling the full height of the frame from the top edge to the bottom edge. In this narrow portrait frame the pillar is slim: its width is about one quarter of the frame width and it stays the same width from top to bottom. Dark charcoal-ink body with a bold dark-ink outline on both its left and right sides, a flat medium-grey highlight stripe along the left half of its body, a thin flat electric teal stripe running along the left outline, and a short flat hot magenta glow band with a little orange at the bottom rounded end. ...`
- **M2-C viga** (`width:1920 height:480`, `transparency:true`):
`[común] A single isolated horizontal strip of a balancing scale beam, seen straight from the front: a thick long straight bar that runs horizontally from the left edge to the right edge of the frame, cut straight at both ends, with the same uniform thickness all along and no end caps. The bar body is dark charcoal-ink with one flat grey horizontal highlight band along its upper middle. A flat electric teal stripe runs along the whole top edge of the bar, with a bold dark-ink outline above it. Along the bottom edge of the bar runs a flat hot magenta stripe with a bold dark-ink outline, and short rounded cartoon drips of magenta liquid hang from the bottom edge at regular intervals. Flat sticker-like cartoon game strip, crisp clean shapes, minimal smooth gradient, uniform pattern that repeats horizontally from left to right. No pans, no mast, no balls, no text, no letters, no numbers, no logo, no watermark, no frame.`
- **M2-D mástil** (`width:3840 height:320`, `transparency:true`):
`[común] A single isolated long thin horizontal strip of the stand pole of a balancing scale, seen from the front: a straight dark charcoal-ink pole running horizontally from the left edge of the frame to the right edge, cut straight at the left edge, with the same uniform thickness all along, the pole occupying about one third of the height of the frame and centered vertically. The pole has a bold dark-ink outline on its top and bottom edges, one flat grey highlight stripe along its upper half and a thin flat electric teal stripe along its top edge. At the right end, in place of the pole end, a small flat cartoon splash puddle of hot magenta liquid with a bright orange core, a bold dark-ink outline, three rounded upturned splash fingers and two tiny droplets; the splash fills the whole height of the frame and is about as long as it is tall. Flat sticker-like cartoon game strip, crisp clean shapes, minimal smooth gradient. No pans, no beam, no balls, no text, no letters, no numbers, no logo, no watermark, no frame.`

## 3. Variantes y picks (honesto)

- **M2-A pan** (`raw_pan_A/B.png`, 1440x1440 RGBA): A = cuenco ancho y poco profundo, labio teal-izq/magenta-der, cuerpo carbón con brillo gris, contorno grueso; aspect opaco 1111x659 = 1.686:1; encaja en 170x101 de 223x109. B = más grande/profundo y algo más angosto (1.396:1 → 141x101), alpha toca bordes. **Pick A** (proporción y estilo más cerca de raw_A; encaja más ancho en el pan de 223x109). Ambos con alfa nativa + ruido de alfa <16 en bordes (se recorta por bbox thr 16).
- **M2-B columna v1** (`raw_column_A/B.png`, 1080x1920): A = columna con base acampanada (1:1.8.. no sirve, ancha 1:7.2? bbox 1048x1912 → 1:1.8 en realidad el bbox incluye la base), B = columna recta con contorno, brillo, teal y pie magenta/naranja, bbox 270x1786 = **1:6.6** (no 1:16). Recortar la banda central a 62 px de ancho daba una columna mayormente gris y sin contorno derecho (se probó y se descartó).
- **M2-Br columna v2** (`raw_column_C/D.png`, 480x1920): C = 1:7.2 con contorno completo; D = 1:4.2. Tampoco llegan a 1:16. **No se usa ninguna**: la columna final es **redraw Pillow 0 CU** con la paleta exacta de raw_A (ver §4). Los 4 raws quedan como evidencia.
- **M2-C viga** (`raw_beam_A/B.png`, 1920x480): A = barra con topes redondeados en ambos extremos (bbox 1904x449, 4.24:1) y gotas grandes; B = barra que cruza todo el cuadro de borde a borde (bbox 1920x320, 6:1), sin topes, franja teal arriba + brillo gris + cuerpo + banda magenta ondulada con gotas. **Pick B** (seam natural: la ventana 4:1 deslizada elige x0=366..1650 con diff de borde 8.08/255, no hizo falta seam-fix).
- **M2-D mástil** (`raw_mast_A/B.png`, 3840x320): A = palo sin tope izquierdo que desemboca en charco magenta con núcleo naranja, gotas, contorno grueso; bbox 3835x309; B = tubo con tope-ellipse a la izquierda + splash. **Pick A** (el tope izquierdo quedaría bajo la viga igual, pero A es más plano/sticker y su splash llena el alto). Ventana 12:1 anclada a la derecha: x0=127..3835 (3708 px) → 768x64.

## 4. Extracción (Pillow 0 CU, `tools/art/balanza_pieces.py`)

Regla: escala **uniforme** siempre; sin estirar. Lanczos, RGBA8, compress_level 9, sin iCCP/gAMA. Segunda corrida = mismos sha256 (`selftest` PASS; `check` OK).

| Pieza | Archivo entregado | Tamano | Naturaleza | sha256 |
|---|---|---|---|---|
| Pan | `Assets/Sprites/V3_images/balanza 3.png` (in place, GUID `9121157b...` intacto) | 223x109 | fit uniforme 170x101 (margen 4), bbox opaco (26,4,196,105) → **centerX dx=-0.5 px**, dy=0.0; alpha real | `aa5a1afbf37e271a74a6094174102a7787da2deef938cc315ec88bf0a49d021a` |
| Varilla (rod) | `Assets/Sprites/V3_images/balanza 2.png` (in place, GUID `9d377ee7...` intacto) | 9x134 | ventana 581x39 del **vástago** de la tira del mástil (U 0..~594, sin el pie), girada 90° CCW, resize uniforme a 9x134 (teal a la izquierda) | `f010d37de98685c46bf3f05c8abe85f7f8f18df70e8a6476cb0bb2c6d3316241` |
| Columna | `Assets/Sprites/Balance/balance_column_01.png` (nuevo, GUID `6ad9e706...`, meta sprite single PPU100 pivot .5,.5 FullRect) | 64x1024 | **redraw Pillow 0 CU** paleta raw_A (contorno #1A0A14, cuerpo #393645, teal #30D4E3, brillo #6D6E7D, sombra #2B2330, glow magenta #F5156F + naranja #FF821F), 4x supersample + Lanczos; opaco 60x1024, dx=0.0 → con localScale 1.0713 = 0.643 x 10.97 u | `527b99cf4889f434f51f13aad3fadefbd675c01202b7d30d46b17cdca99ab91d` |
| Viga (strip) | `Assets/Sprites/Balance/balance_beam_strip.png` (nuevo, GUID `80587b07...`, meta Default texture, Repeat U / Clamp V, PPU 100, sin mips, sRGB, bilinear) | 512x128 | ventana 4:1 deslizada (x0=366, 1284x320) → resize uniforme 0.4; seam borde col0 vs col511: **mean 8.078/255** (tol 10), sin seam-fix | `002d46813eb1148ca997886298c8d6a5a1e2316d99e29354e3386f82b1ecd2ef` |
| Mástil (strip) | `Assets/Sprites/Balance/balance_mast_strip.png` (nuevo, GUID `91633c78...`, meta Default texture, Clamp, PPU 100, sin mips, sRGB, bilinear) | **768x64** | ventana 12:1 anclada al pie (x0=127, 3708x308) → resize uniforme 0.2. Vástago en U=0 cobertura 0.859; pie en la cola U (ultimo 5%) cobertura 0.444. Pie en U=1 | `f26cd733b9618b40dab505aafb88e1524c08ca7418e4ea6c555b4bc016c7b30d` |

**Orientación de tiras (desvío corregido respecto del design #5108 §2.5)**: en un `LineRenderer` la **U de la textura corre a lo largo de la línea** y la V a lo ancho (docs Unity 6000.3 `LineRenderer.textureMode`; asset viejo `LineaBalanza.png` 305x10 sobre una viga de ~2.4 u x 0.08 u lo confirma). Por eso:
- viga = 512x128 (U x V) = 4:1 → 0.88 u de largo x 0.22 u de ancho; material `_MainTex`/`_BaseMap` scale.x = **1.136364** (1/0.88) → 1 tile cada 0.88 u con `textureScale` del LR en (1,1).
- mástil = **768x64** (U x V) = 12:1 → 3 u de largo x 0.25 u de ancho (Stretch 1:1). El design lo anotaba "64x768"; se transpuso (misma relación 1:12, eje correcto). El pie queda en U=1 = índice 1 del LR (foot, `mitad - transform.up*3`).

## 5. Materiales / escena (assets-only; wiring en P3)

- `Assets/Materials/BalanceBeam.mat` (GUID `8bfa5ef0...`) y `Assets/Materials/BalanceMast.mat` (GUID `e5f082d3...`): copia YAML de `Assets/Prefabs/BalanceLineSombra.mat` (URP Lit **transparente alpha-blend** probado en LineRenderer en esta escena; el design decía "BalanceLine.mat URP Unlit alpha blend" pero `BalanceLine.mat` es URP Lit **opaque** y las tiras tienen alfa/gotas) con `_MainTex`/`_BaseMap` → tira respectiva, color blanco. Beam: scale.x 1.136364. Mast: scale 1.
- `Assets/Prefabs/BalanceLineSombra.mat`: retint en el lugar `_BaseColor`/`_Color` = (0.18, 0.08, 0.16, 0.55) (plum oscuro translúcido). Los LRs de sombra siguen con `LineaBalanzaSombra.png`, Stretch, width 0.481.
- **P3 (pendiente, Game.unity sólo bloques balanza, ambos boards)**: SplitBalance/(1) sprite → `6ad9e706...` fileID 21300000, localScale (0.1, 10.97) → (1.0713, 1.0713); Line LR material → `8bfa5ef0...`, width 0.08 → 0.22, textureMode 0 → 1 (Tile); LineaBase LR material → `e5f082d3...`, width 0.08 → 0.25 (Stretch queda); calibrar tile real de la viga en Play (si hiciera falta, ajustar `_BaseMap` scale.x / `textureScale` del LR); sombras ya retint. Pans/varillas/columnas: refs de sprite existentes (in-place) y SplitBalance; `BalanceLeftArt/RightArt/Square (2)/Square/Base/Sombra` sin tocar.
- **Desvío LineaBalanza / ORPHAN_MOTIVO**: `Docs/art/provenance-v1.csv` está congelado con `game_board_line_01.png` en rol `con_pantalla`; declararla `sin_pantalla` en `ORPHAN_MOTIVO` sin cambiar la procedencia rompe `selftest_art_gates` (caso orphan espera `len(ORPHAN_MOTIVO)` == huerfanas medidas) y si además se quitan sus consumidores dispara `ORPHAN-STALE`. Por eso **no se toca `ORPHAN_MOTIVO` ni se borra `BalanceLine.mat`**: `LineaBalanza.png` y `BalanceLine.mat` quedan en su lugar (sin uso tras P3) para preservar la paridad de gates. Documentado como desvío consciente.

## 6. Previews / validación (0 CU)

- `proof_pieces.png` (1560x1360, sha `78ee641edc510fe4fbfc676d5d4f593c9226bb0d9560a367a9a59855955c8902`): cada pieza a tamano nativo + zoom, pan/columna/varilla a escala de juego, viga repetida al largo real (2.4 u = 228 px, tile 83.6 px, marcas rojas de costura) y a 1.67x (4 tiles), mástil vertical a escala de juego (285x24 px), unidad armada 0.42x.
- `mockup_p2_rest.png` (900x1900, sha `ef33ed999c3deac1ac53900963459ec7f9c8610c0377ba417688db57de6581ae`): captura real `play-smoke/pve-game.png` con placeholder borrado (`balanza_art.erase_old_balance`) y las 2 sub-balanzas armadas a escala de juego (95 px/u, medido en la captura): columnas en x=225.5/672, tope y=603; vigas 2.4 u a y=1790; panes 148x72 en centros x=111.5/339.5/555.5/786.5, y=1671; varillas; mástiles 3 u hacia abajo (el pie queda fuera de cuadro en reposo: geometría real del rig).
- `mockup_p2_assembled.png` (520x1520, sha `051034803070c0c85081801eb748a2bb6471fc5721f464907216c2a9275bfdc2`): unidad completa a escala de juego sobre plum (columna 10.97 u, viga 2.4 u, panes 1.56 u, mástil 3 u con pie visible).
- Lectura: pan y viga/mástil se leen bien sobre plum; columna oscura con borde teal (antes era gris clara con la banda de M2-B, por eso el redraw); el pie del mástil en juego mide 0.25 u de ancho (24 px) = chico por diseño (LR width 0.25); si en P3 se ve demasiado chico, subir width obliga a re-exportar la tira en proporcion (no estirar V). El mástil en `mockup_p2_rest` casi no se ve porque nace en la viga (y=1790) y baja 285 px → fuera de cuadro (1900). Viga a 21 px de alto: se lee la franja teal + gotas magenta; en la captura real P3 confirmar contraste.

## 7. Comandos

```
python tools/art/balanza_pieces.py pan    Docs/art/evidence/concepts/v72-balanza-pieces/raw_pan_A.png "Assets/Sprites/V3_images/balanza 3.png"
python tools/art/balanza_pieces.py column-redraw Assets/Sprites/Balance/balance_column_01.png
python tools/art/balanza_pieces.py beam   Docs/art/evidence/concepts/v72-balanza-pieces/raw_beam_B.png Assets/Sprites/Balance/balance_beam_strip.png
python tools/art/balanza_pieces.py mast   Docs/art/evidence/concepts/v72-balanza-pieces/raw_mast_A.png Assets/Sprites/Balance/balance_mast_strip.png
python tools/art/balanza_pieces.py rod    Assets/Sprites/Balance/balance_mast_strip.png "Assets/Sprites/V3_images/balanza 2.png"
python tools/art/balanza_pieces.py proof  Docs/art/evidence/concepts/v72-balanza-pieces "Assets/Sprites/V3_images/balanza 3.png" Assets/Sprites/Balance/balance_column_01.png Assets/Sprites/Balance/balance_beam_strip.png Assets/Sprites/Balance/balance_mast_strip.png "Assets/Sprites/V3_images/balanza 2.png" Docs/art/verify/partida/play-smoke/pve-game.png
python tools/art/balanza_pieces.py selftest
```

## 8. Deliveries

`Docs/art/deliveries-v1.csv` (append al final, blob desde HEAD, filas ajenas del working tree intactas):
```
game_board_balance_bar_left_01.png,f010d37de98685c46bf3f05c8abe85f7f8f18df70e8a6476cb0bb2c6d3316241,layer,2026-12-31
game_board_balance_bar_right_01.png,aa5a1afbf37e271a74a6094174102a7787da2deef938cc315ec88bf0a49d021a,layer,2026-12-31
```
`game_board_line_shadow_01.png` / `LineaBalanzaSombra.png` no cambian bytes (solo se retintó el material), no llevan fila. `LineaBalanza.png` no cambia.
