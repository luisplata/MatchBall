#!/usr/bin/env python3
"""Builder del Screen Kit v1: contrato -> PNGs exactos + `.meta` + manifiesto + ledger UI.

    python tools/art/build_screen.py --screen splash [--dry-run] [--ack-sha <piece> ...]

Flujo (nada se escribe hasta que TODO valida):
  1. Carga/valida `Docs/art/screens/<screen>.md` (ContractError -> exit 2).
  2. Exige por pieza `approval.state == "approved"`, archivo aprobado existente y
     sha256(approved) == approved_sha256. Si falta algo -> exit 3, 0 escrituras.
  3. Corre la receta (solo post-procesamiento Pillow) y verifica alpha, px exacto y
     max_tex <= 2048. Error -> exit 1, 0 escrituras.
  4. Detecta DRIFT: si un output existente no coincide con el manifiesto o el rebuild
     cambiaria su sha, exige `--ack-sha <piece>`. GUID de `.meta` distinto -> exit 1.
     Cualquier problema -> exit 1, 0 escrituras.
  5. Escribe solo lo que cambio (PNG, meta ausente, manifiesto, fila de ledger).
     Segunda corrida: 0 writes y mismos shas. `--dry-run` imprime la tabla y sale 0.

`--root` existe solo como hook de los selftests en `Temp/`; el default es la raiz del repo.
"""

from __future__ import annotations

import argparse
import hashlib
import sys
from pathlib import Path, PurePosixPath

_THIS_DIR = Path(__file__).resolve().parent
if str(_THIS_DIR) not in sys.path:
    sys.path.insert(0, str(_THIS_DIR))

import art_ledger as ledger_mod  # noqa: E402
import screen_contract as sc  # noqa: E402
import ui_screen_kit as kit  # noqa: E402


def _render_piece(piece: dict, root: Path) -> tuple[bytes, str]:
    """Aplica la receta aprobada y devuelve (png_bytes, sha256) tras validar alpha/px."""
    approved_path = root / piece["provenance"]["approved_piece"]
    img = kit.open_rgba(approved_path)
    recipe = piece["build"]
    op = recipe["op"]
    to = tuple(recipe.get("to", piece["px"]))
    if op == "fit":
        img = kit.op_fit(img, to, fit=recipe.get("fit", "cover"),
                         resample=recipe.get("resample", "lanczos"))
    elif op == "trim_alpha":
        img = kit.op_trim_alpha(img)
    elif op == "composite":
        img = kit.op_composite(to, recipe["layers"], root=root)
    else:
        raise kit.KitError("unsupported build op %r" % (op,))
    kit.assert_alpha(img, piece["alpha"])
    if tuple(img.size) != tuple(piece["px"]):
        raise kit.KitError("SIZE: result is %dx%d, contract px is %dx%d"
                            % (img.size[0], img.size[1], piece["px"][0], piece["px"][1]))
    limit = min(int(piece["sprite"]["max_tex"]), kit.MAX_TEX)
    if max(img.size) > limit:
        raise kit.KitError("MAXTEX: %d exceeds %d" % (max(img.size), limit))
    data = kit.png_bytes(img)
    return data, hashlib.sha256(data).hexdigest()


