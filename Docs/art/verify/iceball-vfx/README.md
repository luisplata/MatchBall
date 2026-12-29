# iceball-vfx — verificación: VFX de congelamiento nativo y escala uniforme

Change `iceball-vfx` · 2026-12-29 · Unity 6000.3.10f1 (URP) · repo `D:\Unity\MatchBall`.

Reemplaza el splash opaco "mujer de hielo" (`ball_state_frozen_01.png` -> `Assets/Sprites/iceBall.png`, guid `558ffd99…`) por un marco de escarcha a **aspecto nativo** (410x1024 RGBA) + una hoja de shimmer de 8 cuadros (820x1024, celdas 205x512) animada por `FreezePlayerMono` a 10 fps. Sin textura deformada, sin escalas no uniformes, sin cambio de timing (10 s) ni de UI.

## 0. Corrección del usuario aplicada (2026-12-29)

El design §1 pre-estiraba un diseno 410x1024 x2.5 dentro de una textura 1024² y `FreezePlayerMono` heredaba el `localScale (0.4, 1)` de la zona. El usuario lo rechazo ("nada de cosas escaladas"): se rehizo antes de commitear.

| Qué | Antes (design §1) | Ahora |
|---|---|---|
| Textura master | 1024x1024 pre-estirada x2.5 en x | **410x1024** RGBA, aspecto 0.40039, sin estirar (mismos bytes que `approved/`) |
| Bounds del sprite (PPU 100) | 10.24 x 10.24 | **4.10 x 10.24** (= rect de la zona 4.096 x 10.24, 0.1 % mas ancho) |
| Escala del root overlay | copiaba `zone.localScale (0.4, 1, 1)` | **uniforme** `|zone.lossyScale.y|` = 1.00 -> `localScale (1, 1, 1)`; nunca copia el 0.4 |
| Hijo Shimmer | ratio por eje `base/frame` | **uniforme** `base.bounds.y / frame.bounds.y` = 2.00 -> `localScale (2, 2, 1)` (celda 2.05x5.12 -> 4.10x10.24) |
| Pulso | sobre escala (0.4,1) | uniforme ±2 % sobre (1,1): 1.0000 -> 1.0199 |
| Rotacion / posicion | copiadas de la zona | igual (PvP 180° se hereda) |

El arte no cambio: se re-compuso con el mismo raw de Layer (`m1_pick.png` / `s4_pick.png`, 0 CU nuevos) a 410x1024 nativo. Hoja de shimmer sin cambios (sus celdas 205x512 ya eran exactamente la mitad del master).

## 1. Archivos de evidencia

| Archivo | Qué es |
|---|---|
| `p1-freeze.png` | V2: render real 900x1900 de `Game.unity` (camara Main, tablero P1) con el overlay armado en modo edicion (prefab: freezeSprite + hoja) — 410x1024 cuantizado a 256 colores para el presupuesto de 2.5 MB |
| `p2-freeze-flipped.png` | V3 (Play, escena en memoria): congelamiento sobre tablero padre rotado 180° — overlay en `pos (0.50, -2.10) rot z=180`, scale uniforme |
| `harness-shimmer-a.png` / `harness-shimmer-b.png` | V3: dos muestras a ~0.75 s y ~0.85 s con cuadros de shimmer distintos (`freeze_shimmer_03` / `freeze_shimmer_04`) sobre el mismo rect |
| `v3-lifecycle.txt` | log completo del harness Play (cada muestra: t, alfa, escala, sprite, `shSprite`, escala hija, orden, bounds mundo, GC) |

## 2. V1 — cableado (modo edicion, `Game.unity` / prefab)

