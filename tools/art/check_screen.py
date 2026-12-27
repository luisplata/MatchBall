#!/usr/bin/env python3
"""Gate estatico del Screen Kit v1: contrato, assets, metas, GUID, cableado e invariantes.

    python tools/art/check_screen.py --screen splash [--no-wiring]
                                     [--captures] [--fresh DIR] [--baseline DIR]

Reglas (exit 0 = PASS / 1 = hallazgos / 2 = contrato o archivo ilegible):

    CONTRACT      esquema valido (screen_contract.load_contract), procedencia completa por
                  pieza y approval.state == approved (con archivo aprobado y sha256 reales)
    ASSET-*       existe el PNG; IHDR == px del contrato (8 bits, colorType 6); sin chunks
                  iCCP/gAMA; regla de alpha; max dimension <= 2048; sha == manifiesto ==
                  fila del ledger UI; exactamente una fila por pieza construida
    META-*        existe el .meta; guid == manifiesto == piece_guid; spriteMode 1;
                  maxTextureSize 2048; PPU 100; pivot 0.5/0.5; border 0;
                  alphaIsTransparency 1; sRGBTexture 1; enableMipMap 0
    GUID-REUSED   el guid de la pieza no aparece en ningun otro Assets/**/*.meta
    WIRE-*        resuelve GO/componentes por fileID en el YAML de la escena (sin depender
                  de paths: las dos raices se llaman Canvas); m_Sprite exacto; RectTransform
                  +-0.01; AspectRatioFitter (doc + referencia en m_Component + script guid +
                  m_AspectMode 4 + m_AspectRatio); m_Color/m_PreserveAspect/m_Type; boton
                  (transicion, targetGraphic, onClick vacio); label TMP (script guid de TMP,
                  texto, color, fontSize, fontStyle). Si el label declara outlineColor y/o
                  outlineWidth, WIRE-LABEL-OUTLINE valida el preset de material TMP standalone
                  referenciado por m_sharedMaterial ({fileID: 2100000, guid: <mat>, type: 2}):
                  el asset existe bajo Assets/**/*.mat (por guid del .meta), tiene keyword
                  OUTLINE_ON, _OutlineWidth +-0.01 y _OutlineColor +-0.01 por canal (TMP no
                  serializa m_outlineColor/m_outlineWidth en el componente). `--no-wiring`
                  saltea WIRE-* (util antes de P2)
    WIRE-LEGACY   ningun guid legacy prohibido aparece en la escena
    INVARIANT-*   preserve_docs existen con sus campos clave (PRESERVE_EXPECTATIONS legado;
                  invariants.expected_fields del contrato se fusiona encima y se evalua como
                  INVARIANT-EXPECTED); director_bindings, signal_guid y login_component se
                  exigen solo si el contrato los declara; invariants.inactive_gos exige
                  GameObject presente con m_IsActive 0 (INVARIANT-INACTIVE); canvases
                  ScreenSpaceCamera 900x1900 match 0 con orden/camara/plano; marcadores
                  UiTapSfxMarker intactos

`--captures` agrega las reglas CAPTURE-* (P3, task 4.4) sobre las capturas frescas
(`capture.fresh_dir` del contrato, o `--fresh DIR`) contra los baselines (`capture.baseline_dir`,
o `--baseline DIR`), por estado x tamano:

    CAPTURE-MISSING   falta la captura fresca o el baseline `<state>_<W>x<H>.png`
    CAPTURE-DECODE    el PNG no decodifica
    CAPTURE-SIZE      el PNG no mide WxH (fresco o baseline)
    CAPTURE-UNIFORM   el PNG fresco es de un solo color: no es una captura
    CAPTURE-DIFF      contra el baseline: bad ratio (|delta| > pixel_tolerance en cualquier
                      canal, alfa incluido) > bad_ratio_max, o mean abs diff > mean_abs_max
    CAPTURE-PROBE     un probe del contrato (rect en unidades de canvas centradas -> pixel segun
                      el escaler del estado: `state.layout.scaler` si existe, si no el del contrato
                      `invariants.canvases[0].scaler = [refW, refH, match]`, default
                      (900, 1900, 0) si `canvases` es []: s = W/refW (match 0), H/refH (match 1)
                      o (W/refW)^(1-m)*(H/refH)^m; pixel = (W/2 + (x -/+ w/2)*s,
                      H/2 - (y +/- h/2)*s); `state: both` se evalua en cada estado) no alcanza
                      `min_fraction` con sus rangos RGB. Un estado con `sizes` propios itera esos
                      tamanos en vez de `capture.sizes`

Sin hashes de captura (DRL-4): la evidencia es tolerancia + probes. `--fresh`/`--baseline`
requieren `--captures`.

Capacidades v1.3 (target `.prefab`): el contrato declara `scene` terminado en `.prefab`; todos los
docs (`wiring.documents`) se leen de ese YAML, asi que WIRE-*, WIRE-LEGACY e INVARIANT-* corren
igual sobre el prefab (los mensajes conservan `scene_rel`, p. ej. el path del prefab).
`invariants.sprite_fields` se expande a `{fileID: 21300000, guid: <hex>, type: 3}` y se evalua
como `INVARIANT-EXPECTED` (tambien con `--no-wiring`); `invariants.canvases: []` es valido en
modo prefab (el prefab no tiene Canvas). Sin condicionales por pantalla.

Capacidades v1.4 (probes horizontales / aspect arbitrario): el mapeo de probes de CAPTURE-PROBE
se deriva del escaler del contrato (`invariants.canvases[0].scaler = [refW, refH, match]`;
default `(900, 1900, 0)` cuando `canvases` es []); con escaler `[900, 1900, 0]` los boxes son
identicos a v1.2/v1.3 (retrocompatible). C# sin cambios.

Capacidades v1.5 (overrides de captura por estado): `capture.states[].sizes` opcional pisa
`capture.sizes` para ese estado (el loop de `--captures` recorre los tamanos propios del estado y
el total esperado es la suma); `capture.states[].layout.scaler = [W, H]` opcional fija el escaler
de los probes de ese estado (`match` tomado del escaler del contrato, default 0); `layout.rects`
/ `layout.sprites` / `layout.letterbox` son overrides de render en memoria que valida
`screen_contract.py` y aplica `UiScreenCapture.cs` (aca no cambian el mapeo de probes). Estados
sin `sizes`/`layout` se comportan igual que en v1.4.

`--root` existe solo como hook de los selftests en `Temp/`; el default es la raiz del repo.
No escribe nada. Solo stdlib + Pillow (sin PyYAML); reutiliza los helpers YAML de
`check_placeholder_wiring.py` y los helpers Pillow de `check_capture_diff.py`.
"""

from __future__ import annotations

import argparse
import json
import re
import struct
import sys
from pathlib import Path, PurePosixPath

_THIS_DIR = Path(__file__).resolve().parent
if str(_THIS_DIR) not in sys.path:
    sys.path.insert(0, str(_THIS_DIR))

from PIL import Image, ImageChops  # noqa: E402

import art_ledger as ledger_mod  # noqa: E402
import check_capture_diff as capture_diff  # noqa: E402
import check_placeholder_wiring as wiring  # noqa: E402
import screen_contract as sc  # noqa: E402
import ui_screen_kit as kit  # noqa: E402

MAX_TEX = 2048
RECT_TOLERANCE = 0.01
COLOR_TOLERANCE = 0.01

FITTER_SCRIPT_GUID = "86710e43de46f6f4bac7c8e50813a599"
BUTTON_SCRIPT_GUID = "4e29b1a8efbd4b44bb3f3716e73f07ff"
SIGNAL_RECEIVER_SCRIPT_GUID = "e52de21a22b6dd44c9cc19f810c65059"
CANVAS_SCALER_SCRIPT_GUID = "0cd44c1031e13a943bb63640046fad76"
TAP_SFX_SCRIPT_GUID = "ac9546b5fa12c334cbf22e4520715f60"
LOGIN_SCRIPT_GUID = "96d3e07a445793a45a728f4153e0adb0"
TMP_SCRIPT_GUID = "f4688fdb7df04437aeb418b961361dc5"
OUTLINE_WIDTH_TOLERANCE = 0.01

