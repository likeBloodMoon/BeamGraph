---
type: guide
system: core
file: ""
connects_from:
  - "[[index]]"
connects_to:
  - "[[Glossary]]"
  - "[[Mod Folder Anatomy & VFS]]"
---

# New to BeamNG Modding

A reading path for people; you do not need an AI agent for it. The specifics here (paths, key names, hotkeys, axes, version numbers) come from claims marked *Confirmed* in the [[Verification Ledger]]. Follow the links for detail and sources.

## What a mod is

A mod is a folder (or a ZIP of it) laid out like the game's own folders. A vehicle goes in `vehicles/<name>/`, a level in `levels/<name>/`. While you work on a mod, keep it unpacked in `<User Folder>/mods/unpacked/<mod_name>/`. Since v0.37 the user folder on Windows is `%LOCALAPPDATA%\BeamNG\BeamNG.drive\current\`. See [[Mod Folder Anatomy & VFS]].

After a major game update the game clears its caches and disables mods, so expect to re-enable yours.

## What a vehicle is made of

| Piece | File | What it does | Read |
| :--- | :--- | :--- | :--- |
| Physics skeleton | `*.jbeam` | Nodes (points with a weight in kg) joined by beams (springs). This is the part that crashes and bends. | [[JBeam Anatomy & Slots]] |
| Parts and slots | `*.jbeam` | A vehicle is a tree of parts. Each part fits a slot type and can offer more slots. | [[JBeam Anatomy & Slots]] |
| Visible body | `*.dae` + `flexbodies` | 3D meshes from Blender, attached to groups of nodes so they deform with the skeleton. | [[Flexbodies & Props Binding]] |
| Drivetrain | `powertrain` section | A chain of devices: engine, clutch, gearbox, shafts, differential, wheels. | [[Powertrain Architecture]] |
| Wheels and tires | `pressureWheels` section | The game builds the tires from a few settings per wheel. | [[Pressure Wheels & Hubs]] |
| Surfaces | `main.materials.json` + PNG textures | How each mesh material looks: colour, roughness, paint, lights. | [[main.materials.json (PBR 1.5)]] |
| Configurations | `*.pc`, `info*.json` | Which part sits in which slot, tuning values, and the text shown in the vehicle selector. | [[Vehicle Configs (.pc & info.json)]] |
| Behaviour | `lua/*.lua` | Optional scripts. Any `.lua` under `vehicles/<name>/lua/` loads for that vehicle. | [[Vehicle Lua (vlua) & Electrics]] |

## Three things that catch beginners out

1. Axes. In a vehicle, forward is `-Y`, left is `+X` and up is `+Z`. One Blender unit is one metre. See [[Blender Setup & Export Rules]].
2. JBeam is relaxed JSON. Comments with `//` are allowed and commas are optional. A row written on its own as `{"key": value}` applies to every row below it in that section until something overrides it, so a setting can reach further than you meant.
3. Texture file names matter. The game converts PNGs according to their suffix: `.color.png` for colour, `.normal.png` for normal maps (OpenGL style, Y+), `.data.png` for data maps. Sizes must be powers of two and at least 16×16. See [[Texture Suffixes & DDS Cooking]].

## Keys you will use every day

- `Ctrl+R` reloads the current vehicle after you edit its files. `Ctrl+L` reloads Lua and `F5` reloads the UI.
- `Ctrl+E` opens the vehicle selector and `Ctrl+W` the parts selector.
- `Ctrl+B` and `Ctrl+N` show the node and beam overlays. `F11` opens the World Editor.

More in [[Hotkeys & Debug Overlays]].

## An order to learn in

Three walkthroughs, each tested in the game, take you through the first steps: [[Walkthrough 1 - First Config]], [[Walkthrough 2 - First Bolt-On Part]] and [[Walkthrough 3 - First Skin]].

1. Change an existing car's configuration and save it as a new `.pc`. Nothing can break. See [[Vehicle Configs (.pc & info.json)]].
2. Read the JBeam of a simple official part alongside [[JBeam Anatomy & Slots]]. To see what a real car contains without unpacking it by hand, use the tool in [[Local Vehicle Data (beamgraph CLI)]].
3. Make a small bolt-on part for an existing slot.
4. Add a mesh from Blender. See [[Blender Setup & Export Rules]] and [[Flexbodies & Props Binding]].
5. Materials and paint. See [[main.materials.json (PBR 1.5)]].
6. Only after that, a whole vehicle or a level. See [[Level Structure & items.level.json]].

When something goes wrong, start with [[Console Error & Symptom Index]].

## How far to trust these notes

Each note ends with a list of its checked claims and their sources. Statements outside that list have not been checked yet. Step-by-step tutorials tested in the game are planned but not written; for now, use the official tutorials at documentation.beamng.com.
