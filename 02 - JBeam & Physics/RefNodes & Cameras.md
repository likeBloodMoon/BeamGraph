---
type: physics-system
system: jbeam
file: "*.jbeam (refNodes / cameras)"
connects_from:
  - "[[Blender Setup & Export Rules]]"
  - "[[JBeam Anatomy & Slots]]"
connects_to:
  - "[[Vehicle Lua (vlua) & Electrics]]"
  - "[[Hotkeys & Debug Overlays]]"
---

# RefNodes & Cameras

<!-- beamgraph:status:start -->
> [!success] Checked: 10 statements, last on 2026-12-12
> 8 confirmed, 2 corrected after the check. Details in [[#Sources & verification status|the list at the end]].
<!-- beamgraph:status:end -->

`refNodes` sets the main 3D coordinate frame for the whole vehicle. It defines the vehicle's orientation and position, and it is the frame for the cameras and for BeamNG.tech sensor mounts.

## `refNodes` coordinate frame

```jsonc
"refNodes": [
  ["ref:", "back:", "left:", "up:"],
  ["f2r", "f3r", "f2l", "f7r"]
]
```

- `ref:` is the reference node, low and near the center of the chassis. It does not have to sit exactly at `[0,0,0]`; close and rigid is enough.
- `back:` is directly behind `ref:` (`+Y` axis). Forward is `-Y`, not `+X`.
- `left:` is directly left of `ref:` (`+X` axis).
- `up:` is directly above `ref:` (`+Z` axis).
- `leftCorner:` and `rightCorner:` are deprecated legacy columns and no longer needed.

Put the 4 `refNodes` on a stiff, orthogonal box on the core chassis. Place `back`, `left` and `up` exactly on the Y, X and Z axes through `ref`; any skew can tilt cameras and gauges. The refnodes must be aligned with each other: misalignment can cause camera and spawn problems, including the vehicle spawning upside down. A vehicle without `refNodes` fails to spawn.

## External and internal cameras

### `cameraExternal` (orbit camera)

The orbit camera centers on the `refNodes`. `offset` shifts the focus point, in meters:

```jsonc
"cameraExternal": {
  "distance": 4.8,
  "distanceMin": 2.2,
  "offset": {"x": 0.0, "y": 0.2, "z": 0.45},
  "fov": 65
}
```

The maximum zoom distance is set automatically to `distanceMin * 10`. `defaultRotation` is inverted between `cameraExternal` and `cameraChase`.

### `camerasInternal` (`driver`, `hood`, custom views)

Each entry creates a physical camera node, held by beams to up to 8 chassis nodes (`id1:` through `id8:`), or pinned to an existing node with `idCam:`:

```jsonc
"camerasInternal": [
  ["type", "x", "y", "z", "fov", "id1:", "id2:", "id3:", "id4:", "id5:", "id6:"],
  {"nodeWeight": 1.9, "beamSpring": 800, "beamDamp": 120, "selfCollision": false, "collision": false},
  ["driver", 0.36, 0.08, 1.18, 65, "f1ll", "f1l", "f3ll", "f3l", "rf1l", "rf2l", {
    "rightHandCamera": false,
    "rightHandDoor": false
  }]
]
```

- `rightHandCamera` / `rightHandDoor`: set them to `true` on RHD vehicles. Looking out the side window then looks right, and getting out into walking mode puts the player on the right side.
- Occupant camera pitch (v0.40): when you pair driver cameras with [[Occupant Slots & Split-Screen]], set `$occupant_camPitch` to `-nodeRotate1.x` so the seated head pitch matches the seat tilt.
- Secondary reference frame (`idRef`, `idBack`, `idUp`): internal cameras keep their angle relative to the `refNodes`. If you mount a camera on a pivoting turret, a crane or an articulating trailer, attach secondary ref nodes.

<!-- beamgraph:sources:start -->

---

## Sources & verification status

Checked claim by claim on 2026-12-12: 2 partly right, 8 confirmed. Anything not listed here has not been checked yet. Full table: [[Verification Ledger]].

**Partly right**

- ref need not be at 0,0,0; refNodes must be on stiff orthogonal box; skew tilts cameras ([official docs](https://documentation.beamng.com/modding/vehicle/sections/refnodes/) § Refnodes). **Correction:** Place back, left and up exactly on the Y, X and Z axes through ref (the docs ask for perfect alignment). Missing refNodes: the vehicle fails to spawn; misalignment can tilt cameras or make it spawn upside down.
- refNodes affect cameras, steering orientation, GPS arrows, AI pathing and BeamNG.tech sensor mounts ([official docs](https://documentation.beamng.com/modding/vehicle/sections/refnodes/) § Refnodes). **Correction:** Limit to documented effects: vehicle orientation/position, cameras, sensor mounts.

**Confirmed**

- refNodes header ["ref:","back:","left:","up:"] ([official docs](https://documentation.beamng.com/modding/vehicle/sections/refnodes/) § Required arguments)
- Vehicle axes: forward -Y, back +Y, left +X, right -X, up +Z ([official docs](https://documentation.beamng.com/modding/vehicle/coordinate_systems/) § Coordinate systems)
- leftCorner:/rightCorner: are deprecated ([official docs](https://documentation.beamng.com/modding/vehicle/sections/refnodes/) § Optional arguments)
- cameraExternal max zoom = distanceMin*10; defaultRotation inverted between cameraExternal and cameraChase ([official docs](https://documentation.beamng.com/modding/vehicle/sections/camera/) § cameraExternal)
- camerasInternal header type,x,y,z,fov,id1:-id6:; up to 8 attach nodes; idCam: pins to node ([official docs](https://documentation.beamng.com/modding/vehicle/sections/camera/) § camerasInternal)
- rightHandCamera / rightHandDoor for RHD vehicles ([official docs](https://documentation.beamng.com/modding/vehicle/sections/camera/) § Optional arguments)
- Secondary reference frame via idRef/idBack/idUp on internal cameras ([official docs](https://documentation.beamng.com/modding/vehicle/sections/camera/) § idRef/idBack/idUp)
- v0.40: set $occupant_camPitch to -nodeRotate1.x so head pitch matches seat tilt ([official docs](https://documentation.beamng.com/modding/vehicle/sections/occupantslots/) § Required variables)

<!-- beamgraph:sources:end -->
