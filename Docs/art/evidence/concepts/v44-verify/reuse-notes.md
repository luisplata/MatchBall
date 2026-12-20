# v44-verify — Lobby en Unity (capturas reales horizontales, kit v1.4)

- Cambio SDD: `lobby` (pantalla `lobby`, escena `Assets/Scenes/Lobby.unity` + instancia embebida
  `7700000300` del selector compartido `PowerUpsSelectorPanel.prefab`, no modificado). Contrato:
  `Docs/art/screens/lobby.md`. README con metodo, probes, negativos, limitaciones y regresiones:
  `Docs/art/verify/lobby/README.md`.
- Capturas edit-mode (`UiScreenCapture`, 0 cambios de C#, kit v1.4): 2 estados
  (`lobby_profile`, `lobby_countdown`) x 3 tamanos (1900x900, 1600x900, 1950x900) = 6
  baselines en `Docs/art/verify/lobby/capture/`; frescas byte-identicas (diff 0.00%, 16/16
  probes por tamano).
- Capturas de Play (evidencia no gated, `Docs/art/verify/lobby/play-smoke/`, 900x1900):
  `01_profile.png` (fase de perfiles: ShowProfile alpha 1.00, cards 400x500 en x +-520 con
  avatares plasma 180x180, "Player"/"NPC" 40pt, VS 190x190 con "Vs" 80pt, rail/fill 0.65
  authored), `02_selector.png` (fase selector: ShowProfile oculto, prefab alpha 1.00, Page
  1900x900, H1 "Elegí tus power-ups" 46pt sobre la placa junto al logo, 4 tiles 240x330 en una
  fila con x3/x3/x3/x2, Confirm/Cancel inactivos, slider 0.115), `03_selector_fill.png` (mismo
  estado con slider 0.809 y fill 453u). Auto-avance Lobby -> Game verificado (sin intervencion).
- Copias JPG de esta wave (520 px de ancho, calidad 86):

| Archivo v44-verify | Origen | px |
|---|---|---|
| `lobby_profile_1900x900.jpg` | baseline `lobby_profile_1900x900.png` | 520x246 |
| `lobby_profile_1600x900.jpg` | baseline `lobby_profile_1600x900.png` | 520x292 |
| `lobby_profile_1950x900.jpg` | baseline `lobby_profile_1950x900.png` | 520x240 |
| `lobby_countdown_1900x900.jpg` | baseline `lobby_countdown_1900x900.png` | 520x246 |
| `lobby_countdown_1600x900.jpg` | baseline `lobby_countdown_1600x900.png` | 520x292 |
| `lobby_countdown_1950x900.jpg` | baseline `lobby_countdown_1950x900.png` | 520x240 |
| `lobby_play_profile.jpg` | `play-smoke/01_profile.png` | 520x1098 |
| `lobby_play_selector.jpg` | `play-smoke/02_selector.png` | 520x1098 |
| `lobby_play_selector_fill.jpg` | `play-smoke/03_selector_fill.png` | 520x1098 |

- Smoke Play: Editor en Play via prelude dev (`Game.unity` -> `DevGame`) -> `LoadScene("Lobby")`;
  timeScale 0.25/0 para congelar y capturar por fase (reanudado a 1 para el auto-avance). La
  ventana real sin congelar (pasada 1) paso de Lobby a Game en ~11-13 s (~5 s perfiles + ~5 s
  selector/countdown). Consola durante Play: 4 x `Service Commander.ICommandQueue not found`
  (prelude dev al cargar Lobby directo; ya observado en powerups, ajeno a este change).
- Limitaciones declaradas: 0 C# (sin lock de orientacion; banda 19:9 centrada en vista
  portrait), interior del selector no capturable en edit-mode (prefab ungated, cubierto por
  invariantes + smoke), slider 0.65 authored visible durante la fase de perfiles en runtime,
  ready pill decorativa (sin boton Listo), sin stat rows, fill en `sprite_fields` (sliced),
  Viewport de ShowProfile full-stretch (desviacion necesaria), retiro v1 NINGUNO (ORPHAN 23).