# Campos clave que no deben cambiar en los docs preservados de Splash (el contrato es duenio
# de la lista de fileIDs; estos valores son el snapshot pre-cableado de Login.unity).
# "guid:<hex>" se compara como substring del campo m_Script/m_PlayableAsset.
PRESERVE_EXPECTATIONS: dict[int, tuple[int, dict[str, str]]] = {
    438133301: (114, {
        "m_Script": "guid:dc42784cf147c0c48a680349fa168899",
        "m_IgnoreReversedGraphics": "1",
        "m_BlockingObjects": "0",
    }),
    438133302: (114, {
        "m_Script": "guid:0cd44c1031e13a943bb63640046fad76",
        "m_UiScaleMode": "1",
        "m_MatchWidthOrHeight": "0",
        "m_ReferenceResolution": "{x: 900, y: 1900}",
    }),
    438133303: (223, {
        "m_RenderMode": "1",
        "m_Camera": "{fileID: 647124091}",
        "m_PlaneDistance": "100",
        "m_SortingOrder": "1",
    }),
    438133304: (224, {
        "m_AnchorMin": "{x: 0, y: 0}",
        "m_AnchorMax": "{x: 0, y: 0}",
        "m_AnchoredPosition": "{x: 0, y: 0}",
        "m_SizeDelta": "{x: 0, y: 0}",
        "m_Pivot": "{x: 0, y: 0}",
    }),
    438133305: (320, {
        "m_PlayableAsset": "{fileID: 11400000, guid: a91ea6a10739cc140a4cabbb1064c315, type: 2}",
        "m_InitialState": "1",
        "m_WrapMode": "2",
    }),
    438133306: (82, {
        "m_audioClip": "{fileID: 0}",
        "m_PlayOnAwake": "0",
    }),
    803886386: (95, {"m_GameObject": "{fileID: 803886382}"}),
    803886387: (114, {
        "m_GameObject": "{fileID: 803886382}",
        "m_Script": "guid:e52de21a22b6dd44c9cc19f810c65059",
    }),
    941936719: (114, {
        "m_GameObject": "{fileID: 941936717}",
        "m_Script": "guid:96d3e07a445793a45a728f4153e0adb0",
        "loginButton": "{fileID: 1355960629}",
        "openingCinematic": "{fileID: 438133305}",
    }),
    1355960629: (114, {
        "m_GameObject": "{fileID: 1355960627}",
        "m_Script": "guid:4e29b1a8efbd4b44bb3f3716e73f07ff",
        "m_Transition": "1",
        "m_TargetGraphic": "{fileID: 1355960630}",
    }),
    1355960632: (114, {
        "m_GameObject": "{fileID: 1355960627}",
        "m_Script": "guid:ac9546b5fa12c334cbf22e4520715f60",
        "sfxName": "sfx_ui_tap",
    }),
    1167615352: (114, {
        "m_GameObject": "{fileID: 1167615348}",
        "m_Script": "guid:ac9546b5fa12c334cbf22e4520715f60",
        "sfxName": "sfx_ui_tap",
    }),
}

OWNED_CLASSES = {4, 20, 82, 95, 114, 223, 224, 320}


# --------------------------------------------------------------------------- helpers


def sha256_of(path: Path) -> str:
    return ledger_mod.sha256_of(path)


def rel_display(path: Path, root: Path) -> str:
    try:
        return Path(path).resolve().relative_to(Path(root).resolve()).as_posix()
    except ValueError:
        return Path(path).as_posix()


def fmt_num(value: object) -> str:
    number = float(value)
    if number.is_integer():
        return str(int(number))
    return ("%.6f" % number).rstrip("0").rstrip(".")


def fmt_pair(pair: tuple[float, float] | None) -> str:
    if pair is None:
        return "missing"
    return "(%s, %s)" % (fmt_num(pair[0]), fmt_num(pair[1]))


def fmt_list(values: object) -> str:
    try:
        return "(%s)" % ", ".join(fmt_num(v) for v in values)
    except TypeError:
        return str(values)


def number_close(raw: object, expected: object, tol: float = RECT_TOLERANCE) -> bool:
    if raw is None:
        return False
    try:
        return abs(float(raw) - float(expected)) <= tol
    except (TypeError, ValueError):
        return False


def parse_xy(text: str | None) -> tuple[float, float] | None:
    cells = dict(re.findall(r"([xy]): (-?[0-9.eE+-]+)", text or ""))
    if set(cells) != {"x", "y"}:
        return None
    return float(cells["x"]), float(cells["y"])


def parse_keys(text: str | None, keys: str) -> dict[str, float] | None:
    cells = dict(re.findall(r"([xyzw]): (-?[0-9.eE+-]+)", text or ""))
    if set(cells) != set(keys):
        return None
    return {key: float(cells[key]) for key in keys}


def close_pair(actual: tuple[float, float] | None, expected: list[float]) -> bool:
    return (actual is not None
            and abs(actual[0] - expected[0]) <= RECT_TOLERANCE
            and abs(actual[1] - expected[1]) <= RECT_TOLERANCE)


def close_color(actual: tuple[float, float, float, float] | None, expected: list[float]) -> bool:
    return (actual is not None
            and all(abs(a - e) <= COLOR_TOLERANCE for a, e in zip(actual, expected)))


def png_info(path: Path) -> dict:
    data = path.read_bytes()
    if data[:8] != kit.PNG_SIGNATURE:
        raise ValueError("bad PNG signature")
    offset, ihdr, chunks = 8, None, set()
    while offset + 8 <= len(data):
        length, chunk_type = struct.unpack(">I4s", data[offset:offset + 8])
        chunk_data = data[offset + 8:offset + 8 + length]
        chunks.add(chunk_type)
        if chunk_type == b"IHDR":
            width, height, bit_depth, color_type = struct.unpack(">IIBB", chunk_data[:10])
            ihdr = (width, height, bit_depth, color_type)
        offset += 12 + length
    if ihdr is None:
        raise ValueError("IHDR chunk missing")
    return {"size": (ihdr[0], ihdr[1]), "bit_depth": ihdr[2],
            "color_type": ihdr[3], "chunks": chunks}


def meta_field(text: str, key: str, indent: int) -> str | None:
    match = re.search(r"(?m)^%s%s:[ \t]*(.+?)\s*$" % (" " * indent, re.escape(key)), text)
    return match.group(1).strip() if match else None


def doc_field(doc: str, key: str) -> str | None:
    return wiring.field(doc, key)


def ref_id(value: str | None) -> int | None:
    match = re.search(r"fileID:\s*(-?\d+)", value or "")
    return int(match.group(1)) if match else None


def doc_owner(text: str) -> int | None:
    return ref_id(doc_field(text, "m_GameObject"))


def script_guid(text: str) -> str | None:
    return wiring.parse_sprite(doc_field(text, "m_Script"))


def parse_ref(text: str | None) -> tuple[int | None, str | None, int | None] | None:
    if not text:
        return None
    file_id = re.search(r"fileID:\s*(-?\d+)", text)
    guid = re.search(r"guid:\s*([0-9a-fA-F]{32})", text)
    ref_type = re.search(r"type:\s*(\d+)", text)
    return (int(file_id.group(1)) if file_id else None,
            guid.group(1).lower() if guid else None,
            int(ref_type.group(1)) if ref_type else None)


def go_components(go_text: str) -> list[int]:
    return [int(match.group(1)) for match in
            re.finditer(r"(?m)^\s*- component:\s*\{fileID:\s*(-?\d+)\}", go_text)]


def find_transform(docs: dict[int, tuple[int, str]], go_id: int) -> str | None:
    for cls, text in docs.values():
        if cls in (4, 224) and doc_owner(text) == go_id:
            return text
    return None


def onclick_empty(button_text: str) -> bool:
    match = re.search(r"(?m)^\s*m_OnClick:\s*$", button_text)
    if not match:
        return True
    rest = button_text[match.end():]
    calls = re.search(r"(?m)^\s*m_Calls:\s*(.*)$", rest)
    return calls is not None and calls.group(1).strip() == "[]"


def field_matches(actual: str | None, expected: str) -> bool:
    if actual is None:
        return False
    actual = actual.strip()
    if expected.startswith("guid:"):
        return ("guid: %s" % expected[5:]) in actual
    return actual == expected


def index_materials(root: Path) -> dict[str, Path]:
    """guid (32 hex del .mat.meta) -> ruta del .mat bajo root/Assets/**/*.mat."""
    index: dict[str, Path] = {}
    assets = Path(root) / "Assets"
    if not assets.is_dir():
        return index
    for mat in sorted(assets.rglob("*.mat")):
        meta = Path(str(mat) + ".meta")
        if not meta.is_file():
            continue
        text = meta.read_text(encoding="utf-8", errors="replace")
        match = re.search(r"(?m)^guid:\s*([0-9a-fA-F]{32})\s*$", text)
        if match:
            index.setdefault(match.group(1).lower(), mat)
    return index


def material_float(text: str, name: str) -> float | None:
    """Valor numerico de una entrada `- <name>: <num>` dentro de m_Floats del material."""
    match = re.search(r"(?m)^\s*-\s+%s:\s*(-?[0-9.eE+-]+)\s*$" % re.escape(name), text)
    if not match:
        return None
    try:
        return float(match.group(1))
    except ValueError:
        return None


