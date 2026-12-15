---
type: reference
system: qa
file: "scripts/lint_mod.py, scripts/lint_content.py, scripts/beamgraph.py"
connects_from:
  - "[[index]]"
  - "[[Local Vehicle Data (beamgraph CLI)]]"
connects_to:
  - "[[Verification Ledger]]"
  - "[[Local Vehicle Data (beamgraph CLI)]]"
  - "[[What Official Content Uses (game 0.40.6.0)]]"
---

# Linter Findings on Official Content (game 0.40.6.0)

`python scripts/beamgraph.py lint-vanilla` runs the mod linter over every official vehicle archive. A rule that fires there is one of three things: a linter mistake, a rule the vault got wrong, or a real leftover in an official file. This note goes through every kind of finding from the run on game 0.40.6.0 (125 archives) and records what was decided. The index it relies on is described in [[Local Vehicle Data (beamgraph CLI)]]. The claims behind the rules are in the [[Verification Ledger]].

## The run before the review

- 125 official vehicle archives, 118 of them without errors.
- 12 errors and 4,517 warnings as printed.
- 275 of those lines were not findings. They were summary lines of the form "N more finding(s) of this kind not listed". They were counted as kinds of their own and hid the real number of findings behind them.
- 2,092 lines came from one bug: the overwrite check compared each official archive with the list of official files, so every file "replaced a game file".

## How to read the table

- Count is the number of lines the linter printed for that kind before the review. "+ n summary" is the number of summary lines of that kind. The findings hidden behind a summary line were not counted in that run.
- Decision is one of: fixed (the rule was wrong on official content), kept (a true finding about official files that a modder should still hear about), dropped, or lowered.
- "Resolved elsewhere" means: when an official archive is linted, a name that another official vehicle defines is no longer reported. It is counted and printed as one line at the end of `lint-vanilla`.
- The last column says whether the rule still fires for a mod.

## Kind by kind

