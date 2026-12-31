# v72-balanza-options — Lote 2 de la balanza: corrección de estilo (2D cartoon flat / vector)

Fecha 2026-12-30. Change `balanza-art`, P1 **reintento M1r** (gate humano sigue abierto). Workspace Layer "Curious Scrupulous Guan" (`f961d473-cc56-4193-aad7-e2a65c0d24f4`), sesion `ca91b48f-44a3-4f2a-961c-3066a8ee063c` (`balanza-art`). **Nada de P2/P3 se toco.**

## 0. Por que se repitio (feedback del cliente)

> "Dice mi cliente que es muy realista y desentona con el resto. Podemos hacer otro lote con esta correccion?"

Las 4 opciones de **v71** salieron como render/ilustracion semi-realista (brillo tipo plastico/metal, reflejos, luz de estudio, volumen 3D). El mundo de MatchBallance es otra cosa: fondo plum oscuro con **manchas organicas planas y gotosas** en magenta/naranja/teal, **contornos oscuros gruesos**, colores planos saturados, y las bolas son **discos cartoon con contorno negro grueso y un brillo simple**. v72 = mismo brief (balanza completa, viga negra con gotas, neon teal/magenta, 2 cunas con 3 bolas, mastil con pie de drip, fondo plum, sin texto) pero con **direccion de arte corregida a ilustracion 2D flat cartoon / vectorial de juego mobile**.

## 1. Prompt v2 (verbatim, prompt-only, sin `guidance_files`)

