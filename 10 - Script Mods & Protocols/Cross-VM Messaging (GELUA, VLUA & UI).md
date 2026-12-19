---
type: reference
system: lua
researched: 2026-12-14
connects_to:
  - "[[Lua Extensions & Script Mods]]"
  - "[[Vehicle Lua (vlua) & Electrics]]"
  - "[[Virtual Machines (VLUA, GELUA & UI)]]"
  - "[[HUD App Data Flow (Streams, bngApi & guihooks)]]"
  - "[[UI Stack & CEF Architecture]]"
---
# Cross-VM Messaging (GELUA, VLUA & UI)

<!-- beamgraph:status:start -->
> [!success] Checked: 12 statements, last on 2026-12-14
> 12 confirmed. 1 of them measured in a game install. Details in [[#Sources & verification status|the list at the end]].
<!-- beamgraph:status:end -->

> Researched 2026-12-14 · Game version in sources: not stated (docs site navigation shows 0.40.2.0). Inline markers like [S1] point to the Sources list at the end of this note.

BeamNG runs several separate Lua and UI worlds at once: one game-engine Lua (GELUA), one vehicle Lua (VLUA) per spawned vehicle, and HTML/JS UIs. They share no memory, so a script mod that touches more than one of them has to send messages. Usually that is a string of Lua code queued into the other VM, or a named event pushed to the UI. Use this note whenever your GE extension needs to read or change something in a vehicle, or show something in the UI. Background: [[Virtual Machines (VLUA, GELUA & UI)]]; extension basics: [[Lua Extensions & Script Mods]].

## The three worlds

- VLUA: one per vehicle, its own thread, code under `/lua/vehicle/` [S1].
- GELUA: a single instance on the main thread (career, traffic, replays…), code under `/lua/ge/` [S1].
- UI: HTML/JavaScript, each UI in its own process, code under `/ui/` [S1].
- All messaging is asynchronous. The engine has no mutexes or shared-memory primitives, by design [S1].
- Keep calculations in Lua and let the UI only display results [S2].

## Who calls what

| From → To | Function |
|---|---|
| UI → GELUA | `bngApi.engineLua('<lua>')` [S1] |
| VLUA → GELUA | `obj:queueGameEngineLua('<lua>')` [S1] |
| GELUA → one vehicle | `be:getPlayerVehicle(0):queueLuaCommand('<lua>')` [S1] |
| GELUA → all vehicles | `be:queueAllObjectLua('<lua>')` [S1] |
| VLUA → all vehicles | `BeamEngine:queueAllObjectLua('<lua>')` [S1] |
| VLUA → all but one | `BeamEngine:queueAllObjectLuaExcept('<lua>', exceptObjectID)` [S1] |
| GELUA or VLUA → UI | `guihooks.trigger("eventName", ...)` [S1]; since 0.39 only the main UI receives it, not vehicle HTML textures [S6] |
| UI → UI | `$scope.$emit("eventName")`; listen with `$scope.$on("eventName", fn)` [S1] |

Mailboxes (GELUA → VLUA, polled): GELUA writes with `be:sendToMailbox("address", data)` and VLUA reads with `obj:getLastMailbox("address")`. Reading does not clear the box, so the vehicle must poll to see changes [S1].

Example (own code): a GE extension asks the player's vehicle to send its speed electrics value back to GE.

```lua
-- inside a GE extension
local function askSpeed()
  local veh = getPlayerVehicle(0)
  if not veh then return end
  veh:queueLuaCommand('obj:queueGameEngineLua("myAuthor_hello.onSpeed(" .. tostring(electrics.values.wheelspeed or 0) .. ")")')
end
```

The functions used are the ones documented above [S1][S3]. `wheelspeed` is a documented electrics value (m/s at the wheels; see [[Vehicle Lua (vlua) & Electrics]]).

## UI apps and streams

HUD apps (called UI apps before 0.39) get vehicle data from streams (`StreamsManager.add` and the `streamsUpdate` event) [S4]. Files, `app.json` and the 0.39 Vue/Angular status are in [[HUD Apps (UI Apps) - Structure & app.json]], and the data flow is in [[HUD App Data Flow (Streams, bngApi & guihooks)]].

## Performance rules for messaging

- Avoid crossing VMs when you can. The docs call sending every graphics frame really bad [S3].
- Compute in VLUA and send the result instead of raw data [S3].
- Mailboxes are an option if they fit [S3].
- In GELUA prefer `getPlayerVehicle()`, `getAllVehicles()`, `vehiclesIterator()` and `activeVehiclesIterator()` over `be:getPlayerVehicle()`, which the docs say adds GC work [S3].
- Send UI updates at UI rate (`onGuiUpdate`) instead of every frame when a visual doesn't need more [S3].

## Common mistakes

- Expecting a return value from `queueLuaCommand`. Calls are asynchronous, so reply by queueing code back [S1].
- Using `lua/common/` as a message channel. It is only a shared library folder [S1].
- Pushing data to the UI or between VMs every frame [S3].
- Doing maths in JS instead of Lua [S2].

## For AI agents

- Command strings are Lua source. Quote and `tostring()` values carefully, and prefer short calls into an extension function.
- GE → vehicle: `getPlayerVehicle(0)` or `be:getPlayerVehicle(0)`, then `:queueLuaCommand(str)`.
- Vehicle → GE: `obj:queueGameEngineLua(str)`.
- Lua → UI: `guihooks.trigger(name, payload)`. UI → GE: `bngApi.engineLua(str)`.
- Verify function names by grepping `lua/ge/` and `ui/` in the user's install. The docs give no full API list.

## Unconfirmed

- `bngApi.activeObjectLua(cmd, callback)` (UI → player vehicle) is not on the official VM page, which lists UI → VLUA only "via `bngApi.engineLua`" [S1]. It exists in game 0.40.6.0: `ui/ui-vue/src/bridge/libs/BeamNGAPI.js` defines it to send the command to the active vehicle's Lua (with an optional callback), and stock apps such as CruiseControl and TorqueCurve call it.
- Whether `getPlayerVehicle(0)` takes the same argument as `be:getPlayerVehicle(0)`. The performance page names it without a signature [S3].

## Sources
- [S1] Virtual Machines: https://documentation.beamng.com/modding/programming/virtualmachines/ (official)
- [S2] Languages: https://documentation.beamng.com/modding/programming/languages/ (official)
- [S3] Improving framerate: https://documentation.beamng.com/modding/programming/performance/ (official)
- [S4] Creating an app: https://documentation.beamng.com/modding/ui/app_creation/ (official)
- [S5] Forum thread on getting the car name into a UI app (2018, includes a BeamNG Team reply): https://www.beamng.com/goto/post?id=950938 (community)
- [S6] BeamNG.drive v0.39 Release Notes: https://beamng.com/game/news/patch/beamng-drive-v0-39/ (patch-notes)

<!-- beamgraph:sources:start -->

---

## Sources & verification status

Checked claim by claim on 2026-12-14: 12 confirmed. Anything not listed here has not been checked yet. Full table: [[Verification Ledger]].

**Confirmed**

- UI -> GELUA: bngApi.engineLua('...'); VLUA -> GELUA: obj:queueGameEngineLua('...'). ([official docs](https://documentation.beamng.com/modding/programming/virtualmachines/))
- GELUA -> one vehicle: be:getPlayerVehicle(0):queueLuaCommand('...'); all vehicles: be:queueAllObjectLua. ([official docs](https://documentation.beamng.com/modding/programming/virtualmachines/))
- VLUA -> all vehicles: BeamEngine:queueAllObjectLua; all but one: BeamEngine:queueAllObjectLuaExcept(cmd, id). ([official docs](https://documentation.beamng.com/modding/programming/virtualmachines/))
- guihooks.trigger('event') sends events from VLUA or GELUA to UI; UI uses $scope.$emit / $scope.$on. ([official docs](https://documentation.beamng.com/modding/programming/virtualmachines/))
- Mailboxes: be:sendToMailbox(addr,data) in GELUA, obj:getLastMailbox(addr) in VLUA; reading doesn't clear; recipient polls. ([official docs](https://documentation.beamng.com/modding/programming/virtualmachines/))
- All VM communication is asynchronous; no mutexes/shared memory. ([official docs](https://documentation.beamng.com/modding/programming/virtualmachines/))
- Keep calculations in Lua; UI only displays. ([official docs](https://documentation.beamng.com/modding/programming/languages/))
- UI apps are AngularJS 1.5.8 directives in beamng.apps using StreamsManager.add and 'streamsUpdate'. ([official docs](https://documentation.beamng.com/modding/ui/app_creation/))
- Required app.json fields: name, author, version, description, directive, domElement, css. ([official docs](https://documentation.beamng.com/modding/ui/app_creation/))
- Avoid cross-VM sends; per-frame sending is really bad; compute in VLUA and send results. ([official docs](https://documentation.beamng.com/modding/programming/performance/))
- Prefer getPlayerVehicle/getAllVehicles/vehiclesIterator/activeVehiclesIterator over be:getPlayerVehicle in GELUA. ([official docs](https://documentation.beamng.com/modding/programming/performance/))
- bngApi.activeObjectLua sends Lua to the player vehicle from UI. (game install: ui/ui-vue/src/bridge/libs/BeamNGAPI.js activeObjectLua; used in 9 ui/modules/apps/*/app.js and ui-vue dist bundles). Measured: bngApi.activeObjectLua sends a command to the active vehicle Lua, with optional callback.

<!-- beamgraph:sources:end -->
