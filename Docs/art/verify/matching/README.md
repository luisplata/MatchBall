# Matching — gate de captura vertical (1 estado, kit v1.4, escena Matching.unity)

Change: **matching-pve** (`matching`, P3; corrige el layout horizontal del change `matching` —
waves v36/v37/v38-verify). Matching es PvE-only y se compone en **VERTICAL** segun el concepto
aprobado `Docs/art/evidence/concepts/v13/matching.jpg` (562x1000).
Target: `Assets/Scenes/Matching.unity` (escena, modo v1.2; 71 docs; 14 docs editados en P2,
0 agregados/quitados).
Contrato: `Docs/art/screens/matching.md` (bloque `capture`: 3 tamanos verticales, 1 estado,
diff 16/0.005/2.0, 12 probes; 7 piezas, 7 nodos, 71 `preserve_docs`, 36 docs en
`expected_fields`, `canvases` scaler `[900, 1900, 0]`).
Herramienta: `Assets/Editor/ArtContract/UiScreenCapture.cs` (**sin cambios de C#**; kit v1.4 =
probes en espacio de canvas derivados de `invariants.canvases[0].scaler`; **0 cambios de kit**,
`selftest_screen_kit.py` 43/43).
Gate: `python tools/art/check_screen.py --screen matching --captures`.

Baselines congelados: `Docs/art/verify/matching/capture/` (3 PNG RGBA):
`matching_search_900x1900.png` (sha256 `632ff98ff0224a89bd779d4cde4c67639a9ffbc676840919a38db18dc82eed47`),
`matching_search_900x1600.png` (`4ec543f7817cc107208ff8c5eff050010eba592703a95a98f9617f90c2cdfc1b`),
`matching_search_900x1950.png` (`7fcb2c8d213cb8b3f74f2e497f697419456862e909cf568d5f0adad7cef9f0f8`).
Capturas frescas: `Temp/screen-captures/matching/` (ignorado por git). Sin hashes de captura en
el contrato (DRL-4): la evidencia es tolerancia de diff + probes. Las 3 baselines horizontales
(`matching_search_{1900x900,1600x900,1950x900}.png`) se borraron en P3a.

## Metodo (kit v1.4: escena vertical, probes en espacio de canvas del contrato)

1. `check_screen.py` v1.4 deriva el espacio de probes de `invariants.canvases[0].scaler =
   [refW, refH, match]`: `s = W/refW` (match 0), `H/refH` (match 1) o
   `(W/refW)^(1-m)*(H/refH)^m`; `left = round(W/2 + (x - w/2)*s)`, `top = round(H/2 - (y + h/2)*s)`,
   derecha/abajo simetricos. Para matching `[900, 1900, 0]` y `W = 900`: `s = 900/900 = 1.000`
   en los 3 tamanos, `box = (450 + x - w/2, H/2 - y - h/2, 450 + x + w/2, H/2 - y + h/2)`; todos
   los probes caen dentro de `+-450, +-800` (zona segura 900x1600). `screen_contract.py` valida
   el scaler (`w > 0, h > 0, match 0..1`). C# sin cambios: `UiScreenCapture` renderiza cualquier
   `WxH` declarado y el `CanvasScaler` de la escena (900x1900 match 0) gobierna el layout;
   `LetterBoxer` no corre en edit-mode (`cam.rect` 0,0,1,1).
2. `UiScreenCapture.Capture("matching", baseline, null)` (flujo escena v1.2, intacto): abre
   `Matching.unity` desde disco, aplica el estado `matching_search` (`show [1077409266,
   42185616]`, `hide []`; todo activo en edit-mode), por tamano crea RenderTexture `WxH`
   enlazada a la camara `1031605171` (ScreenSpaceCamera), `ForceUpdateCanvases`, rebuild,
   verifica `AspectRatioFitter` activos (backdrop `1877200051` `EnvelopeParent`, ratio
   0.5625 = 1080/1920; el rect del BG mide exactamente el canvas escalado) y `camera.Render()`
   -> `ReadPixels` -> PNG `<state>_<W>x<H>.png`. Nunca `SaveScene`.
