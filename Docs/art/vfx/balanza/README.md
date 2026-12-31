# balanza — arte de la balanza (change `balanza-art`)

Fecha 2026-12-30 · Layer workspace "Curious Scrupulous Guan" (`f961d473-cc56-4193-aad7-e2a65c0d24f4`) · sesión Layer `b49edae5-e1be-4e50-93b0-7320445064f7` (`balanza-art`) · tope CU del change **24** (nominal 20).

Reemplaza el arte placeholder de la balanza del tablero (columnas blancas finas, LineRenderer blanco de viga y mástil, cards grises de pans, varilla naranja) por un look oscuro brillante con gotas y neón, en 3 slices: **S1 P1 opciones (gate humano)** → S2 P2 piezas → S3 P3 integración + verificación. Detalle de plan: `sdd/balanza-art/{explore,proposal,spec,design,tasks}` (engram, proyecto matchball). Este README se amplía en S2/S3.

## 1. Ledger de Layer

| # | Llamada | Modelo / params | Est. CU | Real CU | inference_id | file_id salida | Resultado |
|---|---|---|---|---|---|---|---|
| M1 | `estimate_model_run_price` + `run_model` batch 4 | `seedream-5.5`, `aspect_ratio: PORTRAIT_9_16_2K`, `transparency:false`, prompt LOOK_PROMPT_v1 + frase fallback, **sin `guidance_files`** (FALLBACK-PROMPT-ONLY), `session_name:"balanza-art"` | 4.0 | 4.0 | `bc03285a-6804-406b-8d7f-9c1caf0dfdf4` | A `b4b8e2bb-4e1e-47a3-b6c8-5c792bdf55b3`, B `9965ddd6-ffaf-4d25-a5da-48530a40a075`, C `555052fe-0cee-423b-a9e9-c379f9b28685`, D `576fa6b2-b76d-427d-ade0-8f36e5b0f55c` | 4 opciones válidas 1080x1920; gate humano abierto |

| M1r | `estimate_model_run_price` + `run_model` batch 4 | `seedream-5.5`, `aspect_ratio: PORTRAIT_9_16_2K`, `transparency:false`, prompt v2 (2D flat cartoon, corrección de estilo feedback cliente), **sin `guidance_files`**, `session_name:"balanza-art"` | 4.0 | 4.0 | `f4f727c5-73da-4b36-9742-ff3fb6fe0774` | A `a690a26b-8f79-45c2-bcb2-32b0a44a4444`, B `663f9cfd-584b-464e-9bc9-f53671f19b9a`, C `3a7e0982-9cc9-4a99-aa76-cf10188d6c2e`, D `fc5e52f7-05eb-46d5-b157-59fad4816671` | 4 PNG 1080x1920 RGB; A/B/C válidas y en estilo cartoon; **D descartada** (mástil flotando despegado de la viga) |

Notas del ledger:
- `estimate_model_run_price` (M1): 4 CU; saldo 229.84963 → 225.84963; `has_sufficient_creative_units true`, `needs_confirmation false`.
- `get_workspace`: antes `229.84963` CU; después de M1 `225.84963` CU → **gastado 4.0 CU**.
- M1r (reintento pedido por el cliente: "muy realista y desentona con el resto"): estimado 4 CU (saldo 225.84963 → 221.84963); real 4.0 CU (`get_workspace` antes `225.84963`, después `221.84963`); COMPLETE en ~31 s; sesión `ca91b48f-44a3-4f2a-961c-3066a8ee063c`. Prompt v2 = mismo brief con una variable cambiada (dirección de arte: 2D flat vector cartoon, contornos oscuros gruesos, cel-shading, negativos anti-render). Evidencia en `Docs/art/evidence/concepts/v72-balanza-options/`.
- **Gastado acumulado change: 8.0 CU (M1 4 + M1r 4). Disponible tras M1r: 221.84963 CU.** Tope 24 → P2 (16 CU) llega a 24 exacto; **no hay margen para otro reintento**.
- P2 planificado: M2-A pan/bowl 4 + M2-B column 4 + M2-C beam strip 4 + M2-D mast strip 4 = 16 CU (P1+M1r+P2 = 24, tope 24). Cada batch con `estimate_model_run_price` previo y fila de ledger.

