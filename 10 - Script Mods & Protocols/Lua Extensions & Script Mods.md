---
type: reference
system: lua
researched: 2026-12-14
connects_to:
  - "[[Cross-VM Messaging (GELUA, VLUA & UI)]]"
  - "[[Vehicle Lua (vlua) & Electrics]]"
  - "[[Virtual Machines (VLUA, GELUA & UI)]]"
  - "[[Custom Input Actions & Key Bindings]]"
  - "[[Lua Debugging, Logs & Reloading]]"
---
# Lua Extensions & Script Mods

<!-- beamgraph:status:start -->
> [!success] Checked: 30 statements, last on 2026-12-14
> 28 confirmed, 2 corrected after the check. 7 of them measured in a game install. Details in [[#Sources & verification status|the list at the end]].
<!-- beamgraph:status:end -->

> Researched 2026-12-14 · Game version in sources: not stated on the official pages (docs site shows 0.40.2.0 patch notes in its navigation); forum sources are from 2024–2025. Inline markers like [S1] point to the Sources list at the end of this note.

A "script mod" adds behaviour with Lua code instead of (or on top of) new vehicle physics. In BeamNG the unit of Lua code is an extension: a Lua file that returns a table of functions, which the game loads by name and then calls through event hooks. Use this note when you want a mod that runs code in the game engine (traffic tweaks, UI helpers, gameplay logic) or a small piece of Lua attached to one vehicle. How the separate Lua worlds talk to each other is in [[Cross-VM Messaging (GELUA, VLUA & UI)]]; background on the VMs themselves is in [[Virtual Machines (VLUA, GELUA & UI)]].

## Where the files go

- An extension file goes in one of three folders inside the mod. The folder decides which Lua VM can use it [S1]:
  - `lua/ge/extensions/`: game engine Lua (GELUA)
  - `lua/vehicle/extensions/`: vehicle Lua (VLUA)
  - `lua/common/extensions/`: usable from both
- `lua/ge/` is the GELUA code root, `lua/vehicle/` the VLUA root and `ui/` the UI root. `lua/common/` holds shared libraries; it is not a way to pass messages [S2].
- In a packed zip, `lua` and `scripts` are valid top-level folders. `lua` holds regular Lua code, and `scripts` holds small scripts that are usually there to load Lua extensions [S3]. The first folder inside the zip must be such a content folder, not the mod's name [S3].
- Naming style from the official docs: lowerCamelCase folders and file names, camelCase functions and variables, two-space indentation [S4].

## The `M` module pattern

- An extension is a Lua file that builds a table (by convention called `M`), puts its public functions and data on it, and returns it at the end [S1].
- Other code calls it through the extension's name, e.g. `myMod_myExtension.myFunction()` [S1].
- The extension system is the preferred module mechanism. Plain Lua `module` is deprecated [S4][S5].
- `M.dependencies = { ... }` lists other extensions that load and unload together with yours. Hooks run in dependency order, so dependencies are called first [S1].

Minimal example (own code, follows the documented pattern):

```lua
-- lua/ge/extensions/myAuthor/hello.lua  -> extension name "myAuthor_hello"
local M = {}

local timer = 0

local function onExtensionLoaded()
  log("I", "myAuthor_hello", "loaded")
end

local function onUpdate(dtReal)
  timer = timer + dtReal
end

local function getTimer() return timer end

M.onExtensionLoaded = onExtensionLoaded
M.onUpdate = onUpdate
M.getTimer = getTimer
return M
```

The parameter name of `onUpdate` above is our own choice. The docs only say the hook runs once per graphics frame [S1].

## Loading and unloading

- An extension does nothing until code loads it. `extensions.load("myMod_myExtension")` loads the file `extensions/myMod/myExtension.lua`: the underscore in the name becomes a folder separator [S1].
- `extensions.unload(name)` removes it again. The docs say idle extensions waste resources and cost framerate [S1].
- `extensions.hook("eventName")` calls a function of that name in every loaded extension. Use it to broadcast your own events [S1].
- Avoid calling through `extensions.myMod_myExtension.foo()`. The docs say it costs framerate and silently loads the extension if it was not loaded [S1].
- The launch argument `-onLevelLoad_ext <extension>` loads an extension each time a level finishes loading, which is handy for testing [S6].

### `modScript.lua` (how a mod loads its extension at startup)

The official packing page only says the `scripts` folder holds basic scripts usually used to load Lua extensions [S3]. The game's own code and a test in game 0.40.6.0 fill in the rest [I1]:

- `core/modmanager.lua` searches `/scripts/` recursively for files named `modScript.lua` and runs each one once the mod manager is ready. The usual place is `scripts/<uniqueModName>/modScript.lua` [I1][S7][S9].
- A comment in that code marks loading extensions from a modScript as deprecated but kept for backward compatibility. It still works: a test mod's extension loaded this way on 0.40.6.0 [I1].
- If a modScript calls `extensions.load("<name>")` without first calling `setExtensionUnloadMode("<name>", "manual")`, the game logs a warning ("Please make sure to call setExtensionUnloadMode(...)") and sets manual mode itself after loading [I1].
- Unconfirmed: whether calling only `setExtensionUnloadMode` (without `extensions.load`) is enough to load the extension. Forum posts show both forms [S7][S8].

The form that loads cleanly without the warning (own code, tested on 0.40.6.0):

```lua
-- scripts/myAuthor_hello/modScript.lua
setExtensionUnloadMode("myAuthor_hello", "manual")
extensions.load("myAuthor_hello")
```

## Lifecycle hooks

Officially documented hook names [S1]:

| Name | When / what |
|---|---|
| `onExtensionLoaded` | when the extension is loaded |
| `onUpdate` | once per graphics frame |
| `onGuiUpdate` | once per UI frame |
| `state` | table saved/restored when the Lua VM reloads |
| `onSerialize` | custom save function for VM reloads |
| `dependencies` | other extensions to load with this one |

- The docs say there is no central list of hook names and point to `lua/ge/main.lua` and `lua/common/extensions.lua` in the game install as the reference [S1].
- BeamNG's own debugger example extension uses `onExtensionUnloaded` [S10].
- Vehicle Lua runs at the physics step (2000 Hz, `onPhysicsStep()` in `lua/vehicle/main.lua`) or the graphics step (`onGraphicsStep()`). GELUA runs from `update()` in `lua/ge/main.lua` or the `onGuiUpdate` event. Graphics updates are guaranteed at least 20 Hz [S2].

## Vehicle-side script pieces (not physics)

- A vehicle can carry its own Lua files at `vehicles/<vehicle>/lua/<file>.lua`. Input actions can call functions exported on `M` as `<file>.<function>(...)`, and the engine calls `M.onInit()`, `M.onReset()` and `M.updateGFX(dt)` [S11].
- The game settles the hook names. `lua/vehicle/main.lua` (game 0.41.0.0) loads every file in the vehicle's `lua/` folder as a vehicle extension (the `controller/`, `powertrain/` and `energyStorage/` subfolders excepted), then calls the extension hooks `onInit`, `updateGFX` and `onReset` on them. `init` / `reset` are controller hooks (the game's controller template), so the 2014 blog example that uses `init` [S15] is outdated for these files (see [[Vehicle Lua (vlua) & Electrics]]).
- Controllers are Lua sub-modules called from the JBeam `controller` section. Each entry starts with a controller name (`fileName` is the documented required argument) [S12][S13]. Vanilla controllers live in the install under `lua/vehicle/controller` [S13]. These pages do not document how to write a custom controller; see [[Vehicle Lua (vlua) & Electrics]].

## Common mistakes

- Expecting a file in `lua/ge/extensions/` to run by itself. It must be loaded explicitly [S1].
- Using `extensions.someExt.fn()` as a lazy loader. It costs framerate and loads things you did not mean to load [S1].
- Leaving extensions loaded when idle [S1].
- Zipping the mod's own folder, so `lua/` or `scripts/` is not at the zip root [S3].
- Expecting the game to unload a mod's extensions when the mod is deactivated. In game 0.40.6.0, `deactivateMod` in `lua/ge/extensions/core/modmanager.lua` unmounts the mod, fires the `onModDeactivated` hook and reports the removed files, but it does not unload extensions. Unload them yourself, e.g. in an `onModDeactivated` handler.

## For AI agents

- Extension name `a_b_c` ⇔ file `lua/<vm>/extensions/a/b/c.lua`. Prefix every name with a unique author/mod string.
- Always `local M = {}` … `return M`, and export hooks as `M.onExtensionLoaded`, `M.onUpdate` and so on.
- Load with `extensions.load(name)`, unload with `extensions.unload(name)`, broadcast with `extensions.hook(evt)`.
- Startup loading: `scripts/<modName>/modScript.lua` with `setExtensionUnloadMode("<name>", "manual")` before `extensions.load("<name>")`. The game supports this but marks it as deprecated in a code comment, so check `core/modmanager.lua` in the user's install on newer versions.
- Before using any hook not in the table above, grep `lua/ge/main.lua` and `lua/common/extensions.lua` in the user's install for the name.
- Vehicle-local Lua: `vehicles/<model>/lua/*.lua` exports `updateGFX(dt)` plus `onInit` / `onReset` (Vehicle-Specific Bindings page; confirmed in `lua/vehicle/main.lua`, game 0.41.0.0). `init` / `reset` are only for controllers.

## Unconfirmed

- `onClientStartMission`, `onVehicleSpawned`: not on any official page opened. Forum users report `onVehicleSpawned` firing in GE extensions [S8]. Grep `lua/ge/` in the install before relying on them.

## Checked in the game install (0.40.6.0)

- `onWorldReadyState(state)`: `lua/ge/main.lua` fires it once a level has finished loading and the player vehicle's materials are ready (or after a 5 s timeout), with `state == 2`. That is the only call site in `main.lua`.
- `lua/vehicle/extensions/auto/`: `lua/vehicle/main.lua` loads every module in this folder for each vehicle after the JBeam is parsed. The folder does not exist in the stock install, so it is meant for mods.
- `setExtensionUnloadMode(ext, mode)` is defined in `lua/ge/main.lua` with two modes. `"auto"` (the default) lets the extension be unloaded on map switch, scenario load and similar. `"manual"` adds its name to the manual-unload list, which survives those unloads. After running all modScripts, `core/modmanager.lua` loads every extension on that list.

## Sources

- [I1] `lua/ge/extensions/core/modmanager.lua` in the 0.40.6.0 install, and `beamng.log` from loading a BeamGraph test mod on 2026-12-14 (install)
- [S1] Extensions: https://documentation.beamng.com/modding/programming/extensions/ (official)
- [S2] Virtual Machines: https://documentation.beamng.com/modding/programming/virtualmachines/ (official)
- [S3] Correctly packing mods: https://documentation.beamng.com/modding/mod-support/mod_packing/ (official)
- [S4] Languages: https://documentation.beamng.com/modding/programming/languages/ (official)
- [S5] Programming (developer documentation): https://documentation.beamng.com/modding/programming/ (official)
- [S6] Launch Arguments: https://documentation.beamng.com/modding/programming/launch_arguments/ (official)
- [S7] "lua modScript documentation" forum thread (Aug 2025): https://www.beamng.com/posts/1879215 (community)
- [S8] "onExtensionLoaded not being called" forum thread (2024–2025): https://www.beamng.com/posts/1783639/ (community)
- [S9] Forum bug thread on mod deactivation and modScript (2025): https://www.beamng.com/posts/1861280/ (community)
- [S10] vscode-lrdb Readme_BeamNG.md: https://github.com/BeamNG/vscode-lrdb/blob/master/Readme_BeamNG.md (official-github)
- [S11] Vehicle-Specific Bindings: https://documentation.beamng.com/modding/input/vehicle-specific-bindings/ (official)
- [S12] Controller (vehicle systems): https://documentation.beamng.com/modding/vehicle/vehicle_system/controller/ (official)
- [S13] JBeam controller section: https://documentation.beamng.com/modding/vehicle/sections/controller/ (official)
- [S14] "All About Lua - Tutorial For Beginners" forum thread (Apr 2025): https://www.beamng.com/posts/1935547/ (community)
- [S15] Your first vehicle Lua mod (blog): https://beamng.com/game/news/blog/first-vehicle-lua-mod (official)

<!-- beamgraph:sources:start -->

---

## Sources & verification status

Checked claim by claim on 2026-12-14: 2 partly right, 28 confirmed. Anything not listed here has not been checked yet. Full table: [[Verification Ledger]].

**Partly right**

- modScript.lua typically calls load(...) and/or setExtensionUnloadMode(name, 'manual'). ([community](https://www.beamng.com/posts/1879215)). **Correction:** Install 0.40.6.0: the game expects setExtensionUnloadMode(name, 'manual') before extensions.load(name) and warns otherwise (core/modmanager.lua, beamng.log test 2026-12-14).
- setExtensionUnloadMode adds the extension to the list loaded after all mods. (game install: lua/ge/main.lua setExtensionUnloadMode, manualUnloadExtensions, loadManualUnloadExtensions; lua/ge/extensions/core/modmanager.lua modScript handling). Measured: 'manual' adds the name to the manual-unload list kept across map switches; modmanager loads that list after running all modScripts.. **Correction:** setExtensionUnloadMode(ext,'manual') adds it to the manual-unload list, which survives level unloads; modmanager loads that list after all modScripts run. 'auto' removes it.

**Confirmed**

- Extension files go in lua/ge/extensions/, lua/vehicle/extensions/ or lua/common/extensions/ inside a mod; the folder decides which VM can use them. ([official docs](https://documentation.beamng.com/modding/programming/extensions/))
- GELUA code lives under /lua/ge/, VLUA under /lua/vehicle/, UI under /ui/; /lua/common/ holds shared libraries but is not a message channel. ([official docs](https://documentation.beamng.com/modding/programming/virtualmachines/))
- In a packed zip, lua and scripts are valid top-level folders; scripts usually holds basic scripts that load Lua extensions. ([official docs](https://documentation.beamng.com/modding/mod-support/mod_packing/))
- The first folder inside a mod zip must be a content folder (vehicles, lua, scripts...), not the mod name. ([official docs](https://documentation.beamng.com/modding/mod-support/mod_packing/))
- Official code style: lowerCamelCase folders/files, camelCase functions and variables, two-space indent. ([official docs](https://documentation.beamng.com/modding/programming/languages/))
- An extension is a Lua file returning a table conventionally named M whose members are its public API. ([official docs](https://documentation.beamng.com/modding/programming/extensions/))
- Extensions are the preferred module system; Lua module is deprecated. ([official docs](https://documentation.beamng.com/modding/programming/languages/))
- M.dependencies lists extensions loaded/unloaded with yours, and hooks run in dependency order. ([official docs](https://documentation.beamng.com/modding/programming/extensions/))
- extensions.load('myMod_myExtension') loads extensions/myMod/myExtension.lua; extensions are not loaded until code loads them. ([official docs](https://documentation.beamng.com/modding/programming/extensions/))
- extensions.unload removes an extension; idle extensions waste resources and framerate. ([official docs](https://documentation.beamng.com/modding/programming/extensions/))
- extensions.hook('name') calls that function in every loaded extension. ([official docs](https://documentation.beamng.com/modding/programming/extensions/))
- Calling extensions.someExt.fn() is discouraged: lowers framerate and auto-loads the extension. ([official docs](https://documentation.beamng.com/modding/programming/extensions/))
- Launch argument -onLevelLoad_ext <extension> loads an extension each time a level finishes loading. ([official docs](https://documentation.beamng.com/modding/programming/launch_arguments/))
- modScript.lua goes at scripts/<uniqueName>/modScript.lua in the mod. ([community](https://www.beamng.com/posts/1879215))
- The mod manager mounts mod files and runs /scripts/*/modScript.lua. ([community](https://www.beamng.com/posts/1861280/))
- Documented hooks/fields: onExtensionLoaded, onUpdate (per graphics frame), onGuiUpdate (per UI frame), state, onSerialize, dependencies. ([official docs](https://documentation.beamng.com/modding/programming/extensions/))
- There is no central hook list; read lua/ge/main.lua and lua/common/extensions.lua. ([official docs](https://documentation.beamng.com/modding/programming/extensions/))
- onExtensionUnloaded is a hook used in BeamNG's debugger example extension. ([official GitHub repo](https://github.com/BeamNG/vscode-lrdb/blob/master/Readme_BeamNG.md))
- VLUA updates at physics step 2000 Hz (onPhysicsStep) or graphics step (onGraphicsStep); GELUA via update() in lua/ge/main.lua or onGuiUpdate; graphics >= 20 Hz. ([official docs](https://documentation.beamng.com/modding/programming/virtualmachines/))
- Vehicle-local Lua at vehicles/<vehicle>/lua/<file>.lua exports M functions callable from actions; engine calls onInit, onReset, updateGFX(dt). ([official docs](https://documentation.beamng.com/modding/input/vehicle-specific-bindings/))
- Controllers are Lua sub-modules called from the JBeam controller section; fileName is the documented required argument. ([official docs](https://documentation.beamng.com/modding/vehicle/sections/controller/))
- Vanilla controllers live in the install under lua/vehicle/controller. ([official docs](https://documentation.beamng.com/modding/vehicle/sections/controller/))
- Deactivating a mod does not unload its extensions; modders must unload them, e.g. in onModDeactivated. (game install: lua/ge/extensions/core/modmanager.lua deactivateMod). Measured: deactivateMod unmounts, fires onModDeactivated, signals file changes; no extension unload.
- onWorldReadyState(state) fires on level load with state 2 when in a level. (game install: lua/ge/main.lua worldReadyState handling). Measured: Hook fired with state 2 after level load completes and player vehicle materials are ready (or 5 s timeout).
- lua/vehicle/extensions/auto/ files load automatically for all vehicles. (game install: lua/vehicle/main.lua: extensions.loadModulesInDirectory('lua/vehicle/extensions/auto'); folder absent in stock install). Measured: Vehicle main loads every module in that folder for each vehicle after JBeam parsing.
- core/modmanager.lua finds every modScript.lua under /scripts/ (recursive) and runs it after the mod manager is ready (game install: lua/ge/extensions/core/modmanager.lua). Measured: FS:findFiles('/scripts/', 'modScript.lua', -1, ...) then dofile each, after onModManagerReady.
- Loading extensions from modScript is marked deprecated in a code comment but still supported (game install: lua/ge/extensions/core/modmanager.lua). Measured: Comment above the modScript block: deprecated, kept for backward compatibility; extensions.load is wrapped.
- extensions.load in a modScript without a prior setExtensionUnloadMode(name, 'manual') logs a warning; the game then sets manual mode itself (game install: beamng.log, BeamGraph test mod 2026-12-14). Measured: W initDB.modScript warning logged, extension bgtest_hello loaded and logged 'loaded'.

<!-- beamgraph:sources:end -->