3. El fondo `BG` full-stretch + fitter `EnvelopeParent` (0.5625) cubre cada tamano con recorte
   lateral en las proporciones mas altas: en 900x1600 el backdrop 1080x1920 encaja exacto
   (900x1600, 1.2 px fuente por unidad de canvas); en 900x1900 el rect del BG mide
   1068.75x1900 (1.010526 px fuente/u; recorte lateral 84.4 px por lado -> se ve el 84.2% del
   ancho); en 900x1950 el rect mide 1096.875x1950 (0.984615 px fuente/u; recorte 98.4 px por
   lado -> 82.1%). El contenido (x `-421..421`, y `-420..772`: anillos/VS en y `234..574`,
   halo y loader en `(0,0)`, pill en `-420..-264`, TMP 700x130 en `(0,638)`, Title 302x56 en
   `(0,744)`) cae siempre dentro de la zona segura comun `900x1600` (x `+-450`, y `+-800`;
   margen minimo 29 horizontal y 28 vertical).

### Commands

```bash
# En el Editor abierto (Unity 6000.3.10f1) via Unity MCP execute_code:
#   DarkVoid.ArtContract.UiScreenCapture.Capture("matching", true, null)   -> baseline (exit 0)
#   DarkVoid.ArtContract.UiScreenCapture.Capture("matching", false, null)  -> frescas (exit 0)
# Alternativa batch (pipeline §8):
Unity.exe -batchmode -quit -executeMethod DarkVoid.ArtContract.UiScreenCapture.BatchCaptureScreen \
    -uiScreen matching -uiScreenBaseline
Unity.exe -batchmode -quit -executeMethod DarkVoid.ArtContract.UiScreenCapture.BatchCaptureScreen \
    -uiScreen matching

# Gate (estatico + capturas):
python tools/art/check_screen.py --screen matching --captures
```

Resultados de esta corrida (via MCP `Capture`, Editor abierto con `Matching.unity` limpia):
baseline = **0** (`PASS (3 capturas, 0 fallos)`), fresh = **0**; los 3 PNG frescos quedaron
**byte-identicos** a los baselines (mismos sha256; `check_screen --captures` = **PASS**, 3/3
archivos, diff 0.00% en los 3, 12/12 probes en los 3 tamanos). Sin `FITTER-NOT-UPDATED` ni PNG
uniformes. No hizo falta relanzar el Editor ni usar batch en este change.

## Estado y tamanos

| Estado | Que muestra (edit mode) | Baselines |
|---|---|---|
| `matching_search` | Backdrop `ui_matching_backdrop_vertical_01` full-bleed (Layer candidato A, EnvelopeParent 1080/1920 = 0.5625), logo `GameTitle` (0,744) 302x56, TMP vivo "LOOKING\nFOR RIVAL" (0,638) 700x130 bone-light 46, `RingLeft` (-251,404) 340x340 (magenta), `RingRight` (251,404) 340x340 (teal), `VsBurst` (0,404) 150x150 (sin letras), `SearchHalo` (0,0) 448x320 (halo vertical), `Loading` (0,0) 230x230 (loader orbital 3 dots), `CancelPill` (0,-342) 424x156; velo dim `Filter` Image deshabilitado; sin arte v1 ni piezas horizontales | `matching_search_{900x1900,900x1600,900x1950}.png` |

| Tamano | Canvas visible (match 0, s 1.000) | BG rect (fitter) | Probes (12) |
|---|---|---|---|
| `900x1900` (authoring, 9:19) | 900 x 1900 | 1068.75 x 1900 (recorte 84.4/side) | 12/12 PASS |
| `900x1600` (9:16, safe core) | 900 x 1600 | 900 x 1600 (encaje exacto) | 12/12 PASS |
| `900x1950` (9:19.5) | 900 x 1950 | 1096.875 x 1950 (recorte 98.4/side) | 12/12 PASS |

## Que muestran las baselines (inspeccion visual vs `v13/matching.jpg`)

