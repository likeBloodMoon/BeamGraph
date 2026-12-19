---
type: level-system
system: levels
file: "items.level.json / managedItemData.json / *.forest4.json"
connects_from:
  - "[[Blender Setup & Export Rules]]"
  - "[[blender5-collada Workflow]]"
  - "[[Level Structure & items.level.json]]"
connects_to:
  - "[[main.materials.json (PBR 1.5)]]"
  - "[[DecalRoad vs MeshRoad]]"
  - "[[Performance & Optimization Checklist]]"
  - "[[World Editor Basics, Scene Objects & Lighting]]"
---

# `TSStatic` & Forest System

<!-- beamgraph:status:start -->
> [!success] Checked: 13 statements, last on 2026-12-12
> 6 confirmed, 7 corrected after the check. 2 of them measured in a game install. Details in [[#Sources & verification status|the list at the end]].
<!-- beamgraph:status:end -->

See also: [[World Editor Basics, Scene Objects & Lighting]] (Forest Editor tools, brushes, prefabs, TSStatic fields).

Static 3D level assets are either `TSStatic` objects (individual scene objects) or `Forest` items (instanced scatter, stored in spatial buckets).

## Choosing between `TSStatic` and `Forest`

| System | Best for | Data storage |
| :--- | :--- | :--- |
| `TSStatic` | Buildings, bridges, unique landmarks, animated props (`playAmbient`), objects that need per-instance settings. | Individual lines in `main/**/items.level.json` ([[Level Structure & items.level.json]]). |
| `Forest` | Trees, bushes, rocks, grass clumps, logs, guardrails: anything repeated hundreds or thousands of times. | Type definitions in `art/forest/managedItemData.json` and instances in `forest/*.forest4.json`. |

## `TSStatic` fields

- `shapeName` is the full VFS path to the model, usually the `.dae` exported with [[blender5-collada Workflow]] (`.cdae` and `.dts` are also accepted).
- `collisionType`: the docs list `"Collision Mesh"` as the recommended setting (a low-poly `Colmesh-1` inside the `.dae`). Official levels (0.40.6.0) set this field on only about 4% of `TSStatic` objects, and the only values written are `"Visible Mesh Final"` and `"None"`. `"Collision Mesh"` never appears in a level file, presumably because it is the default, so leaving the field out or writing it should give the same result. `"Visible Mesh"` on high-poly props costs a lot of frame time ([[Performance & Optimization Checklist]]).
- `playAmbient: true` plays a looping Collada `ambient` animation track. Animated `TSStatic` objects become process-enabled and leave the static shape manager's batched path.

## How the forest system is organised

A level normally has one `Forest` object (`"name": "theForest"`) in `items.level.json`. Its own transform does not move the forest items. It links two files:

1. The item catalog, `levels/<map>/art/forest/managedItemData.json`:
```json
{
  "pine_large": {
    "class": "ForestItemData",
    "internalName": "pine_large",
    "shapeFile": "/levels/my_map/art/shapes/trees/pine_large.dae",
    "mass": 120,
    "rigidity": 12,
    "windScale": 1.0,
    "trunkBendScale": 0.4,
    "branchAmp": 1.0,
    "detailAmp": 0.25,
    "detailFreq": 1.0
  }
}
```
   - The documented fields also include `tightnessCoefficient` and `dampingCoefficient`.
2. The placed instances, `levels/<map>/forest/<internalName>.forest4.json`:
   - These are line-delimited JSON (one object per line, never `[...]`). On save, the Forest Editor writes one `.forest4.json` file per `ForestItemData` `internalName`, but the loader accepts any file name or grouping under `forest/`:
```json
{"type":"pine_large","pos":[10.5,24.0,101.2],"rotationMatrix":[1,0,0,0,1,0,0,0,1],"scale":1.05}
{"type":"pine_large","pos":[18.2,31.4,102.0],"rotationMatrix":[0,-1,0,1,0,0,0,0,1],"scale":0.92}
```
- The deprecated formats `*.forest` and `*.forest.json` log deprecation warnings. Resave in the Forest Editor and delete the old files.
- The biome tools scatter Forest brushes automatically by terrain material (Layer Material), custom mask images (Layer Mask), Slope Influence/Range, and border brushes.

<!-- beamgraph:sources:start -->

---

## Sources & verification status

Checked claim by claim on 2026-12-12: 7 partly right, 6 confirmed. Anything not listed here has not been checked yet. Full table: [[Verification Ledger]].

**Partly right**

- Forest Editor saves one .forest4.json per ForestItemData internalName ([official docs](https://documentation.beamng.com/modding/levels/level_classes/forest/) § Saving). **Correction:** Editor writes one file per item type on save; the loader accepts any file name/grouping under forest/.
- ForestItemData example includes field "radius": 2.5 alongside mass, rigidity, windScale, trunkBendScale, branchAmp, detailAmp, detailFreq ([official docs](https://documentation.beamng.com/modding/levels/level_formats/forest/) § managedItemData fields table). **Correction:** The forest format page does not list 'radius' for ForestItemData, but the Forest Editor page (https://documentation.beamng.com/world_editor/tools/forest_editor/, Meshes section) lists it as 'Radius used during placement to ensure items are not crowded'. Keep it as an editor placement field; add tightnessCoefficient/dampingCoefficient.
- TSStatic collisionType should be "Collision Mesh"; "Visible Mesh" on high-poly props is expensive ([official docs](https://documentation.beamng.com/modding/levels/level_classes/tsstatic/) § collisionType). **Correction:** Docs: Collision Mesh is the recommended setting, Visible Mesh is expensive, None suits decorative props. Official levels omit the field (presumably because Collision Mesh is the default, so the effect is the same).
- shapeName is full VFS path to the .dae ([official docs](https://documentation.beamng.com/modding/levels/level_classes/tsstatic/) § shapeName). **Correction:** Mention .cdae/.dts are also accepted.
- playAmbient: true plays a Collada 'ambient' animation; animated TSStatics cannot be merged into static batches ([official docs](https://documentation.beamng.com/modding/levels/level_classes/tsstatic/) § playAmbient / static rendering). **Correction:** Say: animated statics leave the batched static shape manager path (not 'merged').
- Biome tools scatter by terrain material, slope, elevation and grayscale density masks ([official docs](https://documentation.beamng.com/world_editor/tools/biome_tool/) § Parameters). **Correction:** Remove 'elevation' and 'grayscale'; list Layer Material, Layer Mask, Slope Influence/Range, border brushes.
- TSStatic should set collisionType "Collision Mesh" (game install: TSStatic objects in items.level.json and *.prefab.json). Measured: 81,964 TSStatic objects; collisionType is written on about 4% of them and the only values are "Visible Mesh Final" (2,076) and "None" (1,895). The string "Collision Mesh" appears in no level file.. **Correction:** Docs recommend Collision Mesh; official levels omit the field, which presumably gives the same default. Either works; omit it to match official files.

**Confirmed**

- *.forest4.json instance lines use keys type, pos, rotationMatrix (9), scale (single uniform number) ([official docs](https://documentation.beamng.com/modding/levels/level_formats/forest/) § .forest4.json fields)
- managedItemData.json lives at levels/<map>/art/forest/managedItemData.json, keyed by item name, class ForestItemData ([official docs](https://documentation.beamng.com/modding/levels/level_formats/forest/) § managedItemData.json)
- Deprecated *.forest and *.forest.json formats log deprecation warnings; resave and delete ([official docs](https://documentation.beamng.com/modding/levels/level_classes/forest/) § Deprecated formats)
- Usually one Forest object named theForest; its transform does not move forest items ([official docs](https://documentation.beamng.com/modding/levels/level_classes/forest/) § Forest object)
- Collision mesh inside the .dae must be named Colmesh-1 ([official docs](https://documentation.beamng.com/modding/levels/export_dae/) § Collision mesh)
- *.forest4.json lines use type, pos, rotationMatrix (9) and a single scale number (game install: 1,081 *.forest4.json files (first 200 lines each)). Measured: Every sampled line has pos (3 values), rotationMatrix (9), type and scale (number); nearly all also have ctxid. 3 legacy *.forest.json files remain. ForestItemData fields in managedItemData.json include windScale, branchAmp, detailAmp, detailFreq, trunkBendScale, tightnessCoefficient and rigidity.

<!-- beamgraph:sources:end -->
