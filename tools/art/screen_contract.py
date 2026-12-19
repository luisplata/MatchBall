#!/usr/bin/env python3
"""Contrato de pantalla del Screen Kit v1: parser, validador de esquema y GUID de pieza.

Un contrato es `Docs/art/screens/<screen>.md`: prosa para humanos + EXACTAMENTE un bloque
cercado ```json con el esquema de la pantalla (misma regla de "un solo bloque maquina" que
usan `ArtContractManifest.cs` y `check_capture_diff.py`). Este modulo usa SOLO stdlib
(json, hashlib, re, pathlib): no importa PyYAML ni toca Unity.

Reglas:
    load_contract(screen)      lee y valida el contrato; error -> ContractError (CLI exit 2)
    piece_guid(screen, id)     md5("darkvoid.screenkit/v1:{screen}:{piece_id}") en 8-4-4-4-12
    ContractError              contrato ilegible o con un campo invalido (nombra archivo+campo)
    ProvenanceError            pieza no aprobada / sin procedencia / sha distinto (builder exit 3)

La validacion de esquema cubre: version, screen, scene existente, reference, budget, frame,
pieces (id unico, output bajo Assets/Art/UI/<Screen>/ o <art_dir> si el contrato lo declara,
regex de archivo, px/max_tex <= 2048, alpha, procedencia por source con campos requeridos
—composite exige inputs existentes con sha256 real—, approval.state, build op en allowlist),
nodes (pieza existente, GO/componente existentes en el YAML de la escena, rect, label con
outlineColor/outlineWidth opcionales), invariants (director_bindings/signal_guid/
login_component opcionales; expected_fields e inactive_gos opcionales) y capture (v1.2: cada
estado acepta `place` opcional —lista de {go, rect_file_id, anchoredPosition} con ids presentes
en la escena, 2 numeros finitos y rect_file_id unico en el estado—; ausente en contratos v1.1).
El builder
NO confia en que la validacion de esquema baste: vuelve a exigir approval.state ==
"approved", archivo aprobado existente y sha256. Nada de esto escribe.

Uso:
    python -c "import sys; sys.path.insert(0,'tools/art'); import screen_contract as s; \
print(s.piece_guid('splash','ui_splash_bg_01'))"
"""

from __future__ import annotations

import hashlib
import json
import math
import re
from pathlib import Path, PurePosixPath

REPO_ROOT = Path(__file__).resolve().parents[2]
SCREENS_DIR = Path("Docs") / "art" / "screens"
ASSET_ROOT = "Assets/Art/UI"
MAX_TEXTURE_SIZE = 2048

FILENAME_RE = re.compile(r"^[a-z0-9]+(_[a-z0-9]+)+_[0-9]{2}\.png$")
ID_RE = re.compile(r"^[a-z0-9]+(_[a-z0-9]+)*$")
SIZE_RE = re.compile(r"^[1-9][0-9]*x[1-9][0-9]*$")
HEX64_RE = re.compile(r"^[0-9a-f]{64}$")
HEX32_RE = re.compile(r"^[0-9a-f]{32}$")
SCREEN_RE = re.compile(r"^[a-z0-9]+$")
ART_DIR_RE = re.compile(r"^[A-Z][A-Za-z0-9]*$")
FIELD_ID_RE = re.compile(r"^-?\d+$")

APPROVAL_STATES = ("pending", "approved", "rejected", "retired")
PROVENANCE_SOURCES = ("layer", "svg", "composite")
ALPHA_RULES = ("opaque", "cutout")
BUILD_OPS = ("fit", "trim_alpha", "composite")
FIT_MODES = ("cover", "contain", "stretch")
RESAMPLES = ("lanczos",)

JSON_BLOCK_RE = re.compile(r"^```json[ \t]*\r?\n(.*?)\r?\n```[ \t]*$", re.MULTILINE | re.DOTALL)
DOC_ID_RE = re.compile(r"^--- !u!\d+ &(-?\d+)\s*$", re.MULTILINE)


class ContractError(Exception):
    """El contrato no se puede leer o no cumple el esquema: el CLI sale 2."""


class ProvenanceError(Exception):
    """La pieza no esta aprobada, le falta procedencia o su sha no coincide: el builder sale 3."""


