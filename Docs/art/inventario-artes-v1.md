# Inventario de artes requeridas — v1

**Proyecto**: MatchBall (Unity 6000.3.10f1) · **Fecha**: 2026-12-04 · **Fuente**: §9 de `manifest-refresh-visual-v1.md`
**Estado**: derivado de `provenance-v1.csv` (86 REPLACE) + `placeholders-v1.csv` (36 NEW) — no escrito a mano.
**Lista máquina-legible**: `Docs/art/artes-requeridas-v1.csv` (una fila por pieza).

## 1. Resumen en números

| Métrica | Valor |
|---|---|
| Roles de arte del juego | **122** |
| Archivos únicos necesarios hoy | **120** |
| REPLACE (ya existen, se reemplazan in-place) | **86** |
| NEW (hay que dibujarlos) | **36** |
| Grupos con bytes idénticos | **5** |
| Archivos distintos con bytes idénticos | **3** |
| Archivos que sirven a 2+ roles | **3** |
| Grupos de estado (normal/pressed/active) con 2+ variantes | **10** |
| Ahorro máximo por estado-por-tinte | **12 archivos** |

**Por familia**: ball 15 · game 14 · hero 7 · ui 86

## 2. Lista completa

### 2.1 `ui` — 86 piezas

| Pieza | Tipo | px entrega | Estado | Archivo origen |
|---|---|---|---|---|
| `ui_common_btn_large_01.png` | REPLACE | 360x67 | con_pantalla | `Assets/Sprites/Button_BG.png` |
| `ui_common_btn_primary_disabled_01.png` | NEW | 124x25 | GENERATED | `(nuevo)` |
| `ui_common_btn_primary_normal_01.png` | REPLACE | 124x25 | con_pantalla | `Assets/Sprites/Button_UI.png` |
| `ui_common_btn_primary_pressed_01.png` | NEW | 124x25 | GENERATED | `(nuevo)` |
| `ui_common_card_01.png` | REPLACE | 152x206 | sin_pantalla | `Assets/Sprites/Card.png` (retirada: Store usa `ui_store_*` + prefab built-ins) |
| `ui_common_divider_01.png` | REPLACE | 43x455 | sin_pantalla | `Assets/Sprites/Separador.png` |
| `ui_common_loader_01.png` | REPLACE | 180x180 | sin_pantalla | `Assets/Sprites/Loader anim.png` (retirada: Matching usa `ui_matching_loader_01.png`) |
| `ui_common_logo_game_01.png` | REPLACE | 340x63 | con_pantalla | `Assets/Sprites/GameTitle.png` |
| `ui_common_logo_title_01.png` | REPLACE | 1399x208 | con_pantalla | `Assets/Sprites/title.png` |
| `ui_common_panel_container_01.png` | REPLACE | 248x194 | sin_pantalla | `Assets/Sprites/Contenedor_UI.png` (retirada: Configuracion usa `ui_config_*`) |
| `ui_common_panel_subcontainer_01.png` | REPLACE | 312x197 | sin_pantalla | `Assets/Sprites/SubContenedor_UI.png` (retirada: Configuracion usa `ui_config_*`) |
| `ui_hud_avatar_frame_ai_01.png` | NEW | 160x160 | GENERATED | `(nuevo)` |
| `ui_hud_avatar_frame_player_01.png` | NEW | 160x160 | GENERATED | `(nuevo)` |
| `ui_hud_btn_powerup_slot_active_01.png` | REPLACE | 165x36 | con_pantalla | `Assets/Sprites/PowerUpsClicked.png` |
| `ui_hud_btn_powerup_slot_normal_01.png` | REPLACE | 165x36 | con_pantalla | `Assets/Sprites/PowerUpsNormal.png` |
| `ui_hud_btn_settings_normal_01.png` | REPLACE | 28x28 | sin_pantalla | `Assets/Sprites/Btn_settings.png` (retirada: MainMenu usa `ui_mainmenu_btn_settings_01.png`) |
| `ui_hud_btn_settings_pressed_01.png` | NEW | 28x28 | GENERATED | `(nuevo)` |
| `ui_hud_counter_pill_01.png` | REPLACE | 46x22 | con_pantalla | `Assets/Sprites/Container_Counts.png` |
| `ui_hud_icon_coin_01.png` | REPLACE | 28x28 | con_pantalla | `Assets/Sprites/Currenci.png` |
| `ui_hud_icon_cups_01.png` | REPLACE | 72x40 | con_pantalla | `Assets/Sprites/Icon_Cups.png` |
| `ui_hud_panel_player_01.png` | NEW | 600x96 | GENERATED | `(nuevo)` |
| `ui_hud_score_pill_ai_01.png` | NEW | 220x72 | GENERATED | `(nuevo)` |
| `ui_hud_score_pill_player_01.png` | NEW | 220x72 | GENERATED | `(nuevo)` |
| `ui_login_bg_01.png` | REPLACE | 1024x1024 | sin_pantalla | `Assets/Sprites/BG_V2.png` (retirada: Login usa `ui_splash_bg_01.png`) |
| `ui_matching_bg_01.png` | REPLACE | 2048x2048 | sin_pantalla | `Assets/Sprites/BG_Search_Single.jpeg` (retirada: Matching usa `ui_matching_backdrop_01.png`) |
| `ui_menu_avatar_npc_01.png` | REPLACE | 1024x1024 | con_pantalla | `Assets/Sprites/NpcAvatar.png` |
| `ui_menu_avatar_player_01.png` | REPLACE | 1344x768 | con_pantalla | `Assets/Sprites/PlayerAvatar.png` |
| `ui_menu_bg_01.png` | REPLACE | 1087x1928 | con_pantalla | `Assets/Sprites/BG.jpeg` |
| `ui_menu_bg_panel_01.png` | NEW | 1024x813 | GENERATED | `(nuevo)` |
| `ui_menu_btn_back_01.png` | REPLACE | 28x29 | con_pantalla | `Assets/Sprites/Btn_Back.png` |
| `ui_menu_btn_ballpass_01.png` | REPLACE | 60x44 | sin_pantalla | `Assets/Sprites/Ballpass.png` (retirada: MainMenu usa `ui_mainmenu_btn_ballpass_01.png`) |
| `ui_menu_btn_close_01.png` | REPLACE | 24x24 | sin_pantalla | `Assets/Sprites/Close_Button.png` (retirada: Configuracion usa `ui_config_*`) |
| `ui_menu_btn_friends_01.png` | REPLACE | 48x48 | sin_pantalla | `Assets/Sprites/Btn_Friends.png` (retirada: PowerUpsSelectorPanel.prefab usa built-in UISprite 10907 en las pills Listo/Volver) |
| `ui_menu_btn_help_01.png` | REPLACE | 28x28 | con_pantalla | `Assets/Sprites/Btn_Help.png` |
| `ui_menu_btn_home_01.png` | REPLACE | 60x44 | con_pantalla | `Assets/Sprites/Home.png` |
| `ui_menu_btn_play_normal_01.png` | REPLACE | 140x48 | sin_pantalla | `Assets/Sprites/Btn_Play.png` (retirada: MainMenu usa `ui_mainmenu_btn_play_01.png`) |
| `ui_menu_btn_play_pressed_01.png` | NEW | 140x48 | GENERATED | `(nuevo)` |
| `ui_menu_btn_store_01.png` | REPLACE | 60x44 | sin_pantalla | `Assets/Sprites/Store.png` (retirada: MainMenu usa `ui_mainmenu_btn_shop_01.png`) |
| `ui_menu_icon_vs_01.png` | REPLACE | 31x18 | con_pantalla | `Assets/Sprites/VS.png` |
| `ui_menu_panel_profile_01.png` | REPLACE | 1920x1080 | con_pantalla | `Assets/Sprites/Heroes/BGProfile.png` |
| `ui_menu_picture_profile_01.png` | REPLACE | 48x48 | con_pantalla | `Assets/Sprites/PictureProfile.png` |
| `ui_menu_rules_illustration_01.png` | REPLACE | 1024x1024 | con_pantalla | `Assets/Sprites/profileRules.png` |
| `ui_menu_tab_powerups_active_01.png` | REPLACE | 165x36 | con_pantalla | `Assets/Sprites/PowerUpsClicked.png` |
| `ui_menu_tab_powerups_normal_01.png` | REPLACE | 165x36 | con_pantalla | `Assets/Sprites/PowerUpsNormal.png` |
| `ui_menu_tab_rules_active_01.png` | REPLACE | 165x36 | con_pantalla | `Assets/Sprites/RulesClicked.png` |
| `ui_menu_tab_rules_normal_01.png` | REPLACE | 165x36 | con_pantalla | `Assets/Sprites/RulesNormal.png` |
| `ui_pass_banner_01.png` | REPLACE | 2048x1596 | sin_pantalla | `Assets/Sprites/ballpassBanner.png` (retirada: BallPass usa `ui_ballpass_title_01.png`) |
| `ui_pass_btn_return_01.png` | REPLACE | 200x35 | sin_pantalla | `Assets/Sprites/Btn_Return.png` (retirada: BallPass usa `ui_ballpass_btn_01.png`) |
| `ui_pass_icon_pass_01.png` | REPLACE | 129x73 | sin_pantalla | `Assets/Sprites/Pase.png` (retirada: BallPass usa `ui_ballpass_tabs_01.png`) |
| `ui_pass_reward_avatar_01.png` | REPLACE | 2048x2048 | con_pantalla | `Assets/Sprites/BALLPASS/BALLPASS4.png` |
| `ui_pass_reward_avatar_02.png` | REPLACE | 1028x2048 | con_pantalla | `Assets/Sprites/BALLPASS/BALLPASS5.png` |
| `ui_pass_reward_background_01.png` | REPLACE | 2048x831 | con_pantalla | `Assets/Sprites/BALLPASS/BALLPASS3.png` |
| `ui_pass_reward_background_02.png` | REPLACE | 2048x831 | con_pantalla | `Assets/Sprites/BALLPASS/BALLPASS7.png` |
| `ui_pass_reward_gold_01.png` | REPLACE | 1550x1028 | con_pantalla | `Assets/Sprites/BALLPASS/BALLPASS1.png` |
| `ui_pass_reward_picture_01.png` | REPLACE | 1578x1578 | con_pantalla | `Assets/Sprites/BALLPASS/BALLPASS0.png` |
| `ui_pass_reward_picture_02.png` | REPLACE | 1571x1571 | con_pantalla | `Assets/Sprites/BALLPASS/BALLPASS2.png` |
| `ui_pass_separator_level_01.png` | REPLACE | 360x29 | sin_pantalla | `Assets/Sprites/Separador_ballpass_levels.png` (retirada: BallPass usa `ui_ballpassreward_*`) |
| `ui_pass_separator_page_01.png` | REPLACE | 360x8 | sin_pantalla | `Assets/Sprites/Separador_ballpass.png` (retirada: BallPass usa `ui_ballpass_island_01.png`) |
| `ui_pass_state_check_01.png` | REPLACE | 23x26 | sin_pantalla | `Assets/Sprites/Check.png` (retirada: BallPass usa `ui_ballpassreward_*`) |
| `ui_pass_state_lock_01.png` | REPLACE | 23x26 | sin_pantalla | `Assets/Sprites/CheckLock.png` |
| `ui_result_lose_01.png` | REPLACE | 360x800 | sin_pantalla | `Assets/Sprites/GameOver.png` (retirada: Defeat usa `ui_defeat_*`) |
| `ui_result_win_01.png` | REPLACE | 360x800 | sin_pantalla | `Assets/Sprites/YouWin.png` (retirada: Victory usa `ui_victory_*`) |
| `ui_store_placeholder_01.png` | REPLACE | 176x189 | sin_pantalla | `Assets/StoreExample.png` (retirada: Store usa prefab built-ins) |
| `ui_tutorial_btn_continue_normal_01.png` | NEW | 280x84 | GENERATED | `(nuevo)` |
| `ui_tutorial_btn_continue_pressed_01.png` | NEW | 280x84 | GENERATED | `(nuevo)` |
| `ui_tutorial_btn_retry_normal_01.png` | NEW | 220x64 | GENERATED | `(nuevo)` |
| `ui_tutorial_btn_retry_pressed_01.png` | NEW | 220x64 | GENERATED | `(nuevo)` |
| `ui_tutorial_btn_skip_normal_01.png` | NEW | 120x56 | GENERATED | `(nuevo)` |
| `ui_tutorial_btn_skip_pressed_01.png` | NEW | 120x56 | GENERATED | `(nuevo)` |
| `ui_tutorial_bubble_body_01.png` | NEW | 400x520 | GENERATED | `(nuevo)` |
| `ui_tutorial_bubble_tail_left_01.png` | NEW | - | BLOCKED_PX | `(nuevo)` |
| `ui_tutorial_caption_pill_01.png` | NEW | - | BLOCKED_PX | `(nuevo)` |
| `ui_tutorial_dim_01.png` | NEW | 4x4 | GENERATED | `(nuevo)` |
| `ui_tutorial_hand_point_left_01.png` | NEW | 160x200 | GENERATED | `(nuevo)` |
| `ui_tutorial_hand_point_right_01.png` | NEW | 160x200 | GENERATED | `(nuevo)` |
| `ui_tutorial_hand_tap_01.png` | NEW | 160x200 | GENERATED | `(nuevo)` |
| `ui_tutorial_hand_tap_02.png` | NEW | 160x200 | GENERATED | `(nuevo)` |
| `ui_tutorial_hand_tap_03.png` | NEW | 160x200 | GENERATED | `(nuevo)` |
| `ui_tutorial_icon_danger_01.png` | NEW | 48x48 | GENERATED | `(nuevo)` |
| `ui_tutorial_icon_star_01.png` | NEW | 64x64 | GENERATED | `(nuevo)` |
| `ui_tutorial_panel_retry_01.png` | NEW | 780x420 | GENERATED | `(nuevo)` |
| `ui_tutorial_spotlight_fill_01.png` | NEW | 512x512 | BLOCKED_BY_DESIGN | `(nuevo)` |
| `ui_tutorial_spotlight_ring_01.png` | NEW | 512x512 | GENERATED | `(nuevo)` |
| `ui_tutorial_step_dot_active_01.png` | NEW | 28x28 | GENERATED | `(nuevo)` |
| `ui_tutorial_step_dot_done_01.png` | NEW | 28x28 | GENERATED | `(nuevo)` |
| `ui_tutorial_step_dot_normal_01.png` | NEW | 28x28 | GENERATED | `(nuevo)` |

