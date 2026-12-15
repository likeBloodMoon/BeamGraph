---
name: audit-mod-package
description: Perform a pre-release audit of a BeamNG.drive vehicle or level mod folder/ZIP for VFS structure, JSON/line-delimited syntax, texture VRAM traps, and JBeam scope leaks.
---

# Skill: Pre-release mod package audit

## Checklist
1. VFS root: confirm the game's root folders (`vehicles/`, `levels/`, `art/`, `ui/`, `lua/`, ...) are directly at archive root, with no wrapper directory.
2. JSON and line-delimited syntax:
   - Validate strict JSON syntax in `info.json`, `info_*.json`, `*.pc`, `main.materials.json`, `map.json` and `managedItemData.json`.
   - Validate every `items.level.json` and `*.forest4.json` **line by line** (fail if wrapped in `[...]`).
3. Textures and VRAM:
   - Flag any texture that is `< 16x16`, not a power of two, has spaces in its name, or lacks a valid Texture Cooker suffix (`*.color.png`, `*.normal.png`, `*.data.png`, `*.dataR.png`).
   - Flag RGB `*.data.png` files used for roughness/metallic/AO/opacity/height (2 to 4x the VRAM of grayscale BC4 or `*.dataR.png`).
   - Confirm full VFS paths in `main.materials.json` and that cooked `.dds` files are present for release (source PNGs omitted).
4. JBeam hygiene:
   - Check every `*.jbeam` for `deformationTriggerRatio`, `deformGroup` or `breakGroup` modifiers that leak across section ends.
   - Check the assembled wheel for an odd `numRays` (hub and brake parts may carry odd values, as official ones do; do not flag those) and for `hubcapWidth` set to `0`.
   - Confirm `refNodes` orientation (`-Y` forward, `+X` left, `+Z` up) and v0.40 occupants (`seat_occupant` `slots2` rows plus `occupantSystem` in any loaded part: the docs use the main JBeam, vanilla uses body/frame, and both are fine; no hand-written `occupantSlots`).