def screen_dir(screen: str, contract: dict | None = None) -> str:
    """Carpeta de Assets para una pantalla: 'splash' -> 'Splash'.

    Si el contrato declara `art_dir` no nulo, ese valor manda ('demo' + MainMenu -> 'MainMenu').
    """
    if isinstance(contract, dict) and contract.get("art_dir") is not None:
        return contract["art_dir"]
    return screen[:1].upper() + screen[1:]


def contract_path(screen: str, root: Path = REPO_ROOT) -> Path:
    return Path(root) / SCREENS_DIR / ("%s.md" % screen)


def piece_guid(screen: str, piece_id: str) -> str:
    """GUID deterministico de pieza: md5('darkvoid.screenkit/v1:{screen}:{piece_id}') 8-4-4-4-12."""
    digest = hashlib.md5(("darkvoid.screenkit/v1:%s:%s" % (screen, piece_id)).encode("utf-8")).hexdigest()
    return "%s-%s-%s-%s-%s" % (digest[0:8], digest[8:12], digest[12:16], digest[16:20], digest[20:32])


def guid_hex(guid: str) -> str:
    """GUID 8-4-4-4-12 a los 32 hex que usa Unity en YAML (sin guiones)."""
    return guid.replace("-", "").lower()


def extract_json_block(text: str, label: str) -> object:
    """Extrae el unico bloque cercado ```json de un texto y lo parsea."""
    matches = JSON_BLOCK_RE.findall(text)
    if len(matches) != 1:
        raise ContractError("%s: expected exactly one fenced ```json block, found %d"
                            % (label, len(matches)))
    try:
        return json.loads(matches[0])
    except json.JSONDecodeError as error:
        raise ContractError("%s: invalid JSON in ```json block: %s" % (label, error)) from None


def _fail(label: str, field: str, message: str) -> None:
    raise ContractError("%s: %s: %s" % (label, field, message))


def _is_int(value: object) -> bool:
    return isinstance(value, int) and not isinstance(value, bool)


def _is_number(value: object) -> bool:
    return isinstance(value, (int, float)) and not isinstance(value, bool)


def _require(obj: object, key: str, where: str, label: str) -> object:
    if not isinstance(obj, dict):
        _fail(label, where, "expected an object")
    if key not in obj or obj[key] is None:
        _fail(label, ("%s.%s" % (where, key)) if where else key, "missing required field")
    return obj[key]


def _req_str(obj: object, key: str, where: str, label: str) -> str:
    value = _require(obj, key, where, label)
    if not isinstance(value, str) or not value.strip():
        _fail(label, ("%s.%s" % (where, key)) if where else key, "must be a non-empty string")
    return value


def _req_int(obj: object, key: str, where: str, label: str) -> int:
    value = _require(obj, key, where, label)
    if not _is_int(value):
        _fail(label, ("%s.%s" % (where, key)) if where else key, "must be an integer")
    return value


def _req_number(obj: object, key: str, where: str, label: str) -> float:
    value = _require(obj, key, where, label)
    if not _is_number(value):
        _fail(label, ("%s.%s" % (where, key)) if where else key, "must be a number")
    return value


def _req_list(obj: object, key: str, where: str, label: str) -> list:
    value = _require(obj, key, where, label)
    if not isinstance(value, list):
        _fail(label, ("%s.%s" % (where, key)) if where else key, "must be a list")
    return value


def _req_dict(obj: object, key: str, where: str, label: str) -> dict:
    value = _require(obj, key, where, label)
    if not isinstance(value, dict):
        _fail(label, ("%s.%s" % (where, key)) if where else key, "must be an object")
    return value


def _check_number_list(value: object, length: int, field: str, label: str) -> None:
    if not isinstance(value, list) or len(value) != length or not all(_is_number(v) for v in value):
        _fail(label, field, "must be a list of %d numbers" % length)


def _check_hex(value: object, pattern: re.Pattern, field: str, label: str) -> None:
    if not isinstance(value, str) or not pattern.match(value):
        _fail(label, field, "must match %s" % pattern.pattern)


