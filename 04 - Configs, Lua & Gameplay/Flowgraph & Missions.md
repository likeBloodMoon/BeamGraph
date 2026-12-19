---
type: gameplay
system: lua
file: "*.flow.json & *.jbeam (triggers2)"
connects_from:
  - "[[Virtual Machines (VLUA, GELUA & UI)]]"
  - "[[Vehicle Lua (vlua) & Electrics]]"
connects_to:
  - "[[Level Structure & items.level.json]]"
  - "[[Mod Migration Guide (v0.37 to v0.40)]]"
  - "[[Missions & Legacy Scenarios]]"
  - "[[Flowgraph Files & Editor (.flow.json)]]"
---

# Flowgraph & Missions

<!-- beamgraph:status:start -->
> [!success] Checked: 8 statements, last on 2026-12-12
> 7 confirmed, 1 corrected after the check. 1 of them measured in a game install. Details in [[#Sources & verification status|the list at the end]].
<!-- beamgraph:status:end -->

See also: [[Missions & Legacy Scenarios]] (mission folders, Mission Editor, `info.json` keys) and [[Flowgraph Files & Editor (.flow.json)]] (editor, pins, variables).

BeamNG's Flowgraph is a node-based visual scripting system for building scenarios, missions, custom triggers and interactive gameplay loops without writing Lua boilerplate. It runs in `GELUA`: in game 0.40.6.0 its code (manager, graph, nodes, modules) lives in `lua/ge/extensions/flowgraph/`. The Flowgraph docs don't state the VM.

## Mission project templates

When you create a new Flowgraph mission in the World Editor, choose one of three built-in templates:

1. `Empty Project`: a blank canvas for custom tooling or graphs that are not missions.
2. `Barebones Mission Template`: the standard three states, Intro → Gameplay → Outro.
3. `Simple Scenario-like Template`: comes wired with a player reset loop (the `R` key restarts from the intro/start state) and more preset elements than the barebones template. Its prefab must sit in the mission folder under a predefined file name ([[Flowgraph Files & Editor (.flow.json)]]).

### Mission lifecycle rules

- Wire the reset trigger back to the start/intro state, so pressing `R` recovers the mission if the vehicle gets stuck.
- End the final Outro state with a Fade to Black node. The mission manager then unloads spawned mission prefabs automatically and fades back in before it returns control to Freeroam.

## In-vehicle interactions (`triggers2`)

`triggers2` was introduced in v0.31+ as the successor to the legacy `triggers` section. It defines clickable 3D hot-spots on a vehicle (for example door handles, parking brakes, ESC mode switches and hood latches, which official vehicles use) that fire vehicle Lua actions or toggle `electrics.values` directly in first-person or walking mode.

In v0.40, parking-brake triggers were added to all official vehicles. The generic headlight trigger (Bruckell Nine) and the ESC-mode trigger (Bruckell Bastion) were per-vehicle changes, not a global standardization. Check the vanilla `common` trigger definitions before you write your own. (BeamGraph tooling, not part of the game: `scripts/build_refs.py` writes an index of the interaction maps into `_ref/`.)

## v0.40 rally stage clocks and pacenotes

- Stage authors can build custom animated 3D countdown clocks (analog, 7-segment, matrix or bulb arrays). The clocks also render inside the stage start 3D preview panel.
- Since v0.40 the default rally pacenotes are Enthusiast (previously Pro). Enthusiast uses predefined pacenote metadata, so visual pacenotes are available. The notes do not say whether this works on custom mod stages, or whether Pro notes lack the metadata.

<!-- beamgraph:sources:start -->

---

## Sources & verification status

Checked claim by claim on 2026-12-12: 1 partly right, 7 confirmed. Anything not listed here has not been checked yet. Full table: [[Verification Ledger]].

**Partly right**

- Default rally pacenotes use Enthusiast notes with predefined metadata enabling visual pacenotes; Pro lack trigger metadata ([patch notes](https://beamng.com/game/news/patch/beamng-drive-v0-40)). **Correction:** Drop 'even on custom mod stages' unless verified.

**Confirmed**

- v0.40 Rally: custom animated 3D countdown clocks (analog, 7-segment, matrix, bulb) also used in stage start 3D preview panel ([patch notes](https://beamng.com/game/news/patch/beamng-drive-v0-40))
- Three mission project templates: Empty Project, Barebones Mission Template, Simple Scenario-like Template ([official docs](https://documentation.beamng.com/modding/gamemodes/missions/flowgraphmissions))
- Barebones template = Intro -> Gameplay -> Outro ([official docs](https://documentation.beamng.com/modding/gamemodes/missions/flowgraphmissions))
- Reset trigger (R) should loop back to Intro/start state ([official docs](https://documentation.beamng.com/modding/gamemodes/missions/flowgraphmissions))
- End Outro with Fade to Black; mission manager auto-unloads prefabs and fades back in ([official docs](https://documentation.beamng.com/modding/gamemodes/missions/flowgraphmissions))
- Flowgraph files are *.flow.json; missions live under gameplay/missions/... with info.json ([official docs](https://docs.beamng.com/modding/levels/gameplay_data/))
- Flowgraph runs in GELUA (game install: lua/ge/extensions/flowgraph/ (16 entries: manager.lua, graph.lua, nodes/, modules/ ...)). Measured: Flowgraph code lives in the GE Lua extensions tree.

<!-- beamgraph:sources:end -->
