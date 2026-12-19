---
type: file-format
system: levels
file: /levels/<name>/main/items.level.json
connects_from:
  - "[[Mod Folder Anatomy & VFS]]"
  - "[[index]]"
connects_to:
  - "[[Terrain Materials & Groundmodels]]"
  - "[[DecalRoad vs MeshRoad]]"
  - "[[Navigation Map (map.json)]]"
  - "[[TSStatic & Forest System]]"
  - "[[Level Audio (SFX & Audio Ribbons)]]"
  - "[[Level Folder Anatomy & info.json]]"
  - "[[Terrain & Heightmap Import]]"
---

# Level Structure & `items.level.json`

<!-- beamgraph:status:start -->
> [!success] Checked: 10 statements, last on 2026-12-12
> 8 confirmed, 2 corrected after the check. 1 of them measured in a game install. Details in [[#Sources & verification status|the list at the end]].
<!-- beamgraph:status:end -->

See also: [[Level Folder Anatomy & info.json]] (folder layout, full `info.json` keys, `.link` files, packaging).

Every BeamNG level mounts under `/levels/<levelname>/`. Its scene hierarchy is stored as line-delimited JSON in `items.level.json`, next to the binary terrain file and the instanced forest files.

## Main level files

| File / Path | Role |
| :--- | :--- |
| `info.json` | The level selector card (`title`, `description`, `previews`, `size`, `spawnPoints` pointing to `SpawnSphere` names). |
| `main/items.level.json` | The root of the scene tree. In official levels it holds only the `MissionGroup` `SimGroup`; the objects (`TerrainBlock`, `Forest`, `TimeOfDay`, `ScatterSky`, `SpawnSphere`, `TSStatic`, `DecalRoad`, `SFXEmitter` and so on) sit in group files below it. Official 0.40.6.0 levels contain no class named `Sky` (they use `ScatterSky`, plus one `SkyBox`) and no `MeshRoad`. |
| `main/<GroupName>/items.level.json` | A subfolder file, loaded automatically (and recursively) whenever the parent file has a `SimGroup` with exactly that `name`. |
| `<name>.ter` & `<name>.terrain.json` | The binary `.ter` holds the heightmap, layer map and material names (`TerrainBlock.terrainFile` points at it). `.terrain.json` is only a metadata companion; the engine reads the `.ter` ([[Terrain Materials & Groundmodels]]). |
| `map.json` | Optional manual AI navigation graph segments ([[Navigation Map (map.json)]]). |
| `forest/*.forest4.json` | Placed vegetation and scatter instances, one per line ([[TSStatic & Forest System]]). |

## Line-delimited JSON format

Never wrap `items.level.json` in a JSON array `[...]`. Each line must be exactly one standalone, valid JSON object with a valid `"class"` field (and, for most objects, a `"name"`), and no trailing commas:

```json
{"class":"SimGroup","name":"Buildings","__parent":"MissionGroup"}
{"class":"TSStatic","name":"garage_01","__parent":"Buildings","position":[12.5,-40.0,100.2],"rotationMatrix":[1,0,0,0,1,0,0,0,1],"scale":[1,1,1],"shapeName":"/levels/my_map/art/shapes/garage_01.dae"}
{"class":"SpawnSphere","name":"spawn_default","__parent":"PlayerDropPoints","dataBlock":"SpawnSphereMarker","position":[0,0,100.5],"radius":5}
```

These lines come from different files: each object goes in the file of the group it names in `__parent`. The full layout, as loaded in game 0.41.0.0, is in [[Starter - Level Snippets]].

- A `SimGroup` line like `{"class":"SimGroup","name":"Buildings"}` tells BeamNG to look for `Buildings/items.level.json` next to the current file and load all objects in it. That file can declare its own groups in turn. If the file is missing, the game logs "Unable to deserialize file ... Path not found".
- Every object except `MissionGroup` names its group in `__parent`. In game 0.41.0.0 an object without it is still created, with a logged error ("object has no parent, putting it into MissionGroup").
- The spawn name is your choice. Use the same name as `defaultSpawnPointName` in `info.json`; [[Level Folder Anatomy & info.json]] uses `spawns_default`, the name the guide suggests.
- The console logs malformed JSON lines and skips them. Validate line by line after any scripted batch edit.

<!-- beamgraph:sources:start -->

---

## Sources & verification status

Checked claim by claim on 2026-12-12: 2 partly right, 8 confirmed. Anything not listed here has not been checked yet. Full table: [[Verification Ledger]].

**Partly right**

- Each line must have a "class" field ([official docs](https://documentation.beamng.com/modding/levels/level_formats/items/) § Required fields). **Correction:** Each object needs a valid "class" and (for most objects) a "name".
- Terrain is stored as <name>.ter + <name>.terrain.json (heightmap + painted material layers) ([official docs](https://documentation.beamng.com/modding/levels/level_formats/terrain/) § .ter / .terrain.json). **Correction:** The .ter holds heightmap, layer map and material names; .terrain.json is metadata only (engine reads the .ter). TerrainBlock.terrainFile points at the .ter.

**Confirmed**

- items.level.json is line-delimited JSON: one standalone JSON object per line, never wrapped in [...], no trailing commas ([official docs](https://documentation.beamng.com/modding/levels/level_formats/items/) § Format)
- Root scene lives in main/items.level.json; a SimGroup line named X causes <dir>/X/items.level.json to be loaded recursively ([official docs](https://documentation.beamng.com/modding/levels/level_formats/items/) § SimGroup / folder loading)
- Malformed JSON lines are logged in the console and skipped ([official docs](https://documentation.beamng.com/modding/levels/level_formats/items/) § Error handling)
- Transform keys: position [x,y,z], rotationMatrix 9 values, scale [x,y,z] ([official docs](https://documentation.beamng.com/modding/levels/level_formats/items/) § Transform fields)
- info.json holds title, description, previews, size, and spawnPoints pointing to SpawnSphere names ([official docs](https://documentation.beamng.com/modding/levels/level_formats/info/) § Common fields / spawnPoints)
- map.json is an optional manual AI navigation graph file at level root ([official docs](https://documentation.beamng.com/modding/levels/level_formats/map/) § Overview)
- forest/*.forest4.json holds line-delimited placed vegetation instances ([official docs](https://documentation.beamng.com/modding/levels/level_formats/forest/) § .forest4.json)
- items.level.json is one JSON object per line, never wrapped in an array (game install: content/levels/*.zip, 1,275 items.level.json files). Measured: 152,004 object lines in 21 official levels: none wrapped in an array, none failing to parse.

<!-- beamgraph:sources:end -->
