# robot_test — poses renderizadas (S3a, 0 CU)

Poses del personaje cutout `RobotTest` (`Assets/Art/Characters/RobotTest/parts.json` +
`Parts/*.png`) renderizadas con Pillow por `tools/art/render_character_pose.py`. Sin Unity, sin
Layer, sin IA: cada parte se rota alrededor de su `joint_canvas` con la rotacion acumulada de la
cadena de huesos (grados antihorarios en pantalla, misma convencion que la rotacion Z de Unity)
y se compone en el orden del manifiesto (z descendente).

```bash
python tools/art/render_character_pose.py --all --verify-neutral
python tools/art/render_character_pose.py --pose wave
```

Salidas (887x1182 RGBA8, PNG deterministico; misma entrada + misma Pillow => mismos bytes):

| Pose | Archivo | Uso | Descripcion |
|---|---|---|---|
| `home` | `pose_home.png` | verificacion | neutra (0 grados); reproduce `Docs/art/evidence/character-rig-reassembled.png` con diff 0 (max_abs 0, 0 px distintos) |
| `wave` | `pose_wave.png` | `ui_mainmenu_card_01` (S3a), `ui_gameoptions_card_single_01` y robot A de `ui_gameoptions_card_multi_01` (S3b) | saluda: brazo derecho levantado con antebrazo extendido, brazo izquierdo relajado, leve inclinacion de cabeza |
| `cheer` | `pose_cheer.png` | base de `cheer_mirror` | festeja: brazo izquierdo levantado, brazo derecho bajo, pierna izquierda separada, cabeza inclinada |
| `cheer_mirror` | `pose_cheer_mirror.png` | robot B (derecha) de `ui_gameoptions_card_multi_01` (S3b) | `cheer` espejada horizontalmente (`inherits: cheer` + `mirror: true`): brazo derecho levantado, piernas abiertas; sha256 `b6c86c174db9209f66cdbce302eebfd007344aef5cfb9bdcebcff6c44a285a44` |

Los angulos viven en `Assets/Art/Characters/RobotTest/poses.json` (editable; cada pose admite
`bones` por nombre de hueso en grados, y opcionalmente `mirror`, `scale` e `inherits` para
reusar otra pose). La pose `home` no lleva angulos: cualquier cambio de pesos/orden que rompa la
evidencia lo detecta `--verify-neutral` (exit 1).

Los PNG de las poses no van a Unity: son insumos del composite de UI (sha256 declarado en
`provenance.inputs` de `Docs/art/screens/mainmenu.md` y `Docs/art/screens/gameoptions.md`; el
builder Screen Kit verifica el sha). `--all` renderiza las 4 poses (home, wave, cheer,
cheer_mirror); `--all --verify-neutral` sigue comparando `home` contra la evidencia.
