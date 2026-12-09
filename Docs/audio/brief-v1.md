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

## Medición (`ffmpeg -filter_complex ebur128=peak=true`)

| ID | Objetivo (G§4) | LUFS integrado medido | Pico medido | Veredicto |
|---|---|---|---|---|
| `music_menu` | -16 LUFS / -1 dBTP | -12.9 LUFS | +0.2 dBTP | no cumple: 3.1 LU arriba y el pico cruza 0 dBFS |
| `music_game` | -16 LUFS / -1 dBTP | -13.5 LUFS | +0.1 dBTP | no cumple: 2.5 LU arriba y el pico cruza 0 dBFS |
| `sfx_ball_drop` | -14 LUFS / -1 dBTP | -32.1 LUFS | -6.8 dBFS | LUFS no representativo en 480 ms; el pico deja margen |

Lyria entrega todas las pistas al mismo nivel (≈ -14 LUFS de media) con picos a escala completa: es el comportamiento documentado del modelo. El nivel se ajusta en el mixer (bus `Music`), no en el prompt ni re-encodeando el archivo.

