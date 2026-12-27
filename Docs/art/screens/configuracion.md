# Contrato de pantalla: Configuracion (Screen Kit v1.2)

Pantalla **Configuracion** (`Assets/Scenes/MainMenu.unity`, modal de ajustes del menu principal
sobre Screen Kit v1.2). El contrato es este documento: prosa para humanos + un unico bloque
cercado json (abajo) que `build_screen.py` consume y que `check_screen.py` valida. El formato y
las reglas viven en `Docs/art/pipeline-ui-screens-v1.md`.

## Que cubre

- Escena: `Assets/Scenes/MainMenu.unity`. Canvas raiz `1765404667` (Canvas `1765404670`
  ScreenSpaceCamera, camara `180168347`, plane 100, sorting order 0; CanvasScaler `1765404669`
  `900x1900` match 0; GraphicRaycaster `1765404668`). El modal vive en 4 subarboles hermanos
  bajo el Canvas: hub `Canvas/Configuration` (`1120369554`, offscreen en x=-1000) y los 3
  subpaneles `Canvas/AudioSettings` (`103128438`), `Canvas/LanguageSettings` (`206345209`),
  `Canvas/NameSettings` (`1075823798`), tambien en x=-1000 en el YAML. 15 piezas nuevas en
  `Assets/Art/UI/Configuracion/` (`art_dir: "Configuracion"`): 14 SVG rasterizados @2x con
  Chrome headless + 1 backdrop composite **0 CU** (copia byte-identica de
  `Docs/art/ui/bg/bg1.jpg`, fondo aprobado de MainMenu). 30 nodos, 0 cambios de C# runtime.
- Backdrop: cada root tiene un GO hijo `Backdrop` nuevo como PRIMER hijo (GO `2084000071`
  Configuration, `2084000081` Audio, `2084000091` Language, `2084000101` Name; RT stretch
  `0..1` en `(0,0)` con sizeDelta `0`; Image a color blanco `(1,1,1,1)` con
  `m_RaycastTarget 1`, `m_Type 0`, `m_PreserveAspect 1`; AspectRatioFitter `EnvelopeParent`
  `m_AspectMode 4`, `m_AspectRatio 0.5625` en el propio GO `Backdrop`). El fitter NO va en el
  root: `AspectRatioFitter` (EnvelopeParent/FitInParent) fuerza `anchoredPosition = (0,0)` en
  `UpdateRect`, lo que traeria el panel offscreen a pantalla en edit mode y romperia la captura
  `menu` de MainMenu. Con el host hijo, el root conserva `m_AnchoredPosition {x: -1000, y: 0}` en
  YAML y en memoria (offscreen en la captura de MainMenu), y al colocar el root en `(0,0)` el
  host hijo mide 1068.75x1900 / 900x1600 / 1096.875x1950 a 900x1900/1600/1950 (full-bleed). La
  modalidad (bloqueo de raycast) se conserva via backdrop opaco; la Image del root
  (`1120369556`, `103128440`, `206345211`, `1075823800`) queda `m_Enabled 0`, raycast 0 y
  `m_Sprite {fileID: 0}` (el velo dim anterior desaparece).
- Card compartido `ui_config_card_01` (746x1108): hub `Contenedor` (`841790889`, RT
  `841790890` en `(0,-10)` card-local, centro canvas `(0,-10)`) e Image `841790891`; subpaneles
  `SubContainer` Images `144397354` (Audio), `184633019` (Language), `182085643` (Name). Los
  Contenedor RTs `841790890`, `1414379972`, `1493277600`, `1388347820` pasan a 746x1108 en
  `(0,-10)`; sus RectMask2D `841790893`, `1414379973`, `1493277601`, `1388347821` quedan
  `m_Enabled 0` porque el close X sobresale 24u/34u de la card.
- Placa de titulo `ui_config_title_01` (464x128) x4 (hub + 3 subpaneles) en `(5,426)`
  card-local, con labels TMP vivas: `"SETTINGS"` 49 pt ink (hub) y `"Audio Settings"`
  36 pt, `"Language"` 39 pt, `"Name"` 39 pt ink (subpaneles).
- Hub (`Canvas/Configuration/Contenedor/SubContainer`): fila Audio `Button_Audio` (`213342509`,
  riel teal) con label `"Audio"` 27 pt ink; fila Language `Button_Language` (`984918521`, riel
  naranja) con label `"Language"` 27 pt ink; fila Rename `Button_Name` (`336654287`, field
  dropdown plum) con label `"Rename"` 30 pt ink; `Button_Return` (`193579648`) pasa a pill
  naranja glossy con label `"Return"` 40 pt ink (abajo, `(-98,-399)` 367x126); nuevo
  `CloseButton` (`2084000061-065`, badge X magenta/bone 138x144 en `(323,506)`) agregado al
  array `closeButton` de `PanelFloatingUiRules` `1120369558` -> `[193579650, 2084000065]`
  (ambos `Hide()`; el nuevo no tiene Sfx propio y el Hide toca `SfxPanelClose`). `Button_Audio`
  (`213342511`) y `Button_Name` (`336654289`) pasan de SpriteSwap a ColorTint (`m_Transition 1`)
  con `m_PressedSprite`/`m_DisabledSprite` -> `{fileID: 0}`, lo que habilita retirar los
  sprites legacy pressed/disabled.
- Audio (`Button_Music_Yes` `2005384087` / `Button_Music_No` `1299254314` en el mismo rect
  `(0,190)` 192x98; el script `ConfigAudio` hace `SetActive`): `ui_config_toggle_on_01` (track
  teal, knob light teal a la derecha, label `"Yes"` 27 pt ink) y `ui_config_toggle_off_01`
  (track plum, knob bone a la izquierda, label `"No"` 27 pt bone). Slider `585494303`:
  Background `1315504626` = `ui_config_slider_track_01` 584x48; Fill `2077523871` queda con
  `m_Sprite {fileID: 0}` y `m_Color (0.07, 0.66, 0.64, 1)` (quad solido teal, sin pieza,
  raycast 0); Handle `2119896435` = `ui_config_slider_knob_01` 60x60. `Button_Return`
  (`2026725271`) = bone blob 178x108 en `(206,-394)`. Labels de texto: `"Music"` 34 pt,
  `"Volumen of music"` 33 pt bone.
- Language: 4 pills `ui_config_btn_choice_01` (520x84) en `(0,250)`, `(0,140)`, `(0,30)`,
  `(0,-80)` con labels `"English"` `"Frances"` [sic] `"Italiano"` `"Español"` 32 pt ink;
  `Button_Return` (`1174561613`) = bone blob 178x108.
- Name: capsula `ui_config_capsule_01` (579x103) como Image de `InputField (TMP)` `1930145271`
  (el `TMP_InputField` `1930145270` conserva refs; Text Area `1961767839` queda stretch 0..1 con
  sizeDelta `(-56,-22)`); `Text_Rename` `"Rename"` 32 pt bone; placeholder `"Enter text..."` 26 pt
  bone alpha 0.5 (sin italic); Text input 26 pt bone (contenido runtime `\u200B` existente).
  `Button_Save` (`1234136656`) = pill naranja 367x126 en `(-98,-399)` con label `"Save"` 41 pt
  ink; `Button_Return` (`1864346199`) = bone blob 178x108 en `(206,-394)`.
- Neutralizado el chrome legacy v1 del hub: `1404499340` RawImage (`BG.jpeg`) y `1416102043`
  Image (`GameTitle.png`) -> `m_IsActive 0` y sus refs `m_Texture`/`m_Sprite` -> `{fileID: 0}`;
  textos legacy `454307744`, `1664421656`, `581823169` -> `m_IsActive 0`; Image
  `873601624` (`SubContenedor_UI`) -> `m_Enabled 0`, `m_RaycastTarget 0`, `m_Sprite {fileID: 0}`;
  `873601623` (SubContainer hub) queda stretch 0..1; `479309526` (label Return) queda visible.
  Los 5 GOs legacy quedan en `inactive_gos`.
- Tabla de nodos (30): pieza, GO/Image, path, rect canvas/pieza.

| Pieza | GO | Path | Image | Rect pos / extra |
|---|---|---|---|---|
| `ui_config_backdrop_01` | `2084000071` | `Canvas/Configuration/Backdrop` | `2084000074` | [0, 0] | |
| `ui_config_backdrop_01` | `2084000081` | `Canvas/AudioSettings/Backdrop` | `2084000084` | [0, 0] | |
| `ui_config_backdrop_01` | `2084000091` | `Canvas/LanguageSettings/Backdrop` | `2084000094` | [0, 0] | |
| `ui_config_backdrop_01` | `2084000101` | `Canvas/NameSettings/Backdrop` | `2084000104` | [0, 0] | |
| `ui_config_card_01` | `841790889` | `Canvas/Configuration/Contenedor` | `841790891` | [0, -10] | |
| `ui_config_card_01` | `144397352` | `Canvas/AudioSettings/Contenedor/SubContainer` | `144397354` | [0, 0] | |
| `ui_config_card_01` | `184633017` | `Canvas/LanguageSettings/Contenedor/SubContainer` | `184633019` | [0, 0] | |
| `ui_config_card_01` | `182085641` | `Canvas/NameSettings/Contenedor/SubContainer` | `182085643` | [0, 0] | |
| `ui_config_title_01` | `2084000001` | `Canvas/Configuration/Contenedor/SubContainer/TitlePlate` | `2084000004` | [5, 426] | label `SETTINGS` |
| `ui_config_title_01` | `2084000021` | `Canvas/AudioSettings/Contenedor/SubContainer/TitlePlate` | `2084000024` | [5, 426] | label `Audio Settings` |
| `ui_config_title_01` | `2084000031` | `Canvas/LanguageSettings/Contenedor/SubContainer/TitlePlate` | `2084000034` | [5, 426] | label `Language` |
| `ui_config_title_01` | `2084000041` | `Canvas/NameSettings/Contenedor/SubContainer/TitlePlate` | `2084000044` | [5, 426] | label `Name` |
| `ui_config_close_01` | `2084000061` | `Canvas/Configuration/Contenedor/SubContainer/CloseButton` | `2084000064` | [323, 506] | button `2084000065` |
| `ui_config_row_audio_01` | `213342509` | `Canvas/Configuration/Contenedor/SubContainer/Button_Audio` | `213342512` | [-1, 262] | button `213342511` label `Audio` |
| `ui_config_row_language_01` | `984918521` | `Canvas/Configuration/Contenedor/SubContainer/Button_Language` | `984918524` | [-1, 155] | button `984918523` label `Language` |
| `ui_config_row_name_01` | `336654287` | `Canvas/Configuration/Contenedor/SubContainer/Button_Name` | `336654290` | [0, 27] | button `336654289` label `Rename` |
| `ui_config_btn_save_01` | `193579648` | `Canvas/Configuration/Contenedor/SubContainer/Button_Return` | `193579651` | [-98, -399] | button `193579650` label `Return` |
| `ui_config_toggle_on_01` | `2005384087` | `Canvas/AudioSettings/Contenedor/SubContainer/Button_Music_Yes` | `2005384091` | [0, 190] | button `2005384090` label `Yes` |
| `ui_config_toggle_off_01` | `1299254314` | `Canvas/AudioSettings/Contenedor/SubContainer/Button_Music_No` | `1299254318` | [0, 190] | button `1299254317` label `No` |
| `ui_config_slider_track_01` | `1315504624` | `Canvas/AudioSettings/Contenedor/SubContainer/Slider/Background` | `1315504626` | [0, 0] | |
| `ui_config_slider_knob_01` | `2119896433` | `Canvas/AudioSettings/Contenedor/SubContainer/Slider/Handle Slide Area/Handle` | `2119896435` | [0, 0] | |
| `ui_config_capsule_01` | `1930145268` | `Canvas/NameSettings/Contenedor/SubContainer/InputField (TMP)` | `1930145271` | [0, 40] | |
| `ui_config_btn_save_01` | `1234136656` | `Canvas/NameSettings/Contenedor/SubContainer/Button_Save` | `1234136660` | [-98, -399] | button `1234136659` label `Save` |
| `ui_config_btn_back_01` | `2026725271` | `Canvas/AudioSettings/Contenedor/SubContainer/Button_Return` | `2026725275` | [206, -394] | button `2026725274` |
| `ui_config_btn_back_01` | `1174561613` | `Canvas/LanguageSettings/Contenedor/SubContainer/Button_Return` | `1174561617` | [206, -394] | button `1174561616` |
| `ui_config_btn_back_01` | `1864346199` | `Canvas/NameSettings/Contenedor/SubContainer/Button_Return` | `1864346203` | [206, -394] | button `1864346202` |
| `ui_config_btn_choice_01` | `1820442318` | `Canvas/LanguageSettings/Contenedor/SubContainer/Button_Lang_En` | `1820442322` | [0, 250] | button `1820442321` label `English` |
| `ui_config_btn_choice_01` | `2117098446` | `Canvas/LanguageSettings/Contenedor/SubContainer/Button_Lang_Fr` | `2117098450` | [0, 140] | button `2117098449` label `Frances` |
| `ui_config_btn_choice_01` | `2064233250` | `Canvas/LanguageSettings/Contenedor/SubContainer/Button_Lang_It` | `2064233254` | [0, 30] | button `2064233253` label `Italiano` |
| `ui_config_btn_choice_01` | `550532076` | `Canvas/LanguageSettings/Contenedor/SubContainer/Button_Lang_Es` | `550532080` | [0, -80] | button `550532079` label `"Espa\xF1ol"` |

