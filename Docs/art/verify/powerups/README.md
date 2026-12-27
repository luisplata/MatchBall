# Power-ups — gate de captura horizontal (2 estados, kit v1.4, escena PvPPowerUps.unity)

Change: **implementa pantalla de power-ups** (`powerups`, P3).
Target: `Assets/Scenes/PvPPowerUps.unity` (escena, modo v1.2; 143 docs tras P2) + selector
compartido `Assets/Prefabs/PowerUp/PowerUpsSelectorPanel.prefab` y tile
`Assets/Prefabs/PowerUpSelector/PowerUpSelector.prefab` (restilados, ungated).
Contrato: `Docs/art/screens/powerups.md` (bloque `capture`: 3 tamanos horizontales, 2 estados,
diff 16/0.005/2.0, 11 probes (18 entradas: 7 "both" x 2 estados + 4 solo profile); 5 piezas,
6 nodos, 141 `preserve_docs`, `canvases` scaler `[1900, 900, 0]`).
Herramienta: `Assets/Editor/ArtContract/UiScreenCapture.cs` (**sin cambios de C#**; kit v1.4 =
delta Python en `check_screen.py`/`screen_contract.py` para mapear probes con el escaler del
contrato).
Gate: `python tools/art/check_screen.py --screen powerups --captures`.

Baselines congelados: `Docs/art/verify/powerups/capture/` (6 PNG RGBA):

| Estado | 1900x900 | 1600x900 | 1950x900 |
|---|---|---|---|
| `powerups_profile` | `powerups_profile_1900x900.png` sha256 `1e642ddd33645ada...` | `powerups_profile_1600x900.png` `fb3ee727ec69343c...` | `powerups_profile_1950x900.png` `7c74a2eb42673b89...` |
| `powerups_selector` | `powerups_selector_1900x900.png` `7380fff2e04dee19...` | `powerups_selector_1600x900.png` `37816043c2bb5258...` | `powerups_selector_1950x900.png` `9bc896fae0b32c01...` |

Capturas frescas: `Temp/screen-captures/powerups/` (ignorado por git). Sin hashes de captura en
el contrato (DRL-4): la evidencia es tolerancia de diff + probes. Capturas de Play (evidencia no
gated): `Docs/art/verify/powerups/play-smoke/` (`01_profile.png`, `02_selector.png`,
`03_tile_deselected.png`, `04_lobby_interim.png`, 900x1900).

## Metodo (kit v1.4: escena horizontal, probes en espacio de canvas del contrato)

1. `check_screen.py` v1.4 deriva el espacio de probes de `invariants.canvases[0].scaler =
   [1900, 900, 0]`: `s = W/1900` = 1.000 / 0.842105 / 1.026316 para 1900x900 / 1600x900 /
   1950x900; `left = round(W/2 + (x - w/2)*s)`, `top = round(H/2 - (y + h/2)*s)`.
2. `UiScreenCapture.Capture("powerups", true, null)` (flujo escena v1.2, intacto) via Unity MCP
   `execute_code` en edit mode con `PvPPowerUps.unity` abierta y limpia: por estado aplica
   `show/hide` (`powerups_profile`: show `[1077409266, 333017793]`; `powerups_selector`: show
   `[1077409266]`, hide `[333017793]`), por tamano crea RenderTexture `WxH` enlazada a la camara
   `1031605171` (ScreenSpaceCamera), `ForceUpdateCanvases`, rebuild, verifica TODOS los
   `AspectRatioFitter` activos (backdrop `1975300031` EnvelopeParent 1.7777778 en `BG`; **Page
   del prefab** `6472131163903149296` FitInParent 2.1111111 -> 1900x900 / 1900x900 /
   1851.5x876.92, sin `FITTER-NOT-UPDATED`), y `camera.Render()` -> `ReadPixels` -> PNG
   `<state>_<W>x<H>.png`. Nunca `SaveScene`.
3. Baseline: `Capture("powerups", true, null)` = **exit 0** (6 PNG). Fresca:
   `Capture("powerups", false, null)` = **exit 0**; los 6 PNG quedaron byte-identicos a los
   baselines (mismos sha256). `check_screen --captures` = **PASS** (6/6, diff 0.00% en los 6,
   11/11 probes por tamano). Sin `FITTER-NOT-UPDATED` ni PNG uniformes.