### 2.2 `game` — 14 piezas

| Pieza | Tipo | px entrega | Estado | Archivo origen |
|---|---|---|---|---|
| `game_board_arrow_shadow_01.png` | REPLACE | 59x172 | con_pantalla | `Assets/Sprites/V3_images/sombra flechita 1.png` |
| `game_board_arrow_shadow_02.png` | REPLACE | 59x172 | con_pantalla | `Assets/Sprites/V3_images/sombra flechita 2.png` |
| `game_board_arrow_swap_01.png` | REPLACE | 29x142 | con_pantalla | `Assets/Sprites/V3_images/flechita 11.png` |
| `game_board_arrow_swap_alt_01.png` | REPLACE | 29x142 | con_pantalla | `Assets/Sprites/V3_images/flechita 2.png` |
| `game_board_backdrop_01.png` | REPLACE | 921x2048 | con_pantalla | `Assets/Sprites/Matchballance.jpg` |
| `game_board_balance_bar_left_01.png` | REPLACE | 9x134 | con_pantalla | `Assets/Sprites/V3_images/balanza 2.png` |
| `game_board_balance_bar_right_01.png` | REPLACE | 223x109 | con_pantalla | `Assets/Sprites/V3_images/balanza 3.png` |
| `game_board_balance_base_01.png` | REPLACE | 305x118 | sin_pantalla | `Assets/Sprites/V3_images/balanza 1.png` |
| `game_board_line_01.png` | REPLACE | 305x10 | con_pantalla | `Assets/Sprites/V3_images/LineaBalanza.png` |
| `game_board_line_shadow_01.png` | REPLACE | 352x54 | con_pantalla | `Assets/Sprites/V3_images/LineaBalanzaSombra.png` |
| `game_board_shadow_long_01.png` | REPLACE | 352x164 | sin_pantalla | `Assets/Sprites/V3_images/sombra 1.png` |
| `game_board_shadow_mid_01.png` | REPLACE | 276x170 | con_pantalla | `Assets/Sprites/V3_images/sombra 2.png` |
| `game_board_shadow_short_01.png` | REPLACE | 266x152 | con_pantalla | `Assets/Sprites/V3_images/sombra 3.png` |
| `game_board_zone_veil_01.png` | NEW | 4x4 | GENERATED | `(nuevo)` |

