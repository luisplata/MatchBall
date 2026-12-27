# GameOptions — gate de captura del panel GameOptions (1 estado, kit v1.4)

Change: **seleccion de modo** (`gameoptions`, P3), panel `Canvas/GameOptions`
(`1145341975` / RT `1145341976`, offscreen en `x=-2000` en disco) de
`Assets/Scenes/MainMenu.unity`.
Contrato: `Docs/art/screens/gameoptions.md` (bloque `capture`; 7 piezas, 7 nodos, 1 estado,
16 probes, 170 `preserve_docs`, 36 docs en `expected_fields`).
Herramienta: `Assets/Editor/ArtContract/UiScreenCapture.cs` (kit de captura **v1.4**, sin
cambios; 43/43 selftests del kit).
Gate: `python tools/art/check_screen.py --screen gameoptions --captures`.

Baselines congelados: `Docs/art/verify/gameoptions/capture/` (3 PNG:
`gameoptions_900x{1900,1600,1950}.png`, RGBA8). Capturas frescas:
`Temp/screen-captures/gameoptions/` (ignorado por git). Sin hashes de captura (DRL-4): la
evidencia es tolerancia de diff + probes.

## Metodo

`UiScreenCapture` (namespace `DarkVoid.ArtContract`, v1.4) renderiza la escena real del
contrato a una `RenderTexture` WxH ARGB32 depth 24 por la camara del canvas
(`Canvas.worldCamera` `180168347`): nada de `ScreenCapture` ni del Game view en el gate; la
resolucion la manda el contrato.

