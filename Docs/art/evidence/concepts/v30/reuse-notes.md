# v30 — Store produccion (Screen Kit v1.2) — notas de reuso y aprobacion

- Contrato: `Docs/art/screens/store.md` (`reference.wave = "v15"`, `art_dir = "Store"`, escena
  `Assets/Scenes/MainMenu.unity`, 4 piezas, 4 nodos, 1 estado de captura `store` con kit v1.2
  `show`/`hide`/`place`, 16 probes, 58 `preserve_docs`, 19 docs en `expected_fields`, 0 C#
  nuevo, 0 archivos del kit). El contrato se valida recien tras el parche P2 de la escena
  (docs nuevos `2085000001-031`; antes `load_contract` falla por nodos inexistentes).
- Concepto de referencia: `Docs/art/evidence/concepts/v15/store.jpg` (562x1000), sha256
  `9b73c1ed14a8d9d955dba67229db42e1c46bb5bd1f26e831be33d18161fe2ed9`. Escala uniforme
  `s = 900/562 = 1.6014235`, `x=(px-281)*s`, `y=(500-py)*s`. Re-medido en P1a (Pillow):
  placa ink `(27,15,17)`, drips teal/naranja, barra bone `(199,188,186)`, tabs contenedor ink,
  activo teal `(5,165,165)` con barra bone, inactivo plum con pill `(37,19,41)`, back pill
  teal `(9,161,166)`, gloss `(122,219,219)`, flecha bone `(226,212,206)`, sombra base
  `(4,110,116)`. Sin personaje y sin texto horneado en imagenes.
- Presupuesto: **0 CU** (`estimated_cu: 0`, `cap_cu: 0`, `spent_cu: 0`); sin corridas Layer ni
  candidatos generados (reuse de `bg1.jpg`); acumulado del ciclo 13.6/120 CU. 3 piezas SVG
  rasterizadas @2x con Google Chrome 159.0.8154.112 headless (`--default-background-color=00000000`,
  `--force-device-scale-factor=1`, viewport exacto 2x); 0 costo Layer.
- Backdrop `ui_store_backdrop_01`: **composite reuse** 0 CU — copia byte-identica de
  `Docs/art/ui/bg/bg1.jpg` (1088x1920, sha256
  `238e61942785554e9ddd7aa1e5335788c4d33f206fea17d06ded2d624911339b`) en
  `Docs/art/ui/store/approved/ui_store_backdrop_01.jpg`; receta `fit cover lanczos`
  1088x1920 -> 1080x1920 (recorta 4 px por lado). Reinterpretacion declarada: fondo aprobado
  de MainMenu, misma paleta/familia que `store.jpg` pero swirls mas densos.
- Aprobacion: `maintainer (auto-delegated)`, fecha **2026-12-19**, `state = approved` en cada
  pieza. Pagina de revision: https://luisplata.github.io/MatchBall/v30/index.html (SVG:
  `https://luisplata.github.io/MatchBall/v30/store_` + nombre + `_preview_2x.png`; backdrop:
  `https://luisplata.github.io/MatchBall/v30/index.html`).

## Piezas SVG (3; rasters @2x en esta carpeta) + backdrop

| Pieza | Preview @2x | Tamano @2x | GUID | sha256 approved | review_url |
|---|---|---|---|---|---|
| `ui_store_title_01` | `store_title_preview_2x.png` | 1410x276 | `d8fe6fdb-3244-fb97-96cc-085015e619c7` | `f4b33df7847fd805646eb9399d59baafa2d77f1a2e36592e64534670d3c9c2cc` | `.../v30/store_title_preview_2x.png` |
| `ui_store_tabs_01` | `store_tabs_preview_2x.png` | 1304x186 | `c78acbb4-d367-5aab-8296-e10f7c650b73` | `6a29cf660315e46f8024faf67399aabee88ed7416705fc6be9fc84dd9aec8291` | `.../v30/store_tabs_preview_2x.png` |
| `ui_store_btn_back_01` | `store_btn_back_preview_2x.png` | 430x190 | `0132142c-eb33-60a0-d629-a41beebfed68` | `55125b406e9a94abc1d96f173aca6748f07f754a81d2645f549c6dae81ff92a0` | `.../v30/store_btn_back_preview_2x.png` |

