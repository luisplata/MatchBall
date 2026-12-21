# v65-brand — Identidad final: logo + tipografia (vectorial, 0 CU)

- Fecha: 2026-12-21. Repo `D:/Unity/MatchBall`, rama `main`.
- Pedido del usuario: "Terminemos de terminar el logo y la tipografia. Actualiza la pagina para ver
  como quedo todo."
- Cierre de la linea de marca iniciada en `game-logo` (exploracion #4851) y decidida por el
  cliente (Wordmark C `v50-logo/wordmark_candidate_c_d52d04f3.jpg` + 1.a M
  `v50-logo/monogram_candidate_a_d63b2d44.jpg`, feedback WhatsApp 2026-12-20).

## Que se hizo (0 CU, vectorial)

`tools/art/brand/build_brand_assets.py` importa los contornos de la tipografia propia
(`tools/art/typography/build_typography.py`, MatchBallance Display v1.1) y arma SVG en
`Docs/art/brand/src/`:

- `logo_primary.svg` (2200x1300, transparente) y `logo_on_ink.svg` (fondo tinta/plum + halo):
  lockup vertical fiel al Wordmark C elegido:
  - fila 1 "MATCH": naranja (gradiente #FFA33F -> #F17B10 -> #E96A05), arco jugueton
    (rotaciones -7..+7 grados, dy +14..-10), contorno tinta #1A0E10 (semiancho 15) + sombra
    tinta desplazada 18 px.
  - fila 2 "BALL" + bola glossy + "ANCE": teal (gradiente #39CBD0 -> #09A9B0 -> #068A90);
    la bola (r 142, centro en el hueco) con gradiente radial naranja->magenta, contorno tinta,
    brillo bone, 3 lunares (naranja/teal/bone). Letras = glifos de MatchBallance Display.
  - splash magenta (9 elipses + 8 chorros con stroke redondo) detras, gotas naranja (10) y
    teal (7) alrededor.
  - contorno por capas: pase de sombra (relleno+tinta) -> pase de contorno (solo stroke) ->
    relleno con gradiente; los contornos solapados internos de la fuente quedan tapados por
    el relleno (no hace falta boolean union).
- `app_icon_1024.svg`, `app_icon_512.svg`, `app_icon_rounded_512.svg`: icono de app con la M
  (glifo M de la brand font, gradiente #FFA33F -> #F17B10 -> #EC0E4D -> #C40C40, contorno
  tinta 24, sombra 20) sobre fondo plum (`#56395E -> #46324F -> #221222`) + glow magenta;
  gotas teal/magenta/naranja/bone; M de altura 470/1024 centrada (dentro del circulo del 66%
  de safe zone adaptativa). Version redondeada con `clipPath` rx 228/1024.
- `monogram_1024.svg`: solo el monograma M + gotas, transparente (logo chico / marca de agua).

Rasterizado con Chrome headless 159 (PNG) -> `Docs/art/brand/export/`:
- `logo_on_ink_2200x1300.png` (RGB, 789 KB)
- `logo_primary_transparent_2200x1300.png` (RGBA, 309 KB)
- `monogram_transparent_1024.png` (RGBA, 41 KB)
- `app_icon_512.png` (RGB, 156 KB), `app_icon_1024.png` (RGB, 536 KB),
  `app_icon_rounded_512.png` (RGBA, 175 KB)

## Tipografia (ya cerrada en v59/v60 y en uso)

- MatchBallance Display v1.1 (142 glifos). En Unity: `Assets/Fonts/MatchBallance/` TTF +
  `MatchBallance Display SDF.asset` (GUID `e8d387e46e6028b44be7d3f70cf99724`), ya aplicada en
  `Game.unity` (VICTORY/DEFEAT) y `PvPResult.unity` (WINNER + badge) por el change `resultados`
  (waves v63/v64-verify).

## Pagina

- `Docs/art/evidence/concepts/v65-brand/index.html` = hoja de identidad final (logo, icono,
  origen, tipografia, en juego, paleta, archivos).
- `Docs/art/evidence/concepts/index.html`: seccion v65-brand arriba de v64-verify.

## Pendiente (fuera de esta entrega)

- Pipeline de iconos Android/Play: hoy `tools/icons/generate_icons.py`,
  `tools/icons/verify_aab_icons.py`, `Assets/Editor/AppIconBuildGuard.cs`,
  `Docs/release/play-store.md` y `Docs/release/assets/store-icon-512.png` siguen con el icono
  verde #22B14C de compliance; migrarlos a este icono nuevo.
- Extender la brand font al resto de pantallas (MainMenu/botones/labels hoy LiberationSans SDF),
  con materiales TMP de outline equivalentes.
