# Guía de estilo de audio — v1

**Proyecto**: MatchBallance (DarkVoid) · Unity 6000.3.10f1 · móvil casual, PvP por rondas
**Fecha**: 2026-12-08 · **Estado**: derivada del estilo visual medido, lista para enviar a producción
**Alcance**: música y SFX del juego. No incluye voz de personajes ni localización.

---

## 0. Cómo se usa este documento

- Si vas a **contratar** a un compositor o a un estudio: mandale las secciones 1 a 6 y el brief de la 9.
- Si vas a **generar** con IA (Layer: `lyria-3-pro` para música, `eleven-labs-sound-effects` para SFX):
  usá la sección 9 como prompt base y el catálogo de la 5 y 6 como lista de pedidos.
- Si vas a **implementar** en Unity: leé la 7 y la 8 antes de tocar nada.

**La regla que ordena todo**: el audio no se elige por gusto, se deriva del arte. Cada decisión de abajo
tiene al lado la medición visual que la justifica.

---

## 1. De dónde sale el estilo (el arte, medido)

El estilo visual ya está fijado y medido sobre 16 imágenes de referencia:

| Dato visual | Valor medido | Qué significa |
|---|---|---|
| Paleta | ink `#1A0E10`, ciruela `#46324F`, naranja `#F17B10`, magenta `#EC0E4D`, teal `#09A9B0`, hueso `#C6BBBE` | 6 colores, sin excepciones |
| Dominancia de tono | 49.3 % entre 330° y 30° (rosa-naranja) | Cálido y agresivo manda; el frío es acento |
| Saturación media | 0.511 | Alta: todo suena "al frente", nada apagado |
| Trazo de tinta | 4-6 px absolutos | Contornos duros: ataques definidos, sin difuminar |
| Planitud (`flat`) | 0.777 | Poco degradé: mezcla seca, capas separadas, poca reverberación |
| Densidad de borde | 0.062 | Detalle medio: no es minimalista ni barroco |
| Textura | stipple y parches pintados | Grano y suciedad controlada: saturación de cinta, no limpieza digital |

---

## 2. Traducción: del píxel al sonido

| Rasgo visual | Equivalente sonoro | Cómo se nota |
|---|---|---|
| Magenta/naranja dominante | Cuerpo medio cálido, sintetizadores con saturación | El groove vive en medios; no es un mix brillante ni sub-bajista |
| Teal como acento | Campanas, vidrio, plucks cristalinos | Aparecen en acentos y cambios, nunca como base |
| Ciruela de fondo | Colchón grave-medio oscuro y estable | Da profundidad sin competir con el juego |
| Tinta de 4-6 px | Ataques cortos y definidos; poca cola | Transientes marcados, sin reverb larga |
| Planitud 0.777 | Mezcla seca y cercana | Reverb corta (≤0.8 s), delay rítmico puntual |
| Stipple / parches | Saturación de cinta, wow & flutter leve | "Sucio" analógico, no limpio ni estéril |
| Remolinos orgánicos | Arpegios curvos, pitch bends, filtros que se abren | Movimiento continuo, no acordes estáticos |

**En una frase**: synth-pop psicodélico de los 70-80 pasado por cinta, seco, saturado y juguetón — no orquestal, no lo-fi, no EDM de festival.

---

## 3. Instrumentación

**Sí**
- Sintetizadores analógicos o emulaciones (saw, square, PWM) con filtro resonante.
- Bajo eléctrico sintetizado o sub redondo con algo de drive.
- Batería seca y pegada: caja con cuerpo, bombo corto, hi-hats cerrados.
- Mallets, campanas, glass pads para los acentos teal.
- Percusión orgánica (congas, shakers) para el pulso "juguetón".
- Tape saturation y un toque de phaser/flanger como firma.

**No**
- Orquestal (cuerdas sostenidas, brass épico): rompe la planitud.
- Lo-fi hip-hop: el estilo es saturado, no apagado.
- EDM de build-up y drop: el juego no tiene "drop", tiene rondas cortas.
- Reverb de catedral, pads etéreos largos: contradicen `flat`.
- Instrumentos acústicos solistas muy limpios (piano de cola): demasiado "premium".

---

## 4. Reglas de mezcla

| Parámetro | Valor | Por qué |
|---|---|---|
| Loudness de música | **-16 LUFS** integrado | Casual móvil: presente sin fatigar |
| Loudness de SFX | **-14 LUFS** por evento | El SFX debe cortar por encima de la música |
| True peak | **-1 dBTP** | Margen para el limitador del dispositivo |
| Reverb | ≤ 0.8 s, pre-delay corto | Planitud visual = mezcla seca |
| Rango dinámico | Bajo, comprimido | Se escucha en parlante de teléfono |
| Frecuencias | High-pass a 80 Hz en todo menos bombo/bajo | Evita barro en móvil |
| Estéreo | Música estéreo; **SFX mono** | Los SFX son 2D y deben sumar parejo |

