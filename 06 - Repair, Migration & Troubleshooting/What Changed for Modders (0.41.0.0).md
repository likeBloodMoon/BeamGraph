---
type: reference
system: core
file: ""
connects_from:
  - "[[Mod Migration Guide (v0.37 to v0.40)]]"
connects_to:
  - "[[Linter Findings on Official Content (game 0.40.6.0)]]"
  - "[[Why Is It Broken (Log Messages)]]"
  - "[[In-Game Test Harness (ingame_test.py)]]"
---

# What changed for modders (0.41.0.0)

<!-- beamgraph:status:start -->
> [!success] Checked: 3 statements, last on 2026-12-19
> 3 confirmed. 1 of them measured in a game install. Details in [[#Sources & verification status|the list at the end]].
<!-- beamgraph:status:end -->

BeamNG.drive 0.41 came out on 2026-12-15. For a mod that worked on 0.40.6.0, nothing in it requires a change: the release notes list no change to JBeam, Lua, materials, UI apps, file formats, mod loading or the user folder, and reading the installed game found none either. This page lists what was checked and the few things that did change.

## What the release notes say

The [0.41 release notes](https://beamng.com/game/news/patch/beamng-drive-v0-41/) add two vehicles (the Hirochi Starlander and a mobile car crusher trailer), a work-in-progress 4 km by 4 km map called North Cascades with six missions, a mission on Jungle Rock Island, and a telescoping mast superstructure for the Hirochi WL-40. Other items that sit close to modding:

- US-size license plates get a Washington design.
- Planar reflections are off by default, so players see water without them unless they turn the option back on. Water objects and their reflection fields are in [[Water Objects (WaterPlane, WaterBlock & River)]].
- The coupler camera modifier only applies to real towing couplers.

There are no items about vehicle Lua, game Lua, shaders, UI modding, Flowgraph, file formats, the repository or the user folder.

## What the installed game shows

Measured by reading game 0.41.0.0 and comparing with the counts recorded for 0.40.6.0:

- 127 official vehicle folders instead of 125 (the two new vehicles), all read without a parse error.
- One more level archive.
- The rule checks give the same results as on 0.40.6.0: 27 of 33 hold, and the ones that do not hold are the same kinds.
- Official vehicles dropped most of their placeholder materials for glowMap keys. Collada material slots with no entry in a `materials.json` rose from 137 to about 1,400, nearly all of them glowMap key names. The game generates those materials itself, so this is not a problem in a mod; the linter now treats glowMap keys as defined. See [[GlowMaps & Vehicle Lighting]].

## Checked in the game

These were loaded in 0.41.0.0 with [[In-Game Test Harness (ingame_test.py)]]. None of them depends on something that changed in 0.41, but they are the behaviour a mod meets on this version:

- The three walkthrough mods load as written.
- A `.pc` file that lists only some slots fills the others with each slot's own JBeam default, not with the default config. See [[Vehicle Configs (.pc & info.json)]].
- A part's controller file is looked up in `vehicles/<model>/lua/controller/` and the game's controller folders, not in the part's subfolder. See [[Vehicle Lua (vlua) & Electrics]].
- The log lines for 22 common mistakes are in [[Why Is It Broken (Log Messages)]].
- The start option `-windowed` crashes 0.41 at startup.

## Checking the next version

`python scripts/game_update.py` repeats these checks for a new release: it re-reads the install, compares vehicles, parts, slot types, configs, controllers, electrics names and level classes with the previous version, reruns the rule checks, the linter on official vehicles, the walkthroughs and the broken-mod log collection, and writes a report with what is left to do by hand. The comparison needs a snapshot of the previous version's index, which the routine keeps in `_ref/snapshots/`. 0.40.6.0 was replaced on this machine before the routine existed, so this page compares recorded counts, not names.

<!-- beamgraph:sources:start -->

---

## Sources & verification status

Checked claim by claim on 2026-12-19: 3 confirmed. Anything not listed here has not been checked yet. Full table: [[Verification Ledger]].

**Confirmed**

- The 0.41 release notes (2026-12-15) list no change to vehicle or game Lua, shaders, UI modding, file formats, mod loading, the repository or the user folder ([patch notes](https://beamng.com/game/news/patch/beamng-drive-v0-41/) § BeamNG.drive v0.41 patch notes)
- Planar reflections are disabled by default from 0.41 ([patch notes](https://beamng.com/game/news/patch/beamng-drive-v0-41/) § BeamNG.drive v0.41 patch notes, graphics)
- Game 0.41.0.0 has 127 official vehicle folders (125 in 0.40.6.0) and one more level archive, all read without a parse error, and the rule checks give the same results as on 0.40.6.0 (game install: sources/install-checks/0.40.6.0.json and 0.41.0.0.json; scripts/game_update.py run 2026-12-19). Measured: extract: 127 vehicles from 128 archives, 0 parse errors; verify-rules: 27 of 33 hold, the same kinds fail as on 0.40.6.0; levels: 22 archives against 21.

<!-- beamgraph:sources:end -->