- 900x1600 (encaje exacto, concepto 562x1000): backdrop full-bleed con ground plum oscuro y
  columna central libre (blob 0.000; mean (38.0,5.5,36.4) sobre la ventana 900x1600) + splats
  magenta/naranja/teal/plum en bordes y 4 esquinas (arriba-izq plum-rosa, arriba-der naranja,
  abajo-izq teal, abajo-der magenta/teal); logo `MATCHBALLANCE` arriba-centro; TMP "LOOKING /
  FOR RIVAL" en dos lineas bone-light debajo del logo (unico texto; sin texto inventado); cadena
  de jugadores: anillo magenta a la izquierda (-251,404) y anillo teal a la derecha (251,404) con
  discos plasma abstractos en el interior; `VsBurst` naranja/ink centrado entre ambos a la misma
  altura (sin letras "VS"); debajo el halo vertical de crescentes bone/gris/teal + polvo de dots
  con el loader orbital de 3 dots (teal arriba, mint abajo-izq, cream abajo-der) y aro teal fino
  en el centro (0,0); pill glossy hot-magenta con barra placeholder bone abajo-centro (0,-342).
  Layout vertical fiel al concepto v13 (mismas piezas/posiciones relativas; el concepto trae
  "VS" horneado y los 3 dots en fila horizontal: desviaciones declaradas). Nada de
  `BG_Search_Single.jpeg`, `Loader anim.png` ni las piezas horizontales backdrop_01/halo_01/
  cancel_pill_01.
- 900x1900: mismo layout centrado (s 1.000); el backdrop (fitter EnvelopeParent) recorta
  ~84.4 px por lado (el naranja superior-der queda casi fuera del area visible; el blob
  plum-rosa sup-izq se recorta en el borde); el contenido mantiene su tamano en canvas.
- 900x1950: mismo layout; el backdrop recorta ~98.4 px por lado; el pill queda a 28 unidades
  del borde inferior del safe core (sin overflow).
- Fondo/contraste: ground medido (34..39, 5..8, 30..37) (plum muy oscuro; el rango nominal
  (32..80, 10..50, 30..85) era mas claro); magenta de anillo (247,51,108); teal de anillo
  (40,206,214); VS naranja (177,85,20); halo crescente bone (189,165,160); pill (228,13,74);
  barra bone (251,230,211).

## Probes (12) y afinado P3

Rect en unidades de canvas centradas; pixel con `s = W/900 = 1.0`. Fraccion = 900x1900 /
900x1600 / 900x1950.

| # | Que | rect | rgb | min | fraccion baseline (1900 / 1600 / 1950) | estado |
|---|---|---|---|---|---|---|
| 1 | backdrop ground arriba-izq | `[-260,640,24,16]` | r 28..48, g 2..12, b 24..46 | 0.90 | 1.000 / 1.000 / 1.000 (38,6,37 / 34,6,31 / 37,6,37) | rango re-medido (nominal r 32..80, g 10..50, b 30..85) |
| 2 | backdrop ground arriba-der | `[260,640,24,16]` | r 28..48, g 2..12, b 24..46 | 0.90 | 1.000 / 1.000 / 1.000 (37,6,37 / 38,6,36 / 37,6,37) | rango re-medido |
| 3 | backdrop ground abajo-centro | `[0,-600,24,16]` | r 28..48, g 2..12, b 24..46 | 0.90 | 1.000 / 1.000 / 1.000 (39,6,36 / 36,6,32 / 38,5,36) | rango re-medido |
| 4 | backdrop splat superior (blob plum-rosa sup-izq) | **`[-375,745,20,14]`** | **r 65..240, g 10..95, b 60..170** | **0.80** | 1.000 / 0.979 / 1.000 (102,41,97 / 113,30,84 / 102,43,99) | rect+rango+min (nominal naranja `[-380,720]`: 0.000 en 1950 y 0.000/0.317 en 1900/1600; el naranja sup-der queda fuera del safe core en 1900/1950) |
| 5 | backdrop splat inferior (blob magenta abajo-centro) | **`[160,-728,30,20]`** | r 190..255, g 0..90, b 50..150 | 0.90 | 1.000 / 1.000 / 1.000 (238,5,90) | rect+min (nominal `[380,-720]`: 0.000 en 1900/1950, solo 1600 tenia magenta) |
| 6 | anillo izq banda magenta (r155) | `[-251,559,16,10]` | r 215..255, g 18..85, b 78..135 | 0.90 | 1.000 / 1.000 / 1.000 (247,51,108) | sin cambio (centro -251,404) |
| 7 | anillo der banda teal (r155) | `[251,559,16,10]` | r 12..72, g 175..235, b 185..245 | 0.90 | 1.000 / 1.000 / 1.000 (40,206,214) | sin cambio (centro 251,404) |
| 8 | VS borde naranja punta sup | `[0,471,12,8]` | r 185..255, g 85..165, b 0..50 | 0.55 | 0.635 / 0.635 / 0.635 (177,85,20) | rect/rango sin cambio; min 0.55 confirmado |
| 9 | halo crescente bone grueso izq | **`[-158,55,12,8]`** | r 120..230, g 110..210, b 120..220 | **0.80** | 0.979 / 0.979 / 0.979 (189,165,160) | rect+min (nominal `[-158,20,12,8]`: 0.344, caia entre las dos bandas del crescente; movido a y 55) |
| 10 | loader dot teal superior | `[0,92,10,10]` | r 0..65, g 135..205, b 140..205 | 0.70 | 0.850 / 0.850 / 0.850 | sin cambio (dot (0,92) r 14) |
| 11 | pill magenta cuerpo | `[-150,-342,30,16]` | r 195..255, g 0..65, b 45..115 | 0.90 | 1.000 / 1.000 / 1.000 (228,13,74) | sin cambio |
| 12 | pill barra bone | `[0,-362,50,12]` | r 225..255, g 205..250, b 185..240 | 0.90 | 1.000 / 1.000 / 1.000 (251,230,211) | sin cambio (barra 240x58 centro (0,-362)) |