### Commands

```bash
# En el Editor abierto (Unity 6000.3.10f1) via Unity MCP execute_code:
#   DarkVoid.ArtContract.UiScreenCapture.Capture("powerups", true, null)   -> baseline (exit 0)
#   DarkVoid.ArtContract.UiScreenCapture.Capture("powerups", false, null)  -> frescas (exit 0)
# Gate (estatico + capturas):
python tools/art/check_screen.py --screen powerups --captures
```

## Estados y tamanos

| Estado | Que muestra (edit mode) | Baselines |
|---|---|---|
| `powerups_profile` | Backdrop `ui_powerups_backdrop_01` full-bleed (Layer candidato A, EnvelopeParent 16:9), logo `GameTitle` (-300,342) 190x38 + placa `ui_powerups_title_plate_01` (0,342) 840x150, halo `ui_powerups_row_halo_01` (0,30) 1400x420 detras, perfil VS horizontal: paneles `ui_powerups_player_panel_01` 700x400 en x -375/+375 (GridLayout 1 fila x 2, celdas 700x400, spacing 50x150, MiddleCenter), avatares `PlayerAvatar`/`NpcAvatar` + TMPs "Player"/"Player 2" bone-light 36, burst `ui_powerups_vs_01` 190x190 en (0,0) con TMP "Vs" 80 encima; velo dim `Filter` Image deshabilitado; sin BG.jpeg ni BGProfile | `powerups_profile_{1900x900,1600x900,1950x900}.png` |
| `powerups_selector` | Backdrop, logo + placa, halo completo (sin paneles ni burst: `ShowProfile` oculto). El interior del prefab (TMP H1 "Elegi tus power-ups", fila de 4 tiles, pills Listo/Volver) tiene CanvasGroup alpha 0 serializado, tiles runtime y Confirm/Cancel inactivos: **no se dibuja en edit-mode** (declarado, AD-2) | `powerups_selector_{1900x900,1600x900,1950x900}.png` |

| Tamano | Canvas visible (match 0) | Escala | Probes |
|---|---|---|---|
| `1900x900` (authoring, 19:9) | 1900 x 900 | s 1.000000 | 11/11 PASS |
| `1600x900` (16:9) | 1900 x 1068.75 | s 0.842105 | 11/11 PASS |
| `1950x900` (19.5:9, safe core) | 1900 x 876.92 | s 1.026316 | 11/11 PASS |

## Que muestran las baselines (inspeccion visual vs `v39/powerups_horizontal_concept.png`)

- `powerups_profile` 1900x900: backdrop full-bleed con swirls/splats magenta/naranja/teal en
  bordes y esquinas, centro plum oscuro libre; placa plum con contorno ink, acentos magenta/teal
  en esquinas bajas y logo `MATCHBALLANCE` a la izquierda; halo punteado asomando en el hueco
  central sobre el burst; dos paneles 700x400 lado a lado (x -375/+375) con rim teal, avatar
  `Player` a la izquierda + nombre "Player", avatar NPC a la derecha + "Player 2"; burst VS
  naranja/ink con el TMP "Vs" encima en el centro. Coincide con la compuesta v39 (misma
  geometria; la compuesta no dibuja avatares ni los TMP vivos).
- `powerups_selector` 1900x900: backdrop + placa con logo + halo completo (arcos punteados teal/
  magenta/bone y corchetes laterales magenta/teal) centrado; sin paneles ni burst. Coincide con
  `v39/powerups_horizontal_concept_selector.png` (sin texto en edit-mode).
- 1600x900: mismo layout centrado; canvas visible 1900x1068.75 (s 0.842105).
- 1950x900: mismo layout; canvas visible 1900x876.92; contenido (x +-725, y -390..417) dentro
  del safe core (x +-950, y +-438.46: margen >= 21 vertical, >= 225 horizontal).
- Fondo/contraste: ground medido (47,13,52) izquierda y (54,10,60) derecha; placa (51,32,48);
  paneles (42,24,41); "Player"/"Player 2"/"Vs" bone-light (251,230,211).

## Probes (11; 18 entradas) y medicion

