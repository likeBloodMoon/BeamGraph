---
type: reference
system: jbeam
file: "*.jbeam (mirrors) / *.materials.json (mirror_*)"
connects_from:
  - "[[Flexbodies & Props Binding]]"
  - "[[RefNodes & Cameras]]"
connects_to:
  - "[[main.materials.json (PBR 1.5)]]"
  - "[[Hotkeys & Debug Overlays]]"
  - "[[Performance & Optimization Checklist]]"
---

# Vehicle mirrors (mirrors section)

<!-- beamgraph:status:start -->
> [!success] Checked: 16 statements, last on 2026-12-19
> 14 confirmed, 1 corrected after the check, 1 advice. Details in [[#Sources & verification status|the list at the end]].
<!-- beamgraph:status:end -->

Each row of the `mirrors` section adds an extra camera. The game draws that camera's view onto the faces of a mesh that carry a mirror material. The docs list the section as supported from game version 0.31.

Working mirrors need the "Detailed Mirrors" graphics option, which is off by default because it costs performance. With it off, the mirror is a reflective surface that does not show the vehicle it belongs to. Players can adjust each mirror in the Tuning menu.

## Required columns

```jsonc
"mirrors": [
  ["mesh", "idRef:", "id1:", "id2:"],
  ["myvan_mirror_L", "f12ll", "f12l", "f13ll", {"refBaseTranslation": {"x": 0.04, "y": 0.0, "z": 0.02}, "baseRotationGlobal": {"x": -4, "y": 0, "z": 18}}]
]
```

| Column | Meaning |
| :--- | :--- |
| `mesh` | Mesh that receives the view. The mirror area uses the "mirror" material |
| `idRef:` | Node for the camera's starting position |
| `id1:` | First node for the camera's starting rotation |
| `id2:` | Second node for the camera's starting rotation |

Since 0.32, material names that start with `mirror_` are also accepted, which lets a mirror have its own normal map. See [[main.materials.json (PBR 1.5)]] for the material file itself.

## Optional keys

| Key | Type | Default | Meaning |
| :--- | :--- | :--- | :--- |
| `refBaseTranslation` | `{x,y,z}` | all `0` | Camera offset from `idRef:` in absolute coordinates, metres |
| `baseRotationGlobal` | `{x,y,z}` | all `0` | Camera rotation in absolute coordinates, degrees, intrinsic Euler order +Y +Z +X |
| `offsetRotationGlobal` | `{x,y,z}` | all `0` | Deprecated since 0.32. Do not set it |
| `label` | string | mesh name | Name on the adjustment screen |
| `UiRow` | number | `0` | Row on the adjustment screen. `0` is the top row |
| `UiColumn` | string | `mid` | `left`, `mid` or `right` |
| `icon` | string | `mirrorInteriorMiddle` | Icon on the adjustment screen |
| `clampX` | table | `[-20, 20]` | Player adjustment range on X, degrees |
| `clampZ` | table | `[-20, 20]` | Player adjustment range on Z, degrees |

`offsetRotationGlobal` will be removed, and player adjustments overwrite it anyway. Fix the mesh normal instead, or use a `mirror_*` material with its own normal map.

If `UiColumn` is not set, the game guesses it from the mesh name: a name ending in `_L` or containing `_L_` goes left, the same rule with `_R` goes right, and anything else goes in the middle. An empty `icon` falls back to the same column logic.

The docs list 13 icon names: `mirrorLeftDefault`, `mirrorInteriorMiddle`, `mirrorRightDefault`, `mirrorLeftBig`, `mirrorLeftBigBottomWideAngle`, `mirrorLeftBigTop`, `mirrorLeftBonnet`, `mirrorRightBig`, `mirrorRightBigBottomWideAngle`, `mirrorRightBigTop`, `mirrorRightBonnet`, `mirrorRoundWideAngle`, `mirrorTopWideAngle`.

## Mirror materials on the mesh

The art workflow page names mirror materials by shape:

| Material | Shape | Usual place |
| :--- | :--- | :--- |
| `mirror_CE` | concave | driver side |
| `mirror_CX` | convex | passenger side |
| `mirror_F` | flat | center |

Make the mirror UVs cover the whole map area, or the reflection loses resolution.

## Aiming and debugging

1. In the GE Lua console, run `BeamNGVehicle.mirrorDebugEnabled = true`.
2. Find the `mirrors` row for that mirror in the vehicle's `.jbeam` files.
3. Copy the position slider values into `refBaseTranslation` and the rotation values into `baseRotationGlobal`.
4. Save and reload the vehicle with `Ctrl+R`.

The reference page also points to the mirror debug app in the Vehicle Editor's Live Editor tab (`Shift+F11`), which shows where the camera sits. See [[Hotkeys & Debug Overlays]] for other debug keys.

Aim mirrors on the mesh side and leave the `nrm` offset sliders alone. Some vehicles define the same mirror in more than one part (the docs name the Vivace's center mirror), so check which part is actually equipped before editing.

Every mirror row is one more camera view to render when detailed mirrors are on, so add only the mirrors the vehicle really has. Other cost checks are in [[Performance & Optimization Checklist]].

<!-- beamgraph:sources:start -->

---

## Sources & verification status

Checked claim by claim on 2026-12-19: 1 partly right, 1 advice (a recommendation, not a checkable fact), 14 confirmed. Anything not listed here has not been checked yet. Full table: [[Verification Ledger]].

**Partly right**

- icon defaults to mirrorInteriorMiddle and has 13 listed names; empty icon uses the UiColumn logic. ([official docs](https://documentation.beamng.com/modding/vehicle/sections/mirrors/) § Optional arguments). **Correction:** Report omitted the default and the empty-icon fallback.

**Advice (a recommendation, not a checkable fact)**

- Add only the mirrors the vehicle has, since each is an extra camera view. ([official docs](https://documentation.beamng.com/modding/vehicle/sections/mirrors/) § Mirrors)

**Confirmed**

- Each mirror adds a camera drawn on mesh faces with a mirror material; supported from 0.31. ([official docs](https://documentation.beamng.com/modding/vehicle/sections/mirrors/) § Mirrors)
- Mirrors need the Detailed Mirrors graphics option (off by default); without it they reflect but do not show the vehicle. ([official docs](https://documentation.beamng.com/modding/vehicle/sections/mirrors/) § Mirrors)
- Players can adjust mirrors in the Tuning menu. ([official docs](https://documentation.beamng.com/modding/vehicle/sections/mirrors/) § Mirrors)
- Required header is mesh, idRef:, id1:, id2: (position from idRef, rotation from id1/id2). ([official docs](https://documentation.beamng.com/modding/vehicle/sections/mirrors/) § Required arguments)
- Since 0.32 material names starting with mirror_ are accepted, allowing a custom normal map. ([official docs](https://documentation.beamng.com/modding/vehicle/sections/mirrors/) § Required arguments)
- refBaseTranslation (m, offset from idRef) and baseRotationGlobal (deg, intrinsic +Y +Z +X) default to 0. ([official docs](https://documentation.beamng.com/modding/vehicle/sections/mirrors/) § Optional arguments)
- offsetRotationGlobal is deprecated since 0.32, overwritten by player adjustment; fix mesh normal or use mirror_* normal map. ([official docs](https://documentation.beamng.com/modding/vehicle/sections/mirrors/) § Optional arguments)
- label defaults to mesh name, UiRow 0 is top, UiColumn left/mid/right guessed from _L/_L_ and _R, else mid. ([official docs](https://documentation.beamng.com/modding/vehicle/sections/mirrors/) § Optional arguments)
- clampX and clampZ default to [-20, 20] degrees. ([official docs](https://documentation.beamng.com/modding/vehicle/sections/mirrors/) § Optional arguments)
- Mirror debug app is in the Vehicle Editor Live Editor tab (Shift+F11). ([official docs](https://documentation.beamng.com/modding/vehicle/sections/mirrors/) § Optional arguments (refBaseTranslation))
- Material naming: mirror_CE concave driver side, mirror_CX convex passenger side, mirror_F flat center. ([official docs](https://documentation.beamng.com/modding/vehicle/vehicle-art/materials/mirror-workflow/) § Material Naming for Meshes)
- Mirror UVs should cover the whole map area to avoid resolution issues. ([official docs](https://documentation.beamng.com/modding/vehicle/vehicle-art/materials/mirror-workflow/) § Material Naming for Meshes)
- Debug: BeamNGVehicle.mirrorDebugEnabled = true in GE Lua, copy slider values to refBaseTranslation/baseRotationGlobal, save, Ctrl+R. ([official docs](https://documentation.beamng.com/modding/vehicle/vehicle-art/materials/mirror-workflow/) § JBeam Side / Debug Adjustment)
- Aim mirrors on the mesh side, not with nrm offset sliders; some vehicles define the same mirror in several parts (Vivace center mirror). ([official docs](https://documentation.beamng.com/modding/vehicle/vehicle-art/materials/mirror-workflow/) § Important Notes)

<!-- beamgraph:sources:end -->