def _check_frame(frame: dict, label: str) -> None:
    authoring = _req_str(frame, "authoring", "frame", label)
    if not SIZE_RE.match(authoring):
        _fail(label, "frame.authoring", "must be WxH")
    sizes = _req_list(frame, "sizes", "frame", label)
    if not sizes:
        _fail(label, "frame.sizes", "must not be empty")
    for index, size in enumerate(sizes):
        if not isinstance(size, str) or not SIZE_RE.match(size):
            _fail(label, "frame.sizes[%d]" % index, "must be WxH")
    if authoring not in sizes:
        _fail(label, "frame.sizes", "must include frame.authoring %s" % authoring)
    safe_core = _req_str(frame, "safe_core", "frame", label)
    if safe_core not in sizes:
        _fail(label, "frame.safe_core", "must be one of frame.sizes")
    _req_number(frame, "units_per_px_at_900", "frame", label)


def _check_provenance(piece: dict, where: str, label: str, root: Path) -> None:
    prov = _req_dict(piece, "provenance", where, label)
    pwhere = "%s.provenance" % where
    source = _req_str(prov, "source", pwhere, label)
    if source not in PROVENANCE_SOURCES:
        _fail(label, "%s.source" % pwhere, "must be one of %s" % (PROVENANCE_SOURCES,))

    if source == "layer":
        layer = _req_dict(prov, "layer", pwhere, label)
        lwhere = "%s.layer" % pwhere
        for key in ("workspace_id", "reference_set_id", "workflow", "prompt", "candidate_asset_id"):
            _req_str(layer, key, lwhere, label)
        if "cu_cost" in layer and layer["cu_cost"] is not None and not _is_number(layer["cu_cost"]):
            _fail(label, "%s.cu_cost" % lwhere, "must be a number")
    elif source == "svg":
        svg = _req_dict(prov, "svg", pwhere, label)
        swhere = "%s.svg" % pwhere
        src = _req_str(svg, "source", swhere, label)
        if not (Path(root) / src).is_file():
            _fail(label, "%s.source" % swhere, "file not found: %s" % src)
        if "viewBox" in svg and not isinstance(svg["viewBox"], str):
            _fail(label, "%s.viewBox" % swhere, "must be a string")
    else:  # composite
        inputs = _req_list(prov, "inputs", pwhere, label)
        if not inputs:
            _fail(label, "%s.inputs" % pwhere, "must not be empty")
        for index, entry in enumerate(inputs):
            ewhere = "%s.inputs[%d]" % (pwhere, index)
            if not isinstance(entry, dict):
                _fail(label, ewhere, "must be an object")
            input_rel = _req_str(entry, "path", ewhere, label)
            _check_hex(_require(entry, "sha256", ewhere, label), HEX64_RE, "%s.sha256" % ewhere, label)
            input_path = Path(root) / input_rel
            if not input_path.is_file():
                _fail(label, "%s.path" % ewhere, "file not found: %s" % input_rel)
            actual_sha = hashlib.sha256(input_path.read_bytes()).hexdigest()
            if actual_sha != entry["sha256"]:
                _fail(label, "%s.sha256" % ewhere,
                      "expected %s, actual %s" % (entry["sha256"], actual_sha))
        _req_str(prov, "recipe", pwhere, label)

    if "slot" in prov and not isinstance(prov["slot"], dict):
        _fail(label, "%s.slot" % pwhere, "must be an object")

    approval = _req_dict(prov, "approval", pwhere, label)
    awhere = "%s.approval" % pwhere
    state = _req_str(approval, "state", awhere, label)
    if state not in APPROVAL_STATES:
        _fail(label, "%s.state" % awhere, "must be one of %s" % (APPROVAL_STATES,))
    if state == "approved":
        for key in ("approved_by", "date", "review_url"):
            _req_str(approval, key, awhere, label)
        _req_str(prov, "approved_piece", pwhere, label)
        sha = _require(prov, "approved_sha256", pwhere, label)
        _check_hex(sha, HEX64_RE, "%s.approved_sha256" % pwhere, label)
    else:
        if "approved_piece" in prov and prov["approved_piece"] is not None and not isinstance(prov["approved_piece"], str):
            _fail(label, "%s.approved_piece" % pwhere, "must be a string")
        if "approved_sha256" in prov and prov["approved_sha256"] not in (None, ""):
            _check_hex(prov["approved_sha256"], HEX64_RE, "%s.approved_sha256" % pwhere, label)


