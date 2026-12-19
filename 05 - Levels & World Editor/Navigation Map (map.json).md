---
type: level-system
system: levels
file: /levels/<name>/map.json
connects_from:
  - "[[Level Structure & items.level.json]]"
  - "[[DecalRoad vs MeshRoad]]"
connects_to:
  - "[[Hotkeys & Debug Overlays]]"
  - "[[Roads, AI Navgraph & Traffic Data]]"
---

# Navigation Map (`map.json`)

<!-- beamgraph:status:start -->
> [!success] Checked: 12 statements, last on 2026-12-12
> 7 confirmed, 5 corrected after the check. 2 of them measured in a game install. Details in [[#Sources & verification status|the list at the end]].
<!-- beamgraph:status:end -->

See also: [[Roads, AI Navgraph & Traffic Data]] (how roads, waypoints, vehicle groups and traffic fit together).

`/levels/<levelname>/map.json` is an optional, hand-written navigation graph file. The docs say the navigation map is used by AI, traffic, navigation, route generation and related gameplay systems. A `map.json` adds to that graph where the one generated from `DecalRoad` objects is not enough: bridges, tunnels, multi-level overpasses, private connectors or complex junctions.

## How the navigation graph is built

On level load BeamNG merges three sources automatically:
1. `DecalRoad` objects with `drivability > 0` ([[DecalRoad vs MeshRoad]])
2. `BeamNGWaypoint` objects (unless `excludeFromMap` is set)
3. Manual `segments` declared in `map.json`

> `map.json` has no visual geometry. It only connects existing node names into drivable AI edges: `BeamNGWaypoint` names, nodes generated from `DecalRoad` objects, or other existing navigation nodes.

## Schema and options

```json
{
  "segments": {
    "bridge_span": {
      "nodes": ["Bridge1_A", "Bridge1_B"],
      "drivability": 1
    },
    "tunnel_eastbound": {
      "nodes": ["tunnel_A_1", "tunnel_A_2", "tunnel_A_3"],
      "oneWay": true,
      "flipDirection": false,
      "autoLanes": false,
      "lanesLeft": 1,
      "autoJunction": false,
      "drivability": 1
    }
  }
}
```

- `nodes` can also be a range string such as `"tunnel_A_1-tunnel_A_10"`. Both ends need the same prefix and a numeric suffix.
- `oneWay` and `flipDirection`: by default, travel follows the order of the `nodes` array (`A → B → C`). `"flipDirection": true` reverses the legal direction (`C → B → A`) without reordering the authored nodes.
- `autoJunction: false`: use it on overpasses, tunnels and tight parallel ramps. It stops the graph builder from joining an overpass node to the highway directly underneath. Where the overpass is a `DecalRoad`, set `autoJunction: false` on the road object, as official levels (0.40.6.0) do on 236 roads. For waypoint-only segments in `map.json` there is no road object, so use the documented segment field and check the result with the navgraph debug view ([[Hotkeys & Debug Overlays]]). That official levels never set it in `map.json` does not show the segment field fails.
- `autoLanes`, `lanesLeft`, `lanesRight`: `autoLanes` defaults to `true`, and `lanesLeft`/`lanesRight` are only used when `"autoLanes": false`.
- Other segment fields: `speedLimit` (m/s; `<= 0` = estimated), `type` (e.g. `private`), `gatedRoad`, `hiddenInNavi`.
- `rightHandDrive` is not a `map.json` field. Set it in the level's `info.json` as `"roadRules": {"rightHandDrive": true}`.
- To debug, turn on Navigation Graph Debug in the World Editor (or export the map graph as SVG) and check junction merges, lane directions and drivability colors ([[Hotkeys & Debug Overlays]]).

<!-- beamgraph:sources:start -->

---

## Sources & verification status

Checked claim by claim on 2026-12-12: 1 contradicted, 4 partly right, 7 confirmed. Anything not listed here has not been checked yet. Full table: [[Verification Ledger]].

**Contradicted**

- rightHandDrive is a map.json option adjusting lane-side interpretation ([official docs](https://documentation.beamng.com/modding/levels/level_formats/map/) § rightHandDrive). **Correction:** Move to info.json: "roadRules": {"rightHandDrive": true}.

**Partly right**

- map.json nodes reference existing BeamNGWaypoint or DecalRoad node names ([official docs](https://documentation.beamng.com/modding/levels/level_formats/map/) § Node references). **Correction:** Map format page also allows 'other existing navigation nodes' besides BeamNGWaypoint names and DecalRoad-generated nodes (https://documentation.beamng.com/modding/levels/level_formats/map/).
- lanesLeft is a segment field ([official docs](https://documentation.beamng.com/modding/levels/level_formats/map/) § Segment fields). **Correction:** Example with lanesLeft must also set "autoLanes": false, otherwise lanesLeft is ignored.
- Missing segment fields not covered: speedLimit, autoLanes, type/gatedRoad/hiddenInNavi ([official docs](https://documentation.beamng.com/modding/levels/level_formats/map/) § Segment fields). **Correction:** Add these fields to the schema list.
- map.json segments use autoJunction: false for overpasses (game install: 11 map.json files; DecalRoad objects). Measured: map.json has one top-level key, segments; segment keys are nodes, drivability, oneWay, flipDirection, lanesLeft, speedLimit, gatedRoad, lanesRight. autoJunction is not used in any map.json but is set on 236 DecalRoad objects (autoLanes on 203).. **Correction:** When the overpass is a DecalRoad, set autoJunction: false on the road object (official levels do this on 236 roads). For waypoint-only segments in map.json, use the documented segment field and check the result with navgraph debug drawing.

**Confirmed**

- Navgraph is merged from DecalRoads with drivability>0, BeamNGWaypoints (unless excludeFromMap), and map.json segments ([official docs](https://documentation.beamng.com/modding/levels/level_formats/map/) § Graph sources)
- map.json has top-level 'segments' object keyed by segment name; each has nodes array ([official docs](https://documentation.beamng.com/modding/levels/level_formats/map/) § Structure)
- autoJunction: false prevents welding overpass/tunnel nodes to roads beneath ([official docs](https://documentation.beamng.com/modding/levels/level_formats/map/) § autoJunction)
- oneWay/flipDirection: direction follows nodes order; flipDirection reverses ([official docs](https://documentation.beamng.com/modding/levels/level_formats/map/) § Segment fields)
- drivability in map.json segment ([official docs](https://documentation.beamng.com/modding/levels/level_formats/map/) § Segment fields)
- Debug via navigation graph debug drawing and SVG export ([official docs](https://documentation.beamng.com/modding/levels/level_formats/map/) § Debugging)
- rightHandDrive belongs in info.json roadRules (game install: level info.json files). Measured: roadRules occurs in 3 level info.json files with keys turnOnRed (2) and rightHandDrive (1, automation_test_track).

<!-- beamgraph:sources:end -->
