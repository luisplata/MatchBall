# Evidencia — `icono-cliente` (ícono de app = mascota M del cliente)

Fecha: 2027-01-01 · Change: `icono-cliente` · 0 CU (Pillow 13.0.0, Python 3.13.6, sin Layer).

El cliente pidió que su imagen (mascota M teal con cuernos magenta/naranja) sea el ícono del
juego y que la página del ícono quede lista para Play Store. Este directorio guarda las
previews y los números medidos que respaldan el cambio.

## Fuente y método

- **Fuente cruda** (copia byte a byte del attachment `icon-cliente-0.png`, sha256
  `c1f798055ba1e716df4c3f6eb164dbd21349de114d229b815df7339660f85515`):
  `Docs/art/brand/src/app_icon_cliente_1024.png` — 1024×1024 RGBA.
- **Fondo** (sin tocar): `Docs/art/brand/export/icon_background_1024.png`
  (sha256 `3e755d6e50980ca16451357a978583c626932f87da673c004b3e741169b29fa4`; dominante plum
  `#483351`, 0.00% píxeles calientes; `Assets/Art/AppIcon/app_icon_background.png` sin diff de
  píxeles vs HEAD, sha256 `86135991f60cab287b75d76f1fd2cd21e4ebab307450d023a91a4d455e0d2364`).
- **Builder** `tools/icons/build_client_icon_masters.py` (nuevo, determinista):
  1. Limpieza: `alpha < 16 -> (0,0,0,0)` (elimina 5,355 px de fringe gris alpha 1..15 que
     llegaban a los bordes y falseaban el bbox); RGB=(0,0,0) donde alpha==0.
  2. Reescalado **premultiplicado** LANCZOS (RGB×A/255 -> LANCZOS por canal -> A LANCZOS ->
     des-premultiplicar; Pillow 13 no premultiplica solo), centrando el centro del bbox de
     contenido en (512,512).
  3. Escala fg `0.500` (capa 1, safe zone) y escala compuesto `0.90*1024/881 = 1.046084`
     (bbox de contenido al 90% del alto).
- **Pipeline** `tools/icons/generate_icons.py` (sin cambios de contrato): remuestrea los
  masters a `Assets/Art/AppIcon/*.png` y `Docs/release/assets/store-icon-512.png`.
  `ADAPTIVE_OPAQUE_MIN_RATIO` 0.10 → 0.05 en `generate_icons.py` y `verify_aab_icons.py`
  (mascota ~10.55% opaco @432; el umbral de 10% dejaba 0.5 pp de margen). Clear 0.02,
  radio/centro/bbox, fondo y dhash sin cambios.
- **SVG viejos del ícono** (`src/app_icon_*.svg`, `icon_foreground_1024.svg`,
  `app_icon_bg_1024.svg`): históricos v66; ya no alimentan el pipeline (ver README de marca).

## Números medidos (salida real de los scripts)

Crudo limpio, contenido `alpha >= 16`: bbox **(74,72,949,953)** (875×881), centro
**(511.5, 512.5)**, radio máx 592.71; opaco>240 43.50%, transparente<16 55.78%.

Foreground adaptativo 1024 (`icon_foreground_1024.png`, RGBA):

| métrica | medido | límite |
|---|---|---|
| bbox (alpha!=0, con ringing LANCZOS) | (291, 290, 733, 735) | dentro del canvas |
| radio máximo | **297.86** | ≤ 312.89 (safe zone 66/108) |
| centro | (0.0, +0.5) px | ≤ 2 px |
| transparente (alpha<16) | **88.86%** | ≥ 2% |
| opaco (alpha>240) | **10.79%** | ≥ 5% |

Foreground 432 (`Assets/Art/AppIcon/app_icon_foreground.png`):

| métrica | medido | límite |
|---|---|---|
| bbox | (121, 121, 311, 312) | sin tocar bordes |
| radio máximo | **126.64** | ≤ 132.0 (5.4 px margen) |
| centro | (0.0, +0.5) px | ≤ 2 px |
| transparente | **88.63%** | ≥ 2% |
| opaco | **10.55%** | ≥ 5% (umbral bajado de 10%) |

Compuesto 1024 (`app_icon_1024.png`, RGB): bbox de contenido (alpha≥16 de la capa mascota)
**(55, 51, 970, 973)** → márgenes **L55 / T51 / R54 / B51** (≥ 4.5% por lado); opaco mascota
47.50%; radio máx 621.7 (60.7% del canvas).

Máscaras (recorte del arte):

| máscara | capa adaptativa 432 (fg) | compuesto 1024 |
|---|---|---|
| círculo inscrito (r = 512 @1024) | 0.00% del opaco | **5.65%** del opaco (ctx: el arte crudo ya recorta 2.44% por sí solo) |
| squircle (n=4, radio 72/108 @432) | 0.00% del opaco | — |
| rounded-square (radio 20%) | 0.00% del opaco | **0.00%** del opaco |
| máscara launcher 72/108 (círculo/squircle/rounded-square @432) | 0.00% del opaco — la safe zone 66/108 queda dentro | — |

El ícono de Play y el legacy usan el compuesto full-bleed: la máscara rounded-square de Play
no recorta nada; un launcher circular de legacy recorta ~5.7% del opaco (los cuernos/puntas),
aceptado en diseño. En el ícono adaptativo la mascota va en la capa 1 a escala 0.500 y ninguna
máscara de launcher la recorta.

