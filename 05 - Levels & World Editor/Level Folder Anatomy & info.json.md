---
type: reference
system: levels
researched: 2026-12-14
connects_to:
  - "[[Mod Folder Anatomy & VFS]]"
  - "[[Roads, AI Navgraph & Traffic Data]]"
  - "[[World Editor Basics, Scene Objects & Lighting]]"
  - "[[main.materials.json (PBR 1.5)]]"
  - "[[Level Structure & items.level.json]]"
  - "[[Terrain Materials & Groundmodels]]"
  - "[[Sites, Signals & Level Decals]]"
  - "[[What Official Content Uses (game 0.40.6.0)]]"
---
# Level Folder Anatomy & info.json

<!-- beamgraph:status:start -->
> [!success] Checked: 22 statements, last on 2026-12-14
> 21 confirmed, 1 corrected after the check. 1 of them measured in a game install. Details in [[#Sources & verification status|the list at the end]].
<!-- beamgraph:status:end -->

> Researched 2026-12-14 · Game version in sources: docs pages last modified June to July 2026 (site shows 0.40.2.0 patch notes); assets/ folder since 0.37. Inline markers like [S1] point to the Sources list at the end of this note.


A level (map) is a folder of files under `levels/<name>/`. Use this note when you start a new map, package one as a mod, or debug a level that does not show up in the level selector or loads with missing textures. It lists the files that must exist, what `info.json` controls, how the scene tree is split across `items.level.json` files, and how the shared `assets/` folder and `.link` files work. See [[Mod Folder Anatomy & VFS]] for how mod zips overlay the game files in general.

## Folder layout

- The official guide lists, under `/levels/YourMap/`: `info.json` (metadata, required), `preview.png` (required), `level.json` (level configuration; §1 does not call it required, and no official level in game 0.41.0.0 has one), `main/` (scene object files), `art/` (level-specific meshes, textures, materials, prefabs) and `source/` (your editable originals, never packaged) [S1]. Materials live in `main.materials.json` files [S1] (see [[main.materials.json (PBR 1.5)]]).
- Other common contents: `forest/` (vegetation placements), the terrain files `theTerrain.ter` / `theTerrain.terrain.json`, and `art/terrains`, `art/roads`, `art/decals`, `art/forest`, `art/shapes/...`, `art/prefabs` [S3][S4][S5].
- Naming: use lowercase_with_underscores and never write absolute paths like `C:\...` into level data [S1].
- Optional gameplay data sits in the same folder: `map.json` (navgraph fixes), `signals.json`, `*.sites.json`, `facilities/*.facilities.json`, `*.vehGroup.json`, `triggers.json`, and feature folders such as `buslines/`, `dragstrips/`, `driftSpots/`, `crawls/`, `quickrace/`, `camPaths/`, and legacy `scenarios/` [S6]. Missions live outside the level, at `gameplay/missions/<levelName>/<missionType>/<missionName>/` [S6]. More in [[Roads, AI Navgraph & Traffic Data]].
- A level can add or override ground models with `levels/<levelName>/groundModels/*.json`; these merge after the common `/art/groundmodels.json` [S11].

## The scene tree: main/ and items.level.json

- The World Editor saves scene objects to `main/items.level.json` [S9].
- The line format (one JSON object per line, transform keys, `SimGroup` names that load a same-named subfolder) is covered in [[Level Structure & items.level.json]] [S2].
- The official template keeps sky objects at `main/MissionGroup/level_objects/sky_and_sun/items.level.json` [S7].
- The TerrainBlock docs show a `__parent` key naming the parent group, usually `MissionGroup` [S8].

## info.json (level metadata)

The level selector, the big map and the spawn menu read this file.

Documented keys [S10]:
- Text: `title`, `description` (usually translation IDs), `authors`, `features`, `suitablefor`, `roads`, `biome`, `country`, `region`.
- `size`: approximate `[width, height]` in meters.
- `previews`: array of image paths relative to the level folder; the first is the main thumbnail.
- `defaultSpawnPointName`: name of the default spawn object.
- `spawnPoints[]`: each has `objectname` (the scene object, usually a SpawnSphere), `translationId`, `description`, `preview` (or `previews`), optional `logbookEntry`.
- `minimap[]`: tiles with `file`, `size`, `offset`.
- `roadRules`: `rightHandDrive` (true = drive on the left) and `turnOnRed`, both default false.
- `localUnits`: display units, for example `gasoline` and `diesel`.
- `supportsTraffic`, `supportsTimeOfDay` (both default true), `defaultDate` (`year`/`month`/`day`), `isAuxiliary`.
- `hidden` is deprecated in favour of `isAuxiliary`; the loader maps it and logs a warning [S10].
- Official levels in game 0.40.6.0 also use keys the docs page does not list: `multiseat` (15 of 21 levels), `flowgraphs` (2), `disableQuickraceTimeOfDay` (1), `bigMapProperties` (1). The docs do not explain them. Counts: [[What Official Content Uses (game 0.40.6.0)]].

A minimal example (written for this note, not taken from the docs):

```json
{
  "title": "My Test Map",
  "authors": "your_name",
  "size": [1024, 1024],
  "previews": ["my_map_preview.jpg"],
  "defaultSpawnPointName": "spawns_default",
  "spawnPoints": [
    {"objectname": "spawns_default", "translationId": "Default spawn", "preview": "my_map_preview.jpg"}
  ],
  "roadRules": {"rightHandDrive": false}
}
```

## Spawn points

- Spawns are `SpawnSphere` objects; `info.json` references them by name through `defaultSpawnPointName` and `spawnPoints[].objectname` [S1][S12].
- The guide suggests `spawns_default` as the default spawn name [S1].
- The sphere's `rotationMatrix` sets which way the vehicle faces [S12]. If no matching default is found, the level system may create a fallback entry [S12].

## Creating a new level

- The official guide says to start from the "Starter Level template", which comes with a spawn point, basic terrain and terrain materials, default sky/Time of Day, an ocean water plane and empty asset folders [S1]. The docs do not state where the template lives or the exact menu path.
- The guide's first steps: rename the level and confirm it loads, move the default spawn onto drivable ground, save and reload, import one small asset, assign one material, drive and check the log [S1].
- First milestone: loads without errors, one spawn, basic ground, one short road, a few props, daytime lighting, no missing textures [S13].
- Saving edits to a shipped level writes only the changed files to the user folder under the level's name, and those load in place of the originals (staff post, 2020) [S14]. See [[World Editor Basics, Scene Objects & Lighting]].

## Shared assets/ folder and .link files

- Since 0.37, many textures shared between maps live in a central `assets/` folder; static meshes had not been migrated yet at that time [S15].
- Old level paths keep working through `.link` files: a JSON file named `<original file>.link` (e.g. `brick.dds.link`) whose `path` key points to the real file. The VFS loads the real file if one exists, otherwise follows the link [S16].
- `type` may be `normal`, `migrated` or `removed`; `assetUuid` and `assetVersion` are documented as not implemented yet [S16].
- JSON assets such as material files should stay inside the level folder [S16]. A real file at the same path as a link wins [S16].

## Packaging as a mod

- The zip root must contain `levels/your_map/...` directly; `your_map.zip/your_map/levels/...` is wrong [S17].
- Leave out `source/`, Blender/Photoshop/Substance projects, caches and editor backups [S17].
- Test by moving the unpacked working folder away, installing only the zip, clearing the cache and checking the log [S17].

## Common mistakes

- Spawn listed in `info.json` but its SpawnSphere is missing or renamed: spawn selection breaks [S12][S17].
- `main.materials.json` points outside the level, so textures are missing once zipped [S17].
- `.dae` / `.cdae` meshes not included in the zip [S17].
- Level not in the selector: check `info.json` and folder layout [S18].
- Wrapping `items.level.json` in a JSON array [S2].

## For AI agents

- Path: `levels/<name>/info.json`, `levels/<name>/main/items.level.json` (+ per-group subfolders), `levels/<name>/art/`, `levels/<name>/forest/`.
- `items.level.json` and `*.forest4.json` are NDJSON: validate line by line, never as one JSON document.
- Cross-check every `spawnPoints[].objectname` and `defaultSpawnPointName` against a `SpawnSphere` `name` in the scene files.
- Grep for `C:\`, `D:\`, `/source`, `/temp` in all level JSON before packaging.
- Do not rename spawn, waypoint or site names without updating every reference.
- Section 1 names `info.json` and `preview.png` as required metadata. It also lists a `level.json` (level configuration) without calling it required, and no other page documents it. No official level in game 0.41.0.0 has a root `level.json`; three (`autotest`, `garage_v2`, `johnson_valley`) still carry `main.level.json`, the older single-file scene tree (a nested `SimGroup` with `childs`), which `main/items.level.json` replaced. Do not create either for a new level.

## Unconfirmed

- Where the "Starter Level template" is, its exact name, and whether the current editor has a "new level" menu item: the official pages checked for this note do not say. A community reply (2024, not staff) says "Save As" no longer exists and suggests copying a level folder and renaming references with a community tool [S19]. The game 0.40.6.0 install agrees: the World Editor File menu (`lua/ge/extensions/editor/mainMenu.lua`) has New Level, Open Level and Save Level, and the "Save Level As" item is commented out with a note that it is disabled until asset paths can be rewritten.
- Recommended pixel size of `preview.png`: section 10 says "recommended resolution" without a number [S17].

## Sources
- [S1] Overview and requirements (Level Creation §1): https://documentation.beamng.com/modding/levels/level_creation/section1/ (official)
- [S2] Level Object Files (items.level.json): https://documentation.beamng.com/modding/levels/level_formats/items/ (official)
- [S3] Terrain, heightmaps, materials, and water (§2): https://documentation.beamng.com/modding/levels/level_creation/section2/ (official)
- [S4] Roads and drivable surfaces (§3): https://documentation.beamng.com/modding/levels/level_creation/section3/ (official)
- [S5] Props, buildings, and prefabs (§5): https://documentation.beamng.com/modding/levels/level_creation/section5/ (official)
- [S6] Level Gameplay Data: https://documentation.beamng.com/modding/levels/gameplay_data/ (official)
- [S7] Atmosphere and lighting (§7): https://documentation.beamng.com/modding/levels/level_creation/section7/ (official)
- [S8] TerrainBlock: https://documentation.beamng.com/modding/levels/level_classes/terrainblock/ (official)
- [S9] References and glossary (§13): https://documentation.beamng.com/modding/levels/level_creation/section13/ (official)
- [S10] Level Metadata (info.json): https://documentation.beamng.com/modding/levels/level_formats/info/ (official)
- [S11] Ground Models (groundmodels.json): https://documentation.beamng.com/modding/levels/level_formats/groundmodels/ (official)
- [S12] SpawnSphere: https://documentation.beamng.com/modding/levels/level_classes/spawn/ (official)
- [S13] Level Creation (index): https://documentation.beamng.com/modding/levels/level_creation/ (official)
- [S14] How do I save in the World Editor? (reply by BeamNG Team member): https://beamng.com/threads/how-do-i-save-in-the-world-editor.69094 (staff-post)
- [S15] Introducing assets/ folder: https://documentation.beamng.com/modding/levels/assets/ (official)
- [S16] Link Files: https://documentation.beamng.com/modding/file_formats/link_files/ (official)
- [S17] Packaging and publishing (§10): https://documentation.beamng.com/modding/levels/level_creation/section10/ (official)
- [S18] Troubleshooting FAQ (§12): https://documentation.beamng.com/modding/levels/level_creation/section12/ (official)
- [S19] No "Save as" option? (forum thread): https://beamng.com/threads/no-save-as-option.101244 (community)

<!-- beamgraph:sources:start -->

---

## Sources & verification status

Checked claim by claim on 2026-12-14: 1 partly right, 21 confirmed. Anything not listed here has not been checked yet. Full table: [[Verification Ledger]].

**Partly right**

- A level folder contains info.json, preview.png, level.json, main/, art/ and an unpackaged source/ folder. ([official docs](https://documentation.beamng.com/modding/levels/level_creation/section1/)). **Correction:** Section 1 names info.json and preview.png as required metadata. It also lists a level.json (level configuration) without calling it required, and no other page documents it. Check a vanilla level before creating one.

**Confirmed**

- Level files and folders should use lowercase_with_underscores and no absolute paths. ([official docs](https://documentation.beamng.com/modding/levels/level_creation/section1/))
- items.level.json is line-delimited JSON with one object per line and no surrounding array. ([official docs](https://documentation.beamng.com/modding/levels/level_formats/items/))
- A SimGroup whose name matches a subfolder makes the loader read that subfolder's items.level.json. ([official docs](https://documentation.beamng.com/modding/levels/level_formats/items/))
- items.level.json objects use class, name, position, rotationMatrix and scale keys plus class-specific keys. ([official docs](https://documentation.beamng.com/modding/levels/level_formats/items/))
- info.json previews is an array of paths relative to the level folder; the first is the main thumbnail. ([official docs](https://documentation.beamng.com/modding/levels/level_formats/info/))
- info.json spawnPoints entries reference scene objects through objectname. ([official docs](https://documentation.beamng.com/modding/levels/level_formats/info/))
- roadRules.rightHandDrive true means left-side traffic; default false. ([official docs](https://documentation.beamng.com/modding/levels/level_formats/info/))
- supportsTraffic and supportsTimeOfDay default to true. ([official docs](https://documentation.beamng.com/modding/levels/level_formats/info/))
- The info.json key hidden is deprecated and replaced by isAuxiliary. ([official docs](https://documentation.beamng.com/modding/levels/level_formats/info/))
- SpawnSphere rotationMatrix sets the direction spawned vehicles face. ([official docs](https://documentation.beamng.com/modding/levels/level_classes/spawn/))
- If defaultSpawnPointName matches no object, the level system may create a fallback default spawn. ([official docs](https://documentation.beamng.com/modding/levels/level_classes/spawn/))
- Docs recommend starting a new level from the Starter Level template. ([official docs](https://documentation.beamng.com/modding/levels/level_creation/section1/))
- Saving a shipped level writes only changed files to the user folder, overriding the originals. ([BeamNG staff (forum)](https://beamng.com/threads/how-do-i-save-in-the-world-editor.69094))
- A community member says Save As no longer exists and suggests copying and renaming a level folder. (game install: lua/ge/extensions/editor/mainMenu.lua fileMenu). Measured: File menu has New/Open/Save Level; 'Save Level As' is commented out, disabled until asset paths can be rewritten.
- Since 0.37 shared textures moved to a central assets/ folder; static meshes not yet migrated. ([official docs](https://documentation.beamng.com/modding/levels/assets/))
- A .link file is JSON named after the original file plus .link, with a path key to the real file. ([official docs](https://documentation.beamng.com/modding/file_formats/link_files/))
- The VFS prefers a real file over a .link file at the same path. ([official docs](https://documentation.beamng.com/modding/file_formats/link_files/))
- A level zip must have levels/<name>/ at its root, not wrapped in another folder. ([official docs](https://documentation.beamng.com/modding/levels/level_creation/section10/))
- Packages should exclude source/, authoring files, caches and editor backups. ([official docs](https://documentation.beamng.com/modding/levels/level_creation/section10/))
- Levels can add or override ground models via levels/<levelName>/groundModels/*.json. ([official docs](https://documentation.beamng.com/modding/levels/level_formats/groundmodels/))
- Missions live at gameplay/missions/<levelName>/<missionType>/<missionName>/. ([official docs](https://documentation.beamng.com/modding/levels/gameplay_data/))

<!-- beamgraph:sources:end -->
