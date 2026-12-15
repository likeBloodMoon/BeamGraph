---
name: ground-on-local-install
description: Before writing or changing BeamNG.drive vehicle files, index the user's own game install with the BeamGraph CLI and look up real part names, slot types, powertrain devices and values instead of guessing them.
---

# Skill: Ground on the local BeamNG.drive install

Paths: `python scripts/...` commands, `_ref/` and note paths such as `07 - Golden Starters/...` are relative to the BeamGraph checkout. From a mod repo, run them as `python "<BeamGraph>/scripts/..."` and read the notes from that folder; ask the user for its path once (`BG-INSTALL-007`).

Use this whenever a task depends on what an official vehicle (or an installed mod) actually contains: a slot to plug a part into, a powertrain device to connect to, a node name, a variable, a sensible value range.

## Rules
- The game folder is **read-only**. Never write, move or delete anything there. In the user folder, write only inside the mod's own `mods/unpacked/<your_mod>/` folder (where the official tutorials develop mods) or its own zip in `mods/`; never touch other files there.
- Never paste large blocks of official game files into the mod, the repo, an issue or a chat. Quote only the few lines needed, with their source path.
- Do not commit `_ref/`.

## Steps
1. Check the index. If `_ref/manifest.json` is missing, run `python scripts/beamgraph.py extract` (add `--game "<path>"` if auto-detection fails; ask the user for the path instead of guessing). If it exists, compare its `game_version` with the user's current game version and re-run `extract` when they differ.
2. Look things up before you write.
   - Target vehicle overview: `python scripts/beamgraph.py query <model>`
   - Which slot accepts my part: `python scripts/beamgraph.py query find --slot-type <slotType>`
   - Exact slot tree of a config: `python scripts/beamgraph.py query <model> slots --config <config>`
   - Drivetrain to hook into: `python scripts/beamgraph.py query <model> powertrain --verbose`
   - One part in full: `python scripts/beamgraph.py query <model> part <partName>`
   - How official content uses a section: `python scripts/beamgraph.py query find --section <section>`
3. Cite what you used. In the task summary, list each looked-up fact with the `source:` path and the game version printed by the query.
4. Prefer measured values over remembered ones. If a BeamGraph rule and the local index disagree, trust the index, say so, and run `python scripts/beamgraph.py verify-rules` to show the evidence.
5. Finish with the linter: `python scripts/lint_mod.py <mod_folder_or_zip>`.
