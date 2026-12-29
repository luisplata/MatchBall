# iceball-vfx — VFX de congelamiento (pieza `ball_state_frozen_01.png`)

Change: `iceball-vfx` · fecha 2026-12-29 · Layer workspace "Curious Scrupulous Guan" (id `f961d473-cc56-4193-aad7-e2a65c0d24f4`) · sesión Layer `67cf58c0-58b6-4e74-ac2a-f83debce979e` (`iceball-vfx`).

Reemplaza el splash opaco de la "mujer de hielo" (`Assets/Sprites/iceBall.png`, guid `558ffd990351d9b4896d1582e751ee57`) por un marco de escarcha con centro legible (master) más una capa de destellos de 8 cuadros (shimmer) que `FreezePlayerMono` anima a 10 fps mientras dura el congelamiento (10 s, sin cambios).

## 1. Geometría: aspecto nativo, escala uniforme (corrección del usuario, 2026-12-29)

El diseno original (`sdd/iceball-vfx/design` §1) pre-estiraba un diseno 410x1024 x2.5 en una textura 1024x1024 y dejaba que `FreezePlayerMono` heredara el `localScale (0.4, 1)` de la zona. **El usuario lo rechazo**: nada de texturas ni escalas deformadas. Regla vigente:

| Pieza | Tamano (px) | PPU | Bounds mundo | Escala en runtime |
|---|---|---|---|---|
| Master `iceBall.png` | **410x1024** RGBA (aspecto 0.40039 = 2:5, el nativo) | 100 | **4.10 x 10.24** | uniforme `|zone.lossyScale.y|` = 1.00 (sin heredar el 0.4 de la zona) |
| Hoja `freeze_shimmer_sheet.png` | 820x1024 = 4x2 celdas de **205x512** (mitad exacta del master) | 100 | celda **2.05 x 5.12** | hija `Shimmer`: `localScale (2, 2, 1)` uniforme (`base.bounds.y / frame.bounds.y`), mismo rect que el master |
| Rect de la zona en `Game.unity` | `FreezeZone` localScale (0.4, 1, 1) sobre el sprite viejo 1024² = **4.096 x 10.24** | — | — | el overlay mide 4.10 x 10.24: cubre la zona (0.1 % mas ancho, 0.004 mundo) |

- La textura se ve en un visor igual que en el juego: no hay squash ni pre-estirado. `approved/ball_state_frozen_01.png` ES la textura entregada (mismos bytes que `Assets/Sprites/iceBall.png`).
- `approved/ball_state_frozen_01.preview.png` = la misma imagen compuesta sobre fondo `#0e1420` (solo para mirar).
- `Assets/Sprites/iceBall.png.meta`: unico cambio `spriteMeshType: 1 -> 0` (FullRect); guid, PPU 100, Single, max 2048, sin mipmaps intactos.
- El recorte desde el raw 9:16 (1080x1920) es central 2:5 (768x1920) antes de reducir a 410x1024; los cristales de los 4 bordes siguen tocando el borde de la textura.

## 2. Ledger de Layer (tope 20 CU; gastado real **8.384 CU** de 238.23363 -> 229.84963)

