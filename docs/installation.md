# Installation and rollback

The default installer assumes the eDEX user-data directory exists at `~/.config/eDEX-UI` with its `themes/`, `fonts/`, and `settings.json`. For another known directory, use `--profile /path/to/profile`. Do not run as root.

1. Save terminal work and close eDEX-UI.
2. Run `python3 install-themes.py` (read-only).
3. If the preflight passes, run `python3 install-themes.py --apply`.
4. Open eDEX normally. In its settings editor (Ctrl+Shift+S), select the theme and save. Restart to see its intro.
5. To return to the prior edition, select it manually; both original theme files and the saved settings were retained during installation.

The installer fails closed if an existing destination file differs, or a required directory/file is a symlink. It never overwrites conflicting files. An interrupted install may leave verified inactive assets; check and retry after resolving any conflict. A different user-authored live theme is not considered an error to be forcibly corrected.

## Startup

Cyberpunk and the optional BlackArch Edition startup variant use CSS overrides for eDEX's visible startup title, not patches to the ASAR. Intro must be enabled (`nointro` set to false, no `--nointro` argument). Custom forks with different startup elements may not display the CSS titles. This is a cosmetic preference, not a modification to system boot.

## Optional utilities

- `python3 install-red-ops.py check`: original Red OPS utility, read-only preflight.
- `python3 install-red-ops.py apply`: original behavior, backs up settings and **changes** the active theme. Use only if that is desired.
- `python3 install-red-ops.py restore`: restores the selection from a verified prior Red OPS utility backup.
- `python3 scripts/install-cyberpunk-edex.py --dry-run --base blackarch-ops`: preview generator (must not already have the Cyberpunk output installed).
- `python3 scripts/install-cyberpunk-edex.py --base blackarch-ops`: generates the Cyberpunk theme from the live Red OPS file without changing settings. It refuses an existing Cyberpunk file.

The recommended static installer is sufficient for all three prebuilt themes; the other utilities are retained for reproducibility.

## Safety

eDEX-UI upstream is an archived project using older Electron versions. Treat this theme as cosmetic; use a trusted local app copy, avoid untrusted content, and do not mistake display telemetry or a theme for a security control.
