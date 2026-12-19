---
type: workflow
system: blender
file: "*.blend -> *.dae"
connects_from:
  - "[[index]]"
connects_to:
  - "[[blender5-collada Workflow]]"
  - "[[Flexbodies & Props Binding]]"
  - "[[RefNodes & Cameras]]"
  - "[[main.materials.json (PBR 1.5)]]"
  - "[[TSStatic & Forest System]]"
---

# Blender Setup & Export Rules

<!-- beamgraph:status:start -->
> [!success] Checked: 8 statements, last on 2026-12-12
> 6 confirmed, 1 corrected after the check, 1 advice. Details in [[#Sources & verification status|the list at the end]].
<!-- beamgraph:status:end -->

Every `.dae` mesh you export for BeamNG (a vehicle flexbody, a rotating wheel or a level building) needs the right scene scale, orientation, origins, UVs and split normals.

## 1. Units and the BeamNG coordinate system

- Units: Metric, Unit Scale `1.0` (`1.0 Blender unit = 1.0 meter`).
- Vehicle axes (the same as in [[RefNodes & Cameras]]):
  - `-Y` = forward (vehicle nose)
  - `+Y` = backward (vehicle rear)
  - `+X` = left side (LHD driver side)
  - `-X` = right side
  - `+Z` = up
- Apply transforms: run `Ctrl + A` → All Transforms (or Rotation & Scale) before you export chassis, body or static meshes. Unapplied scale or rotation offsets or distorts the geometry in [[Flexbodies & Props Binding]].
- Rotations for JBeam: set the object's rotation order to `ZXY Euler`. You can then read its angles straight into the rotation fields of JBeam `flexbodies` / `props`.
- Origins:
  - Chassis and body panels: `[0, 0, 0]`.
  - Wheels, tires and brake rotors: on the wheel's axis of rotation, for [[Pressure Wheels & Hubs]].
  - Level assets (`TSStatic` / `Forest`): by convention (not a rule stated in the docs), put the pivot where the object should snap or rotate. That is often the bottom centre where it touches the ground, so it lines up when snapped to terrain ([[TSStatic & Forest System]]).

## 2. UV channels (`UV0` vs `UV1`)

- UV Map 0: the main UVs for the base colour, normal, roughness, metallic and AO maps ([[Texture Suffixes & DDS Cooking]]).
- UV Map 1: a clean projection without overlaps, for the 3-channel `colorPaletteMap` paint zones and livery skins, used when `colorPaletteMapUseUV: 1` is set in [[main.materials.json (PBR 1.5)]].

## 3. Normals, sharp edges and light meshes

- Shade curved panels smooth and mark crisp body creases with Mark Sharp (`Ctrl + E` → *Mark Sharp*) or use Weighted Normals. That is a preference for current Blender versions; the official vehicle modelling guide has Apply Modifiers (set to Render) apply modifiers such as Edge Split, and suggests a 45–60° auto-smooth to fix shading on models from 3ds Max. [[blender5-collada Workflow]] keeps loop normals on export.
- Smooth-fading lights: split the faces of different light materials (for example the brake lens and the turn signal lens) so they share no welded vertices, and do not run *Merge by Distance* across them afterwards. Otherwise the emissive fade bleeds from one material into the other in [[GlowMaps & Vehicle Lighting]].

<!-- beamgraph:sources:start -->

---

## Sources & verification status

Checked claim by claim on 2026-12-12: 1 partly right, 1 advice (a recommendation, not a checkable fact), 6 confirmed. Anything not listed here has not been checked yet. Full table: [[Verification Ledger]].

**Partly right**

- Level TSStatic/Forest asset origin at bottom-center ground contact ([official docs](https://docs.beamng.com/modding/levels/level_creation/section11/) § Origins). **Correction:** Phrase as convention: pivot where it should snap/rotate (often ground contact).

**Advice (a recommendation, not a checkable fact)**

- Use Mark Sharp / weighted normals instead of Edge Split ([official docs](https://documentation.beamng.com/modding/vehicle/vehicle_modeling/) § Shading/Export)

**Confirmed**

- Vehicle axes: -Y forward, +Y back, +X left, -X right, +Z up ([official docs](https://documentation.beamng.com/modding/vehicle/coordinate_systems/))
- Units metric, 1 Blender unit = 1 m ([official docs](https://docs.beamng.com/modding/levels/level_creation/section11/) § Export settings)
- Apply All Transforms (Ctrl+A) before export; flexbody origin at 0,0,0 ([official docs](https://documentation.beamng.com/modding/vehicle/vehicle_modeling/) § Part origins)
- Set rotation mode ZXY Euler to read rotations into JBeam flexbodies/props ([official docs](https://documentation.beamng.com/modding/vehicle/intro_jbeam/jbeamtips) § Flexbody rotation setup in Blender)
- Wheels/props origin on rotation axis ([official docs](https://documentation.beamng.com/modding/vehicle/vehicle_modeling/) § Part origins)
- UV Map 1 used for colorPaletteMap when colorPaletteMapUseUV: 1 ([official docs](https://documentation.beamng.com/modding/file_formats/materials/) § colorPaletteMapUseUV)

<!-- beamgraph:sources:end -->