- Prefab `Assets/Prefabs/Ballzone/FreezerMono.prefab` (`SerializedObject` sobre `FreezePlayerMono`): `freezeSprite = iceBall` (guid `558ffd99…`, 410x1024, bounds 4.10x10.24, FullRect), `shimmerFrames` = 8 (`freeze_shimmer_00..07` de la hoja guid `7094d8e8…`, bounds 2.05x5.12), `shimmerFps = 10`.
- `Assets/Sprites/VFX/freeze/freeze_shimmer_sheet.png`: 8 sprites 205x512, rects fila 0 y=512 / fila 1 y=0, PPU 100, Multiple, FullRect, sin mipmaps, alphaIsTransparency, sRGB, max 2048.
- `Assets/Sprites/iceBall.png`: 410x1024 RGBA, guid `558ffd990351d9b4896d1582e751ee57` (sin cambio), `.meta`: solo `spriteMeshType 1 -> 0`.
- 2 instancias en `Assets/Scenes/Game.unity` (hijas de `Player (1)` y `Player (2)`): `zone` = `FreezeZone` (`lossyScale (0.40, 1.00, 1.00)`), `freezeSprite = iceBall`, `shimmerFrames = 8`, `shimmerFps = 10` — heredados del prefab. `git diff -- Assets/Scenes/Game.unity` vacio.

## 3. V2 — tablero real (modo edicion, sin guardar escena)

Render de la camara Main de `Game.unity` a RT 900x1900 (overlay temporal armado con los datos del prefab, luego destruido; `BallPass.unity` reabierta):

| Measure | Valor |
|---|---|
| Caja del overlay en el render | 389 x 973 px -> aspecto **0.3998** (objetivo 0.4000) |
| Bounds mundo (base y shimmer) | **4.10 x 10.24**, centrado en la zona (`(-2.33, -2.24)`), escala root uniforme 1.00 |
| Shimmer local / mundo | `localScale (2.00, 2.00, 1.00)` -> mundo 4.10 x 10.24 (identico al master) |
| Centro (70 % central del overlay) vs. render sin overlay | diff medio **4.9 / 255** (1.9 %), max 92; el tablero se lee a traves del centro |
| Shimmer cuadro 2 vs. cuadro 5 en el rect del overlay | 4870 px cambian > 20 (max 157) — parpadeo visible en bordes/esquinas |
| Textura: centro 15..85 % | alfa max **0.200**, mean **0.0211**; borde mean **0.5768**, cobertura **61.2 %**; 4 esquinas 0.806/0.776/0.842/0.920 |

P2 en `Game.unity`: en el estado guardado de la escena el tablero de `Player (2)` no esta desplegado sobre la camara Main (la camara mira al P1); el render con camara temporal sobre `Player (2)` muestra el overlay en su rect pero sin tablero detras. El caso P2 rotado 180° se verifica en V3 (harness) — **gap honesto**, no hay captura de "tablero real P2" en modo edicion.

## 4. V3 — harness Play (escena en memoria, `timeScale = 0`, `Time.unscaled*`)

Escena descartable (camara ortografica 900x1900, fondo, 12 bolas falsas en el rect A + 6 en el rect B, tablero B bajo padre rotado 180°, FreezerA/B con los 8 cuadros del prefab, FreezerC con `shimmerFrames` vacio) — script temporal `Assets/Editor/IceballVfxHarness.cs` eliminado al terminar; consola limpa. Todas las cifras salen de `v3-lifecycle.txt`.

