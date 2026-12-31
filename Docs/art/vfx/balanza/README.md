# balanza — arte de la balanza (change `balanza-art`)

Fecha 2026-12-30 · Layer workspace "Curious Scrupulous Guan" (`f961d473-cc56-4193-aad7-e2a65c0d24f4`) · sesión Layer `b49edae5-e1be-4e50-93b0-7320445064f7` (`balanza-art`) · tope CU del change **24** (nominal 20).

Reemplaza el arte placeholder de la balanza del tablero (columnas blancas finas, LineRenderer blanco de viga y mástil, cards grises de pans, varilla naranja) por un look oscuro brillante con gotas y neón, en 3 slices: **S1 P1 opciones (gate humano)** → S2 P2 piezas → S3 P3 integración + verificación. Detalle de plan: `sdd/balanza-art/{explore,proposal,spec,design,tasks}` (engram, proyecto matchball). Este README se amplía en S2/S3.

## 1. Ledger de Layer

| # | Llamada | Modelo / params | Est. CU | Real CU | inference_id | file_id salida | Resultado |
|---|---|---|---|---|---|---|---|
| M1 | `estimate_model_run_price` + `run_model` batch 4 | `seedream-5.5`, `aspect_ratio: PORTRAIT_9_16_2K`, `transparency:false`, prompt LOOK_PROMPT_v1 + frase fallback, **sin `guidance_files`** (FALLBACK-PROMPT-ONLY), `session_name:"balanza-art"` | 4.0 | 4.0 | `bc03285a-6804-406b-8d7f-9c1caf0dfdf4` | A `b4b8e2bb-4e1e-47a3-b6c8-5c792bdf55b3`, B `9965ddd6-ffaf-4d25-a5da-48530a40a075`, C `555052fe-0cee-423b-a9e9-c379f9b28685`, D `576fa6b2-b76d-427d-ade0-8f36e5b0f55c` | 4 opciones válidas 1080x1920; gate humano abierto |

| M1r | `estimate_model_run_price` + `run_model` batch 4 | `seedream-5.5`, `aspect_ratio: PORTRAIT_9_16_2K`, `transparency:false`, prompt v2 (2D flat cartoon, corrección de estilo feedback cliente), **sin `guidance_files`**, `session_name:"balanza-art"` | 4.0 | 4.0 | `f4f727c5-73da-4b36-9742-ff3fb6fe0774` | A `a690a26b-8f79-45c2-bcb2-32b0a44a4444`, B `663f9cfd-584b-464e-9bc9-f53671f19b9a`, C `3a7e0982-9cc9-4a99-aa76-cf10188d6c2e`, D `fc5e52f7-05eb-46d5-b157-59fad4816671` | 4 PNG 1080x1920 RGB; A/B/C válidas y en estilo cartoon; **D descartada** (mástil flotando despegado de la viga) |
| M2-A | `estimate_model_run_price` + `run_model` batch 2 | `seedream-5.5`, `aspect_ratio: SQUARE_2K`, `transparency:true`, ref `raw_A` (`a690a26b...`) `reference_image` w0.85, prompt pan, `session_id: ca91b48f...` | 2.8 | 2.8 | `e745c6e1-d3f6-4897-afe9-d70b52a24fd4` | A `a79239b9-4844-4871-bfdc-c883bb61081d`, B `88ff84a7-710e-4038-8f4a-13b7f0cf74ba` | 2 PNG 1440x1440 RGBA (alfa nativo). **Pick A** para pan |
| M2-B | estimate + run batch 2 | `seedream-5.5`, `aspect_ratio: PORTRAIT_9_16_2K`, `transparency:true`, ref raw_A w0.85, prompt columna v1 | 2.8 | 2.8 | `cd9af259-aac3-445a-b15b-88f46263fa23` | A `fe179a42-4059-4ea9-a7db-a7789f4b2704`, B `25a17ad7-94dd-46d8-9d0e-b9c80496862d` | 2 PNG 1080x1920 RGBA; columna 1:6.6 (no 1:16): no usada |
| M2-Br | estimate + run batch 2 | `seedream-5.5`, custom `width:480 height:1920`, `transparency:true`, ref raw_A w0.85, prompt columna v2 (1/4 del ancho del marco) | 2.8 | 2.8 | `d3f321ea-3e12-40a6-988d-6036dc741061` | C `d86685f3-4af6-426e-b66d-e8e31c6db8a6`, D `4e8c7887-e209-4bf6-83fb-0fa590df10dc` | 2 PNG 480x1920 RGBA; 1:7.2 y 1:4.2: no usadas -> **fallback Pillow redraw 0 CU** |
| M2-C | estimate + run batch 2 | `seedream-5.5`, custom `width:1920 height:480` (4:1), `transparency:true`, ref raw_A w0.85, prompt viga | 2.8 | 2.8 | `b95088c3-8497-45d4-bdec-d4597eee4d53` | A `feb5c957-ced6-40bf-828f-e7e56204d62f`, B `c6f1829c-ebd5-479a-a1d9-d2d251fddad5` | 2 PNG 1920x480 RGBA. **Pick B** (barra de borde a borde, sin topes) |
| M2-D | estimate + run batch 2 | `seedream-5.5`, custom `width:3840 height:320` (12:1), `transparency:true`, ref raw_A w0.85, prompt mástil | 2.8 | 2.8 | `4df31d69-87df-45e2-8d68-a40c038d57d0` | A `f53a44f2-932d-4a7b-9ab6-76f3328abe61`, B `fbb48bd4-3040-4d59-a6ef-553878b80abf` | 2 PNG 3840x320 RGBA. **Pick A** (palo sin tope + splash) |