Backdrop: `ui_store_backdrop_01` 1080x1920 opaco, `approved/ui_store_backdrop_01.jpg`
sha256 `238e61942785554e9ddd7aa1e5335788c4d33f206fea17d06ded2d624911339b`, GUID
`5c1f9963-b895-de67-2225-f8e72b7ffe96` (`5c1f9963b895de672225f8e72b7ffe96`), build
`fit cover lanczos` -> 1080x1920.

## Verificacion de rasters P1a

RGBA8, tamano exacto 2x, 4 esquinas alpha 0, bbox opaco >= 20% del canvas:

- `ui_store_title_01` 705x138 -> 1410x276, bbox (23,7,1389,275), cobertura opaca 0.801
  (placa ink `#1B0F11` x12..693 y14..124 rx38, rim `#2A1A1E`, barra bone `#C7BCBA`
  x181..524 y48..84 rx18, drips teal TL/TR y naranja BL/BR con contorno ink 5u).
- `ui_store_tabs_01` 652x93 -> 1304x186, bbox (4,4,1300,182), cobertura 0.922 (contenedor
  ink `#1B0F0F` rx44, tab activo teal glossy `#17B6BE->#05A5A5->#03949C` con barra bone,
  tab inactivo plum `#311B32` con rim `#4A2C4C`, pill `#251329` y barra `#1B0F11`).
- `ui_store_btn_back_01` 215x95 -> 430x190, bbox (4,4,426,184), cobertura 0.840 (contorno
  `#0B3B3F` rx45, cuerpo teal `#18BCC4->#09A1A6->#05777C`, gloss `#7ADBDB` + 2 burbujas
  `#B6ECEC`, sombra base `#046E74`, flecha bone `#E2D4CE` con sombra `#045F66`).
- Ningun SVG contiene elementos `text` ni `image`: paths/rects/elipses/gradientes/clips.

## Probes P1a (16; medianas medidas sobre rasters @2x y bg1 simulando los 3 tamanos)

Rangos del contrato con los ajustes P1a documentados en `Docs/art/screens/store.md`:

| # | estado | rect canvas | pieza | mediana RGB (1900/1600/1950) |
|---|---|---|---|---|
| 1 | store | [0,-430,40,16] | backdrop (bg1) | (52,18,42)/(47,15,36)/(53,18,42) |
| 2 | store | [-300,-420,30,16] | backdrop (bg1) | (254,2,123)/(255,1,123)/(255,3,124) |
| 3 | store | [330,-690,12,8] | backdrop naranja der-abajo (rect ajustado P1a) | (254,76,6)/(254,77,6)/(255,77,5) |
| 4 | store | [40,-780,12,8] | backdrop teal inferior (rect ajustado P1a) | (25,188,173)/(24,186,171)/(26,184,169) |
| 5 | store | [-187,614,30,12] | title placa ink | (27,15,17) |
| 6 | store | [-37,646,36,10] | title barra bone | (199,188,186) |
| 7 | store | [-296,662,12,8] | title drip teal | (6,166,168) |
| 8 | store | [-292,594,18,10] | title drip naranja | (246,118,19) |
| 9 | store | [-236,506,40,6] | tabs contenedor ink + velo | (40,28,28) |
| 10 | store | [-276,465,30,12] | tabs activo teal | (5,165,165) |
| 11 | store | [-161,465,40,8] | tabs barra bone | (199,188,186) |
| 12 | store | [64,465,14,10] | tabs pill interior plum | (37,19,41) |
| 13 | store | [-74,-650,12,10] | back pill cuerpo teal | (9,161,166) |
| 14 | store | [2,-613,30,6] | back pill gloss | (122,219,219) |
| 15 | store | [10,-647,10,7] | back pill flecha bone (rect ajustado P1a) | (226,212,206) |
| 16 | store | [2,-678,14,6] | back pill sombra base | (4,110,116) |

P3 confirma los 16 probes sobre las 3 baselines en `Docs/art/verify/store/README.md`.