Primera corrida de baselines: los 11 probes del nominal de P1a pasaron en los 3 tamanos sin
cambios de rect/rango/min (solo se afinaron los rects nominales de placa/halo/panel/VS ya en
P1a midiendo la compuesta). Fraccion medida = 1900x900 / 1600x900 / 1950x900:

| # | Estado | Que | rect | rgb | min | fraccion baseline |
|---|---|---|---|---|---|---|
| 1 | both | backdrop ground abajo-izq | `[-300,-330,40,20]` | r 30..70, g 4..28, b 34..74 | 0.90 | 1.000 / 1.000 / 1.000 |
| 2 | both | backdrop ground abajo-der | `[300,-330,40,20]` | r 30..74, g 4..26, b 36..78 | 0.90 | 1.000 / 1.000 / 1.000 |
| 3 | both | backdrop blob magenta esquina sup-der | `[830,380,30,20]` | r 90..250, g 0..70, b 40..125 | 0.45 | 0.590 / 0.565 / 0.581 |
| 4 | both | placa titulo cuerpo plano central | `[0,342,30,12]` | r 34..70, g 20..48, b 34..68 | 0.90 | 1.000 / 1.000 / 1.000 |
| 5 | both | placa acento teal esquina baja der | `[386,290,14,6]` | r 0..60, g 110..200, b 120..200 | 0.80 | 1.000 / 1.000 / 1.000 |
| 6 | both | placa acento magenta esquina baja izq | `[-400,289,16,4]` | r 150..255, g 5..70, b 40..125 | 0.60 | 0.719 / 0.690 / 0.691 |
| 7 | both | halo arco teal punteado, hueco central | `[-34,196,24,8]` | r 0..70, g 110..200, b 120..210 | 0.45 | 0.625 / 0.667 / 0.625 |
| 8 | profile | panel jugador izq cuerpo plano | `[-375,160,24,10]` | r 34..54, g 16..34, b 33..52 | 0.90 | 1.000 / 1.000 / 1.000 |
| 9 | profile | panel jugador der cuerpo plano | `[375,160,24,10]` | r 34..54, g 16..34, b 33..52 | 0.90 | 1.000 / 1.000 / 1.000 |
| 10 | profile | panel jugador izq rim teal interno | `[-711,0,4,10]` | r 10..70, g 50..160, b 60..170 | 0.35 | 0.750 / 1.000 / 0.750 |
| 11 | profile | burst VS borde naranja punta superior | `[0,80,12,8]` | r 160..255, g 60..160, b 0..80 | 0.55 | 0.802 / 0.786 / 0.812 |

Desviaciones respecto del nominal de P1a (documentadas en el contrato): el halo se mide en el
hueco central (el rect nominal `[0,236,20,6]` caia fuera del arco y el lateral queda tapado por
los paneles en profile); el rim del panel se mide con 4u de ancho (el rect de 6u mezclaba ink);
ambos se midieron sobre la compuesta antes de P2. Sin ajustes post-baseline.

### Re-medicion S1c — tipografia de marca (2026-12-27)

Baselines regeneradas (3 PNG de `powerups_profile`; `powerups_selector` x3 queda byte-identica:
el interior del selector no se dibuja en edit-mode) tras el rollout tipografico S1c: los 3 TMP
de `PvPPowerUps.unity` ("Player" `1619928936` 36pt, "Player 2" `2019718525` 36pt, "Vs"
`2108906710` 80pt) pasan a `MatchBallance Display SDF` Regular (`m_fontAsset` `{fileID:
11400000, guid: e8d387e46e6028b44be7d3f70cf99724, type: 2}`, `m_sharedMaterial` default de
marca `{fileID: 2606188074476775290, guid: e8d387e46e6028b44be7d3f70cf99724, type: 2}`,
`m_fontStyle 0` ya era 0), tamanos SIN retune. Los prefabs ungated `PowerUpsSelectorPanel.prefab`
(1106683360/7700000203/7700000213, 46pt) y `PowerUpSelector.prefab` (455658489810682547 "x6"
30pt) reciben el mismo swap. `expected_fields` congela `m_fontAsset` + `m_sharedMaterial` de
marca en los 3 TMP de escena. Re-medidos los 18 probes (54 evaluaciones: 14 "both" x 2 estados +
4 solo profile, x 3 tamanos) sobre las 6 baselines: todos PASS; minimo **0.565** (probe 5 @
1600x900, `min 0.45`); margen minimo +0.090 (probes 11/12 @1600x900 = 0.690 vs `min 0.60`).
No-1.000: 5/6 = 0.590/0.565/0.581, 11/12 = 0.719/0.690/0.691, 13/14 = 0.625/0.667/0.625, 17
(profile) = 0.750/1.000/0.750, 18 (profile) = 0.802/0.786/0.812; los demas 1.000.

