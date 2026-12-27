#!/usr/bin/env python3
"""Selftest del Screen Kit v1: casos falsables, todo bajo `Temp/screen-kit-selftest/`.

No escribe `Assets/` ni `Docs/` del repo: cada caso arma un sandbox en `Temp/` (ignorado por git)
con escena/contrato/PNG aprobado falsos y corre `build_screen.main([... --root <sandbox>])` o los
helpers del kit. Solo lee `Assets/Sprites/BG_V2.png.meta` para comparar la plantilla de `.meta`.

Casos:
    pending         pieza approval.state=pending -> exit 3, nombra la pieza, 0 escrituras
    rejected        pieza rejected -> exit 3, 0 escrituras
    sha-mismatch    approved_sha256 no coincide con el archivo aprobado -> exit 3, 0 PNG
    approved-missing falta el archivo aprobado -> exit 3, 0 PNG
    happy-build     build 2 veces: 1ra escribe PNG+meta+manifiesto+ledger; 2da 0 writes,
                    bytes/sha identicos; meta existente con mismo GUID se deja intacto
    drift           aprobado nuevo -> sin --ack-sha exit 1 DRIFT y 0 escrituras; con ack
                    reconstruye, actualiza manifiesto/ledger (1 fila por pieza)
    meta-guid       .meta con otro GUID -> exit 1 META-GUID y 0 escrituras
    guid            GUIDs esperados de Splash, formato 8-4-4-4-12, sin colisiones, estable
    meta-template   campos del .meta + bloque platformSettings identico a BG_V2.png.meta
    ledger-upsert   header exacto, ordenado por pieza, 1 fila por pieza, idempotente, LF
    contract-missing  contrato ausente -> exit 2 nombrando archivo
    missing-field   campo faltante (frame / pieces[0].provenance.layer.prompt) -> exit 2
                    nombrando archivo+campo
    output-path     output fuera de Assets/Art/UI/<Screen>/ -> exit 2 nombrando campo
    json-block      0 o 2 bloques cercados json -> exit 2; exactamente 1 -> OK
    alpha-rules     opaque exige min alpha 255; cutout exige esquinas 0 y bbox >= 20%
    check-clean     check_screen sobre sandbox cableado limpio -> exit 0 (con y sin --no-wiring);
                    --captures reservado P3 -> exit 2
    check-asset-px  export 299x110 -> exit 1 ASSET-PX expected 300x110 actual 299x110
    check-pending   pieza approval.state=pending -> exit 1 CONTRACT nombrando la pieza
    check-guid-reused guid de la pieza en otro Assets/**/*.meta -> exit 1 GUID-REUSED
    check-meta-missing falta el .meta -> exit 1 META-MISSING
    check-wire-legacy guid legacy prohibido en la escena -> exit 1 WIRE-LEGACY

Casos v1.1 (kit contract-driven):
    kit-optional-invariants   sin director_bindings/signal_guid/login_component -> check PASS;
                              director_bindings sin login_component -> exit 2
    kit-declared-invariant-fails  declarados con valor erroneo -> INVARIANT-DIRECTOR /
                              INVARIANT-SIGNAL / INVARIANT-LOGIN (exit 1)
    kit-expected-fields       expected_fields valida campos; merge/override sobre
                              PRESERVE_EXPECTATIONS legado (INVARIANT-EXPECTED); doc faltante
    kit-inactive-gos          inactive_gos exige GameObject con m_IsActive 0 (INVARIANT-INACTIVE);
                              duplicados -> exit 2
    kit-art-dir               screen_dir + art_dir: outputs bajo Assets/Art/UI/<art_dir>/, GUID
                              sin cambios; art_dir invalido -> exit 2
    kit-label-outline         outline en label via preset de material TMP standalone
                              (m_sharedMaterial): PASS, drift/missing -> WIRE-LABEL-OUTLINE;
                              outlineWidth/Color fuera de rango -> exit 2
    kit-composite-reuse       procedencia composite con input real + sha + fit stretch -> build
                              y check PASS; sha distinto / input faltante -> exit 2

Casos v1.2 (captura: estados sobre cualquier GameObject de la escena + `place`):
    kit-state-place           capture.states[].place valida: item {go, rect_file_id,
                              anchoredPosition} con ids presentes en la escena -> load_contract OK;
                              sin anchoredPosition / 3 coords / clave extra / rect duplicado /
                              id ausente de Fake.unity -> ContractError nombrando archivo+campo
    kit-state-place-captures  contrato con place + capturas frescas/baselines iguales ->
                              check_screen --captures PASS (check_screen ignora place)

Casos v1.3 (target .prefab, stage de captura, estados por path, sprite_fields):
    kit-prefab-contract       contrato prefab valido (stage, paths, place path, sprite_fields,
                              canvases []) -> load_contract OK; negativos -> ContractError:
                              sin stage; stage en contrato escena; clave extra en stage;
                              backdrop desconocido; background invalido; show/hide con int o
                              path inexistente; place con rect_file_id / sin anchoredPosition /
                              path inexistente / go duplicado; node.path distinto del YAML;
                              sprite_fields con pieza desconocida / fid ausente / colision con
                              expected_fields / fields vacio; hermanos homonimos (path duplicado)
    kit-prefab-check          build + check_screen wiring y --no-wiring PASS; canvases [] no
                              reporta INVARIANT-CANVAS; spriteField mutado -> INVARIANT-EXPECTED
                              (con y sin --no-wiring); backdrop_piece quitado del stage -> pieza
                              sin referencia -> CONTRACT (exit 2)

Casos v1.4 (probes en espacio de canvas del contrato: horizontal / aspect arbitrario):
    kit-probe-horizontal      probe_scaler desde invariants.canvases[0].scaler (default
                              900,1900,0 con canvases []); probe_box [1900,900,0] rect
                              [-560,45,100,60] -> (340,375,440,435) / (286,387,371,437) /
                              (349,373,452,435), match 1 y 0.5; sandbox horizontal --captures
                              PASS (6/6); color mutado -> CAPTURE-PROBE; rect fuera -> CAPTURE-PROBE;
                              scaler [0,900,0] y [900,1900,1.5] -> ContractError
    kit-probe-vertical-regression  probe_box [900,1900,0] rect (0,0,100,60) -> (400,920,500,980) /
                              (400,770,500,830) / (400,945,500,1005); sandbox vertical 3 tamanos
                              --captures PASS (6/6)

Casos v1.5 (overrides de captura por estado: sizes + layout):
    kit-state-layout          capture.states[0].sizes + layout {scaler, letterbox, rects,
                              sprites} validos -> load_contract OK y valores preservados;
                              estado con solo sizes -> OK; contrato sin sizes/layout no declara
                              las claves (compat v1.4)
    kit-state-layout-invalid  negativos con ContractError nombrando archivo+campo: clave
                              desconocida en layout/rects/sprites, scaler/letterbox mal formados,
                              go/rect_file_id/file_id ausentes de la escena, rect_file_id/file_id
                              duplicado, par con 3 numeros, rotZ no numerico, sprite_path faltante
                              o fuera de Assets/, sizes invalidos/vacios/duplicados, layout en
                              contrato .prefab
    kit-state-layout-check    check_screen acepta un estado con sizes+layout completo: estatico
                              PASS; --captures pide los tamanos propios del estado
                              (CAPTURE-MISSING wide 1900x900)
    kit-state-sizes-probes    estado wide con sizes propios (1900x900,1600x900) + layout.scaler
                              [1900,900]: probes en su espacio -> --captures PASS (6/6,
                              "tamanos por estado"); sin layout.scaler el probe cae fuera del
                              PNG (804->prueba que el escaler del estado manda)

Uso:
    python tools/art/selftest_screen_kit.py
Exit: 0 = todos los casos pasan / 1 = alguno falla.
"""

from __future__ import annotations

import contextlib
import hashlib
import io
import json
import re
import shutil
import sys
from pathlib import Path

_THIS_DIR = Path(__file__).resolve().parent
if str(_THIS_DIR) not in sys.path:
    sys.path.insert(0, str(_THIS_DIR))

from PIL import Image, ImageDraw  # noqa: E402

import build_screen  # noqa: E402
import check_screen  # noqa: E402
import screen_contract as sc  # noqa: E402
import ui_screen_kit as kit  # noqa: E402

ROOT = Path(__file__).resolve().parents[2]
SANDBOX = ROOT / "Temp" / "screen-kit-selftest"
BG_META = ROOT / "Assets" / "Sprites" / "BG_V2.png.meta"
PIECE_ID = "ui_demo_btn_01"
SCREEN = "demo"


def fresh(name: str) -> Path:
    directory = SANDBOX / name
    if directory.exists():
        shutil.rmtree(directory)
    directory.mkdir(parents=True)
    return directory


