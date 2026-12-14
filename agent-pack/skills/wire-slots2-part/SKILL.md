---
name: wire-slots2-part
description: Wire a newly exported Blender 5.0+ (.dae) vehicle mesh into a clean JBeam part using slots2, flexbodies, scoped nodes/beams, and PBR 1.5 materials.
---

# Skill: Wire a new Blender part into JBeam (`slots2`)

## Steps
1. Check the Blender export:
   - Confirm `-Y` forward, `+X` left, `+Z` up, metric scale `1.0`, applied transforms (`Ctrl+A`), the exact Blender object name (no stray `.001`), and a unique material slot name (`mapTo`).
2. Declare the parent slot (`slots2`):
   - Add an entry to the parent JBeam part's `"slots2"` table:
     `["<slot_name>", ["<part_slotType>"], [], "<default_part_key>", "<UI Description>"]`
3. Create the child part JBeam:
   - Set `"slotType": "<part_slotType>"`.
   - Bind `"flexbodies": [["mesh", "[group]:", "nonFlexMaterials"], ["<dae_object_name>", ["<node_group>"]]]`.
   - Surround the mesh bounds with >= 3 non-collinear nodes (docs minimum; 4+ non-coplanar is a vault rule of thumb) tagged with `{"group": "<node_group>"}`.
   - Connect structural and attachment beams, and **explicitly reset** `group`, `breakGroup`, `breakGroupType`, `deformGroup` and `deformationTriggerRatio` at the end of `nodes` and `beams`.
4. Bind the PBR 1.5 material:
   - Make sure `main.materials.json` has an entry with `"mapTo": "<blender_material_slot>"`, full VFS `.png` paths, an OpenGL `Y+` `*.normal.png`, a grayscale BC4 `*.data.png` (or `*.dataR.png`), and `metallicFactor: 1` / `clearCoatFactor: 1` if paintable.
