# balanza — arte de la balanza (change `balanza-art`)

Fecha 2026-12-30 · Layer workspace "Curious Scrupulous Guan" (`f961d473-cc56-4193-aad7-e2a65c0d24f4`) · sesión Layer `b49edae5-e1be-4e50-93b0-7320445064f7` (`balanza-art`) · tope CU del change **24** (nominal 20).

Reemplaza el arte placeholder de la balanza del tablero (columnas blancas finas, LineRenderer blanco de viga y mástil, cards grises de pans, varilla naranja) por un look oscuro brillante con gotas y neón, en 3 slices: **S1 P1 opciones (gate humano)** → S2 P2 piezas → S3 P3 integración + verificación. Detalle de plan: `sdd/balanza-art/{explore,proposal,spec,design,tasks}` (engram, proyecto matchball). Este README se amplía en S2/S3.

## 1. Ledger de Layer

| # | Llamada | Modelo / params | Est. CU | Real CU | inference_id | file_id salida | Resultado |
|---|---|---|---|---|---|---|---|
| M1 | `estimate_model_run_price` + `run_model` batch 4 | `seedream-5.5`, `aspect_ratio: PORTRAIT_9_16_2K`, `transparency:false`, prompt LOOK_PROMPT_v1 + frase fallback, **sin `guidance_files`** (FALLBACK-PROMPT-ONLY), `session_name:"balanza-art"` | 4.0 | 4.0 | `bc03285a-6804-406b-8d7f-9c1caf0dfdf4` | A `b4b8e2bb-4e1e-47a3-b6c8-5c792bdf55b3`, B `9965ddd6-ffaf-4d25-a5da-48530a40a075`, C `555052fe-0cee-423b-a9e9-c379f9b28685`, D `576fa6b2-b76d-427d-ade0-8f36e5b0f55c` | 4 opciones válidas 1080x1920; gate humano abierto |

Notas del ledger:
- `estimate_model_run_price` (M1): 4 CU; saldo 229.84963 → 225.84963; `has_sufficient_creative_units true`, `needs_confirmation false`.
- `get_workspace`: antes `229.84963` CU; después de M1 `225.84963` CU → **gastado 4.0 CU**. Disponible tras P1: **225.84963 CU**.
- M1r (reintento, solo si el usuario rechaza las 4): ≤4 CU, una variable cambiada; todavía no usada.
- P2 planificado: M2-A pan/bowl 4 + M2-B column 4 + M2-C beam strip 4 + M2-D mast strip 4 = 16 CU (P1+P2 = 20, tope 24). Cada batch con `estimate_model_run_price` previo y fila de ledger.

## 2. P1 — Opciones de look (slice S1, gate humano)

Estado: **completo; pendiente la elección del usuario (A/B/C/D)**. Evidencia en `Docs/art/evidence/concepts/v71-balanza-options/` (`raw_A..D.png`, `contact.png`, `mockup_A..D.png`, `notes.md`, `index.html`).

- **FALLBACK-PROMPT-ONLY**: la referencia del usuario no estaba disponible como archivo (`C:/Users/luis_/AppData/Local/Temp/opencode/balanza-ref.png` ausente). Se corrió el prompt del design sin `guidance_files`.
- Prompt (verbatim): LOOK_PROMPT_v1 + frase de fallback — ver `v71-balanza-options/notes.md` §2.
- Captura de los mockups: `Docs/art/verify/partida/play-smoke/pve-game.png` (900x1900 real con tablero visible), porque `Docs/art/verify/partida/capture/partida_900x1900.png` es baseline de UI que oculta el mundo (desvío documentado).
- Pillow 0 CU: `tools/art/balanza_art.py` (`contact`, `mockup`, `selftest`); determinismo verificado (dos corridas, mismos sha256). Escala uniforme: ancho 820 px = hueco real de la balanza (818 px entre pans).
- Residuos de reconstrucción del fondo viejo en los mockups (zona de pans/orbe IA): no son arte; desaparecen en P3.
- Baseline de gates al iniciar S1 (solo registro, sin cambios): `check_placeholder_wiring.py --plan` PASS 0 hallazgos; `audit_art_manifest.py` FAIL (baseline del spec: 5 violaciones / 3 reglas); `selftest_art_gates.py` FAIL 25 casos / 6 hallazgos; `balanza_art.py selftest` PASS 5/5.

### Elección del usuario

- [ ] A  -  [ ] B  -  [ ] C  -  [ ] D   (fecha: ____) → copiar `raw_<X>.png` a `v71-balanza-options/pick.png` y anotar acá.

## 3. P2 — Piezas (pendiente, requiere pick)

Plan: `sdd/balanza-art/design` §2 (M2-A pan/bowl → `balanza 3.png` 223x109 in-place; M2-B column → `Assets/Sprites/Balance/balance_column_01.png` 64x1024; M2-C beam strip 512x128 + `BalanceBeam.mat`; M2-D mast strip 64x768 + `BalanceMast.mat`; rod 9x134 en `balanza 2.png`). Sin cambios todavía.

## 4. P3 — Integración y verificación

Pendiente (ver `sdd/balanza-art/tasks` T3.x). Sin cambios todavía.
