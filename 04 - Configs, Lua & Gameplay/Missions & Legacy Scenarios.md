---
type: reference
system: gameplay
researched: 2026-12-14
connects_to:
  - "[[Flowgraph Files & Editor (.flow.json)]]"
  - "[[Mod Folder Anatomy & VFS]]"
  - "[[Flowgraph & Missions]]"
  - "[[Level Folder Anatomy & info.json]]"
  - "[[What Official Content Uses (game 0.40.6.0)]]"
---
# Missions & Legacy Scenarios

<!-- beamgraph:status:start -->
> [!success] Checked: 21 statements, last on 2026-12-19
> 21 confirmed. 5 of them measured in a game install. Details in [[#Sources & verification status|the list at the end]].
<!-- beamgraph:status:end -->

> Researched 2026-12-14 · Game version in sources: not stated per page (docs site is on 0.40.2.0; pages last modified 2021 to Mar 2026). Inline markers like [S1] point to the Sources list at the end of this note.


Missions are the current way BeamNG.drive packages small gameplay activities (time trials, drift scoring, deliveries, races and so on). The player starts them from markers in freeroam/sandbox, not from a separate menu. You build them in the World Editor's Mission Editor, either by filling in a predefined mission type or by writing custom logic in Flowgraph. Their files live in a `gameplay/missions/` tree, outside the level folder. The older "scenario" system (`levels/<level>/scenarios/`) still exists in some levels but its docs are marked outdated. Read this note when you want a mod to add a mission, or when you need to tell a mission apart from a legacy scenario.

## What a mission is

- Missions are activities such as point-to-point driving, timed courses and drift scoring [S1].
- Players reach them through markers in sandbox play, unlike scenarios, which have their own menu [S1].
- There are two kinds: predefined (template) mission types that you configure, and Flowgraph missions that are more flexible but more complex [S1][S2].
- Missions are created in the World Editor [S1].

## Where mission files live

- Modern missions are stored at `gameplay/missions/<levelName>/<missionType>/<missionName>/`, not inside `levels/<levelName>/` [S5].
- A mission folder typically holds [S5]:
  - `info.json`: mission type, UI metadata, unlocks, rewards and start data
  - `race.race.json` or other path files: checkpoints, routes, start positions, recovery points
  - `*.flow.json`: Flowgraph logic (see [[Flowgraph Files & Editor (.flow.json)]])
  - `bounds.sites.json` or other `.sites.json` files: boundaries and mission areas
- A preview image is picked up when you put `preview.png`, `preview.jpg` or `preview.jpeg` in the mission folder (then use "reload-all" in the editor) [S2].
- Mission-type folder names listed by the docs: `busMode`, `crawl`, `drift`, `dragStripRace`, `delivery`, `garageToGarage`, `timeTrial`, `aiRace`, `rallyStage`, `flowgraph` [S5].
- Measured in game 0.40.6.0 (544 official missions): the most common type folders are `timeTrial` (176), `aiRace` (38), `delivery` (38), `crawl` (28), `arrive` (27), `chase` (26), `drift` (22). `arrive` and `chase` are not in the docs list above [I1].
- In a mod, the same relative path applies inside the zip, because mod files overlay the game's virtual file system (see [[Mod Folder Anatomy & VFS]]). This is an inference from the VFS model; the mission pages do not say it.

## Mission info.json keys (measured from the install)

No docs page gives the schema [S5]. In game 0.40.6.0, all 544 official mission `info.json` files carry these top-level keys [I1]:

- `name`, `description`, `author`, `date`
- `missionType`, `missionTypeData`
- `startTrigger`, `startCondition`, `visibleCondition`
- `setupModules`, `retryBehaviour`, `grouping`, `careerSetup`
- `additionalAttributes`, `customAdditionalAttributes`, `devMission`

`layers` appears in 536 files and `isAvailableAsScenario` in 158 [I1]. Only names and counts were measured; the values and nested structure are not described here.

## Creating a mission (Mission Editor)

1. Load the target level in Freeroam, press `F11`, open Window -> Missions -> Mission Editor [S2].
2. File -> New mission. Fill in [S2]:
   - Name: what players see.
   - ID: internal and unique. Its first segment (before the `/`) must be the level identifier. Only the ID is locked after creation.
   - AutoID: builds an ID from map and name.
   - MissionType: Flowgraph or one of the predefined templates.
3. Click "Create Mission", then fill in the type's required properties [S2][S3].
4. Start conditions offered include `BusDriven` and `vehicleDriven` [S2].

## Predefined mission types (display names)

The docs list 11 templates [S3]: AI Race, Arrive, Chase, Delivery, Drag Race (marked work in progress), Drift (A-to-B route or Gymkhana zones), Evade, Garage to Garage (uses a vehicle group), Long Jump, Precision Parking (optional obstacle prefab), Time Trial (checkpoint gates and a high-score board). The page gives display names only, not internal type IDs or property keys [S3]; compare with the folder names in [S5].

## Flowgraph missions

Choose "flowgraph" as the mission type and start from a template: Empty Project, Barebones Mission Template (Intro / Gameplay / Outro states) or Simple Scenario-like Template (adds a reset loop) [S4]. Details in [[Flowgraph Files & Editor (.flow.json)]].

Checked in game 0.41.0.0 with [[Golden Starters Index|the Flowgraph mission starter]]:

- A mission `info.json` with only `name`, `description`, `author`, `missionType`, `missionTypeData`, `startTrigger`, `startCondition` and `visibleCondition` is enough. The mission system listed it under the ID `<level>/<missionType>/<folder>`, and it started.
- A Flowgraph mission runs the file named in `missionTypeData.fgPath`. Without that key it takes the first `*.flow.json` in the mission folder; with no file at all it copies the game's Simple Scenario template into the folder (the game's `gameplay/missionTypes/flowgraph/constructor.lua`).
- Once the mission runs, its Flowgraph manager carries the mission's name from `info.json`. The `name` stored inside the `.flow.json` file is not used for it, so look for the mission name when you search the running managers in the Flowgraph editor or with `core_flowgraphManager.getAllManagers()`.

## Legacy scenarios (outdated docs)

- The Scenario docs were titled "(Outdated)" and "pending changes" [S6][S7]. Both pages were removed from the official docs between 2026-12-12 and 2026-12-19; the docs now point to Flowgraph missions, including a page on building a scenario-like mission in Flowgraph.
- `levels/<levelName>/scenarios/` is separate from `gameplay/missions/`; some levels contain both [S5].
- A scenario is a JSON file holding an array with one scenario object, an optional Lua file with the same base name that returns a module table, prefab files named in the JSON `prefabs` field and kept in the same directory, and preview images [S6].
- Documented scenario JSON keys include `name`, `description`, `difficulty`, `prefabs`, `levelObjects`, `lapConfig`, `lapCount`, `maxTime`, `extensions`, `playerVehicle`, `vehicleList` and others [S6]. Treat this list as historical.
- BeamNGpy, the Python API for BeamNG.tech, still generates scenarios of this kind at runtime.

## Common mistakes

- Giving a mission an ID whose first segment is not the level identifier [S2].
- Expecting to rename the mission ID later; it is fixed after creation [S2].
- Putting new missions under `levels/<level>/scenarios/`; that is the legacy location [S5].
- Following the scenario tutorials as current practice; both pages say they are outdated [S6][S7].

## For AI agents

- Mission path: `gameplay/missions/<levelName>/<missionType>/<missionName>/info.json` [S5].
- Mission ID must start with `<levelName>/` [S2].
- `info.json` top-level keys: use the measured list above [I1]. Their nested structure is not documented, so copy values from a mission the user created in the Mission Editor, or from a stock mission in the user's install.
- Verify in the install: list `gameplay/missions/<level>/` inside the game's content to see real type folder names and an `info.json` example.
- Preview: `preview.png|jpg|jpeg` in the mission folder [S2].

## Unconfirmed

- The top-level `info.json` keys are known from the install [I1], but the docs do not describe their values or nested fields [S5].
- Whether a mod must ship anything besides the mission folder (for example, a level-side marker) is not stated.

## Sources
- [S1] Missions: https://documentation.beamng.com/modding/gamemodes/missions/ (official)
- [S2] Mission Creation: https://documentation.beamng.com/modding/gamemodes/missions/missioncreation/ (official)
- [S3] Predefined Mission Types: https://documentation.beamng.com/modding/gamemodes/missions/premadetypes/ (official)
- [S4] Flowgraph Missions: https://documentation.beamng.com/modding/gamemodes/missions/flowgraphmissions/ (official)
- [S5] Level Gameplay Data: https://documentation.beamng.com/modding/levels/gameplay_data/ (official)
- [S6] Scenario (Outdated): https://documentation.beamng.com/modding/gamemodes/scenario/ (official; removed from the docs by 2026-12-19, no archived copy)
- [S7] Scenario Creation (Outdated): https://documentation.beamng.com/modding/gamemodes/scenario/creation_tutorial/ (official; removed from the docs by 2026-12-19, no archived copy)
- [I1] Game install 0.40.6.0, `gameplay/missions/<level>/<type>/<id>/info.json` (544 files; names and counts only): claims M-install-ui-012, M-install-ui-013; see [[What Official Content Uses (game 0.40.6.0)]] (install)

<!-- beamgraph:sources:start -->

---

## Sources & verification status

Checked claim by claim on 2026-12-14: 21 confirmed. Anything not listed here has not been checked yet. Full table: [[Verification Ledger]].

**Confirmed**

- Missions are started from markers in sandbox/freeroam rather than a separate menu. ([official docs](https://documentation.beamng.com/modding/gamemodes/missions/))
- There are two mission kinds: predefined types and Flowgraph missions. ([official docs](https://documentation.beamng.com/modding/gamemodes/missions/))
- Modern missions are stored at gameplay/missions/<levelName>/<missionType>/<missionName>/. ([official docs](https://documentation.beamng.com/modding/levels/gameplay_data/))
- A mission folder typically holds info.json, path files like race.race.json, *.flow.json and *.sites.json. ([official docs](https://documentation.beamng.com/modding/levels/gameplay_data/))
- Mission type folder names include busMode, crawl, drift, dragStripRace, delivery, garageToGarage, timeTrial, aiRace, rallyStage, flowgraph. ([official docs](https://documentation.beamng.com/modding/levels/gameplay_data/))
- The Mission Editor is opened with F11 then Window > Missions > Mission Editor in Freeroam. ([official docs](https://documentation.beamng.com/modding/gamemodes/missions/missioncreation/))
- A mission ID must be unique and its first segment must be the level identifier. ([official docs](https://documentation.beamng.com/modding/gamemodes/missions/missioncreation/))
- Only the mission ID is locked after creation. ([official docs](https://documentation.beamng.com/modding/gamemodes/missions/missioncreation/))
- A mission preview image is preview.png/.jpg/.jpeg in the mission folder. ([official docs](https://documentation.beamng.com/modding/gamemodes/missions/missioncreation/))
- Mission start conditions include BusDriven and vehicleDriven. ([official docs](https://documentation.beamng.com/modding/gamemodes/missions/missioncreation/))
- There are 11 predefined mission types listed by display name, Drag Race marked WIP. ([official docs](https://documentation.beamng.com/modding/gamemodes/missions/premadetypes/))
- The predefined types page does not give internal type IDs or property keys. ([official docs](https://documentation.beamng.com/modding/gamemodes/missions/premadetypes/))
- Mission info.json field schema is not documented on the pages read. ([official docs](https://documentation.beamng.com/modding/levels/gameplay_data/) § sources/claims/M-install-ui-0.40.6.json (M-install-ui-012 keys))
- Scenario docs and the scenario creation tutorial are both marked outdated. ([official docs](https://documentation.beamng.com/modding/gamemodes/scenario/))
- levels/<level>/scenarios/ is legacy and separate from gameplay/missions/; some levels have both. ([official docs](https://documentation.beamng.com/modding/levels/gameplay_data/))
- A scenario is a JSON array with one object, optional same-name Lua file, and prefabs in the same directory. ([official docs](https://documentation.beamng.com/modding/gamemodes/scenario/))
- Official mission info.json files all carry: name, description, author, date, missionType, missionTypeData, startTrigger, startCondition, visibleCondition, setupModules, retryBehaviour, grouping, careerSetup, additionalAttributes, customAdditionalAttributes, devMission (game install: gameplay/missions/*/*/*/info.json). Measured: Keys present in all 544 official mission info.json files; layers in 536, isAvailableAsScenario in 158.
- Most common official mission type folders: timeTrial, aiRace, delivery, crawl, arrive, chase, drift (game install: gameplay/missions/<level>/<type>/). Measured: Counts 176, 38, 38, 28, 27, 26, 22 of 544 missions.
- A mission info.json with name, description, author, missionType, missionTypeData, startTrigger, startCondition and visibleCondition is listed by the mission system under <level>/<missionType>/<folder> and can be started (game install: scripts/test_flowgraph_starter_ingame.py, gridmap_v2, game 0.41.0.0, 2026-12-19). Measured: gameplay_missions_missions.getMissionById('gridmap_v2/flowgraph/bgstarter_fg') returned the mission; after missionManager.startInstant it was the foreground mission and its Flowgraph manager was running.
- A Flowgraph mission uses missionTypeData.fgPath, else the first *.flow.json in the mission folder, else copies simpleScenarioTemplate.flow.json into the folder (game install: gameplay/missionTypes/flowgraph/constructor.lua, game 0.41.0.0). Measured: Game file gameplay/missionTypes/flowgraph/constructor.lua (read, not copied); in the test fgPath was the folder's flowgraph.flow.json.
- The Flowgraph manager of a running mission takes its name from the mission's info.json, not from the name stored in the .flow.json file (game install: scripts/test_flowgraph_starter_ingame.py, gridmap_v2, game 0.41.0.0, 2026-12-19). Measured: getAllManagers() after startInstant listed 'My first Flowgraph mission' (info.json name) while the project file is named 'My Flowgraph'; savedFilename held only the file name flowgraph.flow.json.

<!-- beamgraph:sources:end -->
