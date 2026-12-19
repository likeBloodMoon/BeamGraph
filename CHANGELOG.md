# Changelog

## v1.9.0-beta (2026-12-19): every starter tested in game

### Starters
- The UI, script, translation and license plate starters were loaded in game 0.41.0.0 (`scripts/test_ui_starters_ingame.py`). Every starter has now been loaded on 0.41, and `scripts/test_ingame_all.py` runs all of the tests in one game start.
- The license plate template was broken: its `{d}` token had no `charsets` entry, and the game has no built-in tokens, so the plate would have shown the braces. It now defines `d`, as the official templates do. The plate note and the plate skill say so.
- Found on the way: a replaced vehicle keeps its plate text, and in GE Lua `core_locales.translate` reads `{{name}}` as another key while `contextTranslate` fills it in.
- The starter files and the example mods are MIT-licensed now, so they can go into any mod. Before, the starters fell under the notes' CC BY-SA licence.

### Licences
- `LICENSE` names every folder. `scripts/check_licences.py`, run by the test suite, fails for a file that falls under no licence or under both. `eval/`, `examples/`, `sources/` and the pictures had no stated licence before.
- The two Quartz config files carry Quartz's MIT notice.

### Links
- `scripts/check_links.py` checks every external link (340). Six pointed at pages BeamNG had moved or removed. Three now point at the new pages, one at an archived copy, and the two removed Scenario pages, which have no archived copy, are listed in `sources/link-exceptions.json` with the reason.

