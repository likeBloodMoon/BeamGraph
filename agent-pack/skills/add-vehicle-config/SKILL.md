---
name: add-vehicle-config
description: Add a new selectable configuration (.pc plus info card and thumbnail) to an official or modded BeamNG.drive vehicle without touching its parts.
---

# Skill: Add a vehicle configuration

Paths: `python scripts/...` commands, `_ref/` and note paths such as `07 - Golden Starters/...` are relative to the BeamGraph checkout. From a mod repo, run them as `python "<BeamGraph>/scripts/..."` and read the notes from that folder; ask the user for its path once (`BG-INSTALL-007`).

Use when the user wants a new trim of an existing car: different parts, tuning values or default paint.
Read first: `04 - Configs, Lua & Gameplay/Vehicle Configs (.pc & info.json).md`.

## Steps
1. Ground on the install (skill `ground-on-local-install`). `python scripts/beamgraph.py query <model> configs` lists the official configs; `query <model> slots --config <closest>` shows the slot tree you will start from.
2. Prefer letting the game write the file. Ask the user to build the config in the Vehicle Config menu and save it. The game writes the `.pc` into the user folder; ask the user for that file and copy it into the mod.
3. If you must write it by hand, start from `07 - Golden Starters/Starter - Vehicle Config.pc`: `"format": 2`, `"model": "<model>"`, a `parts` map from slot name to part name, and `vars` for tuning. Take every slot and part name from the query output, never from memory.
   Copy the whole `parts` map and `vars` of the config you start from (`python scripts/beamgraph.py query <model> config --config <closest> --json`) and change only what the task asks. A slot you leave out gets the slot's JBeam default, not the starting config's part (rule `BG-CFG-003`; in game 0.41 an empty `parts` map changed 17 slots of the Covet).
4. For mod configs, remove `paints` and `licenseName` from the `.pc` and set `defaultPaintName1` to `defaultPaintName3` in `info_<config>.json` instead (the docs ask for this).
5. Add the card and thumbnail next to the `.pc`: `info_<config>.json` with `Configuration`, `Description` and `Value`, and a `<config>.jpg` made in the Thumbnail Generator Showroom level (select the vehicle, press the green play button).
6. Use a unique file name for the config, for example `<config>_<yourhandle>.pc`, so it never replaces an official config.

## Done when
- `python scripts/lint_mod.py <mod>` reports no errors and no `[OVERWRITE]` for the config files.
- The zip contains only `vehicles/<model>/<config>.pc`, `info_<config>.json` and the thumbnail.
- The config has been loaded in game once: by the user, or with `python scripts/ingame_test.py --mod <mod> --model <model> --config vehicles/<model>/<config>.pc` (say so if neither has happened).
