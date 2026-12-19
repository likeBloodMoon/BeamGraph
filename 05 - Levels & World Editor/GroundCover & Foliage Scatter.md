---
type: level-system
system: levels
file: "items.level.json (GroundCover)"
connects_from:
  - "[[Level Structure & items.level.json]]"
  - "[[Terrain Materials & Groundmodels]]"
connects_to:
  - "[[main.materials.json (PBR 1.5)]]"
  - "[[TSStatic & Forest System]]"
  - "[[Performance & Optimization Checklist]]"
---

# `GroundCover` & Foliage Scatter

<!-- beamgraph:status:start -->
> [!success] Checked: 7 statements, last on 2026-12-12
> 4 confirmed, 3 corrected after the check. 1 of them measured in a game install. Details in [[#Sources & verification status|the list at the end]].
<!-- beamgraph:status:end -->

`GroundCover` scatters grass billboards, flowers and sparse clutter procedurally at runtime, inside square grid cells around the camera. You do not have to store thousands of static objects in `items.level.json`.

## How it connects

- From the `TerrainBlock` it reads terrain height, slope, normal, terrain lightmap color (the official GroundCover page lists it among the sampled data, but the foliage shader in game 0.40.6.0, `shaders/common/foliage.hlsl`, lights billboards from the terrain normal with no lightmap input, so the lightmap may not affect what you see) and the painted terrain `layer` names from [[Terrain Materials & Groundmodels]].
- For its visuals it uses an alpha-cutout foliage atlas through `material` (`billboardUVs`). It can also scatter `.dae` shapes (`shapeFilename`) exported with [[blender5-collada Workflow]].

## Minimal example

The example is spread over several lines so it is easier to read. Put it on one single line when you place it in `items.level.json`, as described in [[Level Structure & items.level.json]].

```json
{
  "class": "GroundCover",
  "name": "meadow_groundcover",
  "material": "meadow_foliage_atlas",
  "radius": 85,
  "dissolveRadius": 70,
  "gridSize": 8,
  "maxElements": 18000,
  "zOffset": 0.02,
  "seed": 4321,
  "reflectScale": 0,
  "shapesCastShadows": false,
  "billboardUVs": [
    [0.0, 0.0, 0.25, 0.5],
    [0.25, 0.0, 0.25, 0.5]
  ],
  "layer": ["grass", "grass"],
  "probability": [0.85, 0.15],
  "sizeMin": [0.45, 0.40],
  "sizeMax": [1.15, 0.90]
}
```

- The per-type arrays `billboardUVs`, `layer`, `probability`, `sizeMin`, `sizeMax`, `sizeExponent` and `shapeFilename` line up by array index (type 0, type 1, ...).
- Sources disagree on the saved form. The example above follows the official GroundCover page, which shows these as top-level arrays. Official levels in 0.40.6.0 do not: all 229 `GroundCover` objects have a `Types` field, and none of these per-type keys appears at the top level ([[What Official Content Uses (game 0.40.6.0)]]). Whether the game still reads the top-level form is unconfirmed. To match official files, place a GroundCover in the World Editor, save, and copy what it writes.
- Use `shapeFilename` and `shapeCullRadius` only for sparse rocks and small shrubs. Put trees and large assets in a `Forest` instead ([[TSStatic & Forest System]]).

## Common pitfalls

- Big FPS drop around water or dense grass: `reflectScale` is left high or `shapesCastShadows` is `true`. Set `reflectScale` to `0` (or very low) unless you really need reflected foliage, turn off shape shadows, and limit the scatter with `layer`, `maxSlope` and elevation limits ([[Performance & Optimization Checklist]]).

<!-- beamgraph:sources:start -->

---

## Sources & verification status

Checked claim by claim on 2026-12-12: 3 partly right, 4 confirmed. Anything not listed here has not been checked yet. Full table: [[Verification Ledger]].

**Partly right**

- Per-type arrays billboardUVs, layer, probability, sizeMin, sizeMax, sizeExponent, shapeFilename align by index ([official docs](https://documentation.beamng.com/modding/levels/level_classes/groundcover/) § Per-type fields). **Correction:** Docs show top-level parallel arrays, but install 0.40.6.0 (What Official Content Uses, GroundCover fields) shows all 229 official GroundCover objects carry a 'Types' field and none has these keys at top level. Official saves store per-type data under Types; whether the top-level form loads is unconfirmed.
- Use shapeFilename + shapeCullRadius for sparse shapes; Forest for trees ([official docs](https://documentation.beamng.com/modding/levels/level_classes/groundcover/) § shapeFilename / shapeCullRadius)
- GroundCover queries lightmap color from terrain ([official docs](https://documentation.beamng.com/modding/levels/level_classes/groundcover/)). **Correction:** Docs say yes; the installed shader suggests the lightmap may not affect what you see.

**Confirmed**

- GroundCover fields material, radius, dissolveRadius, gridSize, maxElements, zOffset, seed, reflectScale, shapesCastShadows exist ([official docs](https://documentation.beamng.com/modding/levels/level_classes/groundcover/) § Top-level fields)
- Set reflectScale 0 and shapesCastShadows false to protect FPS ([official docs](https://documentation.beamng.com/modding/levels/level_classes/groundcover/) § Performance)
- layer constrains to painted terrain layer names ([official docs](https://documentation.beamng.com/modding/levels/level_classes/groundcover/) § layer)
- GroundCover fields reflectScale and shapesCastShadows (game install: 229 GroundCover objects). Measured: shapesCastShadows on 225 objects, reflectScale on 20. Other common fields: Types, maxElements, radius, shapeCullRadius, dissolveRadius, gridSize, maxBillboardTiltAngle, seed and wind settings.

<!-- beamgraph:sources:end -->
