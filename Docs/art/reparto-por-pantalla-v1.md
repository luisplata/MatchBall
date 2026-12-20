# Reparto por pantalla — Layer vs SVG

Regla aplicada: **SVG** para cromo mecánico (geometría, 9-slice, alfa, tamaños chicos).
**Layer** para ilustración (fondo, personaje, bola, resultado). `revisar` = la pieza tiene
señales de las dos, se decide a mano.

Costo Layer estimado: **6 CU por pieza** (una corrida = 4 variantes).

## Comunes (botones/paneles) — 11 piezas

**Layer:** 0 · **SVG:** 11 · **Revisar:** 0 · **Costo Layer:** 0 CU

| Pieza | px | Ruta |
|---|---|---|
| `ui_common_btn_large_01.png` | 360x67 | SVG |
| `ui_common_btn_primary_disabled_01.png` | 124x25 | SVG |
| `ui_common_btn_primary_normal_01.png` | 124x25 | SVG |
| `ui_common_btn_primary_pressed_01.png` | 124x25 | SVG |
| `ui_common_card_01.png` | 152x206 | SVG |
| `ui_common_divider_01.png` | 43x455 | SVG |
| `ui_common_loader_01.png` | 180x180 | SVG |
| `ui_common_logo_game_01.png` | 340x63 | SVG |
| `ui_common_logo_title_01.png` | 1399x208 | SVG |
| `ui_common_panel_container_01.png` | 248x194 | SVG |
| `ui_common_panel_subcontainer_01.png` | 312x197 | SVG |

## Menu principal — 21 piezas

**Layer:** 6 · **SVG:** 15 · **Revisar:** 0 · **Costo Layer:** 36 CU

| Pieza | px | Ruta |
|---|---|---|
| `ui_menu_avatar_npc_01.png` | 1024x1024 | Layer |
| `ui_menu_avatar_player_01.png` | 1344x768 | Layer |
| `ui_menu_bg_01.png` | 1087x1928 | Layer |
| `ui_menu_bg_panel_01.png` | 1024x813 | Layer |
| `ui_menu_btn_back_01.png` | 28x29 | SVG |
| `ui_menu_btn_ballpass_01.png` | 60x44 | SVG |
| `ui_menu_btn_close_01.png` | 24x24 | SVG |
| `ui_menu_btn_friends_01.png` | 48x48 | SVG (retirada: PowerUpsSelectorPanel.prefab usa el built-in UISprite 10907 en las pills Listo/Volver) |
| `ui_menu_btn_help_01.png` | 28x28 | SVG |
| `ui_menu_btn_home_01.png` | 60x44 | SVG |
| `ui_menu_btn_play_normal_01.png` | 140x48 | SVG |
| `ui_menu_btn_play_pressed_01.png` | 140x48 | SVG |
| `ui_menu_btn_store_01.png` | 60x44 | SVG |
| `ui_menu_icon_vs_01.png` | 31x18 | SVG |
| `ui_menu_panel_profile_01.png` | 1920x1080 | SVG |
| `ui_menu_picture_profile_01.png` | 48x48 | Layer |
| `ui_menu_rules_illustration_01.png` | 1024x1024 | Layer |
| `ui_menu_tab_powerups_active_01.png` | 165x36 | SVG |
| `ui_menu_tab_powerups_normal_01.png` | 165x36 | SVG |
| `ui_menu_tab_rules_active_01.png` | 165x36 | SVG |
| `ui_menu_tab_rules_normal_01.png` | 165x36 | SVG |

## Login — 1 piezas

**Layer:** 1 · **SVG:** 0 · **Revisar:** 0 · **Costo Layer:** 6 CU

| Pieza | px | Ruta |
|---|---|---|
| `ui_login_bg_01.png` | 1024x1024 | Layer |

## Matching — 1 piezas

**Layer:** 1 · **SVG:** 0 · **Revisar:** 0 · **Costo Layer:** 6 CU

| Pieza | px | Ruta |
|---|---|---|
| `ui_matching_bg_01.png` | 2048x2048 | Layer |

## HUD de partida — 12 piezas

**Layer:** 0 · **SVG:** 12 · **Revisar:** 0 · **Costo Layer:** 0 CU

