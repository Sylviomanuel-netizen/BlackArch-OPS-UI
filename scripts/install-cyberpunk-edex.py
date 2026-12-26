#!/usr/bin/env python3
"""Add a new Cyberpunk 2077 BlackArch theme to an existing eDEX-UI profile.

No AppImage/ASAR modification, no settings rewrite, no launch and no network.
Clones the active theme's font configuration and layout rules; adds styling
only in a new theme JSON. Existing destination files are never overwritten.
"""
import argparse
import copy
import hashlib
import json
import os
from pathlib import Path
import re
import tempfile

NAME = "cyberpunk-2077-blackarch"
CSS = r"""
/* CYBERPUNK 2077 // BLACKARCH EDITION */
:root {
  --cp-yellow: #fcee0a;
  --cp-red: #ed263b;
  --cp-black: #080809;
  --cp-panel: #100d10;
}
body { background-color: var(--cp-black) !important; }
body.solidBackground { background-color: var(--cp-black) !important; }
h3.title p:last-child {
  color: var(--cp-yellow) !important;
  text-shadow: 0 0 8px rgba(252,238,10,.2);
}
h3.title p:first-child { color: var(--cp-red) !important; }
#main_shell_greeting { color: var(--cp-yellow) !important; }
section#main_shell {
  --aug-border-bg: var(--cp-red) !important;
  border-color: var(--cp-red) !important;
  background-color: var(--cp-black) !important;
}
section#main_shell h3.title {
  border-bottom-color: var(--cp-yellow) !important;
}
section.mod_column { border-color: var(--cp-red) !important; }
::selection { background: #fcee0a; color: #080809; }

/* The existing boot sequence and its controls remain functional.
   Rebrand the visible title via theme CSS, not renderer/ASAR edits. */
body section#boot_screen:not(.center) {
  color: var(--cp-yellow) !important;
  background-color: var(--cp-black) !important;
}
body section#boot_screen:not(.center)::before {
  content: "CYBERPUNK 2077 // BLACKARCH EDITION";
  display: block;
  color: var(--cp-red);
  font-family: monospace;
  font-weight: bold;
  letter-spacing: .12em;
  margin-bottom: .65em;
}
body section#boot_screen.center {
  background-color: #080809 !important;
  background-image:
    repeating-linear-gradient(0deg, transparent 0px, transparent 3px, rgba(252,238,10,.025) 4px),
    linear-gradient(115deg, #080809 0%, #080809 56%, #28090e 100%) !important;
}
body section#boot_screen.center h1,
body section#boot_screen.center h1.glitch {
  box-sizing: border-box !important;
  font-size: 0 !important;
  line-height: 1 !important;
  color: transparent !important;
  text-align: center !important;
  text-shadow: none !important;
  padding: 2.2vh 3vw !important;
  max-width: 94vw !important;
  border: 0 !important;
  overflow: visible !important;
  background: none !important;
}
body section#boot_screen.center h1::before,
body section#boot_screen.center h1.glitch::before {
  content: "CYBERPUNK 2077" !important;
  display: block !important;
  position: relative !important;
  inset: auto !important;
  width: auto !important;
  height: auto !important;
  max-width: 90vw !important;
  overflow: visible !important;
  clip: auto !important;
  clip-path: none !important;
  opacity: 1 !important;
  transform: skewX(-8deg) !important;
  animation: none !important;
  background: none !important;
  font-family: var(--font_main), sans-serif !important;
  font-size: clamp(36px, 7.5vw, 138px) !important;
  font-weight: 900 !important;
  line-height: 1.1 !important;
  letter-spacing: -.025em !important;
  white-space: nowrap !important;
  color: var(--cp-yellow) !important;
  text-shadow: 3px 3px 0 #ed263b, 0 0 28px rgba(252,238,10,.18) !important;
}
body section#boot_screen.center h1::after,
body section#boot_screen.center h1.glitch::after {
  content: "BLACKARCH EDITION" !important;
  display: block !important;
  position: relative !important;
  inset: auto !important;
  width: auto !important;
  height: auto !important;
  max-width: 90vw !important;
  overflow: visible !important;
  clip: auto !important;
  clip-path: none !important;
  opacity: 1 !important;
  transform: none !important;
  animation: none !important;
  background: none !important;
  font-family: var(--font_main), sans-serif !important;
  font-size: clamp(16px, 2vw, 36px) !important;
  font-weight: bold !important;
  letter-spacing: .24em !important;
  line-height: 1.5 !important;
  color: var(--cp-red) !important;
  margin-top: 1.5vh !important;
  text-shadow: 0 0 12px rgba(237,38,59,.4) !important;
}
/* End Cyberpunk Edition */
"""

def sha(data):
    return hashlib.sha256(data).hexdigest()

def load(path):
    raw = path.read_bytes()
    obj = json.loads(raw)
    if not isinstance(obj, dict):
        raise ValueError(f"Expected a JSON object: {path}")
    return raw, obj

