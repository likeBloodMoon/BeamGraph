---
type: physics-system
system: jbeam
file: "*.jbeam (beams / triangles / thrusters)"
connects_from:
  - "[[JBeam Anatomy & Slots]]"
  - "[[Hydros, Torsionbars & Deformation]]"
connects_to:
  - "[[Terrain Materials & Groundmodels]]"
  - "[[Pressure Wheels & Hubs]]"
---

# Aerodynamics, Buoyancy & Thrusters

<!-- beamgraph:status:start -->
> [!success] Checked: 7 statements, last on 2026-12-12
> 7 confirmed. Details in [[#Sources & verification status|the list at the end]].
<!-- beamgraph:status:end -->

Besides the structural frame, the JBeam `beams`, `triangles` and `thrusters` tables also cover damper kinematics, aerodynamic drag and downforce, inflatable flotation volumes, ground physics on triangles, and rocket propulsion.

## Special `beams` types

- `SUPPORT` is a compression-only limiter that stops parts from clipping into each other. It activates past the precompression length.
- `ANISOTROPIC` takes separate `beamSpring`/`beamDamp` values for extension and compression (ropes, soft tops).
- `BOUNDED` gives dampers and bump stops a stiffness that depends on velocity and displacement. It is CPU-heavy, so use it only in the suspension.
- `LBEAM` is a 3-node beam that resists angular change (leaf springs, auto-generated tire sidewalls).
- `PRESSURED` has a force that scales inversely with its current length (air springs, cylinders).

To add a pure damping beam without a duplicate-beam warning in the console, set `"beamSpring": 0`.

## Aerodynamics, flotation and triangle `groundModel`

```jsonc
"triangles": [
  ["id1:", "id2:", "id3:"],
  {"dragCoef": 10, "liftCoef": 100, "stallAngle": 0.58, "groundModel": "metal"},
  ["sp1l", "sp1r", "sp2r"],
  {"dragCoef": 0, "liftCoef": 0, "triangleType": "NONCOLLIDABLE"}
]
```

- Aero coefficients: `dragCoef` is about `10` for body panels and `liftCoef` is `80–120` for spoilers. `skinDragCoef` is drag parallel to the surface (used for paddle tires), and `stallAngle` is in radians (default `0.58`).
- Flotation: put a closed triangle mesh in a `pressureGroup` and give it `pressure` (Pa, without ambient) or `pressurePSI`, which internally adds a fixed ambient pressure of `101325 Pa`.
- `groundModel` names are lowercase (`metal`, `plastic`, `rubber`, `glass`, `asphalt`, `ice`, etc.). A tire node that touches a triangle with `"groundModel": "spike_strip"` deflates immediately.

## `thrusters`

A thruster pushes `id2:` toward `id1:` with linear thrust, scaled by an `electrics.values` key (or `"auto"`):

```jsonc
"thrusters": [
  ["id1:", "id2:", "factor", "thrustLimit", "control"],
  ["jt5l", "jt6l", 50000, 50000, "jato"]
]
```

## Common pitfalls

- A flotation hull collapses underwater: the winding order of the `triangles` faces inward, or `pressure` leaves out the atmospheric baseline that `pressurePSI` includes.
- Beam debug view breaks on `breakGroup`: an array such as `["g1", "g2"]` as a triangle `breakGroup` works in physics, but the beam visualization debug modes do not support it.

<!-- beamgraph:sources:start -->

---

## Sources & verification status

Checked claim by claim on 2026-12-12: 7 confirmed. Anything not listed here has not been checked yet. Full table: [[Verification Ledger]].

**Confirmed**

- beamType SUPPORT/ANISOTROPIC/BOUNDED(CPU-heavy)/LBEAM(3 nodes)/PRESSURED(inverse to length) semantics ([official docs](https://documentation.beamng.com/modding/vehicle/sections/beams/))
- beamSpring 0 damping beams avoid duplicate-beam console warning ([official docs](https://documentation.beamng.com/modding/vehicle/sections/beams/))
- Triangle dragCoef ~10 for panels, liftCoef 80-120 spoilers, stallAngle default 0.58 rad, skinDragCoef ([official docs](https://documentation.beamng.com/modding/vehicle/sections/triangles/))
- pressure (Pa, no ambient) vs pressurePSI (adds fixed 101325 Pa); pressureGroup for flotation ([official docs](https://documentation.beamng.com/modding/vehicle/sections/triangles/))
- groundModel lowercase; spike_strip deflates tires; triangleType NONCOLLIDABLE ([official docs](https://documentation.beamng.com/modding/vehicle/sections/triangles/))
- breakGroup array on triangles works but unsupported in beam debug visualization ([official docs](https://documentation.beamng.com/modding/vehicle/sections/triangles/))
- thrusters header ["id1:","id2:","factor","thrustLimit","control"], force on id2 toward id1, control = electrics name or "auto" ([official docs](https://documentation.beamng.com/modding/vehicle/sections/thrusters/))

<!-- beamgraph:sources:end -->
