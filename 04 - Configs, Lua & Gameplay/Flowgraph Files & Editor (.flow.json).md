---
type: reference
system: gameplay
researched: 2026-12-14
connects_to:
  - "[[Missions & Legacy Scenarios]]"
  - "[[Flowgraph & Missions]]"
  - "[[What Official Content Uses (game 0.40.6.0)]]"
---
# Flowgraph Files & Editor (.flow.json)

<!-- beamgraph:status:start -->
> [!success] Checked: 16 statements, last on 2026-12-19
> 15 confirmed, 1 corrected after the check. 1 of them measured in a game install. Details in [[#Sources & verification status|the list at the end]].
<!-- beamgraph:status:end -->

> Researched 2026-12-14 · Game version in sources: not stated (pages last modified 2021 to 2025). Inline markers like [S1] point to the Sources list at the end of this note.


Flowgraph is BeamNG.drive's node-based visual scripting system. You wire nodes together in an editor instead of writing Lua, and it is how custom missions and interactive level logic are usually built. Projects are saved as `.flow.json` files. Read this when you build a Flowgraph mission, or when an agent has to find, ship or reason about a `.flow.json` in a mod. The docs say the Flowgraph documentation is still incomplete [S1].

## Why it exists

Before Flowgraph, custom level and mission logic meant understanding and extending the game's Lua code; Flowgraph lets you arrange that logic visually [S8].

## Opening and running the editor

- Press `F11` for the World Editor, then Window -> Gameplay -> Flowgraph Editor [S2][S3].
- With no project open, a Welcome window appears; "EditorBasics" under Basic Examples is the suggested start [S2].
- Run with the play button in the Main window toolbar (or from the Task Manager window); stop with the stop button, also available in the FG Monitor [S2][S3].
- A scenario with an associated Flowgraph file also starts its project when the scenario starts and the World Editor is opened [S3].

## Saving projects

- File menu: New Project, Load Project…, Recent Files…, Restore… (earlier versions), Save, Save as; `Ctrl+S` also saves [S3].
- Projects are plain JSON files with the extension `.flow.json` [S3][S10].
- A project does not depend on a level or scenario and can be stored in any folder [S3].
- For missions, the `*.flow.json` sits in the mission folder `gameplay/missions/<level>/<type>/<name>/` [S11]. See [[Missions & Legacy Scenarios]].
- Two official level `info.json` files in game 0.40.6.0 have a `flowgraphs` key ([[What Official Content Uses (game 0.40.6.0)]]). This suggests levels can list Flowgraph projects to load; the docs do not describe the key.

## What a project file holds

A project saved by game 0.41.0.0 is one JSON object with `name`, `description`, `authors`, `version` (0.2), `graphs`, `stateGraphId`, `variables` and `macros`. `graphs` maps graph IDs to graphs; each graph has `nodes` (keyed by node ID, each with a `type` such as `events/onUpdate` or `debug/log`, plus `dynamicMode` and `hardcodedPins` for values typed into the node) and `links`, a list of `[fromNode, outPin, toNode, inPin, ...]` entries. A new project has a "New State" graph with an On Update node and a "States" graph that enters it. [[Golden Starters Index|The Flowgraph mission starter]] is such a file, written by the game, with one Log node added.

## Core concepts

- Nodes take inputs, do something, and give outputs. Most only act when they receive flow [S5][S6].
- Pins: inputs on the left, outputs on the right. Types: Flow, Bool, Number, String, Vec3, Quat, Color, Any, Table [S5]. Links join an output to an input of matching type [S2][S5].
- Flowgraph vs stategraph: a flowgraph is driven by an "On Update" node (pins enterState, flow, exitState); a stategraph has no flow and switches states on/off from "State Entry" to "State Exit" [S5].
- Transitions move between states; "Transition" node in a flowgraph, "State Exit" in a groupstate. Values pass between states through transition variables ("Get Transition Variables"), with names matching exactly [S5].
- Continuous vs impulse flow: continuous flow arrives every frame; impulse flow is a single frame. The "Once" node turns continuous flow into an impulse [S6].
- Order: graphs read left to right from onUpdate; the order between branches of one output is not guaranteed [S6].
- Variables: "Current Graph" variables (one graph) or Manager variables (whole project). Any pin type except Table and Flow. A set value only applies at the end of the frame [S7].

## Mission templates

When you create a Flowgraph mission you pick a template [S4] (short version in [[Flowgraph & Missions]]):
- Empty Project (advanced)
- Barebones Mission Template: states Intro, Gameplay, Outro. Intro starts faded to black and must contain a "Fade from black" node; Outro should end with a fade to black [S4].
- Simple Scenario-like Template: adds a reset loop (R key) and more preset elements [S4]. Its documented layout: Loading, Intro, a Gameplay group state with parallel Arrive / Time Limit / Retry Detector states, Reset fade and Outro [S9]. Its prefab must sit in the mission folder under a predefined file name that the page does not give [S9].

## Common mistakes

- Setting one variable from several places; order is not guaranteed, so use the merge options or one setter [S7].
- Reading a variable in the same frame it was set and expecting the new value [S7].
- Feeding continuous flow into an impulse input such as a Countdown "reset" [S6].
- Forgetting the "Fade from black" node in a mission Intro, which leaves the screen black [S4].

## For AI agents

- Extension: `.flow.json` (plain JSON) [S3][S10]. In a mission it lives next to `info.json` [S11].
- Do not hand-write `.flow.json` from scratch: no node schema is documented on the pages read. Create it in the editor, then edit small values.
- Pin types to expect: Flow, Bool, Number, String, Vec3, Quat, Color, Any, Table [S5].
- Verify in the install: open a stock mission folder with a `*.flow.json` to see the real structure before editing.

## Sources
- [S1] Flowgraph: https://documentation.beamng.com/modding/flowgraph/ (official)
- [S2] Flowgraph Quickstart: https://documentation.beamng.com/modding/flowgraph/quickstart/ (official)
- [S3] Flowgraph Editor: https://documentation.beamng.com/modding/flowgraph/editor/ (official)
- [S4] Flowgraph Missions: https://documentation.beamng.com/modding/gamemodes/missions/flowgraphmissions/ (official)
- [S5] Elements: https://documentation.beamng.com/modding/flowgraph/introduction-to-flowgraph/elements/ (official)
- [S6] Flow: https://documentation.beamng.com/modding/flowgraph/introduction-to-flowgraph/flow/ (official)
- [S7] Variables: https://documentation.beamng.com/modding/flowgraph/introduction-to-flowgraph/variables/ (official)
- [S8] Introduction to Flowgraph: https://documentation.beamng.com/modding/flowgraph/introduction-to-flowgraph/ (official)
- [S9] Flowgraph Mission Example (scenario-like): https://documentation.beamng.com/modding/gamemodes/missions/flowgraphmissions/completingscenariolikeflowgraph/ (official)
- [S10] File formats: https://documentation.beamng.com/modding/file_formats/ (official)
- [S11] Level Gameplay Data: https://documentation.beamng.com/modding/levels/gameplay_data/ (official)

<!-- beamgraph:sources:start -->

---

## Sources & verification status

Checked claim by claim on 2026-12-14: 1 partly right, 15 confirmed. Anything not listed here has not been checked yet. Full table: [[Verification Ledger]].

**Partly right**

- Scenario-like template prefab must be in the mission folder under a predefined name not given. ([official docs](https://documentation.beamng.com/modding/gamemodes/missions/flowgraphmissions/completingscenariolikeflowgraph/))

**Confirmed**

- Flowgraph is a node-based visual scripting system for gameplay logic. ([official docs](https://documentation.beamng.com/modding/flowgraph/))
- Flowgraph documentation is incomplete. ([official docs](https://documentation.beamng.com/modding/flowgraph/))
- Flowgraph Editor opens via F11 then Window > Gameplay > Flowgraph Editor. ([official docs](https://documentation.beamng.com/modding/flowgraph/quickstart/))
- Flowgraph projects are plain JSON files with extension .flow.json. ([official docs](https://documentation.beamng.com/modding/flowgraph/editor/))
- A Flowgraph project is independent of level/scenario and can be stored in any folder. ([official docs](https://documentation.beamng.com/modding/flowgraph/editor/))
- Projects save via File > Save/Save as or Ctrl+S; Restore reaches earlier versions. ([official docs](https://documentation.beamng.com/modding/flowgraph/editor/))
- Pin types are Flow, Bool, Number, String, Vec3, Quat, Color, Any, Table. ([official docs](https://documentation.beamng.com/modding/flowgraph/introduction-to-flowgraph/elements/))
- Flowgraphs run from On Update; stategraphs have no flow and go State Entry to State Exit. ([official docs](https://documentation.beamng.com/modding/flowgraph/introduction-to-flowgraph/elements/))
- Transition variables pass values between states and names must match exactly. ([official docs](https://documentation.beamng.com/modding/flowgraph/introduction-to-flowgraph/elements/))
- Impulse flow is one frame; the Once node converts continuous flow to impulse. ([official docs](https://documentation.beamng.com/modding/flowgraph/introduction-to-flowgraph/flow/))
- Execution order between branches of one output is not guaranteed. ([official docs](https://documentation.beamng.com/modding/flowgraph/introduction-to-flowgraph/flow/))
- Variable values set apply only at the end of the frame; Table and Flow types not allowed. ([official docs](https://documentation.beamng.com/modding/flowgraph/introduction-to-flowgraph/variables/))
- Flowgraph mission templates: Empty, Barebones (Intro/Gameplay/Outro), Simple Scenario-like. ([official docs](https://documentation.beamng.com/modding/gamemodes/missions/flowgraphmissions/))
- Mission Intro starts faded to black and needs a Fade from black node. ([official docs](https://documentation.beamng.com/modding/gamemodes/missions/flowgraphmissions/))
- A project saved by the game has name, description, authors, version 0.2, graphs, stateGraphId, variables and macros; nodes carry type, dynamicMode and hardcodedPins; links are [fromNode, outPin, toNode, inPin, ...] lists (game install: scripts/test_flowgraph_starter_ingame.py, gridmap_v2, game 0.41.0.0, 2026-12-19). Measured: core_flowgraphManager.addManager():_onSerialize() in game 0.41.0.0, with a debug/log node added through graph:createNode and createLink; the saved file loaded again with loadManager.

<!-- beamgraph:sources:end -->
