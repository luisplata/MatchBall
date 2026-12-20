# Store — gate de captura del panel Store (1 estado, kit v1.2)

Change: **implementa la pantalla de store** (`store`, P3), panel `Canvas/Store`
(`526794096` / RT `526794097`, offscreen en `x=-2000` en disco) de
`Assets/Scenes/MainMenu.unity`.
Contrato: `Docs/art/screens/store.md` (bloque `capture`; 4 piezas, 4 nodos, 1 estado, 16 probes,
60 `preserve_docs`, 22 docs en `expected_fields`).
Herramienta: `Assets/Editor/ArtContract/UiScreenCapture.cs` (kit de captura **v1.2**, sin cambios).
Gate: `python tools/art/check_screen.py --screen store --captures`.

Baselines congelados: `Docs/art/verify/store/capture/` (3 PNG:
`store_900x{1900,1600,1950}.png`). Capturas frescas: `Temp/screen-captures/store/` (ignorado por
git). Sin hashes de captura (DRL-4): la evidencia es tolerancia de diff + probes.

## Metodo

`UiScreenCapture` (namespace `DarkVoid.ArtContract`, v1.2) renderiza la escena real del contrato a
una `RenderTexture` WxH ARGB32 depth 24 por la camara del canvas (`Canvas.worldCamera`
`180168347`): nada de `ScreenCapture` ni del Game view; la resolucion la manda el contrato.

