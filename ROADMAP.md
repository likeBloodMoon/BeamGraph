# BeamGraph roadmap to 2.0

BeamGraph serves two kinds of user:

- People who want to understand how a BeamNG.drive mod fits together: what the files are, how they connect, what a key means, why something broke.
- AI coding agents (and the people driving them) that build or repair mods. They need sourced rules and real values from the user's own game install, so they do not have to guess.

For both, every statement must be traceable to a source or to a file in an install, and nothing from the game is redistributed.

Status key: ✅ done · 🟡 started · ⬜ not started · 🔒 needs a real BeamNG.drive install

## Where it stands (v1.5.0-beta, 2026-12-14)

- ✅ 880 claims checked against official docs, patch notes, staff posts and a real install; corrections applied; ledger published in `09 - Sources & Verification/`. 4 claims remain without a source; each says what would settle it
- ✅ Linter corrected where the sources disproved its rules
- ✅ `scripts/beamgraph.py`: read-only extractor, query CLI, `verify-rules`, `lint-vanilla` (tested on a mock install in the test suite and run on a real one)
- ✅ Run on a real install (game 0.40.6.0, Windows/Steam): extractor indexes 125 vehicle folders with 0 parse errors; 23 measured findings in `sources/claims/F-install-0.40.6.json`; summary in `sources/install-checks/0.40.6.0.json`
- ✅ Coverage beyond vehicles: levels, missions, script mods, HUD apps and Vue UI mods, translations, packing and publishing (23 new notes, 385 sourced claims, 24 install findings)
- 🟡 Tested in game: the Vue HUD app, Vue UI mod, GE Lua extension, modScript and translation starters (0.40.6.0), and the example kart, which spawns, drives and steers (0.41.0.0). Not yet tested in game: the vehicle and level starters, and the recipes
- ✅ All notes and docs rewritten in plain language, with 67 inconsistencies between notes resolved against the sources and the install
- ✅ Publish audit: no game data, no personal or machine data, stricter `.gitignore`

## v1.5: proven on a real install

Goal: the extractor and the rules are checked against official content as well as against documentation.

- ✅ Run `extract` on a real install (Windows, Steam): parser, config resolution and version detection work; wheel settings and unconnected drivetrain branches now shown correctly
- ✅ `verify-rules`: 26 of 33 checks hold; the failing rules were rewritten or dropped (controller requirement, `numRays`, stiffness limit, `couplers` section)
- ✅ `lint-vanilla`: linter reworked (tolerant parser, vehicle-wide and index-based reference scope, add-on mods, `optional` beams, dynamic node ids). Errors on official content went from 9,516 on four vehicles to 12 on all 125. 118 vehicles are error-free, and the remaining errors are leftovers in official files
- ✅ Mesh names in the index: `extract` records the mesh names of every `.dae` per vehicle folder and for `vehicles/common`; `query <model> meshes`. On 0.40.6.0 all 373 official `.dae` files were read (37,217 names)
- ✅ Warnings on official content reviewed kind by kind (`Linter Findings on Official Content`): false positives fixed, references that resolve in another official vehicle no longer reported. On 0.40.6.0 the linter now gives 10 error lines and 1,521 warning lines, each kind documented as a true finding
- ✅ Install cross-check: the unverified claims were researched against the game's Lua, UI and archives and against the docs (2026-12-14). 51 of 55 were settled; the remaining 4 need an in-game test or have no source anywhere
- ✅ Level statistics built into `extract` (`_ref/levels.json`, `query levels`, `query find --class`). On 0.40.6.0 the numbers match the published note: 21 archives, 1,275 files, 152,004 object lines, 0 invalid
- ✅ `beamgraph.py doctor`: one command that says whether the install was found and whether the index exists and is current
- 🟡 Continuous integration: the workflow (Windows + Linux) runs on every push; check the first run on GitHub
- ✅ Linter checks for non-vehicle content (packing, HUD apps, Vue UI mods, levels, missions, translations, modScript, overwrites) run over the official HUD apps, missions and translations of 0.40.6.0; the rules that fired on official content were removed or weakened
- 🟡 Example kart's seat rebuilt the documented way (`seat_occupant` slot with `occupant_generic`, plus `occupantSystem`); it lints with 0 errors against the real index. The rebuilt kart spawns, drives and steers in game 0.41.0.0; the seat camera and lights are still to check

Exit test: `verify-rules` and `lint-vanilla` reports for one named game version are committed as summaries (counts only, no game data), and every failing rule is fixed or labelled.