def safe_theme(value):
    if not isinstance(value, str) or not re.fullmatch(r"[A-Za-z0-9_.-]+", value) or value in (".", ".."):
        raise ValueError("Unsafe or missing theme name; specify --base explicitly.")
    return value

def make_theme(base):
    t = copy.deepcopy(base)
    for key in ("colors", "cssvars", "terminal", "globe"):
        if not isinstance(t.get(key), dict):
            raise ValueError(f"Base theme missing required object: {key}")
    for key in ("font_main", "font_main_light"):
        if not isinstance(t["cssvars"].get(key), str) or not t["cssvars"][key]:
            raise ValueError(f"Missing base font: {key}")
    if not isinstance(t["terminal"].get("fontFamily"), str) or not t["terminal"]["fontFamily"]:
        raise ValueError("Missing base terminal fontFamily")
    t["colors"].update(r=237, g=38, b=59, black="#050506",
                       light_black="#0c0c0e", grey="#2b151a",
                       red="#ff263c", yellow="#fcee0a")
    t["terminal"].update(foreground="#f4e85c", background="#080809",
        cursor="#fcee0a", cursorAccent="#080809", selection="rgba(252,238,10,0.25)",
        allowTransparency=False,
        black="#080809", red="#ed263b", green="#6bd6a0", yellow="#fcee0a",
        blue="#828dba", magenta="#d06a99", cyan="#88cfdd", white="#e9e8e5",
        brightBlack="#62565b", brightRed="#ff535f", brightGreen="#9bedb6",
        brightYellow="#fff777", brightBlue="#a2aff0", brightMagenta="#f49bc2",
        brightCyan="#b5eeef", brightWhite="#ffffff")
    t["globe"].update(base="#6d1721", marker="#fcee0a", pin="#fcee0a", satellite="#ed263b")
    old_css = t.get("injectCSS", "")
    if not isinstance(old_css, str):
        raise ValueError("Base theme injectCSS is not text")
    t["injectCSS"] = old_css + "\n" + CSS
    return t

def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--profile", type=Path, default=Path.home()/".config"/"eDEX-UI")
    ap.add_argument("--base", help="Theme filename stem. Default: active theme in settings.json")
    ap.add_argument("--dry-run", action="store_true", help="Validate and preview without writing")
    args = ap.parse_args()
    profile = args.profile.expanduser()
    settings_path = profile/"settings.json"
    themes = profile/"themes"
    if not themes.is_dir():
        raise ValueError(f"Theme directory not found: {themes}")
    settings_raw, settings = load(settings_path)
    active = settings.get("theme")
    base_name = safe_theme(args.base or active)
    if base_name == NAME:
        raise ValueError("Cyberpunk theme is already selected; no existing file will be overwritten.")
    base_path = themes/(base_name+".json")
    target = themes/(NAME+".json")
    if os.path.lexists(target):
        raise FileExistsError(f"Destination already exists; refusing to overwrite: {target}")
    base_raw, base = load(base_path)
    result = make_theme(base)
    output = (json.dumps(result, ensure_ascii=False, indent=2)+"\n").encode()
    # Validate serialization before creating any file.
    assert json.loads(output) == result
    print("BLACKARCH OPS // CYBERPUNK 2077")
    print(f"Current theme: {active}")
    print(f"Base theme:    {base_path}")
    print(f"New theme:     {target}")
    print(f"SHA256 (settings): {sha(settings_raw)}")
    print(f"SHA256 (base):     {sha(base_raw)}")
    if args.dry_run:
        print("[DRY-RUN] Valid JSON generated; no files written.")
        return
    # Atomic exclusive installation in the same directory; link never overwrites.
    fd, temporary = tempfile.mkstemp(prefix=".cyberpunk-theme-", dir=themes)
    try:
        with os.fdopen(fd, "wb") as f:
            f.write(output)
            f.flush()
            os.fsync(f.fileno())
        os.link(temporary, target)
    finally:
        os.unlink(temporary)
    if target.read_bytes() != output:
        raise RuntimeError("New theme verification failed.")
    if settings_path.read_bytes() != settings_raw or base_path.read_bytes() != base_raw:
        raise RuntimeError("Existing settings/base changed during operation (possibly by another process). Check before continuing.")
    print("[PASS] New theme installed and verified.")
    print("[PASS] Original settings and base theme unchanged, byte for byte.")
    print("[PASS] No AppImage, ASAR, desktop, or network modification.")
    print(f"New theme SHA256: {sha(output)}")
    if settings.get("nointro") is True:
        print("[NOTE] Existing nointro=true: intro remains off until manually enabled.")
    print("Select cyberpunk-2077-blackarch in eDEX settings only when you want it.")
    print("Original startup theme remains the default until you choose otherwise.")

if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError, RuntimeError) as exc:
        raise SystemExit(f"[STOP] {exc}")
