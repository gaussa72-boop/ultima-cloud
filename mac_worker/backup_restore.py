#!/usr/bin/env python3
"""Safe, local SQLite backup/verification/restore for ULTIMA Mac Worker.

Backups use SQLite's online backup API (consistent while the DB is open),
a SHA-256 sidecar manifest, and an isolated restore validation. Restore is
non-destructive by default; --apply is required to replace the live database.
No network access and no third-party packages.
"""
import argparse
import datetime as dt
import hashlib
import json
import os
import sqlite3
import sys
import tempfile
from pathlib import Path

BASE = Path.home() / "Library" / "Application Support" / "UltimaMacWorker"
DB = BASE / "ultima_local.db"
BACKUPS = BASE / "backups"


def utc_now():
    return dt.datetime.now(dt.timezone.utc).replace(microsecond=0).isoformat()


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def integrity(path):
    con = sqlite3.connect(str(path))
    try:
        rows = con.execute("PRAGMA integrity_check").fetchall()
        return len(rows) == 1 and rows[0][0] == "ok", [r[0] for r in rows]
    finally:
        con.close()


def backup(source=DB, target_dir=BACKUPS):
    if not source.exists():
        raise FileNotFoundError("Quelldatenbank nicht gefunden: %s" % source)
    target_dir.mkdir(parents=True, exist_ok=True)
    stamp = dt.datetime.now().strftime("%Y%m%d-%H%M%S")
    target = target_dir / ("ultima_local-%s.sqlite3" % stamp)
    src = sqlite3.connect(str(source))
    dst = sqlite3.connect(str(target))
    try:
        src.backup(dst)
        dst.commit()
    finally:
        dst.close()
        src.close()
    ok, details = integrity(target)
    if not ok:
        target.unlink(missing_ok=True)
        raise RuntimeError("Backup-Integritätsprüfung fehlgeschlagen: %s" % details)
    manifest = {
        "format": 1,
        "created_at": utc_now(),
        "source": str(source),
        "backup": target.name,
        "size_bytes": target.stat().st_size,
        "sha256": sha256(target),
        "integrity_check": "ok",
    }
    manifest_path = target.with_suffix(target.suffix + ".json")
    manifest_path.write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")
    os.chmod(target, 0o600)
    os.chmod(manifest_path, 0o600)
    return target, manifest_path


def verify(backup_path):
    backup_path = Path(backup_path).expanduser().resolve()
    manifest_path = backup_path.with_suffix(backup_path.suffix + ".json")
    if not backup_path.is_file() or not manifest_path.is_file():
        raise FileNotFoundError("Backup oder Manifest fehlt.")
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    actual_hash = sha256(backup_path)
    if actual_hash != manifest.get("sha256"):
        raise RuntimeError("SHA-256 stimmt nicht mit dem Manifest überein.")
    ok, details = integrity(backup_path)
    if not ok:
        raise RuntimeError("SQLite integrity_check fehlgeschlagen: %s" % details)
    return manifest


def restore(backup_path, apply=False, destination=DB):
    backup_path = Path(backup_path).expanduser().resolve()
    manifest = verify(backup_path)
    if not apply:
        return {"verified": True, "applied": False, "backup": str(backup_path),
                "destination": str(destination), "manifest": manifest}
    destination = Path(destination).expanduser().resolve()
    destination.parent.mkdir(parents=True, exist_ok=True)
    fd, temp_name = tempfile.mkstemp(prefix="ultima-restore-", suffix=".sqlite3",
                                     dir=str(destination.parent))
    os.close(fd)
    temp_path = Path(temp_name)
    try:
        src = sqlite3.connect(str(backup_path))
        dst = sqlite3.connect(str(temp_path))
        try:
            src.backup(dst)
            dst.commit()
        finally:
            dst.close()
            src.close()
        ok, details = integrity(temp_path)
        if not ok:
            raise RuntimeError("Restore-Zielprüfung fehlgeschlagen: %s" % details)
        os.chmod(temp_path, 0o600)
        # Keep a timestamped copy of the current DB before replacement.
        if destination.exists():
            safety_copy = destination.with_name(
                destination.name + ".pre-restore-" + dt.datetime.now().strftime("%Y%m%d-%H%M%S"))
            old = sqlite3.connect(str(destination))
            saved = sqlite3.connect(str(safety_copy))
            try:
                old.backup(saved)
                saved.commit()
            finally:
                saved.close()
                old.close()
            os.chmod(safety_copy, 0o600)
        os.replace(str(temp_path), str(destination))
        return {"verified": True, "applied": True, "destination": str(destination),
                "sha256": manifest["sha256"]}
    finally:
        if temp_path.exists():
            temp_path.unlink()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="command", required=True)
    sub.add_parser("backup")
    check = sub.add_parser("verify")
    check.add_argument("backup")
    restore_cmd = sub.add_parser("restore")
    restore_cmd.add_argument("backup")
    restore_cmd.add_argument("--apply", action="store_true",
                             help="Erst dann wird die Live-Datenbank ersetzt.")
    args = parser.parse_args()
    try:
        if args.command == "backup":
            path, manifest = backup()
            print(json.dumps({"backup": str(path), "manifest": str(manifest),
                              "sha256": sha256(path)}, indent=2))
        elif args.command == "verify":
            print(json.dumps(verify(args.backup), indent=2))
        else:
            print(json.dumps(restore(args.backup, apply=args.apply), indent=2))
    except Exception as exc:
        print("FEHLER: %s" % exc, file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
