#!/usr/bin/env python3
"""Gate estatico del rollout tipografico: todo TMP_Text del juego usa la fuente de marca.

    python tools/art/check_typography_rollout.py [--json] [--root DIR]

Reglas (exit 0 = PASS / 1 = hallazgos / 2 = error de lectura):

    TYPO-FONT   cada componente TextMeshPro (MonoBehaviour con m_Script guid
                f4688fdb7df04437aeb418b961361dc5) en `Assets/**/*.unity|*.prefab` debe
                serializar `m_fontAsset: {fileID: 11400000, guid:
                e8d387e46e6028b44be7d3f70cf99724, type: 2}` (MatchBallance Display SDF).
                Se excluye el demo de terceros `Assets/Matthew Guz/**`.
    TYPO-FALLBACK `Assets/TextMesh Pro/Resources/TMP Settings.asset` declara
                LiberationSans SDF (guid 8f586378b4e144a9851e7b34d9b748ee) en
                `m_fallbackFontAssets` para los glifos fuera del set de marca (142 glifos).

No escribe nada. La fuente de marca y su Font Asset no se tocan.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[2]
EXCLUDED_PREFIX = "Assets/Matthew Guz/"
TMP_SCRIPT_GUID = "f4688fdb7df04437aeb418b961361dc5"
BRAND_FONT_GUID = "e8d387e46e6028b44be7d3f70cf99724"
BRAND_FONT_REF = "{fileID: 11400000, guid: %s, type: 2}" % BRAND_FONT_GUID
BRAND_FONT_ASSET = "Assets/Fonts/MatchBallance/MatchBallance Display SDF.asset"
FALLBACK_FONT_GUID = "8f586378b4e144a9851e7b34d9b748ee"
FALLBACK_FONT_REF = "{fileID: 11400000, guid: %s, type: 2}" % FALLBACK_FONT_GUID
TMP_SETTINGS = "Assets/TextMesh Pro/Resources/TMP Settings.asset"

DOC_RE = re.compile(r"(?m)^--- !u!(\d+) &(-?\d+)\r?$")
SCRIPT_RE = re.compile(r"(?m)^\s{2}m_Script:\s*(.+?)\s*$")
FONT_RE = re.compile(r"(?m)^\s{2}m_fontAsset:\s*(.+?)\s*$")
FALLBACK_RE = re.compile(r"(?ms)^  m_fallbackFontAssets:(.*?)(?=^  [A-Za-z_])")


def check_file(path: Path, root: Path, findings: list[str]) -> tuple[int, int]:
    text = path.read_text(encoding="utf-8", errors="replace")
    marks = list(DOC_RE.finditer(text))
    total = brand = 0
    rel = path.relative_to(root).as_posix()
    for index, mark in enumerate(marks):
        if mark.group(1) != "114":
            continue
        end = marks[index + 1].start() if index + 1 < len(marks) else len(text)
        body = text[mark.start():end]
        script = SCRIPT_RE.search(body)
        if not script or TMP_SCRIPT_GUID not in script.group(1):
            continue
        total += 1
        font = FONT_RE.search(body)
        actual = font.group(1).strip() if font else "missing"
        if actual == BRAND_FONT_REF:
            brand += 1
        else:
            findings.append("TYPO-FONT %s &%s: m_fontAsset expected %s, actual %s"
                            % (rel, mark.group(2), BRAND_FONT_REF, actual))
    return total, brand


def check_settings(root: Path, findings: list[str]) -> bool:
    path = root / TMP_SETTINGS
    if not path.is_file():
        findings.append("TYPO-FALLBACK: expected %s, actual missing" % TMP_SETTINGS)
        return False
    text = path.read_text(encoding="utf-8", errors="replace")
    block = FALLBACK_RE.search(text)
    entries = re.findall(r"-\s*(\{[^}]*\})", block.group(1)) if block else []
    if not any(entry.strip() == FALLBACK_FONT_REF for entry in entries):
        findings.append("TYPO-FALLBACK %s: m_fallbackFontAssets expected %s, actual %s"
                        % (TMP_SETTINGS, FALLBACK_FONT_REF,
                           ", ".join(e.strip() for e in entries) or "empty"))
        return False
    return True


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Gate del rollout tipografico (TMP de marca).")
    parser.add_argument("--json", action="store_true", help="salida JSON")
    parser.add_argument("--root", default=str(REPO_ROOT), help=argparse.SUPPRESS)
    args = parser.parse_args(argv)
    root = Path(args.root).resolve()
    assets = root / "Assets"
    if not assets.is_dir():
        print("ERROR: no existe %s" % assets, file=sys.stderr)
        return 2
    brand_asset = root / BRAND_FONT_ASSET
    if not brand_asset.is_file():
        print("ERROR: falta %s" % BRAND_FONT_ASSET, file=sys.stderr)
        return 2
    findings: list[str] = []
    files = sorted(p for p in list(assets.rglob("*.unity")) + list(assets.rglob("*.prefab"))
                   if not p.relative_to(root).as_posix().startswith(EXCLUDED_PREFIX))
    total = brand = 0
    for path in files:
        try:
            count, good = check_file(path, root, findings)
        except OSError as error:
            print("ERROR: %s: %s" % (path, error), file=sys.stderr)
            return 2
        total += count
        brand += good
    fallback_ok = check_settings(root, findings)
    passed = not findings
    if args.json:
        print(json.dumps({
            "status": "PASS" if passed else "FAIL",
            "files": len(files),
            "tmp_components": total,
            "brand": brand,
            "non_brand": total - brand,
            "settings_fallback": fallback_ok,
            "findings": findings,
        }, ensure_ascii=False, indent=2))
    else:
        print("TYPOGRAPHY  scanned %d files | %d game TMP components | brand %d | non-brand %d"
              % (len(files), total, brand, total - brand))
        print("SETTINGS    m_fallbackFontAssets %s LiberationSans SDF (%s)"
              % ("includes" if fallback_ok else "MISSING", FALLBACK_FONT_GUID))
        for finding in findings:
            print(finding)
        print("RESULTADO   %s  (%d hallazgos)" % ("PASS" if passed else "FAIL", len(findings)))
    return 0 if passed else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
