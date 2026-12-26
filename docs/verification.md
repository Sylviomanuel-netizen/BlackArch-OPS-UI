# Provenance and verification

| Asset | Evidence |
|---|---|
| Original Red OPS JSON | Recovered unchanged from the December 20, 2026 theme package. SHA-256: `17919b9790385cd3193e6437bd077a3a048b39f26f81fa2201e97d9cc90e3683` |
| Terminess font | Recovered unchanged from that package. SHA-256: `30253c8b552b522067fe670fa430cb9664f27726c62ac6374fe50dc16b3a4c65` |
| Cyberpunk JSON | Derived from the recovered Red OPS JSON using the Cyberpunk theme generator, retaining the base font and CSS. SHA-256: `6ddeca285fcd354baffb110c24d6ee53a384379469fc6260d8047e3c9f3c3d4c` |
| Bonus BlackArch Edition JSON | Derived from the recovered Red OPS JSON, only appending startup CSS; all other fields identical. SHA-256: `ddef7669059ed5ea1fc39669e7641fa3c72e81dbb68e86e3d013d84c6ffc00bf` |
| Banner | Original generated promotional artwork, not a runtime screenshot |
| Additive installer | Synthetic profile tests for read-only preflight, preservation, repeated installation, conflicts, symlink rejection and theme structure |

Verify from the repository root: `sha256sum -c SHA256SUMS` and `python3 -m unittest discover -s tests -v`.

## Native runtime verification checklist

- Red OPS main terminal, font, tabs, file browser, keyboard, telemetry and window sizing.
- Cyberpunk theme main terminal, font, red/yellow contrasts, tabs and keyboard.
- Startup branding displays CYBERPUNK 2077 / BLACKARCH EDITION when intro is enabled.
- Bonus BlackArch Edition startup displays BLACKARCH OPS UI / BLACKARCH EDITION; normal dashboard remains Red OPS.
- Switch back to Red OPS and confirm its original layout and startup behavior.
- Record only reviewed captures appropriate for public publication.

Red OPS historical screenshots exist, but captures of the full public-ready dashboard and Cyberpunk/BlackArch Edition intros are pending. This repo does not claim native runtime verification for the derived Cyberpunk and bonus edition files.