def material_color(text: str, name: str) -> tuple[float, float, float, float] | None:
    """Color RGBA de una entrada `- <name>: {r: .., g: .., b: .., a: ..}` del material."""
    match = re.search(r"(?m)^\s*-\s+%s:\s*\{([^}]*)\}\s*$" % re.escape(name), text)
    if not match:
        return None
    return wiring.parse_color(match.group(1))


def parse_bindings(text: str) -> dict[str, int]:
    match = re.search(r"(?m)^  m_SceneBindings:\s*$", text)
    if not match:
        return {}
    rest = text[match.end():]
    end = re.search(r"(?m)^  [A-Za-z_]", rest)
    if end:
        rest = rest[:end.start()]
    bindings: dict[str, int] = {}
    for item in re.finditer(
            r"(?m)^\s*-\s+key:\s*\{fileID:\s*(-?\d+)[^}]*\}\s*\n\s+value:\s*\{fileID:\s*(-?\d+)\}",
            rest):
        bindings[item.group(1)] = int(item.group(2))
    return bindings


# --------------------------------------------------------------------------- reglas


def check_assets(contract: dict, root: Path, manifest: dict | None,
                 ledger_rows: list[dict], findings: list[str]) -> None:
    screen = contract["screen"]
    manifest_file = kit.manifest_path(screen, root)
    manifest_ok = manifest is not None and manifest_file.is_file()
    manifest_pieces = manifest.get("pieces", {}) if manifest_ok else {}

    ledger_by_piece: dict[str, list[dict]] = {}
    for row in ledger_rows:
        ledger_by_piece.setdefault((row.get("pieza") or "").strip(), []).append(row)

    contract_names = {PurePosixPath(piece["output"]).name for piece in contract["pieces"]}
    for pieza in sorted(ledger_by_piece):
        if pieza not in contract_names and pieza.startswith("ui_%s_" % screen):
            findings.append("ASSET-LEDGER-STALE: expected no extra row for screen %s in %s, "
                            "actual %s" % (screen, kit.deliveries_path(root).name, pieza))
    for pid in sorted(set(manifest_pieces) - {piece["id"] for piece in contract["pieces"]}):
        findings.append("ASSET-MANIFEST-STALE: expected no extra piece in %s, actual %s"
                        % (manifest_file.name, pid))

    for piece in contract["pieces"]:
        pid = piece["id"]
        out_rel = piece["output"]
        out_path = root / out_rel
        expected_px = tuple(piece["px"])
        record = manifest_pieces.get(pid) if manifest_ok else None
        if manifest_ok and not isinstance(record, dict):
            findings.append("ASSET-MANIFEST %s: expected record in %s, actual missing"
                            % (pid, manifest_file.name))
            record = None
        if not out_path.is_file():
            findings.append("ASSET-MISSING %s: expected %s, actual missing" % (pid, out_rel))
            continue

        try:
            info = png_info(out_path)
        except (OSError, ValueError) as error:
            findings.append("ASSET-PNG %s: expected valid PNG, actual %s" % (pid, error))
            info = None
        if info is not None:
            width, height = info["size"]
            if info["size"] != expected_px:
                findings.append("ASSET-PX %s: expected %dx%d, actual %dx%d"
                                % (pid, expected_px[0], expected_px[1], width, height))
            if info["bit_depth"] != 8:
                findings.append("ASSET-BITDEPTH %s: expected 8, actual %d"
                                % (pid, info["bit_depth"]))
            if info["color_type"] != 6:
                findings.append("ASSET-COLORTYPE %s: expected 6 (RGBA), actual %d"
                                % (pid, info["color_type"]))
            for chunk in kit.FORBIDDEN_PNG_CHUNKS:
                if chunk in info["chunks"]:
                    findings.append("ASSET-CHUNK %s: expected no %s chunk, actual present"
                                    % (pid, chunk.decode("ascii")))
            if max(width, height) > MAX_TEX:
                findings.append("ASSET-MAXTEX %s: expected max dimension <= %d, actual %dx%d"
                                % (pid, MAX_TEX, width, height))

        if not capture_diff.completed_file(out_path):
            findings.append("ASSET-DECODE %s: expected decodable PNG, actual decode failed"
                            % pid)
        else:
            try:
                with Image.open(out_path) as image:
                    image.load()
                    rgba = image.convert("RGBA")
                kit.assert_alpha(rgba, piece["alpha"])
            except ValueError as error:
                findings.append("ASSET-ALPHA %s: expected alpha rule '%s', actual: %s"
                                % (pid, piece["alpha"], error))
            except OSError as error:
                findings.append("ASSET-DECODE %s: expected decodable PNG, actual: %s"
                                % (pid, error))

        actual_sha = sha256_of(out_path)
        if manifest_ok:
            wanted_guid = sc.piece_guid(screen, pid)
            if record is not None:
                if record.get("sha256") != actual_sha:
                    findings.append("ASSET-SHA %s: expected %s (file), actual %s (manifest)"
                                    % (pid, actual_sha, record.get("sha256")))
                if record.get("output") != out_rel:
                    findings.append("ASSET-MANIFEST %s: output expected %s, actual %s"
                                    % (pid, out_rel, record.get("output")))
                if tuple(record.get("px") or []) != expected_px:
                    findings.append("ASSET-MANIFEST %s: px expected %dx%d, actual %s"
                                    % (pid, expected_px[0], expected_px[1], record.get("px")))
                if record.get("guid") != wanted_guid:
                    findings.append("META-GUID %s: manifest expected %s, actual %s"
                                    % (pid, wanted_guid, record.get("guid")))

        rows = ledger_by_piece.get(PurePosixPath(out_rel).name, [])
        if len(rows) != 1:
            findings.append("ASSET-LEDGER %s: expected exactly 1 row in %s, actual %d"
                            % (pid, kit.deliveries_path(root).name, len(rows)))
        else:
            row = rows[0]
            ledger_sha = (row.get("sha256") or "").strip().lower()
            if ledger_sha != actual_sha:
                findings.append("ASSET-LEDGER-SHA %s: expected %s (file), actual %s (ledger)"
                                % (pid, actual_sha, ledger_sha or "missing"))
            expected_autor = piece["provenance"]["source"]
            if (row.get("autor") or "").strip() != expected_autor:
                findings.append("ASSET-LEDGER-AUTOR %s: expected %s, actual %s"
                                % (pid, expected_autor, (row.get("autor") or "").strip() or "missing"))
            expected_fecha = piece["provenance"]["approval"].get("date")
            if (row.get("fecha") or "").strip() != expected_fecha:
                findings.append("ASSET-LEDGER-FECHA %s: expected %s, actual %s"
                                % (pid, expected_fecha, (row.get("fecha") or "").strip() or "missing"))


def check_metas(contract: dict, screen: str, root: Path, manifest: dict | None,
                findings: list[str]) -> None:
    manifest_pieces = manifest.get("pieces", {}) if manifest else {}
    for piece in contract["pieces"]:
        pid = piece["id"]
        out_rel = piece["output"]
        out_path = root / out_rel
        meta_path = Path(str(out_path) + ".meta")
        expected_guid = sc.piece_guid(screen, pid)
        if not meta_path.is_file():
            findings.append("META-MISSING %s: expected %s.meta, actual missing"
                            % (pid, out_rel))
            continue
        text = meta_path.read_text(encoding="utf-8", errors="replace")
        actual_guid = (meta_field(text, "guid", 0) or "").strip().lower()
        expected_hex = sc.guid_hex(expected_guid)
        if actual_guid != expected_hex:
            findings.append("META-GUID %s: expected %s, actual %s"
                            % (pid, expected_hex, actual_guid or "missing"))
        record = manifest_pieces.get(pid)
        if isinstance(record, dict) and record.get("guid") != expected_guid:
            findings.append("META-GUID %s: manifest expected %s, actual %s"
                            % (pid, expected_guid, record.get("guid")))

        sprite = piece["sprite"]
        simple = [
            ("META-SPRITEMODE", "spriteMode", 2, fmt_num(sprite["mode"])),
            ("META-MAXTEX", "maxTextureSize", 2, fmt_num(sprite["max_tex"])),
            ("META-PPU", "spritePixelsToUnits", 2, fmt_num(sprite["ppu"])),
            ("META-ALPHATRANSPARENCY", "alphaIsTransparency", 2, "1"),
            ("META-SRGB", "sRGBTexture", 4, "1"),
            ("META-MIPMAP", "enableMipMap", 4, "0"),
        ]
        for code, key, indent, expected in simple:
            actual = meta_field(text, key, indent)
            if actual != expected:
                findings.append("%s %s: %s expected %s, actual %s"
                                % (code, pid, key, expected, actual or "missing"))

        pivot_raw = meta_field(text, "spritePivot", 2)
        pivot = parse_keys(pivot_raw, "xy")
        if pivot is None or not close_pair((pivot["x"], pivot["y"]), sprite["pivot"]):
            findings.append("META-PIVOT %s: spritePivot expected (x: %s, y: %s), actual %s"
                            % (pid, fmt_num(sprite["pivot"][0]), fmt_num(sprite["pivot"][1]),
                               pivot_raw or "missing"))
        border_raw = meta_field(text, "spriteBorder", 2)
        border = parse_keys(border_raw, "xyzw")
        if border is None or any(abs(border[key] - sprite["border"][index]) > 1e-4
                                 for index, key in enumerate("xyzw")):
            findings.append("META-BORDER %s: spriteBorder expected %s, actual %s"
                            % (pid, fmt_list(sprite["border"]), border_raw or "missing"))


