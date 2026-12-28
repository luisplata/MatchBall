# Pipeline de pantallas UI v1 (Screen Kit)

Procedimiento para producir, aprobar, exportar y cablear arte de una pantalla UI. El piloto es
**Splash** (`Docs/art/screens/splash.md`); **MainMenu** (`Docs/art/screens/mainmenu.md`, kit v1.1)
es la segunda pantalla; de aca en adelante cada pantalla nueva sigue este mismo documento sin
tocar el kit.

> **Regla de oro — un SDD change por pantalla.** Una pantalla nueva agrega solo su contrato
> (`Docs/art/screens/<screen>.md`), sus piezas aprobadas (`Docs/art/ui/<screen>/{src,approved}/`)
> y candidatos de revision, su cableado de escena y sus probes/capturas. **No se editan**
> `tools/art/screen_contract.py`, `tools/art/ui_screen_kit.py`, `tools/art/build_screen.py`,
> `tools/art/check_screen.py` ni `tools/art/selftest_screen_kit.py`, y **nunca** se agregan
> condicionales por pantalla (`screen == ...`, ids especiales) en el kit. Si una pantalla
> necesita una capacidad nueva del kit (otro `op`, otro campo del esquema, otra regla del gate),
> el cambio de kit viaja como **slice P0 del mismo change de la pantalla**: PR propio apilado +
> spec delta + selftests nuevos + regresion de Splash en el mismo PR. Un cambio de kit grande
> (varias capacidades o que cambie el contrato de otras pantallas) igual merece su propio SDD.

> **Excepcion de propiedad entre pantallas.** Cuando una pantalla posterior pasa a poseer
> nodos que un contrato anterior de la misma escena declaraba, el change que los posee recorta
> el contrato anterior (nodos + piezas que queden sin nodo) en el mismo PR: reconcilia el
> manifiesto (`build_screen.py --screen <anterior>`), quita a mano del ledger las filas
> huerfanas (`ASSET-LEDGER-STALE`), actualiza el README de verify y elimina estados/baselines
> obsoletos; **no borra** assets entregados que quedan sin referencia (PNG + `.meta` se
> conservan), y corre `check_screen.py --screen <anterior>` (y `--captures`) como regresion.
> Sin editar el kit y sin condicionales por pantalla. Primer caso: el change `login` retira de
> `splash` la capa login (`1167615348`, `979641689`, `1355960627`, `791827993`) y la pieza
> `ui_splash_btn_login_01` (asset `Assets/Art/UI/Splash/ui_splash_btn_login_01.png` conservado
> sin referencias en la escena).

> **Excepcion de texto horneado — logo de MainMenu (`feedback-cliente` S2, 2026-12-27;
> arte del cliente MB, 2026-12-28).** La pieza `ui_mainmenu_logo_01` (448x245,
> `provenance.source: composite` del logo del cliente
> `Docs/art/brand/export/logo_cliente_mb_2624x1534.png`, 0 CU; antes 556x245 del export de
> marca v67) es la **unica** pieza de pantalla del pipeline que puede llevar texto horneado:
> el logo de marca "MATCH BALLANCE". El personaje de la card (`ui_mainmenu_card_01`) tambien
> admite arte del cliente como insumo `composite` (0 CU).
> Reemplaza a la placa `ui_mainmenu_title_01` y al label TMP "MATCH BALLANCE" (`1985000101`-
> `1985000104`), que se retiraron de escena/contrato/manifiesto/ledger: MainMenu **no tiene
> titulo localizable**. Todo el demas texto de MainMenu (tagline y labels de botones) y de
> todas las demas pantallas sigue siendo TMP vivo; ninguna otra pieza puede declarar texto
> horneado. La excepcion se registra tambien en `Docs/art/screens/mainmenu.md` (prosa +
> `recipe` de la pieza). Revision:
> `https://luisplata.github.io/MatchBall/v67-feedback-cliente/index.html` (v67) y
> `https://luisplata.github.io/MatchBall/v69-cliente-mb/index.html` (arte del cliente MB).

## Mapa de archivos

| Ruta | Quien lo escribe | Rol |
|---|---|---|
| `Docs/art/screens/<screen>.md` | humano | Contrato: prosa + **exactamente un** bloque cercado `json` (esquema v1) |
| `Docs/art/ui/<screen>/src/*.svg` | humano | Fuente vectorial de piezas sin texto (placa/wordmark, boton) |
| `Docs/art/ui/<screen>/approved/*.png` | humano al aprobar | Raster aprobado (2x/3x o 1x), ingerido desde la revision; su sha256 va al contrato |
| `Docs/art/evidence/concepts/v<N>/*` | generacion | Candidatos publicados en la pagina de revision (GitHub Pages) |
| `Docs/art/evidence/concepts/index.html` | generacion | Figuras con estado `candidato` / `aprobado` / `rechazado` |
| `Docs/art/screens/<screen>.build.json` | `build_screen.py` | Manifiesto de build: guid/px/sha/source-sha por pieza |
| `Docs/art/deliveries-ui-v1.csv` | `build_screen.py` | Ledger UI: `pieza,sha256,autor,fecha` (separado del ledger v1) |
| `Assets/Art/UI/<Screen\|art_dir>/<piece>.png` + `.meta` | `build_screen.py` | Salida Unity (PNG RGBA8 exacto + TextureImporter) |
| `Docs/art/verify/<screen>/` | `UiScreenCapture` (P3) | Baselines de captura + README del gate de captura |
| `tools/art/screen_contract.py` | kit | Parser del contrato, validacion de esquema, `piece_guid()`, `ContractError`/`ProvenanceError` |
| `tools/art/ui_screen_kit.py` | kit | Post-procesamiento Pillow 13.0.0, `.meta`, ledger UI, manifiesto |
| `tools/art/build_screen.py` | kit | CLI: contrato -> PNG + `.meta` + manifiesto + ledger |
| `tools/art/check_screen.py` | kit (P1b) | Gate estatico: contrato, asset, meta, GUID, cableado, invariantes, `--captures` |
| `tools/art/selftest_screen_kit.py` | kit | Selftests falsables del kit, solo `Temp/` |

