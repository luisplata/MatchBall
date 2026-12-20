# Lobby — gate de captura horizontal (2 estados, kit v1.4, escena Lobby.unity)

Change: **implementa pantalla de lobby** (`lobby`, P3).
Target: `Assets/Scenes/Lobby.unity` (escena, modo v1.2/v1.4; 147 docs tras P2) + instancia
embebida `7700000300` del selector compartido `Assets/Prefabs/PowerUp/PowerUpsSelectorPanel.prefab`
(NO modificado por este change: hereda el restyle horizontal de powerups; override unico
`{2128185475 m_Enabled 0}`).
Contrato: `Docs/art/screens/lobby.md` (bloque `capture`: 3 tamanos horizontales, 2 estados,
diff 16/0.005/2.0, 16 probes (27 entradas: 11 "both" x 2 estados + 5 solo profile); 11 piezas,
10 nodos + 1 `sprite_fields`, 145 `preserve_docs`, `canvases` scaler `[1900, 900, 0]`).
Herramienta: `Assets/Editor/ArtContract/UiScreenCapture.cs` (**sin cambios de C#**; kit v1.4 =
delta Python en `check_screen.py`/`screen_contract.py` para mapear probes con el escaler del
contrato).
Gate: `python tools/art/check_screen.py --screen lobby --captures`.

Baselines congelados: `Docs/art/verify/lobby/capture/` (6 PNG RGBA):

| Estado | 1900x900 | 1600x900 | 1950x900 |
|---|---|---|---|
| `lobby_profile` | `lobby_profile_1900x900.png` sha256 `20969823ee1f0d5e...` | `lobby_profile_1600x900.png` `3a223be20fe01a72...` | `lobby_profile_1950x900.png` `a802a3ab1e5bf117...` |
| `lobby_countdown` | `lobby_countdown_1900x900.png` sha256 `b10c4e6a2fb8664d...` | `lobby_countdown_1600x900.png` `aa72aac7c656a4b5...` | `lobby_countdown_1950x900.png` `e6af6636ec73f091...` |

Capturas frescas: `Temp/screen-captures/lobby/` (ignorado por git). Sin hashes de captura en
el contrato (DRL-4): la evidencia es tolerancia de diff + probes. Capturas de Play (evidencia no
gated): `Docs/art/verify/lobby/play-smoke/` (`01_profile.png`, `02_selector.png`,
`03_selector_fill.png`, 900x1900).

## Metodo (kit v1.4: escena horizontal, probes en espacio de canvas del contrato)

1. `check_screen.py` v1.4 deriva el espacio de probes de `invariants.canvases[0].scaler =
   [1900, 900, 0]`: `s = W/1900` = 1.000 / 0.842105 / 1.026316 para 1900x900 / 1600x900 /
   1950x900; `left = round(W/2 + (x - w/2)*s)`, `top = round(H/2 - (y + h/2)*s)`.
2. `UiScreenCapture.Capture("lobby", true, null)` (flujo escena v1.2, intacto) via Unity MCP
   `execute_code` en edit mode con `Lobby.unity` abierta y limpia: por estado aplica
   `show/hide` (`lobby_profile`: show `[1077409266, 333017793]`; `lobby_countdown`: show
   `[1077409266]`, hide `[333017793]`), por tamano crea RenderTexture `WxH` enlazada a la camara
   `1031605171` (ScreenSpaceCamera), `ForceUpdateCanvases`, rebuild, verifica TODOS los
   `AspectRatioFitter` activos (backdrop `2084200051` EnvelopeParent 1.7777778 en `BG`; **Page
   del prefab** `6472131163903149296` FitInParent 2.1111111 -> 1900x900 / 1900x900 /
   1851.5x876.92, sin `FITTER-NOT-UPDATED`), y `camera.Render()` -> `ReadPixels` -> PNG
   `<state>_<W>x<H>.png`. Nunca `SaveScene`.
3. Baseline: `Capture("lobby", true, null)` = **exit 0** (6 PNG). Fresca:
   `Capture("lobby", false, null)` = **exit 0**; los 6 PNG quedaron byte-identicos a los
   baselines (mismos sha256). `check_screen --captures` = **PASS** (6/6, diff 0.00% en los 6,
   16/16 probes por tamano). Sin `FITTER-NOT-UPDATED` ni PNG uniformes.