def check_guid_reused(contract: dict, screen: str, root: Path, findings: list[str]) -> None:
    own = {(root / (piece["output"] + ".meta")).resolve() for piece in contract["pieces"]}
    others: dict[Path, str] = {}
    assets = root / "Assets"
    if assets.is_dir():
        for meta in sorted(assets.rglob("*.meta")):
            if meta.resolve() in own:
                continue
            text = meta.read_text(encoding="utf-8", errors="replace")
            match = re.search(r"(?m)^guid:\s*([0-9a-fA-F]{32})\s*$", text)
            if match:
                others[meta] = match.group(1).lower()
    for piece in contract["pieces"]:
        pid = piece["id"]
        expected_hex = sc.guid_hex(sc.piece_guid(screen, pid))
        for meta, guid in others.items():
            if guid == expected_hex:
                findings.append("GUID-REUSED %s: expected guid %s unique across Assets/**/*.meta, "
                                "actual also in %s" % (pid, expected_hex, rel_display(meta, root)))


def check_wiring(contract: dict, screen: str, docs: dict[int, tuple[int, str]],
                 scene_text: str, scene_rel: str, piece_hex: dict[str, str],
                 findings: list[str], root: Path) -> None:
    material_index: dict[str, Path] | None = None
    for node in contract["nodes"]:
        piece = node["piece"]
        go_id = node["go"]
        comp_id = node["file_id"]
        where = "%s@%s" % (piece, go_id)

        go_doc = docs.get(go_id)
        go_text = go_doc[1] if go_doc is not None and go_doc[0] == 1 else None
        if go_text is None:
            findings.append("WIRE-GO %s: expected GameObject &%d in %s, actual %s"
                            % (where, go_id, scene_rel,
                               "missing" if go_doc is None else "class %d" % go_doc[0]))

        comp_doc = docs.get(comp_id)
        comp_text = None
        if comp_doc is None or comp_doc[0] != 114:
            findings.append("WIRE-COMPONENT %s: expected component &%d in %s, actual %s"
                            % (where, comp_id, scene_rel,
                               "missing" if comp_doc is None else "class %d" % comp_doc[0]))
        else:
            comp_text = comp_doc[1]
            owner = doc_owner(comp_text)
            if owner != go_id:
                findings.append("WIRE-COMPONENT %s: component &%d m_GameObject expected %d, "
                                "actual %s" % (where, comp_id, go_id, owner))

        field_name = node["field"]
        expected_ref = (node["file_id_ref"], piece_hex[piece], 3)
        raw_sprite = doc_field(comp_text, field_name) if comp_text is not None else None
        if parse_ref(raw_sprite) != expected_ref:
            findings.append("WIRE-SPRITE %s: %s expected {fileID: %d, guid: %s, type: 3}, "
                            "actual %s" % (where, field_name, expected_ref[0], expected_ref[1],
                                           raw_sprite if raw_sprite is not None else "missing"))

        rect_text = find_transform(docs, go_id)
        if rect_text is None:
            findings.append("WIRE-RECT %s: expected RectTransform on GO &%d, actual missing"
                            % (where, go_id))
        else:
            for key, unity_key in (("anchorMin", "m_AnchorMin"), ("anchorMax", "m_AnchorMax"),
                                   ("pos", "m_AnchoredPosition"), ("sizeDelta", "m_SizeDelta"),
                                   ("pivot", "m_Pivot")):
                expected_pair = node["rect"][key]
                actual_pair = parse_xy(doc_field(rect_text, unity_key))
                if not close_pair(actual_pair, expected_pair):
                    findings.append("WIRE-RECT %s: %s expected %s, actual %s"
                                    % (where, unity_key, fmt_pair(tuple(expected_pair)),
                                       fmt_pair(actual_pair)))

        if comp_text is not None:
            if "color" in node:
                actual_color = wiring.parse_color(doc_field(comp_text, "m_Color"))
                if not close_color(actual_color, node["color"]):
                    findings.append("WIRE-COLOR %s: m_Color expected %s, actual %s"
                                    % (where, fmt_list(node["color"]),
                                       fmt_list(actual_color) if actual_color else "missing"))
            if "preserveAspect" in node:
                actual_aspect = doc_field(comp_text, "m_PreserveAspect")
                if actual_aspect != str(node["preserveAspect"]):
                    findings.append("WIRE-PRESERVEASPECT %s: m_PreserveAspect expected %s, "
                                    "actual %s" % (where, node["preserveAspect"],
                                                   actual_aspect or "missing"))
            actual_type = doc_field(comp_text, "m_Type")
            if actual_type != "0":
                findings.append("WIRE-TYPE %s: m_Type expected 0, actual %s"
                                % (where, actual_type or "missing"))

        fitter = node.get("fitter")
        if fitter:
            f_id = fitter["component"]
            f_go = fitter["go"]
            fwhere = "%s@%s" % (piece, f_id)
            fdoc = docs.get(f_id)
            if fdoc is None or fdoc[0] != 114:
                findings.append("WIRE-FITTER-MISSING %s: expected AspectRatioFitter component "
                                "&%d on GO &%d, actual %s"
                                % (fwhere, f_id, f_go,
                                   "missing" if fdoc is None else "class %d" % fdoc[0]))
            else:
                ftext = fdoc[1]
                if doc_owner(ftext) != f_go:
                    findings.append("WIRE-FITTER-OWNER %s: m_GameObject expected %d, actual %s"
                                    % (fwhere, f_go, doc_owner(ftext)))
                if script_guid(ftext) != FITTER_SCRIPT_GUID:
                    findings.append("WIRE-FITTER-SCRIPT %s: m_Script guid expected %s, actual %s"
                                    % (fwhere, FITTER_SCRIPT_GUID,
                                       script_guid(ftext) or "missing"))
                actual_mode = doc_field(ftext, "m_AspectMode")
                if actual_mode != str(fitter["aspectMode"]):
                    findings.append("WIRE-FITTER-MODE %s: m_AspectMode expected %s, actual %s"
                                    % (fwhere, fitter["aspectMode"], actual_mode or "missing"))
                actual_ratio = doc_field(ftext, "m_AspectRatio")
                if not number_close(actual_ratio, fitter["aspectRatio"], 1e-4):
                    findings.append("WIRE-FITTER-RATIO %s: m_AspectRatio expected %s, actual %s"
                                    % (fwhere, fmt_num(fitter["aspectRatio"]),
                                       actual_ratio or "missing"))
            f_go_doc = docs.get(f_go)
            if f_go_doc is None or f_go_doc[0] != 1:
                findings.append("WIRE-FITTER-REF %s: expected GO &%d, actual missing"
                                % (fwhere, f_go))
            elif f_id not in go_components(f_go_doc[1]):
                findings.append("WIRE-FITTER-REF %s: expected GO &%d m_Component to reference "
                                "&%d, actual absent" % (fwhere, f_go, f_id))

        button = node.get("button")
        if button:
            b_id = button["component"]
            bwhere = "%s@%s" % (piece, b_id)
            bdoc = docs.get(b_id)
            if bdoc is None or bdoc[0] != 114:
                findings.append("WIRE-BUTTON-MISSING %s: expected Button component &%d, actual %s"
                                % (bwhere, b_id,
                                   "missing" if bdoc is None else "class %d" % bdoc[0]))
            else:
                btext = bdoc[1]
                if doc_owner(btext) != go_id:
                    findings.append("WIRE-BUTTON-OWNER %s: m_GameObject expected %d, actual %s"
                                    % (bwhere, go_id, doc_owner(btext)))
                if script_guid(btext) != BUTTON_SCRIPT_GUID:
                    findings.append("WIRE-BUTTON-SCRIPT %s: m_Script guid expected %s, actual %s"
                                    % (bwhere, BUTTON_SCRIPT_GUID,
                                       script_guid(btext) or "missing"))
                actual_transition = doc_field(btext, "m_Transition")
                if actual_transition != str(button["transition"]):
                    findings.append("WIRE-BUTTON-TRANSITION %s: m_Transition expected %s, "
                                    "actual %s" % (bwhere, button["transition"],
                                                   actual_transition or "missing"))
                actual_target = ref_id(doc_field(btext, "m_TargetGraphic"))
                if actual_target != button["targetGraphic"]:
                    findings.append("WIRE-BUTTON-TARGET %s: m_TargetGraphic expected {fileID: %d}, "
                                    "actual %s" % (bwhere, button["targetGraphic"],
                                                   actual_target if actual_target is not None
                                                   else "missing"))
                if not onclick_empty(btext):
                    findings.append("WIRE-BUTTON-ONCLICK %s: m_OnClick.m_Calls expected empty list "
                                    "(listener added in Awake), actual persistent calls present"
                                    % bwhere)

        label = node.get("label")
        if label:
            l_go = label["go"]
            l_comp = label["component"]
            lwhere = "%s@%s" % (piece, l_comp)
            lgo_doc = docs.get(l_go)
            if lgo_doc is None or lgo_doc[0] != 1:
                findings.append("WIRE-LABEL-GO %s: expected label GameObject &%d, actual %s"
                                % (piece, l_go, "missing" if lgo_doc is None
                                   else "class %d" % lgo_doc[0]))
            ldoc = docs.get(l_comp)
            if ldoc is None or ldoc[0] != 114:
                findings.append("WIRE-LABEL-COMPONENT %s: expected label MonoBehaviour &%d, "
                                "actual %s" % (lwhere, l_comp,
                                               "missing" if ldoc is None
                                               else "class %d" % ldoc[0]))
            else:
                ltext = ldoc[1]
                if doc_owner(ltext) != l_go:
                    findings.append("WIRE-LABEL-OWNER %s: m_GameObject expected %d, actual %s"
                                    % (lwhere, l_go, doc_owner(ltext)))
                actual_text = doc_field(ltext, "m_text")
                if actual_text != label["text"]:
                    findings.append("WIRE-LABEL-TEXT %s: m_text expected %r, actual %r"
                                    % (lwhere, label["text"], actual_text))
                actual_color = wiring.parse_color(doc_field(ltext, "m_fontColor"))
                if not close_color(actual_color, label["color"]):
                    findings.append("WIRE-LABEL-COLOR %s: m_fontColor expected %s, actual %s"
                                    % (lwhere, fmt_list(label["color"]),
                                       fmt_list(actual_color) if actual_color else "missing"))
                actual_size = doc_field(ltext, "m_fontSize")
                if not number_close(actual_size, label["fontSize"]):
                    findings.append("WIRE-LABEL-FONTSIZE %s: m_fontSize expected %s, actual %s"
                                    % (lwhere, fmt_num(label["fontSize"]),
                                       actual_size or "missing"))
                actual_style = doc_field(ltext, "m_fontStyle")
                if actual_style != str(label["fontStyle"]):
                    findings.append("WIRE-LABEL-FONTSTYLE %s: m_fontStyle expected %s, actual %s"
                                    % (lwhere, label["fontStyle"], actual_style or "missing"))
                actual_script = script_guid(ltext)
                if actual_script != TMP_SCRIPT_GUID:
                    findings.append("WIRE-LABEL-SCRIPT %s: m_Script guid expected %s, actual %s"
                                    % (lwhere, TMP_SCRIPT_GUID, actual_script or "missing"))

            if "outlineColor" in label or "outlineWidth" in label:
                if material_index is None:
                    material_index = index_materials(root)
                ltext_for_outline = ldoc[1] if ldoc is not None and ldoc[0] == 114 else None
                raw_material = (doc_field(ltext_for_outline, "m_sharedMaterial")
                                if ltext_for_outline is not None else None)
                expected_ref_text = ("standalone Material asset reference "
                                     "{fileID: 2100000, guid: <mat>, type: 2}")
                parsed_material = parse_ref(raw_material)
                material_guid = None
                if (parsed_material is None or parsed_material[0] != 2100000
                        or not parsed_material[1]
                        or (parsed_material[2] is not None and parsed_material[2] != 2)):
                    findings.append("WIRE-LABEL-OUTLINE %s: m_sharedMaterial expected %s, "
                                    "actual %s" % (lwhere, expected_ref_text,
                                                   raw_material if raw_material is not None
                                                   else "missing"))
                else:
                    material_guid = parsed_material[1]
                if material_guid is not None:
                    material_path = material_index.get(material_guid)
                    if material_path is None:
                        findings.append("WIRE-LABEL-OUTLINE %s: material asset guid %s not found "
                                        "under Assets/**/*.mat" % (lwhere, material_guid))
                    else:
                        material_rel = rel_display(material_path, root)
                        mtext = material_path.read_text(encoding="utf-8", errors="replace")
                        keywords_raw = doc_field(mtext, "m_ShaderKeywords")
                        tokens = (keywords_raw or "").replace(",", " ").split()
                        if "OUTLINE_ON" not in tokens:
                            findings.append("WIRE-LABEL-OUTLINE %s: material %s m_ShaderKeywords "
                                            "expected OUTLINE_ON, actual %s"
                                            % (lwhere, material_rel,
                                               keywords_raw if keywords_raw else "absent"))
                        if "outlineWidth" in label:
                            expected_width = float(label["outlineWidth"])
                            actual_width = material_float(mtext, "_OutlineWidth")
                            if (actual_width is None
                                    or abs(actual_width - expected_width) > OUTLINE_WIDTH_TOLERANCE):
                                findings.append("WIRE-LABEL-OUTLINE %s: material %s _OutlineWidth "
                                                "expected %s, actual %s"
                                                % (lwhere, material_rel,
                                                   fmt_num(expected_width),
                                                   fmt_num(actual_width)
                                                   if actual_width is not None else "missing"))
                        if "outlineColor" in label:
                            expected_rgba = label["outlineColor"]
                            actual_rgba = material_color(mtext, "_OutlineColor")
                            if not close_color(actual_rgba, expected_rgba):
                                findings.append("WIRE-LABEL-OUTLINE %s: material %s _OutlineColor "
                                                "expected %s, actual %s"
                                                % (lwhere, material_rel,
                                                   fmt_list(expected_rgba),
                                                   fmt_list(actual_rgba)
                                                   if actual_rgba is not None else "missing"))

    lowered = scene_text.lower()
    for guid in contract["invariants"]["forbidden_guids_in_scene"]:
        count = lowered.count(guid.lower())
        if count:
            findings.append("WIRE-LEGACY: forbidden legacy guid %s expected 0 occurrences in %s, "
                            "actual %d" % (guid, scene_rel, count))