El contrato v1 de arte (`Docs/art/manifest-refresh-visual-v1.md`, `placeholders-v1.csv`,
`provenance-v1.csv`, `deliveries-v1.csv`, `audit_art_manifest.py`, `UiContractAudit.cs`) **no se
modifica** por un cambio de pantalla. Las piezas UI de pantalla viven fuera de la sec.9 y usan su
propio ledger y carpeta. Unica excepcion transparente: si el cableado de una pantalla retira la
ultima referencia de una pieza v1 `REPLACE`, el mismo PR declara la pieza como retirada en el
contrato v1 —entrada en `art_ledger.ORPHAN_MOTIVO` con el motivo, `rol=sin_pantalla` + `motivo`
en `provenance-v1.csv`, y nota en la fila de la sec.9—; el auditor la sigue midiendo contra el
barrido GUID (si vuelve a tener consumidor la acusa `ORPHAN-STALE`) y el baseline de violaciones
no cambia. Primera pieza retirada: `ui_login_bg_01.png` (`Assets/Sprites/BG_V2.png`), reemplazada
por `ui_splash_bg_01.png` en `Login.unity`.

## Procedimiento

### 1. Referencia y generacion (Layer / SVG)

1. Partir del concepto aprobado de la pantalla en `Docs/art/evidence/concepts/<wave>/` (Splash:
   `v12/splash.jpg`).
2. Para piezas que se generan con IA, usar Layer MCP:
   - `get_instructions` primero; `list_workspaces` y `get_workspace` para el balance.
   - `estimate_model_run_price` con los mismos parametros que `run_model`; no correr si supera el
     cap de CU acordado para la pantalla.
   - Workspace de MatchBallance: `f961d473-cc56-4193-aad7-e2a65c0d24f4`. Style reference set:
     `9c9955ea-f521-4fe1-b43e-9f11f699709d` (`matchballance-style-v1`, LoRA sobre flux).
   - Guardar en el contrato: `workspace_id`, `reference_set_id`, `workflow`, `prompt` exacto,
     `candidate_asset_id` (file id del candidato elegido), `cu_cost` real y el total en
     `budget.spent_cu` / `budget.cap_cu`. En Splash: 1 corrida de 4 variantes a 1080x1920 = 6.8 CU
     sobre cap 24 (estimado 12).
3. Para piezas sin texto (placas, wordmark slot, botones, marcos) preferir SVG en
   `Docs/art/ui/<screen>/src/` (0 CU, nitido a 2x/3x). El SVG es fuente de diseno: el builder no lo
   rasteriza.
4. Publicar candidatos (y previews de las piezas SVG) en
   `Docs/art/evidence/concepts/v<N>/` y agregar un `<figure>` por candidato en
   `Docs/art/evidence/concepts/index.html` con caption y estado (`candidato` / `aprobado` /
   `rechazado`). Commit `docs(ui): wave N ...` y push a `main` (`.github/workflows/pages.yml`
   deploya Pages). Confirmar que `https://luisplata.github.io/MatchBall/` referencia la wave
   nueva (fetch del HTML).

### 2. Rasterizado de SVG (ruta fijada)

No hay rasterizador dentro del repo (ni cairosvg/Inkscape/magick) y Pillow no debe dibujar arte.
La ruta usada en Splash, y preferida para piezas SVG, es **Chrome headless instalado**, con
viewport exacto y fondo transparente:

1. Crear un HTML envoltorio en `Temp/` con `body` transparente y sin margen, y el SVG real
   referenciado a tamano exacto:
   ```html
   <!doctype html><style>html,body{margin:0;background:transparent;overflow:hidden;width:1680px;height:1200px}
   img{display:block;width:1680px;height:1200px}</style>
   <img src="file:///D:/Unity/MatchBall/Docs/art/ui/splash/src/ui_splash_title_01.svg">
   ```
2. Capturar con el viewport igual al tamano de salida:
   ```bash
   "C:/Program Files/Google/Chrome/Application/chrome.exe" --headless=new --disable-gpu \
     --hide-scrollbars --no-sandbox --force-device-scale-factor=1 \
     --default-background-color=00000000 --window-size=1680,1200 \
     --screenshot="D:\Unity\MatchBall\Temp\svg-raster\title_2x.png" \
     "file:///D:/Unity/MatchBall/Temp/svg-raster/title_2x.html"
   ```
   Splash: `ui_splash_title_01.svg` (viewBox 840x600) -> `1680x1200` (@2x);
   `ui_splash_btn_login_01.svg` (viewBox 300x110) -> `900x330` (@3x). Verificar con Pillow que
   el PNG sea RGBA del tamano exacto, con esquinas transparentes, e inspeccionar visualmente.
3. Registrar en `provenance.raster` del contrato el tool/version y viewport, e ingerir el PNG en
   `Docs/art/ui/<screen>/approved/`.
