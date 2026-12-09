# Brief v1 — audio (pilotos S2a)

**Proyecto**: MatchBallance (DarkVoid) · **Fecha de generación**: 2026-12-08 (UTC 2026-12-09 00:44)
**Alcance de este brief**: los 3 assets piloto del gate G1 — `music_menu`, `music_game`, `sfx_ball_drop`.
**Fuente de estilo**: `Docs/audio/guia-estilo-audio-v1.md` (§2, §3, §5, §6, §9, §10).

## Modelos y sesión

| Dato | Valor |
|---|---|
| Workspace Layer | `f961d473-cc56-4193-aad7-e2a65c0d24f4` |
| Sesión Layer | `6fe75248-2f36-4c47-aa0a-7153a73b0d3a` |
| Música | `audio.music` sobre `lyria-3-pro` (2.4 CU por generación) |
| SFX | `audio.sfx` sobre `eleven-labs-sound-effects-v3` (0.3 CU/segundo) |
| Coste total | 4.944 CU (2.4 + 2.4 + 0.144) |

## Brief de la guía (§9) — copiado tal cual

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

## Prompts efectivamente usados

### `music_menu`

- **Modelo**: `lyria-3-pro`
- **Duración pedida**: 75 s (en el prompt)
- **Duración entregada**: 69.96 s
- **Loop**: sí
- **Formato entregado**: mp3 44.1 kHz estéreo
- **CU**: 2.4
- **Parámetros**: prompt_language="en" · instrumental: sólo por prompt ("Instrumental only, no vocals") · loop: sólo por prompt ("no build, no ending, same harmony at the start and at the end")
- **sha256 del prompt**: `50b4f70e341026b4805e8b976c060b31abc7f993c3dbb0c4e6347a807329e12d`

```text
Main-menu theme for a mobile puzzle-versus game: 1970s-80s psychedelic synth-pop recorded to tape. Curious, inviting and playful; a medium groove that makes you want to touch the screen. Analog synths with a resonant filter, round bass with drive, dry punchy drums kept sparse (short kick, rimshot, closed hats), congas and shaker for a playful pulse, mallet and bell accents only as punctuation. No dominant lead melody: the interest lives in the groove and in the filter movement. 108 BPM, A minor with a bright major lift in the turnaround. Tape saturation and a touch of phaser as the signature; dry close mix, short reverb under 0.8 s. Instrumental only, no vocals. Not orchestral, not lo-fi hip-hop, not EDM with build-ups and drops, no long ethereal pads, no clean grand piano. Steady arrangement with no build and no ending, made to repeat: same harmony at the start and at the end. [0:00-0:12] Intro: filtered analog arpeggio and round bass alone, congas entering. [0:12-0:40] Main groove: full dry beat, bass drive, mallet accents answering. [0:40-1:15] Variation: filter opens on the arpeggio, bell accents, groove unchanged, closing back to the intro harmony. 75 seconds long.
```

### `music_game`

- **Modelo**: `lyria-3-pro`
- **Duración pedida**: 50 s (en el prompt)
- **Duración entregada**: 59.59 s
- **Loop**: sí
- **Formato entregado**: mp3 44.1 kHz estéreo
- **CU**: 2.4
- **Parámetros**: prompt_language="en" · instrumental: sólo por prompt · loop: sólo por prompt ("built to loop: the last bar returns to the first")
- **sha256 del prompt**: `0b48e51e03aea72803ec46bc03eb4e2f2217206ff671eae955a4ba23035053b0`

```text
Gameplay loop for a mobile puzzle-versus game: 1970s-80s psychedelic synth-pop recorded to tape. Constant forward pulse, rising tension, playful but focused; it never resolves, so it can repeat over short rounds without tiring. Analog synths with a resonant filter, round bass with drive, dry punchy drums (short kick, snappy snare, closed hats), organic percussion for a busy tick. No dominant lead melody at all, no hook that repeats. 120 BPM, D minor pedal. Tape saturation and a light flanger. Dry close mix, short reverb under 0.8 s. Instrumental only, no vocals. Not orchestral, not lo-fi hip-hop, not EDM with build-ups and drops, no long ethereal pads, no clean grand piano. Steady repetitive arrangement with no build and no ending, built to loop: the last bar returns to the first. [0:00-0:10] Pulse establishes: bass ostinato, closed hats, dry kick. [0:10-0:30] Groove thickens with filter movement, tension rising. [0:30-0:50] Highest tension: brighter filter, shaker sixteenths, still no melody, settling back to the opening figure. 50 seconds long.
```

