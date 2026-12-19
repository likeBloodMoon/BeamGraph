---
type: starter
system: starters
file: "items.level.json / map.json / *.forest4.json"
connects_from:
  - "[[Golden Starters Index]]"
connects_to:
  - "[[Level Structure & items.level.json]]"
  - "[[DecalRoad vs MeshRoad]]"
  - "[[Navigation Map (map.json)]]"
  - "[[TSStatic & Forest System]]"
---

# Starter - Level Snippets

<!-- beamgraph:status:start -->
> [!success] Checked: 4 statements, last on 2026-12-12
> 3 confirmed, 1 corrected after the check. Details in [[#Sources & verification status|the list at the end]].
<!-- beamgraph:status:end -->

Templates to copy for level files. They follow BeamNG's line-delimited JSON and spline formats.

## 1. Line-delimited `main/items.level.json` (never wrap it in `[...]`)
```json
{"class":"SimGroup","name":"Environment"}
{"class":"SimGroup","name":"Buildings"}
{"class":"Forest","name":"theForest","position":[0,0,0],"rotationMatrix":[1,0,0,0,1,0,0,0,1],"scale":[1,1,1],"lodReflectScalar":2}
{"class":"SpawnSphere","name":"spawn_default","position":[0,0,100.5],"rotationMatrix":[1,0,0,0,1,0,0,0,1],"radius":5}
{"class":"TSStatic","name":"garage_01","position":[14,22,100],"rotationMatrix":[1,0,0,0,1,0,0,0,1],"scale":[1,1,1],"shapeName":"/levels/my_map/art/shapes/garage_01.dae"}
```

The `TSStatic` line leaves out `collisionType`, as most official `TSStatic` objects do. Where official level and prefab files in game 0.40.6.0 set it, the value is `Visible Mesh Final` or `None` ([[What Official Content Uses (game 0.40.6.0)]]). Leaving it out presumably gives the default collision mesh. The docs list `"Collision Mesh"` as the recommended setting and it is fine to write it; official level files simply never do.

## 2. `MeshRoad` object with 8 values per node (one line in `items.level.json`)
```json
{"class":"MeshRoad","name":"bridge_deck_01","topMaterial":"road_asphalt","bottomMaterial":"road_concrete","sideMaterial":"road_concrete","textureLength":8,"breakAngle":3,"widthSubdivisions":2,"nodes":[[0,0,105,8,0.6,0,0,1],[40,0,105,8,0.6,0,0,1],[80,5,106,8,0.6,0,0,1]]}
```

## 3. Manual AI segment (`levels/<name>/map.json`)
```json
{
  "segments": {
    "bridge_deck_01_ai": {
      "nodes": ["bridge_wp_1", "bridge_wp_2"],
      "drivability": 1,
      "autoJunction": false
    }
  }
}
```

## 4. Placed forest instances (`levels/<name>/forest/pine_large.forest4.json`)
```json
{"type":"pine_large","pos":[25.4,-18.2,100.1],"rotationMatrix":[1,0,0,0,1,0,0,0,1],"scale":1.0}
{"type":"pine_large","pos":[31.0,-24.6,100.4],"rotationMatrix":[0,-1,0,1,0,0,0,0,1],"scale":0.88}
```

<!-- beamgraph:sources:start -->

---

## Sources & verification status

Checked claim by claim on 2026-12-12: 1 contradicted, 3 confirmed. Anything not listed here has not been checked yet. Full table: [[Verification Ledger]].

**Contradicted**

- Starter SpawnSphere / TSStatic lines include rotationMatrix, collisionType 'Collision Mesh' ([official docs](https://documentation.beamng.com/modding/levels/level_formats/items/) § Examples). **Correction:** The starter snippets no longer set collisionType. Official levels never write 'Collision Mesh' (it is presumably the default); only 'Visible Mesh Final' or 'None' appear. Writing 'Collision Mesh', the docs' recommended value, is fine too.

**Confirmed**

- Forest object line uses lodReflectScalar (example value 2) ([official docs](https://documentation.beamng.com/modding/levels/level_classes/forest/) § Fields)
- Starter MeshRoad line keys topMaterial/bottomMaterial/sideMaterial/textureLength/breakAngle/widthSubdivisions/nodes(8) ([official docs](https://documentation.beamng.com/modding/levels/level_classes/meshroad/) § Fields)
- Starter map.json segment with drivability 1 and autoJunction false ([official docs](https://documentation.beamng.com/modding/levels/level_formats/map/) § Segment fields)

<!-- beamgraph:sources:end -->
