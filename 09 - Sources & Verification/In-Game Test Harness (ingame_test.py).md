---
type: tooling
system: qa
file: "scripts/ingame_test.py, scripts/ingame/harness.lua"
connects_from:
  - "[[Local Vehicle Data (beamgraph CLI)]]"
  - "[[Using BeamGraph with AI Agents]]"
connects_to:
  - "[[User Folder, Mods Manager & Troubleshooting]]"
  - "[[Lua Extensions & Script Mods]]"
  - "[[Vehicle Configs (.pc & info.json)]]"
---

# In-Game Test Harness (ingame_test.py)

<!-- beamgraph:status:start -->
> [!success] Checked: 3 statements, last on 2026-12-19
> 3 confirmed. 3 of them measured in a game install. Details in [[#Sources & verification status|the list at the end]].
<!-- beamgraph:status:end -->

`scripts/ingame_test.py` loads a mod in the real game and reports what the game did with it: which parts it fitted, what the vehicle weighs, and what the log says about the mod. The linter checks the files; this checks whether BeamNG.drive accepted them. Written for and tested on game 0.41.0.0 (Windows, Steam).

## What it does

1. Makes a throw-away user folder and starts the game with `-userpath <folder>`. Your own mods, settings and saves are not loaded or changed. The game uses `<folder>/current/` as its user folder.
2. Copies the mods you name into that folder (`mods/unpacked/<name>/` for a folder, `mods/<name>.zip` for a zip).
3. Adds a small harness mod: a GE Lua extension (`bgtest_harness`, loaded by its own `modScript.lua`) that starts a level, spawns the vehicle and config you asked for, waits for it to settle, and records what loaded.
4. The extension writes `bgtest_result.json` and quits the game. The script then reads `beamng.log` and lists the errors and warnings that mention your mod.

A run takes about 65 seconds, most of it the game starting and loading the level.

## Use

```
python scripts/ingame_test.py --mod path/to/my_mod --model covet \
    --config vehicles/covet/my_config.pc --expect-part my_part --screenshot --out result.json
```

| Option | Meaning |
| :--- | :--- |
| `--mod` | Mod folder or zip, laid out as the zip would be. Repeat for several mods. |
| `--model`, `--config` | Vehicle folder name and the `.pc` to spawn (a path in the game's file system). Leave both out to test a mod that has no vehicle. |
| `--spawn model:config` | Spawn several configs one after another in one game start. |
| `--expect-part` | A part that must be active; the run fails if it is not. |
| `--match` | Extra text that marks a log line as belonging to your mod. |
| `--level` | Level to load (default `gridmap_v2`). |
| `--screenshot` | Save a screenshot next to `--out`. |
| `--lua` | A GE Lua chunk to run once the vehicle has settled; its return value goes into the result. |
| `--keep`, `--keep-open` | Keep the throw-away folder; leave the game running. |

The exit code is 0 when the level (and vehicle) loaded, every `--expect-part` is active and no log error mentions the mod.

## What the result holds

- `vehicle`: node, beam, flexbody and wheel counts, the active parts (as slot paths such as `/covet_mod/my_part`), the slot-to-part map the game chose, the config's `vars`, and the config file name.
- `vehicle_side`: read inside the vehicle Lua: loaded controllers, the names in `electrics.values`, and the total node mass in kg.
- `log_mod_lines`: errors and warnings whose text or source names one of your mods (or a `--match` string). `log_other_errors`: the remaining errors, so you can see whether something unrelated failed.

Two runs, one with the part and one without, show what the part adds. The Covet ballast part from the first agent evaluation added 2 nodes, 21 beams and 30.0 kg, and the log had no lines about it.

## Several tests in one game start

Starting the game and loading a level takes most of each run, so the starter tests share one game. `ingame_test.Session` starts the game once with the harness in serve mode. The harness then waits for jobs instead of quitting: the script writes `/bgtest/next.json`, the harness runs it and writes `/bgtest_result_<id>.json`, and it skips the level load when the job asks for the level that is already loaded. Each result carries only the log lines written during that job.

```
python scripts/test_ingame_all.py
```

This runs the vehicle, level, Flowgraph and UI starter tests and a live reload check in one game start, in about four minutes. Each starter test also runs on its own (`scripts/test_starters_ingame.py`, `scripts/test_level_starter_ingame.py`, `scripts/test_flowgraph_starter_ingame.py`, `scripts/test_ui_starters_ingame.py`).

A job can name `lua_after`, a second Lua chunk that runs after `after_wait` seconds. The Flowgraph test uses it to ask whether the mission's graph is still running a few seconds after the start.

The game writes `beamng.log` in chunks. A line logged a moment before a job ends may reach the file only later, so a check that something ran is safer done in Lua than by searching the log.

## Live reload

Mods in `mods/unpacked/` are mounted as plain folders, and the game reads their files when it needs them. The game's mod manager skips that folder when it mounts zips for this reason. An edited JBeam file is used the next time the vehicle spawns: `Session.update_mod()` copies the changed files over the unpacked mod, and a respawn picks them up. In the live reload check the part starter got one extra node while the game ran, and the respawned Covet went from 805 to 806 nodes without a restart. In the game itself, Ctrl+R reloads the current vehicle the same way.

## Things learned while building it (game 0.41.0.0)

- `-windowed` crashes the game at startup: `lua/ge/client/parseArgs.lua` calls `setFullScreen`, which does not exist in this version. The harness does not pass it.
- Started from `Bin64/BeamNG.drive.x64.exe` without Steam, the game logs that the Steam online service could not start and carries on.
- A fresh user folder shows the first-start privacy questions over the game. The harness answers them with "off" (`onlineFeatures`, `telemetry`) and hides the UI before a screenshot.
- A `.pc` that lists only some slots does not start from the default config: the slots it leaves out get their own JBeam defaults. See [[Vehicle Configs (.pc & info.json)]].
- A clean run with no mods still logs a few errors of the game's own (DLSS not available, a missing `track_builder_pieces` file on `gridmap_v2`). The script does not count them against your mod.

## Limits

- It needs the game installed on the same computer and takes over the screen while it runs.
- It checks that the mod loads. For looks, open the screenshot; for handling, drive the car yourself.
- Log lines are matched by name. A message that names neither your mod nor a `--match` string shows under `log_other_errors`, not under your mod.

<!-- beamgraph:sources:start -->

---

## Sources & verification status

Checked claim by claim on 2026-12-19: 3 confirmed. Anything not listed here has not been checked yet. Full table: [[Verification Ledger]].

**Confirmed**

- Starting BeamNG.drive 0.41.0.0 with -windowed crashes at startup (parseArgs.lua calls a missing setFullScreen function) (game install: lua/ge/client/parseArgs.lua; game log of a -windowed start, game 0.41.0.0). Measured: The log shows a fatal Lua error 'attempt to call global setFullScreen (a nil value)' from parseArgs.lua, then the crash reporter.
- The game accepts -userpath <folder>; it then uses <folder>/current/ as the user folder and loads mods placed in its mods/ and mods/unpacked/ folders (game install: game log line 'Virtual Filesystem: user path ... (Command line argument (-userpath))', game 0.41.0.0). Measured: Harness runs with a fresh -userpath folder loaded the test mods from <folder>/current/mods/unpacked/ and wrote beamng.log to <folder>/current/.
- Files of a mod in mods/unpacked are read live: an edited JBeam part is used on the next vehicle respawn without restarting the game (game install: scripts/test_ingame_all.py, gridmap_v2, game 0.41.0.0, 2026-12-19). Measured: test_ingame_all.py added one node to the part starter in the unpacked mod while the game ran and respawned the Covet: 805 nodes before, 806 after, with one game start for all tests. The game's mod manager skips mods/unpacked when mounting because those folders are mounted directly.

<!-- beamgraph:sources:end -->