### Commands

```bash
# En el Editor abierto (Unity 6000.3.10f1) via Unity MCP execute_code:
#   DarkVoid.ArtContract.UiScreenCapture.Capture("lobby", true, null)   -> baseline (exit 0)
#   DarkVoid.ArtContract.UiScreenCapture.Capture("lobby", false, null)  -> frescas (exit 0)
# Gate (estatico + capturas):
python tools/art/check_screen.py --screen lobby --captures
```

## Estados y tamanos

| Estado | Que muestra (edit mode) | Baselines |
|---|---|---|
| `lobby_profile` | Backdrop `ui_lobby_backdrop_01` full-bleed (Layer candidato D, EnvelopeParent 16:9), logo `GameTitle` (-300,342) 190x38 + placa `ui_lobby_title_plate_01` (0,342) 840x150, halo `ui_lobby_row_halo_01` (0,0) 1500x520 detras, 2 cards `ui_lobby_player_card_left_01` / `_right_01` 400x500 en x -520/+520 (GridLayout 1 fila x 2, celdas 400x500, spacing 640x0, MiddleCenter), avatares `ui_lobby_avatar_left_01` / `_right_01` 180x180 en (0,110) (aros naranja/teal), TMPs "Player"/"NPC" 40pt bone-light en (0,-45), burst `ui_lobby_vs_01` 190x190 en (0,0) con TMP "Vs" 80 bone-light encima, countdown rail `ui_lobby_countdown_rail_01` (0,-300) 560x56 + fill sliced `ui_lobby_countdown_fill_01` al 0.65 authored, ready pill `ui_lobby_ready_pill_01` (0,-386) 340x80; velo dim `Filter` Image deshabilitado; sin BG.jpeg/BGProfile/PlayerAvatar/NpcAvatar | `lobby_profile_{1900x900,1600x900,1950x900}.png` |
| `lobby_countdown` | Backdrop, logo + placa, halo completo (sin cards ni burst: `ShowProfile` oculto), rail + fill (0.65) y ready pill. El interior del prefab (TMP H1 "Elegi tus power-ups", fila de 4 tiles, pills) tiene CanvasGroup alpha 0 serializado y 0 tiles en edit-mode: **no se dibuja** (declarado, AD-12) | `lobby_countdown_{1900x900,1600x900,1950x900}.png` |

| Tamano | Canvas visible (match 0) | Escala | Probes |
|---|---|---|---|
| `1900x900` (authoring, 19:9) | 1900 x 900 | s 1.000000 | 16/16 PASS |
| `1600x900` (16:9) | 1900 x 1068.75 | s 0.842105 | 16/16 PASS |
| `1950x900` (19.5:9, safe core) | 1900 x 876.92 | s 1.026316 | 16/16 PASS |

## Que muestran las baselines (inspeccion visual vs `v42/lobby_horizontal_concept.png`)

- `lobby_profile` 1900x900: backdrop full-bleed con swirls/splats magenta/naranja/teal en
  bordes y esquinas, centro plum oscuro libre; placa plum con contorno ink, acentos magenta
  (izq) / teal (der) en esquinas bajas y logo `MATCHBALLANCE` a la izquierda; halo de elipses
  punteadas teal/magenta/bone asomando en la columna central entre las cards y el burst; dos
  cards 400x500 lado a lado (x -520/+520) con rim naranja (izq) / teal (der), avatar plasma
  180x180 en (0,110) y nombre "Player" / "NPC" 40pt bone-light; burst VS naranja/ink con el TMP
  "Vs" 80pt encima; rail oscuro con rim teal y fill teal/mint al 0.65 (364u) debajo; ready pill
  naranja glossy con barra placeholder bone al pie. Coincide con la compuesta v42 (misma
  geometria; la compuesta no dibuja los TMP vivos).
- `lobby_countdown` 1900x900: backdrop + placa con logo + halo completo (elipses punteadas y
  corchetes laterales magenta/teal) + rail/fill (0.65) + ready pill; sin cards, sin VS, sin
  texto (en edit-mode). Coincide con el estado selector del layout.