## 2. P1 — Opciones de look (slice S1, gate humano)

Estado: **completo; pendiente la elección del usuario (A/B/C/D)**. Evidencia en `Docs/art/evidence/concepts/v71-balanza-options/` (`raw_A..D.png`, `contact.png`, `mockup_A..D.png`, `notes.md`, `index.html`).

- **FALLBACK-PROMPT-ONLY**: la referencia del usuario no estaba disponible como archivo (`C:/Users/luis_/AppData/Local/Temp/opencode/balanza-ref.png` ausente). Se corrió el prompt del design sin `guidance_files`.
- Prompt (verbatim): LOOK_PROMPT_v1 + frase de fallback — ver `v71-balanza-options/notes.md` §2.
- Captura de los mockups: `Docs/art/verify/partida/play-smoke/pve-game.png` (900x1900 real con tablero visible), porque `Docs/art/verify/partida/capture/partida_900x1900.png` es baseline de UI que oculta el mundo (desvío documentado).
- Pillow 0 CU: `tools/art/balanza_art.py` (`contact`, `mockup`, `selftest`); determinismo verificado (dos corridas, mismos sha256). Escala uniforme: ancho 820 px = hueco real de la balanza (818 px entre pans).
- Residuos de reconstrucción del fondo viejo en los mockups (zona de pans/orbe IA): no son arte; desaparecen en P3.
- Baseline de gates al iniciar S1 (solo registro, sin cambios): `check_placeholder_wiring.py --plan` PASS 0 hallazgos; `audit_art_manifest.py` FAIL (baseline del spec: 5 violaciones / 3 reglas); `selftest_art_gates.py` FAIL 25 casos / 6 hallazgos; `balanza_art.py selftest` PASS 5/5.

### Elección del usuario

- [ ] A  -  [ ] B  -  [ ] C  -  [ ] D   (v71, fecha: ____) → copiar `raw_<X>.png` a `v71-balanza-options/pick.png` y anotar acá.
- [ ] A  -  [ ] B  -  [ ] C   (v72 2D cartoon; D descartada) → copiar `raw_<X>.png` a `v72-balanza-options/pick.png` y anotar acá.

### Reintento M1r — v72 (corrección de estilo pedida por el cliente)

Feedback del cliente sobre v71: "es muy realista y desentona con el resto" → se generó un segundo lote con el mismo brief y **una sola variable cambiada: dirección de arte 2D flat cartoon / vectorial** (contornos oscuros gruesos, cel-shading de 2–3 tonos planos + un brillo simple, negativos explícitos: NOT realistic / NOT 3D render / NOT photoreal, no realistic reflections/metal/glass/plastic specular, no AO/SSS/lens flare/studio lighting/cast shadows). Prompt v2 verbatim, variantes y shas: `Docs/art/evidence/concepts/v72-balanza-options/notes.md`. Mockups con el mismo `tools/art/balanza_art.py` (sin cambios) sobre `play-smoke/pve-game.png`.

- **A**: nivelada y simétrica, flat cartoon; losa oscura con franja teal + gotas magenta, cunas semibowl, pila naranja-teal-magenta, mástil cónico con charco naranja/magenta. **La más fiel al estilo del juego (recomendada).**
- **B**: viga fina inclinada (pesando), cunas oscuras con labio teal/magenta, pilas de 3 bolas, mástil cónico con charco. La más viva; pose inclinada y perspectiva leve.
- **C**: nivelada, hermana de A; gotas magenta largas en los extremos, cunas profundas, pila magenta-teal-naranja, charco en el pie. Algo más de brillo interno.
- **D**: **descartada** (mástil flotando despegado arriba de la viga, viga arqueada; no es armable).

## 3. P2 — Piezas (pendiente, requiere pick)

Plan: `sdd/balanza-art/design` §2 (M2-A pan/bowl → `balanza 3.png` 223x109 in-place; M2-B column → `Assets/Sprites/Balance/balance_column_01.png` 64x1024; M2-C beam strip 512x128 + `BalanceBeam.mat`; M2-D mast strip 64x768 + `BalanceMast.mat`; rod 9x134 en `balanza 2.png`). Sin cambios todavía.

## 4. P3 — Integración y verificación

Pendiente (ver `sdd/balanza-art/tasks` T3.x). Sin cambios todavía.