| Kind | What it means | Count | Decision | Fires for mods |
| :--- | :--- | :--- | :--- | :--- |
| File has the same path as a game file (`[OVERWRITE]`) | A mod file replaces an official file | 2,018 + 74 summary | Fixed. The check is off when the target is an official archive | Yes, unchanged |
| "N more finding(s) of this kind not listed" | Not a finding. A part had more than 3 findings of one kind | 275 | Fixed. `lint-vanilla` adds the N to the kind they belong to and no longer lists the line as a kind | The line still appears in a mod report |
| Flexbody uses a node group that no part defines | The mesh has no nodes of that group to follow | 532 + 36 summary | Kept. Resolved elsewhere when another official vehicle defines the group | Yes, warning |
| Part enables an action its interaction maps do not define | `actionsEnabled` names an action | 364 + 35 summary | Fixed for official content. The game's own actions are not in the index, so an official archive cannot be checked | Yes, warning, only when the mod ships an interaction map |
| Texture path lacks a leading `/` | Style advice of the vault | 194 + 59 summary | Dropped. The advice has no source, and official materials use paths without the slash | No |
| Zero-length beam | Both nodes of a beam sit at the same position. The game loader warns about it | 160 + 28 summary | Kept | Yes, warning |
| Slot default part is not defined | The default of a slot names a part that is not in the vehicle or in `vehicles/common` | 138 + 1 summary | Kept. Resolved elsewhere when another official vehicle defines the part | Yes. Error with the index, warning without |
| Collada material slot has no `mapTo` | A mesh uses a material that no materials file of the vehicle or of common maps | 137 + 41 summary | Partly fixed. Names are now compared without case, as the game does. Resolved elsewhere when another official vehicle has the material. The rest is kept | Yes, warning. Error for a vehicle checked without the index |
| `deformationTriggerRatio` left set at the end of `beams` | The docs call the check CPU-expensive and ask to use it only where needed | 116 | Kept. 116 official parts do it, so it stays a warning and never an error | Yes, warning |
| Material names a `.dds` file | The docs ask for the `.png` name | 96 + 28 summary | Lowered. Now one line per vehicle folder with the count and one example | Yes, one warning per vehicle folder |
| Missing texture file | A material names a texture inside the vehicle's own folder that the archive does not hold | 63 + 13 summary | Kept. For mods, a file the game itself ships now counts as present | Yes. Error for a vehicle checked without the index, else warning |
| Powertrain input is not defined | A device takes its input from a device that no part of the vehicle or of common defines | 61 + 6 summary | Kept. Devices of `vehicles/common` are now known through the index. Device names repeat across vehicles, so this kind is not resolved elsewhere | Yes. Warning with the index, where the base vehicle's devices are known too. Error for a vehicle checked without it |
| Mesh names not in the `.dae` files (one line per vehicle) | Flexbodies and props name meshes the linter did not find in the archive | 59 | Fixed. Mesh names of common come from the index. Names that start with `$` are variables and are skipped. Each unknown name is now listed on its own. When the archive or common ships a `.cdae` without a `.dae`, the names cannot be checked and are counted, not reported | Yes. Error when every mesh file of the mod, the base vehicle and common could be read. Otherwise one warning that says which side ships cached meshes |
| `.pc` configs equip unknown parts (one line per vehicle) | A config names a part that is not in the vehicle or in common | 42 | Partly fixed. The value `none` is not a part name. Resolved elsewhere when another official vehicle defines the part. The rest is kept | Yes, warning |
| Very stiff beam for its node mass | `beamSpring` divided by node weight is far above what official content normally uses. Not an official limit | 42 + 14 summary | Kept. These are the outliers the rule is meant to show | Yes, warning |
| Torsionbar lever angle under 45 degrees (one line per vehicle) | The docs advise an angle near 90 degrees | 32 | Kept | Yes, warning |
| `glowMap` state names a missing material | The `off`, `on` or `on_intense` material is not in any materials file the linter knows | 32 + 6 summary | Partly fixed. Compared without case. Resolved elsewhere when another official vehicle has the material. The rest is kept | Yes, warning. Error for a vehicle checked without the index |
| Slidenode names a rail no part defines | The rail is not in the archive | 26 + 4 summary | Fixed for official content. Rail names are not in the index, so an official archive cannot be checked | Yes, warning |
| Part uses `@name`, which no materials file defines | `@name` is a texture drawn at run time, for example a gauge screen. It is not a material name | 15 | Fixed. A name is known when a material of the same archive uses `@name` as a map. Silent for official content, because the material can sit in another vehicle folder | Yes, warning with new wording |
| Node is defined only in another official vehicle | A beam names a node that this vehicle and common do not have, but another vehicle does | 8 + 2 summary | Fixed for official content. Counted as resolved elsewhere | Yes, warning |
| `refNodes` polarity | The back, left or up node is not behind, left of or above the ref node | 7 | Kept. Identical lines are now printed once. The check uses the last definition of a node id, so it can be wrong when two variants of a part reuse an id | Yes. Error without the index, warning with it |
| `emissiveMap` without `emissiveIntensityNits` | A version 1.5 material has an emissive map and no brightness in nits | 6 | Kept | Yes, warning |
| Controller file not found (error) | A part lists a controller that is not in `lua/vehicle/controller` | 6 | Partly fixed. Controllers in `vehicles/common/lua/controller` are now found through the list of official file paths. What remains is a part that names a controller the install does not have | Yes, error |
| Beam names a node that exists nowhere (error) | The node id is in no official vehicle | 5 + 1 summary | Kept. These are leftovers in official files | Yes. Error with the index or for a vehicle, warning for an add-on without the index |
| `up_axis` is not `Z_UP` | The Collada file was exported with another up axis | 4 | Kept. Four official props do it | Yes, warning |
| Missing `main.materials.json` | The vehicle has meshes and no materials file in its folder | 4 | Fixed. With the index the materials can come from common, and each unresolved material slot is reported by its own rule | Only without the index, as an error for a vehicle |
| `.pc` file is not format 2 | The config uses the older format | 4 + 1 summary | Kept | Yes, warning |
| `connectedWheel` matches no wheel | A shaft names a wheel that the linter does not know | 3 | Fixed. Names from the `rotators` and `hubWheels` tables are now accepted | Yes. Warning with the index, error for a vehicle checked without it |
| Hub beam damping is high | A `pressureWheels` damping value is 15 or more. The docs recommend less than 10 | 3 | Kept. One official prop | Yes, warning |
| 0-byte file | An empty file is in the archive | 2 | Kept | Yes, warning |
| `$fuel` above `fuelCapacity` | A config sets more fuel than the largest tank the linter saw. Not a game rule | 1 | Kept | Yes, warning |

