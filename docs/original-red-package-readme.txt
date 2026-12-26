BLACKARCH OPS  //  COMMAND INTERFACE
Display theme for eDEX-UI 2.2.8 on Linux

Use Python 3.9 or later. The ZIP contains readable Python source, JSON,
a WOFF2 font and license notices. You can inspect it with an archive manager.
No extraction, network access, package installation or sudo is needed.

1. Check the saved profile
   Save the ZIP in ~/Downloads. Use an ordinary terminal outside BlackArch-UI.

   python3 -I "$HOME/Downloads/BlackArch-OPS.zip" check

   This only reads ~/.config/eDEX-UI and the package. It reports the saved
   theme. A temporary selection in a running session may differ.
   If a check fails, review the STOP message before proceeding.
   Keep settings.json private. It can contain environment values.

2. Apply
   Save your shell work and close BlackArch-UI completely first.

   python3 -I "$HOME/Downloads/BlackArch-OPS.zip" apply

   This repeats the checks and creates a private UTC-stamped backup under
   ~/Backups/BlackArch-OPS/BlackArch-UI/. It copies settings.json and the
   previously selected theme, verifies both and records SHA-256 checksums.
   This is a profile backup. It does not copy or modify the AppImage, unpacked
   program, launcher, icon, startup code, desktop or network configuration.

   The theme and font are installed under ~/.config/eDEX-UI/ at
     themes/blackarch-ops.json
     fonts/blackarch_ops_terminess_bold.woff2

   A conflicting file stops installation. Existing matching files are reused.
   Only the top-level theme value is changed in settings.json. The change
   happens after the new files have been verified. An interrupted install
   can leave inactive assets. Re-running apply checks these before reuse.

3. Verify
   Start BlackArch-UI normally. Look for the BLACKARCH OPS header, matte
   background, crimson tabs and cursor, gray terminal text and red folders.
   Check a command you normally use, switch tabs and test the keyboard.
   The shell still controls its prompt and explicit text colors. This theme
   keeps the configured terminal size and uses a real bold face for both
   normal and bold terminal output. The two weights look the same.
   Startup branding files stay intact. The new global palette can also
   color the splash, and a prior theme's custom CSS does not carry over.

4. Restore the previous selection
   Close BlackArch-UI. Run this in your ordinary terminal even if the
   application fails to open.

   python3 -I "$HOME/Downloads/BlackArch-OPS.zip" restore

   The helper verifies the latest complete backup and changes only the
   saved theme selection. It leaves later unrelated settings in place.
   It restores a missing prior theme from backup and keeps an edited one.
   BlackArch OPS remains installed as an inactive choice. Open the app again.

   To verify a backup yourself, open a terminal in the printed backup folder
   and run "sha256sum --check SHA256SUMS".

Scope and font credits
   The package targets the original 2.2.8 user theme format. Custom builds
   can change element names, paths and loading behavior. No app code or
   system-wide themes are included.

   The included WOFF2 was converted from Terminess Nerd Font Mono Bold
   with its full character map. Source from Nerd Fonts v3.4.0
   https://github.com/ryanoasis/nerd-fonts/blob/v3.4.0/patched-fonts/Terminus/TerminessNerdFontMono-Bold.ttf
   Copyright (C) 2020 Dimitar Toshkov Zhekov
   Copyright (C) 2023 Tilman Blumenbach
   See licenses/Terminess-OFL.txt and licenses/Nerd-Fonts.txt for the
   SIL Open Font License, notices and credits. Keep these with the font.

   eDEX-UI theme reference
   https://github.com/GitSquared/edex-ui/wiki/Themes
