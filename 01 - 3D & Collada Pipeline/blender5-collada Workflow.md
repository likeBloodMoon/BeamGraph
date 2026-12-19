---
type: pipeline
system: blender
file: "*.dae"
connects_from:
  - "[[Blender Setup & Export Rules]]"
  - "[[Mod Folder Anatomy & VFS]]"
connects_to:
  - "[[Flexbodies & Props Binding]]"
  - "[[main.materials.json (PBR 1.5)]]"
  - "[[TSStatic & Forest System]]"
---

# `blender5-collada` Workflow

<!-- beamgraph:status:start -->
> [!success] Checked: 5 statements, last on 2026-12-12
> 5 confirmed. Details in [[#Sources & verification status|the list at the end]].
<!-- beamgraph:status:end -->

Blender 5.0+ removed Blender's built-in C++ OpenCOLLADA importer and exporter. `blender5-collada` is the vault maintainer's own add-on. According to its README, it is a pure-Python port of Blender 4.5.1's Collada import and export (no compiled binaries; Windows, Linux and macOS), with BeamNG `.cdae` support and fixes for split normals and sharp edges. It reads `.dae` and the `.zae`, `.kmz` and `.zip` archives, imports `.cdae` v31 files (game 0.40.x), and has an experimental `.cdae` export for static meshes only that the README says is not yet confirmed in game, so it recommends `.dae` for mods. These feature statements come from the project itself; no independent source has tested them yet.

## Names in the `.dae` that other files use

1. Object name, used by [[Flexbodies & Props Binding]]:
   - JBeam `flexbodies` or `props` match every Blender mesh object name (`my_car_hood`, `my_car_steerwheel`) exactly.
   - Remove stray `.001` suffixes unless the JBeam refers to them on purpose.
2. Material slot name, used by [[main.materials.json (PBR 1.5)]]:
   - Every Blender material slot name becomes the `mapTo` target in `main.materials.json`. Vehicles, `TSStatic` and `Forest` assets all use it the same way.
   - Give material slots a prefix that is unique to the vehicle or map (`my_car_main`, `my_map_concrete`) so they never collide with vanilla names.

## BeamNG `.dae` naming conventions

| Object / hierarchy name | What the engine does with it |
| :--- | :--- |
| `meshname` | The full-detail visible mesh (`LOD 0`). |
| `meshname_a400` / `meshname_a200` / `meshname_a50` | Level of Detail (LOD) meshes, chosen by their height in screen pixels and swapped automatically with distance. |
| `Colmesh-1` | A low-poly static collision hull for level `TSStatic` buildings, walls and props. |
| `base00` → `start01` | The standard Torque3D empties that group the LODs and `Colmesh-1` inside level `.dae` files. |
| `ambient` (animation track) | A looping timeline animation that plays on `TSStatic` objects when `"playAmbient": true`. |

## Export checklist (`blender5-collada`)

- Selection Only: turn it on when you export modular sub-parts (bumpers, spoilers, wheels) or single level props to separate `.dae` files.
- Apply Modifiers: turn it on so Mirror, Solidify and Weighted Normal modifiers are evaluated in the export while your `.blend` modifier stack stays intact.
- Keep Normals: keeps custom split normals exactly through triangulation (per the README). Keep Quads triangulates only n-gons. On import, Mark Sharp from Normals (with Sharp Threshold, default 1°) restores sharp edges.
- Triangulate: recommended for concave n-gons and `Colmesh-1` hulls, so the collision normals are predictable.

[[Blender Tooling Matrix]] compares `blender5-collada`, `Blender_BeamNG_CDAE` and the official `Blender-JBeam-Editor`.

<!-- beamgraph:sources:start -->

---

## Sources & verification status

Checked claim by claim on 2026-12-12: 5 confirmed. Anything not listed here has not been checked yet. Full table: [[Verification Ledger]].

**Confirmed**

- LOD naming meshname_a400 etc. = screen pixel size switch ([official docs](https://documentation.beamng.com/modding/levels/export_dae) § LOD naming)
- Colmesh-1 collision; base00 -> start01 hierarchy ([official docs](https://documentation.beamng.com/modding/levels/export_dae) § Hierarchy / Collision)
- 'ambient' animation plays on TSStatic with playAmbient true ([official docs](https://documentation.beamng.com/modding/levels/level_classes/tsstatic/) § playAmbient)
- Export settings: Selection Only, Apply Modifiers, Triangulate ([official docs](https://docs.beamng.com/modding/levels/level_creation/section11/) § Export settings)
- Prefix material slots/object names uniquely to avoid vanilla collisions ([official docs](https://documentation.beamng.com/modding/vehicle/vehicle_modeling/) § Naming)

<!-- beamgraph:sources:end -->