- Fitters: `2084000075` en GO `2084000071` (Backdrop de Configuration), `2084000085` en
  `2084000081`, `2084000095` en `2084000091`, `2084000105` en `2084000101` (script
  `86710e43...`, `m_AspectMode 4`, `m_AspectRatio 0.5625`).
- Tabla de labels TMP (15 nodos + 5 textos sueltos):

| TMP | GO | Texto | Tam | Estilo | Color | Alineacion |
|---|---|---|---|---|---|---|
| `2084000014` | `2084000011` | `SETTINGS` | 49 | 0 | ink | 2 / 512 |
| `1575804755` | `1575804753` | `Audio Settings` | 36 | 0 | ink | 2 / 512 |
| `1779950333` | `1779950331` | `Language` | 39 | 0 | ink | 2 / 512 |
| `772456105` | `772456103` | `Name` | 39 | 0 | ink | 2 / 512 |
| `868126063` | `868126061` | `Audio` | 27 | 0 | ink | 2 / 512 |
| `841222888` | `841222886` | `Language` | 27 | 0 | ink | 2 / 512 |
| `1532619953` | `1532619951` | `Rename` | 30 | 0 | ink | 2 / 512 |
| `479309528` | `479309526` | `Return` | 40 | 0 | ink | 2 / 512 |
| `1890699425` | `1890699423` | `Yes` | 27 | 0 | ink | 2 / 512 |
| `1771753569` | `1771753567` | `No` | 27 | 0 | bone | 2 / 512 |
| `1846019983` | `1846019981` | `Save` | 41 | 0 | ink | 2 / 512 |
| `1958412360` | `1958412358` | `English` | 32 | 0 | ink | 2 / 512 |
| `1538509870` | `1538509868` | `Frances` | 32 | 0 | ink | 2 / 512 |
| `1176192084` | `1176192082` | `Italiano` | 32 | 0 | ink | 2 / 512 |
| `1446600205` | `1446600203` | `"Espa\xF1ol"` (YAML crudo) | 32 | 0 | ink | 2 / 512 |
| `1648868243` | `1648868241` | `Music` | 34 | 0 | bone | 2 / 512 |
| `1003244651` | `1003244649` | `Volumen of music` | 33 | 0 | bone | 2 / 512 |
| `1565565509` | `1565565507` | `Rename` | 32 | 0 | bone | 2 / 512 |
| `2145521999` | `2145521996` | `Enter text...` | 26 | 0 | bone a 0.5 | 1 / 512 |
| `1559522902` | `1559522900` | (input `\u200B`) | 26 | 0 | bone | 1 / 512 |

  Todos los TMP usan **MatchBallance Display SDF** Regular (`m_fontAsset` `{fileID: 11400000,
  guid: e8d387e46e6028b44be7d3f70cf99724, type: 2}`, `m_fontStyle 0` en los 20: sin bold ni
  italic sintetico), material default de marca (`{fileID: 2606188074476775290, guid:
  e8d387e4..., type: 2}`), sin outline, y `m_RaycastTarget 0`. Retune S1a: brand regular ~0.88x
  el ancho de LiberationSans Bold a igual tamano; tamanos subidos ~4-10% para igualar altura
  de mayusculas y ocupar placas/pills como antes. `expected_fields` congela `m_fontAsset` +
  `m_sharedMaterial` en los 15 labels declarados y en los 5 textos sueltos (mas
  `m_fontSize`/`m_fontSizeBase`/`m_fontStyle 0` en estos ultimos). Ink `#1A0E10` rgba 437129471; bone `#E2D0D0` rgba 3805335807; bone a 0.5
  rgba 3805335680. En cada edicion de TMP se fijan `m_fontColor` y `m_fontColor32.rgba`.

## Referencia y aprobacion

- Concepto de referencia: `Docs/art/evidence/concepts/v15/settings.jpg` (v15, 562x1000, RGB,
  sha256 `b8d47f727533c17b7d5ef573f8705141407fac092f03eeb312e97c66f32ea64a`). Escala uniforme
  `s = 900/562 = 1.6014235` (`x = (px-281)*s`, `y = (500-py)*s`). Re-medido en P1a con Pillow:
  backdrop plum arriba `(59,39,64)`, esquina TL magenta `(234,18,84)`, pill naranja
  `(239,115,20)`, toggle ON teal `(10,176,184)`, knob OFF bone `(217,200,192)`; coincide con
  las medidas del design dentro de +-2 px. El concepto es una pagina unica aplanada (card, placa
  de titulo, X, 2 rieles, dropdown, capsula, 2 toggles, pill naranja y bone blob, sin texto
  horneado); el runtime es hub + 3 subpaneles: cada pieza del concepto se mapea al chrome real
  sin inventar controles (ver Limitaciones temporales).
- Backdrop `ui_config_backdrop_01` (1080x1920, opaco): **composite reuse 0 CU** — copia
  byte-identica de `Docs/art/ui/bg/bg1.jpg` (sha256
  `238e61942785554e9ddd7aa1e5335788c4d33f206fea17d06ded2d624911339b`) en
  `Docs/art/ui/configuracion/approved/ui_config_backdrop_01.jpg`; receta de build `fit cover
  lanczos` 1088x1920 -> 1080x1920 (recorta 4 px por lado). Es el fondo aprobado de MainMenu
  (misma familia que `settings.jpg`, swirls mas densos): reinterpretacion declarada.
- Fuentes SVG en `Docs/art/ui/configuracion/src/` (14): `ui_config_card_01.svg` (`0 0 746 1108`),
  `ui_config_title_01.svg` (`0 0 464 128`), `ui_config_close_01.svg` (`0 0 138 144`),
  `ui_config_row_audio_01.svg` (`0 0 590 86`), `ui_config_row_language_01.svg` (`0 0 590 86`),
  `ui_config_row_name_01.svg` (`0 0 580 90`), `ui_config_toggle_on_01.svg` (`0 0 192 98`),
  `ui_config_toggle_off_01.svg` (`0 0 192 98`), `ui_config_slider_track_01.svg` (`0 0 584 48`),
  `ui_config_slider_knob_01.svg` (`0 0 60 60`), `ui_config_capsule_01.svg` (`0 0 579 103`),
  `ui_config_btn_save_01.svg` (`0 0 367 126`), `ui_config_btn_back_01.svg` (`0 0 178 108`),
  `ui_config_btn_choice_01.svg` (`0 0 520 84`); ninguno contiene elementos `text` ni `image`:
  todo el dibujo son paths con curvas Bezier cubicas, rects/circulos/elipses y gradientes/clips.
  Paleta: ink `#1E0E19`, plum `#432D46`/`#442C44`/`#3C2742`, magenta `#DC1854`/`#EA1155`,
  naranja `#EF7216`/`#F58A2B`, teal `#12B4BC`/`#0FAEB6`/`#0A9AA6`, bone
  `#D8C9C1`/`#E2D4CA`/`#DBCBC4`.
- Rasters aprobados @2x en `Docs/art/ui/configuracion/approved/` (mismo id de pieza + sufijo `@2x.png`) producidos con
  Chrome headless 159 (`--screenshot --default-background-color=00000000
  --force-device-scale-factor=1`, viewport = 2x px exacto, wrapper HTML con `img` a tamano
  completo). Verificacion P1a: RGBA8, tamano exacto 2x, 4 esquinas alpha 0, bbox opaco >= 20%
  del canvas y cobertura >= 0.46. Shas y GUIDs por pieza:

| Pieza | px | @2x | GUID (8-4-4-4-12) | sha256 approved |
|---|---|---|---|---|
| `ui_config_backdrop_01` | 1080x1920 | 1088x1920 jpg composite | `bb948230-e885-8354-b33e-cb1ea265d2f1` | `238e61942785554e9ddd7aa1e5335788c4d33f206fea17d06ded2d624911339b` |
| `ui_config_card_01` | 746x1108 | 1492x2216 | `2fc13af7-3f79-38a1-2db6-fc75f609fd9f` | `5cdeb6bbd4bad469311ecb38d5a00fc3237c7e5823d940820cc382f2c29ac9b6` |
| `ui_config_title_01` | 464x128 | 928x256 | `b9b06a36-12bf-1bd9-5ea5-ec54516eb265` | `7d5036290ae3ce771fd03a9eb1b7332590c1f2e59913f1e0f9011075193c9099` |
| `ui_config_close_01` | 138x144 | 276x288 | `f032f91a-5ce3-5406-701b-6738ae8ec9a2` | `d3c6607f02dfc22284e073a0c1dd49cce7b891dc79a5b69645225d538cbe9d68` |
| `ui_config_row_audio_01` | 590x86 | 1180x172 | `302408b4-bab1-684a-f33e-9175d28f7218` | `25295cc5a0889c45000f07ba1d2492a8ace368164096ba3fb79a92bb6d9b5f26` |
| `ui_config_row_language_01` | 590x86 | 1180x172 | `dd8503e3-c8b6-a09b-a6a7-c2b4561ba7dd` | `3a695f5bbf87bf3de49fde74c3067389540f77de16654248544ce6be442a3adf` |
| `ui_config_row_name_01` | 580x90 | 1160x180 | `04e94936-43a1-0c02-86a4-8b12ebbabfb0` | `379bffbaf671a1af1a7dce7dd8923fc0b38b6cfd7ca1fa1f52f1b584d82c7769` |
| `ui_config_toggle_on_01` | 192x98 | 384x196 | `0f8fabd1-348b-130f-8b47-8abbd1723761` | `aa894a2673aaf76729fb7a887104a8bf829ac41c4671746d186a412b968cf53f` |
| `ui_config_toggle_off_01` | 192x98 | 384x196 | `be7f9dca-a08c-0b9c-5ed5-a6436752403a` | `f17317b408f4bcc4136513e54b57666a3f2a532089764acb7e72db813b5470c3` |
| `ui_config_slider_track_01` | 584x48 | 1168x96 | `61d9eee6-6b7e-d8b6-7763-b9fa357b48ee` | `2dc598460f8ebdc75be9cbebf4701b52e002b5d7467fbd8c9300e5d986c8b0ed` |
| `ui_config_slider_knob_01` | 60x60 | 120x120 | `22ac2220-35a9-da91-f73a-080029621536` | `0edb49516cec8aa015d17f69ee8863cf1e4e35c07af2829603cb5f406ff12a91` |
| `ui_config_capsule_01` | 579x103 | 1158x206 | `d0279d89-923a-505d-306e-94d0deb41076` | `c4a68a210f070f860143c14d3999bb59571e4ef8edb2f36e5bcd0d37c5a1ee7c` |
| `ui_config_btn_save_01` | 367x126 | 734x252 | `280f4230-cf30-dac0-702c-5eb3859755ae` | `daf3f22fd0b3b6621ed982ba2872842e0a9700fa061fed9ac8bd9e711d982b33` |
| `ui_config_btn_back_01` | 178x108 | 356x216 | `6e91c4d6-3eb5-d239-3623-f2b3dcf3cf7e` | `99617474bacd4a87db536f32fe565e64e5dd449650df3f047d49c7fa6ce246da` |
| `ui_config_btn_choice_01` | 520x84 | 1040x168 | `abbe83e0-7268-4b8c-25e2-d4c934c7536f` | `8adaef48d832adbe044c79824f6906e8c131878aee3ee6de4966efff22621a21` |

- Aprobacion: `maintainer (auto-delegated)`, fecha **2026-12-19**, `state = approved` en cada
  pieza. Pagina de revision wave v28: https://luisplata.github.io/MatchBall/v28/index.html
  (SVG: `https://luisplata.github.io/MatchBall/v28/config_` + nombre (`card`, `title`, `close`, `row_audio`, `row_language`, `row_name`, `toggle_on`, `toggle_off`, `slider_track`, `slider_knob`, `capsule`, `btn_save`, `btn_back`, `btn_choice`) + `_preview_2x.png`;
  backdrop: `https://luisplata.github.io/MatchBall/v28/index.html`).

## Reglas de entrega

- `px_entrega` es el tamano final en Unity (`px` de la pieza); `max_tex` 2048; PNG RGBA8 cutout
  para las 14 SVG (opaco RGB/RGBA para el backdrop) sin chunks ICC/gAMA.
- `.meta` canonico Unity 6 TextureImporter (plantilla de `Assets/Sprites/BG_V2.png.meta`):
  Single, PPU 100, pivot 0.5/0.5, border 0, maxTextureSize 2048, sin mipmaps, sRGB,
  alphaIsTransparency, Bilinear, calidad 50. GUID deterministico
  `md5("darkvoid.screenkit/v1:configuracion:" + id de pieza)` en 8-4-4-4-12 (columna GUID de la
  tabla; en YAML hex sin guiones).
- Ledger UI: `Docs/art/deliveries-ui-v1.csv` (`pieza,sha256,autor,fecha`), `autor` =
  `svg`/`composite`, `fecha` = 2026-12-19, +15 filas (27 -> 42). Manifiesto:
  `Docs/art/screens/configuracion.build.json`. Ambos se escriben en P2 con el build
  (`build_screen.py --screen configuracion`).
- Sin texto horneado en imagenes: todas las letras son TMP vivas (14 labels de nodos + 5 textos
  sueltos). Sin slots placeholder nuevos.

## Wiring e invariantes

- `preserve_docs`: 314 docs (269 existentes de los 4 subarboles del modal,
  verificados contra el YAML, + 45 docs nuevos `2084000001-004`, `2084000011-014`,
  `2084000021-024`, `2084000031-034`, `2084000041-044`, `2084000061-065`, `2084000071-075`,
  `2084000081-085`, `2084000091-095`, `2084000101-105`).
  NO incluye docs de MainMenu ajenos (chrome del menu, otros paneles) ni `Docs/art/screens/mainmenu.md`.
