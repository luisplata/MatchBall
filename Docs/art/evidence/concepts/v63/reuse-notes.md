# v63 — Resultados (victory / defeat / pvpresult): produccion (Screen Kit v1.4)

- Cambio SDD: `resultados` (pantallas `victory` y `defeat` en `Assets/Scenes/Game.unity`, y
  `pvpresult` en `Assets/Scenes/PvPResult.unity`). Fecha: 2026-12-21. Rama `main`.
  Wave **v63** (produccion). Tope real al arrancar el apply: `v62-verify` (ballpassreward), asi
  que P = **v63** (max+1) y verificacion = **v64-verify** (max+2). No se piso ni renumero
  ninguna wave ajena (v59/v60-typography, v61, v62-verify intactas).
- Presupuesto: **0 CU** (`estimated_cu 0`, `cap_cu 0`, `spent_cu 0`); sin llamadas Layer. Solo
  2 rasters @2x con Google Chrome 159.0.8154.112 headless + 3 mocks compuestos con Pillow 13 y
  la brand TTF `Assets/Fonts/MatchBallance/MatchBallanceDisplay-Regular.ttf`.
- Que cambia en arte (solo 2 placas, mismo piece id / output / px / GUID):
  - `ui_victory_title_01` (750x286, GUID `ebee493d-5172-7e85-2e2e-8431fd22c778`): se retiro el
    rect de la barra placeholder bone-light `#FBE6D3` 398x66 (x176..574, y100..166, rx18). La
    zona queda slab naranja limpio `#F17B10`; centro de la zona liberada canvas `(0, 569)`
    (svg 375,133). SVG `<title>` actualizado; sin `<text>` ni `<image>`.
  - `ui_defeat_title_01` (810x327, GUID `759b614a-73bf-e44a-d402-be2b441757b9`): se retiraron
    los 3 rects de la barra bone `#E0D6CD` 418x43 (x195..613, y112..155, rx14; brillo `#F2ECE6`,
    sombra `#C6B8AE`). La zona queda slab magenta limpio (gradiente `#D7174F -> #C91A4C ->
    #B81545`); centro canvas `(0, 592.1)` (svg 404,133.5).
  - `ui_pvpresult_title_plate_01` **no se toca** (ya tenia zona libre px 230..770; centro
    canvas `(80, 352)`). Sin re-raster ni build de pvpresult en P1a.
  - El candidato de placa con barra (v24 victory / v26 defeat) queda superado.
- TMP headlines (escena, P2a; sin texto horneado en arte), brand font
  `Assets/Fonts/MatchBallance/MatchBallance Display SDF.asset` (guid
  `e8d387e46e6028b44be7d3f70cf99724`, `m_fontAsset {fileID: 11400000, guid: e8d387...,
  type: 2}`, `m_sharedMaterial {fileID: 2606188074476775290, guid: e8d387..., type: 2}`; atlas
  estatico con A-Z), sin outline; fallback documentado si la SDF no renderizara:
  LiberationSans SDF bold conservando rect/pt/color.

| Escena | Nodo (GO / RT / CR / TMP) | Padre | Pos local => canvas | SizeDelta | Texto | pt | Color | Contraste WCAG |
|---|---|---|---|---|---|---|---|---|
| Game.unity (WinPanel) | `TitleText` `1877100031/032/033/034` | TitlePlate RT `1877100002` | `(0, 10)` => `(0, 569)` | 600x96 | `VICTORY` | 60 ink | `#1A0E10` (`rgba 437129471`) | 6.79:1 sobre `#F17B10` |
| Game.unity (GameOverPanel) | `TitleText` `1877100035/036/037/038` | TitlePlate RT `1877100042` | `(0, 30)` => `(0, 592.1)` | 620x90 | `DEFEAT` | 56 blanco | `#FFFFFF` (`rgba 4294967295`) | 5.1:1 sobre `#D7174F` (6.2:1 bordes `#B81545`) |
| PvPResult.unity | `TitleText` `2084700301/302/303/304` | TitlePlate RT `2084700022` | `(80, 0)` => `(80, 352)` | 520x110 | `WINNER` | 64 bone-light | `#FBE6D3` (`rgba 4226208767`) | 12.8:1 sobre plum `#32202F` |
| PvPResult.unity | `BadgeLeft` `2084700311/312/313/314` | WinnerLeft RT `2084700152` | `(-500, -286)` | 360x72 | `WINNER` | 40 ink | `#1A0E10` (`rgba 437129471`) | ink sobre glow dorado (se mide en P3) |
| PvPResult.unity | `BadgeRight` `2084700321/322/323/324` | WinnerRight RT `2084700192` | `(500, -286)` | 360x72 | `WINNER` | 40 ink | `#1A0E10` (`rgba 437129471`) | idem espejo |