def sha_of(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def approved_png(path: Path, color: tuple[int, int, int] = (241, 123, 16)) -> Path:
    """PNG 900x330 cutout valido (esquinas transparentes, pill opaco centrado)."""
    path.parent.mkdir(parents=True, exist_ok=True)
    img = Image.new("RGBA", (900, 330), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    draw.rounded_rectangle((40, 40, 859, 289), radius=120, fill=color + (255,))
    img.save(path, format="PNG", optimize=False, compress_level=9)
    return path


def base_contract(sha: str, state: str = "approved") -> dict:
    provenance = {
        "source": "svg",
        "svg": {"source": "Docs/art/ui/demo/src/ui_demo_btn_01.svg", "viewBox": "0 0 900 330"},
        "approval": {
            "state": state,
            "approved_by": "selftest",
            "date": "2026-12-15",
            "review_url": "https://example.invalid/v16/demo.png",
        },
    }
    if state == "approved":
        provenance["approved_piece"] = "Docs/art/ui/demo/approved/ui_demo_btn_01@3x.png"
        provenance["approved_sha256"] = sha
    return {
        "version": 1,
        "screen": SCREEN,
        "scene": "Assets/Scenes/Fake.unity",
        "reference": {"concept": "Docs/art/evidence/concepts/v12/splash.jpg", "wave": "v12"},
        "frame": {"authoring": "900x1900", "units_per_px_at_900": 1,
                  "sizes": ["900x1900"], "safe_core": "900x1900"},
        "budget": {"estimated_cu": 0, "spent_cu": 0},
        "pieces": [{
            "id": PIECE_ID,
            "output": "Assets/Art/UI/Demo/ui_demo_btn_01.png",
            "px": [300, 110],
            "alpha": "cutout",
            "sprite": {"mode": 1, "ppu": 100, "max_tex": 2048, "pivot": [0.5, 0.5],
                       "border": [0, 0, 0, 0]},
            "provenance": provenance,
            "build": {"op": "fit", "fit": "cover", "resample": "lanczos", "to": [300, 110]},
        }],
        "nodes": [{
            "piece": PIECE_ID, "go": 101, "path": "Canvas/Btn", "component": "Image",
            "file_id": 102, "field": "m_Sprite", "file_id_ref": 21300000,
            "rect": {"anchorMin": [0.5, 0.5], "anchorMax": [0.5, 0.5], "pos": [0, 0],
                     "sizeDelta": [300, 110], "pivot": [0.5, 0.5]},
            "color": [1, 1, 1, 1], "preserveAspect": 1,
        }],
        "invariants": {
            "forbidden_guids_in_scene": ["0" * 32],
            "preserve_docs": [101],
            "director_bindings": {"1": 101},
            "signal_guid": "0" * 32,
            "login_component": {"file_id": 101, "loginButton": 102, "openingCinematic": 101},
            "canvases": [{"go": 101, "order": 0, "camera": 101, "plane": 100,
                          "scaler": [900, 1900, 0]}],
            "tap_sfx_markers": [101],
        },
        "capture": {
            "fresh_dir": "Temp/screen-captures/demo",
            "baseline_dir": "Docs/art/verify/demo/capture",
            "sizes": ["900x1900"],
            "states": [{"id": "login", "show": [101], "hide": []}],
            "diff": {"pixel_tolerance": 16, "bad_ratio_max": 0.005, "mean_abs_max": 2.0},
            "probes": [{"state": "login", "rect": [0, 0, 10, 10],
                        "rgb": [[0, 255], [0, 255], [0, 255]], "min_fraction": 0.5,
                        "why": "selftest"}],
        },
    }


def write_contract(root: Path, contract: dict, blocks: int = 1) -> Path:
    path = root / "Docs" / "art" / "screens" / ("%s.md" % SCREEN)
    path.parent.mkdir(parents=True, exist_ok=True)
    block = "```json\n" + json.dumps(contract, indent=2) + "\n```\n"
    text = "# demo contract\n\nprose\n\n" + (block * blocks)
    path.write_text(text, encoding="utf-8", newline="\n")
    return path


def make_sandbox(name: str, state: str = "approved",
                 mutate=None, write_files: bool = True) -> tuple[Path, Path, str]:
    root = fresh(name)
    (root / "Docs/art/evidence/concepts/v12").mkdir(parents=True, exist_ok=True)
    (root / "Docs/art/evidence/concepts/v12/splash.jpg").write_bytes(b"concept")
    (root / "Docs/art/ui/demo/src").mkdir(parents=True, exist_ok=True)
    (root / "Docs/art/ui/demo/src/ui_demo_btn_01.svg").write_text(
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 900 330"></svg>\n', encoding="utf-8")
    (root / "Assets/Scenes").mkdir(parents=True, exist_ok=True)
    (root / "Assets/Scenes/Fake.unity").write_text(
        "%YAML 1.1\n%TAG !u! tag:unity3d.com,2011:\n--- !u!1 &101\nGameObject:\n"
        "  m_Name: Btn\n--- !u!114 &102\nMonoBehaviour:\n  m_GameObject: {fileID: 101}\n",
        encoding="utf-8")
    approved = approved_png(root / "Docs/art/ui/demo/approved/ui_demo_btn_01@3x.png")
    sha = sha_of(approved)
    contract = base_contract(sha, state=state)
    if mutate:
        mutate(contract)
    path = write_contract(root, contract)
    if not write_files:
        path.unlink()
    return root, path, sha


def run_build(*args: str) -> tuple[int, str]:
    buffer = io.StringIO()
    with contextlib.redirect_stdout(buffer), contextlib.redirect_stderr(buffer):
        code = build_screen.main(list(args))
    return code, buffer.getvalue()


def out_paths(root: Path) -> dict[str, Path]:
    return {
        "png": root / "Assets/Art/UI/Demo/ui_demo_btn_01.png",
        "meta": root / "Assets/Art/UI/Demo/ui_demo_btn_01.png.meta",
        "manifest": root / "Docs/art/screens/demo.build.json",
        "ledger": root / "Docs/art/deliveries-ui-v1.csv",
    }


def test_pending() -> None:
    root, _, _ = make_sandbox("pending", state="pending")
    code, out = run_build("--screen", SCREEN, "--root", str(root))
    assert code == 3, "expected exit 3, got %d: %s" % (code, out)
    assert "UNAPPROVED ui_demo_btn_01" in out, out
    for path in out_paths(root).values():
        assert not path.exists(), "refusal wrote %s" % path


def test_rejected() -> None:
    root, _, _ = make_sandbox("rejected", state="rejected")
    code, out = run_build("--screen", SCREEN, "--root", str(root))
    assert code == 3, "expected exit 3, got %d: %s" % (code, out)
    assert "UNAPPROVED ui_demo_btn_01" in out, out
    for path in out_paths(root).values():
        assert not path.exists(), "refusal wrote %s" % path


def test_sha_mismatch() -> None:
    def mutate(contract: dict) -> None:
        contract["pieces"][0]["provenance"]["approved_sha256"] = "0" * 64

    root, _, _ = make_sandbox("sha-mismatch", mutate=mutate)
    code, out = run_build("--screen", SCREEN, "--root", str(root))
    assert code == 3, "expected exit 3, got %d: %s" % (code, out)
    assert "APPROVED-SHA ui_demo_btn_01" in out, out
    for path in out_paths(root).values():
        assert not path.exists(), "refusal wrote %s" % path


def test_approved_missing() -> None:
    root, _, _ = make_sandbox("approved-missing")
    (root / "Docs/art/ui/demo/approved/ui_demo_btn_01@3x.png").unlink()
    code, out = run_build("--screen", SCREEN, "--root", str(root))
    assert code == 3, "expected exit 3, got %d: %s" % (code, out)
    assert "APPROVED-MISSING ui_demo_btn_01" in out, out
    assert not out_paths(root)["png"].exists()


def test_happy_build() -> None:
    root, _, sha = make_sandbox("happy-build")
    paths = out_paths(root)
    code, out = run_build("--screen", SCREEN, "--root", str(root))
    assert code == 0, "first build failed %d: %s" % (code, out)
    for key in ("png", "meta", "manifest", "ledger"):
        assert paths[key].is_file(), "missing %s" % paths[key]
    png_bytes = paths["png"].read_bytes()
    meta_bytes = paths["meta"].read_bytes()
    assert "0 writes" not in out, "first build should have written: %s" % out
    with Image.open(paths["png"]) as img:
        assert img.size == (300, 110), img.size
        assert img.mode == "RGBA", img.mode
    # PNG: RGBA8, sin chunks iCCP/gAMA.
    data = paths["png"].read_bytes()
    assert data[:8] == b"\x89PNG\r\n\x1a\n"
    offset = 8
    while offset + 8 <= len(data):
        length = int.from_bytes(data[offset:offset + 4], "big")
        chunk = data[offset + 4:offset + 8]
        assert chunk not in (b"iCCP", b"gAMA"), chunk
        if chunk == b"IHDR":
            assert data[offset + 16] == 8, "bit depth"
            assert data[offset + 17] == 6, "color type"
        offset += 12 + length
    manifest = json.loads(paths["manifest"].read_text(encoding="utf-8"))
    record = manifest["pieces"][PIECE_ID]
    assert record["sha256"] == sha_of(paths["png"])
    assert record["guid"] == sc.piece_guid(SCREEN, PIECE_ID)
    assert record["source"] == "svg"
    assert record["source_sha256"] == sha
    ledger_text = paths["ledger"].read_text(encoding="utf-8")
    assert ledger_text.splitlines()[0] == "pieza,sha256,autor,fecha"
    assert "ui_demo_btn_01.png,%s,svg,2026-12-15" % record["sha256"] in ledger_text
    assert len(ledger_text.splitlines()) == 2

    # Segunda corrida: 0 writes, mismos bytes/sha.
    code, out = run_build("--screen", SCREEN, "--root", str(root))
    assert code == 0, "second build failed %d: %s" % (code, out)
    assert "0 writes" in out, "second build must report 0 writes: %s" % out
    assert paths["png"].read_bytes() == png_bytes
    assert paths["meta"].read_bytes() == meta_bytes
    assert sha_of(paths["png"]) == record["sha256"]

    # Un .meta existente con el mismo GUID se deja intacto (Unity puede reserializar).
    paths["meta"].write_bytes(meta_bytes + b"# unity-reserialize-marker\n")
    code, out = run_build("--screen", SCREEN, "--root", str(root))
    assert code == 0 and "0 writes" in out, "%d %s" % (code, out)
    assert paths["meta"].read_bytes().endswith(b"# unity-reserialize-marker\n")


def test_drift() -> None:
    root, contract_path, first_sha = make_sandbox("drift")
    paths = out_paths(root)
    code, out = run_build("--screen", SCREEN, "--root", str(root))
    assert code == 0, out
    first_png = paths["png"].read_bytes()
    first_manifest = paths["manifest"].read_bytes()
    first_ledger = paths["ledger"].read_bytes()
    first_out_sha = sha_of(paths["png"])

    # Nuevo aprobado (otro color, mismo tamano); el contrato actualiza el sha.
    new_approved = approved_png(root / "Docs/art/ui/demo/approved/ui_demo_btn_01@3x.png",
                                color=(9, 169, 176))
    new_source_sha = sha_of(new_approved)
    assert new_source_sha != first_sha
    text = contract_path.read_text(encoding="utf-8")
    assert first_sha in text
    contract_path.write_text(text.replace(first_sha, new_source_sha), encoding="utf-8", newline="\n")

    # Sin --ack-sha: DRIFT, exit 1, 0 escrituras.
    code, out = run_build("--screen", SCREEN, "--root", str(root))
    assert code == 1, "expected exit 1, got %d: %s" % (code, out)
    assert "DRIFT ui_demo_btn_01" in out, out
    assert paths["png"].read_bytes() == first_png
    assert paths["manifest"].read_bytes() == first_manifest
    assert paths["ledger"].read_bytes() == first_ledger

    # Con --ack-sha: reconstruye y actualiza manifiesto/ledger (1 fila por pieza).
    code, out = run_build("--screen", SCREEN, "--root", str(root), "--ack-sha", PIECE_ID)
    assert code == 0, "%d %s" % (code, out)
    new_sha = sha_of(paths["png"])
    assert new_sha != first_out_sha
    manifest = json.loads(paths["manifest"].read_text(encoding="utf-8"))
    assert manifest["pieces"][PIECE_ID]["sha256"] == new_sha
    assert manifest["pieces"][PIECE_ID]["source_sha256"] == new_source_sha
    ledger_lines = paths["ledger"].read_text(encoding="utf-8").splitlines()
    assert len(ledger_lines) == 2, ledger_lines
    assert new_sha in ledger_lines[1]


def test_meta_guid() -> None:
    root, _, _ = make_sandbox("meta-guid")
    paths = out_paths(root)
    code, out = run_build("--screen", SCREEN, "--root", str(root))
    assert code == 0, out
    old_png = paths["png"].read_bytes()
    meta_text = paths["meta"].read_text(encoding="utf-8")
    guid_line = "guid: %s" % sc.guid_hex(sc.piece_guid(SCREEN, PIECE_ID))
    assert guid_line in meta_text
    paths["meta"].write_text(meta_text.replace(guid_line, "guid: " + "1" * 32),
                             encoding="utf-8", newline="\n")
    code, out = run_build("--screen", SCREEN, "--root", str(root))
    assert code == 1, "expected exit 1, got %d: %s" % (code, out)
    assert "META-GUID ui_demo_btn_01" in out, out
    assert paths["png"].read_bytes() == old_png
    assert "guid: " + "1" * 32 in paths["meta"].read_text(encoding="utf-8")


def test_guid() -> None:
    expected = {
        "ui_splash_bg_01": "8296d420-0f5f-ddb4-7473-2248f2431a40",
        "ui_splash_title_01": "44adad6e-ffa9-a789-5d5c-0aed2d65e556",
        "ui_splash_btn_login_01": "f9c164c7-ee41-03ac-1aef-1d9b847107b2",
    }
    for piece_id, guid in expected.items():
        actual = sc.piece_guid("splash", piece_id)
        assert actual == guid, "%s -> %s != %s" % (piece_id, actual, guid)
        assert sc.guid_hex(actual) == guid.replace("-", ""), sc.guid_hex(actual)
        assert len(actual.split("-")) == 5 and [len(p) for p in actual.split("-")] == [8, 4, 4, 4, 12]
        assert actual == sc.piece_guid("splash", piece_id), "guid must be deterministic"
    assert len(set(expected.values())) == 3, "guid collision across pieces"
    assert sc.piece_guid("splash", "ui_demo_btn_01") != sc.piece_guid("demo", "ui_demo_btn_01"), \
        "guid must include screen id"
    # El meta usa el GUID sin guiones.
    piece = {"sprite": {"mode": 1, "ppu": 100, "max_tex": 2048, "pivot": [0.5, 0.5],
                        "border": [0, 0, 0, 0]}}
    text = kit.meta_text(sc.piece_guid("splash", "ui_splash_bg_01"), piece)
    assert "guid: 8296d4200f5fddb474732248f2431a40\n" in text


def test_meta_template() -> None:
    piece = {"sprite": {"mode": 1, "ppu": 100, "max_tex": 2048, "pivot": [0.5, 0.5],
                        "border": [0, 0, 0, 0]}}
    guid = sc.piece_guid("splash", "ui_splash_bg_01")
    text = kit.meta_text(guid, piece)
    expected_lines = [
        "fileFormatVersion: 2",
        "guid: 8296d4200f5fddb474732248f2431a40",
        "TextureImporter:",
        "  internalIDToNameTable: []",
        "    enableMipMap: 0",
        "    sRGBTexture: 1",
        "  isReadable: 0",
        "  maxTextureSize: 2048",
        "    filterMode: 1",
        "  compressionQuality: 50",
        "  spriteMode: 1",
        "  spriteMeshType: 1",
        "  spritePivot: {x: 0.5, y: 0.5}",
        "  spritePixelsToUnits: 100",
        "  spriteBorder: {x: 0, y: 0, z: 0, w: 0}",
        "  alphaIsTransparency: 1",
        "  textureType: 8",
        "    buildTarget: DefaultTexturePlatform",
        "    buildTarget: iOS",
        "    buildTarget: Android",
        "    buildTarget: Standalone",
        "    buildTarget: WebGL",
        "    buildTarget: WindowsStoreApps",
        "    sprites: []",
        "    nameFileIdTable: {}",
        "  userData: ",
    ]
    for line in expected_lines:
        assert line in text, "meta missing %r" % line
    assert text.count("buildTarget:") == 6, text.count("buildTarget:")
    assert text.count("maxTextureSize: 2048") == 7, text.count("maxTextureSize: 2048")
    assert "\r" not in text
    # platformSettings identico al de BG_V2.png.meta (convencion del proyecto).
    bg_text = BG_META.read_text(encoding="utf-8")
    start_token, end_token = "  platformSettings:\n", "  spriteSheet:\n"
    bg_platform = bg_text[bg_text.index(start_token):bg_text.index(end_token)]
    our_platform = text[text.index(start_token):text.index(end_token)]
    assert our_platform == bg_platform, "platformSettings differs from BG_V2.png.meta"


def test_ledger_upsert() -> None:
    root = fresh("ledger-upsert")
    path = root / "deliveries-ui-v1.csv"
    # Fila previa de otra pantalla: debe sobrevivir.
    path.write_bytes(b"pieza,sha256,autor,fecha\nui_other_01.png," + b"a" * 64 + b",layer,2026-01-01\n")
    rows = [
        {"pieza": "ui_demo_btn_01.png", "sha256": "b" * 64, "autor": "svg", "fecha": "2026-12-15"},
        {"pieza": "ui_demo_bg_01.png", "sha256": "c" * 64, "autor": "layer", "fecha": "2026-12-15"},
    ]
    assert kit.upsert_deliveries(rows, path) is True
    first = path.read_bytes()
    assert b"\r" not in first
    lines = first.decode("utf-8").splitlines()
    assert lines[0] == "pieza,sha256,autor,fecha", lines[0]
    assert [line.split(",")[0] for line in lines[1:]] == [
        "ui_demo_bg_01.png", "ui_demo_btn_01.png", "ui_other_01.png"], lines
    # Mismo input -> no reescribe (idempotente, byte-identico).
    assert kit.upsert_deliveries(rows, path) is False
    assert path.read_bytes() == first
    # Reemplazo del mismo pieza -> sigue habiendo 1 fila para esa pieza.
    rows[0]["sha256"] = "d" * 64
    assert kit.upsert_deliveries(rows, path) is True
    lines = path.read_text(encoding="utf-8").splitlines()
    assert len(lines) == 4, lines
    matches = [line for line in lines if line.startswith("ui_demo_btn_01.png,")]
    assert len(matches) == 1 and matches[0].split(",")[1] == "d" * 64, matches


def test_contract_missing() -> None:
    root = fresh("contract-missing")
    code, out = run_build("--screen", SCREEN, "--root", str(root))
    assert code == 2, "expected exit 2, got %d: %s" % (code, out)
    assert "demo.md" in out and "not found" in out, out


def test_missing_field() -> None:
    # frame faltante
    def drop_frame(contract: dict) -> None:
        del contract["frame"]

    root, _, _ = make_sandbox("missing-field-frame", mutate=drop_frame)
    code, out = run_build("--screen", SCREEN, "--root", str(root))
    assert code == 2, "expected exit 2, got %d: %s" % (code, out)
    assert "demo.md" in out and "frame" in out, out

    # campo de procedencia faltante en una pieza layer
    def make_layer_missing_prompt(contract: dict) -> None:
        prov = contract["pieces"][0]["provenance"]
        prov["source"] = "layer"
        prov["layer"] = {"workspace_id": "w", "reference_set_id": "r",
                         "workflow": "run_model", "candidate_asset_id": "c"}

    root, _, _ = make_sandbox("missing-field-prompt", mutate=make_layer_missing_prompt)
    code, out = run_build("--screen", SCREEN, "--root", str(root))
    assert code == 2, "expected exit 2, got %d: %s" % (code, out)
    assert "demo.md" in out, out
    assert "pieces[0].provenance.layer.prompt" in out, out


def test_output_path() -> None:
    def mutate(contract: dict) -> None:
        contract["pieces"][0]["output"] = "Assets/Art/UI/Other/ui_demo_btn_01.png"

    root, _, _ = make_sandbox("output-path", mutate=mutate)
    code, out = run_build("--screen", SCREEN, "--root", str(root))
    assert code == 2, "expected exit 2, got %d: %s" % (code, out)
    assert "demo.md" in out and "pieces[0].output" in out, out


def test_json_block() -> None:
    root, path, _ = make_sandbox("json-block")
    text = path.read_text(encoding="utf-8")
    path.write_text(text + "\n```json\n{}\n```\n", encoding="utf-8", newline="\n")
    code, out = run_build("--screen", SCREEN, "--root", str(root))
    assert code == 2, "expected exit 2 for two json blocks, got %d: %s" % (code, out)
    assert "exactly one" in out, out
    path.write_text("# no blocks here\n", encoding="utf-8", newline="\n")
    code, out = run_build("--screen", SCREEN, "--root", str(root))
    assert code == 2 and "found 0" in out, "%d %s" % (code, out)


def test_alpha_rules() -> None:
    opaque = Image.new("RGBA", (10, 10), (10, 20, 30, 255))
    kit.assert_alpha(opaque, "opaque")
    try:
        kit.assert_alpha(opaque, "cutout")
    except ValueError as error:
        assert "ALPHA-CUTOUT" in str(error), error
    else:
        raise AssertionError("cutout should reject opaque corners")
    bad_opaque = opaque.copy()
    bad_opaque.putpixel((5, 5), (10, 20, 30, 254))
    try:
        kit.assert_alpha(bad_opaque, "opaque")
    except ValueError as error:
        assert "ALPHA-OPAQUE" in str(error), error
    else:
        raise AssertionError("opaque should reject alpha 254")
    cutout = Image.new("RGBA", (100, 100), (0, 0, 0, 0))
    ImageDraw.Draw(cutout).rectangle((10, 10, 89, 89), fill=(255, 0, 0, 255))
    kit.assert_alpha(cutout, "cutout")
    tiny = Image.new("RGBA", (100, 100), (0, 0, 0, 0))
    ImageDraw.Draw(tiny).rectangle((10, 10, 20, 20), fill=(255, 0, 0, 255))
    try:
        kit.assert_alpha(tiny, "cutout")
    except ValueError as error:
        assert "ALPHA-CUTOUT" in str(error), error
    else:
        raise AssertionError("cutout should reject bbox < 20%")


CHECK_SCENE = """%YAML 1.1
%TAG !u! tag:unity3d.com,2011:
--- !u!1 &101
GameObject:
  m_ObjectHideFlags: 0
  m_Component:
  - component: {fileID: 103}
  - component: {fileID: 104}
  - component: {fileID: 105}
  m_Name: Canvas
  m_IsActive: 1
--- !u!223 &103
Canvas:
  m_GameObject: {fileID: 101}
  m_Enabled: 1
  m_RenderMode: 1
  m_Camera: {fileID: 999}
  m_PlaneDistance: 100
  m_SortingOrder: 0
--- !u!114 &104
MonoBehaviour:
  m_GameObject: {fileID: 101}
  m_Enabled: 1
  m_Script: {fileID: 11500000, guid: 0cd44c1031e13a943bb63640046fad76, type: 3}
  m_ReferenceResolution: {x: 900, y: 1900}
  m_MatchWidthOrHeight: 0
--- !u!320 &105
PlayableDirector:
  m_GameObject: {fileID: 101}
  m_PlayableAsset: {fileID: 11400000, guid: a91ea6a10739cc140a4cabbb1064c315, type: 2}
  m_InitialState: 1
  m_WrapMode: 2
  m_SceneBindings:
  - key: {fileID: 777, guid: a91ea6a10739cc140a4cabbb1064c315, type: 2}
    value: {fileID: 201}
  m_ExposedReferences:
    m_References: []
--- !u!1 &201
GameObject:
  m_ObjectHideFlags: 0
  m_Component:
  - component: {fileID: 202}
  - component: {fileID: 102}
  - component: {fileID: 203}
  - component: {fileID: 204}
  - component: {fileID: 207}
  - component: {fileID: 210}
  - component: {fileID: 211}
  m_Name: Btn
  m_IsActive: 1
--- !u!224 &202
RectTransform:
  m_GameObject: {fileID: 201}
  m_AnchorMin: {x: 0, y: 0}
  m_AnchorMax: {x: 1, y: 1}
  m_AnchoredPosition: {x: 0, y: 0}
  m_SizeDelta: {x: 0, y: 0}
  m_Pivot: {x: 0.5, y: 0.5}
--- !u!114 &102
MonoBehaviour:
  m_GameObject: {fileID: 201}
  m_Enabled: 1
  m_Script: {fileID: 11500000, guid: fe87c0e1cc204ed48ad3b37840f39efc, type: 3}
  m_Color: {r: 1, g: 1, b: 1, a: 1}
  m_Sprite: {fileID: 21300000, guid: __PIECE_GUID__, type: 3}
  m_Type: 0
  m_PreserveAspect: 1
--- !u!95 &203
Animator:
  m_GameObject: {fileID: 201}
  m_Enabled: 1
--- !u!114 &204
MonoBehaviour:
  m_GameObject: {fileID: 201}
  m_Enabled: 1
  m_Script: {fileID: 11500000, guid: e52de21a22b6dd44c9cc19f810c65059, type: 3}
  m_Events:
    m_Signals:
    - {fileID: 11400000, guid: 9d80f02f62de5354c91d64ea4c2fab94, type: 2}
    m_Events:
    - m_PersistentCalls:
        m_Calls:
        - m_Target: {fileID: 206}
          m_MethodName: Configure
--- !u!1 &205
GameObject:
  m_ObjectHideFlags: 0
  m_Component:
  - component: {fileID: 206}
  m_Name: Logic
  m_IsActive: 1
--- !u!114 &206
MonoBehaviour:
  m_GameObject: {fileID: 205}
  m_Enabled: 1
  m_Script: {fileID: 11500000, guid: 96d3e07a445793a45a728f4153e0adb0, type: 3}
  loginButton: {fileID: 102}
  openingCinematic: {fileID: 105}
--- !u!114 &207
MonoBehaviour:
  m_GameObject: {fileID: 201}
  m_Enabled: 1
  m_Script: {fileID: 11500000, guid: 4e29b1a8efbd4b44bb3f3716e73f07ff, type: 3}
  m_Transition: 1
  m_TargetGraphic: {fileID: 102}
  m_OnClick:
    m_PersistentCalls:
      m_Calls: []
--- !u!1 &208
GameObject:
  m_ObjectHideFlags: 0
  m_Component:
  - component: {fileID: 209}
  m_Name: Text
  m_IsActive: 1
--- !u!114 &209
MonoBehaviour:
  m_GameObject: {fileID: 208}
  m_Enabled: 1
  m_Script: {fileID: 11500000, guid: f4688fdb7df04437aeb418b961361dc5, type: 3}
  m_text: Login
  m_fontColor: {r: 1, g: 1, b: 1, a: 1}
  m_fontSize: 40
  m_fontStyle: 1
--- !u!114 &210
MonoBehaviour:
  m_GameObject: {fileID: 201}
  m_Enabled: 1
  m_Script: {fileID: 11500000, guid: ac9546b5fa12c334cbf22e4520715f60, type: 3}
  sfxName: sfx_ui_tap
--- !u!114 &211
MonoBehaviour:
  m_GameObject: {fileID: 201}
  m_Enabled: 1
  m_Script: {fileID: 11500000, guid: 86710e43de46f6f4bac7c8e50813a599, type: 3}
  m_AspectMode: 4
  m_AspectRatio: 0.5625
"""

LEGACY_GUID = "deadbeefdeadbeefdeadbeefdeadbeef"


def check_contract(sha: str) -> dict:
    """Contrato demo con nodos/invariantes que resuelven contra CHECK_SCENE."""
    contract = base_contract(sha)
    contract["nodes"] = [{
        "piece": PIECE_ID, "go": 201, "path": "Canvas/Btn", "component": "Image",
        "file_id": 102, "field": "m_Sprite", "file_id_ref": 21300000,
        "rect": {"anchorMin": [0, 0], "anchorMax": [1, 1], "pos": [0, 0],
                 "sizeDelta": [0, 0], "pivot": [0.5, 0.5]},
        "color": [1, 1, 1, 1], "preserveAspect": 1,
        "fitter": {"go": 201, "component": 211, "aspectMode": 4, "aspectRatio": 0.5625},
        "button": {"component": 207, "transition": 1, "targetGraphic": 102},
        "label": {"go": 208, "component": 209, "text": "Login", "color": [1, 1, 1, 1],
                  "fontSize": 40, "fontStyle": 1},
    }]
    contract["invariants"] = {
        "forbidden_guids_in_scene": [LEGACY_GUID],
        "preserve_docs": [103, 104, 105, 202, 203, 204, 206, 207, 209, 210, 211],
        "director_bindings": {"777": 201},
        "signal_guid": "9d80f02f62de5354c91d64ea4c2fab94",
        "login_component": {"file_id": 206, "loginButton": 102, "openingCinematic": 105},
        "canvases": [{"go": 101, "order": 0, "camera": 999, "plane": 100,
                      "scaler": [900, 1900, 0]}],
        "tap_sfx_markers": [210],
    }
    return contract


def run_check(*args: str) -> tuple[int, str]:
    buffer = io.StringIO()
    with contextlib.redirect_stdout(buffer), contextlib.redirect_stderr(buffer):
        code = check_screen.main(list(args))
    return code, buffer.getvalue()


def make_check_sandbox(name: str) -> Path:
    """Sandbox cableado y construido: check_screen debe dar PASS sin tocar el repo."""
    root, _, _ = make_sandbox(name)
    sha = sha_of(root / "Docs/art/ui/demo/approved/ui_demo_btn_01@3x.png")
    write_contract(root, check_contract(sha))
    scene = CHECK_SCENE.replace("__PIECE_GUID__", sc.guid_hex(sc.piece_guid(SCREEN, PIECE_ID)))
    (root / "Assets/Scenes/Fake.unity").write_text(scene, encoding="utf-8", newline="\n")
    code, out = run_build("--screen", SCREEN, "--root", str(root))
    assert code == 0, "sandbox build failed %d: %s" % (code, out)
    return root


def rewrite_check_contract(root: Path, mutate) -> None:
    path = root / "Docs/art/screens/" / ("%s.md" % SCREEN)
    data = sc.extract_json_block(path.read_text(encoding="utf-8"), path.as_posix())
    mutate(data)
    write_contract(root, data)


def test_check_clean() -> None:
    root = make_check_sandbox("check-clean")
    code, out = run_check("--screen", SCREEN, "--root", str(root))
    assert code == 0 and "PASS" in out, "clean check failed %d: %s" % (code, out)
    code, out = run_check("--screen", SCREEN, "--root", str(root), "--no-wiring")
    assert code == 0 and "PASS" in out, "no-wiring check failed %d: %s" % (code, out)
    code, out = run_check("--screen", SCREEN, "--root", str(root), "--captures")
    assert code == 1 and "CAPTURE-MISSING login 900x1900" in out, (
        "--captures without capture files must fail CAPTURE-MISSING: %d %s" % (code, out))
    code, out = run_check("--screen", SCREEN, "--root", str(root), "--fresh", "otro")
    assert code == 2 and "--captures" in out, (
        "--fresh without --captures must exit 2: %d %s" % (code, out))


def test_check_asset_px() -> None:
    root = make_check_sandbox("check-asset-px")
    path = root / "Assets/Art/UI/Demo/ui_demo_btn_01.png"
    img = Image.new("RGBA", (299, 110), (0, 0, 0, 0))
    ImageDraw.Draw(img).rectangle((5, 5, 294, 104), fill=(241, 123, 16, 255))
    img.save(path, format="PNG", optimize=False, compress_level=9)
    code, out = run_check("--screen", SCREEN, "--root", str(root))
    assert code == 1, "expected exit 1, got %d: %s" % (code, out)
    assert "ASSET-PX ui_demo_btn_01" in out, out
    assert "expected 300x110" in out and "actual 299x110" in out, out


def test_check_pending() -> None:
    root = make_check_sandbox("check-pending")

    def mutate(data: dict) -> None:
        prov = data["pieces"][0]["provenance"]
        prov["approval"]["state"] = "pending"
        prov.pop("approved_piece", None)
        prov.pop("approved_sha256", None)

    rewrite_check_contract(root, mutate)
    code, out = run_check("--screen", SCREEN, "--root", str(root))
    assert code == 1, "expected exit 1, got %d: %s" % (code, out)
    assert "CONTRACT ui_demo_btn_01" in out and "pending" in out, out


def test_check_guid_reused() -> None:
    root = make_check_sandbox("check-guid-reused")
    guid = sc.guid_hex(sc.piece_guid(SCREEN, PIECE_ID))
    other = root / "Assets/Sprites/Other.png.meta"
    other.parent.mkdir(parents=True, exist_ok=True)
    other.write_text("fileFormatVersion: 2\nguid: %s\n" % guid, encoding="utf-8", newline="\n")
    code, out = run_check("--screen", SCREEN, "--root", str(root))
    assert code == 1, "expected exit 1, got %d: %s" % (code, out)
    assert "GUID-REUSED ui_demo_btn_01" in out, out
    assert "Sprites/Other.png.meta" in out, out


def test_check_meta_missing() -> None:
    root = make_check_sandbox("check-meta-missing")
    (root / "Assets/Art/UI/Demo/ui_demo_btn_01.png.meta").unlink()
    code, out = run_check("--screen", SCREEN, "--root", str(root))
    assert code == 1, "expected exit 1, got %d: %s" % (code, out)
    assert "META-MISSING ui_demo_btn_01" in out, out


def test_check_wire_legacy() -> None:
    root = make_check_sandbox("check-wire-legacy")
    scene = root / "Assets/Scenes/Fake.unity"
    scene.write_text(scene.read_text(encoding="utf-8")
                     + "\n# legacy sprite guid " + LEGACY_GUID + "\n",
                     encoding="utf-8", newline="\n")
    code, out = run_check("--screen", SCREEN, "--root", str(root))
    assert code == 1, "expected exit 1, got %d: %s" % (code, out)
    assert "WIRE-LEGACY" in out and LEGACY_GUID in out, out


def capture_png(path: Path, width: int, height: int, state: str) -> Path:
    """PNG sintetico del sandbox de capturas: fondo plum; en login el rect naranja del probe."""
    path.parent.mkdir(parents=True, exist_ok=True)
    img = Image.new("RGBA", (width, height), (40, 25, 55, 255))
    draw = ImageDraw.Draw(img)
    draw.rectangle((10, 10, 29, 29), fill=(32, 20, 48, 255))  # detalle: no uniforme
    if state == "login":
        left = round(450 + 0 - 40 / 2)
        top = round(height / 2 - 0 - 20 / 2)
        draw.rectangle((left, top, left + 39, top + 19), fill=(241, 123, 16, 255))
    img.save(path, format="PNG", optimize=False, compress_level=9)
    return path


def capture_check_contract(sha: str) -> dict:
    """check_contract + bloque capture con dos estados, dos tamanos y tres probes."""
    contract = check_contract(sha)
    contract["capture"] = {
        "fresh_dir": "Temp/screen-captures/demo",
        "baseline_dir": "Docs/art/verify/demo/capture",
        "sizes": ["900x1900", "900x1600"],
        "states": [
            {"id": "opening", "show": [101], "hide": [102]},
            {"id": "login", "show": [102], "hide": [101]},
        ],
        "diff": {"pixel_tolerance": 16, "bad_ratio_max": 0.005, "mean_abs_max": 2.0},
        "probes": [
            {"state": "login", "rect": [0, 0, 40, 20], "rgb": [[200, 255], [80, 190], [0, 90]],
             "min_fraction": 0.8, "why": "orange only in login"},
            {"state": "opening", "rect": [0, 0, 40, 20], "rgb": [[20, 80], [10, 60], [20, 90]],
             "min_fraction": 0.8, "why": "dark ground where the pill would be"},
            {"state": "both", "rect": [300, 500, 20, 20], "rgb": [[20, 80], [10, 60], [20, 90]],
             "min_fraction": 0.8, "why": "dark corner in both states"},
        ],
    }
    return contract


CAPTURE_SIZES = ((900, 1900), (900, 1600))
CAPTURE_STATES = ("opening", "login")


def make_capture_sandbox(name: str) -> Path:
    """Sandbox cableado + construido + baseline y fresh sinteticos que dan PASS."""
    root, _, _ = make_sandbox(name)
    sha = sha_of(root / "Docs/art/ui/demo/approved/ui_demo_btn_01@3x.png")
    write_contract(root, capture_check_contract(sha))
    scene = CHECK_SCENE.replace("__PIECE_GUID__", sc.guid_hex(sc.piece_guid(SCREEN, PIECE_ID)))
    (root / "Assets/Scenes/Fake.unity").write_text(scene, encoding="utf-8", newline="\n")
    code, out = run_build("--screen", SCREEN, "--root", str(root))
    assert code == 0, "sandbox build failed %d: %s" % (code, out)
    for state in CAPTURE_STATES:
        for width, height in CAPTURE_SIZES:
            name_png = "%s_%dx%d.png" % (state, width, height)
            capture_png(root / "Docs/art/verify/demo/capture" / name_png, width, height, state)
            capture_png(root / "Temp/screen-captures/demo" / name_png, width, height, state)
    return root


def test_check_captures_clean() -> None:
    root = make_capture_sandbox("check-captures-clean")
    code, out = run_check("--screen", SCREEN, "--root", str(root), "--captures")
    assert code == 0 and "PASS" in out, "clean captures failed %d: %s" % (code, out)
    assert "CAPTURES    checked (4/4" in out, out
    for state in CAPTURE_STATES:
        for width, height in CAPTURE_SIZES:
            capture_png(root / "Temp/screen-captures/demo" / ("%s_%dx%d.png" % (state, width, height)),
                        width, height, state)
    code, out = run_check("--screen", SCREEN, "--root", str(root), "--captures")
    assert code == 0 and "PASS" in out, "second fresh run failed %d: %s" % (code, out)


def test_check_captures_swap() -> None:
    root = make_capture_sandbox("check-captures-swap")
    fresh = root / "Temp/screen-captures/demo"
    for width, height in CAPTURE_SIZES:
        first = fresh / ("opening_%dx%d.png" % (width, height))
        second = fresh / ("login_%dx%d.png" % (width, height))
        swap = first.read_bytes()
        first.write_bytes(second.read_bytes())
        second.write_bytes(swap)
    code, out = run_check("--screen", SCREEN, "--root", str(root), "--captures")
    assert code == 1, "swapped states expected exit 1, got %d: %s" % (code, out)
    assert "CAPTURE-PROBE" in out and "orange only in login" in out, out


def test_check_captures_diff() -> None:
    root = make_capture_sandbox("check-captures-diff")
    target = root / "Temp/screen-captures/demo/login_900x1900.png"
    img = Image.open(target).convert("RGBA")
    ImageDraw.Draw(img).rectangle((0, 0, 299, 299), fill=(120, 120, 120, 255))
    img.save(target, format="PNG", optimize=False, compress_level=9)
    code, out = run_check("--screen", SCREEN, "--root", str(root), "--captures")
    assert code == 1, "differing capture expected exit 1, got %d: %s" % (code, out)
    assert "CAPTURE-DIFF login 900x1900" in out and "mean abs" in out, out
    assert "CAPTURE-PROBE" not in out, out


def test_check_captures_missing() -> None:
    root = make_capture_sandbox("check-captures-missing")
    (root / "Temp/screen-captures/demo/login_900x1600.png").unlink()
    code, out = run_check("--screen", SCREEN, "--root", str(root), "--captures")
    assert code == 1, "missing capture expected exit 1, got %d: %s" % (code, out)
    assert "CAPTURE-MISSING login 900x1600" in out and "fresh" in out, out


def test_check_captures_baseline_size() -> None:
    root = make_capture_sandbox("check-captures-baseline-size")
    wrong = Image.new("RGBA", (600, 1200), (40, 25, 55, 255))
    ImageDraw.Draw(wrong).rectangle((0, 0, 9, 9), fill=(241, 123, 16, 255))
    wrong.save(root / "Docs/art/verify/demo/capture/opening_900x1900.png",
               format="PNG", optimize=False, compress_level=9)
    code, out = run_check("--screen", SCREEN, "--root", str(root), "--captures")
    assert code == 1, "wrong-size baseline expected exit 1, got %d: %s" % (code, out)
    assert "CAPTURE-SIZE opening 900x1900" in out and "baseline" in out, out
    assert "600x1200" in out, out


def test_check_captures_fresh_size() -> None:
    root = make_capture_sandbox("check-captures-fresh-size")
    wrong = Image.new("RGBA", (900, 1901), (40, 25, 55, 255))
    ImageDraw.Draw(wrong).rectangle((0, 0, 9, 9), fill=(241, 123, 16, 255))
    wrong.save(root / "Temp/screen-captures/demo/opening_900x1900.png",
               format="PNG", optimize=False, compress_level=9)
    code, out = run_check("--screen", SCREEN, "--root", str(root), "--captures")
    assert code == 1, "wrong-size fresh expected exit 1, got %d: %s" % (code, out)
    assert "CAPTURE-SIZE opening 900x1900" in out and "900x1901" in out, out
    assert "Temp/screen-captures/demo/opening_900x1900.png" in out, out


def test_check_captures_missing_baseline() -> None:
    root = make_capture_sandbox("check-captures-missing-baseline")
    (root / "Docs/art/verify/demo/capture/login_900x1600.png").unlink()
    code, out = run_check("--screen", SCREEN, "--root", str(root), "--captures")
    assert code == 1, "missing baseline expected exit 1, got %d: %s" % (code, out)
    assert "CAPTURE-MISSING login 900x1600" in out and "baseline" in out, out


def test_check_captures_uniform() -> None:
    root = make_capture_sandbox("check-captures-uniform")
    flat = Image.new("RGBA", (900, 1900), (40, 25, 55, 255))
    flat.save(root / "Temp/screen-captures/demo/login_900x1900.png",
              format="PNG", optimize=False, compress_level=9)
    code, out = run_check("--screen", SCREEN, "--root", str(root), "--captures")
    assert code == 1, "uniform capture expected exit 1, got %d: %s" % (code, out)
    assert "CAPTURE-UNIFORM login 900x1900" in out, out
    assert "CAPTURE-PROBE" in out, out


def test_check_captures_override() -> None:
    root = make_capture_sandbox("check-captures-override")
    other = root / "Temp/otras-frescas"
    shutil.copytree(root / "Temp/screen-captures/demo", other)
    (other / "opening_900x1600.png").unlink()
    code, out = run_check("--screen", SCREEN, "--root", str(root), "--captures",
                          "--fresh", str(other))
    assert code == 1 and "CAPTURE-MISSING opening 900x1600" in out, out
    assert "otras-frescas" in out, out
    code, out = run_check("--screen", SCREEN, "--root", str(root), "--captures",
                          "--fresh", str(other), "--baseline", str(other))
    assert code == 1, "override baseline still misses opening_900x1600: %d %s" % (code, out)


OUTLINE_GUID = "58fc93ea483a8feed0021a80035b1d35"
OUTLINE_COLOR = (0.1019608, 0.05490196, 0.0627451, 1.0)


def rewrite_check_scene(root: Path, mutate) -> None:
    path = root / "Assets/Scenes/Fake.unity"
    path.write_text(mutate(path.read_text(encoding="utf-8")), encoding="utf-8", newline="\n")


def write_material(root: Path, guid: str, width: float,
                   color: tuple[float, float, float, float] = OUTLINE_COLOR,
                   keyword: str | None = "OUTLINE_ON", name: str = "TestOutline") -> Path:
    """Material TMP standalone falso (m_ShaderKeywords/_OutlineWidth/_OutlineColor) + .meta."""
    mat = root / "Assets/Art/UI/Demo" / ("%s.mat" % name)
    mat.parent.mkdir(parents=True, exist_ok=True)
    keywords = keyword if keyword is not None else "[]"
    lines = [
        "%YAML 1.1",
        "%TAG !u! tag:unity3d.com,2011:",
        "--- !u!21 &2100000",
        "Material:",
        "  serializedVersion: 6",
        "  m_Name: %s" % name,
        "  m_ShaderKeywords: %s" % keywords,
        "  m_SavedProperties:",
        "    serializedVersion: 3",
        "    m_Floats:",
        "    - _OutlineWidth: %s" % width,
        "    m_Colors:",
        "    - _OutlineColor: {r: %s, g: %s, b: %s, a: %s}"
        % (color[0], color[1], color[2], color[3]),
    ]
    mat.write_text("\n".join(lines) + "\n", encoding="utf-8", newline="\n")
    Path(str(mat) + ".meta").write_text(
        "fileFormatVersion: 2\nguid: %s\ntimeCreated: 1484172856\nlicenseType: Pro\n"
        "NativeFormatImporter:\n  userData: \n  assetBundleName: \n  assetBundleVariant: \n" % guid,
        encoding="utf-8", newline="\n")
    return mat


def with_shared_material(scene: str, guid: str) -> str:
    anchor = "  m_fontStyle: 1\n--- !u!114 &210"
    assert anchor in scene, "CHECK_SCENE label anchor moved"
    return scene.replace(
        anchor,
        "  m_fontStyle: 1\n  m_sharedMaterial: {fileID: 2100000, guid: %s, type: 2}\n"
        "--- !u!114 &210" % guid)


def replace_shared_material(scene: str, guid: str) -> str:
    updated, count = re.subn(
        r"(?m)^  m_sharedMaterial: .*$",
        "  m_sharedMaterial: {fileID: 2100000, guid: %s, type: 2}" % guid, scene)
    assert count == 1, "expected exactly one m_sharedMaterial line, got %d" % count
    return updated


def composite_input_png(path: Path) -> Path:
    """PNG 500x210 cutout (esquinas transparentes, pill opaco) como input real del composite."""
    path.parent.mkdir(parents=True, exist_ok=True)
    img = Image.new("RGBA", (500, 210), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    draw.rounded_rectangle((20, 20, 479, 189), radius=40, fill=(241, 123, 16, 255))
    img.save(path, format="PNG", optimize=False, compress_level=9)
    return path


def test_kit_optional_invariants() -> None:
    root = make_check_sandbox("kit-optional-invariants")

    def drop_all(data: dict) -> None:
        for key in ("director_bindings", "signal_guid", "login_component"):
            del data["invariants"][key]

    rewrite_check_contract(root, drop_all)
    code, out = run_check("--screen", SCREEN, "--root", str(root))
    assert code == 0 and "PASS" in out and "0 hallazgos" in out, (
        "optional invariants removed should PASS: %d %s" % (code, out))

    def director_without_login(data: dict) -> None:
        data["invariants"]["director_bindings"] = {"777": 201}
        data["invariants"].pop("login_component", None)

    rewrite_check_contract(root, director_without_login)
    code, out = run_check("--screen", SCREEN, "--root", str(root))
    assert code == 2, "director_bindings without login_component expected exit 2, got %d: %s" % (
        code, out)
    assert "invariants.login_component" in out and "director_bindings" in out, out


def test_kit_declared_invariant_fails() -> None:
    root = make_check_sandbox("kit-declared-invariant-fails")
    clean_signal = "9d80f02f62de5354c91d64ea4c2fab94"

    def wrong_director(data: dict) -> None:
        data["invariants"]["director_bindings"] = {"777": 999}

    rewrite_check_contract(root, wrong_director)
    code, out = run_check("--screen", SCREEN, "--root", str(root))
    assert code == 1 and "INVARIANT-DIRECTOR" in out, "wrong director binding: %d %s" % (code, out)
    assert "expected value 999" in out and "actual 201" in out, out

    def wrong_signal(data: dict) -> None:
        data["invariants"]["director_bindings"] = {"777": 201}
        data["invariants"]["signal_guid"] = "1" * 32

    rewrite_check_contract(root, wrong_signal)
    code, out = run_check("--screen", SCREEN, "--root", str(root))
    assert code == 1 and "INVARIANT-SIGNAL" in out, "wrong signal guid: %d %s" % (code, out)
    assert "signal guid expected %s" % ("1" * 32) in out, out

    def wrong_login(data: dict) -> None:
        data["invariants"]["signal_guid"] = clean_signal
        data["invariants"]["login_component"]["loginButton"] = 999

    rewrite_check_contract(root, wrong_login)
    code, out = run_check("--screen", SCREEN, "--root", str(root))
    assert code == 1 and "INVARIANT-LOGIN" in out, "wrong loginButton: %d %s" % (code, out)
    assert "loginButton expected {fileID: 999}" in out, out


def test_kit_expected_fields() -> None:
    root = make_check_sandbox("kit-expected-fields")

    def add_expected(data: dict) -> None:
        data["invariants"]["expected_fields"] = {
            "202": {"m_AnchorMin": "{x: 0, y: 0}", "m_Pivot": "{x: 0.5, y: 0.5}"},
        }

    rewrite_check_contract(root, add_expected)
    code, out = run_check("--screen", SCREEN, "--root", str(root))
    assert code == 0 and "PASS" in out, "expected_fields pass: %d %s" % (code, out)

    def wrong_expected(data: dict) -> None:
        data["invariants"]["expected_fields"] = {"202": {"m_Pivot": "{x: 0.25, y: 0.5}"}}

    rewrite_check_contract(root, wrong_expected)
    code, out = run_check("--screen", SCREEN, "--root", str(root))
    assert code == 1, "wrong expected field expected exit 1, got %d: %s" % (code, out)
    assert ("INVARIANT-EXPECTED &202: m_Pivot expected {x: 0.25, y: 0.5}, "
            "actual {x: 0.5, y: 0.5}") in out, out

    def missing_doc(data: dict) -> None:
        data["invariants"]["expected_fields"] = {"999": {"m_IsActive": "0"}}

    rewrite_check_contract(root, missing_doc)
    code, out = run_check("--screen", SCREEN, "--root", str(root))
    assert code == 1 and ("INVARIANT-EXPECTED &999: expected doc present in scene, "
                          "actual missing") in out, "%d %s" % (code, out)

    # Merge/override sobre PRESERVE_EXPECTATIONS legado via fixture directo de check_invariants.
    docs = {
        1: (1, "GameObject:\n  m_Component:\n  - component: {fileID: 438133301}\n  m_Name: Canvas\n"),
        438133301: (114, (
            "MonoBehaviour:\n  m_GameObject: {fileID: 1}\n"
            "  m_Script: {fileID: 11500000, guid: dc42784cf147c0c48a680349fa168899, type: 3}\n"
            "  m_IgnoreReversedGraphics: 0\n  m_BlockingObjects: 0\n")),
    }

    def run_invariants(expected_fields: dict | None) -> list[str]:
        invariants = {
            "forbidden_guids_in_scene": [],
            "preserve_docs": [438133301],
            "canvases": [],
            "tap_sfx_markers": [],
        }
        if expected_fields is not None:
            invariants["expected_fields"] = expected_fields
        found: list[str] = []
        check_screen.check_invariants({"invariants": invariants}, docs, found, {})
        return found

    legacy = run_invariants(None)
    assert len(legacy) == 1 and legacy[0].startswith(
        "INVARIANT-PRESERVE &438133301: m_IgnoreReversedGraphics"), legacy
    overridden = run_invariants({"438133301": {"m_IgnoreReversedGraphics": "0"}})
    assert overridden == [], overridden
    wrong_override = run_invariants({"438133301": {"m_IgnoreReversedGraphics": "9"}})
    assert len(wrong_override) == 1 and wrong_override[0].startswith(
        "INVARIANT-EXPECTED &438133301: m_IgnoreReversedGraphics expected 9, actual 0"), wrong_override
    merged = run_invariants({"438133301": {"m_BlockingObjects": "0"}})
    assert any("INVARIANT-PRESERVE &438133301: m_IgnoreReversedGraphics expected 1, actual 0" in item
               for item in merged), merged
    assert not any("m_BlockingObjects" in item for item in merged), merged


def test_kit_inactive_gos() -> None:
    root = make_check_sandbox("kit-inactive-gos")

    def declare(data: dict) -> None:
        data["invariants"]["inactive_gos"] = [208]

    rewrite_check_contract(root, declare)
    code, out = run_check("--screen", SCREEN, "--root", str(root))
    assert code == 1 and ("INVARIANT-INACTIVE &208: expected m_IsActive 0, actual 1") in out, (
        "%d %s" % (code, out))

    def deactivate(scene: str) -> str:
        anchor = "  m_Name: Text\n  m_IsActive: 1\n"
        assert anchor in scene, "CHECK_SCENE GO 208 anchor moved"
        return scene.replace(anchor, "  m_Name: Text\n  m_IsActive: 0\n")

    rewrite_check_scene(root, deactivate)
    code, out = run_check("--screen", SCREEN, "--root", str(root))
    assert code == 0 and "PASS" in out, "inactive GO should pass: %d %s" % (code, out)

    def missing(data: dict) -> None:
        data["invariants"]["inactive_gos"] = [999]

    rewrite_check_contract(root, missing)
    code, out = run_check("--screen", SCREEN, "--root", str(root))
    assert code == 1 and ("INVARIANT-INACTIVE &999: expected GameObject present in scene, "
                          "actual missing") in out, "%d %s" % (code, out)

    def duplicate(data: dict) -> None:
        data["invariants"]["inactive_gos"] = [208, 208]

    rewrite_check_contract(root, duplicate)
    code, out = run_check("--screen", SCREEN, "--root", str(root))
    assert code == 2 and "invariants.inactive_gos[1]" in out, (
        "duplicate inactive_gos expected exit 2: %d %s" % (code, out))


def test_kit_art_dir() -> None:
    assert sc.screen_dir("demo") == "Demo"
    assert sc.screen_dir("demo", {}) == "Demo"
    assert sc.screen_dir("demo", {"art_dir": "MainMenu"}) == "MainMenu"

    root, _, _ = make_sandbox("kit-art-dir")
    sha = sha_of(root / "Docs/art/ui/demo/approved/ui_demo_btn_01@3x.png")
    contract = check_contract(sha)
    contract["art_dir"] = "MainMenu"
    contract["pieces"][0]["output"] = "Assets/Art/UI/MainMenu/ui_demo_btn_01.png"
    write_contract(root, contract)
    scene = CHECK_SCENE.replace("__PIECE_GUID__", sc.guid_hex(sc.piece_guid(SCREEN, PIECE_ID)))
    (root / "Assets/Scenes/Fake.unity").write_text(scene, encoding="utf-8", newline="\n")
    code, out = run_build("--screen", SCREEN, "--root", str(root))
    assert code == 0, "art_dir build failed %d: %s" % (code, out)
    png = root / "Assets/Art/UI/MainMenu/ui_demo_btn_01.png"
    meta = Path(str(png) + ".meta")
    assert png.is_file() and meta.is_file(), "outputs must live under Assets/Art/UI/MainMenu/"
    assert not (root / "Assets/Art/UI/Demo/ui_demo_btn_01.png").exists(), "no output under Demo/"
    expected_guid = sc.piece_guid(SCREEN, PIECE_ID)
    assert ("guid: %s" % sc.guid_hex(expected_guid)) in meta.read_text(encoding="utf-8"), (
        "meta guid must stay md5(darkvoid.screenkit/v1:demo:<piece>)")
    manifest = json.loads((root / "Docs/art/screens/demo.build.json").read_text(encoding="utf-8"))
    assert manifest["pieces"][PIECE_ID]["guid"] == expected_guid
    assert manifest["pieces"][PIECE_ID]["output"] == "Assets/Art/UI/MainMenu/ui_demo_btn_01.png"
    code, out = run_check("--screen", SCREEN, "--root", str(root))
    assert code == 0 and "PASS" in out, "art_dir check failed %d: %s" % (code, out)

    for invalid in ("mainmenu", "Main/Menu", ""):
        def bad(data: dict, value: str = invalid) -> None:
            data["art_dir"] = value

        rewrite_check_contract(root, bad)
        code, out = run_build("--screen", SCREEN, "--root", str(root))
        assert code == 2, "invalid art_dir %r expected exit 2, got %d: %s" % (invalid, code, out)
        assert "art_dir" in out, out


def make_outline_sandbox(name: str) -> Path:
    root = make_check_sandbox(name)

    def add_outline(data: dict) -> None:
        label = data["nodes"][0]["label"]
        label["outlineColor"] = list(OUTLINE_COLOR)
        label["outlineWidth"] = 0.2

    rewrite_check_contract(root, add_outline)
    rewrite_check_scene(root, lambda scene: with_shared_material(scene, OUTLINE_GUID))
    write_material(root, OUTLINE_GUID, width=0.2)
    return root


def test_kit_label_outline() -> None:
    root = make_outline_sandbox("kit-label-outline")
    code, out = run_check("--screen", SCREEN, "--root", str(root))
    assert code == 0 and "PASS" in out, "outline label should pass: %d %s" % (code, out)

    write_material(root, OUTLINE_GUID, width=0.3)
    code, out = run_check("--screen", SCREEN, "--root", str(root))
    assert code == 1 and "WIRE-LABEL-OUTLINE" in out, "width drift: %d %s" % (code, out)
    assert "_OutlineWidth expected 0.2, actual 0.3" in out, out

    write_material(root, OUTLINE_GUID, width=0.2, color=(0.5, 0.05, 0.06, 1.0))
    code, out = run_check("--screen", SCREEN, "--root", str(root))
    assert code == 1 and "WIRE-LABEL-OUTLINE" in out and "_OutlineColor" in out, (
        "color drift: %d %s" % (code, out))

    write_material(root, OUTLINE_GUID, width=0.2, keyword=None)
    code, out = run_check("--screen", SCREEN, "--root", str(root))
    assert code == 1 and "WIRE-LABEL-OUTLINE" in out and "OUTLINE_ON" in out, (
        "keyword missing: %d %s" % (code, out))

    write_material(root, OUTLINE_GUID, width=0.2)
    rewrite_check_scene(root, lambda scene: replace_shared_material(
        scene, "ffffffffffffffffffffffffffffffff"))
    code, out = run_check("--screen", SCREEN, "--root", str(root))
    assert code == 1 and "not found under Assets/**/*.mat" in out, (
        "unknown material guid: %d %s" % (code, out))

    rewrite_check_scene(root, lambda scene: re.sub(r"(?m)^  m_sharedMaterial: .*\n", "", scene))
    code, out = run_check("--screen", SCREEN, "--root", str(root))
    assert code == 1 and "WIRE-LABEL-OUTLINE" in out and "m_sharedMaterial expected" in out, (
        "no material ref: %d %s" % (code, out))
    assert "actual missing" in out, out

    def bad_width(data: dict) -> None:
        data["nodes"][0]["label"]["outlineWidth"] = 1.5

    rewrite_check_contract(root, bad_width)
    code, out = run_check("--screen", SCREEN, "--root", str(root))
    assert code == 2 and "nodes[0].label.outlineWidth" in out, (
        "outlineWidth 1.5: %d %s" % (code, out))

    def bad_color(data: dict) -> None:
        data["nodes"][0]["label"]["outlineWidth"] = 0.2
        data["nodes"][0]["label"]["outlineColor"] = [0.1, 0.05, 0.06]

    rewrite_check_contract(root, bad_color)
    code, out = run_check("--screen", SCREEN, "--root", str(root))
    assert code == 2 and "nodes[0].label.outlineColor" in out, (
        "3-channel color: %d %s" % (code, out))

    plain = make_check_sandbox("kit-label-outline-omitted")
    code, out = run_check("--screen", SCREEN, "--root", str(plain))
    assert code == 0 and "PASS" in out, "label without outline should pass: %d %s" % (code, out)


def test_kit_composite_reuse() -> None:
    root, _, _ = make_sandbox("kit-composite-reuse")
    input_rel = "Docs/art/ui/demo/inputs/ui_demo_src_01.png"
    input_path = composite_input_png(root / input_rel)
    input_sha = sha_of(input_path)
    approved = root / "Docs/art/ui/demo/approved/ui_demo_btn_01@3x.png"
    approved.write_bytes(input_path.read_bytes())
    contract = check_contract(input_sha)
    contract["pieces"][0]["px"] = [400, 168]
    contract["pieces"][0]["build"] = {"op": "fit", "fit": "stretch", "resample": "lanczos",
                                      "to": [400, 168]}
    contract["pieces"][0]["provenance"] = {
        "source": "composite",
        "inputs": [{"path": input_rel, "sha256": input_sha}],
        "recipe": "reuse: identity copy of source; fit stretch 500x210 -> 400x168",
        "approved_piece": "Docs/art/ui/demo/approved/ui_demo_btn_01@3x.png",
        "approved_sha256": input_sha,
        "approval": {"state": "approved", "approved_by": "selftest",
                     "date": "2026-12-15", "review_url": "https://example.invalid/v16/demo.png"},
    }
    write_contract(root, contract)
    scene = CHECK_SCENE.replace("__PIECE_GUID__", sc.guid_hex(sc.piece_guid(SCREEN, PIECE_ID)))
    (root / "Assets/Scenes/Fake.unity").write_text(scene, encoding="utf-8", newline="\n")
    code, out = run_build("--screen", SCREEN, "--root", str(root))
    assert code == 0, "composite build failed %d: %s" % (code, out)
    png = root / "Assets/Art/UI/Demo/ui_demo_btn_01.png"
    assert png.is_file()
    with Image.open(png) as img:
        assert img.size == (400, 168), img.size
        kit.assert_alpha(img.convert("RGBA"), "cutout")
    code, out = run_check("--screen", SCREEN, "--root", str(root))
    assert code == 0 and "PASS" in out, "composite check failed %d: %s" % (code, out)

    def bad_sha(data: dict) -> None:
        data["pieces"][0]["provenance"]["inputs"][0]["sha256"] = "0" * 64

    rewrite_check_contract(root, bad_sha)
    code, out = run_build("--screen", SCREEN, "--root", str(root))
    assert code == 2, "composite sha mismatch expected exit 2, got %d: %s" % (code, out)
    assert "pieces[0].provenance.inputs[0].sha256" in out, out

    def missing_input(data: dict) -> None:
        data["pieces"][0]["provenance"]["inputs"][0]["sha256"] = input_sha
        data["pieces"][0]["provenance"]["inputs"][0]["path"] = "Docs/art/ui/demo/inputs/missing.png"

    rewrite_check_contract(root, missing_input)
    code, out = run_build("--screen", SCREEN, "--root", str(root))
    assert code == 2, "missing composite input expected exit 2, got %d: %s" % (code, out)
    assert "pieces[0].provenance.inputs[0].path" in out, out
    assert "file not found" in out, out


def test_kit_state_place() -> None:
    def with_place(place) -> None:
        def mutate(contract: dict) -> None:
            contract["capture"]["states"][0]["place"] = place
        return mutate

    good_place = [{"go": 101, "rect_file_id": 102, "anchoredPosition": [10, -5]}]
    root, _, _ = make_sandbox("kit-state-place-ok", mutate=with_place(good_place))
    data = sc.load_contract(SCREEN, root=root)
    assert data["capture"]["states"][0]["place"] == good_place, data["capture"]["states"]

    negatives = [
        ("missing-anchoredPosition", [{"go": 101, "rect_file_id": 102}], "place[0]"),
        ("three-coords", [{"go": 101, "rect_file_id": 102, "anchoredPosition": [1, 2, 3]}],
         "place[0].anchoredPosition"),
        ("extra-key", [{"go": 101, "rect_file_id": 102, "anchoredPosition": [1, 2],
                        "z": 0}], "place[0]"),
        ("duplicate-rect", [{"go": 101, "rect_file_id": 102, "anchoredPosition": [0, 0]},
                            {"go": 101, "rect_file_id": 102, "anchoredPosition": [1, 1]}],
         "place[1].rect_file_id"),
        ("unknown-id", [{"go": 101, "rect_file_id": 999, "anchoredPosition": [0, 0]}],
         "place[0].rect_file_id"),
    ]
    for name, place, needle in negatives:
        neg_root, _, _ = make_sandbox("kit-state-place-" + name, mutate=with_place(place))
        try:
            sc.load_contract(SCREEN, root=neg_root)
        except sc.ContractError as error:
            message = str(error)
            assert "demo.md" in message, (name, message)
            assert needle in message, (name, needle, message)
            assert "capture.states[0]." in message, (name, message)
        else:
            raise AssertionError("%s: place %r should raise ContractError" % (name, place))

    # Ids 101/102 existen en Fake.unity; un id de otro contrato (201) tampoco existe ahi.
    neg_root, _, _ = make_sandbox("kit-state-place-unknown-go", mutate=with_place(
        [{"go": 999, "rect_file_id": 102, "anchoredPosition": [0, 0]}]))
    try:
        sc.load_contract(SCREEN, root=neg_root)
    except sc.ContractError as error:
        assert "place[0].go" in str(error) and "999" in str(error), str(error)
    else:
        raise AssertionError("unknown place.go should raise ContractError")


def test_kit_state_place_captures() -> None:
    root = make_capture_sandbox("kit-state-place-captures")

    def add_place(data: dict) -> None:
        data["capture"]["states"][0]["place"] = [
            {"go": 201, "rect_file_id": 202, "anchoredPosition": [10, -5]}]

    rewrite_check_contract(root, add_place)
    loaded = sc.load_contract(SCREEN, root=root)
    assert loaded["capture"]["states"][0]["place"][0]["rect_file_id"] == 202
    code, out = run_check("--screen", SCREEN, "--root", str(root), "--captures")
    assert code == 0 and "PASS" in out, "place capture contract failed %d: %s" % (code, out)
    assert "CAPTURES    checked (4/4" in out, out


FAKE_PREFAB = """%YAML 1.1
%TAG !u! tag:unity3d.com,2011:
--- !u!1 &301
GameObject:
  m_ObjectHideFlags: 0
  m_Component:
  - component: {fileID: 302}
  m_Name: FakeOverlay
  m_IsActive: 0
--- !u!224 &302
RectTransform:
  m_GameObject: {fileID: 301}
  m_Children:
  - {fileID: 304}
  m_Father: {fileID: 0}
  m_AnchorMin: {x: 0, y: 0}
  m_AnchorMax: {x: 1, y: 1}
  m_AnchoredPosition: {x: 0, y: 0}
  m_SizeDelta: {x: 0, y: 0}
  m_Pivot: {x: 0.5, y: 0.5}
--- !u!1 &303
GameObject:
  m_ObjectHideFlags: 0
  m_Component:
  - component: {fileID: 304}
  - component: {fileID: 305}
  - component: {fileID: 306}
  m_Name: Btn
  m_IsActive: 1
--- !u!224 &304
RectTransform:
  m_GameObject: {fileID: 303}
  m_Children:
  - {fileID: 308}
  m_Father: {fileID: 302}
  m_AnchorMin: {x: 0.5, y: 0.5}
  m_AnchorMax: {x: 0.5, y: 0.5}
  m_AnchoredPosition: {x: 0, y: 0}
  m_SizeDelta: {x: 300, y: 110}
  m_Pivot: {x: 0.5, y: 0.5}
--- !u!114 &305
MonoBehaviour:
  m_GameObject: {fileID: 303}
  m_Enabled: 1
  m_Script: {fileID: 11500000, guid: fe87c0e1cc204ed48ad3b37840f39efc, type: 3}
  m_Color: {r: 1, g: 1, b: 1, a: 1}
  m_Sprite: {fileID: 21300000, guid: __BTN_GUID__, type: 3}
  m_Type: 0
  m_PreserveAspect: 1
--- !u!114 &306
MonoBehaviour:
  m_GameObject: {fileID: 303}
  m_Enabled: 1
  m_Script: {fileID: 11500000, guid: 11111111111111111111111111111111, type: 3}
  spriteField: {fileID: 21300000, guid: __DOT_GUID__, type: 3}
--- !u!1 &307
GameObject:
  m_ObjectHideFlags: 0
  m_Component:
  - component: {fileID: 308}
  m_Name: Inner
  m_IsActive: 1
--- !u!224 &308
RectTransform:
  m_GameObject: {fileID: 307}
  m_Children: []
  m_Father: {fileID: 304}
  m_AnchorMin: {x: 0, y: 0}
  m_AnchorMax: {x: 1, y: 1}
  m_AnchoredPosition: {x: 0, y: 0}
  m_SizeDelta: {x: 0, y: 0}
  m_Pivot: {x: 0.5, y: 0.5}
"""

PREFAB_PIECES = (
    ("ui_demo_btn_01", (241, 123, 16)),
    ("ui_demo_bg_01", (40, 25, 55)),
    ("ui_demo_dot_01", (33, 153, 157)),
)


def write_fake_prefab(root: Path, text: str | None = None) -> Path:
    """Prefab falso v1.3: root GO+RT (`FakeOverlay`), hijo `Btn` (GO+RT+Image+MonoBehaviour con
    `spriteField`) y nieto `Inner` (GO+RT). Sin Canvas."""
    path = root / "Assets/Prefabs/UI/FakeOverlay.prefab"
    path.parent.mkdir(parents=True, exist_ok=True)
    if text is None:
        text = (FAKE_PREFAB
                .replace("__BTN_GUID__", sc.guid_hex(sc.piece_guid(SCREEN, "ui_demo_btn_01")))
                .replace("__DOT_GUID__", sc.guid_hex(sc.piece_guid(SCREEN, "ui_demo_dot_01"))))
    path.write_text(text, encoding="utf-8", newline="\n")
    return path


def prefab_contract(root: Path) -> dict:
    """Contrato demo v1.3 con target `.prefab`: 3 piezas (btn nodo, bg backdrop de stage, dot
    solo `sprite_fields`), canchas `[]`, estados por path."""
    pieces = []
    for piece_id, color in PREFAB_PIECES:
        approved = approved_png(
            root / ("Docs/art/ui/demo/approved/%s@2x.png" % piece_id), color=color)
        svg_rel = "Docs/art/ui/demo/src/%s.svg" % piece_id
        (root / svg_rel).parent.mkdir(parents=True, exist_ok=True)
        (root / svg_rel).write_text(
            '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 900 330"></svg>\n',
            encoding="utf-8")
        pieces.append({
            "id": piece_id,
            "output": "Assets/Art/UI/Demo/%s.png" % piece_id,
            "px": [300, 110],
            "alpha": "cutout",
            "sprite": {"mode": 1, "ppu": 100, "max_tex": 2048, "pivot": [0.5, 0.5],
                       "border": [0, 0, 0, 0]},
            "provenance": {
                "source": "svg",
                "svg": {"source": svg_rel, "viewBox": "0 0 900 330"},
                "approved_piece": "Docs/art/ui/demo/approved/%s@2x.png" % piece_id,
                "approved_sha256": sha_of(approved),
                "approval": {"state": "approved", "approved_by": "selftest",
                             "date": "2026-12-15",
                             "review_url": "https://example.invalid/v16/demo.png"},
            },
            "build": {"op": "fit", "fit": "cover", "resample": "lanczos", "to": [300, 110]},
        })
    return {
        "version": 1,
        "screen": SCREEN,
        "scene": "Assets/Prefabs/UI/FakeOverlay.prefab",
        "reference": {"concept": "Docs/art/evidence/concepts/v12/splash.jpg", "wave": "v12"},
        "frame": {"authoring": "900x1900", "units_per_px_at_900": 1,
                  "sizes": ["900x1900"], "safe_core": "900x1900"},
        "budget": {"estimated_cu": 0, "spent_cu": 0},
        "pieces": pieces,
        "nodes": [{
            "piece": "ui_demo_btn_01", "go": 303, "path": "FakeOverlay/Btn", "component": "Image",
            "file_id": 305, "field": "m_Sprite", "file_id_ref": 21300000,
            "rect": {"anchorMin": [0.5, 0.5], "anchorMax": [0.5, 0.5], "pos": [0, 0],
                     "sizeDelta": [300, 110], "pivot": [0.5, 0.5]},
            "color": [1, 1, 1, 1], "preserveAspect": 1,
        }],
        "invariants": {
            "forbidden_guids_in_scene": [LEGACY_GUID],
            "preserve_docs": [301, 302, 303, 304, 305, 306, 307, 308],
            "expected_fields": {"301": {"m_IsActive": "0"}},
            "sprite_fields": {"306": {"spriteField": "ui_demo_dot_01"}},
            "inactive_gos": [301],
            "canvases": [],
            "tap_sfx_markers": [],
        },
        "capture": {
            "fresh_dir": "Temp/screen-captures/demo",
            "baseline_dir": "Docs/art/verify/demo/capture",
            "sizes": ["900x1900"],
            "stage": {"backdrop_piece": "ui_demo_bg_01", "background": [0.02, 0.01, 0.05]},
            "states": [{"id": "open", "show": ["FakeOverlay/Btn"],
                        "hide": ["FakeOverlay/Btn/Inner"],
                        "place": [{"go": "FakeOverlay", "anchoredPosition": [-10, 5]}]}],
            "diff": {"pixel_tolerance": 16, "bad_ratio_max": 0.005, "mean_abs_max": 2.0},
            "probes": [],
        },
    }


def make_prefab_sandbox(name: str, mutate=None) -> tuple[Path, Path]:
    root = fresh(name)
    (root / "Docs/art/evidence/concepts/v12").mkdir(parents=True, exist_ok=True)
    (root / "Docs/art/evidence/concepts/v12/splash.jpg").write_bytes(b"concept")
    (root / "Assets/Scenes").mkdir(parents=True, exist_ok=True)
    (root / "Assets/Scenes/Fake.unity").write_text(
        "%YAML 1.1\n%TAG !u! tag:unity3d.com,2011:\n--- !u!1 &101\nGameObject:\n"
        "  m_Name: Btn\n", encoding="utf-8")
    write_fake_prefab(root)
    contract = prefab_contract(root)
    if mutate:
        mutate(contract)
    path = write_contract(root, contract)
    return root, path


def test_kit_prefab_contract() -> None:
    root, _ = make_prefab_sandbox("kit-prefab-contract")
    data = sc.load_contract(SCREEN, root=root)
    assert data["scene"].endswith(".prefab"), data["scene"]
    assert data["capture"]["stage"]["backdrop_piece"] == "ui_demo_bg_01"
    paths = sc.hierarchy_paths(
        (root / "Assets/Prefabs/UI/FakeOverlay.prefab").read_text(encoding="utf-8"))
    assert set(paths) == {"FakeOverlay", "FakeOverlay/Btn", "FakeOverlay/Btn/Inner"}, paths
    assert paths["FakeOverlay/Btn/Inner"] == {"go": 307, "transform": 308}, paths
    assert paths["FakeOverlay"] == {"go": 301, "transform": 302}, paths

    def expect_error(name: str, mutate, needles: list[str]) -> None:
        neg_root, _ = make_prefab_sandbox("kit-prefab-contract-" + name, mutate=mutate)
        try:
            sc.load_contract(SCREEN, root=neg_root)
        except sc.ContractError as error:
            message = str(error)
            assert "demo.md" in message, (name, message)
            for needle in needles:
                assert needle in message, (name, needle, message)
        else:
            raise AssertionError("%s: expected ContractError" % name)

    def set_stage(key, value):
        def mutate(c: dict) -> None:
            c["capture"]["stage"][key] = value
        return mutate

    def set_state(key, value):
        def mutate(c: dict) -> None:
            c["capture"]["states"][0][key] = value
        return mutate

    def set_place(value):
        def mutate(c: dict) -> None:
            c["capture"]["states"][0]["place"] = value
        return mutate

    def no_stage(c: dict) -> None:
        c["capture"].pop("stage")

    expect_error("no-stage", no_stage, ["capture.stage", "missing required field"])
    expect_error("stage-extra-key", set_stage("extra", 1), ["capture.stage", "unknown key"])
    expect_error("backdrop-unknown", set_stage("backdrop_piece", "ui_demo_nope_01"),
                 ["capture.stage.backdrop_piece", "unknown piece id"])
    expect_error("background-4", set_stage("background", [0, 0, 0, 1]),
                 ["capture.stage.background"])
    expect_error("background-range", set_stage("background", [0, 0, 1.5]),
                 ["capture.stage.background"])
    expect_error("show-int", set_state("show", [303]),
                 ["capture.states[0].show[0]", "paths (strings)"])
    expect_error("show-unknown-path", set_state("show", ["FakeOverlay/Nope"]),
                 ["capture.states[0].show[0]", "not found in prefab hierarchy"])
    expect_error("hide-int", set_state("hide", [307]),
                 ["capture.states[0].hide[0]", "paths (strings)"])
    expect_error("place-rect-file-id",
                 set_place([{"go": "FakeOverlay", "rect_file_id": 302,
                             "anchoredPosition": [0, 0]}]),
                 ["capture.states[0].place[0]", "rect_file_id"])
    expect_error("place-missing-anchored",
                 set_place([{"go": "FakeOverlay"}]), ["place[0]", "anchoredPosition"])
    expect_error("place-unknown-path",
                 set_place([{"go": "FakeOverlay/Nope", "anchoredPosition": [0, 0]}]),
                 ["place[0].go", "not found in prefab hierarchy"])
    expect_error("place-dup-go",
                 set_place([{"go": "FakeOverlay", "anchoredPosition": [0, 0]},
                            {"go": "FakeOverlay", "anchoredPosition": [1, 1]}]),
                 ["place[1].go", "duplicate"])

    def node_path(c: dict) -> None:
        c["nodes"][0]["path"] = "FakeOverlay/Wrong"

    expect_error("node-path-mismatch", node_path,
                 ["nodes[0].path", "FakeOverlay/Btn"])

    def sf_unknown_piece(c: dict) -> None:
        c["invariants"]["sprite_fields"]["306"]["spriteField"] = "ui_demo_nope_01"

    expect_error("sprite-fields-unknown-piece", sf_unknown_piece,
                 ["invariants.sprite_fields.306.spriteField", "unknown piece id"])

    def sf_missing_fid(c: dict) -> None:
        c["invariants"]["sprite_fields"]["999"] = {"spriteField": "ui_demo_dot_01"}

    expect_error("sprite-fields-missing-fid", sf_missing_fid,
                 ["invariants.sprite_fields.999", "not found"])

    def sf_collision(c: dict) -> None:
        c["invariants"]["expected_fields"]["306"] = {"spriteField": "{fileID: 0}"}

    expect_error("sprite-fields-collision", sf_collision,
                 ["invariants.sprite_fields.306.spriteField", "expected_fields"])

    def sf_empty_fields(c: dict) -> None:
        c["invariants"]["sprite_fields"]["306"] = {}

    expect_error("sprite-fields-empty", sf_empty_fields, ["invariants.sprite_fields.306"])

    # Stage prohibido en modo escena (contrato .unity valido + stage -> ContractError).
    scene_root, _, _ = make_sandbox(
        "kit-prefab-contract-scene-stage",
        mutate=lambda c: c["capture"].__setitem__("stage", {"background": [0, 0, 0]}))
    try:
        sc.load_contract(SCREEN, root=scene_root)
    except sc.ContractError as error:
        message = str(error)
        assert "capture.stage" in message and ".prefab" in message, message
    else:
        raise AssertionError("scene contract with stage should raise ContractError")

    # Dos hermanos homonimos -> path duplicado -> ContractError de hierarchy_paths.
    dup_root, _ = make_prefab_sandbox("kit-prefab-contract-dup-sibling")
    button_guid = sc.guid_hex(sc.piece_guid(SCREEN, "ui_demo_btn_01"))
    dot_guid = sc.guid_hex(sc.piece_guid(SCREEN, "ui_demo_dot_01"))
    duplicate = (FAKE_PREFAB
                 .replace("__BTN_GUID__", button_guid).replace("__DOT_GUID__", dot_guid)
                 + "--- !u!1 &309\nGameObject:\n  m_Component:\n  - component: {fileID: 310}\n"
                   "  m_Name: Btn\n  m_IsActive: 1\n--- !u!224 &310\nRectTransform:\n"
                   "  m_GameObject: {fileID: 309}\n  m_Children: []\n  m_Father: {fileID: 302}\n")
    write_fake_prefab(dup_root, duplicate)
    try:
        sc.load_contract(SCREEN, root=dup_root)
    except sc.ContractError as error:
        message = str(error)
        assert "duplicate hierarchy path" in message and "FakeOverlay/Btn" in message, message
    else:
        raise AssertionError("duplicate sibling path should raise ContractError")


def test_kit_prefab_check() -> None:
    root, _ = make_prefab_sandbox("kit-prefab-check")
    code, out = run_build("--screen", SCREEN, "--root", str(root))
    assert code == 0, "prefab sandbox build failed %d: %s" % (code, out)
    for extra in ((), ("--no-wiring",)):
        code, out = run_check("--screen", SCREEN, "--root", str(root), *extra)
        assert code == 0 and "PASS" in out, "prefab check %s failed %d: %s" % (extra, code, out)
        assert "INVARIANT-CANVAS" not in out, out
        assert "INVARIANT-EXPECTED" not in out, out

    prefab_path = root / "Assets/Prefabs/UI/FakeOverlay.prefab"
    original = prefab_path.read_text(encoding="utf-8")
    dot_guid = sc.guid_hex(sc.piece_guid(SCREEN, "ui_demo_dot_01"))
    other_guid = sc.guid_hex(sc.piece_guid(SCREEN, "ui_demo_bg_01"))
    mutated = original.replace("spriteField: {fileID: 21300000, guid: %s, type: 3}" % dot_guid,
                               "spriteField: {fileID: 21300000, guid: %s, type: 3}" % other_guid)
    assert mutated != original, "spriteField line not found in fake prefab"
    prefab_path.write_text(mutated, encoding="utf-8", newline="\n")
    for extra in ((), ("--no-wiring",)):
        code, out = run_check("--screen", SCREEN, "--root", str(root), *extra)
        assert code == 1 and "INVARIANT-EXPECTED &306: spriteField" in out, (
            "sprite_fields mutation %s: %d %s" % (extra, code, out))
    prefab_path.write_text(original, encoding="utf-8", newline="\n")

    def drop_backdrop(c: dict) -> None:
        c["capture"]["stage"].pop("backdrop_piece")

    rewrite_check_contract(root, drop_backdrop)
    code, out = run_check("--screen", SCREEN, "--root", str(root))
    assert code == 2 and "CONTRACT" in out and "ui_demo_bg_01" in out, (
        "backdrop piece without reference: %d %s" % (code, out))


HORIZONTAL_SCALER = (1900.0, 900.0, 0.0)
HORIZONTAL_PROBE_RECT = [-560, 45, 100, 60]
HORIZONTAL_SIZES = ((1900, 900), (1600, 900), (1950, 900))
VERTICAL_SIZES = ((900, 1900), (900, 1600), (900, 1950))


def horizontal_capture_png(path: Path, width: int, height: int, state: str) -> Path:
    """PNG sintetico horizontal: fondo plum; en login el rect naranja en el box del probe."""
    path.parent.mkdir(parents=True, exist_ok=True)
    img = Image.new("RGBA", (width, height), (40, 25, 55, 255))
    draw = ImageDraw.Draw(img)
    draw.rectangle((10, 10, 29, 29), fill=(32, 20, 48, 255))  # detalle: no uniforme
    if state == "login":
        box = check_screen.probe_box({"rect": HORIZONTAL_PROBE_RECT}, width, height,
                                     HORIZONTAL_SCALER)
        assert box is not None, (width, height)
        left, top, right, bottom = box
        draw.rectangle((left, top, right - 1, bottom - 1), fill=(241, 123, 16, 255))
    img.save(path, format="PNG", optimize=False, compress_level=9)
    return path


def make_horizontal_capture_sandbox(name: str) -> Path:
    """Sandbox con contrato scaler [1900,900,0], sizes horizontales y capturas sinteticas."""
    root, _, _ = make_sandbox(name)
    sha = sha_of(root / "Docs/art/ui/demo/approved/ui_demo_btn_01@3x.png")
    contract = capture_check_contract(sha)
    contract["invariants"]["canvases"][0]["scaler"] = [1900, 900, 0]
    contract["capture"]["sizes"] = ["1900x900", "1600x900", "1950x900"]
    contract["capture"]["probes"] = [
        {"state": "login", "rect": list(HORIZONTAL_PROBE_RECT),
         "rgb": [[200, 255], [80, 190], [0, 90]], "min_fraction": 0.8,
         "why": "orange only in login"},
        {"state": "opening", "rect": list(HORIZONTAL_PROBE_RECT),
         "rgb": [[20, 80], [10, 60], [20, 90]], "min_fraction": 0.8,
         "why": "dark ground where the pill would be"},
        {"state": "both", "rect": [300, 100, 20, 20],
         "rgb": [[20, 80], [10, 60], [20, 90]], "min_fraction": 0.8,
         "why": "dark middle in both states"},
    ]
    write_contract(root, contract)
    scene = CHECK_SCENE.replace("__PIECE_GUID__", sc.guid_hex(sc.piece_guid(SCREEN, PIECE_ID)))
    anchor = "m_ReferenceResolution: {x: 900, y: 1900}"
    assert anchor in scene, "CHECK_SCENE scaler anchor moved"
    scene = scene.replace(anchor, "m_ReferenceResolution: {x: 1900, y: 900}")
    (root / "Assets/Scenes/Fake.unity").write_text(scene, encoding="utf-8", newline="\n")
    code, out = run_build("--screen", SCREEN, "--root", str(root))
    assert code == 0, "horizontal sandbox build failed %d: %s" % (code, out)
    for state in CAPTURE_STATES:
        for width, height in HORIZONTAL_SIZES:
            name_png = "%s_%dx%d.png" % (state, width, height)
            horizontal_capture_png(root / "Docs/art/verify/demo/capture" / name_png,
                                   width, height, state)
            horizontal_capture_png(root / "Temp/screen-captures/demo" / name_png,
                                   width, height, state)
    return root


def test_kit_probe_horizontal() -> None:
    """v1.4: probe_box/probe_fraction escalan por invariants.canvases[0].scaler (horizontal)."""
    # probe_scaler: sale del contrato; default (900,1900,0) cuando canvases es [].
    assert check_screen.probe_scaler(
        {"invariants": {"canvases": [{"scaler": [1900, 900, 0]}]}}) == HORIZONTAL_SCALER
    assert check_screen.probe_scaler({"invariants": {"canvases": []}}) == (900.0, 1900.0, 0.0)
    # probe_box horizontal [1900,900,0] rect [-560,45,100,60] en los 3 tamanos.
    expected = {1900: (340, 375, 440, 435), 1600: (286, 387, 371, 437), 1950: (349, 373, 452, 435)}
    for width, box in expected.items():
        actual = check_screen.probe_box({"rect": HORIZONTAL_PROBE_RECT}, width, 900,
                                        HORIZONTAL_SCALER)
        assert actual == box, (width, actual, box)
    # match 1 usa H/refH y match 0.5 la media geometrica.
    assert check_screen.probe_box({"rect": HORIZONTAL_PROBE_RECT}, 1600, 900,
                                  (1900.0, 900.0, 1.0)) == (190, 375, 290, 435)
    assert check_screen.probe_box({"rect": HORIZONTAL_PROBE_RECT}, 1900, 950,
                                  (1900.0, 900.0, 1.0)) == (306, 396, 412, 459)
    assert check_screen.probe_box({"rect": HORIZONTAL_PROBE_RECT}, 1900, 950,
                                  (1900.0, 900.0, 0.5)) == (323, 398, 426, 460)
    assert check_screen.probe_box({"rect": HORIZONTAL_PROBE_RECT}, 1600, 900,
                                  (1900.0, 900.0, 0.5)) == (240, 381, 332, 436)

    root = make_horizontal_capture_sandbox("kit-probe-horizontal")
    code, out = run_check("--screen", SCREEN, "--root", str(root), "--captures")
    assert code == 0 and "PASS" in out, "horizontal captures failed %d: %s" % (code, out)
    assert "CAPTURES    checked (6/6" in out, out

    # color mutado (fresh == baseline, sin diff): el probe naranja falla en 1600x900.
    for folder in ("Temp/screen-captures/demo", "Docs/art/verify/demo/capture"):
        horizontal_capture_png(root / folder / "login_1600x900.png", 1600, 900, "opening")
    code, out = run_check("--screen", SCREEN, "--root", str(root), "--captures")
    assert code == 1, "mutated colour expected exit 1, got %d: %s" % (code, out)
    assert "CAPTURE-PROBE login 1600x900 [login] orange only in login" in out, out
    assert "CAPTURE-DIFF" not in out, out

    # rect fuera del PNG en 1950x900 (y=445, h=10 -> top -12; en 1900x900 y 1600x900 entra).
    def push_probe_out(data: dict) -> None:
        data["capture"]["probes"][2]["rect"] = [0, 445, 10, 10]

    rewrite_check_contract(root, push_probe_out)
    code, out = run_check("--screen", SCREEN, "--root", str(root), "--captures")
    assert code == 1, "outside rect expected exit 1, got %d: %s" % (code, out)
    assert "falls outside the 1950x900 capture" in out, out
    assert "falls outside the 1900x900 capture" not in out, out
    assert "falls outside the 1600x900 capture" not in out, out

    # negativos de schema: scaler [0,900,0] y [900,1900,1.5] -> ContractError.
    def expect_scaler_error(name: str, scaler: list) -> None:
        def mutate(contract: dict) -> None:
            contract["invariants"]["canvases"][0]["scaler"] = scaler

        neg_root, _, _ = make_sandbox("kit-probe-horizontal-" + name, mutate=mutate)
        try:
            sc.load_contract(SCREEN, root=neg_root)
        except sc.ContractError as error:
            message = str(error)
            assert "demo.md" in message, (name, message)
            assert "invariants.canvases[0].scaler" in message, (name, message)
            assert "width > 0, height > 0, match 0..1" in message, (name, message)
        else:
            raise AssertionError("%s: expected ContractError for scaler %r" % (name, scaler))

    expect_scaler_error("zero-width", [0, 900, 0])
    expect_scaler_error("match-over-one", [900, 1900, 1.5])


def test_kit_probe_vertical_regression() -> None:
    """v1.4 no mueve el mapeo vertical v1.2/v1.3 (scaler [900,1900,0])."""
    expected = {1900: (400, 920, 500, 980), 1600: (400, 770, 500, 830),
                1950: (400, 945, 500, 1005)}
    for height, box in expected.items():
        legacy = check_screen.probe_box({"rect": [0, 0, 100, 60]}, 900, height)
        explicit = check_screen.probe_box({"rect": [0, 0, 100, 60]}, 900, height,
                                          (900.0, 1900.0, 0.0))
        assert legacy == box and explicit == box, (height, legacy, explicit, box)

    root, _, _ = make_sandbox("kit-probe-vertical-regression")
    sha = sha_of(root / "Docs/art/ui/demo/approved/ui_demo_btn_01@3x.png")
    contract = capture_check_contract(sha)
    contract["capture"]["sizes"] = ["900x1900", "900x1600", "900x1950"]
    write_contract(root, contract)
    scene = CHECK_SCENE.replace("__PIECE_GUID__", sc.guid_hex(sc.piece_guid(SCREEN, PIECE_ID)))
    (root / "Assets/Scenes/Fake.unity").write_text(scene, encoding="utf-8", newline="\n")
    code, out = run_build("--screen", SCREEN, "--root", str(root))
    assert code == 0, "vertical sandbox build failed %d: %s" % (code, out)
    for state in CAPTURE_STATES:
        for width, height in VERTICAL_SIZES:
            name_png = "%s_%dx%d.png" % (state, width, height)
            capture_png(root / "Docs/art/verify/demo/capture" / name_png, width, height, state)
            capture_png(root / "Temp/screen-captures/demo" / name_png, width, height, state)
    code, out = run_check("--screen", SCREEN, "--root", str(root), "--captures")
    assert code == 0 and "PASS" in out, "vertical captures failed %d: %s" % (code, out)
    assert "CAPTURES    checked (6/6" in out, out


FAKE_SPRITE_REL = "Assets/Sprites/FakeSprite.png"


def write_fake_sprite(root: Path) -> None:
    path = root / FAKE_SPRITE_REL
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(b"fake-sprite-bytes")


def valid_layout() -> dict:
    """Layout valido contra Fake.unity (ids 101, 102)."""
    return {
        "scaler": [1900, 900],
        "letterbox": [19, 9],
        "rects": [
            {"go": 101, "rect_file_id": 101, "anchorMin": [0.5, 0.5], "anchorMax": [0.5, 0.5],
             "anchoredPosition": [0, 0], "sizeDelta": [1900, 1068.75]},
            {"go": 101, "rect_file_id": 102, "anchoredPosition": [10, -5], "rotZ": 180},
        ],
        "sprites": [
            {"go": 101, "file_id": 102, "sprite_path": FAKE_SPRITE_REL},
        ],
    }


WIDE_STATE_SIZES = ["1900x900", "1600x900"]


def with_state_keys(sizes: list, layout: dict | None):
    def mutate(contract: dict) -> None:
        state = contract["capture"]["states"][0]
        if sizes is not None:
            state["sizes"] = sizes
        if layout is not None:
            state["layout"] = layout
    return mutate


def make_layout_sandbox(name: str, mutate=None):
    base = mutate
    if base is not None:
        def chained(contract: dict) -> None:
            contract["capture"]["states"][0]["sizes"] = ["1900x900", "1600x900"]
            contract["capture"]["states"][0]["layout"] = valid_layout()
            base(contract)
    else:
        def chained(contract: dict) -> None:
            contract["capture"]["states"][0]["sizes"] = ["1900x900", "1600x900"]
            contract["capture"]["states"][0]["layout"] = valid_layout()
    root, _, _ = make_sandbox(name, mutate=chained)
    write_fake_sprite(root)
    return root


def test_kit_state_layout() -> None:
    root = make_layout_sandbox("kit-state-layout")
    data = sc.load_contract(SCREEN, root=root)
    state = data["capture"]["states"][0]
    assert state["sizes"] == ["1900x900", "1600x900"], state.get("sizes")
    assert state["layout"] == valid_layout(), state.get("layout")

    # Estado con solo sizes (sin layout) es valido.
    root_sizes, _, _ = make_sandbox("kit-state-layout-sizes-only",
                                    mutate=with_state_keys(["1900x900"], None))
    data = sc.load_contract(SCREEN, root=root_sizes)
    assert data["capture"]["states"][0]["sizes"] == ["1900x900"]
    assert "layout" not in data["capture"]["states"][0]

    # Compat: contrato sin sizes/layout no declara las claves (v1.4 intacto).
    plain, _, _ = make_sandbox("kit-state-layout-plain")
    data = sc.load_contract(SCREEN, root=plain)
    assert "sizes" not in data["capture"]["states"][0]
    assert "layout" not in data["capture"]["states"][0]


def test_kit_state_layout_invalid() -> None:
    def expect_error(name: str, mutate, needles: list[str], prefab: bool = False) -> None:
        if prefab:
            neg_root, _ = make_prefab_sandbox("kit-state-layout-" + name, mutate=mutate)
        else:
            neg_root = make_layout_sandbox("kit-state-layout-" + name, mutate=mutate)
        try:
            sc.load_contract(SCREEN, root=neg_root)
        except sc.ContractError as error:
            message = str(error)
            assert "demo.md" in message, (name, message)
            for needle in needles:
                assert needle in message, (name, needle, message)
        else:
            raise AssertionError("%s: expected ContractError" % name)

    def layout_mutate(mutate_layout):
        def mutate(contract: dict) -> None:
            mutate_layout(contract["capture"]["states"][0]["layout"])
        return mutate

    def state_mutate(mutate_state):
        def mutate(contract: dict) -> None:
            mutate_state(contract["capture"]["states"][0])
        return mutate

    L = "capture.states[0].layout"
    expect_error("layout-extra-key", layout_mutate(lambda lay: lay.__setitem__("extra", 1)),
                 [L, "unknown key", "extra"])
    expect_error("layout-not-object", state_mutate(lambda st: st.__setitem__("layout", [1])),
                 [L, "must be an object"])
    expect_error("layout-empty", state_mutate(lambda st: st.__setitem__("layout", {})),
                 [L, "at least one of"])
    expect_error("scaler-three", layout_mutate(lambda lay: lay.__setitem__("scaler", [1900, 900, 0])),
                 [L + ".scaler", "2 finite numbers"])
    expect_error("scaler-zero", layout_mutate(lambda lay: lay.__setitem__("scaler", [0, 900])),
                 [L + ".scaler", "> 0"])
    expect_error("letterbox-negative",
                 layout_mutate(lambda lay: lay.__setitem__("letterbox", [19, -9])),
                 [L + ".letterbox", "> 0"])
    expect_error("rect-extra-key",
                 layout_mutate(lambda lay: lay["rects"][0].__setitem__("z", 0)),
                 [L + ".rects[0]", "unknown key", "z"])
    expect_error("rect-missing-rect-id",
                 layout_mutate(lambda lay: lay["rects"][0].pop("rect_file_id")),
                 [L + ".rects[0].rect_file_id", "missing required field"])
    expect_error("rect-missing-go",
                 layout_mutate(lambda lay: lay["rects"][0].pop("go")),
                 [L + ".rects[0].go", "missing required field"])
    expect_error("rect-go-unknown",
                 layout_mutate(lambda lay: lay["rects"][0].__setitem__("go", 999)),
                 [L + ".rects[0].go", "999", "not found in scene"])
    expect_error("rect-id-unknown",
                 layout_mutate(lambda lay: lay["rects"][0].__setitem__("rect_file_id", 888)),
                 [L + ".rects[0].rect_file_id", "888", "not found in scene"])
    expect_error("rect-id-duplicate",
                 layout_mutate(lambda lay: lay["rects"][1].__setitem__("rect_file_id", 101)),
                 [L + ".rects[1].rect_file_id", "duplicate"])
    expect_error("rect-pair-three",
                 layout_mutate(lambda lay: lay["rects"][1].__setitem__("anchoredPosition", [1, 2, 3])),
                 [L + ".rects[1].anchoredPosition", "2 finite numbers"])
    expect_error("rect-rotz-string",
                 layout_mutate(lambda lay: lay["rects"][1].__setitem__("rotZ", "180")),
                 [L + ".rects[1].rotZ", "finite number"])
    expect_error("rects-empty", layout_mutate(lambda lay: lay.__setitem__("rects", [])),
                 [L + ".rects", "non-empty list"])
    expect_error("sprite-missing-path",
                 layout_mutate(lambda lay: lay["sprites"][0].pop("sprite_path")),
                 [L + ".sprites[0].sprite_path", "missing required field"])
    expect_error("sprite-extra-key",
                 layout_mutate(lambda lay: lay["sprites"][0].__setitem__("sprite", "x")),
                 [L + ".sprites[0]", "unknown key", "sprite"])
    expect_error("sprite-go-unknown",
                 layout_mutate(lambda lay: lay["sprites"][0].__setitem__("go", 999)),
                 [L + ".sprites[0].go", "not found in scene"])
    expect_error("sprite-file-unknown",
                 layout_mutate(lambda lay: lay["sprites"][0].__setitem__("file_id", 777)),
                 [L + ".sprites[0].file_id", "not found in scene"])
    expect_error("sprite-file-missing",
                 layout_mutate(lambda lay: lay["sprites"][0].__setitem__(
                     "sprite_path", "Assets/Sprites/Nope.png")),
                 [L + ".sprites[0].sprite_path", "file not found"])
    expect_error("sprite-outside-assets",
                 layout_mutate(lambda lay: lay["sprites"][0].__setitem__(
                     "sprite_path", "Docs/art/evidence/concepts/v12/splash.jpg")),
                 [L + ".sprites[0].sprite_path", "under Assets/"])
    expect_error("sprite-traversal",
                 layout_mutate(lambda lay: lay["sprites"][0].__setitem__(
                     "sprite_path", "Assets/../x.png")),
                 [L + ".sprites[0].sprite_path", "under Assets/"])
    expect_error("sprite-duplicate",
                 layout_mutate(lambda lay: lay["sprites"].append(
                     {"go": 101, "file_id": 102, "sprite_path": FAKE_SPRITE_REL})),
                 [L + ".sprites[1].file_id", "duplicate"])
    expect_error("sizes-not-wxh", state_mutate(lambda st: st.__setitem__("sizes", ["900", "900x1600"])),
                 ["capture.states[0].sizes[0]", "must be WxH"])
    expect_error("sizes-empty", state_mutate(lambda st: st.__setitem__("sizes", [])),
                 ["capture.states[0].sizes", "non-empty list"])
    expect_error("sizes-duplicate",
                 state_mutate(lambda st: st.__setitem__("sizes", ["1900x900", "1900x900"])),
                 ["capture.states[0].sizes[1]", "duplicate size"])
    expect_error("prefab-layout",
                 lambda c: c["capture"]["states"][0].__setitem__("layout", {"scaler": [1900, 900]}),
                 ["capture.states[0].layout", ".unity"], prefab=True)


def test_kit_state_layout_check() -> None:
    root = make_check_sandbox("kit-state-layout-check")

    def add_wide(data: dict) -> None:
        data["capture"]["states"].append({
            "id": "wide", "show": [102], "hide": [101],
            "sizes": ["1900x900", "1600x900"], "layout": valid_layout(),
        })

    write_fake_sprite(root)
    rewrite_check_contract(root, add_wide)
    loaded = sc.load_contract(SCREEN, root=root)
    assert loaded["capture"]["states"][1]["layout"] == valid_layout()
    code, out = run_check("--screen", SCREEN, "--root", str(root))
    assert code == 0 and "PASS" in out, "static check with layout state failed %d: %s" % (code, out)
    code, out = run_check("--screen", SCREEN, "--root", str(root), "--captures")
    assert code == 1, "expected exit 1 without captures, got %d: %s" % (code, out)
    assert "CAPTURE-MISSING wide 1900x900" in out, out
    assert "CAPTURE-MISSING wide 1600x900" in out, out
    assert "CAPTURE-MISSING login 900x1900" in out, out
    assert "CAPTURE-MISSING login 1900x900" not in out, out


WIDE_PROBE_RECT = [-560, 45, 100, 60]
WIDE_SCALER = (1900.0, 900.0, 0.0)
WIDE_SIZES = ((1900, 900), (1600, 900))


def wide_capture_png(path: Path, width: int, height: int, state: str) -> Path:
    """PNG horizontal sintetico: fondo plum; en wide el rect naranja del box del probe wide."""
    path.parent.mkdir(parents=True, exist_ok=True)
    img = Image.new("RGBA", (width, height), (40, 25, 55, 255))
    draw = ImageDraw.Draw(img)
    draw.rectangle((10, 10, 29, 29), fill=(32, 20, 48, 255))
    if state == "wide":
        box = check_screen.probe_box({"rect": WIDE_PROBE_RECT}, width, height, WIDE_SCALER)
        assert box is not None, (width, height)
        left, top, right, bottom = box
        draw.rectangle((left, top, right - 1, bottom - 1), fill=(241, 123, 16, 255))
    img.save(path, format="PNG", optimize=False, compress_level=9)
    return path


def make_state_sizes_sandbox(name: str, with_scaler: bool = True) -> Path:
    """Sandbox con estado `wide` de sizes propios (layout.scaler opcional) y capturas sinteticas."""
    root, _, _ = make_sandbox(name)
    sha = sha_of(root / "Docs/art/ui/demo/approved/ui_demo_btn_01@3x.png")
    contract = capture_check_contract(sha)
    wide = {"id": "wide", "show": [102], "hide": [101], "sizes": list(WIDE_STATE_SIZES)}
    if with_scaler:
        wide["layout"] = {"scaler": [1900, 900]}
    contract["capture"]["states"].append(wide)
    contract["capture"]["probes"] = [
        {"state": "login", "rect": [0, 0, 40, 20], "rgb": [[200, 255], [80, 190], [0, 90]],
         "min_fraction": 0.8, "why": "orange only in login"},
        {"state": "opening", "rect": [0, 0, 40, 20], "rgb": [[20, 80], [10, 60], [20, 90]],
         "min_fraction": 0.8, "why": "dark ground where the pill would be"},
        {"state": "wide", "rect": list(WIDE_PROBE_RECT), "rgb": [[200, 255], [80, 190], [0, 90]],
         "min_fraction": 0.8, "why": "orange only in wide"},
        {"state": "both", "rect": [0, -100, 20, 20], "rgb": [[20, 80], [10, 60], [20, 90]],
         "min_fraction": 0.8, "why": "dark below centre in every state"},
    ]
    write_contract(root, contract)
    scene = CHECK_SCENE.replace("__PIECE_GUID__", sc.guid_hex(sc.piece_guid(SCREEN, PIECE_ID)))
    (root / "Assets/Scenes/Fake.unity").write_text(scene, encoding="utf-8", newline="\n")
    code, out = run_build("--screen", SCREEN, "--root", str(root))
    assert code == 0, "state-sizes sandbox build failed %d: %s" % (code, out)
    for folder in ("Docs/art/verify/demo/capture", "Temp/screen-captures/demo"):
        for state in CAPTURE_STATES:
            for width, height in CAPTURE_SIZES:
                capture_png(root / folder / ("%s_%dx%d.png" % (state, width, height)),
                            width, height, state)
        for width, height in WIDE_SIZES:
            wide_capture_png(root / folder / ("wide_%dx%d.png" % (width, height)),
                             width, height, "wide")
    return root


def test_kit_state_sizes_probes() -> None:
    """v1.5: state.layout.scaler manda en los probes de ese estado; sizes propios en el loop."""
    vertical = {"invariants": {"canvases": [{"scaler": [900, 1900, 0]}]}}
    assert check_screen.state_probe_scaler(vertical, {"layout": {"scaler": [1900, 900]}}) == WIDE_SCALER
    fractional = {"invariants": {"canvases": [{"scaler": [900, 1900, 0.25]}]}}
    assert check_screen.state_probe_scaler(fractional,
                                           {"layout": {"scaler": [1900, 900]}}) == (1900.0, 900.0, 0.25)
    assert check_screen.state_probe_scaler(vertical, {"id": "x"}) == (900.0, 1900.0, 0.0)
    assert check_screen.state_probe_scaler({"invariants": {"canvases": []}},
                                           {"layout": {"scaler": [1900, 900]}}) == WIDE_SCALER

    root = make_state_sizes_sandbox("kit-state-sizes-probes")
    code, out = run_check("--screen", SCREEN, "--root", str(root), "--captures")
    assert code == 0 and "PASS" in out, "state sizes/scaler captures failed %d: %s" % (code, out)
    assert "CAPTURES    checked (6/6" in out, out
    assert "3 estado(s) x tamanos por estado" in out, out
    assert "CAPTURE-MISSING" not in out, out

    # Sin layout.scaler el probe wide se evalua con el escaler del contrato [900,1900,0]:
    # rect [-560,45,100,60] cae fuera del PNG de 1900x900 -> falla visible.
    fallback = make_state_sizes_sandbox("kit-state-sizes-probes-fallback", with_scaler=False)
    code, out = run_check("--screen", SCREEN, "--root", str(fallback), "--captures")
    assert code == 1, "fallback scaler expected exit 1, got %d: %s" % (code, out)
    assert "CAPTURE-PROBE wide 1900x900 [wide] orange only in wide" in out, out
    assert "falls outside the 1900x900 capture" in out, out
    assert "CAPTURE-DIFF" not in out, out


CASES = [
    ("pending", test_pending),
    ("rejected", test_rejected),
    ("sha-mismatch", test_sha_mismatch),
    ("approved-missing", test_approved_missing),
    ("happy-build", test_happy_build),
    ("drift", test_drift),
    ("meta-guid", test_meta_guid),
    ("guid", test_guid),
    ("meta-template", test_meta_template),
    ("ledger-upsert", test_ledger_upsert),
    ("contract-missing", test_contract_missing),
    ("missing-field", test_missing_field),
    ("output-path", test_output_path),
    ("json-block", test_json_block),
    ("alpha-rules", test_alpha_rules),
    ("check-clean", test_check_clean),
    ("check-asset-px", test_check_asset_px),
    ("check-pending", test_check_pending),
    ("check-guid-reused", test_check_guid_reused),
    ("check-meta-missing", test_check_meta_missing),
    ("check-wire-legacy", test_check_wire_legacy),
    ("check-captures-clean", test_check_captures_clean),
    ("check-captures-swap", test_check_captures_swap),
    ("check-captures-diff", test_check_captures_diff),
    ("check-captures-missing", test_check_captures_missing),
    ("check-captures-baseline-size", test_check_captures_baseline_size),
    ("check-captures-fresh-size", test_check_captures_fresh_size),
    ("check-captures-missing-baseline", test_check_captures_missing_baseline),
    ("check-captures-uniform", test_check_captures_uniform),
    ("check-captures-override", test_check_captures_override),
    ("kit-optional-invariants", test_kit_optional_invariants),
    ("kit-declared-invariant-fails", test_kit_declared_invariant_fails),
    ("kit-expected-fields", test_kit_expected_fields),
    ("kit-inactive-gos", test_kit_inactive_gos),
    ("kit-art-dir", test_kit_art_dir),
    ("kit-label-outline", test_kit_label_outline),
    ("kit-composite-reuse", test_kit_composite_reuse),
    ("kit-state-place", test_kit_state_place),
    ("kit-state-place-captures", test_kit_state_place_captures),
    ("kit-prefab-contract", test_kit_prefab_contract),
    ("kit-prefab-check", test_kit_prefab_check),
    ("kit-probe-horizontal", test_kit_probe_horizontal),
    ("kit-probe-vertical-regression", test_kit_probe_vertical_regression),
    ("kit-state-layout", test_kit_state_layout),
    ("kit-state-layout-invalid", test_kit_state_layout_invalid),
    ("kit-state-layout-check", test_kit_state_layout_check),
    ("kit-state-sizes-probes", test_kit_state_sizes_probes),
]


def main() -> int:
    failures = 0
    for name, function in CASES:
        try:
            function()
        except Exception as error:  # noqa: BLE001 - report every failing case
            failures += 1
            print("FAIL %s: %s" % (name, error))
        else:
            print("PASS %s" % name)
    total = len(CASES)
    if failures:
        print("FAIL %d/%d cases" % (failures, total))
        return 1
    print("PASS %d/%d cases" % (total, total))
    return 0


if __name__ == "__main__":
    sys.exit(main())
