# v41-verify — Power-ups en Unity (capturas reales horizontales, kit v1.4)

- Cambio SDD: `powerups` (pantalla `powerups`, escena `Assets/Scenes/PvPPowerUps.unity` +
  prefabs `PowerUpsSelectorPanel.prefab` / `PowerUpSelector.prefab`). Contrato:
  `Docs/art/screens/powerups.md`. README con metodo, probes, negativos, limitaciones y
  regresiones: `Docs/art/verify/powerups/README.md`.
- Capturas edit-mode (`UiScreenCapture`, 0 cambios de C#, kit v1.4): 2 estados
  (`powerups_profile`, `powerups_selector`) x 3 tamanos (1900x900, 1600x900, 1950x900) = 6
  baselines en `Docs/art/verify/powerups/capture/`; frescas byte-identicas (diff 0.00%,
  11/11 probes por tamano).
- Capturas de Play (evidencia no gated, `Docs/art/verify/powerups/play-smoke/`, 900x1900):
  `01_profile.png` (perfil VS en runtime), `02_selector.png` (selector con H1 + 4 tiles +
  pills), `03_tile_deselected.png` (toggle de seleccion en tile 0), `04_lobby_interim.png`
  (Lobby con el prefab heredado en canvas portrait 900x1900, recorte interino).
- Copias JPG de esta wave (520 px de ancho, calidad 86):

| Archivo v41-verify | Origen | px |
|---|---|---|
| `powerups_profile_1900x900.jpg` | baseline `powerups_profile_1900x900.png` | 520x246 |
| `powerups_profile_1600x900.jpg` | baseline `powerups_profile_1600x900.png` | 520x292 |
| `powerups_profile_1950x900.jpg` | baseline `powerups_profile_1950x900.png` | 520x240 |
| `powerups_selector_1900x900.jpg` | baseline `powerups_selector_1900x900.png` | 520x246 |
| `powerups_selector_1600x900.jpg` | baseline `powerups_selector_1600x900.png` | 520x292 |
| `powerups_selector_1950x900.jpg` | baseline `powerups_selector_1950x900.png` | 520x240 |
| `powerups_play_profile.jpg` | `play-smoke/01_profile.png` | 520x1098 |
| `powerups_play_selector.jpg` | `play-smoke/02_selector.png` | 520x1098 |
| `powerups_play_tile_deselected.jpg` | `play-smoke/03_tile_deselected.png` | 520x1098 |
| `powerups_play_lobby_interim.jpg` | `play-smoke/04_lobby_interim.png` | 520x1098 |

- Smoke Play: Editor en Play via prelude dev (`DevGame`) -> `LoadScene("PvPPowerUps")`; la
  ventana de perfil (1.2 s) se verifico por estado y la captura se tomo re-mostrando
  `ShowProfileInLobby.ShowProfile()`; Listo -> Game y Volver -> MainMenu verificados; Lobby
  muestra el estado interino (consola: 1 excepcion `Service Commander.ICommandQueue not found`
  del prelude dev al cargar Lobby directo, ajena a este change).
- Limitaciones declaradas: 0 C# (sin lock de orientacion; banda 19:9 centrada en vista
  portrait), interior del selector no capturable en edit-mode (prefab ungated, cubierto por
  invariantes + smoke), 4 cartas vs 5 del concepto (shell no configurado), Lobby interino,
  fila de tiles alineada arriba (centro y 65), TitlePlate antes del prefab.
