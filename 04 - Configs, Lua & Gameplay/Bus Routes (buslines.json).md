---
type: reference
system: gameplay
researched: 2026-12-14
connects_to:
  - "[[Level Folder Anatomy & info.json]]"
  - "[[Missions & Legacy Scenarios]]"
  - "[[Sites, Signals & Level Decals]]"
  - "[[Triggers2 & Interaction Maps]]"
  - "[[What Official Content Uses (game 0.40.6.0)]]"
---
# Bus Routes (buslines.json)

<!-- beamgraph:status:start -->
> [!success] Checked: 10 statements, last on 2026-12-14
> 8 confirmed, 2 corrected after the check. Details in [[#Sources & verification status|the list at the end]].
<!-- beamgraph:status:end -->

> Researched 2026-12-14 · Game version in sources: not stated (bus page last modified 2025-01-24). Inline markers like [S1] point to the Sources list at the end of this note.


Bus routes let a level offer bus-driver gameplay: the player drives a city bus along a route and stops at marked bus stops. A route is described in a JSON file in the level's `buslines` folder, and each stop is a Lua trigger placed in the World Editor whose name matches an entry in the route's task list. Read this when you add bus routes to a custom map or repair a broken one.

## Files and folders

- Route file: `<levelName>.buslines.json` in a `buslines` folder inside the level folder, e.g. `levels/smallgrid/buslines/` [S1]. The level gameplay-data page also lists `*.buslines.json` under `buslines/` [S2].
- The file name must be unique [S1].
- Official levels in game 0.40.6.0 ship 5 `*.buslines.json` files ([[What Official Content Uses (game 0.40.6.0)]]).
- The bus page writes the folder once as "bus lines" (with a space) in its first step; the path examples and [S2] use `buslines` [S1][S2].
- The page also shows a bus scenario file, `scenarios/bus/bus_level.json`, which selects the default route with `busdriver.routeID` and `busdriver.variance`, loads the `busdriver` extension, and has `radiusMultiplierAI` and `statistics` keys [S1].

## buslines.json structure

Top level [S1]:
- `version`: number (the page uses `1`)
- `routes`: array of route objects

Per route [S1]:
- `routeID`: a number written as a string, e.g. `"101"`
- `variance`: string that tells variants of the same routeID apart
- `direction`: display label (usually one per travel direction)
- `routeColor`: HTML hex colour
- `vehicle`: `model` (`citybus`) and `config` (`base`)
- `tasklist`: array of bus-stop trigger names, no spaces
- `spawnLocation`: `pos` (x, y, z) plus either `rotAngAxisF` (axis x, y, z and angle w in degrees; recommended) or `rot` (quaternion)
- `requiredWaypoints` (optional): waypoint lists that must be passed, with a `failmsg`
- `navhelp` (optional): per-stop waypoint arrays for the navigation arrow
- `previews`: image file names (shown in the example only)

## Placing bus stops (World Editor)

1. In the Scene Tree, create a folder `busstops` under `ScenarioObjectsGroup` [S1].
2. Add a LUA Trigger at each stop, named exactly like its `tasklist` entry [S1]. This is a level trigger object, not the vehicle `triggers2` section ([[Triggers2 & Interaction Maps]]). Official level files in 0.40.6.0 contain no class named after a Lua trigger; the trigger classes found are `BeamNGTrigger` (170) and `BeamNGEnvTrigger` (1) ([[What Official Content Uses (game 0.40.6.0)]]). So the editor's LUA Trigger is probably saved as `BeamNGTrigger`; check in your install.
3. Scale the box: X = vehicle width, Y = vehicle length, extend slightly below ground [S1].
4. Set TriggerType `Box`, TriggerMode `Contains`, TriggerTestType `Bounding box`, TickPeriod `1000` [S1].
5. Add dynamic fields `type` = `busstop` and `stopName` = the display name [S1].
6. For `spawnLocation`, place the vehicle and copy its transform from the Inspector [S1].

## Relation to missions

The gameplay-data page lists `busMode` among mission type folders [S2] (see [[Missions & Legacy Scenarios]]), while the bus page describes the scenario + `busdriver` extension setup [S1]. The docs do not explain how the two relate; check a stock level in the user's install.

## Common mistakes

- Trailing commas: the documented example contains them, and strict JSON parsers reject them [S1]. (BeamNG's own loader may tolerate them; unconfirmed.)
- `tasklist` names that do not match trigger names exactly, or contain spaces [S1].
- The guidelines misspell the key as `routesID` once; the correct key is `routeID` [S1].

## For AI agents

- Path: `levels/<level>/buslines/<level>.buslines.json` [S1].
- Required route keys to emit: `routeID` (string), `variance`, `direction`, `routeColor`, `vehicle{model,config}`, `tasklist[]`, `spawnLocation{pos, rotAngAxisF|rot}` [S1].
- Each `tasklist` entry needs a matching LUA Trigger with dynamic fields `type=busstop`, `stopName` [S1]. You cannot create these by editing the JSON alone; they live in the level scene.
- Verify: open a stock level's `buslines` folder in the user's install and compare key spelling.

## Sources
- [S1] Bus Routes: https://documentation.beamng.com/modding/gamemodes/buslines/ (official)
- [S2] Level Gameplay Data: https://documentation.beamng.com/modding/levels/gameplay_data/ (official)

<!-- beamgraph:sources:start -->

---

## Sources & verification status

Checked claim by claim on 2026-12-14: 2 partly right, 8 confirmed. Anything not listed here has not been checked yet. Full table: [[Verification Ledger]].

**Partly right**

- A bus scenario file selects the default route via busdriver.routeID and busdriver.variance and loads the busdriver extension. ([official docs](https://documentation.beamng.com/modding/gamemodes/buslines/))
- busMode is listed as a mission type, relation to busdriver scenario not explained. ([official docs](https://documentation.beamng.com/modding/levels/gameplay_data/))

**Confirmed**

- Bus routes are defined in <levelName>.buslines.json inside the level's buslines folder. ([official docs](https://documentation.beamng.com/modding/gamemodes/buslines/))
- buslines.json top level has version and routes keys. ([official docs](https://documentation.beamng.com/modding/gamemodes/buslines/))
- Route keys include routeID (string), variance, direction, routeColor, vehicle, tasklist, spawnLocation. ([official docs](https://documentation.beamng.com/modding/gamemodes/buslines/))
- spawnLocation takes pos plus rotAngAxisF (recommended) or rot quaternion. ([official docs](https://documentation.beamng.com/modding/gamemodes/buslines/))
- requiredWaypoints and navhelp are optional route keys. ([official docs](https://documentation.beamng.com/modding/gamemodes/buslines/))
- Bus stops are LUA Triggers under a busstops folder in ScenarioObjectsGroup, named like tasklist entries. ([official docs](https://documentation.beamng.com/modding/gamemodes/buslines/))
- Bus stop triggers use Box, Contains, Bounding box, TickPeriod 1000 and dynamic fields type=busstop and stopName. ([official docs](https://documentation.beamng.com/modding/gamemodes/buslines/))
- The documented example JSON contains trailing commas. ([official docs](https://documentation.beamng.com/modding/gamemodes/buslines/))

<!-- beamgraph:sources:end -->
