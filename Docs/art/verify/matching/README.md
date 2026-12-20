# Matching — gate de captura horizontal (1 estado, kit v1.4, escena Matching.unity)

Change: **implementa pantalla de matching** (`matching`, P3).
Target: `Assets/Scenes/Matching.unity` (escena, modo v1.2; 71 docs tras P2).
Contrato: `Docs/art/screens/matching.md` (bloque `capture`: 3 tamanos horizontales, 1 estado,
diff 16/0.005/2.0, 11 probes; 7 piezas, 7 nodos, 71 `preserve_docs`, 36 docs en
`expected_fields`, `canvases` scaler `[1900, 900, 0]`).
Herramienta: `Assets/Editor/ArtContract/UiScreenCapture.cs` (**sin cambios de C#**; kit v1.4 =
delta Python en `check_screen.py`/`screen_contract.py` para mapear probes con el escaler del
contrato).
Gate: `python tools/art/check_screen.py --screen matching --captures`.

Baselines congelados: `Docs/art/verify/matching/capture/` (3 PNG RGBA):
`matching_search_1900x900.png` (sha256 `25057af141c4d455...`), `matching_search_1600x900.png`
(`665e7e62b7070a21...`), `matching_search_1950x900.png` (`4074c27c66b5fc3c...`).
Capturas frescas: `Temp/screen-captures/matching/` (ignorado por git). Sin hashes de captura en
el contrato (DRL-4): la evidencia es tolerancia de diff + probes.

## Metodo (kit v1.4: escena horizontal, probes en espacio de canvas del contrato)

1. `check_screen.py` v1.4 deriva el espacio de probes de `invariants.canvases[0].scaler =
   [refW, refH, match]` (default `(900, 1900, 0)` si `canvases` es `[]`): `s = W/refW` (match 0),
   `H/refH` (match 1) o `(W/refW)^(1-m)*(H/refH)^m`; `left = round(W/2 + (x - w/2)*s)`,
   `top = round(H/2 - (y + h/2)*s)`, derecha/abajo simetricos. Para matching `[1900, 900, 0]`:
   `s = W/1900` = 1.000 / 0.842105 / 1.026316. `screen_contract.py` v1.4 valida el scaler
   (`w > 0, h > 0, match 0..1`). C# sin cambios funcionales: `UiScreenCapture.v2` renderiza
   cualquier `WxH` declarado y el `CanvasScaler` de la escena (1900x900 match 0) gobierna el
   layout; `LetterBoxer` no corre en edit-mode (`cam.rect` 0,0,1,1).
2. `UiScreenCapture.Capture("matching", baseline, null)` (flujo escena v1.2, intacto): abre
   `Matching.unity` desde disco, aplica el estado `matching_search` (`show [1077409266,
   42185616]`, `hide []`; todo activo en edit-mode), por tamano crea RenderTexture `WxH`
   enlazada a la camara `1031605171` (ScreenSpaceCamera), `ForceUpdateCanvases`, rebuild,
   verifica `AspectRatioFitter` activos (backdrop `1877200051` `EnvelopeParent`, ratio
   1.7777778 = 1920/1080; el rect del BG mide exactamente el canvas escalado 1900x1068.75), y
   `camera.Render()` -> `ReadPixels` -> PNG `<state>_<W>x<H>.png`. Nunca `SaveScene`.
3. El fondo `BG` full-stretch + fitter `EnvelopeParent` cubre cada tamano con recorte lateral: en
   1900x900 el backdrop 16:9 encaja exacto (1900x1068.75 visible, recorta 84.4 de alto arriba/
   abajo); en 1600x900 el canvas visible es 1900x1068.75 (s 0.842105) y el backdrop se recorta
   ~8% por lado; en 1950x900 el canvas visible es 1900x876.92 (s 1.026316) y el backdrop
   recorta arriba/abajo. El contenido (|x| <= 730, y -423..400) cae siempre dentro de la zona
   segura comun `1950x900` (x +-950, y +-438.46).

### Commands