1. Lee `Docs/art/screens/gameoptions.md` (unico bloque cercado ```` ```json ````) con
   `JsonUtility`: `scene`, `capture.sizes`, `capture.states` (`[{id, show[], hide[], place[]?}]`),
   `capture.fresh_dir`, `capture.baseline_dir`. Los `probes` los evalua el gate Python.
2. Abre `Assets/Scenes/MainMenu.unity` en `Single` e indexa **todos** los GameObjects y
   RectTransforms de la escena por fileID del YAML (`GlobalObjectId.targetObjectId`).
3. Estado unico `gameoptions`: `show: [1765404667, 1145341975]` (Canvas root + GO
   GameOptions), `hide` de los 14 GOs activos del menu que quedarian bajo el panel
   (`138677706` BG, `1667539686` Image/card, `686077421` Button_Play, `98294573` Title,
   `2052526146` Menu, `710130478` Profile, `1448102724` Instruccions, `1120369554`
   Configuration, `103128438` AudioSettings, `206345209` LanguageSettings, `1075823798`
   NameSettings, `988236329` Profile2, `328980549` Heroes, `526794096` Store; `587598624`
   filter ya esta inactivo) y `place: [{go: 1145341975, rect_file_id: 1145341976,
   anchoredPosition: [0,0]}]`: el RT del panel se mueve de `(-2000,0)` a `(0,0)` **solo en
   memoria** y se restaura en `finally`; la escena se recarga de disco. `git status` no cambia
   tras capturar.
4. Por tamano: `RenderTexture.GetTemporary(W, H, 24, ARGB32)`, `Canvas.ForceUpdateCanvases()`,
   verifica cada `AspectRatioFitter` activo (`Backdrop` `2086000003`), `camera.Render()`,
   `ReadPixels`, `EncodeToPNG`. Escribe `<state>_<W>x<H>.png` en `fresh_dir` o `baseline_dir`
   (`Capture("gameoptions", true, null)` baseline; `Capture("gameoptions", false, null)`
   frescas).
5. `finally`: restaura `activeSelf`, `anchoredPosition` y `enabled`; reabre la escena de origen.
   Nunca `SaveScene` ni `SaveAssets`: `Assets/` queda intacto.

### Commands

```bash
# Baseline/frescas en el Editor abierto (Unity 6000.3.10f1) via Unity MCP execute_code:
#   DarkVoid.ArtContract.UiScreenCapture.Capture("gameoptions", true, null)   -> baseline (exit 0)
#   DarkVoid.ArtContract.UiScreenCapture.Capture("gameoptions", false, null)  -> frescas (exit 0)
# Batch (Editor cerrado):
Unity.exe -batchmode -quit -executeMethod DarkVoid.ArtContract.UiScreenCapture.BatchCaptureScreen \
    -uiScreen gameoptions -uiScreenBaseline
Unity.exe -batchmode -quit -executeMethod DarkVoid.ArtContract.UiScreenCapture.BatchCaptureScreen \
    -uiScreen gameoptions

# Gate (estatico + capturas):
python tools/art/check_screen.py --screen gameoptions --captures
```

Exit codes de `UiScreenCapture`: `0` PASS / `1` error de captura / `3` estado del editor / `5`
excepcion. En esta corrida `Capture("gameoptions", true, null)` y
`Capture("gameoptions", false, null)` salieron **0** con 3 capturas y 0 fallos; las 3 frescas
fueron **byte-identicas** a los 3 baselines (`bad_ratio 0.0`, `mean_abs 0.0`,
`pixel_tolerance 16`, `bad_ratio_max 0.005`, `mean_abs_max 2.0`).

## Estados y tamanos

| Estado | Que muestra | Tamanos / baselines |
|---|---|---|
| `gameoptions` | Backdrop `bg1` full-bleed (fitter `EnvelopeParent 0.5625`: 1068.75x1900 / 900x1600 / 1096.875x1950), placa ink con drips teal/naranja `(0,640)` 760x148 + TMP "SELECT MODE" 49 regular blanco, CardSingle magenta `(0,255)` 820x480 + TMP "Single Player" 43 regular blanco + Play pill naranja `(0,-150)` 340x143 + TMP "Play" 46 regular ink, CardMulti plum `(0,-255)` 820x480 + TMP "Multiplayer local" 43 regular blanco + Play pill teal `(0,-150)` 340x143 + TMP "Play" 46 regular ink, ButtonBack teal `(0,-670)` 215x95 con flecha bone izquierda; menu oculto | `gameoptions_900x1900.png`, `gameoptions_900x1600.png`, `gameoptions_900x1950.png` |

A 900x1600 el backdrop encaja exacto (900x1600); a 900x1900 y 900x1950 el host del fitter
mide 1068.75x1900 y 1096.875x1950 (full-bleed). El CanvasScaler es 900x1900 match 0: los 3
tamanos escalan igual (s = 1) y solo cambia el alto visible del canvas. Los 3 PNG son RGBA8
del tamano declarado.

## Que muestran los baselines (inspeccion visual vs v53/gameoptions_concept_900x1900.png)

Solo se ve el panel GameOptions sobre el backdrop opaco; no quedan visibles BG del menu,
titulo del menu, botones PLAY/SHOP/BALLPASS/SETTINGS ni otros paneles. La composicion es
identica al concepto v53 (mismas piezas en los mismos rects), con los TMP vivos en lugar de las
barras bone placeholder y centrada sin bandas en los 3 tamanos:

- **Backdrop** `ui_gameoptions_backdrop_01` (1080x1920): copia byte-identica de
  `Docs/art/ui/bg/bg1.jpg` (0 CU; misma familia que MainMenu, coherencia al llegar por PLAY).
- **Placa de titulo** `ui_gameoptions_title_01`: placa ink `#1B0F11` rx40 con rim `#2A1A1E`,
  gloss 5%, drips teal `#0FB0B8->#05A5A5` TL/TR y naranja `#F58A2B->#F67613` BL/BR con
  contorno ink 5u; TMP **"SELECT MODE"** 49pt MatchBallance Display SDF regular blanco centrado (unico literal nuevo).
- **CardSingle** `ui_gameoptions_card_single_01`: card magenta `#DC2C5C->#CE1650->#980A34` rx48
  con outer ink `#1A0E10`, highlight blanco .28, medallon de 3 bolas (naranja `#F17B10` r60,
  magenta `#EC0E4D` r56, teal `#09A9B0` r70 encima, strokes ink 5, gloss blanco .5); TMP
  "Single Player" 43 regular blanco; Play pill naranja (copia `norm/orange.png` estirada
  500x210 -> 340x143) con "Play" 46 regular ink `#1A0E10`.
- **CardMulti** `ui_gameoptions_card_multi_01`: card plum `#5A3B5B->#432D46->#3C2742` rx48,
  highlight blanco .16, liquidos teal TL/BR con ink 5, 2 bolas (naranja r58, magenta r56) y
  badge VS (circulo ink `#1B0F11` r32, rim bone `#E2D4CE` 4, rayo bone `#FBE6D3`, sin letras);
  TMP "Multiplayer local" 43 regular blanco; Play pill teal (copia `norm/teal.png` 500x210 ->
  340x143) con "Play" 46 regular ink.
- **ButtonBack** `ui_gameoptions_btn_back_01`: pill teal glossy `#18BCC4->#09A1A6->#05777C`,
  gloss `#7ADBDB` + burbujas `#B6ECEC`, sombra base `#046E74`, flecha bone `#E2D4CE`
  apuntando a la IZQUIERDA con sombra `#045F66` 3u.
- **Sin arte legacy ni personajes**: `Container` `859516042` esta inactivo; en las capturas no
  hay `BG.jpeg`, `title.png` wordmark cian, `Button_UI.png`, `VS.png`, `group.png` ni sprites
  de personajes. Tampoco se ve la card muerta "Play With Friends".
- **Concepto vs runtime (declarado)**: el concepto v53 y las capturas coinciden pieza a pieza;
  los TMP vivos reemplazan las barras placeholder. No hay estados dinamicos: el panel es
  estatico en edit mode (los handlers solo navegan al click).

## Probes (16; `min_fraction 0.9`; rect canvas centrado; estado `gameoptions`)

Medidos en P1a sobre los rasters @2x y bg1 simulado a los 3 tamanos (con fitter 0.5625) y
confirmados en P3 sobre las 3 baselines frescas. Ajustes P1a: probes 1-3 movidos de los rects
nominales del design (caian sobre swirls que cambian con el reescalado del fitter entre
1900/1600/1950) a mesetas estables de bg1; probe 4 movido de `[422,-5,12,10]` a
`[432,-23,24,14]`; probe 10 movido 6u a la derecha (el nominal tocaba el antialias del stroke
ink de la bola: 0.940); probe 16 movido 5u arriba a `y=-670` (el nominal en `y=-675` invadia
la sombra `#045F66` bajo el asta: ~0.55). Ajuste P3: probe 4 movido de `[432,-23,24,14]` (sim
0.914 al 1600; captura real 0.839 por el filtrado bilineal de Unity en el borde del swirl) a
la meseta solida `[350,0,24,12]` (1.000 en los 3 tamanos). El resto de rects/rangos no cambio.
Todas las fracciones en las 3 baselines superan 0.9 (minimo: P1 al 1600 = 0.938).

| # | estado | rect | objetivo | mediana RGB 1900/1600/1950 | fraccion 1900/1600/1950 |
|---|---|---|---|---|---|
| 1 | gameoptions | [-348,727,24,14] | backdrop bg1 magenta sup-izq | (156,21,97)/(156,21,97)/(157,21,97) | 1.000 / 0.938 / 1.000 |
| 2 | gameoptions | [-340,0,20,10] | backdrop bg1 plum izq-medio | (44,15,35)/(45,15,35)/(44,15,36) | 1.000 / 1.000 / 1.000 |
| 3 | gameoptions | [40,-775,20,10] | backdrop bg1 teal inferior | (25,187,171)/(23,185,171)/(27,183,169) | 0.950 / 1.000 / 0.980 |
| 4 | gameoptions | [350,0,24,12] | backdrop bg1 plum der-medio | (53,18,42)/(53,18,42)/(53,18,42) | 1.000 / 1.000 / 1.000 |
| 5 | gameoptions | [-300,632,30,14] | title placa ink | (27,15,17) | 1.000 / 1.000 / 1.000 |
| 6 | gameoptions | [-350,692,14,10] | title drip teal TL | (11,172,177) | 1.000 / 1.000 / 1.000 |
| 7 | gameoptions | [-350,596,16,10] | title drip naranja BL | (246,118,19) | 1.000 / 1.000 / 1.000 |
| 8 | gameoptions | [-352,323,24,14] | CardSingle body magenta | (209,26,82) | 1.000 / 1.000 / 1.000 |
| 9 | gameoptions | [-12,269,24,16] | CardSingle bola teal | (9,169,176) | 1.000 / 1.000 / 1.000 |
| 10 | gameoptions | [-116,247,24,16] | CardSingle bola naranja | (241,123,16) | 1.000 / 1.000 / 1.000 |
| 11 | gameoptions | [-90,96,24,12] | Play single pill naranja | (235,99,8) | 1.000 / 1.000 / 1.000 |
| 12 | gameoptions | [-352,-197,24,14] | CardMulti body plum | (72,48,75) | 1.000 / 1.000 / 1.000 |
| 13 | gameoptions | [-110,-261,24,16] | CardMulti bola naranja | (241,123,16) | 1.000 / 1.000 / 1.000 |
| 14 | gameoptions | [86,-259,24,16] | CardMulti bola magenta | (236,14,77) | 1.000 / 1.000 / 1.000 |
| 15 | gameoptions | [-90,-414,24,12] | Play multi pill teal | (14,155,157) | 1.000 / 1.000 / 1.000 |
| 16 | gameoptions | [-12,-670,14,8] | ButtonBack asta flecha bone | (227,213,206) | 0.991 / 0.991 / 0.991 |

### Re-medicion S1a — tipografia de marca (2026-12-27)

Baselines regeneradas con el rollout tipografico S1a (`MatchBallance Display SDF` Regular en
los 58 TMP de `MainMenu.unity`, incluidos los 5 labels de GameOptions; rects de probes sin
cambios). Re-medidos los 16 probes sobre las 3 baselines nuevas (`min_fraction 0.9`): todos
PASS, minimo **0.938** (probe 1 a 900x1600). Medianas RGB y fracciones por tamano:

| # | estado | rect | mediana RGB 1900/1600/1950 | fraccion 1900/1600/1950 |
|---|---|---|---|---|
| 1 | gameoptions | [-348,727,24,14] | (156,21,97)/(156,21,97)/(157,21,97) | 1.000/0.938/1.000 |
| 2 | gameoptions | [-340,0,20,10] | (44,15,35)/(45,15,35)/(44,15,36) | 1.000/1.000/1.000 |
| 3 | gameoptions | [40,-775,20,10] | (25,187,171)/(23,185,171)/(27,183,169) | 0.950/1.000/0.980 |
| 4 | gameoptions | [350,0,24,12] | (53,18,42)/(53,18,42)/(53,18,42) | 1.000/1.000/1.000 |
| 5 | gameoptions | [-300,632,30,14] | (27,15,17)/(27,15,17)/(27,15,17) | 1.000/1.000/1.000 |
| 6 | gameoptions | [-350,692,14,10] | (11,172,177)/(11,172,177)/(11,172,177) | 1.000/1.000/1.000 |
| 7 | gameoptions | [-350,596,16,10] | (246,118,19)/(246,118,19)/(246,118,19) | 1.000/1.000/1.000 |
| 8 | gameoptions | [-352,323,24,14] | (209,26,82)/(209,26,82)/(209,26,82) | 1.000/1.000/1.000 |
| 9 | gameoptions | [-12,269,24,16] | (9,169,176)/(9,169,176)/(9,169,176) | 1.000/1.000/1.000 |
| 10 | gameoptions | [-116,247,24,16] | (241,123,16)/(241,123,16)/(241,123,16) | 1.000/1.000/1.000 |
| 11 | gameoptions | [-90,96,24,12] | (235,99,8)/(235,99,8)/(235,99,8) | 1.000/1.000/1.000 |
| 12 | gameoptions | [-352,-197,24,14] | (72,48,75)/(72,48,75)/(72,48,75) | 1.000/1.000/1.000 |
| 13 | gameoptions | [-110,-261,24,16] | (241,123,16)/(241,123,16)/(241,123,16) | 1.000/1.000/1.000 |
| 14 | gameoptions | [86,-259,24,16] | (236,14,77)/(236,14,77)/(236,14,77) | 1.000/1.000/1.000 |
| 15 | gameoptions | [-90,-414,24,12] | (14,155,157)/(14,155,157)/(14,155,157) | 1.000/1.000/1.000 |
| 16 | gameoptions | [-12,-670,14,8] | (227,213,206)/(227,213,206)/(227,213,206) | 0.991/0.991/0.991 |

Tamanos retuneados S1a (fontStyle 0, `m_fontAsset` + `m_sharedMaterial` de marca en
`expected_fields`): SELECT MODE 49, Single Player 43, Multiplayer local 43, Play 46 (x2).


## Probe edit-mode (Unity MCP, sin Play)

Sobre `Assets/Scenes/MainMenu.unity` abierto desde disco (nunca `SaveScene`), consola limpia al
abrir la escena (0 errores / 0 warnings); Unity importo `Assets/Art/UI/GameOptions/` y genero
`Assets/Art/UI/GameOptions.meta` (folder guid `55f12395858578c409f7e67b3cd4411d`); 844
componentes recorridos, `nullComponents = 0` (sin scripts faltantes); 1092 entradas de
GlobalObjectId.

- `Canvas/GameOptions`: RT `1145341976` `anchoredPosition (-2000,0)` en memoria y en disco,
  anchors `0..1`, sizeDelta `0`, pivot .5, rect `900x1900`, ultimo hijo del Canvas
  (`15/15`, `Canvas lastChild=GameOptions`); hijos directos en orden
  `Container (inactivo), Backdrop, TitlePlate, CardSingle, CardMulti, ButtonBack`.
- `Backdrop` `2086000001` (hijo de GameOptions): `m_Component` = RectTransform `2086000002`,
  CanvasRenderer `1145341978`, Image `1145341977`, AspectRatioFitter `2086000003`
  (EnvelopeParent 4, ratio 0.5625); rect en edit mode `1068.75x1900`; sprite
  `Assets/Art/UI/GameOptions/ui_gameoptions_backdrop_01.png`; preserveAspect `True`, raycast
  `True`; el fitter NO esta en `1145341976`/`1145341975` (el RT del panel no salto de
  `-2000`). El GO GameOptions ya no tiene Image/CanvasRenderer propios.
- `TitlePlate` `(0,640)` 760x148 sprite `ui_gameoptions_title_01.png` raycast `False`; `CardSingle`
  `(0,255)` 820x480 sprite `ui_gameoptions_card_single_01.png` raycast `False`; `CardMulti`
  `(0,-255)` 820x480 sprite `ui_gameoptions_card_multi_01.png` raycast `False`;
  `ButtonBack` `(0,-670)` 215x95 sprite `ui_gameoptions_btn_back_01.png` raycast `True`,
  Button ColorTint targetGraphic ButtonBack, `onClick` persistente vacio, interactable.
- `CardSingle` hijos `Text (TMP)` (`839437605`) y `Button_Singleplayer` (`697806330`);
  `CardMulti` hijos `Text (TMP)` (`1298978048`) y `Button` (`554628199`).
- Botones: `697806332` (Button_Singleplayer) activo/activo en jerarquia, transition 1,
  targetGraphic `697806333`, interactable `True`, `onClickCalls=0`; `554628201` (Button multi)
  idem targetGraphic `554628202`; `2086000055` (ButtonBack) idem targetGraphic `2086000054`.
- `PanelFloatingUiRules` `1145341979`: `panel=GameOptions`, `showButton=[686077423]` (mismo
  instanceID que `Button_Play`), `closeButton=[Home, Store, Ballpass, ButtonBack]` (los
  instanceID de `108417845`, `244726872`, `1295401742`, `2086000055`).
- `GameOptionMediator` `1145341980`: `playSinglePlayerButton=Button_Singleplayer` (=
  instanceID de `697806332`), `playLocalPvPButton=Button` (= `554628201`),
  `singlePlayerSceneIndex=3`. `powerUpsSelectionPanel`: **campo huerfano preexistente en YAML**
  (`{fileID: 7700000201}`): la clase actual `GameOptionMediator.cs` ya no lo declara (solo
  existe en `PvPPowerUpsScreen`), por eso `SerializedObject` no lo expone; el YAML del doc
  `1145341980` se conservo byte a byte (0 diff en ese doc).
- Labels TMP (`TextMeshProUGUI`, MatchBallance Display SDF Regular + material default de marca
  `2606188074476775290`, align 2/512, raycast `False`, sin material de outline nuevo):
  `2086000024` "SELECT MODE" 49/49 style 0 blanco; `839437607` "Single Player" 43/43 style 0
  blanco; `1298978050` "Multiplayer local" 43/43 style 0 blanco; `1628394071` y `22362647`
  "Play" 46/46 style 0 ink `RGBA(0.102,0.055,0.063,1)` (= `#1A0E10`).
- `Container` `859516042`: `activeSelf=False`, `activeInHierarchy=False`.
- Consola: 0 entradas de error/warning al abrir la escena; sin avisos de CanvasRenderer ni
  "missing script".

## Negativos (solo `Temp/`, restaurados; `git status` limpio)

Copia raiz `Temp/neg-gameoptions/` (`check_screen --root`), nunca sobre versionados:

- **(a) sprite de nodo distinto** (`TitlePlate` `2086000014` con guid de `card_single`) ->
  exit 1, `WIRE-SPRITE ui_gameoptions_title_01@2086000011`.
- **(b) `anchoredPosition` de `1145341976` en `(0,0)`** -> `check_screen --screen gameoptions
  --root ...` exit 1, `INVARIANT-EXPECTED &1145341976: m_AnchoredPosition expected {x: -2000,
  y: 0}, actual {x: 0, y: 0}`; y `check_screen --screen mainmenu --root ...` sobre la misma
  escena -> exit 1, mismo `INVARIANT-EXPECTED &1145341976` (prueba del acoplamiento con
  mainmenu).
- **(c) quitar `2086000003` de `m_Component` de `Backdrop` `2086000001`** -> exit 1,
  `WIRE-FITTER-REF` + `INVARIANT-PRESERVE &2086000003`.
- **(d) `m_fontSize`/`m_fontSizeBase` de "SELECT MODE" 46 -> 44** -> exit 1,
  `WIRE-LABEL-FONTSIZE` + `INVARIANT-EXPECTED &2086000024` (fontSize/fontSizeBase).
- **(e) probe 5 con RGB imposible** (`[[0,0],[0,0],[0,0]]`) ->
  `check_screen --root Temp/neg-gameoptions --screen gameoptions --captures --fresh <fresh>
  --baseline <baseline>` exit 1, `CAPTURE-PROBE` (expected fraction >= 0.90) en los 3
  tamanos.
- **(e2) probe 1 con rect fuera de la captura** (`[9000,0,10,10]`) -> exit 1,
  `CAPTURE-PROBE ... rect [9000, 0, 10, 10] falls outside the 900x1900 capture`.
- **(f) fila `- component: {fileID: 2086000003}` quitada + `m_GameObject` del fitter movido a
  `1145341975`** -> exit 1, `WIRE-FITTER-OWNER` + `WIRE-FITTER-REF` + `INVARIANT-PRESERVE`.
- **Conflicto mainmenu probado**: `Docs/art/screens/mainmenu.md` sin diff; preservados
  `1145341975-1980` vivos con owners (`1145341977`/`1145341978` ahora en `m_Component` del GO
  `2086000001`, valido); `1145341976` en `(-2000,0)`; `1145341979.panel 1145341975`;
  regresiones `--screen mainmenu --captures` PASS con frescas byte-identicas a sus 3
  baselines (`menu_900x{1900,1600,1950}.png`). `configuracion`, `store` y las 12 pantallas
  restantes PASS en estatico y con capturas.

## Smoke de Play mode (honesto, via Unity MCP)

Entorno: Editor 6000.3.10f1, `Login.unity` cargada en edit mode, Play via MCP. Login Google
real no es ejecutable desatendido: se invoco `Login.StartGame()` (mismo callback
`SceneManager.LoadScene(1)` que usa `LoginGoogle` tras autenticar) para entrar a
`MainMenu.unity` con `TransitionService` activo. PlayerPrefs del editor:
`TutorialCompleted=true`.

- [x] PLAY (`Button_Play` `686077423`, Button del GO) `onClick.Invoke()` -> a ~0.5 s
      `GameOptions.localPosition == (0,0)`; `GameOptions` es el ultimo hijo del Canvas
      (`15/15`); `Backdrop` activo; captura de Game view 900x1900
      (`gameoptions_play_open`).
- [x] Back (`Canvas/GameOptions/ButtonBack` `2086000055`, listener de `Hide` agregado en
      `Start`) `onClick.Invoke()` -> tween a `localPosition (-2000,0,0)`.
- [x] Con GameOptions cerrado, SHOP (`Canvas/Menu/Store`) sigue clickeable: `onClick.Invoke()`
      -> `Store.localPosition (0,0,0)`; `Store/ButtonBack` -> `Store.localPosition
      (-2000,0,0)`; PLAY reabre GameOptions en `(0,0,0)`. (Prueba de que el reorder del panel
      al final del Canvas no dejo el menu inaccesible al cerrar.)
- [x] Single Player (`CardSingle/Button_Singleplayer` `697806332`, interactable) `onClick.Invoke()`
      -> consola `Play Single Player`; con `TutorialCompleted=true` el handler llama
      `LoadScene(singlePlayerSceneIndex=3)` tras el splash; a los ~5 s la escena activa
      observada fue **`Assets/Scenes/Lobby.unity` (buildIndex 4)** (Matching avanzo sola a
      Lobby; la ruta tutorial para `TutorialCompleted != "true"` no se ejercito en este editor).
- [x] Segunda sesion de Play (stop, `Login.unity` recargada, Play, `Login.StartGame()`): PLAY
      -> `GameOptions (0,0,0)` -> Multiplayer local (`CardMulti/Button` `554628201`,
      interactable) `onClick.Invoke()` -> consola `Play Local PvP` -> a los ~4 s la escena
      activa es **`Assets/Scenes/PvPPowerUps.unity` (buildIndex 6)**; captura de Game view
      (`gameoptions_play_multi_pvppowerups`). Honesto: en el Editor `Screen.orientation` es
      no-op (siempre Portrait), como documenta `pvp-result`; la rotacion landscape real en
      dispositivo no se prueba aca.
- [x] Consola en Play: solo el error pre-existente `[Economy] Error al obtener compras:
      ArgumentNullException` al saltar el login Google (documentado en mainmenu/README.md);
      sin errores de GameOptions/ButtonBack/Backdrop. Logs de handler `Play Single Player` y
      `Play Local PvP` observados.
- [x] Cierre: Play detenido via MCP; `MainMenu.unity` recargada desde disco `isDirty=False`,
      `timeScale=1`, edit mode; `Assets/Screenshots/` (capturas del smoke) y su `.meta`
      borrados del proyecto; `git status` acotado al change.
- No ejercitado (honesto): click fisico/touch/gamepad (se invoco `onClick` del Button), SFX
  audible (`SfxPanelOpen`/`SfxPanelClose`), login Google real, ruta tutorial (requiere
  `TutorialCompleted != "true"`), rotacion real de dispositivo en PvPPowerUps, ads/interstitial.

## Limitaciones

- **Handler flows sin cambios**: `GameOptionMediator` (`1145341980`) y `PanelFloatingUiRules`
  (`1145341979`) no se tocaron (0 C#); Single Player sigue yendo a Tutorial/Matching segun
  `TutorialCompleted`, Multiplayer local a PvPPowerUps. No hay gating local nuevo: Multiplayer
  local siempre fue interactable; "Play With Friends" sigue sin handler y ahora ni se muestra.
- **`Container` legacy dormido** (`859516042` `m_IsActive 0`): conserva TODO el subarbol y
  referencias (`title.png`, `VS.png`, `Button_UI.png`, `group.png`, sprites de personajes,
  ScrollRect) para no retirar arte v1 ni romper `mainmenu.md`/ledger. Los GUIDs legacy siguen
  en el YAML dentro del contenedor inactivo (por eso `forbidden_guids_in_scene` es `[]`).
- **"Play With Friends"** no se renderiza ni se crea card fantasma; **copy mixto** heredado
  ("Single Player", "Multiplayer local", "Play") y unico literal nuevo "SELECT MODE".
- **Back pill sin SFX propio**: `Hide()` toca `SfxPanelClose`; sin `UiTapSfxMarker` ni
  `SfxControllerClick` en el boton nuevo.
- **Badge VS sin probe** (cobertura irregular del rayo bone): cubierto por revision visual +
  negativos; el probe 14 mide la bola magenta adyacente.
- **Reinterpretacion del backdrop**: `bg1` reusado byte a byte (0 CU, misma familia que
  MainMenu; mas denso que el `BG.jpeg` legacy). No se corrio Layer.
- **UI modernizacion / cambio UX intencional**: el panel `1145341976` pasa a stretch y al
  final del Canvas (despues de Store); mientras esta abierto, el backdrop opaco (raycast 1)
  tapa el menu y los pills SHOP/BALLPASS/SETTINGS (antes flotaban encima y eran clickeables).
  Se cierra con Back. Cerrado (`-2000`) el menu funciona igual. Store y GameOptions nunca
  abren a la vez.
- **Edicion estatica**: en edit mode las baselines muestran backdrop + chrome + TMP vivos; no
  hay estados dinamicos adicionales. Los probes asumen ancho de canvas 900 (`CanvasScaler`
  900x1900 match 0).
- **`powerUpsSelectionPanel`**: campo huerfano preexistente en YAML (`7700000201`, no existe
  en `MainMenu.unity` ni en la clase actual); se conserva intacto por YAML, no se resuelve ni
  se borra.
- Aviso de escena: ninguno (un solo CanvasRenderer por Graphic; el GO `Backdrop` reusa CR
  `1145341978` e Image `1145341977`; el fitter va en el hijo `Backdrop`, nunca en el panel).
- **Waves**: el design/tasks nombraron v52/v53/v54-verify; al iniciar el apply el top real era
  v52-verify (`pvp-result`) y luego se publico `v55-logo-match` de otro change (se preserva),
  asi que este change publico **v53** (concepto compuesto), **v54** (produccion) y
  **v55-verify** (capturas reales). El contrato referencia v53 y los `review_url` apuntan a
  v54; `reference.wave` es `v53`.
- Re-baseline: las baselines son deterministas en este editor (frescas byte-identicas). Si se
  cambia cualquiera de las 7 piezas, la escena o el contrato, regenerar con
  `Capture("gameoptions", true, null)` y re-correr `check_screen --captures`. Version de
  contrato: `version 1`, kit v1.4.

## Gates medidos

- `build_screen.py --screen gameoptions --dry-run` -> 0 writes; build real -> **16 writes**
  (7 PNG + 7 `.meta` + `gameoptions.build.json` + ledger), segunda corrida **0 writes**;
  `Docs/art/deliveries-ui-v1.csv` 104 -> **111 filas** (7 nuevas); `Assets/Art/UI/GameOptions/`
  14 archivos + `Assets/Art/UI/GameOptions.meta` (folder guid
  `55f12395858578c409f7e67b3cd4411d`).
- `check_screen.py --screen gameoptions` -> PASS; `--no-wiring` -> PASS; `--captures` -> PASS
  (3/3 archivos, 0 hallazgos, 16 probes x 3 tamanos; fresh byte-identico a baseline).
- Regresiones static (14 pantallas: splash, login, mainmenu, ballpass, matching, lobby,
  powerups, partida, victory, defeat, instrucciones, configuracion, store, pvpresult) ->
  PASS; `--captures` con frescas via `UiScreenCapture.Capture(<s>, false, null)` -> PASS en
  las 14, 0 hallazgos; baselines `mainmenu` (3/3) byte-identicos.
- `MainMenu.unity`: docs 1001 -> **1025** (24 nuevos `2086*`), 0 ids duplicados; greps:
  GUIDs de las 7 piezas 1 ocurrencia cada uno; `ed2b35ab` (BG.jpeg) 4 -> 3; `8febf562`
  (Button_UI.png) 3 -> 1; `4736c360` (title.png) 1; `e32e2ae5` (VS.png) 1; `closeButton`
  contiene `2086000055`; `mainmenu.md` sin diff; 0 archivos de kit o C# tocados; 0 llamadas
  Layer.
- `audit_art_manifest.py`: 4 violaciones / 2 reglas; **ORPHAN 23** (sin cambio);
  `PX-ENTREGA-PENDING 6/6`; `selftest_art_gates.py`: baseline 25 casos / 4 hallazgos;
  `selftest_screen_kit.py`: **43/43 PASS**; `check_placeholder_wiring.py --plan`: MAPA 36 (1
  cableado, 32 sin_slot, 3 bloqueado) **PASS**; `check_capture_diff.py --verify-manifest`:
  **PASS**.
- 0 CU de Layer (`estimated_cu 0`, `cap_cu 0`, `spent_cu 0`).

## Commits de origen

- `08e9fff` feat(art): add gameoptions screen contract and svg sources
- `2d627dd` docs(ui): wave v53 gameoptions concept composed
- `e9d84ff` docs(ui): wave v54 gameoptions production candidates
- `4445314` feat(ui): wire gameoptions mode select panel in MainMenu scene
- P3a (este commit): docs(ui): add gameoptions capture gate baselines and readme
- P3b: docs(ui): wave v55-verify gameoptions verification captures and play smoke
