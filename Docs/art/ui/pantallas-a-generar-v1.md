# Pantallas a generar como concepto — v1

**Proyecto**: MatchBallance · **Fecha**: 2026-12-10
**Referencia aprobada**: `Docs/art/ui/menu.svg` (fondo IA + botones IA recortados + placa de título)
**Costo estimado**: ~6 CU por pantalla · 12 pantallas ≈ 72 CU

El orden es el flujo real del jugador. Cada pantalla existe en el proyecto: la columna
**dónde vive** apunta a la escena o prefab que la implementa hoy.

---

## 1. Splash / arranque

- **Dónde vive**: `Assets/Scenes/Login.unity`
- **Qué debe mostrar**: logo del juego grande y centrado, fondo psicodélico, un único botón de login.
  Posible marca del publisher (DarkVoid) chica al pie.
- **Nota**: es la primera impresión; el logo hoy es un wordmark azul con orbes 3D, que **contradice**
  el estilo plano. El concepto debe proponer el wordmark en el lenguaje nuevo.

## 2. Login

- **Dónde vive**: `Assets/Scenes/Login.unity`
- **Qué debe mostrar**: misma familia visual que el splash, con estado de sesión: botón de login grande,
  aviso de términos, indicador de carga. Sin menús todavía.

## 3. Menú principal ✅ (ya aprobado)

- **Dónde vive**: `Assets/Scenes/MainMenu.unity`
- **Estado**: concepto aprobado (`menu.svg`). Sirve de plantilla para el resto.
- **Elementos**: título en placa, card central con las bolas, 4 botones (Play, Shop, BallPass, Settings).

## 4. Instrucciones / Tutorial

- **Dónde vive**: `Assets/Prefabs/UI/TutorialOverlay.prefab`
- **Qué debe mostrar**: overlay sobre el tablero: burbuja de texto, mano señalando, botón continuar,
  puntos de progreso (3 pasos), botón saltar.
- **Elementos reales del prefab**: `Dim` (velo), `Panel/Bubble`, `CalloutLeft/Hand`, `CalloutRight/Hand`,
  `Panel/Dots`, `SkipButton`, `Panel/CloseGroup/ContinueButton`, `RetryPanel`, `Panel/DangerStrip`.
- **Estado (2026-12-19)**: implementado con el Screen Kit **v1.3** (target `.prefab` +
  `capture.stage` + estados por path): contrato `Docs/art/screens/instrucciones.md` (12 piezas:
  11 SVG + backdrop composite reuse de BallPass 0 CU; 13 nodos + `sprite_fields` de
  `TutorialStepDots`), waves **v34** producción / **v35-verify** capturas; prefab restilizado sin
  cambios de C# runtime ni de `Game.unity`; 12 baselines y README en
  `Docs/art/verify/instrucciones/`. Alcance **A+**: se transporta el lenguaje visual de
  `v15/tutorial.jpg` (panel rectangular con borde) a la burbuja real 400x520 (no modal en
  Drop/Match/Balance), 4 dots done/active/normal, manos world-anchored, Skip hermano root y
  Retry/Danger restilados; el panel full-page del concepto es ilustrativo.

## 5. Matching (buscando rival)

- **Dónde vive**: `Assets/Scenes/Matching.unity`
- **Qué debe mostrar**: dos avatares enfrentados, indicador de búsqueda animado, tiempo de espera,
  botón cancelar.

## 6. Lobby / sala previa

- **Dónde vive**: `Assets/Scenes/Lobby.unity`
- **Qué debe mostrar**: los dos jugadores, selección de power-ups (`PowerUpsSelectorPanel`),
  botón listo, cuenta regresiva.

## 7. Power-ups (selección PvP)

- **Dónde vive**: `Assets/Prefabs/PowerUp/PowerUpsSelectorPanel.prefab` + `Assets/Scenes/PvPPowerUps.unity`
- **Qué debe mostrar**: grilla de power-ups con cantidad, selección activa, botón confirmar.
- **Elementos**: los 5 power balls del manifiesto (ice, joker, lead, ray, shell).

## 8. Partida (HUD + tablero)

- **Dónde vive**: `Assets/Scenes/Game.unity`
- **Qué debe mostrar**: marcador Player/AI, avatares, multiplicador, tablero con balanza y bolas,
  indicador de peligro, botón de power-up.
- **Elementos reales**: `PlayerPoints`, `Points`, `MultiplierBadge`, `Balance`, `BallsZone`,
  `TimeLineToStart`, `PowerUp`, `SlipScreen`.
- **Nota**: es la pantalla más compleja; conviene generarla **después** de las de menú.