### 2.3 `ball` — 15 piezas

| Pieza | Tipo | px entrega | Estado | Archivo origen |
|---|---|---|---|---|
| `ball_normal_blue_01.png` | REPLACE | 417x416 | con_pantalla | `Assets/Sprites/ball_blue.png` |
| `ball_normal_green_01.png` | REPLACE | 417x417 | con_pantalla | `Assets/Sprites/ball_green.png` |
| `ball_normal_orange_01.png` | REPLACE | 416x416 | con_pantalla | `Assets/Sprites/ball_orange.png` |
| `ball_normal_purple_01.png` | REPLACE | 416x416 | con_pantalla | `Assets/Sprites/ball_violet.png` |
| `ball_normal_red_01.png` | REPLACE | 416x416 | con_pantalla | `Assets/Sprites/ball_red.png` |
| `ball_normal_yellow_01.png` | REPLACE | 417x417 | con_pantalla | `Assets/Sprites/bola amarilla.png` |
| `ball_power_ice_01.png` | REPLACE | 192x197 | con_pantalla | `Assets/Sprites/BALLPASS/BOLAS GIF/BOLAS ESPECIALES.png` |
| `ball_power_joker_01.png` | REPLACE | 206x204 | con_pantalla | `Assets/Sprites/BALLPASS/BOLAS GIF/BOLAS ESPECIALES1.png` |
| `ball_power_lead_01.png` | REPLACE | 191x191 | con_pantalla | `Assets/Sprites/BALLPASS/BOLAS GIF/BOLAS ESPECIALES2.png` |
| `ball_power_ray_01.png` | REPLACE | 192x192 | con_pantalla | `Assets/Sprites/BALLPASS/BOLAS GIF/BOLAS ESPECIALES3.png` |
| `ball_power_shell_01.png` | REPLACE | 192x192 | con_pantalla | `Assets/Sprites/BALLPASS/BOLAS GIF/BOLAS ESPECIALES7.png` |
| `ball_shadow_01.png` | REPLACE | 169x169 | con_pantalla | `Assets/Sprites/sombra.png` |
| `ball_state_frozen_01.png` | REPLACE | 1024x1024 | con_pantalla | `Assets/Sprites/iceBall.png` |
| `ball_state_matched_01.png` | NEW | 96x96 | GENERATED | `(nuevo)` |
| `ball_state_selected_ring_01.png` | NEW | 480x480 | GENERATED | `(nuevo)` |

