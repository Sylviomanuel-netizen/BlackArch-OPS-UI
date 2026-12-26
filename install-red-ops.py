"""Offline BlackArch OPS display theme for eDEX-UI 2.2.8 on Linux.
Run python3 -I BlackArch-OPS.zip [check | apply | restore] as the desktop user.
"""
import argparse
import datetime
import hashlib
import json
import os
from pathlib import Path
import stat
import sys
import tempfile
from zipfile import ZipFile, BadZipFile

HOME = Path.home()
PROFILE = HOME / ".config" / "eDEX-UI"
SETTINGS = PROFILE / "settings.json"
VAULT = HOME / "Backups" / "BlackArch-OPS" / "BlackArch-UI"
NAME = "blackarch-ops"
THEME = "themes/" + NAME + ".json"
FONT = "fonts/blackarch_ops_terminess_bold.woff2"
DIGESTS = {
    THEME: "17919b9790385cd3193e6437bd077a3a048b39f26f81fa2201e97d9cc90e3683",
    FONT: "30253c8b552b522067fe670fa430cb9664f27726c62ac6374fe50dc16b3a4c65",
}


def require(ok, message):
    if not ok:
        raise ValueError(message)


def sha(data):
    return hashlib.sha256(data).hexdigest()


def existing(path):
    require(not path.is_symlink(), f"Symlink at {path}. No replacement allowed.")
    return path.exists()


def read_file(path):
    require(existing(path) and path.is_file(), f"Missing file: {path}")
    return path.read_bytes()


def load_object(raw):
    data = json.loads(raw.decode("utf-8-sig"))
    require(isinstance(data, dict), "Expected a JSON object.")
    return data


def current_name(settings):
    name = settings.get("theme")
    require(isinstance(name, str) and name and name not in (".", "..")
            and not any(c in name for c in "/\\") and name.isprintable(),
            "Expected a simple theme name in settings.json.")
    return name


def change_theme(raw, name):
    # Replace only the top-level theme string. Retain unknown keys, whitespace,
    # numbers, nested objects, Unicode, BOM and line endings byte for byte.
    text = raw.decode("utf-8-sig")
    decoder = json.JSONDecoder()
    def skip(i):
        while i < len(text) and text[i] in " \t\n\r":
            i += 1
        return i
    old = load_object(raw)
    current_name(old)
    i = skip(skip(0)+1)
    matches = []
    while text[i] != "}":
        key, i = decoder.raw_decode(text, i)
        start = skip(skip(i)+1)
        val, end = decoder.raw_decode(text, start)
        if key == "theme":
            matches.append((start, end))
        i = skip(end)
        if text[i] == ",":
            i = skip(i+1)
    require(len(matches) == 1, "Duplicate or missing theme setting.")
    a, b = matches[0]
    updated = text[:a] + json.dumps(name, ensure_ascii=False) + text[b:]
    result = updated.encode("utf-8-sig" if raw.startswith(b"\xef\xbb\xbf") else "utf-8")
    require(load_object(result) == dict(old, theme=name), "Settings validation failed.")
    return result


def save(path, data, previous=None):
    # Write in the destination directory. Never replace a different theme or font.
    with tempfile.NamedTemporaryFile(dir=path.parent, prefix=".ops-", delete=False) as tmp:
        pending = Path(tmp.name)
    try:
        with pending.open("wb") as f:
            f.write(data)
            f.flush()
            os.fsync(f.fileno())
        require(read_file(pending) == data, "Write verification failed.")
        if previous is None:
            os.link(pending, path)
        else:
            require(path == SETTINGS and read_file(path) == previous,
                    "Settings changed during this operation. Close the app and retry.")
            os.chmod(pending, stat.S_IMODE(path.stat().st_mode) & 0o777)
            os.replace(pending, path)
        require(read_file(path) == data, f"Failed to verify {path}")
        fd = os.open(path.parent, os.O_DIRECTORY | os.O_RDONLY)
        try:
            os.fsync(fd)
        finally:
            os.close(fd)
    finally:
        pending.unlink(missing_ok=True)


def assets():
    source = Path(sys.argv[0]).resolve()
    if source.is_dir() or source.suffix == ".py":
        folder = source if source.is_dir() else source.parent
        files = {k: read_file(folder / k) for k in DIGESTS}
    else:
        with ZipFile(source) as archive:
            files = {k: archive.read(k) for k in DIGESTS}
    for key, expected in DIGESTS.items():
        require(sha(files[key]) == expected, "Asset checksum mismatch: " + key)
    theme = load_object(files[THEME])
    expected = theme["terminal"]["fontFamily"].lower().replace(" ", "_") + ".woff2"
    require(files[FONT][:4] == b"wOF2" and Path(FONT).name == expected,
            "Unexpected font format or name.")
    return files