- **Desviacion declarada de geometria (victory/defeat)**: el design tabulaba `local (0,-10) =>
  canvas (0,549)` (victory) y `local (0,-30) => canvas (0,532.1)` (defeat). Esos valores
  invierten el signo de y local de Unity (y+ hacia arriba): el eje de la barra retirada en el
  SVG es canvas 569 (victory) y 592.1 (defeat). Los TMP se colocan en el centro real de la zona
  liberada `(0, +10)` y `(0, +30)`; rects, pt y colores son los del design. PvP no tenia
  desviacion (`local (80,0) => canvas (80,352)`).
- Anclas/pivot `(0.5, 0.5)`, layer 5 (UI), `m_IsActive 1` (BadgeLeft/BadgeRight heredan el
  apagado de WinnerLeft/WinnerRight, que siguen `m_IsActive 0` en disco y se prenden por estado
  `left_wins`/`right_wins`); RT del TMP anexado al final de `m_Children` del RT padre.
- Mocks: los 3 `*_panel_mock.png` son **mock; la baseline real es la captura Unity TMP**
  (edit-mode, `UiScreenCapture` v1.4, P3). Se componen con Pillow sobre los rasters aprobados en
  sus posiciones de contrato y el texto con la brand TTF (fuentes no son TMP reales: pesos,
  hinting y antialias pueden variar). No son baseline ni se referencian por hash en contratos.

## Contenido de la wave (shas)

| Archivo | Origen | px | sha256 |
|---|---|---|---|
| `resultados_victory_title_preview_2x.png` | copia byte a byte de `Docs/art/ui/victory/approved/ui_victory_title_01@2x.png` | 1500x572 RGBA | `ba91ebe4a131c059954d489642aa7e872a23d2d1bd788fb78d8949c68513bfad` |
| `resultados_defeat_title_preview_2x.png` | copia byte a byte de `Docs/art/ui/defeat/approved/ui_defeat_title_01@2x.png` | 1620x654 RGBA | `e792d361a45e241fe2e67c2b30bc944d51bdc1192e2972373807858989b156ce` |
| `resultados_victory_panel_mock.png` | mock Pillow (backdrop + piezas aprobadas + VICTORY/Continue/Duplicate coins con la brand TTF) | 1800x3800 RGB | `b07e2800998ec4db48f8dc0942a41fc87571b84dd015342e695839ba57fa8606` |
| `resultados_defeat_panel_mock.png` | mock Pillow (backdrop + piezas aprobadas + DEFEAT/Continue/Duplicate coins con la brand TTF) | 1800x3800 RGB | `0af1d6a2e37e87376a3ea896ea4bbc0a39dcfe8988d591792894377cc69f7363` |
| `resultados_pvpresult_panel_mock.png` | mock Pillow (estado `left_wins`: backdrop + 12 piezas + logo GameTitle + WINNER en la placa + badge WINNER izq + labels con la brand TTF) | 3800x1800 RGB | `c050bac64b6eefc867d63c16438565172127f88ecbb32994769655d74339a04d` |

- Rasters @2x: Chrome 159.0.8154.112 headless (`--screenshot`,
  `--default-background-color=00000000`, `--force-device-scale-factor=1`, viewports 1500x572 y
  1620x654). Verificacion: RGBA8, tamano exacto, 4 esquinas alpha 0, bbox opaco >= 20%
  (victory cobertura 0.7846, bbox 0.9967x0.9895; defeat cobertura 0.7821, bbox 0.9951x0.9694).
- Aprobacion: `maintainer (auto-delegated)`, **2026-12-21** para `ui_victory_title_01` y
  `ui_defeat_title_01` (re-aprobadas sin barra; las demas piezas conservan 2026-12-19). Los
  `review_url` del contrato apuntan a
  `https://luisplata.github.io/MatchBall/v63/resultados_victory_title_preview_2x.png` y
  `.../resultados_defeat_title_preview_2x.png`.
- Contratos: `Docs/art/screens/victory.md` (preserve_docs 56->60, expected_fields 25->29, 15
  probes), `defeat.md` (52->56, 25->29, 15 probes) en P1a; `pvpresult.md` (123->135, 83->95,
  probes nuevos) y escenas en P2a. Baselines reales (12 PNG) y READMEs en P3;
  verificacion publicada en **v64-verify**.
- Regresiones: las otras 14 pantallas no cambian arte ni contrato; `ui_pvpresult_*` sin
  cambios; 0 CU Layer.
