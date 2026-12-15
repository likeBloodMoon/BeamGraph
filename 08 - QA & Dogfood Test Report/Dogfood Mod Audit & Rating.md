---
type: qa-report
system: qa
file: "examples/beamgraph_kart.zip"
connects_from:
  - "[[index]]"
connects_to:
  - "[[JBeam Anatomy & Slots]]"
  - "[[Slidenodes, Rails & Controllers]]"
  - "[[main.materials.json (PBR 1.5)]]"
  - "[[Texture Suffixes & DDS Cooking]]"
  - "[[Triggers2 & Interaction Maps]]"
---

# Dogfood Mod Audit (`beamgraph_kart.zip`)

We wanted to know whether BeamGraph (originally v1.2.0) and `agent-pack/` can guide an AI agent to produce a clean BeamNG.drive vehicle mod from scratch. To test it, we generated a complete drop-in vehicle mod (`examples/beamgraph_kart.zip`) strictly from BeamGraph's rules and audited it with `scripts/lint_mod.py` plus a physics/geometry checker. The zip is a source example for `mods/unpacked/` use: it holds the source `.png` textures and no cooked `.dds`, so do not upload it as it is. A release zip ships the cooked DDS files instead (see [[Texture Suffixes & DDS Cooking]]). Its emissive maps use `.color.png`, as official content does.

## Bugs caught and fixed during the test loop

1. Vault catch, later reversed (`instanceDiffuse: true`): v1.1.0 added a rule that `colorPaletteMap` stages require `"instanceDiffuse": true`. The v1.4.0 source check found that the official Materials v1.5 page applies instance colour only to layers without a palette map, so the rule and its linter error were removed.
2. Vault catch (`vehicleController`): the docs ask every vehicle or prop to declare `vehicleController` (or `dummy` for props) inside `"controller"`. The later 0.40.6.0 install check narrowed this: the game adds `dummy` by itself when nothing is declared, and official vehicles declare `vehicleController` when they have a combustion engine or a gearbox. This led to [[Slidenodes, Rails & Controllers]] and a linter check.
3. Mod catch (`triggers2` local vs. global offset): pass 1 put global coordinates in the positional `baseTranslation`, which is relative to `idRef:`. Fixed to `"baseTranslationGlobal"` and documented in [[Triggers2 & Interaction Maps]].
4. Mod catch (anti-roll torsionbar angle `60.8°` → `86.3°`, and dummy beam): the front anti-roll bar was re-routed onto `["fw1r", "c2r", "c2l", "fw1l"]` (`86.3°`), and the `breakGroupType: 1` dummy detachment beam was placed on `["fw1r", "c2r"]`.
5. Linter catch (procedural wheel node groups): in pass 1, `lint_mod.py` flagged `wheelhub_FL..RR` because `pressureWheels` creates those groups procedurally. Fixed in `lint_mod.py`.

## The current kart (rebuilt 2026-12-15, tested in game 0.41)

The kart was rebuilt in Blender 5.3.1 with real meshes in place of the first block-outs. It was spawned in game 0.41.0.0: it drives and steers.

| Metric | Result |
| :--- | :--- |
| `lint_mod.py` (with the 0.41 index) | 0 errors, 1 warning (no cooked `.dds`, expected for a source example) |
| Nodes / beams | 58 / 350 |
| Chassis node mass | 171.9 kg (excluding the procedural tires and hubs; printed by `lint_mod.py`) |
| Max 2000 Hz stability ratio | `0.517` (vault heuristic limit `0.85`, not an official figure) |
| Powertrain | 7 devices, driving the rear wheels |
| Collada meshes | 17, all named in the JBeam |
| Seat | `seat_occupant_FL` slot (default `occupant_generic`) plus `occupantSystem` in the body part |
| Tire pressure | `$tirepressure_F`/`_R` in psi, default 14 (range 8 to 24) |

Not checked in game yet: the lights (the emissive maps were renamed to `.color.png` after the in-game test), sitting in the seat with the occupant camera, and crash behaviour.

## Open points

| Finding | Effect on the kart | Status |
| :--- | :--- | :--- |
| `info.json` and `info_base.json` still use `default_color` and a `colors` list | Legacy keys; the 0.37 paint system uses `paints` and `defaultPaintName1` to `defaultPaintName3` ([[Vehicle Configs (.pc & info.json)]]) | Open |
| The spring/mass stability figure is a heuristic, not an official limit | The ratio above is informative only | Compare with vanilla cars via `beamgraph.py verify-rules` |