Cambios respecto del nominal de P1a: probes 1-3 rango + min; probe 4 rect/rango/min; probe 5
rect + min; probe 9 rect + min; probe 8/10 min confirmados. Documentados en el contrato
(§ Desviaciones).

### Re-medicion S1c — tipografia de marca (2026-12-27)

Baselines regeneradas (3 PNG) tras el rollout tipografico S1c: el unico TMP de `Matching.unity`
(`141010822`, "LOOKING\nFOR RIVAL" 46pt) pasa a `MatchBallance Display SDF` Regular
(`m_fontAsset` `{fileID: 11400000, guid: e8d387e46e6028b44be7d3f70cf99724, type: 2}`,
`m_sharedMaterial` default de marca `{fileID: 2606188074476775290, guid:
e8d387e46e6028b44be7d3f70cf99724, type: 2}`, `m_fontStyle 0` ya era 0), tamano SIN retune.
`expected_fields` congela `m_fontAsset` + `m_sharedMaterial` de marca. Re-medidos los 12 probes
sobre las 3 baselines nuevas (`min_fraction` por probe): todos PASS; minimo **0.635** (probe 8,
`min 0.55`, margen +0.085); no-1.000: probe 4 @1600x900 = 0.979, 8 = 0.635, 9 = 0.979, 10 =
0.850; los demas 1.000.

Gate: `check_screen.py --screen matching --captures` -> `CAPTURES checked (3/3 archivos | 1
estado(s) x 3 tamano(s))`, `RESULTADO PASS (0 hallazgos)`, exit 0.

Glifos (900x1900): bloque "LOOKING / FOR RIVAL" 228x84 px (antes 233x84) en el RT 700x130 en
(0,638); el diff contra la baseline previa se limita a x 333..568, y 268..355 (solo el texto;
logo, anillos, loader y pill identicos). Sin recorte en los 3 altos.

## Negativos (todos fallan como se espera; copias restauradas)

### Estaticos (P2; sandbox `Temp/matching-neg/` con `--root`, copia de contrato/manifiesto/ledger/
escena/piezas/rasters)

| id | mutacion | resultado |
|---|---|---|
| N1 | GUID v1 `8e58f547d6d6e0546beaf0c1c368b80a` reinyectado en la escena | exit 1, `WIRE-LEGACY` |
| N2 | `m_ReferenceResolution {x: 900, y: 1700}` en `1077409270` | exit 1, `INVARIANT-SCALER &1077409266` + `INVARIANT-EXPECTED &1077409270` |
| N3 | sprite de `SearchHalo` Image `1877200034` cambiado al guid de RingRight | exit 1, `WIRE-SPRITE ui_matching_halo_vertical_01@1877200031` + `INVARIANT-EXPECTED &1877200034` |
| N4 | `m_text` de TMP cambiado a `'SEARCHING` | exit 1, `INVARIANT-EXPECTED &141010822: m_text` |
| N5 | `LetterBoxer` `x 19 / y 9` (swap) | exit 1, `INVARIANT-EXPECTED &1031605174: x/y` |
| N6 | `m_AspectRatio 1.7777778` en el fitter | exit 1, `WIRE-FITTER-RATIO ui_matching_backdrop_vertical_01@1877200051` + `INVARIANT-EXPECTED &1877200051` |
| N7 | fila horizontal `ui_matching_backdrop_01.png` re-agregada al ledger | exit 1, `ASSET-LEDGER-STALE` |
| N8 | copia restaurada del sandbox | exit 0, `PASS` (0 hallazgos) |

