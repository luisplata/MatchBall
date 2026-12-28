# cliente_mb — arte del cliente MB (2026-12-28)

Arte entregada por el cliente en la carpeta `MB/LOGO` (`C:\Users\luis_\Downloads\MB\LOGO`), para
reemplazar el logo y el personaje de **MainMenu** (`ui_mainmenu_logo_01` y `ui_mainmenu_card_01`).

| Archivo | Origen (entrega) | Tamano / alfa | Uso |
|---|---|---|---|
| `mascota_1986x1984.png` | `MB/LOGO/1798487713716.png` (copia byte-identica) | 1986x1984 RGBA, alpha (0..255) | original crudo del personaje (mascota cyan con cuernos, capucha violeta y zapatillas) |
| `mascota_recorte.png` | derivado: alpha-crop del original (`bbox 192,34..1789,1973` -> 1597x1939) | 1597x1939 RGBA | insumo de los composites `ui_mainmenu_card_01`, `ui_gameoptions_card_single_01` y `ui_gameoptions_card_multi_01` (izquierda) |
| `mascota_recorte_espejo.png` | derivado: `mascota_recorte.png` espejado horizontalmente | 1597x1939 RGBA | insumo del composite `ui_gameoptions_card_multi_01` (derecha) |
| `../brand/export/logo_cliente_mb_2624x1534.png` | `MB/LOGO/1798487379172.png` (copia byte-identica) | 2624x1534 RGBA | original crudo del wordmark "MATCH BALLANCE" |

El logo aprobado @2x (`Docs/art/ui/mainmenu/approved/ui_mainmenu_logo_01@2x.png`, 896x490) es
alpha-crop del original (`bbox 97,45..2562,1388` -> 2465x1343) + resize LANCZOS; el builder baja
2:1 exacto a 448x245 (`Docs/art/screens/mainmenu.md`, pieza `ui_mainmenu_logo_01`).

0 CU de generacion: la imagen es del cliente. El sha256 de `mascota_recorte.png` y del logo crudo
estan declarados en `provenance.inputs` de `Docs/art/screens/mainmenu.md` y verificados por el
Screen Kit (`build_screen.py` / `check_screen.py`).

Logo: `Docs/art/brand/export/logo_cliente_mb_recorte.png` (alpha-crop 2465x1343 de
`logo_cliente_mb_2624x1534.png`) es el insumo de los logos de MainMenu, Splash, Login, Lobby y
BallPass.