4. Alternativa declarada: si no hay un raster limpio a mano, generar la pieza con Layer a partir
   de la referencia/descripcion y registrar `source: layer` (el esquema admite `layer|svg|composite`
   y el builder solo ve PNG aprobados). Pillow queda para recortes/resizes/composicion/export.

### 3. Aprobacion e ingestion

1. El cliente/humano (o el maintainer con aprobacion delegada registrada) revisa la pagina de
   `v<N>` y decide por pieza. Se registra en `provenance.approval`:
   `state` (`pending|approved|rejected|retired`), `approved_by`, `date`, `review_url`.
   Un rechazo pide un candidato nuevo (repetir paso 1 para esa pieza); no toca codigo.
2. Copiar el raster aprobado a `Docs/art/ui/<screen>/approved/` (nombre `@Nx` si es 2x/3x),
   calcular `sha256` lowercase y pegarlo en `provenance.approved_sha256` junto a
   `provenance.approved_piece`. El builder exige coincidencia exacta.
3. Wordmark (Splash): el "slot de wordmark" es la receta declarada dentro de la pieza `title`
   (blob naranja placeholder `blob-orange-v1`, aceptado para este ciclo). No se inventa texto en
   la imagen; el unico texto de esa pantalla es el TMP "Login" de la escena. MainMenu usa un SVG
   sin `<text>` (card), el logo de marca `ui_mainmenu_logo_01` con texto horneado (unica
   excepcion; ver arriba) y cinco labels TMP en la escena.

### 4. Contrato (`Docs/art/screens/<screen>.md`)

Prosa + **exactamente un** bloque cercado `json` (lo parsea `screen_contract.load_contract`).
Campos principales: `version`, `screen`, `art_dir` opcional, `scene`, `reference`, `frame`
(tamanos, `safe_core`), `budget` (`estimated_cu`, `spent_cu`), `pieces` (`id`, `output`, `px`,
`alpha`, `sprite`, `provenance`, `build`), `nodes` (pieza + `go`/`file_id` de escena + rect +
extras como `fitter`, `button`, `label`), `invariants` (GUIDs legacy prohibidos, docs
preservados, binds del director, signal, Login, canvases, marcadores de sfx, `expected_fields`,
`inactive_gos`) y `capture` (dirs, tamanos, estados, diff, probes). Cualquier campo faltante o
invalido aborta nombrando archivo y campo (exit 2).

Capacidades v1.1 (todas opcionales; Splash no las declara y sus hallazgos no cambian):

- `art_dir` (top-level, ej. `"MainMenu"`): un unico segmento PascalCase; fija la carpeta de
  salida de las piezas a `Assets/Art/UI/<art_dir>/`. Sin el, la carpeta es
  `Assets/Art/UI/<Screen>/` (`splash` -> `Splash`). El dominio del GUID no cambia.
- `provenance.source: composite`: cada entrada de `inputs` exige archivo existente y `sha256`
  real igual al declarado (para reusar una pieza aprobada, copiar el raster a `approved/` y
  registrar su sha). Sha distinto o input faltante aborta (exit 2).
- `build.op: fit`: modos `cover`, `contain` y `stretch` (estira sin preservar aspecto; usado por
  botones de MainMenu).
- `label.outlineColor` (4 numeros 0..1) / `outlineWidth` (0..1): el gate valida el
  `m_sharedMaterial` TMP del label contra un material preset standalone
  (`Assets/**/*.mat`): `m_ShaderKeywords` con `OUTLINE_ON`, `_OutlineWidth` (±0.01) y
  `_OutlineColor` (±0.01 por canal). La escena referencia el preset por
  `{fileID: 2100000, guid: <mat>, type: 2}`; **nunca** se escriben `m_outline*` en el componente
  (TMP no los serializa).
- `invariants`: `forbidden_guids_in_scene`, `preserve_docs`, `canvases` y `tap_sfx_markers`
  siguen obligatorios. `director_bindings`, `signal_guid` y `login_component` pasan a opcionales
  y se validan/chequean solo si se declaran (`director_bindings` exige `login_component`).
  `expected_fields` (`{"<fid>": {"<field>": "<esperado>"}}`) se fusiona sobre
  `PRESERVE_EXPECTATIONS` y lo pisa campo a campo (`INVARIANT-EXPECTED`); `inactive_gos` exige
  GameObject presente con `m_IsActive: 0` (`INVARIANT-INACTIVE`). Los invariantes se chequean
  tambien con `--no-wiring`.

**Regla de GUID de pieza:** `md5("darkvoid.screenkit/v1:{screen}:{piece_id}")` formateado
`8-4-4-4-12` (con o sin `art_dir`); en `.meta` y YAML se usa sin guiones (32 hex). Es
deterministico: cambiar el arte de una pieza conserva path, px y GUID, y la escena no se
re-cablea. El builder nunca cambia un GUID existente (si el `.meta` tiene otro GUID, sale 1).
Valores Splash: `ui_splash_bg_01` = `8296d420-0f5f-ddb4-7473-2248f2431a40`,
`ui_splash_title_01` = `44adad6e-ffa9-a789-5d5c-0aed2d65e556`,
`ui_splash_btn_login_01` = `f9c164c7-ee41-03ac-1aef-1d9b847107b2`.

