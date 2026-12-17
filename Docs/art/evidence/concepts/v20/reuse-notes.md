# v20 — Login produccion (Screen Kit v1.1) — notas de reuso y aprobacion

- Contrato: `Docs/art/screens/login.md` (`reference.wave = "v20"`, `art_dir = "Login"`).
- Concepto de referencia: `Docs/art/evidence/concepts/v12/login.jpg` (562x1000), sha256
  `1bcea41107241a719c9856e4b033d1f8f27adfad1c3256b62ea1bfa841f46dff`.
- Presupuesto: **6.8 CU** de un cap de **24 CU** (`estimated_cu: 6.8`, `cap_cu: 24`,
  `spent_cu: 6.8`): 1 fondo Layer (6.8 CU reales) + 4 piezas SVG (**0 CU**). Balance del
  workspace Layer `f961d473-cc56-4193-aad7-e2a65c0d24f4`: 347.03 -> 340.23 CU.
- Aprobacion: `maintainer (auto-delegated)`, fecha **2026-12-17**, `state = approved` en cada pieza.
  Pagina de revision: <https://luisplata.github.io/MatchBall/v20/index.html>
  (backdrop: <https://luisplata.github.io/MatchBall/v20/bg_candidate_c_862299b1.png>;
  SVG: <https://luisplata.github.io/MatchBall/v20/login_plate_preview_2x.png>,
  <https://luisplata.github.io/MatchBall/v20/login_btn_preview_2x.png>,
  <https://luisplata.github.io/MatchBall/v20/login_dots_preview_2x.png>,
  <https://luisplata.github.io/MatchBall/v20/login_terms_preview_2x.png>).

## Fondo Layer — 4 candidatos (1 corrida `run_model`, 1080x1920)

Workspace `f961d473-cc56-4193-aad7-e2a65c0d24f4`, reference set
`9c9955ea-f521-4fe1-b43e-9f11f699709d` (`matchballance-style-v1`), session
`57ac333c-3d3f-4ce7-84d4-cf9096befcee`, inference `5d5438d6-8ac7-404f-ac27-662d2b859492`,
costo real **6.8 CU**.

| Archivo | Layer id (8) | Layer id completo | sha256 | Estado |
|---|---|---|---|---|
| `bg_candidate_a_cec361f6.png` | `cec361f6` | `cec361f6-1275-4dc3-834b-200ad58093c7` | `771b26962de829972c3bc648fb70a65f201bc6b4bc62ee591fc700145c83de5f` | candidato |
| `bg_candidate_b_f4a81828.png` | `f4a81828` | `f4a81828-ded4-4140-b99f-32b0be596802` | `ae8902ff962fcc28bd821c7feb18e2213a97f16cec70ba87d9e5da91e74d490d` | candidato |
| `bg_candidate_c_862299b1.png` | `862299b1` | `862299b1-a38e-41bf-81ce-ff1a16cea0c3` | `7656a05b2b1acc448752e9e212a7463876292536c750a172ca3c047a14d73f5d` | **aprobado** |
| `bg_candidate_d_013f07aa.png` | `013f07aa` | `013f07aa-d2de-4ee0-bbcd-b33bdb5114a7` | `c52ebb6872b44f967183f21c814138c747479b6576856f8c69af91e60fe9c936` | candidato |

Elegido el candidato **C** (`862299b1-a38e-41bf-81ce-ff1a16cea0c3`): mayor densidad de blobs en
bordes/esquinas (magenta/naranja/teal con specks), centro plum libre para placa/boton/dots/terms,
sin personaje ni UI, menor MAD vs concepto (49.0). Copia aprobada byte a byte en
`Docs/art/ui/login/approved/ui_login_backdrop_01.png`
(sha256 `7656a05b2b1acc448752e9e212a7463876292536c750a172ca3c047a14d73f5d`).

## 4 fuentes SVG (sin `<text>`; raster @2x con Chrome 159.0.8154.108 headless)

| Pieza | Fuente SVG | viewBox | Raster aprobado @2x | sha256 raster | px entrega |
|---|---|---|---|---|---|
| `ui_login_plate_01` | `Docs/art/ui/login/src/ui_login_plate_01.svg` | `0 0 573 178` | `ui_login_plate_01@2x.png` 1146x356 | `f812f8ed59e7b14139a66724d9c191347f8bc76a081bac9907808394b5ae0c88` | 573x178 (cover) |
| `ui_login_btn_01` | `Docs/art/ui/login/src/ui_login_btn_01.svg` | `0 0 508 152` | `ui_login_btn_01@2x.png` 1016x304 | `0846cc30fd8bcfa1c60ee3a95ce154cf37750c92c35efc4cd396f9a69aa9079d` | 508x152 (cover) |
| `ui_login_dots_01` | `Docs/art/ui/login/src/ui_login_dots_01.svg` | `0 0 130 32` | `ui_login_dots_01@2x.png` 260x64 | `4e74bf7d9a90682c40b5e12f5f019f2bdd6724cc89d12635306587d29eea2bb8` | 130x32 (cover) |
| `ui_login_terms_01` | `Docs/art/ui/login/src/ui_login_terms_01.svg` | `0 0 240 18` | `ui_login_terms_01@2x.png` 480x36 | `db76f63426f996d3b5c1a020294e1b1188572d6420f40af4d19de5183c72a7df` | 240x18 (cover) |

Los rasters aprobados viven en `Docs/art/ui/login/approved/` y se copian byte a byte a esta
carpeta como `login_*_preview_2x.png`. **0 CU** en las 4 piezas SVG. Ninguno contiene texto: el
unico texto de la pantalla es el label TMP `Login` en Unity. El downscale 2x es exacto y sin
recorte (`fit cover`, aspect identico).

## Piezas construidas (`Assets/Art/UI/Login/`)

| id | px | GUID (contrato 8-4-4-4-12) | GUID .meta (32 hex) | sha256 construido |
|---|---|---|---|---|
| `ui_login_backdrop_01` | 1080x1920 | `50bfa1eb-e4a6-e1e5-357b-a7b6af1f6094` | `50bfa1ebe4a6e1e5357ba7b6af1f6094` | `d1289e3e44738f3e8afef7e1a3e742a57b4dc92e690df4bac77a2a425c33544d` |
| `ui_login_plate_01` | 573x178 | `96714d1d-3e60-f97e-2509-afbfe1587a38` | `96714d1d3e60f97e2509afbfe1587a38` | `edbe13947c1c301fdfc3ae348587a0b3d2854dd12ff6ab55cc4b1ecf8bb4a805` |
| `ui_login_btn_01` | 508x152 | `8da56d87-1a6a-6c1c-71f6-665e21ad9d0e` | `8da56d871a6a6c1c71f6665e21ad9d0e` | `4ce664df768f32a5c95516edef086133a3cf00bc1510230d86fecc7fff07bf21` |
| `ui_login_dots_01` | 130x32 | `73f08640-b4df-e598-a76b-a93a2ad64a35` | `73f08640b4dfe598a76ba93a2ad64a35` | `cba42a93c5464d289a76fbff2cc99c5e3734da37a0ebcdb4e4fa3e26e9b0d772` |
| `ui_login_terms_01` | 240x18 | `b1c4b036-e8fe-0545-e006-5d111c813687` | `b1c4b036e8fe0545e0065d111c813687` | `2e0e4706363a648e6f2c11ef3e481ec64cea8eae1bf2c0f1de2f50134553da6d` |

GUID deterministico = `md5("darkvoid.screenkit/v1:login:<piece_id>")`.

## Previews publicados en `v20/`

| Archivo | px | Contenido | sha256 |
|---|---|---|---|
| `bg_candidate_a_cec361f6.png` | 1080x1920 | Copia byte-identica del candidato Layer A (`Temp/layer/login/a_cec361f6.png`) | `771b26962de829972c3bc648fb70a65f201bc6b4bc62ee591fc700145c83de5f` |
| `bg_candidate_b_f4a81828.png` | 1080x1920 | Copia byte-identica del candidato Layer B (`Temp/layer/login/b_f4a81828.png`) | `ae8902ff962fcc28bd821c7feb18e2213a97f16cec70ba87d9e5da91e74d490d` |
| `bg_candidate_c_862299b1.png` | 1080x1920 | Copia byte-identica del candidato Layer C aprobado (`Temp/layer/login/c_862299b1.png`) | `7656a05b2b1acc448752e9e212a7463876292536c750a172ca3c047a14d73f5d` |
| `bg_candidate_d_013f07aa.png` | 1080x1920 | Copia byte-identica del candidato Layer D (`Temp/layer/login/d_013f07aa.png`) | `c52ebb6872b44f967183f21c814138c747479b6576856f8c69af91e60fe9c936` |
| `login_plate_preview_2x.png` | 1146x356 | Copia byte-identica del raster aprobado `ui_login_plate_01@2x.png` (pill oscuro + 2 barras bone, sin texto) | `f812f8ed59e7b14139a66724d9c191347f8bc76a081bac9907808394b5ae0c88` |
| `login_btn_preview_2x.png` | 1016x304 | Copia byte-identica del raster aprobado `ui_login_btn_01@2x.png` (pill naranja glossy, sin texto) | `0846cc30fd8bcfa1c60ee3a95ce154cf37750c92c35efc4cd396f9a69aa9079d` |
| `login_dots_preview_2x.png` | 260x64 | Copia byte-identica del raster aprobado `ui_login_dots_01@2x.png` (3 dots teal/teal/naranja) | `4e74bf7d9a90682c40b5e12f5f019f2bdd6724cc89d12635306587d29eea2bb8` |
| `login_terms_preview_2x.png` | 480x36 | Copia byte-identica del raster aprobado `ui_login_terms_01@2x.png` (barra bone placeholder) | `db76f63426f996d3b5c1a020294e1b1188572d6420f40af4d19de5183c72a7df` |

Estado de las piezas: backdrop **aprobado** (candidato C), SVG **aprobadas**
(`maintainer (auto-delegated)`, 2026-12-17). Ledger: `Docs/art/deliveries-ui-v1.csv`,
manifiesto: `Docs/art/screens/login.build.json`.

## Slots placeholder, dots y limitaciones

- **Disclaimer / wordmark placeholder**: la placa (`ui_login_plate_01`, slot `wordmark`, recipe
  `placeholder-bars-v1`) lleva 2 barras bone `#C6BCBD` que representan el wordmark; el wordmark
  legal las reemplaza en el mismo piece id/path/px.
- **Terms placeholder**: `ui_login_terms_01` (slot `terms`, recipe `placeholder-bone-bar-v1`) es
  una barra bone `#C6BCBD` no interactiva; no existe copy legal en el repo y el texto/link legal
  la reemplaza en el mismo id/path/px. No se inventa texto.
- **Dots estaticos**: 3 circulos r 15.5 (teal `#0EA3A1` x2, naranja `#F7770C`), sin animacion,
  sin animator/script, sin estado `loading`.
- **Fondo distinto al Splash**: el backdrop de login reemplaza al de splash al cortar en
  `Configure()` (~4.98 s, sin crossfade); salto aceptado, sin C# nuevo.