| Pieza | px | Ruta |
|---|---|---|
| `ui_hud_avatar_frame_ai_01.png` | 160x160 | SVG |
| `ui_hud_avatar_frame_player_01.png` | 160x160 | SVG |
| `ui_hud_btn_powerup_slot_active_01.png` | 165x36 | SVG |
| `ui_hud_btn_powerup_slot_normal_01.png` | 165x36 | SVG |
| `ui_hud_btn_settings_normal_01.png` | 28x28 | SVG |
| `ui_hud_btn_settings_pressed_01.png` | 28x28 | SVG |
| `ui_hud_counter_pill_01.png` | 46x22 | SVG |
| `ui_hud_icon_coin_01.png` | 28x28 | SVG |
| `ui_hud_icon_cups_01.png` | 72x40 | SVG |
| `ui_hud_panel_player_01.png` | 600x96 | SVG |
| `ui_hud_score_pill_ai_01.png` | 220x72 | SVG |
| `ui_hud_score_pill_player_01.png` | 220x72 | SVG |

## Tablero / gameplay — 14 piezas

**Layer:** 1 · **SVG:** 13 · **Revisar:** 0 · **Costo Layer:** 6 CU

| Pieza | px | Ruta |
|---|---|---|
| `game_board_arrow_shadow_01.png` | 59x172 | SVG |
| `game_board_arrow_shadow_02.png` | 59x172 | SVG |
| `game_board_arrow_swap_01.png` | 29x142 | SVG |
| `game_board_arrow_swap_alt_01.png` | 29x142 | SVG |
| `game_board_backdrop_01.png` | 921x2048 | Layer |
| `game_board_balance_bar_left_01.png` | 9x134 | SVG |
| `game_board_balance_bar_right_01.png` | 223x109 | SVG |
| `game_board_balance_base_01.png` | 305x118 | SVG |
| `game_board_line_01.png` | 305x10 | SVG |
| `game_board_line_shadow_01.png` | 352x54 | SVG |
| `game_board_shadow_long_01.png` | 352x164 | SVG |
| `game_board_shadow_mid_01.png` | 276x170 | SVG |
| `game_board_shadow_short_01.png` | 266x152 | SVG |
| `game_board_zone_veil_01.png` | 4x4 | SVG |

## Bolas — 15 piezas

**Layer:** 15 · **SVG:** 0 · **Revisar:** 0 · **Costo Layer:** 90 CU

| Pieza | px | Ruta |
|---|---|---|
| `ball_normal_blue_01.png` | 417x416 | Layer |
| `ball_normal_green_01.png` | 417x417 | Layer |
| `ball_normal_orange_01.png` | 416x416 | Layer |
| `ball_normal_purple_01.png` | 416x416 | Layer |
| `ball_normal_red_01.png` | 416x416 | Layer |
| `ball_normal_yellow_01.png` | 417x417 | Layer |
| `ball_power_ice_01.png` | 192x197 | Layer |
| `ball_power_joker_01.png` | 206x204 | Layer |
| `ball_power_lead_01.png` | 191x191 | Layer |
| `ball_power_ray_01.png` | 192x192 | Layer |
| `ball_power_shell_01.png` | 192x192 | Layer |
| `ball_shadow_01.png` | 169x169 | Layer |
| `ball_state_frozen_01.png` | 1024x1024 | Layer |
| `ball_state_matched_01.png` | 96x96 | Layer |
| `ball_state_selected_ring_01.png` | 480x480 | Layer |

## Tutorial (onboarding) — 23 piezas

**Layer:** 5 · **SVG:** 18 · **Revisar:** 0 · **Costo Layer:** 30 CU

| Pieza | px | Ruta |
|---|---|---|
| `ui_tutorial_btn_continue_normal_01.png` | 280x84 | SVG |
| `ui_tutorial_btn_continue_pressed_01.png` | 280x84 | SVG |
| `ui_tutorial_btn_retry_normal_01.png` | 220x64 | SVG |
| `ui_tutorial_btn_retry_pressed_01.png` | 220x64 | SVG |
| `ui_tutorial_btn_skip_normal_01.png` | 120x56 | SVG |
| `ui_tutorial_btn_skip_pressed_01.png` | 120x56 | SVG |
| `ui_tutorial_bubble_body_01.png` | 400x520 | SVG |
| `ui_tutorial_bubble_tail_left_01.png` | - | SVG |
| `ui_tutorial_caption_pill_01.png` | - | SVG |
| `ui_tutorial_dim_01.png` | 4x4 | SVG |
| `ui_tutorial_hand_point_left_01.png` | 160x200 | Layer |
| `ui_tutorial_hand_point_right_01.png` | 160x200 | Layer |
| `ui_tutorial_hand_tap_01.png` | 160x200 | Layer |
| `ui_tutorial_hand_tap_02.png` | 160x200 | Layer |
| `ui_tutorial_hand_tap_03.png` | 160x200 | Layer |
| `ui_tutorial_icon_danger_01.png` | 48x48 | SVG |
| `ui_tutorial_icon_star_01.png` | 64x64 | SVG |
| `ui_tutorial_panel_retry_01.png` | 780x420 | SVG |
| `ui_tutorial_spotlight_fill_01.png` | 512x512 | SVG |
| `ui_tutorial_spotlight_ring_01.png` | 512x512 | SVG |
| `ui_tutorial_step_dot_active_01.png` | 28x28 | SVG |
| `ui_tutorial_step_dot_done_01.png` | 28x28 | SVG |
| `ui_tutorial_step_dot_normal_01.png` | 28x28 | SVG |

