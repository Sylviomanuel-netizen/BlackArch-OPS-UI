#!/usr/bin/env python3
"""Install the BLACKARCH OPS eDEX themes without replacing live files.

Run as your desktop user. Default mode is read-only; --apply installs only
missing, verified assets. The current settings and AppImage are never edited.
"""
import argparse
import hashlib
import json
import os
from pathlib import Path
import tempfile

ROOT = Path(__file__).resolve().parent
ASSETS = {
    "themes/blackarch-ops.json": "17919b9790385cd3193e6437bd077a3a048b39f26f81fa2201e97d9cc90e3683",
    "themes/cyberpunk-2077-blackarch.json": "6ddeca285fcd354baffb110c24d6ee53a384379469fc6260d8047e3c9f3c3d4c",
    "themes/blackarch-ops-edition.json": "ddef7669059ed5ea1fc39669e7641fa3c72e81dbb68e86e3d013d84c6ffc00bf",
    "fonts/blackarch_ops_terminess_bold.woff2": "30253c8b552b522067fe670fa430cb9664f27726c62ac6374fe50dc16b3a4c65",
}

def digest(data):
    return hashlib.sha256(data).hexdigest()

def check_directory(path):
    if path.is_symlink() or not path.is_dir():
        raise ValueError(f"Expected an existing non-symlink directory: {path}")

def read(path):
    if path.is_symlink() or not path.is_file():
        raise ValueError(f"Expected a regular non-symlink file: {path}")
    return path.read_bytes()

def add_only(target, data):
    # Same-directory staging plus exclusive hard-link creation: never replace.
    fd, name = tempfile.mkstemp(prefix=".blackarch-ops-", dir=target.parent)
    try:
        with os.fdopen(fd, "wb") as f:
            f.write(data)
            f.flush()
            os.fsync(f.fileno())
        if read(Path(name)) != data:
            raise ValueError("Staging verification failed.")
        os.link(name, target)
        if read(target) != data:
            raise ValueError(f"Could not verify installed asset: {target}")
    finally:
        os.unlink(name)

def run(profile, apply=False):
    for d in (profile, profile/"themes", profile/"fonts"):
        check_directory(d)
    before = read(profile/"settings.json")
    settings = json.loads(before)
    if not isinstance(settings, dict) or not isinstance(settings.get("theme"), str):
        raise ValueError("Invalid eDEX settings.json or missing current theme.")
    plan = []
    for rel, expected in ASSETS.items():
        data = read(ROOT/rel)
        if digest(data) != expected:
            raise ValueError(f"Source checksum mismatch: {rel}")
        target = profile/rel
        if os.path.lexists(target):
            if read(target) != data:
                raise ValueError(f"Conflict: {target}; no existing file will be replaced.")
        else:
            plan.append((target, data))
    print("BLACKARCH OPS UI // ADDITIVE INSTALLATION")
    print(f"Current saved theme: {settings['theme']}")
    print(f"Verified source files: {len(ASSETS)}; missing: {len(plan)}")
    if apply:
        for target, data in plan:
            add_only(target, data)
            print(f"[ADDED] {target}")
        for rel, expected in ASSETS.items():
            if digest(read(profile/rel)) != expected:
                raise ValueError(f"Installed checksum mismatch: {rel}")
    else:
        for target, _ in plan:
            print(f"[CHECK] Would add {target}")
    if read(profile/"settings.json") != before:
        raise ValueError("Existing settings changed during the operation; stop and investigate.")
    print("[PASS] settings.json unchanged.")
    print("[PASS] No overwrite, no application launch, no network or binary modification.")
    if not apply:
        print("Read-only check complete. Run again with --apply to add missing files.")
    else:
        print("In eDEX settings, choose blackarch-ops, blackarch-ops-edition, or cyberpunk-2077-blackarch manually.")

def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--profile", type=Path, default=Path.home()/".config"/"eDEX-UI")
    ap.add_argument("--apply", action="store_true", help="Add missing assets after validation")
    a = ap.parse_args()
    if os.geteuid() == 0:
        raise SystemExit("[STOP] Run as the desktop user, not root.")
    try:
        run(a.profile.expanduser(), a.apply)
    except (OSError, ValueError, TypeError) as e:
        raise SystemExit(f"[STOP] {e}")

if __name__ == "__main__":
    main()