## v1.6: agent toolkit

Goal: an agent can be pointed at the repo and work correctly without a human explaining BeamNG to it.

- ✅ MCP server (`scripts/beamgraph_mcp.py`): the index as tools for Claude Code, Cursor and other MCP clients (list vehicles, summary, slot tree, powertrain, part, find, rule check)
- ✅ One-page setup guide for agent users (`Using BeamGraph with AI Agents`)
- ✅ Stable rule IDs: `sources/rules.json` holds 129 rules with IDs like `BG-JBEAM-003`; `scripts/build_rules.py` generates `AGENTS.md` and the `Rule Index` from it and from the claims, tags each rule with its evidence, and fails when a `must` rule has no confirmed claim
- ✅ Index-aware linting: `lint_mod.py` resolves an add-on mod's nodes, groups, materials, parts, slot types, controllers, variables, mesh names, powertrain inputs and electrics names against its base vehicle and the game through the index, and reports mod files that replace game files
- ✅ `beamgraph.py scaffold <model> <slotType> --name <prefix>`: a minimal part for a slot type taken from the index; refuses unknown slot types, existing files and the game or user folder; its output passes the linter (not yet loaded in game)
- ✅ Skills for the common jobs: add a config, add a bolt-on part, build a HUD app, write a Lua extension, start a level from a heightmap, repair a mod after a game update, prepare a release (not yet run end to end by a fresh agent)
- 🟡 Agent evaluation set: two rounds. The first (`Agent Evaluation (2026-12-14)`) used 10 tasks scored on file contents: 52 of 53 checks with BeamGraph, 53 of 53 without. The second (`Agent Evaluation (2026-12-19)`) used 5 install-dependent tasks scored in game by `eval/score_install.py`: Opus and Haiku agents scored 23 of 23 with and without BeamGraph. No measurable gain so far; both arms hit the ceiling
- ✅ In-game test harness (`scripts/ingame_test.py`): loads mods in a fresh user folder, spawns configs and reports parts, mass, variables, log lines and a screenshot. It found that a `.pc` with a partial `parts` map falls back to each slot's JBeam default (rule `BG-CFG-003`)

Exit test: the evaluation set shows a measurable gain, and a fresh agent session completes "add a bolt-on part to a vanilla car" using only the repo.

Status of the exit test (2026-12-19): the first half is not met. Neither evaluation round showed a gain, and the second round's tasks were too easy to separate the arms. The second half is met: a fresh agent added a ballast part to the Covet's `covet_mod` slot using only the repo and the local index, and the part loads in game 0.41.0.0 (+2 nodes, +21 beams, +30.0 kg, no log lines). v1.6 ships with the first half open. Round 4 (2026-12-19, tasks the game folder does not answer well) met the rule for BeamGraph without the game folder (21.0 of 21 against 6.0 with no resources) but not with it (21.0 against 18.7, under the 3-check threshold); details in `Agent Evaluation (2026-12-19)`.

## v1.7: for people

Goal: someone who has never opened a `.jbeam` file can find their way.

- ✅ Reader path: `New to BeamNG Modding` (what a mod is made of, where files live, what to read in which order)
- ✅ `Glossary` of the terms used across the notes, each linked to its note and sources
- ✅ Three tested walkthroughs: first config (`.pc`), first bolt-on part, first skin (`Walkthrough 1` to `3`, mods in `examples/walkthroughs/`). Each one was loaded in game 0.41.0.0 with `ingame_test.py` before it was published; the skin with a screenshot
- ✅ "Why is it broken?" lookup rebuilt from real log messages: `collect_log_messages.py` loads 22 deliberately broken mods (`eval/faults/`) in game 0.41.0.0 and records the log, `build_log_lookup.py` turns it into the note `Why Is It Broken (Log Messages)`. Five of the mistakes write nothing to the log, and the note says so
- ✅ Website: the workflow `.github/workflows/pages.yml` builds the vault with Quartz 4 (search, backlinks, interactive graph) and publishes it to GitHub Pages at https://likebloodmoon.github.io/BeamGraph/. Each note opens with its verification status
- ✅ Screenshots and diagrams for the five pipelines (own images only): `canvas_to_svg.py` draws the five canvases as SVG images for the page `Pipeline Diagrams`, which the website can show; CI checks that they match the canvases. The README has a link-graph picture of the vault, and the skin walkthrough has an in-game screenshot
- ✅ Plain-language pass over the notes and docs: shorter sentences, fewer stacked terms, no decoration (2026-12-14). Putting examples before rules was not part of this pass