### De captura (P3; sandbox `Temp/matching-neg/` con `--captures --fresh --baseline`)

| id | mutacion | resultado |
|---|---|---|
| NC1 | probe extra `[0,805,10,10]` (fuera del safe core) | exit 1, `CAPTURE-PROBE ... NC1 fuera del safe core: rect [0, 805, 10, 10] falls outside the 900x1600 capture` |
| NC2 | probe 6 (anillo izq) con rango negro `[0,0]` | exit 1, `CAPTURE-PROBE ... anillo izq banda magenta ... actual 0.000` (3 tamanos) |
| NC3 | fresco `900x1900` mutado con rect verde 400x400 | exit 1, `CAPTURE-DIFF ... bad ratio 0.09404 | mean abs 7.800` |
| NC4 | copia restaurada del sandbox | exit 0, `PASS` (0 hallazgos) |

## Probe edit-mode via MCP (sin Play, nunca SaveScene)

`execute_code` sobre `Matching.unity` cargada via MCP y limpia:

- `Canvas`: ScreenSpaceCamera, camara `Main Camera`, plane 100, sortingOrder 1 (root, 6
  componentes: RectTransform, Canvas, CanvasScaler, GraphicRaycaster, PlayableDirector,
  AudioSource). `CanvasScaler`: ScaleWithScreenSize, referenceResolution **900x1900**, match 0,
  screenMatchMode MatchWidthOrHeight. `GraphicRaycaster`: ignoreReversedGraphics true,
  blockingObjects None. Canvas RT 900x1900.
- `LetterBoxer` (en `Main Camera`): referenceMode 0, **x 9, y 19**, onAwake 1, onUpdate 1.
- `BG` Image: sprite `ui_matching_backdrop_vertical_01`, raycastTarget false, type 0,
  preserveAspect true, color blanca; `AspectRatioFitter`: EnvelopeParent / **0.5625** /
  enabled; RT anchors (0,0)-(1,1), pos (0,0), pivot .5; el fitter aplica el rect **1068.75 x
  1900** sobre el canvas de edit-mode 900x1900 (recorte lateral 84.4/side, coincide con la
  baseline 900x1900).
- `Filter` Image: enabled false (color 0,0,0,0.588). `Panel` activo; `m_Children` en orden:
  SearchHalo, Loading, RingLeft, RingRight, VsBurst, CancelPill, Text (TMP).
- Sprites resueltos con tamano y rect exactos: SearchHalo `ui_matching_halo_vertical_01`
  (448x320; (0,0)), Loading `ui_matching_loader_01` (230x230; (0,0)), RingLeft
  `ui_matching_ring_left_01` (340x340; (-251,404)), RingRight `ui_matching_ring_right_01`
  (340x340; (251,404)), VsBurst `ui_matching_vs_01` (150x150; (0,404)), CancelPill
  `ui_matching_cancel_pill_vertical_01` (424x156; (0,-342)); todos raycastTarget false,
  activos, preserveAspect true, color blanca, anchors .5/.5, pivot .5.
- TMP: texto `LOOKING\nFOR RIVAL`, fontSize 46, color RGBA(0.984, 0.902, 0.827, 1.000)
  (bone-light), raycastTarget false, pos (0,638), sizeDelta (700,130), alineacion
  Center/Middle, material LiberationSans SDF. Title: sprite `GameTitle`, raycastTarget false,
  pos (0,744), size (302,56).
- `MatchingScene` (en `Rules`): `loading_panel` = Panel, `loading_icon` = Loading,
  `rotationSpeed` = 200, `isMatching` = False.
- Escena dirty=False; 0 errores de consola durante la carga/inspeccion (2 warnings
  preexistentes CS0618 `ArtMetaMigrator.cs`); `git status` de `Assets/` sin cambios por el
  probe. Nota: el prefab `transition` (instancia `1380429308`) trae su propio Canvas 900x1900
  ScreenSpaceOverlay con scaler 900x1900 (stage del `CapturePrefab`, ajeno a este contrato).

## Smoke Play (honesto: que se observo y que no)