def _check_build(piece: dict, where: str, label: str) -> None:
    build = _req_dict(piece, "build", where, label)
    bwhere = "%s.build" % where
    op = _req_str(build, "op", bwhere, label)
    if op not in BUILD_OPS:
        _fail(label, "%s.op" % bwhere, "must be one of %s" % (BUILD_OPS,))
    px = piece["px"]
    if op == "fit":
        fit = _req_str(build, "fit", bwhere, label)
        if fit not in FIT_MODES:
            _fail(label, "%s.fit" % bwhere, "must be one of %s" % (FIT_MODES,))
        resample = _req_str(build, "resample", bwhere, label)
        if resample not in RESAMPLES:
            _fail(label, "%s.resample" % bwhere, "must be one of %s" % (RESAMPLES,))
        to = _req_list(build, "to", bwhere, label)
        if to != px:
            _fail(label, "%s.to" % bwhere, "must equal piece px %s" % (px,))
    elif op == "trim_alpha":
        if "to" in build and build["to"] != px:
            _fail(label, "%s.to" % bwhere, "must equal piece px %s" % (px,))
    else:  # composite
        to = _req_list(build, "to", bwhere, label)
        if to != px:
            _fail(label, "%s.to" % bwhere, "must equal piece px %s" % (px,))
        layers = _req_list(build, "layers", bwhere, label)
        if not layers:
            _fail(label, "%s.layers" % bwhere, "must not be empty")
        for index, layer in enumerate(layers):
            lwhere = "%s.layers[%d]" % (bwhere, index)
            if not isinstance(layer, dict):
                _fail(label, lwhere, "must be an object")
            _req_str(layer, "path", lwhere, label)
            if "rect" in layer:
                _check_number_list(layer["rect"], 4, "%s.rect" % lwhere, label)
            if "center" in layer:
                _check_number_list(layer["center"], 2, "%s.center" % lwhere, label)
            if not any(key in layer for key in ("rect", "center", "cover")):
                _fail(label, lwhere, "needs one of rect, center or cover")


def _check_nodes(nodes: list, piece_ids: set[str], scene_ids: set[int], label: str) -> None:
    if not nodes:
        _fail(label, "nodes", "must not be empty")
    referenced: set[str] = set()
    for index, node in enumerate(nodes):
        where = "nodes[%d]" % index
        if not isinstance(node, dict):
            _fail(label, where, "must be an object")
        piece = _req_str(node, "piece", where, label)
        if piece not in piece_ids:
            _fail(label, "%s.piece" % where, "unknown piece id %r" % piece)
        referenced.add(piece)
        go = _req_int(node, "go", where, label)
        if go not in scene_ids:
            _fail(label, "%s.go" % where, "GameObject fileID %d not found in scene" % go)
        _req_str(node, "path", where, label)
        _req_str(node, "component", where, label)
        file_id = _req_int(node, "file_id", where, label)
        if file_id not in scene_ids:
            _fail(label, "%s.file_id" % where, "component fileID %d not found in scene" % file_id)
        _req_str(node, "field", where, label)
        _req_int(node, "file_id_ref", where, label)
        rect = _req_dict(node, "rect", where, label)
        for key in ("anchorMin", "anchorMax", "pos", "sizeDelta", "pivot"):
            _check_number_list(_require(rect, key, "%s.rect" % where, label), 2,
                               "%s.rect.%s" % (where, key), label)
        if "color" in node:
            _check_number_list(node["color"], 4, "%s.color" % where, label)
        if "preserveAspect" in node and node["preserveAspect"] not in (0, 1):
            _fail(label, "%s.preserveAspect" % where, "must be 0 or 1")
        if "fitter" in node:
            fitter = node["fitter"]
            fwhere = "%s.fitter" % where
            if not isinstance(fitter, dict):
                _fail(label, fwhere, "must be an object")
            _req_int(fitter, "go", fwhere, label)
            _req_int(fitter, "component", fwhere, label)
            _req_int(fitter, "aspectMode", fwhere, label)
            _req_number(fitter, "aspectRatio", fwhere, label)
        if "button" in node:
            button = node["button"]
            bwhere = "%s.button" % where
            if not isinstance(button, dict):
                _fail(label, bwhere, "must be an object")
            _req_int(button, "component", bwhere, label)
            _req_int(button, "transition", bwhere, label)
            _req_int(button, "targetGraphic", bwhere, label)
        if "label" in node:
            label_obj = node["label"]
            lwhere = "%s.label" % where
            if not isinstance(label_obj, dict):
                _fail(label, lwhere, "must be an object")
            _req_int(label_obj, "go", lwhere, label)
            _req_int(label_obj, "component", lwhere, label)
            _req_str(label_obj, "text", lwhere, label)
            _check_number_list(_require(label_obj, "color", lwhere, label), 4,
                               "%s.color" % lwhere, label)
            _req_number(label_obj, "fontSize", lwhere, label)
            _req_int(label_obj, "fontStyle", lwhere, label)
            if "outlineColor" in label_obj:
                outline = label_obj["outlineColor"]
                _check_number_list(outline, 4, "%s.outlineColor" % lwhere, label)
                if not all(0 <= value <= 1 for value in outline):
                    _fail(label, "%s.outlineColor" % lwhere,
                          "must be 4 numbers each within 0..1")
            if "outlineWidth" in label_obj:
                width = label_obj["outlineWidth"]
                if not _is_number(width) or not 0 <= width <= 1:
                    _fail(label, "%s.outlineWidth" % lwhere,
                          "must be a number within 0..1")
    missing = sorted(piece_ids - referenced)
    if missing:
        _fail(label, "nodes", "pieces not referenced by any node: %s" % ", ".join(missing))