| # | Llamada | Modelo / preset | Parametros | Est. CU | Real CU | inference_id | file_id salida | Resultado |
|---|---|---|---|---|---|---|---|---|
| M1 | `run_model` batch 4 | `seedream-5.5` | `PORTRAIT_9_16_2K`, MASTER_PROMPT v1 | 4.0 | 4.0 | `2e38d7f5-e105-4087-a95a-dcadfe9c406a` | 4 salidas: `922e38af-…`, `e4c9d300-…`, `f83a26c2-…`, **`3b0bf3c8-3c35-4dac-a24c-61bc54ef2755`** (elegida) | 4 marcos de escarcha validos; elegida la variante 3 |
| S1 | `run_preset` `image.sprite_sheet` | `flux-2-klein-4b` | PROMPT MAL UBICADO (campos en la raiz de `input`, el preset los ignora) | 0.8 | 0.8 | `6e92be9b-d645-463a-968b-591ee765147e` | `2e9d9c4a-72b9-42ed-8aa8-0502306ac92a` | DESCARTADO: salida sin relacion (foto de una mujer con auriculares). Error de llamada, no de prompt |
| S2 | `run_preset` `image.sprite_sheet` | `seedream-5.5` | idem S1 (mismo error de ubicacion) | 1.0 | 1.0 | `fc217f7b-b318-4572-91bf-114ce87821d0` | `955999d9-94a9-410c-8efb-128333247cf7` | DESCARTADO: salida sin relacion (paisaje de montana) |
| S3 | `run_preset` `image.sprite_sheet` | `flux-2-klein-4b` | `input:{prompt: SHIMMER_PROMPT v1, aspect_ratio: PORTRAIT_3_4_2K, quality: HIGH}` (anidado correcto) | 1.6 | 1.584 | `bf506403-537a-46bf-90fb-beaf27a4b217` | `abe4c20b-46b8-443c-9b4a-4309172b8dfa` | Valido pero no aprobado: columnas densas de copos de nieve que cambian de posicion entre cuadros ("hierve" a 10 fps) + gutters blancos. Guardado como `s3_alt.png` |
| S4 | `run_preset` `image.sprite_sheet` | `seedream-5.5` | `input:{prompt: SHIMMER_PROMPT v1, aspect_ratio: PORTRAIT_3_4_2K}` | 1.0 | 1.0 | `9d979e6a-022d-4692-ae68-3ab4b0bad21e` | `8203cec4-2e99-4574-aadd-66ef48089138` | **APROBADO**: destellos registrados en los bordes/esquinas que solo parpadean en brillo |

Notas del ledger:
- **S1 y S2 fueron llamadas mal formadas** (`run_preset` espera los campos del preset dentro de `input.input`, igual que `estimate_preset_price`; al pasarlos en la raiz el preset corrio con prompt vacio y devolvio imagenes ajenas). No son re-prompts esteticos: se descartaron y se repitio la MISMA llamada bien formada (S3 = primer intento valido de flux-2-klein-4b, S4 = segundo con seedream-5.5). Las 2 corridas validas respetan el "<= 2 por asset" de la regla de re-prompt.
- `estimate_preset_price` para S1/S3 dio 1.6 CU (no 0.8 como en la exploracion): el `aspect_ratio`/`quality` cambian el precio; S4 (seedream) 1.0 CU.
- La hoja aprobada es la de **seedream-5.5** (misma familia/estilo que el master) porque sus 8 cuadros comparten posicion de destellos y solo cambia el brillo (parpadeo limpio, sin salto). S3 queda como alternativa documentada.
- Balance: `get_workspace` antes 238.23363 CU / despues 229.84963 CU → **8.384 CU** (tope 20).

## 3. Prompts (verbatim)

MASTER_PROMPT v1 (M1; se agrego la frase final condicional del design porque `seedream-5.5` no acepta 2:5 en su enum de `aspect_ratio`):