**Prioridad auditiva en gameplay**: SFX de acción > música > ambiente. La música nunca tapa el sonido de una bola entrando o cayendo.

---

## 5. Catálogo de música (6 pistas)

| ID | Uso | Duración | Loop | Carácter |
|---|---|---|---|---|
| `music_menu` | Menú principal | 60-90 s | Sí, exacto | Groove medio, curioso, invita a tocar; menos percusión que gameplay |
| `music_game` | Partida | 45-60 s | Sí, exacto | Pulso constante, tensión creciente; sin melodía dominante que canse en rondas repetidas |
| `music_win` | Resultado victoria | 6-8 s | No | Fanfarria corta, brillante, resolución ascendente |
| `music_lose` | Resultado derrota | 6-8 s | No | Descenso, no triste: frustración juguetona |
| `music_pass` | BallPass / Store | 60-90 s | Sí | Más relajado y "vitrina"; sensación de recompensa |
| `music_matching` | Sala de espera / matching | 30-45 s | Sí | Loop hipnótico, poca información, tolera repetición |

**Regla de loop**: la pista debe empezar y terminar en el mismo punto musical (mismo compás, misma armonía), sin fade. Un loop con fade se nota a la tercera vuelta.

---

## 6. Catálogo de SFX (por evento)

**Prioridad 1 — sin esto el juego no se entiende**

| ID | Evento | Duración | Notas |
|---|---|---|---|
| `sfx_ball_drop` | Bola cae en el tablero | 120-200 ms | Impacto con cuerpo, no "click" |
| `sfx_ball_bounce` | Bola rebota | 80-150 ms | Variar tono por altura; 3 variantes |
| `sfx_balance_tilt` | Balanza se inclina | 300-500 ms | Crujido/rozamiento, informa el estado |
| `sfx_balance_critical` | Balanza al límite | 400-700 ms | Alarma contenida, se repite sin fatigar |
| `sfx_round_win` | Punto del jugador | 300-500 ms | Refuerzo positivo corto |
| `sfx_round_lose` | Punto del rival | 300-500 ms | Distinto en timbre, no solo más grave |

**Prioridad 2 — interfaz**

| ID | Evento | Duración |
|---|---|---|
| `sfx_ui_tap` | Toque en botón | 60-100 ms |
| `sfx_ui_back` | Volver | 60-100 ms |
| `sfx_ui_error` | Acción inválida | 150-250 ms |
| `sfx_panel_open` | Abre panel / modal | 150-250 ms |
| `sfx_panel_close` | Cierra panel | 150-250 ms |
| `sfx_tab_switch` | Cambia de tab | 80-120 ms |

**Prioridad 3 — progresión y economía**

| ID | Evento | Duración |
|---|---|---|
| `sfx_coin_gain` | Gana monedas | 200-400 ms |
| `sfx_reward_claim` | Reclama recompensa | 500-800 ms |
| `sfx_pass_levelup` | Sube nivel de pase | 800-1200 ms |
| `sfx_store_buy` | Compra confirmada | 400-700 ms |
| `sfx_powerup_select` | Elige power-up | 150-250 ms |
| `sfx_powerup_use` | Usa power-up | 300-500 ms |

**Prioridad 4 — ambiente y estados**

| ID | Evento | Duración |
|---|---|---|
| `sfx_match_start` | Arranca la partida | 1-2 s |
| `sfx_match_end` | Termina la partida | 1-2 s |
| `sfx_ball_freeze` | Bola congelada | 300-500 ms |
| `sfx_ball_joker` | Bola comodín | 300-500 ms |
| `sfx_tutorial_step` | Avanza el tutorial | 150-250 ms |

Total: **6 pistas + ~22 SFX**. Si el presupuesto aprieta, la prioridad 1 y 2 son no negociables.

---

## 7. Convención de nombres (la exige el código)

El `MusicController` busca clips **por nombre exacto** (`SearchClip(name)`), así que el nombre del archivo es la API:

```
music_menu          music_game          music_win
music_lose          music_pass          music_matching

sfx_ball_drop       sfx_ball_bounce_01  sfx_ball_bounce_02  sfx_ball_bounce_03
sfx_balance_tilt    sfx_balance_critical
sfx_ui_tap          sfx_ui_back         sfx_ui_error
sfx_panel_open      sfx_panel_close     sfx_tab_switch
sfx_coin_gain       sfx_reward_claim    sfx_pass_levelup
sfx_store_buy       sfx_powerup_select  sfx_powerup_use
sfx_match_start     sfx_match_end
sfx_ball_freeze     sfx_ball_joker      sfx_tutorial_step
```