1. Lee `Docs/art/screens/store.md` (unico bloque cercado ```` ```json ````) con `JsonUtility`:
   `scene`, `capture.sizes`, `capture.states` (`[{id, show[], hide[], place[]?}]`),
   `capture.fresh_dir`, `capture.baseline_dir`. Los `probes` los evalua el gate Python.
2. Abre `Assets/Scenes/MainMenu.unity` en `Single` e indexa **todos** los GameObjects y
   RectTransforms de la escena por fileID del YAML (`GlobalObjectId.targetObjectId`).
3. Estado unico `store`: `show: [1765404667, 526794096]` (Canvas root + GO Store),
   `hide` de los 14 GOs activos del menu que quedarian bajo el panel (`138677706` BG,
   `1667539686` Image/card, `686077421` Button_Play, `98294573` Title, `1145341975` GameOptions,
   `2052526146` Menu, `710130478` Profile, `1448102724` Instruccions, `1120369554` Configuration,
   `103128438` AudioSettings, `206345209` LanguageSettings, `1075823798` NameSettings,
   `988236329` Profile2, `328980549` Heroes; `587598624` filter ya esta inactivo) y
   `place: [{go: 526794096, rect_file_id: 526794097, anchoredPosition: [0,0]}]`: Store RT se
   mueve de `(-2000,0)` a `(0,0)` **solo en memoria** y se restaura en `finally`; la escena se
   recarga de disco. `git status` no cambia tras capturar.
4. Por tamano: `RenderTexture.GetTemporary(W, H, 24, ARGB32)`, `Canvas.ForceUpdateCanvases()`,
   verifica cada `AspectRatioFitter` activo (`Backdrop` `2085000031`), `camera.Render()`,
   `ReadPixels`, `EncodeToPNG`. Escribe `<state>_<W>x<H>.png` en `fresh_dir` o `baseline_dir`
   (`Capture("store", true, null)` baseline; `Capture("store", false, null)` frescas).
5. `finally`: restaura `activeSelf`, `anchoredPosition` y `enabled`; reabre la escena de origen.
   Nunca `SaveScene` ni `SaveAssets`: `Assets/` queda intacto.

### Commands

```bash
# Baseline/frescas en el Editor abierto (Unity 6000.3.10f1) via Unity MCP execute_code:
#   DarkVoid.ArtContract.UiScreenCapture.Capture("store", true, null)   -> baseline (exit 0)
#   DarkVoid.ArtContract.UiScreenCapture.Capture("store", false, null)  -> frescas (exit 0)
# Batch (Editor cerrado):
Unity.exe -batchmode -quit -executeMethod DarkVoid.ArtContract.UiScreenCapture.BatchCaptureScreen \
    -uiScreen store -uiScreenBaseline
Unity.exe -batchmode -quit -executeMethod DarkVoid.ArtContract.UiScreenCapture.BatchCaptureScreen \
    -uiScreen store

# Gate (estatico + capturas):
python tools/art/check_screen.py --screen store --captures
```

Exit codes de `UiScreenCapture`: `0` PASS / `1` error de captura / `3` estado del editor / `5`
excepcion. En esta corrida `Capture("store", true, null)` y `Capture("store", false, null)`
salieron **0** con 3 capturas y 0 fallos; las 3 frescas pasaron diff contra los 3 baselines
(`bad_ratio_max 0.005`, `mean_abs_max 2.0`, `pixel_tolerance 16`).

## Estados y tamanos

| Estado | Que muestra | Tamanos / baselines |
|---|---|---|
| `store` | Backdrop `bg1` full-bleed (fitter `EnvelopeParent 0.5625`: 1068.75x1900 / 900x1600 / 1096.875x1950), placa de titulo ink con drips teal/naranja y barra bone `(0,643)` 705x138, tabs contenedor ink + activo teal glossy con barra bone + inactivo plum `(0,465)` 652x93, back pill teal glossy con flecha bone `(0,-647)` 215x95; menu oculto | `store_900x1900.png`, `store_900x1600.png`, `store_900x1950.png` |

A 900x1600 el backdrop encaja exacto (900x1600); a 900x1900 y 900x1950 el host del fitter mide
1068.75x1900 y 1096.875x1950 (full-bleed). Los 3 PNG son RGBA8 del tamano declarado.

## Que muestran los baselines (inspeccion visual vs v15/store.jpg)

Solo se ve el panel Store sobre el backdrop opaco; no quedan visibles BG del menu, titulo del
menu, botones PLAY/SHOP/BALLPASS/SETTINGS, ni configuracion. El **Content del ScrollView esta
vacio en edit mode** (las cards las instancia `StoreMediator.Start` en Play): las baselines
muestran chrome + backdrop, **sin cards ni textos** (misma limitacion A1 que ballpass).

- **Backdrop** `ui_store_backdrop_01` (1080x1920): copia byte-identica de
  `Docs/art/ui/bg/bg1.jpg` (0 CU, reinterpretacion declarada: swirls mas densos que `store.jpg`,
  misma paleta de MainMenu).
- **Placa de titulo** `ui_store_title_01`: placa ink `#1B0F11` con rim sutil, drips teal
  `#0FB0B8/#05A5A5` arriba-izq/der y naranja `#F67613/#F58A2B` abajo-izq/der con contorno ink,
  barra bone `#C7BCBA` con highlight y sombra (placeholder de texto, sin texto horneado).
- **Tabs** `ui_store_tabs_01`: contenedor ink `#1B0F0F`; tab activo teal glossy
  `#17B6BE->#05A5A5->#03949C` con barra bone; tab inactivo plum `#311B32` con rim `#4A2C4C`,
  pill `#251329` y barra oscura. Decorativos: no hay logica de filtro en C#.
- **Back pill** `ui_store_btn_back_01`: pill teal glossy `#18BCC4->#09A1A6->#05777C`, gloss
  `#7ADBDB` + burbujas, sombra base `#046E74`, flecha bone `#E2D4CE` con sombra `#045F66`.
  La flecha apunta a la derecha como el concepto aunque la accion es cerrar/volver.
- **Concepto vs runtime (declarado)**: `v15/store.jpg` muestra 6 cards, iconos moneda/gema,
  splatter magenta por card y CTAs rosa/naranja; el runtime tiene **4 productos reales**
  (`EconomyLocal`: ICE, JOKER, LEAD, RAY; 100 GOLD c/u), iconos `BOLAS*` compartidos de
  `ImagesFactory`, card plana restilizada con built-ins de Unity (`UISprite` 10907 sliced +
  `Knob` 10913) y TMP vivos (`100 GOLD`, `BUY`), `howMuchPerBuy` vacio (mapper pre-existente
  exige `Reward.type == "powerup"` y `EconomyLocal` usa `"POWERUP_*"`). No se inventaron
  cards ni estados falsos.

## Probes (16; `min_fraction 0.9`; rect canvas centrado)

Medidos en P1a sobre los rasters @2x y bg1 simulando los 3 tamanos; P3 los confirma sobre las
3 baselines/frescas. **Sin ajustes P3**: las 16 fracciones son 1.000 salvo P1 a 900x1600 (0.998) y P3 a
900x1600 (0.990); en los 3 tamanos todas superan 0.9.

| # | estado | rect | objetivo | mediana RGB 1900/1600/1950 | fraccion 1900/1600/1950 |
|---|---|---|---|---|---|
| 1 | store | [0,-430,40,16] | backdrop plum centro | (52,18,41)/(47,15,36)/(53,18,42) | 1.000 / 0.998 / 1.000 |
| 2 | store | [-300,-420,30,16] | backdrop magenta izq | (254,2,123)/(255,1,123)/(255,3,124) | 1.000 / 1.000 / 1.000 |
| 3 | store | [330,-690,12,8] | backdrop naranja der-abajo | (254,76,6)/(254,78,6)/(255,77,5) | 1.000 / 0.990 / 1.000 |
| 4 | store | [40,-780,12,8] | backdrop teal inferior | (24,188,173)/(24,186,171)/(26,183,169) | 1.000 / 1.000 / 1.000 |
| 5 | store | [-187,614,30,12] | title placa ink | (27,15,17) | 1.000 / 1.000 / 1.000 |
| 6 | store | [-37,646,36,10] | title barra bone | (199,188,186) | 1.000 / 1.000 / 1.000 |
| 7 | store | [-296,662,12,8] | title drip teal | (6,167,168) | 1.000 / 1.000 / 1.000 |
| 8 | store | [-292,594,18,10] | title drip naranja | (246,118,19) | 1.000 / 1.000 / 1.000 |
| 9 | store | [-236,506,40,6] | tabs contenedor ink + velo | (40,29,29) | 1.000 / 1.000 / 1.000 |
| 10 | store | [-276,465,30,12] | tabs activo teal | (5,165,165) | 1.000 / 1.000 / 1.000 |
| 11 | store | [-161,465,40,8] | tabs barra bone | (199,188,186) | 1.000 / 1.000 / 1.000 |
| 12 | store | [64,465,14,10] | tabs pill interior plum | (37,19,41) | 1.000 / 1.000 / 1.000 |
| 13 | store | [-74,-650,12,10] | back pill cuerpo teal | (9,161,166) | 1.000 / 1.000 / 1.000 |
| 14 | store | [2,-613,30,6] | back pill gloss | (122,219,219) | 1.000 / 1.000 / 1.000 |
| 15 | store | [10,-647,10,7] | back pill flecha bone | (225,212,206) | 1.000 / 1.000 / 1.000 |
| 16 | store | [2,-678,14,6] | back pill sombra base | (3,110,116) | 1.000 / 1.000 / 1.000 |

Ajustes P1a (con `why` en el contrato, antes de capturar):

- Probe 3 (backdrop naranja): rect nominal `[390,-300,24,14]` cruzaba swirls oscuros/borde a
  900x1600 (0.479) y 900x1950 (0.250) por el reescalado `k=1920/H` del fitter; movido a blob
  naranja solido der-abajo `[330,-690,12,8]`.
- Probe 4 (backdrop teal): rect nominal `[420,620,24,14]` caia sobre swirls magenta/oscuros a
  1600 (0.030) y 1900 (0.685); movido a blob teal solido inferior `[40,-780,12,8]`.
- Probe 15 (flecha back pill): rect nominal `[20,-647,10,7]` cae en el hueco entre asta
  (x72..128) y chevron (desde x~131) del SVG (0.517/0.550); movido 10u a la izquierda
  `[10,-647,10,7]` sobre el asta solida.

## Probe edit-mode (Unity MCP, sin Play)

Sobre `Assets/Scenes/MainMenu.unity` abierto desde disco (nunca `SaveScene`), consola limpia al
abrir la escena:

- `Canvas/Store`: `anchoredPosition (-2000,0)` en memoria y en disco; rect 900x1900; ultimo
  hijo del Canvas (`15/16`); hijos `Backdrop, Scroll View, TitlePlate, Tabs, ButtonBack`.
- `Backdrop` (`2085000041`, hijo de Store): `m_Component` = RectTransform `2085000042`,
  CanvasRenderer `526794099`, Image `526794098`, AspectRatioFitter `2085000031` (EnvelopeParent
  0.5625); rect `1068.75x1900`; sprite `Assets/Art/UI/Store/ui_store_backdrop_01.png`; raycast 1.
  El GO Store ya no tiene Image/CanvasRenderer propios.
- `TitlePlate` `(0,643)` 705x138 sprite `ui_store_title_01.png`; `Tabs` `(0,465)` 652x93 sprite
  `ui_store_tabs_01.png`; `ButtonBack` `(0,-647)` 215x95 sprite `ui_store_btn_back_01.png`,
  Button ColorTint targetGraphic ButtonBack, `onClick` persistente vacio, interactable.
- `PanelFloatingUiRules` (`526794102`): `panel=Store`, `showButton=[Store]` (SHOP), `closeButton`
  `[Home, Ballpass, ButtonBack]`.
- `Scroll View`: `(0,-50.4)` 740x765; Image `493957811` `enabled=False`; ScrollRect content
  `Content`, viewport `Viewport`, vertical `Scrollbar Vertical`, horizontal `Scrollbar Horizontal`.
- `Viewport`: anchors 0..1, pivot .5; `Content`: top-stretch, children 0; `GridLayoutGroup`:
  cell `219.4x368`, spacing `25.6x28.8`, FixedColumnCount 3, UpperCenter, padding 0, startAxis
  **Horizontal**; ContentSizeFitter vertical MinSize; StoreMediator parent `Content`,
  item `Assets/Prefabs/Store/StoreElement.prefab`, factory `Store`.
- `nullComponents` en Store y en la escena = 0.

## Prefab `StoreElement.prefab` (restyle P2b; fuera del gate de contrato)

- 39 docs (23 -> 39; 16 nuevos `2086000001-004` Face, `011-014` Well, `021-024` BuyPill,
  `031-034` BuyLabel). Root Image `1521315799391177445` = built-in UISprite `10907` (32x32
  `Background`, type Sliced) color rim `#8C6388`; hijos `Face` (stretch inset 3, UISprite sliced
  plum `#462D43`), `Well` (`Knob` 10913, 186x186 en `(0,59)`, ink `#1B0F11`), `StoreToBuy`
  (built-in UISprite 108x108 en `(0,59)`, raycast 0; runtime lo reemplaza por `BOLAS*`),
  `howMuch` reparentado al root `(0,-70)` 139x22 con TMP `X 5` 16 bold bone,
  `NumberOfCoins` `(0,-41)` 139x26 con TMP `100 GOLD` 20 bold bone, `BuyPill` 159x51 en
  `(0,-126.5)` UISprite sliced naranja `#F67613` con `BuyLabel` TMP `BUY` 19 bold ink
  (`#1A0E10`); `CoinToSell` inactivo (conserva `BALLPASS1` `59f52eb4...`); Button root
  transition 1 ColorTint targetGraphic BuyPill; StoreItem refs
  (`itemImage/itemCost/howMuchPerBuy/buyButton`) y SfxControllerClick intactos.
- Greps: `54432eb7` (Card.png) 0; `4d6b0f1c` (StoreExample.png) 0; `59f52eb4` 1 (CoinToSell
  inactiva); `10907` 4; `10913` 1; `BUY`/`100 GOLD`/`X 5` 1 c/u. Unity reimporto el prefab
  (0.40 s) y `LoadAssetAtPath` resolvio todo: `nullComponents=0`, `StoreItem` con las 4 refs.
- Sin gate automatico (el schema del Screen Kit exige nodo de escena por pieza y el prefab no
  esta en MainMenu.unity): verificado por carga en Editor + grep + smoke Play.

## Negativos (solo `Temp/`, restaurados; `git status` limpio)

- **(a) sprite de nodo distinto** (`TitlePlate` con guid de `tabs`) ->
  `check_screen --root Temp/neg-store --screen store` exit 1, `WIRE-SPRITE`.
- **(b) anchoredPosition de `526794097` cambiada a -1999** -> exit 1,
  `INVARIANT-EXPECTED &526794097`; y `check_screen --screen mainmenu` sobre la misma escena
  -> exit 1, `INVARIANT-EXPECTED &526794097` (prueba del acoplamiento con mainmenu).
- **(c) `m_CellSize` 219.4x368 -> 220x368** -> exit 1, `INVARIANT-EXPECTED &1426636415`.
- **(d) quitar `2085000031` de `m_Component` de `Backdrop`** -> exit 1, `WIRE-FITTER-REF` +
  `INVARIANT-PRESERVE &2085000031`.
- **(e) probe 1 fuera de rango** (`rgb [[0,0],[0,0],[0,0]]`) ->
  `check_screen --root Temp/neg-store-capture --screen store --captures --fresh <fresh>
  --baseline <baseline>` exit 1, 3 `CAPTURE-PROBE` (1 por tamano).
- **Conflicto mainmenu/configuracion probado**: `Docs/art/screens/mainmenu.md` y
  `Docs/art/screens/configuracion.md` sin diff; preservados `526794096-100/102/103` vivos con
  owners; `526794097` en `(-2000,0)`; `526794102.panel 526794096`; regresiones
  `--screen mainmenu|configuracion --captures` PASS (0 hallazgos). El fitter en `Store` se
  probo en P2a y se descarto: en Unity `EnvelopeParent` fuerza `anchoredPosition (0,0)` del RT
  que lo lleva y arrastraba `526794097` de `-2000` a `(0,0)` en memoria (habria roto la captura
  `menu`); se movio al hijo `Backdrop` (`2085000041`) como en configuracion AD-3.
- **Aviso de escena corregido**: la primera version dejaba dos CanvasRenderer en `Backdrop`
  (`526794099` reparentado + `2085000043` nuevo) y Unity logueaba "GameObject 'Backdrop' does
  not reference component CanvasRenderer. Fixing."; se elimino `2085000043` y `Backdrop`
  referencia `526794099`. Tras el fix la escena abre con consola vacia.
- **`m_StartAxis`**: con el `1` (Vertical) del design AD-7 el Play mostro orden column-major
  (ICE y JOKER en columna 1; LEAD/RAY en fila 1); se fijo `0` (Horizontal) y el Play confirma
  orden fila por fila (ICE, JOKER, LEAD en fila 1; RAY en fila 2).

## Smoke de Play mode (honesto, via Unity MCP)

Entorno: Editor 6000.3.10f1, `Login.unity` cargada, Play via MCP; login Google no es ejecutable
desatendido, asi que se invoco `Login.StartGame()` (mismo callback que usa `LoginGoogle`).

- [x] `MainMenu` activa en Play; Store en `localPosition (-2000,0,0)` (comportamiento existente
      de `PanelFloatingUiRules.Start`). Primer arranque: `EconomyLocal.GetAvailablePurchases`
      fallo con `ArgumentNullException` (pre-existente al saltar login: `GetConfig()` sin
      config cargada; identico al smoke de configuracion) y quedo 0 cards. Se invoco el metodo
      publico `IGameConfigurationUseCase.LoadConfig()` (el mismo paso que hace `Login.Login`)
      y `SceneManager.LoadScene(1)`; el segundo arranque creo las cards.
- [x] 4 cards reales (`StoreElement(Clone)`) bajo `Content`: ICE, JOKER, LEAD, RAY; tamano
      `219.4x368`; posiciones `(125,-184) (370,-184) (615,-184)` fila 1 y `(125,-581)` fila 2
      (3 columnas; la fila 2 queda en columna 1 porque `GridLayoutGroup UpperCenter` centra la
      grilla completa, no cada fila: limitacion de Unity, no corregible sin C#).
- [x] Textos vivos por card: `NumberOfCoins='100 GOLD'` 20 bold bone, `BuyLabel='BUY'` 19 bold
      ink, `howMuch=''` (vacio: `Reward.type "POWERUP_*"` != `"powerup"`, mapper pre-existente).
      Iconos runtime: `BOLAS ESPECIALES`, `ESPECIALES1`, `ESPECIALES2`, `ESPECIALES3` (BOLAS*
      compartidos); capas de card: root/`Face`/`BuyPill` built-in `Background` (UISprite),
      `Well` `Knob`, `CoinToSell` inactivo.
- [x] Click SHOP (`Canvas/Menu/Store` Button) -> Store tweenea a `(0,0,0)` en ~0.5 s; backdrop
      `1068.75x1900` tapa el menu; `Content` 740x764.8.
- [x] Click card ICE (Button root, targetGraphic `BuyPill`) -> compra: `GOLD` 1650 -> 1550
      (-100), `PlayerInventory` `POWERUP_ICE` 3 -> 8 (+5 via `HowMuchPowerUpsByBuy` con config);
      mensaje `Compraste  de buy_ice` (howMuchPerBuy vacio + PurchaseName=id, pre-existente);
      `sfx_ui_tap`/`SfxStoreBuy` no audibles en headless. Prefs del editor restauradas al valor
      previo (`GOLD=1650`, inventario original) al terminar.
- [x] Click `ButtonBack` (`Canvas/Store/ButtonBack`, sin listeners persistentes; listener de
      `Hide` agregado en `Start`) -> Store vuelve a `(-2000,0,0)`; SHOP lo reabre a `(0,0,0)`.
- [x] Consola en Play: solo pre-existentes (`DOTween initialized`, `[UiSfxAutoHook] ... 12
      button(s)`, `[Economy] Error al obtener compras` antes de `LoadConfig`); sin avisos de
      `Backdrop`/CanvasRenderer ni excepciones de Store. Cierre: Play detenido via MCP; Editor
      en `MainMenu` limpia (`isDirty False`), consola limpiada, `Assets/Editor/CiBuild.cs.meta`
      residual borrado.
- Queda manual: login Google real, audio audible, click fisico/touch/gamepad y compra con
  backend real.

## Limitaciones

- En edit mode `Content` esta vacio: las baselines muestran chrome + backdrop sin cards (las 4
  cards se verifican en Play y por valores de componente). No hay baseline con cards.
- 4 items reales (no 6); iconos `BOLAS*` compartidos (no monedas/gemas); card plana con
  built-ins de Unity sin splatter; CTA naranja unico; `howMuchPerBuy` vacio en runtime.
- Tabs decorativos (sin filtro C#); flecha del back pill a la derecha aunque cierra; `BUY`
  literal TMP en la card; scrollbars legacy 0x0 conservados (invisibles).
- Fila 2 con 1 card queda en columna 1 (izquierda), no centrada (GridLayoutGroup centra la
  grilla, no cada fila).
- Prefab fuera del gate del Screen Kit (verificado por carga/consola/grep/smoke, no por
  `check_screen`).
- Backdrop = reinterpretacion declarada (reuse byte-identico de `bg1.jpg`, 0 CU; swirls mas
  densos que `store.jpg`).
- Desviaciones declaradas respecto del design: (1) `AspectRatioFitter` en hijo `Backdrop`
  `2085000041` (no en el GO `Store`, AD-4) por el comportamiento `EnvelopeParent` de Unity;
  (2) `m_StartAxis 0` (no 1, AD-7) para orden fila por fila; (3) sin `2085000043` (un solo
  CanvasRenderer por Graphic).

## Gates medidos

- `build_screen.py --screen store --dry-run` -> 0 writes; build real -> **10 writes**
  (4 PNG + 4 `.meta` + `store.build.json` + ledger), segunda corrida **0 writes**;
  `Docs/art/deliveries-ui-v1.csv` 48 -> **52 filas**; `Assets/Art/UI/Store/` 8 archivos +
  `Store.meta` (folder guid `f1703adfb31fd184086c6970c12d3dac`).
- `check_screen.py --screen store` -> PASS; `--no-wiring` -> PASS;
  `--captures` -> PASS (3/3 archivos, 0 hallazgos, 16 probes x 3 tamanos).
- Regresiones `--screen mainmenu|configuracion|splash|login|ballpass|victory|defeat` static ->
  PASS; `--captures` (frescas via `UiScreenCapture.Capture`) -> PASS 0 hallazgos cada una.
- `audit_art_manifest.py`: 4 violaciones / 2 reglas; **ORPHAN 20** (18 -> 20 por
  `ui_common_card_01.png` y `ui_store_placeholder_01.png`), sin `ORPHAN-STALE`;
  `PX-ENTREGA-PENDING 6/6`.
- `selftest_art_gates.py`: baseline 25 casos / 4 hallazgos; `selftest_screen_kit.py`: 39/39 PASS.
- `check_placeholder_wiring.py --plan`: MAPA 36 NEW = 16 `cableado` + 17 `sin_slot` + 3
  `bloqueado` (sin cambio), mismos 6 hallazgos APW-3.
- `check_capture_diff.py --verify-manifest`: **16/16 PASS**.
- `MainMenu.unity`: docs 985 -> **1001** (16 nuevos), 0 ids duplicados; `mainmenu.md` y
  `configuracion.md` sin diff; 0 archivos del kit o C# tocados.
- 0 CU de Layer (composite reuse); acumulado del ciclo 13.6/120 CU.

## Commits de origen

- `8db7997` feat(art): add store screen contract and svg sources
- `ab1cdef` docs(ui): wave 30 store production candidates
- `bfd239e` feat(ui): wire store screen pieces in MainMenu scene
- `0d846b0` feat(ui): restyle StoreElement prefab toward store concept
- `49472f5` docs(art): retire store v1 replaced sprites
- fix de P3 (CanvasRenderer de Backdrop + grid startAxis) en el commit siguiente a `49472f5`.