Gate: `check_screen.py --screen powerups --captures` -> `CAPTURES checked (6/6 archivos | 2
estado(s) x 3 tamano(s))`, `RESULTADO PASS (0 hallazgos)`, exit 0.

Glifos (1900x900): "Player" 103x31 px (antes 97x32), "Player 2" 137x32 px (antes 126x32), "Vs"
84x74 px dentro del RT 200x50 (antes 88x74; desborde vertical pre-existente del glifo "Vs"
sobre el burst); el diff contra la baseline previa se limita a x 681..1229, y 421..478 en
1900x900 (nombres + Vs; paneles, avatares, halo, placa y burst identicos). Sin recorte en los 3
tamanos horizontales.

## Negativos (todos fallan como se espera; sandbox `Temp/powerups-neg/` con copia de
contrato/manifiesto/escena/build/piezas, `--root` del gate; archivos reales intactos)

| id | mutacion | resultado |
|---|---|---|
| N1 | GUID v1 BG.jpeg `ed2b35ab...` reinyectado en `BG` Image | exit 1, `WIRE-LEGACY` + `WIRE-SPRITE` + `INVARIANT-EXPECTED &1715925115` |
| N2 | GUID v1 BGProfile `72ed9a9c...` reinyectado en `Profile` Image | exit 1, `WIRE-LEGACY` + `WIRE-SPRITE` + `INVARIANT-EXPECTED &887745631` |
| N3 | `m_ReferenceResolution {x: 900, y: 1900}` en `1077409270` | exit 1, `INVARIANT-SCALER &1077409266` + `INVARIANT-EXPECTED` |
| N4 | sprite de `TitlePlate` Image `1975300004` cambiado a guid del halo | exit 1, `WIRE-SPRITE` + `INVARIANT-EXPECTED &1975300004` |
| N5 | probe 1 con rect `[0,445,10,10]` (fuera en 1950x900) | exit 1, `CAPTURE-PROBE ... falls outside the 1950x900 capture` |
| N6 | probe 7 (halo) con rango rgb `[0..5]^3` | exit 1, `CAPTURE-PROBE ... actual 0.000` (3 tamanos) |
| N7 | fresco `profile 1900x900` con rect verde 400x400 | exit 1, `CAPTURE-DIFF ... bad ratio 0.09404 | mean abs 7.685` |
| N8 | TMP `Vs` (`2108906710`) `m_text: VS` | exit 1, `INVARIANT-EXPECTED &2108906710: m_text` |
| N9 | copia restaurada | exit 0, `PASS` (0 hallazgos) |
| N10 | override de colapso reinyectado (768/Viewport/Content 0x0) | no lo ve el gate estatico (son `m_Modifications` de instancia): lo cubre el **smoke Play** — con los overrides el Viewport/Content colapsan a 0 y los 4 tiles no se ven; en el smoke real los 4 tiles se dibujan en fila 240x330 en Viewport 1560x400 (ver abajo) |

## Probe edit-mode via MCP (sin Play)

`execute_code` sobre `PvPPowerUps.unity` abierta y limpia (tras `AssetDatabase.Refresh` +
`ImportAsset` de escena/prefab; `dirty=False`, nunca `SaveScene`):

- `CanvasScaler`: referenceResolution 1900x900, match 0, ScaleWithScreenSize. `Canvas`:
  ScreenSpaceCamera, cam `Main Camera`, plane 100, order 1. `LetterBoxer` (reflexion): x 19, y 9,
  `DesignedAspectRatio`, onAwake/onUpdate true.
- `BG`: Image sprite `ui_powerups_backdrop_01`, raycastTarget false; `AspectRatioFitter`
  EnvelopeParent / 1.777778 / enabled; RT full-stretch.
