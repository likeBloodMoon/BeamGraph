---
type: reference
system: levels
researched: 2026-12-14
connects_to:
  - "[[Level Folder Anatomy & info.json]]"
  - "[[TSStatic & Forest System]]"
  - "[[Sky, Atmosphere & Lighting (v0.39+)]]"
  - "[[Level Structure & items.level.json]]"
  - "[[What Official Content Uses (game 0.40.6.0)]]"
---
# World Editor Basics, Scene Objects & Lighting

<!-- beamgraph:status:start -->
> [!success] Checked: 18 statements, last on 2026-12-14
> 15 confirmed, 3 corrected after the check. Details in [[#Sources & verification status|the list at the end]].
<!-- beamgraph:status:end -->

> Researched 2026-12-14 · Game version in sources: sky/lights model since 0.39; docs last modified 2021 to 2026 (site shows 0.40.2.0). Inline markers like [S1] point to the Sources list at the end of this note.


The World Editor is BeamNG's in-game tool for building and changing levels. This note covers opening and saving, the main edit modes, and the scene objects most maps need: static meshes (`TSStatic`), prefabs, forest vegetation, and the sky/time-of-day/fog objects. Use it when placing props, painting trees, setting up lighting, or reading those objects in `items.level.json` ([[Level Folder Anatomy & info.json]]).

## Opening, layout and saving

- `F11` toggles the editor; `Ctrl+F11` opens a safe mode that loads only core editor extensions [S1].
- Top toolbar menus: File (open, load, save level), Edit (incl. Editor Preferences), Camera, Object, View, Window (all tools), Help [S1].
- Edit options: toggle driving in the editor, world/local gizmo, grid snap, rotate snap, terrain snap [S1].
- Edit modes: Object Select, Create Object, Camera Path, Decal, Forest, Mesh Road, Particle, River, Decal Road, Terrain Tools; each lists its shortcuts in the bottom bar. Camera speed and Time Of Day sliders sit on the far right [S1].
- Ctrl+click a field or slider to type a value [S1].
- Saving (BeamNG staff, 2020): a level is a folder; use "Save Level". Edits to a shipped map are saved under the user folder's `levels/<name>/`, only changed files are written, and they override the originals; delete them to restore the default [S2]. The File menu in game 0.40.6.0 and 0.41.0.0 has New Level (`Ctrl+N`), Open Level (`Ctrl+O`) and Save Level (`Ctrl+S`); Save Level As is commented out in `lua/ge/extensions/editor/mainMenu.lua` (see [[Level Folder Anatomy & info.json]]).
- Windows include Scene Tree, Inspector, Asset Browser, Material Editor, Level Validator, Sites Editor, Vehicle Groups Manager [S3].
- Level Validator: "Find issues with the level" lists floating objects/forest items, duplicates and material errors [S4].

## Scene Tree and groups

- Right-click menu: Clone, Delete, Hide/Show, Lock/Unlock, Put Into New Group, Pack Into Prefab, Inspect in new Window, Move Selection at Camera [S5].
- New objects are created next to the current Scene Tree selection, or at the root if nothing is selected [S6].

## TSStatic (static meshes)

- Main fields: `shapeName` (path to .dae/.cdae/.dts), `position`, `rotationMatrix`, `scale`, `collisionType` (None, Bounds, Collision Mesh, Visible Mesh, Visible Mesh Final), `decalType`, `useInstanceRenderData` + `instanceColor`/`instanceColor1`/`instanceColor2`, `meshCulling`, `forceDetail` (-1 = auto LOD) [S7].
- In official levels (game 0.40.6.0) `collisionType` is written on few objects, and only as `Visible Mesh Final` or `None`; leave it out to keep the default collision mesh. Details in [[TSStatic & Forest System]].
- The level guide calls Collada `.dae` the only supported format for static meshes you author: Z-up, meters, apply transforms [S8]. The TSStatic page also lists `.cdae` and `.dts` as values `shapeName` accepts [S7].
- LOD naming: suffix `_L<number>` (pixel threshold); collision mesh `Colmesh-1` (the same page writes it as `Colmesh_<meshname>-1` and says only the `Colmesh-1` part is required, the mesh name in between is arbitrary); the last LOD should use material `lod_vertcol` [S9].
- Typical folders: `art/shapes/meshes`, `art/textures`, `art/prefabs` [S9].

## Prefabs

- Formats `.prefab` and `.prefab.json`; the editor page recommends `.prefab` [S10]. Sources disagree in practice: official levels in game 0.40.6.0 ship 146 `*.prefab.json` files ([[What Official Content Uses (game 0.40.6.0)]]). Both formats load. Either is fine; pick one and keep it consistent.
- Create: select the objects, use Put Into New Group, then right-click the group and choose Pack Prefab (grouping first avoids a position offset). Unpack to edit, re-pack to save the prefab file; packed prefabs are saved with the level [S10].
- Load: in the Asset Browser, right-click the file and choose Spawn Prefab at Origin [S10].

## Forest (vegetation)

- Forest Editor tools: Select Item, Paint, Erase, Erase Selected, Snap to Terrain, Size, Density [S11].
- Meshes tab defines item types (`shapeFile`, `collidable`, `radius`, wind values). The Forest Editor page describes `radius` as spacing used during placement; the forest file format page does not list it for `ForestItemData`; Brushes hold one mesh (Brush Entity) or many (Brush Group) with `probability`, `scaleMin`/`scaleMax`, `slopeMin`/`slopeMax`, `elevationMax`, sink settings [S11].
- Files: item types in `art/forest/managedItemData.json`, placements in `forest/*.forest4.json`; the formats are covered in [[TSStatic & Forest System]] [S12].
- `type` must match an `internalName`, or the placement cannot resolve [S12].
- Legacy: `managedItemData.cs` used only if the JSON is missing; `*.forest` / `*.forest.json` are deprecated [S12]. The Forest Editor page still names `managedItemData.cs` and `main.forestbrushes.json` and says not to edit them by hand [S11]; the format index names the brush file `.forestbrushes4.json` [S13]. The install settles this: official levels in 0.40.6.0 have 17 `managedItemData.json`, 17 `*.forestbrushes4.json`, 7 older `*.forestbrushes.json` and 3 `*.forest.json` files ([[What Official Content Uses (game 0.40.6.0)]]). Write `managedItemData.json` and `*.forestbrushes4.json`.
- Keep species and density limited for frame rate; trees need correct pivots and LODs [S14].

## Sky, time of day and fog

- Typical minimum per outdoor level: one `TimeOfDay`, one `ScatterSky`, one `CloudLayer`, one `LevelInfo`, grouped e.g. as `sky_and_sun` [S15].
- `TimeOfDay` does not draw anything itself: the `core_celestial` runtime pushes sun/moon/stars into `ScatterSky` [S16].
- Time runs from 0 to 1, starting at local noon: 0 = noon, 0.25 = 18:00, 0.5 = midnight, 0.75 = 06:00. Use `startTime` in level files; also `play`, `dayLength` (real seconds per day), `latitude`, `longitude`, `year`/`month`/`day`, `utcOffset`, `dstRule`, `celestialProfile` [S16][S17].
- Since 0.39, `ScatterSky` uses a physical atmosphere (`atmoRayleighScattering`, `atmoMieScattering`, `atmoSunIrradiance`, ...) plus `skyBrightness`, `exposure`, and night-sky star/moon/Milky Way fields; sun position is runtime-driven, not a fixed value [S15][S17].
- `CloudLayer`: `coverage`, `windSpeed`, `windDirection`, `altitudeKm` [S15].
- Official levels (game 0.40.6.0) write none of the `atmo*` fields on `ScatterSky`; they still carry older fields: `mieScattering` and `ambientScale` on all 19, `*GradientFile` keys on 17. `CloudLayer` uses `height` (20 of 22) far more than `altitudeKm` (1) ([[What Official Content Uses (game 0.40.6.0)]]). When the `atmo*` fields are missing, the defaults or the sky profile probably apply (an inference, not documented).
- `LevelInfo` (name it `theLevelInfo`, keep only one): `visibleDistance`, `nearClip`, `fogDensity`, `fogAtmosphereHeight`, `gravity` (default -9.80665), `globalEnviromentMap` (spelling as-is), `soundAmbience` [S18].
- Lights: `PointLight`/`SpotLight` with `intensity` + `intensityUnit` (lm or cd); since 0.39 inverse-square falloff, `brightness` is legacy [S19].
- Lighting docs index: PBL intro, Auto Exposure, Tone Mapping, Ambient Lighting, Lights and shadows, Sky/Atmosphere/Night Sky, Lighting Quality, Reflections [S20].

## Common mistakes

- Several `LevelInfo` objects: tools may read the wrong one; gravity only applies from the one named `theLevelInfo` [S18].
- Forest `type` that has no matching `internalName` [S12].
- Over-dense forests cause FPS drops [S14][S21].
- Editing a shipped map and expecting a new map: saves go to the user folder as overrides [S2].

## For AI agents

- In the template, sky objects usually live in `main/MissionGroup/level_objects/sky_and_sun/items.level.json` [S22]. Check the user's level before adding duplicates.
- Validate `.forest4.json` line by line; collect every `type` and diff against `internalName`s in `managedItemData.json`.
- Use `startTime` (0 to 1, 0 = noon), never wall-clock hours.
- For new lights write `intensity` + `intensityUnit`, not `brightness`.
- For TSStatic, check that the `shapeName` file exists in the mod or game (`.dae` or `.cdae`).

## Sources
- [S1] World Editor Overview: https://documentation.beamng.com/world_editor/overview/ (official)
- [S2] How do I save in the World Editor? (BeamNG Team reply): https://beamng.com/threads/how-do-i-save-in-the-world-editor.69094 (staff-post)
- [S3] World Editor Windows: https://documentation.beamng.com/world_editor/windows/ (official)
- [S4] Level Validator: https://documentation.beamng.com/world_editor/windows/level_validator/ (official)
- [S5] Scene Tree: https://documentation.beamng.com/world_editor/windows/scenetree/ (official)
- [S6] Create Object: https://documentation.beamng.com/world_editor/tools/create_object/ (official)
- [S7] TSStatic: https://documentation.beamng.com/modding/levels/level_classes/tsstatic/ (official)
- [S8] Overview and requirements (§1): https://documentation.beamng.com/modding/levels/level_creation/section1/ (official)
- [S9] Props, buildings, and prefabs (§5): https://documentation.beamng.com/modding/levels/level_creation/section5/ (official)
- [S10] Prefabs (World Editor): https://documentation.beamng.com/world_editor/tools/prefabs/ (official)
- [S11] Forest Editor: https://documentation.beamng.com/world_editor/tools/forest_editor/ (official)
- [S12] Forest Data (.forest4.json) and managedItemData.json: https://documentation.beamng.com/modding/levels/level_formats/forest/ (official)
- [S13] Level File Formats index: https://documentation.beamng.com/modding/levels/level_formats/ (official)
- [S14] Vegetation (§4): https://documentation.beamng.com/modding/levels/level_creation/section4/ (official)
- [S15] Sky and Weather: https://documentation.beamng.com/modding/levels/level_classes/skyweather/ (official)
- [S16] TimeOfDay: https://documentation.beamng.com/modding/levels/level_classes/tod/ (official)
- [S17] Sky, Atmosphere, and Night Sky: https://documentation.beamng.com/modding/lighting/sky/ (official)
- [S18] LevelInfo: https://documentation.beamng.com/modding/levels/level_classes/levelinfo/ (official)
- [S19] Atmosphere and lighting (§7): https://documentation.beamng.com/modding/levels/level_creation/section7/ (official)
- [S20] Lighting index: https://documentation.beamng.com/modding/lighting/ (official)
- [S21] Troubleshooting FAQ (§12): https://documentation.beamng.com/modding/levels/level_creation/section12/ (official)
- [S22] Atmosphere and lighting (§7), data location: https://documentation.beamng.com/modding/levels/level_creation/section7/ (official)

<!-- beamgraph:sources:start -->

---

## Sources & verification status

Checked claim by claim on 2026-12-14: 3 partly right, 15 confirmed. Anything not listed here has not been checked yet. Full table: [[Verification Ledger]].

**Partly right**

- Collada .dae is the only supported static mesh format. ([official docs](https://documentation.beamng.com/modding/levels/level_creation/section1/)). **Correction:** Level guide §1.7 says this for authored static meshes, but the TSStatic page (https://documentation.beamng.com/modding/levels/level_classes/tsstatic/) lists .cdae and .dts as shapeName values too.
- LOD suffix _L<number>, collision Colmesh_<name>-1, last LOD material lod_vertcol. ([official docs](https://documentation.beamng.com/modding/levels/level_creation/section5/)). **Correction:** Same §5 page says the required convention is limited to 'Colmesh-1' and the mesh name is arbitrary; the export guide names it 'Colmesh-1' (https://documentation.beamng.com/modding/levels/level_creation/section5/, /modding/levels/export_dae/).
- Forest Editor page still names managedItemData.cs and main.forestbrushes.json. ([official docs](https://documentation.beamng.com/world_editor/tools/forest_editor/))

**Confirmed**

- F11 toggles the World Editor; Ctrl+F11 opens safe mode. ([official docs](https://documentation.beamng.com/world_editor/overview/))
- Editor edit modes include Decal Road, Mesh Road, Forest, River and Terrain Tools. ([official docs](https://documentation.beamng.com/world_editor/overview/))
- Level Validator finds floating objects, duplicates and material errors. ([official docs](https://documentation.beamng.com/world_editor/windows/level_validator/))
- TSStatic shapeName points to a .dae, .cdae or .dts; collisionType chooses collision data. ([official docs](https://documentation.beamng.com/modding/levels/level_classes/tsstatic/))
- Prefabs use .prefab or .prefab.json; create via Put Into New Group then Pack Prefab. ([official docs](https://documentation.beamng.com/world_editor/tools/prefabs/))
- managedItemData.json defines forest item types with internalName and shapeFile. ([official docs](https://documentation.beamng.com/modding/levels/level_formats/forest/))
- .forest4.json is line-delimited with type, pos, rotationMatrix and a single scale. ([official docs](https://documentation.beamng.com/modding/levels/level_formats/forest/))
- managedItemData.cs is a legacy fallback; .forest/.forest.json are deprecated. ([official docs](https://documentation.beamng.com/modding/levels/level_formats/forest/))
- TimeOfDay does not render; core_celestial pushes data into ScatterSky. ([official docs](https://documentation.beamng.com/modding/levels/level_classes/tod/))
- TimeOfDay time 0 = noon, 0.25 = 18:00, 0.5 = midnight, 0.75 = 06:00. ([official docs](https://documentation.beamng.com/modding/levels/level_classes/tod/))
- Since 0.39 ScatterSky uses physical atmosphere fields; sun position is runtime-driven. ([official docs](https://documentation.beamng.com/modding/lighting/sky/))
- Typical outdoor minimum: one TimeOfDay, ScatterSky, CloudLayer and LevelInfo. ([official docs](https://documentation.beamng.com/modding/levels/level_classes/skyweather/))
- Keep one LevelInfo named theLevelInfo; gravity applies only from that name. ([official docs](https://documentation.beamng.com/modding/levels/level_classes/levelinfo/))
- Since 0.39 lights use inverse-square falloff; use intensity+intensityUnit, brightness is legacy. ([official docs](https://documentation.beamng.com/modding/levels/level_creation/section7/))
- Template keeps sky objects in main/MissionGroup/level_objects/sky_and_sun/items.level.json. ([official docs](https://documentation.beamng.com/modding/levels/level_creation/section7/))

<!-- beamgraph:sources:end -->