def check_invariants(contract: dict, docs: dict[int, tuple[int, str]],
                     findings: list[str], piece_hex: dict[str, str]) -> None:
    invariants = contract["invariants"]
    # expected_fields del contrato: {fid: {field: expected}}. Se fusiona sobre el legado
    # PRESERVE_EXPECTATIONS; los campos que el contrato declara se evaluan como
    # INVARIANT-EXPECTED (no como INVARIANT-PRESERVE).
    contract_expected: dict[int, dict[str, str]] = {}
    for fid_key, fields in (invariants.get("expected_fields") or {}).items():
        contract_expected[int(fid_key)] = dict(fields)
    # v1.3: sprite_fields ({fid: {field: piece_id}}) se expande a la referencia Sprite
    # serializada {fileID: 21300000, guid: <hex>, type: 3} y se evalua igual (INVARIANT-EXPECTED,
    # tambien con --no-wiring).
    for fid_key, fields in (invariants.get("sprite_fields") or {}).items():
        fid = int(fid_key)
        entry = contract_expected.setdefault(fid, {})
        for field, piece_id in fields.items():
            entry[field] = "{fileID: 21300000, guid: %s, type: 3}" % piece_hex[piece_id]

    def check_expected(fid: int, text: str, fields: dict[str, str]) -> None:
        for key, wanted in fields.items():
            actual = doc_field(text, key)
            if not field_matches(actual, wanted):
                findings.append("INVARIANT-EXPECTED &%d: %s expected %s, actual %s"
                                % (fid, key, wanted, actual or "missing"))

    for fid in invariants["preserve_docs"]:
        overrides = contract_expected.get(fid, {})
        doc = docs.get(fid)
        if doc is None:
            findings.append("INVARIANT-PRESERVE &%d: expected doc present in scene, actual missing"
                            % fid)
            continue
        cls, text = doc
        expected = PRESERVE_EXPECTATIONS.get(fid)
        if expected:
            expected_class, fields = expected
            if cls != expected_class:
                findings.append("INVARIANT-PRESERVE &%d: expected class %d, actual class %d"
                                % (fid, expected_class, cls))
            for key, wanted in fields.items():
                if key in overrides:
                    continue
                actual = doc_field(text, key)
                if not field_matches(actual, wanted):
                    findings.append("INVARIANT-PRESERVE &%d: %s expected %s, actual %s"
                                    % (fid, key, wanted, actual or "missing"))
        if cls in OWNED_CLASSES:
            owner = doc_owner(text)
            owner_doc = docs.get(owner) if owner is not None else None
            if owner_doc is None or owner_doc[0] != 1:
                findings.append("INVARIANT-PRESERVE &%d: expected owner GameObject &%s, "
                                "actual missing" % (fid, owner))
            elif fid not in go_components(owner_doc[1]):
                findings.append("INVARIANT-PRESERVE &%d: expected GO &%d m_Component to reference "
                                "it, actual absent" % (fid, owner))
        if overrides:
            check_expected(fid, text, overrides)
    preserve_set = set(invariants["preserve_docs"])
    for fid in sorted(contract_expected):
        if fid in preserve_set:
            continue
        doc = docs.get(fid)
        if doc is None:
            findings.append("INVARIANT-EXPECTED &%d: expected doc present in scene, actual missing"
                            % fid)
            continue
        check_expected(fid, doc[1], contract_expected[fid])

    if "director_bindings" in invariants:
        director_id = invariants["login_component"]["openingCinematic"]
        ddoc = docs.get(director_id)
        expected_bindings = {str(key): int(value)
                             for key, value in invariants["director_bindings"].items()}
        if ddoc is None or ddoc[0] != 320:
            findings.append("INVARIANT-DIRECTOR &%d: expected PlayableDirector doc, actual %s"
                            % (director_id, "missing" if ddoc is None else "class %d" % ddoc[0]))
        else:
            actual_bindings = parse_bindings(ddoc[1])
            for key in sorted(set(expected_bindings) | set(actual_bindings)):
                if key not in actual_bindings:
                    findings.append("INVARIANT-DIRECTOR binding %s: expected value %d, "
                                    "actual missing" % (key, expected_bindings[key]))
                elif key not in expected_bindings:
                    findings.append("INVARIANT-DIRECTOR binding %s: expected none, "
                                    "actual value %d" % (key, actual_bindings[key]))
                elif actual_bindings[key] != expected_bindings[key]:
                    findings.append("INVARIANT-DIRECTOR binding %s: expected value %d, "
                                    "actual %d" % (key, expected_bindings[key],
                                                   actual_bindings[key]))

    if "signal_guid" in invariants:
        signal_guid = invariants["signal_guid"].lower()
        animators = {fid: text for fid, (cls, text) in docs.items() if cls == 95}
        receivers = {fid: text for fid, (cls, text) in docs.items()
                     if cls == 114 and script_guid(text) == SIGNAL_RECEIVER_SCRIPT_GUID}
        if not animators:
            findings.append("INVARIANT-SIGNAL: expected Animator component, actual none")
        if not receivers:
            findings.append("INVARIANT-SIGNAL: expected SignalReceiver component, actual none")
        for rfid, rtext in receivers.items():
            if signal_guid not in rtext.lower():
                findings.append("INVARIANT-SIGNAL SignalReceiver &%d: signal guid expected %s, "
                                "actual absent" % (rfid, signal_guid))
            owner = doc_owner(rtext)
            owner_doc = docs.get(owner) if owner is not None else None
            if owner_doc is None or owner_doc[0] != 1:
                findings.append("INVARIANT-SIGNAL SignalReceiver &%d: expected owner GameObject, "
                                "actual missing" % rfid)
                continue
            components = go_components(owner_doc[1])
            if rfid not in components:
                findings.append("INVARIANT-SIGNAL SignalReceiver &%d: GO &%d m_Component expected "
                                "to reference it, actual absent" % (rfid, owner))
            siblings = [afid for afid, atext in animators.items() if doc_owner(atext) == owner]
            if not siblings:
                findings.append("INVARIANT-SIGNAL: expected Animator on GO &%d with SignalReceiver "
                                "&%d, actual none" % (owner, rfid))
            for afid in siblings:
                if afid not in components:
                    findings.append("INVARIANT-SIGNAL Animator &%d: GO &%d m_Component expected to "
                                    "reference it, actual absent" % (afid, owner))

    if "login_component" in invariants:
        login = invariants["login_component"]
        ldoc = docs.get(login["file_id"])
        if ldoc is None or ldoc[0] != 114:
            findings.append("INVARIANT-LOGIN &%d: expected Login MonoBehaviour, actual %s"
                            % (login["file_id"],
                               "missing" if ldoc is None else "class %d" % ldoc[0]))
        else:
            ltext = ldoc[1]
            if script_guid(ltext) != LOGIN_SCRIPT_GUID:
                findings.append("INVARIANT-LOGIN &%d: m_Script guid expected %s, actual %s"
                                % (login["file_id"], LOGIN_SCRIPT_GUID,
                                   script_guid(ltext) or "missing"))
            owner = doc_owner(ltext)
            owner_doc = docs.get(owner) if owner is not None else None
            if owner_doc is None or owner_doc[0] != 1:
                findings.append("INVARIANT-LOGIN &%d: expected owner GameObject, actual missing"
                                % login["file_id"])
            actual_button = ref_id(doc_field(ltext, "loginButton"))
            if actual_button != login["loginButton"]:
                findings.append("INVARIANT-LOGIN &%d: loginButton expected {fileID: %d}, actual %s"
                                % (login["file_id"], login["loginButton"],
                                   actual_button if actual_button is not None else "missing"))
            actual_cinematic = ref_id(doc_field(ltext, "openingCinematic"))
            if actual_cinematic != login["openingCinematic"]:
                findings.append("INVARIANT-LOGIN &%d: openingCinematic expected {fileID: %d}, "
                                "actual %s" % (login["file_id"], login["openingCinematic"],
                                               actual_cinematic if actual_cinematic is not None
                                               else "missing"))

    for canvas in invariants["canvases"]:
        go = canvas["go"]
        go_doc = docs.get(go)
        if go_doc is None or go_doc[0] != 1:
            findings.append("INVARIANT-CANVAS &%d: expected Canvas GameObject, actual missing" % go)
            continue
        canvas_docs = [text for fid, (cls, text) in docs.items()
                       if cls == 223 and doc_owner(text) == go]
        if not canvas_docs:
            findings.append("INVARIANT-CANVAS &%d: expected Canvas component, actual missing" % go)
        else:
            ctext = canvas_docs[0]
            if doc_field(ctext, "m_RenderMode") != "1":
                findings.append("INVARIANT-CANVAS &%d: m_RenderMode expected 1 "
                                "(ScreenSpaceCamera), actual %s"
                                % (go, doc_field(ctext, "m_RenderMode") or "missing"))
            actual_camera = ref_id(doc_field(ctext, "m_Camera"))
            if actual_camera != canvas["camera"]:
                findings.append("INVARIANT-CANVAS &%d: m_Camera expected {fileID: %d}, actual %s"
                                % (go, canvas["camera"],
                                   actual_camera if actual_camera is not None else "missing"))
            actual_plane = doc_field(ctext, "m_PlaneDistance")
            if not number_close(actual_plane, canvas["plane"], 1e-4):
                findings.append("INVARIANT-CANVAS &%d: m_PlaneDistance expected %s, actual %s"
                                % (go, fmt_num(canvas["plane"]), actual_plane or "missing"))
            actual_order = doc_field(ctext, "m_SortingOrder")
            if not number_close(actual_order, canvas["order"], 1e-4):
                findings.append("INVARIANT-CANVAS &%d: m_SortingOrder expected %s, actual %s"
                                % (go, fmt_num(canvas["order"]), actual_order or "missing"))
        scaler_docs = [text for fid, (cls, text) in docs.items()
                       if cls == 114 and doc_owner(text) == go
                       and script_guid(text) == CANVAS_SCALER_SCRIPT_GUID]
        if not scaler_docs:
            findings.append("INVARIANT-SCALER &%d: expected CanvasScaler component, actual missing"
                            % go)
        else:
            stext = scaler_docs[0]
            scaler = canvas["scaler"]
            actual_res = parse_xy(doc_field(stext, "m_ReferenceResolution"))
            if not close_pair(actual_res, scaler[:2]):
                findings.append("INVARIANT-SCALER &%d: m_ReferenceResolution expected "
                                "(%s, %s), actual %s"
                                % (go, fmt_num(scaler[0]), fmt_num(scaler[1]),
                                   fmt_pair(actual_res)))
            actual_match = doc_field(stext, "m_MatchWidthOrHeight")
            if not number_close(actual_match, scaler[2], 1e-4):
                findings.append("INVARIANT-SCALER &%d: m_MatchWidthOrHeight expected %s, "
                                "actual %s" % (go, fmt_num(scaler[2]), actual_match or "missing"))

    for fid in invariants["tap_sfx_markers"]:
        doc = docs.get(fid)
        if doc is None or doc[0] != 114:
            findings.append("INVARIANT-TAPSFX &%d: expected UiTapSfxMarker MonoBehaviour, "
                            "actual missing" % fid)
            continue
        text = doc[1]
        if script_guid(text) != TAP_SFX_SCRIPT_GUID:
            findings.append("INVARIANT-TAPSFX &%d: m_Script guid expected %s, actual %s"
                            % (fid, TAP_SFX_SCRIPT_GUID, script_guid(text) or "missing"))
        if doc_field(text, "sfxName") != "sfx_ui_tap":
            findings.append("INVARIANT-TAPSFX &%d: sfxName expected sfx_ui_tap, actual %s"
                            % (fid, doc_field(text, "sfxName") or "missing"))
        owner = doc_owner(text)
        owner_doc = docs.get(owner) if owner is not None else None
        if owner_doc is None or owner_doc[0] != 1:
            findings.append("INVARIANT-TAPSFX &%d: expected owner GameObject, actual missing" % fid)

    for go in invariants.get("inactive_gos") or []:
        doc = docs.get(go)
        if doc is None or doc[0] != 1:
            findings.append("INVARIANT-INACTIVE &%d: expected GameObject present in scene, "
                            "actual %s" % (go, "missing" if doc is None else "class %d" % doc[0]))
            continue
        actual_active = doc_field(doc[1], "m_IsActive")
        if actual_active != "0":
            findings.append("INVARIANT-INACTIVE &%d: expected m_IsActive 0, actual %s"
                            % (go, actual_active or "missing"))


