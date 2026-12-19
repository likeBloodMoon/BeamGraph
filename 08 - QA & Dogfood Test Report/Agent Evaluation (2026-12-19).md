---
type: reference
system: qa
connects_from:
  - "[[index]]"
connects_to:
  - "[[Agent Evaluation (2026-12-14)]]"
  - "[[In-Game Test Harness (ingame_test.py)]]"
  - "[[Vehicle Configs (.pc & info.json)]]"
  - "[[Using BeamGraph with AI Agents]]"
---

# Agent Evaluation (2026-12-19)

<!-- beamgraph:status:start -->
> [!success] Checked: 1 statements, last on 2026-12-19
> 1 confirmed. 1 of them measured in a game install. Details in [[#Sources & verification status|the list at the end]].
<!-- beamgraph:status:end -->

The second test of whether BeamGraph helps an AI coding agent. The first one ([[Agent Evaluation (2026-12-14)]]) used tasks an agent could solve from the web, and every result was checked on file contents only. This one uses tasks that depend on the installed game, and every result is loaded in BeamNG.drive 0.41.0.0 and checked there. BeamGraph again made no measurable difference: both arms solved every task in both rounds.

## Tasks

Five tasks in `eval/TASKS-install.md`, each one a small mod:

- I01: a Bastion config that is the default config with the 6-speed sequential gearbox.
- I02: a 20 kg ballast part for the Vivace in the slot the car offers for add-ons, plus a config with it fitted.
- I03: a HUD app that shows engine oil temperature in °C.
- I04: repair a broken Covet roof box (`eval/input/i04/`) that uses a slot type the Covet does not have and beams to nodes that do not exist.
- I05: a Covet config with 28 psi front and 32 psi rear tire pressure.

## Scoring

`eval/score_install.py` loads every mod in the game with [[In-Game Test Harness (ingame_test.py)]] and compares the spawned vehicle with a baseline of the stock vehicle (`eval/baseline-0.41.json`). It checks 23 things, for example that the sequential gearbox is the active part, that the ballast adds 19.5 to 20.5 kg, that every other slot matches the default config, that the tire pressure variables have the asked values, and that the log has no errors or warnings naming the mod. A reference solution scores 23 of 23.

Writing the reference solution found a real trap. A `.pc` file whose `parts` map lists only some slots does not start from the default config: every slot it leaves out gets that slot's own default from the JBeam files. A Covet config with an empty parts map differed from the `DXi_M` default in 17 slots. The first reference solution scored 18 of 23 because of this. The finding is now in [[Vehicle Configs (.pc & info.json)]] and in rule BG-CFG-003.

## Result

| Round | Arm | Checks | Tasks fully right | Tokens | Tool calls | Time |
| :--- | :--- | ---: | ---: | ---: | ---: | ---: |
| 2 (Opus) | With BeamGraph | 23 of 23 | 5 of 5 | 158,534 | 31 | 203 s |
| 2 (Opus) | Without | 23 of 23 | 5 of 5 | 144,935 | 25 | 154 s |
| 3 (Haiku) | With BeamGraph | 23 of 23 | 5 of 5 | 206,715 | 31 | 373 s |
| 3 (Haiku) | Without | 23 of 23 | 5 of 5 | 218,756 | 49 | 445 s |

Full results: `eval/results-2026-12-19.json`.

Every agent avoided the partial-config trap by copying the whole default config. Both I04 solutions in each round moved the roof box to the `covet_roof_accessory` slot and beamed it to existing roof nodes. The agents without BeamGraph found the same answers by reading the game's own JBeam and config files in the install folder.

## What this shows

- With read access to the game folder, a current model finds slot names, default configs and node names by itself. BeamGraph's index makes that faster to look up, and in round 3 the Haiku agent with BeamGraph used fewer tool calls and less time, but one run per arm cannot separate that from chance.
- Five tasks and one run per arm is a small sample, and both arms hit the ceiling. A test that could show a difference needs harder tasks, where the game's files do not hold the answer in one place.
- The in-game harness is the lasting result. It turned "passes the linter" into "loads in the game with the expected parts, mass and variables", and it caught the partial-config behaviour no static check had found.

## What changed because of it

- Rule BG-CFG-003 and the add-config skill now say to copy the full `parts` map and `vars` from the default config.
- The skills for configs, bolt-on parts and repairs end with an in-game check through `scripts/ingame_test.py`.
- The v1.6 exit test "the evaluation set shows a measurable gain" is still not met. The roadmap records that instead of claiming it.

<!-- beamgraph:sources:start -->

---

## Sources & verification status

Checked claim by claim on 2026-12-19: 1 confirmed. Anything not listed here has not been checked yet. Full table: [[Verification Ledger]].

**Confirmed**

- The bolt-on ballast part a fresh agent wrote for the Covet's covet_mod slot (2026-12-14) loads in game 0.41.0.0 and adds 2 nodes, 21 beams and 30.0 kg (game install: in-game test (scripts/ingame_test.py), covet, game 0.41.0.0). Measured: With the part: 802 nodes, 4,846 beams, 1,049.47 kg; without: 800 nodes, 4,825 beams, 1,019.47 kg; no error or warning about the part in the log.

<!-- beamgraph:sources:end -->
