# Marca MatchBallance — logo final + tipografia + icono de app

Assets finales derivados de la eleccion del cliente (Wordmark C `d52d04f3` + 1.a M
`d63b2d44`, ronda de logos `game-logo`), rehechos en vector con los glifos de la tipografia
propia **MatchBallance Display v1.1**. 0 CU (sin Layer en esta etapa).

## Logo / monograma (vector vigente)

- `src/` — SVG fuente (generados por `tools/art/brand/build_brand_assets.py`):
  - `logo_primary.svg` (2200x1300, transparente)
  - `logo_on_ink.svg` (2200x1300, fondo tinta/plum + halo)
  - `monogram_1024.svg` (transparente)
- `export/` — PNG rasterizados con Chrome headless:
  - `logo_on_ink_2200x1300.png`, `logo_primary_transparent_2200x1300.png`
  - `monogram_transparent_1024.png` (historico como icono; sigue como identidad de marca)

Regenerar SVG de logo: `python tools/art/brand/build_brand_assets.py`.
Rasterizar: Chrome headless (`--default-background-color=00000000` para PNG con alpha).

Ficha completa: `Docs/art/evidence/concepts/v65-brand/index.html`
(publicada en https://luisplata.github.io/MatchBall/v65-brand/index.html).

## Icono de la app (mascota M del cliente — PNG + builder, vigente desde 2027-01-01)

El icono del launcher y de la ficha de Play es la **mascota M del cliente** (teal con cuernos
magenta/naranja), NO el monograma vectorial.

- **Fuente cruda** (no se modifica): `src/app_icon_cliente_1024.png` — 1024x1024 RGBA,
  copia byte a byte del PNG entregado por el cliente.
- **Fondo** (no se toca): `export/icon_background_1024.png` — capa 0 plum + glow, sin la mascota.
- **Builder**: `tools/icons/build_client_icon_masters.py` (Pillow, determinista; `--check`,
  `--manifest`). Limpia el fringe (`alpha < 16 -> 0`, RGB 0 bajo alpha 0), reescala
  premultiplicado (LANCZOS) centrando el bbox de contenido `(74,72,949,953)` y escribe:
  - `export/icon_foreground_1024.png` — RGBA 1024, capa 1 adaptativa: mascota a escala 0.500
    (radio max 297.86 <= safe zone 312.89; bbox (291,290,733,735); opaco 10.79%; transparente 88.86%).
  - `export/app_icon_1024.png` — RGB 1024, compuesto full-bleed: fondo + mascota con el bbox de
    contenido al 90% del alto (escala 1.046084; bbox (55,51,970,973), margenes L55/T51/R54/B51).
  - `export/app_icon_512.png` — RGB 512 (compuesto).
  - `export/app_icon_rounded_512.png` — RGBA 512 (radio 116 px, supersample 4x).
  - `export/icon_mascot_transparent_1024.png` — RGBA 1024, mascota transparente (cutout).
- **Pipeline de launcher/Play**: `tools/icons/generate_icons.py` remuestrea los masters a
  `Assets/Art/AppIcon/*.png` (background 432 RGB sin cambios, foreground 432 RGBA mascota,
  legacy/round 192 RGB) + `Docs/release/assets/store-icon-512.png` (512 RGBA); validaciones:
  radio <= 132 @432 (medido 126.6), centro <= 2 px (0.0, 0.5), transparente >= 2% (88.6%),
  **opaco >= 5% (~10.55% la mascota; el umbral bajo de 10% a 5%)**. `verify_aab_icons.py` valida
  el AAB publicado (capa 0 intacta, foreground ~10.5% opaco, dhash legacy vs ficha <= 8) y corre
  en CI (`Verify launcher icons in AAB`). Runbook: `Docs/release/play-store.md` §Icono.
- **SVG de icono historicos (v66)**: `src/app_icon_1024.svg`, `src/app_icon_512.svg`,
  `src/app_icon_rounded_512.svg`, `src/icon_foreground_1024.svg`, `src/app_icon_bg_1024.svg`
  siguen en el repo pero `build_brand_assets.py` los reescribe como monograma viejo y
  `generate_icons.py`/`build_client_icon_masters.py` YA NO los leen. No usarlos para el icono.
- **Pagina del icono**: `Docs/art/evidence/concepts/app-icon/index.html`
  (https://luisplata.github.io/MatchBall/app-icon/index.html) publica los PNG nuevos.
  Evidencia: `Docs/art/verify/icono-cliente/`.

## Integracion en el juego

- **Iconos Android/Play**: integrados (wave `v66-app-icon`, arte actualizado a la mascota del
  cliente en `icono-cliente`). Los 18 slots Android de Unity se re-aplicaron con
  `AppIconBuildGuard.Apply()` y el build los re-aplica solo; mismos nombres de archivo -> GUID intactos.
- **Tipografia**: aplicada en `Game.unity`/`PvPResult.unity` (titulares de resultado);
  el resto de pantallas y MainMenu siguen todavía con LiberationSans SDF (pendiente).
