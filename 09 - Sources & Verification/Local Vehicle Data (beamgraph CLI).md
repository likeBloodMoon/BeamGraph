---
type: tool
system: qa
file: "scripts/beamgraph.py"
connects_from:
  - "[[index]]"
  - "[[Install Cross-Check List]]"
connects_to:
  - "[[JBeam Anatomy & Slots]]"
  - "[[Powertrain Architecture]]"
  - "[[Vehicle Configs (.pc & info.json)]]"
---

# Local Vehicle Data (`beamgraph` CLI)

BeamGraph ships no game data. `scripts/beamgraph.py` reads the vehicle archives of your own installed copy of BeamNG.drive and builds a local index in `_ref/` (git-ignored). You or your AI agent then ask that index for real parts, slots, node/beam counts, powertrain values and mesh names, each with the file it came from. The same run counts what the official levels contain and lists the electrics value names the game's vehicle Lua uses.

## What it guarantees

- It is read-only. Archives are opened in read mode. Nothing is created, changed or deleted in the game folder or the user folder, and `extract` refuses to write its index there. The test suite checks this by hashing a mock install before and after.
- Every value records where it came from. Sources look like `content/vehicles/<model>.zip!/vehicles/<model>/<file>.jbeam`, and the index records the game version it was read from and how that version was detected.
- The index is local only. `_ref/` derives from game content, so do not commit or publish it.

## Finding the game

Every script finds the game and the user folder the same way (`detect_install` and `detect_user_folder` in `scripts/beamgraph.py`):