Notas del ledger:
- `estimate_model_run_price` (M1): 4 CU; saldo 229.84963 → 225.84963; `has_sufficient_creative_units true`, `needs_confirmation false`.
- `get_workspace`: antes `229.84963` CU; después de M1 `225.84963` CU → **gastado 4.0 CU**.
- M1r (reintento pedido por el cliente: "muy realista y desentona con el resto"): estimado 4 CU (saldo 225.84963 → 221.84963); real 4.0 CU (`get_workspace` antes `225.84963`, después `221.84963`); COMPLETE en ~31 s; sesión `ca91b48f-44a3-4f2a-961c-3066a8ee063c`. Prompt v2 = mismo brief con una variable cambiada (dirección de arte: 2D flat vector cartoon, contornos oscuros gruesos, cel-shading, negativos anti-render). Evidencia en `Docs/art/evidence/concepts/v72-balanza-options/`.
- **Gastado acumulado change: 22.0 CU (M1 4 + M1r 4 + P2 14). Disponible: 207.84963 CU.** Tope 24 → quedan 2.0 CU sin usar (no alcanza para otro batch de 2 con referencia = 2.8).
- P2 real: 5 batches x 2 imgs x **1.4 CU/imagen con `reference_image`** = 2.8 c/u = **14.0 CU** (prompt-only batch 4 = 4.0; ref batch 4 = 5.6, por eso batch 2 con referencia para no pasar el tope P2 de 16). Detalle/P2 en §3.

## 2. P1 — Opciones de look (slice S1, gate humano)

Estado: **completo; usuario eligió v72 A (2026-12-31)**. Evidencia en `Docs/art/evidence/concepts/v71-balanza-options/` (`raw_A..D.png`, `contact.png`, `mockup_A..D.png`, `notes.md`, `index.html`) y `v72-balanza-options/` (+ `pick.png`).

- **FALLBACK-PROMPT-ONLY**: la referencia del usuario no estaba disponible como archivo (`C:/Users/luis_/AppData/Local/Temp/opencode/balanza-ref.png` ausente). Se corrió el prompt del design sin `guidance_files`.
- Prompt (verbatim): LOOK_PROMPT_v1 + frase de fallback — ver `v71-balanza-options/notes.md` §2.
- Captura de los mockups: `Docs/art/verify/partida/play-smoke/pve-game.png` (900x1900 real con tablero visible), porque `Docs/art/verify/partida/capture/partida_900x1900.png` es baseline de UI que oculta el mundo (desvío documentado).
- Pillow 0 CU: `tools/art/balanza_art.py` (`contact`, `mockup`, `selftest`); determinismo verificado (dos corridas, mismos sha256). Escala uniforme: ancho 820 px = hueco real de la balanza (818 px entre pans).
- Residuos de reconstrucción del fondo viejo en los mockups (zona de pans/orbe IA): no son arte; desaparecen en P3.
- Baseline de gates al iniciar S1 (solo registro, sin cambios): `check_placeholder_wiring.py --plan` PASS 0 hallazgos; `audit_art_manifest.py` FAIL (baseline del spec: 5 violaciones / 3 reglas); `selftest_art_gates.py` FAIL 25 casos / 6 hallazgos; `balanza_art.py selftest` PASS 5/5.

