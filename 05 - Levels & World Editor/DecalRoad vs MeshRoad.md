---
type: level-system
system: levels
file: "items.level.json (DecalRoad / MeshRoad)"
connects_from:
  - "[[Level Structure & items.level.json]]"
  - "[[Terrain Materials & Groundmodels]]"
connects_to:
  - "[[main.materials.json (PBR 1.5)]]"
  - "[[Navigation Map (map.json)]]"
  - "[[TSStatic & Forest System]]"
  - "[[Roads, AI Navgraph & Traffic Data]]"
---

# `DecalRoad` vs. `MeshRoad`

<!-- beamgraph:status:start -->
> [!success] Checked: 13 statements, last on 2026-12-12
> 9 confirmed, 4 corrected after the check. 1 of them measured in a game install. Details in [[#Sources & verification status|the list at the end]].
<!-- beamgraph:status:end -->

See also: [[Roads, AI Navgraph & Traffic Data]] (editor workflow, Road Architect, navgraph and traffic).

| Feature | `DecalRoad` | `MeshRoad` |
| :--- | :--- | :--- |
| Geometry | A 2D strip projected onto the terrain (or onto static meshes if `overObjects: true`). | A generated 3D mesh with real thickness (`depth`) and top, bottom and side faces. The official MeshRoad class page says the node spline is smoothed with Catmull-Rom interpolation. |
| Collision | None documented. It is a projected decal strip, so tires ride on the terrain or the `TSStatic` collision mesh underneath. | It has its own geometry. The MeshRoad class page does not describe its collision, but the level guide (§3 and §12) says to keep collision continuous across bridge spans and blames bumps on bridges on discontinuous MeshRoad collision. Test it in game. |
| AI pathfinding | Generates the AI road network automatically when `drivability > 0`. | No AI data. Overlay an invisible `DecalRoad` or add manual segments in [[Navigation Map (map.json)]]. |
| Best used for | Surface roads on terrain, lane markings, dirt tracks and AI splines. | Bridges, elevated ramps, overpasses, banked concrete decks and custom 3D profiles. |

## `DecalRoad` essentials

- Each node has 4 values: `[x, y, z, width]`.
- `renderPriority` sets the draw order where roads overlap. Docs: lower values draw on top. The Decal Road Editor page says higher priority renders on top and that lower values mean higher priority; the class page's "rendered in descending renderPriority order" means the same (high to low, so the lowest value is drawn last, on top). Only the class page's example values (asphalt `10`, line `20`) conflict, so treat them with care. Official maps do not settle it on their own: on game 0.40.6.0, lane-line materials use a median of 9 and other DecalRoads a median of 6, and on west_coast_usa white lines (mostly 9 to 12) and asphalt DecalRoads (11 or 12) overlap in range. A quick in-game check: two overlapping roads with priorities 1 and 20.
- `overObjects` projects the road onto `TSStatic` decks when the static mesh's `decalType` allows it.
- `drivability` `> 0` adds the road to the AI navigation graph (`1.0` = paved, `~0.5` = gravel/dirt, `-1` = visual only, ignored by AI).
- `improvedSpline`, `smoothness` and `decalBias` smooth the curves and remove Z-fighting over terrain.

## `MeshRoad` essentials

- Each node has 8 values. Do not mix them up with the 4-value `DecalRoad` nodes.
  ```json
  "nodes": [
    [0, 0, 5, 8, 0.5, 0, 0, 1],
    [40, 0, 5, 8, 0.5, 0, 0, 1]
  ]
  ```
  Indices: `0=X`, `1=Y`, `2=Z`, `3=width`, `4=depth/thickness`, `5=normalX`, `6=normalY`, `7=normalZ`. Always normalize the node normals, or the banking twists.
- There are 3 material slots: `topMaterial`, `bottomMaterial` and `sideMaterial`. `textureLength` controls tiling along the road.
- Keep node spacing even and add support nodes around sharp transitions. Tune `breakAngle` and `widthSubdivisions` instead of adding redundant nodes. `MeshRoad` ignores the standard scene object `scale`.


> Checked against game 0.40.6.0: all 257,233 `DecalRoad` nodes in official levels have 4 values. No `MeshRoad` object occurs in any official `items.level.json`, so the `MeshRoad` details in this note rest on the documentation alone.

<!-- beamgraph:sources:start -->

---

## Sources & verification status

Checked claim by claim on 2026-12-12: 4 partly right, 9 confirmed. Anything not listed here has not been checked yet. Full table: [[Verification Ledger]].

**Partly right**

- MeshRoad has full 3D collision; produces no AI data (use DecalRoad or map.json) ([official docs](https://documentation.beamng.com/modding/levels/level_classes/meshroad/) § AI / collision). **Correction:** AI part confirmed. The MeshRoad class page does not describe collision, but level guide §3.4 ('Ensure collision is continuous across spans') and §12.2 ('bumps/gaps on bridges' from 'discontinuous MeshRoad collision') show MeshRoad has collision (https://documentation.beamng.com/modding/levels/level_creation/section3/, /section12/). 'Full 3D' is still not documented; verify in game.
- DecalRoad has no collision; tires ride on terrain/TSStatic ([official docs](https://documentation.beamng.com/modding/levels/level_classes/decalorad/) § Overview)
- DecalRoad renderPriority: lower numbers draw on top ([official docs](https://documentation.beamng.com/world_editor/tools/decalroad_editor) § Decal Road Editor page, renderPriority; plus install count of DecalRoad renderPriority by material in content/levels/*.zip). **Correction:** Lower values draw on top (editor page; 'rendered in descending renderPriority order' on the class page means the same). Only the class page's example numbers conflict. Confirm with two overlapping roads in game.
- DecalRoad nodes have 4 values; MeshRoad nodes have 8 (game install: items.level.json DecalRoad objects). Measured: All 257,233 DecalRoad nodes have 4 values. No MeshRoad object occurs in any official level, so the 8-value MeshRoad layout cannot be checked from the install.. **Correction:** Keep the MeshRoad layout as documented, marked as not demonstrated by official levels.

**Confirmed**

- MeshRoad nodes have 8 values [x,y,z,width,depth,nx,ny,nz] ([official docs](https://documentation.beamng.com/modding/levels/level_classes/meshroad/) § Nodes)
- DecalRoad nodes have 4 values [x,y,z,width] ([official docs](https://documentation.beamng.com/modding/levels/level_classes/decalorad/) § Nodes)
- MeshRoad has topMaterial, bottomMaterial, sideMaterial and textureLength ([official docs](https://documentation.beamng.com/modding/levels/level_classes/meshroad/) § Materials)
- Normalize MeshRoad node normals to prevent twisted banking ([official docs](https://documentation.beamng.com/modding/levels/level_classes/meshroad/) § Normals)
- Tune breakAngle + widthSubdivisions; MeshRoad ignores object scale ([official docs](https://documentation.beamng.com/modding/levels/level_classes/meshroad/) § breakAngle / widthSubdivisions / Scale)
- drivability > 0 adds road to AI graph; 1 = paved, ~0.5 gravel/dirt, -1 = ignored by AI ([official docs](https://documentation.beamng.com/modding/levels/level_classes/decalorad/) § drivability)
- overObjects projects decal road onto static meshes ([official docs](https://documentation.beamng.com/modding/levels/level_classes/decalorad/) § overObjects)
- improvedSpline / smoothness / decalBias smooth curves and prevent Z-fighting ([official docs](https://documentation.beamng.com/modding/levels/level_classes/decalorad/) § improvedSpline / smoothness / decalBias)
- MeshRoad is a 3D generated Catmull-Rom mesh ([official docs](https://documentation.beamng.com/modding/levels/level_classes/meshroad/))

<!-- beamgraph:sources:end -->