### 2.4 `hero` — 7 piezas

| Pieza | Tipo | px entrega | Estado | Archivo origen |
|---|---|---|---|---|
| `hero_dialog_bg_01.png` | REPLACE | 1344x768 | con_pantalla | `Assets/Sprites/Heroes/conversacion_bg_1.png` |
| `hero_rojo_banner_01.png` | REPLACE | 1344x768 | con_pantalla | `Assets/Sprites/Heroes/HeroeRojo.png` |
| `hero_rojo_portrait_angry_01.png` | REPLACE | 1024x1024 | con_pantalla | `Assets/Sprites/Heroes/rojo_enojo.png` |
| `hero_rojo_portrait_determined_01.png` | REPLACE | 1024x1024 | con_pantalla | `Assets/Sprites/Heroes/rojo_determinacion.png` |
| `hero_rojo_portrait_happy_01.png` | REPLACE | 1024x1024 | con_pantalla | `Assets/Sprites/Heroes/rojo_alegre.png` |
| `hero_rojo_portrait_idle_01.png` | REPLACE | 1024x1024 | con_pantalla | `Assets/Sprites/Heroes/rojo_idle.png` |
| `hero_rojo_portrait_surprised_01.png` | REPLACE | 1024x1024 | con_pantalla | `Assets/Sprites/Heroes/rojo_sorpresa.png` |