- `Filter` Image enabled false; `m_Children` en orden: **RowHalo, TitlePlate, ShowProfile,
  PowerUpsSelectorPanel** (TitlePlate antes del prefab: si queda al final tapa el TMP H1).
- Sprites resueltos: TitlePlate `ui_powerups_title_plate_01` (840x150; pos (0,342)), RowHalo
  `ui_powerups_row_halo_01` (1400x420; (0,30)), VsBurst `ui_powerups_vs_01` (190x190; (0,0)),
  Profile / Profile (1) `ui_powerups_player_panel_01` (preserveAspect false, raycast false).
- `Title`: sprite `GameTitle`, raycast false, pos (-300,342), size 190x38 (hijo de `Canvas`).
- `ShowProfile`: RT 0/0 (full-stretch), hijos Scroll View, VsBurst, Text (TMP) Vs.
- `GridLayoutGroup`: Horizontal, MiddleCenter, celdas 700x400, spacing 50x150,
  FixedColumnCount 2. `Scroll View` Image disabled. `Viewport` RT anchors 0..1, size 0
  (desviacion necesaria: en la escena original estaba 0x0 y el Mask recortaba las cards).
- TMPs: `Vs` 80 bone-light (251,230,211) raycast false; `Player` y `Player 2` bone-light
  raycast false. Instancia `7700000300`: `GetPropertyModifications` en memoria solo muestra
  driven transforms transitorios (Page por AspectRatioFitter, Viewport/Handle por ScrollRect/
  Scrollbar) + Filter Image m_Enabled 0; el YAML en disco tiene **1 sola** modificacion
  (`2128185475 m_Enabled 0`) y 0 overrides de colapso.
- Escena `dirty=False`; consola sin errores nuevos; `git status` de `Assets/` sin cambios por
  abrir/leer.

## Invariantes del prefab restilado (ungated; probes grep sobre el YAML + lectura Unity)

`PowerUpsSelectorPanel.prefab`: CanvasScaler 1900x900; Page AspectRatioFitter 2.1111111
FitInParent; titulo TMP "Elegi tus power-ups" RT (80,342) 540x90, 46pt, bone-light rgba
4226208767, raycast 0, `m_text` intacto; PowerUpsSelector RT (0,30) 1560x400 con Image
deshabilitada; Scroll View/Viewport stretch; Content stretch horizontal (0,1)-(1,1) pivot
(0,1); GridLayout Flexible, Horizontal, MiddleCenter, padding 0, celdas 240x330, spacing 30x30;
pills Confirm `UISprite 10907` sliced naranja #F27211 mult 0.6 (+300,-330) 420x120 con "Listo"
46pt ink (r 0.1019608, g 0.03921569, b 0.05882353, rgba 436867071) y Cancel magenta #D21F5B
(-300,-330) 420x120 con "Volver" 46pt bone-light; ambos inactivos en prefab, Button
transition 1 / Sfx intactos; `Filter` RT full-stretch (para que el TMP caiga exacto sobre la
placa); 0 referencias a `1001ef0c...` (Btn_Friends). `PowerUpSelector.prefab`: card plum
#2D1A2B opaca sliced mult 0.5 + Button ColorTint; bola 176x176 en (0,28) preserveAspect 1;
disco seleccion Knob 10913 236x236 en (0,28) #6FC8C7 alpha .95; nuevos GOs `Badge` (Knob ink
alpha .85 58x58 en (84,130)) y `LabelStrip` (UISprite 10907 sliced bone #D6C6AB 196x40 en
(0,-116)); contador TMP 30pt bone-light en (84,130) 58x58, "x6" intacto; `m_Children` =
[seleccion, bola, Badge, LabelStrip, count]. Scripts/refs intactos. Unity carga ambos prefabs
sin errores y el Editor resuelve los valores (Page ratio 2.111111, grid Flexible 240x330,
pills con sprite built-in `Background` sliced, colores, Badge/LabelStrip, 5 hijos).

## Smoke Play (honesto: que se observo y que no)

