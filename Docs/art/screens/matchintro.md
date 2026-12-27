# Contrato de pantalla: MatchIntro (Screen Kit v1.4)

Pantalla **MatchIntro** — overlay de indicador de modo e inicio de partida de
`Assets/Scenes/Game.unity` (`TimeLineToStart` -> `Canva` -> `Canvas`, sorting order 20, GO
`1073092602`) reestilizado con Screen Kit v1.4 (sin tocar el kit ni C#) segun el concepto
compuesto `Docs/art/ui/partida/approved/ui_partida_backdrop_01.png` (copia byte-identica del
backdrop aprobado de Partida, 0 CU) + 3 piezas SVG nuevas + TMP vivos restilados. No hay
concepto propio aprobado (el usuario aporto el screenshot legacy); el concepto compuesto se
documenta en la wave de produccion `v57` (`reuse-notes.md`). El contrato es este documento:
prosa para humanos + un unico bloque cercado json (abajo) que `build_screen.py` consume y que
`check_screen.py` valida. El formato y las reglas viven en
`Docs/art/pipeline-ui-screens-v1.md`.

## Que cubre

- Escena: `Assets/Scenes/Game.unity` (986 docs antes de P2; **998** tras P2: +12 docs nuevos
  `9100001001-004`, `9100001011-014`, `9100001021-024`; 0 docs removidos). El subarbol
  `TimeLineToStart` (`1806038872` -> `Canva` `1276992690` -> `Canvas` `1073092602`, order 20,
  camara `519420031`, plane 100, scaler 900x1900 match 0) + `GameManager`
  (`1489016466-468`) = 51 docs preservados. `art_dir: "MatchIntro"` -> assets en
  `Assets/Art/UI/MatchIntro/`. **4 piezas, 0 CU** (1 backdrop composite 0 CU + 3 SVG @2x con
  Chrome headless: burst 640x640, count plate 440x300, mode plate 860x170), **4 nodos**, **0
  cambios de C# runtime**, **0 archivos del kit**. **Sin P0**: se consume el Screen Kit v1.4
  tal cual (`selftest_screen_kit.py` 43/43). Budget `{estimated_cu 0, cap_cu 0, spent_cu 0}`
  (0 llamadas Layer). Aprobacion: `maintainer (auto-delegated)`, fecha **2026-12-20**, waves
  **v57** (produccion / concepto compuesto) y **v58-verify** (capturas de verificacion);
  review_url de cada pieza en la wave v57.
- Alcance: backdrop opaco full-bleed + burst + placa de conteo + mode plate + tipografia viva
  de los 5 conteos ("Start in\n5".."Start in\n1") y de `GameMode` ("Game Mode: {descripcion}"
  que escribe `GameManager.Start()`). Sin texto horneado en las imagenes, sin personaje, sin
  botones. El HUD de `partida` (orden 50) queda encima y no se toca.
- Playback intacto: 0 cambios en `Assets/Animations/StartGame/Starting.playable`, en
  `GameManager.cs`/`OpeningGame.cs` ni en los 7 bindings de `PlayableDirector 1806038873`. El
  GO contenedor `1742248663` (target del Activation Track) sigue `m_IsActive: 0` en disco:
  los tracks lo activan/desactivan durante ~5 s (conteo 5->1, un conteo por segundo). La
  prosa de `partida.md` que menciona `BG.jpeg` en `TimeLineToStart` queda superada por este
  contrato; `partida.md` no se edita.

## Piezas (4) y GUIDs

GUID = md5 `darkvoid.screenkit/v1:matchintro:<piece_id>` en 8-4-4-4-12 (YAML en hex sin
guiones); verificado libre en `Assets/**/*.meta` al disenar. Outputs
`Assets/Art/UI/MatchIntro/<id>.png`; sprite `{mode 1, ppu 100, max_tex 2048, pivot [0.5,0.5],
border [0,0,0,0]}`; build `{op fit, fit cover, resample lanczos, to px}`.

| Pieza | px entrega | Fuente / @2x | GUID | sha256 approved | review_url |
|---|---|---|---|---|---|
| `ui_matchintro_backdrop_01` | 1080x1920 opaco | copia byte a byte de `Docs/art/ui/partida/approved/ui_partida_backdrop_01.png` (PNG RGB 1080x1920) | `e204b71d-95f6-0463-ccea-682e662ba753` | `f300c337f0e35069cd096c7cc43abbff5025ed5905a5882d139ba06d2d44e879` | `https://luisplata.github.io/MatchBall/v57/index.html` |
| `ui_matchintro_burst_01` | 640x640 cutout | `Docs/art/ui/matchintro/src/ui_matchintro_burst_01.svg`, @2x `1280x1280` | `34a81757-7d5f-e058-41ef-f95fe55da157` | `c0a458240fbdd7c516f89b9c1072364570f3906aa776b195d47aee2ae6f23e6c` | `https://luisplata.github.io/MatchBall/v57/matchintro_burst_preview_2x.png` |
| `ui_matchintro_count_plate_01` | 440x300 cutout | `ui_matchintro_count_plate_01.svg`, @2x `880x600` | `194f3de0-7568-83c4-96b4-256c7dc18bda` | `54d260eaeea43df8cdbfc4dde3616ef8aac5958d9fb1267735a0b4875b9d4dad` | `https://luisplata.github.io/MatchBall/v57/matchintro_count_plate_preview_2x.png` |
| `ui_matchintro_mode_plate_01` | 860x170 cutout | `ui_matchintro_mode_plate_01.svg`, @2x `1720x340` | `7172d998-0b2e-c657-56f9-e6092a2126de` | `e1179203b0ce90366f57b579ded54ab75a944ad6902e765dcb504af5f2177ad8` | `https://luisplata.github.io/MatchBall/v57/matchintro_mode_plate_preview_2x.png` |

- **Backdrop** (`ui_matchintro_backdrop_01`, composite 0 CU): copia byte-identica de
  `Docs/art/ui/partida/approved/ui_partida_backdrop_01.png` (input declarado con sha256
  `f300c337...`; misma ground plum + blobs naranja/magenta/teal de borde; reinterpretacion
  declarada del backdrop legacy `BG.jpeg`). Receta `fit cover lanczos` 1080x1920 ->
  1080x1920 (no-op). El builder abre el aprobado RGB como RGBA y exporta RGBA8 opaco 1080x1920
  con sha256 `c41a085f782e3a552881a05ac455e713c8a4e7050d6576e154dfab474e935d6b` (identico al
  output de Partida).
- **SVG** (sin `<text>` ni `<image>`; rects/circles/gradients; paleta plum `#3E2C44`, ink
  `#22141C`, bone `#E0D5D1`, teal `#0EA2A6`, magenta `#DE1C50`, peach `#FF9A8A`, pink
  `#F25C86`):
  - `ui_matchintro_count_plate_01` (viewBox 440x300, centro (220,150)): panel plum
    `x3 y3 434x294 rx64` con contorno ink w 6; hairline bone w 2.5 opacidad 0.85
    `x14 y14 412x272 rx54`; tick teal arriba `x190 y24 60x10 rx5`; dots magenta laterales
    `(55,150)` y `(385,150)` r 6. El texto vivo "Start in\nN" (64pt) ocupa ~228x117 px
    con la brand font S1b (195x119 con LiberationSans SDF), centrado; los probes de fill
    evitan la banda de texto y los dots quedan a 12 px del hairline.
  - `ui_matchintro_mode_plate_01` (viewBox 860x170, centro (430,85)): panel plum
    `x3 y3 854x164 rx82` con contorno ink w 6; hairline bone w 2.5 `x14 y14 832x142 rx71`;
    pill teal arriba-izq `x70 y26 60x10 rx5`; pill magenta arriba-der `x730 y26 60x10 rx5`.
    Texto vivo GameMode 36pt con la brand font S1b: preview 1 linea 592 px (local x
    134..726, glifo y ~72..104); TimeAttack 2 lineas ~785/695 px (local x ~37..823 / ~82..778;
    glifos y ~51..126) libre de pills (y 26..36) por ~15 px y del hairline inferior por ~30 px.
    (Con LiberationSans: preview 568 px, TimeAttack 742/650 px.)
  - `ui_matchintro_burst_01` (viewBox 640x640, centro (320,320)): halo radial peach/pink r 300
    (`#FF9A8A` .85 -> `#F25C86` .45 a 0.66 -> alpha 0 a r 300; r 300 < 320: 4 esquinas alpha
    0); ticks 14x34 rx7: teal `(68,303)`, magenta `(558,303)`, bone `(313,553)`; dots r 4.5
    del abanico inferior: teal `(195,536.5)` y `(445,536.5)`, magenta `(255.3,561.5)` y
    `(384.7,561.5)`. Los ticks viven solo donde la placa de conteo (|x|<=220, |y|<=150) no
    los cubre: laterales y abanico inferior.
- Rasters con Google Chrome 159.0.8154.112 headless (`--headless=new --disable-gpu
  --hide-scrollbars --no-sandbox --force-device-scale-factor=1
  --default-background-color=00000000`, wrapper HTML en `Temp/svg-raster-matchintro/`):
  RGBA8, tamano exacto @2x, 4 esquinas alpha 0; fraccion alpha>0: count 97.15% (opaca
  96.97%), mode 95.85% (opaca 95.64%), burst 68.83% (bbox 1198x1198 @2x = 93.6% del canvas,
  opaca 0.36%) — todas >= 20%. Probes 7-18 medidos en P1a sobre los rasters @2x (inset 1 px):
  todos **1.000**.

## Nodos (4)

`component "Image"`, `field "m_Sprite"`, `file_id_ref 21300000`, `color [1,1,1,1]`,
`preserveAspect 1`; sin `button` ni `label` (0 wiring muerto; los TMP vivos se congelan via
`expected_fields`).

| Nodo | Pieza | GO | path | file_id (Image) | Rect (canvas) |
|---|---|---|---|---|---|
| N1 | `ui_matchintro_backdrop_01` | `9100001001` | `TimeLineToStart/Canva/Canvas/Image/Backdrop` | `9100001004` | anchors `(0.5,0)-(0.5,1)`, pos `(0,0)`, sizeDelta `(3383.79,0)`, pivot `.5`; preserveAspect 1, raycast 0, color blanco |
| N2 | `ui_matchintro_burst_01` | `9100001011` | `TimeLineToStart/Canva/Canvas/Image/Burst` | `9100001014` | anchors `(0.5,0.5)`, pos `(0,0)`, sizeDelta `(640,640)`, pivot `.5`; preserveAspect 1, raycast 0 |
| N3 | `ui_matchintro_count_plate_01` | `1444004736` | `TimeLineToStart/Canva/Canvas/Image/Image` | `1444004738` | anchors `(0.5,0.5)`, pos `(0,0)`, sizeDelta `(440,300)`, pivot `.5`; preserveAspect 1, raycast 0 |
| N4 | `ui_matchintro_mode_plate_01` | `9100001021` | `TimeLineToStart/Canva/Canvas/Image/ModePlate` | `9100001024` | anchors `(0.5,0.5)`, pos `(0,295)`, sizeDelta `(860,170)`, pivot `.5`; preserveAspect 1, raycast 0 |

## Geometria y jerarquia (P2)

- Docs nuevos (12): `9100001001-004` `Backdrop` (hijo de RT `1742248664`), `9100001011-014`
  `Burst`, `9100001021-024` `ModePlate`; GO layer 5, RT, CanvasRenderer
  (`m_CullTransparentMesh 1`) e Image (script `fe87c0e1...`); `m_Children []` en cada RT.
  `m_Children` de RT `1742248664` pasa de 7 a **10** hijos: `[9100001002 (Backdrop),
  9100001012 (Burst), 1444004737 (placa de conteo), 1144126796, 1090185518, 191536822,
  102088793, 662015720 (conteos 5..1), 9100001022 (ModePlate), 393492713 (GameMode)]`.
- Reuso: la caja oscura `1444004736` (GO/RT/CR/Image) pasa a placa de conteo: RT `1444004737`
  `m_SizeDelta (440,300)` (anchors `.5/.5`, pos `(0,0)`, pivot `.5` ya correctos); Image
  `1444004738` sprite `guid 194f3de0756883c496b4256c7dc18bda`, `m_Color` blanco,
  `m_RaycastTarget 0`, `m_PreserveAspect 1`, `m_Type 0` (reemplaza el placeholder
  `game_board_zone_veil_01`).
- Image legacy `1742248665` del contenedor `1742248663`: neutralizada (`m_Sprite {fileID: 0}`,
  `m_RaycastTarget 0`; color blanco, type 0, preserveAspect 0 intactos). El backdrop vive en
  el GO nuevo `Backdrop` (RT anchors `(0.5,0)-(0.5,1)`, pos `(0,0)`, sizeDelta `(3383.79,0)`,
  pivot `.5`, preserveAspect 1, sin AspectRatioFitter): dibuja 1080*H/1920 x H = 1068.75x1900
  / 900x1600 / 1096.875x1950 (full-bleed en los 3 tamanos, misma geometria que
  `Canvas_BG/bg` de Partida). No se pone el sprite en `1742248665`: su RT full-stretch haria
  contain (bandas de 150 px en 900x1900) y cambiar su RT alteraria el wrap de `GameMode`.
- TMP de conteo (`1144126794`, `1090185520`, `191536824`, `102088795`, `662015722`):
  `m_fontSize 64`, `m_fontSizeBase 64`, `m_fontColor` bone-light `#FBE6D3`
  `{r: 0.9843137, g: 0.9019608, b: 0.827451, a: 1}`, `m_fontColor32.rgba 4226208767`,
  `m_RaycastTarget 0`; brand font **MatchBallance Display SDF** (S1b: `m_fontAsset` `{fileID:
  11400000, guid: e8d387e46e6028b44be7d3f70cf99724, type: 2}`, `m_sharedMaterial` default de
  marca `{fileID: 2606188074476775290, guid: e8d387e46e6028b44be7d3f70cf99724, type: 2}`,
  `m_fontStyle 0`). Intactos: GO, Animator, `m_text` multilinea ("Start in\n5".."Start
  in\n1"), alineacion 2/512, wrapping 1, overflow 0, autoSizing 0.
- `GameMode` (GO `393492712`, TMP `393492714`): RT `393492713` anchors `(0.5,0.5)`, pos
  `(0,295)`, sizeDelta `(800,150)`, pivot `.5`, father `1742248664` (centra el texto en la
  mode plate; 800 de ancho da wrap de 2 lineas para TimeAttack). TMP: `m_fontSize 36`,
  `m_fontSizeBase 36`, bone-light, `rgba 4226208767`, `m_RaycastTarget 0`,
  `m_VerticalAlignment 512` (era 256 Top -> Middle), `m_text: 'Game Mode: First to 100 points
  win'` (single-quoted YAML por el ": "; preview con la copia real del modo First to 100;
  `GameManager.Start()` L160 la sobreescribe en runtime con el modo sorteado). Brand font S1b
  (`m_fontAsset`/`m_sharedMaterial` de marca, ver conteo). Horizontal 2,
  wrapping 1, overflow 0, autoSizing 0, style 0, textAlignment 65535 quedan.
- Intactos: `TimeLineToStart` `1806038872-874`, `PlayableDirector 1806038873` (7 bindings:
  `-7161974884757793723->1742248663`, `3873456742160097511->1144126792`,
  `-7096853224106739792->1090185517`, `-4087872249324607048->191536821`,
  `2296029176582577419->102088792`, `5263964530201858961->662015719`,
  `1892301906573185542->1806038875`), `AudioSource 1806038875`, `Canva 1276992690/691`,
  `Canvas 1073092602-606`, GO `1742248663` (`m_IsActive 0`), RT `1742248664`, CR `1742248666`,
  RT/CR/Animator de los conteos, GO `393492712`, `GameManager 1489016466-468`. Los GOs target
  del timeline no se renombran, mueven ni reparentan.

## Retiro del placeholder `game_board_zone_veil_01` (P2)

- `Docs/art/placeholders-v1.md`: fila `game_board_zone_veil_01.png` pasa de `cableado` a
  `sin_slot` (slot_tipo `image+tinte_design` conservado; asset/nodo/componente/campo/tint/
  transition/captura en `-`); mapa NEW 36: **0 `cableado` + 33 `sin_slot` + 3 `bloqueado`**
  (+1 fila REPLACE cableada `ball_state_frozen_01.png`); prosa de retiro.
- `Docs/art/evidence/captures-v1.md`: se elimina la fila CSV del veil -> 0/0 capturas.
  `Docs/art/manifest-refresh-visual-v1.md` §9: nota "retirada: matchintro la reemplazo por
  ui_matchintro_count_plate_01.png (screen-kit v1.4) y su GUID no tiene consumidor -> sin_slot
  en placeholders-v1.md"; csv §9 intacto.
- No se tocan: `game_board_zone_veil_01.png`, su `.meta`, la captura historica en
  `Docs/art/captures/placeholders-v1/`, `provenance-v1.csv`, `placeholders-v1.csv`.
  `BG.jpeg` (`ed2b35ab...`) sale de `Game.unity` pero sigue en MainMenu, BallPass y
  ExampleToPass -> ORPHAN queda en 23.

## Invariantes

- `forbidden_guids_in_scene`: `["ed2b35ab1ba9db746b58a772e9f3c4f8",
  "90a5caf1a5a8bbd49ac386e5736ae9f4"]` (BG.jpeg y veil: 0 ocurrencias en `Game.unity`).
- `tap_sfx_markers: []`, `inactive_gos: [1742248663]` (`m_IsActive 0` en disco).
- `canvases`: overlay `{go 1073092602, order 20, camera 519420031, plane 100, scaler
  [900,1900,0]}` (primero: define el espacio de probes, s = W/900 = 1) y HUD `{go
  1002574008, order 50, camera 519420031, plane 100, scaler [900,1900,0]}`.
- `preserve_docs`: **51** = `TimeLineToStart` `1806038872-875`, `Canva` `1276992690/691`,
  `Canvas` `1073092602-606`, contenedor `1742248663-666`, caja `1444004736-739`, conteos
  `1144126792-796`, `1090185517-521`, `191536821-825`, `102088792-796`, `662015719-723`,
  `GameMode` `393492712-715`, `GameManager` `1489016466-468`. `Expected_fields` congela
  strings exactos del YAML (ver bloque json): `m_IsActive`/`m_Sprite`/rects/colores de
  nodos y contenedor, los 5 TMP de conteo (fontSize/base, color, rgba, raycast, alineacion,
  wrap, overflow, autoSizing, style, brand font `m_fontAsset`/`m_sharedMaterial`), `GameMode`
  (incluido `m_text` con comillas YAML, brand font `m_fontAsset`/`m_sharedMaterial`),
  RT `393492713`, `PlayableDirector` (`m_PlayableAsset`, `m_InitialState`, `m_WrapMode`,
  `m_DirectorUpdateMode`) y `AudioSource` (`m_PlayOnAwake`).
- Nota: `m_SceneBindings` y `m_text` multilinea de los conteos no son expresables en
  `expected_fields`; el contrato congela los targets via `preserve_docs` y ambos se verifican
  en P3 con un chequeo Python read-only (7 bindings exactos + 5 `m_text` "Start in\n5".."Start
  in\n1") documentado en `Docs/art/verify/matchintro/README.md` (mismo criterio que Partida
  con su geometria). `m_Children` de `1742248664` se verifica por grep + probe edit-mode.
- Sin C#/kit: 0 archivos `.cs` y 0 archivos de kit en el diff; los 3 GOs nuevos tienen solo
  RectTransform + CanvasRenderer + Image.

## Capture

- `fresh_dir "Temp/screen-captures/matchintro"`, `baseline_dir
  "Docs/art/verify/matchintro/capture"`, `sizes ["900x1900","900x1600","900x1950"]`, `diff
  {pixel_tolerance 16, bad_ratio_max 0.005, mean_abs_max 2.0}`; sin hashes de captura (DRL-4).
- Estado unico `matchintro`: `show [1742248663, 191536821]` (contenedor + conteo "Start
  in\n3"), `hide [1594678063, 413823414, 1144126792, 1090185517, 102088792, 662015719]`
  (roots del mundo `Player (1)`/`Player (2)` como en `partida` + los otros 4 conteos). Sin
  `place`. `Canvas_UI_In_Game 1002574008` (order 50) ya esta activa en disco -> el HUD real de
  Partida se compone encima del overlay (order 50 > 20); `Canvas_BG 873050376` (order -1)
  queda tapado por el backdrop opaco. Main Camera `519420028` queda activa para
  `camera.Render()`.
- 18 probes `min_fraction 0.9`, estado `matchintro`, rect en canvas 900x1900 centrado (x/y =
  centro, w/h = tamano, y hacia arriba). Overlay y chrome son center-anchored con s=1 en los
  3 tamanos -> los mismos rects son validos en 900x1900/1600/1950. Los 6 probes de backdrop
  se validaron con Pillow sobre el raster aprobado simulado a los 3 tamanos (fraccion 1.000;
  RGB medio ~(56,27,58), rango 44..70); los 12 de chrome se midieron sobre los rasters @2x
  (todos 1.000; interiores solidos con >= 2 px de margen al borde de cada forma). P2/P3
  confirman los probes sobre capturas reales antes de congelar baselines.

| # | objetivo | rect [x,y,w,h] | rgb [R][G][B] | why |
|---|---|---|---|---|
| 1 | backdrop ground | `[-360,-260,16,12]` | `[[44,70],[15,40],[46,71]]` | ground plum full-bleed lateral-izq (1.000 en los 3 H sobre el raster) |
| 2 | backdrop ground | `[-230,-440,16,12]` | idem | ground abajo-izq |
| 3 | backdrop ground | `[-60,-520,16,12]` | idem | ground abajo-centro |
| 4 | backdrop ground | `[120,-560,16,12]` | idem | ground abajo-centro-der |
| 5 | backdrop ground | `[360,-320,16,12]` | idem | ground lateral-der |
| 6 | backdrop ground | `[180,-650,16,12]` | idem | ground fondo-der (fuera del ornamento de Partida) |
| 7 | placa conteo fill sup-izq | `[-140,102,14,10]` | `[[50,74],[32,56],[56,80]]` | plum #3E2C44 libre de texto/hairline (mediana 62,44,68) |
| 8 | placa conteo fill inf-der | `[140,-102,14,10]` | idem | plum espejo |
| 9 | placa conteo tick teal | `[0,121,24,6]` | `[[2,26],[150,174],[154,178]]` | teal #0EA2A6 (mediana 14,162,166) |
| 10 | placa conteo dot magenta izq | `[-165,0,8,8]` | `[[210,234],[16,40],[68,92]]` | magenta #DE1C50 (mediana 222,28,80) |
| 11 | placa conteo dot magenta der | `[165,0,8,8]` | idem | magenta |
| 12 | mode plate fill izq | `[-394,295,16,10]` | `[[50,74],[32,56],[56,80]]` | plum libre de texto (banda lateral) |
| 13 | mode plate fill der | `[394,295,16,10]` | idem | plum espejo |
| 14 | mode plate pill teal | `[-330,349,24,6]` | `[[2,26],[150,174],[154,178]]` | pill teal arriba-izq |
| 15 | mode plate pill magenta | `[330,349,24,6]` | `[[210,234],[16,40],[68,92]]` | pill magenta arriba-der |
| 16 | burst tick teal izq | `[-245,0,8,14]` | `[[2,26],[150,174],[154,178]]` | tick lateral izq |
| 17 | burst tick magenta der | `[245,0,8,14]` | `[[210,234],[16,40],[68,92]]` | tick lateral der |
| 18 | burst tick bone inferior | `[0,-250,8,14]` | `[[212,236],[201,225],[197,221]]` | tick inferior bone #E0D5D1 (mediana 224,213,209) |

## Limitaciones declaradas

- **L1** `GameMode` es dinamico: `GameManager.Start()` sortea FirstTo100PointsRule ("First to
  100 points win") o TimeAttackRule ("Time Attack (60 seg): Player with the most points when
  time runs out wins.", 85 chars con prefijo) y sobreescribe `m_text`. El preview en disco es
  la copia real de First to 100; TimeAttack envuelve en 2 lineas en el RT de 800 px (simulado
  con la brand font 785/695 px; la linea 1 entra en el rect de 800 px con ~7 px por lado y
  queda ~15 px bajo las pills y ~30 px sobre el hairline inferior).
- **L2** El conteo y la visibilidad del overlay los maneja `Starting.playable` (~5 s, un
  conteo por segundo, `m_PostPlaybackState 3`); la captura edit-mode muestra un estado
  estatico (`show` contenedor + conteo "Start in\n3") y no prueba el playback: lo cubre el
  smoke Play honesto de P3.
- **L3** `BG.jpeg` sale de `Game.unity` (0 referencias) pero sigue referenciado por MainMenu,
  BallPass y ExampleToPass: ORPHAN 23 sin altas y 0 retiro del asset. El placeholder
  `game_board_zone_veil_01` queda en `sin_slot` con PNG/.meta/captura historica en disco.
- **L4** Tutorial (que desactiva `GameMode` en runtime) y PvP local (flip de `Player (2)`)
  no se ejercitan en la captura; el overlay es center-anchored y no rota.
- **L5** Aprobacion auto-delegada `maintainer (auto-delegated)` 2026-12-20; waves v57
  (produccion) y v58-verify (verify); budget 0 CU (0/0/0). Arbol sucio ajeno
  (Adaptive Performance settings, ProjectSettings.asset, `Assets/_Recovery`, assets de
  personajes, `tools/dev`) excluido de commits y gates.

```json
{
  "version": 1,
  "screen": "matchintro",
  "art_dir": "MatchIntro",
  "scene": "Assets/Scenes/Game.unity",
  "reference": {
    "concept": "Docs/art/ui/partida/approved/ui_partida_backdrop_01.png",
    "wave": "v57"
  },
  "frame": {
    "authoring": "900x1900",
    "units_per_px_at_900": 1,
    "sizes": [
      "900x1900",
      "900x1600",
      "900x1950"
    ],
    "safe_core": "900x1600"
  },
  "budget": {
    "estimated_cu": 0,
    "cap_cu": 0,
    "spent_cu": 0
  },
  "pieces": [
    {
      "id": "ui_matchintro_backdrop_01",
      "output": "Assets/Art/UI/MatchIntro/ui_matchintro_backdrop_01.png",
      "px": [
        1080,
        1920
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
        "source": "composite",
        "inputs": [
          {
            "path": "Docs/art/ui/partida/approved/ui_partida_backdrop_01.png",
            "sha256": "f300c337f0e35069cd096c7cc43abbff5025ed5905a5882d139ba06d2d44e879"
          }
        ],
        "recipe": "reuse: byte-identical copy of the approved Partida backdrop ui_partida_backdrop_01.png (0 CU, no Layer run); same plum ground + orange/magenta/teal edge blobs; declared reinterpretation of the legacy BG.jpeg intro backdrop; fit cover 1080x1920 -> 1080x1920 no-op",
        "approved_piece": "Docs/art/ui/matchintro/approved/ui_matchintro_backdrop_01.png",
        "approved_sha256": "f300c337f0e35069cd096c7cc43abbff5025ed5905a5882d139ba06d2d44e879",
        "approval": {
          "state": "approved",
          "approved_by": "maintainer (auto-delegated)",
          "date": "2026-12-20",
          "review_url": "https://luisplata.github.io/MatchBall/v57/index.html"
        }
      },
      "build": {
        "op": "fit",
        "fit": "cover",
        "resample": "lanczos",
        "to": [
          1080,
          1920
        ]
      }
    },
    {
      "id": "ui_matchintro_burst_01",
      "output": "Assets/Art/UI/MatchIntro/ui_matchintro_burst_01.png",
      "px": [
        640,
        640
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
          "source": "Docs/art/ui/matchintro/src/ui_matchintro_burst_01.svg",
          "viewBox": "0 0 640 640"
        },
        "raster": {
          "tool": "Google Chrome 159.0.8154.112 headless --screenshot (--default-background-color=00000000, --force-device-scale-factor=1)",
          "viewport": [
            1280,
            1280
          ],
          "approved_px": [
            1280,
            1280
          ],
          "scale": "2x"
        },
        "approved_piece": "Docs/art/ui/matchintro/approved/ui_matchintro_burst_01@2x.png",
        "approved_sha256": "c0a458240fbdd7c516f89b9c1072364570f3906aa776b195d47aee2ae6f23e6c",
        "approval": {
          "state": "approved",
          "approved_by": "maintainer (auto-delegated)",
          "date": "2026-12-20",
          "review_url": "https://luisplata.github.io/MatchBall/v57/matchintro_burst_preview_2x.png"
        }
      },
      "build": {
        "op": "fit",
        "fit": "cover",
        "resample": "lanczos",
        "to": [
          640,
          640
        ]
      }
    },
    {
      "id": "ui_matchintro_count_plate_01",
      "output": "Assets/Art/UI/MatchIntro/ui_matchintro_count_plate_01.png",
      "px": [
        440,
        300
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
          "source": "Docs/art/ui/matchintro/src/ui_matchintro_count_plate_01.svg",
          "viewBox": "0 0 440 300"
        },
        "raster": {
          "tool": "Google Chrome 159.0.8154.112 headless --screenshot (--default-background-color=00000000, --force-device-scale-factor=1)",
          "viewport": [
            880,
            600
          ],
          "approved_px": [
            880,
            600
          ],
          "scale": "2x"
        },
        "approved_piece": "Docs/art/ui/matchintro/approved/ui_matchintro_count_plate_01@2x.png",
        "approved_sha256": "54d260eaeea43df8cdbfc4dde3616ef8aac5958d9fb1267735a0b4875b9d4dad",
        "approval": {
          "state": "approved",
          "approved_by": "maintainer (auto-delegated)",
          "date": "2026-12-20",
          "review_url": "https://luisplata.github.io/MatchBall/v57/matchintro_count_plate_preview_2x.png"
        }
      },
      "build": {
        "op": "fit",
        "fit": "cover",
        "resample": "lanczos",
        "to": [
          440,
          300
        ]
      }
    },
    {
      "id": "ui_matchintro_mode_plate_01",
      "output": "Assets/Art/UI/MatchIntro/ui_matchintro_mode_plate_01.png",
      "px": [
        860,
        170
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
          "source": "Docs/art/ui/matchintro/src/ui_matchintro_mode_plate_01.svg",
          "viewBox": "0 0 860 170"
        },
        "raster": {
          "tool": "Google Chrome 159.0.8154.112 headless --screenshot (--default-background-color=00000000, --force-device-scale-factor=1)",
          "viewport": [
            1720,
            340
          ],
          "approved_px": [
            1720,
            340
          ],
          "scale": "2x"
        },
        "approved_piece": "Docs/art/ui/matchintro/approved/ui_matchintro_mode_plate_01@2x.png",
        "approved_sha256": "e1179203b0ce90366f57b579ded54ab75a944ad6902e765dcb504af5f2177ad8",
        "approval": {
          "state": "approved",
          "approved_by": "maintainer (auto-delegated)",
          "date": "2026-12-20",
          "review_url": "https://luisplata.github.io/MatchBall/v57/matchintro_mode_plate_preview_2x.png"
        }
      },
      "build": {
        "op": "fit",
        "fit": "cover",
        "resample": "lanczos",
        "to": [
          860,
          170
        ]
      }
    }
  ],
  "nodes": [
    {
      "piece": "ui_matchintro_backdrop_01",
      "go": 9100001001,
      "path": "TimeLineToStart/Canva/Canvas/Image/Backdrop",
      "component": "Image",
      "file_id": 9100001004,
      "field": "m_Sprite",
      "file_id_ref": 21300000,
      "color": [
        1,
        1,
        1,
        1
      ],
      "preserveAspect": 1,
      "rect": {
        "anchorMin": [
          0.5,
          0
        ],
        "anchorMax": [
          0.5,
          1
        ],
        "pos": [
          0,
          0
        ],
        "sizeDelta": [
          3383.79,
          0
        ],
        "pivot": [
          0.5,
          0.5
        ]
      }
    },
    {
      "piece": "ui_matchintro_burst_01",
      "go": 9100001011,
      "path": "TimeLineToStart/Canva/Canvas/Image/Burst",
      "component": "Image",
      "file_id": 9100001014,
      "field": "m_Sprite",
      "file_id_ref": 21300000,
      "color": [
        1,
        1,
        1,
        1
      ],
      "preserveAspect": 1,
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
          0
        ],
        "sizeDelta": [
          640,
          640
        ],
        "pivot": [
          0.5,
          0.5
        ]
      }
    },
    {
      "piece": "ui_matchintro_count_plate_01",
      "go": 1444004736,
      "path": "TimeLineToStart/Canva/Canvas/Image/Image",
      "component": "Image",
      "file_id": 1444004738,
      "field": "m_Sprite",
      "file_id_ref": 21300000,
      "color": [
        1,
        1,
        1,
        1
      ],
      "preserveAspect": 1,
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
          0
        ],
        "sizeDelta": [
          440,
          300
        ],
        "pivot": [
          0.5,
          0.5
        ]
      }
    },
    {
      "piece": "ui_matchintro_mode_plate_01",
      "go": 9100001021,
      "path": "TimeLineToStart/Canva/Canvas/Image/ModePlate",
      "component": "Image",
      "file_id": 9100001024,
      "field": "m_Sprite",
      "file_id_ref": 21300000,
      "color": [
        1,
        1,
        1,
        1
      ],
      "preserveAspect": 1,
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
          295
        ],
        "sizeDelta": [
          860,
          170
        ],
        "pivot": [
          0.5,
          0.5
        ]
      }
    }
  ],
  "invariants": {
    "forbidden_guids_in_scene": [
      "ed2b35ab1ba9db746b58a772e9f3c4f8",
      "90a5caf1a5a8bbd49ac386e5736ae9f4"
    ],
    "preserve_docs": [
      1806038872,
      1806038873,
      1806038874,
      1806038875,
      1276992690,
      1276992691,
      1073092602,
      1073092603,
      1073092604,
      1073092605,
      1073092606,
      1742248663,
      1742248664,
      1742248665,
      1742248666,
      1444004736,
      1444004737,
      1444004738,
      1444004739,
      1144126792,
      1144126793,
      1144126794,
      1144126795,
      1144126796,
      1090185517,
      1090185518,
      1090185519,
      1090185520,
      1090185521,
      191536821,
      191536822,
      191536823,
      191536824,
      191536825,
      102088792,
      102088793,
      102088794,
      102088795,
      102088796,
      662015719,
      662015720,
      662015721,
      662015722,
      662015723,
      393492712,
      393492713,
      393492714,
      393492715,
      1489016466,
      1489016467,
      1489016468
    ],
    "expected_fields": {
      "1742248663": {
        "m_IsActive": "0"
      },
      "1742248665": {
        "m_Sprite": "{fileID: 0}",
        "m_RaycastTarget": "0"
      },
      "1742248664": {
        "m_AnchorMin": "{x: 0, y: 0}",
        "m_AnchorMax": "{x: 1, y: 1}",
        "m_AnchoredPosition": "{x: 0, y: 0}",
        "m_SizeDelta": "{x: 0, y: 0}",
        "m_Pivot": "{x: 0.5, y: 0.5}"
      },
      "1444004737": {
        "m_SizeDelta": "{x: 440, y: 300}",
        "m_AnchoredPosition": "{x: 0, y: 0}"
      },
      "1444004738": {
        "m_Sprite": "guid:194f3de0756883c496b4256c7dc18bda",
        "m_Color": "{r: 1, g: 1, b: 1, a: 1}",
        "m_RaycastTarget": "0",
        "m_PreserveAspect": "1",
        "m_Type": "0"
      },
      "9100001002": {
        "m_AnchorMin": "{x: 0.5, y: 0}",
        "m_AnchorMax": "{x: 0.5, y: 1}",
        "m_AnchoredPosition": "{x: 0, y: 0}",
        "m_SizeDelta": "{x: 3383.79, y: 0}",
        "m_Pivot": "{x: 0.5, y: 0.5}",
        "m_Father": "{fileID: 1742248664}"
      },
      "9100001004": {
        "m_Sprite": "guid:e204b71d95f60463ccea682e662ba753",
        "m_RaycastTarget": "0",
        "m_PreserveAspect": "1",
        "m_Type": "0",
        "m_Color": "{r: 1, g: 1, b: 1, a: 1}"
      },
      "9100001012": {
        "m_AnchorMin": "{x: 0.5, y: 0.5}",
        "m_AnchorMax": "{x: 0.5, y: 0.5}",
        "m_AnchoredPosition": "{x: 0, y: 0}",
        "m_SizeDelta": "{x: 640, y: 640}",
        "m_Pivot": "{x: 0.5, y: 0.5}",
        "m_Father": "{fileID: 1742248664}"
      },
      "9100001014": {
        "m_Sprite": "guid:34a817577d5fe05841eff95fe55da157",
        "m_RaycastTarget": "0",
        "m_PreserveAspect": "1",
        "m_Type": "0",
        "m_Color": "{r: 1, g: 1, b: 1, a: 1}"
      },
      "9100001022": {
        "m_AnchorMin": "{x: 0.5, y: 0.5}",
        "m_AnchorMax": "{x: 0.5, y: 0.5}",
        "m_AnchoredPosition": "{x: 0, y: 295}",
        "m_SizeDelta": "{x: 860, y: 170}",
        "m_Pivot": "{x: 0.5, y: 0.5}",
        "m_Father": "{fileID: 1742248664}"
      },
      "9100001024": {
        "m_Sprite": "guid:7172d9980b2ec65756f9e6092a2126de",
        "m_RaycastTarget": "0",
        "m_PreserveAspect": "1",
        "m_Type": "0",
        "m_Color": "{r: 1, g: 1, b: 1, a: 1}"
      },
      "1144126794": {
        "m_fontSize": "64",
        "m_fontSizeBase": "64",
        "m_fontColor": "{r: 0.9843137, g: 0.9019608, b: 0.827451, a: 1}",
        "rgba": "4226208767",
        "m_RaycastTarget": "0",
        "m_HorizontalAlignment": "2",
        "m_VerticalAlignment": "512",
        "m_TextWrappingMode": "1",
        "m_overflowMode": "0",
        "m_enableAutoSizing": "0",
        "m_fontStyle": "0",
        "m_fontAsset": "{fileID: 11400000, guid: e8d387e46e6028b44be7d3f70cf99724, type: 2}",
        "m_sharedMaterial": "{fileID: 2606188074476775290, guid: e8d387e46e6028b44be7d3f70cf99724, type: 2}"
      },
      "1090185520": {
        "m_fontSize": "64",
        "m_fontSizeBase": "64",
        "m_fontColor": "{r: 0.9843137, g: 0.9019608, b: 0.827451, a: 1}",
        "rgba": "4226208767",
        "m_RaycastTarget": "0",
        "m_HorizontalAlignment": "2",
        "m_VerticalAlignment": "512",
        "m_TextWrappingMode": "1",
        "m_overflowMode": "0",
        "m_enableAutoSizing": "0",
        "m_fontStyle": "0",
        "m_fontAsset": "{fileID: 11400000, guid: e8d387e46e6028b44be7d3f70cf99724, type: 2}",
        "m_sharedMaterial": "{fileID: 2606188074476775290, guid: e8d387e46e6028b44be7d3f70cf99724, type: 2}"
      },
      "191536824": {
        "m_fontSize": "64",
        "m_fontSizeBase": "64",
        "m_fontColor": "{r: 0.9843137, g: 0.9019608, b: 0.827451, a: 1}",
        "rgba": "4226208767",
        "m_RaycastTarget": "0",
        "m_HorizontalAlignment": "2",
        "m_VerticalAlignment": "512",
        "m_TextWrappingMode": "1",
        "m_overflowMode": "0",
        "m_enableAutoSizing": "0",
        "m_fontStyle": "0",
        "m_fontAsset": "{fileID: 11400000, guid: e8d387e46e6028b44be7d3f70cf99724, type: 2}",
        "m_sharedMaterial": "{fileID: 2606188074476775290, guid: e8d387e46e6028b44be7d3f70cf99724, type: 2}"
      },
      "102088795": {
        "m_fontSize": "64",
        "m_fontSizeBase": "64",
        "m_fontColor": "{r: 0.9843137, g: 0.9019608, b: 0.827451, a: 1}",
        "rgba": "4226208767",
        "m_RaycastTarget": "0",
        "m_HorizontalAlignment": "2",
        "m_VerticalAlignment": "512",
        "m_TextWrappingMode": "1",
        "m_overflowMode": "0",
        "m_enableAutoSizing": "0",
        "m_fontStyle": "0",
        "m_fontAsset": "{fileID: 11400000, guid: e8d387e46e6028b44be7d3f70cf99724, type: 2}",
        "m_sharedMaterial": "{fileID: 2606188074476775290, guid: e8d387e46e6028b44be7d3f70cf99724, type: 2}"
      },
      "662015722": {
        "m_fontSize": "64",
        "m_fontSizeBase": "64",
        "m_fontColor": "{r: 0.9843137, g: 0.9019608, b: 0.827451, a: 1}",
        "rgba": "4226208767",
        "m_RaycastTarget": "0",
        "m_HorizontalAlignment": "2",
        "m_VerticalAlignment": "512",
        "m_TextWrappingMode": "1",
        "m_overflowMode": "0",
        "m_enableAutoSizing": "0",
        "m_fontStyle": "0",
        "m_fontAsset": "{fileID: 11400000, guid: e8d387e46e6028b44be7d3f70cf99724, type: 2}",
        "m_sharedMaterial": "{fileID: 2606188074476775290, guid: e8d387e46e6028b44be7d3f70cf99724, type: 2}"
      },
      "393492714": {
        "m_text": "'Game Mode: First to 100 points win'",
        "m_fontSize": "36",
        "m_fontSizeBase": "36",
        "m_fontColor": "{r: 0.9843137, g: 0.9019608, b: 0.827451, a: 1}",
        "rgba": "4226208767",
        "m_RaycastTarget": "0",
        "m_HorizontalAlignment": "2",
        "m_VerticalAlignment": "512",
        "m_TextWrappingMode": "1",
        "m_overflowMode": "0",
        "m_enableAutoSizing": "0",
        "m_fontStyle": "0",
        "m_fontAsset": "{fileID: 11400000, guid: e8d387e46e6028b44be7d3f70cf99724, type: 2}",
        "m_sharedMaterial": "{fileID: 2606188074476775290, guid: e8d387e46e6028b44be7d3f70cf99724, type: 2}"
      },
      "393492713": {
        "m_AnchorMin": "{x: 0.5, y: 0.5}",
        "m_AnchorMax": "{x: 0.5, y: 0.5}",
        "m_AnchoredPosition": "{x: 0, y: 295}",
        "m_SizeDelta": "{x: 800, y: 150}",
        "m_Pivot": "{x: 0.5, y: 0.5}",
        "m_Father": "{fileID: 1742248664}"
      },
      "1806038873": {
        "m_PlayableAsset": "{fileID: 11400000, guid: 8faa47a9943549842bb56bd4c14bf942, type: 2}",
        "m_InitialState": "1",
        "m_WrapMode": "2",
        "m_DirectorUpdateMode": "1"
      },
      "1806038875": {
        "m_PlayOnAwake": "1"
      }
    },
    "canvases": [
      {
        "go": 1073092602,
        "order": 20,
        "camera": 519420031,
        "plane": 100,
        "scaler": [
          900,
          1900,
          0
        ]
      },
      {
        "go": 1002574008,
        "order": 50,
        "camera": 519420031,
        "plane": 100,
        "scaler": [
          900,
          1900,
          0
        ]
      }
    ],
    "tap_sfx_markers": [],
    "inactive_gos": [
      1742248663
    ]
  },
  "capture": {
    "fresh_dir": "Temp/screen-captures/matchintro",
    "baseline_dir": "Docs/art/verify/matchintro/capture",
    "sizes": [
      "900x1900",
      "900x1600",
      "900x1950"
    ],
    "states": [
      {
        "id": "matchintro",
        "show": [
          1742248663,
          191536821
        ],
        "hide": [
          1594678063,
          413823414,
          1144126792,
          1090185517,
          102088792,
          662015719
        ]
      }
    ],
    "diff": {
      "pixel_tolerance": 16,
      "bad_ratio_max": 0.005,
      "mean_abs_max": 2.0
    },
    "probes": [
      {
        "state": "matchintro",
        "rect": [
          -360,
          -260,
          16,
          12
        ],
        "rgb": [
          [
            44,
            70
          ],
          [
            15,
            40
          ],
          [
            46,
            71
          ]
        ],
        "min_fraction": 0.9,
        "why": "backdrop ground plum full-bleed lateral-izq (verificado 1.000 en 900x1900/1600/1950 sobre el raster aprobado)"
      },
      {
        "state": "matchintro",
        "rect": [
          -230,
          -440,
          16,
          12
        ],
        "rgb": [
          [
            44,
            70
          ],
          [
            15,
            40
          ],
          [
            46,
            71
          ]
        ],
        "min_fraction": 0.9,
        "why": "backdrop ground plum full-bleed abajo-izq (1.000 en los 3 tamanos sobre el raster aprobado)"
      },
      {
        "state": "matchintro",
        "rect": [
          -60,
          -520,
          16,
          12
        ],
        "rgb": [
          [
            44,
            70
          ],
          [
            15,
            40
          ],
          [
            46,
            71
          ]
        ],
        "min_fraction": 0.9,
        "why": "backdrop ground plum full-bleed abajo-centro (1.000 en los 3 tamanos sobre el raster aprobado)"
      },
      {
        "state": "matchintro",
        "rect": [
          120,
          -560,
          16,
          12
        ],
        "rgb": [
          [
            44,
            70
          ],
          [
            15,
            40
          ],
          [
            46,
            71
          ]
        ],
        "min_fraction": 0.9,
        "why": "backdrop ground plum full-bleed abajo-centro-der (1.000 en los 3 tamanos sobre el raster aprobado)"
      },
      {
        "state": "matchintro",
        "rect": [
          360,
          -320,
          16,
          12
        ],
        "rgb": [
          [
            44,
            70
          ],
          [
            15,
            40
          ],
          [
            46,
            71
          ]
        ],
        "min_fraction": 0.9,
        "why": "backdrop ground plum full-bleed lateral-der (1.000 en los 3 tamanos sobre el raster aprobado)"
      },
      {
        "state": "matchintro",
        "rect": [
          180,
          -650,
          16,
          12
        ],
        "rgb": [
          [
            44,
            70
          ],
          [
            15,
            40
          ],
          [
            46,
            71
          ]
        ],
        "min_fraction": 0.9,
        "why": "backdrop ground plum full-bleed fondo-der, fuera del ornamento de partida (1.000 en los 3 tamanos sobre el raster aprobado)"
      },
      {
        "state": "matchintro",
        "rect": [
          -140,
          102,
          14,
          10
        ],
        "rgb": [
          [
            50,
            74
          ],
          [
            32,
            56
          ],
          [
            56,
            80
          ]
        ],
        "min_fraction": 0.9,
        "why": "placa de conteo fill sup-izq plum #3E2C44 libre de texto/hairline (raster @2x: 1.000, mediana 62,44,68)"
      },
      {
        "state": "matchintro",
        "rect": [
          140,
          -102,
          14,
          10
        ],
        "rgb": [
          [
            50,
            74
          ],
          [
            32,
            56
          ],
          [
            56,
            80
          ]
        ],
        "min_fraction": 0.9,
        "why": "placa de conteo fill inf-der plum espejo (raster @2x: 1.000, mediana 62,44,68)"
      },
      {
        "state": "matchintro",
        "rect": [
          0,
          121,
          24,
          6
        ],
        "rgb": [
          [
            2,
            26
          ],
          [
            150,
            174
          ],
          [
            154,
            178
          ]
        ],
        "min_fraction": 0.9,
        "why": "placa de conteo tick teal superior #0EA2A6 (raster @2x: 1.000, mediana 14,162,166)"
      },
      {
        "state": "matchintro",
        "rect": [
          -165,
          0,
          8,
          8
        ],
        "rgb": [
          [
            210,
            234
          ],
          [
            16,
            40
          ],
          [
            68,
            92
          ]
        ],
        "min_fraction": 0.9,
        "why": "placa de conteo dot magenta izq #DE1C50 (raster @2x: 1.000, mediana 222,28,80)"
      },
      {
        "state": "matchintro",
        "rect": [
          165,
          0,
          8,
          8
        ],
        "rgb": [
          [
            210,
            234
          ],
          [
            16,
            40
          ],
          [
            68,
            92
          ]
        ],
        "min_fraction": 0.9,
        "why": "placa de conteo dot magenta der #DE1C50 (raster @2x: 1.000, mediana 222,28,80)"
      },
      {
        "state": "matchintro",
        "rect": [
          -394,
          295,
          16,
          10
        ],
        "rgb": [
          [
            50,
            74
          ],
          [
            32,
            56
          ],
          [
            56,
            80
          ]
        ],
        "min_fraction": 0.9,
        "why": "mode plate fill izq plum libre de texto, banda lateral (raster @2x: 1.000, mediana 62,44,68)"
      },
      {
        "state": "matchintro",
        "rect": [
          394,
          295,
          16,
          10
        ],
        "rgb": [
          [
            50,
            74
          ],
          [
            32,
            56
          ],
          [
            56,
            80
          ]
        ],
        "min_fraction": 0.9,
        "why": "mode plate fill der plum espejo (raster @2x: 1.000, mediana 62,44,68)"
      },
      {
        "state": "matchintro",
        "rect": [
          -330,
          349,
          24,
          6
        ],
        "rgb": [
          [
            2,
            26
          ],
          [
            150,
            174
          ],
          [
            154,
            178
          ]
        ],
        "min_fraction": 0.9,
        "why": "mode plate pill teal arriba-izq #0EA2A6 (raster @2x: 1.000, mediana 14,162,166)"
      },
      {
        "state": "matchintro",
        "rect": [
          330,
          349,
          24,
          6
        ],
        "rgb": [
          [
            210,
            234
          ],
          [
            16,
            40
          ],
          [
            68,
            92
          ]
        ],
        "min_fraction": 0.9,
        "why": "mode plate pill magenta arriba-der #DE1C50 (raster @2x: 1.000, mediana 222,28,80)"
      },
      {
        "state": "matchintro",
        "rect": [
          -245,
          0,
          8,
          14
        ],
        "rgb": [
          [
            2,
            26
          ],
          [
            150,
            174
          ],
          [
            154,
            178
          ]
        ],
        "min_fraction": 0.9,
        "why": "burst tick lateral izq teal #0EA2A6 (raster @2x: 1.000, mediana 14,162,166)"
      },
      {
        "state": "matchintro",
        "rect": [
          245,
          0,
          8,
          14
        ],
        "rgb": [
          [
            210,
            234
          ],
          [
            16,
            40
          ],
          [
            68,
            92
          ]
        ],
        "min_fraction": 0.9,
        "why": "burst tick lateral der magenta #DE1C50 (raster @2x: 1.000, mediana 222,28,80)"
      },
      {
        "state": "matchintro",
        "rect": [
          0,
          -250,
          8,
          14
        ],
        "rgb": [
          [
            212,
            236
          ],
          [
            201,
            225
          ],
          [
            197,
            221
          ]
        ],
        "min_fraction": 0.9,
        "why": "burst tick inferior bone #E0D5D1 (raster @2x: 1.000, mediana 224,213,209)"
      }
    ]
  }
}
```