def build_screen(screen: str, root: Path = sc.REPO_ROOT, dry_run: bool = False,
                 ack_sha: list[str] | None = None) -> int:
    root = Path(root)
    ack = set(ack_sha or [])
    try:
        contract = sc.load_contract(screen, root=root)
    except sc.ContractError as error:
        print("CONTRACT %s" % error)
        return 2

    pieces = contract["pieces"]

    # 1. Procedencia/aprobacion: cualquier falta -> exit 3, cero escrituras.
    provenance_problems: list[str] = []
    for piece in pieces:
        pid = piece["id"]
        prov = piece["provenance"]
        approval = prov.get("approval") or {}
        state = approval.get("state")
        if state != "approved":
            provenance_problems.append("UNAPPROVED %s: approval.state=%r" % (pid, state))
            continue
        approved_rel = prov.get("approved_piece")
        if not approved_rel:
            provenance_problems.append("PROVENANCE %s: missing approved_piece" % pid)
            continue
        approved_path = root / approved_rel
        if not approved_path.is_file():
            provenance_problems.append("APPROVED-MISSING %s: %s not found" % (pid, approved_rel))
            continue
        actual = ledger_mod.sha256_of(approved_path)
        expected = (prov.get("approved_sha256") or "").strip().lower()
        if actual != expected:
            provenance_problems.append("APPROVED-SHA %s: file %s != contract %s"
                                       % (pid, actual, expected))
    if provenance_problems:
        for line in provenance_problems:
            print(line)
        print("REFUSED: %d provenance problem(s); 0 writes" % len(provenance_problems))
        return 3

    # 2. Render en memoria: error de receta/alpha/px -> exit 1, cero escrituras.
    computed: list[dict] = []
    for piece in pieces:
        pid = piece["id"]
        try:
            data, sha = _render_piece(piece, root)
        except Exception as error:  # KitError, ValueError, OSError
            print("BUILD-ERROR %s: %s" % (pid, error))
            print("REFUSED: build failed; 0 writes")
            return 1
        computed.append({
            "piece": piece,
            "id": pid,
            "guid": sc.piece_guid(screen, pid),
            "sha": sha,
            "data": data,
        })

    # 3. Drift / GUID de meta: se decide antes de escribir nada.
    try:
        manifest = kit.read_manifest(screen, root)
    except kit.KitError as error:
        print("MANIFEST %s" % error)
        return 1
    problems: list[str] = []
    prepared: list[dict] = []
    for item in computed:
        piece = item["piece"]
        pid = item["id"]
        output_path = root / piece["output"]
        png_write = True
        if output_path.is_file():
            existing_sha = ledger_mod.sha256_of(output_path)
            record = manifest["pieces"].get(pid)
            manifest_sha = record.get("sha256") if isinstance(record, dict) else None
            drift = False
            if manifest_sha and existing_sha != manifest_sha:
                drift = True
            if existing_sha != item["sha"]:
                drift = True
            if drift and pid not in ack:
                problems.append("DRIFT %s: existing %s, build %s, manifest %s; "
                                "pass --ack-sha %s"
                                % (pid, existing_sha, item["sha"], manifest_sha, pid))
            png_write = existing_sha != item["sha"]
        meta_path = Path(str(output_path) + ".meta")
        meta_write = not meta_path.is_file()
        if meta_path.is_file():
            try:
                existing_guid = kit.meta_guid(meta_path)
            except kit.MetaError as error:
                existing_guid = None
                problems.append("META-GUID %s: %s" % (pid, error))
            if existing_guid is not None and existing_guid != sc.guid_hex(item["guid"]):
                problems.append("META-GUID %s: existing %s != expected %s"
                                % (pid, existing_guid, sc.guid_hex(item["guid"])))
        prepared.append({
            **item,
            "output_path": output_path,
            "meta_path": meta_path,
            "png_write": png_write,
            "meta_write": meta_write,
        })
    if problems:
        for line in problems:
            print(line)
        print("REFUSED: %d problem(s); 0 writes" % len(problems))
        return 1

    # 4. Manifiesto y ledger proyectados.
    manifest_pieces: dict[str, dict] = {}
    ledger_rows: list[dict] = []
    for item in prepared:
        piece = item["piece"]
        prov = piece["provenance"]
        approved_path = root / prov["approved_piece"]
        manifest_pieces[piece["id"]] = {
            "output": piece["output"],
            "px": list(piece["px"]),
            "guid": item["guid"],
            "sha256": item["sha"],
            "source": prov["source"],
            "source_sha256": ledger_mod.sha256_of(approved_path),
        }
        ledger_rows.append({
            "pieza": PurePosixPath(piece["output"]).name,
            "sha256": item["sha"],
            "autor": prov["source"],
            "fecha": prov["approval"]["date"],
        })
    new_manifest = {"screen": screen, "pieces": manifest_pieces}
    manifest_file = kit.manifest_path(screen, root)
    manifest_write = not (manifest_file.is_file()
                          and manifest_file.read_bytes() == kit.manifest_bytes(new_manifest))

    if dry_run:
        print("dry-run %s: 0 writes" % screen)
        print("piece px guid sha writes")
    else:
        print("build %s" % screen)
        print("piece px guid sha writes")
    for item in prepared:
        writes = []
        if item["png_write"]:
            writes.append("png")
        if item["meta_write"]:
            writes.append("meta")
        print("%s %dx%d %s %s %s"
              % (item["id"], item["piece"]["px"][0], item["piece"]["px"][1],
                 item["guid"], item["sha"], ",".join(writes) if writes else "none"))
    if dry_run:
        ledger_write = kit.upsert_deliveries(ledger_rows, kit.deliveries_path(root), write=False)
        print("dry-run: manifest %s, ledger %s; 0 writes"
              % ("write" if manifest_write else "unchanged",
                 "write" if ledger_write else "unchanged"))
        return 0

    # 5. Escrituras (solo lo que cambio).
    write_count = 0
    for item in prepared:
        if item["png_write"]:
            item["output_path"].parent.mkdir(parents=True, exist_ok=True)
            item["output_path"].write_bytes(item["data"])
            write_count += 1
        if item["meta_write"]:
            meta_text = kit.meta_text(item["guid"], item["piece"])
            if kit.write_meta(item["meta_path"], meta_text, guid=item["guid"]):
                write_count += 1
    if kit.write_manifest(screen, new_manifest, root):
        write_count += 1
    if kit.upsert_deliveries(ledger_rows, kit.deliveries_path(root)):
        write_count += 1
    print("build %s: %d writes" % (screen, write_count))
    return 0


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Screen Kit v1 builder")
    parser.add_argument("--screen", required=True, help="screen id (contract Docs/art/screens/<screen>.md)")
    parser.add_argument("--dry-run", action="store_true", help="print table, write nothing")
    parser.add_argument("--ack-sha", nargs="+", default=[], help="acknowledge rebuilt sha drift per piece id")
    parser.add_argument("--root", default=str(sc.REPO_ROOT), help=argparse.SUPPRESS)
    args = parser.parse_args(argv)
    return build_screen(args.screen, root=Path(args.root), dry_run=args.dry_run, ack_sha=args.ack_sha)


if __name__ == "__main__":
    sys.exit(main())