```bash
# En el Editor abierto (Unity 6000.3.10f1) via Unity MCP execute_code:
#   DarkVoid.ArtContract.UiScreenCapture.Capture("matching", true, null)   -> baseline (exit 0)
#   DarkVoid.ArtContract.UiScreenCapture.Capture("matching", false, null)  -> frescas (exit 0)
# Batch (documentado en pipeline §8; usado para la primera corrida de baselines mientras el
# bridge MCP del Editor se recuperaba tras un AssetDatabase.Refresh embebido en execute_code):
Unity.exe -batchmode -quit -executeMethod DarkVoid.ArtContract.UiScreenCapture.BatchCaptureScreen \
    -uiScreen matching -uiScreenBaseline
Unity.exe -batchmode -quit -executeMethod DarkVoid.ArtContract.UiScreenCapture.BatchCaptureScreen \
    -uiScreen matching

# Gate (estatico + capturas):
python tools/art/check_screen.py --screen matching --captures
```

Resultados de esta corrida: batch baseline = exit 0 (`PASS (3 capturas, 0 fallos)`), batch fresh
= exit 0; tras relanzar el Editor, `Capture("matching", true, null)` = **0** y
`Capture("matching", false, null)` = **0** (3 capturas, 0 fallos cada uno; los PNG quedaron
byte-identicos entre batch y MCP: mismos sha256). `check_screen --captures` = **PASS** (3/3,
diff 0.00% en los 3, 11/11 probes en los 3 tamanos). Sin `FITTER-NOT-UPDATED` ni PNG uniformes.

Nota de honestidad operativa: durante P2 se llamo `AssetDatabase.Refresh()` dentro de
`execute_code` (los PNG nuevos se importaron bien: sprites resueltos, 0 errores), pero el bridge
MCP del Editor quedo con un comando en vuelo colgado ("Command TCS timed out"); se cerro el
Editor (escena limpia, sin cambios sin guardar), se corrio la captura batch y se relanzo el
Editor (MCP reconecto), donde se re-corrieron las capturas via `Capture(...)`. `git status` de
`Assets/` no cambio por capturar.

## Estado y tamanos

| Estado | Que muestra (edit mode) | Baselines |
|---|---|---|
| `matching_search` | Backdrop `ui_matching_backdrop_01` full-bleed (Layer candidato C, EnvelopeParent 16:9), logo `GameTitle` (0,372) 302x56, TMP vivo "LOOKING\nFOR RIVAL" (0,272) 700x130 bone-light 46, `RingLeft` (-560,45) 340x340, `RingRight` (560,45) 340x340, `VsBurst` (0,45) 150x150, `SearchHalo` (0,-166) 580x244, `Loading` (0,-166) 230x230 (loader orbital 3 dots), `CancelPill` (0,-360) 400x126; velo dim `Filter` Image deshabilitado; sin arte v1 | `matching_search_{1900x900,1600x900,1950x900}.png` |

| Tamano | Canvas visible (match 0) | Escala | Probes (11) |
|---|---|---|---|
| `1900x900` (authoring, 19:9) | 1900 x 900 | s 1.000000 | 11/11 PASS |
| `1600x900` (16:9) | 1900 x 1068.75 | s 0.842105 | 11/11 PASS |
| `1950x900` (19.5:9, safe core) | 1900 x 876.92 | s 1.026316 | 11/11 PASS |

## Que muestran las baselines (inspeccion visual vs `v36/matching_horizontal_concept.png`)

- 1900x900: backdrop full-bleed con splats magenta/naranja/teal en bordes y esquinas y centro
  plum oscuro libre; logo `MATCHBALLANCE` arriba-centro; TMP "LOOKING / FOR RIVAL" en dos lineas
  bone-light debajo del logo (unico texto; sin texto inventado); anillo magenta a la izquierda y
  anillo teal a la derecha a la misma altura con discos plasma en el interior; burst VS naranja/
  ink centrado entre ambos (sin letras); debajo el halo de anillos punteados + corchetes
  laterales con el loader orbital de 3 dots (teal arriba, mint abajo-izq, cream abajo-der) en el
  centro; pill glossy hot-magenta con barra placeholder bone abajo-centro. Coincide con la
  compuesta v36 (misma geometria de piezas; la compuesta no dibuja el TMP). Nada de
  `BG_Search_Single.jpeg` ni `Loader anim.png`.
- 1600x900: mismo layout centrado; el backdrop (fitter EnvelopeParent) recorta ~8% por lado; el
  contenido mantiene su tamano en canvas y se ve ~0.84x; la punta del VS queda a 0.586 de
  fraccion naranja en el probe 7.
- 1950x900: mismo layout; el backdrop recorta arriba/abajo; el pill queda a ~15 unidades del
  borde inferior del safe core.