Entorno: Editor en Play via prelude dev (`DevGame`; se abrio `Game.unity` y Play redirige a
`DevGame` por `DevScenePrelude`), desde `execute_code` en Play: `LoadScene("PvPPowerUps")`.
Game view del Editor: 900x1900 (portrait) -> la pantalla horizontal se ve como banda 19:9
centrada con matte del LetterBoxer (limitacion AD-15, 0 C#; en dispositivo landscape va a
pantalla completa).

Observado en Play:

- **Perfil** (`01_profile.png`): `ShowProfile` activo alpha 1.00; Canvas 1900x900 (layout
  horizontal real, `canvas.rect` 1900x900); paneles en x -375/+375 (en el canvas 1900x4011 de
  la vista portrait: `anchoredPosition.x` 575 / 1325 = centro +-375), "Player"/"Player 2"/"Vs".
  Nota de metodo: la ventana real de perfil dura `profileHoldSeconds` 1.2 s mas fades (mas corta
  que el round-trip MCP ~5-9 s); se verifico la secuencia real por lectura de estado
  (`showProfile` activo durante el hold y luego oculto, panel alpha 0 -> 1) y la captura de
  perfil se tomo re-mostrando `ShowProfileInLobby.ShowProfile()` (el mismo metodo que llama
  `PvPPowerUpsScreen`) con el panel oculto.
- **Selector** (`02_selector.png`): `ShowProfile` inactivo; `PowerUpsSelectorPanel` activo
  alpha 1.00; Page 1900x900; Viewport 1560x400; **4 tiles** (Joker/Ice/Lead/Ray: bolas
  BOLAS ESPECIALES[1..3], contadores x3/x3/x3/x2), `m_Children` = 5 (seleccion, bola, Badge,
  LabelStrip, count), celdas 240x330 en una fila (`anchoredPosition` x 375/645/915/1185, y
  -165, spacing 30, centradas en 1560); placa + logo + TMP H1 **"Elegi tus power-ups"** 46pt
  bone-light visible sobre la placa; halo visible; pills "Listo" (naranja, texto ink) y
  "Volver" (magenta, texto bone-light) activas. Con los 13 overrides de colapso el
  Viewport/Content quedaban 0x0 y estos tiles no se verian (N10).
- **Seleccion** (`03_tile_deselected.png`): click en el Button de tile 0 -> `imageSelected`
  pasa de activo a inactivo (disco teal desaparece) y el resto no cambia; segundo click lo
  reactiva (`sel0=True`).
- **Listo -> Game**: click en Confirm -> cierra botones, fade out 0.5 s, splash y
  `LoadScene("Game")`; escena activa `Game` (con LocalPvP="1", TutorialMode="", TutorialResume
  limpio por el codigo intacto de `PvPPowerUpsScreen`). Captura de esa transicion: no aplica.
- **Volver -> MainMenu**: segunda pasada `LoadScene("PvPPowerUps")` -> selector con 4 tiles ->
  click en Cancel -> escena activa `MainMenu` (sin escribir nada).
- **Lobby interino** (`04_lobby_interim.png`): `LoadScene("Lobby")` en Play: canvas 900x1900
  (aun portrait), prefab heredado activo; Page 900x426 centrada, 4 tiles en fila 1050u de
  ancho dentro de 900u -> los tiles extremos se recortan en los bordes y las pills quedan fuera
  de pantalla (x +-300 + 210 > 450). `Lobby.unity` byte-identico a main; estado interino
  aceptado y coordinado para el change lobby. Consola durante Lobby: 1 excepcion
  `Service Commander.ICommandQueue not found` (servicio no compuesto por el prelude dev al
  cargar Lobby directo; no proviene de este change). Lobby auto-avanza a Game (~5 s) como en
  matching.
- Salida de Play: Editor en edit mode con `PvPPowerUps.unity` activa y `dirty=False`; sin
  cambios en `Assets/`.

No ejercitado en el smoke (honesto): ruta completa Login -> MainMenu -> Play PvP (requiere
servicios de login/backend; se entro por el prelude dev + load directo, como matching); SFX de
seleccion (SfxControllerClick/SfxPowerUpSelect no audibles en MCP); lock de orientacion
fisico (AD-15); 5ta carta shell (no configurada en AllPowerUps.asset).

## Limitaciones declaradas