Restricciones de esquema: `output` bajo `Assets/Art/UI/<Screen>/` (o `Assets/Art/UI/<art_dir>/`
si el contrato declara `art_dir`), nombre `^[a-z0-9]+(_[a-z0-9]+)+_[0-9]{2}\.png$` igual al
`id` + `.png`; `px` enteros con `max(px) <= sprite.max_tex <= 2048`; `alpha` en `opaque|cutout`;
`provenance.source` en `layer|svg|composite` con campos por fuente; `build.op` en
`fit|trim_alpha|composite` (en `fit`, `to` debe igualar `px` y `mode` en `cover|contain|stretch`);
nodos referencian piezas existentes y GO/componentes presentes en la escena.

### 5. Build (export exacto + meta + ledger + manifiesto)

```bash
python tools/art/build_screen.py --screen mainmenu --dry-run
python tools/art/build_screen.py --screen mainmenu
python tools/art/check_screen.py --screen mainmenu --no-wiring
python tools/art/selftest_screen_kit.py            # regresion del kit
python tools/art/check_screen.py --screen splash   # regresion Splash
python tools/art/check_screen.py --screen splash --captures
python tools/art/selftest_art_gates.py
python tools/art/audit_art_manifest.py
```

- `--dry-run`: imprime tabla `piece px guid sha writes` y sale 0 sin escribir.
- Salidas (MainMenu): `Assets/Art/UI/MainMenu/ui_mainmenu_*.png` + `.meta`;
  `Docs/art/screens/mainmenu.build.json`; filas en `Docs/art/deliveries-ui-v1.csv`. Splash:
  `Assets/Art/UI/Splash/ui_splash_bg_01.png`, `ui_splash_title_01.png` + `.meta`;
  `Docs/art/screens/splash.build.json` (2 piezas; `ui_splash_btn_login_01` se retiro del
  contrato/manifiesto/ledger en el change `login`, su PNG + `.meta` se conservan sin
  referencias). Login: `Assets/Art/UI/Login/ui_login_*.png` + `.meta`;
  `Docs/art/screens/login.build.json`; filas `ui_login_*` en `Docs/art/deliveries-ui-v1.csv`.
- PNG: RGBA8, sin chunks `iCCP`/`gAMA`, `optimize=False`, `compress_level=9`; bytes deterministas
  con Pillow 13.0.0 y el zlib de la maquina (el sha del manifiesto detecta drift). Segunda
  corrida: `0 writes` y mismos shas.
- `.meta`: plantilla canonica Unity 6 TextureImporter derivada de `Assets/Sprites/BG_V2.png.meta`
  (Single, PPU 100, pivot 0.5/0.5, border 0, maxTextureSize 2048, sin mipmaps, sRGB,
  alphaIsTransparency, Bilinear, calidad 50, mismo bloque `platformSettings` con iOS/Android/etc.,
  `internalIDToNameTable: []`, `sprites: []`, `nameFileIdTable: {}`). Si un `.meta` existente
  tiene el mismo GUID se deja intacto; otro GUID -> exit 1.
- Codigos de salida: `2` contrato ilegible/invalido; `3` pieza no aprobada, sin archivo aprobado o
  `approved_sha256` distinto (0 escrituras); `1` error de receta/alpha/px, `DRIFT` sin
  `--ack-sha` o GUID de meta distinto (0 escrituras); `0` OK.
- `deliveries-ui-v1.csv`: mismas columnas que `deliveries-v1.csv` (`pieza,sha256,autor,fecha`),
  `autor` = `provenance.source` (`layer`/`svg`/`composite`), `fecha` = fecha de aprobacion (sin
  timestamps de build). Ordenado por `pieza`, idempotente, LF; reutiliza `art_ledger`.

### 6. Cableado de escena (change propio, P2)

El builder no toca escenas. El cableado de `Assets/Scenes/Login.unity` se hace en su propio SDD
change con Unity cerrado, parche YAML directo y solo referencias a los GUIDs nuevos:

- Los 2 nodos de Splash (capa opening): BG `1840646343` (Image `1840646345`) + AspectRatioFitter
  `1840646347`; Logo `803886382` (Image `803886384`). Los nodos de la capa login
  (`1167615348`, `979641689`, `1355960627`, `791827991` con sus componentes y la pieza
  `ui_login_*`) viven en `Docs/art/screens/login.md` (change `login`).
- Fitter: EnvelopeParent `m_AspectMode: 4`, `m_AspectRatio: 0.5625` (1080/1920), script guid
  `86710e43de46f6f4bac7c8e50813a599`.
- No se agregan/quitan GameObjects ni componentes existentes; timeline, `PlayableDirector`,
  bindings, `ShowButton.signal` (`9d80f02f62de5354c91d64ea4c2fab94`), `Login.Configure()`,
  secuencias y assets legacy quedan intactos.

Verificacion:

```bash
grep -c '&1840646347' Assets/Scenes/Login.unity        # == 1
grep -c '&1167615353' Assets/Scenes/Login.unity        # == 1
python tools/art/check_screen.py --screen splash        # exit 0 (P1b)
git diff --stat -- Assets/Scenes/Login.unity            # solo la escena
git diff --stat -- Assets/Sprites Assets/Secuences      # vacio
python tools/art/audit_art_manifest.py                  # solo las 4 fallas preexistentes
Unity.exe -batchmode -quit -executeMethod DarkVoid.ArtContract.UiContractAudit.BatchAudit
```

Mas el checklist manual en Play mode: opening ~4.98 s con audio, `Configure()` oculta el canvas
opening y muestra el boton sobre el mismo fondo/placa sin salto, tint pressed/disabled mantiene
"Login" legible, click corre `LoginGoogle -> TransitionService -> LoadScene(1)`.