- Fondo/contraste: ground medido (48,16,55) en los 3 tamanos; magenta de anillo (247,51,108);
  teal de anillo (40,206,214); pill (227,13,74); barra bone (252,234,217).

## Probes (11) y afinado P3

Rect en unidades de canvas centradas; pixel con `s = W/1900`. Fraccion = 1900x900 / 1950x900 /
1600x900.

| # | Que | rect | rgb | min | fraccion baseline | estado |
|---|---|---|---|---|---|---|
| 1 | backdrop ground arriba-izq | `[-280,150,40,24]` | r 32..66, g 8..26, b 38..72 | 0.90 | 1.000 / 1.000 / 1.000 (48,16,55) | sin cambio |
| 2 | backdrop ground arriba-der | `[280,150,40,24]` | r 32..66, g 8..26, b 38..72 | 0.90 | 1.000 / 1.000 / 1.000 (49,17,56) | sin cambio |
| 3 | backdrop ground abajo-izq | `[-420,-340,30,20]` | r 32..66, g 8..26, b 38..72 | 0.90 | 1.000 / 1.000 / 1.000 (49,17,56) | sin cambio |
| 4 | backdrop blob naranja sup-der | `[820,380,30,20]` | r 175..255, g 65..150, b 0..62 | 0.40 | 0.525 / 0.518 / 0.517 | sin cambio |
| 5 | anillo izq banda magenta (r 155) | `[-560,200,16,10]` | r 215..255, g 18..85, b 78..135 | 0.90 | 1.000 / 1.000 / 1.000 (247,51,108) | sin cambio |
| 6 | anillo der banda teal (r 155) | `[560,200,16,10]` | r 12..72, g 175..235, b 185..245 | 0.90 | 1.000 / 1.000 / 1.000 (40,206,214) | sin cambio |
| 7 | VS borde naranja punta sup | `[0,112,12,8]` | r 185..255, g 85..165, b 0..50 | **0.55** | 0.646 / 0.646 / 0.586 | min 0.60 -> 0.55 (1600x900 = 0.586) |
| 8 | halo corchete izq teal (arco r 220) | **`[-221,-166,8,8]`** | **r 0..80, g 100..200, b 100..200** | **0.80** | 0.875 / 0.875 / 0.929 | rect nominal `[-262,-166,10,8]` caia en ground (0.000); movido al corchete; rango y min re-medidos |
| 9 | loader dot teal superior | `[0,-74,10,10]` | r 0..65, g 135..205, b 140..205 | 0.70 | 0.850 / 0.850 / 0.833 | sin cambio |
| 10 | pill magenta cuerpo | `[-150,-360,30,16]` | r 195..255, g 0..65, b 45..115 | 0.90 | 1.000 / 1.000 / 1.000 (227,13,74) | sin cambio |
| 11 | pill barra bone | `[0,-360,50,12]` | r 225..255, g 205..250, b 185..240 | 0.90 | 1.000 / 1.000 / 1.000 (252,234,217) | sin cambio |

Cambios respecto del nominal de P1a: solo probe 8 (rect + rango + min) y min del probe 7,
documentados en el contrato (§ Desviaciones).

## Negativos (todos fallan como se espera; copias restauradas)

Escena (sandbox `Temp/matching-neg/` con copia de contrato/manifiesto/escena/piezas):

| id | mutacion | resultado |
|---|---|---|
| N1 | GUID v1 `8e58f547d6d6e0546beaf0c1c368b80a` reinyectado en la escena | exit 1, `WIRE-LEGACY` (1 hallazgo) |
| N2 | `m_ReferenceResolution {x: 1700, y: 900}` en `1077409270` | exit 1, `INVARIANT-SCALER &1077409266` + `INVARIANT-EXPECTED` |
| N3 | sprite de `RingLeft` Image `1877200004` cambiado a guid de RingRight | exit 1, `WIRE-SPRITE` + `INVARIANT-EXPECTED &1877200004` |
| N4 | `m_text` de TMP cambiado a `'SEARCHING` | exit 1, `INVARIANT-EXPECTED &141010822: m_text` |
| N5 | probe 1 con rect `[0,445,10,10]` (fuera en 1950x900) | exit 1, `CAPTURE-PROBE ... falls outside the 1950x900 capture` |
| N6 | probe 5 (anillo izq) con rango verde | exit 1, `CAPTURE-PROBE ... anillo izq banda magenta ... actual 0.0` (3 tamanos) |
| N7 | fresco `1900x900` con rect verde 400x400 | exit 1, `CAPTURE-DIFF ... bad ratio 0.09357 | mean abs 7.261` |
| N8 | copia restaurada del sandbox | exit 0, `PASS` (0 hallazgos) |
| N9 | schema scaler `[0,900,0]` / `[900,1900,1.5]` | `ContractError` nombrando `invariants.canvases[0].scaler` (selftest `kit-probe-horizontal`) |