- `expected_fields`: 76 docs congelados (Canvas/CanvasScaler/Raycaster, offscreen de los
  4 roots, scripts de config, layout card/SubContainer/masks/legacy, botones clave, Slider,
  textos fuera de nodos y RTs de labels). La lista exacta esta en el json.
- `canvases`: Canvas `1765404667` ScreenSpaceCamera orden 0, camara `180168347`, plane 100,
  scaler `[900, 1900, 0]`.
- `tap_sfx_markers`: 10 marcadores UiTapSfxMarker (`sfx_ui_tap`) existentes del modal (los
  Returns usan `sfx_ui_back` y los roots `SfxControllerClickDown` `ecc1bd80`, que no son markers;
  el CloseButton nuevo no lleva Sfx propio). `inactive_gos`: `454307744`, `1664421656`,
  `581823169`, `1404499340`, `1416102043`.
- `forbidden_guids_in_scene`: los 5 GUID retirados por P2b (`Contenedor_UI` `a311ebcc...`,
  `SubContenedor_UI` `a4767d84...`, `Close_Button` `805f51fe...`, pressed `77843b73...`,
  disabled `41cd8dac...`). `BG.jpeg` (`ed2b35ab...`), `Button_UI` (`8febf562...`) y
  `GameTitle.png` (`da6c5630...`) siguen compartidos con MainMenu y NO se retiran.
- `m_Children` de los 4 roots: PRIMER hijo el Backdrop y luego el Contenedor:
  `1120369555` -> `[2084000072, 841790890]`; `103128439` -> `[2084000082, 1414379972]`;
  `206345210` -> `[2084000092, 1493277600]`; `1075823799` -> `[2084000102, 1388347820]`.
- `m_Children` nuevos como PRIMER hijo de cada SubContainer RT: `873601623` ->
  `[2084000002, 2084000062, 454307745, 213342510, 1664421657, 984918522, 581823170, 336654288, 193579649]`;
  `144397353` -> `[2084000022, 1575804754, 2026725272, 1648868242, 2005384088, 1299254315, 1003244650, 585494304]`;
  `184633018` -> `[2084000032, 1779950332, 1174561614, 1820442319, 2117098447, 2064233251, 550532077]`;
  `182085642` -> `[2084000042, 772456104, 1864346200, 1565565508, 1930145269, 1234136657]`.
  El orden de `m_Children` se verifica por revision visual (z-order); `doc_field` no lo compara.
- Docs de `PanelFloatingUiRules` y scripts: `1120369558` panel `1120369554`, showButton
  `[202596978]`, closeButton `[193579650, 2084000065]`; `103128442` panel `103128438`;
  `206345213` panel `206345209`; `1075823802` panel `1075823798`; `1120369560` {audio
  `103128444`, language `206345215`, rename `1075823804`}; `103128444` {muteButton
  `1299254317`, unmuteButton `2005384090`, closeButton `2026725274`, volumeSlider `585494305`};
  `206345215` {esButton `550532079`, enButton `1820442321`, itButton `2064233253`, frButton
  `2117098449`, closeButton `1174561616`}; `1075823804` {renameButton `1234136659`,
  closeButton `1864346202`, renameText `1930145270`}.
- 16 Buttons (15 nodos con button + el CloseButton nuevo): `m_Transition 1`, `m_TargetGraphic`
  a su Image, `m_OnClick.m_Calls` vacio (los listeners se agregan en runtime). `Button_Audio`
  `213342511` y `Button_Name` `336654289` limpian pressed/disabled.
- `mainmenu.md` no cambia: `1120369558` y `1120369560` siguen vivos en GO `1120369554` y el
  modal queda en x=-1000 en disco (captura `menu` sin drift).

## Limitaciones temporales

- L1: el concepto es una pagina unica aplanada (2 sliders, dropdown, 2 toggles, Save+Return);
  el runtime es hub + 3 subpaneles con 1 slider, 2 botones de mute (swap SetActive), 4 botones de
  idioma y 1 TMP_InputField + Save. No se inventan controles ni se cambia C#: el dropdown =
  fila Rename que abre Name; rieles = filas Audio/Language; pill naranja = Return del hub y Save
  de Name; bone blob = Return de los subpaneles; capsula = fondo del InputField.
- L2: literales mixtos conservados del YAML/runtime: `"Audio Settings"`, `"Music"`,
  `"Volumen of music"`, `"Rename"`, `"Return"`, `"Save"`, `"Yes"`, `"No"`, `"English"`,
  `"Frances"` [sic], `"Italiano"`, `"Espa\xF1ol"`; unico literal nuevo `"SETTINGS"` (49 pt ink,
  consistente con el boton SETTINGS y los literales ingleses del modal).
- L3: quirk pre-existente de `ConfigAudio`: solo `muteButton` tiene listener; `unmuteButton`
  queda expuesto sin listener. No se corrige (fuera de alcance, sin cambios C#).
- L4: seleccion de idioma con ColorTint default (`m_Transition 1`): feedback sutil (tinte 0.96);
  el boton seleccionado se resalta solo por el `Select()` de `ConfigLanguage.Show()`. No hay
  resaltado fuerte ni persistencia visual del idioma activo.
- L5: `TMP_InputField` en edit-mode muestra Placeholder + Text (el Text real es `\u200B`); el
  placeholder se ve en la captura. Aceptado; en Play TMP maneja la visibilidad.
- L6: `Button_Music_Yes`/`No` comparten el mismo rect `(0,190)` en disco: solo uno esta activo
  en runtime (`ConfigAudio.ChangeUiForMute`). La captura del estado audio los estaciona en
  `(-120,190)`/`(120,190)` solo en memoria (`place`) para mostrar ambos; el YAML no cambia.
- L7: el backdrop es reinterpretacion declarada (reuse de bg1.jpg, 0 CU; swirls mas densos que
  `settings.jpg`, misma familia). Presupuesto 0 CU (sin Layer); acumulado del ciclo 13.6/120 CU.
- L8: sin C# runtime nuevo; sin retiro de `BG.jpeg`, `Button_UI` ni `GameTitle.png` (compartidos
  con MainMenu). Retiro v1 (3 REPLACE -> `sin_pantalla` + 2 placeholders -> `sin_slot`) se
  documenta en P2b.
- L9: correccion de P2a al design: `AspectRatioFitter` en modo EnvelopeParent/FitInParent fuerza
  `anchoredPosition = (0,0)` en `UpdateRect` (Unity). Poner el fitter en el root habria traido
  el panel offscreen a pantalla en edit mode y cambiado la captura `menu` de MainMenu. El
  backdrop y su fitter viven en un GO hijo `Backdrop` por root (RT stretch 0..1,
  `EnvelopeParent 0.5625`, GO `2084000071/081/091/101`, Image `...074/084/094/104`, fitter
  `...075/085/095/105`), la Image del root queda `m_Enabled 0` y el root conserva
  `m_AnchoredPosition (-1000, 0)` en disco y en memoria.
- L10: `Slider` `585494305` serializa `m_Value: 0.65` porque `Slider` es ExecuteAlways y en edit
  mode `UpdateVisuals` deriva las anclas de Fill/Handle del valor (con 0 el knob quedaba al 0% y
  el fill sin ancho). En runtime `ConfigAudio.Configure` llama `SetValueWithoutNotify(_volume)`
  y aplica el volumen real; sin sesion no hay listeners y el valor inicial no afecta el audio.

## Captura

- 4 estados acumulativos v1.2 (kit `UiScreenCapture`, `show: [1765404667]`, `hide: []`, todo el
  corrimiento se hace en memoria con `place`; la escena se restaura en `finally` y el YAML queda
  en x=-1000):
  1. `configuracion`: `place` configura el RT `1120369555` de Configuration en `[0,0]` (el hub
     abierto) — viewport 900x1900/1600/1950 con backdrop opaco full-bleed, card, placa
     `SETTINGS`, X, 3 filas y pill Return.
  2. `configuracion_audio`: hub `[-1000,0]`, AudioSettings `[0,0]`, y staging solo-captura de
     `Button_Music_Yes` RT `2005384088` -> `[-120,190]` y `Button_Music_No` RT `1299254315` ->
     `[120,190]` para mostrar ambos toggles.
  3. `configuracion_language`: AudioSettings `[-1000,0]`, LanguageSettings `[0,0]`.
  4. `configuracion_name`: LanguageSettings `[-1000,0]`, NameSettings `[0,0]`.
- Tamanos: 900x1900 (authoring), 900x1600 (safe core), 900x1950; baselines
  `Docs/art/verify/configuracion/capture/` (estado + `_` + WxH + `.png`, p.ej. `configuracion_900x1900.png`; 12 PNG); frescas en
  `Temp/screen-captures/configuracion/`.
- Diff igual a las pantallas previas: `pixel_tolerance 16`, `bad_ratio_max 0.005`,
  `mean_abs_max 2.0`; sin hashes de captura (DRL-4). 28 probes con `min_fraction 0.9`.
- Probes 1-2 (backdrop): medidos sobre `bg1.jpg` mapeado con el fitter EnvelopeParent 0.5625
  (`Wr = max(W, 0.5625*H)`, `Hr = max(H, W/0.5625)`; `ix = (cx/Wr+0.5)*1080`,
  `iy = (0.5-cy/Hr)*1920`; inset 2 px) en los 3 tamanos, tomando min/max por canal +-12.
  Probes 3-28: medidos en los rasters @2x aprobados mapeando canvas -> pieza
  (`local = canvas + (0,10) - node_pos + (W/2,H/2)`, x2 al raster, inset 1 px) y tomando la
  mediana +-12; probe 21 es el fill solido teal (Image `2077523871`). Tabla completa en el json.
- P3 confirma los 28 probes sobre las 12 baselines y ajusta rects/rangos con `why` si hace
  falta (`Docs/art/verify/configuracion/README.md`).

## Bloque json (unico, maquina)