- 1600x900: mismo layout centrado; canvas visible 1900x1068.75 (s 0.842105); backdrop
  EnvelopeParent recorta ~8% por lado.
- 1950x900: mismo layout; canvas visible 1900x876.92; contenido (x +-750, y -426..417) dentro
  del safe core (x +-950, y +-438.46: margen >= 12.46 vertical, >= 200 horizontal).
- Fondo/contraste: ground medido (38,9,39) izq y (38,9,38) der; placa (51,32,48); rim izq
  (244,118,21) / der (9,169,176); rail (35,17,30); fill (44,184,188); ready pill (242,122,17) y
  barra bone (251,230,211); "Player"/"NPC"/"Vs" bone-light (251,230,211).

## Probes (16; 27 entradas) y medicion

Primera corrida de baselines: 15/16 probes nominales pasaron; se afino en P3 (sobre los
baselines reales, sin tocar la escena ni las piezas): (a) placa acentos -> rect `[-403,282,8,6]`
/ `[403,282,8,6]` y min 0.90 (el rect nominal de 10x8 mezclaba 1 px de contorno/glow en
1950x900); (b) halo -> rect `[0,230,24,8]`, rgb r 0..60 g 105..185 b 120..195, min 0.40 (arco
punteado: 0.471 en 1600x900); (c) fill -> rgb r 20..150 (el centro del gradiente vertical
sliced mide (44,184,188), no el mint inferior). Fraccion medida = 1900x900 / 1600x900 /
1950x900:

| # | Estado | Que | rect | rgb | min | fraccion baseline |
|---|---|---|---|---|---|---|
| 1 | both | backdrop ground abajo-izq | `[-520,-400,30,16]` | r 24..54, g 0..24, b 24..56 | 0.90 | 1.000 / 1.000 / 1.000 |
| 2 | both | backdrop ground abajo-der | `[520,-400,30,16]` | r 24..64, g 0..28, b 24..56 | 0.80 | 0.917 / 0.907 / 0.913 |
| 3 | both | backdrop esquina sup-der naranja | `[850,380,30,20]` | r 200..255, g 60..135, b 0..40 | 0.90 | 1.000 / 1.000 / 1.000 |
| 4 | both | placa titulo cuerpo plano central | `[0,342,30,12]` | r 36..66, g 20..46, b 32..62 | 0.90 | 1.000 / 1.000 / 1.000 |
| 5 | both | placa acento magenta esquina baja izq | `[-403,282,8,6]` | r 190..255, g 5..45, b 60..115 | 0.90 | 1.000 / 1.000 / 1.000 |
| 6 | both | placa acento teal esquina baja der | `[403,282,8,6]` | r 0..40, g 140..195, b 145..200 | 0.90 | 1.000 / 1.000 / 0.981 |
| 7 | both | halo arco teal punteado, columna central | `[0,230,24,8]` | r 0..60, g 105..185, b 120..195 | 0.40 | 0.604 / 0.471 / 0.604 |
| 8 | both | rail track oscuro | `[220,-300,24,12]` | r 22..48, g 8..28, b 18..42 | 0.90 | 1.000 / 1.000 / 1.000 |
| 9 | both | fill teal (valor 0.65 authored) | `[-150,-300,24,12]` | r 20..150, g 160..215, b 165..215 | 0.90 | 1.000 / 1.000 / 1.000 |
| 10 | both | ready pill cuerpo naranja | `[-110,-386,24,12]` | r 215..255, g 95..150, b 0..45 | 0.90 | 1.000 / 1.000 / 1.000 |
| 11 | both | ready pill barra bone | `[0,-386,40,10]` | r 230..255, g 210..245, b 190..230 | 0.90 | 1.000 / 1.000 / 1.000 |
| 12 | profile | card rim izq naranja | `[-714,100,8,16]` | r 200..255, g 90..150, b 0..45 | 0.65 | 0.875 / 0.714 / 0.875 |
| 13 | profile | card rim der teal | `[714,100,8,16]` | r 0..45, g 140..195, b 145..200 | 0.65 | 0.875 / 0.714 / 0.875 |
| 14 | profile | avatar ring izq naranja | `[-520,191,16,8]` | r 200..255, g 90..150, b 0..50 | 0.80 | 0.938 / 0.918 / 0.941 |
| 15 | profile | avatar ring der teal | `[520,191,16,8]` | r 0..45, g 140..200, b 145..205 | 0.80 | 0.938 / 0.918 / 0.941 |
| 16 | profile | VS borde naranja punta superior | `[0,88,10,8]` | r 200..255, g 90..160, b 0..60 | 0.55 | 0.762 / 0.708 / 0.775 |