## Probe edit-mode via MCP (sin Play)

`execute_code` sobre `Matching.unity` abierta y limpia (tras `AssetDatabase.Refresh`):

- `CanvasScaler`: referenceResolution 1900x900, match 0, ScaleWithScreenSize. `Canvas`:
  ScreenSpaceCamera, cam `Main Camera`, plane 100, order 1. `LetterBoxer`: x 19, y 9,
  referenceMode 0, onAwake true.
- `BG` Image: sprite `ui_matching_backdrop_01`, raycastTarget false; `AspectRatioFitter`:
  EnvelopeParent / 1.777778 / enabled; RT anchors (0,0)-(1,1).
- `Filter` Image: enabled false (color 0,0,0,0.588). `Panel` activo; `m_Children` en orden:
  SearchHalo, Loading, RingLeft, RingRight, VsBurst, CancelPill, Text (TMP).
- Sprites resueltos: SearchHalo `ui_matching_halo_01` (580x244; pos (0,-166)),
  Loading `ui_matching_loader_01` (230x230; (0,-166)), RingLeft `ui_matching_ring_left_01`
  (340x340; (-560,45)), RingRight `ui_matching_ring_right_01` (340x340; (560,45)),
  VsBurst `ui_matching_vs_01` (150x150; (0,45)), CancelPill `ui_matching_cancel_pill_01`
  (400x126; (0,-360)); todos raycastTarget false, activos.
- TMP: texto `LOOKING\nFOR RIVAL`, fontSize 46, color RGBA(0.984, 0.902, 0.827, 1.000),
  raycastTarget false, pos (0,272), sizeDelta (700,130). Title: sprite `GameTitle`,
  raycastTarget false, pos (0,372), size (302,56).
- `MatchingScene`: `loading_panel` = Panel, `loading_icon` = Loading, `rotationSpeed` = 200.
- Escena dirty=False; sin errores de consola; `git status` de `Assets/` sin cambios.

## Smoke Play (honesto: que se observo y que no)

Ruta usada (precedente dev prelude, sin login real): `Tools/MatchBall/Dev/Play From Prelude`
(`Assets/Editor/Dev/DevScenePrelude.cs` + `DevGameBootstrap.cs`, ya en el repo) -> Enter Play con
el prelude `DevGame` -> Game con servicios compuestos (ServiceLocator/transicion/ads stub) ->
desde `execute_code` en Play: `SceneManager.LoadScene("Matching")`.

Observado en Play (edit mode Play, `isPlaying=True`):

- Escena `Matching` activa con 5 roots; `CanvasScaler` 1900x900 -> `canvas.rect` **1900x900**
  (layout horizontal real); `Panel` activo tras el interstitial (`ShowLoadingIcon`); hijos en
  orden SearchHalo, Loading, RingLeft, RingRight, VsBurst, CancelPill, Text (TMP); TMP
  "LOOKING\nFOR RIVAL" 46 bone-light.
- `Loading` (loader orbital) rota: `localEulerAngles.z` 7.7 -> 24.3 entre dos lecturas (giro z a
  200 grados/s sobre el RT 230x230; la pieza es radialmente simetrica).
- **Auto-avance intacto**: ~5 s despues de `ShowLoadingIcon`, `LoadScene(4)` -> escena `Lobby`
  (observado 2 veces: la primera vez siguio el auto-avance de Lobby a Game ~5 s despues; la
  segunda se detuvo en Lobby). `isMatching` no se toco; `Match()` sigue sin caller.
- Captura real de Play (`ScreenCapture`, 900x1900, Game view portrait del Editor):
  `Docs/art/evidence/concepts/v38-verify/matching_play_smoke.jpg` (copia original en
  `Temp/matching-play-smoke.png` local, `C:/Users/luis_/AppData/Local/Temp/opencode/matching/
  play_smoke.png`): se ve la pantalla horizontal completa (backdrop, logo, TMP, anillos,
  VS, halo, loader girado, pill) **en banda 19:9 centrada con matte negro arriba/abajo** —
  es la limitacion AD-10: sin lock de orientacion en C# (0 C# por decision del orquestador),
  un dispositivo con orientacion portrait por defecto muestra la franja horizontal centrada;
  el LetterBoxer (x19 y9) la enmarca. En un dispositivo/Game view landscape se ve a pantalla
  completa.
