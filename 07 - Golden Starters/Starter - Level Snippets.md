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
> [!success] Checked: 11 statements, last on 2026-12-19
> 10 confirmed, 1 corrected after the check. 7 of them measured in a game install. Details in [[#Sources & verification status|the list at the end]].
<!-- beamgraph:status:end -->

Templates to copy for level files. They follow BeamNG's line-delimited JSON and the folder layout of official levels. Replace `my_map` with your level's folder name. These snippets were loaded in game 0.41.0.0 as a small level; see the last section.

## 1. The scene tree: one file per group

Every line in an `items.level.json` file is one object, and every object except `MissionGroup` names its group in `__parent`. A `SimGroup` line makes the game load the file of the same name one folder down, so each group needs its own folder and file. Never wrap a file in `[...]`.

`levels/my_map/main/items.level.json`:
```json
{"name":"MissionGroup","class":"SimGroup","enabled":"1"}
```

`levels/my_map/main/MissionGroup/items.level.json`:
```json
{"name":"PlayerDropPoints","class":"SimGroup","__parent":"MissionGroup","enabled":"1"}
{"name":"Level_objects","class":"SimGroup","__parent":"MissionGroup"}
```

`levels/my_map/main/MissionGroup/PlayerDropPoints/items.level.json`:
```json
{"name":"spawn_default","class":"SpawnSphere","__parent":"PlayerDropPoints","dataBlock":"SpawnSphereMarker","position":[0,0,100.5],"rotationMatrix":[1,0,0,0,1,0,0,0,1],"radius":5}
```

`levels/my_map/main/MissionGroup/Level_objects/items.level.json`:
```json
{"name":"theLevelInfo","class":"LevelInfo","__parent":"Level_objects","canvasClearColor":"black","visibleDistance":2000,"globalEnviromentMap":"BNG_Sky_02_cubemap"}
{"name":"theForest","class":"Forest","__parent":"Level_objects","lodReflectScalar":2}
{"name":"garage_01","class":"TSStatic","__parent":"Level_objects","position":[14,22,100],"rotationMatrix":[1,0,0,0,1,0,0,0,1],"scale":[1,1,1],"shapeName":"/levels/my_map/art/shapes/garage_01.dae"}
```

Without `__parent`, the game still creates the object but logs an error for each one ("object has no parent, putting it into MissionGroup"). A `SpawnSphere` without `dataBlock` logs "no datablock on shape"; every official spawn sphere uses `SpawnSphereMarker`. A `LevelInfo` without `globalEnviromentMap` (spelled that way) logs an error when a vehicle spawns and falls back to `BNG_Sky_02_cubemap`. Name `spawn_default` in `info.json` as `defaultSpawnPointName`; see [[Level Folder Anatomy & info.json]].

The `TSStatic` line leaves out `collisionType`, as most official `TSStatic` objects do. Where official level and prefab files in game 0.40.6.0 set it, the value is `Visible Mesh Final` or `None` ([[What Official Content Uses (game 0.40.6.0)]]). Leaving it out presumably gives the default collision mesh. The docs list `"Collision Mesh"` as the recommended setting and it is fine to write it; official level files simply never do.

Object names share one namespace with material names. A `GroundPlane` and a material both called `my_ground` clash, and the object is not created.

## 2. `MeshRoad` object with 8 values per node (one line in a group's file)
```json
{"name":"bridge_deck_01","class":"MeshRoad","__parent":"Level_objects","topMaterial":"road_asphalt","bottomMaterial":"road_concrete","sideMaterial":"road_concrete","textureLength":8,"breakAngle":3,"widthSubdivisions":2,"nodes":[[0,0,105,8,0.6,0,0,1],[40,0,105,8,0.6,0,0,1],[80,5,106,8,0.6,0,0,1]]}
```

No official level in 0.40.6.0 or 0.41.0.0 contains a `MeshRoad`; see [[DecalRoad vs MeshRoad]]. Define the three materials in your level, or use material names your level already has.

## 3. Manual AI segment (`levels/my_map/map.json`)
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

The segment's nodes are waypoint objects in the scene tree; the radius is the waypoint's scale:
```json
{"name":"bridge_wp_1","class":"BeamNGWaypoint","__parent":"Level_objects","position":[0,0,105],"scale":[8,8,8]}
{"name":"bridge_wp_2","class":"BeamNGWaypoint","__parent":"Level_objects","position":[40,0,105],"scale":[8,8,8]}
```

## 4. Placed forest instances (`levels/my_map/forest/pine_large.forest4.json`)
```json
{"ctxid":0,"type":"pine_large","pos":[25.4,-18.2,100.1],"rotationMatrix":[1,0,0,0,1,0,0,0,1],"scale":1.0}
{"ctxid":0,"type":"pine_large","pos":[31.0,-24.6,100.4],"rotationMatrix":[0,-1,0,1,0,0,0,0,1],"scale":0.88}
```

`type` must name a forest item defined in the level, or the game skips the line ("unable to find forest data block"). Official levels define their items in `levels/<name>/art/forest/managedItemData.json`:
```json
{
  "pine_large": {
    "name": "pine_large",
    "internalName": "pine_large",
    "class": "TSForestItemData",
    "shapeFile": "/levels/my_map/art/shapes/trees/pine_large.dae",
    "mass": 30,
    "rigidity": 50,
    "windScale": 0.4
  }
}
```

## Loaded in game 0.41.0.0

`scripts/test_level_starter_ingame.py` builds a level from the code blocks on this page, with a shared game shape in place of the garage and tree models and a `GroundPlane` as the floor, starts it and spawns a Covet. On 2026-12-19 every object above existed, the car stood at `spawn_default`, both waypoints were in the AI road map and both forest instances were placed. The only log lines were warnings that the level has no license plate design of its own, which the game handles by using the default one.

The earlier version of these snippets put every object in one `main/items.level.json` without `__parent`, a `SpawnSphere` without `dataBlock` and forest lines without a defined item. In the game that level never finished loading.

<!-- beamgraph:sources:start -->

---

## Sources & verification status

Checked claim by claim on 2026-12-12: 1 contradicted, 10 confirmed. Anything not listed here has not been checked yet. Full table: [[Verification Ledger]].

**Contradicted**

- Starter SpawnSphere / TSStatic lines include rotationMatrix, collisionType 'Collision Mesh' ([official docs](https://documentation.beamng.com/modding/levels/level_formats/items/) § Examples). **Correction:** The starter snippets no longer set collisionType. Official levels never write 'Collision Mesh' (it is presumably the default); only 'Visible Mesh Final' or 'None' appear. Writing 'Collision Mesh', the docs' recommended value, is fine too.

**Confirmed**

- Forest object line uses lodReflectScalar (example value 2) ([official docs](https://documentation.beamng.com/modding/levels/level_classes/forest/) § Fields)
- Starter MeshRoad line keys topMaterial/bottomMaterial/sideMaterial/textureLength/breakAngle/widthSubdivisions/nodes(8) ([official docs](https://documentation.beamng.com/modding/levels/level_classes/meshroad/) § Fields)
- Starter map.json segment with drivability 1 and autoJunction false ([official docs](https://documentation.beamng.com/modding/levels/level_formats/map/) § Segment fields)
- An items.level.json object without __parent is still created, and the game logs an error for it (game install: scripts/test_level_starter_ingame.py, level bgstarter_map, game 0.41.0.0, 2026-12-19). Measured: Log: engine::Sim::createObject 'object has no parent, putting it into MissionGroup' once per object without __parent.
- A SimGroup line makes the game load items.level.json from the folder of the same name one level down (game install: scripts/test_level_starter_ingame.py, level bgstarter_map, game 0.41.0.0, 2026-12-19). Measured: With SimGroups Environment and Buildings in main/items.level.json the log shows 'Unable to deserialize file /levels/bgstarter_map/main/Buildings/items.level.json: Path not found'.
- A SpawnSphere without dataBlock logs an error; official spawn spheres use SpawnSphereMarker (game install: scripts/test_level_starter_ingame.py, level bgstarter_map, game 0.41.0.0, 2026-12-19). Measured: Log: 'ShapeBase::onAdd - no datablock on shape ... SpawnSphere (spawn_default)'. Official levels: dataBlock set on all 111 SpawnSphere objects, value SpawnSphereMarker in those read.
- A forest4 line whose type names no TSForestItemData defined in the level is skipped (game install: scripts/test_level_starter_ingame.py, level bgstarter_map, game 0.41.0.0, 2026-12-19). Measured: Log: 'unable to find forest data block: pine_large, ignored'. With a TSForestItemData pine_large in art/forest/managedItemData.json both instances were placed (getItems returned 2).
- An object and a material with the same name clash and the object is not created (game install: scripts/test_level_starter_ingame.py, level bgstarter_map, game 0.41.0.0, 2026-12-19). Measured: Log: 'There is another object in /levels/bgstarter_map/main.materials.json with either an identical name bgstarter_ground ... expected classname: GroundPlane'.
- BeamNGWaypoint objects named in a map.json segment appear as nodes in the AI road map (game install: scripts/test_level_starter_ingame.py, level bgstarter_map, game 0.41.0.0, 2026-12-19). Measured: map.getMap().nodes had bridge_wp_1 and bridge_wp_2 after loading.
- A LevelInfo without globalEnviromentMap logs an error when a vehicle spawns and falls back to BNG_Sky_02_cubemap (game install: scripts/test_level_starter_ingame.py, level bgstarter_map, game 0.41.0.0, 2026-12-19). Measured: Log: 'LevelInfo dont have defined globalEnviromentMap for vehicle's static reflections' then 'Using $defaultLevelEnviromentMap: BNG_Sky_02_cubemap'.

<!-- beamgraph:sources:end -->
