---
type: connection
system: jbeam
file: "*.jbeam <-> *.dae"
connects_from:
  - "[[Blender Setup & Export Rules]]"
  - "[[blender5-collada Workflow]]"
  - "[[JBeam Anatomy & Slots]]"
connects_to:
  - "[[main.materials.json (PBR 1.5)]]"
  - "[[Vehicle Lua (vlua) & Electrics]]"
  - "[[Hydros, Torsionbars & Deformation]]"
---

# Flexbodies & Props Binding

<!-- beamgraph:status:start -->
> [!success] Checked: 8 statements, last on 2026-12-12
> 6 confirmed, 2 corrected after the check. Details in [[#Sources & verification status|the list at the end]].
<!-- beamgraph:status:end -->

BeamNG binds the 3D meshes exported with [[blender5-collada Workflow]] to JBeam physics in two ways:

- `flexbodies` are deformable meshes. Their vertices follow the moving physics node groups by smooth interpolation.
- `props` are rigid animated meshes (steering wheels, pedals, gauge needles, shifters) and light emitters, driven by `electrics.values`.

## `flexbodies` syntax

```jsonc
"flexbodies": [
  ["mesh", "[group]:", "nonFlexMaterials"],
  ["my_car_hood", ["my_car_hood_group"], [], {
    "pos": {"x": 0, "y": 0, "z": 0},
    "rot": {"x": 0, "y": 0, "z": 0},
    "scale": {"x": 1, "y": 1, "z": 1}
  }]
]
```

- `mesh` is the exact Blender object name inside the `.dae`.
- `[group]:` takes one or more JBeam `nodes` group tags. Use at least 3 non-collinear nodes. That is the docs minimum: 1 node gives a VX error, and 2 nodes or collinear nodes give a VY error. More nodes around the mesh bounds work better; 4 or more non-coplanar nodes is a vault rule of thumb.
- `breakGroup`: you cannot put `flexbodies` in a `breakGroup`. Parts come apart visually because the physics nodes they are attached to detach. Beam breaks also tear flexbody polygons (mesh breaking), unless the beam sets `disableMeshBreaking: true`.

## `props` syntax and global coordinates

```jsonc
"props": [
  ["func", "mesh", "idRef:", "idX:", "idY:", "baseRotation", "rotation", "translation", "min", "max", "offset", "multiplier"],
  ["steering", "my_car_steerwheel", "f7r", "f7l", "f8r", {"x": 22, "y": 0, "z": 0}, {"x": 0, "y": 0, "z": 1}, {"x": 0, "y": 0, "z": 0}, -1000, 1000, 0, 1, {
    "baseTranslationGlobal": {"x": 0.38, "y": -0.32, "z": 0.91}
  }]
]
```

- Use `baseTranslationGlobal` and `baseRotationGlobal`. They work in Blender's global vehicle coordinates, so you can copy positions straight from Blender. The legacy local `baseTranslation` is relative to `idRef:` and takes guesswork.
- `breakGroup`: `props` become invisible when their `breakGroup` or `deformGroup` activates, which `flexbodies` do not. Use this for mirrors that snap off, light cones or broken gauges.

## Quick troubleshooting

For invisible meshes, spaghetti vertex spikes, orange `NO MATERIAL` shading and jittering on spawn, see [[Console Error & Symptom Index]].

<!-- beamgraph:sources:start -->

---

## Sources & verification status

Checked claim by claim on 2026-12-12: 2 partly right, 6 confirmed. Anything not listed here has not been checked yet. Full table: [[Verification Ledger]].

**Partly right**

- Flexbody group needs at least 4 non-coplanar nodes ([official docs](https://documentation.beamng.com/modding/vehicle/sections/flexbodies/) § group). **Correction:** Minimum is 3 non-collinear nodes (docs); more is better. '4 non-coplanar' is a vault rule of thumb.
- Flexbodies are never hidden by breakGroup; they separate only via node detachment ([official docs](https://documentation.beamng.com/modding/vehicle/sections/beams/) § breakGroup support table). **Correction:** Flexbodies are not in breakGroups, but beam breaks tear their polygons (mesh breaking) unless disableMeshBreaking:true.

**Confirmed**

- flexbodies header ["mesh","[group]:","nonFlexMaterials"] ([official docs](https://documentation.beamng.com/modding/vehicle/sections/flexbodies/) § Flexbodies)
- mesh = exact Blender object name inside the .dae ([official docs](https://documentation.beamng.com/modding/vehicle/sections/flexbodies/) § mesh)
- pos/rot/scale optional flexbody args ([official docs](https://documentation.beamng.com/modding/vehicle/sections/flexbodies/) § Optional arguments)
- props header order func, mesh, idRef:, idX:, idY:, baseRotation, rotation, translation, min, max, offset, multiplier ([official docs](https://documentation.beamng.com/modding/vehicle/sections/props/) § Props)
- baseTranslationGlobal/baseRotationGlobal work in global vehicle (Blender) coordinates; legacy baseTranslation is relative to idRef ([official docs](https://documentation.beamng.com/modding/vehicle/sections/props/) § baseTranslationGlobal)
- Props become invisible when their breakGroup or deformGroup activates ([official docs](https://documentation.beamng.com/modding/vehicle/sections/beams/) § breakGroup support table)

<!-- beamgraph:sources:end -->