MainMenu (P2) repite el patron sobre `Assets/Scenes/MainMenu.unity`: parche YAML directo con
Unity cerrado, labels TMP nuevos con outline via presets de material standalone en
`Assets/Art/UI/MainMenu/` (`m_sharedMaterial`), legado oculto/offscreen en vez de borrado,
retiro de placeholders v1 documentado en el mismo PR, y `check_screen.py --screen mainmenu`.

### 7. Gate estatico (`check_screen.py`, P1b)

```bash
python tools/art/check_screen.py --screen mainmenu [--captures] [--fresh DIR] [--baseline DIR] [--no-wiring]
python tools/art/check_screen.py --screen splash
```

Reglas: `CONTRACT` (esquema + procedencia + aprobacion), `ASSET-*` (existencia, IHDR == `px`,
RGBA8, sin ICC/gAMA, alpha, <= 2048, sha == manifiesto == fila de ledger; una fila por pieza),
`META-*` (campos + guid == manifiesto == `piece_guid`), `GUID-REUSED` (el guid no aparece en otro
`Assets/**/*.meta`), `WIRE-*` (`m_Sprite` exacto, RectTransform ±0.01, fitter, preserveAspect/
type/color, boton, label; `WIRE-LABEL-OUTLINE` valida el preset de material TMP si el label
declara outline), `WIRE-LEGACY` (GUIDs legacy prohibidos ausentes), `INVARIANT-*` (preserve_docs
+ `expected_fields`, bindings/Animator-SignalReceiver/Login solo si el contrato los declara,
canvases, tap sfx, `inactive_gos`), `CAPTURE-*` con `--captures`. `--no-wiring` saltea solo
`WIRE-*` (util antes de P2); **los invariantes se chequean igual**. Exit 0 PASS / 1 hallazgos /
2 ilegible. En P1a/P2 correr tambien `check_screen.py --screen splash` como regresion.

### 8. Gate de captura (P3)

`UiScreenCapture.cs` (`DarkVoid.ArtContract`) renderiza en edit-mode a WxH desde disco (verticales
clasicos 900x1900/900x1600/900x1950; v1.4 admite cualquier WxH declarado, p. ej. landscape
1900x900/1600x900/1950x900; v1.5 permite `sizes` y `layout` propios por estado, ver abajo): uno o
mas estados del contrato y tres tamanos. Splash declara un
estado unico (`opening`); Login declara un estado unico (`login`); MainMenu declara un estado
unico (`menu`) con su root en `show` (un estado con `show` es valido). Menu generico:
`Tools > Art Contract > Screen capture > Capture screens (fresh)` recorre todos los contratos
`Docs/art/screens/*.md` (frescas a `Temp/`), y `BatchCaptureScreen -uiScreen <screen>` captura
una pantalla puntual.

```bash
Unity.exe -batchmode -quit -executeMethod DarkVoid.ArtContract.UiScreenCapture.BatchCaptureScreen \
  -uiScreen mainmenu -uiScreenBaseline
Unity.exe -batchmode -quit -executeMethod DarkVoid.ArtContract.UiScreenCapture.BatchCaptureScreen \
  -uiScreen mainmenu
python tools/art/check_screen.py --screen mainmenu --captures
Unity.exe -batchmode -quit -executeMethod DarkVoid.ArtContract.UiScreenCapture.BatchCaptureScreen \
  -uiScreen splash -uiScreenBaseline
Unity.exe -batchmode -quit -executeMethod DarkVoid.ArtContract.UiScreenCapture.BatchCaptureScreen \
  -uiScreen splash
python tools/art/check_screen.py --screen splash --captures   # regresion Splash
```

Baselines en `Docs/art/verify/<screen>/capture/<state>_<W>x<H>.png` (Splash:
`opening_{900x1900,900x1600,900x1950}.png`; Login: `login_{...}`; MainMenu: `menu_{...}`).
Diff: ratio de pixeles malos (|Δ| > 16/255, alfa incluido) <= 0.5% y media abs <= 2.0/255. Probes
semanticos por estado (`rect` en unidades de canvas centradas -> pixel segun el escaler del
contrato, ver v1.4; en contratos `[900,1900,0]` es `(450+x-w/2, H/2-y-h/2, w, h)`,
fraccion dentro de rangos RGB >= `min_fraction`; `state: both` se chequea en ambos). No se guardan
hashes de capturas (precedente DRL-4): el gate es diff con tolerancia + probes.

#### Capacidades v1.2 (`UiScreenCapture.cs` + `screen_contract.py`)

v1.2 es aditiva y retrocompatible: los contratos v1.1 (ids root y sin `place`) capturan igual que
antes y no se tocan. Sin cambios en `check_screen.py`, `build_screen.py` ni `ui_screen_kit.py`.

- **Show/hide de cualquier GameObject de escena**: cada estado prende `show` y apaga `hide` por
  fileID YAML de clase 1, sea root o descendiente (p. ej. un panel hijo inactivo de un Canvas). El
  indice es escena-wide: `GlobalObjectId.targetObjectId` de todo `Transform` de
  `scene.GetRootGameObjects()` (activos e inactivos) con `targetPrefabId == 0`; las instancias de
  prefab quedan excluidas. Los estados siguen siendo acumulativos. Un id inexistente falla con
  `show fileID X no es un GameObject de la escena` (idem `hide`). Los `place` usan el mismo
  indice de `RectTransform` (mismo `targetPrefabId == 0`).
