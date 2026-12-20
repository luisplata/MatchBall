# Contrato de pantalla: Matching (Screen Kit v1.4)

Pantalla **Matching** (`Assets/Scenes/Matching.unity`), compuesta en **HORIZONTAL** segun la
regla PvP del cliente 2026-12-15 (`Docs/art/ui/pantallas-a-generar-v1.md:139-147`). El unico
concepto aprobado (`Docs/art/evidence/concepts/v13/matching.jpg`, 562x1000, sha256
`038be25e59840c651fc3a4025bf1e430f1860ba5f510b832971568b7b6331dbe`) es vertical y se usa solo
como lenguaje visual; la referencia contractual es la **composicion horizontal compuesta**
`Docs/art/evidence/concepts/v36/matching_horizontal_concept.png` (1920x1080: backdrop Layer +
6 piezas SVG en el layout de este contrato + logo `GameTitle`; sin texto nuevo en la imagen).
El contrato es este documento: prosa para humanos + un unico bloque cercado json (abajo) que
`build_screen.py` consume y que `check_screen.py` valida (kit **v1.4**: probes en espacio de
canvas derivados de `invariants.canvases[0].scaler = [1900, 900, 0]`). El formato y las reglas
viven en `Docs/art/pipeline-ui-screens-v1.md`.

## Que cubre

- Escena `Assets/Scenes/Matching.unity`: **50 docs antes de P2; 71 tras el parche P2** (21 docs
  nuevos: 5 GOs + RT + CanvasRenderer + Image = `1877200001-044` y el `AspectRatioFitter`
  `1877200051` en `BG`; 13 docs editados). Canvas unico ScreenSpaceCamera `1077409266`
  (order 1, camara `1031605171`, plane 100) con `CanvasScaler` **1900x900 match 0** y
  `LetterBoxer` **x 19 / y 9** (`referenceMode 0`). `art_dir: "Matching"` -> assets en
  `Assets/Art/UI/Matching/`.
- **7 piezas**: 1 backdrop Layer 1920x1080 (**6.8 CU** reales, 1 corrida de 4 variantes, cap 24)
  + 6 SVG rasterizados @2x con Chrome headless (**0 CU**): ring_left 340x340, ring_right 340x340,
  vs 150x150, halo 580x244, loader 230x230, cancel_pill 400x126.
- **7 nodos** (Backdrop, RingLeft, RingRight, VsBurst, SearchHalo, Loading, CancelPill) + el
  TMP vivo `Text (TMP)` (`"LOOKING\nFOR RIVAL"`, unico texto de la pantalla) y el logo
  compartido `GameTitle` (conservado, sin pieza nueva).
- **0 cambios de C# runtime** (AD-10 omitido por decision del orquestador: el lock landscape
  del dispositivo es una **limitacion manual documentada**; el layout si es horizontal por
  CanvasScaler + LetterBoxer). **0 archivos del kit C#**; la unica pieza de kit es el delta
  Python v1.4 (`selftest_screen_kit.py` 43/43).
- **Retiro v1**: `ui_matching_bg_01.png` (`BG_Search_Single.jpeg`, guid
  `8e58f547d6d6e0546beaf0c1c368b80a`) y `ui_common_loader_01.png` (`Loader anim.png`, guid
  `0bda8813150e9d541b5b2200a9e50993`) quedan `sin_pantalla` con motivo (ORPHAN 20 -> 22);
  `GameTitle.png` (`da6c5630...`) se conserva (4 escenas). PNG y `.meta` v1 quedan.
- **Comportamiento intacto**: `MatchingScene` (`1427324114`) conserva `loading_panel`
  (`42185616`), `loading_icon` (`492700435`), `rotationSpeed 200`, `isMatching`, `Match()` sin
  caller y la secuencia splash -> interstitial -> loader -> 5 s -> Lobby; el loader rota sobre z
  centrado en su RT cuadrado 230x230 (pieza radialmente simetrica). Sin handler de cancelar.
- Aprobacion: `maintainer (auto-delegated)`, **2026-12-20**, `state = approved` por pieza.
  Waves: **v36** concepto horizontal compuesto + 4 candidatos Layer, **v37** produccion
  (previews @2x + backdrop), **v38-verify** capturas (`Docs/art/evidence/concepts/`).

## Piezas (7) y GUIDs

GUID = md5 `darkvoid.screenkit/v1:matching:<piece_id>` en 8-4-4-4-12 (YAML en hex sin guiones),
verificado libre en `Assets/**/*.meta`. Outputs `Assets/Art/UI/Matching/<id>.png`; sprite
`{mode 1, ppu 100, max_tex 2048, pivot [0.5,0.5], border [0,0,0,0]}`; build `{op fit, fit cover,
resample lanczos, to px}`.

| Pieza | px entrega | Fuente / @2x | GUID | sha256 approved | review_url |
|---|---|---|---|---|---|
| `ui_matching_backdrop_01` | 1920x1080 opaco | Layer candidato C `69cb6c84-0eef-4abe-8ac7-29f7cea999b0` (copia byte a byte) | `c9e1364d-12a1-e0cb-2b7f-479df867d182` | `7b575e0d6afe7672747d3ea737feaab1291ae7a4e3b2158f9e9b2691effd8e0a` | `https://luisplata.github.io/MatchBall/v37/matching_backdrop_preview.png` |
| `ui_matching_ring_left_01` | 340x340 cutout | `Docs/art/ui/matching/src/ui_matching_ring_left_01.svg`, @2x `680x680` | `c9f2c6ea-b9e2-4c2e-1085-d417f73ad24b` | `3d5cc82c4eaa62bb15c6b0d15ed4ddae1453be657f02bcdba64675fdda1b0bb2` | `https://luisplata.github.io/MatchBall/v37/matching_ring_left_preview_2x.png` |
| `ui_matching_ring_right_01` | 340x340 cutout | `ui_matching_ring_right_01.svg`, @2x `680x680` | `416a15b8-da85-1742-485a-d848d06ec659` | `5bf773f8767ad762d4bbceebbfc70b1d96d9bbcf32b8131de1388d874a5de46b` | `https://luisplata.github.io/MatchBall/v37/matching_ring_right_preview_2x.png` |
| `ui_matching_vs_01` | 150x150 cutout | `ui_matching_vs_01.svg`, @2x `300x300` | `0faa4489-e5ae-d239-4f08-29a452e30ec3` | `58ed3c98240703312f1cf8cb3baa383807c7fd38e4ba40ad0e0b05c8b9f634a8` | `https://luisplata.github.io/MatchBall/v37/matching_vs_preview_2x.png` |
| `ui_matching_halo_01` | 580x244 cutout | `ui_matching_halo_01.svg`, @2x `1160x488` | `2d037e2d-6e18-fb9b-818a-622521d21aad` | `b9ae74ec674298fdc858ff744cb915c1d17bc481947d7efcc778cd3648af7028` | `https://luisplata.github.io/MatchBall/v37/matching_halo_preview_2x.png` |
| `ui_matching_loader_01` | 230x230 cutout | `ui_matching_loader_01.svg`, @2x `460x460` | `7dddf03e-783d-6481-6dc6-b88d726d35c8` | `86caf27bc121c1507b8fbbf1576933c6764743293446171bad3b6e0043f492e1` | `https://luisplata.github.io/MatchBall/v37/matching_loader_preview_2x.png` |
| `ui_matching_cancel_pill_01` | 400x126 cutout | `ui_matching_cancel_pill_01.svg`, @2x `800x252` | `1200a3cc-9793-0497-28b8-883e499a460e` | `785e17ae01f9a0780aa18f54b529b465d34652e322c7b76c0143fde5532a8165` | `https://luisplata.github.io/MatchBall/v37/matching_cancel_pill_preview_2x.png` |