1. The game folder: `--game`, then the environment variable `BEAMNG_HOME`, then `steamapps/common/BeamNG.drive` in every Steam library. Steam itself is looked up in the registry and on every drive letter on Windows, and in `~/.steam`, `~/.local/share/Steam`, Flatpak and Snap folders on Linux. Each Steam folder's `libraryfolders.vdf` adds its other libraries.
2. The user folder: `BEAMNG_USER`, then the `userFolder` key of `BeamNG.drive.ini` (absolute, or relative to the ini's folder; empty means the default), then the default `%LOCALAPPDATA%\BeamNG\BeamNG.drive\current` or `~/.local/share/BeamNG/BeamNG.drive/current`.

The test suite checks both on made-up Windows and Linux layouts. CI runs it on Windows and Ubuntu, but the scripts have read a real install only on Windows so far.

## Commands

```bash
# 1. Build the index (auto-detects Steam libraries; or pass --game "<path to BeamNG.drive>")
python scripts/beamgraph.py extract
python scripts/beamgraph.py extract --include-mods        # also index <user folder>/mods

# 2. Ask it things
python scripts/beamgraph.py query list
python scripts/beamgraph.py query <model>                   # summary: totals, powertrain tree, slot tree
python scripts/beamgraph.py query <model> slots --config <config>
python scripts/beamgraph.py query <model> powertrain --verbose
python scripts/beamgraph.py query <model> part <partName>
python scripts/beamgraph.py query <model> configs
python scripts/beamgraph.py query find --slot-type <slotType>
python scripts/beamgraph.py query find --section <jbeamSection>
python scripts/beamgraph.py query <model> meshes [text]    # mesh names in the vehicle's .dae files
python scripts/beamgraph.py query common meshes            # meshes shared between vehicles
python scripts/beamgraph.py query <model> nodes [text]     # node ids with position, part and groups
python scripts/beamgraph.py query <model> nodes --near 0,1.3,0.4 --radius 0.4
python scripts/beamgraph.py query <model> nodes --part <partName> --group <group>
python scripts/beamgraph.py query levels                   # level statistics
python scripts/beamgraph.py query find --class <ClassName> # fields of one level object class
python scripts/beamgraph.py query electrics [text]         # electrics value names

# 3. Measure what official content really does, and test BeamGraph's rules against it
python scripts/beamgraph.py stats
python scripts/beamgraph.py verify-rules
python scripts/beamgraph.py lint-vanilla                    # linter false positives on official vehicles

# 4. Start an add-on part for a slot of an indexed vehicle
python scripts/beamgraph.py scaffold <model> <slotType> --name <mod_prefix> --out <mod folder>
```

Add `--json` to any query for machine-readable output. `query <model> part <name>` always prints JSON.

## Mesh names

`extract` reads the names of the `<geometry>` and `<node>` elements of every `.dae` file in a vehicle folder and in `vehicles/common`. It reads the files inside the archives in chunks and only looks at those tags, so nothing is unpacked and the vertex data is skipped. `extract` prints how long this took.

Each `_ref/vehicles/<model>.json` (and `common.json`) gets three fields:

| Field | Content |
| :--- | :--- |
| `mesh_names` | Sorted list of the names found |
| `mesh_files` | One entry per mesh file: `file`, `source`, `status`, and `names` (a count) when it was read |
| `mesh_names_complete` | `false` when the names of at least one file are unknown |

`status` is `parsed`, `cdae-only`, `skipped-large` or `unreadable`. A `.cdae` file is the game's binary cache of a `.dae`. When an archive ships only the `.cdae`, the tool does not guess: it records the file as `cdae-only` and marks the list as incomplete. A `.dae` larger than 512 MB is recorded as `skipped-large`. When the list is incomplete, a name that is missing from it is not proof that the mesh does not exist.

A flexbody or prop can also use a mesh from `vehicles/common`, so check both lists.

## Node positions

Each part record in `_ref/vehicles/<model>.json` has `node_rows`: one `[id, x, y, z, [groups]]` entry per node row, with the position as written in the file. The flat `node_ids` list of the vehicle folder is still there.

`query <model> nodes` lists the nodes with position, defining part and node groups. Use it to find the nodes an add-on part can attach to.

| Option | Effect |
| :--- | :--- |
| `[text]` | Only ids that contain the text |
| `--part <partName>` | Only nodes of that part (parts of `vehicles/common` work too) |
| `--group <group>` | Only nodes of that node group |
| `--near x,y,z --radius r` | Only nodes within `r` metres of the point (default 0.3), nearest first. Write `--near=-0.2,1.3,0.4` when the first number is negative |
| `--config <config>` | Resolve variables and the `fitted` column for that config instead of the default one |

How to read the output:

- Positions are in metres. +X is left, +Y is backward, +Z is up.
- A position given as a `$variable` or `$=` expression is resolved with the variables of the config. If that fails it is printed as written and left out of a `--near` search.
- A slot can move the part it holds (`nodeOffset`, `nodeMove`). That is not applied, so such nodes sit elsewhere in game. Wheels and other shared parts from `vehicles/common` are the usual case.
- `fitted` means the part is in the config. A beam to a node of a part that is not fitted is lost in that config, so prefer nodes of parts that every config has, such as the body.

## Level statistics

`extract` also scans `content/levels/*.zip` and writes counts to `_ref/levels.json`. It stores names and counts only, never object data.

| Key | Content |
| :--- | :--- |
| `archives`, `files`, `lines` | Level archives, `items.level.json` files and non-empty lines read |
| `invalid_lines`, `array_wrapped_files`, `invalid_examples` | Lines that are not one JSON object, files that start with `[`, and up to 10 places where that happened (file and line number) |
| `classes` | Objects per `class` |
| `fields` | Per class, how many objects set each field |
| `node_lengths` | Per class, how many values the entries of `nodes` have (4 for `DecalRoad`) |
| `info_keys` | Keys of each level's `info.json` and how many levels set them |
| `levels` | Per level: `files`, `objects`, `classes` and `info_source` |

`query levels` prints the summary. `query find --class DecalRoad` prints the fields of one class and the levels that use it. An unknown class name fails and lists close matches. These are the numbers behind the level tables in [[What Official Content Uses (game 0.40.6.0)]], so you can regenerate them for your own game version.

## Electrics names

`extract` collects the names of the values in `electrics.values` and writes them to `_ref/electrics.json`. It stores names and counts only, never Lua source text.

The names come from three places:

- The loose Lua files in `lua/vehicle` and `lua/common` of the install.
- Lua files inside the vehicle archives (`vehicles/<model>/lua/` and `vehicles/common/lua/`).
- Official JBeam: the `func` column of `props`, `simpleFunction` of `glowMap` entries, `inputSource` of `hydros`, `electricsName` columns and `...electricsName` options.

In Lua the tool recognises four patterns:

| Pattern | Example |
| :--- | :--- |
| `dotted` | `electrics.values.rpm` |
| `bracket` | `electrics.values["rpm"]` or `electrics.values['rpm']` |
| `alias` | `local ev = electrics.values`, then `ev.rpm` or `ev["rpm"]` in the same file |
| `module` | `M.values.rpm` inside `lua/vehicle/electrics.lua`, the module that owns the table |

| Key | Content |
| :--- | :--- |
| `names` | Sorted list of every name found |
| `set_by` | Per name, the number of Lua files that assign it |
| `read_by` | Per name, the number of Lua files that only read it |
| `jbeam` | Per name, the number of vehicle folders whose JBeam names it |
| `patterns` | Number of names found through each pattern. A name can be found through several |
| `lua_files`, `dynamic_keys` | Lua files scanned, and uses with a computed key such as `electrics.values[name]` |

`query electrics [text]` prints the names with where they were found. A computed key cannot be named, so the list is never complete. A name that is missing from it is not proof that the value does not exist. A name that is only read may be set by an input action or by a computed key.

## Scaffolding a part

`scaffold <model> <slotType> --name <mod_prefix> [--out <folder>]` writes `vehicles/<model>/<prefix>/<prefix>_<slotType>.jbeam` under the output folder (the current folder by default). The file holds one part with `information`, the `slotType`, and empty `flexbodies`, `nodes` and `beams` tables that have the correct header rows. A comment in `beams` shows how to attach to nodes of the vehicle. A part without a mesh is fine: delete the `flexbodies` table. It then prints which slot accepts the part, which stock part sits there by default, and what to do next.

- The slot type must be accepted by a slot of that vehicle in the index. This includes slots of `vehicles/common` parts that fit the vehicle. If it is not, nothing is written and close matches are listed.
- An existing file is never overwritten.
- It refuses to write inside the game folder or the user folder. Use your mod project as the output folder.
- Official vehicles offer a general slot for add-ons, described as "Additional Modification". Check its name with `query <model> slots`. On the Covet it is `covet_mod` (game 0.40.6.0).
- `--name` may only contain letters, digits and `_`.
- The result passes `lint_mod.py` against the same index. It does nothing in game until you add nodes and meshes.

## Loading a mod in the game

The index and the linter check files. To see what the game itself does with a mod, load it with `python scripts/ingame_test.py`: see [[In-Game Test Harness (ingame_test.py)]].

## After a game update

`python scripts/beamgraph.py snapshot` saves a small summary of the index in `_ref/snapshots/<game version>.json.gz`: vehicle, part, slot type, config, controller, electrics and level class names, with node and beam counts per part. `python scripts/beamgraph.py diff OLD NEW` compares two snapshots or index folders and lists what was added, removed or moved to another slot type. Snapshots stay in `_ref/`, like the rest of the index, because they hold names from game content.

`python scripts/game_update.py` runs the whole routine after a game release: it snapshots the old index, re-extracts, diffs, reruns `verify-rules` and `lint-vanilla`, loads the three walkthrough mods in the game, runs the starter tests and the live reload check in one game start, re-records the log messages of the broken test mods, and writes a report with the remaining manual steps to `_ref/updates/<version>.md`. `--no-ingame` skips the game starts. The result for 0.41 is in [[What Changed for Modders (0.41.0.0)]].

## Linting with the index

`python scripts/lint_mod.py <mod folder or zip>` uses `_ref/` automatically when it exists. Use `--ref <folder>` for another location, or `--no-ref` to ignore it.

| Mod type | Without index | With index |
| :--- | :--- | :--- |
| Own vehicle (has a `main` part) | Checked strictly against itself | Also resolves names from `vehicles/common` |
| Add-on part for an existing vehicle | Unresolved names are warnings, because the base vehicle is unknown | Nodes, groups, materials and parts are resolved against the base vehicle; a name defined nowhere is an error |

With `_ref/electrics.json` the linter also checks the electrics names a mod reads in `props` (`func`), `glowMap` (`simpleFunction`) and `hydros` (`inputSource`). A name is known when it is in the index, when a Lua file of the mod (`lua/` or `vehicles/<model>/lua/`) sets or reads it, or when the mod's JBeam declares it with `electricsName`. An unknown name is a warning with the closest known names, never an error, because a value can be created at run time. The check is off for official archives, and for a mod whose Lua writes values under a computed key.

Measured on game 0.40.6.0 after the 2026-12-14 review: all 125 official vehicle folders lint in about a minute with 10 error lines and 1,521 warning lines, all errors leftovers in official files (such as a misspelt node in the ATV roll cage), and 118 folders free of errors. On game 0.41.0.0 (127 folders) the linter prints 17 errors and 3,041 warnings counted as findings, a different count from the 0.40.6.0 lines; 119 folders are free of errors (see [[Linter Findings on Official Content (game 0.40.6.0)]]). The summaries are in `sources/install-checks/`.

## How to read the numbers

| Value | Where it comes from | Caveat |
| :--- | :--- | :--- |
| Node / beam / triangle counts | Rows of the `nodes`, `beams`, `triangles` tables of every part in the resolved slot tree | `pressureWheels` generate more nodes and beams at spawn, so the in-game count is higher |
| Slot tree | `slots` / `slots2` tables, choices from the `.pc` config, otherwise each slot's default | Parts from `vehicles/common/` are included |
| Powertrain tree | `powertrain` table rows linked by `inputName`; parameters merged from the section named after each device | Later parts override earlier ones for the same device name |
| Peak torque / power | Computed from the raw `torque` table of the engine | Before friction, forced induction and drivetrain losses, so it differs from the in-game dyno |
| Power, torque, weight per config | The game's own `info_<config>.json` | These are the figures the vehicle selector shows |
| `$variables` | `variables` tables, overridden by the `.pc` `vars` | `$=` expressions are evaluated when they are plain arithmetic, otherwise left as written |

## Common pitfalls

- The index is stale after a game update. `_ref/manifest.json` stores the game version. Re-run `extract` when it no longer matches.
- The index was built by an older version. If `query <model> meshes`, `query <model> nodes`, `query levels` or `query electrics` says the data is missing, re-run `extract`.
- `doctor` says the game folder was not found. With an index present this is a warning and the exit code is 0: queries, `scaffold` and the linter work from the index. Pass `--game` only to compare versions or to re-run `extract`.
- Vehicle not found. `query` takes the folder name under `vehicles/` (see `query list`), not the display name.
- Version shows `unknown`. Detection is best effort, so pass `--game-version` and note where you read it.
