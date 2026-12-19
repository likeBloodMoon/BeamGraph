---
type: level-system
system: levels
file: "*.ter / art/terrains/main.materials.json / groundmodels.json"
connects_from:
  - "[[Level Structure & items.level.json]]"
connects_to:
  - "[[Texture Suffixes & DDS Cooking]]"
  - "[[Pressure Wheels & Hubs]]"
  - "[[DecalRoad vs MeshRoad]]"
  - "[[Terrain & Heightmap Import]]"
---

# Terrain Materials & Groundmodels

<!-- beamgraph:status:start -->
> [!success] Checked: 14 statements, last on 2026-12-12
> 10 confirmed, 4 corrected after the check. 4 of them measured in a game install. Details in [[#Sources & verification status|the list at the end]].
<!-- beamgraph:status:end -->

See also: [[Terrain & Heightmap Import]] (heightmap import, `.ter` layout, TerrainBlock fields).

A BeamNG terrain links a `TerrainBlock` heightmap (`.ter` + `.terrain.json`) to PBR 1.5 `TerrainMaterial` definitions, and each material binds a painted layer to a physical groundmodel.

## From painted layer to surface physics

```text
items.level.json (TerrainBlock -> my_map.ter)
  └─ Painted Layer Index ─► art/terrains/main.materials.json (class: "TerrainMaterial")
                               ├─ 5 Texture Groups × 3 Scales -> [[Texture Suffixes & DDS Cooking]]
                               └─ "groundmodelName" ──────────► /art/groundmodels.json + levels/<map>/groundModels/*.json
```

## PBR 1.5 `TerrainMaterial` (5 groups × 3 scales)

Current terrain materials sample 5 texture groups (`baseColor`, `normal`, `roughness`, `ao`, `height`) at 3 scales:
- `Base` (`*BaseTex`): world size (often the full terrain width, e.g. `2048` m), for large-scale color variation.
- `Macro` (`*MacroTex`): mid-range tiling (`~30–120` m, typically `60–80` m) that breaks up repetition on hillsides.
- `Detail` (`*DetailTex`): close-range detail right around the tires (`~2–8` m as a starting point).

> The exact JSON key names below are not listed on any official docs page, but all of them occur in the `TerrainMaterial` entries of official levels in game 0.40.6.0 ([[What Official Content Uses (game 0.40.6.0)]]).

```json
{
  "my_map_gravel": {
    "class": "TerrainMaterial",
    "internalName": "my_map_gravel",
    "groundmodelName": "GRAVEL",
    "baseColorBaseTex": "/levels/my_map/art/terrains/t_terrain_base_b.color.png",
    "baseColorBaseTexSize": 2048,
    "baseColorMacroTex": "/levels/my_map/art/terrains/t_gravel_m_b.color.png",
    "baseColorMacroTexSize": 60,
    "baseColorDetailTex": "/levels/my_map/art/terrains/t_gravel_d_b.color.png",
    "baseColorDetailTexSize": 2,
    "normalDetailTex": "/levels/my_map/art/terrains/t_gravel_d_nm.normal.png",
    "roughnessDetailTex": "/levels/my_map/art/terrains/t_gravel_d_r.data.png"
  }
}
```

## Groundmodels (`groundmodels.json` and level overrides)

- Link by `groundmodelName`. The Terrain Editor docs page says to link by naming the material after the ground model, but the format page uses `groundmodelName`, and all 191 official terrain materials in 0.40.6.0 set it. Use `groundmodelName`.
- The common groundmodels live in `BeamNG.drive/gameengine.zip/art/groundmodels.json` (e.g. `ASPHALT_WET`, `GRASS`). The docs do not publish the full list, so check names such as `ASPHALT`, `GRAVEL`, `DIRT`, `MUD`, `SAND`, `ICE`, `SNOW`, `ROCK` in the vanilla file. Never edit `gameengine.zip`.
- For level-specific overrides, put your own JSON files in `levels/<levelname>/groundModels/*.json`. This is the clean way to mod surfaces. BeamNG merges them into the global set at level load: matching names override vanilla surfaces, and all keys and aliases are uppercased internally.
- For soft, deformable surfaces such as mud, sand and snow, use `defaultDepth` (e.g. `0.15` m) together with the fluid parameters. In most cases keep `staticFrictionCoefficient` higher than `slidingFrictionCoefficient`. This is a guideline, not a hard rule; the defaults are `1` and `0.7`.
- Replace the old misspelled keys: `hydrodnamicFriction` becomes `hydrodynamicFriction`, and `flowBehaviourIndex` becomes `flowBehaviorIndex`.
- You can inspect live surface contact in World Editor > Window > Debug > GroundModel Debug (the official docs do not describe this menu path; game 0.40.6.0 registers it there in `lua/ge/extensions/editor/groundModelDebugHelper.lua`) ([[Hotkeys & Debug Overlays]]).


> Checked against game 0.40.6.0: no official level ships a `groundModels/` folder, so the override location rests on the documentation. The shared file is `art/groundmodels.json` inside `gameengine.zip` and uses `hydrodynamicFriction` and `flowBehaviorIndex` (the misspelt forms do not occur). The `TerrainMaterial` key names used by all official levels are listed in [[What Official Content Uses (game 0.40.6.0)]].

<!-- beamgraph:sources:start -->

---

## Sources & verification status

Checked claim by claim on 2026-12-12: 4 partly right, 10 confirmed. Anything not listed here has not been checked yet. Full table: [[Verification Ledger]].

**Partly right**

- Vanilla groundmodels include ASPHALT, ASPHALT_WET, GRAVEL, DIRT, MUD, SAND, ICE, SNOW, GRASS, ROCK ([official docs](https://documentation.beamng.com/world_editor/tools/terrain_editor) § Ground models)
- Keep staticFrictionCoefficient > slidingFrictionCoefficient ([official docs](https://documentation.beamng.com/modding/levels/level_formats/groundmodels/) § Best practices). **Correction:** Soften to a guideline.
- Typical scales: Base = full map (e.g. 2048 m), Macro ~30-80 m, Detail ~1-4 m ([official docs](https://docs.beamng.com/modding/levels/level_creation/section2/) § Scales). **Correction:** Macro 30-120 m (typical 60-80); Detail ~2-8 m.
- Groundmodel keys hydrodynamicFriction / flowBehaviorIndex; level overrides in levels/<name>/groundModels/ (game install: gameengine.zip art/groundmodels.json; level archives). Measured: art/groundmodels.json uses hydrodynamicFriction (32) and flowBehaviorIndex (16); the misspelt forms do not occur. No official level contains a groundModels folder.. **Correction:** Keep the override location as documented; it is not demonstrated by official levels.

**Confirmed**

- Level groundmodel overrides go in levels/<levelname>/groundModels/*.json and merge into the global set (same name overrides) ([official docs](https://documentation.beamng.com/modding/levels/level_formats/groundmodels/) § File locations / merging)
- Names/aliases uppercased internally ([official docs](https://documentation.beamng.com/modding/levels/level_formats/groundmodels/) § Names)
- Old misspelled keys hydrodnamicFriction -> hydrodynamicFriction and flowBehaviourIndex -> flowBehaviorIndex ([official docs](https://documentation.beamng.com/modding/levels/level_formats/groundmodels/) § Legacy misspellings)
- Common groundmodels in gameengine.zip/art/groundmodels.json; never edit it ([official docs](https://documentation.beamng.com/world_editor/tools/terrain_editor) § Ground models)
- Soft surfaces use defaultDepth + fluid parameters ([official docs](https://documentation.beamng.com/modding/levels/level_formats/groundmodels/) § Keys)
- TerrainMaterial uses 5 texture groups (baseColor, normal, roughness, ao, height) x 3 scales (Base, Macro, Detail) ([official docs](https://docs.beamng.com/modding/levels/level_creation/section2/) § Terrain materials)
- TerrainMaterial JSON field names baseColorBaseTex, baseColorBaseTexSize, baseColorMacroTex(Size), baseColorDetailTex(Size), normalDetailTex, roughnessDetailTex (game install: content/levels/*.zip art/terrains/*materials.json, 191 TerrainMaterial entries (earlier measurement in What Official Content Uses)). Measured: baseColorBaseTex 189, baseColorBaseTexSize 186, baseColorMacroTex 189 / Size 143, baseColorDetailTex 189 / Size 47, normalDetailTex 189, roughnessDetailTex 189.
- Terrain materials file is art/terrains/main.materials.json with class TerrainMaterial; groundmodelName binds to a groundmodel ([official docs](https://documentation.beamng.com/modding/levels/level_formats/terrain/) § main.materials.json / groundmodelName)
- Inspect surfaces in World Editor -> Window -> Debug -> GroundModel Debug (game install: lua/ge/extensions/editor/groundModelDebugHelper.lua; editor/mainMenu.lua Window menu). Measured: Menu item 'GroundModel Debug' registered in World Editor Window menu, Debug group.
- TerrainMaterial key names (game install: art/terrains/*materials.json in 21 levels (191 materials)). Measured: Keys follow <map><Scale>Tex with maps baseColor, normal, roughness, ao, height and scales Base, Macro, Detail (e.g. baseColorBaseTex, normalMacroTex, heightDetailTex), plus *TexSize, *Strength, macroDistances, detailDistances, groundmodelName and internalName.

<!-- beamgraph:sources:end -->