| Escenario | Resultado |
|---|---|
| S1 congelar A (tablero normal) | 1 `FreezeZone` root; `pos (-2.33,-2.24)`, `rot 0`, `scale 1.0000/1.0000`; base order 100, shimmer order 101; `baseWorld 4.10x10.24`, `shWorld 4.10x10.24`, `shLocal 2.000x2.000`; alfa 0.225@0.024 s -> 0.773@0.105 s -> 0.999@0.193 s -> 1.000@0.206 s (fade-in 0.2 s OutQuad); shimmer alfa = 0.9 x base (0.900) |
| Shimmer 10 fps | 8 nombres distintos en 1.25 s (`freeze_shimmer_00..07`), ciclo ~0.1 s, wrap 07->00; muestras 0.75/0.85/1.00/1.25 s = 07/00/02/04 |
| Pulso | escala 1.0000 -> 1.0199 (+1.99 %) -> 1.0134, 12 valores distintos; x == y en todas (uniforme); `baseWorld` y `shWorld` crecen juntos (4.18x10.44 en el pico) |
| S3 des-congelar | fade-out: 0.646@0.149 s; root destruido; a los 0.54 s `zones=0`; captura post-limpia |
| S4 fallback (`shimmerFrames` vacio) | 1 root, sin hija Shimmer, alfa 1.0, pulso uniforme (1.0069/1.0069, 4.13x10.31), unfreeze limpio; sin warnings |
| S5 doble `Unfreeze` | sin excepcion, `zones=0` |
| S6 re-freeze | congelado -> `Freeze()` de nuevo: 1 zona, alfa reinicia 0.180, escala 1.0000; a mitad de fade-out -> `Freeze()`: 1 zona, alfa 0.185; a 1.06 s alfa 1.000; limpio a 1.51 s |
| S2 tablero 180° | overlay `pos (0.50, -2.10)`, `rot z=180.0`, escala uniforme 1.0066 -> 1.0169; `baseWorld == shWorld`; frames 03 -> 06; limpio |
| S7 teardown | `DestroyImmediate(FreezerMono)` congelado -> `zones=0` en el acto; `DOTween.TotalPlayingTweens()=0` |
| Consola | 0 errores, 0 warnings de DOTween/FreezePlayerMono en todo el Play |
| GC alloc (ProfilerRecorder "GC Allocated In Frame", 1 s c/u) | idle (sin overlay) avg 24 956 B/frame · pulso-only avg 27 456 B/frame · shimmer master+frames avg **22 758 B/frame** (pico 38 136) -> el Update del shimmer no agrega allocs medibles (el promedio es overhead del Editor en Play, igual que en idle). El codigo de `Update` no asigna (`new Color` es struct, sin LINQ, sin closures por frame) |
| Editor al terminar | `BallPass.unity` abierta, `isPlaying=false`, `isDirty=false`, harness borrado, 0 `error CS` |

## 5. V4 — no ejecutado (declarado)

No se corrio el flujo real Login -> MainMenu -> PvP local -> power-up ice-ball: el congelamiento real (`FreezeBall` 10 s -> `Player.FreezeGame`) no se toco y queda cubierto por V1 (cableado real de las 2 instancias) + V2 (render real del tablero) + V3 (ciclo de vida con los mismos datos serializados del prefab). Para una corrida manual: abrir `Game.unity`, entrar en Play, disparar el power-up de hielo sobre el rival y observar el marco + parpadeo durante 10 s.

## 6. Gates

| Gate | Resultado |
|---|---|
| `tools/art/iceball_vfx.py check approved/master approved/sheet` | **PASS** (metricas arriba) |
| `tools/art/iceball_vfx.py selftest` | **5/5 PASS** (bueno pasa; centro opaco, hoja estatica y tamano erroneo fallan con motivo nombrado) |
| `tools/art/check_placeholder_wiring.py --plan` | **PASS** 0 hallazgos (37 filas, 119 guid congelados, 284 YAML) |
| `tools/art/audit_art_manifest.py` | **FAIL 5 violaciones en 3 reglas**: 3 `FORMAT-JPG` + 1 `MODE-TARGET` (preexistentes) + **1 `PX-ENTREGA` nueva: `ball_state_frozen_01.png header 410x1024 != px_entrega 1024x1024`** (consecuencia directa de la correccion del usuario: aspecto nativo 410x1024 vs. `px_entrega 1024x1024` de la pieza vieja en el manifiesto congelado, que no se edita). `REPLACE-SHA ball_state_frozen_01.png: DELIVERED, sha ca6af11a8f18`; 19/86 reemplazadas; sin `DELIVERY-ROW`/`DELIVERY-SHA`. |
| `tools/art/selftest_screen_kit.py` | **47/47 PASS** |
| `tools/art/check_screen.py --screen <s>` x17 (estatico) | **17/17 PASS** 0 hallazgos (ballpass, ballpassreward, configuracion, defeat, gameoptions, instrucciones, lobby, login, mainmenu, matching, matchintro, partida, powerups, pvpresult, splash, store, victory) |
| `tools/art/check_capture_diff.py --verify-manifest` | **PASS** 0 hallazgos (excepcion `ball_state_frozen_01.png` en `CAPTURE_EXCEPTIONS`: sprite de mundo sin canvas, la captura la cubre este README) |
| `tools/art/selftest_art_gates.py` | **FAIL 25 casos / 6 hallazgos** = 4 preexistentes del caso `capture-declared` (`cableadas sin captura`, `CAPTURA-STALE` de `ball_state_frozen_01.png` por el mapa de placeholders, `ui_tutorial_dim_01.png`, excepcion envejecida) + **2 nuevos, ambos del unico `PX-ENTREGA`**: `el baseline de S1 es 4 violaciones (3 FORMAT-JPG + 1 MODE-TARGET), hay 5` y `PX-ENTREGA deberia estar en 0: 1` (el caso mide el arbol real contra el manifiesto congelado, que pide 1024x1024 para la pieza vieja). Sin la correccion de aspecto (textura 1024²) volvia a 25/4 |
| `tools/art/check_placeholders.py` | FAIL 2 hallazgos **preexistentes** (`game_board_zone_veil_01.png` RGB vs RGBA) |
| `check_placeholder_wiring.py --diff` | NO se usa como gate (allowlist APW-6; este change toca `.cs` y un asset fuera del mapa) |
| Sin tocar | `Game.unity`, `Assets/UI`, `provenance-v1.csv`, `manifest-refresh-visual-v1.md`, `artes-requeridas-v1.csv`, `placeholders-v1.*`, `BOLAS ESPECIALES.png`, `FreezeBall`, `Player`, `HumanP2Player`, `MachinePlayer`, `PowerUpAIceBall` |