## 3. Duplicados exactos (mismo sha256)

| # | Roles | Bytes | Diagnóstico |
|---|---|---|---|
| 1 | `ui_hud_btn_powerup_slot_normal_01.png`, `ui_menu_tab_powerups_normal_01.png` | `2b4849acf972…` | mismo archivo, dos roles — **reuso legítimo** (0 archivos ahorrados) |
| 2 | `ui_hud_btn_powerup_slot_active_01.png`, `ui_menu_tab_powerups_active_01.png` | `59b1d7e87f6c…` | mismo archivo, dos roles — **reuso legítimo** (0 archivos ahorrados) |
| 3 | `ui_tutorial_dim_01.png`, `game_board_zone_veil_01.png` | `84595179392c…` | 2 archivos distintos con los mismos bytes — **candidato a fusión** |
| 4 | `ui_hud_avatar_frame_player_01.png`, `ui_hud_avatar_frame_ai_01.png` | `27f70f7c6edd…` | 2 archivos distintos con los mismos bytes — **candidato a fusión** |
| 5 | `ui_common_btn_primary_pressed_01.png`, `ui_common_btn_primary_disabled_01.png` | `deb6f37a93c5…` | 2 archivos distintos con los mismos bytes — **candidato a fusión** |

**Decisión por grupo**