Sin prefijo, sin mayúsculas, sin espacios. Un nombre mal escrito lanza `Exception("Clip not found")` en runtime.

---

## 8. Restricciones técnicas (Unity)

**Formato de entrega**
- Master: **WAV 48 kHz / 16 bit**, sin normalizar a 0 dB (respetar -1 dBTP).
- Import en Unity: **Vorbis (OGG)**, calidad 70 para música, PCM para SFX cortos.
- Música: `Load Type = Streaming` si supera 2 MB; `Compression Format = Vorbis`.
- SFX: `Load Type = Decompress On Load`, **mono** obligatorio.

**Loops**
- `Loop Time` activado en el import de música.
- Loop sample-accurate: los samples de inicio y fin deben empalmar sin clic.
- No usar fade-in/out dentro del archivo de loop.

**Lo que el código actual NO soporta (y hay que decidir)**
1. **No hay AudioMixer**: música y SFX comparten el mismo `AudioSource`. Bajar la música baja los efectos.
2. **Un solo AudioSource**: un SFX corta el otro (`PlayOneShot` se suma, pero comparten volumen).
3. **No hay crossfade** entre pistas: `PlayMusic` corta y arranca.
4. **No hay control de volumen de usuario** persistido.

Para que la guía se pueda cumplir hace falta un cambio chico: `AudioMixer` con grupos `Master / Music / SFX`, dos `AudioSource` separados, y un `SetVolume` persistido en `PlayerPrefs`. Sin eso, la mezcla de la sección 4 es teórica.

---

## 9. Brief para enviar (copiar y pegar)

```
BRIEF DE AUDIO — MatchBallance

Género: puzzle/competitivo casual para móvil. Rondas cortas, PvP 1v1,
mucho feedback de estado (la balanza se inclina, las bolas caen).

Estilo sonoro: synth-pop psicodélico de los 70-80 pasado por cinta.
Seco, saturado, juguetón. Sintetizadores analógicos con filtro resonante,
bajo redondo con drive, batería seca y pegada, mallets y campanas para acentos.
Mezcla cercana, reverb corta (máximo 0.8 s). Tape saturation como firma.

Referencia de color (para guiar la paleta emocional):
cálido y agresivo dominante (magenta/naranja), acentos fríos y cristalinos (teal),
base oscura y estable (ciruela).

Evitar: orquestal, lo-fi hip-hop, EDM con build-up y drop, pads etéreos largos,
piano de cola limpio.

Especificaciones:
- Música: -16 LUFS integrado, true peak -1 dBTP, loop sample-accurate,
  60-90 s por pista, sin fade dentro del archivo.
- SFX: -14 LUFS, mono, 60 ms a 1.2 s según evento.
- Entrega: WAV 48 kHz 16 bit. Nombres exactos según la lista adjunta.

Pedido:
6 pistas (menú, partida, victoria, derrota, pase/tienda, matching)
22 SFX según la lista de prioridades adjunta.
Se aceptan entregas parciales por prioridad.
```

---

## 10. Costo y ruta de producción

| Ruta | Costo | Cuándo conviene |
|---|---|---|
| **Generar con Layer** (`lyria-3-pro`, 2.4 CU por pista) | ~15 CU para las 6 | Prototipo rápido; sirve para probar el estilo antes de contratar |
| **SFX con Layer** (`eleven-labs-sound-effects`, 0.3 CU/segundo) | ~30-36 CU para 22 SFX | Ídem; útil para tener el juego sonando ya |
| **Compositor humano** | a cotizar | Producción final: loops exactos, mezcla real, coherencia entre pistas |

**Ruta recomendada**: generar 2 pistas de prueba con Layer (menú y partida, ~5 CU), escucharlas
en el juego, y con eso decidir si se contrata o se produce todo con IA. El estilo se juzga
**dentro del juego**, no en un reproductor.

---

## 11. Cómo se valida que el audio es coherente

No hay gate automático, pero hay tres pruebas concretas:

1. **Prueba de pantalla**: poner la música del menú y mirar el menú. Si el audio sugiere otro juego
   (más serio, más limpio, más triste), no es coherencia.
2. **Prueba de fatiga**: escuchar `music_game` en loop 10 minutos. Si cansa antes, no sirve para rondas.
3. **Prueba de mezcla**: jugar una partida con música al 100 %. Si no se distingue una bola cayendo,
   la mezcla está mal aunque la pista sea buena.
