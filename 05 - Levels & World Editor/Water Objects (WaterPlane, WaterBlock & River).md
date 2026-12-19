---
type: level-system
system: levels
file: "items.level.json (WaterPlane / WaterBlock / River)"
connects_from:
  - "[[Level Structure & items.level.json]]"
  - "[[World Editor Basics, Scene Objects & Lighting]]"
connects_to:
  - "[[Aerodynamics, Buoyancy & Thrusters]]"
  - "[[Level Audio (SFX & Audio Ribbons)]]"
  - "[[Performance & Optimization Checklist]]"
---

# Water Objects (`WaterPlane`, `WaterBlock` & `River`)

<!-- beamgraph:status:start -->
> [!success] Checked: 19 statements, last on 2026-12-19
> 18 confirmed, 1 advice. 2 of them measured in a game install. Details in [[#Sources & verification status|the list at the end]].
<!-- beamgraph:status:end -->

Level water comes from three scene classes in `items.level.json`. All three inherit from `WaterObject`, which supplies the water material, underwater checks, fog and underwater effects, and optional planar reflections.

| Class | Shape | Use it for |
| :--- | :--- | :--- |
| `WaterPlane` | Infinite horizontal plane | Oceans and sea level |
| `WaterBlock` | Bounded box | Pools, ponds, lakes |
| `River` | Spline with width and depth per node | Streams, rivers, canals |

> Checked against game 0.41.0.0: the official levels contain 12 `WaterPlane`, 28 `WaterBlock` and 75 `River` objects. All 75 rivers store their nodes in a `nodes` array.

## `WaterPlane`

- Only `position[2]` (Z) matters: it is the water height. X and Y are not used for coverage. Rotation and scale are ignored and dropped from the saved fields.
- Fields: `material`, `gridSize` (render grid size), `gridElementSize` (vertex spacing).
- Its bounds are global and horizontally infinite, so it suits oceans and not small bodies of water.
- Artifacts can show near the far clip distance: high camera altitude, a tight far clip, or large terrain near the far clip.

## `WaterBlock`

- The surface height comes from the object's position.
- `rotationMatrix` (9 values) rotates the block. `scale` X and Y set the footprint, and Z sets the volume used for underwater and depth tests.
- `gridElementSize` sets vertex spacing. A value larger than the block's X or Y scale is clamped to the smaller of the two. `gridSize` is a compatibility alias for it.
- The mesh is rebuilt when `gridElementSize` or the scale changes.

## `River`

Each entry in `nodes` is `[x, y, z, width, depth, nx, ny, nz]`, in meters plus a surface normal. A Catmull-Rom spline runs through the node positions.

- A river needs at least two nodes.
- Width is clamped to 0.25 to 1000 m and depth to 0.25 to 500 m.
- Keep normals at `[0, 0, 1]`. Tilted normals change slice orientation, the surface plane, containment and reflections.
- Older TorqueScript-style files repeat a `Node` field with space-separated values. Modern JSON uses the `nodes` array.

| Field | Meaning |
| :--- | :--- |
| `SegmentLength` | Length of the generated volume segments, minimum about 1 m. Smaller gives more accurate containment queries. |
| `SubdivideLength` | Largest render subdivision. Smaller gives denser geometry. |
| `FlowMagnitudePhysics` | Flow speed in m/s. Vehicles inside the river are pushed by it. |
| `LowLODDistance` | Distance beyond which segments switch to a simple low-detail strip. |

Flow runs in node order, from the first node to the last. If the water flows uphill, reverse the node order.

> Checked against game 0.41.0.0: official level files write these fields with a lowercase first letter: `segmentLength` (33 rivers), `subdivideLength` (47), `flowMagnitudePhysics` (62), `lowLODDistance` (16). The River Editor page lists `foamDippleInfluence`, but official rivers write `foamRippleInfluence` (68). Copy the spellings from official files.

## Underwater checks

| Class | A point is underwater when |
| :--- | :--- |
| `WaterPlane` | It is below the plane height. |
| `WaterBlock` | It is inside the block volume, below the surface. |
| `River` | It is inside one of the generated volume segments. |

These checks drive underwater fog, water coverage and buoyancy-style queries. Vehicle flotation itself is set up in JBeam ([[Aerodynamics, Buoyancy & Thrusters]]).

## River Editor

The World Editor's River edit mode places and shapes `River` objects.

- The toolbar's Default Width and Default Depth apply to new rivers.
- Hold Alt and left-click to place nodes. Release Alt to finish the river.
- Click a river to show its nodes as red spheres. Move a node with the gizmo. Scaling a node changes the river's width at that point. Delete removes the selected node, or the whole river when the river is selected.
- Hold Alt to insert nodes or extend the river. A river extends from its last node. Select the first node to extend from the other end.
- To copy settings, select a river, press Ctrl+C, select another and press Ctrl+V.

### Inspector fields

| Group | Fields |
| :--- | :--- |
| Physics | `density` (default 1000, affects buoyancy), `viscosity` (drag), `liquidType` (only Water is usable), `FlowMagnitudePhysics` |
| Waves | `waveDir`, `waveSpeed`, `waveMagnitude`, `overallWaveMagnitude` |
| Ripples | `rippleTex` (normal map), `rippleDir`, `rippleSpeed`, `rippleTexScale`, `rippleMagnitude`, `overallRippleMagnitude` |
| Foam | `foamTex`, `foamDir`, `foamSpeed`, `foamTexScale`, `foamOpacity`, `overallFoamOpacity`, `foamMaxDepth`, `foamAmbientLerp`, `foamDippleInfluence` |
| Reflections | `fullReflect` (dynamic, expensive), `cubemap` (used when `fullReflect` is off), `reflectTexSize`, `reflectMaxRateMs`, `reflectDetailAdjust` (-1 reflects only sky and terrain) |
| Underwater | `waterFogDensity`, `wetDarkening`, `soundAmbience` (plays while the camera is underwater) |

`fullReflect` with a large `reflectTexSize` costs frame time. Prefer a static `cubemap` on small water ([[Performance & Optimization Checklist]]).

## Example

A short river line in `items.level.json`. Values are illustrative. Material and other inspector fields are left out.

```json
{"class": "River", "name": "myLevel_creek", "__parent": "water",
 "position": [120, -40, 31],
 "nodes": [[120, -40, 31, 6, 1.5, 0, 0, 1], [150, -32, 30.4, 8, 2, 0, 0, 1], [185, -30, 29.8, 7, 1.8, 0, 0, 1]],
 "segmentLength": 5, "subdivideLength": 2, "flowMagnitudePhysics": 1.2}
```

Audio Ribbons can snap to `River` and `WaterPlane` surfaces for water sound ([[Level Audio (SFX & Audio Ribbons)]]).

<!-- beamgraph:sources:start -->

---

## Sources & verification status

Checked claim by claim on 2026-12-19: 1 advice (a recommendation, not a checkable fact), 18 confirmed. Anything not listed here has not been checked yet. Full table: [[Verification Ledger]].

**Advice (a recommendation, not a checkable fact)**

- Prefer a static cubemap over fullReflect on small water. ([official docs](https://documentation.beamng.com/world_editor/tools/river_editor/) § Inspector Window)

**Confirmed**

- WaterPlane, WaterBlock and River inherit WaterObject (material, underwater checks, fog, planar reflections). ([official docs](https://documentation.beamng.com/modding/levels/level_classes/water/) § Water)
- WaterPlane uses only position[2] as height; rotation and scale ignored; fields material, gridSize, gridElementSize. ([official docs](https://documentation.beamng.com/modding/levels/level_classes/water/) § WaterPlane)
- WaterPlane bounds are global/infinite; suited to oceans, not small water. ([official docs](https://documentation.beamng.com/modding/levels/level_classes/water/) § WaterPlane)
- WaterPlane can show far-clip artifacts (high camera, tight far clip, terrain near far clip). ([official docs](https://documentation.beamng.com/modding/levels/level_classes/water/) § WaterPlane limitations)
- WaterBlock: surface from position, rotationMatrix, scale X/Y footprint and Z volume; gridElementSize clamped to smaller XY scale; gridSize alias. ([official docs](https://documentation.beamng.com/modding/levels/level_classes/water/) § WaterBlock)
- River node format [x,y,z,width,depth,nx,ny,nz], Catmull-Rom spline, min 2 nodes, width 0.25-1000, depth 0.25-500, normals [0,0,1]. ([official docs](https://documentation.beamng.com/modding/levels/level_classes/water/) § River node data; River width and depth)
- Legacy repeated Node fields replaced by JSON nodes array. ([official docs](https://documentation.beamng.com/modding/levels/level_classes/water/) § Legacy River Node fields)
- River fields SegmentLength (min ~1 m), SubdivideLength, FlowMagnitudePhysics (m/s), LowLODDistance. ([official docs](https://documentation.beamng.com/modding/levels/level_classes/water/) § River fields)
- Flow runs from first to last node; reverse node order if backwards. ([official docs](https://documentation.beamng.com/modding/levels/level_classes/water/) § FlowMagnitudePhysics)
- Underwater tests per class; they drive fog, coverage and buoyancy-style queries. ([official docs](https://documentation.beamng.com/modding/levels/level_classes/water/) § Underwater checks)
- Official levels contain 12 WaterPlane, 28 WaterBlock, 75 River; all rivers use a nodes array. (game install: content/levels/*.zip!levels/*/main/**/items.level.json). Measured: Game 0.41.0.0: counted class values per line.
- Official rivers write segmentLength (33), subdivideLength (47), flowMagnitudePhysics (62), lowLODDistance (16) and foamRippleInfluence (68); the River Editor page writes foamDippleInfluence. (game install: content/levels/*.zip!levels/*/main/**/items.level.json). Measured: Game 0.41.0.0: counted key spellings on River objects.
- River Editor: Default Width/Depth toolbar; Alt+left-click places nodes, release Alt to finish; scaling a node changes width; Delete removes node or river. ([official docs](https://documentation.beamng.com/world_editor/tools/river_editor/) § Adding and Editing Rivers)
- Rivers extend from the last node; select the first node to extend from that end; Ctrl+C/Ctrl+V copies properties. ([official docs](https://documentation.beamng.com/world_editor/tools/river_editor/) § Adding and Editing Rivers)
- Inspector physics: density 1000 affects buoyancy, viscosity drag, liquidType only Water, FlowMagnitudePhysics pushes vehicles. ([official docs](https://documentation.beamng.com/world_editor/tools/river_editor/) § Inspector Window)
- Inspector wave, ripple and foam field lists. ([official docs](https://documentation.beamng.com/world_editor/tools/river_editor/) § Inspector Window)
- Reflections: fullReflect expensive, cubemap used otherwise, reflectTexSize, reflectMaxRateMs, reflectDetailAdjust -1 = sky and terrain only. ([official docs](https://documentation.beamng.com/world_editor/tools/river_editor/) § Inspector Window)
- Underwater: waterFogDensity, wetDarkening, soundAmbience when camera underwater. ([official docs](https://documentation.beamng.com/world_editor/tools/river_editor/) § Inspector Window)

<!-- beamgraph:sources:end -->