- `Assets/Sprites/PowerUpsNormal.png` sirve a 2 roles (`ui_hud_btn_powerup_slot_normal_01.png`, `ui_menu_tab_powerups_normal_01.png`). **Reuso legítimo**: un archivo, dos pantallas. No reduce el conteo; diferenciarlas lo *aumentaría*.
- `Assets/Sprites/PowerUpsClicked.png` sirve a 2 roles (`ui_hud_btn_powerup_slot_active_01.png`, `ui_menu_tab_powerups_active_01.png`). **Reuso legítimo**: un archivo, dos pantallas. No reduce el conteo; diferenciarlas lo *aumentaría*.
- `ui_tutorial_dim_01.png` y `game_board_zone_veil_01.png`: Velos de 4×4. Por design D3 **es intencional** que compartan dibujo (un rectángulo negro estirado). No ahorra archivos salvo que el arte final los diferencie; si no, pueden ser **una sola pieza con dos roles**.
- `ui_hud_avatar_frame_player_01.png` y `ui_hud_avatar_frame_ai_01.png`: **Defecto de generación**: un frame de avatar *player* y uno de *AI* no deberían ser el mismo dibujo. No fusionar sin decisión de diseño: o se diferencian (2 archivos) o se acepta que son iguales (1).
- `ui_common_btn_primary_pressed_01.png` y `ui_common_btn_primary_disabled_01.png`: **Defecto de generación**: `pressed` y `disabled` son estados distintos; que tengan los mismos bytes deja al jugador sin señal visual de por qué el botón no responde. Se arregla el generador, no se fusiona.