- **Override `place` opcional** (ausente en v1.1): lista de
  `{"go": <GO fileID>, "rect_file_id": <RT fileID>, "anchoredPosition": [x, y]}`. Antes de
  renderizar fija `RectTransform.anchoredPosition` en memoria; `rect_file_id` unico por estado,
  ambos ids deben existir en el YAML de la escena, `anchoredPosition` debe ser 2 numeros finitos y
  el RT debe pertenecer al GO (C#). `screen_contract.py` valida el schema (claves exactas, ints no
  bool presentes en la escena, finitos, sin `rect_file_id` duplicado; error -> exit 2) y el C#
  re-valida en `ValidateContract`. Pensado para paneles offscreen de pantallas futuras; un no-op
  (p. ej. `[0, 0]` sobre un panel centrado) ejercita la ruta sin cambiar la captura.
- **Resolucion de Canvas/camara**: por cada GO mostrado se busca un Canvas con `worldCamera` en el
  propio GO, en su padre (`GetComponentInParent<Canvas>(true)`) o en sus hijos
  (`GetComponentsInChildren<Canvas>(true)`); el primer mostrado puede ser un hijo sin Canvas.
- **Restore por toque + reload**: al terminar se restaura `activeSelf` de cada GO tocado (orden
  inverso) y `anchoredPosition` de cada RT tocado, se re-habilita cada AspectRatioFitter si el
  render lo re-habilito, y se reabre la escena de origen desde disco. Nunca SaveScene.
- **Validacion**: `python tools/art/selftest_screen_kit.py` cubre `place` (`kit-state-place`,
  `kit-state-place-captures`, 37 -> 39 casos).

#### Capacidades v1.3 (pantallas `.prefab`)

v1.3 es aditiva y retrocompatible: los contratos con `scene` `.unity` (modo escena) conservan
v1.1/v1.2 sin cambios; los selftests pasan 39 -> 41 (`kit-prefab-contract`, `kit-prefab-check`).
Sin condicionales por pantalla: todo se gatilla por el sufijo del target.

- **Target `.prefab`**: `scene` puede ser un `.prefab` existente. El prefab tiene el mismo modelo
  de docs YAML (`--- !u!C &id`) que una escena, asi que `nodes` (go, file_id, rect, fitter, button,
  label), `invariants.expected_fields`, `preserve_docs` e `inactive_gos` se validan contra sus
  docs; WIRE-* / WIRE-LEGACY / INVARIANT-* corren igual (los mensajes conservan el path del
  target). En modo prefab `nodes[].path` debe igualar el path de jerarquia derivado del YAML
  (`hierarchy_paths(text)` en `screen_contract.py`: root-inclusive, `m_Father`/`m_Children`/
  `m_Name`; path duplicado, ciclo u huerfano -> ContractError exit 2).
- **`capture.stage`**: obligatorio en modo prefab, prohibido en modo escena
  (`stage solo se declara con target .prefab`). Claves exactas: `backdrop_piece` (string, piece id
  declarado) y `background` (3 numeros 0..1). El backdrop puede no tener nodo en el prefab y
  cuenta como pieza referenciada; las referencias de piezas = nodos + `stage.backdrop_piece` +
  valores de `sprite_fields`.
- **Estados por path**: en modo prefab `show`/`hide` son listas de strings (paths root-inclusive
  existentes en el prefab, sin duplicados) y cada item de `place` es exactamente
  `{go: <path>, anchoredPosition: [x, y]}` (path existente, `go` unico en el estado, 2 numeros
  finitos; sin `rect_file_id`). Un int en `show`/`hide` o `rect_file_id` en `place` -> ContractError
  ("en target .prefab los estados usan paths (strings)"). Los estados siguen siendo acumulativos.
  En modo escena las entradas siguen siendo fileIDs enteros (v1.2).
- **`invariants.sprite_fields`** (ambos modos, opcional): `{"<fid>": {"<field>": "<piece id>"}}`
  congela campos `Sprite` serializados de un componente (p. ej. `TutorialStepDots.doneSprite`);
  `check_screen.py` lo expande a `{fileID: 21300000, guid: <hex>, type: 3}` y lo evalua como
  `INVARIANT-EXPECTED` (tambien con `--no-wiring`). fid presente en los docs del target, field no
  vacio, piece id declarado, sin colision con `expected_fields`.
- **Invariantes prefab**: `invariants.canvases: []` es valido en modo prefab (el prefab no tiene
  Canvas); no vacio se valida igual. `tap_sfx_markers: []`, `forbidden_guids_in_scene` escanea el
  texto del prefab.
- **Captura en escena temporal (`CapturePrefab`)**: si `scene` termina en `.prefab`,
  `UiScreenCapture` arma una escena nueva vacia EN MEMORIA
  (`EditorSceneManager.NewScene(EmptyScene, Single)`, nunca SaveScene/SaveAssets): camara
  ortografica solid color (`background` del stage, default ink `(0.02, 0.01, 0.02)`) en
  `(0, 0, -1.428)`, Canvas ScreenSpaceCamera (plane 100, sortingOrder 51, CanvasScaler 900x1900
  match 0, GraphicRaycaster), `StageBackdrop` opcional full-stretch (Image del sprite de
  `pieces[].output` + AspectRatioFitter EnvelopeParent `px[0]/px[1]`) e instancia NO destructiva
  del prefab (`PrefabUtility.InstantiatePrefab`) bajo el Canvas. Los estados se aplican por path
  sobre la instancia (toggles + `anchoredPosition` del RT) y cada tamano reutiliza `RenderState`.
  `finally` restaura lo tocado y reabre la escena de origen (o escena vacia si no habia). El
  flujo escena v1.2 y los rechazos (play mode/compilando/escena sucia -> exit 3, PNG uniforme =
  fallo) quedan intactos. `ValidatePrefabContract` C# espeja el schema v1.3.

