---
name: repair-mod-after-update
description: Find and fix what broke in a BeamNG.drive mod after a game update, using the log, the migration guide and a fresh index of the new game version.
---

# Skill: Repair a mod after a game update

Paths: `python scripts/...` commands, `_ref/` and note paths such as `07 - Golden Starters/...` are relative to the BeamGraph checkout. From a mod repo, run them as `python "<BeamGraph>/scripts/..."` and read the notes from that folder; ask the user for its path once (`BG-INSTALL-007`).

Read first: `06 - Repair, Migration & Troubleshooting/Mod Migration Guide (v0.37 to v0.40).md` and `Console Error & Symptom Index.md`.

## Steps
1. Rule out other mods: ask the user to start in Safe Mode or with only this mod enabled, and to clear the cache once.
2. Re-index the new game version: run `python scripts/beamgraph.py extract`, then `python scripts/beamgraph.py doctor` to confirm the index matches the installed version.
3. Read the log: ask for `beamng.log` from the user folder. Search for the mod's id, lines marked `E`, and "duplicate files found".
4. Lint with the new index: `python scripts/lint_mod.py <mod>`. Unresolved nodes, slots or materials usually mean the base vehicle changed; compare with `python scripts/beamgraph.py query <model> part <part>`.
5. Check the patch notes for the versions between the mod's last working version and now. Match each finding to a section of the migration guide (user folder, lights, occupants, UI framework, translations).
6. Fix the smallest thing first and retest after each change. Keep the zip name the same so the update replaces the old version.

## Done when
- The log shows no errors from the mod (`python scripts/ingame_test.py --mod <mod> ...` lists them), `lint_mod.py` reports 0 errors, and the mod has been loaded in game, by the harness or by the user.
- The fix is listed in the mod's change notes with the game version it was tested on.