Desviaciones respecto del nominal de P1a (documentadas tambien en el contrato): halo medido en
la columna central (el rect nominal `[640,0,16,12]` cae detras de la card derecha en
`lobby_profile`; la columna central x=0 esta libre en ambos estados entre placa y VS); acentos
de placa y rango del fill ajustados a la medicion real. Sin ajustes de escena/piezas.

## Negativos (todos fallan como se espera; sandbox `Temp/lobby-neg/` con copia de
contrato/manifiesto/ledger/escena/build/piezas/fuentes/concepto y `--root` del gate; archivos
reales intactos)

| id | mutacion | resultado |
|---|---|---|
| N1 | GUID v1 BG.jpeg `ed2b35ab...` reinyectado en `BG` Image `1715925115` | exit 1, `WIRE-SPRITE` + `WIRE-LEGACY` + `INVARIANT-EXPECTED &1715925115` |
| N2 | `m_ReferenceResolution {x: 900, y: 1900}` en `1077409270` | exit 1, `INVARIANT-SCALER &1077409266` + `INVARIANT-EXPECTED &1077409270` |
| N3 | sprite de `TitlePlate` Image `2084200004` cambiado a guid del halo | exit 1, `WIRE-SPRITE` + `INVARIANT-EXPECTED &2084200004` |
| N4 | TMP `Vs` (`2108906710`) `m_text: VS` | exit 1, `INVARIANT-EXPECTED &2108906710: m_text` |
| N5 | doc GO `ReadyPill` (`2084200031`) removido de la escena | exit 2, `CONTRACT ... nodes[9].go: GameObject fileID 2084200031 not found in scene` |
| N6 | fill Image `1145754623` `m_Type 1 -> 0` | exit 1, `INVARIANT-EXPECTED &1145754623: m_Type` |
| N7 | GUID v1 BGProfile `72ed9a9c...` reinyectado en `Profile` Image `887745631` | exit 1, `WIRE-SPRITE` + `WIRE-LEGACY` + `INVARIANT-EXPECTED &887745631` |
| N8 | `GridLayoutGroup 820838897` `m_ConstraintCount 2 -> 1` | exit 1, `INVARIANT-EXPECTED &820838897: m_ConstraintCount` |
| N9 | copia restaurada | exit 0, `PASS` (0 hallazgos) |
| NC1 | probe 1 con rect `[0,445,10,10]` (fuera en 1950x900) | exit 1, `CAPTURE-PROBE lobby_profile 1950x900 ... falls outside the 1950x900 capture` |
| NC2 | probe 7 (halo) con rgb `[[0,5],[0,5],[0,5]]` | exit 1, `CAPTURE-PROBE ... actual 0.000` (6 entradas, 3 tamanos x 2 estados) |
| NC3 | fresco `lobby_profile 1900x900` con rect verde 400x400 | exit 1, `CAPTURE-DIFF ... bad ratio 0.09404 | mean abs 8.000` (+ `CAPTURE-PROBE` VS, tapado por el rect) |
| NC4 | copia restaurada | exit 0, `PASS` (0 hallazgos) |

## Probe edit-mode via MCP (sin Play)

`execute_code` sobre `Lobby.unity` abierta y limpia (`dirty=False`, nunca `SaveScene`;
`AssetDatabase.Refresh` + `ImportAsset` de escena/carpeta tras P2):

- `CanvasScaler`: referenceResolution 1900x900, match 0, ScaleWithScreenSize. `Canvas`:
  ScreenSpaceCamera, cam `Main Camera`, plane 100, order 1. `LetterBoxer` (reflexion): x 19,
  y 9, `DesignedAspectRatio`, onAwake/onUpdate true.