### `sfx_ball_drop`

- **Modelo**: `eleven-labs-sound-effects-v3`
- **Duración pedida**: 0.50 s (mínimo del modelo; objetivo del catálogo 0.15 s)
- **Duración entregada**: 0.48 s (0.549 s leídos por el importer)
- **Loop**: no
- **Formato entregado**: mp3 44.1 kHz mono (forceToMono)
- **CU**: 0.144
- **Parámetros**: duration_seconds=0.5 · loop=false · output_format="mp3" (único que ofrece el modelo) · prompt_language="en"
- **sha256 del prompt**: `4442e0ce7d4bda862aac400b6498648ffd382b8152e0ab769f4b9437f9c49e81`

```text
Game sound effect: a ball landing on a wooden game board. One-shot impact with body, a solid low thump with a short wooden knock and a soft felt contact, not a digital click. Hard attack, decayed to silence within 200 ms. Close-mic'd, dry, isolated, no room reverb, no ambience, no music. Professionally recorded foley, warm and tape saturated.
```

## Notas de producción

- **Sin `composition_plan`**: la herramienta `audio.music` no expone ese campo en `lyria-3-pro` (su `input_schema` sólo tiene `prompt`, `guidance_file_reference_image` y `prompt_language`). La estructura se pidió dentro del prompt, con timeline por tramos, que es lo que el modelo sigue según su propia guía.
- **Duración en música**: Lyria 3 Pro no tiene campo de duración; la longitud va en el prompt como palabras y como timeline. Por eso `75 seconds long` / `50 seconds long` están dentro del texto.
- **Loop en música**: Lyria no ofrece control de loop. Se pidió arreglo estable, sin build y sin final, con la misma armonía al principio y al final; el empalme se juzga a oído en G1 y el loop real lo aplica `AudioCatalog.IsLooping` en runtime.
- **Instrumental**: el modelo no tiene flag `instrumental`; se pidió con la frase `Instrumental only, no vocals`.

## Medición y ajuste de nivel

Medido con `ffmpeg -filter_complex ebur128=peak=true`. La columna "en juego" aplica la cadena de bus real: `Music -4.0 dB + Master +1.0 dB = -3.0 dB`.

| ID | Objetivo (G§4) | Archivo | En juego (con bus) | Pico en juego | Veredicto |
|---|---|---|---|---|---|
| `music_menu` | -16 LUFS / -1 dBTP | -12.9 LUFS / +0.2 dBTP | **-15.9 LUFS** | **-2.8 dBFS** | cumple (0.1 LU de diferencia) |
| `music_game` | -16 LUFS / -1 dBTP | -13.5 LUFS / +0.1 dBTP | **-16.5 LUFS** | **-2.9 dBFS** | cumple (-0.5 LU, dentro de ±0.6) |
| `sfx_ball_drop` | -14 LUFS / -1 dBTP | -32.1 LUFS (no representativo en 200 ms) / -6.8 dBFS | sin cambio | -6.8 dBFS | pico con margen |

**Ajuste aplicado**: ganancia del bus `Music` de +0.71 dB a **-4.0 dB** (el asset tenía el valor lineal 10^(-3/20) = 0.7079 escrito en un campo que Unity interpreta en dB; de ahí salían +0.71 dB en vez de -3 dB). El bus `Master` quedó en +1.0 dB y `SFX` en +1.0 dB: **mismo defecto, no tocados en este slice** (fuera de alcance) — ver desvío 8.

Lyria entrega todas las pistas al mismo nivel, con picos a escala completa; el nivel se pone en el bus, nunca re-encodeando el archivo.

## SFX `sfx_ball_drop` — recorte

