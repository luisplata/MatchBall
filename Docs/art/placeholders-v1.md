# Placeholders v1 — mapa pieza → slot

Una fila por pieza del cohorte NEW (§9 de `manifest-refresh-visual-v1.md`), 36 en total:
**0 `cableado` + 33 `sin_slot` + 3 `bloqueado`**, más **1 fila `REPLACE` con slot vivo**
(`ball_state_frozen_01.png`, cableada), 37 filas en el bloque. Es la **única** fuente del
cableado: una pieza que no está acá no se cablea, y todo `nodo` tiene que resolver en su `asset`.

La fila `REPLACE` no cuenta en los tres buckets del cohorte NEW: se imprime aparte
(`REPLACE 1 cableado: ball_state_frozen_01.png`, CTR-4) porque su PNG no lo genera el
placeholder sino que sale de `Assets/Sprites/iceBall.png`, y su procedencia la congela
`provenance-v1.csv`, no el ledger NEW. Está en el mapa porque tiene un slot vivo que nadie más
declara: sin esta fila, "tiene slot" sería una afirmación sin medición.

El bloque ```csv de abajo es el que lee `tools/art/check_placeholder_wiring.py`: la prosa de
este archivo existe para personas y no se parsea.

## Columnas

| Columna | Significado |
|---|---|
| `pieza` | nombre verbatim del PNG, igual que el ledger |
| `slot_tipo` | `image` · `image+alfa_host` · `image+tinte_design` · `serialized_sprite_field` · `selectable_state` |
| `asset` | prefab/escena/PNG que contiene el slot (`-` si la pieza no se cablea) |
| `nodo` | path del GameObject dentro del asset (`-` si no hay nodo propio) |
| `componente` | componente dueño del campo (`Image`, `Button`, `TutorialStepDots`, `MonoBehaviour`) |
| `campo` | clave que se toca, exactamente como la serializa Unity (`freezeSprite` entra por acá: es un `Sprite` serializado en un `MonoBehaviour`, no en un `Image`) |
| `estado` | `cableado` · `sin_slot` · `bloqueado` (una fila bloqueada puede nombrar su nodo: existe y hoy esta vacio, `m_Sprite: {fileID: 0}`, pero no se cablea) |
| `tint_original` | `m_Color` vivo **antes** de normalizar, `r/g/b/a`; `-` si no se toca el tinte |
| `transition_original` | `m_Transition` vivo antes de la excepción; `-` si no se toca |
| `captura` | PNG de `Docs/art/captures/placeholders-v1/`; el mismo nombre de la pieza |

## Excepciones declaradas, por fila (nunca por asset)

- `selectable_state` **es** la excepción `spriteswap` (APW-4b): permite `m_Transition 1→2` y
  `m_SpriteState.m_PressedSprite` / `m_DisabledSprite`. `m_ColorBlock` no se toca y queda como
  vía de reversión. Costo declarado: esos Selectables pierden **todo** el feedback de tinte —
  con `m_Transition: 2` el `m_ColorBlock` no se aplica, así que el press y el hover dejan de
  tintarse, y ninguno de los 7 tiene `m_HighlightedSprite`: el estado `Highlighted` queda
  idéntico al normal. Lo que el gate no admite es un press **mudo**: toda fila
  `selectable_state` tiene que llevar un `m_PressedSprite` no vacío.
- `image+alfa_host`: el host tiene alfa < 1 por diseño (`SkipButton` 0.9, `ContinueButton` 0.95,
  `RetryButton` 0.95, `DangerStrip` 0.12). Se cablea el sprite y **no** se toca el alfa; el RGB
  sí se normaliza a `(1,1,1)` cuando la luminancia WCAG del `m_Color` original baja de 0.25
  (APW-3), y el valor previo queda en `tint_original`.
- `image+tinte_design`: queda **sin filas vivas** — las dos piezas `flat4` (`ui_tutorial_dim_01`
  retirada tras instrucciones y `game_board_zone_veil_01` retirada tras matchintro) pasan a
  `sin_slot`. Cuando estaban cableadas, su `m_Color` oscuro **era** el efecto (`Dim` = velo
  negro, `zone_veil` = velo del countdown) y no se normalizaba el tinte (normalizarlo
  convertiría un velo negro en un flash blanco): era la desviación declarada de APW-3. Ya no
  hay ninguna fila viva con este `slot_tipo`.

## Las dos variantes del sprite maestro: retiradas (declarado)

`ui_common_btn_primary_pressed_01` y `ui_common_btn_primary_disabled_01` son las variantes de
estado del boton maestro `Button_UI` (124x25, border 7/6/5/7 - el mismo contrato que su REPLACE
`ui_common_btn_primary_normal_01`). Quedan `sin_slot`: sus unicos consumidores eran
`Button_Audio` (`m_PressedSprite`) y `Button_Name` (`m_PressedSprite`/`m_DisabledSprite`) de
`Canvas/Configuration/Contenedor/SubContainer` en `MainMenu.unity`, y el screen-kit
(configuracion) reestilo el modal y paso ambos botones a ColorTint (`m_Transition: 1`) con
`m_PressedSprite`/`m_DisabledSprite` vacios. Los PNG fisicos y sus capturas historicas en
`Docs/art/captures/placeholders-v1/` quedan; las 2 filas salen de
`Docs/art/evidence/captures-v1.md` (18 -> 16 capturas).

## Tutorial retirado tras instrucciones (declarado)

`TutorialOverlay.prefab` se restilo con el Screen Kit v1.3 (`instrucciones`, target `.prefab`):
las 15 piezas v1 que estaban `cableado` en `TutorialOverlay/Dim`, `Panel/Bubble`, `CalloutLeft/Hand`,
`CalloutRight/Hand`, `Panel/Dots`, `SkipButton`, `ContinueButton`, `RetryButton`, `RetryPanel` y
`Panel/DangerStrip` pasan a `sin_slot` (su `m_Sprite`/campos `TutorialStepDots` y los dos
`m_SpriteState.m_PressedSprite` fueron reemplazados por los GUIDs `ui_instrucciones_*_01`; los 3
botones pasaron a ColorTint `m_Transition: 1` con `m_PressedSprite` vacio). Los PNG v1, sus `.meta`
y las 15 capturas historicas en `Docs/art/captures/placeholders-v1/` quedan; las 15 filas salen de
`Docs/art/evidence/captures-v1.md` (16 -> 1 captura: `game_board_zone_veil_01.png`, retirada
despues con matchintro, ver abajo). Las filas
`bloqueado` (tail, caption pill, spotlight fill) y las `sin_slot` previas quedan igual.

Tras instrucciones quedan **2** `Selectable` con `m_Transition: 2` en el proyecto:
`MainMenu` `RulesBtn`/`PowerUpBtn`; ninguno esta en este mapa. Los consumidores restantes de
`Button_UI` y de los botones del tutorial siguen en ColorTint.

## Piezas que §9 promete y la topología no sostiene

`ui_tutorial_hand_tap_01..03` son tres poses de **un** nodo (`TutorialOverlay/CalloutLeft/Hand`
y `.../CalloutRight/Hand` ya son `hand_point_left/right`) y `ui_tutorial_icon_star_01` no tiene
nodo badge: las cuatro van `sin_slot`. Crear el nodo es diseño de UI, no cableado (APW-1).

`game_board_zone_veil_01` se cableaba en `TimeLineToStart/Canva/Canvas/Image/Image` de
`Game.unity`, el Image del **countdown**: medido, `m_SizeDelta` **286.2×144.69**, anclas
`0.5/0.5` y `m_Color` negro a `0.29803923`. **No** era de pantalla completa — el Image de
pantalla completa es su padre (`TimeLineToStart/Canva/Canvas/Image`, anclas `0/1`, `m_Color`
blanco, sprite real) — asi que oscurecia una franja centrada de 286×145 dentro del countdown,
no el tablero. Era un cable real a un nodo declarado, capturado y reversible con una celda, pero
la intencion ("velo de zona del tablero") nunca estuvo confirmada por el dueño de la UI. Queda
**retirado tras matchintro** (ver seccion siguiente): el nodo paso a la placa de conteo
`ui_matchintro_count_plate_01.png`.

## Velo legacy del countdown retirado tras matchintro (declarado)

El Screen Kit v1.4 (`matchintro`) restilo el overlay `TimeLineToStart/Canva/Canvas/Image` de
`Game.unity`: el Image `1444004738` de la caja `1444004736` (que llevaba el placeholder
`game_board_zone_veil_01.png` con tinte negro `0/0/0/0.29803923`) ahora usa el sprite aprobado
`ui_matchintro_count_plate_01.png` (`guid 194f3de0...`, `m_Color` blanco, RT 440x300). El
placeholder queda `sin_slot`: su GUID `90a5caf1...` no tiene consumidor en ningun YAML. El
PNG, su `.meta` y la captura historica en `Docs/art/captures/placeholders-v1/` quedan; la fila
sale de `Docs/art/evidence/captures-v1.md` (1 -> 0 capturas). El otro Image del overlay
(`1742248665`, el fondo legacy `BG.jpeg`) se neutralizo (`m_Sprite {fileID: 0}`) y el backdrop
vive en el GO nuevo `Backdrop` (`ui_matchintro_backdrop_01.png`).

```csv
pieza,slot_tipo,asset,nodo,componente,campo,estado,tint_original,transition_original,captura
ui_tutorial_dim_01.png,image+tinte_design,-,-,-,-,sin_slot,-,-,
ui_tutorial_bubble_body_01.png,image,-,-,-,-,sin_slot,-,-,
ui_tutorial_bubble_tail_left_01.png,image,Assets/Prefabs/UI/TutorialOverlay.prefab,TutorialOverlay/Panel/Bubble/Tail,Image,m_Sprite,bloqueado,0.07/0.08/0.12/0.92,-,
ui_tutorial_caption_pill_01.png,image,Assets/Prefabs/UI/TutorialOverlay.prefab,TutorialOverlay/CalloutLeft/CaptionPill,Image,m_Sprite,bloqueado,0.07/0.08/0.12/0.9,-,
ui_tutorial_spotlight_ring_01.png,image,-,-,-,-,sin_slot,-,-,
ui_tutorial_spotlight_fill_01.png,image,-,-,-,-,bloqueado,-,-,
ui_tutorial_hand_tap_01.png,image,-,-,-,-,sin_slot,-,-,
ui_tutorial_hand_tap_02.png,image,-,-,-,-,sin_slot,-,-,
ui_tutorial_hand_tap_03.png,image,-,-,-,-,sin_slot,-,-,
ui_tutorial_hand_point_left_01.png,image,-,-,-,-,sin_slot,-,-,
ui_tutorial_hand_point_right_01.png,image,-,-,-,-,sin_slot,-,-,
ui_tutorial_icon_star_01.png,image,-,-,-,-,sin_slot,-,-,
ui_tutorial_step_dot_normal_01.png,serialized_sprite_field,-,-,-,-,sin_slot,-,-,
ui_tutorial_step_dot_active_01.png,serialized_sprite_field,-,-,-,-,sin_slot,-,-,
ui_tutorial_step_dot_done_01.png,serialized_sprite_field,-,-,-,-,sin_slot,-,-,
ui_tutorial_btn_skip_normal_01.png,image+alfa_host,-,-,-,-,sin_slot,-,-,
ui_tutorial_btn_skip_pressed_01.png,selectable_state,-,-,-,-,sin_slot,-,-,
ui_tutorial_btn_continue_normal_01.png,image+alfa_host,-,-,-,-,sin_slot,-,-,
ui_tutorial_btn_continue_pressed_01.png,selectable_state,-,-,-,-,sin_slot,-,-,
ui_tutorial_btn_retry_normal_01.png,image+alfa_host,-,-,-,-,sin_slot,-,-,
ui_tutorial_btn_retry_pressed_01.png,selectable_state,-,-,-,-,sin_slot,-,-,
ui_tutorial_panel_retry_01.png,image,-,-,-,-,sin_slot,-,-,
ui_tutorial_icon_danger_01.png,image+alfa_host,-,-,-,-,sin_slot,-,-,
ui_hud_btn_settings_pressed_01.png,selectable_state,-,-,-,-,sin_slot,-,-,
ui_hud_avatar_frame_player_01.png,image,-,-,-,-,sin_slot,-,-,
ui_hud_avatar_frame_ai_01.png,image,-,-,-,-,sin_slot,-,-,
ui_hud_score_pill_player_01.png,image,-,-,-,-,sin_slot,-,-,
ui_hud_score_pill_ai_01.png,image,-,-,-,-,sin_slot,-,-,
ui_hud_panel_player_01.png,image,-,-,-,-,sin_slot,-,-,
game_board_zone_veil_01.png,image+tinte_design,-,-,-,-,sin_slot,-,-,
ball_state_selected_ring_01.png,image,-,-,-,-,sin_slot,-,-,
ball_state_frozen_01.png,serialized_sprite_field,Assets/Prefabs/Ballzone/FreezerMono.prefab,FreezerMono,MonoBehaviour,freezeSprite,cableado,-,-,
ball_state_matched_01.png,image,-,-,-,-,sin_slot,-,-,
ui_menu_bg_panel_01.png,image,-,-,-,-,sin_slot,-,-,
ui_common_btn_primary_pressed_01.png,selectable_state,-,-,-,-,sin_slot,-,-,
ui_common_btn_primary_disabled_01.png,selectable_state,-,-,-,-,sin_slot,-,-,
ui_menu_btn_play_pressed_01.png,selectable_state,-,-,-,-,sin_slot,-,-,
```

## Capturas (`Docs/art/captures/placeholders-v1/`)

**18 PNG**: 0 corresponden a filas `cableado` y las 18 son capturas historicas: las 15 piezas
del tutorial retiradas tras instrucciones (`ui_tutorial_*`), el velo del countdown retirado tras
matchintro (`game_board_zone_veil_01.png`) y las 2 variantes retiradas
`ui_common_btn_primary_pressed_01`/`disabled_01`, con el nombre de su pieza y el tamaño del
recorte del nodo. Las 4 panorámicas de host que había acá se retiraron con el rig:
nada las regeneraba, y una captura que sólo se puede mirar no es evidencia (DRL-3).

Rig: `Assets/Editor/ArtContract/ArtCaptureRig.cs` (`BatchCapture`, entrypoint único). Método:
cámara del propio canvas (`Canvas.worldCamera`, `ScreenSpaceCamera`) → `RenderTexture` 900×1900
(la resolución de referencia del proyecto: `CanvasScaler` de todas las escenas es
`ScaleWithScreenSize 900×1900`, match 0) → `ReadPixels` → recorte por la proyección del
`RectTransform` del nodo. Nada de `ScreenCapture`: la resolución tiene que ser la del contrato, no
la del Game view. El manifiesto con `px`, `bbox` y colores medidos es
`Docs/art/evidence/captures-v1.md`, y lo reescribe el rig.

Decisiones del rig, declaradas porque afectan lo que se ve:

1. **Sin play mode.** `TutorialOverlay` es código, no un estado guardado: en el prefab `Dim`,
   `Panel`, `CalloutLeft/Right`, `SkipButton`, `RetryPanel` y `DangerStrip` están inactivos y los
   prende `TutorialOverlay.cs` paso a paso. Cada recorte activa **sólo** la cadena de su nodo, y
   las tres `step_dot_*` se capturan con `TutorialStepDots.SetCurrent(1)` (dot 0 `done`, dot 1
   `active`, dot 2 `normal`) — el estado real del componente, no una asignación a mano — y se
   recorta el dot que nombra el `campo`, no la tira.
2. **`pressed`/`disabled` se fuerzan con `Selectable.DoStateTransition`** (vía reflexión: es
   `protected`), que es exactamente lo que hace el input. La captura de `pressed` muestra el sprite
   de `m_PressedSprite` y **ningún** tinte de color: es la prueba visual del costo de APW-4b.
3. **`MainMenu` no entra en play mode.** El panel `Configuration` está fuera de pantalla en la
   escena (`m_AnchoredPosition.x = -1000`) y su engranaje no tiene *opener* cableado; el rig
   escribe el destino del tween de `PanelFloatingUiRules.Show()` (`localPosition = 0`). **La
   posición abierta del panel no está confirmada por el dueño de la UI**: si se abre en otro lado,
   se corrige el rig y las capturas se regeneran.
4. **Ningún vecino tapa el recorte.** En el asset de una escena de UI todos los paneles de nivel
   canvas están `active` y el código prende uno por vez; el rig apaga los hermanos **posteriores**
   que cubren entero al nodo. El fondo (hermanos anteriores) se respeta.
5. **No escribe `Assets/`.** Cada escena se abre desde disco y se recarga para descartar el estado
   forzado: ningún `.meta` se reescribe (15 piezas en Single serializan un bloque de tamaño lienzo;
   moverles un px las volvería `RECT-STALE`).

El diff de DRL-4 no compara las capturas versionadas: `ArtCaptureRig.CaptureSwapDrill` emite
`before.png` y `after.png` del mismo estado en `Temp/` (ignorado) y
`tools/art/check_capture_diff.py` exige `changed ⊆ bbox` y `changed >= 1` sobre ese marco.
`--verify-manifest` cierra la otra mitad: rig versionado, una captura por fila `cableado`, `px`
declarados y ≥ 2 colores distintos (un PNG uniforme falla).

**Una fila queda fuera del rig, declarada**: `ball_state_frozen_01` (el único `cableado` sin
`captura`). Su slot es un `Sprite` serializado en un `MonoBehaviour` que en runtime se asigna al
`SpriteRenderer` de una bola de mundo: no hay `RectTransform` ni canvas que proyectar. La lista
cerrada vive en `tools/art/art_ledger.py` (`CAPTURE_EXCEPTIONS`) y los dos gates la imprimen por
nombre.

**Firma visual, en las capturas**: el marco `#FF00FF` y la etiqueta se ven en `bubble`, `skip`,
`panel_retry`, `continue`, `retry`, `btn_primary_*`, `play` y `settings`. `continue`/`retry`
tenían el host en `0.16/0.55/0.35`: con esa luminancia la firma medía **`L = 0.1995 < 0.25`** y el
magenta se apagaba a verde, así que no era una excepción legítima — eran dos hosts que APW-3 manda
normalizar y se habían quedado afuera por leer la luma (`0.411`) en vez de la luminancia WCAG. Se
normalizaron a `(1,1,1)` con el alfa intacto (`0.95`) y **se volvieron a capturar los 4 recortes**
(`continue` y `retry`, normal y pressed). En `dim` y `zone_veil` la firma no existe por diseño
(`flat4`, `except: sin_firma`), y en `danger` (alfa 0.12) y en los dots (alfa 0.25/0.55) el alfa
del host baja el valor del magenta sin cambiarle el tono.

## Límite de determinismo (zlib)

Los bytes de un placeholder son idénticos entre corridas **en la misma máquina y con la misma
versión del compresor deflate** que trae Python/Pillow. Entre máquinas con otra versión de esa
librería el `sha256` puede diferir aunque el PNG decodifique al mismo pixel: la verdad es el
pixel decodificado (APH-8), no el hash. El gate lo verifica sobre este archivo (al menos una
línea que nombre el límite) y el ledger conserva los sha de la corrida canónica como
referencia, nunca como contrato entre máquinas.

## Reversión

- **Antes de que llegue arte**: `git revert` del commit de cableado. `m_Sprite`, `m_Color` y
  `m_Transition` vuelven en un paso; el mapa no cambia porque sigue declarando lo mismo.
- **Después de que llegue arte**: no se revierte con `git revert` (pisaría los valores del arte).
  El mapa es la fuente: `tint_original` y `transition_original` restauran mecánicamente, y el
  checker vuelve a probar que el diff cae en la allowlist.