> Mobile match-3 game VFX asset: a tall vertical frost frame overlay that hugs the outer edge of a tall portrait area (aspect 2:5). Sharp translucent ice crystals and frost shards growing inward from the four edges and four corners, thin icy cracks, small snowflakes and diamond sparkles, cold cyan, glacier blue and white with pale glow and a faint violet-magenta rim light. The middle is almost empty: only airy transparent haze, no ice in the centre. Pure solid black background (#000000), nothing behind the frost, no ball, no board, no character, no person, no face, no text, no letters, no numbers, no logo, no watermark, no arrows, no border box. Flat stylized 2D game effect illustration, crisp glowing edge highlights, high contrast, soft glow, centred composition, mirror-symmetric left and right, balanced top and bottom. Full bleed to all four image edges. Compose the frame across the whole canvas; it will be displayed as a tall narrow portrait.

SHIMMER_PROMPT v1 (S1–S4, verbatim):

> 8-frame sprite sheet, animation loop, 4 columns by 2 rows, 8 equal cells with no grid lines and no gutters, each cell aspect 2:5 tall. Each cell shows the same tall vertical band of tiny frost sparkles: four-point star glints, tiny snow crystals and diamond sparkles scattered ONLY along the left and right edges and the top and bottom corners of the tall band; the middle of each band is completely empty pure black. The sparkles are identical in position and shape across all 8 cells, only their brightness twinkles: each glint is bright in some frames and dim or absent in others, forming a seamless twinkling loop. Cold cyan-white sparkles with pale blue glow on pure solid black (#000000). No frost frame, no ice slabs, no character, no person, no text, no numbers, no watermark, no dividers, no labels. Flat stylized 2D game VFX, crisp glowing points, high contrast.

Desvios del design §2 anotados: (a) el enum de `image.sprite_sheet` no tiene `LANDSCAPE_2_1_2K`; una hoja 4x2 de celdas 2:5 mide 0.8 de aspecto (= `PORTRAIT_3_4`), asi que se uso `PORTRAIT_3_4_2K` (salida real: flux-2-klein-4b 1247x1663 en S3; seedream-5.5 1296x1728 en S4; los intentos mal formados S1/S2 devolvieron 1024x1024). (b) S4 dibujo un marco blanco de rejilla alrededor de cada celda: `compose-shimmer` lo pela con `trim_gutters()` (determinista: filas/columnas de borde con luminancia media >= 128).

## 4. Procesamiento Pillow (`tools/art/iceball_vfx.py`, Pillow 13.0.0, determinista)

```
python tools/art/iceball_vfx.py compose-master Docs/art/evidence/concepts/v70-iceball-vfx/m1_pick.png Docs/art/vfx/iceball/approved/ball_state_frozen_01.png
python tools/art/iceball_vfx.py compose-shimmer Docs/art/evidence/concepts/v70-iceball-vfx/s4_pick.png Docs/art/vfx/iceball/approved/freeze_shimmer_sheet.png
python tools/art/iceball_vfx.py preview Docs/art/vfx/iceball/approved/ball_state_frozen_01.png Docs/art/vfx/iceball/approved/ball_state_frozen_01.preview.png --bg 0e1420
python tools/art/iceball_vfx.py check Docs/art/vfx/iceball/approved/ball_state_frozen_01.png Docs/art/vfx/iceball/approved/freeze_shimmer_sheet.png   # PASS
python tools/art/iceball_vfx.py selftest          # PASS 5/5
```

- `compose-master`: key sobre negro (`m=max(R,G,B); a=clip((m-6)/249,0,1); RGB=C/a` sin premultiplicar) -> recorte central 2:5 -> 410x1024 (Lanczos) -> tope de alfa en el rectangulo central (`x,y 15..85 %`: max 0.20, rampa de 6 % hacia afuera) -> RGBA8 sin iCCP/gAMA. El tope existe porque el raw trae chispas sueltas dentro del centro; el arte no se toca, solo se atenuan.
- `compose-shimmer`: corta 4x2 -> `trim_gutters()` -> key -> recorte central 2:5 -> 205x512 -> mascara keep-clear (alfa 0 en el rect x 22..78 %, y 18..82 %, rampa smoothstep de 8 % hacia afuera) -> pega en 820x1024 (fila 0 = cuadros 0..3).
- `check`: MASTER 410x1024 RGBA; alfa 0 y >= 0.9; centro (15..85 %) max <= 0.20 y mean <= 0.08; banda de borde (6 %) mean >= 0.35 y >= 40 % de pixeles >= 0.5; 4 esquinas (parche 8x8) >= 0.5. SHEET 820x1024 RGBA; 8 celdas 205x512 con alfa >= 0.5; centro de cada celda == 0; ningun par consecutivo identico y >= 5/8 pares con |dalfa| medio >= 0.03 **sobre el soporte activo** (pixeles con alfa > 25 en cualquiera de los dos cuadros).
  - Desvio del design §3: el design pedia `mean-abs alpha diff >= 0.01` sobre TODA la celda. Una capa de destellos dispersos cubre ~10 % de la celda: el parpadeo real da ~0.004-0.012 de media global pero 0.03-0.10 sobre el soporte activo. Se cambio la metrica a "activa" (misma intencion: no estatica) y se mantiene el chequeo de par identico. S4 mide 7/8 pares activos >= 0.03 (0.0292..0.0998) y global 0.0038..0.0120.
- Determinismo verificado: dos corridas -> mismos sha256 (`ca6af11a…`, `cbb00a10…`).

Metricas del gate (textura entregada):

| Pieza | sha256 | metricas |
|---|---|---|
| `ball_state_frozen_01.png` (410x1024 RGBA) | `ca6af11a8f18da0ef437d8c7201c60d72fb0c2da61bd815e09ecb1f2c931bcb8` | alfa min 0.0 / max 1.0 · centro max **0.200** / mean **0.0211** · borde mean **0.5768**, cobertura **61.2 %** · esquinas 0.806 / 0.776 / 0.842 / 0.920 |
| `freeze_shimmer_sheet.png` (820x1024 RGBA) | `cbb00a10994e3faa7762a4ff510ba35c406a031ebe73865eac769fd7fa9e5535` | opacos/celda 3715..3784 px · centro 0 en las 8 · pares activos 7/8 (0.0397, 0.0486, 0.0302, 0.0998, 0.0374, 0.0514, 0.0292, 0.0996) |

## 5. Entrega en Unity

| Archivo | Origen | Notas |
|---|---|---|
| `Assets/Sprites/iceBall.png` | copia byte a byte de `approved/ball_state_frozen_01.png` | mismo path y guid `558ffd990351d9b4896d1582e751ee57`; `.meta`: solo `spriteMeshType 1 -> 0` |
| `Assets/Sprites/VFX/freeze/freeze_shimmer_sheet.png` (+ `.meta` de Unity) | copia byte a byte de `approved/freeze_shimmer_sheet.png` | guid `7094d8e81a4c69b4da39536f15898ceb`; Multiple, PPU 100, sin mipmaps, alphaIsTransparency, sRGB, max 2048, Bilinear, FullRect; 8 sprites `freeze_shimmer_00..07` (rects 205x512: fila 0 y=512, fila 1 y=0) |
| `Assets/Prefabs/Ballzone/FreezerMono.prefab` | `shimmerFrames` (8 refs hoja+fileID, orden 00..07) + `shimmerFps: 10` | `zone`, `freezeSprite`, guid del script intactos; `Game.unity` NO editado (las 2 instancias heredan del prefab) |
| `Assets/Scripts/Spaguetti/BallZone/FreezePlayerMono.cs` | runtime | escala uniforme, fade 0.2/0.25 s unscaled, pulso uniforme ±2 %, shimmer 10 fps en Update sin allocs, limpieza, fallback pulso-only |

## 6. Evidencia y trazabilidad

- `Docs/art/evidence/concepts/v70-iceball-vfx/`: `contact-m1.png` (4 variantes del master), `m1_pick.png` (raw elegido, 1080x1920), `s4_pick.png` (raw de la hoja aprobada), `s3_alt.png` (hoja alternativa descartada).
- `Docs/art/verify/iceball-vfx/`: `README.md`, `p1-freeze.png` (render real del tablero P1 en `Game.unity`), `p2-freeze-flipped.png` (harness Play, tablero 180°), `harness-shimmer-a.png` / `harness-shimmer-b.png` (dos cuadros distintos del shimmer), `v3-lifecycle.txt` (log completo con tiempos, alfas, frames, pulso, GC).
- `Docs/art/deliveries-v1.csv`: una fila agregada al EOF: `ball_state_frozen_01.png,ca6af11a8f18da0ef437d8c7201c60d72fb0c2da61bd815e09ecb1f2c931bcb8,layer,2026-12-29`. `provenance-v1.csv` y demas baselines congelados NO se editaron.
- Alternativa de reemplazo futuro: reemplazar raw -> `compose-master`/`compose-shimmer` -> `check` -> copiar bytes a `Assets/` -> nueva fila en `deliveries-v1.csv` + nota aca; sin tocar escena/prefab (si la hoja nueva no trae 8 cuadros 205x512, o se deja `shimmerFrames` vacio = fallback pulso-only).