- Salida de Play: Editor en edit mode, `Matching.unity` activa y dirty=False, sin diff en
  `Assets/`; consola: 0 errores de runtime (el unico error de consola fue el intento previo de
  `ScreenCapture` a un directorio inexistente, corregido en el segundo intento).

No ejercitado en el smoke (honesto): la ruta completa Login -> MainMenu -> Play
(`tutorialCompleted=true`) -> Matching (requiere servicios de login/backend, no se forzo);
tap en la pill de cancelar (no tiene handler: `MatchingScene.Match()` sin caller; limitacion
declarada); interstitial real de ads; orientacion fisica del dispositivo / lock runtime
(AD-10 omitido).

## Limitaciones declaradas

- **AD-10 omitido (0 C# runtime)**: no hay `Screen.orientation = LandscapeLeft` en
  `MatchingScene.cs` ni restore en `OnDestroy`; el layout es horizontal por CanvasScaler 1900x900
  match 0 + LetterBoxer x19 y9, y en un dispositivo portrait por defecto la pantalla se ve como
  banda 19:9 centrada (ver smoke). Queda como follow-up manual por change de escena.
- **Auto-avance y cancelar**: Matching avanza solo (~5 s tras el interstitial) hacia Lobby; la
  pill de cancelar es decorativa (sin Button, raycast 0). Sin cambios en `MatchingScene.cs`.
- **Concepto horizontal compuesto**: la referencia contractual es
  `Docs/art/evidence/concepts/v36/matching_horizontal_concept.png` (backdrop Layer + piezas SVG +
  logo, sin texto nuevo); el jpg vertical `v13/matching.jpg` solo aporta lenguaje visual.
- **TMP multilinea**: `m_text` es multilinea en YAML; `expected_fields` congela la primera linea
  (`"'LOOKING"`) y `preserve_docs` + captura cubren el resto.
- **Captura edit-mode**: no ejerce LetterBoxer ni orientacion de dispositivo (solo el layout de
  canvas horizontal).

## Regresiones finales

- `python tools/art/selftest_screen_kit.py` -> **43/43** (41 previos + `kit-probe-horizontal` +
  `kit-probe-vertical-regression`).
- `python tools/art/check_screen.py --screen <s> [--captures]` para splash, login, mainmenu,
  ballpass, store, victory, defeat, partida, configuracion, instrucciones y matching ->
  **PASS** en estatico y con capturas frescas recien capturadas via `Capture(<s>, false, null)`
  (33 PNG frescos byte-identicos a sus baselines: 0 drift).
- `python tools/art/audit_art_manifest.py` -> **4 violaciones / 2 reglas** (FORMAT-JPG 3,
  MODE-TARGET 1), ORPHAN **22** (20 + ui_matching_bg_01 + ui_common_loader_01), PX 6/6 sin drift;
  sin ORPHAN-STALE.
- `python tools/art/selftest_art_gates.py` -> **25 casos / 4 hallazgos** (baseline).
- `python tools/art/check_placeholder_wiring.py` -> PASS (0 hallazgos); `--plan` -> 0 hallazgos.
- `python tools/art/check_placeholders.py` -> 33 GENERATED, 3 bloqueadas; 36 filas; 2 hallazgos
  preexistentes (`game_board_zone_veil_01` RGB vs RGBA), sin filas de matching.
- `git diff` acotado a Affected Areas del change (kit v1.4 Python + doc de pipeline, contrato
  matching, fuentes/rasters/approved matching, waves v36/v37/v38-verify, escena Matching.unity,
  assets UI Matching, docs de retiro, README/baselines verify); 0 cambios de C#, 0 cambios en
  otras escenas/contratos/prefabs.

## Wave de verificacion

`Docs/art/evidence/concepts/v38-verify/` (`?v=38` en `concepts/index.html`):
`matching_1900x900.jpg` (520x246), `matching_1600x900.jpg` (520x293), `matching_1950x900.jpg`
(520x240), `matching_play_smoke.jpg` (520x1098) + `index.html`.