- **0 C# runtime (AD-15)**: sin `Screen.orientation = LandscapeLeft`; layout horizontal por
  CanvasScaler 1900x900 match 0 + LetterBoxer x19 y9; en vista portrait se ve la banda 19:9
  centrada (ver smoke). Follow-up manual por change de escena.
- **Interior del selector fuera de baselines (AD-2)**: el prefab instanciado tiene CanvasGroup
  alpha 0, tiles runtime y Confirm/Cancel inactivos; las baselines cubren backdrop, placa +
  logo, halo y perfil VS. El prefab restilado es ungated: se cubre por invariantes YAML +
  probes grep + smoke Play con capturas.
- **4 vs 5 cartas (AD-16)**: `AllPowerUps.asset` lista 4 power-ups (Joker, Lead, Ray, Ice); el
  shell existe pero no esta configurado. La grilla Flexible admite 5; hoy 0..4 tiles.
- **Lobby interino (AD-14)**: `Lobby.unity` embebe el mismo prefab y no se toca; hereda el
  selector horizontal recortado dentro de su canvas portrait hasta el change lobby.
- **Fila alineada arriba**: el `ScrollRect` clampa `Content` a la parte superior del Viewport
  400 -> centros y 65 (no 30); ver contrato § Desviaciones.
- **TitlePlate antes del prefab**: `Filter.m_Children` = [RowHalo, TitlePlate, ShowProfile,
  prefab RT]; con la placa al final el TMP H1 del prefab quedaba oculto (corregido en P3).
- **Viewport de ShowProfile**: `2106955472` pasa de 0x0 (escena original) a full-stretch para
  que el Mask no recorte las cards.
- **Concepto horizontal compuesto**: referencia `v39/powerups_horizontal_concept.png` (profile)
  y `powerups_horizontal_concept_selector.png` (selector); el jpg vertical `v13/powerups.jpg`
  solo aporta lenguaje visual.

## Regresiones finales

- `python tools/art/selftest_screen_kit.py` -> **43/43**.
- `python tools/art/check_screen.py --screen <s> [--captures]` para splash, login, mainmenu,
  ballpass, store, victory, defeat, partida, configuracion, instrucciones, matching y powerups
  -> **PASS** en estatico; con capturas frescas recien capturadas via `Capture(<s>, false,
  null)` las 11 pantallas previas dieron 33 PNG frescos byte-identicos a sus baselines (0
  drift) y powerups 6/6 identicos (0.00%).
- `python tools/art/audit_art_manifest.py` -> **4 violaciones / 2 reglas** (FORMAT-JPG 3,
  MODE-TARGET 1), ORPHAN **23** (22 + `ui_menu_btn_friends_01`), PX 6/6 sin drift; sin
  ORPHAN-STALE.
- `python tools/art/selftest_art_gates.py` -> **25 casos / 4 hallazgos** (baseline).
- `python tools/art/check_placeholder_wiring.py` -> PASS (0 hallazgos); `--plan` -> PASS.
- `python tools/art/check_placeholders.py` -> 33 GENERATED, 3 bloqueadas; 36 filas; 2 hallazgos
  preexistentes (`game_board_zone_veil_01` RGB vs RGBA); sin filas de powerups.
- `python tools/art/check_capture_diff.py --verify-manifest` -> PASS (manifiesto 1/1).
- `git diff` acotado a Affected Areas (+ prefabs de power-ups, contrato, piezas, waves
  v39/v40/v41-verify, baselines/README/smoke, docs de retiro, `assets/Art/UI/PowerUps`); 0
  cambios de C#, 0 cambios en kit, 0 cambios en `Lobby.unity`/`MainMenu.unity`/otros prefabs y
  `Assets/Scripts` (0 archivos).

## Wave de verificacion

`Docs/art/evidence/concepts/v41-verify/` (`?v=41` en `concepts/index.html`):
`powerups_profile_1900x900.jpg` (520x246), `powerups_profile_1600x900.jpg` (520x293),
`powerups_profile_1950x900.jpg` (520x240), `powerups_selector_1900x900.jpg`,
`powerups_selector_1600x900.jpg`, `powerups_selector_1950x900.jpg`,
`powerups_play_profile.jpg`, `powerups_play_selector.jpg`,
`powerups_play_tile_deselected.jpg`, `powerups_play_lobby_interim.jpg` (520x1098) +
`index.html`.
