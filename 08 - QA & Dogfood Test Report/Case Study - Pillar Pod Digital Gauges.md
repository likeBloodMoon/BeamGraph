---
type: report
system: qa
file: "github.com/likeBloodMoon/Pillar-Pod-Digital-Gauges"
connects_from:
  - "[[index]]"
  - "[[Dogfood Mod Audit & Rating]]"
connects_to:
  - "[[Local Vehicle Data (beamgraph CLI)]]"
  - "[[How the Game Loads JBeam]]"
---

# Case Study: Linting a Published Add-On Mod

BeamGraph's linter was first written against a self-contained example kart. This is its first run on a real, published add-on mod: Pillar Pod Digital Gauges by likeBloodMoon (commit `cc94e11`, 2026-12-13), checked against the index of game 0.40.6.0. The results below are from the linter as of 2026-12-13. Checks for electrics names and for the base vehicle's mesh names were added afterwards (see [[Local Vehicle Data (beamgraph CLI)]]), so the two mesh warnings and the missed electrics fault would come out differently today; the fault-injection table has not been re-run since.

## The mod

| | |
| :--- | :--- |
| Type | Add-on parts for two official cars (`vehicles/covet/`, `vehicles/bx/`) with shared assets in `vehicles/common/pillar_pod_gauges/` |
| JBeam | 55 parts, 754 flexbody rows, no nodes or beams of its own |
| Uses from the base cars | Node groups, reference nodes for `triggers2`, slot types, two interior meshes |
| Also ships | 3 vehicle controllers (Lua), HTML screens, materials, an interaction map, a UI app |

A mod like this defines almost nothing it refers to, which the old linter could not handle.

## Result

| Run | Errors | Warnings |
| :--- | ---: | ---: |
| With the index (`_ref/` built from the install) | 0 | 2 |
| Without the index | 0 | 20, including one line saying that 288 references could not be verified |

The two warnings with the index:

1. No pre-cooked `.dds` files. BeamNG's own note asks mods to ship the cooked DDS files.
2. Two mesh names are not in the mod's `.dae` (`covet_grp_dash_instrumentpanel` and its right-hand-drive twin). They are the base car's own meshes, which the linter cannot see yet.

Apart from these, the mod is clean: every slot type it targets is offered by the base cars, every node and node group it uses exists there, no part name collides with an official part, and every controller, HTML file, material and variable it names exists.

## Would it have caught mistakes?

A clean result is only useful if the linter also notices faults. Sixteen single faults were injected into a copy of the mod, one at a time:

| Injected fault | Result |
| :--- | :--- |
| Misspelt reference node in `triggers2` | Error |
| `slotType` that no slot accepts | Error |
| Slot default part that does not exist | Error |
| Controller file that does not exist | Error |
| `htmlPath` to a missing file | Error |
| Part named like an official part | Error |
| Broken JBeam syntax | Error |
| `triggerEventLinks2` pointing at a missing trigger | Error |
| Misspelt node group in a flexbody | Warning |
| Misspelt mesh name in a flexbody | Warning (counted in the mesh summary) |
| Screen material that does not exist | Warning |
| Use of an undefined `$variable` | Warning |
| `actionsEnabled` naming an action that does not exist | Warning |
| Material texture path to a missing file | Warning |
| Misspelt electrics name (the exact injected spelling is not in this report; `turboBoost`, named here before, is a real electrics value) | Missed |
| Lua syntax error in a controller | Missed |

The linter noticed 14 of the 16: 8 as errors and 6 as warnings. The two misses are outside what a static JBeam check can see today.

## What the linter learned from this mod

None of these checks existed before this run. Each was added because this mod needed it:

- Meshes, materials, parts and variables shared between folders of the same mod
- `slotType` must be accepted by a slot of the base vehicle, `vehicles/common` or the mod
- A part must not reuse the name of an official part
- Slot default parts must exist
- `controller` rows must name a module the game or the mod ships
- `local://local/...` paths must point to a file in the mod
- `@material` names must exist
- `$variables` must be defined
- `actionsEnabled` ids are compared with the mod's interaction maps

Re-running all 125 official vehicle folders with the new checks gave 12 errors in 7 folders on 2026-12-13. Six were unresolved node references, and six were official parts that list a controller file the game does not ship. After the warning review on 2026-12-14 the same run gave 10 error lines ([[Linter Findings on Official Content (game 0.40.6.0)]]).

## An agent extends the mod (2026-12-19)

A second test asked whether BeamGraph is enough to change this mod as well as check it. An agent got a copy of the mod and could use only the BeamGraph notes, the agent pack, `beamgraph.py query` and the linter. It could not read the game install, the user folder or the internet. The task was a new option for the left pod: a speedometer in km/h, in the style of the existing "Automatic Mounting" parts, plus a `.pc` a tester can spawn.

What it made:

| File | Change |
| :--- | :--- |
| `vehicles/covet/covet_pillar_pod_gauges.jbeam` | New part `covet_dbg_boost_speedo_auto`, copied from the black tachometer part, with title "SPEED", a 0 to 240 km/h scale and a new slider for the scale end |
| `vehicles/common/pillar_pod_gauges/screen.html` | About six lines for a new `source: "speed"` that reads the `wheelspeed` electrics value (m/s) and shows km/h. The page has a fixed list of sources, so no existing setting could show speed |
| `vehicles/covet/bg_agent_speedo.pc` | The Covet's full default config with the pods and the new part |

The linter gave the same result before and after the change: no errors, and only warnings the mod already had. Loaded in game 0.41.0.0 with `scripts/ingame_test.py`, the car spawned from the new `.pc` with the new part fitted, the `dbgGauge` controller and the mod's `dbgAmbient` module loaded, `wheelspeed` was in the car's electrics, and the log had no lines from the mod. The run did not show the screen from the driver's seat, so it does not prove the digits read correctly while driving.

The agent reported four gaps; two are fixed:

- The official Covet default config lists three slots that are not in the 0.41 slot tree. Copying it, as the walkthrough says, made the linter warn. `query <model> config` now names such keys, and Walkthrough 1 explains them.
- The `AGENTS.md` title still said v1.5.0-beta. The title no longer carries a version.
- `query electrics` lists names without units, so the agent found the m/s unit for `wheelspeed` only by searching the notes. Still open.
- The dashboard screens note does not say whether `displayData` can rename or scale an electrics value, which might have avoided the HTML change. Still open; the official docs do not say either.

## Limits

- The linter run is static. The agent test loaded a changed copy of the mod in game, but no run has read the screens from the driver's seat.
- At the time of this run, electrics names, Lua code and HTML were not checked. Electrics names are checked now (as warnings); Lua code and HTML still are not.
- At the time of this run, base-vehicle mesh names were not in the index, so a misspelt mesh was only a warning. The index holds them now.
- One mod is one data point. Mods with their own nodes and beams exercise other checks.