CAPTURE_RE = re.compile(r"^(\d+)x(\d+)$")
DEFAULT_SCALER = (900.0, 1900.0, 0.0)


def parse_capture_size(text: str) -> tuple[int, int] | None:
    match = CAPTURE_RE.match((text or "").strip())
    return (int(match.group(1)), int(match.group(2))) if match else None


def probe_scaler(contract: dict) -> tuple[float, float, float]:
    """Escaler del contrato que define el espacio de probes: invariants.canvases[0].scaler.

    Devuelve (refW, refH, match); default (900, 1900, 0) cuando `canvases` es [] (prefab v1.3,
    stage canonico 900x1900).
    """
    canvases = (contract.get("invariants") or {}).get("canvases") or []
    if not canvases:
        return DEFAULT_SCALER
    scaler = canvases[0]["scaler"]
    return (float(scaler[0]), float(scaler[1]), float(scaler[2]))


def state_probe_scaler(contract: dict, state: dict) -> tuple[float, float, float]:
    """v1.5: escaler de probes del estado = layout.scaler [W, H] si existe; si no, el del contrato.

    `layout.scaler` sobreescribe solo la resolucion de referencia; el `match` sale del escaler del
    contrato (`invariants.canvases[0].scaler[2]`, default 0).
    """
    layout = state.get("layout") if isinstance(state, dict) else None
    if isinstance(layout, dict) and isinstance(layout.get("scaler"), list) and len(layout["scaler"]) == 2:
        base = probe_scaler(contract)
        return (float(layout["scaler"][0]), float(layout["scaler"][1]), base[2])
    return probe_scaler(contract)