Ruta usada (precedente dev prelude, sin login real): `Tools/MatchBall/Dev/Play From Prelude`
(`Assets/Editor/Dev/DevScenePrelude.cs` + `DevGameBootstrap.cs`, ya en el repo) -> Enter Play
con el prelude `DevGame` -> Game con servicios compuestos (ServiceLocator/transicion/ads
stub) -> desde `execute_code` en Play: `SceneManager.LoadScene("Matching")`.

Observado en Play (edit mode Play, `isPlaying=True`; traza de `realtimeSinceStartup` tomada con
`execute_code` cada ~0.3 s):

- `LoadScene("Matching")` justo antes de t=48.64: escena `Matching` activa en t=48.64 con
  `Panel` inactivo (splash/interstitial) y `Panel` activo (`ShowLoadingIcon`) en t=49.88. `Canvas` real
  ScreenSpaceCamera: `canvas.rect` **900x1900** == `pixelRect` 900x1900 (Game view portrait
  900x1900), `camera.rect` (0,0,1,1) -> **vertical full-bleed, sin banda 19:9 ni matte**
  (LetterBoxer x9 y19 = 9:19 encaja exacto en la vista); scaler (900,1900) match 0,
  scaleFactor 1. `BG` rect 1068.75x1900 con sprite `ui_matching_backdrop_vertical_01`.
- Hijos de Panel en orden: SearchHalo `ui_matching_halo_vertical_01` (0,0), Loading
  `ui_matching_loader_01` (0,0), RingLeft (340x340, -251,404), RingRight (340x340, 251,404),
  VsBurst (150x150, 0,404), CancelPill (424x156, 0,-342), Text (TMP) "LOOKING/FOR RIVAL"
  46pt (0,638).
- `Loading` (loader orbital) rota sobre z a **~200 grados/s** centrado en su RT 230x230 en
  (0,0): muestras `localEulerAngles.z` 174.7 -> 234.6 -> 293.3 -> 354.9 -> 53.5 -> 114.6 ->
  173.4 -> 235.4 (~60 grados cada ~0.30 s; 174.7 -> 234.6 = 59.9 grados en 0.30 s = 199.7
  grados/s); se congela en 296.1 al terminar el loop (t=56.2). `rotationSpeed 200`, sin C#.
- **Auto-avance intacto**: el loop de `MatchingScene` (`h.timeSinceStart > 5`) corta y el
  loader queda congelado en 296.1 desde t=56.2; luego `ShowSplashScreen` y `LoadScene(4)`:
  escena `Lobby` activa en t=58.27 (~8.4 s desde `Panel` activo en t=49.88 = loop + splash/
  transicion). Sin intervencion; `Match()` sigue sin caller.
- Captura real de Play (`ScreenCapture`, 900x1900, Game view portrait):
  `Docs/art/verify/matching/play-smoke/01_matching.png` (sha256
  `ebdbacf40dfc5359c43f97263c4eb24fd406ebc162fc8b84854a89f11ca2ab4c`), pedida en t=51.60 con
  `Panel` activo y loader girado (~150 grados): se ve la pantalla vertical completa a pantalla
  completa (backdrop, logo MATCHBALLANCE, TMP "LOOKING FOR RIVAL", anillos magenta/teal, VS sin
  letras, halo + loader girado, pill) sin matte negro; fila superior con color (no hay banda).