def _check_invariants(invariants: dict, label: str) -> None:
    where = "invariants"
    forbidden = _req_list(invariants, "forbidden_guids_in_scene", where, label)
    for index, value in enumerate(forbidden):
        _check_hex(value, HEX32_RE, "%s.forbidden_guids_in_scene[%d]" % (where, index), label)
    preserve = _req_list(invariants, "preserve_docs", where, label)
    for index, value in enumerate(preserve):
        if not _is_int(value):
            _fail(label, "%s.preserve_docs[%d]" % (where, index), "must be an integer fileID")
    # director_bindings / signal_guid / login_component son opcionales desde v1.1: se validan
    # como siempre solo cuando el contrato los declara.
    if "director_bindings" in invariants:
        bindings = _req_dict(invariants, "director_bindings", where, label)
        if not bindings:
            _fail(label, "%s.director_bindings" % where, "must not be empty")
        for key, value in bindings.items():
            if not isinstance(key, str) or not _is_int(value):
                _fail(label, "%s.director_bindings" % where, "must map string key to integer fileID")
    if "signal_guid" in invariants:
        _check_hex(_require(invariants, "signal_guid", where, label), HEX32_RE,
                   "%s.signal_guid" % where, label)
    if "login_component" in invariants:
        login = _req_dict(invariants, "login_component", where, label)
        for key in ("file_id", "loginButton", "openingCinematic"):
            _req_int(login, key, "%s.login_component" % where, label)
    if "director_bindings" in invariants and "login_component" not in invariants:
        _fail(label, "invariants.login_component",
              "required when director_bindings is declared")
    if "expected_fields" in invariants:
        expected_fields = _req_dict(invariants, "expected_fields", where, label)
        ewhere_all = "%s.expected_fields" % where
        for fid, fields in expected_fields.items():
            fwhere = "%s.%s" % (ewhere_all, fid)
            if not isinstance(fid, str) or not FIELD_ID_RE.match(fid):
                _fail(label, fwhere, "key must be an integer fileID string")
            if not isinstance(fields, dict) or not fields:
                _fail(label, fwhere, "must be a non-empty object mapping field -> expected string")
            for key, value in fields.items():
                if not isinstance(key, str) or not key.strip():
                    _fail(label, fwhere, "field name must be a non-empty string")
                if not isinstance(value, str):
                    _fail(label, "%s.%s" % (fwhere, key), "expected value must be a string")
    if "inactive_gos" in invariants:
        inactive = _req_list(invariants, "inactive_gos", where, label)
        seen_inactive: set[int] = set()
        for index, value in enumerate(inactive):
            if not _is_int(value):
                _fail(label, "%s.inactive_gos[%d]" % (where, index), "must be an integer fileID")
            if value in seen_inactive:
                _fail(label, "%s.inactive_gos[%d]" % (where, index),
                      "duplicate GameObject fileID %d" % value)
            seen_inactive.add(value)
    canvases = _req_list(invariants, "canvases", where, label)
    if not canvases:
        _fail(label, "%s.canvases" % where, "must not be empty")
    for index, canvas in enumerate(canvases):
        cwhere = "%s.canvases[%d]" % (where, index)
        if not isinstance(canvas, dict):
            _fail(label, cwhere, "must be an object")
        for key in ("go", "order", "camera", "plane"):
            _req_int(canvas, key, cwhere, label)
        scaler = _req_list(canvas, "scaler", cwhere, label)
        if len(scaler) != 3 or not all(_is_number(v) for v in scaler):
            _fail(label, "%s.scaler" % cwhere, "must be [width, height, match]")
    tap = _req_list(invariants, "tap_sfx_markers", where, label)
    for index, value in enumerate(tap):
        if not _is_int(value):
            _fail(label, "%s.tap_sfx_markers[%d]" % (where, index), "must be an integer fileID")