### Elección del usuario

- [ ] A  -  [ ] B  -  [ ] C  -  [ ] D   (v71, fecha: ____) → copiar `raw_<X>.png` a `v71-balanza-options/pick.png` y anotar acá.
- [x] **A**  -  [ ] B  -  [ ] C   (v72 2D cartoon; D descartada) → `v72-balanza-options/pick.png` = `raw_A.png` (sha256 `96e26505546109712ba71db9899dd77167a1393bf2290b8e29772e6c9c65a20d`). **Elegido por el usuario el 2026-12-31** (composite mostrado con estilo v72-A: cuencos oscuros con labio teal, viga con franja teal + gotas magenta, mástil oscuro con pie splash naranja/magenta; flat 2D cartoon con contornos oscuros). Es la base de P2 (piezas) y P3 (integración).

### Reintento M1r — v72 (corrección de estilo pedida por el cliente)

Feedback del cliente sobre v71: "es muy realista y desentona con el resto" → se generó un segundo lote con el mismo brief y **una sola variable cambiada: dirección de arte 2D flat cartoon / vectorial** (contornos oscuros gruesos, cel-shading de 2–3 tonos planos + un brillo simple, negativos explícitos: NOT realistic / NOT 3D render / NOT photoreal, no realistic reflections/metal/glass/plastic specular, no AO/SSS/lens flare/studio lighting/cast shadows). Prompt v2 verbatim, variantes y shas: `Docs/art/evidence/concepts/v72-balanza-options/notes.md`. Mockups con el mismo `tools/art/balanza_art.py` (sin cambios) sobre `play-smoke/pve-game.png`.

- **A**: nivelada y simétrica, flat cartoon; losa oscura con franja teal + gotas magenta, cunas semibowl, pila naranja-teal-magenta, mástil cónico con charco naranja/magenta. **La más fiel al estilo del juego (recomendada).**
- **B**: viga fina inclinada (pesando), cunas oscuras con labio teal/magenta, pilas de 3 bolas, mástil cónico con charco. La más viva; pose inclinada y perspectiva leve.
- **C**: nivelada, hermana de A; gotas magenta largas en los extremos, cunas profundas, pila magenta-teal-naranja, charco en el pie. Algo más de brillo interno.
- **D**: **descartada** (mástil flotando despegado arriba de la viga, viga arqueada; no es armable).

## 3. P2 — Piezas (slice S2, look v72 A) — HECHO 2026-12-31

Evidencia completa (prompts verbatim, ledger, variantes, métricas, comandos): `Docs/art/evidence/concepts/v72-balanza-pieces/{notes.md,index.html,raw_*.png,proof_pieces.png,mockup_p2_rest.png,mockup_p2_assembled.png}`. Herramienta 0 CU: `tools/art/balanza_pieces.py` (`pan`, `column-redraw`, `beam`, `mast`, `rod`, `proof`, `check`, `selftest` PASS; determinista).