## 4. Grupos de estado (la palanca real)

| Base | Variantes | Archivos hoy | Archivos si van por tinte |
|---|---|---|---|
| `ui_common_btn_primary_*_01.png` | normal, pressed, disabled | 3 | 1 |
| `ui_hud_btn_powerup_slot_*_01.png` | normal, active | 2 | 1 |
| `ui_hud_btn_settings_*_01.png` | normal, pressed | 2 | 1 |
| `ui_menu_btn_play_*_01.png` | normal, pressed | 2 | 1 |
| `ui_menu_tab_powerups_*_01.png` | normal, active | 2 | 1 |
| `ui_menu_tab_rules_*_01.png` | normal, active | 2 | 1 |
| `ui_tutorial_btn_continue_*_01.png` | normal, pressed | 2 | 1 |
| `ui_tutorial_btn_retry_*_01.png` | normal, pressed | 2 | 1 |
| `ui_tutorial_btn_skip_*_01.png` | normal, pressed | 2 | 1 |
| `ui_tutorial_step_dot_*_01.png` | normal, active, done | 3 | 1 |

Total: **22 archivos → 10 bases**, ahorro **12**.

**Tradeoff, no es gratis**: pasar estados a tinte revierte la decisión `APW-4b` de `placeholders-arte-v2` (SpriteSwap),
y en ese change ya se midió el costo: los Selectables con `m_Transition: 2` **pierden todo** el feedback de tinte.
O sea: o tenés sprite por estado, o tenés tinte por estado. No ambos.

## 5. Escenarios de reducción

| Escenario | Archivos | Qué se hace | Riesgo |
|---|---|---|---|
| **A — Conservador** | **120** | La lista tal cual. Cero fusiones. | Ninguno |
| **B — Medio** | **117** | Fusionar los 3 pares de bytes idénticos (6 archivos → 3) | Pierde diferenciación intencional (avatar player/npc, pressed/disabled) |
| **C — Agresivo** | **108** | Estados por tinte en los 10 grupos (22 archivos → 10) | Revierte APW-4b; el press deja de tener arte propio |
| **B+C combinados** | **106** | Ambas cosas | Se solapan en el grupo `btn_primary` (1 par ya absorbido por el estado) |

## 6. Lo que NO se puede reducir

- **9-slice**: los frames y botones con `spriteBorder` ≠ 0 necesitan su propio archivo (13 de 86). Recortar los convierte en rectángulos estirados.
- **Mundo (`ball_*`)**: las bolas miden 416/417 px = 4.16 u; cambiar px rompe el alineado con los 33 slots y los `BoxCollider2D`.
- **`flat4` de 4×4** (`dim`, `zone_veil`): son velos; el mismo archivo sirve a dos roles y no hay nada que reducir.
- **Bloqueadas (3)**: no tienen PNG. No cuentan como archivo, cuentan como decisión pendiente.

## 6b. Fuera de este inventario

Este documento cubre **las 122 del contrato §9**. Hay arte en el proyecto que el contrato no enumera y que igual se dibuja en pantalla:

- Hojas maestras y material fuente (`BALLPASS.png` 6835×2664, `PRUEBA.png` 4266×4267): §4 prohíbe entregar maestros, pero hoy existen en el repo.
- Packs de terceros (kenney, efectos): no son arte propio, no se reemplazan.
- `Assets/Art/AppIcon/*`: íconos de app, fuera del pipeline de sprites.

Si el cambio de gráficos incluye esos, **es otro inventario**: este no los puede contar sin mentir.

## 7. Cómo se mantiene esto vivo

```bash
python tools/art/audit_art_manifest.py --capture-provenance   # baseline (solo una vez)
python tools/art/check_placeholders.py --check                # cohorte y estados
python tools/art/check_placeholder_wiring.py --require-captures --diff <base>
```

Cualquier pieza nueva tiene que entrar por §9 y por el mapa; este inventario se regenera desde esos dos archivos, nunca a mano.