def _check_capture(capture: dict, label: str, scene_ids: set[int]) -> None:
    where = "capture"
    _req_str(capture, "fresh_dir", where, label)
    _req_str(capture, "baseline_dir", where, label)
    sizes = _req_list(capture, "sizes", where, label)
    if not sizes:
        _fail(label, "%s.sizes" % where, "must not be empty")
    for index, size in enumerate(sizes):
        if not isinstance(size, str) or not SIZE_RE.match(size):
            _fail(label, "%s.sizes[%d]" % (where, index), "must be WxH")
    states = _req_list(capture, "states", where, label)
    if not states:
        _fail(label, "%s.states" % where, "must not be empty")
    state_ids: set[str] = set()
    for index, state in enumerate(states):
        swhere = "%s.states[%d]" % (where, index)
        if not isinstance(state, dict):
            _fail(label, swhere, "must be an object")
        state_id = _req_str(state, "id", swhere, label)
        if state_id in state_ids:
            _fail(label, "%s.id" % swhere, "duplicate state id %r" % state_id)
        state_ids.add(state_id)
        for key in ("show", "hide"):
            ids = _req_list(state, key, swhere, label)
            for pos, value in enumerate(ids):
                if not _is_int(value):
                    _fail(label, "%s.%s[%d]" % (swhere, key, pos), "must be an integer fileID")
        # v1.2: `place` opcional (override de anchoredPosition en memoria). Ausente en v1.1.
        if "place" in state:
            place = state["place"]
            pwhere = "%s.place" % swhere
            if not isinstance(place, list):
                _fail(label, pwhere, "must be a list")
            allowed = {"go", "rect_file_id", "anchoredPosition"}
            seen_rects: set[int] = set()
            for pos, item in enumerate(place):
                iwhere = "%s[%d]" % (pwhere, pos)
                if not isinstance(item, dict):
                    _fail(label, iwhere, "must be an object")
                keys = set(item.keys())
                if keys != allowed:
                    details = []
                    missing = sorted(allowed - keys)
                    extra = sorted(keys - allowed)
                    if missing:
                        details.append("missing %s" % ", ".join(missing))
                    if extra:
                        details.append("unknown key(s) %s" % ", ".join(extra))
                    _fail(label, iwhere, "keys must be exactly go, rect_file_id, anchoredPosition (%s)"
                          % "; ".join(details))
                for key in ("go", "rect_file_id"):
                    value = item[key]
                    if not _is_int(value):
                        _fail(label, "%s.%s" % (iwhere, key), "must be an integer fileID")
                    if value not in scene_ids:
                        _fail(label, "%s.%s" % (iwhere, key),
                              "fileID %d not found in scene" % value)
                rect_id = item["rect_file_id"]
                if rect_id in seen_rects:
                    _fail(label, "%s.rect_file_id" % iwhere,
                          "duplicate rect_file_id %d in state %r" % (rect_id, state_id))
                seen_rects.add(rect_id)
                coords = item["anchoredPosition"]
                if not isinstance(coords, list) or len(coords) != 2:
                    _fail(label, "%s.anchoredPosition" % iwhere, "must be a list of 2 numbers")
                for pos_c, value in enumerate(coords):
                    if not _is_number(value) or not math.isfinite(value):
                        _fail(label, "%s.anchoredPosition[%d]" % (iwhere, pos_c),
                              "must be a finite number")
    diff = _req_dict(capture, "diff", where, label)
    for key in ("pixel_tolerance", "bad_ratio_max", "mean_abs_max"):
        _req_number(diff, key, "%s.diff" % where, label)
    probes = _req_list(capture, "probes", where, label)
    for index, probe in enumerate(probes):
        pwhere = "%s.probes[%d]" % (where, index)
        if not isinstance(probe, dict):
            _fail(label, pwhere, "must be an object")
        probe_state = _req_str(probe, "state", pwhere, label)
        if probe_state != "both" and probe_state not in state_ids:
            _fail(label, "%s.state" % pwhere, "must be 'both' or one of %s" % sorted(state_ids))
        rect = _req_list(probe, "rect", pwhere, label)
        if len(rect) != 4 or not all(_is_number(v) for v in rect):
            _fail(label, "%s.rect" % pwhere, "must be [x, y, w, h]")
        rgb = _req_list(probe, "rgb", pwhere, label)
        if len(rgb) != 3:
            _fail(label, "%s.rgb" % pwhere, "must be three [min, max] channel ranges")
        for channel, pair in enumerate(rgb):
            if (not isinstance(pair, list) or len(pair) != 2
                    or not all(_is_number(v) for v in pair) or pair[0] > pair[1]):
                _fail(label, "%s.rgb[%d]" % (pwhere, channel), "must be [min, max]")
        fraction = _req_number(probe, "min_fraction", pwhere, label)
        if not 0 <= fraction <= 1:
            _fail(label, "%s.min_fraction" % pwhere, "must be within 0..1")
        _req_str(probe, "why", pwhere, label)


