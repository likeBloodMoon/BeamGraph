# BeamGraph (v1.7.0-beta)

BeamGraph is a set of notes and tools for making BeamNG.drive mods. It has an Obsidian vault that explains how mod files connect, a linter that checks a mod before you load it, copy-paste starter files, and a rule pack for AI coding agents. Each statement in the notes points to where it comes from: the official documentation, official patch notes, a BeamNG staff post, or a read-only check of a real game install (0.40.6.0). Community sources are labelled.

![The BeamGraph vault as a link graph, with notes coloured by folder](docs/images/graph.png)

*The vault's 78 notes and their links, coloured by folder. Rendered from the notes themselves in the style of Obsidian's graph view.*

## What it covers

| Area                                                                                                                               | Folders      |
| :--------------------------------------------------------------------------------------------------------------------------------- | :----------- |
| Vehicles: Blender and Collada, JBeam and physics, powertrain, materials and textures, configs, vehicle Lua                         | `01` to `04` |
| Levels: folder layout, terrain and heightmaps, roads and AI traffic, World Editor, sky and lighting                                | `05`         |
| Missions, Flowgraph and bus routes                                                                                                 | `04`         |
| Script mods: Lua extensions, messages between game, vehicle and UI code, key bindings, OutGauge and MotionSim                      | `10`         |
| UI: HUD apps (Vue and the older AngularJS), Vue UI mods, in-car screens, translations                                              | `11`         |
| Packing, overwrites, repository rules, troubleshooting, licensing                                                                  | `12`         |
| Fixing mods after game updates                                                                                                     | `06`         |
| Starter files: vehicle part, config, materials, license plate, level snippets, Vue HUD app, Vue UI mod, Lua extension, translation | `07`         |

## How much is checked

| Status                                                        | Claims |
| :------------------------------------------------------------ | -----: |
| Confirmed by a primary source or the install                  |    699 |
| Partly right (corrected in the notes)                         |    151 |
| Contradicted (corrected)                                      |     21 |
| Outdated (corrected)                                          |      1 |
| Advice (a recommendation, not something that is true or false) |      4 |
| No source found (each says what would settle it)              |      4 |

That is 880 claims, checked on 2026-12-12 and 2026-12-14. Each note ends with its own list of sources, and the full table is in `09 - Sources & Verification/Verification Ledger.md`. The rules for AI agents carry IDs and an evidence tag each; see `09 - Sources & Verification/Rule Index.md`.

On game 0.40.6.0 the extractor reads all 125 official vehicle folders without a parse error, including all 373 mesh files. The linter reports 10 error lines and 1,521 warning lines across the official vehicles. The errors are leftovers in the official files, and every kind of warning is explained in `09 - Sources & Verification/Linter Findings on Official Content (game 0.40.6.0).md`. On game 0.41.0.0 (released 2026-12-15) the extractor reads all 127 official vehicle folders without a parse error and `verify-rules` gives the same results; the one modding-relevant change found is that official vehicles dropped most dummy glowMap-key materials, which the linter now handles. Notes measured on 0.40.6.0 say so.

This is a beta. The UI, script and translation starters were tested in game 0.40.6.0. Unless a note says otherwise, the rest has not been tested in game yet. A first evaluation with AI agents showed no gain from BeamGraph on ten small tasks (`08 - QA & Dogfood Test Report/Agent Evaluation (2026-12-14).md`). If you find something wrong, open an issue with the "statement is wrong or outdated" form.

## Ways to use it

### Read it in Obsidian

Download or clone the repository and open the folder with **Open folder as vault**. Start at `00 - Start Here/index.md`. If you are new to modding, `New to BeamNG Modding` and the three walkthroughs (first config, first part, first skin) are the place to begin. The five `.canvas` diagrams in `99 - Templates & Canvases/` are also on the page `Pipeline Diagrams` as images. `Ctrl + G` (`Cmd + G` on macOS) opens the graph view. No community plugins are needed.

### Read it as one file

