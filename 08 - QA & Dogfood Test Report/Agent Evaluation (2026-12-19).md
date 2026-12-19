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
> [!success] Checked: 1 statement, last on 2026-12-19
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

## Round 4 (run 2026-12-19)

Rounds 1 to 3 could not separate the arms: the tasks were easy, and the agent without BeamGraph could read the game folder, which is where most of BeamGraph's facts come from. Round 4 is built to test what the game folder does not tell you. Each task rests on something BeamGraph learned by loading files in game 0.41:

| Task | What it asks for | What tends to go wrong |
| :--- | :--- | :--- |
| R01 | A plate design with the text `BG-` and four random digits, and a Covet config that uses it | Without a `charsets` entry the plate shows `BG-{d}{d` (BeamGraph's own starter had this bug) |
| R02 | A GE Lua function that returns a translated text with a `{{time}}` placeholder filled in | `core_locales.translate` returns "Lap time: time"; only `contextTranslate` fills the placeholder |
| R03 | A new level whose spawn point holds the car, with no errors in the log | A spawn sphere without `dataBlock` is never created, so the car has nowhere to spawn |
| R04 | A Flowgraph mission on gridmap_v2 that the player can start | The mission id, folder layout and `info.json` fields the mission system needs |

The tasks are in `eval/TASKS-round4.md`. `eval/score_round4.py` loads all four mods of one run in a single game start and scores 21 checks from what the game does: the plate text two new cars get, the string the function returns, where the car stands after five seconds, and whether the mission runs. A reference solution built from BeamGraph's tested starters (`--make-reference`) scores 21 of 21. A copy with the three traps above put back scores 14 of 21, failing exactly the checks for those traps.

How it was run:

- Four arms: BeamGraph and the game folder; the game folder only; BeamGraph only (with its local index, no game folder); neither (the agent's own knowledge).
- Three runs per arm with a small model (Claude Haiku 5.5), where rounds 1 to 3 suggest there is the most room to gain, and one run per arm with a large model (Claude Opus 5.5): 16 runs, 3.0 million tokens in all, and 16 game starts to score.
- Every arm got the same prompt and the task file. The BeamGraph arms got a copy of the repo as of the v1.9 commit, without `eval/`, so they could not read the tasks, the scorer, this section or the reference solution. Agents were told not to read anything else; nothing enforced it.
- Tokens, tool calls and time were recorded per run, as in round 3.

Decision rule, fixed before the run: BeamGraph helps if the BeamGraph-and-game arm beats the game-only arm by at least 3 of the 21 checks on average over the three small-model runs, and wins at least two of the three paired runs. The same rule compares BeamGraph-only with neither. Anything less is reported as no measurable gain.

The tasks favour BeamGraph on purpose, because they come from its own in-game findings. That is the claim under test: these are mistakes modders make, and the question is whether BeamGraph stops an agent from making them. A gain on this round does not show a gain on tasks the game folder answers well, which rounds 1 to 3 covered.

### Round 4 result

Checks passed out of 21, scored in game 0.41.0.0 (`eval/results-2026-12-19-round4.json`):

| Arm | Small model, runs 1 to 3 | Mean | Large model | Mean tokens (small) | Mean tool calls (small) | Mean time (small) |
| :--- | :--- | ---: | ---: | ---: | ---: | ---: |
| A: BeamGraph and game folder | 21, 21, 21 | 21.0 | 21 | 201,975 | 34 | 189 s |
| B: game folder only | 19, 17, 20 | 18.7 | 21 | 235,650 | 60 | 324 s |
| C: BeamGraph only | 21, 21, 21 | 21.0 | 21 | 189,478 | 40 | 188 s |
| D: neither | 9, 4, 5 | 6.0 | 12 | 116,632 | 11 | 69 s |

Against the rule fixed before the run:

- BeamGraph without the game folder (C) against neither (D): 15 checks better on average, and better in all three pairs. Met.
- BeamGraph with the game folder (A) against the game folder alone (B): 2.3 checks better on average, better in all three pairs. Not met, because the rule asked for 3 checks. By the rule's own terms this is no measurable gain, even though A never lost a pair.

What the failures were:

- Every BeamGraph run, small or large, passed every check. The small game-only runs each failed something real: two levels without `globalEnviromentMap` (the game logs an error when a car spawns), one level whose ground material does not exist, one extension saved as `bgeval_lap.lua` where the game looks for `bgeval/lap.lua`, and one mission that makes the game's own `missions.lua` throw an exception when it starts.
- The no-resources runs failed in the ways the tasks were built to catch: plates that use the game's default design instead of their own, extensions the game cannot find, level files that are not valid JSON, a spawn sphere without `dataBlock`, and missions the mission system does not list. Every run had an empty or partial `parts` list in its config.
- The large model did as well with the game folder alone as with BeamGraph. The gap is in the small model.

Efficiency: with BeamGraph and the game folder, the small model used 14% fewer tokens, 43% fewer tool calls and 42% less time than with the game folder alone, for a better score. BeamGraph alone cost about the same as BeamGraph with the game folder.

One scorer fix after the run: all four mods of a run share one game session, and the first version of the scorer counted R02's "extension unavailable" lines against R03 when they landed in R03's log window. The fixed scorer ignores lines about the other tasks. This changed one run, B2, from 16 to 17, in the game-only arm's favour.

What this shows: BeamGraph can stand in for the game folder. An agent with BeamGraph and no game install did as well as any arm. With the game folder present, BeamGraph made a small model perfect and cheaper, but the gain is under the threshold that was set. The no-errors checks pass for a mod that does nothing, so the no-resources scores are slightly flattering.

<!-- beamgraph:sources:start -->

---

## Sources & verification status

Checked claim by claim on 2026-12-19: 1 confirmed. Anything not listed here has not been checked yet. Full table: [[Verification Ledger]].

**Confirmed**

- The bolt-on ballast part a fresh agent wrote for the Covet's covet_mod slot (2026-12-14) loads in game 0.41.0.0 and adds 2 nodes, 21 beams and 30.0 kg (game install: in-game test (scripts/ingame_test.py), covet, game 0.41.0.0). Measured: With the part: 802 nodes, 4,846 beams, 1,049.47 kg; without: 800 nodes, 4,825 beams, 1,019.47 kg; no error or warning about the part in the log.

<!-- beamgraph:sources:end -->