```json
{
  "version": 1,
  "screen": "configuracion",
  "art_dir": "Configuracion",
  "scene": "Assets/Scenes/MainMenu.unity",
  "reference": {
    "concept": "Docs/art/evidence/concepts/v15/settings.jpg",
    "wave": "v15"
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
      "id": "ui_config_backdrop_01",
      "output": "Assets/Art/UI/Configuracion/ui_config_backdrop_01.png",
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
            "path": "Docs/art/ui/bg/bg1.jpg",
            "sha256": "238e61942785554e9ddd7aa1e5335788c4d33f206fea17d06ded2d624911339b"
          }
        ],
        "recipe": "reuse: byte-identical copy bg1.jpg (fondo aprobado de MainMenu, familia de settings.jpg); fit cover 1088x1920 -> 1080x1920 crops 4px/side",
        "approved_piece": "Docs/art/ui/configuracion/approved/ui_config_backdrop_01.jpg",
        "approved_sha256": "238e61942785554e9ddd7aa1e5335788c4d33f206fea17d06ded2d624911339b",
        "approval": {
          "state": "approved",
          "approved_by": "maintainer (auto-delegated)",
          "date": "2026-12-19",
          "review_url": "https://luisplata.github.io/MatchBall/v28/index.html"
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
      "id": "ui_config_card_01",
      "output": "Assets/Art/UI/Configuracion/ui_config_card_01.png",
      "px": [
        746,
        1108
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
          "source": "Docs/art/ui/configuracion/src/ui_config_card_01.svg",
          "viewBox": "0 0 746 1108"
        },
        "approved_piece": "Docs/art/ui/configuracion/approved/ui_config_card_01@2x.png",
        "approved_sha256": "5cdeb6bbd4bad469311ecb38d5a00fc3237c7e5823d940820cc382f2c29ac9b6",
        "approval": {
          "state": "approved",
          "approved_by": "maintainer (auto-delegated)",
          "date": "2026-12-19",
          "review_url": "https://luisplata.github.io/MatchBall/v28/config_card_preview_2x.png"
        }
      },
      "build": {
        "op": "fit",
        "fit": "cover",
        "resample": "lanczos",
        "to": [
          746,
          1108
        ]
      }
    },
    {
      "id": "ui_config_title_01",
      "output": "Assets/Art/UI/Configuracion/ui_config_title_01.png",
      "px": [
        464,
        128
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
          "source": "Docs/art/ui/configuracion/src/ui_config_title_01.svg",
          "viewBox": "0 0 464 128"
        },
        "approved_piece": "Docs/art/ui/configuracion/approved/ui_config_title_01@2x.png",
        "approved_sha256": "7d5036290ae3ce771fd03a9eb1b7332590c1f2e59913f1e0f9011075193c9099",
        "approval": {
          "state": "approved",
          "approved_by": "maintainer (auto-delegated)",
          "date": "2026-12-19",
          "review_url": "https://luisplata.github.io/MatchBall/v28/config_title_preview_2x.png"
        }
      },
      "build": {
        "op": "fit",
        "fit": "cover",
        "resample": "lanczos",
        "to": [
          464,
          128
        ]
      }
    },
    {
      "id": "ui_config_close_01",
      "output": "Assets/Art/UI/Configuracion/ui_config_close_01.png",
      "px": [
        138,
        144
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
          "source": "Docs/art/ui/configuracion/src/ui_config_close_01.svg",
          "viewBox": "0 0 138 144"
        },
        "approved_piece": "Docs/art/ui/configuracion/approved/ui_config_close_01@2x.png",
        "approved_sha256": "d3c6607f02dfc22284e073a0c1dd49cce7b891dc79a5b69645225d538cbe9d68",
        "approval": {
          "state": "approved",
          "approved_by": "maintainer (auto-delegated)",
          "date": "2026-12-19",
          "review_url": "https://luisplata.github.io/MatchBall/v28/config_close_preview_2x.png"
        }
      },
      "build": {
        "op": "fit",
        "fit": "cover",
        "resample": "lanczos",
        "to": [
          138,
          144
        ]
      }
    },
    {
      "id": "ui_config_row_audio_01",
      "output": "Assets/Art/UI/Configuracion/ui_config_row_audio_01.png",
      "px": [
        590,
        86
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
          "source": "Docs/art/ui/configuracion/src/ui_config_row_audio_01.svg",
          "viewBox": "0 0 590 86"
        },
        "approved_piece": "Docs/art/ui/configuracion/approved/ui_config_row_audio_01@2x.png",
        "approved_sha256": "25295cc5a0889c45000f07ba1d2492a8ace368164096ba3fb79a92bb6d9b5f26",
        "approval": {
          "state": "approved",
          "approved_by": "maintainer (auto-delegated)",
          "date": "2026-12-19",
          "review_url": "https://luisplata.github.io/MatchBall/v28/config_row_audio_preview_2x.png"
        }
      },
      "build": {
        "op": "fit",
        "fit": "cover",
        "resample": "lanczos",
        "to": [
          590,
          86
        ]
      }
    },
    {
      "id": "ui_config_row_language_01",
      "output": "Assets/Art/UI/Configuracion/ui_config_row_language_01.png",
      "px": [
        590,
        86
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
          "source": "Docs/art/ui/configuracion/src/ui_config_row_language_01.svg",
          "viewBox": "0 0 590 86"
        },
        "approved_piece": "Docs/art/ui/configuracion/approved/ui_config_row_language_01@2x.png",
        "approved_sha256": "3a695f5bbf87bf3de49fde74c3067389540f77de16654248544ce6be442a3adf",
        "approval": {
          "state": "approved",
          "approved_by": "maintainer (auto-delegated)",
          "date": "2026-12-19",
          "review_url": "https://luisplata.github.io/MatchBall/v28/config_row_language_preview_2x.png"
        }
      },
      "build": {
        "op": "fit",
        "fit": "cover",
        "resample": "lanczos",
        "to": [
          590,
          86
        ]
      }
    },
    {
      "id": "ui_config_row_name_01",
      "output": "Assets/Art/UI/Configuracion/ui_config_row_name_01.png",
      "px": [
        580,
        90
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
          "source": "Docs/art/ui/configuracion/src/ui_config_row_name_01.svg",
          "viewBox": "0 0 580 90"
        },
        "approved_piece": "Docs/art/ui/configuracion/approved/ui_config_row_name_01@2x.png",
        "approved_sha256": "379bffbaf671a1af1a7dce7dd8923fc0b38b6cfd7ca1fa1f52f1b584d82c7769",
        "approval": {
          "state": "approved",
          "approved_by": "maintainer (auto-delegated)",
          "date": "2026-12-19",
          "review_url": "https://luisplata.github.io/MatchBall/v28/config_row_name_preview_2x.png"
        }
      },
      "build": {
        "op": "fit",
        "fit": "cover",
        "resample": "lanczos",
        "to": [
          580,
          90
        ]
      }
    },
    {
      "id": "ui_config_toggle_on_01",
      "output": "Assets/Art/UI/Configuracion/ui_config_toggle_on_01.png",
      "px": [
        192,
        98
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
          "source": "Docs/art/ui/configuracion/src/ui_config_toggle_on_01.svg",
          "viewBox": "0 0 192 98"
        },
        "approved_piece": "Docs/art/ui/configuracion/approved/ui_config_toggle_on_01@2x.png",
        "approved_sha256": "aa894a2673aaf76729fb7a887104a8bf829ac41c4671746d186a412b968cf53f",
        "approval": {
          "state": "approved",
          "approved_by": "maintainer (auto-delegated)",
          "date": "2026-12-19",
          "review_url": "https://luisplata.github.io/MatchBall/v28/config_toggle_on_preview_2x.png"
        }
      },
      "build": {
        "op": "fit",
        "fit": "cover",
        "resample": "lanczos",
        "to": [
          192,
          98
        ]
      }
    },
    {
      "id": "ui_config_toggle_off_01",
      "output": "Assets/Art/UI/Configuracion/ui_config_toggle_off_01.png",
      "px": [
        192,
        98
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
          "source": "Docs/art/ui/configuracion/src/ui_config_toggle_off_01.svg",
          "viewBox": "0 0 192 98"
        },
        "approved_piece": "Docs/art/ui/configuracion/approved/ui_config_toggle_off_01@2x.png",
        "approved_sha256": "f17317b408f4bcc4136513e54b57666a3f2a532089764acb7e72db813b5470c3",
        "approval": {
          "state": "approved",
          "approved_by": "maintainer (auto-delegated)",
          "date": "2026-12-19",
          "review_url": "https://luisplata.github.io/MatchBall/v28/config_toggle_off_preview_2x.png"
        }
      },
      "build": {
        "op": "fit",
        "fit": "cover",
        "resample": "lanczos",
        "to": [
          192,
          98
        ]
      }
    },
    {
      "id": "ui_config_slider_track_01",
      "output": "Assets/Art/UI/Configuracion/ui_config_slider_track_01.png",
      "px": [
        584,
        48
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
          "source": "Docs/art/ui/configuracion/src/ui_config_slider_track_01.svg",
          "viewBox": "0 0 584 48"
        },
        "approved_piece": "Docs/art/ui/configuracion/approved/ui_config_slider_track_01@2x.png",
        "approved_sha256": "2dc598460f8ebdc75be9cbebf4701b52e002b5d7467fbd8c9300e5d986c8b0ed",
        "approval": {
          "state": "approved",
          "approved_by": "maintainer (auto-delegated)",
          "date": "2026-12-19",
          "review_url": "https://luisplata.github.io/MatchBall/v28/config_slider_track_preview_2x.png"
        }
      },
      "build": {
        "op": "fit",
        "fit": "cover",
        "resample": "lanczos",
        "to": [
          584,
          48
        ]
      }
    },
    {
      "id": "ui_config_slider_knob_01",
      "output": "Assets/Art/UI/Configuracion/ui_config_slider_knob_01.png",
      "px": [
        60,
        60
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
          "source": "Docs/art/ui/configuracion/src/ui_config_slider_knob_01.svg",
          "viewBox": "0 0 60 60"
        },
        "approved_piece": "Docs/art/ui/configuracion/approved/ui_config_slider_knob_01@2x.png",
        "approved_sha256": "0edb49516cec8aa015d17f69ee8863cf1e4e35c07af2829603cb5f406ff12a91",
        "approval": {
          "state": "approved",
          "approved_by": "maintainer (auto-delegated)",
          "date": "2026-12-19",
          "review_url": "https://luisplata.github.io/MatchBall/v28/config_slider_knob_preview_2x.png"
        }
      },
      "build": {
        "op": "fit",
        "fit": "cover",
        "resample": "lanczos",
        "to": [
          60,
          60
        ]
      }
    },
    {
      "id": "ui_config_capsule_01",
      "output": "Assets/Art/UI/Configuracion/ui_config_capsule_01.png",
      "px": [
        579,
        103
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
          "source": "Docs/art/ui/configuracion/src/ui_config_capsule_01.svg",
          "viewBox": "0 0 579 103"
        },
        "approved_piece": "Docs/art/ui/configuracion/approved/ui_config_capsule_01@2x.png",
        "approved_sha256": "c4a68a210f070f860143c14d3999bb59571e4ef8edb2f36e5bcd0d37c5a1ee7c",
        "approval": {
          "state": "approved",
          "approved_by": "maintainer (auto-delegated)",
          "date": "2026-12-19",
          "review_url": "https://luisplata.github.io/MatchBall/v28/config_capsule_preview_2x.png"
        }
      },
      "build": {
        "op": "fit",
        "fit": "cover",
        "resample": "lanczos",
        "to": [
          579,
          103
        ]
      }
    },
    {
      "id": "ui_config_btn_save_01",
      "output": "Assets/Art/UI/Configuracion/ui_config_btn_save_01.png",
      "px": [
        367,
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
          "source": "Docs/art/ui/configuracion/src/ui_config_btn_save_01.svg",
          "viewBox": "0 0 367 126"
        },
        "approved_piece": "Docs/art/ui/configuracion/approved/ui_config_btn_save_01@2x.png",
        "approved_sha256": "daf3f22fd0b3b6621ed982ba2872842e0a9700fa061fed9ac8bd9e711d982b33",
        "approval": {
          "state": "approved",
          "approved_by": "maintainer (auto-delegated)",
          "date": "2026-12-19",
          "review_url": "https://luisplata.github.io/MatchBall/v28/config_btn_save_preview_2x.png"
        }
      },
      "build": {
        "op": "fit",
        "fit": "cover",
        "resample": "lanczos",
        "to": [
          367,
          126
        ]
      }
    },
    {
      "id": "ui_config_btn_back_01",
      "output": "Assets/Art/UI/Configuracion/ui_config_btn_back_01.png",
      "px": [
        178,
        108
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
          "source": "Docs/art/ui/configuracion/src/ui_config_btn_back_01.svg",
          "viewBox": "0 0 178 108"
        },
        "approved_piece": "Docs/art/ui/configuracion/approved/ui_config_btn_back_01@2x.png",
        "approved_sha256": "99617474bacd4a87db536f32fe565e64e5dd449650df3f047d49c7fa6ce246da",
        "approval": {
          "state": "approved",
          "approved_by": "maintainer (auto-delegated)",
          "date": "2026-12-19",
          "review_url": "https://luisplata.github.io/MatchBall/v28/config_btn_back_preview_2x.png"
        }
      },
      "build": {
        "op": "fit",
        "fit": "cover",
        "resample": "lanczos",
        "to": [
          178,
          108
        ]
      }
    },
    {
      "id": "ui_config_btn_choice_01",
      "output": "Assets/Art/UI/Configuracion/ui_config_btn_choice_01.png",
      "px": [
        520,
        84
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
          "source": "Docs/art/ui/configuracion/src/ui_config_btn_choice_01.svg",
          "viewBox": "0 0 520 84"
        },
        "approved_piece": "Docs/art/ui/configuracion/approved/ui_config_btn_choice_01@2x.png",
        "approved_sha256": "8adaef48d832adbe044c79824f6906e8c131878aee3ee6de4966efff22621a21",
        "approval": {
          "state": "approved",
          "approved_by": "maintainer (auto-delegated)",
          "date": "2026-12-19",
          "review_url": "https://luisplata.github.io/MatchBall/v28/config_btn_choice_preview_2x.png"
        }
      },
      "build": {
        "op": "fit",
        "fit": "cover",
        "resample": "lanczos",
        "to": [
          520,
          84
        ]
      }
    }
  ],
  "nodes": [
    {
      "piece": "ui_config_backdrop_01",
      "go": 2084000071,
      "path": "Canvas/Configuration/Backdrop",
      "component": "Image",
      "file_id": 2084000074,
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
      "fitter": {
        "go": 2084000071,
        "component": 2084000075,
        "aspectMode": 4,
        "aspectRatio": 0.5625
      }
    },
    {
      "piece": "ui_config_backdrop_01",
      "go": 2084000081,
      "path": "Canvas/AudioSettings/Backdrop",
      "component": "Image",
      "file_id": 2084000084,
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
      "fitter": {
        "go": 2084000081,
        "component": 2084000085,
        "aspectMode": 4,
        "aspectRatio": 0.5625
      }
    },
    {
      "piece": "ui_config_backdrop_01",
      "go": 2084000091,
      "path": "Canvas/LanguageSettings/Backdrop",
      "component": "Image",
      "file_id": 2084000094,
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
      "fitter": {
        "go": 2084000091,
        "component": 2084000095,
        "aspectMode": 4,
        "aspectRatio": 0.5625
      }
    },
    {
      "piece": "ui_config_backdrop_01",
      "go": 2084000101,
      "path": "Canvas/NameSettings/Backdrop",
      "component": "Image",
      "file_id": 2084000104,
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
      "fitter": {
        "go": 2084000101,
        "component": 2084000105,
        "aspectMode": 4,
        "aspectRatio": 0.5625
      }
    },
    {
      "piece": "ui_config_card_01",
      "go": 841790889,
      "path": "Canvas/Configuration/Contenedor",
      "component": "Image",
      "file_id": 841790891,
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
          -10
        ],
        "sizeDelta": [
          746,
          1108
        ],
        "pivot": [
          0.5,
          0.5
        ]
      }
    },
    {
      "piece": "ui_config_card_01",
      "go": 144397352,
      "path": "Canvas/AudioSettings/Contenedor/SubContainer",
      "component": "Image",
      "file_id": 144397354,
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
      }
    },
    {
      "piece": "ui_config_card_01",
      "go": 184633017,
      "path": "Canvas/LanguageSettings/Contenedor/SubContainer",
      "component": "Image",
      "file_id": 184633019,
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
      }
    },
    {
      "piece": "ui_config_card_01",
      "go": 182085641,
      "path": "Canvas/NameSettings/Contenedor/SubContainer",
      "component": "Image",
      "file_id": 182085643,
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
      }
    },
    {
      "piece": "ui_config_title_01",
      "go": 2084000001,
      "path": "Canvas/Configuration/Contenedor/SubContainer/TitlePlate",
      "component": "Image",
      "file_id": 2084000004,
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
          5,
          426
        ],
        "sizeDelta": [
          464,
          128
        ],
        "pivot": [
          0.5,
          0.5
        ]
      },
      "label": {
        "go": 2084000011,
        "component": 2084000014,
        "text": "SETTINGS",
        "color": [
          0.1019608,
          0.054902,
          0.0627451,
          1
        ],
        "fontSize": 49,
        "fontStyle": 0
      }
    },
    {
      "piece": "ui_config_title_01",
      "go": 2084000021,
      "path": "Canvas/AudioSettings/Contenedor/SubContainer/TitlePlate",
      "component": "Image",
      "file_id": 2084000024,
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
          5,
          426
        ],
        "sizeDelta": [
          464,
          128
        ],
        "pivot": [
          0.5,
          0.5
        ]
      },
      "label": {
        "go": 1575804753,
        "component": 1575804755,
        "text": "Audio Settings",
        "color": [
          0.1019608,
          0.054902,
          0.0627451,
          1
        ],
        "fontSize": 36,
        "fontStyle": 0
      }
    },
    {
      "piece": "ui_config_title_01",
      "go": 2084000031,
      "path": "Canvas/LanguageSettings/Contenedor/SubContainer/TitlePlate",
      "component": "Image",
      "file_id": 2084000034,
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
          5,
          426
        ],
        "sizeDelta": [
          464,
          128
        ],
        "pivot": [
          0.5,
          0.5
        ]
      },
      "label": {
        "go": 1779950331,
        "component": 1779950333,
        "text": "Language",
        "color": [
          0.1019608,
          0.054902,
          0.0627451,
          1
        ],
        "fontSize": 39,
        "fontStyle": 0
      }
    },
    {
      "piece": "ui_config_title_01",
      "go": 2084000041,
      "path": "Canvas/NameSettings/Contenedor/SubContainer/TitlePlate",
      "component": "Image",
      "file_id": 2084000044,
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
          5,
          426
        ],
        "sizeDelta": [
          464,
          128
        ],
        "pivot": [
          0.5,
          0.5
        ]
      },
      "label": {
        "go": 772456103,
        "component": 772456105,
        "text": "Name",
        "color": [
          0.1019608,
          0.054902,
          0.0627451,
          1
        ],
        "fontSize": 39,
        "fontStyle": 0
      }
    },
    {
      "piece": "ui_config_close_01",
      "go": 2084000061,
      "path": "Canvas/Configuration/Contenedor/SubContainer/CloseButton",
      "component": "Image",
      "file_id": 2084000064,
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
          323,
          506
        ],
        "sizeDelta": [
          138,
          144
        ],
        "pivot": [
          0.5,
          0.5
        ]
      },
      "button": {
        "component": 2084000065,
        "transition": 1,
        "targetGraphic": 2084000064
      }
    },
    {
      "piece": "ui_config_row_audio_01",
      "go": 213342509,
      "path": "Canvas/Configuration/Contenedor/SubContainer/Button_Audio",
      "component": "Image",
      "file_id": 213342512,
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
          -1,
          262
        ],
        "sizeDelta": [
          590,
          86
        ],
        "pivot": [
          0.5,
          0.5
        ]
      },
      "button": {
        "component": 213342511,
        "transition": 1,
        "targetGraphic": 213342512
      },
      "label": {
        "go": 868126061,
        "component": 868126063,
        "text": "Audio",
        "color": [
          0.1019608,
          0.054902,
          0.0627451,
          1
        ],
        "fontSize": 27,
        "fontStyle": 0
      }
    },
    {
      "piece": "ui_config_row_language_01",
      "go": 984918521,
      "path": "Canvas/Configuration/Contenedor/SubContainer/Button_Language",
      "component": "Image",
      "file_id": 984918524,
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
          -1,
          155
        ],
        "sizeDelta": [
          590,
          86
        ],
        "pivot": [
          0.5,
          0.5
        ]
      },
      "button": {
        "component": 984918523,
        "transition": 1,
        "targetGraphic": 984918524
      },
      "label": {
        "go": 841222886,
        "component": 841222888,
        "text": "Language",
        "color": [
          0.1019608,
          0.054902,
          0.0627451,
          1
        ],
        "fontSize": 27,
        "fontStyle": 0
      }
    },
    {
      "piece": "ui_config_row_name_01",
      "go": 336654287,
      "path": "Canvas/Configuration/Contenedor/SubContainer/Button_Name",
      "component": "Image",
      "file_id": 336654290,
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
          27
        ],
        "sizeDelta": [
          580,
          90
        ],
        "pivot": [
          0.5,
          0.5
        ]
      },
      "button": {
        "component": 336654289,
        "transition": 1,
        "targetGraphic": 336654290
      },
      "label": {
        "go": 1532619951,
        "component": 1532619953,
        "text": "Rename",
        "color": [
          0.1019608,
          0.054902,
          0.0627451,
          1
        ],
        "fontSize": 30,
        "fontStyle": 0
      }
    },
    {
      "piece": "ui_config_btn_save_01",
      "go": 193579648,
      "path": "Canvas/Configuration/Contenedor/SubContainer/Button_Return",
      "component": "Image",
      "file_id": 193579651,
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
          -98,
          -399
        ],
        "sizeDelta": [
          367,
          126
        ],
        "pivot": [
          0.5,
          0.5
        ]
      },
      "button": {
        "component": 193579650,
        "transition": 1,
        "targetGraphic": 193579651
      },
      "label": {
        "go": 479309526,
        "component": 479309528,
        "text": "Return",
        "color": [
          0.1019608,
          0.054902,
          0.0627451,
          1
        ],
        "fontSize": 40,
        "fontStyle": 0
      }
    },
    {
      "piece": "ui_config_toggle_on_01",
      "go": 2005384087,
      "path": "Canvas/AudioSettings/Contenedor/SubContainer/Button_Music_Yes",
      "component": "Image",
      "file_id": 2005384091,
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
          190
        ],
        "sizeDelta": [
          192,
          98
        ],
        "pivot": [
          0.5,
          0.5
        ]
      },
      "button": {
        "component": 2005384090,
        "transition": 1,
        "targetGraphic": 2005384091
      },
      "label": {
        "go": 1890699423,
        "component": 1890699425,
        "text": "Yes",
        "color": [
          0.1019608,
          0.054902,
          0.0627451,
          1
        ],
        "fontSize": 27,
        "fontStyle": 0
      }
    },
    {
      "piece": "ui_config_toggle_off_01",
      "go": 1299254314,
      "path": "Canvas/AudioSettings/Contenedor/SubContainer/Button_Music_No",
      "component": "Image",
      "file_id": 1299254318,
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
          190
        ],
        "sizeDelta": [
          192,
          98
        ],
        "pivot": [
          0.5,
          0.5
        ]
      },
      "button": {
        "component": 1299254317,
        "transition": 1,
        "targetGraphic": 1299254318
      },
      "label": {
        "go": 1771753567,
        "component": 1771753569,
        "text": "No",
        "color": [
          0.8862745,
          0.8156863,
          0.8156863,
          1
        ],
        "fontSize": 27,
        "fontStyle": 0
      }
    },
    {
      "piece": "ui_config_slider_track_01",
      "go": 1315504624,
      "path": "Canvas/AudioSettings/Contenedor/SubContainer/Slider/Background",
      "component": "Image",
      "file_id": 1315504626,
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
          584,
          48
        ],
        "pivot": [
          0.5,
          0.5
        ]
      }
    },
    {
      "piece": "ui_config_slider_knob_01",
      "go": 2119896433,
      "path": "Canvas/AudioSettings/Contenedor/SubContainer/Slider/Handle Slide Area/Handle",
      "component": "Image",
      "file_id": 2119896435,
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
          0.65,
          0
        ],
        "anchorMax": [
          0.65,
          1
        ],
        "pos": [
          0,
          0
        ],
        "sizeDelta": [
          60,
          60
        ],
        "pivot": [
          0.5,
          0.5
        ]
      }
    },
    {
      "piece": "ui_config_capsule_01",
      "go": 1930145268,
      "path": "Canvas/NameSettings/Contenedor/SubContainer/InputField (TMP)",
      "component": "Image",
      "file_id": 1930145271,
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
          40
        ],
        "sizeDelta": [
          579,
          103
        ],
        "pivot": [
          0.5,
          0.5
        ]
      }
    },
    {
      "piece": "ui_config_btn_save_01",
      "go": 1234136656,
      "path": "Canvas/NameSettings/Contenedor/SubContainer/Button_Save",
      "component": "Image",
      "file_id": 1234136660,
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
          -98,
          -399
        ],
        "sizeDelta": [
          367,
          126
        ],
        "pivot": [
          0.5,
          0.5
        ]
      },
      "button": {
        "component": 1234136659,
        "transition": 1,
        "targetGraphic": 1234136660
      },
      "label": {
        "go": 1846019981,
        "component": 1846019983,
        "text": "Save",
        "color": [
          0.1019608,
          0.054902,
          0.0627451,
          1
        ],
        "fontSize": 41,
        "fontStyle": 0
      }
    },
    {
      "piece": "ui_config_btn_back_01",
      "go": 2026725271,
      "path": "Canvas/AudioSettings/Contenedor/SubContainer/Button_Return",
      "component": "Image",
      "file_id": 2026725275,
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
          206,
          -394
        ],
        "sizeDelta": [
          178,
          108
        ],
        "pivot": [
          0.5,
          0.5
        ]
      },
      "button": {
        "component": 2026725274,
        "transition": 1,
        "targetGraphic": 2026725275
      }
    },
    {
      "piece": "ui_config_btn_back_01",
      "go": 1174561613,
      "path": "Canvas/LanguageSettings/Contenedor/SubContainer/Button_Return",
      "component": "Image",
      "file_id": 1174561617,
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
          206,
          -394
        ],
        "sizeDelta": [
          178,
          108
        ],
        "pivot": [
          0.5,
          0.5
        ]
      },
      "button": {
        "component": 1174561616,
        "transition": 1,
        "targetGraphic": 1174561617
      }
    },
    {
      "piece": "ui_config_btn_back_01",
      "go": 1864346199,
      "path": "Canvas/NameSettings/Contenedor/SubContainer/Button_Return",
      "component": "Image",
      "file_id": 1864346203,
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
          206,
          -394
        ],
        "sizeDelta": [
          178,
          108
        ],
        "pivot": [
          0.5,
          0.5
        ]
      },
      "button": {
        "component": 1864346202,
        "transition": 1,
        "targetGraphic": 1864346203
      }
    },
    {
      "piece": "ui_config_btn_choice_01",
      "go": 1820442318,
      "path": "Canvas/LanguageSettings/Contenedor/SubContainer/Button_Lang_En",
      "component": "Image",
      "file_id": 1820442322,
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
          250
        ],
        "sizeDelta": [
          520,
          84
        ],
        "pivot": [
          0.5,
          0.5
        ]
      },
      "button": {
        "component": 1820442321,
        "transition": 1,
        "targetGraphic": 1820442322
      },
      "label": {
        "go": 1958412358,
        "component": 1958412360,
        "text": "English",
        "color": [
          0.1019608,
          0.054902,
          0.0627451,
          1
        ],
        "fontSize": 32,
        "fontStyle": 0
      }
    },
    {
      "piece": "ui_config_btn_choice_01",
      "go": 2117098446,
      "path": "Canvas/LanguageSettings/Contenedor/SubContainer/Button_Lang_Fr",
      "component": "Image",
      "file_id": 2117098450,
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
          140
        ],
        "sizeDelta": [
          520,
          84
        ],
        "pivot": [
          0.5,
          0.5
        ]
      },
      "button": {
        "component": 2117098449,
        "transition": 1,
        "targetGraphic": 2117098450
      },
      "label": {
        "go": 1538509868,
        "component": 1538509870,
        "text": "Frances",
        "color": [
          0.1019608,
          0.054902,
          0.0627451,
          1
        ],
        "fontSize": 32,
        "fontStyle": 0
      }
    },
    {
      "piece": "ui_config_btn_choice_01",
      "go": 2064233250,
      "path": "Canvas/LanguageSettings/Contenedor/SubContainer/Button_Lang_It",
      "component": "Image",
      "file_id": 2064233254,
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
          30
        ],
        "sizeDelta": [
          520,
          84
        ],
        "pivot": [
          0.5,
          0.5
        ]
      },
      "button": {
        "component": 2064233253,
        "transition": 1,
        "targetGraphic": 2064233254
      },
      "label": {
        "go": 1176192082,
        "component": 1176192084,
        "text": "Italiano",
        "color": [
          0.1019608,
          0.054902,
          0.0627451,
          1
        ],
        "fontSize": 32,
        "fontStyle": 0
      }
    },
    {
      "piece": "ui_config_btn_choice_01",
      "go": 550532076,
      "path": "Canvas/LanguageSettings/Contenedor/SubContainer/Button_Lang_Es",
      "component": "Image",
      "file_id": 550532080,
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
          -80
        ],
        "sizeDelta": [
          520,
          84
        ],
        "pivot": [
          0.5,
          0.5
        ]
      },
      "button": {
        "component": 550532079,
        "transition": 1,
        "targetGraphic": 550532080
      },
      "label": {
        "go": 1446600203,
        "component": 1446600205,
        "text": "\"Espa\\xF1ol\"",
        "color": [
          0.1019608,
          0.054902,
          0.0627451,
          1
        ],
        "fontSize": 32,
        "fontStyle": 0
      }
    }
  ],
  "invariants": {
    "forbidden_guids_in_scene": [
      "a311ebcc7ed47c64fb2baccdbc869df1",
      "a4767d847842ca349948b4c7360200e7",
      "805f51fe538335546a6ad5412b3abb72",
      "77843b732f3277e4d8a195c9c8e74ef0",
      "41cd8dac9be7cd1428ea8d5782d8706e"
    ],
    "canvases": [
      {
        "go": 1765404667,
        "order": 0,
        "camera": 180168347,
        "plane": 100,
        "scaler": [
          900,
          1900,
          0
        ]
      }
    ],
    "tap_sfx_markers": [
      213342514,
      984918526,
      336654292,
      2005384089,
      1299254316,
      1234136658,
      1820442320,
      2117098448,
      2064233252,
      550532078
    ],
    "inactive_gos": [
      454307744,
      1664421656,
      581823169,
      1404499340,
      1416102043
    ],
    "preserve_docs": [
      94191541,
      94191542,
      103128438,
      103128439,
      103128440,
      103128441,
      103128442,
      103128443,
      103128444,
      144397352,
      144397353,
      144397354,
      144397355,
      182085641,
      182085642,
      182085643,
      182085644,
      184633017,
      184633018,
      184633019,
      184633020,
      193579648,
      193579649,
      193579650,
      193579651,
      193579652,
      193579653,
      206345209,
      206345210,
      206345211,
      206345212,
      206345213,
      206345214,
      206345215,
      213342509,
      213342510,
      213342511,
      213342512,
      213342513,
      213342514,
      336654287,
      336654288,
      336654289,
      336654290,
      336654291,
      336654292,
      454307744,
      454307745,
      454307746,
      454307747,
      479309526,
      479309527,
      479309528,
      479309529,
      550532076,
      550532077,
      550532078,
      550532079,
      550532080,
      550532081,
      581823169,
      581823170,
      581823171,
      581823172,
      585494303,
      585494304,
      585494305,
      772456103,
      772456104,
      772456105,
      772456106,
      841222886,
      841222887,
      841222888,
      841222889,
      841790889,
      841790890,
      841790891,
      841790892,
      841790893,
      868126061,
      868126062,
      868126063,
      868126064,
      873601622,
      873601623,
      873601624,
      873601625,
      984918521,
      984918522,
      984918523,
      984918524,
      984918525,
      984918526,
      1003244649,
      1003244650,
      1003244651,
      1003244652,
      1075823798,
      1075823799,
      1075823800,
      1075823801,
      1075823802,
      1075823803,
      1075823804,
      1120369554,
      1120369555,
      1120369556,
      1120369557,
      1120369558,
      1120369559,
      1120369560,
      1174561613,
      1174561614,
      1174561615,
      1174561616,
      1174561617,
      1174561618,
      1176192082,
      1176192083,
      1176192084,
      1176192085,
      1234136656,
      1234136657,
      1234136658,
      1234136659,
      1234136660,
      1234136661,
      1299254314,
      1299254315,
      1299254316,
      1299254317,
      1299254318,
      1299254319,
      1315504624,
      1315504625,
      1315504626,
      1315504627,
      1388347819,
      1388347820,
      1388347821,
      1388347822,
      1404499340,
      1404499341,
      1404499342,
      1404499343,
      1414379971,
      1414379972,
      1414379973,
      1414379975,
      1416102043,
      1416102044,
      1416102045,
      1416102046,
      1446600203,
      1446600204,
      1446600205,
      1446600206,
      1493277599,
      1493277600,
      1493277601,
      1493277602,
      1532619951,
      1532619952,
      1532619953,
      1532619954,
      1538509868,
      1538509869,
      1538509870,
      1538509871,
      1559522900,
      1559522901,
      1559522902,
      1559522903,
      1565565507,
      1565565508,
      1565565509,
      1565565510,
      1575804753,
      1575804754,
      1575804755,
      1575804756,
      1648868241,
      1648868242,
      1648868243,
      1648868244,
      1664421656,
      1664421657,
      1664421658,
      1664421659,
      1761589531,
      1761589532,
      1771753567,
      1771753568,
      1771753569,
      1771753570,
      1779950331,
      1779950332,
      1779950333,
      1779950334,
      1820442318,
      1820442319,
      1820442320,
      1820442321,
      1820442322,
      1820442323,
      1846019981,
      1846019982,
      1846019983,
      1846019984,
      1864346199,
      1864346200,
      1864346201,
      1864346202,
      1864346203,
      1864346204,
      1890699423,
      1890699424,
      1890699425,
      1890699426,
      1930145268,
      1930145269,
      1930145270,
      1930145271,
      1930145272,
      1958412358,
      1958412359,
      1958412360,
      1958412361,
      1961767838,
      1961767839,
      1961767840,
      2005384087,
      2005384088,
      2005384089,
      2005384090,
      2005384091,
      2005384092,
      2026725271,
      2026725272,
      2026725273,
      2026725274,
      2026725275,
      2026725276,
      2064233250,
      2064233251,
      2064233252,
      2064233253,
      2064233254,
      2064233255,
      2077523869,
      2077523870,
      2077523871,
      2077523872,
      2084000001,
      2084000002,
      2084000003,
      2084000004,
      2084000011,
      2084000012,
      2084000013,
      2084000014,
      2084000021,
      2084000022,
      2084000023,
      2084000024,
      2084000031,
      2084000032,
      2084000033,
      2084000034,
      2084000041,
      2084000042,
      2084000043,
      2084000044,
      2084000061,
      2084000062,
      2084000063,
      2084000064,
      2084000065,
      2084000071,
      2084000072,
      2084000073,
      2084000074,
      2084000075,
      2084000081,
      2084000082,
      2084000083,
      2084000084,
      2084000085,
      2084000091,
      2084000092,
      2084000093,
      2084000094,
      2084000095,
      2084000101,
      2084000102,
      2084000103,
      2084000104,
      2084000105,
      2117098446,
      2117098447,
      2117098448,
      2117098449,
      2117098450,
      2117098451,
      2119896433,
      2119896434,
      2119896435,
      2119896436,
      2145521996,
      2145521997,
      2145521998,
      2145521999,
      2145522000
    ],
    "expected_fields": {
      "1765404670": {
        "m_RenderMode": "1",
        "m_Camera": "{fileID: 180168347}",
        "m_PlaneDistance": "100",
        "m_SortingOrder": "0"
      },
      "1765404669": {
        "m_UiScaleMode": "1",
        "m_ReferenceResolution": "{x: 900, y: 1900}",
        "m_ScreenMatchMode": "0",
        "m_MatchWidthOrHeight": "0"
      },
      "1765404668": {
        "m_IgnoreReversedGraphics": "1",
        "m_BlockingObjects": "0"
      },
      "1120369555": {
        "m_AnchorMin": "{x: 0, y: 0}",
        "m_AnchorMax": "{x: 1, y: 1}",
        "m_AnchoredPosition": "{x: -1000, y: 0}",
        "m_SizeDelta": "{x: 0, y: 0}",
        "m_Pivot": "{x: 0.5, y: 0.5}"
      },
      "103128439": {
        "m_AnchoredPosition": "{x: -1000, y: 0}"
      },
      "206345210": {
        "m_AnchoredPosition": "{x: -1000, y: 0}"
      },
      "1075823799": {
        "m_AnchoredPosition": "{x: -1000, y: 0}"
      },
      "1120369558": {
        "panel": "{fileID: 1120369554}"
      },
      "103128442": {
        "panel": "{fileID: 103128438}"
      },
      "206345213": {
        "panel": "{fileID: 206345209}"
      },
      "1075823802": {
        "panel": "{fileID: 1075823798}"
      },
      "1120369560": {
        "audio": "{fileID: 103128444}",
        "language": "{fileID: 206345215}",
        "rename": "{fileID: 1075823804}"
      },
      "103128444": {
        "muteButton": "{fileID: 1299254317}",
        "unmuteButton": "{fileID: 2005384090}",
        "closeButton": "{fileID: 2026725274}",
        "volumeSlider": "{fileID: 585494305}"
      },
      "206345215": {
        "esButton": "{fileID: 550532079}",
        "enButton": "{fileID: 1820442321}",
        "itButton": "{fileID: 2064233253}",
        "frButton": "{fileID: 2117098449}",
        "closeButton": "{fileID: 1174561616}"
      },
      "1075823804": {
        "renameButton": "{fileID: 1234136659}",
        "closeButton": "{fileID: 1864346202}",
        "renameText": "{fileID: 1930145270}"
      },
      "841790890": {
        "m_AnchorMin": "{x: 0.5, y: 0.5}",
        "m_AnchorMax": "{x: 0.5, y: 0.5}",
        "m_AnchoredPosition": "{x: 0, y: -10}",
        "m_SizeDelta": "{x: 746, y: 1108}",
        "m_Pivot": "{x: 0.5, y: 0.5}"
      },
      "1414379972": {
        "m_AnchorMin": "{x: 0.5, y: 0.5}",
        "m_AnchorMax": "{x: 0.5, y: 0.5}",
        "m_AnchoredPosition": "{x: 0, y: -10}",
        "m_SizeDelta": "{x: 746, y: 1108}",
        "m_Pivot": "{x: 0.5, y: 0.5}"
      },
      "1493277600": {
        "m_AnchorMin": "{x: 0.5, y: 0.5}",
        "m_AnchorMax": "{x: 0.5, y: 0.5}",
        "m_AnchoredPosition": "{x: 0, y: -10}",
        "m_SizeDelta": "{x: 746, y: 1108}",
        "m_Pivot": "{x: 0.5, y: 0.5}"
      },
      "1388347820": {
        "m_AnchorMin": "{x: 0.5, y: 0.5}",
        "m_AnchorMax": "{x: 0.5, y: 0.5}",
        "m_AnchoredPosition": "{x: 0, y: -10}",
        "m_SizeDelta": "{x: 746, y: 1108}",
        "m_Pivot": "{x: 0.5, y: 0.5}"
      },
      "841790893": {
        "m_Enabled": "0"
      },
      "1414379973": {
        "m_Enabled": "0"
      },
      "1493277601": {
        "m_Enabled": "0"
      },
      "1388347821": {
        "m_Enabled": "0"
      },
      "873601623": {
        "m_AnchorMin": "{x: 0, y: 0}",
        "m_AnchorMax": "{x: 1, y: 1}",
        "m_AnchoredPosition": "{x: 0, y: 0}",
        "m_SizeDelta": "{x: 0, y: 0}",
        "m_Pivot": "{x: 0.5, y: 0.5}"
      },
      "873601624": {
        "m_Enabled": "0",
        "m_RaycastTarget": "0",
        "m_Sprite": "{fileID: 0}"
      },
      "1120369556": {
        "m_Enabled": "0",
        "m_RaycastTarget": "0",
        "m_Sprite": "{fileID: 0}"
      },
      "103128440": {
        "m_Enabled": "0",
        "m_RaycastTarget": "0",
        "m_Sprite": "{fileID: 0}"
      },
      "206345211": {
        "m_Enabled": "0",
        "m_RaycastTarget": "0",
        "m_Sprite": "{fileID: 0}"
      },
      "1075823800": {
        "m_Enabled": "0",
        "m_RaycastTarget": "0",
        "m_Sprite": "{fileID: 0}"
      },
      "2084000072": {
        "m_AnchorMin": "{x: 0, y: 0}",
        "m_AnchorMax": "{x: 1, y: 1}",
        "m_AnchoredPosition": "{x: 0, y: 0}",
        "m_SizeDelta": "{x: 0, y: 0}",
        "m_Pivot": "{x: 0.5, y: 0.5}"
      },
      "2084000074": {
        "m_Color": "{r: 1, g: 1, b: 1, a: 1}",
        "m_RaycastTarget": "1",
        "m_Type": "0",
        "m_PreserveAspect": "1"
      },
      "2084000075": {
        "m_AspectMode": "4",
        "m_AspectRatio": "0.5625"
      },
      "2084000082": {
        "m_AnchorMin": "{x: 0, y: 0}",
        "m_AnchorMax": "{x: 1, y: 1}",
        "m_AnchoredPosition": "{x: 0, y: 0}",
        "m_SizeDelta": "{x: 0, y: 0}",
        "m_Pivot": "{x: 0.5, y: 0.5}"
      },
      "2084000084": {
        "m_Color": "{r: 1, g: 1, b: 1, a: 1}",
        "m_RaycastTarget": "1",
        "m_Type": "0",
        "m_PreserveAspect": "1"
      },
      "2084000085": {
        "m_AspectMode": "4",
        "m_AspectRatio": "0.5625"
      },
      "2084000092": {
        "m_AnchorMin": "{x: 0, y: 0}",
        "m_AnchorMax": "{x: 1, y: 1}",
        "m_AnchoredPosition": "{x: 0, y: 0}",
        "m_SizeDelta": "{x: 0, y: 0}",
        "m_Pivot": "{x: 0.5, y: 0.5}"
      },
      "2084000094": {
        "m_Color": "{r: 1, g: 1, b: 1, a: 1}",
        "m_RaycastTarget": "1",
        "m_Type": "0",
        "m_PreserveAspect": "1"
      },
      "2084000095": {
        "m_AspectMode": "4",
        "m_AspectRatio": "0.5625"
      },
      "2084000102": {
        "m_AnchorMin": "{x: 0, y: 0}",
        "m_AnchorMax": "{x: 1, y: 1}",
        "m_AnchoredPosition": "{x: 0, y: 0}",
        "m_SizeDelta": "{x: 0, y: 0}",
        "m_Pivot": "{x: 0.5, y: 0.5}"
      },
      "2084000104": {
        "m_Color": "{r: 1, g: 1, b: 1, a: 1}",
        "m_RaycastTarget": "1",
        "m_Type": "0",
        "m_PreserveAspect": "1"
      },
      "2084000105": {
        "m_AspectMode": "4",
        "m_AspectRatio": "0.5625"
      },
      "454307744": {
        "m_IsActive": "0"
      },
      "1664421656": {
        "m_IsActive": "0"
      },
      "581823169": {
        "m_IsActive": "0"
      },
      "1404499340": {
        "m_IsActive": "0"
      },
      "1416102043": {
        "m_IsActive": "0"
      },
      "1404499342": {
        "m_Texture": "{fileID: 0}"
      },
      "1416102045": {
        "m_Sprite": "{fileID: 0}"
      },
      "213342511": {
        "m_Transition": "1",
        "m_TargetGraphic": "{fileID: 213342512}",
        "m_PressedSprite": "{fileID: 0}",
        "m_DisabledSprite": "{fileID: 0}",
        "m_Interactable": "1"
      },
      "336654289": {
        "m_Transition": "1",
        "m_TargetGraphic": "{fileID: 336654290}",
        "m_PressedSprite": "{fileID: 0}",
        "m_DisabledSprite": "{fileID: 0}",
        "m_Interactable": "1"
      },
      "2084000065": {
        "m_Transition": "1",
        "m_TargetGraphic": "{fileID: 2084000064}",
        "m_Interactable": "1"
      },
      "585494304": {
        "m_AnchorMin": "{x: 0.5, y: 0.5}",
        "m_AnchorMax": "{x: 0.5, y: 0.5}",
        "m_AnchoredPosition": "{x: 0, y: -70}",
        "m_SizeDelta": "{x: 584, y: 80}"
      },
      "1315504625": {
        "m_AnchorMin": "{x: 0.5, y: 0.5}",
        "m_AnchorMax": "{x: 0.5, y: 0.5}",
        "m_AnchoredPosition": "{x: 0, y: 0}",
        "m_SizeDelta": "{x: 584, y: 48}"
      },
      "1761589532": {
        "m_AnchorMin": "{x: 0, y: 0.5}",
        "m_AnchorMax": "{x: 1, y: 0.5}",
        "m_AnchoredPosition": "{x: 0, y: 0}",
        "m_SizeDelta": "{x: -28, y: 20}"
      },
      "2077523870": {
        "m_AnchorMin": "{x: 0, y: 0}",
        "m_AnchorMax": "{x: 0.65, y: 1}",
        "m_SizeDelta": "{x: 0, y: 0}"
      },
      "2077523871": {
        "m_Sprite": "{fileID: 0}",
        "m_Color": "{r: 0.07, g: 0.66, b: 0.64, a: 1}",
        "m_RaycastTarget": "0"
      },
      "94191542": {
        "m_AnchoredPosition": "{x: 0, y: 0}",
        "m_SizeDelta": "{x: 0, y: 0}"
      },
      "2119896434": {
        "m_AnchorMin": "{x: 0.65, y: 0}",
        "m_AnchorMax": "{x: 0.65, y: 1}",
        "m_SizeDelta": "{x: 60, y: 60}",
        "m_AnchoredPosition": "{x: 0, y: 0}"
      },
      "585494305": {
        "m_Value": "0.65"
      },
      "1648868243": {
        "m_text": "Music",
        "m_fontSize": "34",
        "m_fontSizeBase": "34",
        "m_fontStyle": "0",
        "m_HorizontalAlignment": "2",
        "m_VerticalAlignment": "512",
        "m_RaycastTarget": "0",
        "m_fontColor": "{r: 0.8862745, g: 0.8156863, b: 0.8156863, a: 1}",
        "m_fontAsset": "{fileID: 11400000, guid: e8d387e46e6028b44be7d3f70cf99724, type: 2}",
        "m_sharedMaterial": "{fileID: 2606188074476775290, guid: e8d387e46e6028b44be7d3f70cf99724, type: 2}"
      },
      "1003244651": {
        "m_text": "Volumen of music",
        "m_fontSize": "33",
        "m_fontSizeBase": "33",
        "m_fontStyle": "0",
        "m_HorizontalAlignment": "2",
        "m_VerticalAlignment": "512",
        "m_RaycastTarget": "0",
        "m_fontColor": "{r: 0.8862745, g: 0.8156863, b: 0.8156863, a: 1}",
        "m_fontAsset": "{fileID: 11400000, guid: e8d387e46e6028b44be7d3f70cf99724, type: 2}",
        "m_sharedMaterial": "{fileID: 2606188074476775290, guid: e8d387e46e6028b44be7d3f70cf99724, type: 2}"
      },
      "1565565509": {
        "m_text": "Rename",
        "m_fontSize": "32",
        "m_fontSizeBase": "32",
        "m_fontStyle": "0",
        "m_HorizontalAlignment": "2",
        "m_VerticalAlignment": "512",
        "m_RaycastTarget": "0",
        "m_fontColor": "{r: 0.8862745, g: 0.8156863, b: 0.8156863, a: 1}",
        "m_fontAsset": "{fileID: 11400000, guid: e8d387e46e6028b44be7d3f70cf99724, type: 2}",
        "m_sharedMaterial": "{fileID: 2606188074476775290, guid: e8d387e46e6028b44be7d3f70cf99724, type: 2}"
      },
      "2145521999": {
        "m_text": "Enter text...",
        "m_fontSize": "26",
        "m_fontSizeBase": "26",
        "m_fontStyle": "0",
        "m_HorizontalAlignment": "1",
        "m_VerticalAlignment": "512",
        "m_RaycastTarget": "0",
        "m_fontColor": "{r: 0.8862745, g: 0.8156863, b: 0.8156863, a: 0.5}",
        "m_fontAsset": "{fileID: 11400000, guid: e8d387e46e6028b44be7d3f70cf99724, type: 2}",
        "m_sharedMaterial": "{fileID: 2606188074476775290, guid: e8d387e46e6028b44be7d3f70cf99724, type: 2}"
      },
      "1559522902": {
        "m_fontSize": "26",
        "m_fontSizeBase": "26",
        "m_fontStyle": "0",
        "m_HorizontalAlignment": "1",
        "m_VerticalAlignment": "512",
        "m_RaycastTarget": "0",
        "m_fontColor": "{r: 0.8862745, g: 0.8156863, b: 0.8156863, a: 1}",
        "m_fontAsset": "{fileID: 11400000, guid: e8d387e46e6028b44be7d3f70cf99724, type: 2}",
        "m_sharedMaterial": "{fileID: 2606188074476775290, guid: e8d387e46e6028b44be7d3f70cf99724, type: 2}"
      },
      "868126062": {
        "m_AnchoredPosition": "{x: -218, y: 0}",
        "m_SizeDelta": "{x: 144, y: 44}",
        "m_AnchorMin": "{x: 0.5, y: 0.5}",
        "m_AnchorMax": "{x: 0.5, y: 0.5}"
      },
      "841222887": {
        "m_AnchoredPosition": "{x: -218, y: 0}",
        "m_SizeDelta": "{x: 144, y: 44}",
        "m_AnchorMin": "{x: 0.5, y: 0.5}",
        "m_AnchorMax": "{x: 0.5, y: 0.5}"
      },
      "1532619952": {
        "m_AnchoredPosition": "{x: -168, y: 0}",
        "m_SizeDelta": "{x: 166, y: 44}",
        "m_AnchorMin": "{x: 0.5, y: 0.5}",
        "m_AnchorMax": "{x: 0.5, y: 0.5}"
      },
      "1890699424": {
        "m_AnchoredPosition": "{x: -52, y: 0}",
        "m_SizeDelta": "{x: 76, y: 48}",
        "m_AnchorMin": "{x: 0.5, y: 0.5}",
        "m_AnchorMax": "{x: 0.5, y: 0.5}"
      },
      "1771753568": {
        "m_AnchoredPosition": "{x: 52, y: 0}",
        "m_SizeDelta": "{x: 76, y: 48}",
        "m_AnchorMin": "{x: 0.5, y: 0.5}",
        "m_AnchorMax": "{x: 0.5, y: 0.5}"
      },
      "1575804754": {
        "m_AnchoredPosition": "{x: 5, y: 426}",
        "m_SizeDelta": "{x: 464, y: 128}",
        "m_AnchorMin": "{x: 0.5, y: 0.5}",
        "m_AnchorMax": "{x: 0.5, y: 0.5}"
      },
      "1779950332": {
        "m_AnchoredPosition": "{x: 5, y: 426}",
        "m_SizeDelta": "{x: 464, y: 128}",
        "m_AnchorMin": "{x: 0.5, y: 0.5}",
        "m_AnchorMax": "{x: 0.5, y: 0.5}"
      },
      "772456104": {
        "m_AnchoredPosition": "{x: 5, y: 426}",
        "m_SizeDelta": "{x: 464, y: 128}",
        "m_AnchorMin": "{x: 0.5, y: 0.5}",
        "m_AnchorMax": "{x: 0.5, y: 0.5}"
      },
      "1648868242": {
        "m_AnchoredPosition": "{x: 0, y: 290}",
        "m_SizeDelta": "{x: 500, y: 46}",
        "m_AnchorMin": "{x: 0.5, y: 0.5}",
        "m_AnchorMax": "{x: 0.5, y: 0.5}"
      },
      "1003244650": {
        "m_AnchoredPosition": "{x: 0, y: 44}",
        "m_SizeDelta": "{x: 500, y: 46}",
        "m_AnchorMin": "{x: 0.5, y: 0.5}",
        "m_AnchorMax": "{x: 0.5, y: 0.5}"
      },
      "1565565508": {
        "m_AnchoredPosition": "{x: 0, y: 170}",
        "m_SizeDelta": "{x: 500, y: 46}",
        "m_AnchorMin": "{x: 0.5, y: 0.5}",
        "m_AnchorMax": "{x: 0.5, y: 0.5}"
      },
      "1961767839": {
        "m_AnchoredPosition": "{x: 0, y: 0}",
        "m_SizeDelta": "{x: -56, y: -22}"
      },
      "2084000014": {
        "m_fontAsset": "{fileID: 11400000, guid: e8d387e46e6028b44be7d3f70cf99724, type: 2}",
        "m_sharedMaterial": "{fileID: 2606188074476775290, guid: e8d387e46e6028b44be7d3f70cf99724, type: 2}"
      },
      "1575804755": {
        "m_fontAsset": "{fileID: 11400000, guid: e8d387e46e6028b44be7d3f70cf99724, type: 2}",
        "m_sharedMaterial": "{fileID: 2606188074476775290, guid: e8d387e46e6028b44be7d3f70cf99724, type: 2}"
      },
      "1779950333": {
        "m_fontAsset": "{fileID: 11400000, guid: e8d387e46e6028b44be7d3f70cf99724, type: 2}",
        "m_sharedMaterial": "{fileID: 2606188074476775290, guid: e8d387e46e6028b44be7d3f70cf99724, type: 2}"
      },
      "772456105": {
        "m_fontAsset": "{fileID: 11400000, guid: e8d387e46e6028b44be7d3f70cf99724, type: 2}",
        "m_sharedMaterial": "{fileID: 2606188074476775290, guid: e8d387e46e6028b44be7d3f70cf99724, type: 2}"
      },
      "868126063": {
        "m_fontAsset": "{fileID: 11400000, guid: e8d387e46e6028b44be7d3f70cf99724, type: 2}",
        "m_sharedMaterial": "{fileID: 2606188074476775290, guid: e8d387e46e6028b44be7d3f70cf99724, type: 2}"
      },
      "841222888": {
        "m_fontAsset": "{fileID: 11400000, guid: e8d387e46e6028b44be7d3f70cf99724, type: 2}",
        "m_sharedMaterial": "{fileID: 2606188074476775290, guid: e8d387e46e6028b44be7d3f70cf99724, type: 2}"
      },
      "1532619953": {
        "m_fontAsset": "{fileID: 11400000, guid: e8d387e46e6028b44be7d3f70cf99724, type: 2}",
        "m_sharedMaterial": "{fileID: 2606188074476775290, guid: e8d387e46e6028b44be7d3f70cf99724, type: 2}"
      },
      "479309528": {
        "m_fontAsset": "{fileID: 11400000, guid: e8d387e46e6028b44be7d3f70cf99724, type: 2}",
        "m_sharedMaterial": "{fileID: 2606188074476775290, guid: e8d387e46e6028b44be7d3f70cf99724, type: 2}"
      },
      "1890699425": {
        "m_fontAsset": "{fileID: 11400000, guid: e8d387e46e6028b44be7d3f70cf99724, type: 2}",
        "m_sharedMaterial": "{fileID: 2606188074476775290, guid: e8d387e46e6028b44be7d3f70cf99724, type: 2}"
      },
      "1771753569": {
        "m_fontAsset": "{fileID: 11400000, guid: e8d387e46e6028b44be7d3f70cf99724, type: 2}",
        "m_sharedMaterial": "{fileID: 2606188074476775290, guid: e8d387e46e6028b44be7d3f70cf99724, type: 2}"
      },
      "1846019983": {
        "m_fontAsset": "{fileID: 11400000, guid: e8d387e46e6028b44be7d3f70cf99724, type: 2}",
        "m_sharedMaterial": "{fileID: 2606188074476775290, guid: e8d387e46e6028b44be7d3f70cf99724, type: 2}"
      },
      "1958412360": {
        "m_fontAsset": "{fileID: 11400000, guid: e8d387e46e6028b44be7d3f70cf99724, type: 2}",
        "m_sharedMaterial": "{fileID: 2606188074476775290, guid: e8d387e46e6028b44be7d3f70cf99724, type: 2}"
      },
      "1538509870": {
        "m_fontAsset": "{fileID: 11400000, guid: e8d387e46e6028b44be7d3f70cf99724, type: 2}",
        "m_sharedMaterial": "{fileID: 2606188074476775290, guid: e8d387e46e6028b44be7d3f70cf99724, type: 2}"
      },
      "1176192084": {
        "m_fontAsset": "{fileID: 11400000, guid: e8d387e46e6028b44be7d3f70cf99724, type: 2}",
        "m_sharedMaterial": "{fileID: 2606188074476775290, guid: e8d387e46e6028b44be7d3f70cf99724, type: 2}"
      },
      "1446600205": {
        "m_fontAsset": "{fileID: 11400000, guid: e8d387e46e6028b44be7d3f70cf99724, type: 2}",
        "m_sharedMaterial": "{fileID: 2606188074476775290, guid: e8d387e46e6028b44be7d3f70cf99724, type: 2}"
      }
    }
  },
  "capture": {
    "fresh_dir": "Temp/screen-captures/configuracion",
    "baseline_dir": "Docs/art/verify/configuracion/capture",
    "sizes": [
      "900x1900",
      "900x1600",
      "900x1950"
    ],
    "diff": {
      "pixel_tolerance": 16,
      "bad_ratio_max": 0.005,
      "mean_abs_max": 2.0
    },
    "states": [
      {
        "id": "configuracion",
        "show": [
          1765404667
        ],
        "hide": [],
        "place": [
          {
            "go": 1120369554,
            "rect_file_id": 1120369555,
            "anchoredPosition": [
              0,
              0
            ]
          }
        ]
      },
      {
        "id": "configuracion_audio",
        "show": [
          1765404667
        ],
        "hide": [],
        "place": [
          {
            "go": 1120369554,
            "rect_file_id": 1120369555,
            "anchoredPosition": [
              -1000,
              0
            ]
          },
          {
            "go": 103128438,
            "rect_file_id": 103128439,
            "anchoredPosition": [
              0,
              0
            ]
          },
          {
            "go": 2005384087,
            "rect_file_id": 2005384088,
            "anchoredPosition": [
              -120,
              190
            ]
          },
          {
            "go": 1299254314,
            "rect_file_id": 1299254315,
            "anchoredPosition": [
              120,
              190
            ]
          }
        ]
      },
      {
        "id": "configuracion_language",
        "show": [
          1765404667
        ],
        "hide": [],
        "place": [
          {
            "go": 103128438,
            "rect_file_id": 103128439,
            "anchoredPosition": [
              -1000,
              0
            ]
          },
          {
            "go": 206345209,
            "rect_file_id": 206345210,
            "anchoredPosition": [
              0,
              0
            ]
          }
        ]
      },
      {
        "id": "configuracion_name",
        "show": [
          1765404667
        ],
        "hide": [],
        "place": [
          {
            "go": 206345209,
            "rect_file_id": 206345210,
            "anchoredPosition": [
              -1000,
              0
            ]
          },
          {
            "go": 1075823798,
            "rect_file_id": 1075823799,
            "anchoredPosition": [
              0,
              0
            ]
          }
        ]
      }
    ],
    "probes": [
      {
        "state": "configuracion",
        "rect": [
          0,
          650,
          30,
          14
        ],
        "rgb": [
          [
            34,
            58
          ],
          [
            2,
            26
          ],
          [
            25,
            49
          ]
        ],
        "min_fraction": 0.9,
        "why": "backdrop plum oscuro arriba (bg1) con fitter 0.5625; medido en bg1 a 900x1900/1600/1950 min/max +-12"
      },
      {
        "state": "configuracion",
        "rect": [
          -380,
          600,
          24,
          16
        ],
        "rgb": [
          [
            130,
            255
          ],
          [
            0,
            35
          ],
          [
            80,
            150
          ]
        ],
        "min_fraction": 0.9,
        "why": "backdrop magenta arriba-izq (bg1) con fitter 0.5625; P3: en 900x1600 el crop toca el borde del swirl magenta oscuro (147,1,93), rango ampliado a R130-255 G0-35 B80-150 (mediana 255,2,127)"
      },
      {
        "state": "configuracion",
        "rect": [
          30,
          500,
          36,
          12
        ],
        "rgb": [
          [
            65,
            89
          ],
          [
            40,
            64
          ],
          [
            65,
            89
          ]
        ],
        "min_fraction": 0.9,
        "why": "card cuerpo plum arriba (mediana raster 77,52,77 +-12)"
      },
      {
        "state": "configuracion",
        "rect": [
          -288,
          496,
          20,
          16
        ],
        "rgb": [
          [
            214,
            246
          ],
          [
            6,
            36
          ],
          [
            70,
            102
          ]
        ],
        "min_fraction": 0.9,
        "why": "card liquido magenta TL; P3: rect movido de [-330,486] a [-288,496] (local 85..105 x 40..56) para esquivar la elipse de brillo #F0507C en local (52,64) que daba 0.731; mediana 230,19,84"
      },
      {
        "state": "configuracion",
        "rect": [
          330,
          -480,
          20,
          16
        ],
        "rgb": [
          [
            222,
            246
          ],
          [
            99,
            123
          ],
          [
            7,
            31
          ]
        ],
        "min_fraction": 0.9,
        "why": "card liquido naranja BR (mediana 234,111,19 +-12)"
      },
      {
        "state": "configuracion",
        "rect": [
          -154,
          388,
          24,
          10
        ],
        "rgb": [
          [
            222,
            246
          ],
          [
            98,
            122
          ],
          [
            7,
            31
          ]
        ],
        "min_fraction": 0.9,
        "why": "placa titulo naranja del hub (mediana 234,110,19 +-12)"
      },
      {
        "state": "configuracion",
        "rect": [
          122,
          436,
          22,
          10
        ],
        "rgb": [
          [
            214,
            238
          ],
          [
            200,
            224
          ],
          [
            190,
            214
          ]
        ],
        "min_fraction": 0.9,
        "why": "placa titulo marmol bone (mediana 226,212,202 +-12)"
      },
      {
        "state": "configuracion",
        "rect": [
          323,
          496,
          14,
          14
        ],
        "rgb": [
          [
            207,
            231
          ],
          [
            191,
            215
          ],
          [
            184,
            208
          ]
        ],
        "min_fraction": 0.9,
        "why": "X bone del close badge (mediana 219,203,196 +-12)"
      },
      {
        "state": "configuracion",
        "rect": [
          -21,
          252,
          28,
          12
        ],
        "rgb": [
          [
            4,
            28
          ],
          [
            164,
            188
          ],
          [
            172,
            196
          ]
        ],
        "min_fraction": 0.9,
        "why": "riel teal de la fila Audio (mediana 16,176,184 +-12)"
      },
      {
        "state": "configuracion",
        "rect": [
          261,
          252,
          22,
          12
        ],
        "rgb": [
          [
            24,
            48
          ],
          [
            15,
            39
          ],
          [
            36,
            60
          ]
        ],
        "min_fraction": 0.9,
        "why": "dark track de la fila Audio (mediana 36,27,48 +-12)"
      },
      {
        "state": "configuracion",
        "rect": [
          164,
          145,
          28,
          12
        ],
        "rgb": [
          [
            220,
            255
          ],
          [
            105,
            145
          ],
          [
            15,
            60
          ]
        ],
        "min_fraction": 0.9,
        "why": "riel naranja de la fila Language; P3: el degradado del riel varia B 27..39 (mediana 236,124,33), rango ampliado a R220-255 G105-145 B15-60"
      },
      {
        "state": "configuracion",
        "rect": [
          60,
          17,
          26,
          12
        ],
        "rgb": [
          [
            56,
            80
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
        "why": "field plum de la fila Rename (mediana 68,44,68 +-12)"
      },
      {
        "state": "configuracion",
        "rect": [
          -236,
          17,
          16,
          12
        ],
        "rgb": [
          [
            206,
            230
          ],
          [
            192,
            216
          ],
          [
            184,
            208
          ]
        ],
        "min_fraction": 0.9,
        "why": "pill bone de la fila Rename (mediana 218,204,196 +-12)"
      },
      {
        "state": "configuracion",
        "rect": [
          235,
          13,
          10,
          8
        ],
        "rgb": [
          [
            6,
            30
          ],
          [
            157,
            181
          ],
          [
            152,
            176
          ]
        ],
        "min_fraction": 0.9,
        "why": "chevron teal de la fila Rename (mediana 18,169,164 +-12)"
      },
      {
        "state": "configuracion",
        "rect": [
          -216,
          -402,
          24,
          10
        ],
        "rgb": [
          [
            232,
            255
          ],
          [
            118,
            142
          ],
          [
            30,
            54
          ]
        ],
        "min_fraction": 0.9,
        "why": "pill naranja Return del hub (mediana 244,130,42 +-12)"
      },
      {
        "state": "configuracion_audio",
        "rect": [
          -120,
          180,
          20,
          12
        ],
        "rgb": [
          [
            4,
            28
          ],
          [
            165,
            189
          ],
          [
            173,
            197
          ]
        ],
        "min_fraction": 0.9,
        "why": "toggle ON track teal; P3: rect movido de [-173,180] a [-120,180] (local 86..106 x 43..55) porque el label TMP Yes (RT -52,0) tapaba el rect original (0.435); mediana 15,176,184"
      },
      {
        "state": "configuracion_audio",
        "rect": [
          -70,
          180,
          12,
          12
        ],
        "rgb": [
          [
            96,
            120
          ],
          [
            187,
            211
          ],
          [
            188,
            212
          ]
        ],
        "min_fraction": 0.9,
        "why": "toggle ON knob light teal (mediana 108,199,200 +-12)"
      },
      {
        "state": "configuracion_audio",
        "rect": [
          124,
          180,
          20,
          12
        ],
        "rgb": [
          [
            76,
            100
          ],
          [
            45,
            69
          ],
          [
            72,
            96
          ]
        ],
        "min_fraction": 0.9,
        "why": "toggle OFF track plum; P3: rect movido de [164,180] a [124,180] (local 90..110 x 43..55) porque el label TMP No (RT 52,0) tapaba el rect original (0.385); mediana 85,56,82"
      },
      {
        "state": "configuracion_audio",
        "rect": [
          68,
          180,
          12,
          12
        ],
        "rgb": [
          [
            206,
            230
          ],
          [
            189,
            213
          ],
          [
            181,
            205
          ]
        ],
        "min_fraction": 0.9,
        "why": "toggle OFF knob bone (mediana 218,201,193 +-12)"
      },
      {
        "state": "configuracion_audio",
        "rect": [
          190,
          -80,
          30,
          10
        ],
        "rgb": [
          [
            24,
            48
          ],
          [
            15,
            39
          ],
          [
            36,
            60
          ]
        ],
        "min_fraction": 0.9,
        "why": "canal oscuro del slider a la derecha del fill (mediana 36,27,48 +-12)"
      },
      {
        "state": "configuracion_audio",
        "rect": [
          -150,
          -80,
          28,
          10
        ],
        "rgb": [
          [
            5,
            52
          ],
          [
            140,
            196
          ],
          [
            135,
            190
          ]
        ],
        "min_fraction": 0.9,
        "why": "fill solido teal del slider (Image 2077523871 m_Color 0.07/0.66/0.64)"
      },
      {
        "state": "configuracion_audio",
        "rect": [
          88,
          -80,
          12,
          12
        ],
        "rgb": [
          [
            96,
            120
          ],
          [
            187,
            211
          ],
          [
            188,
            212
          ]
        ],
        "min_fraction": 0.9,
        "why": "knob light teal del slider (Handle 0.65; mediana 108,199,200 +-12)"
      },
      {
        "state": "configuracion_language",
        "rect": [
          -205,
          239,
          22,
          12
        ],
        "rgb": [
          [
            211,
            235
          ],
          [
            195,
            219
          ],
          [
            188,
            212
          ]
        ],
        "min_fraction": 0.9,
        "why": "pill bone de la opcion English (mediana 223,207,200 +-12)"
      },
      {
        "state": "configuracion_language",
        "rect": [
          -205,
          -91,
          22,
          12
        ],
        "rgb": [
          [
            211,
            235
          ],
          [
            195,
            219
          ],
          [
            188,
            212
          ]
        ],
        "min_fraction": 0.9,
        "why": "pill bone de la opcion Espanol (mediana 223,207,200 +-12)"
      },
      {
        "state": "configuracion_name",
        "rect": [
          0,
          30,
          30,
          12
        ],
        "rgb": [
          [
            29,
            53
          ],
          [
            16,
            40
          ],
          [
            43,
            67
          ]
        ],
        "min_fraction": 0.9,
        "why": "capsula interior oscuro de Name (mediana 41,28,55 +-12)"
      },
      {
        "state": "configuracion_name",
        "rect": [
          -210,
          74,
          26,
          6
        ],
        "rgb": [
          [
            18,
            42
          ],
          [
            2,
            26
          ],
          [
            13,
            37
          ]
        ],
        "min_fraction": 0.9,
        "why": "borde ink superior de la capsula (mediana 30,14,25 +-12)"
      },
      {
        "state": "configuracion_name",
        "rect": [
          -216,
          -402,
          24,
          10
        ],
        "rgb": [
          [
            232,
            255
          ],
          [
            118,
            142
          ],
          [
            30,
            54
          ]
        ],
        "min_fraction": 0.9,
        "why": "pill naranja Save (mediana 244,130,42 +-12)"
      },
      {
        "state": "configuracion_name",
        "rect": [
          166,
          -404,
          18,
          12
        ],
        "rgb": [
          [
            208,
            232
          ],
          [
            191,
            215
          ],
          [
            183,
            207
          ]
        ],
        "min_fraction": 0.9,
        "why": "bone blob Return de Name (mediana 220,203,195 +-12)"
      }
    ]
  }
}
```