`dist/BeamGraph-v1.7.0-beta-SingleFile.md` holds the whole vault in one file. Put it in your phone's Obsidian folder or attach it to an AI chat. `python scripts/build_bundle.py` rebuilds it.

### Check a mod with the linter

Run the linter on an unpacked mod folder or a `.zip` before you start the game. It checks JBeam, materials and meshes, and also the zip layout, HUD apps, Vue UI mods, level and mission `info.json` files, translation file names, and files that would replace game files.

```bash
python scripts/lint_mod.py examples/beamgraph_kart.zip
```

The test suite for the linter and tools:

```bash
python scripts/test_beamgraph.py
```

### Use real values from your own install

BeamGraph ships no game data. `scripts/beamgraph.py` reads your installed copy without changing it and builds a local index of parts, slots, node and beam counts, powertrain trees and values, each with the file it came from. The index lives in `_ref/`, which git ignores. Do not commit or publish it, because it is derived from game content.

```bash
python scripts/beamgraph.py extract            # or: --game "<path to BeamNG.drive>"
python scripts/beamgraph.py query covet
python scripts/beamgraph.py query covet powertrain --verbose
python scripts/beamgraph.py query covet nodes --part covet_body     # node positions, to find attachment points
python scripts/beamgraph.py query covet meshes door                 # mesh names in the vehicle's .dae files
python scripts/beamgraph.py query electrics signal                  # electrics value names the game sets
python scripts/beamgraph.py query levels                            # what official levels contain, as counts
python scripts/beamgraph.py scaffold covet covet_mod --name mymod   # a minimal add-on part for that slot
python scripts/beamgraph.py verify-rules       # tests BeamGraph's rules against official content
python scripts/beamgraph.py lint-vanilla       # what the linter reports on official vehicles
python scripts/lint_mod.py path/to/your_mod    # checks add-on parts against their base vehicle
python scripts/ingame_test.py --mod path/to/your_mod --model covet --config vehicles/covet/my.pc
                                               # loads the mod in the game (throw-away user folder) and reports what loaded
```

With the index, the linter also checks a mod's mesh names, powertrain inputs and electrics names against the game, and reports files that would replace game files.

`python scripts/build_refs.py` builds the older reference indexes in the same folder.

### Give it to an AI coding agent

Copy `agent-pack/AGENTS.md`, `agent-pack/CLAUDE.md`, `agent-pack/.cursor/rules/*.mdc` and `agent-pack/skills/` into your mod project. Claude Code, Cursor, Codex or Copilot then work from the sourced rules and look up real values in your install. `AGENTS.md` is generated from `sources/rules.json`, so each rule has an ID and shows whether it rests on the docs, on an install check or on a rule of thumb. The skills folder has step lists for common jobs: add a config, add a bolt-on part, build a HUD app, write a Lua extension, start a level from a heightmap, repair a mod after an update, and prepare a release. You can also connect the vault over MCP (`agent-pack/mcp-config.example.json`, server `scripts/beamgraph_mcp.py`).

## Where to start

- New to modding: `00 - Start Here/New to BeamNG Modding.md`, with `Glossary.md` open next to it.
- Working with an AI agent: `00 - Start Here/Using BeamGraph with AI Agents.md`.
- Plans: [`ROADMAP.md`](ROADMAP.md). Helping out: [`CONTRIBUTING.md`](CONTRIBUTING.md).

## Website

The vault is also built as a website with Quartz 4 at https://likebloodmoon.github.io/BeamGraph/: search, backlinks and an interactive graph of the notes. Each note opens with how many of its statements were checked. `.github/workflows/pages.yml` builds and publishes it to GitHub Pages on every push. Setup is in `web-quartz/README.md`.

## License

- Notes, starters, diagrams and `dist/` (`*.md`, `*.canvas`): [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/)
- Scripts, linter, agent rules and web configs (`scripts/`, `agent-pack/`, `web-quartz/`): [MIT](https://opensource.org/licenses/MIT)

BeamGraph is an unofficial community project, not affiliated with or endorsed by BeamNG GmbH. BeamNG.drive is a trademark of BeamNG GmbH.
