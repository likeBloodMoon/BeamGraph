---
name: prepare-mod-release
description: Pack a finished BeamNG.drive mod and prepare it for the official repository or another download site: zip layout, naming, overwrites, credits and listing.
---

# Skill: Prepare a mod for release

Paths: `python scripts/...` commands, `_ref/` and note paths such as `07 - Golden Starters/...` are relative to the BeamGraph checkout. From a mod repo, run them as `python "<BeamGraph>/scripts/..."` and read the notes from that folder; ask the user for its path once (`BG-INSTALL-007`).

Read first: `12 - Publishing & Support/Packing & Shipping a Mod.md`, `Mod Repository Submission & Rules.md`, `Avoiding Overwrites & Mod Conflicts.md` and `Mod Licensing, EULA & Asset Rights.md`. The full pre-release audit is skill `audit-mod-package`.

## Steps
1. Zip layout: the first entries are game folders (`vehicles/`, `levels/`, `ui/`, `lua/`, ...). No wrapper folder, no zips inside the zip, no loose files, and no readme in a repository upload.
2. Zip name: letters, digits, `_` and `-` only. It must be unique (add the user's handle), carry no version number, and stay the same for every update.
3. Overwrites: run `python scripts/beamgraph.py extract` once, then `python scripts/lint_mod.py <mod>.zip`, and resolve every `[OVERWRITE]` warning unless replacing that game file is the point of the mod.
4. Credits and rights: only ship assets you made or have permission to use (Modding Guidelines); list every third-party asset with its author and that permission (the forum Mods-section rules require credits). Do not ship ripped or unlicensed assets.
5. Listing text: the description and at least two images go on the repository page, not in the zip.
6. Last check in game: install the zip (not the unpacked folder) into a clean user folder or Safe Mode, load it, and read `beamng.log` for errors and "duplicate files found".

## Done when
- `python scripts/lint_mod.py <mod>.zip` reports 0 errors and no `[PACKING]` or `[OVERWRITE]` warnings.
- The user has confirmed the packed zip works in game.
