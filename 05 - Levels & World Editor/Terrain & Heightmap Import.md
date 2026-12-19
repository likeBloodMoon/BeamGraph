---
type: reference
system: levels
researched: 2026-12-14
connects_to:
  - "[[Level Folder Anatomy & info.json]]"
  - "[[main.materials.json (PBR 1.5)]]"
  - "[[Terrain Materials & Groundmodels]]"
  - "[[Level Structure & items.level.json]]"
  - "[[What Official Content Uses (game 0.40.6.0)]]"
---
# Terrain & Heightmap Import

<!-- beamgraph:status:start -->
> [!success] Checked: 22 statements, last on 2026-12-14
> 19 confirmed, 3 corrected after the check. Details in [[#Sources & verification status|the list at the end]].
<!-- beamgraph:status:end -->

> Researched 2026-12-14 · Game version in sources: terrain file version 9; docs last modified Jun 2026 (site shows 0.40.2.0). Inline markers like [S1] point to the Sources list at the end of this note.


The ground of a BeamNG map is one `TerrainBlock` built from a 16-bit grayscale heightmap, painted with terrain materials that each map to a ground model (surface physics). Use this note when importing a heightmap (including real-world elevation data), choosing size and height values, setting up terrain materials, or reading/writing `.ter` files from a tool. Level layout is in [[Level Folder Anatomy & info.json]].

## Heightmap import

- Use a 16-bit grayscale PNG; 8-bit sources cause banding and resampling causes artifacts [S1][S2].
- Import happens in the World Editor's Terrain tools via the "Import terrain" icon. Fields: terrain name (keep `theTerrain`), Meters per Pixel, Max Height (meters), the heightmap image, optional hole map and texture maps, then an XY position, then Import [S1].
- The binary format page says imported terrain dimensions must be a power of two between 128 and 8192 [S3]. Section 2 only says to pick a resolution that suits the world size [S1].
- World units are meters, Z up [S1][S2].

## Main TerrainBlock fields

- `squareSize`: meters per height sample (the import's "Meters per Pixel") [S1][S4].
- `maxHeight`: total height range in meters [S1][S4].
- `position`: the block's lower-left corner [S1].
- `terrainFile` (the `.ter`), `minimapImage`, `materialTextureSet`, `castShadows` [S4].
- `baseTexSize`, `lightMapSize`, `screenError` are legacy; `lightMapSize` does nothing with deferred lighting [S1][S4].
- Do not add a `scale` field; size comes from `squareSize`, `maxHeight` and the heightmap [S4].
- Changing `position`, `squareSize` or `maxHeight` after building the map misaligns roads, forests, waypoints and spawns [S4].
- In official levels (game 0.40.6.0), `terrainFile` is on all 16 TerrainBlocks and `maxHeight`/`materialTextureSet` on 15, but `squareSize` is written on only 4. A parser must handle a missing `squareSize` (the default then applies). Counts: [[What Official Content Uses (game 0.40.6.0)]].

World size math (follows from the definitions above): width in meters = heightmap pixels x `squareSize`. A 2048 px map at 1 m/px is about 2 km across.

## Files on disk

- `theTerrain.ter`, `theTerrain.terrain.json`, and `theTerrain.terrainheightmap.png` (written on save) in the level folder; terrain materials and textures in `art/terrains` [S1].
- Hole map `theTerrain_holemap.png`; per-layer exports `theTerrain_layerMap_*.png` [S1].

## .ter binary format (version 9)

Little-endian, read in order [S3]:
1. `version` u8
2. `size` u32 (square grid width)
3. heightmap: `size*size` u16 values
4. layer map: `size*size` u8 material indices; 255 = hole (no render, no collision)
5. `materialCount` u32
6. material names (strings), resolved via `TerrainMaterial::findOrCreate`

- Meters = stored value x (`maxHeight` / 65536) [S3].
- Files with a higher version than the engine supports fail to load; v7+ use the modern loader [S3].
- Up to 254 materials [S3].
- `.terrain.json` is companion metadata (`version`, `datafile`, `heightmapImage`, `size`, `materials`, ...). The engine reads the `.ter`; its `binaryFormat` string is descriptive only and may mention legacy fields [S3].

## Terrain materials and layers

- Terrain materials are separate from object materials (see [[main.materials.json (PBR 1.5)]]) [S1].
- Each terrain material combines Base (whole-map, satellite-like; 0.5k-4k), Macro (mid/far variation) and Detail (close range) textures; PNG source; usual path `YourMap/art/terrains` [S1].
- Texture pixel sizes come from the `TerrainMaterialTextureSet`; all textures in one slot must match that size, which need not match the heightmap [S1].
- Typical values from the guide: macro mapping scale 60 to 80 m, detail 2 to 8 m, detail near strength 0.2 to 0.3 with far 0 [S1].
- Upgrading an old terrain to v1.5 materials is one-way; classic assignments are lost and must be re-authored [S1].
- Painting: Terrain Painter window lists the level's materials; double-click opens the Terrain Material Editor [S5]. Keep the number of layers manageable [S1].
- Holes (caves, tunnels): paint with the hole brush / "Clear Terrain" sculpt mode or import a hole map [S1][S5].
- Sculpt modes include Raise, Lower, Smooth, Smooth Slope, Noise, Flatten, Set Height, plus Align with Mesh and Subtract Mesh [S5].

## Surface physics (ground models)

- Driving behaviour comes from each terrain material's `groundmodelName`, not from the height textures [S1][S6].
- Ground models are defined in `/art/groundmodels.json` and can be added/overridden per level in `levels/<levelName>/groundModels/*.json`; names are uppercased on load [S6].
- The Terrain Editor page instead says the material *name* must match a ground model name or alias, and warns not to edit the game's `groundmodels.json` [S5]. The install settles this for current content: all 191 official `TerrainMaterial` entries in game 0.40.6.0 set `groundmodelName`, while only 99 have a `name` key ([[What Official Content Uses (game 0.40.6.0)]]). Set `groundmodelName`. The name-matching rule on the editor page is probably older behaviour.

## Real-world elevation data

- Official: the Terrain And Road Importer (documented in the BeamNG.tech section) imports a 16-bit uncompressed grayscale PNG (1 px = 1 m, values 0 to 65535 scaled to a chosen prominence) plus a JSON road list, terraforms the terrain under the roads and creates Decal Roads. It recommends the 2048x2048 Tech Ground map. The page suggests sourcing roads from OpenStreetMap yourself [S7].
- Road Architect can terraform terrain to roads and, on BeamNG.tech only, import OpenDRIVE (.xodr) [S8][S9]. Its own terrain session PNGs must be 1-channel, 16-bit, uncompressed [S9].
- Community (forum, 2022 to 2023): one workflow uses Blender's BlenderGIS add-on with SRTM 30 m data, renders a top-down mist pass, inverts and converts it to a heightmap and imports it; the author reported scale and height were not 1:1. Replies say 8192x8192 imports, recommend uncompressed 16-bit export to avoid spikes, and a light blur against stair-stepping [S10].

## Common mistakes

- 8-bit or resampled heightmaps cause banding [S1][S2][S11].
- Terrain materials look wrong after import: check layer maps and the texture set [S11].
- Road Architect terraforming on banked bends can make roads bumpy, possibly due to ~1 m/px resolution [S12].

## For AI agents

- Before writing a heightmap: 16-bit single-channel PNG, square, no compression. Prefer a power of two from 128 to 8192: the binary format page asks for it, but it is unconfirmed whether the 0.40 importer enforces it.
- Report the implied world size (`pixels * squareSize`) and vertical resolution (`maxHeight/65536` m per step) to the user.
- When parsing `.ter`: follow the documented v9 layout, not the `binaryFormat` text in `.terrain.json`.
- Check each terrain material's `groundmodelName` exists in `/art/groundmodels.json` or the level's `groundModels/` folder.
- Never edit the game's own `groundmodels.json`; add level files instead.

## Unconfirmed

- Whether the in-editor importer in 0.40 still enforces power-of-two sizes: only the format page states it [S3].
- Whether Terrain And Road Importer is available in BeamNG.drive or only BeamNG.tech: page sits in the tech docs but does not say [S7].

## Sources
- [S1] Terrain, heightmaps, materials, and water (§2): https://documentation.beamng.com/modding/levels/level_creation/section2/ (official)
- [S2] Overview and requirements (§1): https://documentation.beamng.com/modding/levels/level_creation/section1/ (official)
- [S3] Terrain Files (.ter and .terrain.json): https://documentation.beamng.com/modding/levels/level_formats/terrain/ (official)
- [S4] TerrainBlock: https://documentation.beamng.com/modding/levels/level_classes/terrainblock/ (official)
- [S5] Terrain Editor: https://documentation.beamng.com/world_editor/tools/terrain_editor/ (official)
- [S6] Ground Models (groundmodels.json): https://documentation.beamng.com/modding/levels/level_formats/groundmodels/ (official)
- [S7] Terrain And Road Importer: https://documentation.beamng.com/beamng_tech/tools/terrainandroadimporter/ (official)
- [S8] Road Architect: Introduction: https://documentation.beamng.com/world_editor/tools/road_architect/introduction/ (official)
- [S9] Road Architect: Disk Options: https://documentation.beamng.com/world_editor/tools/road_architect/disk_options/ (official)
- [S10] Map making help: BlenderGIS to heightmap (forum thread): https://beamng.com/goto/post?id=1436880 (community)
- [S11] Troubleshooting FAQ (§12): https://documentation.beamng.com/modding/levels/level_creation/section12/ (official)
- [S12] Road Architect: Terraforming: https://documentation.beamng.com/world_editor/tools/road_architect/terraforming/ (official)

<!-- beamgraph:sources:start -->

---

## Sources & verification status

Checked claim by claim on 2026-12-14: 3 partly right, 19 confirmed. Anything not listed here has not been checked yet. Full table: [[Verification Ledger]].

**Partly right**

- Imported terrain sizes must be a power of two between 128 and 8192. ([official docs](https://documentation.beamng.com/modding/levels/level_formats/terrain/))
- Terrain Editor page says material name must match a ground model name or alias. ([official docs](https://documentation.beamng.com/world_editor/tools/terrain_editor/))
- Community reports 8192x8192 heightmaps import and uncompressed 16-bit avoids spikes. ([community](https://beamng.com/goto/post?id=1436880))

**Confirmed**

- Heightmaps must be 16-bit grayscale PNG; 8-bit causes banding. ([official docs](https://documentation.beamng.com/modding/levels/level_creation/section2/))
- The heightmap import dialog asks for terrain name, Meters per Pixel, Max Height, image and position. ([official docs](https://documentation.beamng.com/modding/levels/level_creation/section2/))
- squareSize is meters per height sample and maxHeight the height range in meters. ([official docs](https://documentation.beamng.com/modding/levels/level_classes/terrainblock/))
- TerrainBlock position is the lower-left corner of the block. ([official docs](https://documentation.beamng.com/modding/levels/level_creation/section2/))
- TerrainBlock must not get a scale field; changing squareSize/maxHeight/position later misaligns content. ([official docs](https://documentation.beamng.com/modding/levels/level_classes/terrainblock/))
- lightMapSize has no effect under deferred lighting. ([official docs](https://documentation.beamng.com/modding/levels/level_creation/section2/))
- The current .ter version is 9 with layout version u8, size u32, u16 heights, u8 layer map, material count and names. ([official docs](https://documentation.beamng.com/modding/levels/level_formats/terrain/))
- Height in meters = stored value * maxHeight / 65536. ([official docs](https://documentation.beamng.com/modding/levels/level_formats/terrain/))
- Layer map value 255 marks a hole without render or collision; up to 254 materials. ([official docs](https://documentation.beamng.com/modding/levels/level_formats/terrain/))
- The engine reads .ter; .terrain.json is companion metadata and its binaryFormat string is descriptive only. ([official docs](https://documentation.beamng.com/modding/levels/level_formats/terrain/))
- Terrain files are theTerrain.ter, theTerrain.terrain.json and theTerrain.terrainheightmap.png; materials in art/terrains. ([official docs](https://documentation.beamng.com/modding/levels/level_creation/section2/))
- Terrain materials use Base, Macro and Detail textures sized by TerrainMaterialTextureSet. ([official docs](https://documentation.beamng.com/modding/levels/level_creation/section2/))
- Upgrading terrain to v1.5 materials is one-way and loses classic assignments. ([official docs](https://documentation.beamng.com/modding/levels/level_creation/section2/))
- Terrain material groundmodelName sets driving physics. ([official docs](https://documentation.beamng.com/modding/levels/level_formats/groundmodels/))
- Ground model names are uppercased on load. ([official docs](https://documentation.beamng.com/modding/levels/level_formats/groundmodels/))
- Terrain And Road Importer takes a 16-bit uncompressed PNG (1 px = 1 m) and a JSON road list and creates Decal Roads. ([official docs](https://documentation.beamng.com/beamng_tech/tools/terrainandroadimporter/))
- Road Architect OpenDRIVE import/export is BeamNG.tech only. ([official docs](https://documentation.beamng.com/world_editor/tools/road_architect/disk_options/))
- Community workflow: BlenderGIS SRTM data rendered to a heightmap; scale was not 1:1. ([community](https://beamng.com/goto/post?id=1436880))
- Road Architect terraforming can make banked roads bumpy, possibly due to ~1 m/px terrain. ([official docs](https://documentation.beamng.com/world_editor/tools/road_architect/terraforming/))

<!-- beamgraph:sources:end -->
