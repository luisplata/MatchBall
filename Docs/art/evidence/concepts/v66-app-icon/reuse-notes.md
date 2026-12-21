# v66-app-icon — Icono de marca en el pipeline Android/Play y en el proyecto Unity

- Fecha: 2026-12-21. Repo `D:/Unity/MatchBall`, rama `main`.
- Pedido del usuario: "Armalo e incluye lo en el juego." (sobre el pipeline de iconos
  Android/Play y el icono de app final de `v65-brand`).
- **0 CU** (vectorial; masters de `Docs/art/brand/export/`).

## Icono final

- Monograma M de MatchBallance Display v1.1: gradiente naranja `#FFA33F` -> `#F17B10` ->
  `#EC0E4D` -> `#C40C40`, contorno tinta `#1A0E10` (ow 24), sombra 20, gotas teal/magenta/naranja/bone.
  Fondo: gradiente plum `#56395E -> #46324F -> #221222` + glow magenta.
- Ajuste de safe zone: altura de la M 410/1024 (antes 470) y gotas movidas hacia adentro para que
  TODO (M + contorno + sombra + gotas) entre en el circulo 66/108:
  radio maximo medido = 306.3 en 1024 = 131.1 en 432 (limite 132), centro (+1.5,-1.0).

## Masters y generador

- `tools/art/brand/build_brand_assets.py`: agrega `app_icon_bg_1024.svg` (solo fondo) y
  `icon_foreground_1024.svg` (M + gotas transparente); `monogram_1024.svg` ahora M sola.
- `tools/art/brand/export/`: `icon_background_1024.png` (RGB), `icon_foreground_1024.png`
  (RGBA), `app_icon_1024.png` (compuesto RGB); actualizados `app_icon_512.png`,
  `app_icon_rounded_512.png`, `monogram_transparent_1024.png` (re-copiados a v65-brand).
- `tools/icons/generate_icons.py` reescrito: solo remuestrea (LANCZOS) los 3 masters ->
  `Assets/Art/AppIcon/app_icon_background.png` (432 RGB), `app_icon_foreground.png` (432 RGBA),
  `app_icon_legacy.png` (192 RGB), `app_icon_round.png` (192 RGB), `Docs/release/assets/store-icon-512.png`
  (512 RGBA alpha 255). Valida masters: fondo dominante plum +-20 y 0% pixeles calientes;
  foreground: radio max <= safe zone, centrado <= 2 px, alpha clear >= 2% / opaque >= 10%.
  CLI igual (`--check`, `--manifest`). Manifiesto nuevo (sha256):
  - bg `86135991f60cab287b75d76f1fd2cd21e4ebab307450d023a91a4d455e0d2364`
  - fg `793de0246845f2b906308778aa5a3811a5cb06256cf47c566d58c6e32026b10d`
  - legacy/round `f89471ca7206ad131d9e4312a5fa18eb5e3ae5cc6d879eeca69d79a0905b111c`
  - store `1dc085e9b4b763edd50504f8e9c78cb746be9daa6cde9a63d4d865cb6ee766de`
- `tools/icons/verify_aab_icons.py`: reemplaza los checks del verde por marca:
  dominante plum `#46324F` +-20 por canal; opacidad full-bleed; `hot_ratio` (r>170 o g>120)
  <= 0.5% (detecta la M/gotas pegadas en la capa 0); `mean_abs_diff` contra
  `Assets/Art/AppIcon/app_icon_background.png` reescalado a cada densidad <= 14/255 (detecta
  fondos viejos/ajenos); resto (density coverage, anydpi layers, foreground alpha, dhash legacy
  vs store-icon <= 8) igual.
  Probado con AAB sintetico: PASS (`dhash 1/64`, fg 82.7%/16.6%); negativos FAIL: fondo verde
  `#22B14C` (dominante y diff 63.8) y fondo con la M pegada (10.71% calidos).
- `Docs/release/play-store.md`: seccion `## Icono` reescrita (tabla, comando de chequeo hot=0,
  masters, exit codes del verificador) y borrador de apelacion actualizado al artwork nuevo.

## Unity

- PNG regenerados en `Assets/Art/AppIcon/` (mismos paths/tamanos/modos/GUIDs de `.meta`),
  `AssetDatabase.Refresh()`, luego `DarkVoid.AppIcons.AppIconBuildGuard.Apply()` por MCP
  `execute_code` (reflexion; `PlayerSettings` es `UnityEditor.PlayerSettings`):
  `CountAppliedSlots() = 18` (Adaptive 6 x background+foreground, Round 6, Legacy 6);
  `AssetDatabase.SaveAssets()`.
- `ProjectSettings/ProjectSettings.asset` tenia cambios ajenos (keystore/static batching) que NO
  se commitearon; los slots ya apuntaban a los mismos PNG/GUIDs asi que no hizo falta tocarlo.

## Wave

- `Docs/art/evidence/concepts/v66-app-icon/`: `launcher_preview.png`,
  `adaptive_masks_preview.png`, `before_v65_compliance_icon_512.png`, `store-icon-512.png`,
  `legacy_192.png`, `layer_background_432.png`, `layer_foreground_432.png`,
  `adaptive_composite_432.png`, `index.html`, este archivo.
- `Docs/art/evidence/concepts/index.html`: seccion v66-app-icon arriba de v65-brand.
