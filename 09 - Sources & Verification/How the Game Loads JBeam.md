---
type: reference
system: jbeam
file: "lua/common/jbeam/*.lua, lua/vehicle/controller.lua"
connects_from:
  - "[[index]]"
  - "[[What Official Content Uses (game 0.40.6.0)]]"
connects_to:
  - "[[JBeam Anatomy & Slots]]"
  - "[[Pressure Wheels & Hubs]]"
  - "[[Slidenodes, Rails & Controllers]]"
---

# How the Game Loads JBeam

What the game's own Lua does with your JBeam, read from the `lua/` folder of BeamNG.drive 0.40.6.0. BeamNG's `NOTE_FOR_MODDERS.md` says the game folder is the best documentation and that a function you cannot find in `lua/` does not exist. Below is where each behaviour lives, so you can read it yourself. Nothing is copied from those files. Paths are relative to the game folder.

## Where the code is

| What | File or folder |
| :--- | :--- |
| Loader entry point and stage order | `lua/common/jbeam/loader.lua` |
| Reading `.jbeam` files, part lookup | `lua/common/jbeam/io.lua` |
| Slots (`slots`, `slots2`, `coreSlot`, allow/deny) | `lua/common/jbeam/slotSystem.lua` |
| `$variables`, `$=` expressions, `$components` | `lua/common/jbeam/variables.lua`, `expressionParser.lua` |
| Table headers and modifier rows | `lua/common/jbeam/tableSchema.lua` |
| Resolving node names in beams, triangles and other tables | `lua/common/jbeam/links.lua` |
| Node groups | `lua/common/jbeam/groups.lua` |
| Wheels | `lua/common/jbeam/sections/wheels.lua`, `sections/wheelTypes/` |
| Nodes and beams | `lua/common/jbeam/sections/nodeBeam.lua` |
| Cameras, meshes, paints, license plates and skins, occupants | other files in `lua/common/jbeam/sections/` |
| Controllers | `lua/vehicle/controller.lua`, `lua/vehicle/controller/` |
| Powertrain devices (31 modules) | `lua/vehicle/powertrain/` |
| Energy storage (4 modules) | `lua/vehicle/energyStorage/` |
| Electrics values | `lua/vehicle/electrics.lua` |

## Order of loading

According to `loader.lua`, a vehicle goes through these steps:

1. Find parts. All JBeam files of the vehicle's folders are read and the slot system picks one part per slot, starting from the main part, using the config's choices or each slot's default.
2. Variables. Variables are collected, `$components` and `$=` expressions are evaluated, and values are substituted.
3. The parts are merged into one vehicle table.
4. Tables. Header rows and modifier rows are turned into per-row options.
5. Links. Node names in beams, triangles and similar tables are resolved to nodes.
6. Nodes and beams are built, then occupants and cameras.
7. Wheels are generated, then group links, rotators, groups and scaling.
8. Optimisation and interaction data are added.
9. After that, per-object steps apply events, license plates and skins, colours and paints, meshes (flexbodies and props), materials and mirrors.

So a part never needs to contain every node it mentions. Names are resolved after all chosen parts are merged, so a beam may join a node of this part to a node of any other fitted part.

## Behaviours worth knowing

| Behaviour | Where | What it means for a mod |
| :--- | :--- | :--- |
| `slots2` is used when present, otherwise `slots` | `slotSystem.lua` | Both formats work; 2,084 official parts still use `slots` |
| A part fits a slot when its `slotType` is in `allowTypes` and not in `denyTypes` | `slotSystem.lua` | Deny wins |
| `"$.name"` becomes `$prefix` + `name` + `$suffix` | `variables.lua` | This is how one shared part yields nodes like `log1_03`; plain names are untouched |
| `FLT_MAX` and `MINUS_FLT_MAX` are replaced by infinity | `tableSchema.lua` | Write them as strings, as official files do |
| A row with `optional` set is skipped quietly when one of its nodes is missing | `links.lua` | Use `{"optional": true}` for beams to nodes that only exist with another part (official 0.40.6.0 files use it about 11,400 times: 9,822 in `beams`, the rest in `props`, `triangles`, `torsionbars` and `triggers2`) |
| `numRays` defaults to `10`; a wheel with `numRays` `0` is not built; hubcaps are only generated when `numRays` is even | `sections/wheels.lua`, `wheelTypes/hubWheels.lua` | Even is required for hubcaps, not for the wheel itself |
| `hubcapOffset` and `hubcapWidth` are both read | `wheelTypes/hubWheels.lua` | Both are real keys |
| With no `controller` section at all, the game adds `dummy` | `lua/vehicle/controller.lua` | Props need no controller; vehicles with an engine or gearbox must declare `vehicleController` (BG-JBEAM-001), and other drivable vehicles should (BG-JBEAM-002) |
| `vehicleController` is relocated to `vehicleController/vehicleController` | `lua/vehicle/controller.lua` | The name in JBeam stays `vehicleController` |
| Occupant slots are read from the `occupantSlots` section, with duplicate ids logged as errors | `sections/occupantSlots.lua` | The section lives in the game's `occupant_generic` part; vehicles enable `occupantSystem` and offer `seat_occupant` slots |

## Writing a controller

`lua/vehicle/controller/controllerTemplate.lua` is the game's own starting point. It exports `init`, `reset` and `updateGFX`. `controller.lua` also calls `update(dt)` on every physics step (2000 Hz) and `updateFixedStep(dt)` at 100 Hz on controllers that export them (BG-LUA-004). Read the template before writing a controller, and reuse the helpers BeamNG names in its note: `lua/common/utils.lua`, `lua/common/mathlib.lua` and `lua/ge/ge_utils.lua`. The game runs LuaJIT (Lua 5.1).

## Electrics names

`lua/vehicle/electrics.lua` is where the shared values are written. For example `rpmTacho` is the smoothed engine speed, and `boost` is the sum of `turboBoost` and `superchargerBoost`. To see every value on a running vehicle, use `dump(electrics.values)` in the vehicle Lua console.

## Common pitfalls

- Checking one part in isolation. Node names resolve across the whole assembled vehicle. Use `python scripts/lint_mod.py` with the index, which follows the same idea.
- Assuming a documented key is used. `emissiveIgnoreExposure` exists in the material editor code, yet no official vehicle material sets it. See [[What Official Content Uses (game 0.40.6.0)]].
- Version drift. These paths are from 0.40.6.0. After a game update, check them again.
