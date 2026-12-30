# v71-balanza-options — Opciones de look para la balanza (change `balanza-art`, P1)

Fecha 2026-12-30. Workspace Layer "Curious Scrupulous Guan" (`f961d473-cc56-4193-aad7-e2a65c0d24f4`), sesion `b49edae5-e1be-4e50-93b0-7320445064f7` (`balanza-art`). **Gate humano: el usuario elige A/B/C/D.** Nada de P2/P3 (piezas, escenas, sprites) se toco.

## 0. FALLBACK-PROMPT-ONLY

El archivo de referencia del usuario **no existe** (`C:/Users/luis_/AppData/Local/Temp/opencode/balanza-ref.png` ausente; la imagen solo vivio en el chat). Se corrio el mismo prompt de diseno **sin `guidance_files`** (prompt-only): `LOOK_PROMPT_v1` (design #5108, §1) + la frase de fallback que el design define para "referencia ausente".

## 1. Ledger Layer (tope 24 CU; gastado real **4.0 CU** de 229.84963 -> 225.84963)

| # | Llamada | Modelo / params | Est. CU | Real CU | inference_id | file_id salida | Resultado |
|---|---|---|---|---|---|---|---|
| M1 | `estimate_model_run_price` + `run_model` batch 4 | `seedream-5.5`, `aspect_ratio: PORTRAIT_9_16_2K`, `transparency:false`, prompt LOOK_PROMPT_v1 + frase fallback, sin `guidance_files`, `session_name:"balanza-art"` | 4.0 | 4.0 | `bc03285a-6804-406b-8d7f-9c1caf0dfdf4` | A `b4b8e2bb-4e1e-47a3-b6c8-5c792bdf55b3`, B `9965ddd6-ffaf-4d25-a5da-48530a40a075`, C `555052fe-0cee-423b-a9e9-c379f9b28685`, D `576fa6b2-b76d-427d-ade0-8f36e5b0f55c` (orden de salida = A..D) | 4 PNG 1080x1920 RGB, unidad de balanza completa y coherente en las 4; sin texto ni marcas |
| M1r | (no usada) | — | — | — | — | — | Solo si el usuario rechaza las 4 (<=4 CU, una variable) |

- `estimate_model_run_price`: `estimated_price_creative_units 4`, `workspace_balance 229.84963`, `estimated_remaining 225.84963`, `needs_confirmation false`.
- `get_workspace` antes: `229.84963`; despues: `225.84963` -> real 4.0 CU.
- `run_model` devolvio `status IN_PROGRESS` -> `get_model_run` COMPLETE a los ~34 s, `actual_price_creative_units 4`, 4 salidas 1080x1920.
- Balance Layer tras P1: **225.84963 CU**. Presupuesto restante P2/P3: P2 nominal 16 -> total 20, tope 24.

## 2. Prompt usado (verbatim)

`LOOK_PROMPT_v1` (design #5108) + frase de fallback (referencia ausente):

> Mobile match-3 game balance prop for a dark glossy neon style, one complete balance unit centered and fully visible, tall portrait composition. A thick charcoal-black glossy beam with liquid dripping edges hanging below it, rim light in electric teal along the top edge and hot magenta along the lower edge and on the drips. At each end of the beam a chunky glossy black bowl-like cradle with a rounded cup shape and a teal and magenta neon rim, each cradle holding a neat stack of three glossy balls: orange, teal and magenta. A sleek dark glossy mast descends from the beam midpoint with an orange and magenta dripping glowing neon foot. Deep plum purple background (#46324F) like the game board, soft neon glow, crisp clean silhouette, strong contrast so the dark shapes read on plum, stylized 2D game prop illustration, front view, no text, no letters, no numbers, no logo, no watermark, no UI, no characters, no hands, no floor, no frame border. Flat front orthographic game prop render, isolated on plain deep plum background, soft studio neon lighting.

## 3. Variantes (que funciona / que no, honesto)

| | Como es | Funciona | A tener en cuenta |
|---|---|---|---|
| **A** | Viga rectangular negra brillante con esquinas redondeadas; rim cian arriba, magenta abajo; gotas colgando de toda la viga (mas largas cerca de los extremos). Cunas clasicas redondas con rim magenta; pila naranja-teal-magenta (3 bolas). Mastil recto fino con pie en gota (naranja->magenta). Unidad compacta (ocupa ~60% central del cuadro). | Silueta limpia y simetrica, proporciones cercanas al placeholder actual (viga fina, mastil largo). Muy legible en plum. | Mastil muy fino y pie chico: el "foot" glow se lee poco a tamano de juego. Viga un poco "ladrillo". |
| **B** | Copas con pie (goblet) mas grandes y ornamentadas; pila magenta-teal-naranja con **2 bolas naranjas** abajo (4 por cuna); mastil conico grueso con base acampanada y glow naranja/magenta + gotas. Ocupa casi todo el alto. | El look mas "premium"/pulido; el pie del mastil es el mejor de las 4; cunas con mucho caracter. | 4 bolas por cuna (no 3); mastil conico grueso: se aleja del mastil de 3 u constante del juego y de la viga fina; unidad mas alta que el hueco actual. |
| **C** | Viga plana tipo losa (placa redondeada) con contorno neon cian arriba/magenta abajo; cunas con borde magenta; pila naranja-teal-magenta; mastil fino con pie "charco" rosa/naranja muy brillante. | Muy limpio y grafico; la viga-placa + cunas se leen perfecto sobre plum; pie muy visible. | Viga = placa plana gruesa (dificil de estirar como strip dinamico); el pie tipo charco es el rasgo mas "fantasia". |
| **D** | Viga mas organica: borde inferior en V con gotas grandes y marcadas; cunas abiertas con rim cian/magenta; pila naranja-teal-magenta; mastil recto con pie negro brillante con aro de glow naranja. | La mas "liquida"/gotosa manteniendo simetria; muy cerca de la idea del design (dark glossy + drips + neon). | Pie del mastil chico/oscuro; cunas se elevan un poco sobre la viga (menos "bandeja"). |

Las 4: fondo plum uniforme (~RGB 57-63 / 28-38 / 49-60, apenas mas oscuro que #46324F), sin texto, sin logo, sin personajes, sin piso. Key de fondo limpiamente separable (ver §5).

## 4. Mockups — como se armaron (0 CU, Pillow 13)

- Captura base: **`Docs/art/verify/partida/play-smoke/pve-game.png`** (900x1900, PvE real con tablero + balanza visibles), **no** `Docs/art/verify/partida/capture/partida_900x1900.png` como decia el design: esa baseline oculta el mundo (solo fondo + HUD) por contrato de UI. Desvio documentado.
- `tools/art/balanza_art.py mockup RAW CAPTURE OUT --label X`:
  1. Key del plum del raw: fondo = mediana del marco de borde; alfa = rampa por distancia RGB (t0 12, t1 34, ruido < 56 descartado). RGB intacto (no decontamina; el plum del raw y el de la captura son casi iguales).
  2. Recorte al bbox del sujeto (alfa > 128, pad 8) y escala **uniforme** Lanczos a ancho **820 px** (= hueco real de la balanza entre el borde exterior de los pans, medido 42..860 = 818 px en la captura). Sin estirar. Centrado en x=450, pegado con base en y=1870.
  3. Borra el placeholder viejo de la captura (columnas blancas + halo x3, cards grises de los 4 pans, varillas naranjas, vigas, mastiles) por interpolacion local (bandas horizontales/verticales + cards interpoladas entre sus bordes, con bordes fundidos 10 px; el orbe de la IA que se dibuja delante se restaura desde la captura original, disco r=68).
  4. Insignia A/B/C/D arriba a la izquierda; salida 900x1900 PNG.
- Artefactos residuales de la reconstruccion (solo fondo, debajo de la viga nueva): manchas suaves cerca de los pans viejos y del orbe IA en la esquina inferior derecha, y un pequeno trazo naranja/teal abajo-izquierda (borde de splash reconstruido). No afectan la lectura del look; en P3 no existen porque la escena real no tiene placeholder.
- Sin inset al 50% (el design lo mencionaba como opcional); la hoja de contacto muestra el detalle completo.
- Determinismo verificado: segunda corrida -> mismos sha256 (ver §6).

## 5. Archivos y sha256

| Archivo | Que es | sha256 |
|---|---|---|
| `raw_A.png`..`raw_D.png` | salidas Layer M1 (1080x1920 RGB), orden de salida | A `ef2359dbafeffb07706d0db64a90fdeb3d8607aaa5bca8ac123426d6eb9d2ed4` · B `123a48ed3e07b1a37b035de9956b401243f33e48c6df646b0b4b5f172e7f3449` · C `63679ab89bb155430e8c254b855710a744850b2c2026ef5096c91a9c3dc65d3b` · D `81478d4ba6c97df4a8acf26f01f423daa5a401825f0f1777297d00949e9e803a` |
| `contact.png` | hoja 2x2 (1152x2084), tiles 540x960, etiquetas A-D | `8cdab05cc34aea245413bdaedd7a9b9267f240bc9b1c21935eba47382a04dbe1` |
| `mockup_A.png` | A sobre PvE 900x1900 (cut 938x1050 -> 820x918 @ (40,952)) | `439092190890c86cd247c1b0c143dd76fa2d041a07ce461813a02d3971186baf` |
| `mockup_B.png` | B (cut 968x1324 -> 820x1122 @ (40,748)) | `4a7e7562e111f2d52a60c549a0927c99be304e46171e7e885f495a19b85ee1cf` |
| `mockup_C.png` | C (cut 1009x1232 -> 820x1001 @ (40,869)) | `bdb8e6df5870cfa0f184426802ad7f0e54343769bc50296ca5bb177ef382c1b3` |
| `mockup_D.png` | D (cut 910x1038 -> 820x935 @ (40,935)) | `0fad0d7e2bf7434ee1b03d09ed4e5a417e3e6bfe4d101a190ba3c9fe6b9b5023` |
| `index.html` | galeria de esta carpeta | — |

```
python tools/art/balanza_art.py selftest                       # PASS 5/5
python tools/art/balanza_art.py contact Docs/art/evidence/concepts/v71-balanza-options/contact.png Docs/art/evidence/concepts/v71-balanza-options/raw_{A,B,C,D}.png
python tools/art/balanza_art.py mockup Docs/art/evidence/concepts/v71-balanza-options/raw_A.png Docs/art/verify/partida/play-smoke/pve-game.png Docs/art/evidence/concepts/v71-balanza-options/mockup_A.png --label A
```

## 6. Estado

- **P1 completo. PENDIENTE: eleccion del usuario (A/B/C/D).** Con la eleccion se copia `raw_<X>.png` a `pick.png`, se registra en este README y arranca P2 (piezas transparentes condicionadas a la elegida).
- Si el usuario rechaza las 4: un batch de reintento M1r (<=4 CU, una variable) y se vuelve a preguntar.