#### Capacidades v1.4 (capturas horizontales / aspect arbitrario)

v1.4 es aditiva y retrocompatible: los contratos con escaler `[900, 1900, 0]` (todas las
pantallas v1.1-v1.3) mapean sus probes exactamente como antes y sus capturas no cambian. Los
selftests pasan 41 -> 43 (`kit-probe-horizontal`, `kit-probe-vertical-regression`). Sin cambios
funcionales de C#: `UiScreenCapture` ya renderiza cualquier `WxH` declarado y el escaler de la
escena gobierna el layout; en v1.4 el unico codigo que cambia es Python (`check_screen.py`,
`screen_contract.py`).

- **Espacio de probes derivado del contrato**: `invariants.canvases[0].scaler = [refW, refH,
  match]` (el mismo que `INVARIANT-SCALER` valida contra el `CanvasScaler` real de la escena) es
  la fuente de verdad del mapeo de `CAPTURE-PROBE`. Default `(900, 1900, 0)` cuando
  `invariants.canvases` es `[]` (contratos `.prefab` v1.3, stage canonico 900x1900). Se elimina
  la constante `PROBE_REF_WIDTH = 900`.
- **Formula**: `s = W/refW` si `match = 0`; `s = H/refH` si `match = 1`;
  `s = (W/refW)^(1-match) * (H/refH)^match` en otro caso (media geometrica).
  `left = round(W/2 + (x - w/2)*s)`, `top = round(H/2 - (y + h/2)*s)`,
  `right = round(W/2 + (x + w/2)*s)`, `bottom = round(H/2 - (y - h/2)*s)`. El probe sigue en
  unidades de canvas centradas (origen centro, y hacia arriba) y un rect fuera del PNG falla
  `CAPTURE-PROBE ... falls outside the WxH capture`.
- **Schema del scaler**: `invariants.canvases[].scaler` debe ser `[width > 0, height > 0,
  match 0..1]` y finito; otro valor falla `load_contract` (`ContractError`, exit 2) nombrando
  `invariants.canvases[i].scaler`. Sin claves nuevas de `frame` ni `capture`.
- **Receta landscape (pantalla PvP)**: `CanvasScaler` ref `1900x900` match `0` (ancho maestro);
  `LetterBoxer` x `19` y `9` (`referenceMode` 0, targetRatio 19:9; width/height sin uso);
  `capture.sizes` `1900x900`, `1600x900`, `1950x900` (espejo del portrait 19:9/16:9/19.5:9); con
  match 0 las unidades visibles son `1900 x 1068.75 / 900 / 876.92` -> `safe_core` `1950x900`;
  backdrop full-stretch (anchors 0..1, pos/size 0, pivot .5) + `AspectRatioFitter`
  `EnvelopeParent` (mode 4) con `ratio = px del backdrop` (p. ej. 1920/1080 = 1.7777778).
  `frame.units_per_px_at_900` es un numero legado (unidades de canvas por px a la resolucion de
  authoring con match 0 = 1).
