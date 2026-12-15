---
name: fix-pre039-lights
description: Migrate legacy BeamNG vehicle headlights, taillights, and glowMaps to v0.39+/v0.40 physically-based lighting (SDR emissives + emissiveIntensityNits + slots2 bulb emitters).
---

# Skill: Fix pre-0.39 vehicle lights

Paths: `python scripts/...` commands, `_ref/` and note paths such as `07 - Golden Starters/...` are relative to the BeamGraph checkout. From a mod repo, run them as `python "<BeamGraph>/scripts/..."` and read the notes from that folder; ask the user for its path once (`BG-INSTALL-007`).

Use this workflow to repair blinding, dim, popping or broken lights on a BeamNG vehicle mod.

## Steps
1. Audit `main.materials.json`:
   - Find all light `"off"`, `"on"` and `"on_intense"` materials.
   - Replace overbright RGB `emissiveFactor` values and legacy glow tricks with an SDR `emissiveMap` (`*.data.png`), `"emissiveFactor": [1, 1, 1]` and a physical `"emissiveIntensityNits"`. Typical starting ranges are `1500` to `5000` for taillights and markers, `10000` to `25000` for headlights and brakes.
   - Make `"on"` match `"off"` exactly in `baseColorMap`, `normalMap`, `roughnessMap`, `metallicMap` and `clearCoatFactor`, so nothing pops before the fade-in.
   - Remove a dummy material only if it duplicates a vehicle-local glowMap key material, which the game generates. Keep dummy materials for anything in `vehicles/common/` (glowMaps docs).
2. Audit `glowMap` in `*.jbeam`:
   - Check the thresholds (`<= 0.0001` off, `< 0.5` on, `>= 0.5` on_intense).
   - Where a smooth incandescent fade is wanted, wire smoothed filament electrics (modder-defined through smoothers, for example `lowhighbeam_filament`, `brakelight_filament`) and add `"materialEmissiveScaling": {"on_max": 1}`. `on_max` is the electrics value for full emissive: `1` is typical, `0.49` for dual-intensity lamps.
3. Move spotlight emitters to `slots2`:
   - Replace hardcoded spotlight `props` with `slots2` bulb entries (`coreSlot: true`) that reference vanilla bulbs (check the installed names in `_ref/` if available). Pass the mandatory `$electric`, `$nodeRef`/`$nodeX`/`$nodeY`, `$posX`/`$posY`/`$posZ` and `$rotX`/`$rotY`/`$rotZ`, plus `$deformGroup` and the optional `$breakGroup`.
4. Check the mesh in Blender:
   - Remind the author to keep faces of separate light materials physically split (not welded) in the `.blend` before exporting with `blender5-collada`.