def probe_box(probe: dict, width: int, height: int,
              scaler: tuple[float, float, float] = DEFAULT_SCALER) -> tuple[int, int, int, int] | None:
    """rect [x, y, w, h] en unidades de canvas centradas -> pixel (left, top, right, bottom).

    x/y son el centro del probe en unidades del canvas del contrato (origen en el centro, y
    hacia arriba); w/h su tamano. La escala sale del escaler (refW, refH, match):
    s = W/refW (match 0), H/refH (match 1) o (W/refW)^(1-m)*(H/refH)^m. Mapeo:
    left = round(W/2 + (x - w/2)*s), top = round(H/2 - (y + h/2)*s), right/bottom simetricos.
    """
    ref_width, ref_height, match_value = scaler
    x, y, w, h = [float(value) for value in probe["rect"]]
    if match_value <= 0:
        scale = width / ref_width
    elif match_value >= 1:
        scale = height / ref_height
    else:
        scale = (width / ref_width) ** (1.0 - match_value) * (height / ref_height) ** match_value
    left = int(round(width / 2 + (x - w / 2) * scale))
    top = int(round(height / 2 - (y + h / 2) * scale))
    right = int(round(width / 2 + (x + w / 2) * scale))
    bottom = int(round(height / 2 - (y - h / 2) * scale))
    if right <= left or bottom <= top:
        return None
    if left < 0 or top < 0 or right > width or bottom > height:
        return None
    return left, top, right, bottom


def probe_fraction(image: Image.Image, probe: dict, width: int, height: int,
                   scaler: tuple[float, float, float] = DEFAULT_SCALER) -> tuple[float, int, int, tuple[int, int, int, int]] | None:
    box = probe_box(probe, width, height, scaler)
    if box is None:
        return None
    crop = image.crop(box)
    raw = crop.tobytes()
    ranges = probe["rgb"]
    ok = 0
    total = len(raw) // 4
    for offset in range(0, len(raw), 4):
        red = raw[offset]
        green = raw[offset + 1]
        blue = raw[offset + 2]
        if (ranges[0][0] <= red <= ranges[0][1]
                and ranges[1][0] <= green <= ranges[1][1]
                and ranges[2][0] <= blue <= ranges[2][1]):
            ok += 1
    return (ok / total if total else 0.0), ok, total, box


def capture_diff_stats(fresh: Image.Image, baseline: Image.Image, tolerance: int) -> tuple[float, float]:
    """Fraccion de pixeles malos (|delta| > tolerance en cualquier canal RGBA) y mean abs diff."""
    difference = ImageChops.difference(fresh, baseline)
    red, green, blue, alpha = difference.split()
    mask = ImageChops.lighter(ImageChops.lighter(red, green), ImageChops.lighter(blue, alpha))
    histogram = mask.histogram()
    bad = sum(histogram[tolerance + 1:])
    total = fresh.size[0] * fresh.size[1]
    # Media absoluta por canal (0..255) sobre los 4 canales.
    channel_sum = 0
    for channel in (red, green, blue, alpha):
        channel_histogram = channel.histogram()
        channel_sum += sum(value * count for value, count in enumerate(channel_histogram))
    mean_abs = channel_sum / (4.0 * total) if total else 0.0
    return (bad / total if total else 0.0), mean_abs