- `BG`: Image sprite `ui_lobby_backdrop_01`, raycastTarget false, type Simple, preserveAspect
  true; `AspectRatioFitter` EnvelopeParent / 1.777778 / enabled; RT full-stretch.
- `Filter` Image enabled false; `m_Children` en orden: **RowHalo, TitlePlate, ShowProfile,
  PowerUpsSelectorPanel, ReadyPill**. `Canvas` children: BG, Filter, Title, Slider.
- `Title`: sprite `GameTitle`, raycast false, pos (-300,342), size 190x38 (hijo de `Canvas`).
- `ShowProfile`: RT 0/0 (full-stretch), hijos Scroll View, VsBurst, Text (TMP) Vs. `Scroll
  View` Image disabled. `Viewport` RT anchors 0..1, size 0 (desviacion necesaria: en la escena
  original estaba 0x0 y el Mask recortaba las cards).
- `GridLayoutGroup`: Horizontal, MiddleCenter, celdas 400x500, spacing 640x0,
  FixedColumnCount 2, padding 50. Tras rebuild: `Profile` centro (-520, 0) y `Profile (1)`
  centro (+520, 0), width 400. Avatares: `ui_lobby_avatar_left_01` / `_right_01` en (0,110)
  180x180, preserveAspect true, raycast false (el avatar der conserva `scaleX=-1`).
- TMPs: "Player" / "NPC" 40pt bone-light (0.9843,0.9020,0.8275) rgba 4226208767 raycast false
  en (0,-45) 320x64; "Vs" 80pt bone-light rgba 4226208767 raycast false en (0,0) 200x50.
- `VsBurst` `ui_lobby_vs_01` 190x190 raycast false.
- `Slider` RT (0,-300) 560x56, `value=0.65`, fill `Fill`, handle `Handle`, LeftToRight, min 0
  max 1. Background `ui_lobby_countdown_rail_01` type Simple raycast false; Fill Area
  full-stretch; Fill RT anchors `(0,0)-(0.65,1)`, `ui_lobby_countdown_fill_01` type **Sliced**,
  raycast false; Handle `active=False`.
- `ReadyPill` `ui_lobby_ready_pill_01` (0,-386) 340x80 raycast false, sin Button.
- Escena: `missingComponents=0`, `dirty=False`; consola sin errores nuevos al abrir; `git
  status` de `Assets/` sin cambios por abrir/leer. Instancia `7700000300`: YAML con **1 sola**
  modificacion (`2128185475 m_Enabled 0`); `PowerUpsSelectorPanel.prefab` y `PvPPowerUps.unity`
  byte-identicos a main (0 diff).

## Smoke Play (honesto: que se observo y que no)