- Consola durante Play: ruido conocido del prelude dev al cargar escenas directo
  (2 x `Exception: Service Commander.ICommandQueue not found`, ya observado en los smokes de
  lobby/powerups, ajeno a este change, 0 C#) + warnings `MCP-FOR-UNITY: Suppressed duplicate
  command resent on a new connection` del bridge MCP; sin otros errores.
- Salida de Play: `manage_editor stop`; Editor en edit mode con `Matching.unity` activa y
  `dirty=False`, `timeScale=1`; `git status` de `Assets/` sin cambios. `CiBuild.cs.meta` ya
  estaba trackeado en main (6919b1e; sin cambios espurios).

No ejercitado en el smoke (honesto): ruta completa Login -> MainMenu -> Play
(`tutorialCompleted=true`) -> Matching (requiere backend de login; se entro por prelude dev +
load directo, como matching/lobby/powerups); interstitial real de ads (stub del prelude); tap en
la pill de cancelar (no tiene handler: `MatchingScene.Match()` sin caller; limitacion
declarada); orientacion fisica del dispositivo (la pantalla vertical coincide con el default
portrait, sin lock C#); el paso posterior Lobby -> Game no se forzo en esta corrida.

## Limitaciones declaradas

- **VS sin letras**: se reusa `ui_matching_vs_01` (burst ink/naranja + slashes, sin texto); el
  concepto v13 trae "VS" horneado; la regla prohibe texto nuevo y no hay TMP nuevo.
- **Loader orbital de 3 dots**: se reusa `ui_matching_loader_01` (3-fold simetrico sobre r 92
  + aro r 100) en `(0,0)`; el concepto muestra los 3 dots en fila horizontal, que no es
  simetrica al rotar.
- **Pill de cancelar decorativa**: sin `Button` ni `onClick`, raycast 0; `Match()` sin caller.
  Matching avanza solo (~5 s) hacia Lobby; no hay handler de cancelar.
- **TMP multilinea**: `m_text` es multilinea en YAML; `expected_fields` congela la primera
  linea (`"'LOOKING"`) y `preserve_docs` + captura cubren el resto. Sin placa de titulo (el
  concepto no tiene): Title es el logo compartido `GameTitle` 302x56 en (0,744).
- **0 C# / 0 kit**: sin lock de orientacion (coherente con el default portrait); el kit v1.4
  queda intacto (43/43 selftests).
- **Supersede**: las 3 piezas horizontales retiradas (backdrop_01/halo_01/cancel_pill_01)
  conservan PNG/`.meta`/`src/`/`approved/` como historia sin referencia (audit ORPHAN 23 sin
  cambios). Las 4 piezas cuadradas se reusan con mismo id/px/GUID/sha/aprobacion v37.
- **Captura edit-mode**: no ejerce LetterBoxer ni orientacion de dispositivo (solo el layout
  de canvas vertical); el backdrop se recorta lateralmente en 900x1900/900x1950 por el fitter
  EnvelopeParent (el naranja superior-der del candidato A queda casi fuera del area visible).

## Regresiones finales

- `python tools/art/selftest_screen_kit.py` -> **43/43** (sin cambios de kit).
- `python tools/art/check_screen.py --screen <s> [--captures]` para splash, login, mainmenu,
  ballpass, store, victory, defeat, partida, configuracion, instrucciones, lobby, powerups y
  matching -> **PASS** en estatico y con capturas frescas capturadas via
  `Capture(<s>, false, null)` (63 PNG frescos byte-identicos a sus baselines en las 13
  pantallas: 3+3+3+3+3+3+3+3+12+12+6+6+3; 0 drift).
- `python tools/art/audit_art_manifest.py` -> **4 violaciones / 2 reglas** (FORMAT-JPG 3,
  MODE-TARGET 1), ORPHAN **23**, PX 6/6 sin drift; sin ORPHAN-STALE para los 2 retirados v1.
- `python tools/art/selftest_art_gates.py` -> **25 casos / 4 hallazgos** (baseline).
- `python tools/art/check_placeholder_wiring.py` -> PASS (0 hallazgos); `--plan` -> 0 hallazgos.
- `python tools/art/check_placeholders.py` -> 33 GENERATED, 3 bloqueadas; 36 filas; 2 hallazgos
  preexistentes (`game_board_zone_veil_01` RGB vs RGBA), sin filas de matching.
- `python tools/art/check_capture_diff.py --verify-manifest` -> PASS; `build_screen.py --screen
  matching --dry-run` -> 0 writes (manifest unchanged, ledger unchanged).
- `git diff` acotado a Affected Areas del change (contrato matching + build manifest, fuentes/
  rasters/approved matching, 3 PNG+meta nuevos en Assets/Art/UI/Matching, 3 filas del ledger
  UI, Matching.unity 14 docs, baselines/README/play-smoke verify matching, waves v45 y v46-verify
  + indice); **0 cambios de C#, 0 cambios de kit, 0 otras escenas/contratos/prefabs**.

## Wave de verificacion

`Docs/art/evidence/concepts/v46-verify/` (`?v=46` en `concepts/index.html`):
`matching_search_900x1900.jpg` (520x1098), `matching_search_900x1600.jpg` (520x924),
`matching_search_900x1950.jpg` (520x1127) y `matching_play_smoke.jpg` (520x1098, desde
`play-smoke/01_matching.png`) + `index.html` + `reuse-notes.md`.