def check_captures(contract: dict, root: Path, fresh_override: Path | None,
                   baseline_override: Path | None) -> tuple[list[str], dict]:
    findings: list[str] = []
    capture = contract["capture"]
    fresh = Path(fresh_override) if fresh_override is not None else root / capture["fresh_dir"]
    baseline = Path(baseline_override) if baseline_override is not None else root / capture["baseline_dir"]
    sizes = capture["sizes"]
    states = capture["states"]
    tolerance = int(round(float(capture["diff"]["pixel_tolerance"])))
    bad_ratio_max = float(capture["diff"]["bad_ratio_max"])
    mean_abs_max = float(capture["diff"]["mean_abs_max"])
    probes = capture["probes"]
    checked = 0
    expected = 0
    per_state_sizes = False

    for state in states:
        state_id = state["id"]
        # v1.5: tamanos y escaler de probes propios del estado; sin override -> contrato (v1.4).
        state_sizes = state.get("sizes") or sizes
        if state.get("sizes"):
            per_state_sizes = True
        scaler = state_probe_scaler(contract, state)
        expected += len(state_sizes)
        for size in state_sizes:
            pair = parse_capture_size(size)
            if pair is None:
                findings.append("CAPTURE-SIZE %s: capture size %r is not WxH" % (state_id, size))
                continue
            width, height = pair
            name = "%s_%dx%d.png" % (state_id, width, height)
            where = "%s %dx%d" % (state_id, width, height)
            fresh_path = fresh / name
            baseline_path = baseline / name

            if not fresh_path.is_file():
                findings.append("CAPTURE-MISSING %s: expected fresh capture %s, actual missing"
                                % (where, rel_display(fresh_path, root)))
                continue
            if not capture_diff.completed_file(fresh_path):
                findings.append("CAPTURE-DECODE %s: %s does not decode"
                                % (where, rel_display(fresh_path, root)))
                continue
            with Image.open(fresh_path) as image:
                fresh_img = image.convert("RGBA")
            if fresh_img.size != (width, height):
                findings.append("CAPTURE-SIZE %s: expected %dx%d, actual %dx%d (%s)"
                                % (where, width, height, fresh_img.size[0], fresh_img.size[1],
                                   rel_display(fresh_path, root)))
                continue
            checked += 1
            colours = len(fresh_img.getcolors(maxcolors=1 << 24) or [])
            if colours < 2:
                findings.append("CAPTURE-UNIFORM %s: PNG is a single colour (%d): a uniform image "
                                "is not a capture" % (where, colours))

            if not baseline_path.is_file():
                findings.append("CAPTURE-MISSING %s: expected baseline %s, actual missing"
                                % (where, rel_display(baseline_path, root)))
            elif not capture_diff.completed_file(baseline_path):
                findings.append("CAPTURE-DECODE %s: baseline %s does not decode"
                                % (where, rel_display(baseline_path, root)))
            else:
                with Image.open(baseline_path) as image:
                    baseline_img = image.convert("RGBA")
                if baseline_img.size != (width, height):
                    findings.append("CAPTURE-SIZE %s: baseline %s expected %dx%d, actual %dx%d"
                                    % (where, rel_display(baseline_path, root), width, height,
                                       baseline_img.size[0], baseline_img.size[1]))
                else:
                    bad_ratio, mean_abs = capture_diff_stats(fresh_img, baseline_img, tolerance)
                    if bad_ratio > bad_ratio_max or mean_abs > mean_abs_max:
                        findings.append("CAPTURE-DIFF %s: bad ratio %.5f (max %.4f, |delta| > %d) "
                                        "| mean abs %.3f (max %.2f) vs %s"
                                        % (where, bad_ratio, bad_ratio_max, tolerance, mean_abs,
                                           mean_abs_max, rel_display(baseline_path, root)))

            for probe in probes:
                probe_state = probe["state"]
                if probe_state != "both" and probe_state != state_id:
                    continue
                sample = probe_fraction(fresh_img, probe, width, height, scaler)
                label = "[%s] %s" % (probe_state, probe["why"])
                if sample is None:
                    findings.append("CAPTURE-PROBE %s %s: rect %s falls outside the %dx%d capture"
                                    % (where, label, probe["rect"], width, height))
                    continue
                fraction, ok, total, box = sample
                minimum = float(probe["min_fraction"])
                if fraction < minimum - 1e-9:
                    findings.append("CAPTURE-PROBE %s %s: expected fraction >= %.2f in rgb %s, "
                                    "actual %.3f (%d/%d px at %d,%d..%d,%d)"
                                    % (where, label, minimum, probe["rgb"], fraction, ok, total,
                                       box[0], box[1], box[2], box[3]))

    info = {
        "checked": checked,
        "expected": expected,
        "states": len(states),
        "sizes": len(sizes),
        "per_state_sizes": per_state_sizes,
        "fresh": rel_display(fresh, root),
        "baseline": rel_display(baseline, root),
    }
    return findings, info


def run_check(screen: str, root: Path, no_wiring: bool = False, captures: bool = False,
              fresh: Path | None = None, baseline: Path | None = None) -> tuple[list[str], dict]:
    root = Path(root)
    contract = sc.load_contract(screen, root=root)
    findings: list[str] = []

    # CONTRACT: procedencia completa + aprobacion approved (ademas del esquema).
    for piece in contract["pieces"]:
        pid = piece["id"]
        prov = piece["provenance"]
        state = (prov.get("approval") or {}).get("state")
        if state != "approved":
            findings.append("CONTRACT %s: approval.state expected 'approved', actual %r"
                            % (pid, state))
            continue
        approved_rel = prov.get("approved_piece")
        approved_path = root / approved_rel if approved_rel else None
        if approved_path is None or not approved_path.is_file():
            findings.append("CONTRACT %s: approved_piece expected existing file %r, actual missing"
                            % (pid, approved_rel))
            continue
        actual_sha = sha256_of(approved_path)
        expected_sha = (prov.get("approved_sha256") or "").strip().lower()
        if actual_sha != expected_sha:
            findings.append("CONTRACT %s: approved_sha256 expected %s, actual %s (%s)"
                            % (pid, expected_sha, actual_sha, approved_rel))

    manifest_file = kit.manifest_path(screen, root)
    manifest: dict | None = None
    if not manifest_file.is_file():
        findings.append("ASSET-MANIFEST: expected build manifest %s, actual missing"
                        % rel_display(manifest_file, root))
    else:
        manifest = json.loads(manifest_file.read_text(encoding="utf-8"))
        if not isinstance(manifest, dict) or not isinstance(manifest.get("pieces"), dict):
            raise ValueError("%s: invalid build manifest structure"
                             % rel_display(manifest_file, root))
        if manifest.get("screen") != screen:
            findings.append("ASSET-MANIFEST: screen expected %r, actual %r"
                            % (screen, manifest.get("screen")))

    ledger_rows = ledger_mod.read_deliveries(kit.deliveries_path(root))

    check_assets(contract, root, manifest, ledger_rows, findings)
    check_metas(contract, screen, root, manifest, findings)
    check_guid_reused(contract, screen, root, findings)

    scene_rel = contract["scene"]
    scene_path = root / scene_rel
    scene_text = scene_path.read_text(encoding="utf-8", errors="replace")
    docs = wiring.documents(scene_path)
    piece_hex = {piece["id"]: sc.guid_hex(sc.piece_guid(screen, piece["id"]))
                 for piece in contract["pieces"]}
    if not no_wiring:
        check_wiring(contract, screen, docs, scene_text, scene_rel, piece_hex, findings, root)
    check_invariants(contract, docs, findings, piece_hex)

    info = {"pieces": len(contract["pieces"]), "nodes": len(contract["nodes"])}
    if captures:
        capture_findings, capture_info = check_captures(contract, root, fresh, baseline)
        findings.extend(capture_findings)
        info["captures"] = capture_info
    return findings, info


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Gate estatico del Screen Kit v1.")
    parser.add_argument("--screen", required=True,
                        help="screen id (contrato Docs/art/screens/<screen>.md)")
    parser.add_argument("--no-wiring", action="store_true",
                        help="saltea las reglas WIRE-* (util antes de cablear la escena, P2)")
    parser.add_argument("--captures", action="store_true",
                        help="agrega las reglas CAPTURE-* (capturas frescas vs baselines + probes)")
    parser.add_argument("--fresh", type=Path, default=None,
                        help="dir de capturas frescas (default: capture.fresh_dir del contrato)")
    parser.add_argument("--baseline", type=Path, default=None,
                        help="dir de baselines (default: capture.baseline_dir del contrato)")
    parser.add_argument("--root", default=str(sc.REPO_ROOT), help=argparse.SUPPRESS)
    args = parser.parse_args(argv)

    if (args.fresh is not None or args.baseline is not None) and not args.captures:
        print("ERROR: --fresh/--baseline requieren --captures", file=sys.stderr)
        return 2

    try:
        findings, info = run_check(args.screen, Path(args.root), no_wiring=args.no_wiring,
                                   captures=args.captures, fresh=args.fresh,
                                   baseline=args.baseline)
    except sc.ContractError as error:
        print("CONTRACT %s" % error)
        return 2
    except (OSError, ValueError, ledger_mod.LedgerError, json.JSONDecodeError) as error:
        print("ERROR: %s" % error, file=sys.stderr)
        return 2

    print("SCREEN      %s (%d piezas, %d nodos)" % (args.screen, info["pieces"], info["nodes"]))
    print("WIRING      %s" % ("skipped (--no-wiring)" if args.no_wiring else "checked"))
    if args.captures:
        captures = info["captures"]
        layout_text = ("%d estado(s) x tamanos por estado" % captures["states"]
                       if captures["per_state_sizes"]
                       else "%d estado(s) x %d tamano(s)" % (captures["states"], captures["sizes"]))
        print("CAPTURES    checked (%d/%d archivos | %s | fresh=%s | "
              "baseline=%s)" % (captures["checked"], captures["expected"], layout_text,
                                captures["fresh"], captures["baseline"]))
    else:
        print("CAPTURES    skipped (--captures)")
    for finding in findings:
        print(finding)
    print("RESULTADO   %s  (%d hallazgos)"
          % ("PASS" if not findings else "FAIL", len(findings)))
    return 1 if findings else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
