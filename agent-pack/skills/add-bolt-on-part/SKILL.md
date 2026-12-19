---
name: add-bolt-on-part
description: Add a new part (gauge pod, spoiler, bumper, accessory) that fits an existing slot of an official BeamNG.drive vehicle, as an add-on mod that does not replace official files.
---

# Skill: Add a bolt-on part to an existing vehicle

Paths: `python scripts/...` commands, `_ref/` and note paths such as `07 - Golden Starters/...` are relative to the BeamGraph checkout. From a mod repo, run them as `python "<BeamGraph>/scripts/..."` and read the notes from that folder; ask the user for its path once (`BG-INSTALL-007`).

Read first: `02 - JBeam & Physics/JBeam Anatomy & Slots.md`, skill `wire-slots2-part`, and the case study `08 - QA & Dogfood Test Report/Case Study - Pillar Pod Digital Gauges.md` (a real add-on mod checked this way).

## Steps
1. Find the slot. `python scripts/beamgraph.py query <model> slots --config <config>` shows which slots exist; `query find --slot-type <slotType>` shows which official parts already fill it. Pick an existing slot, or add your own slot row only inside your own part. Official vehicles have a general slot for add-ons, described as "Additional Modification". Check its name with `query <model> slots`; the Covet has `covet_mod` on game 0.40.6.0. Use it when the part does not replace a stock part.
2. Copy nothing wholesale. Reference the base vehicle's nodes, node groups and materials by name; the linter resolves them through the index.
3. Find the nodes to attach to. `query <model> nodes --near x,y,z --radius 0.3` lists the nodes around a point with id, position, defining part and node groups, nearest first (+X left, +Y backward, +Z up, in metres; write `--near=-0.2,1.3,0.4` when the first number is negative). `query <model> nodes --part <partName>` lists the nodes of one part and `--group <group>` those of one node group. Use nodes of parts marked `fitted`, best of all the body, because a beam to a node of a part that is not fitted is lost. Positions are as written in the part file: a slot can move the part it holds, so check the result in game with the JBeam debug view.
4. Name everything uniquely: part key, mesh object names, material names and file names all carry your mod prefix. Never reuse an official part name, or the game would load yours instead of the official one.
5. Write the part in `vehicles/<model>/<yourmod>/<yourmod>_<part>.jbeam`. `python scripts/beamgraph.py scaffold <model> <slotType> --name <yourmod> --out <mod folder>` writes that file with the right `slotType` and empty `flexbodies`, `nodes` and `beams` tables; `07 - Golden Starters/Starter - Minimal Vehicle Part.jbeam` shows the modifier rows to add. The part needs `information`, a `slotType` equal to the chosen slot type, and only the `nodes`/`beams` it needs.
6. A part without a mesh is fine (a weight, a brace): leave out `flexbodies` and skip the next step. For a visible part, add `flexbodies`, export the `.dae` (see `01 - 3D & Collada Pipeline/`) and add a `<yourmod>.materials.json`. Texture rules are in `03 - Materials & Textures/`.
7. Optionally add a `.pc` that selects the part (skill `add-vehicle-config`).

## Done when
- `python scripts/beamgraph.py extract` has been run, and `python scripts/lint_mod.py <mod>` shows 0 errors with the index (references checked against the base vehicle) and no `[OVERWRITE]` warnings.
- The part loads in game: `python scripts/ingame_test.py --mod <mod> --model <model> --config <a .pc that fits the part> --expect-part <part>` passes (part active, no error or warning about the mod in the log). It starts the game with a throw-away user folder and quits by itself. If the game cannot be started here, ask the user to check the slot's dropdown, and say it has not been checked.