- Original: 480 ms, con **70 ms de silencio al inicio** (ataque en 85.4 ms).
- Recorte: `atrim=0.068:0.268` + `afade` 12 ms → **200.0 ms de audio** (ffprobe), ataque a 17.4 ms = 8.7 % del clip.
- **Entregado como WAV** (`sfx_ball_drop.wav`, PCM 16-bit mono, 48 kHz en disco), decodificado con ffmpeg desde el mp3 del proveedor: ffmpeg sí respeta el gapless y recorta el padding.
- En el motor: **0.200 s / 8820 muestras / 1 canal**, primer sample con energía a **0.02 ms** y pico a **17.4 ms (8.7 %)**. El padding de ~52 ms del decodificador mp3 desapareció.
- Unity decodifica a 44.1 kHz porque es la tasa del proyecto; el archivo en disco es 48 kHz.

**Regla para S2b**: todo SFX generado por `audio.sfx` se entrega como **WAV decodificado localmente**, nunca mp3. La música puede quedar en mp3/vorbis (Streaming, el padding es irrelevante).

## Preparación de loop (S2a)

Las pistas v1 commiteadas traen el fade-in y el fade-out que agrega Lyria. Las versiones aprobadas son esas mismas pistas **recortadas antes del fade**, así que **no se commitean**: se derivan de la v1 con el comando de abajo, que es la receta auditable.

### v1 — como las entrega el modelo

| pista | cabeza | cola | cuerpo | costura Δ | cola vs cuerpo |
|---|---|---|---|---|---|
| `music_menu` | −57.9 | −62.0 | −14.3 | 4.1 | **47.7** |
| `music_game` | −14.0 | −54.2 | −14.3 | 40.2 | **39.9** |

### v2 — recortadas antes del fade

| pista | cabeza | cola | cuerpo | costura Δ | cola vs cuerpo |
|---|---|---|---|---|---|
| `music_menu` | −21.9 | −26.2 | −13.9 | 4.3 | **12.3** |
| `music_game` | −14.0 | −17.5 | −14.1 | 3.5 | **3.4** |

Medición con `volumedetect` en ventanas de 150 ms; `cuerpo` = media del archivo completo. Todo en dBFS.
Recortes aplicados: `music_menu` `atrim=4.0:67.5` → 63.5 s · `music_game` `atrim=0:56.6` → 56.6 s.

Comando exacto usado:

```
ffmpeg -i <v1>.mp3 -af "atrim=<inicio>:<fin>,asetpts=N/SR/TB" -c:a libmp3lame -q:a 2 <v2>.mp3
```

**La costura Δ sola no decide nada.** En v1 el menú tiene una costura Δ de 4.1 dB —parece buena— pero sus dos extremos están **47.7 dB por debajo del cuerpo**: eso no es un empalme, es un hueco. Lo que manda es **cola vs cuerpo**.

`lyria-3-pro` no expone parámetro de loop (sólo `audio.sfx`), así que devuelve fade-in y fade-out; el loop se prepara recortando **antes** del fade y midiendo cabeza, cola y cuerpo con `volumedetect`. Un crossfade de 400 ms sobre las versiones recortadas midió peor y no se adoptó.

Criterio operativo:

- `cola vs cuerpo ≤ 5 dB` → empalme directo, sin crossfade.
- `5 < cola vs cuerpo ≤ 15 dB` → empalmable con crossfade corto, verificar a oído.
- `> 20 dB` → el track viene con outro: recortar antes del fade o regenerar.

**Estado de las dos pistas**: `music_game` v2 queda en **3.4 dB → empalme directo**. `music_menu` v2 baja a **12.3 dB → necesita crossfade corto o un recorte más agresivo antes del minuto 67**. Mejoró (47.7 → 12.3) pero **no está cerrado**.

**Estado: G1 parcial — aprobado por el dueño del producto, pendiente de cliente.** La decisión Layer-vs-compositor bloquea S2b.

---

## S2b-1 — producción de los 31 assets restantes (2026-12-08)