| Pieza | Archivo | Size / aspecto | Proceso | sha256 |
|---|---|---|---|---|
| Pan | `Assets/Sprites/V3_images/balanza 3.png` (in place, GUID `9121157b...`, meta intacto) | 223x109 RGBA | M2-A pick A: bbox alfa → fit uniforme 170x101 (margen 4), bbox opaco (26,4,196,105), centerX dx **-0.5 px** (centerX 0 en Square(2)); escena: 1.561x0.763 u (scale 0.7 uniforme) | `aa5a1afbf37e271a74a6094174102a7787da2deef938cc315ec88bf0a49d021a` |
| Varilla (rod) | `Assets/Sprites/V3_images/balanza 2.png` (in place, GUID `9d377ee7...`, meta intacto) | 9x134 RGBA | ventana 581x39 del vástago de la tira del mástil (U 0..~594, sin el pie), girada 90° CCW, resize uniforme a 9x134 | `f010d37de98685c46bf3f05c8abe85f7f8f18df70e8a6476cb0bb2c6d3316241` |
| Columna | `Assets/Sprites/Balance/balance_column_01.png` + `.meta` (GUID `6ad9e7062bde50ffafe8314f4fababaf`, sprite Single PPU100 pivot .5,.5 FullRect α-is-transparency, sin mips) | 64x1024 (1:16), opaco 60x1024 | **redraw Pillow 0 CU** paleta raw_A (contorno #1A0A14, cuerpo #393645, teal #30D4E3, brillo #6D6E7D, sombra #2B2330, glow #F5156F + #FF821F); M2-B/M2-Br salieron 1:6.6/1:7.2/1:4.2 y se descartaron. En escena scale (1.0713,1.0713) → 0.643 x 10.97 u | `527b99cf4889f434f51f13aad3fadefbd675c01202b7d30d46b17cdca99ab91d` |
| Viga (strip) | `Assets/Sprites/Balance/balance_beam_strip.png` + `.meta` (GUID `80587b0736f989c8be1dc6cc7b055a6e`, Default texture, Repeat U / Clamp V, PPU 100, bilinear, sin mips, sRGB) | 512x128 (U x V, 4:1) = 0.88 u x 0.22 u por tile | M2-C pick B (1920x480): ventana 4:1 deslizada x0=366 (1284x320) → resize uniforme 0.4; seam col0 vs col511 = 8.08/255 (≤ tol 10), sin seam-fix | `002d46813eb1148ca997886298c8d6a5a1e2316d99e29354e3386f82b1ecd2ef` |
| Mástil (strip) | `Assets/Sprites/Balance/balance_mast_strip.png` + `.meta` (GUID `91633c7819c9ade4904030f7f36e0930`, Default texture, Clamp, PPU 100, bilinear, sin mips, sRGB) | **768x64** (U x V, 12:1) = 3 u x 0.25 u, pie en U=1 | M2-D pick A (3840x320): ventana 12:1 anclada al pie x0=127 (3708x308) → resize uniforme 0.2. Vástago U=0 cov 0.859; pie cola U cov 0.444 | `f26cd733b9618b40dab505aafb88e1524c08ca7418e4ea6c555b4bc016c7b30d` |
| Materiales | `Assets/Materials/BalanceBeam.mat` (GUID `8bfa5ef01e5ecaecc401ee6bad830db6`), `BalanceMast.mat` (GUID `e5f082d3886db937374cd5a921fbf315`) + metas; carpeta `Assets/Materials(.meta)` nueva | — | copia de `BalanceLineSombra.mat` (URP Lit **transparente alpha-blend** probado en LineRenderer; `BalanceLine.mat` es opaco y no sirve para tiras con alfa), `_MainTex`/`_BaseMap` → tira, blanco. Beam: `_MainTex`/`_BaseMap` scale.x **1.136364** (1/0.88 u). Mast: scale 1 (Stretch 1:1) | — |
| Sombra | `Assets/Prefabs/BalanceLineSombra.mat` (en el lugar) | — | retint `_BaseColor`/`_Color` = (0.18, 0.08, 0.16, 0.55) plum oscuro translúcido; LRs de sombra siguen Stretch width 0.481 con `LineaBalanzaSombra.png` | — |

**Orientación de tiras**: en `LineRenderer` la **U corre a lo largo de la línea** y la V a lo ancho (docs Unity + asset viejo `LineaBalanza.png` 305x10). La viga es 512x128 (U x V) y el mástil **768x64** (el design lo anotaba "64x768": se transpuso, misma relación 1:12, eje correcto; pie en U=1 = índice 1 del LR = foot). Materiales: el design decía copiar `BalanceLine.mat` ("URP Unlit alpha blend") pero es URP Lit opaco; se copió `BalanceLineSombra.mat`.

**Previews (0 CU)**: `v72-balanza-pieces/proof_pieces.png` (piezas nativo+zoom, viga repetida 2.4 u con costuras marcadas, mástil vertical, unidad armada), `mockup_p2_rest.png` (900x1900 sobre `play-smoke/pve-game.png`, 2 sub-balanzas a 95 px/u), `mockup_p2_assembled.png` (unidad completa a escala de juego). Lectura: pan/columna/viga se leen bien sobre plum; el pie del mástil mide 0.25 u (24 px) por diseño (LR width 0.25) y en reposo queda fuera de cuadro (la viga está en y≈1790, el mástil baja 285 px).

**Deliveries (append EOF, blob desde HEAD)**: `game_board_balance_bar_left_01.png,f010d37d...,layer,2026-12-31` (rod) y `game_board_balance_bar_right_01.png,aa5a1afb...,layer,2026-12-31` (pan). `LineaBalanzaSombra.png` no cambia bytes → sin fila.

**Desvíos P2**
1. Columna: redraw Pillow 0 CU (los 2 batches de columna no dan 1:16; la banda central de 62 px perdía el contorno y quedaba gris). §4 del design lo permitía sólo como crop de fallback; acá se redibujó con la paleta exacta de raw_A.
2. Tiras: mástil 768x64 (no 64x768) por el eje U del LineRenderer.
3. Materiales nuevos basados en `BalanceLineSombra.mat` (transparente) en vez de `BalanceLine.mat` (opaco).
4. Batch 2 con `reference_image` (1.4 CU/img) en vez de batch 4: el precio con referencia es 5.6/batch 4 y 4 batches = 22.4 > tope P2 16. Total real P2 14.0 CU.
5. **ORPHAN_MOTIVO / LineaBalanza.png**: no se tocó `art_ledger.py`; `Docs/art/provenance-v1.csv` está congelado con `game_board_line_01.png` rol `con_pantalla`: declararla `sin_pantalla` sin tocar la procedencia rompe `selftest_art_gates` (cuenta `len(ORPHAN_MOTIVO)`) y `ORPHAN-STALE` si se quitan consumidores. `LineaBalanza.png` y `BalanceLine.mat` quedan en su lugar (sin uso tras P3) para preservar la paridad de gates.
6. `BalanceLineSombra.mat` retint según design (a verificar/tunear en Play P3).

## 4. P3 — Integración y verificación (slice S3) — HECHO 2026-12-31

Evidencia y detalle completo: `Docs/art/verify/balanza-art/README.md` (método, tabla de capturas, gates). Resumen:

**Wiring final (`Assets/Scenes/Game.unity`, sólo bloques balanza, +18/−18, 9 bloques; ambos boards `Player (1)` 1594678063 y `Player (2)` 413823414):**
- `SplitBalance` y `SplitBalance (1)`: m_Sprite → `{fileID: 21300000, guid: 6ad9e7062bde50ffafe8314f4fababaf, type: 3}`; localScale (0.1, 10.97)/(0.099999994, 10.969999) → **(1.0713, 1.0713, 1)**. Hijo `sombra mas corta 2_0`: localScale (10, 0.074) → **(0.9334, 0.7577)** (ver calibración).
- `Balance/Line`: material → `8bfa5ef01e5ecaecc401ee6bad830db6` (`BalanceBeam`), widthCurve 0.08 → **0.22** (widthMultiplier 1), textureMode 0 → **1 (Tile)**, **textureScale (1, −1)**.
- `Balance/LineaBase`: material → `e5f082d3886db937374cd5a921fbf315` (`BalanceMast`), widthCurve 0.08 → **0.25**, Stretch (textureScale (1,1)).
- Sombras (`BalanceLineSombra.mat`, width 0.481, Stretch) sin cambio de refs; pan/varilla (`Square (2)`, `Square`) sin cambio de refs; posiciones, nombres, jerarquía y sortingOrder intactos.

**Calibración P3 (valores que difieren del plan, elegidos en Play):**
1. **`Line.textureScale = (1, −1)`**: con (1,1) Unity mapea la tira al revés en V (magenta de gotas arriba, teal abajo). Con y=−1 queda como v72 A / mockup: **teal en el borde superior, gotas magenta colgando abajo** (`calib-beam-v-before.png` vs `calib-beam-v-after.png` en verify). No cambia el tiling del material.
2. **Tile de viga 0.88 u confirmado** (3 repeticiones en una viga real de 2.6 u; material `_BaseMap/_MainTex` scale.x 1.136364; textureScale.x 1). Sin cambio de material.
3. **Sombra hija `sombra mas corta 2_0`**: con el scale uniforme nuevo, la escala local (10, 0.074) la convertía en una **banda horizontal oscura de 6.2 × 1.12 u** cruzando el tablero. Se fijó la escala local hija a (0.9334, 0.7577) para conservar el footprint original 0.58 × 11.46 u (tira vertical) — queda detrás de la columna nueva (0.686 u) sin banda visible (fondo (55,27,57) verificado en y≈1120).
4. Mástil: ancho 0.25 u (24 px), pie en el extremo índice 1; en reposo el pie queda fuera de cuadro (igual que el mockup P2), visible en tilt/derrame y en el board PvP flipeado (apunta hacia arriba).
5. PvP 180°: las LR son world-space; el flip V queda consistente con pantalla (teal arriba/magenta abajo) también en P2 flipeado, mientras columnas/panes/varillas/mástil rotan con el board. Aceptado, sin código.

**Smoke Play (Editor vivo, 900×1900, cámara→RenderTexture; `Time.timeScale`/AI suspendida para congelar):** `p1-rest.png` (reposo PvE look final, ambos boards), `p2-rest-pvp-flipped.png` (`PlayerBoardView.ApplyOrientation(true)`), `p1-imbalance-hold.png` (`PlayAsync(Imbalance)` real, pose 67° con columna `rotZ 293°`), `p1-objective-mid-*.png` (`Rig` p=0.35/0.65/0.90, columna escala 1.119×1.157 ±4.3°, restore exacto), `p1-overflow-spill-settled.png` (`PlayAsync(Overflow)` real + física real: columna aplastada 1.136×0.900, **pan izquierdo desprendido aterriza en cuadro** en `y=−8.40` sobre piso `y=−9.22`, bolas en cuadro, viga cortada al medio). `Release`: columna y LR restaurados exactos (`(-2.34,-1.83)`, rot 0, scale 1.0713; `useWorldSpace=true`), piso/rb/box destruidos; los panes los re-ancla el controlador a la última bola viva (en el smoke la partida siguió alimentando bolas). `BalancePhysicsSpill` sin cambios: `Square (2)` 223×109 @0.7 = 1.561×0.763 u, centerX 0, constantes 0.64/0.52/0.14 intactas. Límites honestos (no se re-corrió el harness sintético de 7 corridas de `balanza-cine-fisica`; Imbalance sobre pan ya hundido + cola en vuelo tiene artefactos preexistentes del Rig) en verify README §3.

**Gates post-P3 (paridad con baseline):** `audit_art_manifest` FAIL **5 viol / 3 reglas** (= baseline); `selftest_art_gates` FAIL **25 casos / 6 hallazgos** (= baseline); `check_placeholder_wiring --plan` **PASS 0**; `check_placeholders` FAIL 2 hallazgos ajenos (`game_board_zone_veil_01.png`, placeholders no tocados); `selftest_screen_kit` **47/47 PASS**; `check_capture_diff --verify-manifest` **PASS 0**; `balanza_pieces.py selftest` **PASS**; `check_screen` estático **17/17 PASS**; `--captures` partida/matchintro/victory/defeat PASS con `--fresh <baseline>` (sin capturas UI frescas: `Temp/screen-captures` no existe; las baseline de UI ocultan el mundo); `build_screen --dry-run` **0 writes** en 17. `matchintro` stale preexistente del trabajo ajeno `2800783` no tocado.

**CU:** 22.0 / 24 (P3 0 CU), saldo **207.84963**. Sin cambios `.cs`. Sin tocar `ORPHAN_MOTIVO`/`LineaBalanza.png`/`BalanceLine.mat` (paridad de provenance).
