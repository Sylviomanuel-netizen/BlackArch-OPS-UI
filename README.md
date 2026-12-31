![BlackArch OPS UI project banner](assets/blackarch-ops-ui-cyberpunk-banner.png)

<h1 align="center">BlackArch OPS UI</h1>
<p align="center"><strong>BLACKARCH OPS | Research &amp; Investigation</strong></p>
<p align="center">
  <img alt="Linux" src="https://img.shields.io/badge/Linux-101015?style=for-the-badge&amp;logo=linux&amp;logoColor=E82127">
  <img alt="BlackArch" src="https://img.shields.io/badge/BlackArch-101015?style=for-the-badge&amp;logo=archlinux&amp;logoColor=E82127">
  <img alt="eDEX-UI" src="https://img.shields.io/badge/eDEX--UI-2.2.8-101015?style=for-the-badge&amp;logo=electron&amp;logoColor=E82127">
  <img alt="Red OPS" src="https://img.shields.io/badge/Red_OPS-E0142E?style=for-the-badge">
  <img alt="Cyberpunk" src="https://img.shields.io/badge/Cyberpunk_2077-FCEE0A?style=for-the-badge&amp;logoColor=black">
</p>

[Español](README.es.md) · [GitHub profile](https://github.com/Sylviomanuel-netizen)

An independent eDEX-UI 2.2.8 theme collection for Linux. A preservation-first project bringing three coordinated visual profiles to the same command interface without replacing the application or existing themes.

> **PRESERVATION FIRST:** The recommended installer adds verified theme and font files only. It never rewrites settings.json or modifies the AppImage, app.asar, desktop or network configuration. Theme activation is a separate manual choice.

## Editions

| Edition | Theme | Design |
|---|---|---|
| **01 / RED OPS** | [blackarch-ops.json](themes/blackarch-ops.json) | Original matte-black / crimson layout, Terminess Bold, tactical terminal header and red telemetry |
| **BONUS / BLACKARCH EDITION** | [blackarch-ops-edition.json](themes/blackarch-ops-edition.json) | Original Red OPS interface with a dedicated BLACKARCH OPS UI / BLACKARCH EDITION startup title only |
| **02 / CYBERPUNK 2077** | [cyberpunk-2077-blackarch.json](themes/cyberpunk-2077-blackarch.json) | Same recovered Red OPS base with acid-yellow terminal accents, crimson panels, and a CSS-branded startup title |

The original Red OPS theme and font were recovered byte-for-byte from the December 20, 2026 theme package. The Cyberpunk file is a reproducible derivative of that recovered base, not an export of a later live workstation session.

## Screenshots

See [the screenshot gallery and capture status](screenshots/README.md). The banner is project artwork, not a native runtime screenshot.

## Configuration map

| Module | File | Purpose |
|---|---|---|
| Theme profiles | [themes/](themes/) | Complete eDEX theme JSON for all three editions |
| Typeface | [fonts/](fonts/) | Terminess Nerd Font Mono Bold in WOFF2 form, used by all three themes |
| Additive installer | [install-themes.py](install-themes.py) | Read-only preflight, checksum validation, and optional no-overwrite install |
| Original Red OPS installer | [install-red-ops.py](install-red-ops.py) | Recovered opt-in Red OPS installation and selection rollback utility |
| Cyberpunk generator | [scripts/install-cyberpunk-edex.py](scripts/install-cyberpunk-edex.py) | Generates a separate Cyberpunk theme from an existing eDEX theme |
| Validation | [tests/](tests/) | Synthetic settings, conflicts, source checksums, symlinks and layout inheritance |
| Documentation | [docs/](docs/) | Setup, verification, preservation and provenance |
| Notices | [licenses/](licenses/) · [NOTICE.md](NOTICE.md) | Font attribution and upstream project information |

## Install

Requires existing eDEX-UI 2.2.8 for Linux and Python 3.9+. Close the app after saving terminal work. No root, package installation or network access is needed by the installer.

From a checkout:

```bash
python3 install-themes.py
python3 install-themes.py --apply
```

The first command performs a read-only check. The second adds missing, checksum-verified files to the existing eDEX profile. If any installed file differs, the install stops without replacing it.

Open eDEX-UI, press **Ctrl+Shift+S**, select the desired theme, save, and restart. Choose the original theme again at any time. To see the startup title, ensure the intro is enabled and the app was not launched with `--nointro`.

[Detailed installation and troubleshooting](docs/installation.md)

## Validation

```bash
sha256sum -c SHA256SUMS
python3 -m unittest discover -s tests -v
```

These tests use a temporary synthetic profile. They do not launch eDEX or change live desktop settings. Red OPS has historical workstation use; the packaged Cyberpunk and bonus startup variants need native runtime validation and public screenshots. No claim of security hardening or compatibility with every eDEX fork is made.

See [verification and provenance](docs/verification.md).

## Upstream and credits

Built as an independent theme collection for [GitSquared/eDEX-UI](https://github.com/GitSquared/edex-ui). This project does not distribute the upstream Electron application. BlackArch and Cyberpunk naming provides visual inspiration and does not imply official affiliation with BlackArch Linux, GitSquared, or CD PROJEKT RED. The project banner is generated original promotional artwork rather than game artwork or a UI screenshot.

Font attribution and license notices are retained in [licenses/](licenses/); see [NOTICE.md](NOTICE.md).

## BLACKARCH OPS portfolio

[Main profile](https://github.com/Sylviomanuel-netizen) · [BlackArch OPS Dotfiles](https://github.com/Sylviomanuel-netizen/BlackArch-OPS-Dotfiles) · [BlackArch Android](https://github.com/Sylviomanuel-netizen/BlackArch-Android) · [BlackArch Installation Guide](https://github.com/Sylviomanuel-netizen/BlackArch-Installation-Guide)