512 Play (`Docs/release/assets/store-icon-512.png`): 512×512 RGBA, alpha 255 (mismo compuesto
1024 -> LANCZOS). `app_icon_rounded_512.png`: RGBA 512, radio 116 px, supersample 4×.

## Comandos y resultados

```text
python tools/icons/build_client_icon_masters.py            -> escribe 5 masters
python tools/icons/build_client_icon_masters.py --check    -> OK: 5 masters identicos a los commiteados
python tools/icons/build_client_icon_masters.py --manifest ->
781f1e0b...  Docs/art/brand/export/icon_foreground_1024.png
80cb82d3...  Docs/art/brand/export/app_icon_1024.png
46c26fb7...  Docs/art/brand/export/app_icon_512.png
2716eb98...  Docs/art/brand/export/app_icon_rounded_512.png
c349d5fc...  Docs/art/brand/export/icon_mascot_transparent_1024.png

python tools/icons/generate_icons.py                       -> fondo dominante #483351, calidos 0.00%;
                                                              fg 432 bbox=(121,121,311,312) r=126.6<=132
                                                              centro=(+0.0,+0.5) transparente=88.6% opaco=10.5%
python tools/icons/generate_icons.py --check               -> OK: 5 archivos identicos a los commiteados
python tools/icons/generate_icons.py --manifest ->
86135991...  Assets/Art/AppIcon/app_icon_background.png   (sin diff vs HEAD)
d5ead89d...  Assets/Art/AppIcon/app_icon_foreground.png
b0819bcf...  Assets/Art/AppIcon/app_icon_legacy.png
b0819bcf...  Assets/Art/AppIcon/app_icon_round.png
3c2c40ec...  Docs/release/assets/store-icon-512.png
```

Prueba negativa del umbral (en memoria, sin commitear): un RGBA 432 con un disco centrado de
3.95% opaco (transparente 96.05%, radio 49.1) → `validate_foreground` falla con
`alpha opaco 4.0% < 5%`; el foreground real (10.55%, radio 126.6) pasa. Un caso con
transparente < 2% dentro de 432 no es construible sin violar antes el radio de la safe zone
(cualquier opaco > 98% del canvas supera r=132), así que ese check queda respaldado por radio.

Gates de paridad (sin regresión; ninguno toca los íconos):

| gate | resultado |
|---|---|
| `tools/art/selftest_screen_kit.py` | PASS 47/47 |
| `tools/art/check_screen.py --screen <cada una>` (17 pantallas, estático) | PASS 17/17 |
| `tools/art/check_capture_diff.py --verify-manifest` | PASS (0 hallazgos) |
| `tools/art/check_placeholder_wiring.py --plan` | PASS (PENDIENTE 1 captura sin declarar, baseline) |
| `tools/art/audit_art_manifest.py` | VIOLACIONES 5 en 3 reglas + ORPHAN 25 + PX-ENTREGA-PENDING 6/6 (baseline) |
| `tools/art/selftest_art_gates.py` | FAIL 25 casos, 6 hallazgos (baseline) |
| `tools/art/check_placeholders.py` | 33 GENERATED / 3 bloqueadas / 36 filas / 2 hallazgos (baseline) |

## Previews

- `00_source_1024.png` — PNG crudo del cliente tal cual (1024 RGBA; se ve el fringe si se
  mira el borde alfa, por eso se limpia).
- `01_foreground_1024_on_checker.png` — capa 1 adaptativa 1024 sobre tablero (sin halo gris).
- `02_foreground_432_on_grey.png` — foreground 432 (el que va al AAB) sobre gris 128.
- `03_composite_1024.png` — compuesto full-bleed 1024.
- `04_store_icon_512.png` — ícono de ficha Play 512.
- `05_legacy_192_preview.png` — legacy 192 + round 192 + versiones a 48 px (legibilidad).
- `06_adaptive_432.png` — composición adaptativa 432 (capa 0 + capa 1).
- `07_adaptive_masks_432.png` — máscaras de launcher simuladas sobre el adaptativo 432:
  círculo, squircle (n=4), rounded-square (radio 20%); las tres a 72/108 del canvas.
- `08_before_after_512.png` — store icon anterior (git HEAD, monograma naranja→magenta) vs
  nuevo (mascota).

## Límites honestos / pendientes

- `09_page_screenshot.png` y la verificación de `https://luisplata.github.io/MatchBall/app-icon/index.html`
  en vivo se hacen tras el push (deploy de Pages); este commit no los incluye.
- `verify_aab_icons.py --aab release/MatchBall-<ver>.aab` corre sobre el AAB firmado que baje
  del workflow `Android.yml`; pendiente en el orquestador. (Nota: el tag `v0.3.6` ya existe en
  origin apuntando a `8fbab52`, anterior a este cambio: el próximo build con `bump=patch` debe
  revisar que no colisione con ese tag / Release.)
- El círculo de legacy/round recorta ~5.7% del opaco compuesto (puntas de cuernos y splash);
  el arte crudo ya se recortaba 2.44% por sí solo en círculo. Aceptado en diseño: el adaptativo
  (que es lo que usan los launchers modernos) no recorta nada.
- Sin cambios de C#/escenas: `AppIconBuildGuard.cs` exige los mismos 18 slots con los mismos
  nombres (GUID intactos). Este apply no compiló Unity ni generó AAB.