## What the index can and cannot resolve

- Resolved through the index now: part names, node ids, node groups, material names, slot types, variables, controller files, mesh names and powertrain device names of the base vehicle and of `vehicles/common`.
- Not in the index: action names, rail names and the maps that materials use. Rules that need them stay warnings for mods and are silent for official archives.
- Electrics names come from `_ref/electrics.json`. Unknown names in `props` (`func`), `glowMap` (`simpleFunction`) and `hydros` (`inputSource`) are warnings for mods; the check is off for official archives and for mods whose Lua uses computed keys.
- Mesh names are only as complete as the mesh files. A `.cdae` that ships without its `.dae` cannot be read. `lint-vanilla` prints how many mesh names it could not check for that reason.

## After the review

Measured on the same install on 2026-12-14, after the changes: 10 error lines and 1,521 warning lines across the 125 official vehicle archives, with 118 archives free of errors. Before the review the same run gave 12 error lines and 4,517 warning lines. The errors are the same leftovers in official files as before: unresolved node references in three vehicles, and parts in four vehicles that list a controller file the game does not ship. 921 references were resolved through another official vehicle and are no longer reported. The new mesh check reports 68 flexbody or prop meshes that no `.dae` of the vehicle or of `vehicles/common` defines. All 373 official `.dae` files could be read, so none of the mesh results rest on cached files.

## Game 0.41.0.0 (2026-12-15)

The same run on game 0.41.0.0 covers 127 official vehicle archives (the Starlander and the car crusher are new). The tool now prints findings, including the ones a report summarises as "N more", so its totals are not comparable with the 0.40.6.0 line counts above.

- 17 errors and 3,041 warnings, 119 archives free of errors. The errors are the same kinds of leftover as before: 10 unresolved node references (`atv`, `nine`, and new ones in a `pickup` flatbed cargo part) and 7 parts that list a controller file the game does not ship (now also `containerTrailer`, which lists `braking/absClassic`).
- 0.41 made one linter rule wrong. Official vehicles no longer ship a material for most of their `glowMap` keys, because the game generates those (glowMaps docs). Before the fix, about 1,400 Collada slots named like a `glowMap` key were reported as "no matching mapTo" (0.40.6.0 had 137 such warnings). `lint_mod.py` now treats every `glowMap` key of the mod as a defined material, which removed 1,237 warnings.
- `verify-rules`: 27 of 33 checks hold (26 on 0.40.6.0). The six that do not are the ones the vault already explains: odd `numRays` placeholders in hub and brake parts, the removed `beamSpring` ratio rule, `slots` tables with a `type` header, and three material keys no official material uses.

What the code guarantees, and the mock install in the test suite checks:

- No `[OVERWRITE]` line for an official archive.
- No summary line counted as a kind. The totals count every finding, also the ones a report leaves out.
- No finding for texture paths without a leading slash.
- One `.dds` line per vehicle folder at most.

Every kind that still fires on official content is a row marked "Kept" above, or the remainder of a row marked "Partly fixed".

## Related

- [[Verification Ledger]]: the claims behind the linter rules and their status.
- [[Local Vehicle Data (beamgraph CLI)]]: the index, `lint-vanilla` and how to run them.
- [[What Official Content Uses (game 0.40.6.0)]]: names and counts measured from the same install.