## 9. Resultado — victoria

- **Dónde vive**: `Game.unity` → `WinPanel`, `WinImage`
- **Qué debe mostrar**: banner de victoria, ilustración central, monedas ganadas, botón continuar
  y botón secundario.
- **Referencia**: el concepto `03-results` de la primera tanda ya apuntaba a esto.

## 10. Resultado — derrota

- **Dónde vive**: `Game.unity` → `GameOverPanel`
- **Qué debe mostrar**: misma estructura que victoria, tono opuesto (sin dramatismo, frustración juguetona).

## 11. BallPass (pase de batalla)

- **Dónde vive**: `Assets/Scenes/BallPass.unity`
- **Qué debe mostrar**: track vertical de recompensas, nivel actual, progreso, tarjetas bloqueadas/desbloqueadas,
  botón de reclamo.
- **Nota**: el concepto anterior falló (dibujó un teléfono). Este hay que pedirlo con layout explícito.

## 12. Store

- **Dónde vive**: `Assets/Prefabs/Store/StoreElement.prefab`
- **Qué debe mostrar**: grilla de productos (monedas, power-ups, cosméticos), precios, estado de compra.

## 13. Configuración

- **Dónde vive**: `MainMenu.unity` → `Canvas/Configuration/Contenedor/SubContainer`
- **Qué debe mostrar**: panel con audio, idioma, nombre, privacidad, y los botones `Button_Audio`,
  `Button_Name`. Es un modal sobre el menú.

---

## Orden recomendado de generación

| Ola | Pantallas | Por qué |
|---|---|---|
| **1** | Splash, Login, Instrucciones | Definen la entrada y el tutorial; reusan el lenguaje del menú |
| **2** | Matching, Lobby, Power-ups | Flujo PvP previo a jugar |
| **3** | Partida, Victoria, Derrota | El núcleo; necesitan el tablero ya resuelto |
| **4** | BallPass, Store, Configuración | Pantallas de economía y ajustes |

## Reglas para todas

1. **Mismo fondo de familia**: blobs en los bordes, centro relativamente libre.
2. **Misma placa de título**: rect oscuro con texto blanco, para contraste.
3. **Mismos botones**: los 4 assets ya aprobados (naranja, teal, magenta, hueso), a 1/3 del ancho.
4. **Sin texto inventado en la imagen**: los labels se ponen en Unity; en el concepto van barras.
5. **Sin personaje**: el cliente lo retiró de esta etapa.

---

## Estado al 2026-12-15

**Aprobadas por el cliente**: Menú, Splash, Login, Matching, Lobby, Power-ups, Partida (solo los elementos de UI),
Victoria, Derrota.

**Reordenado**: la selección de **Power-ups va antes del Lobby** — así el lobby muestra los powerups ya elegidos.

**Rehecha**: Instrucciones pasa de burbuja de diálogo a **panel rectangular** (v15). **Aprobada e
implementada (2026-12-19)**: concepto aprobado por indicación del maintainer (auto-delegado) y
aplicado con alcance A+ sobre `TutorialOverlay.prefab` (Screen Kit v1.3; contrato
`Docs/art/screens/instrucciones.md`, waves v34/v35-verify, evidencia en
`Docs/art/verify/instrucciones/README.md`).

**Generadas y pendientes de aprobación**: Store, Configuración, BallPass (v15).

**Sin concepto todavía**: ninguna del flujo principal. Quedan las variantes de estado (popups, modales, errores).

**BallPass (v15) — nota 2026-12-18**: `Docs/art/evidence/concepts/v15/ballpass.jpg` quedó aprobado
como referencia de producción para el Screen Kit v1.1 (waves v22 producción / v23-verify; contrato
`Docs/art/screens/ballpass.md`). El alcance implementado es solo chrome (placa de título, tabs,
isla/anillo/track, dock y pill): la rejilla 3x3 de recompensas del concepto es ilustrativa y no se
hornea; la lista viva de filas de `ExampleToPass.prefab` se conserva.

---

## Regla nueva (2026-12-15): PvP en horizontal

**Toda pantalla del flujo PvP se compone en HORIZONTAL (landscape).** En vertical no queda claro
quién ganó. Aplica a: Matching, Lobby, selección de Power-ups y **Resultado PvP**.

Implicancias:
- Los conceptos aprobados de esas pantallas son **verticales**; falta la variante horizontal.
- El resultado PvP debe mostrar a los dos jugadores enfrentados y **marcar al ganador sin ambigüedad**.
- Al implementar en Unity, esas escenas necesitan layout landscape (el resto sigue portrait).