def validate_contract(data: object, label: str, screen: str | None = None,
                      root: Path = REPO_ROOT) -> dict:
    """Valida el dict del contrato y devuelve el mismo dict (o levanta ContractError)."""
    if not isinstance(data, dict):
        raise ContractError("%s: root: contract must be a JSON object" % label)
    version = _req_int(data, "version", "", label)
    if version != 1:
        _fail(label, "version", "must be 1")
    screen_name = _req_str(data, "screen", "", label)
    if not SCREEN_RE.match(screen_name):
        _fail(label, "screen", "must be lowercase alphanumeric")
    if screen is not None and screen_name != screen:
        _fail(label, "screen", "is %r, expected %r" % (screen_name, screen))
    if data.get("art_dir") is not None:
        art_dir = data["art_dir"]
        if not isinstance(art_dir, str) or not ART_DIR_RE.match(art_dir):
            _fail(label, "art_dir",
                  "must be a single PascalCase folder segment (e.g. MainMenu)")

    scene = _req_str(data, "scene", "", label)
    scene_path = Path(root) / scene
    if not scene_path.is_file():
        _fail(label, "scene", "file not found: %s" % scene)

    reference = _req_dict(data, "reference", "", label)
    concept = _req_str(reference, "concept", "reference", label)
    if not (Path(root) / concept).is_file():
        _fail(label, "reference.concept", "file not found: %s" % concept)
    _req_str(reference, "wave", "reference", label)

    budget = _req_dict(data, "budget", "", label)
    estimated = _req_number(budget, "estimated_cu", "budget", label)
    spent = _req_number(budget, "spent_cu", "budget", label)
    if estimated < 0 or spent < 0:
        _fail(label, "budget", "CU values must be non-negative")

    _check_frame(_req_dict(data, "frame", "", label), label)

    pieces = _req_list(data, "pieces", "", label)
    if not pieces:
        _fail(label, "pieces", "must not be empty")
    expected_parent = "%s/%s" % (ASSET_ROOT, screen_dir(screen_name, data))
    piece_ids: set[str] = set()
    for index, piece in enumerate(pieces):
        where = "pieces[%d]" % index
        if not isinstance(piece, dict):
            _fail(label, where, "must be an object")
        piece_id = _req_str(piece, "id", where, label)
        if not ID_RE.match(piece_id):
            _fail(label, "%s.id" % where, "must be lowercase snake_case")
        if piece_id in piece_ids:
            _fail(label, "%s.id" % where, "duplicate piece id %r" % piece_id)
        piece_ids.add(piece_id)

        output = _req_str(piece, "output", where, label)
        out_path = PurePosixPath(output)
        if ".." in out_path.parts or out_path.is_absolute():
            _fail(label, "%s.output" % where, "must be a relative path under %s/" % expected_parent)
        if out_path.parent.as_posix() != expected_parent:
            _fail(label, "%s.output" % where,
                  "must live directly under %s/ (got %s)" % (expected_parent, out_path.parent.as_posix()))
        if not FILENAME_RE.match(out_path.name):
            _fail(label, "%s.output" % where,
                  "filename %r does not match %s" % (out_path.name, FILENAME_RE.pattern))
        if out_path.name != "%s.png" % piece_id:
            _fail(label, "%s.output" % where, "filename must be %s.png" % piece_id)

        px = _req_list(piece, "px", where, label)
        if len(px) != 2 or not all(_is_int(v) and v > 0 for v in px):
            _fail(label, "%s.px" % where, "must be [width, height] positive integers")
        if max(px) > MAX_TEXTURE_SIZE:
            _fail(label, "%s.px" % where, "max dimension %d exceeds %d" % (max(px), MAX_TEXTURE_SIZE))
        alpha = _req_str(piece, "alpha", where, label)
        if alpha not in ALPHA_RULES:
            _fail(label, "%s.alpha" % where, "must be one of %s" % (ALPHA_RULES,))

        sprite = _req_dict(piece, "sprite", where, label)
        swhere = "%s.sprite" % where
        mode = _req_int(sprite, "mode", swhere, label)
        if mode != 1:
            _fail(label, "%s.mode" % swhere, "must be 1 (Single)")
        ppu = _req_number(sprite, "ppu", swhere, label)
        if ppu <= 0:
            _fail(label, "%s.ppu" % swhere, "must be positive")
        max_tex = _req_int(sprite, "max_tex", swhere, label)
        if max_tex > MAX_TEXTURE_SIZE:
            _fail(label, "%s.max_tex" % swhere, "must be <= %d" % MAX_TEXTURE_SIZE)
        if max(px) > max_tex:
            _fail(label, "%s.max_tex" % swhere, "must be >= max(px) (%d)" % max(px))
        _check_number_list(_require(sprite, "pivot", swhere, label), 2, "%s.pivot" % swhere, label)
        _check_number_list(_require(sprite, "border", swhere, label), 4, "%s.border" % swhere, label)

        _check_provenance(piece, where, label, root)
        _check_build(piece, where, label)

    scene_text = scene_path.read_text(encoding="utf-8", errors="replace")
    scene_ids = {int(match) for match in DOC_ID_RE.findall(scene_text)}
    _check_nodes(_req_list(data, "nodes", "", label), piece_ids, scene_ids, label)
    _check_invariants(_req_dict(data, "invariants", "", label), label)
    _check_capture(_req_dict(data, "capture", "", label), label, scene_ids)
    return data


def load_contract(screen: str, root: Path = REPO_ROOT, path: Path | None = None) -> dict:
    """Lee `Docs/art/screens/<screen>.md` (o `path`), extrae el bloque JSON y lo valida."""
    root = Path(root)
    chosen = Path(path) if path is not None else contract_path(screen, root)
    label = chosen.as_posix()
    if not chosen.is_file():
        raise ContractError("%s: contract file not found" % label)
    try:
        text = chosen.read_text(encoding="utf-8")
    except OSError as error:
        raise ContractError("%s: cannot read: %s" % (label, error)) from None
    data = extract_json_block(text, label)
    return validate_contract(data, label, screen=screen, root=root)