Exit test: two people who have not modded BeamNG complete a walkthrough without outside help.

Status of the exit test (2026-12-19): not run. It needs two people, and it has not been tried with any yet. v1.7 ships with the walkthroughs tested in game but not yet tested on readers.

## v1.8: depth and upkeep

Goal: the vault stays correct when the game changes.

- ✅ Game-update routine: `scripts/game_update.py` snapshots the old index, re-extracts, diffs, reruns `verify-rules`, `lint-vanilla`, the walkthroughs and starter tests in game and the broken-mod log collection, and writes a report with the manual steps left. Run on 0.41.0.0 on 2026-12-19; the result is the note `What Changed for Modders (0.41.0.0)`
- ✅ `beamgraph.py snapshot` and `beamgraph.py diff <old> <new>`: what changed between two game versions (vehicles, parts, slot types, configs, JBeam sections, controllers, electrics names, level classes and fields), as counts and names. Snapshots stay in `_ref/`. The first real comparison of two versions will be 0.41 to the next release, because 0.40.6.0 was gone from this machine before the tool existed
- ✅ Levels, UI apps and Flowgraph brought to the same standard as vehicles (install-checked, with starters): HUD apps, Vue UI mods, missions, translations and modScript loading checked against the install. The level snippets were loaded as a small level in game 0.41.0.0; the first version never finished loading, so they were rewritten to the folder layout official levels use, and the linter now warns about the mistakes it had. A Flowgraph mission starter, saved by the game's own Flowgraph code, is listed, loads and runs as a mission
- ✅ Contribution flow: `CONTRIBUTING.md`, issue form for "this claim is wrong", a pull request checklist, and `build_sources.py` (run in CI) refuses a claim record whose status needs a source but has no link or install path
- ✅ Coverage report: `scripts/build_coverage.py` writes a table in the README (rules with a confirmed source, notes checked claim by claim, claims by status, claims measured in an install); CI checks that it is current. It counts notes, not note sections, because claims are recorded per note

## v1.9: release candidate

- ✅ Dogfood on a real published mod (Pillar Pod Digital Gauges): linter run and fault-injection test written up in `Case Study - Pillar Pod Digital Gauges` (0 errors; 14 of 16 injected faults noticed). An agent with only BeamGraph added a speedometer option to the mod; it loaded in game 0.41 with the part fitted and no log errors. Two of the four gaps it found are fixed
- ✅ Every starter file spawned or loaded in-game on the current game version: all starters pass on 0.41.0.0 in one game start (`scripts/test_ingame_all.py`, about four minutes). The license plate test found a template token the game could not fill, now fixed
- 🟡 Tested on Windows and Linux; install detection covers Steam library folders and manual paths: one detector for all scripts covers every Steam library (`libraryfolders.vdf`), every drive letter, Flatpak and Snap Steam, `BEAMNG_HOME`, `BEAMNG_USER` and the ini's `userFolder`, and the test suite checks it on made-up Windows and Linux layouts. CI runs the offline suite on Windows and Ubuntu. Still to do: run the extractor and the in-game tests against a real Linux install
- ✅ Docs freeze, link check, licence review of every file: wikilinks are checked by the validator; `scripts/check_links.py` checks all 340 external links (6 moved or removed pages fixed or listed); `LICENSE` names every folder and `scripts/check_licences.py` checks each file against it; a privacy audit of every pushed commit, tag and release (2026-12-19) found no personal data, secrets or game files

## v2.0: definition of done

1. Every hard rule in `AGENTS.md` has a rule ID and evidence from the docs or from an install; heuristics are labelled as heuristics.
2. The linter reports nothing on official vehicles of the stated game version, or each exception is documented.
3. The extractor and MCP server are tested on a real install on Windows and Linux.
4. A beginner path with three in-game-tested walkthroughs exists and is live on the website.
5. The agent evaluation shows BeamGraph helps, with numbers.
6. A documented routine keeps the vault current after each game update, and it has been run at least once.
7. The repository contains no game data.

## Not planned

- Shipping extracted game data, per-car spec pages or official assets
- A paid tier for the core; support stays voluntary
- Covering BeamMP, BeamNG.tech APIs or career-mode economy balancing (two BeamNGpy notes were written and then removed before release, because BeamNGpy officially needs BeamNG.tech)

## Order of work

v1.5 comes first because everything else depends on rules that have been tested against the game. Items marked ✅ under later versions were done early because they needed no install.