## 7. Desvios y riesgos declarados

1. **Audit PX-ENTREGA (nueva, esperada) y su efecto en `selftest_art_gates` (6 en vez de 4)**: `px_entrega 1024x1024` viene del manifiesto congelado para la pieza vieja; el usuario pidio 410x1024/512x1280 nativo con "sprite bounds = rect real de la zona". Consecuencia: `audit_art_manifest.py` suma 1 violacion `PX-ENTREGA` (`header 410x1024 != px_entrega 1024x1024`) y `selftest_art_gates.py` pasa de 25/4 a 25/6 (2 casos nuevos que miden ese mismo PX-ENTREGA contra el arbol real). Opciones: (a) aceptar y actualizar el manifiesto cuando se descongele (recomendado; es el precio directo de "nada de cosas escaladas"), (b) si el audit tiene que quedar en 4, la unica alternativa sin squash es un lienzo 1024² con bandas transparentes a los costados (contenido 410x1024 centrado, escala uniforme 1, shimmer x2 uniforme): cumple `px_entrega` pero el sprite mide 10.24x10.24 mundo y el rect visible no coincide con los bounds del sprite -> contradice la instruccion del usuario; no se hizo.
2. **Metrica anti-estatica de la hoja**: el design pedia `|dalfa|` medio >= 0.01 sobre toda la celda; una capa de destellos dispersos cubre ~10 % de la celda. Se mide sobre el soporte activo (>= 0.03, >= 5/8 pares) + ningun par identico. S4: 7/8 pares activos (0.0292..0.0998), global 0.0038..0.0120.
3. **Gutters**: la hoja S4 vino con marco blanco de rejilla; `compose-shimmer` lo pela (`trim_gutters`).
4. **Aspecto del preset**: `image.sprite_sheet` no tiene 2:1; se uso `PORTRAIT_3_4_2K` (hoja 4x2 de celdas 2:5 = aspecto 0.8).
5. **CU**: 8.384 de 20 (S1 y S2 fueron llamadas mal formadas, 1.8 CU, descartadas; no son re-prompts de arte).
6. **Hojas**: la aprobada es `seedream-5.5` (parpadeo registrado, sin "hervir"); la de `flux-2-klein-4b` (S3) quedo como alternativa en `Docs/art/evidence/concepts/v70-iceball-vfx/s3_alt.png`.
7. **P2 modo edicion**: sin captura de tablero real P2 (ver §3); cubierto por harness V3.
