---
name: create-skia-license-plate
description: Create a modern BeamNG.drive v0.40 Skia (version 3) license plate mod with background PNG, flexbox .sktemplate.json, and licenseplate_design_2_1 JBeam part.
---

# Skill: Create a Skia `version: 3` license plate mod

Paths: `python scripts/...` commands, `_ref/` and note paths such as `07 - Golden Starters/...` are relative to the BeamGraph checkout. From a mod repo, run them as `python "<BeamGraph>/scripts/..."` and read the notes from that folder; ask the user for its path once (`BG-INSTALL-007`).

## Steps
1. Create the VFS folder:
   - `/vehicles/common/licenseplates/<plate_name>/` (lowercase, no spaces or special characters).
2. Make the background PNG, with no plate text baked in:
   - `30-15` (US): `512 × 256` px (`<plate_name>_bg_d.png`).
   - `52-11` (EU): `1024 × 196` px.
   - Optional normal map (`_n.png`): keep the relief subtle for `v0.40.5+` lighting.
3. Write `<plate_name>.sktemplate.json`:
   - Set `"version": 3`, `"type": "licenseplate"`, `"vars"` (a `plate.default` pattern such as `"AAA-{d}{d}{d}{d}"` with a `charsets` entry for every `{token}` in it, for example `"d": "0123456789"`, and optional `preset` colors), and `"format"` keyed by `"30-15"` and/or `"52-11"` with flexbox `style` and `{plate}` text nodes.
   - Use relative mod VFS paths, never Windows drive paths.
4. Write the companion JBeam part:
   - Set `"slotType": "licenseplate_design_2_1"` and `"licenseplate_path": "vehicles/common/licenseplates/<plate_name>/<plate_name>.sktemplate.json"`.
5. Validate:
   - Run `python scripts/lint_mod.py <mod_path>`.
