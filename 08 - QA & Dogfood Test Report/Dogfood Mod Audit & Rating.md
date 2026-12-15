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

We wanted to know whether BeamGraph (originally v1.2.0) and `agent-pack/` can guide an AI agent to produce a clean BeamNG.drive vehicle mod from scratch. To test it, we generated a complete drop-in vehicle mod (`examples/beamgraph_kart.zip`) strictly from BeamGraph's rules and audited it with `scripts/lint_mod.py` plus a physics/geometry checker. The zip is a source example for `mods/unpacked/` use: it holds the source `.png` textures and no cooked `.dds`, so do not upload it as it is. A release zip ships the cooked DDS files instead (see [[Texture Suffixes & DDS Cooking]]). Its emissive maps were renamed to `.color.png` on 2026-12-15 to match official content.

## Bugs caught and fixed during the test loop

1. Vault catch, later reversed (`instanceDiffuse: true`): v1.1.0 added a rule that `colorPaletteMap` stages require `"instanceDiffuse": true`. The v1.4.0 source check found that the official Materials v1.5 page applies instance colour only to layers without a palette map, so the rule and its linter error were removed.
2. Vault catch (`vehicleController`): the docs ask every vehicle or prop to declare `vehicleController` (or `dummy` for props) inside `"controller"`. The later 0.40.6.0 install check narrowed this: the game adds `dummy` by itself when nothing is declared, and official vehicles declare `vehicleController` when they have a combustion engine or a gearbox. This led to [[Slidenodes, Rails & Controllers]] and a linter check.
3. Mod catch (`triggers2` local vs. global offset): pass 1 put global coordinates in the positional `baseTranslation`, which is relative to `idRef:`. Fixed to `"baseTranslationGlobal"` and documented in [[Triggers2 & Interaction Maps]].
4. Mod catch (anti-roll torsionbar angle `60.8°` → `86.3°`, and dummy beam): the front anti-roll bar was re-routed onto `["fw1r", "c2r", "c2l", "fw1l"]` (`86.3°`), and the `breakGroupType: 1` dummy detachment beam was placed on `["fw1r", "c2r"]`.
5. Linter catch (procedural wheel node groups): in pass 1, `lint_mod.py` flagged `wheelhub_FL..RR` because `pressureWheels` creates those groups procedurally. Fixed in `lint_mod.py`.

## Audit metrics

| Metric | Result | Status |
| :--- | :--- | :--- |
| `lint_mod.py` errors / warnings | 0 errors / 2 warnings (see status below) | PASS |
| Chassis + suspension node mass | 287.4 kg (excl. procedural tires/hubs; figure printed by `lint_mod.py`) | Realistic kart |
| Center of gravity (`X, Y, Z`) | `(-0.003, 0.040, 0.427) m` | Low, centered |
| Wheelbase / track (F & R) | `1.84 m` / `1.36 m` & `1.40 m` | Symmetric |
| Max `2000 Hz` CFL stability ratio | `0.468` (vault heuristic limit `0.85`, not an official figure) | Below the heuristic limit |
| Anti-roll torsionbar lever angle | `86.3°` (the docs advise as close to `90°` as possible) | Close to the target |
| Powertrain DAG & `connectedWheel` | 7 devices → `RL`, `RR` | Verified |
| Collada mesh & material binding | 12/12 meshes, 4/4 `mapTo`, 8/8 `glowMap` states | Verified |
| Texture Cooker PNG audit | 22/22 valid; all single-channel `.data.png` = Grayscale BC4 | Verified |

## Status after the v1.4.0 source check

The kart was generated from BeamGraph's rules as they stood in v1.2.0, and this report records static checks only. No in-game test is documented here, so the earlier self-awarded score was removed. The December 2026 source check ([[Verification Ledger]]) found that some of those rules were wrong, and the kart inherits them:

| Finding | Effect on the kart | Status |
| :--- | :--- | :--- |
| Mods are not meant to author `occupantSlots`; the documented pattern is a `slots2` seat row (`seat_occupant` → `occupant_generic`) plus `occupantSystem` | Rebuilt in v1.5: `bgk_body_std` now has a `seat_occupant_FL` slot (default `occupant_generic`) and `occupantSystem`, and the `bgk_body` slot in the main part passes `$isDriver`. The `occupantSlots` section is gone. Node and beam counts did not change | Static checks pass. Open: spawn in-game, then tune `nodeMove` and `nodeRotate1` (the current values are a first guess) |
| `instanceDiffuse` is not required on palette-painted stages | Harmless extra key in the kart's paint material | Open: compare with a vanilla paint material |
| The spring/mass stability figure is a heuristic, not an official limit | The `0.468` ratio above is informative only | Compare with vanilla cars via `beamgraph.py verify-rules` |
| Meshes are programmatic block-outs | Placeholder art | By design |

Current linter result: 0 errors, 2 warnings (no cooked `.dds`; default part `occupant_generic` not found). The second warning is expected when the linter runs without a local game index, because `occupant_generic` is a game part in `vehicles/common/passengers` and the kart does not ship it.
