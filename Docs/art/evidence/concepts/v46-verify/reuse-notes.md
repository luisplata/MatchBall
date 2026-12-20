# v46-verify — Matching en Unity (capturas reales verticales, kit v1.4)

- Cambio SDD: `matching-pve` (pantalla `matching`, escena `Assets/Scenes/Matching.unity`).
  Corrige el layout horizontal del change `matching` (v36/v37/v38-verify): Matching es PvE-only
  y se compone en **VERTICAL** segun `Docs/art/evidence/concepts/v13/matching.jpg`
  (referencia contractual, `reference.wave = "v13"`). Contrato: `Docs/art/screens/matching.md`.
  README con metodo, probes, negativos, limitaciones y regresiones:
  `Docs/art/verify/matching/README.md`.
- Capturas edit-mode (`UiScreenCapture`, 0 cambios de C#, kit v1.4 sin cambios): 1 estado
  (`matching_search`) x 3 tamanos (900x1900, 900x1600, 900x1950) = 3 baselines en
  `Docs/art/verify/matching/capture/`; frescas byte-identicas (diff 0.00%, 12/12 probes por
  tamano). Captura de Play (evidencia no gated, `Docs/art/verify/matching/play-smoke/`,
  900x1900): `01_matching.png` (pantalla vertical full-bleed con Panel activo y loader girado;
  canvas 900x1900 == pixelRect 900x1900, cam.rect 1x1 sin matte; auto-avance a Lobby).
- Copias JPG de esta wave (520 px de ancho, calidad 86):

| Archivo v46-verify | Origen | px | sha256 |
|---|---|---|---|
| `matching_search_900x1900.jpg` | baseline `matching_search_900x1900.png` (sha `632ff98f...`) | 520x1098 | `85755029a91eeb4faa0eba09da2e474a7664823a2714c37a731d4434637f4699` |
| `matching_search_900x1600.jpg` | baseline `matching_search_900x1600.png` (sha `4ec543f7...`) | 520x924 | `264255fab6a108135eff9b6cfb58c8ee188a036527b140ec9f090bfb0e317c45` |
| `matching_search_900x1950.jpg` | baseline `matching_search_900x1950.png` (sha `7fcb2c8d...`) | 520x1127 | `e3f66f125b03f2dcaeee4da6658454150fb7049838dd2d2798d74611a284d0ef` |
| `matching_play_smoke.jpg` | `play-smoke/01_matching.png` (sha `ebdbacf4...`) | 520x1098 | `1f61f8e157fd2647312e3045c269aeeb4a523dfbe58d99b255f1fa71b420a637` |

- Smoke Play: Editor en Play via prelude dev (`Tools/MatchBall/Dev/Play From Prelude` ->
  `DevGame` -> `Game` con servicios) -> `SceneManager.LoadScene("Matching")` en t~48.5. Panel
  inactivo (splash/interstitial) en t=48.64; `ShowLoadingIcon` (Panel activo) t=49.88; loader
  orbital `localEulerAngles.z` 174.7 -> 234.6 -> 293.3 -> 354.9 -> 53.5 -> 114.6 -> 173.4 ->
  235.4 (~60 grados cada 0.30 s = ~200 grados/s) centrado en su RT 230x230 en (0,0); loop
  cortado con rotacion congelada en 296.1 desde t=56.2; escena `Lobby` activa en t=58.27
  (auto-avance intacto, ~8.4 s desde Panel activo = loop + splash/transicion). Captura pedida
  en t=51.60. Consola durante Play: 2 x `Service Commander.ICommandQueue not found` (ruido
  conocido del prelude dev al cargar escenas directo, ajeno a este change, 0 C#) + warnings
  `MCP-FOR-UNITY: Suppressed duplicate command...`; sin otros errores. Salida: edit mode,
  `Matching.unity` dirty=False, `git status Assets/` sin cambios.
- Limitaciones declaradas: 0 C# (sin lock de orientacion: la pantalla vertical coincide con el
  default portrait del proyecto -> full-bleed sin banda), VS sin letras (pieza reusada
  `ui_matching_vs_01`), loader orbital 3-fold reusado en vez de la fila horizontal de dots del
  concepto, pill de cancelar decorativa (sin Button ni handler; `Match()` sin caller), TMP
  multilinea congela solo la primera linea en `expected_fields`, backdrop recortado
  lateralmente en 900x1900/900x1950 (84.4 / 98.4 px por lado), 3 piezas horizontales retiradas
  conservan sus bytes como historia (ORPHAN 23 sin cambios).
- No ejercitado (honesto): ruta Login -> MainMenu -> Play (`tutorialCompleted=true`) ->
  Matching (backend de login; se entro por prelude dev + load directo); interstitial real de
  ads (stub del prelude); tap en la pill de cancelar (no tiene handler); orientacion fisica de
  dispositivo; paso posterior Lobby -> Game no forzado en esta corrida.
- Pagina de revision: <https://luisplata.github.io/MatchBall/v46-verify/index.html>. Waves
  previas del change: <https://luisplata.github.io/MatchBall/v45/index.html> (produccion) y
  v36/v37/v38-verify (historia horizontal).