### Dogfood
- An agent that could use only BeamGraph added a speedometer option to Pillar Pod Digital Gauges, and the changed mod loaded in game 0.41 with no log errors (`Case Study - Pillar Pod Digital Gauges`).
- From its report: `query <model> config` now names parts keys that match no slot (the Covet's default config has three), Walkthrough 1 explains them, and the `AGENTS.md` title no longer carries a stale version.

### Evaluation
- Round 4: four tasks built on in-game findings (plate charsets, translation placeholders, spawn sphere datablock, Flowgraph missions), scored in game by `eval/score_round4.py`. A reference solution scores 21 of 21, and a copy with the traps put back scores 14.
- Round 4 was run with 16 agents. Every BeamGraph run scored 21 of 21. Small-model runs with the game folder alone averaged 18.7 and with no resources 6.0. The rule set before the run is met for BeamGraph without the game folder and not met with it (a 2.3-check gain against a 3-check threshold). Results in `eval/results-2026-12-19-round4.json`.

### Claims without a source
- The last three claims with no source were checked in game 0.41 and in the game files, so none is left without one:
  - Duplicate seats do not make a car unstable. Two seats with the same `$seatID` merge into one occupant slot without a log line, and in the test the driver slot became a passenger slot. Rule BG-JBEAM-027 says so now.
  - Bare texture file names still load, but they log a D3D12 streaming warning that full paths do not.
  - The quoted "file dependency ... depreciated soon" warning does not exist in 0.41.

### Install detection
- One detector for all scripts (`build_refs.py` used its own, weaker one). It checks every drive letter, Snap and Flatpak Steam folders, the Linux `BeamNG.drive.ini`, a `userFolder` relative to the ini, and the new `BEAMNG_USER` override. The test suite checks it on made-up Windows and Linux layouts.

## v1.8.0-beta (2026-12-19): depth and upkeep

### Keeping up with game updates
- `beamgraph.py snapshot` saves a summary of the local index in `_ref/snapshots/`, and `beamgraph.py diff OLD NEW` lists what changed between two game versions: vehicles, parts, slot types, configs, JBeam sections, controllers, electrics names, level classes and fields.
- `scripts/game_update.py` runs the routine after a game release: snapshot, re-extract, diff, rule checks, linter on official vehicles, the walkthroughs in game and the broken-mod log collection, then a report with the steps left to do by hand.
- New note `What Changed for Modders (0.41.0.0)`, from the 0.41 release notes and the routine's first run. 0.41 changed nothing a mod has to follow.

### Coverage
- The README's claim table is generated now (`scripts/build_coverage.py`) and checked in CI. It shows rules with a confirmed source, notes checked claim by claim and claims by status.

### Starters
- The vehicle part, materials, vehicle Lua and config starters were loaded in game 0.41.0.0 (`scripts/test_starters_ingame.py`). The part starter's node names clashed with the Covet's hood nodes and silently replaced them; they now start with `mycar_`.
- The level snippets were wrong. Loaded as a small level, they never finished loading: no object had `__parent`, the spawn sphere had no `dataBlock`, the forest type was never defined and every group sat in one file. They now follow the layout of official levels (one `items.level.json` per group, `SpawnSphereMarker`, a `TSForestItemData` in `art/forest/managedItemData.json`), and `scripts/test_level_starter_ingame.py` loads them: every object exists, the car stands at the spawn point, the AI road map has both waypoints and both trees are placed.
- New `Starter - Flowgraph Mission/`: a mission folder for gridmap_v2 whose project file was saved by the game's own Flowgraph code. `scripts/test_flowgraph_starter_ingame.py` checks that the game lists it, loads the file and runs the graph when the mission starts.
- The Missions note says what a minimal Flowgraph mission needs, how the game picks the project file, and that the running manager carries the mission's name. The Flowgraph note describes what a saved project file holds.

### Linter
- Level mods: warnings for an object without `__parent`, a group whose own `items.level.json` is missing, a spawn sphere without `dataBlock`, and a forest type that no `TSForestItemData` defines. On all official levels it reports only the empty `track_builder_pieces` group in gridmap_v2, which the game also logs.

### In-game tests
- Session mode: the harness stays in the game between tests and skips the level load when the level is already loaded. `scripts/test_ingame_all.py` runs the vehicle, level and Flowgraph starter tests and a live reload check in one game start, in about three minutes. `game_update.py` runs it too.
- Live reload checked: files of a mod in `mods/unpacked/` are read live, and an edited JBeam part is used on the next respawn without a restart.
- A job can run a second Lua chunk after a wait (`lua_after`), for checks the game log cannot answer in time.

### Contributing
- Pull request checklist in `.github/pull_request_template.md`.
- `build_sources.py` checks every claim record before it builds the ledger: a known status and source type, no repeated ids, an existing note, and a link or an install path for every status that rests on evidence. Three records had their source only in the correction text; it is in the source fields now. The test suite checks the same with made-up broken records.

### Fixes
- The `build_refs` test deleted the real `_ref/` folder, so running the test suite wiped the local game index. It now writes to a temporary folder (`BEAMGRAPH_REF_DIR`).

### Log messages
- The log collector gives a line that names no mod to the mod named on the line before it, and leaves out Lua table dumps, so reruns give the same result.

## v1.7.0-beta (2026-12-19): for people

### Walkthroughs
- Three walkthroughs for people new to modding: first config, first bolt-on part and first skin, all on the Ibishu Covet. The finished mods are in `examples/walkthroughs/`, and each was loaded in game 0.41.0.0 before it was written up. The skin walkthrough shows an in-game screenshot of the result.
- `New to BeamNG Modding` and the index point to them.

### Why is it broken?
- New note `Why Is It Broken (Log Messages)`: the log lines game 0.41.0.0 writes for 22 common mistakes, each with its fix. They come from a real run: `scripts/collect_log_messages.py` loads the broken mods in `eval/faults/` and records the log, and `scripts/build_log_lookup.py` builds the note. Five mistakes log nothing at all (a duplicate node name, three UI and translation file errors, a bad config info file), and the note says so.
- Found on the way: a part's controller file is loaded from `vehicles/<model>/lua/controller/`, never from the part's own subfolder. The vehicle Lua note has the search list from the log.
- JBeam accepts a missing comma between two rows; a missing bracket makes the whole file fail to load.

### Diagrams and website
- `scripts/canvas_to_svg.py` draws the five pipeline canvases as SVG images. The new page `Pipeline Diagrams` shows them, also on the website, where canvases do not render.
- CI checks that the diagram images and the log lookup note match their sources.

### Fixes
- The in-game harness waits for the screenshot file instead of a fixed time and reports `screenshot_ok`.
- Status boxes say "1 statement" instead of "1 statements".

## v1.6.0-beta (2026-12-19): agent toolkit, tested in game

### In-game testing
- `scripts/ingame_test.py` starts BeamNG.drive with a fresh user folder and one or more mods, spawns a vehicle with a config, and reports the active parts, slot choices, node, beam and part counts, mass, electrics names, tuning variables, matching log lines and an optional screenshot. `--spawn` runs several configs in one start. Note: `In-Game Test Harness (ingame_test.py)`.
- The skills for configs, bolt-on parts and repairs now end with this check, and `beamgraph.py scaffold` suggests it.
- The ballast part from the v1.6 exit test loads in game 0.41.0.0: +2 nodes, +21 beams, +30.0 kg, no log lines.

### Found by testing in game
- A `.pc` file with a partial `parts` map does not start from the default config. Every slot it leaves out takes that slot's own JBeam default: a Covet config with an empty map differed from `DXi_M` in 17 slots. New rule `BG-CFG-003`; the configs note and the add-config skill say to copy the full `parts` map and `vars`.
- `-windowed` crashes game 0.41 at startup, and `-userpath` uses `<folder>/current`.

### Agent evaluation
- Five install-dependent tasks (`eval/TASKS-install.md`) scored in game by `eval/score_install.py` (23 checks). With and without BeamGraph, Opus agents and Haiku agents all scored 23 of 23. Note: `Agent Evaluation (2026-12-19)`.

### New reference notes from the official docs
- JBeam: tuning variables and part information, `components`, `mirrors`, `soundscape` and the audiovisual controllers, skins and plates in JBeam.
- Levels: datablocks and particles, sound datablocks, water objects, level lights and flares.
- Script mods: World Editor tool extensions.
- 181 new claims checked against the docs and game 0.41.0.0 files. Mistakes found in the official docs are noted where they matter.

### Notes and tools
- Every note now opens with a box that says how many of its statements were checked and when, or that it was not checked claim by claim (`build_sources.py`).
- The validator checks same-page heading links and accepts image files as link targets.
- The example kart was rebuilt in Blender 5.3.1 with real meshes (17 meshes, 58 nodes, 350 beams) and tested in game 0.41.0.0: it spawns, drives and steers. Its emissive maps use `.color.png`, like official content.

## v1.5.1-beta (2026-12-15): fixes from the outside review, and game 0.41

An outside review of v1.5.0-beta (9 reviewers, 78 findings) checked the vault against the docs, release notes, the EULA and the repository rules. This release fixes its findings, settles several open questions from the game files, and re-runs the install checks on BeamNG.drive 0.41.0.0.

### Fixes that change what a modder or agent does
- Starter config and the configs note: tire pressure variables are psi (30), not pascals.
- `agent-pack/CLAUDE.md` imports `@AGENTS.md` outside backticks, so Claude Code loads the rules; a test guards it. The agent-pack README says to copy skills to `.claude/skills/`, where to save the MCP config, and that the BeamGraph checkout must stay on disk (new rule `BG-INSTALL-007`; every skill says how to call the scripts from a mod repo).
- `fix-pre039-lights` no longer deletes dummy materials that `vehicles/common/` still needs.
- The user folder is no longer read-only for agents: writing inside the mod's own `mods/unpacked/<mod>/` folder is allowed (`BG-INSTALL-004`).
- "Safe Mode plus only this mod" replaced: Safe Mode loads no mods; use `-userpath` with a fresh folder.
- Licensing note: licence advice now sits next to EULA §11.4/§11.5, legal readings are marked as readings, bCDDL §3.1 restated.
- `blender5-collada` is described as its README does (pure Python), with its real export option names.
- DSE, `running`/`signal_right_input`, GroundCover lightmap sampling, `level.json`, `diffTorqueSplit`: corrected against the docs, release notes or game files.

### Settled from the game files (0.41.0.0)
- Lua in `vehicles/<name>/lua/` loads as vehicle extensions and gets `onInit`/`onReset`/`updateGFX`, never `init`/`reset`. The starter and the vlua note now use those hooks.
- `diffType` values (`open`, `lsd`, `viscous`, `locked`, `dually`, `activeLock`) and `diffTorqueSplit` (default 0.5, share to output 1) from `differential.lua`.
- Turbocharger keys, units and defaults from `turbocharger.lua`.
- No official level has a root `level.json`; three carry the old single-file `main.level.json`.
- Official emissive maps use `.color.png` (448 to 13); the starters and the example kart follow.
- Navgraph debug view location in the World Editor.

### Game 0.41
- `extract`, `verify-rules` and `lint-vanilla` re-run on 0.41.0.0 (127 vehicles, 0 parse errors); summary in `sources/install-checks/0.41.0.0.json`.
- Official vehicles dropped most dummy glowMap-key materials. The linter now treats a mod's glowMap keys as defined materials.

### Cleanup
- Pages that disagreed after earlier corrections now agree: the install cross-check list (which gains an "Install result" column), error counts, linter limits, starter test status, Thumbnail Generator, TSStatic `collisionType`, DecalRoad `renderPriority`, `autoJunction`, prefab format and others.
- The linter warns on a readme or licence file at the zip root instead of allowing it. `query list` accepts `--json`. The ledger's status table counts the Advice claims.

## v1.5.0-beta (2026-12-14, first public release)

### Verification
- The 55 claims that had no source were researched against the game's Lua, UI and archives (0.40.6.0) and against the docs. 51 are settled; 4 remain and say what would settle them. A new status, "advice", marks recommendations that cannot be true or false.
- Corrections that came out of it: a controller's `updateFixedStep` runs at 100 Hz and its per-step hook is `update(dt)`; controllers reset through `M.reset`, vehicle extensions through `onReset`; a vehicle extension gets the physics step with `enablePhysicsStepHook()` and `onPhysicsStep`; there are no camera rings on Ctrl+C; `persistentId` is still used in level and terrain materials; a seat without `$isDriver` cannot be driven; `emissiveIgnoreExposure` exists but no official material sets it.

### Tools
- `extract` now also indexes mesh names, level statistics, electrics names and each part's nodes with positions. New queries: `meshes`, `levels`, `find --class`, `electrics`, `nodes`. New MCP tools for the same data.
- New `scaffold` command: a minimal add-on part for a slot type taken from the index.
- Linter: checks a mod's mesh names, powertrain inputs and electrics names against the index; `modScript.lua` load order; accepts `locales/` as a top-level folder. The warnings on official content were reviewed kind by kind (`Linter Findings on Official Content`): 1,521 warning lines remain on 0.40.6.0, down from 4,517, each kind documented.
- Rulebook: `agent-pack/AGENTS.md` is generated from `sources/rules.json` (127 rules with stable IDs and evidence tags) by `scripts/build_rules.py`, which fails when a `must` rule has no confirmed claim.
- Example kart: the seat uses a `seat_occupant` slot with `occupant_generic` plus `occupantSystem`. Not yet spawned in game.

### Evaluation
- First agent evaluation (`eval/`, `Agent Evaluation (2026-12-14)`): ten tasks, with and without BeamGraph. 52 of 53 checks with it, 53 of 53 without. The one miss came from a wrong hook name in BeamGraph, now corrected. A fresh agent also added a bolt-on part to an official car using only the repo and the index; it passes the linter and is not yet loaded in game.

### Beyond vehicles
- 23 new notes in three new folders and two existing ones: levels (folder anatomy, terrain and heightmap import, roads and AI traffic data, World Editor basics), gameplay (missions, Flowgraph files, bus routes), `10 - Script Mods & Protocols` (Lua extensions, cross-VM messaging, key bindings, OutGauge/MotionSim, debugging), `11 - UI & HUD Apps` (HUD apps, data flow, a worked gauge app, Vue UI mods, in-car screens, translations) and `12 - Publishing & Support` (packing, overwrites, repository rules, user folder and troubleshooting, licensing).
- 385 new claims with sources (`sources/claims/H-*` to `L-*`), plus 24 install findings from game 0.40.6.0 (`M-install-ui-0.40.6.json`). Older notes that overlapped with the new ones were reconciled. Where the two disagreed, the source or the install decided, and the older claims were re-rated.
- Install findings that changed advice: the game loads translation files only when their names end in `.translation.json` or `.translations.json` (`core/locales.lua`), so `<mod>.json` is ignored. 59 of 108 official HUD apps are Vue (`app.vue`). The Vue UI mod slot list is in `src/services/uiMods/slots.js`, not at the path the game's README gives. All 544 official missions share 16 `info.json` keys.

### For agents
- Seven task recipes in `agent-pack/skills/`: `add-vehicle-config`, `add-bolt-on-part`, `build-hud-app`, `write-lua-extension`, `start-level-from-heightmap`, `repair-mod-after-update`, `prepare-mod-release`.
- `AGENTS.md` sections 7 to 10: script mods, HUD apps and Vue UI mods, gameplay content, packing and publishing.
- New starters: `Starter - Vue HUD App/` (uses `useStreams`, the pattern official Vue apps use), `Starter - Vue UI Mod.vue`, `Starter - GE Lua Extension.lua`, `Starter - Translation en-US.json`, `Starter - modScript.lua`. The test suite lints all of them. All five were loaded in game 0.40.6.0: the HUD app shows live speed and gear, the menu button appears and counts clicks, the extension and modScript load, and the translation file loads without errors.

### Linter
- New `scripts/lint_content.py`, run by `lint_mod.py`. It checks the wrapper folder and loose files in the zip, HUD app `app.json` keys, category and preview, Vue UI mod slot names and `modInfo` placement, level `info.json` keys and preview files, mission `info.json` location and keys, translation file names and pre-0.39 language files, strict JSON in `ui/` and `gameplay/`, and `[OVERWRITE]` for files with the same path as a game file.
- Before release the rules were run over the official HUD apps, missions and translations of game 0.40.6.0. Rules that fired on official content were removed or weakened (Vue apps without `app.vue`, mission type folders, the old language-file check).
- `beamgraph.py extract` now also writes `official_paths.json.gz` (names of the game's own files, local and git-ignored) for the overwrite check.

### Earlier work in this release (towards v1.5)
- Added `ROADMAP.md` (v1.5 to v2.0) and `CONTRIBUTING.md`, an issue form for wrong claims, and a CI workflow (Windows + Linux).
- New MCP server `scripts/beamgraph_mcp.py` (standard library only): 10 tools over the local index for Claude Code, Cursor and other MCP clients.
- New `beamgraph.py doctor` command.
- First run on a published add-on mod (Pillar Pod Digital Gauges): 0 errors and 2 warnings with the index. Nine checks were added for add-on parts: slot type accepted by the base vehicle, no override of official part names, slot defaults, controller files, `local://` files, `@materials`, `$variables`, `actionsEnabled`, and assets shared across folders of one mod. In a fault-injection test the linter noticed 14 of 16 single faults. The write-up is in `08 - QA & Dogfood Test Report/Case Study - Pillar Pod Digital Gauges.md`.
- Vault checked against the game files (0.40.6.0): every identifier the notes and rulebook use was searched for in the official vehicles, levels, `gameengine.zip` and the `lua/` folder. 24 further findings were recorded (`sources/claims/G-install-files-0.40.6.json`). Corrected `TSStatic` `collisionType`, `autoJunction` placement, the `transferCase` device, `brake_filament`, `default_color`, the controller fallback and the `numRays` rule. Marked `celestialProfile`, `MeshRoad`, level `groundModels/` and Audio Ribbon storage as documented but not demonstrated by official content.
- New notes: `What Official Content Uses (game 0.40.6.0)` (names and counts for sections, keys, classes and files), `How the Game Loads JBeam` (from the game's own Lua), `BeamNG's Own Rules for Modders` (summary of the note shipped in the game folder).
- Linter reworked against a real install (game 0.40.6.0). It now reads JBeam with the tolerant parser (5,282 of 5,294 official files are not strict JSON); resolves references across the whole vehicle folder, `vehicles/common` and, for add-on mods, the base vehicle from the index; honours `{"optional": true}` and load-time node ids; accepts `.dds` for `.png` references case-insensitively; reads every `*materials.json`; skips heavy binaries when unpacking a zip; and caps repeated findings per part. On official content it went from 9,516 errors on four vehicles to 12 errors on all 125 (118 error-free; six are unresolved nodes and six are official parts naming a controller file the game does not ship). A whole install takes about a minute.
- Add-on mods are supported. A part that bolts onto an existing vehicle is checked against that vehicle when the index exists (`python scripts/beamgraph.py extract`), and gets warnings instead of false errors when it does not.
- Rules changed by the install check: `vehicleController` is required only for vehicles with a combustion engine or gearbox. Odd `numRays` in one part, leaked `deformationTriggerRatio`, unresolved node groups, rails and materials are now warnings. The spring/mass stiffness rule is gone from the rulebook. Unsourced warnings were removed (`persistentId`, palette `metallicFactor`/`clearCoatFactor`, `M.onReset`, duplicate seats).
- Extractor: the index now stores node ids, node groups and material names per vehicle, plus `all_nodes.json`. `query` shows wheel settings per part and marks drivetrain branches that are not connected in the chosen config.
- First install check (game 0.40.6.0, read-only): measured findings recorded with source type `install` in `sources/claims/F-install-0.40.6.json` (23 records). They changed three linter rules: odd `numRays` in a single part is a warning (official hub/brake parts have odd values), the stiff-beam warning now triggers at the 99.9th percentile of official beams (5% of official beams exceeded the old threshold), and `hubcapOffset` is accepted as a real key.
- New notes for people: `New to BeamNG Modding` and `Glossary`. New agent setup note: `Using BeamGraph with AI Agents`.
- The single-file bundle no longer includes the generated ledger tables (each note keeps its own sources block).

## v1.4.0: source verification, corrections and local vehicle data extractor
- Source check of 423 claims against official docs, patch notes and staff posts (2026-12-12): 271 confirmed, 99 partly right, 10 contradicted, 1 outdated, 42 without a source. Records are in `sources/claims/*.json`. `scripts/build_sources.py` generates `09 - Sources & Verification/Verification Ledger.md`, `Install Cross-Check List.md` and a sources block at the end of each note.
- Corrections applied to notes, AGENTS.md, Cursor rules, skills and starters. The main ones: occupants use a `slots2` `seat_occupant` row plus `occupantSystem` (mods do not author `occupantSlots`); `instanceDiffuse` is not required on palette stages; the exposure key is `emissiveIgnoreExposure`; DSE means Driver Safety & Electronics; `$fuel > fuelCapacity` is not a game rule; the spring/mass stability figure is a heuristic; `rightHandDrive` belongs in `info.json` `roadRules`; Skia plate template keys; several version-tagged features that appear in no patch notes are now marked unconfirmed. Unsupported "Verified" labels were removed.
- Earlier changelog entries below are kept as written. Where they call something verified or a rule, the ledger is authoritative.
- Linter (`lint_mod.py`): removed the `instanceDiffuse` error. The `occupantSlots` check now warns when a mod authors the section. Odd `numRays` stays an error and the 10 to 20 range is a warning. `$fuel`, stiff-beam, zero-length-beam and duplicate-seat findings are warnings. It accepts `M.reset`, checks `emissiveIgnoreExposure`, and accepts more valid archive root folders.
- New `scripts/beamgraph.py`: read-only extractor and query CLI for the user's own install (tolerant JBeam parser, Steam library detection, slot-tree and config resolution, powertrain tree with parameters, provenance on every value, cross-vehicle statistics, `verify-rules`, `lint-vanilla`). Not yet run against a real install.
- Agent pack: new §0 "ground yourself on the user's install" in `AGENTS.md` and new skill `ground-on-local-install`.
- QA report: removed the self-awarded score, fixed the chassis mass figure (287.4 kg), and listed the kart's known gaps.

## v1.3.1: linter crash fixes and defensive type checks
- Fixed `NameError` in `scripts/lint_mod.py` (lines 311, 319, 321): replaced the undefined `fname` with `jf.name` in the `occupantSlots` root-`main` check and the `cargoStorage` checks.
- Fixed the crash on an invalid `main.materials.json` (line 187+): added a root `isinstance(..., dict)` check, a per-material object check and `Stages` list validation, so malformed materials report clean linter errors instead of raising `AttributeError` / `TypeError`.
- Added type checks throughout `scripts/lint_mod.py`: `info.json`, `.jbeam` roots, null or non-list JBeam tables, `$=` expression node coordinates, negative `beamSpring`, `rails`/`glowMap`, `.pc`, `.sktemplate.json`, `.interaction.json` and `items.level.json` lines.
- Added a crash-resistance regression suite (`test_linter_crash_resistance`) to `scripts/test_beamgraph.py`.

## v1.3.0: forced induction/DSE, Skia plates, CEF UI, level sites/decals/sky and full test suite
- Bug fix: restored the full `README.md` (accidentally truncated to 0 bytes during the `v1.2.0` write) and added zero-byte file protection to `scripts/validate_vault.py` and `scripts/lint_mod.py`.
- 5 new verified guides: `Forced Induction, Rotators & DSE.md`, `Skins, Dynamic Decals & License Plates.md` (`version: 3` Skia templates), `UI Stack & CEF Architecture.md`, `Sites, Signals & Level Decals.md` (`*.sites.json`, `signals.json`, `managedDecalData.json`), and `Sky, Atmosphere & Lighting (v0.39+).md` (`TimeOfDay`/`ScatterSky`/`celestialProfile`).
- Audited `Engine & Exhaust Audio (soundConfig).md` with the verified June 2026 forced-induction mixing order and the `isExhaust` beam tagging rules.
- 5th interactive canvas: `99 - Templates & Canvases/Powertrain, Audio & DSE Flow.canvas`.
- 2 new golden starters and 2 new agent skills: `Starter - Skia License Plate.sktemplate.json`, `Starter - License Plate Part.jbeam`, `skills/add-v040-occupants/SKILL.md` and `skills/create-skia-license-plate/SKILL.md`.
- QA checks: `validate_vault.py` gained a 0-byte check, a YAML frontmatter schema and a `dist/` freshness check; `lint_mod.py` gained a 0-byte check, missing `slotType`, `v0.40.5` `$fuel > fuelCapacity`, a Skia `version: 3` validator and level JSON checks; `build_refs.py` gained Skia plate and `occupantSlots` indexers; and the automated regression suite `scripts/test_beamgraph.py` was added.

## v1.2.0: v0.40 occupants, couplers/cargo, aero, GroundCover and tooling fixes
- Added 5 new verified guides: `Blender Tooling Matrix.md`, `Occupant Slots & Split-Screen.md`, `Couplers & Cargo Storage.md`, `Aerodynamics, Buoyancy & Thrusters.md` and `GroundCover & Foliage Scatter.md`.
- Added a 4th Obsidian canvas: `99 - Templates & Canvases/Occupants, Triggers & Cargo Flow.canvas`.
- Updated `Hotkeys & Debug Overlays.md`, `RefNodes & Cameras.md`, `Texture Suffixes & DDS Cooking.md`, `Flowgraph & Missions.md`, `Console Error & Symptom Index.md` and `Mod Migration Guide (v0.37 to v0.40).md` with `v0.39` Camera Rings, the `v0.39.3` Intel D3D12 OOM fallback, `v0.40` Rally 3D Countdown Clocks, `v0.40.4` body/frame `occupantSlots`, and the `v0.40.5` license plate normal strength fixes.
- `scripts/build_refs.py`: fixed inline `//` comment stripping and added `*.interaction.json` and `soundConfig` `sampleName` indexers. `scripts/lint_mod.py`: added `v0.40.4` occupant placement, duplicate seat detection, the Career `cargo_load_` prefix check and a `.dds` release readiness check. `scripts/validate_vault.py` now rejects leaked `__pycache__`/`.pyc` artifacts.
- Updated `examples/beamgraph_kart.zip` with a `v0.40.4` body-mounted `occupantSlots` driver seat setup and verified it against `lint_mod.py`.

## v1.1.0: deep verification, static mod linter and dogfood mod audit
- Cross-verified all guides against October to November 2026 official BeamNG.drive v0.40.6 documentation.
- Fixed critical AI-agent traps: mandatory `instanceDiffuse: true` on paintable PBR 1.5 stages, mandatory `vehicleController`/`dummy`, the `nodeOffset` flexbody `pos` rule, `triggers2` `baseTranslationGlobal`, glass/decal/SSS rules, `levels/<name>/groundModels/*.json` overrides, and JBeam v0.34+ `electrics` smoothers.
- Added `Slidenodes, Rails & Controllers.md`, `Triggers2 & Interaction Maps.md`, `Dogfood Mod Audit & Rating.md` and `scripts/lint_mod.py`.
- Built, audited and bundled `examples/beamgraph_kart.zip` (0 errors, 0 warnings, 8.6/10 honest rating).

## v1.0.0: full release (BeamNG v0.40 verified)
- Renamed the vault and tooling to BeamGraph.
- Verified technical specifications against BeamNG.drive v0.37 to v0.40.6 documentation and patch notes.
- Added in-depth guides for `refNodes`/cameras, `energyStorage`/fire simulation, `soundConfig` engine and exhaust audio, Virtual Machines (`VLUA`/`GELUA`/`UI`), Flowgraph and `triggers2`, Navigation Maps (`map.json`), and Level Audio (`SFXEmitter` + Audio Ribbons).
- Added `06 - Repair, Migration & Troubleshooting` (symptom and console error lookup, v0.37 to v0.40 Mod Migration Guide, Performance Checklist).
- Added `07 - Golden Starters` (copy-paste JBeam, PBR 1.5 materials, vlua electrics, `.pc` config and level JSON snippets).
- Added `agent-pack/` (`AGENTS.md`, `CLAUDE.md`, 5 glob-scoped `.cursor/rules/*.mdc` rules, 3 portable `SKILL.md` skills, and MCP server config).
- Added `web-quartz/` (Quartz 4 configuration and a GitHub Actions workflow for GitHub Pages mirroring).
- `scripts/build_refs.py` gained Steam auto-detection, a `slots2` bulb scanner, `groundmodels.json` and `vlua`/`powertrain` indexing. Added `scripts/build_bundle.py` and `scripts/validate_vault.py`.
- Added a 3rd Obsidian canvas (`Lighting & Electrics Flow.canvas`) and a pre-built `dist/BeamGraph-v1.0.0-SingleFile.md`.
