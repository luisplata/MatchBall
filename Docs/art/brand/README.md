# Marca MatchBallance — logo final + tipografia

Assets finales derivados de la eleccion del cliente (Wordmark C `d52d04f3` + 1.a M
`d63b2d44`, ronda de logos `game-logo`), rehechos en vector con los glifos de la tipografia
propia **MatchBallance Display v1.1**. 0 CU (sin Layer en esta etapa).

- `src/` — SVG fuente (generados por `tools/art/brand/build_brand_assets.py`):
  - `logo_primary.svg` (2200x1300, transparente)
  - `logo_on_ink.svg` (2200x1300, fondo tinta/plum + halo)
  - `monogram_1024.svg` (transparente)
  - `app_icon_1024.svg`, `app_icon_512.svg`, `app_icon_rounded_512.svg`
- `export/` — PNG rasterizados con Chrome headless:
  - `logo_on_ink_2200x1300.png`, `logo_primary_transparent_2200x1300.png`
  - `monogram_transparent_1024.png`
  - `app_icon_512.png`, `app_icon_1024.png`, `app_icon_rounded_512.png`

Regenerar SVG: `python tools/art/brand/build_brand_assets.py`.
Rasterizar: Chrome headless (`--default-background-color=00000000` para PNG con alpha).

Ficha completa: `Docs/art/evidence/concepts/v65-brand/index.html`
(publicada en https://luisplata.github.io/MatchBall/v65-brand/index.html).

## Integracion en el juego

- **Iconos Android/Play**: integrados (wave `v66-app-icon`). `tools/icons/generate_icons.py`
  remuestrea los masters `export/icon_background_1024.png`, `export/icon_foreground_1024.png`
  y `export/app_icon_1024.png` a `Assets/Art/AppIcon/*.png` + `Docs/release/assets/store-icon-512.png`;
  `verify_aab_icons.py` valida la marca nueva; los 18 slots Android de Unity se re-aplicaron con
  `AppIconBuildGuard.Apply()` y el build los re-aplica solo. Runbook: `Docs/release/play-store.md` &sect;Icono.
- **Tipografia**: aplicada en `Game.unity`/`PvPResult.unity` (titulares de resultado);
  el resto de pantallas y MainMenu siguen todavía con LiberationSans SDF (pendiente).
