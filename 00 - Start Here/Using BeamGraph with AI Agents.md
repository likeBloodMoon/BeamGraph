---
type: guide
system: core
file: "agent-pack/AGENTS.md"
connects_from:
  - "[[index]]"
connects_to:
  - "[[Local Vehicle Data (beamgraph CLI)]]"
  - "[[Verification Ledger]]"
---

# Using BeamGraph with AI Agents

How to set up a coding agent (Claude Code, Cursor, Codex, Copilot) so it works from sourced rules and from your own game files.

## Setup

1. Put BeamGraph next to your mod project (clone or unzip it anywhere).
2. Copy the rulebook into the root of the mod project: `agent-pack/AGENTS.md`, `agent-pack/CLAUDE.md`, `agent-pack/.cursor/rules/`, `agent-pack/skills/`.
3. Index your game once. This only reads the game folder and changes nothing in it:
   ```bash
   python scripts/beamgraph.py doctor      # is the install found?
   python scripts/beamgraph.py extract     # builds _ref/ (git-ignored, do not publish)
   ```
4. Give the agent access to the index. Either let it run the CLI, or register the MCP server (`agent-pack/mcp-config.example.json`):
   ```json
   {"mcpServers": {"beamgraph": {"command": "python", "args": ["/ABSOLUTE/PATH/TO/BeamGraph/scripts/beamgraph_mcp.py"]}}}
   ```
5. Ask for the work, and ask the agent to cite the source file for every game value it relies on.

## What the agent can look up

| Need | CLI | MCP tool |
| :--- | :--- | :--- |
| Is the index there and current? | `doctor` | `index_status` |
| Which vehicles exist | `query list` | `list_vehicles` |
| Overview of a car | `query <model>` | `vehicle_summary` |
| Which part sits in which slot | `query <model> slots` | `slot_tree` |
| Drivetrain and values | `query <model> powertrain` | `powertrain` |
| One part in detail | `query <model> part <name>` | `get_part` |
| Where a slot type or section is used | `query find --slot-type / --section` | `find` |
| Which mesh names a vehicle's `.dae` files define | `query <model> meshes [text]` | `list_meshes` |
| Which nodes a part can attach to (id, position, part, groups) | `query <model> nodes [--part <name>] [--near x,y,z --radius r] [--group <g>]` | `list_nodes` |
| Which electrics value names exist | `query electrics [text]` | `list_electrics` |
| What official levels contain (classes, fields, counts) | `query levels`, `query find --class <Class>` | `level_stats` |
| Start an add-on part for a slot | `scaffold <model> <slotType> --name <prefix> --out <mod folder>` | none (it writes files, so it is CLI only) |
| Do BeamGraph's rules hold on official content? | `verify-rules` | `verify_rules` |

## Task recipes (skills)

Each recipe in `agent-pack/skills/` is a short list of steps with the notes to read first and a "Done when" check. The check is usually a clean `lint_mod.py` run plus a load in the real game: `python scripts/ingame_test.py` starts the game with a throw-away user folder, spawns the vehicle and config, and reports the parts the game chose and the log lines about the mod ([[In-Game Test Harness (ingame_test.py)]]). When the game is not on the same computer, the user does that test.

| Job | Skill | Starter |
| :--- | :--- | :--- |
| New trim of an existing car | `add-vehicle-config` | `Starter - Vehicle Config.pc` |
| Part that fits an existing slot | `add-bolt-on-part`, `wire-slots2-part` | `Starter - Minimal Vehicle Part.jbeam` |
| Gauge or readout on the HUD | `build-hud-app` | `Starter - Vue HUD App/` |
| Game or vehicle Lua logic | `write-lua-extension` | `Starter - GE Lua Extension.lua` |
| New map from a heightmap | `start-level-from-heightmap` | [[Starter - Level Snippets]] |
| Fix a mod after a game update | `repair-mod-after-update` | |
| Pack and publish | `prepare-mod-release`, `audit-mod-package` | |

The linter also checks the parts of a mod that are not vehicles: zip layout, HUD apps, Vue UI mods, level and mission `info.json`, translation file names, and files that replace game files (`[OVERWRITE]`, which needs the index from `extract`).

## Working rules for the agent

- The game folder is read-only. In the user folder, write only inside your own `mods/unpacked/<your_mod>/` folder (or your own zip in `mods/`); never touch other files there. Otherwise work in the mod project.
- Look values up instead of recalling them. When a rule in `AGENTS.md` and the index disagree, the index wins.
- Quote only the few lines of official files that are needed, with their path. Never copy whole official files into a mod.
- Finish with `python scripts/lint_mod.py <mod_folder_or_zip>` and report warnings as well as errors. If the game is installed, also load the mod with `python scripts/ingame_test.py` and report what it found.

## Limits

- The rules were checked against documentation on 2026-12-12; see [[Verification Ledger]] for what is confirmed and what is not. Checks against real installs are in progress ([[Install Cross-Check List]]).
- The linter is static. It cannot tell you how the mod drives.
- Node and beam counts exclude the wheel geometry the game generates at spawn.
