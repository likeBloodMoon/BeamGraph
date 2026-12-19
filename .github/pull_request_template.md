## What changes

<!-- Which notes, rules, starters or scripts, and why. Link the issue if there is one. -->

## Evidence

<!-- For each changed statement: the source link, or the install check (game version, file or test, what you saw). -->

## Checklist

- [ ] Every new or changed statement has a claim record in `sources/claims/` with a source link, or for an install check a `source_section` naming the file or test and the game version.
- [ ] I ran `python scripts/build_sources.py` and committed what it changed.
- [ ] I ran `python scripts/test_beamgraph.py` and it passed.
- [ ] If I changed `sources/rules.json`, I ran `python scripts/build_rules.py`.
- [ ] Nothing from the game is in the pull request: no `_ref/`, no copied game files, at most a few quoted lines with their path.
- [ ] If I tested in game, I said which script I used (`scripts/test_ingame_all.py` or one of the starter tests) and the game version.