def backup(raw, prior):
    VAULT.mkdir(mode=0o700, parents=True, exist_ok=True)
    stamp = datetime.datetime.now(datetime.timezone.utc).strftime("%Y%m%dT%H%M%S.%fZ-")
    folder = Path(tempfile.mkdtemp(prefix=stamp, dir=VAULT))
    save(folder/"settings.json", raw)
    save(folder/"previous-theme.json", prior)
    manifest = (sha(raw)+"  settings.json\n"+sha(prior)+"  previous-theme.json\n").encode()
    save(folder/"SHA256SUMS", manifest)
    verify(folder)
    print("Verified backup:", folder)


def verify(folder):
    raw = read_file(folder/"settings.json")
    prior = read_file(folder/"previous-theme.json")
    manifest = (sha(raw)+"  settings.json\n"+sha(prior)+"  previous-theme.json\n").encode()
    require(read_file(folder/"SHA256SUMS") == manifest, "Backup checksum mismatch.")
    return current_name(load_object(raw)), prior


def restore(raw, name):
    require(name == NAME, "The selected theme is already different. No restore needed.")
    choices = sorted(p for p in VAULT.glob("????????T??????.??????Z-*")
                     if not p.is_symlink() and (p/"SHA256SUMS").is_file())
    require(choices, f"No completed backup under {VAULT}")
    name, prior = verify(choices[-1])
    require(name != NAME, "The backup does not specify a previous theme.")
    load_object(prior)
    target = PROFILE / "themes" / (name + ".json")
    updated = change_theme(raw, name)
    if not existing(target):
        save(target, prior)
    else:
        live = read_file(target)
        load_object(live)
        if live != prior:
            print("Previous theme has been edited. Keeping its current contents.")
    save(SETTINGS, updated, raw)
    print("Restored selection:", name)
    print("Theme and font remain available. Reopen BlackArch-UI.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", nargs="?", default="check", choices=["check", "apply", "restore"])
    action = parser.parse_args().action
    os.umask(0o077)
    require(os.geteuid() != 0, "Run as the desktop user without sudo.")
    print("Profile:", PROFILE)
    for folder in (PROFILE, PROFILE/"themes"):
        require(existing(folder) and folder.is_dir(), f"Missing directory: {folder}")
    raw = read_file(SETTINGS)
    name = current_name(load_object(raw))
    print("Current theme:", name)
    require(SETTINGS.stat().st_uid == os.geteuid() and SETTINGS.stat().st_nlink == 1,
            "Expected settings.json to belong to this user and have one link.")
    require(SETTINGS.stat().st_mode & stat.S_IWUSR, "Settings are read-only.")
    if action == "restore":
        restore(raw, name)
        return
    folder = PROFILE/"fonts"
    require(existing(folder) and folder.is_dir(), f"Missing directory: {folder}")
    oldpath = PROFILE/"themes"/(name+".json")
    prior = read_file(oldpath)
    base = load_object(prior)
    require(all(isinstance(base.get(k), dict) for k in ("terminal", "colors", "cssvars", "globe")),
            "The current theme does not match the eDEX-UI 2.2.8 theme structure.")
    if name != NAME and base.get("injectCSS"):
        print("Your current theme has custom CSS. The new theme uses its own CSS.")
    files = assets()
    for key, data in files.items():
        path = PROFILE/key
        if existing(path):
            require(read_file(path) == data, f"Different file already exists: {path}")
        elif name == NAME:
            raise ValueError(f"Missing {path}. Use restore to return to the previous theme.")
    if name == NAME:
        print("BlackArch OPS is selected. Installed theme and font verified.")
        return
    updated = change_theme(raw, NAME)
    if action == "check":
        print("Profile and package checks passed. No files changed.")
        return
    backup(raw, prior)
    for key in (FONT, THEME):
        path = PROFILE/key
        if not existing(path):
            save(path, files[key])
        require(read_file(path) == files[key], f"Unexpected file contents: {path}")
    require(read_file(oldpath) == prior, "Previous theme changed. Retry with BlackArch-UI closed.")
    save(SETTINGS, updated, raw)
    print("Selected blackarch-ops. Open BlackArch-UI with your usual launcher.")


if __name__ == "__main__":
    try:
        main()
    except (ValueError, OSError, BadZipFile, KeyError, IndexError, TypeError) as error:
        print("STOP:", error, file=sys.stderr)
        sys.exit(1)