## Resultados (win/lose) — 2 piezas

**Layer:** 2 · **SVG:** 0 · **Revisar:** 0 · **Costo Layer:** 12 CU

| Pieza | px | Ruta |
|---|---|---|
| `ui_result_lose_01.png` | 360x800 | Layer |
| `ui_result_win_01.png` | 360x800 | Layer |

## BallPass — 14 piezas

**Layer:** 8 · **SVG:** 6 · **Revisar:** 0 · **Costo Layer:** 48 CU

| Pieza | px | Ruta |
|---|---|---|
| `ui_pass_banner_01.png` | 2048x1596 | Layer |
| `ui_pass_btn_return_01.png` | 200x35 | SVG |
| `ui_pass_icon_pass_01.png` | 129x73 | SVG |
| `ui_pass_reward_avatar_01.png` | 2048x2048 | Layer |
| `ui_pass_reward_avatar_02.png` | 1028x2048 | Layer |
| `ui_pass_reward_background_01.png` | 2048x831 | Layer |
| `ui_pass_reward_background_02.png` | 2048x831 | Layer |
| `ui_pass_reward_gold_01.png` | 1550x1028 | Layer |
| `ui_pass_reward_picture_01.png` | 1578x1578 | Layer |
| `ui_pass_reward_picture_02.png` | 1571x1571 | Layer |
| `ui_pass_separator_level_01.png` | 360x29 | SVG |
| `ui_pass_separator_page_01.png` | 360x8 | SVG |
| `ui_pass_state_check_01.png` | 23x26 | SVG |
| `ui_pass_state_lock_01.png` | 23x26 | SVG |

## Store — 1 piezas

**Layer:** 1 · **SVG:** 0 · **Revisar:** 0 · **Costo Layer:** 6 CU

| Pieza | px | Ruta |
|---|---|---|
| `ui_store_placeholder_01.png` | 176x189 | Layer |

## Heroes / dialogo — 7 piezas

**Layer:** 7 · **SVG:** 0 · **Revisar:** 0 · **Costo Layer:** 42 CU

| Pieza | px | Ruta |
|---|---|---|
| `hero_dialog_bg_01.png` | 1344x768 | Layer |
| `hero_rojo_banner_01.png` | 1344x768 | Layer |
| `hero_rojo_portrait_angry_01.png` | 1024x1024 | Layer |
| `hero_rojo_portrait_determined_01.png` | 1024x1024 | Layer |
| `hero_rojo_portrait_happy_01.png` | 1024x1024 | Layer |
| `hero_rojo_portrait_idle_01.png` | 1024x1024 | Layer |
| `hero_rojo_portrait_surprised_01.png` | 1024x1024 | Layer |

## Totales

- Layer: **47** piezas → **282 CU**
- SVG: **75** piezas → 0 CU
- Revisar: **0** piezas

## Por qué cada pantalla cae donde cae

| Pantalla | Razón |
|---|---|
| Comunes | Botones y paneles son 9-slice: el borde debe ser exacto. Layer no lo respeta. |
| Menu / Login / Matching / Store | Mezcla: los fondos son ilustración (Layer), todo el cromo es SVG. |
| HUD | Piezas de 23-29 px: el trazo de tinta no entra. Gramática de ícono propia. |
| Tablero | Flechas, sombras y líneas son geometría pura; la única ilustración es el backdrop. |
| Bolas | Son el corazón visual del juego: ilustración, pero de silueta simple y simétrica. |
| Tutorial | La burbuja y el velo son SVG; las manos y el spotlight son ilustración. |
| Resultados | Son pantallas enteras ilustradas: Layer, con texto encima. |
| BallPass | Fondos de recompensa ilustrados; separadores y estados, SVG. |
| Heroes | Retratos y banner: puro Layer. |