Entorno: Editor en Play via prelude dev (se abrio `Game.unity` y Play redirige a `DevGame` por
`DevScenePrelude`, que compone servicios y carga `Game`), desde `execute_code` en Play:
`SceneManager.LoadScene("Lobby")`. Game view del Editor: 900x1900 (portrait) -> la pantalla
horizontal se ve como banda 19:9 centrada con matte del LetterBoxer (limitacion manual
documentada, 0 C#; en dispositivo landscape va a pantalla completa).

Pasada 1 (tiempo real, sin congelar): `LoadScene("Lobby")` en t=19.89 -> a t=33.10 la escena
activa ya es `Game` (~11-13 s: fade/HideSplash + 5 s perfiles + fade + 5 s selector/splash ->
`LoadScene(5)`). Auto-avance intacto.

Pasada 2/3 (timeScale 0.25 para congelar por fase; `timeScale=0` solo para la captura):
- **Perfil** (`01_profile.png`): `LoadScene("Lobby")` t=52.20; t=57.97 `ShowProfile` activo
  alpha **1.00**, selector alpha 0.00, 4 tiles ya instanciados (`PowerUpSelector(Clone)`),
  H1 "Elegí tus power-ups" presente, `slider.value = 0.650` (valor authored: el loop de
  `LobbyRules` todavia no arranco). Captura congelada; se reanudo. En la pasada 3 (t=86.26,
  88.06) se volvio a observar `ShowProfile` alpha 1.00 sostenido (hold de 5 s) y luego
  `active=False alpha=0.00`.
- **Selector** (`02_selector.png`): t=89.94 `ShowProfile` inactivo alpha 0.00, selector alpha
  **1.00**, `slider.value = 0.115`, `Fill` RT `anchorMax.x = 0.465` en t=91.69 (fill ancho
  261 px), `0.809` / 453 px en t=93.41 (`03_selector_fill.png`). En runtime: canvas anidado del
  prefab `ScreenSpaceCamera` order 1, **Page 1900x900** (== canvas), H1 "Elegí tus power-ups"
  46pt bone-light en `(80,342)` 540x90 (sobre la placa de escena junto al logo), **4 tiles**
  240x330 en una fila (`anchoredPosition` x 375 / 645 / 915 / 1185, y -165; Content 1560x330,
  grid Flexible spacing 30x30 MiddleCenter) con contadores **x3 / x3 / x3 / x2** (Joker/Ice/
  Lead/Ray, bolas de gameplay), `Button` activo en los 4 tiles; `ConfirmButton`/`CancelButton`
  inactivos (`activeInHierarchy=False`); halo, placa+logo y ready pill visibles; rail + fill
  teal/mint creciendo con el slider; sin BG.jpeg/BGProfile/PlayerAvatar/NpcAvatar.
- **Auto-avance -> Game**: tras reanudar a `timeScale=1` en t=93.41, a t=98.29 la escena activa
  es `Game` (el loop del slider llego a 1, splash y `LoadScene(5)`); sin intervencion.
- Consola durante Play: 4 x `Exception: Service Commander.ICommandQueue not found` (1 por carga
  directa de Lobby desde el prelude dev; servicio no compuesto por el prelude, ya observado en
  el smoke de powerups; no proviene de este change, 0 C# tocado). Sin otros errores.
- Salida de Play: `manage_editor stop`; Editor en edit mode con `Lobby.unity` reabierta y
  `dirty=False`, `timeScale=1`; `git status` de `Assets/` sin cambios. `CiBuild.cs.meta` ya
  estaba trackeado en main (6919b1e; el Editor no lo regenero como untracked).

No ejercitado en el smoke (honesto): ruta completa Login -> MainMenu -> Play -> Matching ->
Lobby (requiere backend de login; se entro por prelude dev + load directo, como matching/
powerups); click en tiles/sfx (los tiles son Button activos, seleccion ya cubierta por powerups
sobre el mismo prefab; el Sfx no es audible via MCP); lock de orientacion fisico (0 C#);
countdown numerico (no existe); boton Listo (no existe: ready pill decorativa).

## Limitaciones declaradas

- **0 C# runtime (AD-13)**: sin `Screen.orientation = LandscapeLeft`; layout horizontal por
  CanvasScaler 1900x900 match 0 + LetterBoxer x19 y9; en vista portrait se ve la banda 19:9
  centrada (ver smoke). Follow-up manual por change de escena.
- **Interior del selector fuera de baselines (AD-12)**: el prefab instanciado tiene CanvasGroup
  alpha 0 serializado y 0 tiles en edit-mode; las baselines cubren backdrop, placa + logo, halo,
  perfil VS, rail/fill y ready pill. El selector heredado (prefab restilado en powerups,
  ungated) se verifico por invariantes + smoke Play con capturas.
- **Slider authored 0.65**: preview de captura (baselines y fase de perfiles). En runtime
  `LobbyRules` escribe `slider.value = delta/5` (0 -> 1) recien al entrar en la fase de
  selector; durante los 5 s de perfiles el slider muestra 0.65 (observado en `01_profile.png`).
  El valor inicial 0.65 es el elegido por el design (AD-10) para que el edit-mode/baseline
  muestre el fill; cambiarlo a 0 exigiria C# o perderia el preview.
- **Ready pill decorativa** (AD-11): Lobby no tiene boton "Listo" ni countdown numerico; el
  avance es automatico (5 s + 5 s). Desviacion declarada respecto del boton grande del concepto.
- **Sin stat rows** (AD-14): las cards tienen avatar + nombre; Lobby no tiene stats.
- **Fill en `sprite_fields`** (10 nodos + 1 sprite_fields, no 11 nodos): el Image `1145754623`
  es `m_Type 1` (sliced 28/0/28/0) y `WIRE-TYPE` del kit exige `m_Type 0` en nodos; se declara
  por `invariants.sprite_fields` (pieza referenciada + `INVARIANT-EXPECTED` congela m_Type,
  preserveAspect, raycast y sprite).
- **Viewport de ShowProfile**: `2106955472` pasa de 0x0 (escena original) a full-stretch para
  que el Mask no recorte las cards (misma correccion necesaria que en powerups).
- **Avatar derecho**: GO real `740925877` / RT `740925878` (el design anotaba `740925875`);
  conserva `m_LocalScale {x:-1,y:1,z:1}` pre-existente (espejo horizontal del aro/swirl).
- **`Title` bajo `Canvas`**: `1080928504.m_Father` es `1077409272` (Canvas RT), no `Filter`;
  conservado (logo sobre la placa).
- **Conteo de docs/probes**: 147 docs (17 nuevos), `preserve_docs` 145 (2 stripped excluidos);
  16 probes (27 entradas), no 15 (la enumeracion del design da 11 + 5).
- **Concepto horizontal compuesto**: referencia `v42/lobby_horizontal_concept.png` (estado
  profile; sin TMP ni interior del prefab); el jpg vertical `v13/lobby.jpg` solo aporta
  lenguaje visual.
- **Prefab compartido**: `Assets/Prefabs/PowerUp/PowerUpsSelectorPanel.prefab` y
  `PowerUpSelector.prefab` NO se tocan (0 diff); la instancia `7700000300` conserva su unico
  override `{2128185475 m_Enabled 0}`.

## Regresiones finales

- `python tools/art/selftest_screen_kit.py` -> **43/43**.
- `python tools/art/check_screen.py --screen lobby [--captures]` -> **PASS** (0 hallazgos;
  capturas 6/6, diff 0.00%, 16/16 probes por tamano).
- `python tools/art/check_screen.py --screen <s> [--captures]` para splash, login, mainmenu,
  ballpass, store, victory, defeat, partida, configuracion, instrucciones, matching y powerups
  -> **PASS** en estatico; con capturas frescas recien capturadas via `Capture(<s>, false,
  null)` las 12 pantallas dieron sus PNG frescos byte-identicos a sus baselines (0 drift).
- `python tools/art/audit_art_manifest.py` -> **4 violaciones / 2 reglas** (FORMAT/PX),
  ORPHAN **23** (sin cambios; ningun sprite v1 pierde consumidor), PX 6/6 sin drift; sin
  ORPHAN-STALE.
- `python tools/art/selftest_art_gates.py` -> **25 casos / 4 hallazgos** (baseline).
- `python tools/art/check_placeholder_wiring.py` -> PASS (0 hallazgos); `--plan` -> PASS.
- `python tools/art/check_placeholders.py` -> 33 GENERATED, 3 bloqueadas; 36 filas; 2
  hallazgos preexistentes (`game_board_zone_veil_01` RGB vs RGBA); sin filas de lobby.
- `python tools/art/check_capture_diff.py --verify-manifest` -> PASS (manifiesto 1/1).
- `git diff` acotado a Affected Areas (contrato, piezas `Assets/Art/UI/Lobby`, waves
  v42/v43/v44-verify, baselines/README/play-smoke, `Lobby.unity`, `lobby.build.json`,
  `deliveries-ui-v1.csv`); 0 cambios de C#, 0 cambios en kit, 0 cambios en
  `PowerUpsSelectorPanel.prefab`/`PowerUpSelector.prefab`/`PvPPowerUps.unity`/otros prefabs.

## Wave de verificacion

`Docs/art/evidence/concepts/v44-verify/` (`?v=44` en `concepts/index.html`):
`lobby_profile_1900x900.jpg` (520x246), `lobby_profile_1600x900.jpg` (520x292),
`lobby_profile_1950x900.jpg` (520x240), `lobby_countdown_1900x900.jpg`,
`lobby_countdown_1600x900.jpg`, `lobby_countdown_1950x900.jpg`, `lobby_play_profile.jpg`,
`lobby_play_selector.jpg`, `lobby_play_selector_fill.jpg` (520x1098) + `index.html`.
