---
type: reference
system: qa
connects_from:
  - "[[index]]"
connects_to:
  - "[[Using BeamGraph with AI Agents]]"
  - "[[Vehicle Lua (vlua) & Electrics]]"
  - "[[Rule Index]]"
---

# Agent Evaluation (2026-12-14)

A first, small test of whether BeamGraph helps an AI coding agent make correct mod files. The result is plain: on these ten tasks it did not. Agents without BeamGraph scored as well as agents with it, and the one mistake in the whole run was caused by a wrong statement in BeamGraph itself.

## Setup

- Ten small modding tasks for game 0.40.6.0 (`eval/TASKS.md`): a translation, a GE Lua extension that loads by itself, a Vue HUD app, a main menu button, a per-physics-step vehicle controller, a minimal level, a mission folder, packing a mod for the repository, a driver seat, and a controller that resets its state.
- Two arms, same model, each split over two fresh agents (tasks 1 to 5 and 6 to 10). One arm had the BeamGraph repository and its linter. The other had no repository. Both could use the web. Neither had the game.
- Scoring is automatic (`eval/score.py`): 53 checks, each tied to a fact confirmed from the official docs or from a 0.40.6.0 install, for example that translation files must end in `.translation.json`, or which controller function the game calls on reset. Nothing was loaded in game.

## Result

| Arm | Checks passed |
| :--- | ---: |
| With BeamGraph | 52 of 53 |
| Without BeamGraph | 53 of 53 |

Full per-task results: `eval/results-2026-12-14.json`.

The one failed check was in the BeamGraph arm, task 5. The agent wrote a controller with an `updatePhysicsStep` function, because BeamGraph said that is the 2000 Hz controller hook. It is not. In `lua/vehicle/controller.lua` the function the game calls on every physics step is the controller's `update(dt)`; `updatePhysicsStep` is only the name the profiler gives it. The agent without BeamGraph found `update` in a public mod. The wrong statement had entered BeamGraph the same day, from a misreading of that file during the install check. It is corrected in the note, the rulebook and the claim record.

## What this does and does not show

- The control agents were not guessing. They read the official docs and cloned public mods as references. With web access a careful agent gets these small tasks right.
- The check list measures file names, keys and hook names. It does not measure whether a mod works in game, and it cannot see what an agent got right by luck.
- Time and effort were similar. On tasks 6 to 10 the BeamGraph agent took about 160 seconds and the control agent about 210. The run for tasks 1 to 5 was interrupted, so its times cannot be compared.
- The tasks avoid the place where BeamGraph should matter most: work that depends on the user's own install, such as adding a part to an official vehicle, where names cannot be found on the web. That needs a separate test with the local index.
- Ten tasks and one run per arm is a small sample. A difference of one check means nothing statistically.

## What changed because of it

- The controller hook name is corrected everywhere.
- The linter now accepts `locales/` as a top-level mod folder; the evaluation showed it rejected a translation-only mod.
- The roadmap's exit test for v1.6, "the evaluation set shows a measurable gain", is not met. The next evaluation should use install-dependent tasks and load the results in game.
