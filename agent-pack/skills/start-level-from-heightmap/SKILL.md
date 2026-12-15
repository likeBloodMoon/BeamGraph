---
name: start-level-from-heightmap
description: Start a new BeamNG.drive map from a heightmap (including real-world elevation data): level folder, terrain import, ground materials, first roads and a spawn point.
---

# Skill: Start a level from a heightmap

Paths: `python scripts/...` commands, `_ref/` and note paths such as `07 - Golden Starters/...` are relative to the BeamGraph checkout. From a mod repo, run them as `python "<BeamGraph>/scripts/..."` and read the notes from that folder; ask the user for its path once (`BG-INSTALL-007`).

Read first: `05 - Levels & World Editor/Level Folder Anatomy & info.json.md`, `Terrain & Heightmap Import.md`, `Terrain Materials & Groundmodels.md` and `Roads, AI Navgraph & Traffic Data.md`.

## Steps
1. Prepare the heightmap: a 16-bit single-channel PNG, square, power of two (the `.ter` format page gives 128 to 8192). Height in metres = pixel value x maxHeight / 65536. Note the real width in metres so you can set the square size.
2. Create the level folder `levels/<name>/` as described in the anatomy note. The official docs do not say whether 0.40 has a "New Level" menu, so check with the user. Open the level in the World Editor (F11) and import the heightmap with the terrain tools. Do not scale the TerrainBlock afterwards.
3. Ground: every terrain material sets `groundmodelName` (all official terrain materials do). Custom ground models go in `levels/<name>/groundModels/`, never in the game's own files.
4. Roads: DecalRoads with `drivability > 0` become part of the AI road network. Set `autoJunction` to false on overpasses and tunnels.
5. Spawn and info: add a `SpawnSphere`, then `info.json` with `title`, `description`, `authors`, `previews` and `defaultDate` (all official levels have them) and a `defaultSpawnPointName` matching the SpawnSphere's name.
6. Save often. Scene files are line-delimited JSON (`items.level.json`, one object per line).

## Done when
- `python scripts/lint_mod.py <mod>` reports no `[LEVEL ...]` errors and no wrapped `items.level.json`.
- The map loads from the menu with its preview and spawns the car on the ground (ask the user to confirm).
