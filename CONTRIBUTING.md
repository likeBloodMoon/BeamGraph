# Contributing to BeamGraph

BeamGraph is only useful if people can trust it, so the main rule is that every statement needs evidence: either a primary source (official docs, official patch notes, a BeamNG staff post) or a check against a real install, recorded with the game version.

## Reporting something wrong

Open an issue with the "statement is wrong or outdated" form. Say where it is, what is correct, and how you know.

## Changing or adding a statement

1. Edit the note, skill or starter. To change a rule for AI agents, edit `sources/rules.json` and run `python scripts/build_rules.py`; `agent-pack/AGENTS.md` is generated from it.
2. Add or update the claim record in `sources/claims/*.json`:
   - `status`: `confirmed`, `partly`, `contradicted`, `outdated` or `unverified`
   - `source_type`: `official-docs`, `official-github`, `patch-notes`, `staff-forum`, `community` or `install`
   - `source_url` (or, for `install`, the archive and file path in `source_section`), a short paraphrase in `evidence`, and `fetched_on`
   - `unverified` and `advice` may have `source_type` `none`. Every other status needs the link or the install path; `build_sources.py` refuses to run while a record breaks this, and CI runs it.
3. Run `python scripts/build_sources.py` to regenerate the ledger and the note blocks. Do not edit text between the `beamgraph:sources` markers by hand.
4. Run `python scripts/test_beamgraph.py`.
5. Fill in the pull request checklist.

Word things at the strength the evidence supports. "MUST" needs a source that says so. A community rule of thumb is fine if it is labelled as one.

## Checking in the game

If you have BeamNG.drive installed, `python scripts/test_ingame_all.py` loads every starter (vehicle, level, Flowgraph, UI, script, translation and license plate) in one game start and checks that an edited mod file is picked up without a restart. It takes about four minutes and uses a throw-away user folder, so your own mods and settings are not touched. For your own mod, `python scripts/ingame_test.py --mod <folder> --model <vehicle>` spawns it and collects the log lines; see `09 - Sources & Verification/In-Game Test Harness (ingame_test.py).md`. Put the game version and the script in the claim's `source_section`.

## Game content

- Never commit `_ref/` or anything extracted from the game. The repository must contain no game data.
- Quote at most a few lines of an official file, with its path, when a point cannot be made otherwise.
- Paraphrase documentation; do not paste passages from it.
- Statistics measured from an install (counts, ranges, which keys exist) are welcome. State the game version.

## Code

- Scripts use the Python standard library only (the test suite also needs Pillow).
- Anything that reads the game folder must be read-only; `test_vehicle_extractor` hashes a mock install before and after.
- A new linter rule needs evidence for the rule, a failing test case, and a clean result from `python scripts/beamgraph.py lint-vanilla` on official vehicles.

## Licences

Notes, diagrams and claim records are CC BY-SA 4.0; scripts, agent rules, site config, starter files and example mods are MIT. `LICENSE` lists every folder, and `python scripts/check_licences.py` (run by the test suite) fails for a file outside those lists. By contributing you agree to those terms.
