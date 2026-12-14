---
type: scripting
system: lua
file: /vehicles/<name>/lua/*.lua & *.jbeam (electrics)
connects_from:
  - "[[Mod Folder Anatomy & VFS]]"
  - "[[JBeam Anatomy & Slots]]"
  - "[[Powertrain Architecture]]"
  - "[[Virtual Machines (VLUA, GELUA & UI)]]"
  - "[[Slidenodes, Rails & Controllers]]"
  - "[[Triggers2 & Interaction Maps]]"
connects_to:
  - "[[Flexbodies & Props Binding]]"
  - "[[Hydros, Torsionbars & Deformation]]"
  - "[[GlowMaps & Vehicle Lighting]]"
  - "[[Flowgraph & Missions]]"
  - "[[Lua Extensions & Script Mods]]"
  - "[[Custom Input Actions & Key Bindings]]"
  - "[[Cross-VM Messaging (GELUA, VLUA & UI)]]"
  - "[[HUD App Data Flow (Streams, bngApi & guihooks)]]"
  - "[[UDP Protocols (OutGauge, MotionSim & Custom)]]"
---

# Vehicle Lua (`vlua`) & Electrics

See also: [[Lua Extensions & Script Mods]], [[Custom Input Actions & Key Bindings]], [[HUD App Data Flow (Streams, bngApi & guihooks)]] (electrics keys and units for gauges).

There are two ways to drive the global `electrics.values` vehicle signal bus: declarative JBeam `electrics` sections (v0.34+) and Vehicle Lua (`vlua`) modules that load automatically.

## Declarative JBeam `electrics` and smoothers (v0.34+, no Lua needed)

- Define `customValues` and `smoothers` directly in JBeam (`smootherType`: `"exponential"`, `"temporal"` or `"temporalNonLinear"`).
- To inspect all live electrics on the active vehicle, run `dump(electrics)` in the console (`~`).

## Custom vehicle Lua that loads automatically (`/vehicles/<name>/lua/*.lua`)

Any `.lua` file under `/vehicles/<vehiclename>/lua/` loads automatically for that vehicle and can export functions that `*.interaction.json` / `input_actions.json` call directly ([[Custom Input Actions & Key Bindings]]). Official sources disagree on the hook names. The [Vehicle-Specific Bindings docs](https://documentation.beamng.com/modding/input/vehicle-specific-bindings/) list `M.onInit()`, `M.onReset()` and `M.updateGFX(dt)`, while the example in the [first-vehicle-Lua-mod blog](https://beamng.com/game/news/blog/first-vehicle-lua-mod) uses `init` / `reset` / `updateGFX`. The game's own controller template exports `init`, `reset` and `updateGFX`. The example below uses the blog names; check a stock vehicle's `lua/` folder in your install before relying on either.

```lua
local M = {}

local function init()
  electrics.values.myShiftLight = 0
end

local function updateGFX(dt)
  local rpm = electrics.values.rpmTacho or 0  -- documented key; `rpm` is not in the official list
  electrics.values.myShiftLight = (rpm > 6800) and 1 or 0
end

M.init = init
M.reset = init
M.updateGFX = updateGFX
return M
```

- Put 99% of mod logic in `updateGFX(dt)`. Keep per-physics-step code for direct force/torque control only, with zero allocations, because per-step code easily hurts performance. Officially the 2000 Hz physics step runs via `onPhysicsStep` in `lua/vehicle/main.lua`. In game 0.40.6.0, `lua/vehicle/controller.lua` calls a controller's `update(dt)` on every physics step (2000 Hz; `updatePhysicsStep` is only the label the profiler uses for it), but `updateFixedStep(dt)` only every 1/100 s (100 Hz). Community posts that call `updateFixedStep` 2000 Hz are wrong.
- A vehicle extension (not a controller) gets the physics step differently: call `enablePhysicsStepHook()` once, for example in `onExtensionLoaded`, and export `M.onPhysicsStep(dtPhys)`. `lua/vehicle/main.lua` in 0.40.6.0 defines `enablePhysicsStepHook` and passes `onPhysicsStep` on to extensions; a [forum thread](https://www.beamng.com/threads/onphysicsstep-not-firing-updategfx-needs-a-manual-kick-to-start.106131/) (community) shows the same pattern. Extensions in `lua/vehicle/extensions/auto/` load for every vehicle.
- Reset hooks differ by module type (measured on game 0.40.6.0). Controllers in `lua/vehicle/controller/` export `M.reset`: 90 of 113 stock controller files do, none export `M.onReset`. If a controller has no `reset`, `controller.lua` calls its `init` again on reset. Vehicle extensions get the `onReset` hook instead (12 stock files in `lua/vehicle/extensions/` export `M.onReset`). Export the right one so pressing `R` clears timers and smoothers.

<!-- beamgraph:sources:start -->

---

## Sources & verification status

Checked claim by claim on 2026-12-12: 2 contradicted, 2 partly right, 6 confirmed. Anything not listed here has not been checked yet. Full table: [[Verification Ledger]].

**Contradicted**

- Always export M.onReset so R clears state (linter warns if missing) (game install: lua/vehicle/controller.lua reset/resetSecondStage; lua/vehicle/controller/**/*.lua: 90 of 113 export M.reset, 0 export M.onReset; lua/vehicle/extensions/*.lua: 12 export M.onReset; lua/vehicle/main.lua hooks onReset). Measured: Controllers use M.reset (init is re-run if missing); onReset is the extension hook. A linter demanding M.onReset on controllers is wrong.. **Correction:** Controllers export M.reset (if absent, init is called again on reset). Vehicle extensions use the onReset hook. Neither is mandatory.
- updateFixedStep(dtSim) runs at 2000 Hz (game install: lua/vehicle/controller.lua: fixedStepTime = 1/100, updateWithFixedStep; lua/vehicle/main.lua onPhysicsStep calls controller.update). Measured: lua/vehicle/controller.lua 0.40.6.0: fixedStepTime = 1/100; cacheControllerFunctions adds controller.update to the per-step list and controller.updateFixedStep to the 100 Hz list.. **Correction:** updateFixedStep runs at 100 Hz (controller.lua: fixedStepTime = 1/100). The controller function called on every 2000 Hz physics step is `update(dt)`: cacheControllerFunctions registers controller.update for the physics step; 'updatePhysicsStep' is only its profiler label.

**Partly right**

- Vehicle-folder lua uses callbacks M.onInit / M.onReset / M.updateGFX ([official docs](https://beamng.com/game/news/blog/first-vehicle-lua-mod)). **Correction:** Sources disagree: the Vehicle-Specific Bindings docs list M.onInit(), M.onReset(), M.updateGFX(dt) for vehicles/<v>/lua/*.lua (https://documentation.beamng.com/modding/input/vehicle-specific-bindings/); the blog example uses init/reset/updateGFX (https://beamng.com/game/news/blog/first-vehicle-lua-mod); controllerTemplate.lua exports init/reset/updateGFX. Check a stock vehicle's lua folder.
- Controller hooks and electrics names (game install: lua/vehicle/controller/controllerTemplate.lua, lua/vehicle/controller.lua, lua/vehicle/electrics.lua). Measured: The game's own controller template exports init, reset and updateGFX; controller.lua also dispatches updateFixedStep. electrics.lua sets rpmTacho and computes boost from turboBoost and superchargerBoost, so turboBoost exists as an electrics value.. **Correction:** Start custom controllers from controllerTemplate.lua; turboBoost is a real electrics value.

**Confirmed**

- JBeam electrics section with customValues and smoothers, since v0.34 ([official docs](https://documentation.beamng.com/modding/vehicle/sections/electrics/))
- smootherType values exponential, temporal, temporalNonLinear ([official docs](https://documentation.beamng.com/modding/vehicle/sections/electrics/))
- Inspect electrics with dump(electrics) in console ([official docs](https://documentation.beamng.com/modding/vehicle/vehicle_system/electrics/))
- Any .lua under /vehicles/<name>/lua/ auto-loads for that vehicle ([official docs](https://beamng.com/game/news/blog/first-vehicle-lua-mod))
- Put most logic in updateGFX(dt), which runs per graphics frame ([BeamNG staff (forum)](https://www.beamng.com/goto/post?id=1107989))
- A vehicle extension receives the physics step by calling enablePhysicsStepHook() and exporting onPhysicsStep(dt) (game install: lua/vehicle/main.lua). Measured: main.lua defines enablePhysicsStepHook() and an onPhysicsStep(dtPhys) that calls extensionsHook('onPhysicsStep', dtPhys). controller.lua: fixedStepTime = 1/100, so updateFixedStep is 100 Hz.

<!-- beamgraph:sources:end -->