Generado con `audio.music` sobre `lyria-3-pro` (4 pistas nuevas, 2.4 CU cada una) y `audio.sfx` sobre
`eleven-labs-sound-effects-v3` (27 archivos, 0.144 CU por clip de 0.5 s). Total: **16.92 CU**
(incluye **un reintento** de `music_lose`).

### Cambios de procedimiento respecto de S2a (todos medidos, no preferencias)

1. **La música se entrega en `ogg` (Vorbis), no en `mp3`.** Con mp3 el decoder de Unity antepone
   padding: `music_menu.mp3` medía 52.700 s en disco y **52.7674 s en el motor** (+67 ms); lo mismo
   en las otras cinco (+54 a +75 ms). Con Vorbis el largo en el motor es exacto
   (`music_menu.ogg` = 52.7000 s). Ese padding caía justo en el empalme de cada loop: era un hueco
   de ~60 ms por vuelta. Formato de import sin cambios: Vorbis calidad 70, `Streaming`,
   `preloadAudioData = 0` (D7 permite Vorbis para música).

2. **Se recorta el silencio inicial que deja Lyria** (40-90 ms según pista). Sin ese recorte el loop
   arranca con un hueco y los stings llegan tarde.

3. **El corte del loop se elige por medición**, no por oído: se busca el punto donde la ventana de
   150 ms de cola cae a ≤5 dB del cuerpo del archivo, y el de cabeza con el mismo criterio. Con eso
   las cuatro pistas con loop empalman **directo, sin crossfade**.

4. **SFX: pico normalizado a −3 dBFS por evento.** El generador varía hasta ~27 dB entre eventos del
   mismo encargo (`sfx_powerup_spawn` −21.9 dBFS de pico vs `sfx_ball_freeze` −12.2). Se alinea el pico
   para que ningún evento quede inaudible; el RMS queda registrado en provenance porque el balance
   fino (objetivo −14 LUFS por evento) es del pase de mezcla 7.5, no de la producción de assets.

### Cortes aplicados

| id | corte en el crudo | final | loop |
|---|---|---|---|
| `music_menu` | 8.60 → 61.30 | 52.700 s | sí, directo |
| `music_game` | 0.042 → 57.00 | 56.958 s | sí, directo |
| `music_pass` | 4.190 → 70.78 | 66.590 s | sí, directo |
| `music_matching` | 0.051 → 38.00 | 37.949 s | sí, directo |
| `music_win` | 0.089 → 6.20 (+fade 120 ms) | 6.111 s | no |
| `music_lose` | 0.089 → 6.50 (+fade 120 ms) | 6.411 s | no |

`music_menu` queda en 52.7 s: la pista no tiene 60 s de groove a nivel pleno (el outro entra a los
61 s), así que se priorizó el loop sin hueco sobre el rango 60-90 s del catálogo.

### SFX

Los 27 archivos se generan a `duration_seconds` 0.5-1.5 s (el mínimo del modelo es 0.5 s) y se
recortan a la duración del catálogo con `atrim`, con `afade` de salida de 12-15 ms. El ataque queda
en el primer 0.3 % del clip (medido en el motor con `AudioClip.GetData`, no en disco). Se entregan
como **WAV PCM 16-bit mono** decodificado con ffmpeg (regla D7), nunca mp3.

Comando de la música:

```
ffmpeg -i <crudo>.mp3 -af "atrim=<inicio>:<fin>,asetpts=N/SR/TB" -c:a libvorbis -q:a 6 <id>.ogg
```

Comando del SFX:

```
ffmpeg -i <crudo>.mp3 -ac 1 -ar 48000 -f f32le -   # a numpy: recorte + fade + normalización de pico
```

### Estado

El validador corre en modo WARN (`AudioCatalog.CatalogPending = true`). A1 (catálogo completo),
A6 (provenance) y A7 (política de import) quedan en **cero hallazgos**; A2/A3/A4/A5/A8 siguen
abiertos porque el swap de strings y el cableado del prefab son la corrida siguiente.

**Pendiente**: escucha manual del empalme de las cuatro pistas con loop en el build (el spec pide
verificación a oído, y esta corrida sólo puede medirla).

