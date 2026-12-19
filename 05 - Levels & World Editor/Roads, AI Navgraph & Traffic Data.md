---
type: reference
system: levels
researched: 2026-12-14
connects_to:
  - "[[Level Folder Anatomy & info.json]]"
  - "[[DecalRoad vs MeshRoad]]"
  - "[[Navigation Map (map.json)]]"
  - "[[Sites, Signals & Level Decals]]"
  - "[[What Official Content Uses (game 0.40.6.0)]]"
---
# Roads, AI Navgraph & Traffic Data

<!-- beamgraph:status:start -->
> [!success] Checked: 23 statements, last on 2026-12-14
> 22 confirmed, 1 corrected after the check. Details in [[#Sources & verification status|the list at the end]].
<!-- beamgraph:status:end -->

> Researched 2026-12-14 · Game version in sources: not stated per page (docs site shows 0.40.2.0; Road Architect page last modified Oct 2024). Inline markers like [S1] point to the Sources list at the end of this note.


Roads in a BeamNG map are something to see and drive on, and they also tell the AI where it may drive. Visual roads are usually `DecalRoad` (projected onto terrain) or `MeshRoad` (real geometry). The AI uses a navigation graph ("navgraph") built from DecalRoads with positive drivability, `BeamNGWaypoint` objects and optional `map.json` fixes. Traffic also needs vehicle groups and level settings. Use this note when adding roads, when AI traffic ignores or misuses roads, or when setting up traffic vehicles. Folder layout is in [[Level Folder Anatomy & info.json]].

## Road types

- DecalRoad projects surfaces, lines and edges onto terrain; suits most roads [S1].
- MeshRoad is a spline of rectangular mesh segments with real thickness, used for bridges, overpasses and complex sections [S1][S2].
- Decals add markings, cracks and patches [S1].
- Road Architect builds procedural road networks with profiles, junctions, terraforming, and props such as barriers, lights and signs [S3].
- Spline tools (Road/Mesh/Decal/Assembly Spline, Master Spline) and a Drive Path Editor also exist in the World Editor tool list [S4].

## DecalRoad: placing and main fields

- In the Decal Road Editor, hold ALT and left-click to place nodes; release ALT to finish. A new road may stay invisible until you set a Material in the Inspector [S5].
- Fields: `material`, `nodes` (each `[x, y, z, width]`), `textureLength` (meters per texture repeat), `renderPriority`, `zBias`/`decalBias`, `distanceFade`, `startEndFade`, `overObjects` (project onto meshes, needed for bridges), spline settings `improvedSpline`, `smoothness`, `detail`, `looped`, legacy `breakAngle` [S6].
- `renderPriority` layering: lower values draw on top. The editor page says so directly ("lower values means higher priority") [S5], and the class page's "rendered in descending renderPriority order" means the same, since the lowest value is drawn last [S6]. Only the class page's example numbers (asphalt `10`, line `20`) conflict. Confirm in game with two overlapping roads (see [[DecalRoad vs MeshRoad]]).
- Same `renderPriority` on stacked roads causes z-fighting [S1].

## DecalRoad: AI / navigation fields

- `drivability`: `-1` = not in the AI map (visual only); `1` normal road; `0.5` rough/dirt; `0` very poor, generally avoided. Must be above 0 for traffic to use it [S6]. The editor page gives the range 0 to 1, and -1 to exclude [S5].
- `oneWay` (direction follows node order) and `flipDirection` [S6].
- `autoLanes`, or manual `lanesLeft`/`lanesRight`, interpreted with `roadRules.rightHandDrive` from `info.json` [S6].
- `gatedRoad`: private/restricted; traffic does not spawn there but AI can still drive it [S5][S6].
- `autoJunction`: auto-connect crossings; turn off for overpasses, tunnels and close parallel roads [S6].
- `useSubdivisions`: smoother navgraph on curves [S5][S6]. `hiddenInNavi`: hide in navigation display [S6].
- Editor toolbar option "Only AI Roads" limits selection to roads with drivability [S5].
- In official levels (game 0.40.6.0), only 4,226 of 44,513 DecalRoads write `drivability`, and `autoJunction` is set on 236 DecalRoads but in no `map.json` segment ([[What Official Content Uses (game 0.40.6.0)]]). Most roads are visual decals that leave the field at its default.

## MeshRoad

- Node layout and material fields are in [[DecalRoad vs MeshRoad]]; the editor uses the same ALT+click workflow [S2].
- Keep collision continuous over bridges. If curves look angular, lower `breakAngle` or add nodes [S1][S7].
- No `MeshRoad` object occurs in any official level of game 0.40.6.0, so its behaviour rests on the docs ([[What Official Content Uses (game 0.40.6.0)]]).

## Road Architect

- Open the World Editor (F11) and click the Road Architect mode button; "Add a new spline road", then click to place nodes [S8].
- Edit Mode and Render Mode: only Render Mode generates meshes, decals, the collision mesh and navigation graph so roads are drivable and usable by AI traffic [S3][S8].
- Road classes Urban, Highway, Dirt; cross-class links need transition pieces [S3].
- Sessions save as a `.json` network plus a 16-bit 1-channel terrain `.png`, and load only on the map they were made on. OpenDRIVE `.xodr` import/export is BeamNG.tech only and work in progress [S9].

## The navgraph

- Built from `BeamNGWaypoint` objects, DecalRoads with drivability > 0, and `map.json` segments [S10].
- `map.json` (optional, `levels/<levelName>/map.json`) adds manual connections; its segment fields are listed in [[Navigation Map (map.json)]] [S10]. `nodes` may be an array or a range string like `"a_1-a_10"`, and may name `BeamNGWaypoint` objects, nodes generated from DecalRoads, or other nav nodes [S10].
- Every node a segment names must exist or the segment fails [S10].
- After loading, the engine merges nodes, resolves junctions and simplifies, so the runtime graph differs from the file [S10].
- `BeamNGWaypoint`: `name` is what `map.json` refers to; `scale` acts as radius (keep uniform); `excludeFromMap: true` hides it from the AI map, which mission-only waypoints should use [S11].
- After editing roads, waypoints or `map.json`, reload the navgraph [S12].

A minimal `map.json` example (written for this note, not taken from the docs):

```json
{
  "segments": {
    "tunnel_link": {"nodes": "tun_1-tun_4", "drivability": 1, "oneWay": false}
  }
}
```

## Traffic and vehicle groups

- Traffic setup spans several files. It combines `info.json` (`supportsTraffic`, `roadRules`), drivable roads/waypoints, `map.json`, sites parking data, `signals.json` and vehicle groups [S12][S13].
- `*.vehGroup.json` lists which vehicles may spawn, not where. Locations: shared `vehicleGroups/**/*.vehGroup.json`, per level `levels/<levelName>/*.vehGroup.json` (commonly `traffic.vehGroup.json`, `police.vehGroup.json`), per mission `.../custom.vehGroup.json` [S14].
- Keys: `type` (`custom` for hand-made), `name`, `tags`, `data` (array of `{model, config, paintName}`); keep unknown fields [S14].
- The Vehicle Groups Manager window (Windows > Gameplay) saves all groups to `<user folder>/settings/editor/vehicleGroups.json`; File > Export writes a single group file [S15].
- Traffic Manager tool: lights it creates are obeyed by AI; signs it places are not [S16].

## Spawn points

- `SpawnSphere` objects named in `info.json`; rotate the sphere to set facing; give clearance and avoid steep slopes [S17].

## Common mistakes

- Road invisible after creation: no material assigned [S5].
- AI ignores a road: `drivability` is -1 or 0 [S6].
- AI drives the wrong way on a one-way: use `flipDirection` [S6].
- Bridges/overpasses joined to the road below: disable `autoJunction` [S6].
- Renamed waypoint breaks `map.json` segments [S10][S11].

## For AI agents

- Check `drivability > 0` on every road meant for traffic, and that `info.json` `supportsTraffic` is not false.
- Validate that every `map.json` node name matches a `BeamNGWaypoint` with `excludeFromMap` false, or another existing nav node [S10][S11].
- Put level traffic pools in `levels/<name>/traffic.vehGroup.json`; `model`/`config` must exist in the user's install (check `vehicles/<model>/`).
- Do not hand-edit Road Architect session JSON on a different map.

## Unconfirmed

- How DecalRoad `drivability` numerically weights against `map.json` segments: the map.json page does not say [S10].

## Sources
- [S1] Roads and drivable surfaces (§3): https://documentation.beamng.com/modding/levels/level_creation/section3/ (official)
- [S2] Meshroad Editor: https://documentation.beamng.com/world_editor/tools/meshroad_editor/ (official)
- [S3] Road Architect: Introduction: https://documentation.beamng.com/world_editor/tools/road_architect/introduction/ (official)
- [S4] World Editor Tools index: https://documentation.beamng.com/world_editor/tools/ (official)
- [S5] Decal Road Editor: https://documentation.beamng.com/world_editor/tools/decalroad_editor/ (official)
- [S6] DecalRoad (class): https://documentation.beamng.com/modding/levels/level_classes/decalorad/ (official)
- [S7] Troubleshooting FAQ (§12): https://documentation.beamng.com/modding/levels/level_creation/section12/ (official)
- [S8] Road Architect: Getting Started: https://documentation.beamng.com/world_editor/tools/road_architect/getting_started/ (official)
- [S9] Road Architect: Disk Options: https://documentation.beamng.com/world_editor/tools/road_architect/disk_options/ (official)
- [S10] Navigation Map (map.json): https://documentation.beamng.com/modding/levels/level_formats/map/ (official)
- [S11] BeamNGWaypoint: https://documentation.beamng.com/modding/levels/level_classes/beamngwaypoint/ (official)
- [S12] Level Gameplay Data: https://documentation.beamng.com/modding/levels/gameplay_data/ (official)
- [S13] Level Metadata (info.json): https://documentation.beamng.com/modding/levels/level_formats/info/ (official)
- [S14] Vehicle Groups (*.vehGroup.json): https://documentation.beamng.com/modding/file_formats/vehicle_groups/ (official)
- [S15] Vehicle Groups Manager: https://documentation.beamng.com/world_editor/windows/vehicle_groups_editor/ (official)
- [S16] Traffic Manager: https://documentation.beamng.com/world_editor/tools/traffic_manager/ (official)
- [S17] SpawnSphere: https://documentation.beamng.com/modding/levels/level_classes/spawn/ (official)

<!-- beamgraph:sources:start -->

---

## Sources & verification status

Checked claim by claim on 2026-12-14: 1 partly right, 22 confirmed. Anything not listed here has not been checked yet. Full table: [[Verification Ledger]].

**Partly right**

- renderPriority semantics are inconsistent between the class page and editor page. ([official docs](https://documentation.beamng.com/modding/levels/level_classes/decalorad/))

**Confirmed**

- DecalRoad projects onto terrain; MeshRoad generates geometry for bridges and complex sections. ([official docs](https://documentation.beamng.com/modding/levels/level_creation/section3/))
- Decal roads are placed with ALT+left click and may be invisible until a material is set. ([official docs](https://documentation.beamng.com/world_editor/tools/decalroad_editor/))
- DecalRoad nodes are [x, y, z, width] entries. ([official docs](https://documentation.beamng.com/modding/levels/level_classes/decalorad/))
- DecalRoad drivability -1 excludes it from the AI map; must be above 0 for traffic. ([official docs](https://documentation.beamng.com/modding/levels/level_classes/decalorad/))
- overObjects lets a DecalRoad project onto static meshes. ([official docs](https://documentation.beamng.com/modding/levels/level_classes/decalorad/))
- autoJunction should be disabled for overpasses, tunnels and close parallel roads. ([official docs](https://documentation.beamng.com/modding/levels/level_classes/decalorad/))
- gatedRoad stops traffic spawning but AI can still drive the road. ([official docs](https://documentation.beamng.com/world_editor/tools/decalroad_editor/))
- lanesLeft/lanesRight are interpreted with roadRules.rightHandDrive. ([official docs](https://documentation.beamng.com/modding/levels/level_classes/decalorad/))
- MeshRoad uses topMaterial, bottomMaterial, sideMaterial and per-node Width/Depth. ([official docs](https://documentation.beamng.com/world_editor/tools/meshroad_editor/))
- Road Architect generates meshes, collision and navgraph only in Render Mode. ([official docs](https://documentation.beamng.com/world_editor/tools/road_architect/introduction/))
- Road Architect sessions are a JSON plus 16-bit terrain PNG, loadable only on the original map. ([official docs](https://documentation.beamng.com/world_editor/tools/road_architect/disk_options/))
- The navgraph combines BeamNGWaypoints, drivable DecalRoads and map.json segments. ([official docs](https://documentation.beamng.com/modding/levels/level_formats/map/))
- map.json top-level key is segments; each segment has nodes and optional drivability, oneWay, speedLimit etc. ([official docs](https://documentation.beamng.com/modding/levels/level_formats/map/))
- map.json speedLimit is in m/s; missing or <=0 is auto-estimated. ([official docs](https://documentation.beamng.com/modding/levels/level_formats/map/))
- A map.json segment fails if any referenced node is missing. ([official docs](https://documentation.beamng.com/modding/levels/level_formats/map/))
- BeamNGWaypoint excludeFromMap true removes it from AI navigation; scale acts as radius. ([official docs](https://documentation.beamng.com/modding/levels/level_classes/beamngwaypoint/))
- Reload the navgraph after editing roads, waypoints or map.json. ([official docs](https://documentation.beamng.com/modding/levels/gameplay_data/))
- vehGroup files list which vehicles may spawn, not where. ([official docs](https://documentation.beamng.com/modding/file_formats/vehicle_groups/))
- Level vehicle groups live at levels/<levelName>/*.vehGroup.json, commonly traffic and police. ([official docs](https://documentation.beamng.com/modding/file_formats/vehicle_groups/))
- vehGroup keys: type, name, tags, data with model, config, paintName. ([official docs](https://documentation.beamng.com/modding/file_formats/vehicle_groups/))
- Vehicle Groups Manager saves all groups to settings/editor/vehicleGroups.json in the user folder. ([official docs](https://documentation.beamng.com/world_editor/windows/vehicle_groups_editor/))
- Traffic Manager lights are obeyed by AI; its signs are not. ([official docs](https://documentation.beamng.com/world_editor/tools/traffic_manager/))

<!-- beamgraph:sources:end -->
