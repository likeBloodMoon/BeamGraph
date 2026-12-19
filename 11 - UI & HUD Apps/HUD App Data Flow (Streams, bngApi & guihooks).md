---
type: reference
system: ui
researched: 2026-12-14
connects_to:
  - "[[Vehicle Lua (vlua) & Electrics]]"
  - "[[Virtual Machines (VLUA, GELUA & UI)]]"
  - "[[UI Stack & CEF Architecture]]"
  - "[[Cross-VM Messaging (GELUA, VLUA & UI)]]"
  - "[[HUD Apps (UI Apps) - Structure & app.json]]"
  - "[[Vue UI Mods (game README, 0.40.6)]]"
---
# HUD App Data Flow (Streams, bngApi & guihooks)

<!-- beamgraph:status:start -->
> [!success] Checked: 22 statements, last on 2026-12-14
> 19 confirmed, 3 corrected after the check. Details in [[#Sources & verification status|the list at the end]].
<!-- beamgraph:status:end -->

> Researched 2026-12-14 · Game version in sources: VM page last modified Sep 2024 (site nav 0.40.2.0); guihooks change from 0.39 notes; ChangeState change from 0.40 notes. Inline markers like [S1] point to the Sources list at the end of this note.


A HUD app runs in the UI virtual machine, which is a separate process from the game-engine Lua (GELUA) and the per-vehicle Lua (VLUA). It cannot read vehicle variables directly. Live data has to be sent to it, and commands go back as Lua strings. There are three channels: streams (regular data pushed to apps that ask for it), `guihooks` events (one-off messages from Lua), and `bngApi.engineLua` (UI running Lua). Any app that shows live values, such as a gauge, needs them. See [[Virtual Machines (VLUA, GELUA & UI)]] for the VM overview and [[UI Stack & CEF Architecture]] for the UI stack.

## The UI virtual machine

- The UI VM runs JavaScript and HTML for interfaces such as the main menu. Its code lives under `/ui/` [S1].
- Each UI VM runs in its own process, isolated from the other VMs [S1].
- Its update rate varies: ideally 60 FPS, often 30 FPS or lower. Secondary UIs such as in-vehicle dashboards are often slower [S1].
- BeamNG recommends using JavaScript/HTML only for display and keeping logic in Lua [S2].

## Channel 1: streams (Lua to app, every frame or so)

Streams are named data packages the game sends to the UI. An app subscribes to the ones it needs.

- In the Angular app format, the directive injects `StreamsManager`, builds an array of stream names, and calls `StreamsManager.add(list)` when it starts [S3].
- It must call `StreamsManager.remove(list)` in the `$destroy` handler, so the game stops sending data nobody reads [S3].
- Values arrive through the scope event `streamsUpdate`, whose handler receives `(event, streams)` [S3].
- Vehicle streams are the usual case [S3]. Stream names seen in sources:
  - `electrics`: a forum example reads `streams.electrics.altitude` inside the handler [S4] (community).
  - `engineInfo`: the community BeamMP example reads the gear from `streams.engineInfo[5]`, so this stream is an array [S5] (community).
  - `sensors`: used in the official settings example [S3].
- There is no official list of streams. A BeamNG programmer said in 2024 that streams change too often to document and that modders should search the source for each update [S6] (staff post). Inspect the incoming `streams` object in DevTools instead of assuming keys.
- A community post describes a bridge file in the install, `ui/ui-vue/src/bridge/libs/Hooks.js`, that forwards stream updates to Vue code as `onStreamsUpdate`, and says `on`-prefixed methods are registered automatically [S6] (community). This is not officially documented. Most stock HUD apps on 0.40.6.0 are Vue (`app.vue`), so a stock Vue app in the install is the best place to see how they receive streams (see [[HUD Apps (UI Apps) - Structure & app.json]]).

### Electrics values useful for gauges

The `electrics` table on the vehicle side is documented in [[Vehicle Lua (vlua) & Electrics]]. Values that fit a dashboard [S7]:

| Key | Unit / type |
|---|---|
| `wheelspeed` | m/s, measured at the wheels |
| `airspeed` | m/s, relative to the world |
| `rpmTacho` | rpm, smoothed for tachometers |
| `gear` | string, the displayed gear |
| `gearIndex` | number; reverse negative, neutral 0 |
| `fuel` | 0 to 1, fraction of tank |
| `lowfuel` | 0 or 1, under 10 % fuel |
| `boost` | PSI, current boost |
| `boostMax` | PSI, maximum boost |

Electrics can come from several sources, so the list is not complete. Type `dump(electrics)` in the console with the vehicle selected to see the current set [S7]. Whether every electrics key is copied into the `electrics` UI stream is not documented; check in DevTools.

## Channel 2: guihooks (Lua to UI, event-driven)

- From GELUA or VLUA, `guihooks.trigger("EventName", payload)` sends an event to the UI [S1][S5].
- In an Angular app you listen with `scope.$on("EventName", function (event, data) { ... })` [S1].
- The community BeamMP guide recommends an Array, Object or String payload, and prefixing event names (e.g. with your initials) to avoid clashing with built-in events [S5] (community).
- Lua arrays start at 1 and JavaScript arrays at 0, so numeric indices shift by one when tables cross over [S8] (community).
- Since 0.39, `guihooks.trigger` only goes to the main UI HTML, so its events no longer reach a vehicle dashboard screen. Before, it reached every HTML texture, which hurt performance with many in-vehicle dashboards [S9].
- Since 0.40, use `extensions.ui_router.navigate(routeName, params)` instead of `guihooks.trigger('ChangeState', ...)`. `ChangeState` still works but only forwards to the router, so the name must be a registered route. The game also no longer sends `ChangeState` on screen changes; listen to the Lua hook `onUiChangedState` instead [S10].

## Channel 3: bngApi (UI to Lua)

The VM page lists these UI calls [S1]. The full call table for all VMs is in [[Cross-VM Messaging (GELUA, VLUA & UI)]].

| Direction | Call |
|---|---|
| UI to GELUA | `bngApi.engineLua('someLua()')` |
| UI to the player vehicle's VLUA | `bngApi.engineLua("be:getPlayerVehicle(0):queueLuaCommand('someLua()')")` |
| UI to every vehicle's VLUA | `bngApi.engineLua("be:queueAllObjectLua('someLua()')")` |
| UI event inside the UI | `$scope.$emit("myEvent")` / `$scope.$on("myEvent", ...)` |

- The argument is a Lua source string, so quote and escape carefully.
- A GE extension called from the UI must return a module table and export every function the UI calls (e.g. `M.myFunc = myFunc`). The BeamMP example keeps it in `lua/ge/extensions/<name>.lua` [S5] (community).

## App settings (official helper)

- Put a `settings.json` in the app folder, add `require: '^bngApp'` to the directive, and take `ctrl` as the fourth argument of `link` [S3].
- Call `ctrl.getSettings()`, which returns a promise, once the element is ready, and `ctrl.saveSettings(obj)` in the `$destroy` handler [S3].
- A community user reported errors when storing data through the link function's fourth argument (2023) [S6] (community). Test it on your version.

## Common mistakes

- Forgetting `StreamsManager.remove` in `$destroy` [S3].
- Expecting a stream key that does not exist in the current version. Streams are undocumented and change [S6].
- Using `guihooks.trigger` to feed an in-vehicle HTML screen on 0.39+. It no longer reaches HTML textures [S9].
- Relying on the `ChangeState` event on 0.40 [S10].
- Off-by-one errors when passing Lua arrays to JS [S8].

## For AI agents

- Subscribe with `StreamsManager.add(['electrics'])`, handle `scope.$on('streamsUpdate', (e, streams) => ...)`, and unsubscribe in `scope.$on('$destroy', ...)`.
- Before using a stream key, have the user check it in DevTools (`-cefdev`, `Ctrl+U`) or search their install's `lua/` and `ui/` folders. Do not invent keys.
- Units: `wheelspeed`/`airspeed` are m/s (x3.6 for km/h, x2.23694 for mph), `boost` is PSI, `fuel` is 0..1.
- UI to Lua is always a Lua string via `bngApi.engineLua`. Vehicle Lua goes through `be:getPlayerVehicle(0):queueLuaCommand(...)`.
- Prefix custom guihooks event names. On 0.39+ do not rely on guihooks for vehicle screens.

## Sources
- [S1] Virtual Machines: https://documentation.beamng.com/modding/programming/virtualmachines/ (official)
- [S2] Languages: https://documentation.beamng.com/modding/programming/languages/ (official)
- [S3] Creating an app: https://documentation.beamng.com/modding/ui/app_creation/ (official)
- [S4] Help with streams in UI (forum, 2017): https://www.beamng.com/goto/post?id=649854 (community)
- [S5] UI apps (BeamMP docs): https://docs.beammp.com/beamng/dev/modding/ui-apps/ (community)
- [S6] Documentation feedback thread (stenyak, BeamNG Team; onics, community): https://beamng.com/goto/post?id=1695349 (staff-post / community)
- [S7] Electrics: https://documentation.beamng.com/modding/vehicle/vehicle_system/electrics/ (official)
- [S8] Tutorials for UI App creation? (forum, r3eckon): https://beamng.com/goto/post?id=1736302 (community)
- [S9] BeamNG.drive v0.39 Release Notes: https://beamng.com/game/news/patch/beamng-drive-v0-39/ (patch-notes)
- [S10] BeamNG.drive v0.40 Release Notes: https://beamng.com/game/news/patch/beamng-drive-v0-40/ (patch-notes)

<!-- beamgraph:sources:start -->

---

## Sources & verification status

Checked claim by claim on 2026-12-14: 3 partly right, 19 confirmed. Anything not listed here has not been checked yet. Full table: [[Verification Ledger]].

**Partly right**

- electrics stream values are read as streams.electrics.<key>. ([community](https://www.beamng.com/goto/post?id=649854))
- engineInfo stream is an array; gear at index 5 in community example. ([community](https://docs.beammp.com/beamng/dev/modding/ui-apps/))
- A Vue bridge Hooks.js forwards stream updates as onStreamsUpdate. ([community](https://beamng.com/goto/post?id=1695349))

**Confirmed**

- The UI VM runs JS/HTML, code under /ui/, in its own isolated process. ([official docs](https://documentation.beamng.com/modding/programming/virtualmachines/))
- UI VM runs ideally 60 FPS, often 30 or less; dashboards often slower. ([official docs](https://documentation.beamng.com/modding/programming/virtualmachines/))
- BeamNG recommends JS/HTML only for display. ([official docs](https://documentation.beamng.com/modding/programming/languages/))
- Apps subscribe with StreamsManager.add(list) and unsubscribe with StreamsManager.remove(list) on $destroy. ([official docs](https://documentation.beamng.com/modding/ui/app_creation/))
- Stream values arrive via scope event streamsUpdate (event, streams). ([official docs](https://documentation.beamng.com/modding/ui/app_creation/))
- Streams are not officially documented because they change often. ([BeamNG staff (forum)](https://beamng.com/goto/post?id=1695349))
- Electrics: wheelspeed and airspeed in m/s, rpmTacho smoothed rpm, gear string, gearIndex number. ([official docs](https://documentation.beamng.com/modding/vehicle/vehicle_system/electrics/))
- Electrics: fuel 0..1, lowfuel under 10%, boost and boostMax in PSI. ([official docs](https://documentation.beamng.com/modding/vehicle/vehicle_system/electrics/))
- dump(electrics) in the console lists current electrics. ([official docs](https://documentation.beamng.com/modding/vehicle/vehicle_system/electrics/))
- guihooks.trigger(event, payload) sends events from GELUA/VLUA to the UI. ([official docs](https://documentation.beamng.com/modding/programming/virtualmachines/))
- Prefix custom guihooks event names to avoid clashes. ([community](https://docs.beammp.com/beamng/dev/modding/ui-apps/))
- Lua arrays are 1-based and JS 0-based so indices shift. ([community](https://beamng.com/goto/post?id=1736302))
- Since 0.39 guihooks.trigger only reaches the main UI HTML, not HTML textures. ([patch notes](https://beamng.com/game/news/patch/beamng-drive-v0-39/))
- 0.40: use extensions.ui_router.navigate instead of guihooks ChangeState; use onUiChangedState hook. ([patch notes](https://beamng.com/game/news/patch/beamng-drive-v0-40/))
- UI to GELUA: bngApi.engineLua('code'). ([official docs](https://documentation.beamng.com/modding/programming/virtualmachines/))
- UI to player vehicle: bngApi.engineLua with be:getPlayerVehicle(0):queueLuaCommand. ([official docs](https://documentation.beamng.com/modding/programming/virtualmachines/))
- VLUA to GELUA obj:queueGameEngineLua; GELUA to all VLUA be:queueAllObjectLua. ([official docs](https://documentation.beamng.com/modding/programming/virtualmachines/))
- GE extension called from UI must export functions on returned module table. ([community](https://docs.beammp.com/beamng/dev/modding/ui-apps/))
- App settings: settings.json, require ^bngApp, ctrl.getSettings() promise, ctrl.saveSettings in $destroy. ([official docs](https://documentation.beamng.com/modding/ui/app_creation/))

<!-- beamgraph:sources:end -->