> 2D flat vector cartoon game illustration for a casual mobile arcade game, one complete balance prop centered and fully visible with margin, tall portrait composition, clean bold dark outlines on every shape, cel shading with 2 or 3 flat tones and one simple highlight, minimal smooth gradients, stylized hand-drawn cartoon look, simple readable silhouette, matching a flat swirly neon blob world of saturated magenta, orange and teal on dark plum. A chunky dark charcoal-ink beam with a thick black cartoon outline and rounded cartoon drips hanging below it, flat teal stripe along the top edge and flat magenta stripe with drips along the lower edge. At each end of the beam a chunky cartoon bowl cradle with a thick dark outline and teal and magenta rim accent, each cradle holding a neat stack of three glossy cartoon balls: orange, teal and magenta, each ball with a bold dark outline, flat saturated fill and one simple round highlight. A chunky cartoon mast descends from the beam midpoint with an orange and magenta goo drip foot with bold outline. Plain flat solid plum purple background (#46324F), no gradient, no texture, no vignette. Flat colors, vector game art, sticker-like prop, crisp shapes. NOT realistic, NOT 3D render, NOT photoreal, no realistic reflections, no metal, no glass, no plastic specular highlights, no ambient occlusion, no subsurface scattering, no lens flare, no studio lighting, no cast shadows. Front view, no text, no letters, no numbers, no logo, no watermark, no UI, no characters, no hands, no floor, no frame border.

Cambios clave vs v71 (una variable: estilo):
- **+** "2D flat vector cartoon game illustration", "clean bold dark outlines on every shape", "cel shading with 2 or 3 flat tones and one simple highlight", "sticker-like prop", "matching a flat swirly neon blob world...", "glossy cartoon balls ... flat saturated fill and one simple round highlight".
- **+** negativos explicitos: NOT realistic, NOT 3D render, NOT photoreal, no realistic reflections/metal/glass/plastic specular, no ambient occlusion, no subsurface scattering, no lens flare, no studio lighting, no cast shadows.
- **−** se sacaron las palabras que empujaban a render: "glossy beam/cradle/mast" (era "glossy" en todo), "rim light", "liquid dripping edges", "neon glow", "soft neon lighting", "Flat front orthographic game prop render", "soft studio neon lighting". Ahora son **stripes/stripes planos** teal/magenta y **gotas cartoon** con contorno.
- Fondo: "Plain flat solid plum purple background (#46324F), no gradient, no texture, no vignette" (en v71 el plum salio con gradiente suave; igual las 4 salen con un plum algo mas claro que #46324F, ver §3).
- Composicion: "centered and fully visible with margin" (en v71 era "centered and fully visible").

## 2. Ledger Layer M1r (tope 24 CU; gastado real M1r **4.0 CU**)

| # | Llamada | Modelo / params | Est. CU | Real CU | inference_id | file_id salida | Resultado |
|---|---|---|---|---|---|---|---|
| M1r | `estimate_model_run_price` + `run_model` batch 4 | `seedream-5.5`, `aspect_ratio: PORTRAIT_9_16_2K`, `transparency:false`, prompt v2 (2D flat cartoon), sin `guidance_files`, `session_name:"balanza-art"` | 4.0 | 4.0 | `f4f727c5-73da-4b36-9742-ff3fb6fe0774` | A `a690a26b-8f79-45c2-bcb2-32b0a44a4444`, B `663f9cfd-584b-464e-9bc9-f53671f19b9a`, C `3a7e0982-9cc9-4a99-aa76-cf10188d6c2e`, D `fc5e52f7-05eb-46d5-b157-59fad4816671` (orden de salida = A..D) | 4 PNG 1080x1920 RGB; **A, B, C validas y en estilo**; **D descartada** (mastil flotando despegado de la viga, viga arqueada) |

- `estimate_model_run_price`: `estimated_price_creative_units 4`, `workspace_balance_creative_units 225.84963`, `estimated_remaining_balance_creative_units 221.84963`, `needs_confirmation false`.
- `get_workspace` antes: `225.84963`; despues: `221.84963` -> real **4.0 CU**.
- `run_model` devolvio `status IN_PROGRESS` -> `get_model_run` COMPLETE a los ~31 s (`completed_at 2026-12-31T01:04:11Z`), `actual_price_creative_units 4`, 4 salidas 1080x1920.
- Acumulado change: M1 4.0 + M1r 4.0 = **8.0 CU**; saldo Layer tras M1r: **221.84963 CU**. Presupuesto restante P2/P3: P2 nominal 16 -> total 24 (tope 24; ya no hay margen para otro reintento).

## 3. Variantes (honesto)

| | Como es | Funciona | A tener en cuenta |
|---|---|---|---|
| **A** | Balanza **nivelada y simetrica**. Viga losa oscura redondeada con contorno negro grueso; franja teal arriba y banda magenta con gotas cartoon debajo (gotas cortas, una larga por lado). Cunas **semibowl** poco profundas, interior teal con labio partido teal/magenta. Pila **naranja arriba, teal medio, magenta abajo** (3 bolas, la de abajo apoyada en la cuna). Mastil conico que se ensancha hacia abajo; pie = **charco naranja/magenta con contorno** + 2 gotitas sueltas. | **La que mas lee "2D cartoon flat como el resto del juego"**: relleno plano, 2 tonos por forma, contorno negro uniforme, brillo redondo simple en cada bola, silueta simple y compacta, simetrica y facilisima de leer. Proporciones cercanas al hueco real. | Fondo plum algo mas claro que la captura (~RGB 71/48/67 vs 57/28/59) -> en el mockup el recorte no se nota porque el key lo saca, pero el halo del key puede dejar borde plum claro; el mastil es ancho abajo (mejor para piezas que el fino de v71). |
| **B** | **Viga inclinada** (cuna izquierda arriba, derecha abajo), como pesando. Viga **fina** tipo barra con contorno, franja teal en la mitad izquierda y magenta/gotas en la derecha; cunas oscuras con labio teal (izq) / magenta (der); pilas de 3 bolas **naranja-teal-magenta** (iguales en ambas cunas, la cuna derecha un poco mas chica por perspectiva), con cuello/casquete entre cuna y viga. Mastil conico estilizado, pie charco naranja/magenta con contorno. | La **mas viva y "gamberra"**: la inclinacion comunica pesaje/aletear; la viga fina es la mas facil de usar como strip dinamico; muy cartoon (formas redondeadas, contornos negros, colores planos). | Esta **en pose inclinada**: para P2 habria que separar viga/cunas/mastil (o pedir la pieza de viga nivelada); perspectiva leve (cuna derecha mas chica). Fondo mas claro (~RGB 93/58/79). |
| **C** | Balanza **nivelada y simetrica**, hermana de A: viga losa oscura con **highlight teal intenso** arriba y **gotas magenta largas en los extremos**; cunas mas profundas con labio teal/magenta; pila **magenta arriba, teal medio, naranja abajo**; mastil conico; pie charco naranja/magenta con gotitas. | Muy limpia y pulida, mismo idioma flat-vector con contorno; las gotas largas de los extremos son las mas "drip" del lote; buena lectura sobre plum. | Un pelin mas "renderizada" que A dentro del cartoon: brillos/highlights internos mas marcados en bolas y viga (degradado suave dentro de la bola, labio con luz), aunque sigue siendo cel-shading. Fondo plum mas oscuro (~72/49/69) que A/B. |
| **D** | **DESCARTADA.** El mastil aparece **flotando despegado arriba** de la viga, apuntando hacia abajo con su drip colgando en el aire; la viga es un arco curvado hacia abajo con las cunas integradas en los extremos; unidad descentrada (abajo-izquierda). | Nada: no es una balanza armable. Estilo si es flat cartoon (mismo idioma), pero la estructura esta rota. | No usar. Se conserva el raw y el mockup solo como registro. |

**Mas "2D cartoon como el resto del juego": A** (flat plano, contorno grueso, brillo simple, simetrica); **C** muy cerca (algo mas de brillo interno); **B** igual de cartoon y la mas dinamica, pero en pose inclinada y con viga fina. Comparado con las bolas azules del juego (disco plano + contorno negro + brillo suave) y las manchas de fondo (formas planas con contorno): A y B son las que mejor se pegan.

Las 4: sin texto ni marcas ni personajes; fondo plum con gradiente suave (a pesar de "no gradient" el modelo dejo un plum algo mas claro ~RGB 71-93 / 48-58 / 67-79 con viñeta leve), keyeable con el mismo metodo de v71.

## 4. Mockups — como se armaron (0 CU, mismos comandos que v71)

- Captura base: `Docs/art/verify/partida/play-smoke/pve-game.png` (900x1900, PvE real con tablero). Mismo `tools/art/balanza_art.py` sin cambios: key del plum por mediana del borde, bbox alfa>128, escala uniforme Lanczos a **820 px** de ancho, base en y=1870, borrado del placeholder viejo + insignia A-D.
- `mockup` devuelto por la herramienta (bg / bbox / cut / scaled / at):
  - A: bg (71,48,67) · bbox (89,518,988,1411) · cut 899x893 -> 820x815 @ (40,1055)
  - B: bg (93,58,79) · bbox (118,466,972,1441) · cut 854x975 -> 820x936 @ (40,934)
  - C: bg (72,49,69) · bbox (103,480,974,1424) · cut 871x944 -> 820x889 @ (40,981)
  - D: bg (86,54,76) · bbox (98,446,985,1292) · cut 887x846 -> 820x782 @ (40,1088)
- Mismos residuos de reconstruccion del fondo viejo que v71 (manchas suaves cerca de los pans/orbe IA y un trazo magenta fino a la derecha ~y 860); no son arte.
- Determinismo verificado: segunda corrida -> mismos sha256 (contact y mockup_A).

## 5. Archivos y sha256

| Archivo | Que es | sha256 |
|---|---|---|
| `raw_A.png`..`raw_D.png` | salidas Layer M1r (1080x1920 RGB), orden de salida | A `96e26505546109712ba71db9899dd77167a1393bf2290b8e29772e6c9c65a20d` · B `30d11d9a302eeb7bd235b13e97900b11f34bf025808cc7d5e84d52885ebdaff2` · C `4eafaf42a03d06eddb3bfbaf7b8f2fd47fcb8a76475eac8e70e56ae5ee975c95` · D `c75daaa70d08714c23ef004df94f06587fe40dfc2f375854200f50899f633bf7` |
| `contact.png` | hoja 2x2 (1152x2084), tiles 540x960, etiquetas A-D | `03f3ccdb903ad8c41f1ed3e2af451818bcff07ccfea1a20643c3d69ab96ffb2c` |
| `mockup_A.png` | A sobre PvE 900x1900 | `c6445104cff8e7ec6d177559d2911c742617541fa8ba3fcef43ca18a48aecd14` |
| `mockup_B.png` | B | `877d232293565471eafb61e63d41cdbd6c5dd43ebc3812690e96de798f703f5f` |
| `mockup_C.png` | C | `1f06b4cfd9122daa516121ecefb4f0a4168c176ca132906ce99259b052d9beab` |
| `mockup_D.png` | D (descartada, registro) | `9e3ab50d35c3e143fff839ed38911593e3f252f853709d1ee804a21574c39a14` |
| `index.html` | galeria de esta carpeta | — |

```
python tools/art/balanza_art.py selftest                                    # PASS 5/5
python tools/art/balanza_art.py contact Docs/art/evidence/concepts/v72-balanza-options/contact.png Docs/art/evidence/concepts/v72-balanza-options/raw_{A,B,C,D}.png
python tools/art/balanza_art.py mockup Docs/art/evidence/concepts/v72-balanza-options/raw_A.png Docs/art/verify/partida/play-smoke/pve-game.png Docs/art/evidence/concepts/v72-balanza-options/mockup_A.png --label A
```

## 6. Estado

- **Gate humano abierto: elegir entre v72 (A/B/C; D descartada) o v71 (A/B/C/D).** Si se elige una de v72: copiar `raw_<X>.png` a `v72-balanza-options/pick.png` y anotar en `Docs/art/vfx/balanza/README.md`.
- CU: M1 4.0 + M1r 4.0 = 8.0 gastados; saldo **221.84963 CU**. Tope 24 -> P2 (16) llega justo a 24. **No hay margen para otro reintento.**