- **Orientacion del dispositivo**: fuera del kit; el lock landscape por escena es una limitacion
  manual documentada en el README de verify (no se toca C# en v1.4).

#### Capacidades v1.5 (overrides de captura por estado)

v1.5 es aditiva y retrocompatible: los contratos sin `capture.states[].sizes` / `.layout` (las 17
pantallas v1.1-v1.4) validan y capturan igual que antes; los selftests pasan 43 -> 47
(`kit-state-layout`, `kit-state-layout-invalid`, `kit-state-layout-check`,
`kit-state-sizes-probes`). Sin condicionales por pantalla: todo se gatilla por claves opcionales
del estado.

- **`capture.states[].sizes`** (opcional, ambos modos): lista no vacia de `WxH` sin duplicados.
  Ese estado se captura en sus propios tamanos en vez de `capture.sizes` (archivos
  `<state>_<W>x<H>.png`); `check_screen.py --captures` recorre esos tamanos y suma el total
  esperado por estado (`checked (N/M archivos | K estado(s) x tamanos por estado)`).
  `-uiScreenSizes` sigue pisando a todos los estados.
- **`capture.states[].layout`** (opcional, solo target escena `.unity`; en `.prefab` ->
  ContractError): claves exactas, todas opcionales pero al menos una:
  - `scaler: [W, H]` (> 0): todos los `CanvasScaler` de la escena pasan a `referenceResolution
    (W, H)` (match intacto) y es el escaler de los probes de ese estado
    (`check_screen.py: state_probe_scaler`; el `match` sale de `invariants.canvases[0].scaler[2]`,
    default 0). El `rect` de los probes sigue en unidades de canvas centradas con ese escaler.
  - `letterbox: [w, h]` (> 0): campos `x`/`y` de todos los `LetterBoxer` de la escena (el
    `PerformSizing` de runtime es del componente; en edit-mode la captura renderiza el frame
    completo del RenderTexture).
  - `rects: [{go, rect_file_id, anchorMin?, anchorMax?, anchoredPosition?, sizeDelta?, rotZ?}]`:
    `go` (GameObject fileID) y `rect_file_id` (RectTransform del GO) presentes en el YAML de la
    escena; `rect_file_id` unico en el estado; `anchorMin`/`anchorMax`/`anchoredPosition`/
    `sizeDelta` pares `[x, y]` finitos; `rotZ` grados Z (`Quaternion.Euler(0, 0, rotZ)`; ausente =
    no se toca la rotacion).
  - `sprites: [{go, file_id, sprite_path}]`: `go` y `file_id` (componente `Image` del GO)
    presentes en la escena; `file_id` unico en el estado; `sprite_path` relativo bajo `Assets/`
    con archivo existente; se carga con `AssetDatabase.LoadAssetAtPath<Sprite>` y se asigna a
    `Image.sprite`.
  - Claves desconocidas o faltantes -> `ContractError` nombrando `capture.states[i].layout...`
    (exit 2). `screen_contract.py` valida membership de fileIDs en la escena y existencia del
    archivo del sprite; `UiScreenCapture.cs` (`ValidateLayoutSchema`) espeja las formas y al
    aplicar re-valida que el RT/Image pertenezca al `go` y que el sprite cargue.
- **Aplicar y restaurar por estado**: `UiScreenCapture` aplica el layout en memoria al entrar al
  estado y lo restaura en un `finally` al terminar sus tamanos (`RestoreLayout`: locals
  `canvasScaler.referenceResolution`, `letterBoxer.x/y`, campos del RectTransform — anchors, pos,
  sizeDelta, rotacion local — e `Image.sprite`). El estado siguiente y la escena reabierta desde
  disco al final ven el layout autorado. Los estados sin `sizes`/`layout` capturan igual que en
  v1.4.
- **Sonda de compatibilidad**: `check_screen.py --captures` no cambia el mapeo de probes salvo el
  `layout.scaler` del estado; `kit-state-sizes-probes` prueba que sin `layout.scaler` un probe
  horizontal se evalua con el escaler vertical del contrato y cae fuera del PNG, y con
  `layout.scaler` pasa (6/6 archivos, 3 estados con tamanos por estado).

## Receta de reemplazo (swap de una pieza aprobada)

Cambiar arte de una pieza existente (p. ej. reemplazar el wordmark placeholder por el legal):

1. Mismo `piece.id`, mismo `output`, mismo `px` y mismo GUID. No se toca la escena ni el `.meta`.
2. Generar/producir el candidato nuevo, publicarlo en la wave de revision, registrarlo y aprobar
   (`approval` nuevo + `review_url`; opcionalmente guardar el candidato rechazado anterior en la
   prosa del contrato).
3. Reemplazar el archivo en `Docs/art/ui/<screen>/approved/` y actualizar
   `approved_sha256` en el contrato. Si cambio el `px`, NO es swap: es otra pieza y exige change
   de contrato + escena.
4. Reconstruir con reconocimiento explicito del drift:
   ```bash
   python tools/art/build_screen.py --screen splash --dry-run
   python tools/art/build_screen.py --screen splash --ack-sha ui_splash_title_01
   ```
   Sin `--ack-sha`, el builder detecta `DRIFT` y sale 1 sin escribir. Con el ack reescribe los
   bytes en el mismo path, actualiza el manifiesto y la fila del ledger; el GUID y la escena no
   cambian.
5. Re-correr `python tools/art/check_screen.py --screen splash` y el gate de captura (P3).

## Pantalla nueva (mismo kit, sin codigo)

1. Abrir un SDD change nuevo para la pantalla.
2. Agregar `Docs/art/screens/<screen>.md` (prosa + un bloque `json`; `screen` lowercase decide la
   carpeta `Assets/Art/UI/<Screen>/`; para ids multi-palabra o CamelCase declarar `art_dir` con
   el nombre PascalCase de una sola palabra, p. ej. `"art_dir": "MainMenu"` ->
   `Assets/Art/UI/MainMenu/`).
3. Generar/aprobar piezas y colocarlas en `Docs/art/ui/<screen>/{src,approved}/`; registrar
   candidatos en la wave de revision que corresponda.
4. `python tools/art/build_screen.py --screen <screen>` produce PNG/meta/manifiesto y agrega
   filas al ledger UI (que conserva las de otras pantallas).
5. Cablear la escena en el mismo change o en uno dedicado, correr `check_screen.py --screen
   <screen>` y el gate de captura con sus probes.
No se modifican `screen_contract.py`, `ui_screen_kit.py`, `build_screen.py`, `check_screen.py` ni
`selftest_screen_kit.py`, salvo el slice P0 de la Regla de oro cuando una pantalla necesita una
capacidad nueva del kit.

## Decisiones registradas del gate 0.2 (Splash)

- Cap de CU para corridas Layer de Splash: **24 CU**; gasto real **6.8 CU** (1 corrida, 4
  variantes); estimado presupuestado 12 CU.
- Wordmark: se acepta el **blob naranja placeholder** en el slot durante este ciclo; el wordmark
  legal se provee despues en el mismo id/path/px. No se inventa texto.
- Pagina de revision: `Docs/art/evidence/concepts/v16/` + `index.html`, commit
  `docs(ui): wave 16 splash production candidates`, push a `main`; verificada en
  `https://luisplata.github.io/MatchBall/`.
- Aprobacion: delegada al maintainer en esta corrida (`maintainer (auto-delegated)`,
  `2026-12-15`), registrada por pieza en `Docs/art/screens/splash.md`.