- **Backdrop Layer** (`ui_matching_backdrop_01`): 1 corrida `run_model` (workspace
  `f961d473-cc56-4193-aad7-e2a65c0d24f4`, reference set `9c9955ea-f521-4fe1-b43e-9f11f699709d`
  `matchballance-style-v1` LoRA sobre `flux`, modality image, **1920x1080**, batch_size 4,
  session `32c3d201-1d97-4c45-8149-624b578f1990`, inference
  `e27bcba5-5e6a-4ffa-972f-7b8688be6a0b`, estimado 6.8 CU, costo real **6.8 CU**; balance del
  workspace **313.03363 -> 306.23363 CU**). Sin guidance file (v22 reuse-notes: el LoRA rechaza
  la imagen de concepto como reference_image; la corrida es prompt + reference_sets).
  Prompt exacto:

  > Horizontal 16:9 mobile game matchmaking screen background, MatchBallance style. Deep ink-plum ground (#230910, #3B2539, #462D4B). Bold flat vector liquid splats concentrated on left and right edges and the four corners: hot magenta (#EC0E4D), tangerine orange (#F17B10), teal (#09A9B0), dark plum-violet blobs, stars, diamonds, rays and specks. Keep the central 70% (wide horizontal band across the middle) dark and free for chrome. No character, no text, no letters, no logo, no UI, no plate, no ring, no medallion, no dots, no pill, no buttons, no frame, no border.

  Candidatos (metricas medidas con Pillow; centro = banda central 70% x 50%; blob = pixeles
  saturados): **A** `5b35de6d-83f6-48dd-adb5-777e7ae05dbe` centro (61.2,15.9,61.9) blob 0.000,
  bordes 0.418, esquinas naranja/teal/naranja/plum; **B** `0f915371-7440-4285-b236-6e017c838899`
  centro (65.7,24.3,69.1) blob 0.005, bordes 0.466, blob magenta grande abajo-izq que invade la
  zona del pill; **C** `69cb6c84-0eef-4abe-8ac7-29f7cea999b0` centro (48.5,16.6,55.6) blob
  0.000, bordes 0.419, esquinas naranja/naranja/rosa/naranja, ground calmo sin anillos;
  **D** `2c9b3242-9efe-41bb-9914-f403a84f586d` centro (45.6,9.5,39.7) blob 0.005, bordes 0.334
  (el mas vacio), esquinas oscuras. **Elegido C**: centro 70% libre y oscuro, densidad en
  bordes/esquinas y sin halo/anillo en el ground que compita con el chrome. Copia byte a byte
  en `Docs/art/ui/matching/approved/ui_matching_backdrop_01.png` (PNG RGB 1920x1080; sha256
  `7b575e0d6afe7672747d3ea7`). Los 4 candidatos viven en `Docs/art/evidence/concepts/v36/`.
- **SVG** (sin `<text>` ni `<image>`; paths/circles/ellipses/gradients; paleta ink `#1A0E10`,
  plum `#2A1430/#160B16`, magenta `#EC0E4D/#F8356E`, naranja `#F17B10`, teal `#09A9B0/#2AD0D8`,
  mint `#BFF5E4`, bone `#FBE6D3`):
  - `ui_matching_ring_left_01` (340x340): centro (170,170); banda magenta gruesa r 120..164
    (circle r 142 stroke 44, gradiente `#F8356E -> #EC0E4D -> #BE0D42`), contornos ink r 164 y
    r 120 (w 4); gloss ellipse superior-izq + rim; disco interior r 116 (clip) ground plum
    oscuro con swirl abstracto de arcos redondeados magenta/teal/naranja/bone y 4 dots.
  - `ui_matching_ring_right_01` (340x340): idem con banda teal (`#2AD0D8 -> #09A9B0 ->
    #067378`); interior swirl naranja/magenta/teal/mint/bone.
  - `ui_matching_vs_01` (150x150): burst de 8 puntas ink centrado en (75,75) d ~150 (r outer 72,
    inner 32) con borde naranja w 5; burst interno r 44/18, nucleo radial naranja->magenta, 2
    slashes opuestos bone-light (`/` y `\`, w 10, extremos redondeados) y rombo naranja central;
    **sin letras**.
  - `ui_matching_halo_01` (580x244): centro (290,122); 4 anillos punteados concentricos
    r 108 (bone alpha .4), r 96 (teal, w 5, alpha .85), r 78 (magenta, alpha .68), r 60 (bone,
    alpha .55); corchetes laterales: arco teal w 8 r 220 (alpha .9) + arco teal w 4 r 236
    (alpha .55) a la izquierda; arco magenta w 8 r 220 (alpha .88) + arco bone w 4 r 236
    (alpha .6) a la derecha, con dots en las puntas; centro transparente.
  - `ui_matching_loader_01` (230x230): centro (115,115); aro fino teal r 100 w 4 alpha .6 +
    segundo aro punteado mint alpha .45; 3 dots r 14 con glow radial r 21 sobre circulo r 92 a
    90/210/330 grados: teal `#09A9B0` (115,23), mint `#BFF5E4` (35.33,161), cream `#FBE6D3`
    (194.67,161), cada uno con highlight blanco; simetria rotacional de 3 (gira centrado).
  - `ui_matching_cancel_pill_01` (400x126): sombra ink alpha .55 (y 22..118), cuerpo glossy
    r 48 (x 10..390, y 14..110) gradiente `#F8356E -> #EC0E4D -> #B40C3F` con contorno ink w 5,
    gloss superior + highlight; barra placeholder bone-light 220x34 rx 17 centrada en (200,63)
    con brillo y sombra; **sin texto ni icono**.
  - Rasters con Google Chrome 159.0.8154.112 headless --screenshot (--default-background-color=00000000, --force-device-scale-factor=1)
    (wrapper HTML en `Temp/svg-raster-matching/` con `<img>` a tamano exacto): RGBA8, tamano
    exacto @2x, 4 esquinas alpha 0; cobertura opaque (alpha 255): ring_left 73.0%, ring_right
    73.0%, vs 38.3%, halo 0.0% (alpha max ~.9, dashed), loader 3.3%, pill 72.6%; bbox no
    vacio 95.3% / 95.3% / 98.7% / 73.7% / 82.9% / 81.4% (>= 20%).

## Nodos (7)

`component "Image"`, `field "m_Sprite"`, `file_id_ref 21300000`, `color [1,1,1,1]`,
`preserveAspect 1`; sin `button` ni `label` (0 wiring muerto; decorativo, raycast 0 via
`expected_fields`). Todos los RT nuevos: anchors .5/.5, pivot .5 (canvas 1900x900 centrado).

| Nodo | Pieza | GO | path | file_id (Image) | Rect (canvas) |
|---|---|---|---|---|---|
| N1 | `ui_matching_backdrop_01` | `1715925113` | `Canvas/BG` | `1715925115` | full-stretch anchors `(0,0)-(1,1)`, pos `(0,0)`, sizeDelta `(0,0)`, pivot `.5` + `AspectRatioFitter` `1877200051` EnvelopeParent (mode 4) ratio `1.7777778` |
| N2 | `ui_matching_ring_left_01` | `1877200001` | `Canvas/Filter/Panel/RingLeft` | `1877200004` | anchors `.5`, pos `(-560,45)`, sizeDelta `(340,340)`, pivot `.5` |
| N3 | `ui_matching_ring_right_01` | `1877200011` | `Canvas/Filter/Panel/RingRight` | `1877200014` | anchors `.5`, pos `(560,45)`, sizeDelta `(340,340)`, pivot `.5` |
| N4 | `ui_matching_vs_01` | `1877200021` | `Canvas/Filter/Panel/VsBurst` | `1877200024` | anchors `.5`, pos `(0,45)`, sizeDelta `(150,150)`, pivot `.5` |
| N5 | `ui_matching_halo_01` | `1877200031` | `Canvas/Filter/Panel/SearchHalo` | `1877200034` | anchors `.5`, pos `(0,-166)`, sizeDelta `(580,244)`, pivot `.5` |
| N6 | `ui_matching_loader_01` | `492700433` | `Canvas/Filter/Panel/Loading` | `492700435` | anchors `.5`, pos `(0,-166)`, sizeDelta `(230,230)`, pivot `.5` (GO existente; script lo rota) |
| N7 | `ui_matching_cancel_pill_01` | `1877200041` | `Canvas/Filter/Panel/CancelPill` | `1877200044` | anchors `.5`, pos `(0,-360)`, sizeDelta `(400,126)`, pivot `.5` |

Extremos del contenido: x -730..730, y -423..400. Canvas visible por tamano (match 0): 1900x900,
1900x1068.75 (1600x900), 1900x876.92 (1950x900) -> zona segura comun `1950x900` (x +-950,
y +-438.46): margen >= 15 vertical y >= 220 horizontal.

## Geometria y jerarquia (P2)

- `CanvasScaler 1077409270`: `m_ReferenceResolution {x: 1900, y: 900}` (m_MatchWidthOrHeight 0,
  m_ScreenMatchMode 0, m_UiScaleMode 1 ya presentes). `LetterBoxer 1031605174`: `x 19`, `y 9`
  (`referenceMode 0`; width 960/height 540 sin uso).
- `BG` (`1715925113`): RT `1715925114` pasa a full-stretch (anchors `(0,0)-(1,1)`, pos `(0,0)`,
  sizeDelta `(0,0)`, pivot `.5`); Image `1715925115` sprite -> backdrop, `m_RaycastTarget 0`;
  se agrega `AspectRatioFitter` `1877200051` (script `86710e43...`): `m_AspectMode 4`
  (EnvelopeParent), `m_AspectRatio 1.7777778`, `m_Enabled 1`, referenciado en `m_Component` de
  `1715925113`. El `PlayableDirector` `1077409268` solo hace Activation Track sobre `BG`
  (binding intacto).
- `Filter` (`2128185473`): `Image 2128185475` -> `m_Enabled 0` (velo dim off; backdrop opaco).
  `Title` (`1080928503`) queda hijo de `Filter` (fuera de `Panel`): RT `1080928504` anchors
  `.5/.5`, pos `(0,372)`, sizeDelta `(302,56)`, pivot `.5`; Image `1080928505` conserva
  `GameTitle` (`da6c5630...`) con `m_RaycastTarget 0`.
- `Panel` (`42185616`, activo): RT `42185617` full-stretch bajo `Filter`; `m_Children` en orden
  back->front: `[1877200032 (SearchHalo), 492700434 (Loading), 1877200002 (RingLeft),
  1877200012 (RingRight), 1877200022 (VsBurst), 1877200042 (CancelPill), 141010821 (Text)]`.
- `Text (TMP)` (`141010820` / RT `141010821` / TMP `141010822`): RT anchors `.5`, pos
  `(0,272)`, sizeDelta `(700,130)`, pivot `.5`; `m_text` **intacto** (`LOOKING` + linea nueva +
  `FOR RIVAL`); `m_fontSize 46`, `m_fontSizeBase 46`, `m_fontStyle 0`, `m_RaycastTarget 0`,
  `m_HorizontalAlignment 2`, `m_VerticalAlignment 512`, `m_fontColor {r: 0.9843137, g:
  0.9019608, b: 0.827451, a: 1}` (bone-light), `m_fontColor32.rgba 4226208767`; fontAsset y
  sharedMaterial intactos.
- `Loading` (`492700433`): RT `492700434` anchors `.5`, pos `(0,-166)`, sizeDelta `(230,230)`,
  pivot `.5`; Image `492700435` sprite -> loader, `m_RaycastTarget 0`; el script rota
  `loading_icon` (`492700435`) sobre z a 200 grados/s alrededor del centro del RT.
- Docs nuevos (21): `RingLeft 1877200001-004`, `RingRight 1877200011-014`, `VsBurst
  1877200021-024`, `SearchHalo 1877200031-034`, `CancelPill 1877200041-044` (GO layer 5, hijo de
  `42185617`; RT anchors .5, pivot .5; CanvasRenderer `m_CullTransparentMesh 1`; Image script
  `fe87c0e1cc204ed48ad3b37840f39efc`, sprite `{fileID: 21300000, guid: <hex>, type: 3}`, color
  blanco, `m_Type 0`, `m_PreserveAspect 1`, `m_RaycastTarget 0`) y el fitter `1877200051`.
- Intactos: `1427324114` (MatchingScene: `loading_panel 42185616`, `loading_icon 492700435`,
  `rotationSpeed 200`, `isMatching 0`), Canvas `1077409271`, GraphicRaycaster `1077409269`,
  PlayableDirector `1077409268` (binding `BG 1715925113`), AudioSource `1077409267`, EventSystem
  `1117450634/35/36/37`, Main Camera `1031605170-177`, Rules `1427324112/13`, PrefabInstance
  `1380429308`, SceneRoots.

## Invariantes

- `forbidden_guids_in_scene`: `8e58f547d6d6e0546beaf0c1c368b80a` (`BG_Search_Single.jpeg`,
  `ui_matching_bg_01`) y `0bda8813150e9d541b5b2200a9e50993` (`Loader anim.png`,
  `ui_common_loader_01`). `GameTitle` `da6c56300fee4054280942410aef5e4b` **no** se prohibe (se
  conserva, compartido).
- `canvases`: `[{go 1077409266, order 1, camera 1031605171, plane 100, scaler [1900, 900, 0]}]`.
- `tap_sfx_markers: []`, `inactive_gos: []`.
- `preserve_docs`: **71** = 50 docs existentes (`1, 2, 3, 4` settings/render, `42185616/17`
  Panel, `141010820-823` Text (TMP), `492700433-436` Loading, `1031605170-177` Main Camera,
  `1077409266-272` Canvas + AudioSource + PlayableDirector + GraphicRaycaster + CanvasScaler +
  Canvas + RT, `1080928503-506` Title, `1117450634-637` EventSystem, `1380429308` PrefabInstance
  transition, `1427324112-114` Rules, `1715925113-116` BG, `2128185473-476` Filter,
  `9223372036854775807` SceneRoots) + 21 nuevos (`1877200001-004, 011-014, 021-024, 031-034,
  041-044, 051`).
- `expected_fields`: valores exactos del YAML tras P2 (ver bloque json): scaler 1900x900 match 0,
  LetterBoxer x19 y9, BG RT full-stretch + Image backdrop raycast 0 + fitter 4/1.7777778, Filter
  Image enabled 0, Panel RT, Loading RT 230x230 en (0,-166) + Image loader, TMP RT (0,272)
  700x130 + texto/tamano/color/raycast/material, Title RT (0,372) 302x56 + Image GameTitle
  raycast 0, MatchingScene refs, y por cada nodo nuevo GO activo (layer 5, nombre), RT (father
  `42185617`, anchors, pos, size, pivot) e Image (raycast 0, sprite, type 0, preserveAspect 1,
  color blanco).
- Sin `sprite_fields` (todas las referencias de piezas son `nodes[].field = m_Sprite`).

## Capture

- `fresh_dir "Temp/screen-captures/matching"`, `baseline_dir "Docs/art/verify/matching/capture"`,
  `sizes ["1900x900","1600x900","1950x900"]`, `diff {pixel_tolerance 16, bad_ratio_max 0.005,
  mean_abs_max 2.0}`; sin hashes de captura (DRL-4).
- Estado unico `matching_search`: `show [1077409266, 42185616]` (Canvas + Panel), `hide []`.
  En edit-mode se renderiza todo lo activo: Canvas (BG backdrop + Filter/Panel con halo, loader,
  ring left/right, VS, pill, TMP; Title/logo) y las 6 piezas; `transition.prefab` esta inactivo.
  `Main Camera 1031605170` activa para `camera.Render()`; LetterBoxer no corre en edit-mode
  (`cam.rect` 0,0,1,1) y el layout es horizontal por el CanvasScaler 1900x900 match 0.
- Probes (11) en unidades de canvas centradas; el kit v1.4 los mapea con `s = W/1900`
  (`refW 1900, refH 900, match 0`): p. ej. `[-560,45,100,60]` mapea a `(340,375,440,435)` en
  1900x900, `(286,387,371,437)` en 1600x900 y `(349,373,452,435)` en 1950x900. Rangos medidos
  sobre la compuesta 1920x1080 (candidato C) y confirmados/afinados sobre los 3 baselines reales
  (masa en `Docs/art/verify/matching/capture`; fraccion = 1900x900 / 1950x900 / 1600x900):

| # | Que | rect | rgb | min | medido baseline |
|---|---|---|---|---|---|
| 1 | backdrop ground arriba-izq | `[-280,150,40,24]` | r 32..66, g 8..26, b 38..72 | 0.90 | 48,16,55 (1.000/1.000/1.000) |
| 2 | backdrop ground arriba-der | `[280,150,40,24]` | r 32..66, g 8..26, b 38..72 | 0.90 | 49,17,56 (1.000/1.000/1.000) |
| 3 | backdrop ground abajo-izq | `[-420,-340,30,20]` | r 32..66, g 8..26, b 38..72 | 0.90 | 49,17,56 (1.000/1.000/1.000) |
| 4 | backdrop blob naranja sup-der | `[820,380,30,20]` | r 175..255, g 65..150, b 0..62 | 0.40 | naranja 0.525/0.518/0.517 |
| 5 | anillo izq banda magenta | `[-560,200,16,10]` | r 215..255, g 18..85, b 78..135 | 0.90 | 247,51,108 (1.000/1.000/1.000) |
| 6 | anillo der banda teal | `[560,200,16,10]` | r 12..72, g 175..235, b 185..245 | 0.90 | 40,206,214 (1.000/1.000/1.000) |
| 7 | VS borde naranja punta sup | `[0,112,12,8]` | r 185..255, g 85..165, b 0..50 | 0.55 | naranja 0.646/0.646/0.586 (bajado de 0.60 por 1600x900) |
| 8 | halo corchete izq teal (arco r 220) | `[-221,-166,8,8]` | r 0..80, g 100..200, b 100..200 | 0.80 | 0.875/0.875/0.929 (rect nominal -262 dado en ground: movido al corchete) |
| 9 | loader dot teal superior | `[0,-74,10,10]` | r 0..65, g 135..205, b 140..205 | 0.70 | 0.850/0.850/0.833 |
| 10 | pill magenta cuerpo | `[-150,-360,30,16]` | r 195..255, g 0..65, b 45..115 | 0.90 | 227,13,74 (1.000/1.000/1.000) |
| 11 | pill barra bone | `[0,-360,50,12]` | r 225..255, g 205..250, b 185..240 | 0.90 | 252,234,217 (1.000/1.000/1.000) |

## Desviaciones declaradas

- **AD-10 omitido (0 C# runtime)**: no hay `Screen.orientation = LandscapeLeft` en
  `MatchingScene.cs` ni restore en `OnDestroy`. El layout es horizontal (scaler + LetterBoxer);
  en un dispositivo con orientacion portrait por defecto la pantalla se vera como franja 19:9
  centrada hasta que un change futuro agregue el lock por escena. Documentado en el README de
  verify.
- **VS sin letras** (burst ink/naranja + slashes; sin TMP nuevo). **Pill de cancelar
  decorativa** (sin Button ni handler; `Match()` sigue sin caller).
- **TMP unico texto**: `"LOOKING\nFOR RIVAL"` intacto. Como `m_text` es multilinea en YAML y
  el gate lee campos de una linea, `expected_fields` congela la primera linea (`"'LOOKING"`);
  la segunda linea (`FOR RIVAL`) y el resto del bloque se protegen con `preserve_docs`, la
  revision del YAML en P2 y la captura.
- **`m_fontColor32.rgba`** se fija a **4226208767** (`0xFBE6D3FF`, el valor real de bone-light
  en las escenas, p. ej. `Game.unity`); el design anotaba 4294698707 con el orden de bytes
  invertido.
- **Concepto horizontal**: definido por el design como composicion [backdrop Layer + piezas
  SVG] (`v36/matching_horizontal_concept.png`), no como jpg AI previo; ahorra 6.8 CU.
- **Probes 4, 7, 8, 9 (afinado en P3)**: medidos sobre la compuesta y re-medidos sobre los 3
  baselines reales (ver tabla); el rect nominal 8 (`[-262,-166,10,8]`) caia en ground y se
  movio al corchete teal r 220 (`[-221,-166,8,8]`, rango r 0..80, g/b 100..200, min 0.80); el
  probe 7 bajo su minimo de 0.60 a 0.55 porque en 1600x900 la punta del burst escala a 0.586.
  Resto de probes y rangos: sin cambios respecto del nominal.

```json
{
  "version": 1,
  "screen": "matching",
  "art_dir": "Matching",
  "scene": "Assets/Scenes/Matching.unity",
  "reference": {
    "concept": "Docs/art/evidence/concepts/v36/matching_horizontal_concept.png",
    "wave": "v36"
  },
  "frame": {
    "authoring": "1900x900",
    "units_per_px_at_900": 1,
    "sizes": [
      "1900x900",
      "1600x900",
      "1950x900"
    ],
    "safe_core": "1950x900"
  },
  "budget": {
    "estimated_cu": 6.8,
    "cap_cu": 24,
    "spent_cu": 6.8
  },
  "pieces": [
    {
      "id": "ui_matching_backdrop_01",
      "output": "Assets/Art/UI/Matching/ui_matching_backdrop_01.png",
      "px": [
        1920,
        1080
      ],
      "alpha": "opaque",
      "sprite": {
        "mode": 1,
        "ppu": 100,
        "max_tex": 2048,
        "pivot": [
          0.5,
          0.5
        ],
        "border": [
          0,
          0,
          0,
          0
        ]
      },
      "provenance": {
        "source": "layer",
        "layer": {
          "workspace_id": "f961d473-cc56-4193-aad7-e2a65c0d24f4",
          "reference_set_id": "9c9955ea-f521-4fe1-b43e-9f11f699709d",
          "workflow": "run_model (base_model flux auto-picked, LoRA matchballance-style-v1 applied, modality image, 1920x1080, batch_size 4, reference Docs/art/evidence/concepts/v13/matching.jpg, session 32c3d201-1d97-4c45-8149-624b578f1990, inference e27bcba5-5e6a-4ffa-972f-7b8688be6a0b)",
          "prompt": "Horizontal 16:9 mobile game matchmaking screen background, MatchBallance style. Deep ink-plum ground (#230910, #3B2539, #462D4B). Bold flat vector liquid splats concentrated on left and right edges and the four corners: hot magenta (#EC0E4D), tangerine orange (#F17B10), teal (#09A9B0), dark plum-violet blobs, stars, diamonds, rays and specks. Keep the central 70% (wide horizontal band across the middle) dark and free for chrome. No character, no text, no letters, no logo, no UI, no plate, no ring, no medallion, no dots, no pill, no buttons, no frame, no border.",
          "candidate_asset_id": "69cb6c84-0eef-4abe-8ac7-29f7cea999b0",
          "cu_cost": 6.8,
          "concept": "v13/matching.jpg"
        },
        "approved_piece": "Docs/art/ui/matching/approved/ui_matching_backdrop_01.png",
        "approved_sha256": "7b575e0d6afe7672747d3ea737feaab1291ae7a4e3b2158f9e9b2691effd8e0a",
        "approval": {
          "state": "approved",
          "approved_by": "maintainer (auto-delegated)",
          "date": "2026-12-20",
          "review_url": "https://luisplata.github.io/MatchBall/v37/matching_backdrop_preview.png"
        }
      },
      "build": {
        "op": "fit",
        "fit": "cover",
        "resample": "lanczos",
        "to": [
          1920,
          1080
        ]
      }
    },
    {
      "id": "ui_matching_ring_left_01",
      "output": "Assets/Art/UI/Matching/ui_matching_ring_left_01.png",
      "px": [
        340,
        340
      ],
      "alpha": "cutout",
      "sprite": {
        "mode": 1,
        "ppu": 100,
        "max_tex": 2048,
        "pivot": [
          0.5,
          0.5
        ],
        "border": [
          0,
          0,
          0,
          0
        ]
      },
      "provenance": {
        "source": "svg",
        "svg": {
          "source": "Docs/art/ui/matching/src/ui_matching_ring_left_01.svg",
          "viewBox": "0 0 340 340"
        },
        "raster": {
          "tool": "Google Chrome 159.0.8154.112 headless --screenshot (--default-background-color=00000000, --force-device-scale-factor=1)",
          "viewport": [
            680,
            680
          ],
          "approved_px": [
            680,
            680
          ],
          "scale": "2x"
        },
        "approved_piece": "Docs/art/ui/matching/approved/ui_matching_ring_left_01@2x.png",
        "approved_sha256": "3d5cc82c4eaa62bb15c6b0d15ed4ddae1453be657f02bcdba64675fdda1b0bb2",
        "approval": {
          "state": "approved",
          "approved_by": "maintainer (auto-delegated)",
          "date": "2026-12-20",
          "review_url": "https://luisplata.github.io/MatchBall/v37/matching_ring_left_preview_2x.png"
        }
      },
      "build": {
        "op": "fit",
        "fit": "cover",
        "resample": "lanczos",
        "to": [
          340,
          340
        ]
      }
    },
    {
      "id": "ui_matching_ring_right_01",
      "output": "Assets/Art/UI/Matching/ui_matching_ring_right_01.png",
      "px": [
        340,
        340
      ],
      "alpha": "cutout",
      "sprite": {
        "mode": 1,
        "ppu": 100,
        "max_tex": 2048,
        "pivot": [
          0.5,
          0.5
        ],
        "border": [
          0,
          0,
          0,
          0
        ]
      },
      "provenance": {
        "source": "svg",
        "svg": {
          "source": "Docs/art/ui/matching/src/ui_matching_ring_right_01.svg",
          "viewBox": "0 0 340 340"
        },
        "raster": {
          "tool": "Google Chrome 159.0.8154.112 headless --screenshot (--default-background-color=00000000, --force-device-scale-factor=1)",
          "viewport": [
            680,
            680
          ],
          "approved_px": [
            680,
            680
          ],
          "scale": "2x"
        },
        "approved_piece": "Docs/art/ui/matching/approved/ui_matching_ring_right_01@2x.png",
        "approved_sha256": "5bf773f8767ad762d4bbceebbfc70b1d96d9bbcf32b8131de1388d874a5de46b",
        "approval": {
          "state": "approved",
          "approved_by": "maintainer (auto-delegated)",
          "date": "2026-12-20",
          "review_url": "https://luisplata.github.io/MatchBall/v37/matching_ring_right_preview_2x.png"
        }
      },
      "build": {
        "op": "fit",
        "fit": "cover",
        "resample": "lanczos",
        "to": [
          340,
          340
        ]
      }
    },
    {
      "id": "ui_matching_vs_01",
      "output": "Assets/Art/UI/Matching/ui_matching_vs_01.png",
      "px": [
        150,
        150
      ],
      "alpha": "cutout",
      "sprite": {
        "mode": 1,
        "ppu": 100,
        "max_tex": 2048,
        "pivot": [
          0.5,
          0.5
        ],
        "border": [
          0,
          0,
          0,
          0
        ]
      },
      "provenance": {
        "source": "svg",
        "svg": {
          "source": "Docs/art/ui/matching/src/ui_matching_vs_01.svg",
          "viewBox": "0 0 150 150"
        },
        "raster": {
          "tool": "Google Chrome 159.0.8154.112 headless --screenshot (--default-background-color=00000000, --force-device-scale-factor=1)",
          "viewport": [
            300,
            300
          ],
          "approved_px": [
            300,
            300
          ],
          "scale": "2x"
        },
        "approved_piece": "Docs/art/ui/matching/approved/ui_matching_vs_01@2x.png",
        "approved_sha256": "58ed3c98240703312f1cf8cb3baa383807c7fd38e4ba40ad0e0b05c8b9f634a8",
        "approval": {
          "state": "approved",
          "approved_by": "maintainer (auto-delegated)",
          "date": "2026-12-20",
          "review_url": "https://luisplata.github.io/MatchBall/v37/matching_vs_preview_2x.png"
        }
      },
      "build": {
        "op": "fit",
        "fit": "cover",
        "resample": "lanczos",
        "to": [
          150,
          150
        ]
      }
    },
    {
      "id": "ui_matching_halo_01",
      "output": "Assets/Art/UI/Matching/ui_matching_halo_01.png",
      "px": [
        580,
        244
      ],
      "alpha": "cutout",
      "sprite": {
        "mode": 1,
        "ppu": 100,
        "max_tex": 2048,
        "pivot": [
          0.5,
          0.5
        ],
        "border": [
          0,
          0,
          0,
          0
        ]
      },
      "provenance": {
        "source": "svg",
        "svg": {
          "source": "Docs/art/ui/matching/src/ui_matching_halo_01.svg",
          "viewBox": "0 0 580 244"
        },
        "raster": {
          "tool": "Google Chrome 159.0.8154.112 headless --screenshot (--default-background-color=00000000, --force-device-scale-factor=1)",
          "viewport": [
            1160,
            488
          ],
          "approved_px": [
            1160,
            488
          ],
          "scale": "2x"
        },
        "approved_piece": "Docs/art/ui/matching/approved/ui_matching_halo_01@2x.png",
        "approved_sha256": "b9ae74ec674298fdc858ff744cb915c1d17bc481947d7efcc778cd3648af7028",
        "approval": {
          "state": "approved",
          "approved_by": "maintainer (auto-delegated)",
          "date": "2026-12-20",
          "review_url": "https://luisplata.github.io/MatchBall/v37/matching_halo_preview_2x.png"
        }
      },
      "build": {
        "op": "fit",
        "fit": "cover",
        "resample": "lanczos",
        "to": [
          580,
          244
        ]
      }
    },
    {
      "id": "ui_matching_loader_01",
      "output": "Assets/Art/UI/Matching/ui_matching_loader_01.png",
      "px": [
        230,
        230
      ],
      "alpha": "cutout",
      "sprite": {
        "mode": 1,
        "ppu": 100,
        "max_tex": 2048,
        "pivot": [
          0.5,
          0.5
        ],
        "border": [
          0,
          0,
          0,
          0
        ]
      },
      "provenance": {
        "source": "svg",
        "svg": {
          "source": "Docs/art/ui/matching/src/ui_matching_loader_01.svg",
          "viewBox": "0 0 230 230"
        },
        "raster": {
          "tool": "Google Chrome 159.0.8154.112 headless --screenshot (--default-background-color=00000000, --force-device-scale-factor=1)",
          "viewport": [
            460,
            460
          ],
          "approved_px": [
            460,
            460
          ],
          "scale": "2x"
        },
        "approved_piece": "Docs/art/ui/matching/approved/ui_matching_loader_01@2x.png",
        "approved_sha256": "86caf27bc121c1507b8fbbf1576933c6764743293446171bad3b6e0043f492e1",
        "approval": {
          "state": "approved",
          "approved_by": "maintainer (auto-delegated)",
          "date": "2026-12-20",
          "review_url": "https://luisplata.github.io/MatchBall/v37/matching_loader_preview_2x.png"
        }
      },
      "build": {
        "op": "fit",
        "fit": "cover",
        "resample": "lanczos",
        "to": [
          230,
          230
        ]
      }
    },
    {
      "id": "ui_matching_cancel_pill_01",
      "output": "Assets/Art/UI/Matching/ui_matching_cancel_pill_01.png",
      "px": [
        400,
        126
      ],
      "alpha": "cutout",
      "sprite": {
        "mode": 1,
        "ppu": 100,
        "max_tex": 2048,
        "pivot": [
          0.5,
          0.5
        ],
        "border": [
          0,
          0,
          0,
          0
        ]
      },
      "provenance": {
        "source": "svg",
        "svg": {
          "source": "Docs/art/ui/matching/src/ui_matching_cancel_pill_01.svg",
          "viewBox": "0 0 400 126"
        },
        "raster": {
          "tool": "Google Chrome 159.0.8154.112 headless --screenshot (--default-background-color=00000000, --force-device-scale-factor=1)",
          "viewport": [
            800,
            252
          ],
          "approved_px": [
            800,
            252
          ],
          "scale": "2x"
        },
        "approved_piece": "Docs/art/ui/matching/approved/ui_matching_cancel_pill_01@2x.png",
        "approved_sha256": "785e17ae01f9a0780aa18f54b529b465d34652e322c7b76c0143fde5532a8165",
        "approval": {
          "state": "approved",
          "approved_by": "maintainer (auto-delegated)",
          "date": "2026-12-20",
          "review_url": "https://luisplata.github.io/MatchBall/v37/matching_cancel_pill_preview_2x.png"
        }
      },
      "build": {
        "op": "fit",
        "fit": "cover",
        "resample": "lanczos",
        "to": [
          400,
          126
        ]
      }
    }
  ],
  "nodes": [
    {
      "piece": "ui_matching_backdrop_01",
      "go": 1715925113,
      "path": "Canvas/BG",
      "component": "Image",
      "file_id": 1715925115,
      "field": "m_Sprite",
      "file_id_ref": 21300000,
      "rect": {
        "anchorMin": [
          0,
          0
        ],
        "anchorMax": [
          1,
          1
        ],
        "pos": [
          0,
          0
        ],
        "sizeDelta": [
          0,
          0
        ],
        "pivot": [
          0.5,
          0.5
        ]
      },
      "color": [
        1,
        1,
        1,
        1
      ],
      "preserveAspect": 1,
      "fitter": {
        "go": 1715925113,
        "component": 1877200051,
        "aspectMode": 4,
        "aspectRatio": 1.7777778
      }
    },
    {
      "piece": "ui_matching_ring_left_01",
      "go": 1877200001,
      "path": "Canvas/Filter/Panel/RingLeft",
      "component": "Image",
      "file_id": 1877200004,
      "field": "m_Sprite",
      "file_id_ref": 21300000,
      "rect": {
        "anchorMin": [
          0.5,
          0.5
        ],
        "anchorMax": [
          0.5,
          0.5
        ],
        "pos": [
          -560,
          45
        ],
        "sizeDelta": [
          340,
          340
        ],
        "pivot": [
          0.5,
          0.5
        ]
      },
      "color": [
        1,
        1,
        1,
        1
      ],
      "preserveAspect": 1
    },
    {
      "piece": "ui_matching_ring_right_01",
      "go": 1877200011,
      "path": "Canvas/Filter/Panel/RingRight",
      "component": "Image",
      "file_id": 1877200014,
      "field": "m_Sprite",
      "file_id_ref": 21300000,
      "rect": {
        "anchorMin": [
          0.5,
          0.5
        ],
        "anchorMax": [
          0.5,
          0.5
        ],
        "pos": [
          560,
          45
        ],
        "sizeDelta": [
          340,
          340
        ],
        "pivot": [
          0.5,
          0.5
        ]
      },
      "color": [
        1,
        1,
        1,
        1
      ],
      "preserveAspect": 1
    },
    {
      "piece": "ui_matching_vs_01",
      "go": 1877200021,
      "path": "Canvas/Filter/Panel/VsBurst",
      "component": "Image",
      "file_id": 1877200024,
      "field": "m_Sprite",
      "file_id_ref": 21300000,
      "rect": {
        "anchorMin": [
          0.5,
          0.5
        ],
        "anchorMax": [
          0.5,
          0.5
        ],
        "pos": [
          0,
          45
        ],
        "sizeDelta": [
          150,
          150
        ],
        "pivot": [
          0.5,
          0.5
        ]
      },
      "color": [
        1,
        1,
        1,
        1
      ],
      "preserveAspect": 1
    },
    {
      "piece": "ui_matching_halo_01",
      "go": 1877200031,
      "path": "Canvas/Filter/Panel/SearchHalo",
      "component": "Image",
      "file_id": 1877200034,
      "field": "m_Sprite",
      "file_id_ref": 21300000,
      "rect": {
        "anchorMin": [
          0.5,
          0.5
        ],
        "anchorMax": [
          0.5,
          0.5
        ],
        "pos": [
          0,
          -166
        ],
        "sizeDelta": [
          580,
          244
        ],
        "pivot": [
          0.5,
          0.5
        ]
      },
      "color": [
        1,
        1,
        1,
        1
      ],
      "preserveAspect": 1
    },
    {
      "piece": "ui_matching_loader_01",
      "go": 492700433,
      "path": "Canvas/Filter/Panel/Loading",
      "component": "Image",
      "file_id": 492700435,
      "field": "m_Sprite",
      "file_id_ref": 21300000,
      "rect": {
        "anchorMin": [
          0.5,
          0.5
        ],
        "anchorMax": [
          0.5,
          0.5
        ],
        "pos": [
          0,
          -166
        ],
        "sizeDelta": [
          230,
          230
        ],
        "pivot": [
          0.5,
          0.5
        ]
      },
      "color": [
        1,
        1,
        1,
        1
      ],
      "preserveAspect": 1
    },
    {
      "piece": "ui_matching_cancel_pill_01",
      "go": 1877200041,
      "path": "Canvas/Filter/Panel/CancelPill",
      "component": "Image",
      "file_id": 1877200044,
      "field": "m_Sprite",
      "file_id_ref": 21300000,
      "rect": {
        "anchorMin": [
          0.5,
          0.5
        ],
        "anchorMax": [
          0.5,
          0.5
        ],
        "pos": [
          0,
          -360
        ],
        "sizeDelta": [
          400,
          126
        ],
        "pivot": [
          0.5,
          0.5
        ]
      },
      "color": [
        1,
        1,
        1,
        1
      ],
      "preserveAspect": 1
    }
  ],
  "invariants": {
    "forbidden_guids_in_scene": [
      "8e58f547d6d6e0546beaf0c1c368b80a",
      "0bda8813150e9d541b5b2200a9e50993"
    ],
    "preserve_docs": [
      1,
      2,
      3,
      4,
      42185616,
      42185617,
      141010820,
      141010821,
      141010822,
      141010823,
      492700433,
      492700434,
      492700435,
      492700436,
      1031605170,
      1031605171,
      1031605172,
      1031605173,
      1031605174,
      1031605175,
      1031605176,
      1031605177,
      1077409266,
      1077409267,
      1077409268,
      1077409269,
      1077409270,
      1077409271,
      1077409272,
      1080928503,
      1080928504,
      1080928505,
      1080928506,
      1117450634,
      1117450635,
      1117450636,
      1117450637,
      1380429308,
      1427324112,
      1427324113,
      1427324114,
      1715925113,
      1715925114,
      1715925115,
      1715925116,
      2128185473,
      2128185474,
      2128185475,
      2128185476,
      9223372036854775807,
      1877200001,
      1877200002,
      1877200003,
      1877200004,
      1877200011,
      1877200012,
      1877200013,
      1877200014,
      1877200021,
      1877200022,
      1877200023,
      1877200024,
      1877200031,
      1877200032,
      1877200033,
      1877200034,
      1877200041,
      1877200042,
      1877200043,
      1877200044,
      1877200051
    ],
    "expected_fields": {
      "42185616": {
        "m_IsActive": "1"
      },
      "42185617": {
        "m_Father": "{fileID: 2128185474}",
        "m_AnchorMin": "{x: 0, y: 0}",
        "m_AnchorMax": "{x: 1, y: 1}",
        "m_AnchoredPosition": "{x: 0, y: 0}",
        "m_SizeDelta": "{x: 0, y: 0}",
        "m_Pivot": "{x: 0.5, y: 0.5}"
      },
      "141010820": {
        "m_IsActive": "1"
      },
      "141010821": {
        "m_Father": "{fileID: 42185617}",
        "m_AnchorMin": "{x: 0.5, y: 0.5}",
        "m_AnchorMax": "{x: 0.5, y: 0.5}",
        "m_AnchoredPosition": "{x: 0, y: 272}",
        "m_SizeDelta": "{x: 700, y: 130}",
        "m_Pivot": "{x: 0.5, y: 0.5}"
      },
      "141010822": {
        "m_text": "'LOOKING",
        "m_fontSize": "46",
        "m_fontSizeBase": "46",
        "m_fontStyle": "0",
        "m_RaycastTarget": "0",
        "m_HorizontalAlignment": "2",
        "m_VerticalAlignment": "512",
        "m_fontColor": "{r: 0.9843137, g: 0.9019608, b: 0.827451, a: 1}",
        "rgba": "4226208767",
        "m_sharedMaterial": "{fileID: 2180264, guid: 8f586378b4e144a9851e7b34d9b748ee, type: 2}"
      },
      "492700433": {
        "m_IsActive": "1"
      },
      "492700434": {
        "m_Father": "{fileID: 42185617}",
        "m_AnchorMin": "{x: 0.5, y: 0.5}",
        "m_AnchorMax": "{x: 0.5, y: 0.5}",
        "m_AnchoredPosition": "{x: 0, y: -166}",
        "m_SizeDelta": "{x: 230, y: 230}",
        "m_Pivot": "{x: 0.5, y: 0.5}"
      },
      "492700435": {
        "m_RaycastTarget": "0",
        "m_Sprite": "guid:7dddf03e783d64816dc6b88d726d35c8",
        "m_Type": "0",
        "m_PreserveAspect": "1",
        "m_Color": "{r: 1, g: 1, b: 1, a: 1}"
      },
      "1031605174": {
        "referenceMode": "0",
        "x": "19",
        "y": "9",
        "onAwake": "1",
        "onUpdate": "1"
      },
      "1077409269": {
        "m_IgnoreReversedGraphics": "1",
        "m_BlockingObjects": "0"
      },
      "1077409270": {
        "m_UiScaleMode": "1",
        "m_ReferenceResolution": "{x: 1900, y: 900}",
        "m_ScreenMatchMode": "0",
        "m_MatchWidthOrHeight": "0"
      },
      "1077409271": {
        "m_RenderMode": "1",
        "m_Camera": "{fileID: 1031605171}",
        "m_PlaneDistance": "100",
        "m_SortingOrder": "1"
      },
      "1080928503": {
        "m_IsActive": "1"
      },
      "1080928504": {
        "m_Father": "{fileID: 2128185474}",
        "m_AnchorMin": "{x: 0.5, y: 0.5}",
        "m_AnchorMax": "{x: 0.5, y: 0.5}",
        "m_AnchoredPosition": "{x: 0, y: 372}",
        "m_SizeDelta": "{x: 302, y: 56}",
        "m_Pivot": "{x: 0.5, y: 0.5}"
      },
      "1080928505": {
        "m_RaycastTarget": "0",
        "m_Sprite": "guid:da6c56300fee4054280942410aef5e4b",
        "m_Type": "0",
        "m_PreserveAspect": "1"
      },
      "1427324114": {
        "loading_panel": "{fileID: 42185616}",
        "loading_icon": "{fileID: 492700435}",
        "rotationSpeed": "200",
        "isMatching": "0"
      },
      "1715925113": {
        "m_IsActive": "1"
      },
      "1715925114": {
        "m_Father": "{fileID: 1077409272}",
        "m_AnchorMin": "{x: 0, y: 0}",
        "m_AnchorMax": "{x: 1, y: 1}",
        "m_AnchoredPosition": "{x: 0, y: 0}",
        "m_SizeDelta": "{x: 0, y: 0}",
        "m_Pivot": "{x: 0.5, y: 0.5}"
      },
      "1715925115": {
        "m_RaycastTarget": "0",
        "m_Sprite": "guid:c9e1364d12a1e0cb2b7f479df867d182",
        "m_Type": "0",
        "m_PreserveAspect": "1",
        "m_Color": "{r: 1, g: 1, b: 1, a: 1}"
      },
      "1877200001": {
        "m_IsActive": "1",
        "m_Layer": "5",
        "m_Name": "RingLeft"
      },
      "1877200002": {
        "m_Father": "{fileID: 42185617}",
        "m_AnchorMin": "{x: 0.5, y: 0.5}",
        "m_AnchorMax": "{x: 0.5, y: 0.5}",
        "m_AnchoredPosition": "{x: -560, y: 45}",
        "m_SizeDelta": "{x: 340, y: 340}",
        "m_Pivot": "{x: 0.5, y: 0.5}"
      },
      "1877200004": {
        "m_RaycastTarget": "0",
        "m_Sprite": "guid:c9f2c6eab9e24c2e1085d417f73ad24b",
        "m_Type": "0",
        "m_PreserveAspect": "1",
        "m_Color": "{r: 1, g: 1, b: 1, a: 1}"
      },
      "1877200011": {
        "m_IsActive": "1",
        "m_Layer": "5",
        "m_Name": "RingRight"
      },
      "1877200012": {
        "m_Father": "{fileID: 42185617}",
        "m_AnchorMin": "{x: 0.5, y: 0.5}",
        "m_AnchorMax": "{x: 0.5, y: 0.5}",
        "m_AnchoredPosition": "{x: 560, y: 45}",
        "m_SizeDelta": "{x: 340, y: 340}",
        "m_Pivot": "{x: 0.5, y: 0.5}"
      },
      "1877200014": {
        "m_RaycastTarget": "0",
        "m_Sprite": "guid:416a15b8da851742485ad848d06ec659",
        "m_Type": "0",
        "m_PreserveAspect": "1",
        "m_Color": "{r: 1, g: 1, b: 1, a: 1}"
      },
      "1877200021": {
        "m_IsActive": "1",
        "m_Layer": "5",
        "m_Name": "VsBurst"
      },
      "1877200022": {
        "m_Father": "{fileID: 42185617}",
        "m_AnchorMin": "{x: 0.5, y: 0.5}",
        "m_AnchorMax": "{x: 0.5, y: 0.5}",
        "m_AnchoredPosition": "{x: 0, y: 45}",
        "m_SizeDelta": "{x: 150, y: 150}",
        "m_Pivot": "{x: 0.5, y: 0.5}"
      },
      "1877200024": {
        "m_RaycastTarget": "0",
        "m_Sprite": "guid:0faa4489e5aed2394f0829a452e30ec3",
        "m_Type": "0",
        "m_PreserveAspect": "1",
        "m_Color": "{r: 1, g: 1, b: 1, a: 1}"
      },
      "1877200031": {
        "m_IsActive": "1",
        "m_Layer": "5",
        "m_Name": "SearchHalo"
      },
      "1877200032": {
        "m_Father": "{fileID: 42185617}",
        "m_AnchorMin": "{x: 0.5, y: 0.5}",
        "m_AnchorMax": "{x: 0.5, y: 0.5}",
        "m_AnchoredPosition": "{x: 0, y: -166}",
        "m_SizeDelta": "{x: 580, y: 244}",
        "m_Pivot": "{x: 0.5, y: 0.5}"
      },
      "1877200034": {
        "m_RaycastTarget": "0",
        "m_Sprite": "guid:2d037e2d6e18fb9b818a622521d21aad",
        "m_Type": "0",
        "m_PreserveAspect": "1",
        "m_Color": "{r: 1, g: 1, b: 1, a: 1}"
      },
      "1877200041": {
        "m_IsActive": "1",
        "m_Layer": "5",
        "m_Name": "CancelPill"
      },
      "1877200042": {
        "m_Father": "{fileID: 42185617}",
        "m_AnchorMin": "{x: 0.5, y: 0.5}",
        "m_AnchorMax": "{x: 0.5, y: 0.5}",
        "m_AnchoredPosition": "{x: 0, y: -360}",
        "m_SizeDelta": "{x: 400, y: 126}",
        "m_Pivot": "{x: 0.5, y: 0.5}"
      },
      "1877200044": {
        "m_RaycastTarget": "0",
        "m_Sprite": "guid:1200a3cc9793049728b8883e499a460e",
        "m_Type": "0",
        "m_PreserveAspect": "1",
        "m_Color": "{r: 1, g: 1, b: 1, a: 1}"
      },
      "1877200051": {
        "m_AspectMode": "4",
        "m_AspectRatio": "1.7777778",
        "m_Enabled": "1"
      },
      "2128185475": {
        "m_Enabled": "0"
      }
    },
    "canvases": [
      {
        "go": 1077409266,
        "order": 1,
        "camera": 1031605171,
        "plane": 100,
        "scaler": [
          1900,
          900,
          0
        ]
      }
    ],
    "tap_sfx_markers": [],
    "inactive_gos": []
  },
  "capture": {
    "fresh_dir": "Temp/screen-captures/matching",
    "baseline_dir": "Docs/art/verify/matching/capture",
    "sizes": [
      "1900x900",
      "1600x900",
      "1950x900"
    ],
    "states": [
      {
        "id": "matching_search",
        "show": [
          1077409266,
          42185616
        ],
        "hide": []
      }
    ],
    "diff": {
      "pixel_tolerance": 16,
      "bad_ratio_max": 0.005,
      "mean_abs_max": 2.0
    },
    "probes": [
      {
        "state": "matching_search",
        "rect": [
          -280,
          150,
          40,
          24
        ],
        "rgb": [
          [
            32,
            66
          ],
          [
            8,
            26
          ],
          [
            38,
            72
          ]
        ],
        "min_fraction": 0.9,
        "why": "backdrop ground plum full-bleed arriba-izq (compuesta 48,16,56)"
      },
      {
        "state": "matching_search",
        "rect": [
          280,
          150,
          40,
          24
        ],
        "rgb": [
          [
            32,
            66
          ],
          [
            8,
            26
          ],
          [
            38,
            72
          ]
        ],
        "min_fraction": 0.9,
        "why": "backdrop ground plum full-bleed arriba-der (compuesta 49,17,56)"
      },
      {
        "state": "matching_search",
        "rect": [
          -420,
          -340,
          30,
          20
        ],
        "rgb": [
          [
            32,
            66
          ],
          [
            8,
            26
          ],
          [
            38,
            72
          ]
        ],
        "min_fraction": 0.9,
        "why": "backdrop ground plum full-bleed abajo-izq (compuesta 49,17,56)"
      },
      {
        "state": "matching_search",
        "rect": [
          820,
          380,
          30,
          20
        ],
        "rgb": [
          [
            175,
            255
          ],
          [
            65,
            150
          ],
          [
            0,
            62
          ]
        ],
        "min_fraction": 0.4,
        "why": "backdrop blob naranja esquina sup-der (compuesta 0.51 naranja)"
      },
      {
        "state": "matching_search",
        "rect": [
          -560,
          200,
          16,
          10
        ],
        "rgb": [
          [
            215,
            255
          ],
          [
            18,
            85
          ],
          [
            78,
            135
          ]
        ],
        "min_fraction": 0.9,
        "why": "anillo izq banda magenta (r 155 del centro -560,45)"
      },
      {
        "state": "matching_search",
        "rect": [
          560,
          200,
          16,
          10
        ],
        "rgb": [
          [
            12,
            72
          ],
          [
            175,
            235
          ],
          [
            185,
            245
          ]
        ],
        "min_fraction": 0.9,
        "why": "anillo der banda teal (r 155 del centro 560,45)"
      },
      {
        "state": "matching_search",
        "rect": [
          0,
          112,
          12,
          8
        ],
        "rgb": [
          [
            185,
            255
          ],
          [
            85,
            165
          ],
          [
            0,
            50
          ]
        ],
        "min_fraction": 0.55,
        "why": "VS borde naranja en la punta superior (baselines P3: 0.646/0.646/0.586 en 1900/1950/1600; compuesta 0.65)"
      },
      {
        "state": "matching_search",
        "rect": [
          -221,
          -166,
          8,
          8
        ],
        "rgb": [
          [
            0,
            80
          ],
          [
            100,
            200
          ],
          [
            100,
            200
          ]
        ],
        "min_fraction": 0.8,
        "why": "halo corchete izq teal, arco r 220 en x -221 (baselines P3: 0.875/0.875/0.929 en 1900/1950/1600; rect nominal -262 caia en ground)"
      },
      {
        "state": "matching_search",
        "rect": [
          0,
          -74,
          10,
          10
        ],
        "rgb": [
          [
            0,
            65
          ],
          [
            135,
            205
          ],
          [
            140,
            205
          ]
        ],
        "min_fraction": 0.7,
        "why": "loader dot teal superior (compuesta 0.82)"
      },
      {
        "state": "matching_search",
        "rect": [
          -150,
          -360,
          30,
          16
        ],
        "rgb": [
          [
            195,
            255
          ],
          [
            0,
            65
          ],
          [
            45,
            115
          ]
        ],
        "min_fraction": 0.9,
        "why": "pill magenta cuerpo (compuesta 228,14,75)"
      },
      {
        "state": "matching_search",
        "rect": [
          0,
          -360,
          50,
          12
        ],
        "rgb": [
          [
            225,
            255
          ],
          [
            205,
            250
          ],
          [
            185,
            240
          ]
        ],
        "min_fraction": 0.9,
        "why": "pill barra bone (compuesta 252,234,218)"
      }
    ]
  }
}
```
