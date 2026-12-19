---
title: BeamGraph v1.9.0-beta — Complete Offline Handbook
sources_checked: 2026-12-12
---

# BeamGraph v1.9.0-beta — Complete BeamNG.drive Modding Handbook

> Single-file compilation of the entire **BeamGraph** Obsidian Vault for phone reading and AI coding context.

---


# Section: 00 - Start Here

## BeamGraph: BeamNG.drive modding knowledge graph

BeamGraph (`v1.9.0-beta`) is a set of notes on BeamNG.drive modding. Its claims were checked against sources on 2026-12-12 and against a game 0.40.6.0 install; see **Verification Ledger**. BeamNG.drive 0.41 came out on 2026-12-15: its release notes list no JBeam, Lua, material, UI-app, level or World Editor changes, and a re-run of the install checks on 0.41.0.0 found one change that matters to modders (official vehicles dropped most dummy glowMap-key materials; see **Linter Findings on Official Content (game 0.40.6.0)**). Counts in the notes are from 0.40.6.0 unless they say otherwise. The notes describe how the files connect across Blender, JBeam, PBR 1.5 materials, the Lua VMs and World Editor levels.

Diagrams of how the files connect: **Pipeline Diagrams** shows all five as pictures (also on the website). In Obsidian you can open them as canvases:

- **Vehicle Pipeline.canvas**: the whole vehicle chain, from the 3D model through JBeam and the powertrain to materials and Lua.
- **Level Pipeline.canvas**: terrain, roads, `TSStatic`, `Forest` and tire groundmodels.
- **Lighting & Electrics Flow.canvas**: how a `vlua` value in `electrics.values` drives `glowMap` and `slots2` bulbs, up to the PBR 1.5 brightness in nits.
- **Occupants, Triggers & Cargo Flow.canvas**: seats in `slots2` on the body or frame, `occupantSystem`, `triggers2` and `cargoStorage`.
- **Powertrain, Audio & DSE Flow.canvas**: `energyStorage` feeding the `powertrain`, `turbocharger` and `DSE`, plus `soundConfig` and `pressureWheels`.

## Two ways in

- If you want to learn modding yourself, start with **New to BeamNG Modding** and keep the **Glossary** open.
- If you work with an AI coding agent, follow **Using BeamGraph with AI Agents**.

## 00 - Start here

- **New to BeamNG Modding**: a reading path for people. What a mod is made of and what to learn first.
- **Glossary**: short definitions of the terms used across the notes.
- **Walkthrough 1 - First Config**, **Walkthrough 2 - First Bolt-On Part** and **Walkthrough 3 - First Skin**: three small mods for the Covet, each tested in game 0.41.0.0.
- **BeamNG's Own Rules for Modders**: a summary of the `NOTE_FOR_MODDERS.md` file that ships in the game folder.
- **Using BeamGraph with AI Agents**: setup for Claude Code, Cursor and others (rulebook, local index, MCP server).
- **Mod Folder Anatomy & VFS**: the Virtual File System (VFS) layout, the v0.37+ user folder (`current`) and ZIP packaging rules.
- **Hotkeys & Debug Overlays**: reload keys (`Ctrl+R`, `Ctrl+L`, `F5`), cameras (`C` next camera, `Shift+C` free camera; `Ctrl+C` has no in-game camera function) and the JBeam and editor debug views.

## 01 - 3D and Collada pipeline

- **Blender Tooling Matrix**: how `blender5-collada`, `Blender_BeamNG_CDAE` and the official `Blender-JBeam-Editor` compare.
- **Blender Setup & Export Rules**: scale (`1m`), BeamNG axes (`-Y` forward, `+X` left, `+Z` up), `ZXY Euler`, `UV0`/`UV1` and splitting light faces.
- **blender5-collada Workflow**: the Collada (`.dae`) pipeline for Blender 5.0+, split normals, LODs (`_a400`/`_a200`), `Colmesh-1` and `ambient` animations.

## 02 - JBeam and physics

- **Aerodynamics, Buoyancy & Thrusters**: special beam types (`SUPPORT`, `BOUNDED`, `LBEAM`), aero and flotation triangles, `spike_strip` and `thrusters`.
- **JBeam Anatomy & Slots**: scope modifiers, `$=` expressions, `slots` vs. `slots2`, numbered `nodeRotate1..9` transforms, and nodes, beams and triangles.
- **Flexbodies & Props Binding**: binding meshes to node groups, `baseTranslationGlobal`, and the visibility rules for `props` vs. `flexbodies`.
- **RefNodes & Cameras**: the `refNodes` coordinate frame, `cameraExternal`, `camerasInternal` and the door flags for RHD walking mode.
- **Powertrain Architecture**: the torque tree (`combustionEngine` / `electricMotor`, then clutch, gearbox, diff, shafts and wheels).
- **Forced Induction, Rotators & DSE**: `turbocharger`/`supercharger`, automatic shift logic, `driveModes`, DSE and `rotators`.
- **Pressure Wheels & Hubs**: the physical tire model, even `numRays`, PSI ranges, Stribeck friction curves and rim deflation.
- **Hydros, Torsionbars & Deformation**: `hydros`, `torsionHydros`, anisotropic `torsionbars`, which sections support `breakGroup`, and the CPU cost of `deformGroup`.
- **Energy Storage & Fire Simulation**: `fuelTank`, `n2oTank`, `electricBattery`, `pressureTank`, `flashPoint` and `containerBeam` ruptures.
- **Engine & Exhaust Audio (soundConfig)**: the two layers `soundConfig` and `soundConfigExhaust`, exhaust node muffling and afterfire, and Engine Audio Debug.
- **Tuning Variables & Part Information**: the `variables` section behind the tuning sliders, and the `information` block of a part.
- **JBeam Components (Cross-Part Data)**: the `components` key-value store that keeps parts the player picks separately compatible with each other.
- **Vehicle Mirrors (mirrors section)**: extra cameras drawn onto mirror faces, the required columns and the Detailed Mirrors option.
- **Soundscape & Audiovisual Controllers**: event sounds from the `soundscape` section and the small controllers for lightbars, beacons, beeps and shift lights.

## 03 - Materials and textures

- **main.materials.json (PBR 1.5)**: the 2-layer paint setup with an unmasked base, the `metallicFactor`/`clearCoatFactor` rules, `emissiveIntensityNits` and `@DynamicTexture`.
- **Texture Suffixes & DDS Cooking**: what the Texture Cooker does with each suffix (`*.color.png`, OpenGL `Y+` `*.normal.png`, grayscale `*.data.png` to BC4, and `*.dataR.png`).
- **GlowMaps & Vehicle Lighting**: `glowMap` thresholds (`0.0001` / `0.5`), `materialEmissiveScaling` and `slots2` bulbs.
- **Skins, Dynamic Decals & License Plates**: liveries on `UV1`, `@DynamicTexture*` tokens, and Skia plates in `version: 3` `*.sktemplate.json` files.
- **Skins & License Plates in JBeam (globalSkin, skinType, licenseplateFormat)**: the JBeam keys that make a skin selectable and choose the plate format.

## 04 - Configs, Lua and gameplay

- **Vehicle Configs (.pc & info.json)**: Format 2 `.pc` files, tuning `$vars`, the 3-slot `paints` and Vehicle Selector thumbnails.
- **Virtual Machines (VLUA, GELUA & UI)**: update rates (`2000 Hz` vs. GFX vs. UI), hot reloading, queues between VMs and mailboxes.
- **UI Stack & CEF Architecture**: Vue SFCs vs. AngularJS, `guihooks`/`bngApi`, CEF sandbox limits and Dear ImGui.
- **Vehicle Lua (vlua) & Electrics**: `onInit`/`onReset`/`updateGFX` for vehicle-folder Lua, controller hooks (`init`/`reset`/`update`/`updateFixedStep`), the `electrics.values` bus and custom controllers.
- **Flowgraph & Missions**: node-based mission templates and reset loops.
- **Triggers2 & Interaction Maps**: clickable `triggers2`, v0.40 mesh triggers, `baseTranslationGlobal` and `*.interaction.json`.
- **Missions & Legacy Scenarios**: where missions live (`gameplay/missions/<level>/<type>/<id>/`), the keys official `info.json` files use, and legacy scenarios.
- **Flowgraph Files & Editor (.flow.json)**: the Flowgraph editor and how projects are saved and shipped.
- **Bus Routes (buslines.json)**: bus line files and bus stop triggers.

## 05 - Levels and World Editor

- **Level Structure & items.level.json**: line-delimited JSON, nested `SimGroup` subfolders and `SpawnSphere` binding.
- **Terrain Materials & Groundmodels**: `.ter` / `.terrain.json`, the PBR `TerrainMaterial` with 5 groups at 3 scales, and `groundmodelName` physics.
- **DecalRoad vs MeshRoad**: 2D roads projected for AI vs. `MeshRoad` 3D geometry with 8 values per Catmull-Rom node.
- **Navigation Map (map.json)**: manual AI path `segments`, `BeamNGWaypoint`, `oneWay`/`flipDirection` and `autoJunction: false`.
- **TSStatic & Forest System**: batching with `TSStatic` + `Colmesh-1` vs. `Forest` (`managedItemData.json` + line-delimited `*.forest4.json`).
- **GroundCover & Foliage Scatter**: procedural grass and clutter grids around the camera, `billboardUVs` and GPU performance flags.
- **Sites, Signals & Level Decals**: `*.sites.json`, `signals.json`, and `managedDecalData.json` + `*.decals.json`.
- **Sky, Atmosphere & Lighting (v0.39+)**: the current `TimeOfDay`, `ScatterSky`, and calibrating `celestialProfile` / `celestial.json`.
- **Level Audio (SFX & Audio Ribbons)**: `SFXSpace`/`SFXEmitter` and the Audio Ribbon Editor (FMOD splines, single ambient and 4-channel quad).
- **Level Folder Anatomy & info.json**: what goes where in `levels/<name>/`, every `info.json` key, assets and link files.
- **Terrain & Heightmap Import**: heightmap rules, the `.ter` format, square size and height, and real-world elevation data.
- **Roads, AI Navgraph & Traffic Data**: road tools, how AI traffic finds roads, vehicle groups and the Traffic Manager.
- **World Editor Basics, Scene Objects & Lighting**: opening and saving in the World Editor, TSStatic, prefabs, forest, sky and lights.
- **Datablocks, Particles & Precipitation**: datablock files, particle emitters and rain or snow objects.
- **Sound Datablocks (SFXTrack, SFXDescription, SFXAmbience)**: the sound datablock classes official levels and vehicles use.
- **Water Objects (WaterPlane, WaterBlock & River)**: the three water classes in `items.level.json` and the fields they share from `WaterObject`.
- **Level Lights, Flares & Night Lighting**: point and spot lights, light flares and what makes a level work at night.

## 06 - Repair, migration and troubleshooting

- **Console Error & Symptom Index**: a lookup table from symptom to cause to fix.
- **Why Is It Broken (Log Messages)**: the real log lines game 0.41.0.0 writes for 22 common mistakes, each with its fix.
- **Mod Migration Guide (v0.37 to v0.40)**: breaking changes to the user folder, DAE paths, PBR lighting in nits, CEF screens and occupants.
- **What Changed for Modders (0.41.0.0)**: what 0.41 changed for mods (almost nothing), what was checked, and how to check the next version.
- **Performance & Optimization Checklist**: texture VRAM (BC4), `pressureWheels` flags, `Colmesh-1` and `deformGroup` budgets.

## 07 - Golden starters and templates

- **Golden Starters Index**: JBeam, PBR 1.5 material, `vlua`, `.pc` and level snippets to copy.
- **Note Template**: the template for new BeamGraph notes.

## 08 - QA and dogfood test report

- **Dogfood Mod Audit & Rating**: an automated audit and a frank rating of `examples/beamgraph_kart.zip`.
- **Case Study - Pillar Pod Digital Gauges**: the first linter run on a published add-on mod, with a fault-injection test.
- **Agent Evaluation (2026-12-14)**: ten tasks done by agents with and without BeamGraph, and what the result showed.
- **Agent Evaluation (2026-12-19)**: five tasks that need the installed game, each result loaded and checked in game.

## 09 - Sources and verification

- **Verification Ledger**: every checked claim with its status (confirmed, partly right, contradicted, no source) and a link to the source.
- **Rule Index**: every rule of the agent pack with its ID, its evidence and the claims behind it.
- **Linter Findings on Official Content (game 0.40.6.0)**: what the linter reports on the official vehicles, kind by kind, and what was decided for each.
- **Install Cross-Check List**: claims to settle by reading a real BeamNG.drive install.
- **Local Vehicle Data (beamgraph CLI)**: a read-only extractor and query tool for your own install. It lists parts, slots, node and beam counts and powertrain values, with the file each came from.
- **In-Game Test Harness (ingame_test.py)**: starts the game with a mod, spawns a config and reports the parts, mass and log lines it got.
- **What Official Content Uses (game 0.40.6.0)**: section, key, class and file names with counts, measured from the official vehicles and levels.
- **How the Game Loads JBeam**: what the game's own Lua does with JBeam: load order, slots, `$.` names, `optional`, wheel defaults and the controller fallback.

## 10 - Script mods and protocols

- **Lua Extensions & Script Mods**: GE and vehicle extensions, the module pattern, loading and hooks.
- **Cross-VM Messaging (GELUA, VLUA & UI)**: how game, vehicle and UI code call each other.
- **Custom Input Actions & Key Bindings**: new actions, action maps and default bindings in a mod.
- **UDP Protocols (OutGauge, MotionSim & Custom)**: telemetry output for dashboards and motion rigs.
- **Lua Debugging, Logs & Reloading**: logging, the console, the Lua debugger and reload keys.
- **World Editor Tool Extensions (editor API)**: adding your own tool window to the World Editor from Lua.

## 11 - UI and HUD apps

- **HUD Apps (UI Apps) - Structure & app.json**: HUD app folders and `app.json` (Vue and legacy AngularJS).
- **HUD App Data Flow (Streams, bngApi & guihooks)**: how apps get live data and talk to Lua.
- **Worked Example - Digital Gauge HUD App**: a complete small gauge app, explained.
- **Vue UI Mods (game README, 0.40.6)**: menu mods with Vue: slots, pause menu buttons and new screens.
- **Vehicle Dashboard Screens (HTML Textures)**: in-car screens driven by vehicle controllers.
- **Translations & Locales for Mods**: shipping translations since 0.39 (`*.translation.json`).

## 12 - Publishing and support

- **Packing & Shipping a Mod**: zip layout, the 11 allowed top folders and Automation exports.
- **Avoiding Overwrites & Mod Conflicts**: unique names, and why replacing game files breaks other mods.
- **Mod Repository Submission & Rules**: uploading to the official repository, naming, updates and review.
- **User Folder, Mods Manager & Troubleshooting**: the user folder, Safe Mode, cache, logs and bug reports.
- **Mod Licensing, EULA & Asset Rights**: what the EULA and guidelines say about mods and assets.

---

## BeamNG's Own Rules for Modders

BeamNG.drive ships a file called `NOTE_FOR_MODDERS.md` in the root of the game folder (seen in 0.40.6.0). It is the developers' own short list of rules, and it asks that coding tools follow it too. This page summarises it in our words; open the file in your install for the original. The official web policy is the Modding Guidelines at beamng.com, summarised in **Mod Repository Submission & Rules**. The EULA side is in **Mod Licensing, EULA & Asset Rights**.

See also: **Mod Repository Submission & Rules** · **Mod Licensing, EULA & Asset Rights** · **Packing & Shipping a Mod** · **Avoiding Overwrites & Mod Conflicts**

## The rules in short

| Topic | What BeamNG asks |
| :--- | :--- |
| Game folder | Read only. Never change, add or delete files there; updates overwrite it. |
| Where to work | `mods/unpacked/<modname>/` in the user folder. Pack to a `.zip` to release. The zip must work when dropped into `mods/`, with no extra steps. |
| Layout | The mod folder mirrors the game folder: `vehicles/<model>/`, `levels/<level>/`, `lua/ge/extensions/<mod>/`, `lua/vehicle/extensions/`, `scripts/<mod>/modScript.lua`, `ui/modules/apps/<AppName>/`. The full list of valid zip-root folders is in **Packing & Shipping a Mod**. |
| Names | Everything unique: zips, folders, files, JBeam parts, meshes, materials, extensions. The file suggests a `name_username` pattern. |
| No overrides | Do not overwrite default files, parts, meshes or materials. Add a new part, slot or skin instead of copying a whole car or map. |
| Zip names | Only letters, digits, `-` and `_`. No version in the name; keep the same name across updates. |
| Work from the game | Before writing a file, find a game file of the same type and follow its structure. Only use Lua functions that exist in the game's `lua/` folder. Reuse the game's helper libraries. |
| Lua version | LuaJIT (Lua 5.1). Log with `log('I', 'mymod', 'message')`. |
| JBeam | Check node and beam names against the base vehicle and keep them unique. |
| Testing | Fix every console error and warning your mod causes; the full log is `beamng.log` in the user folder. Test with only your mod enabled. Run it in game before you call it done. |
| Content rights | Only content you made or may use. Generated content based on copyrighted brands, models or textures does not pass approval without the owner's permission. |
| Size | Remove unused files, notes, logs and readmes. |
| Textures | Name PNGs `*.color.png`, `*.normal.png` or `*.data.png`. The game converts them to DDS in the user folder's `temp/`. Ship those DDS files where the PNGs were and keep referencing `.png` in `materials.json`. |
| Skins | Textures and `materials.json` go in a uniquely named subfolder. |
| Repository | Add a description and at least two screenshots. On an update, bump the version and summarise the changes. |

## How it compares with the official Modding Guidelines

The file and the web [Modding Guidelines](https://www.beamng.com/game/support/policies/modding-guidelines/) agree on these points: the zip works when dropped into `mods/`; zip names use only letters, digits, `-` and `_`, with no version number; names are unique; default parts, meshes and materials are not overwritten; a whole car or map is not copied for one detail; console errors are fixed; there are no readmes or unused files; skins sit in a unique subfolder; an update keeps the zip name and raises the version. Details: **Mod Repository Submission & Rules**.

They differ in two small ways:
- The guidelines ask for "at least two images" in the listing, not specifically screenshots.
- The file mentions generated content based on copyrighted brands, models or textures. The web guidelines have no rule on generated or AI content; they only ban copyrighted content and other users' content without permission. See **Mod Licensing, EULA & Asset Rights**.

## How BeamGraph follows it

- Read-only game folder: `scripts/beamgraph.py` only reads the install and refuses to write its index there.
- Work from real game files: the local index and **What Official Content Uses (game 0.40.6.0)** exist for this.
- Check names against the base vehicle: `scripts/lint_mod.py` does this for add-on parts when the index exists.
- Test in game before calling it done: the linter is static and cannot replace this step.

## Common pitfalls

- A part name that already exists in the base game: the two silently replace each other. Prefix your part, mesh and material names.
- A version number in the zip name: players end up with two copies of the mod.

---

## Glossary

Short, basic definitions of the terms the notes use. Key names, paths and numbers come from claims marked *Confirmed*. Each linked note has the detail, with its sources at the end.

## Vehicles

| Term | Meaning | Note |
| :--- | :--- | :--- |
| **JBeam** | The file format (`.jbeam`) that describes a vehicle's physics and parts. It is relaxed JSON: `//` comments are allowed and commas are optional. | **JBeam Anatomy & Slots** |
| **Node** | A point of the physics skeleton with a weight (`nodeWeight`, in kg). | **JBeam Anatomy & Slots** |
| **Beam** | A spring-damper between two nodes. `beamType` picks the variant (for example `SUPPORT`, `BOUNDED`, `LBEAM`, `PRESSURED`). | **Aerodynamics, Buoyancy & Thrusters** |
| **Part** | One named block in a JBeam file. It declares the slot type it fits (`slotType`). | **JBeam Anatomy & Slots** |
| **Slot** | A place where a part can be fitted, declared in a `slots` or `slots2` table. `slots2` rows are `name, allowTypes, denyTypes, default, description`. | **JBeam Anatomy & Slots** |
| **Scope modifier** | A `{"key": value}` row inside a table. It applies to all rows below it in that section until something overrides it. | **JBeam Anatomy & Slots** |
| **`$variable` / `$=`** | A tunable value, and an expression computed from values (`$=...`, Lua maths without the `math.` prefix). | **JBeam Anatomy & Slots** |
| **refNodes** | Four chassis nodes (`ref`, `back`, `left`, `up`) that set the vehicle's own coordinate frame. | **RefNodes & Cameras** |
| **Flexbody** | A mesh bound to node groups so it deforms with the skeleton. The mesh name must match the object name in the `.dae`. | **Flexbodies & Props Binding** |
| **Prop** | A mesh that moves or rotates with an input (steering wheel, needles). It disappears when its `breakGroup` or `deformGroup` triggers. | **Flexbodies & Props Binding** |
| **breakGroup / deformGroup** | Names that link beams, so breaking or deforming one affects the others or triggers an effect. | **Hydros, Torsionbars & Deformation** |
| **Hydro / torsionbar** | A hydro is a beam whose length follows an input (steering). A torsionbar is a rotational spring across four nodes. | **Hydros, Torsionbars & Deformation** |
| **Slidenode / rail** | A node held to a path of nodes that it slides along. | **Slidenodes, Rails & Controllers** |
| **pressureWheels** | The section that generates wheels and tires. `numRays` (the number of tire segments) should be even on the assembled wheel. The docs ask for it; in the game's wheel builder an odd count only stops hubcaps from being generated. | **Pressure Wheels & Hubs** |
| **Powertrain** | The table of drivetrain devices (`type, name, inputName, inputIndex`). Each device is fed by the one named in `inputName`. | **Powertrain Architecture** |
| **connectedWheel** | The powertrain option that joins a shaft to a wheel by the wheel's name. | **Powertrain Architecture** |
| **energyStorage** | Fuel tanks, batteries, N2O and pressure tanks that devices draw from. | **Energy Storage & Fire Simulation** |
| **Controller** | A Lua module listed in the `controller` table. Every vehicle or prop declares `vehicleController` or `dummy`. | **Slidenodes, Rails & Controllers** |
| **Electrics** | The shared set of named values (lights, signals, gauges). Scripts write them; props, glow maps and sounds read them. | **Vehicle Lua (vlua) & Electrics** |
| **glowMap** | The JBeam section that switches a light's material between off, on and intense according to an electrics value. | **GlowMaps & Vehicle Lighting** |
| **triggers2** | Clickable boxes on the vehicle (doors, switches). `triggerEventLinks2` links them to actions. | **Triggers2 & Interaction Maps** |
| **Coupler** | A node that can latch to a tagged node on another vehicle, such as a trailer hitch. | **Couplers & Cargo Storage** |
| **Occupant system** | Seated occupants, added in v0.40. A seat offers a `seat_occupant` slot and the vehicle enables `occupantSystem`. | **Occupant Slots & Split-Screen** |
| **`.pc` file** | A saved configuration: the part chosen for each slot, plus variable values. | **Vehicle Configs (.pc & info.json)** |

## Materials and textures

| Term | Meaning | Note |
| :--- | :--- | :--- |
| **`main.materials.json`** | The file that defines materials. `mapTo` must equal the material slot name on the mesh. | **main.materials.json (PBR 1.5)** |
| **Stage / layer** | One layer of a material, with its own maps (`baseColorMap`, `normalMap`, `roughnessMap`, ...). | **main.materials.json (PBR 1.5)** |
| **colorPaletteMap** | The map that tells the game which areas take which of the vehicle's paint colours. | **main.materials.json (PBR 1.5)** |
| **Texture Cooker** | The game's converter from suffixed PNGs to compressed DDS. Materials keep pointing at the `.png`. | **Texture Suffixes & DDS Cooking** |
| **emissiveIntensityNits** | The brightness of a light-emitting material, used since v0.39. | **main.materials.json (PBR 1.5)** |
| **Skin** | An alternative paint design, usually drawn on the second UV set (`colorPaletteMapUseUV: 1`). | **Skins, Dynamic Decals & License Plates** |

## Scripts and UI

| Term | Meaning | Note |
| :--- | :--- | :--- |
| **VLUA** | Vehicle Lua: one Lua state per vehicle, under `/lua/vehicle/`. | **Virtual Machines (VLUA, GELUA & UI)** |
| **GELUA** | Game engine Lua on the main thread, under `/lua/ge/`. | **Virtual Machines (VLUA, GELUA & UI)** |
| **updateGFX** | The vehicle Lua function called once per graphics frame. Most logic goes here. | **Vehicle Lua (vlua) & Electrics** |
| **UI app** | An on-screen widget described by an `app.json`. | **UI Stack & CEF Architecture** |
| **Flowgraph** | The node-based scripting tool for missions. Its files end in `.flow.json`. | **Flowgraph & Missions** |

## Levels

| Term | Meaning | Note |
| :--- | :--- | :--- |
| **`items.level.json`** | The scene file: one JSON object per line, never wrapped in an array. | **Level Structure & items.level.json** |
| **SimGroup** | A scene folder. Each one has its own `items.level.json` in a subfolder of the same name. | **Level Structure & items.level.json** |
| **TSStatic** | A static mesh object placed in a level. Its collision mesh inside the `.dae` is named `Colmesh-1`. | **TSStatic & Forest System** |
| **Forest** | The system for many repeated objects such as trees. Instances are stored in `*.forest4.json`. | **TSStatic & Forest System** |
| **DecalRoad / MeshRoad** | A DecalRoad is painted onto the terrain (4 values per node). A MeshRoad has its own 3D geometry (8 values per node). | **DecalRoad vs MeshRoad** |
| **Groundmodel** | The physical properties of a surface (grip, softness). Level overrides go in `levels/<name>/groundModels/`. | **Terrain Materials & Groundmodels** |
| **map.json** | An optional file that adds manual AI routes to a level's navigation graph. | **Navigation Map (map.json)** |
| **GroundCover** | Grass and clutter scattered automatically around the camera. | **GroundCover & Foliage Scatter** |
| **ScatterSky / TimeOfDay** | The sky renderer and the clock that drives it. The current model dates from v0.39. | **Sky, Atmosphere & Lighting (v0.39+)** |

---

## Hotkeys & Debug Overlays

<!-- beamgraph:status:start -->
> [!success] Checked: 10 statements, last on 2026-12-12
> 7 confirmed, 3 corrected after the check. 3 of them measured in a game install. Details in **the list at the end**.
<!-- beamgraph:status:end -->

See also: **Lua Debugging, Logs & Reloading** (action names, log levels, launch arguments, VS Code debugger), **Custom Input Actions & Key Bindings** (adding your own keys).

To test changes quickly in BeamNG, reload the virtual machine you changed instead of restarting the game, and use the live physics and audio debug views.

## Reload keys for VMs and assets

| Hotkey | Target | Effect |
| :--- | :--- | :--- |
| `Ctrl + R` | Active vehicle (`VLUA` + JBeam) | Reloads JBeam, flexbodies, props and vehicle Lua for the focused vehicle. |
| `Ctrl + Shift + R` | All spawned vehicles | Reloads the `VLUA` VM of every active vehicle. |
| `Ctrl + L` | Game Engine Lua (`GELUA`) | Reloads global Lua extensions, scenarios and World Editor scripts. |
| `F5` | Main UI (`UI VM`) | Reloads HTML/JS HUD apps (called UI apps before v0.39) and menus. |
| `~` (tilde) | System console | Opens the live error log and the interactive Lua console (switchable between `GELUA` and the active `VLUA`). On non-US keyboard layouts, look for "Toggle System Console" under Options → Controls → Bindings → General Debug. |
| `Ctrl + U` | UI (CEF) console | Toggles the UI console (`cefdev_console_toggle`, [default bindings](https://documentation.beamng.com/modding/input/default-keyboard-bindings/)). The 0.39 notes call it the CEF DevTools. |

## Cameras and navigation

- `C` switches to the next camera (`switch_camera_next`).
- `Shift + C` toggles the free camera.
- `Ctrl + C` has no in-game camera binding. In game 0.40.6.0 the default `settings/inputmaps/keyboard.json` does not bind it, the camera action list has no camera ring action, and `Ctrl + C` is only bound in the World Editor map (copy). Older community reports of "camera rings" switched with `Ctrl + C` do not match the install.
- `Ctrl + E` opens the Vehicle Selector and `Ctrl + W` the Parts Configurator.
- `F11` toggles the World Editor.

## Debug tools for modders

| Tool / mode | Where to open it | What it is for |
| :--- | :--- | :--- |
| JBeam node/beam/stress overlay | `Ctrl + B` / `Ctrl + N`, or Vehicle Configurator → Debug | Finds exploding beams, over-stiff `beamSpring`, missing `refNodes` and gaps in node groups. Test in zero gravity to isolate internal stress. |
| Collision triangle view | `Ctrl + T` (Debug UI; the Debug Actions tab appears after you enable debug in Vehicle Config) | Checks that triangle normals face outward (counter-clockwise) and shows self-collision clipping. |
| Engine Audio Debug | World Editor (`F11`) → Audio → Engine Audio Debug | Tunes `soundConfig` and `soundConfigExhaust` gains, muffling and EQ live, then copies the JBeam back (**Engine & Exhaust Audio (soundConfig)**). |
| GroundModel Debug | World Editor (`F11`) → Window → Debug → GroundModel Debug | Shows the live surface friction, fluid depth and groundmodel under the tires (**Terrain Materials & Groundmodels**). |
| Navigation graph debug | World Editor (`F11`): a navgraph road-drivability checkbox in the *View* menu, and in the *Visualization* window the modes Navgraph: Road Type, Road Drivability, Speed Limit and Hidden in Navi (read from `lua/ge/extensions/editor/mainMenu.lua` and `visualization.lua`, game 0.41.0.0; labels may be translated) | Draws road widths, lane directions, junctions and drivability colours from `DecalRoad` + **Navigation Map (map.json)**. |
| Thumbnail generator | Load the Showroom map, select the vehicle and press its green play button | Renders consistent selector images for **Vehicle Configs (.pc & info.json)**. |

<!-- beamgraph:sources:start -->

---

## Sources & verification status

Checked claim by claim on 2026-12-12: 1 contradicted, 2 partly right, 7 confirmed. Anything not listed here has not been checked yet. Full table: **Verification Ledger**.

**Contradicted**

- Thumbnail Generator is a UI App ([official docs](https://documentation.beamng.com/modding/vehicle/tutorials/configs/)). **Correction:** Say: load the Showroom map and use its thumbnail generator.

**Partly right**

- C cycles cameras; Ctrl+C switches camera rings (v0.39+) (game install: settings/inputmaps/keyboard.json (c, shift c bindings; no ctrl c), keyboard_editor.json (ctrl c = editorCopy), lua/ge/extensions/core/input/actions/camera.json action names). Measured: C = switch_camera_next and Shift+C = toggleCamera exist; no Ctrl+C game binding and no camera ring action.. **Correction:** C cycles cameras. Ctrl+C has no in-game camera function in 0.40.6.0 (only editor copy); camera rings do not exist.
- Collision triangles via Vehicle Configurator -> Debug ([official docs](https://documentation.beamng.com/modding/vehicle/intro_jbeam/debugtools)). **Correction:** Use Ctrl+T.

**Confirmed**

- Ctrl+R reload vehicle; Ctrl+Shift+R reload all vehicles; Ctrl+L reload Lua; F5 reload UI; ~ console ([official docs](https://documentation.beamng.com/modding/input/default-keyboard-bindings/))
- Ctrl+E vehicle selector, Ctrl+W parts selector ([official docs](https://documentation.beamng.com/modding/input/default-keyboard-bindings/))
- F11 toggles World Editor ([official docs](https://documentation.beamng.com/world_editor/overview))
- Ctrl+B / Ctrl+N node/beam overlays ([official docs](https://documentation.beamng.com/modding/vehicle/intro_jbeam/debugtools))
- Engine Audio Debug in World Editor -> Audio, copies JBeam back ([official docs](https://documentation.beamng.com/modding/vehicle/sections/sounds/engine_audio/))
- GroundModel Debug at World Editor -> Window -> Debug -> GroundModel Debug (game install: lua/ge/extensions/editor/groundModelDebugHelper.lua (addWindowMenuItem 'GroundModel Debug', groupMenuName Debug); editor/mainMenu.lua Window menu). Measured: Editor registers 'GroundModel Debug' in the Window menu under the Debug group.
- Console switchable between GELUA and active VLUA (game install: lua/ge/extensions/ui/console.lua (context combo and exec branches)). Measured: Console context combo offers GE Lua, GE TorqueScript, CEF/UI JS, the current vehicle and every active vehicle (queueLuaCommand).

<!-- beamgraph:sources:end -->

---

## Mod Folder Anatomy & VFS

<!-- beamgraph:status:start -->
> [!success] Checked: 8 statements, last on 2026-12-19
> 5 confirmed, 3 corrected after the check. 2 of them measured in a game install. Details in **the list at the end**.
<!-- beamgraph:status:end -->

See also: **Packing & Shipping a Mod** · **Avoiding Overwrites & Mod Conflicts** · **User Folder, Mods Manager & Troubleshooting**

At runtime BeamNG.drive overlays the base archives, unpacked mod folders and packed `.zip` mods into one Virtual File System (VFS). Every path in JBeam, `main.materials.json`, `items.level.json` and Lua resolves from that virtual root.

## User folder locations (v0.37+)

Since v0.37 BeamNG no longer creates numbered version folders (`0.36/`). It uses a single `current/` folder nested under `BeamNG/BeamNG.drive/`, and a custom location is set in an `.ini` file instead of the Windows Registry:

| OS | Default user folder | File for a custom path |
| :--- | :--- | :--- |
| Windows | `%LOCALAPPDATA%\BeamNG\BeamNG.drive\current\` | `%LOCALAPPDATA%\BeamNG\BeamNG.drive.ini` (`userFolder = ...`) |
| Linux | `~/.local/share/BeamNG/BeamNG.drive/current/` | `~/.local/share/BeamNG/BeamNG.drive.ini` |

> After a major update (0.39 → 0.40), BeamNG clears temporary caches and cleans up `current/`. Unknown files are backed up to a dated folder next to it, and mods are disabled on purpose. Known issue in 0.39/0.40: the step that disables mods may not work in every case. Details: **User Folder, Mods Manager & Troubleshooting**.

## Vehicle mod layout

Inside a release `.zip`, the top level must be the game's root folders (here `vehicles/`). The official packing guide lists `vehicles`, `levels`, `art`, `assets`, `lua`, `scripts`, `ui`, `gameplay`, `settings`, `trackEditor` and `vehicleGroups` (**Packing & Shipping a Mod**). Never wrap them in an extra `my_mod_v1/` folder:

```text
my_vehicle_mod.zip
└── vehicles/
    └── my_car/
        ├── info.json                     # Vehicle selector card
        ├── info_sport.json               # Trim card -> **Vehicle Configs (.pc & info.json)**
        ├── sport.pc                      # Part tree, $vars, paints
        ├── sport.jpg                     # Thumbnail (.jpg recommended; aspect ratio not documented)
        ├── my_car.dae                    # Meshes -> **blender5-collada Workflow**
        ├── my_car.jbeam                  # Root JBeam ("slotType": "main")
        ├── my_car_engine.jbeam           # Powertrain -> **Powertrain Architecture**
        ├── main.materials.json           # PBR 1.5 -> **main.materials.json (PBR 1.5)**
        ├── my_car_main_b.color.png       # Textures -> **Texture Suffixes & DDS Cooking**
        ├── my_car_main_nm.normal.png
        ├── my_car_main_r.data.png
        └── lua/
            └── custom_electrics.lua      # VLUA -> **Vehicle Lua (vlua) & Electrics**
```

## Level mod layout

A level mod sits directly under `levels/<levelname>/` at the ZIP root (**Level Structure & items.level.json**):

```text
my_level_mod.zip                      # typical layout, not exhaustive
└── levels/
    └── my_map/
        ├── info.json                     # Level title, previews, spawnPoints
        ├── my_map_preview.jpg            # Preview image (the docs call preview.png required)
        ├── map.json                      # Optional manual AI graph -> **Navigation Map (map.json)**
        ├── my_map.ter                    # Terrain heightmap + layer mask
        ├── main/
        │   └── items.level.json          # Line-delimited scene objects
        ├── forest/
        │   └── *.forest4.json            # Placed forest instances
        └── art/
            ├── forest/managedItemData.json
            ├── terrains/main.materials.json
            ├── roads/main.materials.json
            └── shapes/
```

## Unpacked for development vs. packed for release

| Mode | Path | Use |
| :--- | :--- | :--- |
| Unpacked (dev) | `<UserFolder>/mods/unpacked/<mod_name>/vehicles/my_car/` | Quick iteration with `Ctrl + R` (vehicle reload) and `Ctrl + L` (GELUA reload). |
| Packed (release) | `<UserFolder>/mods/<mod_name>.zip` | Distribution. Ship the cooked `.dds` textures and leave out the source PNGs (the JSON keeps its `.png` references), so players do not have to cook textures locally. |

> Use full VFS paths, as all official doc examples do (for example `/vehicles/my_car/my_car_main_b.color.png` or `/levels/my_map/art/shapes/...`), instead of bare file names without folders. Official 0.41 materials use a full path 31,337 times and a bare name 96 times. A bare name still loads in game 0.41 when the file sits next to the materials file, but it logs a D3D12 streaming warning ("dds load keeps failing for texture , pinning it at mip 3"); the full path logs nothing.

<!-- beamgraph:sources:start -->

---

## Sources & verification status

Checked claim by claim on 2026-12-12: 3 partly right, 5 confirmed. Anything not listed here has not been checked yet. Full table: **Verification Ledger**.

**Partly right**

- ZIP root must be vehicles/ or levels/ directly, never a wrapper folder ([official docs](https://documentation.beamng.com/modding/mod-support/mod_packing/)). **Correction:** Top level must be the game's root folders; the official packing guide lists vehicles, levels, art, assets, lua, scripts, ui, gameplay, settings, trackEditor, vehicleGroups. Lint should not error on ui/ or lua/ only mods. Source: https://documentation.beamng.com/modding/mod-support/mod_packing/
- v0.38+ explicit full VFS paths required instead of bare filenames (game install: In-game test, level material with a bare vs a full texture path, game 0.41.0.0, 2026-12-19; official content count). Measured: Two copies of a test level whose ground material uses a red texture next to main.materials.json: as 'bgtest_red.color.png' and as '/levels/bgtest_full/bgtest_red.color.png'. Both imported the texture and drew the ground red. The bare name logged 'D3D12 streaming ... dds load keeps failing for texture , pinning it at mip 3' in both of two runs; the full path logged nothing. Official 0.41 materials use a full path 31,337 times and a bare name 96 times, only in old level art.. **Correction:** Bare file names still load in 0.41 when the file sits next to the materials file, but they log a D3D12 streaming warning. Use full VFS paths, as almost all official content does. No version rule from 0.38 was found.
- Config info file info_<config>.json and 16:9 thumbnail <config>.png ([official docs](https://documentation.beamng.com/modding/vehicle/tutorials/configs/)). **Correction:** Thumbnails can be .jpg (recommended smaller); aspect ratio not documented.

**Confirmed**

- v0.37+ user folder %LOCALAPPDATA%\BeamNG\BeamNG.drive\current\ (Linux ~/.local/share/BeamNG/BeamNG.drive/current/) ([official docs](https://beamng.com/game/news/announce/user-folder-migration-changes))
- Custom path via BeamNG.drive.ini (userFolder = ...); registry no longer used ([official docs](https://beamng.com/game/support/portal/user-files/userfolder/))
- After major updates caches cleared and mods disabled ([patch notes](https://beamng.com/game/news/patch/beamng-drive-v0-38) § Game Engine)
- Unpacked dev mods at <UserFolder>/mods/unpacked/<mod_name>/ ([official docs](https://documentation.beamng.com/modding/mod-support/mod_packing/))
- A material texture given as a bare file name next to the materials file loads in game 0.41 but logs a D3D12 streaming warning; the full VFS path logs nothing (game install: In-game test, level ground material, game 0.41.0.0, 2026-12-19). Measured: Same test level twice, ground texture 'bgtest_red.color.png' vs '/levels/bgtest_full/bgtest_red.color.png': both imported and drew the ground red. The bare name logged 'D3D12 streaming [processCompletedStreamInRequests]: dds load keeps failing for texture , pinning it at mip 3' in two of two runs; the full path in none.

<!-- beamgraph:sources:end -->

---

## New to BeamNG Modding

A reading path for people; you do not need an AI agent for it. The specifics here (paths, key names, hotkeys, axes, version numbers) come from claims marked *Confirmed* in the **Verification Ledger**. Follow the links for detail and sources.

## What a mod is

A mod is a folder (or a ZIP of it) laid out like the game's own folders. A vehicle goes in `vehicles/<name>/`, a level in `levels/<name>/`. While you work on a mod, keep it unpacked in `<User Folder>/mods/unpacked/<mod_name>/`. Since v0.37 the user folder on Windows is `%LOCALAPPDATA%\BeamNG\BeamNG.drive\current\`. See **Mod Folder Anatomy & VFS**.

After a major game update the game clears its caches and disables mods, so expect to re-enable yours.

## What a vehicle is made of

| Piece | File | What it does | Read |
| :--- | :--- | :--- | :--- |
| Physics skeleton | `*.jbeam` | Nodes (points with a weight in kg) joined by beams (springs). This is the part that crashes and bends. | **JBeam Anatomy & Slots** |
| Parts and slots | `*.jbeam` | A vehicle is a tree of parts. Each part fits a slot type and can offer more slots. | **JBeam Anatomy & Slots** |
| Visible body | `*.dae` + `flexbodies` | 3D meshes from Blender, attached to groups of nodes so they deform with the skeleton. | **Flexbodies & Props Binding** |
| Drivetrain | `powertrain` section | A chain of devices: engine, clutch, gearbox, shafts, differential, wheels. | **Powertrain Architecture** |
| Wheels and tires | `pressureWheels` section | The game builds the tires from a few settings per wheel. | **Pressure Wheels & Hubs** |
| Surfaces | `main.materials.json` + PNG textures | How each mesh material looks: colour, roughness, paint, lights. | **main.materials.json (PBR 1.5)** |
| Configurations | `*.pc`, `info*.json` | Which part sits in which slot, tuning values, and the text shown in the vehicle selector. | **Vehicle Configs (.pc & info.json)** |
| Behaviour | `lua/*.lua` | Optional scripts. Any `.lua` under `vehicles/<name>/lua/` loads for that vehicle. | **Vehicle Lua (vlua) & Electrics** |

## Three things that catch beginners out

1. Axes. In a vehicle, forward is `-Y`, left is `+X` and up is `+Z`. One Blender unit is one metre. See **Blender Setup & Export Rules**.
2. JBeam is relaxed JSON. Comments with `//` are allowed and commas are optional. A row written on its own as `{"key": value}` applies to every row below it in that section until something overrides it, so a setting can reach further than you meant.
3. Texture file names matter. The game converts PNGs according to their suffix: `.color.png` for colour, `.normal.png` for normal maps (OpenGL style, Y+), `.data.png` for data maps. Sizes must be powers of two and at least 16×16. See **Texture Suffixes & DDS Cooking**.

## Keys you will use every day

- `Ctrl+R` reloads the current vehicle after you edit its files. `Ctrl+L` reloads Lua and `F5` reloads the UI.
- `Ctrl+E` opens the vehicle selector and `Ctrl+W` the parts selector.
- `Ctrl+B` and `Ctrl+N` show the node and beam overlays. `F11` opens the World Editor.

More in **Hotkeys & Debug Overlays**.

## An order to learn in

Three walkthroughs, each tested in the game, take you through the first steps: **Walkthrough 1 - First Config**, **Walkthrough 2 - First Bolt-On Part** and **Walkthrough 3 - First Skin**.

1. Change an existing car's configuration and save it as a new `.pc`. Nothing can break. See **Vehicle Configs (.pc & info.json)**.
2. Read the JBeam of a simple official part alongside **JBeam Anatomy & Slots**. To see what a real car contains without unpacking it by hand, use the tool in **Local Vehicle Data (beamgraph CLI)**.
3. Make a small bolt-on part for an existing slot.
4. Add a mesh from Blender. See **Blender Setup & Export Rules** and **Flexbodies & Props Binding**.
5. Materials and paint. See **main.materials.json (PBR 1.5)**.
6. Only after that, a whole vehicle or a level. See **Level Structure & items.level.json**.

When something goes wrong, start with **Console Error & Symptom Index**.

## How far to trust these notes

Each note ends with a list of its checked claims and their sources. Statements outside that list have not been checked yet. Step-by-step tutorials tested in the game are planned but not written; for now, use the official tutorials at documentation.beamng.com.

---

## Pipeline Diagrams

Five pictures of how a mod's files connect. Each box is a note; click through to it from the list under each picture. The pictures are drawn from the Obsidian canvases in `99 - Templates & Canvases/` by `scripts/canvas_to_svg.py`, so they show the same boxes and arrows. In Obsidian you can open the canvas itself and move things around.

An arrow's label names what passes from one file to the next: for example, the Blender object name that a JBeam `flexbodies` row binds to, or the `electrics` value that lights a glow map.

## Vehicle

From the 3D model through JBeam and the powertrain to materials and Lua.

!**Vehicle Pipeline.svg**

Notes: **Blender Setup & Export Rules**, **blender5-collada Workflow**, **JBeam Anatomy & Slots**, **Flexbodies & Props Binding**, **Powertrain Architecture**, **main.materials.json (PBR 1.5)**, **Vehicle Lua (vlua) & Electrics**. Canvas: **Vehicle Pipeline.canvas**.

## Level

Terrain, roads, static meshes, forests and the tire groundmodels.

!**Level Pipeline.svg**

Notes: **Terrain & Heightmap Import**, **DecalRoad vs MeshRoad**, **TSStatic & Forest System**, **Terrain Materials & Groundmodels**. Canvas: **Level Pipeline.canvas**.

## Lights and electrics

How a value in `electrics.values` drives glow maps and bulbs.

!**Lighting & Electrics Flow.svg**

Notes: **Vehicle Lua (vlua) & Electrics**, **GlowMaps & Vehicle Lighting**. Canvas: **Lighting & Electrics Flow.canvas**.

## Seats, triggers and cargo

!**Occupants, Triggers & Cargo Flow.svg**

Notes: **Occupant Slots & Split-Screen**, **Triggers2 & Interaction Maps**, **Couplers & Cargo Storage**. Canvas: **Occupants, Triggers & Cargo Flow.canvas**.

## Powertrain, sound and driving aids

!**Powertrain, Audio & DSE Flow.svg**

Notes: **Powertrain Architecture**, **Forced Induction, Rotators & DSE**, **Engine & Exhaust Audio (soundConfig)**, **Pressure Wheels & Hubs**. Canvas: **Powertrain, Audio & DSE Flow.canvas**.

---

## Using BeamGraph with AI Agents

How to set up a coding agent (Claude Code, Cursor, Codex, Copilot) so it works from sourced rules and from your own game files.

## Setup

1. Put BeamGraph next to your mod project (clone or unzip it anywhere).
2. Copy the rulebook into the root of the mod project: `agent-pack/AGENTS.md`, `agent-pack/CLAUDE.md`, `agent-pack/.cursor/rules/`, `agent-pack/skills/`.
3. Index your game once. This only reads the game folder and changes nothing in it:
   ```bash
   python scripts/beamgraph.py doctor      # is the install found?
   python scripts/beamgraph.py extract     # builds _ref/ (git-ignored, do not publish)
   ```
4. Give the agent access to the index. Either let it run the CLI, or register the MCP server (`agent-pack/mcp-config.example.json`):
   ```json
   {"mcpServers": {"beamgraph": {"command": "python", "args": ["/ABSOLUTE/PATH/TO/BeamGraph/scripts/beamgraph_mcp.py"]}}}
   ```
5. Ask for the work, and ask the agent to cite the source file for every game value it relies on.

## What the agent can look up

| Need | CLI | MCP tool |
| :--- | :--- | :--- |
| Is the index there and current? | `doctor` | `index_status` |
| Which vehicles exist | `query list` | `list_vehicles` |
| Overview of a car | `query <model>` | `vehicle_summary` |
| Which part sits in which slot | `query <model> slots` | `slot_tree` |
| Drivetrain and values | `query <model> powertrain` | `powertrain` |
| One part in detail | `query <model> part <name>` | `get_part` |
| Where a slot type or section is used | `query find --slot-type / --section` | `find` |
| Which mesh names a vehicle's `.dae` files define | `query <model> meshes [text]` | `list_meshes` |
| Which nodes a part can attach to (id, position, part, groups) | `query <model> nodes [--part <name>] [--near x,y,z --radius r] [--group <g>]` | `list_nodes` |
| Which electrics value names exist | `query electrics [text]` | `list_electrics` |
| What official levels contain (classes, fields, counts) | `query levels`, `query find --class <Class>` | `level_stats` |
| Start an add-on part for a slot | `scaffold <model> <slotType> --name <prefix> --out <mod folder>` | none (it writes files, so it is CLI only) |
| Do BeamGraph's rules hold on official content? | `verify-rules` | `verify_rules` |

## Task recipes (skills)

Each recipe in `agent-pack/skills/` is a short list of steps with the notes to read first and a "Done when" check. The check is usually a clean `lint_mod.py` run plus a load in the real game: `python scripts/ingame_test.py` starts the game with a throw-away user folder, spawns the vehicle and config, and reports the parts the game chose and the log lines about the mod (**In-Game Test Harness (ingame_test.py)**). When the game is not on the same computer, the user does that test.

| Job | Skill | Starter |
| :--- | :--- | :--- |
| New trim of an existing car | `add-vehicle-config` | `Starter - Vehicle Config.pc` |
| Part that fits an existing slot | `add-bolt-on-part`, `wire-slots2-part` | `Starter - Minimal Vehicle Part.jbeam` |
| Gauge or readout on the HUD | `build-hud-app` | `Starter - Vue HUD App/` |
| Game or vehicle Lua logic | `write-lua-extension` | `Starter - GE Lua Extension.lua` |
| New map from a heightmap | `start-level-from-heightmap` | **Starter - Level Snippets** |
| Fix a mod after a game update | `repair-mod-after-update` | |
| Pack and publish | `prepare-mod-release`, `audit-mod-package` | |

The linter also checks the parts of a mod that are not vehicles: zip layout, HUD apps, Vue UI mods, level and mission `info.json`, translation file names, and files that replace game files (`[OVERWRITE]`, which needs the index from `extract`).

## Working rules for the agent

- The game folder is read-only. In the user folder, write only inside your own `mods/unpacked/<your_mod>/` folder (or your own zip in `mods/`); never touch other files there. Otherwise work in the mod project.
- Look values up instead of recalling them. When a rule in `AGENTS.md` and the index disagree, the index wins.
- Quote only the few lines of official files that are needed, with their path. Never copy whole official files into a mod.
- Finish with `python scripts/lint_mod.py <mod_folder_or_zip>` and report warnings as well as errors. If the game is installed, also load the mod with `python scripts/ingame_test.py` and report what it found.

## Limits

- The rules were checked against documentation on 2026-12-12; see **Verification Ledger** for what is confirmed and what is not. Checks against real installs are in progress (**Install Cross-Check List**).
- The linter is static. It cannot tell you how the mod drives.
- Node and beam counts exclude the wheel geometry the game generates at spawn.

---

## Walkthrough 1: first config

<!-- beamgraph:status:start -->
> [!success] Checked: 1 statement, last on 2026-12-19
> 1 confirmed. 1 of them measured in a game install. Details in **the list at the end**.
<!-- beamgraph:status:end -->

A config is a saved choice of parts and tuning values for a car that already exists. You change no car files, so nothing can break. In this walkthrough you make the Ibishu Covet's default config with 30 psi in all four tires and give it its own name in the vehicle selector.

The finished mod is in `examples/walkthroughs/first_config/`. It was loaded in BeamNG.drive 0.41.0.0 on 2026-12-19: the config appears, spawns with 796 nodes and 1016.21 kg, and the front and rear tire pressure variables read 30.

## What you make

```
first_config/
  vehicles/covet/
    myfirst_config.pc
    info_myfirst_config.json
```

The folder `vehicles/covet/` is the Covet's own folder. Files you put there are added to the car; they do not replace the game's files as long as their names are new. See **Mod Folder Anatomy & VFS** for where a mod folder goes.

## Step 1: start from the full default config

Open the game's default Covet config and copy it. The easiest way is in the game: spawn the Covet, open the parts selector with `Ctrl+W`, and save the config under a new name. You can also run `python scripts/beamgraph.py query covet config` if you have built the local index.

Copy every slot. A `.pc` file that lists only some slots does not fall back to the default config: each slot it leaves out takes that slot's own default from the JBeam files, which is often a different part. A Covet config with an empty parts list differed from the default in 17 slots when this was tested.

Official configs can also list slots that no longer exist. The Covet's default config in 0.41 has `covet_shifter`, `covet_shiftlight` and `covet_strut_bar`, which are not in the current slot tree. The game reads the parts list only for slots it finds in the tree, so it never looks at them. `query covet config` names such keys under the config; leave them out of your copy, or the linter warns about a part that fits no slot.

## Step 2: change the values

A `.pc` file is JSON with three main keys:

```json
{
  "format": 2,
  "model": "covet",
  "parts": { "covet_body": "covet_body", "...": "..." },
  "vars": { "$tirepressure_F": 30, "$tirepressure_R": 30 }
}
```

`parts` maps each slot to the part fitted in it. `vars` holds the tuning values, the same ones you see as sliders in the Tuning menu. Tire pressures are in psi. Keep every other variable that the default config has, such as `$headlightPitchComp` on the Covet.

## Step 3: give it a name

`info_myfirst_config.json` sits next to the `.pc` and has the same name after `info_`. The vehicle selector shows its `Configuration` text:

```json
{
  "Configuration": "My First Config",
  "Description": "The DXi with 30 psi in all four tires.",
  "Value": 4500
}
```

## Step 4: test it

Put the `first_config` folder in `mods/unpacked/` in your user folder, start the game and find "My First Config" under the Covet. Or let BeamGraph start the game for you and report what it loaded:

```
python scripts/ingame_test.py --mod examples/walkthroughs/first_config --model covet --config vehicles/covet/myfirst_config.pc
```

The report lists the parts the game chose and the variables it used. If a slot holds a part you did not expect, check that your `parts` list has every slot of the default config.

## Next

**Walkthrough 2 - First Bolt-On Part** adds a part of your own to the same car. The format of `.pc` and `info` files in full is in **Vehicle Configs (.pc & info.json)**.

<!-- beamgraph:sources:start -->

---

## Sources & verification status

Checked claim by claim on 2026-12-19: 1 confirmed. Anything not listed here has not been checked yet. Full table: **Verification Ledger**.

**Confirmed**

- The walkthrough config myfirst_config (full DXi_M parts, 30 psi front and rear) loads in game 0.41.0.0 (game install: in-game test (scripts/ingame_test.py --spawn), covet, game 0.41.0.0, 2026-12-19). Measured: Config loaded: 796 nodes, 1016.21 kg, $tirepressure_F and $tirepressure_R read 30.

<!-- beamgraph:sources:end -->

---

## Walkthrough 2: first bolt-on part

<!-- beamgraph:status:start -->
> [!success] Checked: 1 statement, last on 2026-12-19
> 1 confirmed. 1 of them measured in a game install. Details in **the list at the end**.
<!-- beamgraph:status:end -->

A part is a piece of JBeam that fits into a slot the car already offers. Here you make a 20 kg weight for the Covet's trunk: two nodes of 10 kg each, held to the body by beams. It has no mesh, so you will not see it, but the car gets heavier and the game lists it in the parts selector.

The finished mod is in `examples/walkthroughs/first_part/`. It was loaded in BeamNG.drive 0.41.0.0 on 2026-12-19. With the part fitted the Covet had 798 nodes and 4817 beams and weighed 1036.21 kg, 20.0 kg more than the same config without it, and the log had no lines about the part.

## What you make

```
first_part/
  vehicles/covet/
    myfirst/myfirst_covet_mod.jbeam
    myfirst_weight.pc
    info_myfirst_weight.json
```

## Step 1: find a free slot

Each car offers slots, and each slot accepts parts with a matching `slotType`. The Covet has a slot called `covet_mod` that is empty in its default config and is meant for add-ons. To list a car's slots, open the parts selector with `Ctrl+W`, or run `python scripts/beamgraph.py query covet slots` with the local index.

## Step 2: write the part

```json
{
"myfirst_covet_mod": {
    "information": { "authors": "myfirst", "name": "Trunk Weight (20 kg)", "value": 50 },
    "slotType": "covet_mod",
    "nodes": [
        ["id", "posX", "posY", "posZ"],
        {"nodeMaterial": "|NM_METAL"},
        {"collision": false, "selfCollision": false},
        {"nodeWeight": 10},
        ["myfirst1l",  0.20, 1.50, 0.55],
        ["myfirst1r", -0.20, 1.50, 0.55]
    ],
    "beams": [
        ["id1:", "id2:"],
        {"beamSpring": 1001000, "beamDamp": 100},
        {"beamDeform": 60000, "beamStrength": "FLT_MAX"},
        ["myfirst1l", "myfirst1r"],
        ["myfirst1l", "r3l"], ["myfirst1l", "r3r"], ["myfirst1l", "r4l"], ["myfirst1l", "r4"],
        ["myfirst1r", "r3l"], ["myfirst1r", "r3r"], ["myfirst1r", "r4r"], ["myfirst1r", "r4"]
    ]
}
}
```

The file in the example folder has a few more setting rows; the ones above are what matters.

- The outer key `myfirst_covet_mod` is the part's name. Start it with a prefix of your own so it never clashes with another mod.
- `slotType` must match the slot exactly.
- Node positions are in metres. On a vehicle, `-Y` is forward, `+X` is left and `+Z` is up, so `posY` 1.50 is towards the rear.
- A row like `{"nodeWeight": 10}` applies to every node below it. Both nodes weigh 10 kg.
- Every node needs beams to the car, or it falls through the body. `r3l`, `r3r`, `r4l`, `r4r` and `r4` are nodes of the Covet's body near the trunk floor. Pick at least three body nodes that are not in a line, so the part cannot swing. You can see node names in game with the node overlay (`Ctrl+B`) or list them with `python scripts/beamgraph.py query covet nodes`.

## Step 3: a config with the part fitted

Copy the Covet's full default config, as in **Walkthrough 1 - First Config**, and set one slot:

```json
"covet_mod": "myfirst_covet_mod"
```

Add `info_myfirst_weight.json` with a `Configuration` name so you can find it.

## Step 4: test it

```
python scripts/ingame_test.py --mod examples/walkthroughs/first_part --model covet --config vehicles/covet/myfirst_weight.pc --expect-part myfirst_covet_mod
```

The report says whether the part is active and lists the node count, beam count and mass. Compare them with the default config: two more nodes, nine more beams and 20 kg more. If the part is missing, check `slotType`. If the log names a missing node, one of your beams points at a node the car does not have.

You can also check by hand: put the folder in `mods/unpacked/`, spawn the config, open `Ctrl+W` and look for "Trunk Weight (20 kg)" in the slot.

## Next

**Walkthrough 3 - First Skin** changes how the car looks. More on JBeam sections and slots in **JBeam Anatomy & Slots**.

<!-- beamgraph:sources:start -->

---

## Sources & verification status

Checked claim by claim on 2026-12-19: 1 confirmed. Anything not listed here has not been checked yet. Full table: **Verification Ledger**.

**Confirmed**

- The walkthrough part myfirst_covet_mod fits the covet_mod slot and adds 2 nodes and 20.0 kg in game 0.41.0.0 (game install: in-game test (scripts/ingame_test.py --spawn), covet, game 0.41.0.0, 2026-12-19). Measured: myfirst_weight config: covet_mod = myfirst_covet_mod, 798 nodes, 4817 beams, 1036.21 kg against 1016.21 kg without; no log lines naming myfirst.

<!-- beamgraph:sources:end -->

---

## Walkthrough 3: first skin

<!-- beamgraph:status:start -->
> [!success] Checked: 1 statement, last on 2026-12-19
> 1 confirmed. 1 of them measured in a game install. Details in **the list at the end**.
<!-- beamgraph:status:end -->

A skin is a picture painted over a car's body. In BeamNG it is three things: an image, a material that lays the image over the car's paint, and a small part that the player picks in the paint design slot. Here you make a blue Covet with yellow stripes.

The finished mod is in `examples/walkthroughs/first_skin/`. It was loaded in BeamNG.drive 0.41.0.0 on 2026-12-19: the part `covet_skin_myfirst` was active, the game had loaded the material `covet.skin.myfirst` with the mod's image, and the car looked like this:

!**walkthrough-first-skin.png**

## What you make

```
first_skin/
  vehicles/covet/
    myfirst_skin/myfirst_skin_b.color.png
    myfirst_skin/myfirst_skin.materials.json
    myfirst_skin/myfirst_skin.jbeam
    myfirst_skin.pc
    info_myfirst_skin.json
```

## Step 1: the image

The skin image is laid over the car using the body's second UV map (UV1), the same layout the official skins use. The example image is 1024 by 1024 pixels: blue with yellow bands. Its name ends in `.color.png` so the game treats it as a colour texture; see **Texture Suffixes & DDS Cooking**. Sizes must be powers of two.

To paint a real design you need the car's UV1 layout. Open an official skin image from the Covet's folder to see where the doors, roof and bonnet are.

## Step 2: the material

The material is named `<car>.skin.<skin name>`, here `covet.skin.myfirst`. It has two layers. The first is the car's normal body material. The second is your image, shown only where the car's skin mask allows:

```json
{
 "covet.skin.myfirst": {
  "name": "covet.skin.myfirst",
  "mapTo": "covet.skin.myfirst",
  "class": "Material",
  "version": 1.5,
  "activeLayers": 2,
  "Stages": [
   { "baseColorMap": "/vehicles/covet/covet_main_b.color.png", "...": "the body's own maps" },
   {
    "baseColorMap": "/vehicles/covet/myfirst_skin/myfirst_skin_b.color.png",
    "diffuseMapUseUV": 1,
    "opacityMap": "/vehicles/covet/covet_main_c.data.png",
    "clearCoatFactor": 1,
    "clearCoatRoughnessFactor": 0.07
   },
   {}, {}
  ]
 }
}
```

`diffuseMapUseUV: 1` tells the second layer to use UV1. The `opacityMap` is the Covet's own mask, which keeps the skin off windows and trim. The full file in the example folder copies the first layer from the official Covet skins.

## Step 3: the part

```json
{
"covet_skin_myfirst": {
    "information": { "authors": "myfirst", "name": "My First Skin", "value": 100 },
    "slotType": "paint_design",
    "globalSkin": "myfirst"
}
}
```

`paint_design` is the slot the Covet offers for skins. `globalSkin` is the skin name. When this part is fitted, the body uses the material whose name ends in `.skin.myfirst`, so the material name has to follow the pattern in step 2.

## Step 4: test it

Make a config from the full default config with `"paint_design": "covet_skin_myfirst"`, as in **Walkthrough 1 - First Config**, then:

```
python scripts/ingame_test.py --mod examples/walkthroughs/first_skin --model covet --config vehicles/covet/myfirst_skin.pc --expect-part covet_skin_myfirst --screenshot
```

The screenshot is saved next to the report. In the game you can also pick the skin from the parts selector (`Ctrl+W`) under the paint design slot. If the car stays plain, check the material name against `globalSkin`. If the skin covers the windows, the `opacityMap` is missing.

The linter gives two warnings on this mod: it has no `.dds` files, which the game makes from the `.png` itself, and it cannot find `covet_shifter_M` from the copied config in the index. Neither stops the skin from working.

## Next

The JBeam keys for skins and plates are in **Skins & License Plates in JBeam (globalSkin, skinType, licenseplateFormat)**. Paint, clear coat and the other material fields are in **main.materials.json (PBR 1.5)**.

<!-- beamgraph:sources:start -->

---

## Sources & verification status

Checked claim by claim on 2026-12-19: 1 confirmed. Anything not listed here has not been checked yet. Full table: **Verification Ledger**.

**Confirmed**

- The walkthrough skin (paint_design part with globalSkin myfirst, material covet.skin.myfirst) shows on the Covet in game 0.41.0.0 (game install: in-game test (scripts/ingame_test.py --screenshot --lua), covet, game 0.41.0.0, 2026-12-19). Measured: paint_design = covet_skin_myfirst active; scenetree material covet.skin.myfirst found with activeLayers 2 and baseColorMap /vehicles/covet/myfirst_skin/myfirst_skin_b.color.png; screenshot shows the blue and yellow design.

<!-- beamgraph:sources:end -->

---


# Section: 01 - 3D & Collada Pipeline

## Blender Setup & Export Rules

<!-- beamgraph:status:start -->
> [!success] Checked: 8 statements, last on 2026-12-12
> 6 confirmed, 1 corrected after the check, 1 advice. Details in **the list at the end**.
<!-- beamgraph:status:end -->

Every `.dae` mesh you export for BeamNG (a vehicle flexbody, a rotating wheel or a level building) needs the right scene scale, orientation, origins, UVs and split normals.

## 1. Units and the BeamNG coordinate system

- Units: Metric, Unit Scale `1.0` (`1.0 Blender unit = 1.0 meter`).
- Vehicle axes (the same as in **RefNodes & Cameras**):
  - `-Y` = forward (vehicle nose)
  - `+Y` = backward (vehicle rear)
  - `+X` = left side (LHD driver side)
  - `-X` = right side
  - `+Z` = up
- Apply transforms: run `Ctrl + A` → All Transforms (or Rotation & Scale) before you export chassis, body or static meshes. Unapplied scale or rotation offsets or distorts the geometry in **Flexbodies & Props Binding**.
- Rotations for JBeam: set the object's rotation order to `ZXY Euler`. You can then read its angles straight into the rotation fields of JBeam `flexbodies` / `props`.
- Origins:
  - Chassis and body panels: `[0, 0, 0]`.
  - Wheels, tires and brake rotors: on the wheel's axis of rotation, for **Pressure Wheels & Hubs**.
  - Level assets (`TSStatic` / `Forest`): by convention (not a rule stated in the docs), put the pivot where the object should snap or rotate. That is often the bottom centre where it touches the ground, so it lines up when snapped to terrain (**TSStatic & Forest System**).

## 2. UV channels (`UV0` vs `UV1`)

- UV Map 0: the main UVs for the base colour, normal, roughness, metallic and AO maps (**Texture Suffixes & DDS Cooking**).
- UV Map 1: a clean projection without overlaps, for the 3-channel `colorPaletteMap` paint zones and livery skins, used when `colorPaletteMapUseUV: 1` is set in **main.materials.json (PBR 1.5)**.

## 3. Normals, sharp edges and light meshes

- Shade curved panels smooth and mark crisp body creases with Mark Sharp (`Ctrl + E` → *Mark Sharp*) or use Weighted Normals. That is a preference for current Blender versions; the official vehicle modelling guide has Apply Modifiers (set to Render) apply modifiers such as Edge Split, and suggests a 45–60° auto-smooth to fix shading on models from 3ds Max. **blender5-collada Workflow** keeps loop normals on export.
- Smooth-fading lights: split the faces of different light materials (for example the brake lens and the turn signal lens) so they share no welded vertices, and do not run *Merge by Distance* across them afterwards. Otherwise the emissive fade bleeds from one material into the other in **GlowMaps & Vehicle Lighting**.

<!-- beamgraph:sources:start -->

---

## Sources & verification status

Checked claim by claim on 2026-12-12: 1 partly right, 1 advice (a recommendation, not a checkable fact), 6 confirmed. Anything not listed here has not been checked yet. Full table: **Verification Ledger**.

**Partly right**

- Level TSStatic/Forest asset origin at bottom-center ground contact ([official docs](https://docs.beamng.com/modding/levels/level_creation/section11/) § Origins). **Correction:** Phrase as convention: pivot where it should snap/rotate (often ground contact).

**Advice (a recommendation, not a checkable fact)**

- Use Mark Sharp / weighted normals instead of Edge Split ([official docs](https://documentation.beamng.com/modding/vehicle/vehicle_modeling/) § Shading/Export)

**Confirmed**

- Vehicle axes: -Y forward, +Y back, +X left, -X right, +Z up ([official docs](https://documentation.beamng.com/modding/vehicle/coordinate_systems/))
- Units metric, 1 Blender unit = 1 m ([official docs](https://docs.beamng.com/modding/levels/level_creation/section11/) § Export settings)
- Apply All Transforms (Ctrl+A) before export; flexbody origin at 0,0,0 ([official docs](https://documentation.beamng.com/modding/vehicle/vehicle_modeling/) § Part origins)
- Set rotation mode ZXY Euler to read rotations into JBeam flexbodies/props ([official docs](https://documentation.beamng.com/modding/vehicle/intro_jbeam/jbeamtips) § Flexbody rotation setup in Blender)
- Wheels/props origin on rotation axis ([official docs](https://documentation.beamng.com/modding/vehicle/vehicle_modeling/) § Part origins)
- UV Map 1 used for colorPaletteMap when colorPaletteMapUseUV: 1 ([official docs](https://documentation.beamng.com/modding/file_formats/materials/) § colorPaletteMapUseUV)

<!-- beamgraph:sources:end -->

---

## Blender Tooling Matrix (Blender 4.5 / 5.0+)

<!-- beamgraph:status:start -->
> [!success] Checked: 4 statements, last on 2026-12-12
> 3 confirmed, 1 corrected after the check. Details in **the list at the end**.
<!-- beamgraph:status:end -->

Blender 5.0+ no longer has its built-in C++ OpenCOLLADA module. BeamNG modders use three Blender add-ons instead, depending on whether they need general `.dae` import and export, access to binary `.cdae` files, or direct `.jbeam` editing.

## How the tools compare

| Tool | Supported formats | Strengths | Limits and best use |
| :--- | :--- | :--- | :--- |
| `likeBloodMoon/blender5-collada` | `.dae` import/export (pure-Python port of Blender 4.5.1's Collada I/O) + `.cdae` import, and experimental `.cdae` export (static meshes only), as stated in the project's own README | Full `.dae` round trip, keeps custom split normals (Keep Normals) and sharp edges, also reads `.zae`/`.kmz`/`.zip` and (experimental) whole vehicle configs from game zips (the maintainer's description; no independent test yet) | Check complex multi-part vehicle imports for missing sub-parts. Best for general `.dae` round trips (**blender5-collada Workflow**) |
| `Grille/Blender_BeamNG_CDAE` | `.cdae` import/export (work in progress: mesh import works, mesh export is partial, CDAE animation export is planned) + BeamNG `.dae` export only (meshes and animations) | Exports PBR v1.5 material node setups, Matrix4x4 transforms, normals, 2 UV sets and Vec4 vertex colours | Cannot import `.dae`, and writes BeamNG's subset of Collada, not general Collada. Best for importing `.cdae` meshes or exporting Materials v1.5 from Blender |
| `BeamNG/Blender-JBeam-Editor` (official) | `.jbeam` import, editing in the viewport, and export | Edits JBeam nodes and beams in Blender, on top of the 3D vehicle meshes | Saves copying coordinates by hand between Blender vertices and the `nodes`/`beams` tables (**JBeam Anatomy & Slots**) |

## Using them together

1. Model, UV-unwrap (`UV0` + `UV1`) and mark sharp edges in Blender as described in **Blender Setup & Export Rules**.
2. Export the `.dae` geometry as in **blender5-collada Workflow**. Both `blender5-collada` and `Blender_BeamNG_CDAE` can also write `.cdae`, but both mark that export as experimental or partial, so ship `.dae` unless you have tested the `.cdae` in game.
3. Build and align the JBeam skeleton in `Blender-JBeam-Editor`, then check the finished mod package with `scripts/lint_mod.py`.

<!-- beamgraph:sources:start -->

---

## Sources & verification status

Checked claim by claim on 2026-12-12: 1 partly right, 3 confirmed. Anything not listed here has not been checked yet. Full table: **Verification Ledger**.

**Partly right**

- Grille/Blender_BeamNG_CDAE: .cdae import/export (meshes & animations) + .dae export only; PBR v1.5 materials, Matrix4x4, normals, 2 UV sets, Vec4 vertex colours ([community](https://github.com/Grille/Blender_BeamNG_CDAE) § README). **Correction:** CDAE support is WIP (import works, export partial, no CDAE animation yet); animations are DAE-export only.

**Confirmed**

- Blender 5.0 removed built-in OpenCOLLADA import/export ([community](https://digitalproduction.com/2025/06/09/blender-4-5-beta-nodes-get-nifty-collada-gets-the-boot))
- BeamNG/Blender-JBeam-Editor is official and imports/edits/exports JBeam in Blender ([community](https://github.com/BeamNG/Blender-JBeam-Editor) § README)
- likeBloodMoon/blender5-collada exists ([community](https://github.com/likeBloodMoon/blender5-collada))

<!-- beamgraph:sources:end -->

---

## `blender5-collada` Workflow

<!-- beamgraph:status:start -->
> [!success] Checked: 5 statements, last on 2026-12-12
> 5 confirmed. Details in **the list at the end**.
<!-- beamgraph:status:end -->

Blender 5.0+ removed Blender's built-in C++ OpenCOLLADA importer and exporter. `blender5-collada` is the vault maintainer's own add-on. According to its README, it is a pure-Python port of Blender 4.5.1's Collada import and export (no compiled binaries; Windows, Linux and macOS), with BeamNG `.cdae` support and fixes for split normals and sharp edges. It reads `.dae` and the `.zae`, `.kmz` and `.zip` archives, imports `.cdae` v31 files (game 0.40.x), and has an experimental `.cdae` export for static meshes only that the README says is not yet confirmed in game, so it recommends `.dae` for mods. These feature statements come from the project itself; no independent source has tested them yet.

## Names in the `.dae` that other files use

1. Object name, used by **Flexbodies & Props Binding**:
   - JBeam `flexbodies` or `props` match every Blender mesh object name (`my_car_hood`, `my_car_steerwheel`) exactly.
   - Remove stray `.001` suffixes unless the JBeam refers to them on purpose.
2. Material slot name, used by **main.materials.json (PBR 1.5)**:
   - Every Blender material slot name becomes the `mapTo` target in `main.materials.json`. Vehicles, `TSStatic` and `Forest` assets all use it the same way.
   - Give material slots a prefix that is unique to the vehicle or map (`my_car_main`, `my_map_concrete`) so they never collide with vanilla names.

## BeamNG `.dae` naming conventions

| Object / hierarchy name | What the engine does with it |
| :--- | :--- |
| `meshname` | The full-detail visible mesh (`LOD 0`). |
| `meshname_a400` / `meshname_a200` / `meshname_a50` | Level of Detail (LOD) meshes, chosen by their height in screen pixels and swapped automatically with distance. |
| `Colmesh-1` | A low-poly static collision hull for level `TSStatic` buildings, walls and props. |
| `base00` → `start01` | The standard Torque3D empties that group the LODs and `Colmesh-1` inside level `.dae` files. |
| `ambient` (animation track) | A looping timeline animation that plays on `TSStatic` objects when `"playAmbient": true`. |

## Export checklist (`blender5-collada`)

- Selection Only: turn it on when you export modular sub-parts (bumpers, spoilers, wheels) or single level props to separate `.dae` files.
- Apply Modifiers: turn it on so Mirror, Solidify and Weighted Normal modifiers are evaluated in the export while your `.blend` modifier stack stays intact.
- Keep Normals: keeps custom split normals exactly through triangulation (per the README). Keep Quads triangulates only n-gons. On import, Mark Sharp from Normals (with Sharp Threshold, default 1°) restores sharp edges.
- Triangulate: recommended for concave n-gons and `Colmesh-1` hulls, so the collision normals are predictable.

**Blender Tooling Matrix** compares `blender5-collada`, `Blender_BeamNG_CDAE` and the official `Blender-JBeam-Editor`.

<!-- beamgraph:sources:start -->

---

## Sources & verification status

Checked claim by claim on 2026-12-12: 5 confirmed. Anything not listed here has not been checked yet. Full table: **Verification Ledger**.

**Confirmed**

- LOD naming meshname_a400 etc. = screen pixel size switch ([official docs](https://documentation.beamng.com/modding/levels/export_dae) § LOD naming)
- Colmesh-1 collision; base00 -> start01 hierarchy ([official docs](https://documentation.beamng.com/modding/levels/export_dae) § Hierarchy / Collision)
- 'ambient' animation plays on TSStatic with playAmbient true ([official docs](https://documentation.beamng.com/modding/levels/level_classes/tsstatic/) § playAmbient)
- Export settings: Selection Only, Apply Modifiers, Triangulate ([official docs](https://docs.beamng.com/modding/levels/level_creation/section11/) § Export settings)
- Prefix material slots/object names uniquely to avoid vanilla collisions ([official docs](https://documentation.beamng.com/modding/vehicle/vehicle_modeling/) § Naming)

<!-- beamgraph:sources:end -->

---


# Section: 02 - JBeam & Physics

## Aerodynamics, Buoyancy & Thrusters

<!-- beamgraph:status:start -->
> [!success] Checked: 7 statements, last on 2026-12-12
> 7 confirmed. Details in **the list at the end**.
<!-- beamgraph:status:end -->

Besides the structural frame, the JBeam `beams`, `triangles` and `thrusters` tables also cover damper kinematics, aerodynamic drag and downforce, inflatable flotation volumes, ground physics on triangles, and rocket propulsion.

## Special `beams` types

- `SUPPORT` is a compression-only limiter that stops parts from clipping into each other. It activates past the precompression length.
- `ANISOTROPIC` takes separate `beamSpring`/`beamDamp` values for extension and compression (ropes, soft tops).
- `BOUNDED` gives dampers and bump stops a stiffness that depends on velocity and displacement. It is CPU-heavy, so use it only in the suspension.
- `LBEAM` is a 3-node beam that resists angular change (leaf springs, auto-generated tire sidewalls).
- `PRESSURED` has a force that scales inversely with its current length (air springs, cylinders).

To add a pure damping beam without a duplicate-beam warning in the console, set `"beamSpring": 0`.

## Aerodynamics, flotation and triangle `groundModel`

```jsonc
"triangles": [
  ["id1:", "id2:", "id3:"],
  {"dragCoef": 10, "liftCoef": 100, "stallAngle": 0.58, "groundModel": "metal"},
  ["sp1l", "sp1r", "sp2r"],
  {"dragCoef": 0, "liftCoef": 0, "triangleType": "NONCOLLIDABLE"}
]
```

- Aero coefficients: `dragCoef` is about `10` for body panels and `liftCoef` is `80–120` for spoilers. `skinDragCoef` is drag parallel to the surface (used for paddle tires), and `stallAngle` is in radians (default `0.58`).
- Flotation: put a closed triangle mesh in a `pressureGroup` and give it `pressure` (Pa, without ambient) or `pressurePSI`, which internally adds a fixed ambient pressure of `101325 Pa`.
- `groundModel` names are lowercase (`metal`, `plastic`, `rubber`, `glass`, `asphalt`, `ice`, etc.). A tire node that touches a triangle with `"groundModel": "spike_strip"` deflates immediately.

## `thrusters`

A thruster pushes `id2:` toward `id1:` with linear thrust, scaled by an `electrics.values` key (or `"auto"`):

```jsonc
"thrusters": [
  ["id1:", "id2:", "factor", "thrustLimit", "control"],
  ["jt5l", "jt6l", 50000, 50000, "jato"]
]
```

## Common pitfalls

- A flotation hull collapses underwater: the winding order of the `triangles` faces inward, or `pressure` leaves out the atmospheric baseline that `pressurePSI` includes.
- Beam debug view breaks on `breakGroup`: an array such as `["g1", "g2"]` as a triangle `breakGroup` works in physics, but the beam visualization debug modes do not support it.

<!-- beamgraph:sources:start -->

---

## Sources & verification status

Checked claim by claim on 2026-12-12: 7 confirmed. Anything not listed here has not been checked yet. Full table: **Verification Ledger**.

**Confirmed**

- beamType SUPPORT/ANISOTROPIC/BOUNDED(CPU-heavy)/LBEAM(3 nodes)/PRESSURED(inverse to length) semantics ([official docs](https://documentation.beamng.com/modding/vehicle/sections/beams/))
- beamSpring 0 damping beams avoid duplicate-beam console warning ([official docs](https://documentation.beamng.com/modding/vehicle/sections/beams/))
- Triangle dragCoef ~10 for panels, liftCoef 80-120 spoilers, stallAngle default 0.58 rad, skinDragCoef ([official docs](https://documentation.beamng.com/modding/vehicle/sections/triangles/))
- pressure (Pa, no ambient) vs pressurePSI (adds fixed 101325 Pa); pressureGroup for flotation ([official docs](https://documentation.beamng.com/modding/vehicle/sections/triangles/))
- groundModel lowercase; spike_strip deflates tires; triangleType NONCOLLIDABLE ([official docs](https://documentation.beamng.com/modding/vehicle/sections/triangles/))
- breakGroup array on triangles works but unsupported in beam debug visualization ([official docs](https://documentation.beamng.com/modding/vehicle/sections/triangles/))
- thrusters header ["id1:","id2:","factor","thrustLimit","control"], force on id2 toward id1, control = electrics name or "auto" ([official docs](https://documentation.beamng.com/modding/vehicle/sections/thrusters/))

<!-- beamgraph:sources:end -->

---

## Couplers & Cargo Storage

<!-- beamgraph:status:start -->
> [!success] Checked: 13 statements, last on 2026-12-12
> 10 confirmed, 3 corrected after the check. 2 of them measured in a game install. Details in **the list at the end**.
<!-- beamgraph:status:end -->

Couplers weld or latch two nodes together, either between a vehicle and a trailer or between body panels. `cargoStorage` scales node weights and beam properties at runtime for Career Mode deliveries and for vehicle occupants.

## Node couplers (`couplerTag`, `couplerLock`, `couplerWeld`)

To connect a tow vehicle to a trailer, put the coupler node on the tow hitch and the tag node on the trailer receiver. The example below shows the same keys on a different job, a welded hood latch on a body panel:

```jsonc
"nodes": [
  ["id", "posX", "posY", "posZ"],
  ["hd4l4", 1.15, -1.26, 1.20, {
    "couplerTag": "hood_side_latch_L",
    "breakGroup": "hood_side_latch_L",
    "couplerStrength": 12000,
    "couplerRadius": 0.01,
    "couplerStartRadius": 0.01,
    "couplerWeld": true
  }]
]
```

| Flag | Manual detach | Reconnectable | `L` key and auto-coupling | Typical use |
| :--- | :--- | :--- | :--- | :--- |
| *(None)* | Allowed | Yes | Enabled | Tow hitches and fifth wheels |
| `couplerLock: true` | Requires `forceLocked = true` | Yes | Disabled (`L` key) / included in discovery | Dump truck tailgates and latches |
| `couplerWeld: true` | Requires `forceWelded = true` | Direct API call only | Disabled and excluded | Panel joints within one vehicle |

From Lua, call `beamstate.toggleCouplers(_nodetag, forceLocked, forceWelded, forceAutoCoupling)` (an empty tag means all couplers), `beamstate.attachCouplers(_nodetag)` or `beamstate.detachCouplers(_nodetag, forceLocked, forceWelded)`.

## Cargo storage (`cargoStorage`)

`cargoStorage` is supported since `v0.31`. A part that players can buy for Career Mode deliveries should have `"cargo_load_"` in its internal JBeam part key, so that it shows up in the right shop purchase category. `"passenger"` cargo cannot share a container with freight types.

| `cargoTypes` | Capacity unit | Density and weight rules |
| :--- | :--- | :--- |
| `"parcel"` | Slots (a power of 2 is recommended) | `1 kg/L`, packages `1–300 L` (`× 0.9–1.1`) |
| `"fluid"` | Liters | Gasoline `0.75`, diesel `0.83`, water `1.0`, hazardous `1.25 kg/L` |
| `"dryBulk"` | Liters | Soil `1.3`, sand `1.6`, gravel `1.8 kg/L` |
| `"passenger"` | Max kg (`150` typical); standalone only | `49–119 L` (`89 L` default = `89 kg`); `groupId` must be `[seatId]Occupant` |

Bind container nodes with `"cargoGroup"` together with `$volume` and `$density`.

## Common pitfalls

- The trailer coupler does not release on the `L` key: `couplerLock` or `couplerWeld` is set. Remove both flags on standard tow hitches.
- A delivery part is missing from its Career shop category: the internal JBeam part key lacks `"cargo_load_"`, or `"passenger"` is mixed with freight types in the same `cargoTypes` array.

<!-- beamgraph:sources:start -->

---

## Sources & verification status

Checked claim by claim on 2026-12-12: 1 contradicted, 2 partly right, 10 confirmed. Anything not listed here has not been checked yet. Full table: **Verification Ledger**.

**Contradicted**

- A JBeam section named 'couplers' exists (game install: all 21,336 parts). Measured: No official part has a section named couplers; coupling is declared through node properties and controllers (advancedCouplerControl is listed in 686 parts).. **Correction:** Describe couplers as node properties plus a controller, not as a section.

**Partly right**

- Lua: beamstate.toggleCouplers(), attachCouplers(_nodetag), detachCouplers(_nodetag, forceLocked, forceWelded) ([official docs](https://documentation.beamng.com/modding/vehicle/sections/nodes/couplers/) § Lua functions). **Correction:** Give full toggleCouplers signature.
- Career delivery parts MUST include cargo_load_ in part key ([official docs](https://documentation.beamng.com/modding/vehicle/sections/cargostorage/) § Career). **Correction:** Use 'should'; it controls the shop purchase category.

**Confirmed**

- Coupler node on tow hitch (couplerTag), tag node on trailer (tag) ([official docs](https://documentation.beamng.com/modding/vehicle/sections/nodes/couplers/) § Coupler System)
- couplerStrength / couplerRadius / couplerStartRadius ([official docs](https://documentation.beamng.com/modding/vehicle/sections/nodes/couplers/) § Properties)
- couplerLock: manual detach needs forceLocked, reconnectable, no L key, included in discovery ([official docs](https://documentation.beamng.com/modding/vehicle/sections/nodes/couplers/) § couplerLock/couplerWeld)
- couplerWeld: needs forceWelded, reattach only via direct API, excluded from discovery ([official docs](https://documentation.beamng.com/modding/vehicle/sections/nodes/couplers/) § couplerLock/couplerWeld)
- cargoStorage supported since v0.31 ([official docs](https://documentation.beamng.com/modding/vehicle/sections/cargostorage/) § Cargo Storage)
- passenger cargo cannot share a container with freight types ([official docs](https://documentation.beamng.com/modding/vehicle/sections/cargostorage/) § cargoTypes)
- Cargo densities and parcel rules (power of 2 slots, 1-300 L x 0.9-1.1, 1 kg/L) ([official docs](https://documentation.beamng.com/modding/vehicle/sections/cargostorage/) § cargoTypes)
- passenger: capacity 150 kg typical, 49-119 L, 89 default = 89 kg, groupId [seatId]Occupant ([official docs](https://documentation.beamng.com/modding/vehicle/sections/cargostorage/) § passenger)
- Bind container nodes via cargoGroup with $volume and $density ([official docs](https://documentation.beamng.com/modding/vehicle/sections/nodes/) § cargoGroup / nodeWeightFunction)
- Coupler properties and cargo_load_ naming (game install: vehicle JBeam files). Measured: couplerTag 1,279 uses, couplerStrength 1,353, couplerLock 490, couplerWeld 830; cargo_load_ appears 3,330 times in part and slot names.

<!-- beamgraph:sources:end -->

---

## Energy Storage & Fire Simulation

<!-- beamgraph:status:start -->
> [!success] Checked: 9 statements, last on 2026-12-12
> 8 confirmed, 1 corrected after the check. 1 of them measured in a game install. Details in **the list at the end**.
<!-- beamgraph:status:end -->

`energyStorage` models fuel tanks, nitrous bottles, EV battery packs and compressed air tanks. It ties fluid mass to node weights, supplies **Powertrain Architecture**, and works with BeamNG's node-based fire simulation.

## `energyStorage` types

```jsonc
// Standard Gasoline Fuel Tank
"energyStorage": [
  ["type", "name"],
  ["fuelTank", "mainTank"]
],
"mainTank": {
  "energyType": "gasoline",          // presets: "gasoline", "diesel", "kerosene"
  "fuelCapacity": 45,                // Liters
  "startingFuelCapacity": "$fuel",   // Bound to tuning variable
  "fuel": {"[engineGroup]:": ["fuel"]}, // Distributes fuel mass across these nodes
  "breakTriggerBeam": "fuelTank"     // Beam name(s) that rupture tank on break
}
```

| Storage `type` | Main fields and units | Notes |
| :--- | :--- | :--- |
| `fuelTank` | `energyType` (`gasoline`/`diesel`/`kerosene`), `fuelCapacity` (L), `startingFuelCapacity`, `breakTriggerBeam` | Custom fuels must set `energyDensity` (J/kg) and `fuelLiquidDensity` (kg/L). |
| `n2oTank` | `capacity` (kg), `startingCapacity` (kg; a 10 lb bottle = 4.54), `energyDensity` (default `41500000 / 5` J/kg) | The default accounts for a 1:5 N2O-to-fuel ratio. |
| `electricBattery` | `energyType: "electricEnergy"`, `batteryCapacity` (kWh), `startingCapacity` | Connects to `electricMotor` devices in **Powertrain Architecture**. |
| `pressureTank` | `startingPressure` (Pa), `maxPressure` (Pa), `breakTriggerBeam`, `tankDamageDeformGroup` | Watch the altitude: the game adds ambient air pressure internally (about `100 kPa`, about `80 kPa` on high mountain maps), so keep `startingPressure + ambient < maxPressure`. |

## Node fire simulation and fuel tank rupture

Fire simulation is turned on per node by setting `flashPoint`, the temperature in °C at which the node catches fire. The docs add that this is often called the auto-ignition temperature, although in physics flash point and auto-ignition temperature are different quantities. Burning nodes pass heat on by conduction (`conductionRadius`, in meters) and radiation, and can heat the wheel brakes and burst tires.

- Main node properties: `flashPoint`, `smokePoint`, `baseTemp` (set it to `"thermals"` to tie it to engine temperature), `burnRate`, `conductionRadius`, `selfIgnitionCoef` (heating from crash impacts), `chemEnergy` (J), `specHeat` (J/kg/°C) and `vaporPoint`.
- Container rupture (`containerBeam`): give the fuel nodes and the beam that encloses the tank the same `"containerBeam"` name. When that beam snaps, fuel spills as particles and the vapor can ignite. On auxiliary jerry cans, add `"ignoreContainerBeamBreakMessage": true` so they spill fuel without showing the vehicle's main fuel-tank alert in the UI.

<!-- beamgraph:sources:start -->

---

## Sources & verification status

Checked claim by claim on 2026-12-12: 1 partly right, 8 confirmed. Anything not listed here has not been checked yet. Full table: **Verification Ledger**.

**Partly right**

- n2oTank capacity is in litres (L), default energyDensity 41500000/5 J/kg ([official docs](https://documentation.beamng.com/modding/vehicle/sections/energystorage/) § N2O tank). **Correction:** n2oTank capacity/startingCapacity are kilograms.

**Confirmed**

- energyStorage header ["type","name"] with types fuelTank, n2oTank, electricBattery, pressureTank ([official docs](https://documentation.beamng.com/modding/vehicle/sections/energystorage/))
- fuelTank keys energyType (gasoline/diesel/kerosene), fuelCapacity (L), startingFuelCapacity, fuel node dict, breakTriggerBeam; custom fuels need energyDensity (J/kg) and fuelLiquidDensity (kg/L) ([official docs](https://documentation.beamng.com/modding/vehicle/sections/energystorage/) § Fuel tank)
- electricBattery uses energyType "electricEnergy", batteryCapacity (kWh), startingCapacity ([official docs](https://documentation.beamng.com/modding/vehicle/sections/energystorage/) § Electric battery)
- pressureTank startingPressure/maxPressure in Pa; ambient (~100 kPa, ~80 kPa on mountain maps) added internally; keep startingPressure+ambient < maxPressure ([official docs](https://documentation.beamng.com/modding/vehicle/sections/energystorage/) § Pressure tank)
- Fire enabled per node via flashPoint; props smokePoint, baseTemp ('thermals'), burnRate, conductionRadius (m), selfIgnitionCoef, chemEnergy (J), specHeat (J/kg/C), vaporPoint ([official docs](https://documentation.beamng.com/modding/vehicle/sections/nodes/fire/))
- Fire heats wheel brakes and can burst tires ([official docs](https://documentation.beamng.com/modding/vehicle/sections/nodes/fire/))
- containerBeam on nodes+beam causes spill/vaporization; ignoreContainerBeamBreakMessage suppresses tank rupture UI message (jerry cans) ([official docs](https://documentation.beamng.com/modding/vehicle/sections/nodes/fire/))
- energyStorage types fuelTank, n2oTank, electricBattery, pressureTank (game install: energyStorage tables). Measured: fuelTank 147, n2oTank 58, pressureTank 28, electricBattery 10; no other types.

<!-- beamgraph:sources:end -->

---

## Engine & Exhaust Audio (`soundConfig`)

<!-- beamgraph:status:start -->
> [!success] Checked: 8 statements, last on 2026-12-12
> 5 confirmed, 3 corrected after the check. 1 of them measured in a game install. Details in **the list at the end**.
<!-- beamgraph:status:end -->

A combustion vehicle has two main engine audio layers in JBeam. The docs give sound paths as `event:` references; they do not name the audio engine. The game install does: game 0.40.6.0 ships FMOD bank files under `art/sound/fmod/desktop/` (30 `.bank` files in `content/art_sound.zip`) and FMOD plugin libraries in `Bin64`, so the audio engine is FMOD (measured on game 0.40.6.0). Starter, shutoff, afterfire, turbo, supercharger, transmission, tire, wind and impact sounds are mixed around them.

1. `soundConfig` is the engine bay layer: valvetrain and intake/induction sound, emitted near the engine block.
2. `soundConfigExhaust` is the exhaust outlet layer: the main exterior exhaust note, emitted from the exhaust tip nodes.

## Mixing order (official BeamNG workflow)

Start from a vanilla engine with the same cylinder count, layout, fuel type and role. Then tune live in World Editor (`F11`) → Audio → Engine Audio Debug (**Hotkeys & Debug Overlays**):

1. Match the base sample and cylinder order first. Set `sampleName` and `fundamentalFrequencyCylinderCount` before you touch the EQ, because a wrong cylinder count puts the engine order at the wrong pitch.
2. Leave headroom in `mainGain` (dB). Balance the engine `mainGain` (mechanical and intake presence) against the exhaust `mainGain` (tailpipe presence), and keep enough headroom that the starter, afterfire, forced induction, tires, wind and impacts can still be heard separately.
3. Shape the throttle load. Tune `onLoadGain`, `offLoadGain`, `maxLoadMix` and `minLoadMix` at idle, light throttle, snap throttle open and close, the rev limiter and shutdown, in both exterior and interior cameras.
4. Set muffling before EQ. Adjust `intakeMuffling` (engine layer; lower is more open) and `exhaustAudioMufflingBaseCoef` (exhaust base) before `eqFundamentalGain` or the high/low EQ shelves.
5. EQ. Only now adjust `eqFundamentalGain` and the high/low EQ shelves.
6. Check all cameras: exterior, hood and interior.

Two separate notes that are not steps of the official order:

- Mix forced induction underneath. Tune the base engine and exhaust first, then bring the turbo spool/BOV or supercharger whine forward (**Forced Induction, Rotators & DSE**). Check the cabin views too, so the supercharger whine is not harsh in the interior.
- Tag the exhaust flow with `isExhaust`. Mark the beams of the exhaust path with `"isExhaust"`, so that crash damage and broken pipes can move the point where exhaust sound and effects come from (to the break point).

## Per-outlet exhaust node modifiers

Aftermarket mufflers, straight pipes and dual tips shape each outlet in the `nodes` table of the exhaust part:

| Exhaust node property | Effect |
| :--- | :--- |
| `exhaustAudioMufflingCoef` | Changes the muffling at that outlet only. |
| `exhaustAudioGainChange` | Shifts outlet loudness (dB). |
| `afterFireAudioCoef` | Amount of afterfire/pop events generated. |
| `afterFireVolumeCoef` | Loudness of afterfire pops. |
| `afterFireMufflingCoef` | Muffling/filtering applied to afterfire pops. |
| `afterFireVisualCoef` | Controls the visible exhaust flames separately from the audio. |

<!-- beamgraph:sources:start -->

---

## Sources & verification status

Checked claim by claim on 2026-12-12: 3 partly right, 5 confirmed. Anything not listed here has not been checked yet. Full table: **Verification Ledger**.

**Partly right**

- "Verified mixing order (official)": sample+cyl count, mainGain, load shaping, muffling before EQ, forced induction, isExhaust ([official docs](https://documentation.beamng.com/modding/vehicle/sections/sounds/engine_audio/) § tuning order). **Correction:** Replace steps 5-6 with: EQ, then check exterior/hood/interior cameras; keep FI and isExhaust as separate notes.
- Live-tune in World Editor (F11) > Audio > Engine Audio Debug ([official docs](https://documentation.beamng.com/modding/vehicle/sections/sounds/engine_audio/))
- "isExhaust" goes on beams forming the exhaust path; damage moves where exhaust sound and smoke emit ([official docs](https://documentation.beamng.com/modding/vehicle/sections/sounds/engine_audio/))

**Confirmed**

- soundConfig = engine-bay/induction layer; soundConfigExhaust = exhaust outlet layer ([official docs](https://documentation.beamng.com/modding/vehicle/sections/sounds/engine_audio/))
- Engine audio uses FMOD (game install: content/art_sound.zip: 30 .bank files under art/sound/fmod/desktop/; Bin64: fmodGain.dll, fmodDistanceFilter.dll, logi_fmod.dll, BeamNGBlendLayerDSP.dll). Measured: FMOD Studio bank files and FMOD plugin DLLs ship with the game; no separate fmod.dll, so the core is likely linked into the engine binary.
- Keys sampleName, fundamentalFrequencyCylinderCount, mainGain (dB), onLoadGain, offLoadGain, maxLoadMix, minLoadMix, intakeMuffling (lower=more open), exhaustAudioMufflingBaseCoef, eqFundamentalGain ([official docs](https://documentation.beamng.com/modding/vehicle/sections/sounds/engine_audio/))
- Start from a vanilla engine matching cylinders/layout and leave mainGain headroom; tune base before forced induction ([official docs](https://documentation.beamng.com/modding/vehicle/sections/sounds/engine_audio/))
- Per-outlet node modifiers exhaustAudioMufflingCoef, exhaustAudioGainChange, afterFireAudioCoef, afterFireVolumeCoef, afterFireMufflingCoef, afterFireVisualCoef ([official docs](https://documentation.beamng.com/modding/vehicle/sections/sounds/engine_audio/))

<!-- beamgraph:sources:end -->

---

## Flexbodies & Props Binding

<!-- beamgraph:status:start -->
> [!success] Checked: 8 statements, last on 2026-12-12
> 6 confirmed, 2 corrected after the check. Details in **the list at the end**.
<!-- beamgraph:status:end -->

BeamNG binds the 3D meshes exported with **blender5-collada Workflow** to JBeam physics in two ways:

- `flexbodies` are deformable meshes. Their vertices follow the moving physics node groups by smooth interpolation.
- `props` are rigid animated meshes (steering wheels, pedals, gauge needles, shifters) and light emitters, driven by `electrics.values`.

## `flexbodies` syntax

```jsonc
"flexbodies": [
  ["mesh", "[group]:", "nonFlexMaterials"],
  ["my_car_hood", ["my_car_hood_group"], [], {
    "pos": {"x": 0, "y": 0, "z": 0},
    "rot": {"x": 0, "y": 0, "z": 0},
    "scale": {"x": 1, "y": 1, "z": 1}
  }]
]
```

- `mesh` is the exact Blender object name inside the `.dae`.
- `[group]:` takes one or more JBeam `nodes` group tags. Use at least 3 non-collinear nodes. That is the docs minimum: 1 node gives a VX error, and 2 nodes or collinear nodes give a VY error. More nodes around the mesh bounds work better; 4 or more non-coplanar nodes is a vault rule of thumb.
- `breakGroup`: you cannot put `flexbodies` in a `breakGroup`. Parts come apart visually because the physics nodes they are attached to detach. Beam breaks also tear flexbody polygons (mesh breaking), unless the beam sets `disableMeshBreaking: true`.

## `props` syntax and global coordinates

```jsonc
"props": [
  ["func", "mesh", "idRef:", "idX:", "idY:", "baseRotation", "rotation", "translation", "min", "max", "offset", "multiplier"],
  ["steering", "my_car_steerwheel", "f7r", "f7l", "f8r", {"x": 22, "y": 0, "z": 0}, {"x": 0, "y": 0, "z": 1}, {"x": 0, "y": 0, "z": 0}, -1000, 1000, 0, 1, {
    "baseTranslationGlobal": {"x": 0.38, "y": -0.32, "z": 0.91}
  }]
]
```

- Use `baseTranslationGlobal` and `baseRotationGlobal`. They work in Blender's global vehicle coordinates, so you can copy positions straight from Blender. The legacy local `baseTranslation` is relative to `idRef:` and takes guesswork.
- `breakGroup`: `props` become invisible when their `breakGroup` or `deformGroup` activates, which `flexbodies` do not. Use this for mirrors that snap off, light cones or broken gauges.

## Quick troubleshooting

For invisible meshes, spaghetti vertex spikes, orange `NO MATERIAL` shading and jittering on spawn, see **Console Error & Symptom Index**.

<!-- beamgraph:sources:start -->

---

## Sources & verification status

Checked claim by claim on 2026-12-12: 2 partly right, 6 confirmed. Anything not listed here has not been checked yet. Full table: **Verification Ledger**.

**Partly right**

- Flexbody group needs at least 4 non-coplanar nodes ([official docs](https://documentation.beamng.com/modding/vehicle/sections/flexbodies/) § group). **Correction:** Minimum is 3 non-collinear nodes (docs); more is better. '4 non-coplanar' is a vault rule of thumb.
- Flexbodies are never hidden by breakGroup; they separate only via node detachment ([official docs](https://documentation.beamng.com/modding/vehicle/sections/beams/) § breakGroup support table). **Correction:** Flexbodies are not in breakGroups, but beam breaks tear their polygons (mesh breaking) unless disableMeshBreaking:true.

**Confirmed**

- flexbodies header ["mesh","[group]:","nonFlexMaterials"] ([official docs](https://documentation.beamng.com/modding/vehicle/sections/flexbodies/) § Flexbodies)
- mesh = exact Blender object name inside the .dae ([official docs](https://documentation.beamng.com/modding/vehicle/sections/flexbodies/) § mesh)
- pos/rot/scale optional flexbody args ([official docs](https://documentation.beamng.com/modding/vehicle/sections/flexbodies/) § Optional arguments)
- props header order func, mesh, idRef:, idX:, idY:, baseRotation, rotation, translation, min, max, offset, multiplier ([official docs](https://documentation.beamng.com/modding/vehicle/sections/props/) § Props)
- baseTranslationGlobal/baseRotationGlobal work in global vehicle (Blender) coordinates; legacy baseTranslation is relative to idRef ([official docs](https://documentation.beamng.com/modding/vehicle/sections/props/) § baseTranslationGlobal)
- Props become invisible when their breakGroup or deformGroup activates ([official docs](https://documentation.beamng.com/modding/vehicle/sections/beams/) § breakGroup support table)

<!-- beamgraph:sources:end -->

---

## Forced Induction, Rotators & Driver Safety & Electronics (DSE)

<!-- beamgraph:status:start -->
> [!success] Checked: 11 statements, last on 2026-12-12
> 5 confirmed, 6 corrected after the check. 3 of them measured in a game install. Details in **the list at the end**.
<!-- beamgraph:status:end -->

Besides the base engine and tires, detailed vehicles also wire up forced induction (`turbocharger` / `supercharger`), automatic shift logic and drive modes (`vehicleController` / `driveModes`), driving and safety electronics (DSE: the ESC/TCS `drivingDynamics` stack in BeamNG's release notes, and also the name of an official controller category), and `rotators` for driven parts that are not tires.

## Forced induction (`turbocharger` and `supercharger`)

Mount intake and forced-induction parts through a child `slots2` intake slot, and link them to `"mainEngine"` in the intake JBeam:

```jsonc
"mainEngine": {
  "turbocharger": "turbocharger"
},
"turbocharger": {
  "bovSoundFileName": "event:>Vehicle>Forced_Induction>Turbo_01>turbo_bov",
  "hissLoopEvent": "event:>Vehicle>Forced_Induction>Turbo_01>turbo_hiss",
  "whineLoopEvent": "event:>Vehicle>Forced_Induction>Turbo_01>turbo_spin",
  "wastegateStart": 14.5,       // PSI where the wastegate begins opening (number, or a per-gear table)
  "wastegateLimit": 16.5,       // PSI where the wastegate is fully open
  "maxExhaustPower": 14000,     // scales exhaust energy into the turbine (game default 1)
  "backPressureCoef": 0.000035, // game default 0.0005
  "frictionCoef": 25.0,         // game default 0.01
  "inertia": 1.2,               // the game multiplies it by 100
  "pressureRatePSI": 45,        // how fast boost may change, PSI per second (game default 30)
  "damageThresholdTemperature": 650, // compared with exhaust + coolant + oil temperature (game default 1000)
  "pressurePSI": [
    // turbineRPM, pressure (PSI); labels as comments, a string header row may not be valid here
    [0, -2.5],
    [60000, 5.0],
    [120000, 14.5],
    [180000, 22.0]
  ],
  "engineDef": [
    // engineRPM, efficiency, exhaustFactor
    [0, 0.0, 0.0],
    [1500, 0.45, 0.35],
    [3000, 0.82, 0.78],
    [6000, 0.92, 1.0]
  ]
}
```

- Audio mixing order: balance the base `soundConfig` and `soundConfigExhaust` first. Then mix the turbo spool/BOV or supercharger whine underneath, so forced induction never masks combustion or the tires (**Engine & Exhaust Audio (soundConfig)**).
- Superchargers: in game 0.40.6.0, `lua/vehicle/powertrain/supercharger.lua` sets whine pitch in proportion to blower speed (`whinePitchPer10kRPM`). Volume is the larger of two terms, boost pressure times `whineVolumePerPSI` and blower RPM times `whineVolumePer10kRPM`, each capped. Blower speed follows engine RPM through the drive ratio, so the whine follows RPM and boost, not engine load directly. Check the cabin view separately so the high-frequency whine does not get tiring inside the cockpit.

## Automatic shift logic, `driveModes` and DSE controllers

Vanilla controllers live under `lua/vehicle/controller/` in the game install. You attach them in JBeam `"controller"` arrays (**Slidenodes, Rails & Controllers**):

```jsonc
"controller": [
  ["fileName"],
  ["vehicleController", {}],
  ["drivingDynamics/CMU", {"name": "CMU"}],     // used in 9 official controller rows (game 0.40.6.0)
  ["driveModes", {"name": "driveModes"}]        // used in 63 official controller rows (game 0.40.6.0)
],
"vehicleController": {
  "automaticModes": "PRNDS21M",
  "defaultAutomaticMode": "N",
  "defaultAutomaticForwardMode": "D",
  "torqueConverterLockupRPM": 1800,
  "torqueConverterLockupRange": 400,
  "torqueConverterLockupMinGear": 2,
  "throttleCoefWhileShifting": 0.4,
  "autoDownShiftInM": true
}
```

- Automatic shift logic turns on by itself when an `automaticGearbox` is present in **Powertrain Architecture**. For a classic manual-valve racing automatic, you can try a mode string such as `automaticModes: "PRN123"` or manual-only modes. No source documents that particular string; the documented default is `"PRNDS21M"`.
- In release notes BeamNG uses "DSE" / "Driving & Safety Electronics" for the `drivingDynamics` stack: ESC, TCS and related supervisors, added in v0.19 (the v0.25 notes have a "Driving & Safety Electronics" section about DSE, TCS and ESC). Drive modes (also v0.19+) replace the old ESC modes and switch those settings together with other systems; installed parts can enable them. The docs controller index separately lists a "Driver Safety & Electronics" category (Post Crash Brake, Power Steering). Neither `drivingDynamics` nor `driveModes` has its own docs page. Official parts in game 0.40.6.0 use `driveModes` in 63 controller rows and `drivingDynamics/CMU` in 9.

## `rotators` (driven parts that are not tires)

Use `rotators` instead of **Pressure Wheels & Hubs** when powertrain torque has to spin something that is not a tire and you do not want tire or wheel generation (like `pressureWheels` without the tire). The official docs list propellers, paddle wheels, train wheels, track sprockets, spinners and rollers. The powertrain refers to a rotator by its `name`.

<!-- beamgraph:sources:start -->

---

## Sources & verification status

Checked claim by claim on 2026-12-12: 6 partly right, 5 confirmed. Anything not listed here has not been checked yet. Full table: **Verification Ledger**.

**Partly right**

- "DSE" means "Driving & Safety Electronics" and is the drivingDynamics/driveModes system ([official docs](https://beamng.com/game/news/patch/beamng-drive-v0-25/) § Driving & Safety Electronics). **Correction:** BeamNG uses DSE both ways: release notes mean the drivingDynamics stack (ESC, TCS and related supervisors, v0.19+), switched together by drive modes; the docs controller index has a separate 'Driver Safety & Electronics' category. Neither drivingDynamics nor driveModes has its own docs page.
- Controller "drivingDynamics/CMU" and "driveModes" files exist ([community](https://beamng.com/posts/1694896))
- pressurePSI and engineDef tables have header rows ["turbineRPM","pressure"] / ["rpm","efficiency","exhaustFactor"] ([community](https://www.beamng.com/threads/turbo-jbeam-options.107882)). **Correction:** Show headers as comments; a string header row may not be valid in these tables (verify).
- wastegateLimit = PSI of peak regulated boost ([community](https://www.beamng.com/threads/turbo-jbeam-options.107882)). **Correction:** wastegateLimit is the PSI at which the wastegate is fully open.
- Supercharger whine scales linearly with engine RPM and load (game install: lua/vehicle/powertrain/supercharger.lua (whine volume/pitch code and jbeam keys)). Measured: Pitch is proportional to blower speed; volume is max(boost pressure x whineVolumePerPSI, blower RPM x whineVolumePer10kRPM), capped. No direct engine-load term.. **Correction:** Supercharger whine pitch scales linearly with blower speed (whinePitchPer10kRPM); volume is the larger of boost pressure and blower RPM terms (whineVolumePerPSI, whineVolumePer10kRPM). It follows RPM and boost, not load directly.
- rotators are for propellers, cooling fans, PTO shafts, helicopter rotors, flywheels without tire physics ([official docs](https://documentation.beamng.com/modding/vehicle/sections/rotators/)). **Correction:** Use the official use list; fans/PTO/helicopter/flywheel are not stated.

**Confirmed**

- Automatic shift logic activates automatically when an automaticGearbox is present ([official docs](https://documentation.beamng.com/modding/vehicle/vehicle_system/controller/main/vehiclecontroller/shiftlogic-automaticgearbox))
- vehicleController keys automaticModes, defaultAutomaticMode, defaultAutomaticForwardMode, torqueConverterLockupRPM/Range/MinGear, throttleCoefWhileShifting, autoDownShiftInM ([official docs](https://documentation.beamng.com/modding/vehicle/vehicle_system/controller/main/vehiclecontroller/shiftlogic-automaticgearbox))
- Controller table header ["fileName"] with ["vehicleController", {}] ([official docs](https://documentation.beamng.com/modding/vehicle/vehicle_system/controller/main/vehiclecontroller/))
- Controllers live in /lua/vehicle/controller/ (game install: lua/vehicle/controller/ listed (46 entries, 113 .lua files incl. subfolders)). Measured: Stock controllers are in lua/vehicle/controller/; the staff post's '/lua/controller/' path does not exist as such.
- Turbo linked via mainEngine {"turbocharger":"turbocharger"} and turbo keys wastegateStart, wastegateLimit, maxExhaustPower, backPressureCoef, frictionCoef, inertia, pressureRatePSI, damageThresholdTemperature, pressurePSI, engineDef, bovSoundFileName, hissLoopEvent, whineLoopEvent (game install: lua/vehicle/powertrain/turbocharger.lua). Measured: Game 0.41.0.0 turbocharger.lua reads wastegateStart and wastegateLimit in PSI (a number or a per-gear table), pressurePSI (PSI by turbine RPM), engineDef, maxExhaustPower (default 1), backPressureCoef (0.0005), frictionCoef (0.01), inertia (multiplied by 100), pressureRatePSI (30), damageThresholdTemperature (default 1000, compared with exhaust plus coolant plus oil temperature), and bovSoundFileName, hissLoopEvent and whineLoopEvent (defaults event:>Vehicle>Forced_Induction>Turbo_01>turbo_bov, turbo_hiss and turbo_spin). The community post (thread 107882) lists the same keys.

<!-- beamgraph:sources:end -->

---

## Hydros, Torsionbars & Deformation

<!-- beamgraph:status:start -->
> [!success] Checked: 16 statements, last on 2026-12-12
> 12 confirmed, 4 corrected after the check. 2 of them measured in a game install. Details in **the list at the end**.
<!-- beamgraph:status:end -->

Actuated elements (`hydros`, `torsionHydros`), rotational springs (`torsionbars`) and damage groups (`breakGroup`, `deformGroup`) control steering, suspension articulation and what comes off in a crash.

## `hydros` and `torsionHydros`

### `hydros` (beams with variable length)

```jsonc
"hydros": [
  ["id1:", "id2:"],
  {"beamSpring": 10001000, "beamDamp": 50, "beamDeform": 85000, "beamStrength": 150000},
  ["fh6r", "st2r", {
    "factor": -0.18,
    "steeringWheelLock": 450,
    "inRate": 5, "outRate": 5,
    "inputSource": "steering"
  }]
]
```

`factor` sets a proportional extension or contraction (a negative value flips the direction) and overrides `inLimit`/`outLimit`.

### `torsionHydros` (4-node levers with variable angle)

- Nodes: `id1:` (lever 1), `id2:`/`id3:` (rotation axis), `id4:` (lever 2).
- Limits (`factor`, `inLimit`, `outLimit`) are in radians. Speeds (`inRate`, `outRate`, `autoCenterRate`) are in `rad/s`.
- Input mapping: `inputSource` (default `"steering"`), `inputCenter`, `inputInLimit`, `inputOutLimit`.

## `torsionbars`

```jsonc
"torsionbars": [
  ["id1:", "id2:", "id3:", "id4:"],
  {"spring": 10000000, "damp": 100, "deform": 25000, "strength": 100000},
  ["fh3r", "fax2r", "fax1r", "fax3r"]
]
```

- Keep the angle between the levers and the axis through `id2:` and `id3:` as close to `90°` as you can. Acute angles make the JBeam less stable.
- For a one-sided rotational bump stop (anisotropic support stop), set `spring`/`damp` to `0`, add `precompressionAngle` (rad), and give `spring2`/`damp2`.
- Set `"optional": true` when any of the 4 nodes are in a removable slot part.

## `breakGroup` support matrix

| JBeam element | Broken by `breakGroup`? | Triggers `breakGroup`? | Supports `breakGroupType: 1`? |
| :--- | :---: | :---: | :---: |
| Beams / Hydros / Couplers | Yes | Yes | Yes |
| Advanced Couplers | Yes | No | No |
| Torsionbars / Torsion Hydros | No* | Yes | Yes *(Type 1 = no breakGroup)* |
| Rails | No* | No | No |
| Slidenodes | No | No | No |
| Triangles / Quads | Yes | No | No |
| Flexbodies | No | No | No |
| Props | Yes *(turns invisible)* | No | No |

- `breakGroupType: 0` (default): the element both triggers the group and is broken by it.
- `breakGroupType: 1`: the element is broken by the group but never triggers it. Use this for support beams between parts.
- \*Workaround for torsionbars, torsionHydros and rails: a `breakGroup` does not break them directly. According to the docs, they break when a breakable beam between two of their consecutive nodes breaks. Slidenodes have no such workaround. A community/vault technique (the exact recipe is not in the official docs) is to add a dummy beam with zero spring and zero damp (`"breakGroupType": 1`, `"disableMeshBreaking": true`, `"disableTriangleBreaking": true`) between two consecutive nodes, in the same `breakGroup`.

## `deformGroup` and `deformationTriggerRatio`

A `deformGroup` fires when its tagged beams break or deform past `deformationTriggerRatio`. Use it to shatter glass, switch off broken **GlowMaps & Vehicle Lighting** bulbs, and make radiators and air tanks leak.

`deformationTriggerRatio` is evaluated all the time and costs CPU. Reset it with `{"deformGroup": "", "deformationTriggerRatio": ""}` right after the target beams (**Performance & Optimization Checklist**).

<!-- beamgraph:sources:start -->

---

## Sources & verification status

Checked claim by claim on 2026-12-12: 4 partly right, 12 confirmed. Anything not listed here has not been checked yet. Full table: **Verification Ledger**.

**Partly right**

- hydros factor sets proportional extension; negative flips; overrides inLimit/outLimit/inputFactor ([official docs](https://documentation.beamng.com/modding/vehicle/sections/hydros/) § factor). **Correction:** Remove inputFactor from the override list.
- breakGroup support matrix (beams/hydros/couplers yes/yes/yes; advanced couplers yes/no/no; torsionbars no*/yes/yes; rails no*/no/no; triangles yes/no/no; flexbodies no; props yes-invisible/no/no) ([official docs](https://documentation.beamng.com/modding/vehicle/sections/beams/) § breakGroup support table). **Correction:** Split Rails (No*) and Slidenodes (No, no workaround) into separate rows.
- Workaround: zero-spring/zero-damp dummy beam (breakGroupType 1, disableMeshBreaking, disableTriangleBreaking) between two consecutive nodes in the breakGroup breaks torsionbars/torsionHydros/rails ([official docs](https://documentation.beamng.com/modding/vehicle/sections/beams/) § breakGroup table footnote). **Correction:** State the documented mechanism; label the specific dummy-beam recipe as a community/vault technique.
- Leaving deformationTriggerRatio set at the end of a beams table is an error (game install: beams tables). Measured: 116 official parts end their beams table with deformationTriggerRatio still set.. **Correction:** Treat as a performance warning, not an error.

**Confirmed**

- steeringWheelLock (e.g. 450) on steering hydros ([official docs](https://documentation.beamng.com/modding/vehicle/sections/hydros/) § steeringWheelLock)
- torsionHydros nodes id1 lever, id2/id3 axis, id4 lever; limits in rad, rates in rad/s; inputSource default steering; inputCenter/inputInLimit/inputOutLimit ([official docs](https://documentation.beamng.com/modding/vehicle/sections/torsionhydros/) § Torsion Hydros)
- torsionbars: id1-id4, spring/damp/deform/strength ([official docs](https://documentation.beamng.com/modding/vehicle/sections/torsionbars/) § Torsionbars)
- Keep torsionbar lever angle close to 90 deg ([official docs](https://documentation.beamng.com/modding/vehicle/sections/torsionbars/) § Torsionbars)
- Anisotropic stop: spring/damp 0 + precompressionAngle + spring2/damp2 ([official docs](https://documentation.beamng.com/modding/vehicle/sections/torsionbars/) § spring2/damp2)
- optional:true when torsionbar nodes live in a removable part ([official docs](https://documentation.beamng.com/modding/vehicle/sections/torsionbars/) § optional)
- breakGroupType 0 = triggers and is broken; 1 = broken by group but never triggers ([official docs](https://documentation.beamng.com/modding/vehicle/sections/beams/) § breakGroupType)
- Torsionbar breakGroupType 1 = same as no breakGroup ([official docs](https://documentation.beamng.com/modding/vehicle/sections/torsionbars/) § breakGroupType)
- deformGroup fires on break or when deformation passes deformationTriggerRatio ([official docs](https://documentation.beamng.com/modding/vehicle/sections/flexbodies/) § deformGroup)
- deformationTriggerRatio is CPU-expensive; reset it after target beams ([official docs](https://documentation.beamng.com/modding/vehicle/sections/beams/) § deformationTriggerRatio)
- disableMeshBreaking / disableTriangleBreaking flags ([official docs](https://documentation.beamng.com/modding/vehicle/sections/beams/) § Optional)
- breakGroupType values 0 and 1 (game install: beams tables). Measured: breakGroupType 0 on 49,080 beams, 1 on 9,320, empty string on 151.

<!-- beamgraph:sources:end -->

---

## JBeam Anatomy & Slots

<!-- beamgraph:status:start -->
> [!success] Checked: 25 statements, last on 2026-12-12
> 18 confirmed, 7 corrected after the check. 10 of them measured in a game install. Details in **the list at the end**.
<!-- beamgraph:status:end -->

`.jbeam` files define a vehicle's physics skeleton, its modular slot hierarchy and its runtime controllers. They use a relaxed JSON syntax that allows `//` comments, optional commas, `$=` math expressions and `$=include(...)` for loading table data from CSV/XLSX.

## Scope modifiers, `$=` expressions and namespace variables

- Scope modifiers: a `{"key": value}` dictionary inside a table (`nodes`, `beams`, `triangles`, `hydros`, `torsionbars`) applies to every row below it, in the same level and below, until something overrides it. Per the docs, an un-reset scope modifier can leak into JBeam files loaded afterwards, which is why you reset it at the end of the block. Reset `group`, `breakGroup`, `breakGroupType`, `deformGroup`, `deformationTriggerRatio` and `beamPrecompression` at the end of each block.
- Expressions (`$=`) take Lua-style math without the `math.` prefix, for example `"$=clamp($var, 0, 1)"` or `"$=case($var == nil, 0.25, $var)"`. `$=include(...)` (since v0.34, replacing `includeCSV`) loads table data from CSV (or XLSX for prototyping). It does not import other `.jbeam` parts.
- Special namespace variables (v0.38+): when a slot's `variables` dictionary passes `$prefix` and `$suffix`, they are added only to strings written as `"$.name"` in child parts (for example `"$.node1"`). Plain ids stay as they are.

## Classic `slots` and newer `slots2`

You can mix `slots` and `slots2` across different `.jbeam` files of the same vehicle.

```jsonc
"slots2": [
  ["name", "allowTypes", "denyTypes", "default", "description"],
  ["my_car_frame", ["my_car_frame"], [], "my_car_frame", "Frame", {"coreSlot": true}],
  ["my_car_headlight_R_low_bulb", ["headlightBulb_halogen_55W"], [], "headlightBulb_halogen_55W", "Right Lowbeam", {
    "coreSlot": true,
    "variables": {
      "$electric": "lowhighbeam_filament",
      "$posX": -0.62, "$posY": -2.05, "$posZ": 0.68
    }
  }]
]
```

- Root part: only one part per vehicle may declare `"slotType": "main"`. This root part loads first. Drivable vehicles need a `vehicleController` in some loaded part; the docs do not require it to be in the main part. If no controller is declared at all, the game adds `dummy` by itself, which is what official props rely on (see **Slidenodes, Rails & Controllers**).
- `denyTypes` outranks `allowTypes`, but the game checks it only when a part defines `slotType` as a table. If `slotType` is a plain string, `denyTypes` is ignored.
- `nodeMove` and `nodeOffset`: `nodeMove` moves nodes the same amount in XYZ. `nodeOffset` mirrors X outward or inward from the centerline, which is how wheel track width is set. Watch out: `nodeOffset` finds a flexbody's center from `pos.x == 0`, so it does not work properly on flexbodies that have no explicit `pos` argument.
- Ordered node transforms (`1` to `9`) and gimbal lock: you can add a digit from `1` to `9` to a transform (`nodeRotate1`, `nodeMove2`, `nodeOffset3`). Lower numbers run first, and an unnumbered transform counts as `0`. With the same number the order is `nodeRotate` → `nodeOffset` → `nodeMove`. On an identical suffix, the child slot overrides the parent slot. To avoid gimbal lock, rotate only one axis per `nodeRotate` entry (for example `nodeRotate1` on X, `nodeRotate2` on Y).

## Core structural tables

- `nodes` are point masses (`["id", "posX", "posY", "posZ"]`) with `nodeWeight` (kg), collision flags, fire properties (**Energy Storage & Fire Simulation**) and `group` tags for **Flexbodies & Props Binding**.
- `beams` are spring-damper links (`["id1:", "id2:"]`) with `beamSpring`, `beamDamp`, `beamDeform`, `beamStrength` and damage groups (**Hydros, Torsionbars & Deformation**).
- `triangles` are collision faces (`coltris`) and aero faces (`["id1:", "id2:", "id3:"]`). Nodes listed counter-clockwise define the front (green) side. Point the front side outward; swap two nodes to flip a triangle. For aero and flotation triangles and for `thrusters`, see **Aerodynamics, Buoyancy & Thrusters**.
- `refNodes` are four chassis nodes that set up the vehicle's frame of reference (**RefNodes & Cameras**).

<!-- beamgraph:sources:start -->

---

## Sources & verification status

Checked claim by claim on 2026-12-12: 2 contradicted, 5 partly right, 18 confirmed. Anything not listed here has not been checked yet. Full table: **Verification Ledger**.

**Contradicted**

- $prefix and $suffix passed in slot variables apply automatically inside child parts without explicit references ([official docs](https://documentation.beamng.com/modding/vehicle/intro_jbeam/jbeamsyntax) § Namespace variables ($prefix/$suffix, 0.38)). **Correction:** $prefix/$suffix (0.38+) are only applied to strings written as "$.name"; plain ids are untouched.
- beamSpring / nodeWeight below 1,500,000 is a safe stability limit (game install: 538,528 beams whose two nodes and literal values are in the same part). Measured: Median ratio 666,722; 90th percentile 1,250,000; 99th 2,004,004; 99.9th 3,890,000; maximum 49,545,455. 27,145 official beams (5.0%) exceed 1,500,000.. **Correction:** Not a limit. Official content exceeds it routinely; treat only ratios far above the 99.9th percentile (about 3.9 million) as worth a look.

**Partly right**

- $=include('vehicles/common/engines/...') imports reusable data tables ([official docs](https://documentation.beamng.com/modding/vehicle/intro_jbeam/jbeamsyntax) § include()). **Correction:** $=include() loads CSV/XLSX table data (since 0.34); it is not a way to import other .jbeam parts.
- Exactly one part must declare slotType main and include a controller (vehicleController or dummy) ([official docs](https://documentation.beamng.com/modding/vehicle/intro_jbeam/partslotsystem/) § slotType main). **Correction:** Only one part may be slotType main; the vehicle needs a vehicleController or dummy controller somewhere in the loaded parts (location not mandated).
- Triangles: counter-clockwise winding defines outward normal; also called coltris; used for collision and aero ([official docs](https://documentation.beamng.com/modding/vehicle/sections/triangles/) § Triangles). **Correction:** Counter-clockwise node order defines the front (green) side; expose front side outward.
- Stability rule: keep sqrt(beamSpring/nodeWeight) well below 2000 Hz; beamSpring/nodeWeight < 1,500,000 (game install: content/vehicles/*.zip: 791,292 beams with literal beamSpring and both node weights resolved per vehicle; pressureWheels hubBeamSpring/hubNodeWeight (8 numeric rows)). Measured: 52,807 official beams (6.7%) exceed k/min(nodeWeight) 1.5e6; max 4.95e7. Numeric hub rows: 1.5e6 to 2.5e6 (most wheels use variables). sqrt(k/m) is rad/s, so 1.5e6 is about 195 Hz.. **Correction:** No hard numeric limit: official content routinely exceeds k/m 1.5e6. sqrt(k/m) is an angular frequency in rad/s, not Hz. Keep it qualitative: lower beamSpring/beamDamp or raise nodeWeight if a part jitters. Body text no longer states the rule.
- slots2 header is [name, allowTypes, denyTypes, default, description] (game install: 6,119 slots2 tables). Measured: 6,113 tables use exactly this header; 6 use 'type' as the first column name. 2,084 parts still use the legacy slots table [type, default, description].. **Correction:** Say the first column is normally 'name'; legacy slots tables remain common in official content.

**Confirmed**

- .jbeam uses relaxed JSON: // comments, optional commas ([official docs](https://documentation.beamng.com/modding/vehicle/intro_jbeam/jbeamsyntax) § JBeam Syntax)
- A standalone {key:value} row persists to every row below it in that section until overridden; reset group/breakGroup/etc. at block end ([official docs](https://documentation.beamng.com/modding/vehicle/intro_jbeam/jbeamsyntax) § JBeam Syntax (modifier rows))
- $= expressions use Lua math without math. prefix, e.g. $=clamp($var,0,1), $=case(...) ([official docs](https://documentation.beamng.com/modding/vehicle/intro_jbeam/jbeamsyntax) § Expressions)
- slots2 header is ["name","allowTypes","denyTypes","default","description"] with optional options dict ([official docs](https://documentation.beamng.com/modding/vehicle/sections/slots/slots2/) § Slots2 arguments)
- slots and slots2 can be mixed across different .jbeam files of one vehicle ([official docs](https://documentation.beamng.com/modding/vehicle/sections/slots/slots2/) § Slots2)
- denyTypes outranks allowTypes and is only checked when a part's slotType is a table ([official docs](https://documentation.beamng.com/modding/vehicle/sections/slots/slots2/) § denyTypes)
- nodeMove translates uniformly; nodeOffset mirrors X from centerline (wheels); nodeOffset fails on flexbodies without explicit pos ([official docs](https://documentation.beamng.com/modding/vehicle/sections/slots/slots2/) § nodeMove / nodeOffset)
- Numbered transforms 1-9: lower first, unnumbered=0, same-number order nodeRotate->nodeOffset->nodeMove, child overrides parent, one axis per nodeRotate to avoid gimbal lock ([official docs](https://documentation.beamng.com/modding/vehicle/sections/slots/slots2/) § Transform order)
- nodeWeight is in kg ([official docs](https://documentation.beamng.com/modding/vehicle/sections/nodes/) § nodeWeight)
- refNodes are four chassis nodes establishing the vehicle frame ([official docs](https://documentation.beamng.com/modding/vehicle/sections/refnodes/) § Refnodes)
- Physics solver runs at 2000 Hz ([official docs](https://documentation.beamng.com/beamng_tech/tools/cosimulationeditor/tight_coupling/) § Tight Coupling)
- No zero-length beams (game install: lua/vehicle/jbeam/stage2.lua (beam push to physics checks)). Measured: Loader warns 'zero size beam between nodes' when both nodes share a position, and errors and disables a beam with the same node at both ends. Rule is backed by game code.
- Official .jbeam files are relaxed JSON and cannot be read by a strict JSON parser (game install: content/vehicles/*.zip, all 5,294 .jbeam files). Measured: 5,282 of 5,294 official .jbeam files fail strict JSON parsing; all 5,294 parse with a tolerant parser (comments, optional commas).
- Every JBeam part declares a slotType (game install: all 21,336 parts in content/vehicles). Measured: 0 of 21,336 official parts lack slotType.
- Node ids can be built when the vehicle loads (game install: vehicles/common and trailer/cargo parts). Measured: Official parts define nodes with ids such as "$='seatGeneric1l_'..$seatID" and "$.03", where the game puts a prefix in place of "$." (other parts then refer to them as e.g. log1_03). A static check must accept these shapes.
- Parts may reference nodes defined in other parts, in vehicles/common or in another vehicle folder; {"optional":true} marks beams whose nodes may be absent (game install: lint-vanilla over all 125 vehicle folders). Measured: Checked part by part, the four vehicles sampled first produced 6,822 'missing node' findings. Resolving against the whole vehicle folder plus vehicles/common, honouring optional and dynamic ids, leaves 6 unresolved references in 3 vehicles (e.g. a misspelt 'cg4;' in the ATV roll cage); a further set resolve only against another official vehicle folder.
- Strings written as "$.name" get $prefix and $suffix (game install: lua/common/jbeam/variables.lua). Measured: A value starting with "$." is replaced by the $prefix variable + the rest of the string + the $suffix variable.
- $=include() replaced includeCSV (game install: vehicle JBeam files). Measured: include( occurs 60 times in official JBeam; includeCSV does not occur.

<!-- beamgraph:sources:end -->

---

## JBeam components (cross-part data)

<!-- beamgraph:status:start -->
> [!success] Checked: 9 statements, last on 2026-12-19
> 7 confirmed, 2 corrected after the check. Details in **the list at the end**.
<!-- beamgraph:status:end -->

`components` is a generic key-value store written in JSON dictionary syntax. It extends or overwrites JBeam data, and its main job is to keep parts that the player picks independently compatible with each other. The docs list it as supported from game version 0.32.

## Reading a component

You read components inside expressions with `$components`. Dots reach nested keys:

- `"$= $components.cameras.MyDefault"`
- `$components.parentComponent.childComponent`

## Extending and overriding

A later part can add keys to a component that an earlier part defined, or overwrite existing ones. Keys it does not mention stay as they were. In the docs example the main part defines `wheels.FL` with a `diameter`. A sub-part then changes `FL.diameter`, adds a new key next to it and adds a whole `wheels.RR` entry.

```jsonc
// main part
"components": {
  "rimData": {"FL": {"width": 0.20}, "FR": {"width": 0.20}}
}

// sub-part chosen later
"components": {
  "rimData": {"FL": {"width": 0.24}, "RL": {"width": 0.26}}
}
// result: FL.width 0.24, FR.width 0.20, RL.width 0.26
```

## Where components can go

- As a value in a table, for example a node coordinate.
- As a modifier value: `{"collision": "$= $components.collisionEnabled"}`.
- As a whole table row, for example a full node row stored in a component and placed in `nodes`.
- Inside another component that is used as a table row.

## Expressions

Components work in arithmetic, such as `"$= $components.posZ + 0.20"` or a nested `pos.X` times 2. The docs say vec3, quat and `concat` operations also work on nested components. The page only shows a `concat` example.

## Electrics inside components

A component can hold an `electrics` block with `customValues` and `smoothers`. The game reads it like a normal electrics section. Because components merge deeply, a different part can add custom values or smoothers this way. See **Vehicle Lua (vlua) & Electrics** for what electrics values are.

## Official patterns from the docs

- Frame end nodes. Each frame variant of the semi truck stores its own end node names in a component called `frontFrameEndNodes` (keys like `lastTopRight`). The dump upfit's beams read them with `$=$components.frontFrameEndNodes.lastTopRight`, so the same upfit attaches to whichever frame is fitted.
- Dually offsets. The wheel stores `offsetInner` and `offsetOuter` in a component, and the tire flexbody position reads them (see **Flexbodies & Props Binding** and **Pressure Wheels & Hubs**). The docs' wheel example names the component `dualyOffsets_R`, while their tire example reads `dualyOffsets_RR`. That mismatch is in the docs.
- Driveshaft variants. The Gavril T-Series driveshaft depends on the frame, the rear axle position and the transmission position. Its props take mesh names from components, and each prop has a `disable` expression that tests something like `$components.driveshaft_R_tridem.enable == nil`. The parts that need a given variant set `"enable": true` in that component, so only the matching prop stays visible.

<!-- beamgraph:sources:start -->

---

## Sources & verification status

Checked claim by claim on 2026-12-19: 2 partly right, 7 confirmed. Anything not listed here has not been checked yet. Full table: **Verification Ledger**.

**Partly right**

- Components work in arithmetic; vec3, quat and concat are said to work, only concat is shown. ([official docs](https://documentation.beamng.com/modding/vehicle/sections/components/) § Expressions). **Correction:** Report implied vec3/quat examples; page only states support and shows concat.
- Wheel stores dually offsets that the tire flexbody reads; docs name it dualyOffsets_R in one place and dualyOffsets_RR in the other. ([official docs](https://documentation.beamng.com/modding/vehicle/sections/components/) § Basic examples). **Correction:** Report did not mention the R/RR name mismatch on the page.

**Confirmed**

- components is a key-value store in JSON dict syntax that extends or overwrites JBeam data, for compatibility of independently chosen parts; supported from 0.32. ([official docs](https://documentation.beamng.com/modding/vehicle/sections/components/) § Components)
- Components are read in expressions as $components.<name>, dots for nested keys. ([official docs](https://documentation.beamng.com/modding/vehicle/sections/components/) § Usage; Expressions)
- A later part can add or overwrite component keys; unmentioned keys are kept (FL.diameter changed, RR added). ([official docs](https://documentation.beamng.com/modding/vehicle/sections/components/) § Extending and overriding)
- Components can be used as table values, modifier values, whole table rows and inside other row components. ([official docs](https://documentation.beamng.com/modding/vehicle/sections/components/) § Scope)
- A component can carry an electrics block (customValues, smoothers) read as a normal electrics section, mergeable from other parts. ([official docs](https://documentation.beamng.com/modding/vehicle/sections/components/) § Electrics section)
- Semi frame variants store end node names in frontFrameEndNodes; the dump upfit beams read them. ([official docs](https://documentation.beamng.com/modding/vehicle/sections/components/) § Basic examples)
- T-Series driveshaft props take mesh names from components and use disable expressions testing .enable == nil; other parts set enable true. ([official docs](https://documentation.beamng.com/modding/vehicle/sections/components/) § Advanced example)

<!-- beamgraph:sources:end -->

---

## Occupant Slots & Split-Screen

<!-- beamgraph:status:start -->
> [!success] Checked: 16 statements, last on 2026-12-19
> 11 confirmed, 5 corrected after the check. 4 of them measured in a game install. Details in **the list at the end**.
<!-- beamgraph:status:end -->

BeamNG.drive v0.40 added the occupant system. It puts physical driver and passenger characters (or test dummies, up to 6 seats per vehicle) into the seats. Local split-screen multiplayer, interior camera alignment, appearance sync with walking mode and occupant mass distribution all depend on it. Modders do not write an `occupantSlots` section: that is an advanced internal section of the default `occupant_generic` part in `vehicles/common/passengers`. Instead, add one `seat_occupant` `slots2` row per seat, plus `"occupantSystem": {"enabled": true, "version": 1}`.

## How it connects

- Incoming, body and frame slots (v0.40.4+): from v0.40.4 on, vanilla vehicles define the `occupantSystem` section in the frame or body JBeam instead of the main JBeam, so that fewer old mods become unusable. The occupant docs page is dated before v0.40.4 and still says main. No source states a strict "never main" rule.
- Incoming, **Triggers2 & Interaction Maps**: hovering over a seat highlights `$TriggerHighlightMesh`, and clicking puts an occupant in or takes them out through `triggerEventLinks2`.
- Outgoing, **Couplers & Cargo Storage**: occupant weight is simulated through `cargoStorage` with `"cargoTypes": ["passenger"]` and a `groupId` named `[seatId]Occupant` (for example `FLOccupant`, `89 kg` by default).

## Required seat slot variables

In the seat part's `slots2`, add a `seat_occupant` slot (default part `occupant_generic`). Pass it a position (`nodeMove`), a rotation (`nodeRotate1`), a unique seat ID, the highlight mesh and 7 seat-attachment nodes. In the docs example, `$isDriver` is not on this row. It sits on the row of the parent part that holds the driver seat part:

```jsonc
// Parent part: the slot that holds the driver seat part
["my_car_seat_FL", ["my_car_seat_FL"], [], "my_car_seat_FL", "Driver Seat", {"variables": {"$isDriver": "LHD"}}]
```

```jsonc
// Seat part
"slots2": [
  ["name", "allowTypes", "denyTypes", "default", "description"],
  ["seat_occupant_FL", ["seat_occupant"], [], "occupant_generic", "Front Left Seat Occupant", {
    "coreSlot": true,
    "nodeMove": {"x": 0.305, "y": -0.055, "z": 0.6},
    "nodeRotate1": {"x": -21, "y": 0, "z": 0},
    "variables": {
      "$seatID": "FL",
      "$TriggerHighlightMesh": "my_car_seat_FL",
      "$occupant_camPitch": 21,
      "$occupantDragCoef": 1,
      "$seatAttachmentStrength": "FLT_MAX",
      "$occupant_attachnodeFL": "sFL1l",
      "$occupant_attachnodeFR": "sFL1r",
      "$occupant_attachnodeRL": "sFL2l",
      "$occupant_attachnodeRR": "sFL2r",
      "$occupant_attachnodeTL": "sFL3l",
      "$occupant_attachnodeTR": "sFL3r",
      "$occupant_attachnodeRigifier": "sFL_rig"
    }
  }]
]
```

- Enclosed and open-top vehicles: in an enclosed cabin, use `$occupantDragCoef: 1` and `$seatAttachmentStrength: "FLT_MAX"`. On open-top karts, buggies and convertibles, raise the drag (default `50`) and lower the attachment strength (default `150000`).
- Position: the docs do not say which point of the occupant `nodeMove` places. Set position and rotation in-game so that the occupant's nodes do not collide with the seat's triangles.
- Camera pitch and exit overrides: set `$occupant_camPitch` to the negative of `nodeRotate1` on the X axis (confirmed in the occupant docs, see **RefNodes & Cameras**). Set `$seatSide`, `$seatExitSide`, `$rightHandDoor`, `$seatExitNode` or `$occupant_camNodeRef` only if automatic detection fails.

## Common pitfalls

- The vehicle will not drive from the occupant camera (v0.40+): the seat slot is missing driver-seat metadata. Set `"$isDriver": "LHD"` or `"RHD"` in the variables of the parent driver-seat slot; the docs say that without it the vehicle cannot be driven from the occupant camera. The game Lua (0.40.6.0) explains both symptoms: a seat gets the "driver" permission only when `$isDriver` marks it, every other seat gets "passenger", and driving input is blocked while the player sits in a "passenger" seat. When no seat is marked as driver, the game looks for a seat with ID `FL` (or `FR` for right-hand drive) and otherwise picks the nearest free seat, which can be a passenger seat. Copy a vanilla `v0.40.4+` body/interior driver-seat `slots2` entry.
- The occupant docs list these pitfalls: seat attachment too weak (the seat shakes), the added occupant weight, the vehicle pulling to one side, and occupant nodes fighting the seat triangles.
- Duplicate seats do not make a car unstable. Reusing one seat part in the driver and passenger slots is normal: measured on game 0.40.6.0, 71 of 1,767 official `.pc` files put the same seat part (for example one vintage or race seat, or `occupant_generic`) in both seat slots. Two seats with the same `$seatID` are a real problem, though. In a test on game 0.41.0.0, a Covet whose front-right seat was set to `$seatID` "FL" stood as still as the default car for 30 s, but it had three occupant slots instead of four, and the FL slot's default permission was passenger instead of driver: the merged slot took the later seat's settings. Nothing was logged; the loader's "Duplicate occupant slot id" error did not fire, because the slots merged before that check. Give every seat its own `$seatID`.

<!-- beamgraph:sources:start -->

---

## Sources & verification status

Checked claim by claim on 2026-12-12: 3 contradicted, 2 partly right, 11 confirmed. Anything not listed here has not been checked yet. Full table: **Verification Ledger**.

**Contradicted**

- Mods author an 'occupantSlots' section (and AGENTS: 'mount occupantSlots in body/frame JBeam') ([official docs](https://documentation.beamng.com/modding/vehicle/sections/occupantslots/) § Advanced: occupantSlots). **Correction:** Modders add a slots2 row allowTypes ["seat_occupant"] default "occupant_generic" per seat, plus "occupantSystem":{"enabled":true,"version":1}. Never write occupantSlots.
- Example slots2 row uses allowTypes ["occupant_seat_FL"], default "occupant_seat_FL" ([official docs](https://documentation.beamng.com/modding/vehicle/sections/occupantslots/) § Example). **Correction:** Use allowTypes ["seat_occupant"] and default part "occupant_generic".
- Pitfall: duplicate driver and passenger seat parts in .pc cause spawn instability (game install: In-game test, covet on gridmap_v2, game 0.41.0.0, 2026-12-19). Measured: A copy of the Covet's default front-right seat part with $seatID set to FL, in the default config, next to the default config. Both cars stood 30 s without moving (0 m, under 0.001 m/s); no warning or error was logged. With the duplicate, the car had three occupant slots instead of four (FL, RL, RR), and the FL slot's default permission was passenger instead of driver. Game Lua (occupantSlots.lua) has a 'Duplicate occupant slot id' error, but it was not logged: the two slots merged before that check.. **Correction:** Duplicate seats do not make a car unstable (game 0.41). Two seats with the same $seatID merge into one occupant slot without a log line; in the test the merged slot took the later seat's settings and its default permission became passenger. Reusing one seat part in driver and passenger slots is normal in official configs.

**Partly right**

- v0.40.4: occupant definitions live in body/frame JBeam, never root main, so pre-0.40 mods stay compatible ([patch notes](https://beamng.com/game/news/patch/beamng-drive-v0-40-4) § Occupants). **Correction:** What moved is the occupantSystem section (vanilla now puts it in frame/body). 'Never main' is not stated. Linter should look for occupantSystem, not occupantSlots.
- Driver-seat requirement / vehicle refuses to drive without driver metadata ([official docs](https://documentation.beamng.com/modding/vehicle/sections/occupantslots/) § Driver seat). **Correction:** Add $isDriver: "LHD"\|"RHD" on the driver seat slot variables.

**Confirmed**

- Occupant system introduced in v0.40 ([patch notes](https://beamng.com/game/news/patch/beamng-drive-v0-40/) § Walking Mode / modding notes)
- Max 6 seats with occupants per vehicle ([official docs](https://documentation.beamng.com/modding/vehicle/sections/occupantslots/) § Limitations)
- Required seat slot variables: $seatID, $TriggerHighlightMesh, $occupant_camPitch, $occupantDragCoef, $seatAttachmentStrength, 6 attachnodes + Rigifier ([official docs](https://documentation.beamng.com/modding/vehicle/sections/occupantslots/) § Required arguments)
- Enclosed: drag 1 & FLT_MAX; open-top defaults drag 50, strength 150000 ([official docs](https://documentation.beamng.com/modding/vehicle/sections/occupantslots/) § Required arguments)
- Optional overrides $seatSide, $seatExitSide, $rightHandDoor, $seatExitNode, $occupant_camNodeRef ([official docs](https://documentation.beamng.com/modding/vehicle/sections/occupantslots/) § Optional arguments)
- Occupant weight via cargoStorage passenger, groupId [seatId]Occupant, 89 kg ([official docs](https://documentation.beamng.com/modding/vehicle/sections/occupantslots/) § Weight)
- Hover highlights $TriggerHighlightMesh; click seats/unseats via triggerEventLinks2 ([official docs](https://documentation.beamng.com/modding/vehicle/sections/occupantslots/) § Default occupant)
- Split-screen in v0.40 ([patch notes](https://beamng.com/game/news/patch/beamng-drive-v0-40/) § Split-screen)
- Mods do not author occupantSlots; vehicles declare occupantSystem (game install: vehicles/common/passengers/occupant_generic.jbeam). Measured: occupantSlots appears in exactly 1 official part (occupant_generic in common.zip); occupantSystem appears in 98 parts.
- Seat variables for occupants (game install: vehicle JBeam files). Measured: $TriggerHighlightMesh (370 uses), $occupantDragCoef (377), $occupant_camPitch (391), $seatAttachmentStrength (316), $seatID (1,436), $occupant_attachnode* (2,600), $isDriver (136), seat_occupant (765), occupant_generic (231), $occupant_camNodeRef (15).
- Two seats with the same $seatID merge into one occupant slot without a log line, the merged slot takes the later seat's settings, and the car stays stable (game install: In-game test, covet on gridmap_v2, game 0.41.0.0, 2026-12-19). Measured: Covet default config with a copy of the front-right seat part set to $seatID FL: occupant slots FL, RL, RR (default: FL, FR, RL, RR); FL default permission passenger (default: driver); no warning or error in the log; 0 m moved and under 0.001 m/s after 30 s, like the default car.

<!-- beamgraph:sources:end -->

---

## Powertrain Architecture

<!-- beamgraph:status:start -->
> [!success] Checked: 14 statements, last on 2026-12-12
> 12 confirmed, 2 corrected after the check. 7 of them measured in a game install. Details in **the list at the end**.
<!-- beamgraph:status:end -->

BeamNG simulates a drivetrain as a directed tree of devices that pass torque along. The tree is declared in JBeam `"powertrain"` tables, and Lua modules in `lua/vehicle/powertrain/` run it.

## Tree wiring example (engine → clutch → gearbox → diff → wheels)

Every row declares `["type", "name", "inputName", "inputIndex"]`. Devices that split torque, such as differentials, have an output `1` and an output `2`:

```jsonc
// Engine part
"powertrain": [
  ["type", "name", "inputName", "inputIndex"],
  ["combustionEngine", "mainEngine", "dummy", 0]
],

// Transmission part
"powertrain": [
  ["type", "name", "inputName", "inputIndex"],
  ["frictionClutch", "clutch", "mainEngine", 1],
  ["manualGearbox", "gearbox", "clutch", 1]
],

// Rear differential part
"powertrain": [
  ["type", "name", "inputName", "inputIndex"],
  ["shaft", "driveshaft", "gearbox", 1, {"breakTriggerBeam": "driveshaft", "electricsName": "driveshaft"}],
  ["differential", "differential_R", "driveshaft", 1, {
    "diffType": "lsd",
    "gearRatio": 3.73,
    "diffTorqueSplit": 0.5,      // share of torque sent to output 1 (game default 0.5); mainly changed on centre diffs
    "lsdPreload": 100,
    "lsdLockCoef": 0.15,
    "lsdRevLockCoef": 0.10
  }]
],

// Half-shafts terminating at pressureWheels
"powertrain": [
  ["type", "name", "inputName", "inputIndex"],
  ["shaft", "wheelaxleRL", "differential_R", 1, {"connectedWheel": "RL", "breakTriggerBeam": "axle_RL"}],
  ["shaft", "wheelaxleRR", "differential_R", 2, {"connectedWheel": "RR", "breakTriggerBeam": "axle_RR"}]
]
```

## Core device types

| `type` | Role | Companion JBeam block |
| :--- | :--- | :--- |
| `combustionEngine` / `electricMotor` | Root torque source (`inputName: "dummy"`, `inputIndex: 0`). | `"mainEngine"` (torque table, idle/max RPM, thermals, energyStorage link, **Engine & Exhaust Audio (soundConfig)**). |
| `frictionClutch` / `torqueConverter` | Couples the engine to the gearbox. | `"clutch"` / `"torqueConverter"`. |
| `manualGearbox` / `automaticGearbox` / `dctGearbox` / `sequentialGearbox` / `cvtGearbox` | Multiplies torque by the gear ratio (`gearRatios: [-3.5, 0, 3.8, ...]`). | `"gearbox"` + `"vehicleController"`. |
| `differential` / `rangeBox` / `splitShaft` | `differential` splits torque across outputs `1` and `2`. `rangeBox` is the device the official 4WD controller docs refer to; no source says how its outputs are numbered. For `diffType`, `lua/vehicle/powertrain/differential.lua` (game 0.41.0.0) accepts `open` (the default), `lsd`, `viscous`, `locked`, `dually` (locked, for dual rear wheels) and `activeLock`, and logs an error for anything else; a list of modes lets the driver switch between them. No docs page lists them. The same file reads `lsdPreload`, `lsdLockCoef`, `lsdRevLockCoef`, `gearRatio` and `diffTorqueSplit`. There is no `transferCase` device: the 31 modules in `lua/vehicle/powertrain/` of game 0.40.6.0 do not include one. | Inline dictionary or named block. |
| `shaft` | Connects parts across JBeam slots and ends at the wheel hubs through `"connectedWheel"`. | Supports `"breakTriggerBeam"` and `"electricsName"`; `shaft.lua` reads both (game 0.40.6.0). `electricsName` publishes the shaft's visual rotation angle to `electrics.values` under that name. Official vehicles set them inline on shaft rows: `breakTriggerBeam` 622 times in 45 vehicles, `electricsName` 198 times in 41 vehicles. |

## Connections to other systems

- **Energy Storage & Fire Simulation**: `"mainEngine"` refers to `"energyStorage": "mainTank"`. EVs refer to a battery storage instead: the `electricMotor` block's `"energyStorage"` names an `electricBattery` storage device. Every official motor uses the name `"mainBattery"` (10 motor blocks in 3 vehicles, measured on game 0.40.6.0). The name is a convention; it only has to match the battery device's name. EVs also need `"shiftLogicName": "electricMotor"` in `vehicleController` (official).
- **Pressure Wheels & Hubs**: the last shafts in the tree match the exact wheel `name` (`"FL"`, `"FR"`, `"RL"`, `"RR"`) through `"connectedWheel"`.
- **Hydros, Torsionbars & Deformation**: `"breakTriggerBeam"` cuts torque delivery when a named suspension or axle beam snaps, and `"deformGroups"` triggers engine and radiator damage.
- **Vehicle Lua (vlua) & Electrics**: the powertrain publishes documented keys such as `gear`, `gearIndex`, `wheelspeed`, `rpmTacho`, `boost` and the `oil` warning flag to `electrics.values`. `rpm`, `watertemp` and `oiltemp` are not in the official electrics list, but `vehicleController.lua` writes them in game 0.40.6.0 and 0.41.0.0 (measured; see **Slidenodes, Rails & Controllers**).

<!-- beamgraph:sources:start -->

---

## Sources & verification status

Checked claim by claim on 2026-12-12: 2 partly right, 12 confirmed. Anything not listed here has not been checked yet. Full table: **Verification Ledger**.

**Partly right**

- Device types dctGearbox, sequentialGearbox, cvtGearbox, transferCase, rangeBox and electricMotor exist ([official docs](https://documentation.beamng.com/modding/vehicle/vehicle_system/controller/main/vehiclecontroller/) § Shift Logic subpages). **Correction:** Keep gearbox/electricMotor/rangeBox names. transferCase does not exist: the 31 modules in lua/vehicle/powertrain/ of game 0.40.6.0 include no transferCase device (G-install-016, F-install-008).
- Powertrain publishes rpm, gear, gearIndex, wheelspeed, turboBoost and fluid temps to electrics.values ([official docs](https://documentation.beamng.com/modding/vehicle/vehicle_system/electrics/)). **Correction:** rpm, watertemp and oiltemp are not in the official electrics list, but vehicleController.lua writes them in game 0.40.6.0 (measured; see Slidenodes, Rails & Controllers). Documented names: rpmTacho, boost, oil (warning flag).

**Confirmed**

- powertrain table header is ["type","name","inputName","inputIndex"] ([BeamNG staff (forum)](https://www.beamng.com/goto/post?id=1437593))
- Root engine row is ["combustionEngine","mainEngine","dummy",0] ([BeamNG staff (forum)](https://www.beamng.com/posts/533966))
- Differential outputs are inputIndex 1 and 2; half-shafts use {"connectedWheel":"RL"/"RR"} matching pressureWheel names ([BeamNG staff (forum)](https://www.beamng.com/goto/post?id=1437593))
- Device types frictionClutch, torqueConverter, manualGearbox, automaticGearbox, shaft, differential exist ([BeamNG staff (forum)](https://www.beamng.com/goto/post?id=1437593))
- Powertrain devices are Lua modules in lua/vehicle/powertrain/ (game install: lua/vehicle/powertrain/ listed: 31 .lua device modules (combustionEngine, manualGearbox, supercharger, turbocharger, etc.)). Measured: Folder exists with 31 device modules.
- diffType values: open, lsd, locked, viscous (game install: lua/vehicle/powertrain/differential.lua). Measured: Game 0.41.0.0 differential.lua selects a torque update for diffType open (default), lsd, viscous, locked, dually (locked, used for dual rear wheels) and activeLock, and logs 'Found unknown differential type' for anything else. diffType may also be a list of modes the driver can switch between.
- LSD keys lsdPreload, lsdLockCoef, lsdRevLockCoef, gearRatio, diffTorqueSplit (game install: lua/vehicle/powertrain/differential.lua). Measured: Game 0.41.0.0 differential.lua reads lsdPreload, lsdLockCoef, lsdRevLockCoef and gearRatio, and diffTorqueSplit (default 0.5): output 1 gets diffTorqueSplit of the torque and output 2 the rest. Community configs use it mainly on centre differentials (forum post 1694896).
- shaft supports "breakTriggerBeam" and "electricsName" (game install: lua/vehicle/powertrain/shaft.lua, lua/vehicle/powertrain.lua; content/vehicles/*.zip shaft rows in powertrain sections). Measured: shaft.lua reads jbeamData.breakTriggerBeam and electricsName; powertrain.lua maps break beams to devices and writes the visual shaft angle to electrics under electricsName. Official shaft rows: breakTriggerBeam 622x/45 vehicles, electricsName 198x/41.
- mainEngine references "energyStorage": "mainTank" ([community](https://www.beamng.com/goto/post?id=535501))
- EVs reference "mainBattery" from the motor (game install: content/vehicles/*.zip: electricMotor device config blocks, energyStorage values; lua/vehicle/powertrain/electricMotor.lua). Measured: All 10 official electricMotor blocks (3 vehicles) set energyStorage to mainBattery. electricMotor.lua looks storage up by that name, so it is a naming convention matching the electricBattery device.
- powertrain header is [type, name, inputName, inputIndex]; device type names (game install: 1,184 powertrain tables). Measured: All 1,184 tables use this header. Device types in use: shaft, differential, torsionReactor, combustionEngine, frictionClutch, manualGearbox, torqueConverter, automaticGearbox, electricMotor, rangeBox, hydraulicPump, sequentialGearbox, splitShaft, linearActuator, dctGearbox, cvtGearbox, compressor, centrifugalClutch, hydrodynamicRetarder, multiShaft, hydraulicAccumulator, electricServo.
- Powertrain device types (game install: lua/vehicle/powertrain/*.lua (31 files)). Measured: Device modules shipped: automaticGearbox, centrifugalClutch, combustionEngine, compressor, cvtGearbox, dctGearbox, differential, electricMotor, electricServo, electricWinch, frictionClutch, genericTorqueProvider, hydraulicAccumulator, hydraulicCylinder, hydraulicPump, hydraulicWinch, hydrodynamicRetarder, linearActuator, manualGearbox, multiShaft, rangeBox, sequentialGearbox, shaft, splitShaft, torqueConverter, torsionReactor, viscousClutch (plus combustionEngineThermals, nitrousOxideInjection, supercharger, turbocharger helpers). There is no transferCase device.

<!-- beamgraph:sources:end -->

---

## Pressure Wheels & Hubs

<!-- beamgraph:status:start -->
> [!success] Checked: 17 statements, last on 2026-12-12
> 7 confirmed, 10 corrected after the check. 3 of them measured in a game install. Details in **the list at the end**.
<!-- beamgraph:status:end -->

`pressureWheels` generates a soft-body rim and pneumatic tire at load time (nodes, rim/hub beams, sidewall/tread beams and collision triangles) around an axle pair of suspension nodes (`node1:` and `node2:`).

## Structural wiring example

```jsonc
"pressureWheels": [
  ["name", "hubGroup", "group", "node1:", "node2:", "nodeS", "nodeArm:", "wheelDir"],
  {"enableTireLbeams": true},
  {"numRays": 16},
  {"pressurePSI": 32},
  {"radius": 0.33, "hubRadius": 0.22},
  {"tireWidth": 0.225, "hubWidth": 0.205, "wheelOffset": 0.0},
  // Tire compound & Stribeck transition (multiplies groundmodel friction)
  {"softnessCoef": 0.75, "treadCoef": 0.7, "stribeckVelMult": 5.5, "stribeckExponent": 1.6},
  // Keep hub springs as stiff as stable; keep hub damp < 10
  {"hubTreadBeamSpring": 901000, "hubTreadBeamDamp": 10},
  {"hubPeripheryBeamSpring": 901000, "hubPeripheryBeamDamp": 10},
  {"hubSideBeamSpring": 901000, "hubSideBeamDamp": 10},
  {"enableTireSideReinfBeams": true},
  // Wheel name "RL" binds to powertrain shaft connectedWheel
  ["RL", "wheelhub_RL", "tire_RL", "rw1rr", "rw1r", 9999, "rx2r", -1]
]
```

## Physics rules and ranges

- `numRays` is the number of spokes per wheel side. Keep it between `10` (small or basic wheels) and `20` (smoothest); most vanilla cars use `16`. Higher counts mainly smooth rolling below `10 km/h`, cost CPU, and can make the tire expand more at high speed (docs).
  - The docs say the count must be even on the assembled wheel. Official hub and brake parts still contain odd values such as `3` and `5`, because per-part values are merged when the wheel is assembled.
  - In the game's wheel builder, an odd count only stops hubcaps from being generated. The default is `10`, and `0` skips the wheel.
- Typical real-world `pressurePSI` ranges:
  - Road car: `25–35 PSI` | Racing slick: `22–27 PSI`
  - Light truck: `30–50 PSI` | Rock crawler: `5–15 PSI`
  - Heavy truck: `50–100 PSI` | Aircraft: `100+ PSI`
- Hub beams: make `hubTreadBeamSpring`, `hubPeripheryBeamSpring` and `hubSideBeamSpring` as stiff as stays stable, so the rim does not flex or expand at high speed. Keep their damping low (`< 10`).
- Center node rigidifier (`hubcapWidth`): do not set `hubcapWidth` to `0`, because the center node works as a rigidifier. `0.06` is a common value. A positive value moves the center node inside the wheel, a negative one moves it outside. The docs describe `hubcapWidth` as the offset of the center node from the outside rim of the hubcap. `hubcapOffset` is a separate key that the docs describe as the hubcap's offset from the wheel face (default `0`); official parts in game 0.40.6.0 use each key 114 times.
- Friction and groundmodels: the tire friction parameters multiply the active surface's static/sliding friction and its `stribeckVelocity` from **Terrain Materials & Groundmodels**. On the wheel, the argument list in the docs names the key `stribeckVelMult` (a multiplier). The page is inconsistent, so check vanilla files. A larger Stribeck velocity gives a slower breakaway transition. `stribeckExponent` (default `1.75`) shapes the top and bottom of the bell curve.
- Rim support when deflated (v0.38+): `enableTireSupportBeams` (new in v0.38, default `false`, opt-in) adds support beams from the wheel center to the tire nodes. They keep deflated rubber away from the rim, which helps on very thick tires.

## Performance flags (see **Performance & Optimization Checklist**)

`triangleCollision`, `hubSide1TriangleCollision` and `hubSide2TriangleCollision` default to `false`, and `selfCollision` is usually `false`. Leave them off unless you need them:

- `triangleCollision`: only for oversized off-road or monster tires that are meant to climb over vehicles.
- `hubSide1TriangleCollision` / `hubSide2TriangleCollision`: keep them off on shielded inner dually hubs.
- `selfCollision`: keep it off on multi-axle trailers where tire-to-frame self-collision is not needed.

<!-- beamgraph:sources:start -->

---

## Sources & verification status

Checked claim by claim on 2026-12-12: 1 contradicted, 9 partly right, 7 confirmed. Anything not listed here has not been checked yet. Full table: **Verification Ledger**.

**Contradicted**

- enableTireSideSupportBeams key ([official docs](https://documentation.beamng.com/modding/vehicle/sections/wheels/) § Optional arguments). **Correction:** Replace with enableTireSideReinfBeams or enableTireSupportBeams as intended.

**Partly right**

- numRays must be an even integer, 10-20, vanilla 16 ([official docs](https://documentation.beamng.com/modding/vehicle/sections/wheels/) § numRays). **Correction:** Even numRays is needed for hubcaps on the assembled wheel; 10-20 with 16 typical. Official hub and brake parts carry odd placeholder values (3, 5): leave those alone (BG-JBEAM-016).
- Higher numRays smooth rolling mainly <10 km/h but reduce high-speed stability ([official docs](https://documentation.beamng.com/modding/vehicle/sections/wheels/) § numRays). **Correction:** The docs say more rays smooth rolling (mostly below 10 km/h), cost CPU and can make the tire expand more at high speed. They state no stability limit.
- Centre-node rigidifier offset must be non-zero, 0.06 standard; positive inside, negative outside ([official docs](https://documentation.beamng.com/modding/vehicle/sections/wheels/) § hubcapWidth). **Correction:** Name the key: hubcapWidth (docs: offset of the center node from the outside rim of the hubcap). hubcapOffset is a separate real key (docs: hubcap offset from the wheel face, default 0; 114 uses in game 0.40.6.0, F-install-006), so lint_mod.py's hubcapOffset default is not a non-existent key.
- Tire friction params are multipliers of groundmodel friction; stribeckVelocity softens breakaway; stribeckExponent shapes curve ([official docs](https://documentation.beamng.com/modding/vehicle/sections/wheels/) § Friction). **Correction:** Use stribeckVelMult as the key name (multiplier) per argument list; verify in vanilla files.
- Rim deflation support (v0.38+): vanilla tires include precompressed support beams from wheel centre to tire nodes ([official docs](https://documentation.beamng.com/modding/vehicle/sections/wheels/) § enableTireSupportBeams). **Correction:** Name the key enableTireSupportBeams (0.38, default false, opt-in).
- triangleCollision / hubSide1/2TriangleCollision / selfCollision performance flags ([official docs](https://documentation.beamng.com/modding/vehicle/sections/wheels/) § Optional arguments). **Correction:** Say these default to false; leave off unless needed.
- Wheel name (e.g. RL) binds to powertrain connectedWheel ([official docs](https://documentation.beamng.com/modding/vehicle/sections/wheels/) § name)
- numRays must be an even integer (game install: pressureWheels tables incl. modifier rows (2,025 numRays settings)). Measured: Most settings are even (16: 1,611; 10: 156; 20: 106; 18, 12, 14, 8, 24, 0 also occur) but odd values exist in official hub and brake parts (5: 65 settings, 3: 2 settings), and 21 settings are $= expressions. These per-part values are merged with wheel and tire parts when the vehicle is assembled.. **Correction:** Apply the even rule to the final assembled wheel, not to every part; do not flag hub/brake parts for an odd numRays.
- numRays must be even (game install: lua/common/jbeam/sections/wheelTypes/hubWheels.lua, sections/wheels.lua). Measured: The game's wheel builder defaults numRays to 10, skips a wheel whose numRays is 0, and only requires an even count for generating hubcaps (enableHubcaps is ignored when the count is odd).. **Correction:** Even is needed for hubcaps and advised by the docs; an odd count does not stop the wheel from being built.

**Confirmed**

- pressureWheels header [name, hubGroup, group, node1:, node2:, nodeS, nodeArm:, wheelDir] ([official docs](https://documentation.beamng.com/modding/vehicle/sections/wheels/) § Pressure Wheels)
- pressurePSI real-world ranges (road 25-35, slick 22-27, light truck 30-50, crawler 5-15, heavy 50-100, aircraft 100+) ([official docs](https://documentation.beamng.com/modding/vehicle/sections/wheels/) § pressurePSI)
- Hub beams as stiff as stable; hub damping < 10 ([official docs](https://documentation.beamng.com/modding/vehicle/sections/wheels/) § hub beams)
- softnessCoef and treadCoef semantics (example 0.75/0.7) ([official docs](https://documentation.beamng.com/modding/vehicle/sections/wheels/) § softnessCoef/treadCoef)
- enableTireLbeams adds L-beams ([official docs](https://documentation.beamng.com/modding/vehicle/sections/wheels/) § enableTireLbeams)
- nodeS 9999 disables; wheelDir; nodeArm ([official docs](https://documentation.beamng.com/modding/vehicle/sections/wheels/) § Required arguments)
- Wheel keys: enableTireSideSupportBeams does not exist; hubcapWidth vs hubcapOffset (game install: pressureWheels tables). Measured: enableTireSideSupportBeams: 0 uses. enableTireSideReinfBeams: 1,366; enableTireLbeams: 1,510; enableTireSupportBeams: 4; stribeckVelMult: 305; stribeckExponent: 438. hubcapOffset and hubcapWidth both occur (114 each), so hubcapOffset is a real key.

<!-- beamgraph:sources:end -->

---

## RefNodes & Cameras

<!-- beamgraph:status:start -->
> [!success] Checked: 10 statements, last on 2026-12-12
> 8 confirmed, 2 corrected after the check. Details in **the list at the end**.
<!-- beamgraph:status:end -->

`refNodes` sets the main 3D coordinate frame for the whole vehicle. It defines the vehicle's orientation and position, and it is the frame for the cameras and for BeamNG.tech sensor mounts.

## `refNodes` coordinate frame

```jsonc
"refNodes": [
  ["ref:", "back:", "left:", "up:"],
  ["f2r", "f3r", "f2l", "f7r"]
]
```

- `ref:` is the reference node, low and near the center of the chassis. It does not have to sit exactly at `[0,0,0]`; close and rigid is enough.
- `back:` is directly behind `ref:` (`+Y` axis). Forward is `-Y`, not `+X`.
- `left:` is directly left of `ref:` (`+X` axis).
- `up:` is directly above `ref:` (`+Z` axis).
- `leftCorner:` and `rightCorner:` are deprecated legacy columns and no longer needed.

Put the 4 `refNodes` on a stiff, orthogonal box on the core chassis. Place `back`, `left` and `up` exactly on the Y, X and Z axes through `ref`; any skew can tilt cameras and gauges. The refnodes must be aligned with each other: misalignment can cause camera and spawn problems, including the vehicle spawning upside down. A vehicle without `refNodes` fails to spawn.

## External and internal cameras

### `cameraExternal` (orbit camera)

The orbit camera centers on the `refNodes`. `offset` shifts the focus point, in meters:

```jsonc
"cameraExternal": {
  "distance": 4.8,
  "distanceMin": 2.2,
  "offset": {"x": 0.0, "y": 0.2, "z": 0.45},
  "fov": 65
}
```

The maximum zoom distance is set automatically to `distanceMin * 10`. `defaultRotation` is inverted between `cameraExternal` and `cameraChase`.

### `camerasInternal` (`driver`, `hood`, custom views)

Each entry creates a physical camera node, held by beams to up to 8 chassis nodes (`id1:` through `id8:`), or pinned to an existing node with `idCam:`:

```jsonc
"camerasInternal": [
  ["type", "x", "y", "z", "fov", "id1:", "id2:", "id3:", "id4:", "id5:", "id6:"],
  {"nodeWeight": 1.9, "beamSpring": 800, "beamDamp": 120, "selfCollision": false, "collision": false},
  ["driver", 0.36, 0.08, 1.18, 65, "f1ll", "f1l", "f3ll", "f3l", "rf1l", "rf2l", {
    "rightHandCamera": false,
    "rightHandDoor": false
  }]
]
```

- `rightHandCamera` / `rightHandDoor`: set them to `true` on RHD vehicles. Looking out the side window then looks right, and getting out into walking mode puts the player on the right side.
- Occupant camera pitch (v0.40): when you pair driver cameras with **Occupant Slots & Split-Screen**, set `$occupant_camPitch` to `-nodeRotate1.x` so the seated head pitch matches the seat tilt.
- Secondary reference frame (`idRef`, `idBack`, `idUp`): internal cameras keep their angle relative to the `refNodes`. If you mount a camera on a pivoting turret, a crane or an articulating trailer, attach secondary ref nodes.

<!-- beamgraph:sources:start -->

---

## Sources & verification status

Checked claim by claim on 2026-12-12: 2 partly right, 8 confirmed. Anything not listed here has not been checked yet. Full table: **Verification Ledger**.

**Partly right**

- ref need not be at 0,0,0; refNodes must be on stiff orthogonal box; skew tilts cameras ([official docs](https://documentation.beamng.com/modding/vehicle/sections/refnodes/) § Refnodes). **Correction:** Place back, left and up exactly on the Y, X and Z axes through ref (the docs ask for perfect alignment). Missing refNodes: the vehicle fails to spawn; misalignment can tilt cameras or make it spawn upside down.
- refNodes affect cameras, steering orientation, GPS arrows, AI pathing and BeamNG.tech sensor mounts ([official docs](https://documentation.beamng.com/modding/vehicle/sections/refnodes/) § Refnodes). **Correction:** Limit to documented effects: vehicle orientation/position, cameras, sensor mounts.

**Confirmed**

- refNodes header ["ref:","back:","left:","up:"] ([official docs](https://documentation.beamng.com/modding/vehicle/sections/refnodes/) § Required arguments)
- Vehicle axes: forward -Y, back +Y, left +X, right -X, up +Z ([official docs](https://documentation.beamng.com/modding/vehicle/coordinate_systems/) § Coordinate systems)
- leftCorner:/rightCorner: are deprecated ([official docs](https://documentation.beamng.com/modding/vehicle/sections/refnodes/) § Optional arguments)
- cameraExternal max zoom = distanceMin*10; defaultRotation inverted between cameraExternal and cameraChase ([official docs](https://documentation.beamng.com/modding/vehicle/sections/camera/) § cameraExternal)
- camerasInternal header type,x,y,z,fov,id1:-id6:; up to 8 attach nodes; idCam: pins to node ([official docs](https://documentation.beamng.com/modding/vehicle/sections/camera/) § camerasInternal)
- rightHandCamera / rightHandDoor for RHD vehicles ([official docs](https://documentation.beamng.com/modding/vehicle/sections/camera/) § Optional arguments)
- Secondary reference frame via idRef/idBack/idUp on internal cameras ([official docs](https://documentation.beamng.com/modding/vehicle/sections/camera/) § idRef/idBack/idUp)
- v0.40: set $occupant_camPitch to -nodeRotate1.x so head pitch matches seat tilt ([official docs](https://documentation.beamng.com/modding/vehicle/sections/occupantslots/) § Required variables)

<!-- beamgraph:sources:end -->

---

## Slidenodes, Rails & Controllers

<!-- beamgraph:status:start -->
> [!success] Checked: 11 statements, last on 2026-12-12
> 7 confirmed, 4 corrected after the check. 4 of them measured in a game install. Details in **the list at the end**.
<!-- beamgraph:status:end -->

This note covers two building blocks of a complete vehicle: the `controller` section (the docs ask for one, and the game adds `dummy` by itself when none is declared) and `rails`/`slidenodes` (steering racks, MacPherson struts, sliding doors).

## The `controller` section (`vehicleController` / `dummy`)

The official BeamNG documentation says that every vehicle or prop must declare either `vehicleController` or `dummy` in its `controller` section. The docs only say that the vehicle or prop will not work properly without it; they do not describe the exact failure. The game 0.40.6.0 install shows it: shift logic lives in `lua/vehicle/controller/vehicleController/shiftLogic/`, and `vehicleController.lua` writes the engine and gearbox electrics (`rpm`, `gear`, `throttle`, `clutch`, `fuel`, `watertemp`, `oiltemp`, `ignition` and more). Without `vehicleController` none of that runs:

```jsonc
"controller": [
  ["fileName"],
  ["vehicleController", {}]
],
"vehicleController": {
  "calculateOptimalLoadShiftPoints": true,
  "shiftDownRPMOffsetCoef": 1.3,
  "lowShiftDownRPM": [0, 0, 0, 1500, 1800, 2000],
  "lowShiftUpRPM": [0, 0, 3200, 3400, 3600],
  "highShiftDownRPM": [0, 0, 0, 2800, 3200, 3600],
  "highShiftUpRPM": [0, 0, 6200, 6400, 6500],
  "topSpeedLimit": -1
}
```

- Props and trailers with no drivetrain: the docs suggest `["dummy", {}]` instead of `vehicleController`. When a vehicle declares no controller at all, the game adds `dummy` by itself (`lua/vehicle/controller.lua`). That is why 81 official props and trailers (0.40.6.0) declare neither, while every vehicle with a combustion engine or a gearbox declares `vehicleController`.
- Shift blocking in automatic and arcade modes: `wheelSlipUpThreshold` (default `20000`) and `wheelSlipDownThreshold` (default `30000`) prevent unwanted upshifts during wheelspin and downshifts when the brakes lock up.

## `rails`, `rails2` and `slidenodes`

A rail is a track of one or more segments, formed by 2 or more nodes. A slidenode is a node that can only slide along that rail. The classic uses are steering racks and MacPherson struts.

```jsonc
"rails": {
  "steeringrack": {
    "links:": ["fh6r", "fh6l"],
    "looped": false,
    "capped": true
  }
},
"slidenodes": [
  ["id:", "railName", "attached", "fixToRail", "tolerance", "spring", "strength", "capStrength"],
  ["st1r", "steeringrack", true, true, 0.0, 18001000, "FLT_MAX", "FLT_MAX"],
  ["st1l", "steeringrack", true, true, 0.0, 18001000, "FLT_MAX", "FLT_MAX"]
]
```

- `capped: true` stops the slidenode at the end nodes with `capStrength` (N). With `capped: false` it can slide off the end and detach.
- `rails2` is the newer table syntax. It accepts `$=` expressions for rail IDs, so a reusable part can spawn several rails with unique names. (`broken:` is a legacy rails argument that is no longer used.)
- `breakGroup`: rails and slidenodes are not broken directly by a `breakGroup`. A rail can be broken by a breakable beam between consecutive rail nodes (see **Hydros, Torsionbars & Deformation**); slidenodes cannot be broken by a group.

<!-- beamgraph:sources:start -->

---

## Sources & verification status

Checked claim by claim on 2026-12-12: 1 contradicted, 3 partly right, 7 confirmed. Anything not listed here has not been checked yet. Full table: **Verification Ledger**.

**Contradicted**

- A vehicle without any controller section fails (game install: lua/vehicle/controller.lua). Measured: When a vehicle has no controller section the game adds the dummy controller by itself and logs a debug line.. **Correction:** Say that dummy is implied when nothing is declared.

**Partly right**

- Every vehicle or prop MUST declare vehicleController or dummy ([official docs](https://documentation.beamng.com/modding/vehicle/vehicle_system/controller/main/vehiclecontroller/) § Vehicle Controller). **Correction:** Drivable vehicles need vehicleController (BG-JBEAM-001/002). When no controller is declared at all, the game adds dummy by itself (BG-JBEAM-003), which official props and trailers rely on.
- rails syntax links:/broken:/looped/capped; capped stops at ends with capStrength (N), uncapped slides off ([official docs](https://documentation.beamng.com/modding/vehicle/sections/rails/) § Rails). **Correction:** Drop broken: from examples or mark it legacy/unused.
- Every vehicle or prop MUST declare vehicleController or dummy (game install: default config of all 125 vehicle folders). Measured: 81 official vehicles declare neither (66 props, 14 trailers, 1 debug object). Every official vehicle whose default config has a combustion engine or a gearbox declares vehicleController.. **Correction:** Require vehicleController for drivable vehicles only.

**Confirmed**

- Without the controller, shifting logic and engine/transmission electrics will not run (game install: lua/vehicle/controller/vehicleController/ (vehicleController.lua, shiftLogic/); electrics.values assignments listed). Measured: Shift logic lives in vehicleController/shiftLogic; vehicleController.lua writes rpm, gear, throttle, clutch, fuel, watertemp, oiltemp, ignition and other engine/gearbox electrics.
- vehicleController params: calculateOptimalLoadShiftPoints, shiftDownRPMOffsetCoef 1.3, low/high shift RPM arrays, topSpeedLimit -1 ([official docs](https://documentation.beamng.com/modding/vehicle/vehicle_system/controller/main/vehiclecontroller/) § Parameters)
- wheelSlipUpThreshold default 20000, wheelSlipDownThreshold default 30000 ([official docs](https://documentation.beamng.com/modding/vehicle/vehicle_system/controller/main/vehiclecontroller/) § Parameters)
- slidenodes header [id:, railName, attached, fixToRail, tolerance, spring, strength, capStrength] ([official docs](https://documentation.beamng.com/modding/vehicle/sections/rails/) § Slidenodes)
- rails2 supports $= expressions for dynamic rail ids ([official docs](https://documentation.beamng.com/modding/vehicle/sections/rails/) § rails2)
- Rails and slidenodes are not directly broken by breakGroup ([official docs](https://documentation.beamng.com/modding/vehicle/sections/beams/) § breakGroup support table)
- Controllers in use (game install: controller tables). Measured: vehicleController is listed in 108 parts; the most frequent controllers are advancedCouplerControl (686), lightbar (142), vehicleController (108), propAnimation/hPattern (90), gauges/analogOdometer (80), driveModes (63).

<!-- beamgraph:sources:end -->

---

## Soundscape & audiovisual controllers

<!-- beamgraph:status:start -->
> [!success] Checked: 16 statements, last on 2026-12-19
> 15 confirmed, 1 advice. 5 of them measured in a game install. Details in **the list at the end**.
<!-- beamgraph:status:end -->

Engine and exhaust sound come from **Engine & Exhaust Audio (soundConfig)**. The smaller event sounds (horn, indicator clicks, handbrake) come from the `soundscape` section, and a group of small controllers drives lightbars, beacons, flashing brake lights, warning beeps and shift lights.

## `soundscape`

Each row maps an event to a sound clip and, optionally, an emitter node.

| Column | Required | Default | Meaning |
| :--- | :--- | :--- | :--- |
| `name` | yes | | The event or function that triggers the sound. The docs point to the electrics page for these |
| `src` | yes | | The clip. In the examples it is an FMOD path starting with `event:>` |
| `node:` | no | the refnode | Emitter node, usually set with a row modifier such as `{"node:": "int1l"}` |
| `descriptor` | no | `AudioDefaultLoop3D` | Audio descriptor |

Define the horn's emitter node in the same part that references the horn slot.

Event names used in the docs' examples: `horn`, `indicatorStart`, `indicatorStop`, `indLoop1`, `indLoop2`, `LightOn`, `LightOff`, `handbrakeDisengaged`, `handbrakeEngaging`.

```jsonc
"soundscape": [
  ["name", "src"],
  {"node:": "dash1"},
  ["indicatorStart", "event:>Vehicle>Interior>Indicator>MyClick_On"],
  ["indicatorStop", "event:>Vehicle>Interior>Indicator>MyClick_Off"],
  {"node:": ""}
]
```

## Controllers

All of these are loaded through the `controller` section like any other controller (see **Slidenodes, Rails & Controllers**) and work on electrics values (see **Vehicle Lua (vlua) & Electrics**).

In game 0.41.0.0 three of them have moved: `adaptiveBrakeLights` is in `lua/vehicle/controller/braking/`, while `reverseWarn` and `airbrakes` are in `lua/vehicle/controller/sound/`. The docs still give the old top-level paths. `controller.lua` redirects the old names, so `["reverseWarn"]` and `["adaptiveBrakeLights"]` still load, and that is how official vehicles write them. The `pneumatics/airbrakes` controller is a different file from the sound one.

### `lightbar`

`lua/vehicle/controller/lightbar.lua`, auxiliary, can be used more than once. It plays custom flash patterns and can cycle between several modes.

| Key | Type | Default | Meaning |
| :--- | :--- | :--- | :--- |
| `modes` | array | | Rows of `["name", "config"]`, one per mode |
| `defaultModeIndex` | number | `1` | Mode the lightbar starts in |

Each `config` holds rows of `["electric", "value", "duration"]`: the electrics value to set, the value, and how long it holds before the next value for that electric. The public function `toggleMode()` switches between modes.

### `beaconSpin`

`lua/vehicle/controller/beaconSpin.lua`. Spins a beacon light while the lightbar is active.

| Key | Default |
| :--- | :--- |
| `spinSpeed` | `320` |
| `electricsName` | `beaconspin` |

### `adaptiveBrakeLights`

Flashes the brake lights under very hard braking, starting once ABS steps in. It can also show ESC intervention on the brake lights.

| Key | Type | Default |
| :--- | :--- | :--- |
| `electricsName` | string | `brakelights` |
| `indicateESCUsageWithBrakelights` | bool | `true` |
| `activateHazardsAfterEmergencyBraking` | bool | `true` |
| `hazardArmSpeed` | number | `10` m/s |
| `hazardActivateSpeed` | number | `3` m/s |
| `hazardDeactivateThrottle` | number | `0.3` |
| `hazardDeactivateSpeed` | number | `3` m/s |
| `blinkOnTime` | number | `0.1` s |
| `blinkOffTime` | number | `0.1` s |

The docs' example writes `blinkOnffTime`. That is a typo on the page: the property table says `blinkOffTime`, and so does the Lua file in game 0.41.0.0. Use `blinkOffTime`.

```jsonc
"controller": [
  ["fileName"],
  ["adaptiveBrakeLights", {"blinkOnTime": 0.15, "blinkOffTime": 0.1, "activateHazardsAfterEmergencyBraking": false}]
]
```

### `reverseWarn`

Plays a looping beep while the vehicle is in reverse. Mostly used on trucks, buses and machinery.

| Key | Default |
| :--- | :--- |
| `electricsName` | `reverse` |
| `beepLoopName` | `event:>Vehicle>Electrics>Reverse>Beep_01` |
| `beepVolume` | `1` |
| `soundNode` | none (emitter node) |

### `airbrakes`

Plays a release sound on pneumatic brakes. The louder the sound, the more the brakes were released.

| Key | Default |
| :--- | :--- |
| `soundNode` | none (emitter node) |
| `soundEvent` | `event:>Vehicle>Pneumatics>Air_Brakes` |
| `soundCoolDown` | `0.5` s, the shortest gap between two sounds |
| `electricsBrakeName` | `brake` |

For both `reverseWarn` and `airbrakes`, the docs' tables write `soundNode` while the examples write `"soundNode:": ["ac1r"]`. Follow the examples. In game 0.41.0.0 both Lua files read `soundNode_nodes`, the node list that a key ending in `:` turns into. Without it the sound plays from node 0.

### `shiftLights`

`lua/vehicle/controller/shiftLights.lua`. Lights LEDs in stages as RPM rises. Dashboard displays that show these values are in **Vehicle Dashboard Screens (HTML Textures)**.

| Key | Type | Default | Meaning |
| :--- | :--- | :--- | :--- |
| `rpmRange` | number | `3000` | Lights start at `maxRPM - rpmRange` |
| `engineName` | string | | Needed for the stall warning and the automatic `maxRPM` |
| `maxEngineRPMOffset` | number | | Shifts the automatic `maxRPM`, so flashing can start before the redline |
| `hasStallWarning` | bool | `false` | Stall warning |
| `maxRPM` | number | engine's maxRPM | RPM at which the lights flash |
| `minRPM` | number | | RPM where lighting starts. Overrides `rpmRange` |
| `inputElectricsName` | string | `rpm` | Input value |
| `keepLEDsActive` | bool | `true` | Earlier stages stay lit. With `false`, only the current stage is lit |
| `flashDuration` | number | `0.1` s | One flash cycle |
| `outputElectrics` | array | | One electric per stage, lit in order. The list length sets the stage count |
| `flashingOutputElectrics` | array | | Electrics that blink at `maxRPM` |
| `flashingAlternateOutputElectrics` | array | | Blink in opposite phase to the first set |

The docs call their multi-stage example 7 stages, but its `outputElectrics` list has 8 entries (`led0` to `led7`). By the page's own rule that is 8 stages.

To make the LEDs glow, bind the output electrics to glowMap materials as in **GlowMaps & Vehicle Lighting**.

<!-- beamgraph:sources:start -->

---

## Sources & verification status

Checked claim by claim on 2026-12-19: 1 advice (a recommendation, not a checkable fact), 15 confirmed. Anything not listed here has not been checked yet. Full table: **Verification Ledger**.

**Advice (a recommendation, not a checkable fact)**

- Write soundNode as "soundNode:": ["node"] as in the docs examples. (game install: lua/vehicle/controller/sound/reverseWarn.lua). Measured: Follows from the code reading soundNode_nodes.

**Confirmed**

- soundscape maps events to clips and emitter nodes; required name and src. ([official docs](https://documentation.beamng.com/modding/vehicle/sections/soundscape/) § Required arguments)
- Optional node: (default refnode) and descriptor (default AudioDefaultLoop3D); define horn node in the part referencing the horn slot. ([official docs](https://documentation.beamng.com/modding/vehicle/sections/soundscape/) § Optional arguments)
- Docs example event names: horn, indicatorStart, indicatorStop, indLoop1, indLoop2, LightOn, LightOff, handbrakeDisengaged, handbrakeEngaging. ([official docs](https://documentation.beamng.com/modding/vehicle/sections/soundscape/) § Advanced Example)
- lightbar: lightbar.lua, auxiliary, multiple; modes rows name/config, config rows electric/value/duration, defaultModeIndex 1, toggleMode(). ([official docs](https://documentation.beamng.com/modding/vehicle/vehicle_system/controller/audiovisualsystems/lightbar/) § JBeam Properties; Public Functions)
- beaconSpin spins while lightbar is active; spinSpeed 320, electricsName beaconspin. ([official docs](https://documentation.beamng.com/modding/vehicle/vehicle_system/controller/audiovisualsystems/beacon_spin/) § JBeam Properties)
- adaptiveBrakeLights flashes brake lights once ABS engages, optional ESC indication; documented defaults. ([official docs](https://documentation.beamng.com/modding/vehicle/vehicle_system/controller/audiovisualsystems/adaptive_brake_lights/) § JBeam Properties)
- Docs example misspells blinkOffTime as blinkOnffTime. ([official docs](https://documentation.beamng.com/modding/vehicle/vehicle_system/controller/audiovisualsystems/adaptive_brake_lights/) § Example Usage)
- adaptiveBrakeLights.lua reads blinkOffTime. (game install: lua/vehicle/controller/braking/adaptiveBrakeLights.lua). Measured: Key blinkOffTime present, no blinkOnffTime (game 0.41.0.0).
- reverseWarn plays a looping beep in reverse; electricsName reverse, beepLoopName Beep_01, beepVolume 1, soundNode. ([official docs](https://documentation.beamng.com/modding/vehicle/vehicle_system/controller/audiovisualsystems/reversewarn/) § JBeam Properties)
- airbrakes release sound scales with release; soundEvent Air_Brakes, soundCoolDown 0.5, electricsBrakeName brake. ([official docs](https://documentation.beamng.com/modding/vehicle/vehicle_system/controller/audiovisualsystems/airbrakes/) § JBeam Properties)
- adaptiveBrakeLights, reverseWarn and airbrakes moved to braking/ and sound/; controller.lua redirects old names; official vehicles use the old names. (game install: lua/vehicle/controller.lua (registerRelocatedControllers); content/vehicles/*.zip!**/*.jbeam). Measured: registerRelocatedController maps airbrakes/reverseWarn to sound/, adaptiveBrakeLights to braking/; jbeam uses reverseWarn 8x, adaptiveBrakeLights 7x (game 0.41.0.0).
- pneumatics/airbrakes is a separate controller from the sound airbrakes. (game install: lua/vehicle/controller/pneumatics/airbrakes.lua; lua/vehicle/controller/sound/airbrakes.lua). Measured: Two different files; official jbeam references pneumatics/airbrakes 17x (game 0.41.0.0).
- reverseWarn/airbrakes read soundNode_nodes, produced from a "soundNode:" key; without it the sound uses node 0. (game install: lua/vehicle/controller/sound/reverseWarn.lua; lua/vehicle/controller/sound/airbrakes.lua; lua/common/jbeam/links.lua). Measured: Controllers read jbeamData.soundNode_nodes else 0; links.lua stores 'name:' node lists as name_nodes (game 0.41.0.0).
- shiftLights: lights start at maxRPM - rpmRange (3000), minRPM overrides; outputElectrics length sets stage count; other documented defaults. ([official docs](https://documentation.beamng.com/modding/vehicle/vehicle_system/controller/gauges/shiftlights/) § JBeam Properties)
- Docs call the multi-stage example 7 stages but list 8 outputElectrics. ([official docs](https://documentation.beamng.com/modding/vehicle/vehicle_system/controller/gauges/shiftlights/) § Example Usage)

<!-- beamgraph:sources:end -->

---

## Tuning variables & part information

<!-- beamgraph:status:start -->
> [!success] Checked: 14 statements, last on 2026-12-19
> 13 confirmed, 1 advice. 2 of them measured in a game install. Details in **the list at the end**.
<!-- beamgraph:status:end -->

A part's `variables` section defines the sliders the player sees in the Tuning menu: fuel volume, brake and force-feedback multipliers, wheel alignment, suspension and similar values. The `information` section holds the data the UI shows for the part itself, such as its name and price.

## Using a variable

Wherever a JBeam entry takes a number, you can put the variable's name in quotes instead, for example `"$springheight_R"`.

For a formula, the whole string starts with `$=`, as in `"$=$caster_F*0.00175-1.2"`. The docs stress that the `$=` prefix is required. Without it the parser will not compute the formula.

The fuel tank in **Energy Storage & Fire Simulation** is a common case: `"startingFuelCapacity": "$fuel"`.

## Required columns

Every column in the header row is required.

| Column | Type | Meaning |
| :--- | :--- | :--- |
| `name` | string | Internal name, with the leading `$`, used elsewhere in JBeam |
| `type` | string | Only `"range"` is supported |
| `unit` | string | Unit shown in the Tuning menu |
| `category` | string | Tuning menu section. Free text |
| `default` | number | Starting value |
| `min` | number | Lowest value |
| `max` | number | Highest value |
| `title` | string | Name shown on the tuning screen |
| `description` | string | Tooltip on mouse hover |

The docs' table lists the type of `title` as "number". Its own description calls it a display name and every example on the page uses a string, so this is an inconsistency in the docs. Use a string.

When a vehicle loads, all variables with the same `category` string are gathered into one group. A `subCategory` splits that group further.

If `unit` is an empty string, the slider runs from -100% to 100% and the menu hides `min` and `max`. The step is then fixed at 1%, and `stepDis` cannot change it.

## Optional keys

Optional keys go in a dictionary at the end of the row.

| Key | Type | Default | Meaning |
| :--- | :--- | :--- | :--- |
| `subCategory` | string | none | Sub-group inside a category, often `Front` and `Rear` |
| `stepDis` | number | not stated | Slider step |
| `minDis` | number | not stated | Lowest value shown on the slider. JBeam still uses `min` |
| `maxDis` | number | not stated | Highest value shown on the slider. JBeam still uses `max` |
| `hideInUI` | bool | `false` | Hides the slider. Useful for passing a fixed value into formulas elsewhere |

A pattern from the docs: keep a bypass value at 0 to 1 internally and show it as 0 to 100 with `minDis: 0`, `maxDis: 100`, `stepDis: 1` and an empty `unit`.

```jsonc
"variables": [
  ["name", "type", "unit", "category", "default", "min", "max", "title", "description"],
  ["$rideheight_F", "range", "+m", "Suspension", 0, -0.03, 0.05, "Ride Height", "Front ride height offset", {"subCategory": "Front", "stepDis": 0.005}],
  ["$valve_mix", "range", "", "Shocks", 0.4, 0, 1, "Valve Mix", "Bypass valve opening", {"subCategory": "Front", "minDis": 0, "maxDis": 100, "stepDis": 1}]
]
```

## `information`

`information` is a plain dictionary. All keys are optional.

| Key | Type | Default | Meaning |
| :--- | :--- | :--- | :--- |
| `authors` | string | not stated | Author name. Separate several with commas. `BeamNG` is reserved for official vehicles |
| `name` | string | not stated | Part name shown in game |
| `value` | number | not stated | Part price in US dollars, used to buy and sell parts in career mode |
| `isAuxiliary` | bool | `false` | When `true`, the part only shows in the parts selector if "Include auxiliary debug content" is ticked |

The docs' table types `value` as a string, while their example writes `"value": 100`. In game 0.41.0.0 all 16,880 `value` entries in official `information` blocks are numbers, so write a number.

A part `name` cannot start with `$`, because `$` marks an expression. A leading space works around it: `" $36M Pallet"` displays correctly.

```jsonc
"information": {
  "authors": "Your Name",
  "name": "Sport Front Springs",
  "value": 450
}
```

See **JBeam Anatomy & Slots** for where these sections sit in a part, and **Vehicle Configs (.pc & info.json)** for how a `.pc` file stores the chosen variable values.

<!-- beamgraph:sources:start -->

---

## Sources & verification status

Checked claim by claim on 2026-12-19: 1 advice (a recommendation, not a checkable fact), 13 confirmed. Anything not listed here has not been checked yet. Full table: **Verification Ledger**.

**Advice (a recommendation, not a checkable fact)**

- Use a number for information.value. (game install: content/vehicles/*.zip!**/*.jbeam (information blocks)). Measured: Follows official usage (all numeric) in game 0.41.0.0.

**Confirmed**

- variables defines the Tuning menu sliders (fuel volume, brake/FFB multipliers, alignment, suspension). ([official docs](https://documentation.beamng.com/modding/vehicle/sections/variables/) § Variables)
- A variable can replace any number as "$name"; formulas must start with $= or the parser will not compute them. ([official docs](https://documentation.beamng.com/modding/vehicle/sections/variables/) § Using variables)
- Required columns are name, type, unit, category, default, min, max, title, description; type only supports "range". ([official docs](https://documentation.beamng.com/modding/vehicle/sections/variables/) § Required arguments)
- The docs table types title as number although it is a display name and examples use strings (docs inconsistency). ([official docs](https://documentation.beamng.com/modding/vehicle/sections/variables/) § Required arguments)
- Variables with the same category string are grouped together; subCategory splits them further. ([official docs](https://documentation.beamng.com/modding/vehicle/sections/variables/) § Required arguments)
- Empty unit gives a -100% to 100% slider without min/max shown, with a fixed 1% step stepDis cannot change. ([official docs](https://documentation.beamng.com/modding/vehicle/sections/variables/) § Required arguments / Optional arguments (stepDis))
- Optional keys: subCategory, stepDis, minDis/maxDis (display only, JBeam keeps min/max), hideInUI (default false). ([official docs](https://documentation.beamng.com/modding/vehicle/sections/variables/) § Optional arguments)
- Docs pattern: 0-1 bypass value displayed as 0-100 with minDis 0, maxDis 100, stepDis 1 and empty unit. ([official docs](https://documentation.beamng.com/modding/vehicle/sections/variables/) § Advanced Example)
- information keys are optional: authors (BeamNG reserved), name, value (USD, career buy/sell), isAuxiliary (default false). ([official docs](https://documentation.beamng.com/modding/vehicle/sections/information/) § Information)
- With isAuxiliary true the part only shows when 'Include auxiliary debug content' is ticked. ([official docs](https://documentation.beamng.com/modding/vehicle/sections/information/) § Information)
- Part name cannot start with $; a leading space (" $36M Pallet") works around it. ([official docs](https://documentation.beamng.com/modding/vehicle/sections/information/) § Information)
- Docs table types value as string while their example uses a number. ([official docs](https://documentation.beamng.com/modding/vehicle/sections/information/) § Information)
- All information.value entries in official vehicles are numbers. (game install: content/vehicles/*.zip!**/*.jbeam (information blocks)). Measured: 16,880 value entries in information blocks, 0 quoted strings (game 0.41.0.0).

<!-- beamgraph:sources:end -->

---

## Vehicle mirrors (mirrors section)

<!-- beamgraph:status:start -->
> [!success] Checked: 16 statements, last on 2026-12-19
> 14 confirmed, 1 corrected after the check, 1 advice. Details in **the list at the end**.
<!-- beamgraph:status:end -->

Each row of the `mirrors` section adds an extra camera. The game draws that camera's view onto the faces of a mesh that carry a mirror material. The docs list the section as supported from game version 0.31.

Working mirrors need the "Detailed Mirrors" graphics option, which is off by default because it costs performance. With it off, the mirror is a reflective surface that does not show the vehicle it belongs to. Players can adjust each mirror in the Tuning menu.

## Required columns

```jsonc
"mirrors": [
  ["mesh", "idRef:", "id1:", "id2:"],
  ["myvan_mirror_L", "f12ll", "f12l", "f13ll", {"refBaseTranslation": {"x": 0.04, "y": 0.0, "z": 0.02}, "baseRotationGlobal": {"x": -4, "y": 0, "z": 18}}]
]
```

| Column | Meaning |
| :--- | :--- |
| `mesh` | Mesh that receives the view. The mirror area uses the "mirror" material |
| `idRef:` | Node for the camera's starting position |
| `id1:` | First node for the camera's starting rotation |
| `id2:` | Second node for the camera's starting rotation |

Since 0.32, material names that start with `mirror_` are also accepted, which lets a mirror have its own normal map. See **main.materials.json (PBR 1.5)** for the material file itself.

## Optional keys

| Key | Type | Default | Meaning |
| :--- | :--- | :--- | :--- |
| `refBaseTranslation` | `{x,y,z}` | all `0` | Camera offset from `idRef:` in absolute coordinates, metres |
| `baseRotationGlobal` | `{x,y,z}` | all `0` | Camera rotation in absolute coordinates, degrees, intrinsic Euler order +Y +Z +X |
| `offsetRotationGlobal` | `{x,y,z}` | all `0` | Deprecated since 0.32. Do not set it |
| `label` | string | mesh name | Name on the adjustment screen |
| `UiRow` | number | `0` | Row on the adjustment screen. `0` is the top row |
| `UiColumn` | string | `mid` | `left`, `mid` or `right` |
| `icon` | string | `mirrorInteriorMiddle` | Icon on the adjustment screen |
| `clampX` | table | `[-20, 20]` | Player adjustment range on X, degrees |
| `clampZ` | table | `[-20, 20]` | Player adjustment range on Z, degrees |

`offsetRotationGlobal` will be removed, and player adjustments overwrite it anyway. Fix the mesh normal instead, or use a `mirror_*` material with its own normal map.

If `UiColumn` is not set, the game guesses it from the mesh name: a name ending in `_L` or containing `_L_` goes left, the same rule with `_R` goes right, and anything else goes in the middle. An empty `icon` falls back to the same column logic.

The docs list 13 icon names: `mirrorLeftDefault`, `mirrorInteriorMiddle`, `mirrorRightDefault`, `mirrorLeftBig`, `mirrorLeftBigBottomWideAngle`, `mirrorLeftBigTop`, `mirrorLeftBonnet`, `mirrorRightBig`, `mirrorRightBigBottomWideAngle`, `mirrorRightBigTop`, `mirrorRightBonnet`, `mirrorRoundWideAngle`, `mirrorTopWideAngle`.

## Mirror materials on the mesh

The art workflow page names mirror materials by shape:

| Material | Shape | Usual place |
| :--- | :--- | :--- |
| `mirror_CE` | concave | driver side |
| `mirror_CX` | convex | passenger side |
| `mirror_F` | flat | center |

Make the mirror UVs cover the whole map area, or the reflection loses resolution.

## Aiming and debugging

1. In the GE Lua console, run `BeamNGVehicle.mirrorDebugEnabled = true`.
2. Find the `mirrors` row for that mirror in the vehicle's `.jbeam` files.
3. Copy the position slider values into `refBaseTranslation` and the rotation values into `baseRotationGlobal`.
4. Save and reload the vehicle with `Ctrl+R`.

The reference page also points to the mirror debug app in the Vehicle Editor's Live Editor tab (`Shift+F11`), which shows where the camera sits. See **Hotkeys & Debug Overlays** for other debug keys.

Aim mirrors on the mesh side and leave the `nrm` offset sliders alone. Some vehicles define the same mirror in more than one part (the docs name the Vivace's center mirror), so check which part is actually equipped before editing.

Every mirror row is one more camera view to render when detailed mirrors are on, so add only the mirrors the vehicle really has. Other cost checks are in **Performance & Optimization Checklist**.

<!-- beamgraph:sources:start -->

---

## Sources & verification status

Checked claim by claim on 2026-12-19: 1 partly right, 1 advice (a recommendation, not a checkable fact), 14 confirmed. Anything not listed here has not been checked yet. Full table: **Verification Ledger**.

**Partly right**

- icon defaults to mirrorInteriorMiddle and has 13 listed names; empty icon uses the UiColumn logic. ([official docs](https://documentation.beamng.com/modding/vehicle/sections/mirrors/) § Optional arguments). **Correction:** Report omitted the default and the empty-icon fallback.

**Advice (a recommendation, not a checkable fact)**

- Add only the mirrors the vehicle has, since each is an extra camera view. ([official docs](https://documentation.beamng.com/modding/vehicle/sections/mirrors/) § Mirrors)

**Confirmed**

- Each mirror adds a camera drawn on mesh faces with a mirror material; supported from 0.31. ([official docs](https://documentation.beamng.com/modding/vehicle/sections/mirrors/) § Mirrors)
- Mirrors need the Detailed Mirrors graphics option (off by default); without it they reflect but do not show the vehicle. ([official docs](https://documentation.beamng.com/modding/vehicle/sections/mirrors/) § Mirrors)
- Players can adjust mirrors in the Tuning menu. ([official docs](https://documentation.beamng.com/modding/vehicle/sections/mirrors/) § Mirrors)
- Required header is mesh, idRef:, id1:, id2: (position from idRef, rotation from id1/id2). ([official docs](https://documentation.beamng.com/modding/vehicle/sections/mirrors/) § Required arguments)
- Since 0.32 material names starting with mirror_ are accepted, allowing a custom normal map. ([official docs](https://documentation.beamng.com/modding/vehicle/sections/mirrors/) § Required arguments)
- refBaseTranslation (m, offset from idRef) and baseRotationGlobal (deg, intrinsic +Y +Z +X) default to 0. ([official docs](https://documentation.beamng.com/modding/vehicle/sections/mirrors/) § Optional arguments)
- offsetRotationGlobal is deprecated since 0.32, overwritten by player adjustment; fix mesh normal or use mirror_* normal map. ([official docs](https://documentation.beamng.com/modding/vehicle/sections/mirrors/) § Optional arguments)
- label defaults to mesh name, UiRow 0 is top, UiColumn left/mid/right guessed from _L/_L_ and _R, else mid. ([official docs](https://documentation.beamng.com/modding/vehicle/sections/mirrors/) § Optional arguments)
- clampX and clampZ default to [-20, 20] degrees. ([official docs](https://documentation.beamng.com/modding/vehicle/sections/mirrors/) § Optional arguments)
- Mirror debug app is in the Vehicle Editor Live Editor tab (Shift+F11). ([official docs](https://documentation.beamng.com/modding/vehicle/sections/mirrors/) § Optional arguments (refBaseTranslation))
- Material naming: mirror_CE concave driver side, mirror_CX convex passenger side, mirror_F flat center. ([official docs](https://documentation.beamng.com/modding/vehicle/vehicle-art/materials/mirror-workflow/) § Material Naming for Meshes)
- Mirror UVs should cover the whole map area to avoid resolution issues. ([official docs](https://documentation.beamng.com/modding/vehicle/vehicle-art/materials/mirror-workflow/) § Material Naming for Meshes)
- Debug: BeamNGVehicle.mirrorDebugEnabled = true in GE Lua, copy slider values to refBaseTranslation/baseRotationGlobal, save, Ctrl+R. ([official docs](https://documentation.beamng.com/modding/vehicle/vehicle-art/materials/mirror-workflow/) § JBeam Side / Debug Adjustment)
- Aim mirrors on the mesh side, not with nrm offset sliders; some vehicles define the same mirror in several parts (Vivace center mirror). ([official docs](https://documentation.beamng.com/modding/vehicle/vehicle-art/materials/mirror-workflow/) § Important Notes)

<!-- beamgraph:sources:end -->

---


# Section: 03 - Materials & Textures

## GlowMaps & Vehicle Lighting

<!-- beamgraph:status:start -->
> [!success] Checked: 11 statements, last on 2026-12-12
> 8 confirmed, 3 corrected after the check. 1 of them measured in a game install. Details in **the list at the end**.
<!-- beamgraph:status:end -->

Vehicle lighting in current BeamNG uses four parts together:

- smoothed filament electrics (for example `brakelight_filament`, `lowhighbeam_filament`), which the modder declares in the JBeam `components` > `electrics` > `customValues` list and smooths through `smoothers` ([Smooth Lighting docs](https://documentation.beamng.com/modding/vehicle/smooth_lighting/));
- JBeam `glowMap` entries that swap materials;
- PBR 1.5 materials with `emissiveIntensityNits`;
- bulbs mounted through `slots2`.

## 1. `glowMap` thresholds and syntax

`glowMap` adds up weighted `electrics.values` inputs. Negative multipliers and totals `> 1` are both valid:

| Computed sum | Active material slot |
| :--- | :--- |
| `<= 0.0001` | `"off"` |
| `> 0.0001` and `< 0.5` | `"on"` |
| `>= 0.5` | `"on_intense"` *(falls back to `"on"` if omitted)* |

```jsonc
"glowMap": {
  // Smooth-fading dual-intensity taillight + brake
  "my_car_taillight": {
    "simpleFunction": {"lowhighbeam_filament": 0.49, "brakelight_filament": 1.0},
    "off": "my_car_lights",
    "on": "my_car_lights_on",
    "on_intense": "my_car_lights_on_intense",
    // on_max = electrics value at which "on" reaches full emissive; 1 is typical, 0.49 for dual-intensity lamps
    "materialEmissiveScaling": {"on_max": 1}
  },
  // Combined DRL + Turn Signal (negative modifier dims DRL during signal)
  // signal_right_input, running and signal_R are standard electrics; *_filament values must be defined by the vehicle (components.electrics.customValues + smoothers)
  "my_car_drl_signal_R": {
    "simpleFunction": {"signal_right_input": -1, "running": 0.49, "signal_R": 2},
    "off": "my_car_lights",
    "on": "my_car_lights_on",
    "on_intense": "my_car_lights_on_intense"
  },
  // Inline Lua snippet (triggers is a dictionary; keys are disregarded)
  "my_car_gear_2": {
    "advancedFunction": {
      "triggers": {"": "gearIndex"},
      "cmd": "gearIndex==2 and 1 or 0"
    },
    "off": "invis",
    "on": "my_car_dash_gear_on"
  }
}
```

### Avoiding a visible "pop" and bleed between meshes

1. `glowMap` swaps the material before the emissive fade ramps up. Your `"on"` material in **main.materials.json (PBR 1.5)** must therefore match `"off"` exactly in base colour, roughness and normal, and differ only in the emissive map and `emissiveIntensityNits`.
2. Separate neighbouring light lens faces in Blender so different light materials do not share welded vertices (**Blender Setup & Export Rules**).

## 2. Bulbs in `slots2`

The standard vanilla bulbs (`headlightBulb_halogen_55W`, `incandescent_white_21W`, etc.) are mounted through `slots2` with `coreSlot: true` and `$variables` per slot:

```jsonc
"slots2": [
  ["name", "allowTypes", "denyTypes", "default", "description"],
  ["my_car_headlight_R_low_bulb", ["headlightBulb_halogen_55W"], [], "headlightBulb_halogen_55W", "Right Lowbeam", {
    "coreSlot": true,
    "variables": {
      // also mandatory: $nodeRef, $nodeX, $nodeY and $rotX/$rotY/$rotZ
      "$electric": "lowhighbeam_filament",
      "$deformGroup": "headlightglass_R_break",
      "$breakGroup": "headlight_R",
      "$posX": -0.62, "$posY": -2.05, "$posZ": 0.68
    }
  }]
]
```
- `$electric`, `$nodeRef`/`$nodeX`/`$nodeY`, `$posX/Y/Z` and `$rotX/Y/Z` are mandatory. `$deformGroup` makes the bulb follow damage to the housing. `$breakGroup` is optional and is passed to the spotlight prop (**Hydros, Torsionbars & Deformation**).
- To list every vanilla bulb part in your BeamNG install, run `scripts/build_refs.py`. This older generator writes a bulb index into the `_ref/` folder, which `python scripts/beamgraph.py extract` builds.

<!-- beamgraph:sources:start -->

---

## Sources & verification status

Checked claim by claim on 2026-12-12: 3 partly right, 8 confirmed. Anything not listed here has not been checked yet. Full table: **Verification Ledger**.

**Partly right**

- materialEmissiveScaling {"on_max": 1} ([official docs](https://documentation.beamng.com/modding/vehicle/sections/glowmaps/) § materialEmissiveScaling). **Correction:** on_max value is the electrics threshold for full emissive; 1 is typical, 0.49 used for dual-intensity lamps.
- Filament electrics such as brake_filament, running, signal_right_input exist ([official docs](https://docs.beamng.com/modding/vehicle/sections/electrics/) § light electrics). **Correction:** running, signal_right_input and signal_R are standard documented electrics. The *_filament values (brakelight_filament, lowhighbeam_filament) are not: the vehicle declares them in JBeam components > electrics > customValues and smooths them through smoothers.
- Bulb $variables $electric, $deformGroup, $breakGroup, $posX/Y/Z ([official docs](https://documentation.beamng.com/modding/lighting/vehicle_lights/) § Variables). **Correction:** Add the mandatory $nodeRef/$nodeX/$nodeY and $rotX/Y/Z vars; describe $breakGroup as optional.

**Confirmed**

- glowMap thresholds: <=0.0001 off, >0.0001 and <0.5 on, >=0.5 on_intense ([official docs](https://documentation.beamng.com/modding/vehicle/sections/glowmaps/) § Thresholds)
- on_intense falls back to on if omitted ([official docs](https://documentation.beamng.com/modding/vehicle/sections/glowmaps/) § Fallback)
- simpleFunction dict sums electrics*multiplier; negative multipliers and totals >1 valid ([official docs](https://documentation.beamng.com/modding/vehicle/sections/glowmaps/) § simpleFunction)
- advancedFunction triggers may be a dictionary whose keys are disregarded; cmd is a Lua expression ([official docs](https://documentation.beamng.com/modding/vehicle/sections/glowmaps/) § advancedFunction)
- 'on' material must equal 'off' except emissive map/intensity to avoid pop ([official docs](https://documentation.beamng.com/modding/vehicle/smooth_lighting/))
- Split faces of different light materials so they don't share vertices; don't Merge by Distance ([official docs](https://documentation.beamng.com/modding/vehicle/smooth_lighting/) § Mesh advice)
- Vanilla bulbs headlightBulb_halogen_55W and incandescent_white_21W mounted via slots2 with coreSlot: true ([official docs](https://documentation.beamng.com/modding/lighting/vehicle_lights/))
- Filament electrics and vanilla bulb parts (game install: vehicle JBeam files). Measured: brakelight_filament (284 uses) and lowhighbeam_filament (1,060) exist; brake_filament does not. Bulb parts headlightBulb_halogen_55W (344) and incandescent_white_21W (364) exist. materialEmissiveScaling 2,067 uses, on_intense 2,738, simpleFunction 4,547, advancedFunction 44.

<!-- beamgraph:sources:end -->

---

## Skins & license plates in JBeam

<!-- beamgraph:status:start -->
> [!success] Checked: 17 statements, last on 2026-12-19
> 16 confirmed, 1 corrected after the check. 5 of them measured in a game install. Details in **the list at the end**.
<!-- beamgraph:status:end -->

A skin is a part that swaps certain materials for others while it is equipped. Liveries, paint designs and interior colours all work this way. The texture and material side (UV1, palette maps, Skia plate templates) is in **Skins, Dynamic Decals & License Plates**.

## Priority rules

Skins rank below glowMaps. To reskin a material that a glowMap drives, replace all 3 output materials of that glowMap (see **GlowMaps & Vehicle Lighting**).

Skins also rank below deformGroups, so the damaged variant of a material needs its own skin version too (see **Hydros, Torsionbars & Deformation**).

## `globalSkin` and `skinName`

Both are global modifiers set in the root of the skin part, and both take the skin name as a string. They do the same thing. The only difference the docs give is that some systems leave `skinName` out when they dump data to the console. The convention is `globalSkin` for skins that change the main exterior paint and `skinName` for everything else.

## Material naming: three-part `mapTo`

A skin material's `mapTo` has three parts joined by dots:

```
<mapTo of the material being replaced>.<material slot>.<skin name>
```

The docs' example is `pickup.skin.ambulance`. Skin materials usually sit in a separate file called `skin.materials.json`.

The material slot comes from the part's `slotType`:

| `slotType` | Material slot |
| :--- | :--- |
| contains `skin_` (for example `skin_lights`) | the `slotType` itself |
| `paint_design` | `skin` |
| any, with a `skinType` key set | the `skinType` value |

`skinType` matters when `slotType` is a table, because a table cannot be a material slot. The docs' example gives a part the slot types `skin_nine_van` and `skin_nine_pickup`, sets `skinType` to `skin_body` and `skinName` to `van_a`, and so uses the material `nine_main.skin_body.van_a`.

```jsonc
"myvan_skin_stripes": {
  "information": {"authors": "Your Name", "name": "Stripes Livery", "value": 300},
  "slotType": "paint_design",
  "globalSkin": "stripes"
}
// skin.materials.json then defines a material whose mapTo is "myvan.skin.stripes"
```

In game 0.41.0.0 the Covet follows this pattern. Its 14 paint skins in `covet.jbeam` use `"slotType": "paint_design"` with a `globalSkin` value each, and `vehicles/covet/skin.materials.json` has a matching `covet.skin.<name>` material for each of the 14.

For a light skin (`slotType` `skin_lights`, `globalSkin` `lights_alt`), the docs replace four materials: `etki_lights`, `etki_lights_dmg`, `etki_lights_on` and `etki_lights_on_intense`, each with the suffix `.skin_lights.lights_alt`.

## Dynamic Textures

Dynamic Textures is the auxiliary skin behind the career livery editor. It is a part with `"slotType": "paint_design"`, `"globalSkin": "dynamicTextures"` and `"isAuxiliary": true` in its information block.

- `dynDecalMaterials` is an optional table of the materials it affects. Without it, the material named after the vehicle is used.
- It only works with slotType `paint_design` and does not work with `skinType`.

The Covet's version is `vehicles/covet/dynamicDecals/main.jbeam` in game 0.41.0.0.

## License plate modifiers

Both keys are global modifiers in the part root.

| Key | Default | Condition |
| :--- | :--- | :--- |
| `licenseplate_path` | `vehicles/common/licenseplates/default/licensePlate-default.json` | Only works when the part's slotType contains `licenseplate_design`. The common slot is `licenseplate_design_2_1` |
| `licenseplateFormat` | `30-15` | Picks a format from that JSON |

The official formats are `30-15` (US) and `52-11` (EU). Custom formats must be defined in the JSON. US plate parts usually leave `licenseplateFormat` out, and EU parts set `52-11`. The default only applies when the slotType contains `_licenseplate`, and because of part loading order you sometimes have to write `30-15` explicitly.

## Plate meshes

| Plate | Mesh | File (game 0.41.0.0) |
| :--- | :--- | :--- |
| US | `licenseplate` | `vehicles/common/licenseplate.dae` |
| EU | `licenseplate-52-11` and variants | `vehicles/common/licenseplates/driver_training/licenseplate-52-11.dae` |

The docs say the US mesh is in `empty.dae` in the root of the common folder. In game 0.41.0.0 there is no `empty.dae` in `common.zip`, and the `licenseplate` mesh is in `vehicles/common/licenseplate.dae`.

EU variants differ in curve. The suffix is the radius in metres, so smaller means more curved: `-r4`, `-r2`, `-r1_5`, `-r1`, `-r0_5`, `-r0_3`, plus `-b45`, which is bent in the middle. The docs list those 7 next to the straight plate. The 0.41.0.0 file also has a `-r0_2` variant.

If no variant fits the bumper, edit one and keep its material and UV map unchanged.

## Placing a plate

Add the plate mesh as a flexbody in the group of the bumper (or whatever part it hangs on), then place it with `pos` and turn it with `rot`. Rear plates are rotated 180 degrees on Z. EU plates may need different positions from US ones. See **Flexbodies & Props Binding**.

```jsonc
"flexbodies": [
  ["mesh", "[group]:", "nonFlexMaterials"],
  ["licenseplate-52-11-r2", ["myvan_bumper_R"], [], {"pos": {"x": 0, "y": 2.31, "z": 0.48}, "rot": {"x": 0, "y": 0, "z": 180}, "scale": {"x": 1, "y": 1, "z": 1}}]
]
```

<!-- beamgraph:sources:start -->

---

## Sources & verification status

Checked claim by claim on 2026-12-19: 1 partly right, 16 confirmed. Anything not listed here has not been checked yet. Full table: **Verification Ledger**.

**Partly right**

- US plate mesh licenseplate is in vehicles/common/licenseplate.dae; the docs' empty.dae does not exist. (game install: content/vehicles/common.zip!vehicles/common/licenseplate.dae). Measured: No empty.dae in common.zip; licenseplate.dae holds the licenseplate mesh (game 0.41.0.0).. **Correction:** Docs/report say the mesh is in empty.dae at the common root; in 0.41.0.0 it is vehicles/common/licenseplate.dae.

**Confirmed**

- Skins swap materials while equipped; they rank below glowMaps (replace all 3 outputs) and deformGroups (replace damaged variant). ([official docs](https://documentation.beamng.com/modding/vehicle/sections/skins/) § Skins)
- globalSkin and skinName are interchangeable; some systems omit skinName in console dumps; globalSkin for main exterior paint by convention. ([official docs](https://documentation.beamng.com/modding/vehicle/sections/skins/) § Global modifiers)
- Skin mapTo is <original mapTo>.<material slot>.<skin name>, e.g. pickup.skin.ambulance, usually in skin.materials.json. ([official docs](https://documentation.beamng.com/modding/vehicle/sections/skins/) § Material syntax)
- Material slot: slotType containing skin_ is the slot; paint_design gives skin; skinType overrides, needed when slotType is a table. ([official docs](https://documentation.beamng.com/modding/vehicle/sections/skins/) § Material syntax)
- Docs skinType example: slotType table skin_nine_van/skin_nine_pickup, skinType skin_body, skinName van_a uses nine_main.skin_body.van_a. ([official docs](https://documentation.beamng.com/modding/vehicle/sections/skins/) § Advanced examples)
- Covet's 14 paint skins in covet.jbeam use slotType paint_design with globalSkin, and skin.materials.json has 14 matching covet.skin.<name> materials. (game install: content/vehicles/covet.zip!vehicles/covet/covet.jbeam; content/vehicles/covet.zip!vehicles/covet/skin.materials.json). Measured: 14 globalSkin values (zxi, gtz, ... police) and 14 covet.skin.* mapTo values match (game 0.41.0.0).
- Light skin example replaces etki_lights, _dmg, _on and _on_intense with suffix .skin_lights.lights_alt. ([official docs](https://documentation.beamng.com/modding/vehicle/sections/skins/) § Advanced examples)
- Dynamic Textures: auxiliary skin, slotType paint_design, globalSkin dynamicTextures; dynDecalMaterials optional (default material named after vehicle); not compatible with skinType. ([official docs](https://documentation.beamng.com/modding/vehicle/sections/skins/) § Dynamic Textures)
- Covet's Dynamic Textures part is dynamicDecals/main.jbeam with paint_design, dynamicTextures and isAuxiliary. (game install: content/vehicles/covet.zip!vehicles/covet/dynamicDecals/main.jbeam). Measured: slotType paint_design, globalSkin dynamicTextures, isAuxiliary present (game 0.41.0.0).
- licenseplate_path defaults to vehicles/common/licenseplates/default/licensePlate-default.json and only works if slotType contains licenseplate_design. ([official docs](https://documentation.beamng.com/modding/vehicle/sections/licenseplates/) § Global modifiers)
- licenseplateFormat defaults to 30-15; official 30-15 (US) and 52-11 (EU); default only applies with _licenseplate in slotType, so 30-15 is sometimes set explicitly. ([official docs](https://documentation.beamng.com/modding/vehicle/sections/licenseplates/) § Global modifiers)
- EU plates are in vehicles/common/licenseplates/driver_training/licenseplate-52-11.dae. (game install: content/vehicles/common.zip!vehicles/common/licenseplates/driver_training/licenseplate-52-11.dae). Measured: File present at this path (game 0.41.0.0).
- Docs list straight plus r4, r2, r1_5, r1, r0_5, r0_3 (radius m) and b45 (bent). ([official docs](https://documentation.beamng.com/modding/vehicle/sections/licenseplates/) § License plate models)
- The 0.41 EU plate file also contains a licenseplate-52-11-r0_2 variant. (game install: content/vehicles/common.zip!vehicles/common/licenseplates/driver_training/licenseplate-52-11.dae). Measured: Node ids include licenseplate-52-11-r0_2 besides the documented ones (game 0.41.0.0).
- Custom plate variants work if material and UV map stay unchanged. ([official docs](https://documentation.beamng.com/modding/vehicle/sections/licenseplates/) § License plate models)
- Plate mesh goes in as a flexbody in the bumper's group, placed with pos, rear plates rotated 180 on Z. ([official docs](https://documentation.beamng.com/modding/vehicle/sections/licenseplates/) § Examples)

<!-- beamgraph:sources:end -->

---

## Skins, Dynamic Decals & Skia License Plates

<!-- beamgraph:status:start -->
> [!success] Checked: 18 statements, last on 2026-12-19
> 15 confirmed, 3 corrected after the check. 4 of them measured in a game install. Details in **the list at the end**.
<!-- beamgraph:status:end -->

BeamNG draws custom vehicle liveries with `UV1` + `colorPaletteMap`, plus `@DynamicTexture*` tokens for the Livery Creator. Custom license plates are rendered from Skia templates (`*.sktemplate.json`, `version: 3`).

## 1. Skins and dynamic decal material tokens

- Static skins (`UV1`): make a second UV channel (`UVMap.001`) with no overlapping shells. On paintable stages, use `colorPaletteMap` (`*.color.png`, sRGB BC7) with `"colorPaletteMapUseUV": 1`, `"metallicFactor": 1` and `"clearCoatFactor": 1`. Instance colour (`instanceDiffuse`) is optional on palette stages, and official content ships with and without it. Layers without a palette need it (**main.materials.json (PBR 1.5)**).
- Livery Creator and dynamic decals: reference the runtime tokens `@DynamicTextureBaseColor`, `@DynamicTextureColorPalette`, `@DynamicTextureMetallic` and `@DynamicTextureRoughness` in your skin material, so decals the player places are composited onto `UV1`.

## 2. Skia license plates (`version: 3`)

The old HTML/JSON plate generators are deprecated. Current plate mods live under `/vehicles/common/licenseplates/<plate_name>/` and pair a `.sktemplate.json` layout with a small `.jbeam` part (`slotType: "licenseplate_design_2_1"`).

### Plate formats and sizes

| Format code | Pixel size | Region |
| :--- | :--- | :--- |
| `30-15` | `512 × 256` | Standard US / North American plate |
| `52-11` | `1024 × 196` | Standard EU / elongated plate |

### Minimal `*.sktemplate.json` (`version: 3`)

```json
{
  "name": "my_plate",
  "version": 3,
  "type": "licenseplate",
  "vars": {
    "plate": { "type": "string", "charsets": { "d": "0123456789" }, "default": "AAA-{d}{d}{d}{d}", "maxLength": 8 },
    "stickerColor": { "preset": ["#2b6cff", "#24a148", "#f1c21b"] }
  },
  "format": {
    "30-15": {
      "size": [512, 256],
      "background": "vehicles/common/licenseplates/my_plate/my_plate_bg_d.png",
      "finish": { "metallic": 0.15, "fgRoughness": 0.35 },
      "root": {
        "style": { "flexDirection": "column", "justifyContent": "center", "alignItems": "center", "width": "100%", "height": "100%" },
        "children": [
          { "type": "text", "text": "{plate}", "font": "plate", "style": { "color": "#1c2430" } }
        ]
      }
    }
  }
}
```
- Each `{token}` in `plate.default` needs an entry in `charsets`, and the game picks one random character from it. There is no built-in `{d}`: without `charsets` the game leaves the braces in the text (game 0.41.0.0, `lua/ge/extensions/core/skiaTemplate.lua`). The official templates define `d` as `0123456789`, `c` as `A` to `Z` and sometimes `D` as `123456789`. Text outside braces, such as `AAA-`, is kept as it is.
- A vehicle that is replaced keeps the plate text it already had. A new design changes the look of the plate, not the text on it.
- The `stickerColor` variable follows the `preset` pattern from the docs' plate text page. No official template in 0.40.6.0 has a `stickerColor` variable, so treat it as an example name.
- Flexbox layout (`style`): supports `flexDirection`, `justifyContent`, `width`/`height` (pixels or `"50%"`), `flexGrow` (documented; no official vehicle plate template uses it, but the game's own `art/sktemplates/multiplayer-nametag.sktemplate.json` in `gameengine.zip` does, game 0.40.6.0), `aspectRatio`, and `#rrggbb`/`rgb()`/named colours.
- Fonts: use the built-in `"plate"`, a vector font file, or a BMFont JSON (`chars`: `id`, `x`, `y`, `width`, `height`, `xoffset`, `yoffset`, `xadvance`) together with `fontAtlas`.
- Optional Lua logic: add `"logic": "vehicles/common/licenseplates/my_plate/plate_logic"` to change variables from the text the player types.
- Fallback for a custom physical format: name the material `licenseplate-WIDTH-HEIGHT` (cm) and supply `/vehicles/common/licenseplates/default/licensePlate-default-%NEW_FORMAT%.sktemplate.json`.
- Rendering changes in v0.40.4 and v0.40.5: modded plates render with correct sRGB colour profiles (`v0.40.4`) and a reduced normal strength (`v0.40.5`). See `07 - Golden Starters/Starter - Skia License Plate.sktemplate.json` and `Starter - License Plate Part.jbeam`.

<!-- beamgraph:sources:start -->

---

## Sources & verification status

Checked claim by claim on 2026-12-12: 1 contradicted, 2 partly right, 15 confirmed. Anything not listed here has not been checked yet. Full table: **Verification Ledger**.

**Contradicted**

- vars.plate uses a "pattern" key (e.g. AAA-0000) ([official docs](https://documentation.beamng.com/modding/vehicle/tutorials/license-plate-tutorial/generating-plate-text/)). **Correction:** Use "plate": {"default": "AAA-{d}{d}{d}{d}", "charsets": {...}}.

**Partly right**

- Format block keys metallic and fgRoughness directly under the format ([official docs](https://documentation.beamng.com/modding/vehicle/tutorials/license-plate-tutorial/template-reference/) § Per-format fields). **Correction:** Move metallic/fgRoughness into "finish": {...}.
- Skia template keys flexGrow and stickerColor (game install: gameengine.zip art/sktemplates/*.sktemplate.json (2 files); vehicle *.sktemplate.json; lua/ge/extensions/core/skiaTemplate.lua). Measured: flexGrow is used once in multiplayer-nametag.sktemplate.json. stickerColor occurs in no official template or Lua; it is a template variable name from a docs example, not a layout key.. **Correction:** flexGrow is a real style key (used in an official game template). stickerColor is only an example variable name.

**Confirmed**

- colorPaletteMapUseUV: 1 uses the second UV set (UV1) for skins/palette ([official docs](https://documentation.beamng.com/modding/file_formats/materials/) § colorPaletteMapUseUV)
- Skia plate templates are *.sktemplate.json with "version": 3 and "type": "licenseplate" ([official docs](https://documentation.beamng.com/modding/vehicle/tutorials/license-plate-tutorial/creating-your-first-plate/))
- Formats 30-15 = 512x256 (US) and 52-11 = 1024x196 (EU) ([official docs](https://documentation.beamng.com/modding/vehicle/tutorials/license-plate-tutorial/creating-your-first-plate/) § Formats)
- Plate part uses slotType licenseplate_design_2_1 and key licenseplate_path ([official docs](https://documentation.beamng.com/modding/vehicle/tutorials/license-plate-tutorial/creating-your-first-plate/) § JBeam part)
- Plate mods live under /vehicles/common/licenseplates/<plate_name>/ ([official docs](https://documentation.beamng.com/modding/vehicle/tutorials/license-plate-tutorial/creating-your-first-plate/) § Folder)
- Legacy HTML/JSON plate generators deprecated ([patch notes](https://beamng.com/game/news/patch/beamng-drive-v0-39) § Modding)
- stickerColor-like vars use "preset" list ([official docs](https://documentation.beamng.com/modding/vehicle/tutorials/license-plate-tutorial/generating-plate-text/))
- Flexbox style supports flexDirection, justifyContent, width/height px or %, flexGrow, aspectRatio; colours #rrggbb/rgb()/named ([official docs](https://documentation.beamng.com/modding/vehicle/tutorials/license-plate-tutorial/template-reference/) § Flexbox / Colour)
- Fonts: built-in 'plate', vector font file, or BMFont JSON (chars id,x,y,width,height,xoffset,yoffset,xadvance) with fontAtlas ([official docs](https://documentation.beamng.com/modding/vehicle/tutorials/license-plate-tutorial/template-reference/) § Font options)
- Optional "logic" Lua path ([official docs](https://documentation.beamng.com/modding/vehicle/tutorials/license-plate-tutorial/template-reference/) § Top-level fields)
- Custom format: material licenseplate-WIDTH-HEIGHT (cm) + /vehicles/common/licenseplates/default/licensePlate-default-%NEW_FORMAT%.sktemplate.json ([official docs](https://documentation.beamng.com/modding/vehicle/tutorials/license-plate-tutorial/template-reference/) § Custom format naming)
- v0.40.4 modded plates render with correct sRGB; v0.40.5 toned down plate normal strength ([patch notes](https://beamng.com/game/news/patch/beamng-drive-v0-40-4) § Vehicles / Modding)
- Skia plate templates: *.sktemplate.json, version 3, type licenseplate, format 30-15 (game install: vehicles/common/licenseplates/*/licensePlate-default.sktemplate.json). Measured: 19 .sktemplate.json files; the sampled one has version 3, type 'licenseplate', format ['30-15'] and top-level keys format, name, preview, type, vars, version. licenseplate_path occurs as a part key in 10 parts.
- Every {token} in a plate template's vars.plate.default needs a charsets entry; there is no built-in {d}, and an undefined token stays in the text with its braces (game install: scripts/test_ui_starters_ingame.py, covet on gridmap_v2, game 0.41.0.0, 2026-12-19). Measured: skiaTemplate.lua generateVarText replaces a token only from vars.plate.charsets (or the vid and vname tokens) and otherwise returns '{token}'. With charsets d = 0123456789 the starter gave the text AAA-8668 on a newly spawned Covet. Official templates define c, d and sometimes D.
- A replaced vehicle keeps its plate text; a new plate design changes the plate's look, not its text (game install: scripts/test_ui_starters_ingame.py, covet on gridmap_v2, game 0.41.0.0, 2026-12-19). Measured: After core_vehicles.replaceVehicle with the plate part, licenseDesign was the starter's template but licenseText was still the earlier car's '33207-pi'; makeVehicleLicenseText in core/vehicles.lua returns the existing licenseText before it generates one.

<!-- beamgraph:sources:end -->

---

## Texture Suffixes, DDS Cooking & Streaming

<!-- beamgraph:status:start -->
> [!success] Checked: 14 statements, last on 2026-12-12
> 11 confirmed, 3 corrected after the check. Details in **the list at the end**.
<!-- beamgraph:status:end -->

BeamNG's Texture Cooker reads the suffix in the file name of each 8-bit PNG source texture. From it, the cooker sets the colour space, channel handling, mipmaps and the GPU block compression of the `.dds` file.

## Texture Cooker suffixes (official table)

| Postfix | Source PNG format | Colour space | Cooked DDS | Typical maps |
| :--- | :--- | :--- | :--- | :--- |
| `*.color.png` | RGB / RGBA 8-bit | sRGB | BC7 sRGB | Base Color, Detail Base Color, Color Palette (official examples; see the note below) |
| `*.normal.png` | RGB 8-bit (OpenGL `Y+`) | Linear | BC5 (`R=X, G=Y`) | Normal, Detail Normal, Clear Coat Normal |
| `*.data.png` (grayscale) | Grayscale 8-bit | Linear | BC4 | Roughness, Metallic, AO, Opacity, Clear Coat, Height |
| `*.data.png` (RGB/RGBA) | RGB / RGBA 8-bit | Linear | BC7 | Emissive (per the Cooker table; see the note below), multi-channel linear data |
| `*.dataR.png` | RGB / RGBA 8-bit | Linear | BC4 (red only) | A single-channel map exported from a tool that only writes RGB |

> The docs disagree with themselves here. The Texture Cooker table lists Color Palette and Emissive under `.data.png`, but the official material examples use `.color.png` for palette maps (e.g. `ardente_main_p.color.png`) and emissive maps (`example_lights_g.color.png`). Follow the vanilla files: in game 0.41.0.0, official vehicle materials name a `.color.png` emissive map 448 times and a `.data.png` one 13 times. BeamGraph's starters and the example kart use `.color.png`.

## Rules and converting old textures

1. Normal maps are OpenGL (`Y+`), cooked to BC5 (`R=X, G=Y`):
   - If bumps look upside down in sunlight, flip the green channel (`Y`) and save again as `*.normal.png`.
   - Converting old DDS normals: `GFXFormat3Dc` stores the channels swapped as `G, R` (swap R ↔ G). `GFXFormatDXT5nm` stores `A=X, G=Y` (repack as `R=A, G=G`). Save the result as an 8-bit linear RGB `*.normal.png`.
2. RGB `.data.png` files waste VRAM. A roughness, metallic, AO or opacity map saved as an RGB PNG makes `*.data.png` cook to BC7, which takes 2 to 4× the VRAM of BC4. The official docs give both figures: the Texture Cooker page says four times, and the Material and Mesh Optimization page says about twice. Export single-channel maps as true 8-bit grayscale `*.data.png`, or rename them to `*.dataR.png` (always BC4 from the red channel).
3. Sizes and streaming:
   - The minimum size is `16×16`. Use power-of-two sizes (`128`–`4096`), no indexed PNG-8, and no spaces in file names.
   - Texture streaming requires Vulkan or Direct3D 12 and uses the mipmaps in the cooked `.dds` files (`Low` = half resolution, `Lowest` = quarter resolution). Keep `.png` paths in the JSON. Release ZIPs ship the cooked `.dds` files and leave out the source PNGs.

<!-- beamgraph:sources:start -->

---

## Sources & verification status

Checked claim by claim on 2026-12-12: 3 partly right, 11 confirmed. Anything not listed here has not been checked yet. Full table: **Verification Ledger**.

**Partly right**

- Color Palette maps use *.color.png (sRGB BC7) ([official docs](https://documentation.beamng.com/modding/materials/texture_cooker/) § suffix table). **Correction:** Flag as docs-inconsistent; follow vanilla files (examples use .color.png).
- Emissive maps belong under RGB .data.png (BC7 linear) ([official docs](https://documentation.beamng.com/modding/materials/texture_cooker/) § suffix table). **Correction:** The docs disagree: the cooker table puts emissive under RGB .data.png, the official emissive example uses .color.png. BeamGraph's starters follow the example (.color.png).
- Ship cooked .dds files alongside .png references in release ZIPs ([official docs](https://documentation.beamng.com/modding/materials/texture_cooker/) § Shipping cooked files). **Correction:** Ship cooked .dds and omit source PNGs from release zips (JSON still references .png).

**Confirmed**

- .color.png -> sRGB BC7 ([official docs](https://documentation.beamng.com/modding/materials/texture_cooker/) § suffix table)
- .normal.png -> linear BC5, OpenGL Y+ (R=X, G=Y) ([official docs](https://documentation.beamng.com/modding/materials/texture_cooker/) § suffix table / normal maps)
- Grayscale .data.png -> BC4; RGB/RGBA .data.png -> BC7; mis-saved RGB single-channel maps cost 4x memory ([official docs](https://documentation.beamng.com/modding/materials/texture_cooker/) § Grayscale vs RGB .data.png)
- .dataR.png -> BC4 from red channel only ([official docs](https://documentation.beamng.com/modding/materials/texture_cooker/) § suffix table)
- Legacy GFXFormat3Dc stores G,R (swap); GFXFormatDXT5nm stores A=X,G=Y (repack R=A); save as 8-bit RGB *.normal.png ([official docs](https://documentation.beamng.com/modding/materials/legacy_normals/) § Legacy conversions)
- Minimum texture size 16x16 ([official docs](https://documentation.beamng.com/modding/materials/texture_cooker/) § Minimum size)
- Power-of-two sizes only (128-4096) ([official docs](https://documentation.beamng.com/modding/materials/vehicle/common_issues/) § NO TEXTURE)
- No indexed PNG-8, no spaces in filenames ([official docs](https://documentation.beamng.com/modding/materials/texture_cooker/) § Key points)
- Texture streaming requires Vulkan or Direct3D 12 ([official docs](https://documentation.beamng.com/modding/materials/texture_streaming/))
- Texture Quality Low = half res, Lowest = quarter res ([official docs](https://documentation.beamng.com/modding/materials/texture_streaming/) § Texture Quality)
- Texture Cooker relies on filename postfixes on 8-bit PNGs ([official docs](https://documentation.beamng.com/modding/materials/texture_cooker/))

<!-- beamgraph:sources:end -->

---

## `main.materials.json` (PBR 1.5)

<!-- beamgraph:status:start -->
> [!success] Checked: 24 statements, last on 2026-12-12
> 14 confirmed, 10 corrected after the check. 6 of them measured in a game install. Details in **the list at the end**.
<!-- beamgraph:status:end -->

`main.materials.json` defines the surface materials for vehicles, props and level meshes in the Materials v1.5 format (`"version": 1.5`). "PBR 1.5" is shorthand used in this vault, not an official BeamNG name.

## How it connects

- Incoming (`mapTo`): matches the exact Blender material slot name exported by **blender5-collada Workflow**.
- Outgoing (textures): always give full VFS `.png` paths (for example `/vehicles/my_car/my_car_main_b.color.png`). BeamNG loads the cooked `.dds` files on disk automatically (**Texture Suffixes & DDS Cooking**).
- Outgoing (lighting): JBeam `glowMap` swaps in the emissive `"on"` and `"on_intense"` variants (**GlowMaps & Vehicle Lighting**). Dummy materials are no longer needed for a vehicle's own glowMap key materials, which the game generates, but the glowMaps page says materials in the `common` folder still need them (the docs disagree; see **Mod Migration Guide (v0.37 to v0.40)**). In game 0.41.0.0 most official vehicles ship no material for their glowMap keys.
- `persistentId`: optional in vehicle materials, but not dead. Measured on game 0.40.6.0: 11 of 3,652 official vehicle materials carry it, level `materials.json` files carry it about 1,700 times, and all 191 terrain materials have it. The world editor Lua treats it as the object's persistent ID and reads and sets it. Leaving it out of a vehicle material is fine; do not strip it from level files.

## 2-layer vehicle paint setup

Keep layer 1 unmasked (paint over the whole surface) and put the alpha-masked details of layer 2 (trim, seals, panel lines) on top of it. If you mask the base paint layer, white seams appear around body panels when lower mipmaps load at lower Texture Quality settings:

```json
{
  "my_car_main": {
    "name": "my_car_main",
    "mapTo": "my_car_main",
    "class": "Material",
    "version": 1.5,
    "dynamicCubemap": true,
    "activeLayers": 2,
    "Stages": [
      {
        "baseColorMap": "/vehicles/my_car/my_car_main_b.color.png",
        "normalMap": "/vehicles/my_car/my_car_main_nm.normal.png",
        "ambientOcclusionMap": "/vehicles/my_car/my_car_main_ao.data.png",
        "roughnessMap": "/vehicles/my_car/my_car_main_r.data.png",
        "metallicMap": "/vehicles/my_car/my_car_main_m.data.png",
        "colorPaletteMap": "/vehicles/my_car/my_car_main_palette.color.png",
        "colorPaletteMapUseUV": 1,
        "metallicFactor": 1,
        "roughnessFactor": 1,
        "clearCoatFactor": 1,
        "clearCoatRoughnessFactor": 0.05
      },
      {
        "baseColorMap": "/vehicles/my_car/my_car_details_b.color.png",
        "normalMap": "/vehicles/my_car/my_car_details_nm.normal.png",
        "opacityMap": "/vehicles/my_car/my_car_details_o.data.png",
        "roughnessMap": "/vehicles/my_car/my_car_details_r.data.png",
        "metallicMap": "/vehicles/my_car/my_car_details_m.data.png"
      },
      {},
      {}
    ]
  }
}
```

## Materials v1.5 rules and special surfaces

- Paintable layers (palette and factors):
  1. With a `colorPaletteMap`, the paint comes from the palette (R/G/B → paints 1 to 3). Setting instance colour on top is optional, and official content ships both patterns: in game 0.40.6.0, 520 of 831 palette stages set `"instanceDiffuse": true` and 311 do not. The docs paint example leaves it out. A layer without a palette needs instance colour to take the player's paint. Use the key `instanceDiffuse`. Newer docs examples write `instanceBaseColor`, but no official vehicle material or Lua file in 0.40.6.0 uses that name.
  2. Set `"metallicFactor": 1` and `"clearCoatFactor": 1`. Both default to `0`, which multiplies the player's paint metallic and clearcoat down to zero.
  3. To separate individual paint channels, use `paletteBaseColor`, `paletteMetallic`, `paletteRoughness`, `paletteClearCoat` and `paletteClearCoatRoughness` (all default to `true`).
- Glass and translucent surfaces: set `"translucent": true`, `"translucentBlendOp": "PreMulAlpha"`, `"castShadows": false`, `"translucentRecvShadows": true`, and supply an `opacityMap`. For decals and stickers with `"translucentZWrite": true`, `"LerpAlpha"` is recommended (not required; the official decal example leaves out the blend op).
- Foliage and subsurface scattering: subsurface scattering needs both Double Sided and Invert Backface Normals. The JSON key spellings `doubleSided` / `invertBackFaceNormals` are not yet confirmed against vanilla files.
- Physical emissives (v0.39+): keep the RGB values of emissive textures in the normal SDR range and set the brightness only with `emissiveIntensityNits`. Leave `emissiveIgnoreExposure` off for vehicle lights. It switches brightness to display-relative units, where `1` ≈ white, and is meant for UI markers only. It is a per-layer flag (the Material Editor's "Ignore Exposure" checkbox and a shader flag in game 0.40.6.0). No official vehicle or level material sets it, and the shorter name `ignoreExposure` does not exist.
- Retroreflectivity: use `retroreflectivity` (`0`–`1`), plus an optional `retroreflectiveColor` filter, for plates, signs and taillight reflectors. Retroreflective materials do not support translucency.
- Dynamic skin textures: livery and decal setups bind `@DynamicTextureBaseColor`, `@DynamicTextureColorPalette`, `@DynamicTextureMetallic` and `@DynamicTextureRoughness`.

<!-- beamgraph:sources:start -->

---

## Sources & verification status

Checked claim by claim on 2026-12-12: 4 contradicted, 6 partly right, 14 confirmed. Anything not listed here has not been checked yet. Full table: **Verification Ledger**.

**Contradicted**

- "instanceDiffuse": true is REQUIRED on paintable stages, else the paint selector will not colorize ([official docs](https://documentation.beamng.com/modding/materials/materials_1.5/) § Instance BaseColor). **Correction:** With colorPaletteMap, paint comes from the palette (R/G/B -> paints 1-3) plus metallicFactor/clearCoatFactor = 1, and instanceDiffuse is optional there: game 0.40.6.0 ships 520 palette stages with it and 311 without (F-install-011). Palette-less instance-coloured layers need it. Remove lint error 'colorPaletteMap without instanceDiffuse'.
- v1.5 key for instance colour is instanceDiffuse ([official docs](https://documentation.beamng.com/modding/materials/vehicle/typicalmaterials/) § Dynamic texture (skin) example). **Correction:** Install beats docs: in game 0.40.6.0 instanceDiffuse is set on 520 of 831 palette stages and instanceBaseColor occurs in no official vehicle material or Lua file (F-install-011, G-install-018). Use instanceDiffuse; instanceBaseColor appears only in newer docs examples.
- persistentId fields are no longer used by the engine and should be removed (game install: vehicle *materials.json (3,652 materials), level non-terrain materials.json (479 files), art/terrains materials (191); lua/ge/extensions/editor/api/material.lua, terrainMaterialsEditor.lua). Measured: persistentId: 11 vehicle materials, ~1,682 entries in level materials, 191/191 terrain materials, tens of thousands of level objects. Editor Lua treats it as the SimObject persistent ID and sets/reads it.. **Correction:** persistentId is a live object ID field. It is optional in vehicle materials (official ones almost all omit it) but should not be stripped from level files.
- instanceDiffuse is required on colorPaletteMap stages (game install: 358 *materials.json files, 831 stages with colorPaletteMap). Measured: 520 palette stages set instanceDiffuse and 311 do not. instanceBaseColor is not used in any official vehicle material in this version. metallicFactor is 1 on 710 of the 831 and clearCoatFactor is 1 on 597.. **Correction:** Optional: both patterns ship in official content. Use the key instanceDiffuse (instanceBaseColor does not occur in 0.40.6.0 vehicle files).

**Partly right**

- Material format is called 'PBR 1.5' with "version": 1.5 ([official docs](https://documentation.beamng.com/modding/materials/materials_1.5/) § Materials v1.5). **Correction:** Call it 'Materials v1.5' ("version": 1.5); 'PBR 1.5' is vault shorthand, not an official name.
- Dummy (empty) materials for glowMap are no longer needed ([official docs](https://documentation.beamng.com/modding/materials/vehicle/typicalmaterials/) § Dummy). **Correction:** Remove a dummy only when it is a vehicle-local glowMap key material that the game generates; keep dummy materials for anything in vehicles/common/. In game 0.41.0.0 most official vehicles no longer ship dummies for their glowMap keys.
- Decals with translucentZWrite: true should use LerpAlpha ([official docs](https://documentation.beamng.com/modding/materials/materials_1.5/) § Alpha Blend Mode / Z-Write). **Correction:** LerpAlpha is recommended (not required) with Z-Write; official decal example omits the blend op.
- Subsurface scattering requires doubleSided: true and invertBackFaceNormals: true ([official docs](https://documentation.beamng.com/modding/materials/materials_1.5/) § Subsurface Scattering). **Correction:** Rule is right; verify exact JSON key casing against vanilla files.
- Leave 'ignoreExposure' OFF for vehicle lights; it makes brightness display-relative (1 ~ white) for UI markers ([official docs](https://documentation.beamng.com/modding/file_formats/materials/) § emissiveIgnoreExposure). **Correction:** Use key name emissiveIgnoreExposure; fix lint_mod.py which checks st.get('ignoreExposure').
- Exposure key emissiveIgnoreExposure (or ignoreExposure) on emissive stages (game install: vehicle and level materials.json (keys counted); shaders/common/material/shadergen/*.hlsl; lua/ge/extensions/editor/materialEditor.lua). Measured: emissiveIgnoreExposure is a real per-layer field (Material Editor 'Ignore Exposure' checkbox, shader flag) but no official vehicle or level material sets it. 'ignoreExposure' exists nowhere.. **Correction:** The key is emissiveIgnoreExposure only (per layer). ignoreExposure is not a key. Official emissive stages do not use it.

**Confirmed**

- Stage key names baseColorMap, normalMap, roughnessMap, metallicMap, ambientOcclusionMap, opacityMap, colorPaletteMap, colorPaletteMapUseUV, metallicFactor, roughnessFactor, clearCoatFactor exist ([official docs](https://documentation.beamng.com/modding/materials/vehicle/typicalmaterials/) § Main paint (ardente_main) / palette example)
- clearCoatRoughnessFactor is a valid stage key (game install: vehicles/*/main.materials.json, game 0.40.6.0 (What Official Content Uses)). Measured: Not seen in the file-format field table or examples fetched (clearCoatMap and paletteClearCoatRoughness appear instead).
- metallicFactor and clearCoatFactor default to 0 and must be 1 on paintable layers ([official docs](https://documentation.beamng.com/modding/materials/materials_1.5/) § Palette Metallic / Palette Clear Coat)
- paletteBaseColor, paletteMetallic, paletteRoughness, paletteClearCoat, paletteClearCoatRoughness all default true ([official docs](https://documentation.beamng.com/modding/file_formats/materials/) § field table)
- Layer 1 unmasked paint, Layer 2 alpha-masked details; masking base paint causes white/bright seams at lower Texture Quality mips ([official docs](https://documentation.beamng.com/modding/materials/vehicle/typicalmaterials/) § Main paint example)
- activeLayers: 2 and dynamicCubemap: true used on 2-layer vehicle materials ([official docs](https://documentation.beamng.com/modding/materials/vehicle/typicalmaterials/) § Main paint example)
- Always reference .png (never .dds) in materials; game loads cooked .dds automatically ([official docs](https://documentation.beamng.com/modding/materials/texture_cooker/) § Material references)
- Glass: translucent true, translucentBlendOp PreMulAlpha, castShadows false, translucentRecvShadows true, opacityMap ([official docs](https://documentation.beamng.com/modding/materials/vehicle/typicalmaterials/) § Transparent glass)
- v0.39+ emissive: keep textures SDR, set brightness via emissiveIntensityNits ([official docs](https://documentation.beamng.com/modding/materials/vehicle/typicalmaterials/) § Emissive (lights))
- retroreflectivity 0-1 with optional retroreflectiveColor ([official docs](https://documentation.beamng.com/modding/materials/materials_1.5/) § Retro Reflectivity)
- Dynamic skin tokens @DynamicTextureBaseColor, @DynamicTextureColorPalette, @DynamicTextureMetallic, @DynamicTextureRoughness ([official docs](https://documentation.beamng.com/modding/materials/vehicle/typicalmaterials/) § Dynamic texture (skin) / common references)
- mapTo must match the exact mesh material slot name ([official docs](https://documentation.beamng.com/modding/materials/vehicle/common_issues/) § NO MATERIAL)
- Materials declare version 1.5 (game install: 3,652 materials). Measured: 3,200 materials have version 1.5; 452 have no version key. persistentId appears on 11 materials.
- emissiveIgnoreExposure is a material key (game install: lua/ge/extensions/editor/materialEditor.lua). Measured: The material editor exposes emissiveIgnoreExposure as the 'Ignore Exposure' checkbox. No official vehicle material sets it. instanceBaseColor occurs nowhere in the Lua folder or vehicle files; instanceDiffuse does.

<!-- beamgraph:sources:end -->

---


# Section: 04 - Configs, Lua & Gameplay

## Bus Routes (buslines.json)

<!-- beamgraph:status:start -->
> [!success] Checked: 10 statements, last on 2026-12-14
> 8 confirmed, 2 corrected after the check. Details in **the list at the end**.
<!-- beamgraph:status:end -->

> Researched 2026-12-14 · Game version in sources: not stated (bus page last modified 2025-01-24). Inline markers like [S1] point to the Sources list at the end of this note.


Bus routes let a level offer bus-driver gameplay: the player drives a city bus along a route and stops at marked bus stops. A route is described in a JSON file in the level's `buslines` folder, and each stop is a Lua trigger placed in the World Editor whose name matches an entry in the route's task list. Read this when you add bus routes to a custom map or repair a broken one.

## Files and folders

- Route file: `<levelName>.buslines.json` in a `buslines` folder inside the level folder, e.g. `levels/smallgrid/buslines/` [S1]. The level gameplay-data page also lists `*.buslines.json` under `buslines/` [S2].
- The file name must be unique [S1].
- Official levels in game 0.40.6.0 ship 5 `*.buslines.json` files (**What Official Content Uses (game 0.40.6.0)**).
- The bus page writes the folder once as "bus lines" (with a space) in its first step; the path examples and [S2] use `buslines` [S1][S2].
- The page also shows a bus scenario file, `scenarios/bus/bus_level.json`, which selects the default route with `busdriver.routeID` and `busdriver.variance`, loads the `busdriver` extension, and has `radiusMultiplierAI` and `statistics` keys [S1].

## buslines.json structure

Top level [S1]:
- `version`: number (the page uses `1`)
- `routes`: array of route objects

Per route [S1]:
- `routeID`: a number written as a string, e.g. `"101"`
- `variance`: string that tells variants of the same routeID apart
- `direction`: display label (usually one per travel direction)
- `routeColor`: HTML hex colour
- `vehicle`: `model` (`citybus`) and `config` (`base`)
- `tasklist`: array of bus-stop trigger names, no spaces
- `spawnLocation`: `pos` (x, y, z) plus either `rotAngAxisF` (axis x, y, z and angle w in degrees; recommended) or `rot` (quaternion)
- `requiredWaypoints` (optional): waypoint lists that must be passed, with a `failmsg`
- `navhelp` (optional): per-stop waypoint arrays for the navigation arrow
- `previews`: image file names (shown in the example only)

## Placing bus stops (World Editor)

1. In the Scene Tree, create a folder `busstops` under `ScenarioObjectsGroup` [S1].
2. Add a LUA Trigger at each stop, named exactly like its `tasklist` entry [S1]. This is a level trigger object, not the vehicle `triggers2` section (**Triggers2 & Interaction Maps**). Official level files in 0.40.6.0 contain no class named after a Lua trigger; the trigger classes found are `BeamNGTrigger` (170) and `BeamNGEnvTrigger` (1) (**What Official Content Uses (game 0.40.6.0)**). So the editor's LUA Trigger is probably saved as `BeamNGTrigger`; check in your install.
3. Scale the box: X = vehicle width, Y = vehicle length, extend slightly below ground [S1].
4. Set TriggerType `Box`, TriggerMode `Contains`, TriggerTestType `Bounding box`, TickPeriod `1000` [S1].
5. Add dynamic fields `type` = `busstop` and `stopName` = the display name [S1].
6. For `spawnLocation`, place the vehicle and copy its transform from the Inspector [S1].

## Relation to missions

The gameplay-data page lists `busMode` among mission type folders [S2] (see **Missions & Legacy Scenarios**), while the bus page describes the scenario + `busdriver` extension setup [S1]. The docs do not explain how the two relate; check a stock level in the user's install.

## Common mistakes

- Trailing commas: the documented example contains them, and strict JSON parsers reject them [S1]. (BeamNG's own loader may tolerate them; unconfirmed.)
- `tasklist` names that do not match trigger names exactly, or contain spaces [S1].
- The guidelines misspell the key as `routesID` once; the correct key is `routeID` [S1].

## For AI agents

- Path: `levels/<level>/buslines/<level>.buslines.json` [S1].
- Required route keys to emit: `routeID` (string), `variance`, `direction`, `routeColor`, `vehicle{model,config}`, `tasklist[]`, `spawnLocation{pos, rotAngAxisF|rot}` [S1].
- Each `tasklist` entry needs a matching LUA Trigger with dynamic fields `type=busstop`, `stopName` [S1]. You cannot create these by editing the JSON alone; they live in the level scene.
- Verify: open a stock level's `buslines` folder in the user's install and compare key spelling.

## Sources
- [S1] Bus Routes: https://documentation.beamng.com/modding/gamemodes/buslines/ (official)
- [S2] Level Gameplay Data: https://documentation.beamng.com/modding/levels/gameplay_data/ (official)

<!-- beamgraph:sources:start -->

---

## Sources & verification status

Checked claim by claim on 2026-12-14: 2 partly right, 8 confirmed. Anything not listed here has not been checked yet. Full table: **Verification Ledger**.

**Partly right**

- A bus scenario file selects the default route via busdriver.routeID and busdriver.variance and loads the busdriver extension. ([official docs](https://documentation.beamng.com/modding/gamemodes/buslines/))
- busMode is listed as a mission type, relation to busdriver scenario not explained. ([official docs](https://documentation.beamng.com/modding/levels/gameplay_data/))

**Confirmed**

- Bus routes are defined in <levelName>.buslines.json inside the level's buslines folder. ([official docs](https://documentation.beamng.com/modding/gamemodes/buslines/))
- buslines.json top level has version and routes keys. ([official docs](https://documentation.beamng.com/modding/gamemodes/buslines/))
- Route keys include routeID (string), variance, direction, routeColor, vehicle, tasklist, spawnLocation. ([official docs](https://documentation.beamng.com/modding/gamemodes/buslines/))
- spawnLocation takes pos plus rotAngAxisF (recommended) or rot quaternion. ([official docs](https://documentation.beamng.com/modding/gamemodes/buslines/))
- requiredWaypoints and navhelp are optional route keys. ([official docs](https://documentation.beamng.com/modding/gamemodes/buslines/))
- Bus stops are LUA Triggers under a busstops folder in ScenarioObjectsGroup, named like tasklist entries. ([official docs](https://documentation.beamng.com/modding/gamemodes/buslines/))
- Bus stop triggers use Box, Contains, Bounding box, TickPeriod 1000 and dynamic fields type=busstop and stopName. ([official docs](https://documentation.beamng.com/modding/gamemodes/buslines/))
- The documented example JSON contains trailing commas. ([official docs](https://documentation.beamng.com/modding/gamemodes/buslines/))

<!-- beamgraph:sources:end -->

---

## Flowgraph & Missions

<!-- beamgraph:status:start -->
> [!success] Checked: 8 statements, last on 2026-12-12
> 7 confirmed, 1 corrected after the check. 1 of them measured in a game install. Details in **the list at the end**.
<!-- beamgraph:status:end -->

See also: **Missions & Legacy Scenarios** (mission folders, Mission Editor, `info.json` keys) and **Flowgraph Files & Editor (.flow.json)** (editor, pins, variables).

BeamNG's Flowgraph is a node-based visual scripting system for building scenarios, missions, custom triggers and interactive gameplay loops without writing Lua boilerplate. It runs in `GELUA`: in game 0.40.6.0 its code (manager, graph, nodes, modules) lives in `lua/ge/extensions/flowgraph/`. The Flowgraph docs don't state the VM.

## Mission project templates

When you create a new Flowgraph mission in the World Editor, choose one of three built-in templates:

1. `Empty Project`: a blank canvas for custom tooling or graphs that are not missions.
2. `Barebones Mission Template`: the standard three states, Intro → Gameplay → Outro.
3. `Simple Scenario-like Template`: comes wired with a player reset loop (the `R` key restarts from the intro/start state) and more preset elements than the barebones template. Its prefab must sit in the mission folder under a predefined file name (**Flowgraph Files & Editor (.flow.json)**).

### Mission lifecycle rules

- Wire the reset trigger back to the start/intro state, so pressing `R` recovers the mission if the vehicle gets stuck.
- End the final Outro state with a Fade to Black node. The mission manager then unloads spawned mission prefabs automatically and fades back in before it returns control to Freeroam.

## In-vehicle interactions (`triggers2`)

`triggers2` was introduced in v0.31+ as the successor to the legacy `triggers` section. It defines clickable 3D hot-spots on a vehicle (for example door handles, parking brakes, ESC mode switches and hood latches, which official vehicles use) that fire vehicle Lua actions or toggle `electrics.values` directly in first-person or walking mode.

In v0.40, parking-brake triggers were added to all official vehicles. The generic headlight trigger (Bruckell Nine) and the ESC-mode trigger (Bruckell Bastion) were per-vehicle changes, not a global standardization. Check the vanilla `common` trigger definitions before you write your own. (BeamGraph tooling, not part of the game: `scripts/build_refs.py` writes an index of the interaction maps into `_ref/`.)

## v0.40 rally stage clocks and pacenotes

- Stage authors can build custom animated 3D countdown clocks (analog, 7-segment, matrix or bulb arrays). The clocks also render inside the stage start 3D preview panel.
- Since v0.40 the default rally pacenotes are Enthusiast (previously Pro). Enthusiast uses predefined pacenote metadata, so visual pacenotes are available. The notes do not say whether this works on custom mod stages, or whether Pro notes lack the metadata.

<!-- beamgraph:sources:start -->

---

## Sources & verification status

Checked claim by claim on 2026-12-12: 1 partly right, 7 confirmed. Anything not listed here has not been checked yet. Full table: **Verification Ledger**.

**Partly right**

- Default rally pacenotes use Enthusiast notes with predefined metadata enabling visual pacenotes; Pro lack trigger metadata ([patch notes](https://beamng.com/game/news/patch/beamng-drive-v0-40)). **Correction:** Drop 'even on custom mod stages' unless verified.

**Confirmed**

- v0.40 Rally: custom animated 3D countdown clocks (analog, 7-segment, matrix, bulb) also used in stage start 3D preview panel ([patch notes](https://beamng.com/game/news/patch/beamng-drive-v0-40))
- Three mission project templates: Empty Project, Barebones Mission Template, Simple Scenario-like Template ([official docs](https://documentation.beamng.com/modding/gamemodes/missions/flowgraphmissions))
- Barebones template = Intro -> Gameplay -> Outro ([official docs](https://documentation.beamng.com/modding/gamemodes/missions/flowgraphmissions))
- Reset trigger (R) should loop back to Intro/start state ([official docs](https://documentation.beamng.com/modding/gamemodes/missions/flowgraphmissions))
- End Outro with Fade to Black; mission manager auto-unloads prefabs and fades back in ([official docs](https://documentation.beamng.com/modding/gamemodes/missions/flowgraphmissions))
- Flowgraph files are *.flow.json; missions live under gameplay/missions/... with info.json ([official docs](https://docs.beamng.com/modding/levels/gameplay_data/))
- Flowgraph runs in GELUA (game install: lua/ge/extensions/flowgraph/ (16 entries: manager.lua, graph.lua, nodes/, modules/ ...)). Measured: Flowgraph code lives in the GE Lua extensions tree.

<!-- beamgraph:sources:end -->

---

## Flowgraph Files & Editor (.flow.json)

<!-- beamgraph:status:start -->
> [!success] Checked: 16 statements, last on 2026-12-19
> 15 confirmed, 1 corrected after the check. 1 of them measured in a game install. Details in **the list at the end**.
<!-- beamgraph:status:end -->

> Researched 2026-12-14 · Game version in sources: not stated (pages last modified 2021 to 2025). Inline markers like [S1] point to the Sources list at the end of this note.


Flowgraph is BeamNG.drive's node-based visual scripting system. You wire nodes together in an editor instead of writing Lua, and it is how custom missions and interactive level logic are usually built. Projects are saved as `.flow.json` files. Read this when you build a Flowgraph mission, or when an agent has to find, ship or reason about a `.flow.json` in a mod. The docs say the Flowgraph documentation is still incomplete [S1].

## Why it exists

Before Flowgraph, custom level and mission logic meant understanding and extending the game's Lua code; Flowgraph lets you arrange that logic visually [S8].

## Opening and running the editor

- Press `F11` for the World Editor, then Window -> Gameplay -> Flowgraph Editor [S2][S3].
- With no project open, a Welcome window appears; "EditorBasics" under Basic Examples is the suggested start [S2].
- Run with the play button in the Main window toolbar (or from the Task Manager window); stop with the stop button, also available in the FG Monitor [S2][S3].
- A scenario with an associated Flowgraph file also starts its project when the scenario starts and the World Editor is opened [S3].

## Saving projects

- File menu: New Project, Load Project…, Recent Files…, Restore… (earlier versions), Save, Save as; `Ctrl+S` also saves [S3].
- Projects are plain JSON files with the extension `.flow.json` [S3][S10].
- A project does not depend on a level or scenario and can be stored in any folder [S3].
- For missions, the `*.flow.json` sits in the mission folder `gameplay/missions/<level>/<type>/<name>/` [S11]. See **Missions & Legacy Scenarios**.
- Two official level `info.json` files in game 0.40.6.0 have a `flowgraphs` key (**What Official Content Uses (game 0.40.6.0)**). This suggests levels can list Flowgraph projects to load; the docs do not describe the key.

## What a project file holds

A project saved by game 0.41.0.0 is one JSON object with `name`, `description`, `authors`, `version` (0.2), `graphs`, `stateGraphId`, `variables` and `macros`. `graphs` maps graph IDs to graphs; each graph has `nodes` (keyed by node ID, each with a `type` such as `events/onUpdate` or `debug/log`, plus `dynamicMode` and `hardcodedPins` for values typed into the node) and `links`, a list of `[fromNode, outPin, toNode, inPin, ...]` entries. A new project has a "New State" graph with an On Update node and a "States" graph that enters it. **The Flowgraph mission starter** is such a file, written by the game, with one Log node added.

## Core concepts

- Nodes take inputs, do something, and give outputs. Most only act when they receive flow [S5][S6].
- Pins: inputs on the left, outputs on the right. Types: Flow, Bool, Number, String, Vec3, Quat, Color, Any, Table [S5]. Links join an output to an input of matching type [S2][S5].
- Flowgraph vs stategraph: a flowgraph is driven by an "On Update" node (pins enterState, flow, exitState); a stategraph has no flow and switches states on/off from "State Entry" to "State Exit" [S5].
- Transitions move between states; "Transition" node in a flowgraph, "State Exit" in a groupstate. Values pass between states through transition variables ("Get Transition Variables"), with names matching exactly [S5].
- Continuous vs impulse flow: continuous flow arrives every frame; impulse flow is a single frame. The "Once" node turns continuous flow into an impulse [S6].
- Order: graphs read left to right from onUpdate; the order between branches of one output is not guaranteed [S6].
- Variables: "Current Graph" variables (one graph) or Manager variables (whole project). Any pin type except Table and Flow. A set value only applies at the end of the frame [S7].

## Mission templates

When you create a Flowgraph mission you pick a template [S4] (short version in **Flowgraph & Missions**):
- Empty Project (advanced)
- Barebones Mission Template: states Intro, Gameplay, Outro. Intro starts faded to black and must contain a "Fade from black" node; Outro should end with a fade to black [S4].
- Simple Scenario-like Template: adds a reset loop (R key) and more preset elements [S4]. Its documented layout: Loading, Intro, a Gameplay group state with parallel Arrive / Time Limit / Retry Detector states, Reset fade and Outro [S9]. Its prefab must sit in the mission folder under a predefined file name that the page does not give [S9].

## Common mistakes

- Setting one variable from several places; order is not guaranteed, so use the merge options or one setter [S7].
- Reading a variable in the same frame it was set and expecting the new value [S7].
- Feeding continuous flow into an impulse input such as a Countdown "reset" [S6].
- Forgetting the "Fade from black" node in a mission Intro, which leaves the screen black [S4].

## For AI agents

- Extension: `.flow.json` (plain JSON) [S3][S10]. In a mission it lives next to `info.json` [S11].
- Do not hand-write `.flow.json` from scratch: no node schema is documented on the pages read. Create it in the editor, then edit small values.
- Pin types to expect: Flow, Bool, Number, String, Vec3, Quat, Color, Any, Table [S5].
- Verify in the install: open a stock mission folder with a `*.flow.json` to see the real structure before editing.

## Sources
- [S1] Flowgraph: https://documentation.beamng.com/modding/flowgraph/ (official)
- [S2] Flowgraph Quickstart: https://documentation.beamng.com/modding/flowgraph/quickstart/ (official)
- [S3] Flowgraph Editor: https://documentation.beamng.com/modding/flowgraph/editor/ (official)
- [S4] Flowgraph Missions: https://documentation.beamng.com/modding/gamemodes/missions/flowgraphmissions/ (official)
- [S5] Elements: https://documentation.beamng.com/modding/flowgraph/introduction-to-flowgraph/elements/ (official)
- [S6] Flow: https://documentation.beamng.com/modding/flowgraph/introduction-to-flowgraph/flow/ (official)
- [S7] Variables: https://documentation.beamng.com/modding/flowgraph/introduction-to-flowgraph/variables/ (official)
- [S8] Introduction to Flowgraph: https://documentation.beamng.com/modding/flowgraph/introduction-to-flowgraph/ (official)
- [S9] Flowgraph Mission Example (scenario-like): https://documentation.beamng.com/modding/gamemodes/missions/flowgraphmissions/completingscenariolikeflowgraph/ (official)
- [S10] File formats: https://documentation.beamng.com/modding/file_formats/ (official)
- [S11] Level Gameplay Data: https://documentation.beamng.com/modding/levels/gameplay_data/ (official)

<!-- beamgraph:sources:start -->

---

## Sources & verification status

Checked claim by claim on 2026-12-14: 1 partly right, 15 confirmed. Anything not listed here has not been checked yet. Full table: **Verification Ledger**.

**Partly right**

- Scenario-like template prefab must be in the mission folder under a predefined name not given. ([official docs](https://documentation.beamng.com/modding/gamemodes/missions/flowgraphmissions/completingscenariolikeflowgraph/))

**Confirmed**

- Flowgraph is a node-based visual scripting system for gameplay logic. ([official docs](https://documentation.beamng.com/modding/flowgraph/))
- Flowgraph documentation is incomplete. ([official docs](https://documentation.beamng.com/modding/flowgraph/))
- Flowgraph Editor opens via F11 then Window > Gameplay > Flowgraph Editor. ([official docs](https://documentation.beamng.com/modding/flowgraph/quickstart/))
- Flowgraph projects are plain JSON files with extension .flow.json. ([official docs](https://documentation.beamng.com/modding/flowgraph/editor/))
- A Flowgraph project is independent of level/scenario and can be stored in any folder. ([official docs](https://documentation.beamng.com/modding/flowgraph/editor/))
- Projects save via File > Save/Save as or Ctrl+S; Restore reaches earlier versions. ([official docs](https://documentation.beamng.com/modding/flowgraph/editor/))
- Pin types are Flow, Bool, Number, String, Vec3, Quat, Color, Any, Table. ([official docs](https://documentation.beamng.com/modding/flowgraph/introduction-to-flowgraph/elements/))
- Flowgraphs run from On Update; stategraphs have no flow and go State Entry to State Exit. ([official docs](https://documentation.beamng.com/modding/flowgraph/introduction-to-flowgraph/elements/))
- Transition variables pass values between states and names must match exactly. ([official docs](https://documentation.beamng.com/modding/flowgraph/introduction-to-flowgraph/elements/))
- Impulse flow is one frame; the Once node converts continuous flow to impulse. ([official docs](https://documentation.beamng.com/modding/flowgraph/introduction-to-flowgraph/flow/))
- Execution order between branches of one output is not guaranteed. ([official docs](https://documentation.beamng.com/modding/flowgraph/introduction-to-flowgraph/flow/))
- Variable values set apply only at the end of the frame; Table and Flow types not allowed. ([official docs](https://documentation.beamng.com/modding/flowgraph/introduction-to-flowgraph/variables/))
- Flowgraph mission templates: Empty, Barebones (Intro/Gameplay/Outro), Simple Scenario-like. ([official docs](https://documentation.beamng.com/modding/gamemodes/missions/flowgraphmissions/))
- Mission Intro starts faded to black and needs a Fade from black node. ([official docs](https://documentation.beamng.com/modding/gamemodes/missions/flowgraphmissions/))
- A project saved by the game has name, description, authors, version 0.2, graphs, stateGraphId, variables and macros; nodes carry type, dynamicMode and hardcodedPins; links are [fromNode, outPin, toNode, inPin, ...] lists (game install: scripts/test_flowgraph_starter_ingame.py, gridmap_v2, game 0.41.0.0, 2026-12-19). Measured: core_flowgraphManager.addManager():_onSerialize() in game 0.41.0.0, with a debug/log node added through graph:createNode and createLink; the saved file loaded again with loadManager.

<!-- beamgraph:sources:end -->

---

## Missions & Legacy Scenarios

<!-- beamgraph:status:start -->
> [!success] Checked: 21 statements, last on 2026-12-19
> 21 confirmed. 5 of them measured in a game install. Details in **the list at the end**.
<!-- beamgraph:status:end -->

> Researched 2026-12-14 · Game version in sources: not stated per page (docs site is on 0.40.2.0; pages last modified 2021 to Mar 2026). Inline markers like [S1] point to the Sources list at the end of this note.


Missions are the current way BeamNG.drive packages small gameplay activities (time trials, drift scoring, deliveries, races and so on). The player starts them from markers in freeroam/sandbox, not from a separate menu. You build them in the World Editor's Mission Editor, either by filling in a predefined mission type or by writing custom logic in Flowgraph. Their files live in a `gameplay/missions/` tree, outside the level folder. The older "scenario" system (`levels/<level>/scenarios/`) still exists in some levels but its docs are marked outdated. Read this note when you want a mod to add a mission, or when you need to tell a mission apart from a legacy scenario.

## What a mission is

- Missions are activities such as point-to-point driving, timed courses and drift scoring [S1].
- Players reach them through markers in sandbox play, unlike scenarios, which have their own menu [S1].
- There are two kinds: predefined (template) mission types that you configure, and Flowgraph missions that are more flexible but more complex [S1][S2].
- Missions are created in the World Editor [S1].

## Where mission files live

- Modern missions are stored at `gameplay/missions/<levelName>/<missionType>/<missionName>/`, not inside `levels/<levelName>/` [S5].
- A mission folder typically holds [S5]:
  - `info.json`: mission type, UI metadata, unlocks, rewards and start data
  - `race.race.json` or other path files: checkpoints, routes, start positions, recovery points
  - `*.flow.json`: Flowgraph logic (see **Flowgraph Files & Editor (.flow.json)**)
  - `bounds.sites.json` or other `.sites.json` files: boundaries and mission areas
- A preview image is picked up when you put `preview.png`, `preview.jpg` or `preview.jpeg` in the mission folder (then use "reload-all" in the editor) [S2].
- Mission-type folder names listed by the docs: `busMode`, `crawl`, `drift`, `dragStripRace`, `delivery`, `garageToGarage`, `timeTrial`, `aiRace`, `rallyStage`, `flowgraph` [S5].
- Measured in game 0.40.6.0 (544 official missions): the most common type folders are `timeTrial` (176), `aiRace` (38), `delivery` (38), `crawl` (28), `arrive` (27), `chase` (26), `drift` (22). `arrive` and `chase` are not in the docs list above [I1].
- In a mod, the same relative path applies inside the zip, because mod files overlay the game's virtual file system (see **Mod Folder Anatomy & VFS**). This is an inference from the VFS model; the mission pages do not say it.

## Mission info.json keys (measured from the install)

No docs page gives the schema [S5]. In game 0.40.6.0, all 544 official mission `info.json` files carry these top-level keys [I1]:

- `name`, `description`, `author`, `date`
- `missionType`, `missionTypeData`
- `startTrigger`, `startCondition`, `visibleCondition`
- `setupModules`, `retryBehaviour`, `grouping`, `careerSetup`
- `additionalAttributes`, `customAdditionalAttributes`, `devMission`

`layers` appears in 536 files and `isAvailableAsScenario` in 158 [I1]. Only names and counts were measured; the values and nested structure are not described here.

## Creating a mission (Mission Editor)

1. Load the target level in Freeroam, press `F11`, open Window -> Missions -> Mission Editor [S2].
2. File -> New mission. Fill in [S2]:
   - Name: what players see.
   - ID: internal and unique. Its first segment (before the `/`) must be the level identifier. Only the ID is locked after creation.
   - AutoID: builds an ID from map and name.
   - MissionType: Flowgraph or one of the predefined templates.
3. Click "Create Mission", then fill in the type's required properties [S2][S3].
4. Start conditions offered include `BusDriven` and `vehicleDriven` [S2].

## Predefined mission types (display names)

The docs list 11 templates [S3]: AI Race, Arrive, Chase, Delivery, Drag Race (marked work in progress), Drift (A-to-B route or Gymkhana zones), Evade, Garage to Garage (uses a vehicle group), Long Jump, Precision Parking (optional obstacle prefab), Time Trial (checkpoint gates and a high-score board). The page gives display names only, not internal type IDs or property keys [S3]; compare with the folder names in [S5].

## Flowgraph missions

Choose "flowgraph" as the mission type and start from a template: Empty Project, Barebones Mission Template (Intro / Gameplay / Outro states) or Simple Scenario-like Template (adds a reset loop) [S4]. Details in **Flowgraph Files & Editor (.flow.json)**.

Checked in game 0.41.0.0 with **the Flowgraph mission starter**:

- A mission `info.json` with only `name`, `description`, `author`, `missionType`, `missionTypeData`, `startTrigger`, `startCondition` and `visibleCondition` is enough. The mission system listed it under the ID `<level>/<missionType>/<folder>`, and it started.
- A Flowgraph mission runs the file named in `missionTypeData.fgPath`. Without that key it takes the first `*.flow.json` in the mission folder; with no file at all it copies the game's Simple Scenario template into the folder (the game's `gameplay/missionTypes/flowgraph/constructor.lua`).
- Once the mission runs, its Flowgraph manager carries the mission's name from `info.json`. The `name` stored inside the `.flow.json` file is not used for it, so look for the mission name when you search the running managers in the Flowgraph editor or with `core_flowgraphManager.getAllManagers()`.

## Legacy scenarios (outdated docs)

- The Scenario docs were titled "(Outdated)" and "pending changes" [S6][S7]. Both pages were removed from the official docs between 2026-12-12 and 2026-12-19; the docs now point to Flowgraph missions, including a page on building a scenario-like mission in Flowgraph.
- `levels/<levelName>/scenarios/` is separate from `gameplay/missions/`; some levels contain both [S5].
- A scenario is a JSON file holding an array with one scenario object, an optional Lua file with the same base name that returns a module table, prefab files named in the JSON `prefabs` field and kept in the same directory, and preview images [S6].
- Documented scenario JSON keys include `name`, `description`, `difficulty`, `prefabs`, `levelObjects`, `lapConfig`, `lapCount`, `maxTime`, `extensions`, `playerVehicle`, `vehicleList` and others [S6]. Treat this list as historical.
- BeamNGpy, the Python API for BeamNG.tech, still generates scenarios of this kind at runtime.

## Common mistakes

- Giving a mission an ID whose first segment is not the level identifier [S2].
- Expecting to rename the mission ID later; it is fixed after creation [S2].
- Putting new missions under `levels/<level>/scenarios/`; that is the legacy location [S5].
- Following the scenario tutorials as current practice; both pages say they are outdated [S6][S7].

## For AI agents

- Mission path: `gameplay/missions/<levelName>/<missionType>/<missionName>/info.json` [S5].
- Mission ID must start with `<levelName>/` [S2].
- `info.json` top-level keys: use the measured list above [I1]. Their nested structure is not documented, so copy values from a mission the user created in the Mission Editor, or from a stock mission in the user's install.
- Verify in the install: list `gameplay/missions/<level>/` inside the game's content to see real type folder names and an `info.json` example.
- Preview: `preview.png|jpg|jpeg` in the mission folder [S2].

## Unconfirmed

- The top-level `info.json` keys are known from the install [I1], but the docs do not describe their values or nested fields [S5].
- Whether a mod must ship anything besides the mission folder (for example, a level-side marker) is not stated.

## Sources
- [S1] Missions: https://documentation.beamng.com/modding/gamemodes/missions/ (official)
- [S2] Mission Creation: https://documentation.beamng.com/modding/gamemodes/missions/missioncreation/ (official)
- [S3] Predefined Mission Types: https://documentation.beamng.com/modding/gamemodes/missions/premadetypes/ (official)
- [S4] Flowgraph Missions: https://documentation.beamng.com/modding/gamemodes/missions/flowgraphmissions/ (official)
- [S5] Level Gameplay Data: https://documentation.beamng.com/modding/levels/gameplay_data/ (official)
- [S6] Scenario (Outdated): https://documentation.beamng.com/modding/gamemodes/scenario/ (official; removed from the docs by 2026-12-19, no archived copy)
- [S7] Scenario Creation (Outdated): https://documentation.beamng.com/modding/gamemodes/scenario/creation_tutorial/ (official; removed from the docs by 2026-12-19, no archived copy)
- [I1] Game install 0.40.6.0, `gameplay/missions/<level>/<type>/<id>/info.json` (544 files; names and counts only): claims M-install-ui-012, M-install-ui-013; see **What Official Content Uses (game 0.40.6.0)** (install)

<!-- beamgraph:sources:start -->

---

## Sources & verification status

Checked claim by claim on 2026-12-14: 21 confirmed. Anything not listed here has not been checked yet. Full table: **Verification Ledger**.

**Confirmed**

- Missions are started from markers in sandbox/freeroam rather than a separate menu. ([official docs](https://documentation.beamng.com/modding/gamemodes/missions/))
- There are two mission kinds: predefined types and Flowgraph missions. ([official docs](https://documentation.beamng.com/modding/gamemodes/missions/))
- Modern missions are stored at gameplay/missions/<levelName>/<missionType>/<missionName>/. ([official docs](https://documentation.beamng.com/modding/levels/gameplay_data/))
- A mission folder typically holds info.json, path files like race.race.json, *.flow.json and *.sites.json. ([official docs](https://documentation.beamng.com/modding/levels/gameplay_data/))
- Mission type folder names include busMode, crawl, drift, dragStripRace, delivery, garageToGarage, timeTrial, aiRace, rallyStage, flowgraph. ([official docs](https://documentation.beamng.com/modding/levels/gameplay_data/))
- The Mission Editor is opened with F11 then Window > Missions > Mission Editor in Freeroam. ([official docs](https://documentation.beamng.com/modding/gamemodes/missions/missioncreation/))
- A mission ID must be unique and its first segment must be the level identifier. ([official docs](https://documentation.beamng.com/modding/gamemodes/missions/missioncreation/))
- Only the mission ID is locked after creation. ([official docs](https://documentation.beamng.com/modding/gamemodes/missions/missioncreation/))
- A mission preview image is preview.png/.jpg/.jpeg in the mission folder. ([official docs](https://documentation.beamng.com/modding/gamemodes/missions/missioncreation/))
- Mission start conditions include BusDriven and vehicleDriven. ([official docs](https://documentation.beamng.com/modding/gamemodes/missions/missioncreation/))
- There are 11 predefined mission types listed by display name, Drag Race marked WIP. ([official docs](https://documentation.beamng.com/modding/gamemodes/missions/premadetypes/))
- The predefined types page does not give internal type IDs or property keys. ([official docs](https://documentation.beamng.com/modding/gamemodes/missions/premadetypes/))
- Mission info.json field schema is not documented on the pages read. ([official docs](https://documentation.beamng.com/modding/levels/gameplay_data/) § sources/claims/M-install-ui-0.40.6.json (M-install-ui-012 keys))
- Scenario docs and the scenario creation tutorial are both marked outdated. ([official docs](https://documentation.beamng.com/modding/gamemodes/scenario/))
- levels/<level>/scenarios/ is legacy and separate from gameplay/missions/; some levels have both. ([official docs](https://documentation.beamng.com/modding/levels/gameplay_data/))
- A scenario is a JSON array with one object, optional same-name Lua file, and prefabs in the same directory. ([official docs](https://documentation.beamng.com/modding/gamemodes/scenario/))
- Official mission info.json files all carry: name, description, author, date, missionType, missionTypeData, startTrigger, startCondition, visibleCondition, setupModules, retryBehaviour, grouping, careerSetup, additionalAttributes, customAdditionalAttributes, devMission (game install: gameplay/missions/*/*/*/info.json). Measured: Keys present in all 544 official mission info.json files; layers in 536, isAvailableAsScenario in 158.
- Most common official mission type folders: timeTrial, aiRace, delivery, crawl, arrive, chase, drift (game install: gameplay/missions/<level>/<type>/). Measured: Counts 176, 38, 38, 28, 27, 26, 22 of 544 missions.
- A mission info.json with name, description, author, missionType, missionTypeData, startTrigger, startCondition and visibleCondition is listed by the mission system under <level>/<missionType>/<folder> and can be started (game install: scripts/test_flowgraph_starter_ingame.py, gridmap_v2, game 0.41.0.0, 2026-12-19). Measured: gameplay_missions_missions.getMissionById('gridmap_v2/flowgraph/bgstarter_fg') returned the mission; after missionManager.startInstant it was the foreground mission and its Flowgraph manager was running.
- A Flowgraph mission uses missionTypeData.fgPath, else the first *.flow.json in the mission folder, else copies simpleScenarioTemplate.flow.json into the folder (game install: gameplay/missionTypes/flowgraph/constructor.lua, game 0.41.0.0). Measured: Game file gameplay/missionTypes/flowgraph/constructor.lua (read, not copied); in the test fgPath was the folder's flowgraph.flow.json.
- The Flowgraph manager of a running mission takes its name from the mission's info.json, not from the name stored in the .flow.json file (game install: scripts/test_flowgraph_starter_ingame.py, gridmap_v2, game 0.41.0.0, 2026-12-19). Measured: getAllManagers() after startInstant listed 'My first Flowgraph mission' (info.json name) while the project file is named 'My Flowgraph'; savedFilename held only the file name flowgraph.flow.json.

<!-- beamgraph:sources:end -->

---

## `triggers2` & Interaction Maps (v0.31–v0.40)

<!-- beamgraph:status:start -->
> [!success] Checked: 11 statements, last on 2026-12-12
> 10 confirmed, 1 corrected after the check. 1 of them measured in a game install. Details in **the list at the end**.
<!-- beamgraph:status:end -->

See also: **Bus Routes (buslines.json)** uses level LUA Triggers for bus stops. Those are scene objects, not this vehicle `triggers2` section.

`triggers2` places clickable 3D hot-spots on a vehicle and wires them to action maps in `*.interaction.json` files.

```jsonc
"actionsEnabled": [
  ["id"],
  ["ignition_toggle"]
],
"triggers2": [
  ["id", "idRef:", "idX:", "idY:", "type", "size", "baseRotation", "rotation", "translation", "baseTranslation"],
  ["sw_ignition", "f1r", "f1l", "f2r", "box", {"x": 0.06, "y": 0.06, "z": 0.06}, {"x": 0, "y": 0, "z": 0}, {"x": 0, "y": 0, "z": 0}, {"x": 0, "y": 0, "z": 0}, {"x": 0, "y": 0, "z": 0}, {
    "baseTranslationGlobal": {"x": 0.25, "y": -0.35, "z": 0.55},
    "mesh": "my_car_ignition_switch"
  }]
],
"triggerEventLinks2": [
  ["triggerId:triggers2", "triggerInput", "inputAction"],
  ["sw_ignition", "action0", "ignition_toggle"]
]
```

- Global placement: the positional `baseTranslation` is relative to `idRef:`. To place the trigger at exact Blender/JBeam coordinates, pass `"baseTranslationGlobal"` (or `baseTranslationGlobalElastic` / `baseTranslationGlobalRigid`) in the options dictionary.
- Mesh triggers (`"mesh"`, v0.40): the wireframe box is hidden and the named flexbody/prop is highlighted on hover. The box stays in place as the hitbox.
- Rotation: `triggers2` `baseRotation` uses intrinsic Euler `-X -Z -Y` (pivot at the box corner), while `props` `baseRotation` uses `-X -Z +Y`. `baseRotationGlobal` (on `props`) uses intrinsic Euler `+Y +Z +X`.
- `triggerInput`: `action0` = LMB, `action1` = Shift+LMB, `action2` = MMB.
- Action `ctx` values in `*.interaction.json`: `"vlua"` (active vehicle), `"tlua"` (GELUA), `"bvlua"` (all vehicles), `"elua"` (async GELUA).

<!-- beamgraph:sources:start -->

---

## Sources & verification status

Checked claim by claim on 2026-12-12: 1 partly right, 10 confirmed. Anything not listed here has not been checked yet. Full table: **Verification Ledger**.

**Partly right**

- baseRotation uses intrinsic Euler -X -Z -Y ([official docs](https://documentation.beamng.com/modding/vehicle/sections/triggers/triggers2/) § baseRotation). **Correction:** Specify: triggers2 baseRotation = -X -Z -Y; props baseRotation = -X -Z +Y.

**Confirmed**

- triggers2 header is [id, idRef:, idX:, idY:, type, size, baseRotation, rotation, translation, baseTranslation] with optional trailing options dict ([official docs](https://documentation.beamng.com/modding/vehicle/sections/triggers/triggers2/))
- triggers2 introduced in v0.31 ([official docs](https://documentation.beamng.com/modding/vehicle/sections/triggers/triggers2/))
- baseTranslation is relative to idRef; use baseTranslationGlobal / baseTranslationGlobalElastic / baseTranslationGlobalRigid for absolute JBeam coords ([official docs](https://documentation.beamng.com/modding/vehicle/sections/triggers/triggers2/) § Optional keys)
- v0.40 mesh triggers: "mesh" option hides the box and highlights named mesh while box remains the hitbox ([official docs](https://documentation.beamng.com/modding/vehicle/sections/triggers/triggers2/) § Optional keys)
- baseRotationGlobal (on props) uses intrinsic Euler +Y +Z +X ([official docs](https://documentation.beamng.com/modding/vehicle/sections/props/))
- triggerEventLinks2 header [triggerId:triggers2, triggerInput, inputAction]; action0=LMB, action1=Shift+LMB, action2=MMB ([official docs](https://documentation.beamng.com/modding/vehicle/sections/triggers/triggers2/) § triggerEventLinks2)
- actionsEnabled section (["id"] header + action IDs) enables interaction actions ([official docs](https://documentation.beamng.com/modding/vehicle/sections/triggers/triggers2/) § actionsEnabled)
- *.interaction.json action maps live with the vehicle and define actions ([official docs](https://documentation.beamng.com/modding/input/interaction-maps/))
- Action ctx values: vlua (active vehicle), tlua (GELUA), bvlua (all vehicles), elua (async GELUA) ([official docs](https://documentation.beamng.com/modding/input/actions/) § Writing Action Code)
- triggers2, triggerEventLinks2, actionsEnabled sections and *.interaction.json files exist in official vehicles (game install: content/vehicles). Measured: triggers2 in 909 parts, triggerEventLinks2 in 910, actionsEnabled in 825; 35 .interaction.json files.

<!-- beamgraph:sources:end -->

---

## UI Stack & CEF Architecture

<!-- beamgraph:status:start -->
> [!success] Checked: 12 statements, last on 2026-12-12
> 5 confirmed, 7 corrected after the check. Details in **the list at the end**.
<!-- beamgraph:status:end -->

See also: **HUD Apps (UI Apps) - Structure & app.json**, **Vue UI Mods (game README, 0.40.6)**, **HUD App Data Flow (Streams, bngApi & guihooks)**, **Vehicle Dashboard Screens (HTML Textures)**.

BeamNG's UI VM runs inside an embedded Chromium Embedded Framework (CEF) process. Since v0.39 Vue is the main UI framework, and legacy Angular screens still run through an Angular host while they are migrated ([v0.39 notes](https://beamng.com/game/news/patch/beamng-drive-v0-39/)). Check the Vue major version in your install. Developer and editor overlays run natively in Dear ImGui.

In v0.39 "UI Apps" were renamed HUD Apps ([v0.39 notes](https://beamng.com/game/news/patch/beamng-drive-v0-39/)). Older docs and forum posts still say "UI apps"; they mean the same widgets.

## Vue and legacy AngularJS HUD apps

Vue has been the main stack since v0.39. Modern screens and most HUD apps use Vue SFCs, and there are two separate systems:

- Vue UI mods (menu slots, pause-menu actions, routes) go under `/ui/ui-vue/mods/<mod>/`. The in-install `ui/ui-vue/mods/README.md` describes them (see **Vue UI Mods (game README, 0.40.6)**).
- HUD apps stay under `ui/modules/apps/<App>/` with an `app.json` (**HUD Apps (UI Apps) - Structure & app.json**).

Since v0.40 `createVueApp` is deprecated in favour of `.vue` files. An install check on 0.40.6.0 found that 59 of 108 stock HUD apps ship `app.vue`, 40 ship `app.js`, and 41 `app.json` files set `"vue": true` (`sources/claims/M-install-ui-0.40.6.json`). The key is not in the app creation docs, and not every `app.vue` app sets it, so copy the pattern from a stock Vue app.

AngularJS 1.5.8 is the legacy stack, kept for backwards compatibility. Since v0.39 legacy Angular screens run through an Angular host. The official "Creating an app" tutorial still uses the Angular directive format, and it is the only HUD app format with a public step-by-step guide (**HUD Apps (UI Apps) - Structure & app.json**, **Worked Example - Digital Gauge HUD App**). BeamNG staff advise not to invest everything in AngularJS; test Angular apps on your target version.

UI changes in v0.39.3 to v0.40.4:

- `v0.39.3`: a new scalable metrics system for HUD apps and an improved layout editor UI. The notes give no detail on how it works.
- `v0.40`: layout editor polish (developer layouts hidden, app thumbnails in the apps list). Separately, split-screen gained multiple selectable layouts, and mods can add new ones. As a general precaution, do not feed raw screen-pixel pointer deltas (`clientX`/`clientY`) directly into layout-pixel CSS inline widths without scaling.
- Listed under Virtual Reality (PC) in `v0.40.4`: a sharper dedicated UI rendering layer is enabled by default when supported. Separately, traditional UI rendering (without the dedicated layer) uses about 100 MB less VRAM.
- `v0.40` UI modding breaking changes: `ChangeState` replaced by `extensions.ui_router.navigate`, new `onUiChangedState` hook, `v-bng-panel` removed.

## Passing data between UI, GELUA and VLUA

- UI to GELUA: `bngApi.engineLua("myExt.doThing()")`. `beamng.sendEngineLua(...)` in Vue bridge helpers is unverified.
- GELUA to UI: `guihooks.trigger("MyCustomEvent", payloadTable)` is the preferred call; `be:executeJS(...)` for direct JS execution is unverified. Since v0.39 `guihooks.trigger` reaches only the main UI HTML, not vehicle HTML textures (dashboard screens) ([v0.39 notes](https://beamng.com/game/news/patch/beamng-drive-v0-39/)).
- UI to a specific vehicle (`VLUA`): route the call through GELUA (`be:getPlayerVehicle(0):queueLuaCommand(...)`).
- Vehicle data to UI: HUD apps subscribe to streams (`StreamsManager.add`) or listen for `guihooks` events (**HUD App Data Flow (Streams, bngApi & guihooks)**). VLUA mailboxes only carry data from GELUA to VLUA, so they cannot feed the UI (**Virtual Machines (VLUA, GELUA & UI)**).
- Hot reload: press `F5` to reload the main UI process without restarting the game.

## CEF sandboxing and rendering limits

Community reports suggest three practical rules for mod UI apps. They are unverified: no official CEF version or GPU flags are published, and the v0.39 notes only say CEF was updated.

1. Use local assets only. An allow-list blocks external resources (community forum reports), so bundle all fonts, icons and scripts inside your mod's `/ui/` directory.
2. Prefer DOM/CSS or Canvas 2D to WebGL. CEF runs with software/headless GPU restrictions (`disable-gpu` / `disable-gpu-compositing` flags reported by community probes, unverified), which makes WebGL unreliable in HUD apps. A BeamNG programmer reported in October 2021 that GPU raster was off in the CEF DevTools and WebGL appeared disabled ([staff post](https://beamng.com/goto/post?id=1378616)); check this on your version.
3. Move heavy visualizations to Dear ImGui. For real-time telemetry graphs, World Editor panels or texture overlays, write a `GELUA` ImGui extension (through the `ui_imgui` binding, e.g. `local im = ui_imgui`; the `im.ImTextureHandler` name is unverified) instead of forcing 60 FPS canvas repaints through CEF.

<!-- beamgraph:sources:start -->

---

## Sources & verification status

Checked claim by claim on 2026-12-12: 7 partly right, 5 confirmed. Anything not listed here has not been checked yet. Full table: **Verification Ledger**.

**Partly right**

- v0.40: scalable HUD layout metrics system (avoid mixing clientX/clientY into layout-pixel widths) ([patch notes](https://beamng.com/game/news/patch/beamng-drive-v0-39-3/)). **Correction:** The scalable HUD app metrics system came in v0.39.3, not v0.40. The clientX/clientY advice is a general precaution, not documented.
- v0.40.4: sharper dedicated UI rendering layer enabled by default, saving ~100 MB VRAM on traditional fallback paths ([patch notes](https://beamng.com/game/news/patch/beamng-drive-v0-40-4) § Virtual Reality). **Correction:** Note the items are in the VR section; the 100MB saving applies to the traditional (non-layer) path, it is not a result of the new layer.
- Vue is the current primary UI stack; mod Vue code lives under /ui/ui-vue/mods/<name>/ as SFCs ([patch notes](https://beamng.com/game/news/patch/beamng-drive-v0-39) § User Interface / Modding). **Correction:** Vue is primary since v0.39 and legacy Angular screens run through an Angular host (https://beamng.com/game/news/patch/beamng-drive-v0-39/). /ui/ui-vue/mods/<mod>/ is for Vue UI mods (menu slots, pause actions, routes) per ui/ui-vue/mods/README.md; HUD apps stay in ui/modules/apps (59 of 108 stock apps ship app.vue on 0.40.6.0, see M-install-ui-008).
- Vue HUD apps opt in with "vue": true in app.json ([official docs](https://documentation.beamng.com/modding/ui/app_creation/)). **Correction:** Install 0.40.6.0: 41 of 108 stock app.json files set "vue": true, while 59 ship app.vue, so not every Vue app sets it (see M-install-ui-008/009). Not in https://documentation.beamng.com/modding/ui/app_creation/; copy the pattern from a stock Vue app.
- OnBeforeResourceLoad filters external URLs; CSP worker-src 'none'; bundle assets locally ([community](https://www.beamng.com/goto/post?id=1741404)). **Correction:** State: external resources are blocked by an allow-list (community reports); drop the CEF callback name and CSP detail unless probed.
- CEF runs with disable-gpu/disable-gpu-compositing; WebGL unreliable; 'CEF 148' builds ([BeamNG staff (forum)](https://beamng.com/goto/post?id=1378616)). **Correction:** Only a 2021 BeamNG staff report: GPU raster was off in CEF DevTools and WebGL appeared disabled (https://beamng.com/goto/post?id=1378616). The disable-gpu flag names and CEF version remain unsourced; check on your version.
- Developer/editor overlays use Dear ImGui via GELUA (im.ImTextureHandler) ([official docs](https://web.archive.org/web/20230322165636/https://documentation.beamng.com/world_editor/api_reference/gui_api/)). **Correction:** Cite ui_imgui binding; verify ImTextureHandler name in install.

**Confirmed**

- AngularJS 1.5.8 legacy stack kept for backwards compatibility ([official docs](https://documentation.beamng.com/modding/ui/app_creation/))
- UI app app.json structure ([official docs](https://documentation.beamng.com/modding/ui/app_creation/))
- UI->GELUA via bngApi.engineLua; GELUA->UI via guihooks.trigger; GELUA->VLUA via be:getPlayerVehicle(0):queueLuaCommand ([official docs](https://documentation.beamng.com/modding/programming/virtualmachines/))
- F5 reloads the main UI ([official docs](https://documentation.beamng.com/modding/input/default-keyboard-bindings/))
- v0.40 UI modding: ChangeState replaced by extensions.ui_router.navigate; onUiChangedState hook; v-bng-panel removed ([patch notes](https://beamng.com/game/news/patch/beamng-drive-v0-40) § UI Modding Improvements)

<!-- beamgraph:sources:end -->

---

## Vehicle Configs (`.pc` & `info.json`)

<!-- beamgraph:status:start -->
> [!success] Checked: 12 statements, last on 2026-12-19
> 5 confirmed, 7 corrected after the check. 4 of them measured in a game install. Details in **the list at the end**.
<!-- beamgraph:status:end -->

Each trim you can pick in BeamNG's Vehicle Selector is made of three files in `/vehicles/<vehiclename>/`: a `.pc` configuration file, an `info_<configname>.json` card, and a thumbnail image (`.jpg` or `.png`).

## Format 2 `.pc` file (`sport.pc`)

Save it from the Parts Configurator (`Ctrl + W` -> *Save & Load*):

```json
{
  "format": 2,
  "model": "my_car",
  "parts": {
    "my_car_body": "my_car_body",
    "my_car_hood": "my_car_hood_carbon",
    "my_car_engine": "my_car_engine_i4_turbo"
  },
  "vars": {
    "$tirepressure_F": 30,
    "$tirepressure_R": 30
  },
  "paints": [
    {
      "baseColor": [0.75, 0.08, 0.08, 1.0],
      "metallic": 0.8,
      "roughness": 0.15,
      "clearcoat": 1.0,
      "clearcoatRoughness": 0.05
    }
  ]
}
```

- `parts` maps every `slotType` or `slots2` `name` (**JBeam Anatomy & Slots**) to the active part key.
- A slot that `parts` leaves out does not take the part the default config chose. It takes that slot's own default from the JBeam `slots`/`slots2` row. Tested in game 0.41.0.0: a Covet `.pc` with an empty `parts` map spawned with 17 slots different from the default config `DXi_M` (a 4-speed gearbox instead of the 5-speed, steel wheels instead of alloys, other bumpers). So to make "the default config with one change", copy the whole `parts` map and `vars` of the default `.pc` (named by `default_pc` in `info.json`), then change the one entry. `python scripts/beamgraph.py query <model> config` prints the default config's parts.
- `vars` overrides tuning `$variables` (tire pressures, gear ratios, alignment, fuel). A value must use the unit and fall inside the range that the vehicle's `variables` section gives for it. `$tirepressure_F`/`_R` are psi by convention: they feed `pressurePSI`, and official configs set values such as 26 (the BeamGraph kart uses 24, range 12 to 36). Writing pascals here (for example 210000) gives an absurd or clamped pressure.
- `paints` holds up to 3 RGBA + PBR paint definitions, multiplied onto the `R`/`G`/`B` channels of `colorPaletteMap` in **main.materials.json (PBR 1.5)**. The alpha channel is a legacy chrominess value that PBR does not use; keep it at `1`.
- `licenseName` is also written to saved configs. For mod configs, the docs say to remove `paints` and `licenseName` and to set default paints in the info file with `defaultPaintName1` to `defaultPaintName3` instead.

## Metadata and thumbnails

- `info.json` holds vehicle-level metadata: `Name`, `Brand`, `default_pc`, `paints`. Official files also carry `Type` (all 125 vehicle folders in game 0.40.6.0), `Country` (42) and `Body Style` (32). The configs tutorial calls these filter fields (used by the Vehicle Selector filters) but does not list each key. It also documents many more per-config fields in `info_<config>.json` (Drivetrain, Fuel Type, Power, Weight, Years, Population and others). Some vehicle-level `info.json` files also set `defaultPaintName1` to `defaultPaintName3` (53, 12 and 8 files).
- `info_sport.json` holds trim-level metadata: `Configuration`, `Description`, `Transmission`, `Value`, and `defaultPaintName1` to `defaultPaintName3`. `default_color` is legacy and survives in only 16 official files. Avoid it since the 0.37 paint system.
- `sport.jpg` or `sport.png` is the selector thumbnail, kept in the same folder as the config. The docs do not give an aspect ratio. Default captures are very large, so resize them and convert to JPG. For the same studio lighting on every trim, load the Thumbnail Generator Showroom level and use its thumbnail generator (select the vehicle, press the green play button). It broke in 0.39 and was fixed and improved in v0.40.

<!-- beamgraph:sources:start -->

---

## Sources & verification status

Checked claim by claim on 2026-12-12: 1 outdated, 6 partly right, 5 confirmed. Anything not listed here has not been checked yet. Full table: **Verification Ledger**.

**Outdated**

- info_<config>.json fields Configuration, Description, Transmission, Value, default_color ([official docs](https://documentation.beamng.com/modding/vehicle/vehicle_paints/paint_definition)). **Correction:** Replace default_color with defaultPaintName1..3.

**Partly right**

- .pc file has "format": 2, model, parts, vars, paints ([official docs](https://documentation.beamng.com/modding/vehicle/tutorials/configs/)). **Correction:** Mention licenseName; for mods remove paints/licenseName and use defaultPaintName1-3 in info file.
- paints entries have baseColor RGBA, metallic, roughness, clearcoat, clearcoatRoughness; up to 3 ([official docs](https://documentation.beamng.com/modding/vehicle/vehicle_paints/paint_definition)). **Correction:** Use alpha 1 (legacy); prefer named paints via defaultPaintName1-3 for mods.
- Saved via Parts Configurator (Ctrl+W) > Save & Load ([official docs](https://documentation.beamng.com/modding/vehicle/tutorials/configs/))
- info.json fields Name, Brand, Country, Body Style, Type ([official docs](https://documentation.beamng.com/modding/vehicle/tutorials/configs/)). **Correction:** The configs tutorial lists 'filter fields' among the info.json contents (used by the Vehicle Selector filters) but does not name each key. Install (game 0.40.6.0): Type is in all 125 vehicle info.json files, Country in 42 and Body Style in 32.
- Thumbnail: 16:9 .png named like config ([official docs](https://documentation.beamng.com/modding/vehicle/tutorials/configs/)). **Correction:** Allow .jpg; aspect ratio unverified.
- default_color is gone from info files (game install: info*.json files). Measured: defaultPaintName1 occurs 1,182 times; default_color still occurs in 16 official files.. **Correction:** Call default_color legacy rather than removed.

**Confirmed**

- Paints multiply onto R/G/B channels of colorPaletteMap ([official docs](https://documentation.beamng.com/modding/vehicle/vehicle_paints/paint_materials_intro/))
- Thumbnail Generator fixed and updated in v0.40 ([patch notes](https://beamng.com/game/news/patch/beamng-drive-v0-40/))
- .pc files use format 2 with parts and vars (game install: 1,767 .pc files). Measured: 1,760 have format 2 (7 have no format key). Top-level keys: parts (1,760), model (1,474), vars (1,400), mainPartName (1,062), mainPartPath (345), coupledNodes (73), licenseName (25). No partsTree key occurs.
- info.json uses defaultPaintName1-3 and default_pc (game install: 125 vehicles/<model>/info.json files). Measured: Name, Author, Type on all 125; default_pc on 88; defaultPaintName1 on 53, defaultPaintName2 on 12, defaultPaintName3 on 8; default_color does not occur.
- A .pc whose parts map lists only some slots does not start from the vehicle's default config: every slot it leaves out gets that slot's own JBeam default part (game install: in-game test (scripts/ingame_test.py), covet, game 0.41.0.0). Measured: A format 2 .pc with only two tire-pressure vars and an empty parts map spawned the Covet with 17 slots different from its default config DXi_M (for example a 4-speed instead of a 5-speed gearbox, steel wheels instead of alloy wheels).

<!-- beamgraph:sources:end -->

---

## Vehicle Lua (`vlua`) & Electrics

<!-- beamgraph:status:start -->
> [!success] Checked: 11 statements, last on 2026-12-19
> 8 confirmed, 3 corrected after the check. 7 of them measured in a game install. Details in **the list at the end**.
<!-- beamgraph:status:end -->

See also: **Lua Extensions & Script Mods**, **Custom Input Actions & Key Bindings**, **HUD App Data Flow (Streams, bngApi & guihooks)** (electrics keys and units for gauges).

There are two ways to drive the global `electrics.values` vehicle signal bus: declarative JBeam `electrics` sections (v0.34+) and Vehicle Lua (`vlua`) modules that load automatically.

## Declarative JBeam `electrics` and smoothers (v0.34+, no Lua needed)

- Define `customValues` and `smoothers` directly in JBeam (`smootherType`: `"exponential"`, `"temporal"` or `"temporalNonLinear"`).
- To inspect all live electrics on the active vehicle, open the console (`~`), switch its context selector to the active vehicle (vehicle Lua; the console starts in GE Lua, where `electrics` is not the vehicle module), then run `dump(electrics.values)`.

## Custom vehicle Lua that loads automatically (`/vehicles/<name>/lua/*.lua`)

Any `.lua` file under `/vehicles/<vehiclename>/lua/` loads automatically for that vehicle and can export functions that `*.interaction.json` / `input_actions.json` call directly (**Custom Input Actions & Key Bindings**). In game 0.41.0.0, `lua/vehicle/main.lua` loads these files as vehicle extensions (`extensions.loadModulesInDirectory`, skipping the `controller/`, `powertrain/` and `energyStorage/` subfolders) and then calls the extension hooks on them: `onInit` once, `updateGFX(dt)` every frame and `onReset` when the vehicle resets. That matches the [Vehicle-Specific Bindings docs](https://documentation.beamng.com/modding/input/vehicle-specific-bindings/) (`M.onInit()`, `M.onReset()`, `M.updateGFX(dt)`). The `init` / `reset` names in the 2014 [first-vehicle-Lua-mod blog](https://beamng.com/game/news/blog/first-vehicle-lua-mod) and in the game's controller template are controller hooks; a file in `vehicles/<name>/lua/` that only exports them never gets them called.

A controller file for a part goes in `vehicles/<model>/lua/controller/`, even when the part's JBeam sits in a subfolder. When game 0.41.0.0 cannot find a controller named in a part's `controller` section, its log lists where it looked: `/vehicles/<model>//lua/controller/<name>.lua`, then `lua/common/extensions/controller/`, `lua/vehicle/extensions/controller/` and `lua/vehicle/controller/`. A file in `vehicles/<model>/<part folder>/lua/controller/` is not on that list and is not loaded.

```lua
local M = {}

local function onInit()
  electrics.values.myShiftLight = 0
end

local function updateGFX(dt)
  local rpm = electrics.values.rpmTacho or 0  -- documented key; `rpm` is not in the official list
  electrics.values.myShiftLight = (rpm > 6800) and 1 or 0
end

M.onInit = onInit
M.onReset = onInit   -- pressing R clears the state
M.updateGFX = updateGFX
return M
```

- Put 99% of mod logic in `updateGFX(dt)`. Keep per-physics-step code for direct force/torque control only, with zero allocations, because per-step code easily hurts performance. Officially the 2000 Hz physics step runs via `onPhysicsStep` in `lua/vehicle/main.lua`. In game 0.40.6.0, `lua/vehicle/controller.lua` calls a controller's `update(dt)` on every physics step (2000 Hz; `updatePhysicsStep` is only the label the profiler uses for it), but `updateFixedStep(dt)` only every 1/100 s (100 Hz). Community posts that call `updateFixedStep` 2000 Hz are wrong.
- A vehicle extension (not a controller) gets the physics step differently: call `enablePhysicsStepHook()` once, for example in `onExtensionLoaded`, and export `M.onPhysicsStep(dtPhys)`. `lua/vehicle/main.lua` in 0.40.6.0 defines `enablePhysicsStepHook` and passes `onPhysicsStep` on to extensions; a [forum thread](https://www.beamng.com/threads/onphysicsstep-not-firing-updategfx-needs-a-manual-kick-to-start.106131/) (community) shows the same pattern. Extensions in `lua/vehicle/extensions/auto/` load for every vehicle.
- Reset hooks differ by module type (measured on game 0.40.6.0). Controllers in `lua/vehicle/controller/` export `M.reset`: 90 of 113 stock controller files do, none export `M.onReset`. If a controller has no `reset`, `controller.lua` calls its `init` again on reset. Vehicle extensions get the `onReset` hook instead (12 stock files in `lua/vehicle/extensions/` export `M.onReset`). Export the right one so pressing `R` clears timers and smoothers.

<!-- beamgraph:sources:start -->

---

## Sources & verification status

Checked claim by claim on 2026-12-12: 2 contradicted, 1 partly right, 8 confirmed. Anything not listed here has not been checked yet. Full table: **Verification Ledger**.

**Contradicted**

- Always export M.onReset so R clears state (linter warns if missing) (game install: lua/vehicle/controller.lua reset/resetSecondStage; lua/vehicle/controller/**/*.lua: 90 of 113 export M.reset, 0 export M.onReset; lua/vehicle/extensions/*.lua: 12 export M.onReset; lua/vehicle/main.lua hooks onReset). Measured: Controllers use M.reset (init is re-run if missing); onReset is the extension hook. A linter demanding M.onReset on controllers is wrong.. **Correction:** Controllers export M.reset (if absent, init is called again on reset). Vehicle extensions use the onReset hook. Neither is mandatory.
- updateFixedStep(dtSim) runs at 2000 Hz (game install: lua/vehicle/controller.lua: fixedStepTime = 1/100, updateWithFixedStep; lua/vehicle/main.lua onPhysicsStep calls controller.update). Measured: lua/vehicle/controller.lua 0.40.6.0: fixedStepTime = 1/100; cacheControllerFunctions adds controller.update to the per-step list and controller.updateFixedStep to the 100 Hz list.. **Correction:** updateFixedStep runs at 100 Hz (controller.lua: fixedStepTime = 1/100). The controller function called on every 2000 Hz physics step is `update(dt)`: cacheControllerFunctions registers controller.update for the physics step; 'updatePhysicsStep' is only its profiler label.

**Partly right**

- Controller hooks and electrics names (game install: lua/vehicle/controller/controllerTemplate.lua, lua/vehicle/controller.lua, lua/vehicle/electrics.lua). Measured: The game's own controller template exports init, reset and updateGFX; controller.lua also dispatches updateFixedStep. electrics.lua sets rpmTacho and computes boost from turboBoost and superchargerBoost, so turboBoost exists as an electrics value.. **Correction:** Start custom controllers from controllerTemplate.lua; turboBoost is a real electrics value.

**Confirmed**

- JBeam electrics section with customValues and smoothers, since v0.34 ([official docs](https://documentation.beamng.com/modding/vehicle/sections/electrics/))
- smootherType values exponential, temporal, temporalNonLinear ([official docs](https://documentation.beamng.com/modding/vehicle/sections/electrics/))
- Inspect electrics with dump(electrics) in console ([official docs](https://documentation.beamng.com/modding/vehicle/vehicle_system/electrics/))
- Any .lua under /vehicles/<name>/lua/ auto-loads for that vehicle (game install: lua/vehicle/main.lua). Measured: Game 0.41.0.0 main.lua init(): extensions.loadModulesInDirectory(path .. '/lua', {'controller', 'powertrain', 'energyStorage'}) loads every .lua in the vehicle's lua folder (except those subfolders) as a vehicle extension. The 2014 first-vehicle-Lua-mod blog says the same.
- Vehicle-folder lua uses callbacks M.onInit / M.onReset / M.updateGFX (game install: lua/vehicle/main.lua). Measured: Game 0.41.0.0: files in vehicles/<v>/lua/ load as vehicle extensions (main.lua init). main.lua then calls extensions.hook('onInit'), extensions.hook('updateGFX', dt) every frame and extensions.hook('onReset') on reset. Nothing calls init or reset on these modules: those are controller hooks (controller.lua). This matches the Vehicle-Specific Bindings docs; the 2014 blog example (init/updateGFX) is outdated.
- Put most logic in updateGFX(dt), which runs per graphics frame ([BeamNG staff (forum)](https://www.beamng.com/goto/post?id=1107989))
- A vehicle extension receives the physics step by calling enablePhysicsStepHook() and exporting onPhysicsStep(dt) (game install: lua/vehicle/main.lua). Measured: main.lua defines enablePhysicsStepHook() and an onPhysicsStep(dtPhys) that calls extensionsHook('onPhysicsStep', dtPhys). controller.lua: fixedStepTime = 1/100, so updateFixedStep is 100 Hz.
- A part's controller file is looked up in vehicles/<model>/lua/controller/ and the game's controller folders, not in the part's own subfolder (game install: game log from scripts/collect_log_messages.py (fault v08), game 0.41.0.0). Measured: Log for a missing controller 'bgfault_noctrl': no file '/vehicles/covet//lua/controller/bgfault_noctrl.lua', 'lua/common/extensions/controller/...', 'lua/vehicle/extensions/controller/...', 'lua/vehicle/controller/...'. A controller placed in vehicles/covet/bgfault_v09/lua/controller/ was reported as not found the same way.

<!-- beamgraph:sources:end -->

---

## Virtual Machines (`VLUA`, `GELUA` & `UI`)

<!-- beamgraph:status:start -->
> [!success] Checked: 5 statements, last on 2026-12-12
> 4 confirmed, 1 corrected after the check. Details in **the list at the end**.
<!-- beamgraph:status:end -->

See also: **Cross-VM Messaging (GELUA, VLUA & UI)** (full call table and performance rules), **Lua Extensions & Script Mods**, **HUD App Data Flow (Streams, bngApi & guihooks)**.

BeamNG runs scripts in three types of virtual machine. One VM cannot read another VM's variables in memory.

## How the VMs compare

| VM | Folder | Thread / process | Update rates | Hot reload |
| :--- | :--- | :--- | :--- | :--- |
| `VLUA` (Vehicle Lua) | `/lua/vehicle/` | One thread per spawned vehicle | Physics (`2000 Hz` via `onPhysicsStep`) + graphics (`onGraphicsStep`) | `Ctrl + R` (active) / `Ctrl + Shift + R` (all) |
| `GELUA` (GameEngine Lua) | `/lua/ge/` | Single main thread | Graphics (`update`) + UI (`onGuiUpdate`) | `Ctrl + L` |
| `UI` (HTML/JS CEF) | `/ui/` | Separate process per UI (Main Menu, Dashboard, GPS) | Variable (ideally 60 FPS, often 30 or less; secondary UIs such as dashboards run slower) | `F5` (main UI) |

Shared libraries in `/lua/common/` can be loaded with `require()` from both `VLUA` and `GELUA`.

## Calling between VMs

Because the VMs are isolated, they send commands to each other asynchronously, either through queues or through VLUA mailboxes (higher throughput, GELUA → VLUA only):

| Direction | API call |
| :--- | :--- |
| VLUA → GELUA | `obj:queueGameEngineLua("myFunc()")` |
| GELUA → specific VLUA | `be:getPlayerVehicle(0):queueLuaCommand("myFunc()")` |
| GELUA → all VLUA | `be:queueAllObjectLua("myFunc()")` |
| VLUA → all VLUA | `BeamEngine:queueAllObjectLua("myFunc()")` |
| UI (JS) → GELUA | `bngApi.engineLua("myFunc()")` |
| UI (JS) → specific VLUA | `bngApi.engineLua("be:getPlayerVehicle(0):queueLuaCommand('myFunc()')")` |

For high-frequency data sent into a vehicle, prefer VLUA mailboxes over compiling queued Lua code strings every frame. GELUA writes with `be:sendToMailbox(addr, data)` and VLUA polls `obj:getLastMailbox(addr)`. Mailboxes carry data only and are faster than queues. Only the GELUA → VLUA direction is documented, so mailboxes cannot send telemetry out of a vehicle. For HUD app gauges, use streams or `guihooks` (**HUD App Data Flow (Streams, bngApi & guihooks)**). Since v0.39 `guihooks.trigger` reaches only the main UI, not vehicle HTML textures, so in-car dashboard screens get their data from their JBeam controller (**Vehicle Dashboard Screens (HTML Textures)**; [v0.39 notes](https://beamng.com/game/news/patch/beamng-drive-v0-39/)).

<!-- beamgraph:sources:start -->

---

## Sources & verification status

Checked claim by claim on 2026-12-12: 1 partly right, 4 confirmed. Anything not listed here has not been checked yet. Full table: **Verification Ledger**.

**Partly right**

- Use VLUA mailboxes for high-frequency telemetry (gauges, external bridges) ([official docs](https://documentation.beamng.com/modding/programming/virtualmachines/) § Mailboxes). **Correction:** Mailboxes are GELUA->VLUA only. For HUD apps use streams or guihooks; since v0.39 guihooks.trigger reaches only the main UI, not vehicle HTML textures (https://beamng.com/game/news/patch/beamng-drive-v0-39/), so dashboard screens get data from their JBeam controller.

**Confirmed**

- Three VM types VLUA (/lua/vehicle/, one per vehicle, own thread), GELUA (/lua/ge/, main thread), UI (/ui/, separate process each); /lua/common shared ([official docs](https://documentation.beamng.com/modding/programming/virtualmachines/))
- VLUA 2000 Hz via onPhysicsStep and onGraphicsStep; GELUA update and onGuiUpdate ([official docs](https://documentation.beamng.com/modding/programming/virtualmachines/))
- Reload hotkeys Ctrl+R (active vehicle), Ctrl+Shift+R (all), Ctrl+L (GELUA), F5 (UI) ([official docs](https://documentation.beamng.com/modding/programming/virtualmachines/))
- Cross-VM calls: obj:queueGameEngineLua, be:getPlayerVehicle(0):queueLuaCommand, be:queueAllObjectLua, BeamEngine:queueAllObjectLua, bngApi.engineLua ([official docs](https://documentation.beamng.com/modding/programming/virtualmachines/) § Communication)

<!-- beamgraph:sources:end -->

---


# Section: 05 - Levels & World Editor

## Datablocks, Particles & Precipitation

<!-- beamgraph:status:start -->
> [!success] Checked: 30 statements, last on 2026-12-19
> 28 confirmed, 1 corrected after the check, 1 advice. 1 of them measured in a game install. Details in **the list at the end**.
<!-- beamgraph:status:end -->

A datablock is a reusable, named engine definition. Particles, emitters, precipitation, light flares, light animations, sounds, ambience and decals are all datablocks. A datablock is usually not a visible object on its own. Scene objects and gameplay systems point at it by name.

Sound datablocks have their own note: **Sound Datablocks (SFXTrack, SFXDescription, SFXAmbience)**. Flares and light animations are in **Level Lights, Flares & Night Lighting**. `DecalData` is covered in **Sites, Signals & Level Decals** and forest item data in **TSStatic & Forest System**.

## File format

- A datablock file is one JSON object. Each top-level key is one datablock.
- Each entry has `name` (keep it equal to the key), `class` (the datablock type) and the fields of that class.
- Datablocks refer to each other by name. A `ParticleEmitterData` lists `ParticleData` names in `particles`. If the referenced block is missing, the effect fails or falls back to defaults.
- Asset paths sit in fields such as `textureName`, `flareTexture`, `dropTexture` and `filename`. Some classes spell it `fileName`, others `filename`. Copy the spelling from existing content of the same class.
- Saved files can carry a `persistentId`. Never copy one to another datablock. When you write a datablock by hand, leave the field out and let the editor generate it.
- Saved files may also hold `null` values or empty `{}` entries for unused slots. Tools can usually skip them.

## File names and loading

| Location | What loads |
| :--- | :--- |
| Core files | `art/shapes/particles/managedParticleData.json`, `managedParticleEmitterData.json` and the `art/datablocks/*.datablocks.json` files (`audioProfiles`, `sounds`, `lights`, `managedDatablocks` and others). They load before level objects, so scene objects can name them. |
| Level folder | When a level loads, the engine searches the level folder for `*.datablocks.json` and `*Data.json`. These load before the level's scene objects are created. |
| Suggested level path | `levels/<level>/datablocks/<topic>.datablocks.json`, one file per group of related blocks. |

The editor saves only datablocks it marked dirty. A block created in the editor with no file chosen may land in `art/datablocks/managedDatablocks.datablocks.json` or in a class-specific managed file. Older content defines datablocks in TorqueScript `.cs` files (`datablockExec.cs`). Some of those load paths still work, but new content should be JSON.

> Checked against game 0.41.0.0: no official level ships a `*.datablocks.json` file. Level-specific datablocks live in files that match `*Data.json`: `art/decals/managedDecalData.json` (`DecalData`) and `art/forest/managedItemData.json` (`TSForestItemData`, `ForestItemData`). The core blocks are in `gameengine.zip` (`art/datablocks/`, 7 files, and `core/art/datablocks/`, 4 files) and in `content/art_shapes.zip` (`art/shapes/particles/managedParticleData.json` and `managedParticleEmitterData.json`). Across those core files there are 88 `ParticleData`, 85 `ParticleEmitterData`, 3 `PrecipitationData` and 1 `ParticleEmitterNodeData`.

## Common problems

| Symptom | Usual causes |
| :--- | :--- |
| Datablock not found | File not loaded, wrong suffix, misspelled `name`, or referenced before it loaded. |
| Asset missing | Wrong path, file not in the mod, path that only works unpacked, or capitalization that fails on a case-sensitive system. |
| Loads but does nothing | Nothing references it, a required field or child datablock is missing, or it was saved to the wrong file. |
| Duplicate names | Two objects use one name. Rename one and update its references. |
| Persistent ID conflict | Remove the duplicate `persistentId` fields and let the editor regenerate them. |

Give level datablocks a level prefix (`myLevel_dust`) so they cannot collide with core names or another mod. See **Avoiding Overwrites & Mod Conflicts**.

## `ParticleData`

One particle: how it moves, how long it lives and how it looks.

| Field | Default | Notes |
| :--- | :--- | :--- |
| `lifetimeMS` | 1000 | Minimum 1. |
| `lifetimeVarianceMS` | 0 | Up to `lifetimeMS - 1`. |
| `dragCoefficient` | 0 | 0 to 5. |
| `gravityCoefficient` | 0 | -10 to 10. |
| `inheritedVelFactor` | 0 | 0 to 1. |
| `constantAcceleration` | 0 | Negative values slow the particle down. |
| `colors` | four white keys | Four RGBA keys, values 0 to 1. |
| `sizes` | `[1, 1, 1, 1]` | Four keys in meters, 0 to 50. |
| `times` | `[0, 0.33, 0.66, 1]` | Four normalized keys, never decreasing. `times[0]` is always 0. |
| `textureName` | `""` | `animTexName` is a deprecated alias. |
| `textureCoords` | full quad | Four UV pairs. |
| `useInvAlpha` | false | `true` gives normal alpha blending, `false` additive. The emitter's `blendStyle` wins if set. |
| `spinSpeed`, `spinRandomMin/Max`, `spinInitialMin/Max` | | `spinSpeed` is ignored when the emitter sets `orientParticles`. |

Flip-book animation uses `animateTexture: true`, `animTexTiling` as `[columns, rows]` (256 tiles at most), `animTexFrames` (a frame string, 255 characters at most) and `framesPerSec` (0 to 255).

All `ParticleData` blocks used by one emitter should share one texture.

## `ParticleEmitterData`

How particles leave the emitter and how they render.

| Field | Default | Notes |
| :--- | :--- | :--- |
| `particles` | `""` | Space-separated `ParticleData` names. One is picked at random for each particle. |
| `lifetimeMS` | 0 | 0 emits forever. |
| `ejectionPeriodMS` | 100 | 1 to 2047. |
| `ejectionVelocity` | 2 | m/s. |
| `velocityVariance` | 1 | At most `ejectionVelocity`. |
| `ejectionOffset` | 0 | Spawn distance along the ejection direction, in m. |
| `thetaMin` / `thetaMax` | 0 / 90 | Degrees, 0 to 180. |
| `phiVariance` | 360 | Degrees. |
| `blendStyle` | from `useInvAlpha` | `NORMAL`, `ADDITIVE`, `SUBTRACTIVE` or `PREMULTALPHA`. |
| `sortParticles` | false | Sorts back to front before drawing. |
| `softnessDistance` | 1 | Depth fade where particles meet geometry, in m. |
| `useLighting` | true | Scene lighting on particles. |
| `ambientFactor` | 0 | 0 to 1. |
| `renderReflection` | true | Draws the particles in reflection passes such as water. |
| `highResOnly` | true | `false` moves the emitter to the low-res offscreen pass, which shares a global cap of roughly 400 particles (scaled by detail settings). |

The docs disagree on `particles`. The format page allows a space-separated list. The Particle Editor page says only one datablock per emitter is officially supported. One name per emitter is the safe choice.

## Emitter nodes and precipitation

- `ParticleEmitterNodeData` has no fields of its own, only `category` (the group in the World Editor Library). A `ParticleEmitterNode` scene object needs one. Position, orientation, `active`, `emitter` and `velocity` live on the node object.
- `PrecipitationData` holds the assets for a `Precipitation` object: `soundProfile` (a looping sound datablock), `dropTexture` and `splashTexture` (sprite sheets), `dropsPerSide` (4) and `splashesPerSide` (2) for the sheet grid, and optional `dropShader` / `splashShader`. Drop count, fall speed, box size, collision and wind are set on the `Precipitation` object.

## Particle Editor

The World Editor has a Particle edit mode with an Emitter tab and a Particle tab. It needs the Inspector window open. Entering the mode spawns a temporary emitter in front of the camera, which is deleted when you leave. Create the emitter first, then its particle. The Emitter tab saves either to the emitter's own file or into the current level's folder. The Particle tab has a save button, and the page does not say where it writes.

## Example

Two blocks in `levels/my_level/datablocks/dust.datablocks.json`. Values are illustrative.

```json
{
  "myLevel_dustParticle": {
    "name": "myLevel_dustParticle",
    "class": "ParticleData",
    "textureName": "levels/my_level/art/particles/dust.png",
    "lifetimeMS": 2500,
    "lifetimeVarianceMS": 400,
    "dragCoefficient": 1.5,
    "gravityCoefficient": -0.05,
    "colors": [[0.6, 0.55, 0.5, 0], [0.6, 0.55, 0.5, 0.4], [0.6, 0.55, 0.5, 0.2], [0.6, 0.55, 0.5, 0]],
    "sizes": [1, 3, 5, 6],
    "times": [0, 0.2, 0.7, 1],
    "useInvAlpha": true
  },
  "myLevel_dustEmitter": {
    "name": "myLevel_dustEmitter",
    "class": "ParticleEmitterData",
    "particles": "myLevel_dustParticle",
    "ejectionPeriodMS": 200,
    "ejectionVelocity": 0.5,
    "velocityVariance": 0.3,
    "thetaMax": 60,
    "softnessDistance": 2
  }
}
```

Pack the texture with the level and test the mod as a zip, since some paths only fail when packed (**Packing & Shipping a Mod**).

<!-- beamgraph:sources:start -->

---

## Sources & verification status

Checked claim by claim on 2026-12-19: 1 partly right, 1 advice (a recommendation, not a checkable fact), 28 confirmed. Anything not listed here has not been checked yet. Full table: **Verification Ledger**.

**Partly right**

- The Emitter tab saves to the emitter's own file or the level folder; the page does not say where the Particle tab saves. ([official docs](https://documentation.beamng.com/world_editor/tools/particle_editor/) § Emitter; Particle). **Correction:** Report said each tab can save to its own file or the level folder; only the Emitter tab is documented that way.

**Advice (a recommendation, not a checkable fact)**

- Prefix level datablock names with the level name to avoid collisions. ([official docs](https://documentation.beamng.com/modding/levels/level_formats/datablocks/) § Best practices)

**Confirmed**

- Datablocks are reusable named definitions (particles, emitters, precipitation, flares, light animations, sounds, ambience, decals), usually not visible objects, referenced by name. ([official docs](https://documentation.beamng.com/modding/levels/level_formats/datablocks/) § Overview)
- A datablock file is one JSON object; each top-level key is one datablock with name (matching the key) and class. ([official docs](https://documentation.beamng.com/modding/levels/level_formats/datablocks/) § Overview)
- Datablocks reference each other by name; a missing referenced block makes the effect fail or fall back to defaults. ([official docs](https://documentation.beamng.com/modding/levels/level_formats/datablocks/) § References between datablocks)
- Some classes use fileName, others filename; copy the spelling from existing content. ([official docs](https://documentation.beamng.com/modding/levels/level_formats/datablocks/) § Texture and audio paths)
- Never copy a persistentId to another datablock; omit it when writing by hand so the editor generates it. ([official docs](https://documentation.beamng.com/modding/levels/level_formats/datablocks/) § Persistent IDs)
- Saved files may contain null values or empty {} entries that tools can usually ignore. ([official docs](https://documentation.beamng.com/modding/levels/level_formats/datablocks/) § Null and placeholder values)
- Core files (managedParticleData.json, managedParticleEmitterData.json, art/datablocks/*.datablocks.json) load before level objects. ([official docs](https://documentation.beamng.com/modding/levels/level_formats/datablocks/) § Loading behavior; File naming)
- On level load the engine searches the level folder for *.datablocks.json and *Data.json and loads them before scene objects. ([official docs](https://documentation.beamng.com/modding/levels/level_formats/datablocks/) § Loading behavior)
- Level-specific datablock files can go in levels/<level>/datablocks/. ([official docs](https://documentation.beamng.com/modding/levels/level_formats/datablocks/) § File naming)
- The editor saves only dirty datablocks; unnamed ones may go to art/datablocks/managedDatablocks.datablocks.json or a class-specific managed file. ([official docs](https://documentation.beamng.com/modding/levels/level_formats/datablocks/) § Editor workflow; Default managed datablock file)
- Legacy TorqueScript .cs datablocks still load in some paths; new content should use JSON. ([official docs](https://documentation.beamng.com/modding/levels/level_formats/datablocks/) § Legacy .cs datablocks)
- Common problems table: not found, asset missing, loads but does nothing, duplicate names, persistent ID conflict, with causes. ([official docs](https://documentation.beamng.com/modding/levels/level_formats/datablocks/) § Common issues)
- Official levels ship no *.datablocks.json; level datablocks are art/decals/managedDecalData.json and art/forest/managedItemData.json. Core: 7 files in art/datablocks, 4 in core/art/datablocks, particles in art_shapes.zip; 88 ParticleData, 85 ParticleEmitterData, 3 PrecipitationData, 1 ParticleEmitterNodeData. (game install: content/levels/*.zip!levels/*/art/{decals,forest}/managed*Data.json; gameengine.zip!art/datablocks/*.datablocks.json; gameengine.zip!core/art/datablocks/*.datablocks.json; content/art_shapes.zip!art/shapes/particles/managedParticle*Data.json). Measured: Game 0.41.0.0: scanned all level zips and core zips for datablock JSON files and counted class values.
- ParticleData motion fields and defaults: lifetimeMS 1000, lifetimeVarianceMS 0, dragCoefficient 0 (0-5), gravityCoefficient 0 (-10..10), inheritedVelFactor 0 (0-1), constantAcceleration 0. ([official docs](https://documentation.beamng.com/modding/levels/level_formats/datablocks/particledata/) § Properties)
- colors, sizes (m, 0-50) and times take four keys; times[0] is always 0; textureName with deprecated alias animTexName. ([official docs](https://documentation.beamng.com/modding/levels/level_formats/datablocks/particledata/) § Properties)
- Flip-book: animateTexture, animTexTiling [cols, rows] max 256 tiles, animTexFrames string max 255 chars, framesPerSec 0-255. ([official docs](https://documentation.beamng.com/modding/levels/level_formats/datablocks/particledata/) § Properties)
- useInvAlpha true = normal alpha blending, false = additive; emitter blendStyle overrides. ([official docs](https://documentation.beamng.com/modding/levels/level_formats/datablocks/particledata/) § Properties)
- spinSpeed is ignored when the emitter enables orientParticles. ([official docs](https://documentation.beamng.com/modding/levels/level_formats/datablocks/particledata/) § Properties)
- All ParticleData used by one emitter should share one texture. ([official docs](https://documentation.beamng.com/modding/levels/level_formats/datablocks/particledata/) § Properties)
- ParticleEmitterData particles is a space-separated list; one picked at random per particle. ([official docs](https://documentation.beamng.com/modding/levels/level_formats/datablocks/particleemitterdata/) § Properties)
- Emitter emission defaults: lifetimeMS 0 = forever, ejectionPeriodMS 100 (1-2047), ejectionVelocity 2, velocityVariance 1, ejectionOffset 0, thetaMin/Max 0/90, phiVariance 360. ([official docs](https://documentation.beamng.com/modding/levels/level_formats/datablocks/particleemitterdata/) § Properties)
- blendStyle NORMAL/ADDITIVE/SUBTRACTIVE/PREMULTALPHA, derived from useInvAlpha if omitted. ([official docs](https://documentation.beamng.com/modding/levels/level_formats/datablocks/particleemitterdata/) § Properties)
- Rendering fields sortParticles, softnessDistance 1 m, useLighting true, ambientFactor 0, renderReflection true; highResOnly false uses low-res pass with ~400 particle global cap. ([official docs](https://documentation.beamng.com/modding/levels/level_formats/datablocks/particleemitterdata/) § Properties)
- Docs inconsistency: Particle Editor says only one particle datablock per emitter is officially supported, while the format page allows a list. ([official docs](https://documentation.beamng.com/world_editor/tools/particle_editor/) § Emitter)
- ParticleEmitterNodeData has only category; position, orientation, active, emitter, velocity live on ParticleEmitterNode. ([official docs](https://documentation.beamng.com/modding/levels/level_formats/datablocks/particleemitternodedata/) § ParticleEmitterNodeData)
- PrecipitationData fields: soundProfile, dropTexture, splashTexture, dropsPerSide 4, splashesPerSide 2, optional dropShader/splashShader. ([official docs](https://documentation.beamng.com/modding/levels/level_formats/datablocks/precipitationdata/) § Properties)
- Drop count, fall speed, box size, collision and wind are set on the Precipitation object. ([official docs](https://documentation.beamng.com/modding/levels/level_formats/datablocks/precipitationdata/) § Properties)
- Particle Editor needs the Inspector open; it spawns a temporary emitter in front of the camera that is deleted on leaving the mode. ([official docs](https://documentation.beamng.com/world_editor/tools/particle_editor/) § Basics)

<!-- beamgraph:sources:end -->

---

## `DecalRoad` vs. `MeshRoad`

<!-- beamgraph:status:start -->
> [!success] Checked: 13 statements, last on 2026-12-12
> 9 confirmed, 4 corrected after the check. 1 of them measured in a game install. Details in **the list at the end**.
<!-- beamgraph:status:end -->

See also: **Roads, AI Navgraph & Traffic Data** (editor workflow, Road Architect, navgraph and traffic).

| Feature | `DecalRoad` | `MeshRoad` |
| :--- | :--- | :--- |
| Geometry | A 2D strip projected onto the terrain (or onto static meshes if `overObjects: true`). | A generated 3D mesh with real thickness (`depth`) and top, bottom and side faces. The official MeshRoad class page says the node spline is smoothed with Catmull-Rom interpolation. |
| Collision | None documented. It is a projected decal strip, so tires ride on the terrain or the `TSStatic` collision mesh underneath. | It has its own geometry. The MeshRoad class page does not describe its collision, but the level guide (§3 and §12) says to keep collision continuous across bridge spans and blames bumps on bridges on discontinuous MeshRoad collision. Test it in game. |
| AI pathfinding | Generates the AI road network automatically when `drivability > 0`. | No AI data. Overlay an invisible `DecalRoad` or add manual segments in **Navigation Map (map.json)**. |
| Best used for | Surface roads on terrain, lane markings, dirt tracks and AI splines. | Bridges, elevated ramps, overpasses, banked concrete decks and custom 3D profiles. |

## `DecalRoad` essentials

- Each node has 4 values: `[x, y, z, width]`.
- `renderPriority` sets the draw order where roads overlap. Docs: lower values draw on top. The Decal Road Editor page says higher priority renders on top and that lower values mean higher priority; the class page's "rendered in descending renderPriority order" means the same (high to low, so the lowest value is drawn last, on top). Only the class page's example values (asphalt `10`, line `20`) conflict, so treat them with care. Official maps do not settle it on their own: on game 0.40.6.0, lane-line materials use a median of 9 and other DecalRoads a median of 6, and on west_coast_usa white lines (mostly 9 to 12) and asphalt DecalRoads (11 or 12) overlap in range. A quick in-game check: two overlapping roads with priorities 1 and 20.
- `overObjects` projects the road onto `TSStatic` decks when the static mesh's `decalType` allows it.
- `drivability` `> 0` adds the road to the AI navigation graph (`1.0` = paved, `~0.5` = gravel/dirt, `-1` = visual only, ignored by AI).
- `improvedSpline`, `smoothness` and `decalBias` smooth the curves and remove Z-fighting over terrain.

## `MeshRoad` essentials

- Each node has 8 values. Do not mix them up with the 4-value `DecalRoad` nodes.
  ```json
  "nodes": [
    [0, 0, 5, 8, 0.5, 0, 0, 1],
    [40, 0, 5, 8, 0.5, 0, 0, 1]
  ]
  ```
  Indices: `0=X`, `1=Y`, `2=Z`, `3=width`, `4=depth/thickness`, `5=normalX`, `6=normalY`, `7=normalZ`. Always normalize the node normals, or the banking twists.
- There are 3 material slots: `topMaterial`, `bottomMaterial` and `sideMaterial`. `textureLength` controls tiling along the road.
- Keep node spacing even and add support nodes around sharp transitions. Tune `breakAngle` and `widthSubdivisions` instead of adding redundant nodes. `MeshRoad` ignores the standard scene object `scale`.


> Checked against game 0.40.6.0: all 257,233 `DecalRoad` nodes in official levels have 4 values. No `MeshRoad` object occurs in any official `items.level.json`, so the `MeshRoad` details in this note rest on the documentation alone.

<!-- beamgraph:sources:start -->

---

## Sources & verification status

Checked claim by claim on 2026-12-12: 4 partly right, 9 confirmed. Anything not listed here has not been checked yet. Full table: **Verification Ledger**.

**Partly right**

- MeshRoad has full 3D collision; produces no AI data (use DecalRoad or map.json) ([official docs](https://documentation.beamng.com/modding/levels/level_classes/meshroad/) § AI / collision). **Correction:** AI part confirmed. The MeshRoad class page does not describe collision, but level guide §3.4 ('Ensure collision is continuous across spans') and §12.2 ('bumps/gaps on bridges' from 'discontinuous MeshRoad collision') show MeshRoad has collision (https://documentation.beamng.com/modding/levels/level_creation/section3/, /section12/). 'Full 3D' is still not documented; verify in game.
- DecalRoad has no collision; tires ride on terrain/TSStatic ([official docs](https://documentation.beamng.com/modding/levels/level_classes/decalorad/) § Overview)
- DecalRoad renderPriority: lower numbers draw on top ([official docs](https://documentation.beamng.com/world_editor/tools/decalroad_editor) § Decal Road Editor page, renderPriority; plus install count of DecalRoad renderPriority by material in content/levels/*.zip). **Correction:** Lower values draw on top (editor page; 'rendered in descending renderPriority order' on the class page means the same). Only the class page's example numbers conflict. Confirm with two overlapping roads in game.
- DecalRoad nodes have 4 values; MeshRoad nodes have 8 (game install: items.level.json DecalRoad objects). Measured: All 257,233 DecalRoad nodes have 4 values. No MeshRoad object occurs in any official level, so the 8-value MeshRoad layout cannot be checked from the install.. **Correction:** Keep the MeshRoad layout as documented, marked as not demonstrated by official levels.

**Confirmed**

- MeshRoad nodes have 8 values [x,y,z,width,depth,nx,ny,nz] ([official docs](https://documentation.beamng.com/modding/levels/level_classes/meshroad/) § Nodes)
- DecalRoad nodes have 4 values [x,y,z,width] ([official docs](https://documentation.beamng.com/modding/levels/level_classes/decalorad/) § Nodes)
- MeshRoad has topMaterial, bottomMaterial, sideMaterial and textureLength ([official docs](https://documentation.beamng.com/modding/levels/level_classes/meshroad/) § Materials)
- Normalize MeshRoad node normals to prevent twisted banking ([official docs](https://documentation.beamng.com/modding/levels/level_classes/meshroad/) § Normals)
- Tune breakAngle + widthSubdivisions; MeshRoad ignores object scale ([official docs](https://documentation.beamng.com/modding/levels/level_classes/meshroad/) § breakAngle / widthSubdivisions / Scale)
- drivability > 0 adds road to AI graph; 1 = paved, ~0.5 gravel/dirt, -1 = ignored by AI ([official docs](https://documentation.beamng.com/modding/levels/level_classes/decalorad/) § drivability)
- overObjects projects decal road onto static meshes ([official docs](https://documentation.beamng.com/modding/levels/level_classes/decalorad/) § overObjects)
- improvedSpline / smoothness / decalBias smooth curves and prevent Z-fighting ([official docs](https://documentation.beamng.com/modding/levels/level_classes/decalorad/) § improvedSpline / smoothness / decalBias)
- MeshRoad is a 3D generated Catmull-Rom mesh ([official docs](https://documentation.beamng.com/modding/levels/level_classes/meshroad/))

<!-- beamgraph:sources:end -->

---

## `GroundCover` & Foliage Scatter

<!-- beamgraph:status:start -->
> [!success] Checked: 7 statements, last on 2026-12-12
> 4 confirmed, 3 corrected after the check. 1 of them measured in a game install. Details in **the list at the end**.
<!-- beamgraph:status:end -->

`GroundCover` scatters grass billboards, flowers and sparse clutter procedurally at runtime, inside square grid cells around the camera. You do not have to store thousands of static objects in `items.level.json`.

## How it connects

- From the `TerrainBlock` it reads terrain height, slope, normal, terrain lightmap color (the official GroundCover page lists it among the sampled data, but the foliage shader in game 0.40.6.0, `shaders/common/foliage.hlsl`, lights billboards from the terrain normal with no lightmap input, so the lightmap may not affect what you see) and the painted terrain `layer` names from **Terrain Materials & Groundmodels**.
- For its visuals it uses an alpha-cutout foliage atlas through `material` (`billboardUVs`). It can also scatter `.dae` shapes (`shapeFilename`) exported with **blender5-collada Workflow**.

## Minimal example

The example is spread over several lines so it is easier to read. Put it on one single line when you place it in `items.level.json`, as described in **Level Structure & items.level.json**.

```json
{
  "class": "GroundCover",
  "name": "meadow_groundcover",
  "material": "meadow_foliage_atlas",
  "radius": 85,
  "dissolveRadius": 70,
  "gridSize": 8,
  "maxElements": 18000,
  "zOffset": 0.02,
  "seed": 4321,
  "reflectScale": 0,
  "shapesCastShadows": false,
  "billboardUVs": [
    [0.0, 0.0, 0.25, 0.5],
    [0.25, 0.0, 0.25, 0.5]
  ],
  "layer": ["grass", "grass"],
  "probability": [0.85, 0.15],
  "sizeMin": [0.45, 0.40],
  "sizeMax": [1.15, 0.90]
}
```

- The per-type arrays `billboardUVs`, `layer`, `probability`, `sizeMin`, `sizeMax`, `sizeExponent` and `shapeFilename` line up by array index (type 0, type 1, ...).
- Sources disagree on the saved form. The example above follows the official GroundCover page, which shows these as top-level arrays. Official levels in 0.40.6.0 do not: all 229 `GroundCover` objects have a `Types` field, and none of these per-type keys appears at the top level (**What Official Content Uses (game 0.40.6.0)**). Whether the game still reads the top-level form is unconfirmed. To match official files, place a GroundCover in the World Editor, save, and copy what it writes.
- Use `shapeFilename` and `shapeCullRadius` only for sparse rocks and small shrubs. Put trees and large assets in a `Forest` instead (**TSStatic & Forest System**).

## Common pitfalls

- Big FPS drop around water or dense grass: `reflectScale` is left high or `shapesCastShadows` is `true`. Set `reflectScale` to `0` (or very low) unless you really need reflected foliage, turn off shape shadows, and limit the scatter with `layer`, `maxSlope` and elevation limits (**Performance & Optimization Checklist**).

<!-- beamgraph:sources:start -->

---

## Sources & verification status

Checked claim by claim on 2026-12-12: 3 partly right, 4 confirmed. Anything not listed here has not been checked yet. Full table: **Verification Ledger**.

**Partly right**

- Per-type arrays billboardUVs, layer, probability, sizeMin, sizeMax, sizeExponent, shapeFilename align by index ([official docs](https://documentation.beamng.com/modding/levels/level_classes/groundcover/) § Per-type fields). **Correction:** Docs show top-level parallel arrays, but install 0.40.6.0 (What Official Content Uses, GroundCover fields) shows all 229 official GroundCover objects carry a 'Types' field and none has these keys at top level. Official saves store per-type data under Types; whether the top-level form loads is unconfirmed.
- Use shapeFilename + shapeCullRadius for sparse shapes; Forest for trees ([official docs](https://documentation.beamng.com/modding/levels/level_classes/groundcover/) § shapeFilename / shapeCullRadius)
- GroundCover queries lightmap color from terrain ([official docs](https://documentation.beamng.com/modding/levels/level_classes/groundcover/)). **Correction:** Docs say yes; the installed shader suggests the lightmap may not affect what you see.

**Confirmed**

- GroundCover fields material, radius, dissolveRadius, gridSize, maxElements, zOffset, seed, reflectScale, shapesCastShadows exist ([official docs](https://documentation.beamng.com/modding/levels/level_classes/groundcover/) § Top-level fields)
- Set reflectScale 0 and shapesCastShadows false to protect FPS ([official docs](https://documentation.beamng.com/modding/levels/level_classes/groundcover/) § Performance)
- layer constrains to painted terrain layer names ([official docs](https://documentation.beamng.com/modding/levels/level_classes/groundcover/) § layer)
- GroundCover fields reflectScale and shapesCastShadows (game install: 229 GroundCover objects). Measured: shapesCastShadows on 225 objects, reflectScale on 20. Other common fields: Types, maxElements, radius, shapeCullRadius, dissolveRadius, gridSize, maxBillboardTiltAngle, seed and wind settings.

<!-- beamgraph:sources:end -->

---

## Level Audio (`SFXSpace`, `SFXEmitter` & Audio Ribbons)

<!-- beamgraph:status:start -->
> [!success] Checked: 8 statements, last on 2026-12-12
> 5 confirmed, 3 corrected after the check. 1 of them measured in a game install. Details in **the list at the end**.
<!-- beamgraph:status:end -->

BeamNG levels play environmental FMOD audio through point and zone emitters (`SFXEmitter` / `SFXSpace`) and through Audio Ribbons, which follow a spline.

## `SFXEmitter` and `SFXSpace`

- `SFXEmitter` plays an FMOD sound event at a fixed world position, for example HVAC units, generators, birds or waterfalls.
- `SFXSpace` is a box volume that assigns a `soundAmbience` to a zone such as a tunnel, garage or canyon. The docs do not describe any reverb or filter processing of vehicle audio.

## Audio Ribbon Editor (spline-tracking FMOD audio)

A river, coastline or busy highway would otherwise need dozens of overlapping `SFXEmitter` spheres. An Audio Ribbon replaces them with one spline path and moves the emitter every frame to the point on the spline closest to the listener.

| Ribbon mode | FMOD events | Best use |
| :--- | :--- | :--- |
| Single Emitter (ambient) | 1 FMOD event | General wind, distant highway hum, coastal background. The docs call it simple to set up, with a lower performance cost. |
| Quad Emitter (4-channel) | 4 FMOD events (Front, Rear, Left, Right) | Rushing rivers and other directional flows. The virtual emitters are oriented relative to the listener. The docs call this mode suited to volumetric sounds and give the example of hearing water rush towards you (Front) differently from water flowing away (Rear). |

### How ribbon parameters map to FMOD

- Conform to Surface snaps nodes to the highest of terrain, River objects or `WaterPlane` surfaces.
- Separately, you choose Surface or Volume mode. In Surface mode an Up/Down toggle sets emission from the top or the bottom (underwater).
- The ribbon's `Speed` slider drives pitch.
- Volume is `Speed × Width × Depth`. Width is interpolated between spline nodes, so wide rapids sound louder than narrow streams.
- The interpolated Width goes to the FMOD parameter `Color`, and Distance Attenuation goes to the FMOD parameter `Texture`.


> Checked against game 0.40.6.0: official levels contain 1,363 `SFXSpace` and 139 `SFXEmitter` objects. Audio Ribbons are not scene objects in `items.level.json`. Each level stores them in its own file, `levels/<level>/dynamicAudioEmitters/ribbonData.audioSFX.json` (one JSON object per line), which `lua/ge/extensions/core/audioRibbon.lua` writes when the level is saved and reads on load. 13 official levels ship this file and 6 of them have ribbons in it. The same folder holds `forestData.audioSFX.json`, read by `core/audioForest.lua`.

<!-- beamgraph:sources:start -->

---

## Sources & verification status

Checked claim by claim on 2026-12-12: 3 partly right, 5 confirmed. Anything not listed here has not been checked yet. Full table: **Verification Ledger**.

**Partly right**

- SFXSpace defines reverb/filter spaces that process vehicle and ambient audio ([official docs](https://documentation.beamng.com/modding/levels/level_classes/sound/) § SFXSpace). **Correction:** Describe as an ambience zone via soundAmbience; reverb/vehicle processing unverified.
- Surface Conformity snaps to terrain, rivers or WaterPlane with Top/Bottom underwater emission ([official docs](https://documentation.beamng.com/world_editor/tools/audio_ribbon_editor/interface/) § General controls). **Correction:** Split: conformity snapping vs Up/Down orientation vs Surface/Volume mode.
- Width and Distance Attenuation passed to FMOD parameters for real-time EQ filtering ([official docs](https://documentation.beamng.com/world_editor/tools/audio_ribbon_editor/overview/) § FMOD parameters). **Correction:** Name the parameters Color and Texture; drop 'EQ filtering'.

**Confirmed**

- SFXEmitter plays a sound at a fixed world position ([official docs](https://documentation.beamng.com/modding/levels/level_classes/sound/) § SFXEmitter)
- Audio Ribbon moves emitter each frame to closest spline point to listener ([official docs](https://documentation.beamng.com/world_editor/tools/audio_ribbon_editor/overview/) § Overview)
- Single Emitter = 1 FMOD event; Quad = 4 events Front/Rear/Left/Right oriented relative to listener ([official docs](https://documentation.beamng.com/world_editor/tools/audio_ribbon_editor/overview/) § Modes)
- Pitch driven by Speed; volume = Speed x Width x Depth ([official docs](https://documentation.beamng.com/world_editor/tools/audio_ribbon_editor/overview/) § Pitch/volume)
- Audio Ribbons are stored in level files (game install: content/levels/*.zip levels/<lvl>/dynamicAudioEmitters/ribbonData.audioSFX.json; lua/ge/extensions/core/audioRibbon.lua). Measured: 13 levels ship ribbonData.audioSFX.json (6 non-empty), with ribbon fields like nodes, eventNameF, isUpRibbon. audioRibbon.lua saves and loads it. Ribbons are not in items.level.json.

<!-- beamgraph:sources:end -->

---

## Level Folder Anatomy & info.json

<!-- beamgraph:status:start -->
> [!success] Checked: 22 statements, last on 2026-12-14
> 21 confirmed, 1 corrected after the check. 1 of them measured in a game install. Details in **the list at the end**.
<!-- beamgraph:status:end -->

> Researched 2026-12-14 · Game version in sources: docs pages last modified June to July 2026 (site shows 0.40.2.0 patch notes); assets/ folder since 0.37. Inline markers like [S1] point to the Sources list at the end of this note.


A level (map) is a folder of files under `levels/<name>/`. Use this note when you start a new map, package one as a mod, or debug a level that does not show up in the level selector or loads with missing textures. It lists the files that must exist, what `info.json` controls, how the scene tree is split across `items.level.json` files, and how the shared `assets/` folder and `.link` files work. See **Mod Folder Anatomy & VFS** for how mod zips overlay the game files in general.

## Folder layout

- The official guide lists, under `/levels/YourMap/`: `info.json` (metadata, required), `preview.png` (required), `level.json` (level configuration; §1 does not call it required, and no official level in game 0.41.0.0 has one), `main/` (scene object files), `art/` (level-specific meshes, textures, materials, prefabs) and `source/` (your editable originals, never packaged) [S1]. Materials live in `main.materials.json` files [S1] (see **main.materials.json (PBR 1.5)**).
- Other common contents: `forest/` (vegetation placements), the terrain files `theTerrain.ter` / `theTerrain.terrain.json`, and `art/terrains`, `art/roads`, `art/decals`, `art/forest`, `art/shapes/...`, `art/prefabs` [S3][S4][S5].
- Naming: use lowercase_with_underscores and never write absolute paths like `C:\...` into level data [S1].
- Optional gameplay data sits in the same folder: `map.json` (navgraph fixes), `signals.json`, `*.sites.json`, `facilities/*.facilities.json`, `*.vehGroup.json`, `triggers.json`, and feature folders such as `buslines/`, `dragstrips/`, `driftSpots/`, `crawls/`, `quickrace/`, `camPaths/`, and legacy `scenarios/` [S6]. Missions live outside the level, at `gameplay/missions/<levelName>/<missionType>/<missionName>/` [S6]. More in **Roads, AI Navgraph & Traffic Data**.
- A level can add or override ground models with `levels/<levelName>/groundModels/*.json`; these merge after the common `/art/groundmodels.json` [S11].

## The scene tree: main/ and items.level.json

- The World Editor saves scene objects to `main/items.level.json` [S9].
- The line format (one JSON object per line, transform keys, `SimGroup` names that load a same-named subfolder) is covered in **Level Structure & items.level.json** [S2].
- The official template keeps sky objects at `main/MissionGroup/level_objects/sky_and_sun/items.level.json` [S7].
- The TerrainBlock docs show a `__parent` key naming the parent group, usually `MissionGroup` [S8].

## info.json (level metadata)

The level selector, the big map and the spawn menu read this file.

Documented keys [S10]:
- Text: `title`, `description` (usually translation IDs), `authors`, `features`, `suitablefor`, `roads`, `biome`, `country`, `region`.
- `size`: approximate `[width, height]` in meters.
- `previews`: array of image paths relative to the level folder; the first is the main thumbnail.
- `defaultSpawnPointName`: name of the default spawn object.
- `spawnPoints[]`: each has `objectname` (the scene object, usually a SpawnSphere), `translationId`, `description`, `preview` (or `previews`), optional `logbookEntry`.
- `minimap[]`: tiles with `file`, `size`, `offset`.
- `roadRules`: `rightHandDrive` (true = drive on the left) and `turnOnRed`, both default false.
- `localUnits`: display units, for example `gasoline` and `diesel`.
- `supportsTraffic`, `supportsTimeOfDay` (both default true), `defaultDate` (`year`/`month`/`day`), `isAuxiliary`.
- `hidden` is deprecated in favour of `isAuxiliary`; the loader maps it and logs a warning [S10].
- Official levels in game 0.40.6.0 also use keys the docs page does not list: `multiseat` (15 of 21 levels), `flowgraphs` (2), `disableQuickraceTimeOfDay` (1), `bigMapProperties` (1). The docs do not explain them. Counts: **What Official Content Uses (game 0.40.6.0)**.

A minimal example (written for this note, not taken from the docs):

```json
{
  "title": "My Test Map",
  "authors": "your_name",
  "size": [1024, 1024],
  "previews": ["my_map_preview.jpg"],
  "defaultSpawnPointName": "spawns_default",
  "spawnPoints": [
    {"objectname": "spawns_default", "translationId": "Default spawn", "preview": "my_map_preview.jpg"}
  ],
  "roadRules": {"rightHandDrive": false}
}
```

## Spawn points

- Spawns are `SpawnSphere` objects; `info.json` references them by name through `defaultSpawnPointName` and `spawnPoints[].objectname` [S1][S12].
- The guide suggests `spawns_default` as the default spawn name [S1].
- The sphere's `rotationMatrix` sets which way the vehicle faces [S12]. If no matching default is found, the level system may create a fallback entry [S12].

## Creating a new level

- The official guide says to start from the "Starter Level template", which comes with a spawn point, basic terrain and terrain materials, default sky/Time of Day, an ocean water plane and empty asset folders [S1]. The docs do not state where the template lives or the exact menu path.
- The guide's first steps: rename the level and confirm it loads, move the default spawn onto drivable ground, save and reload, import one small asset, assign one material, drive and check the log [S1].
- First milestone: loads without errors, one spawn, basic ground, one short road, a few props, daytime lighting, no missing textures [S13].
- Saving edits to a shipped level writes only the changed files to the user folder under the level's name, and those load in place of the originals (staff post, 2020) [S14]. See **World Editor Basics, Scene Objects & Lighting**.

## Shared assets/ folder and .link files

- Since 0.37, many textures shared between maps live in a central `assets/` folder; static meshes had not been migrated yet at that time [S15].
- Old level paths keep working through `.link` files: a JSON file named `<original file>.link` (e.g. `brick.dds.link`) whose `path` key points to the real file. The VFS loads the real file if one exists, otherwise follows the link [S16].
- `type` may be `normal`, `migrated` or `removed`; `assetUuid` and `assetVersion` are documented as not implemented yet [S16].
- JSON assets such as material files should stay inside the level folder [S16]. A real file at the same path as a link wins [S16].

## Packaging as a mod

- The zip root must contain `levels/your_map/...` directly; `your_map.zip/your_map/levels/...` is wrong [S17].
- Leave out `source/`, Blender/Photoshop/Substance projects, caches and editor backups [S17].
- Test by moving the unpacked working folder away, installing only the zip, clearing the cache and checking the log [S17].

## Common mistakes

- Spawn listed in `info.json` but its SpawnSphere is missing or renamed: spawn selection breaks [S12][S17].
- `main.materials.json` points outside the level, so textures are missing once zipped [S17].
- `.dae` / `.cdae` meshes not included in the zip [S17].
- Level not in the selector: check `info.json` and folder layout [S18].
- Wrapping `items.level.json` in a JSON array [S2].

## For AI agents

- Path: `levels/<name>/info.json`, `levels/<name>/main/items.level.json` (+ per-group subfolders), `levels/<name>/art/`, `levels/<name>/forest/`.
- `items.level.json` and `*.forest4.json` are NDJSON: validate line by line, never as one JSON document.
- Cross-check every `spawnPoints[].objectname` and `defaultSpawnPointName` against a `SpawnSphere` `name` in the scene files.
- Grep for `C:\`, `D:\`, `/source`, `/temp` in all level JSON before packaging.
- Do not rename spawn, waypoint or site names without updating every reference.
- Section 1 names `info.json` and `preview.png` as required metadata. It also lists a `level.json` (level configuration) without calling it required, and no other page documents it. No official level in game 0.41.0.0 has a root `level.json`; three (`autotest`, `garage_v2`, `johnson_valley`) still carry `main.level.json`, the older single-file scene tree (a nested `SimGroup` with `childs`), which `main/items.level.json` replaced. Do not create either for a new level.

## Unconfirmed

- Where the "Starter Level template" is, its exact name, and whether the current editor has a "new level" menu item: the official pages checked for this note do not say. A community reply (2024, not staff) says "Save As" no longer exists and suggests copying a level folder and renaming references with a community tool [S19]. The game 0.40.6.0 install agrees: the World Editor File menu (`lua/ge/extensions/editor/mainMenu.lua`) has New Level, Open Level and Save Level, and the "Save Level As" item is commented out with a note that it is disabled until asset paths can be rewritten.
- Recommended pixel size of `preview.png`: section 10 says "recommended resolution" without a number [S17].

## Sources
- [S1] Overview and requirements (Level Creation §1): https://documentation.beamng.com/modding/levels/level_creation/section1/ (official)
- [S2] Level Object Files (items.level.json): https://documentation.beamng.com/modding/levels/level_formats/items/ (official)
- [S3] Terrain, heightmaps, materials, and water (§2): https://documentation.beamng.com/modding/levels/level_creation/section2/ (official)
- [S4] Roads and drivable surfaces (§3): https://documentation.beamng.com/modding/levels/level_creation/section3/ (official)
- [S5] Props, buildings, and prefabs (§5): https://documentation.beamng.com/modding/levels/level_creation/section5/ (official)
- [S6] Level Gameplay Data: https://documentation.beamng.com/modding/levels/gameplay_data/ (official)
- [S7] Atmosphere and lighting (§7): https://documentation.beamng.com/modding/levels/level_creation/section7/ (official)
- [S8] TerrainBlock: https://documentation.beamng.com/modding/levels/level_classes/terrainblock/ (official)
- [S9] References and glossary (§13): https://documentation.beamng.com/modding/levels/level_creation/section13/ (official)
- [S10] Level Metadata (info.json): https://documentation.beamng.com/modding/levels/level_formats/info/ (official)
- [S11] Ground Models (groundmodels.json): https://documentation.beamng.com/modding/levels/level_formats/groundmodels/ (official)
- [S12] SpawnSphere: https://documentation.beamng.com/modding/levels/level_classes/spawn/ (official)
- [S13] Level Creation (index): https://documentation.beamng.com/modding/levels/level_creation/ (official)
- [S14] How do I save in the World Editor? (reply by BeamNG Team member): https://beamng.com/threads/how-do-i-save-in-the-world-editor.69094 (staff-post)
- [S15] Introducing assets/ folder: https://documentation.beamng.com/modding/levels/assets/ (official)
- [S16] Link Files: https://documentation.beamng.com/modding/file_formats/link_files/ (official)
- [S17] Packaging and publishing (§10): https://documentation.beamng.com/modding/levels/level_creation/section10/ (official)
- [S18] Troubleshooting FAQ (§12): https://documentation.beamng.com/modding/levels/level_creation/section12/ (official)
- [S19] No "Save as" option? (forum thread): https://beamng.com/threads/no-save-as-option.101244 (community)

<!-- beamgraph:sources:start -->

---

## Sources & verification status

Checked claim by claim on 2026-12-14: 1 partly right, 21 confirmed. Anything not listed here has not been checked yet. Full table: **Verification Ledger**.

**Partly right**

- A level folder contains info.json, preview.png, level.json, main/, art/ and an unpackaged source/ folder. ([official docs](https://documentation.beamng.com/modding/levels/level_creation/section1/)). **Correction:** Section 1 names info.json and preview.png as required metadata. It also lists a level.json (level configuration) without calling it required, and no other page documents it. Check a vanilla level before creating one.

**Confirmed**

- Level files and folders should use lowercase_with_underscores and no absolute paths. ([official docs](https://documentation.beamng.com/modding/levels/level_creation/section1/))
- items.level.json is line-delimited JSON with one object per line and no surrounding array. ([official docs](https://documentation.beamng.com/modding/levels/level_formats/items/))
- A SimGroup whose name matches a subfolder makes the loader read that subfolder's items.level.json. ([official docs](https://documentation.beamng.com/modding/levels/level_formats/items/))
- items.level.json objects use class, name, position, rotationMatrix and scale keys plus class-specific keys. ([official docs](https://documentation.beamng.com/modding/levels/level_formats/items/))
- info.json previews is an array of paths relative to the level folder; the first is the main thumbnail. ([official docs](https://documentation.beamng.com/modding/levels/level_formats/info/))
- info.json spawnPoints entries reference scene objects through objectname. ([official docs](https://documentation.beamng.com/modding/levels/level_formats/info/))
- roadRules.rightHandDrive true means left-side traffic; default false. ([official docs](https://documentation.beamng.com/modding/levels/level_formats/info/))
- supportsTraffic and supportsTimeOfDay default to true. ([official docs](https://documentation.beamng.com/modding/levels/level_formats/info/))
- The info.json key hidden is deprecated and replaced by isAuxiliary. ([official docs](https://documentation.beamng.com/modding/levels/level_formats/info/))
- SpawnSphere rotationMatrix sets the direction spawned vehicles face. ([official docs](https://documentation.beamng.com/modding/levels/level_classes/spawn/))
- If defaultSpawnPointName matches no object, the level system may create a fallback default spawn. ([official docs](https://documentation.beamng.com/modding/levels/level_classes/spawn/))
- Docs recommend starting a new level from the Starter Level template. ([official docs](https://documentation.beamng.com/modding/levels/level_creation/section1/))
- Saving a shipped level writes only changed files to the user folder, overriding the originals. ([BeamNG staff (forum)](https://beamng.com/threads/how-do-i-save-in-the-world-editor.69094))
- A community member says Save As no longer exists and suggests copying and renaming a level folder. (game install: lua/ge/extensions/editor/mainMenu.lua fileMenu). Measured: File menu has New/Open/Save Level; 'Save Level As' is commented out, disabled until asset paths can be rewritten.
- Since 0.37 shared textures moved to a central assets/ folder; static meshes not yet migrated. ([official docs](https://documentation.beamng.com/modding/levels/assets/))
- A .link file is JSON named after the original file plus .link, with a path key to the real file. ([official docs](https://documentation.beamng.com/modding/file_formats/link_files/))
- The VFS prefers a real file over a .link file at the same path. ([official docs](https://documentation.beamng.com/modding/file_formats/link_files/))
- A level zip must have levels/<name>/ at its root, not wrapped in another folder. ([official docs](https://documentation.beamng.com/modding/levels/level_creation/section10/))
- Packages should exclude source/, authoring files, caches and editor backups. ([official docs](https://documentation.beamng.com/modding/levels/level_creation/section10/))
- Levels can add or override ground models via levels/<levelName>/groundModels/*.json. ([official docs](https://documentation.beamng.com/modding/levels/level_formats/groundmodels/))
- Missions live at gameplay/missions/<levelName>/<missionType>/<missionName>/. ([official docs](https://documentation.beamng.com/modding/levels/gameplay_data/))

<!-- beamgraph:sources:end -->

---

## Level Lights, Flares & Night Lighting

<!-- beamgraph:status:start -->
> [!success] Checked: 27 statements, last on 2026-12-19
> 26 confirmed, 1 corrected after the check. 3 of them measured in a game install. Details in **the list at the end**.
<!-- beamgraph:status:end -->

**World Editor Basics, Scene Objects & Lighting** gives the basics: `PointLight` and `SpotLight`, `intensity` with `intensityUnit` (lm or cd), and inverse-square falloff since 0.39. Sun, sky and exposure are in **Sky, Atmosphere & Lighting (v0.39+)**.

## Light fields

`PointLight` defaults to lumens and `SpotLight` to candelas. `radius` (point) and `range` (spot) only clamp how far a light contributes. They do not define a custom falloff curve.

Fields shared by both classes (`LightBase`): `isEnabled`, `color`, `intensity`, `intensityUnit`, `brightness` (legacy), `castShadows`, `priority`, `sourceRadius`, `cookie`, `animate`, `animationType`, `animationPeriod`, `animationPhase`, `flareType`, `flareScale`.

`sourceRadius` (since 0.40) is the emitting radius in meters, used to soften clustered shadows:

| Value | Shadow |
| :--- | :--- |
| `-1` (default) | Legacy filtering |
| `0` | Hard shadows |
| above `0` | Distance-aware penumbra |

It does not change range or intensity.

### `SpotLight` cone

- `range` is the cone length in meters. `innerAngle` is the full-intensity cone, `outerAngle` the angle where light fades to nothing, both in degrees. `innerAngle` is clamped so it never exceeds `outerAngle`.
- In `cd`, widening the cone does not lower the center-beam value. In `lm`, the same flux spreads over a wider cone and the beam looks weaker.
- Rough check for a spotlight aimed at a surface: lux ≈ candela / distance². The docs example: 25,000 cd at 25 m gives about 40 lux.

### Cookies, IES and scale

- A cookie is a projected grayscale mask. White passes full light, 50% gray about half, black blocks it. It shapes the beam and leaves the physical intensity alone.
- The IES Cookie Importer turns an IES file into a cookie texture. Intensity stays controlled by `lm` or `cd`.
- Lights have no `scale` field in the Inspector. Size comes from `radius`, or from `range`, `innerAngle` and `outerAngle`. Editor scaling may write those fields, but saved content should set them directly.

> Checked against game 0.41.0.0: official levels contain 4,566 `PointLight` and 9,631 `SpotLight` objects. 196 of them set `flareType` and 29 set `cookie`.

## `LightAnimData`

Lights name a `LightAnimData` datablock to animate. It has four channels: brightness (one value), color (RGB), offset (meters, per axis) and rotation (degrees, per axis).

Each channel uses the same pattern. `brightnessA` is the value for letter `a`, `brightnessZ` the value for `z`. `brightnessKeys` is a string of letters `a` to `z` (case-insensitive); letters in between interpolate linearly. The string plays over `brightnessPeriod` seconds. `brightnessSmooth` chooses gliding or stepping between keys. A channel with empty keys or a period of 0 does not animate.

The color, offset and rotation channels (`colorA`, `offsetKeys`, `rotPeriod` and so on) take arrays of three, one entry per axis or color channel, including the `*Smooth` flags.

## `LightFlareData`

A flare is a lens effect drawn from one sprite sheet. It adds no real light, so light the scene with the light's own intensity. Lights reference a flare with `flareType` and scale it with `flareScale`.

| Field | Default | Notes |
| :--- | :--- | :--- |
| `flareEnabled` | true | Turns the flare off for every light that uses it. |
| `flareTexture` | `""` | Sprite sheet for all elements. |
| `overallScale` | 1 | Size multiplier for all elements. |
| `occlusionRadius` | 0 | Above 0: GPU occlusion query with smooth fading. 0: simple raycasts. |
| `renderReflectPass` | true | Draws the corona elements in reflection passes. |
| `Elements` | `[]` | Up to 20 elements. |

Element fields: `elementRect` (pixel rectangle in the sheet), `elementDist`, `elementScale`, `elementTint`, `elementRotate`, `elementUseLightColor` (takes the light's color in place of `elementTint`). `elementDist` places the element on the flare axis: `0` sits on the light (corona), `1` at screen center, `2` mirrored across the center. `-1` marks an unused slot and ends the list.

> Checked against game 0.41.0.0: the core files define 18 `LightFlareData` and 8 `LightAnimData` blocks, in `art/datablocks/lights.datablocks.json` and `core/art/datablocks/lights.datablocks.json`.

## Night lighting

`core_environment` switches level lights and glowing meshes between a day and a night state. It scans for:

- `PointLight`, `SpotLight` and other `LightBase` objects with `nightLight`,
- lights with `dayIntensity` or `nightIntensity`,
- `TSStatic` meshes with `nightEmissive`, and `TSStatic` meshes linked to lights through `child`.

The list refreshes when a mission starts, when you leave the editor, and when you edit Night Lighting fields in the Inspector. The switch is a hard change with no fade. Lua can read the state with `core_environment.getLightState()`.

### Fields

| Field | On | Meaning |
| :--- | :--- | :--- |
| `nightLight` | lights | Puts the light under automatic control. Accepted true values: `1`, `true`, `yes`, `on`. |
| `dayIntensity` / `nightIntensity` | lights | `intensity` for each period, in the light's unit. If only one is set, only that period changes. |
| `nightEmissive` | `TSStatic` | Sets the mesh `instanceColor` RGB to the emissive color at night and to black by day. Alpha is kept. The mesh should support instance color and normally uses `useInstanceRenderData`. |
| `nightEmissiveColor` | `TSStatic` | `"0.74 0.88 1"` (normalized) or `"189 225 255"` (8-bit style). |
| `child`, `child1`, `child2`… | `TSStatic` | Names of linked lights, separated by spaces or commas, up to 256 indexed fields. The first linked light's color overrides `nightEmissiveColor`. |

Save controlled lights switched off: `"isEnabled": false` with `"nightLight": "1"`. These are dynamic fields stored in `items.level.json`. The Inspector edits them in its Night Lighting section, for a selection of one object type. Before saving, the system applies the daytime state so the night preview is not written to the file. The registry stores object IDs, so renaming a linked light means updating the mesh's `child` field.

### Night window

By default night runs from the calculated sunset to sunrise. To override it, set `nightLightsNightStart` and `nightLightsNightEnd` as dynamic fields on `theLevelInfo`, in `TimeOfDay` units (0.25 ≈ 18:00, 0.75 ≈ 06:00). The window can wrap past midnight. If only one field is set, the other uses its default (0.25 for start, 0.75 for end). Equal start and end values turn automatic night lighting off.

West Coast USA keeps its night lights under `levels/west_coast_usa/main/MissionGroup/nightlights/`, in subfolders by fixture type. It is the reference to copy from.

> Checked against game 0.41.0.0: 8 official levels have lights with a true `nightLight` (11,804 lights in total, 8,188 of them in Italy and 3,253 in West Coast USA), and 5,662 `TSStatic` objects set `nightEmissive`. No official `LevelInfo` sets `nightLightsNightStart` or `nightLightsNightEnd`.

## Example

A street lamp mesh and its light, two lines in `items.level.json`. Names and values are illustrative.

```json
{"class": "SpotLight", "name": "myLevel_lamp01_light", "__parent": "nightlights",
 "position": [210.5, -88.2, 36.4], "isEnabled": false, "nightLight": "1",
 "intensity": 4000, "intensityUnit": "cd", "range": 18, "innerAngle": 50, "outerAngle": 80,
 "color": [1, 0.85, 0.65, 1], "sourceRadius": 0.1}
{"class": "TSStatic", "name": "myLevel_lamp01", "__parent": "nightlights",
 "shapeName": "/levels/my_level/art/shapes/lamp.dae", "position": [210.5, -88.2, 30],
 "useInstanceRenderData": true, "nightEmissive": "1", "child": "myLevel_lamp01_light"}
```

The mesh takes its night glow color from the linked light. Vehicle lights work differently; see **GlowMaps & Vehicle Lighting**.

<!-- beamgraph:sources:start -->

---

## Sources & verification status

Checked claim by claim on 2026-12-19: 1 partly right, 26 confirmed. Anything not listed here has not been checked yet. Full table: **Verification Ledger**.

**Partly right**

- Night window: sunset to sunrise by default; nightLightsNightStart/End on theLevelInfo (0.25 ~ 18:00, 0.75 ~ 06:00); wraps midnight; single field falls back to default; equal values disable. ([official docs](https://documentation.beamng.com/modding/levels/night_lighting/) § Time of day window). **Correction:** Report omitted that the fallback defaults are 0.25 and 0.75 and that the window can wrap past midnight; fields sit on theLevelInfo.

**Confirmed**

- PointLight defaults to lumens, SpotLight to candelas; radius/range only clamp contribution, no custom falloff curve. ([official docs](https://documentation.beamng.com/modding/levels/level_classes/lights/) § Overview)
- LightBase shared field list. ([official docs](https://documentation.beamng.com/modding/levels/level_classes/lights/) § Common LightBase fields)
- sourceRadius (0.40+): -1 legacy default, 0 hard, >0 penumbra; no change to range or intensity. ([official docs](https://documentation.beamng.com/modding/levels/level_classes/lights/) § Common LightBase fields)
- SpotLight range, innerAngle, outerAngle; innerAngle clamped to outerAngle. ([official docs](https://documentation.beamng.com/modding/levels/level_classes/lights/) § SpotLight fields)
- In cd the cone width does not lower centre intensity; in lm a wider cone spreads the flux. ([official docs](https://documentation.beamng.com/modding/levels/level_classes/lights/) § Cone angle and intensity)
- lux ~ cd / distance^2; 25,000 cd at 25 m ~ 40 lux. ([official docs](https://documentation.beamng.com/modding/levels/level_classes/lights/) § Cone angle and intensity)
- Cookies are grayscale masks: white full, 50% gray half, black blocks; intensity stays physical. ([official docs](https://documentation.beamng.com/modding/levels/level_classes/lights/) § Light cookies)
- IES Cookie Importer converts IES files to cookies; intensity still from lm/cd. ([official docs](https://documentation.beamng.com/modding/levels/level_classes/lights/) § IES profiles)
- Lights have no scale field in the Inspector; size from radius or range and angles. ([official docs](https://documentation.beamng.com/modding/levels/level_classes/lights/) § Scale behavior)
- flareType references LightFlareData, flareScale scales it; flares add no real light. ([official docs](https://documentation.beamng.com/modding/levels/level_classes/lights/) § Light flares)
- Official levels: 4,566 PointLight, 9,631 SpotLight; 196 set flareType, 29 set cookie. (game install: content/levels/*.zip!levels/*/main/**/items.level.json). Measured: Game 0.41.0.0: counted classes and non-empty fields.
- LightAnimData channels brightness, color, offset, rotation with *A/*Z values, a-z *Keys over *Period, *Smooth; empty keys or period 0 = no animation. ([official docs](https://documentation.beamng.com/modding/levels/level_formats/datablocks/lightanimdata/) § Properties)
- Color, offset and rot channels use arrays of three including *Smooth. ([official docs](https://documentation.beamng.com/modding/levels/level_formats/datablocks/lightanimdata/) § Properties)
- LightFlareData fields flareEnabled, flareTexture, overallScale, occlusionRadius (>0 GPU query, 0 raycasts), renderReflectPass, Elements up to 20. ([official docs](https://documentation.beamng.com/modding/levels/level_formats/datablocks/lightflaredata/) § Properties)
- elementDist 0 corona, 1 screen centre, 2 mirrored, -1 ends list; element fields incl. elementUseLightColor. ([official docs](https://documentation.beamng.com/modding/levels/level_formats/datablocks/lightflaredata/) § Properties)
- Core files define 18 LightFlareData and 8 LightAnimData. (game install: gameengine.zip!art/datablocks/lights.datablocks.json; gameengine.zip!core/art/datablocks/lights.datablocks.json). Measured: Game 0.41.0.0: counted classes (10+8 flares, 1+7 anims).
- core_environment scans nightLight lights, dayIntensity/nightIntensity lights, nightEmissive TSStatics and child-linked TSStatics. ([official docs](https://documentation.beamng.com/modding/levels/night_lighting/) § Overview)
- Registry refreshes on mission start, editor deactivation and Inspector edits; switch has no fade; core_environment.getLightState(). ([official docs](https://documentation.beamng.com/modding/levels/night_lighting/) § Overview; Advanced notes)
- nightLight truthy values 1, true, yes, on; save with isEnabled false and nightLight "1". ([official docs](https://documentation.beamng.com/modding/levels/night_lighting/) § Object fields)
- dayIntensity/nightIntensity set intensity per period; one side only changes that side. ([official docs](https://documentation.beamng.com/modding/levels/night_lighting/) § Object fields)
- nightEmissive switches instanceColor (night RGB, day black, alpha kept); mesh normally uses useInstanceRenderData. ([official docs](https://documentation.beamng.com/modding/levels/night_lighting/) § Object fields)
- nightEmissiveColor accepts normalized or 8-bit style strings. ([official docs](https://documentation.beamng.com/modding/levels/night_lighting/) § Object fields)
- child, child1... up to 256, space or comma separated; first linked light colour overrides nightEmissiveColor. ([official docs](https://documentation.beamng.com/modding/levels/night_lighting/) § Object fields)
- Fields saved in items.level.json, edited in Inspector Night Lighting section; save applies daytime state; renaming linked light needs child update. ([official docs](https://documentation.beamng.com/modding/levels/night_lighting/) § Storage and editing; Advanced notes)
- West Coast USA night lights under levels/west_coast_usa/main/MissionGroup/nightlights/ in fixture subfolders. ([official docs](https://documentation.beamng.com/modding/levels/night_lighting/) § West Coast USA reference)
- 8 levels have true nightLight (11,804 lights; 8,188 Italy, 3,253 WCUSA); 5,662 TSStatic set nightEmissive; no LevelInfo sets the window fields. (game install: content/levels/*.zip!levels/*/main/**/items.level.json). Measured: Game 0.41.0.0: counted per line.

<!-- beamgraph:sources:end -->

---

## Level Structure & `items.level.json`

<!-- beamgraph:status:start -->
> [!success] Checked: 10 statements, last on 2026-12-12
> 8 confirmed, 2 corrected after the check. 1 of them measured in a game install. Details in **the list at the end**.
<!-- beamgraph:status:end -->

See also: **Level Folder Anatomy & info.json** (folder layout, full `info.json` keys, `.link` files, packaging).

Every BeamNG level mounts under `/levels/<levelname>/`. Its scene hierarchy is stored as line-delimited JSON in `items.level.json`, next to the binary terrain file and the instanced forest files.

## Main level files

| File / Path | Role |
| :--- | :--- |
| `info.json` | The level selector card (`title`, `description`, `previews`, `size`, `spawnPoints` pointing to `SpawnSphere` names). |
| `main/items.level.json` | The root of the scene tree. In official levels it holds only the `MissionGroup` `SimGroup`; the objects (`TerrainBlock`, `Forest`, `TimeOfDay`, `ScatterSky`, `SpawnSphere`, `TSStatic`, `DecalRoad`, `SFXEmitter` and so on) sit in group files below it. Official 0.40.6.0 levels contain no class named `Sky` (they use `ScatterSky`, plus one `SkyBox`) and no `MeshRoad`. |
| `main/<GroupName>/items.level.json` | A subfolder file, loaded automatically (and recursively) whenever the parent file has a `SimGroup` with exactly that `name`. |
| `<name>.ter` & `<name>.terrain.json` | The binary `.ter` holds the heightmap, layer map and material names (`TerrainBlock.terrainFile` points at it). `.terrain.json` is only a metadata companion; the engine reads the `.ter` (**Terrain Materials & Groundmodels**). |
| `map.json` | Optional manual AI navigation graph segments (**Navigation Map (map.json)**). |
| `forest/*.forest4.json` | Placed vegetation and scatter instances, one per line (**TSStatic & Forest System**). |

## Line-delimited JSON format

Never wrap `items.level.json` in a JSON array `[...]`. Each line must be exactly one standalone, valid JSON object with a valid `"class"` field (and, for most objects, a `"name"`), and no trailing commas:

```json
{"class":"SimGroup","name":"Buildings","__parent":"MissionGroup"}
{"class":"TSStatic","name":"garage_01","__parent":"Buildings","position":[12.5,-40.0,100.2],"rotationMatrix":[1,0,0,0,1,0,0,0,1],"scale":[1,1,1],"shapeName":"/levels/my_map/art/shapes/garage_01.dae"}
{"class":"SpawnSphere","name":"spawn_default","__parent":"PlayerDropPoints","dataBlock":"SpawnSphereMarker","position":[0,0,100.5],"radius":5}
```

These lines come from different files: each object goes in the file of the group it names in `__parent`. The full layout, as loaded in game 0.41.0.0, is in **Starter - Level Snippets**.

- A `SimGroup` line like `{"class":"SimGroup","name":"Buildings"}` tells BeamNG to look for `Buildings/items.level.json` next to the current file and load all objects in it. That file can declare its own groups in turn. If the file is missing, the game logs "Unable to deserialize file ... Path not found".
- Every object except `MissionGroup` names its group in `__parent`. In game 0.41.0.0 an object without it is still created, with a logged error ("object has no parent, putting it into MissionGroup").
- The spawn name is your choice. Use the same name as `defaultSpawnPointName` in `info.json`; **Level Folder Anatomy & info.json** uses `spawns_default`, the name the guide suggests.
- The console logs malformed JSON lines and skips them. Validate line by line after any scripted batch edit.

<!-- beamgraph:sources:start -->

---

## Sources & verification status

Checked claim by claim on 2026-12-12: 2 partly right, 8 confirmed. Anything not listed here has not been checked yet. Full table: **Verification Ledger**.

**Partly right**

- Each line must have a "class" field ([official docs](https://documentation.beamng.com/modding/levels/level_formats/items/) § Required fields). **Correction:** Each object needs a valid "class" and (for most objects) a "name".
- Terrain is stored as <name>.ter + <name>.terrain.json (heightmap + painted material layers) ([official docs](https://documentation.beamng.com/modding/levels/level_formats/terrain/) § .ter / .terrain.json). **Correction:** The .ter holds heightmap, layer map and material names; .terrain.json is metadata only (engine reads the .ter). TerrainBlock.terrainFile points at the .ter.

**Confirmed**

- items.level.json is line-delimited JSON: one standalone JSON object per line, never wrapped in [...], no trailing commas ([official docs](https://documentation.beamng.com/modding/levels/level_formats/items/) § Format)
- Root scene lives in main/items.level.json; a SimGroup line named X causes <dir>/X/items.level.json to be loaded recursively ([official docs](https://documentation.beamng.com/modding/levels/level_formats/items/) § SimGroup / folder loading)
- Malformed JSON lines are logged in the console and skipped ([official docs](https://documentation.beamng.com/modding/levels/level_formats/items/) § Error handling)
- Transform keys: position [x,y,z], rotationMatrix 9 values, scale [x,y,z] ([official docs](https://documentation.beamng.com/modding/levels/level_formats/items/) § Transform fields)
- info.json holds title, description, previews, size, and spawnPoints pointing to SpawnSphere names ([official docs](https://documentation.beamng.com/modding/levels/level_formats/info/) § Common fields / spawnPoints)
- map.json is an optional manual AI navigation graph file at level root ([official docs](https://documentation.beamng.com/modding/levels/level_formats/map/) § Overview)
- forest/*.forest4.json holds line-delimited placed vegetation instances ([official docs](https://documentation.beamng.com/modding/levels/level_formats/forest/) § .forest4.json)
- items.level.json is one JSON object per line, never wrapped in an array (game install: content/levels/*.zip, 1,275 items.level.json files). Measured: 152,004 object lines in 21 official levels: none wrapped in an array, none failing to parse.

<!-- beamgraph:sources:end -->

---

## Navigation Map (`map.json`)

<!-- beamgraph:status:start -->
> [!success] Checked: 12 statements, last on 2026-12-12
> 7 confirmed, 5 corrected after the check. 2 of them measured in a game install. Details in **the list at the end**.
<!-- beamgraph:status:end -->

See also: **Roads, AI Navgraph & Traffic Data** (how roads, waypoints, vehicle groups and traffic fit together).

`/levels/<levelname>/map.json` is an optional, hand-written navigation graph file. The docs say the navigation map is used by AI, traffic, navigation, route generation and related gameplay systems. A `map.json` adds to that graph where the one generated from `DecalRoad` objects is not enough: bridges, tunnels, multi-level overpasses, private connectors or complex junctions.

## How the navigation graph is built

On level load BeamNG merges three sources automatically:
1. `DecalRoad` objects with `drivability > 0` (**DecalRoad vs MeshRoad**)
2. `BeamNGWaypoint` objects (unless `excludeFromMap` is set)
3. Manual `segments` declared in `map.json`

> `map.json` has no visual geometry. It only connects existing node names into drivable AI edges: `BeamNGWaypoint` names, nodes generated from `DecalRoad` objects, or other existing navigation nodes.

## Schema and options

```json
{
  "segments": {
    "bridge_span": {
      "nodes": ["Bridge1_A", "Bridge1_B"],
      "drivability": 1
    },
    "tunnel_eastbound": {
      "nodes": ["tunnel_A_1", "tunnel_A_2", "tunnel_A_3"],
      "oneWay": true,
      "flipDirection": false,
      "autoLanes": false,
      "lanesLeft": 1,
      "autoJunction": false,
      "drivability": 1
    }
  }
}
```

- `nodes` can also be a range string such as `"tunnel_A_1-tunnel_A_10"`. Both ends need the same prefix and a numeric suffix.
- `oneWay` and `flipDirection`: by default, travel follows the order of the `nodes` array (`A → B → C`). `"flipDirection": true` reverses the legal direction (`C → B → A`) without reordering the authored nodes.
- `autoJunction: false`: use it on overpasses, tunnels and tight parallel ramps. It stops the graph builder from joining an overpass node to the highway directly underneath. Where the overpass is a `DecalRoad`, set `autoJunction: false` on the road object, as official levels (0.40.6.0) do on 236 roads. For waypoint-only segments in `map.json` there is no road object, so use the documented segment field and check the result with the navgraph debug view (**Hotkeys & Debug Overlays**). That official levels never set it in `map.json` does not show the segment field fails.
- `autoLanes`, `lanesLeft`, `lanesRight`: `autoLanes` defaults to `true`, and `lanesLeft`/`lanesRight` are only used when `"autoLanes": false`.
- Other segment fields: `speedLimit` (m/s; `<= 0` = estimated), `type` (e.g. `private`), `gatedRoad`, `hiddenInNavi`.
- `rightHandDrive` is not a `map.json` field. Set it in the level's `info.json` as `"roadRules": {"rightHandDrive": true}`.
- To debug, turn on Navigation Graph Debug in the World Editor (or export the map graph as SVG) and check junction merges, lane directions and drivability colors (**Hotkeys & Debug Overlays**).

<!-- beamgraph:sources:start -->

---

## Sources & verification status

Checked claim by claim on 2026-12-12: 1 contradicted, 4 partly right, 7 confirmed. Anything not listed here has not been checked yet. Full table: **Verification Ledger**.

**Contradicted**

- rightHandDrive is a map.json option adjusting lane-side interpretation ([official docs](https://documentation.beamng.com/modding/levels/level_formats/map/) § rightHandDrive). **Correction:** Move to info.json: "roadRules": {"rightHandDrive": true}.

**Partly right**

- map.json nodes reference existing BeamNGWaypoint or DecalRoad node names ([official docs](https://documentation.beamng.com/modding/levels/level_formats/map/) § Node references). **Correction:** Map format page also allows 'other existing navigation nodes' besides BeamNGWaypoint names and DecalRoad-generated nodes (https://documentation.beamng.com/modding/levels/level_formats/map/).
- lanesLeft is a segment field ([official docs](https://documentation.beamng.com/modding/levels/level_formats/map/) § Segment fields). **Correction:** Example with lanesLeft must also set "autoLanes": false, otherwise lanesLeft is ignored.
- Missing segment fields not covered: speedLimit, autoLanes, type/gatedRoad/hiddenInNavi ([official docs](https://documentation.beamng.com/modding/levels/level_formats/map/) § Segment fields). **Correction:** Add these fields to the schema list.
- map.json segments use autoJunction: false for overpasses (game install: 11 map.json files; DecalRoad objects). Measured: map.json has one top-level key, segments; segment keys are nodes, drivability, oneWay, flipDirection, lanesLeft, speedLimit, gatedRoad, lanesRight. autoJunction is not used in any map.json but is set on 236 DecalRoad objects (autoLanes on 203).. **Correction:** When the overpass is a DecalRoad, set autoJunction: false on the road object (official levels do this on 236 roads). For waypoint-only segments in map.json, use the documented segment field and check the result with navgraph debug drawing.

**Confirmed**

- Navgraph is merged from DecalRoads with drivability>0, BeamNGWaypoints (unless excludeFromMap), and map.json segments ([official docs](https://documentation.beamng.com/modding/levels/level_formats/map/) § Graph sources)
- map.json has top-level 'segments' object keyed by segment name; each has nodes array ([official docs](https://documentation.beamng.com/modding/levels/level_formats/map/) § Structure)
- autoJunction: false prevents welding overpass/tunnel nodes to roads beneath ([official docs](https://documentation.beamng.com/modding/levels/level_formats/map/) § autoJunction)
- oneWay/flipDirection: direction follows nodes order; flipDirection reverses ([official docs](https://documentation.beamng.com/modding/levels/level_formats/map/) § Segment fields)
- drivability in map.json segment ([official docs](https://documentation.beamng.com/modding/levels/level_formats/map/) § Segment fields)
- Debug via navigation graph debug drawing and SVG export ([official docs](https://documentation.beamng.com/modding/levels/level_formats/map/) § Debugging)
- rightHandDrive belongs in info.json roadRules (game install: level info.json files). Measured: roadRules occurs in 3 level info.json files with keys turnOnRed (2) and rightHandDrive (1, automation_test_track).

<!-- beamgraph:sources:end -->

---

## Roads, AI Navgraph & Traffic Data

<!-- beamgraph:status:start -->
> [!success] Checked: 23 statements, last on 2026-12-14
> 22 confirmed, 1 corrected after the check. Details in **the list at the end**.
<!-- beamgraph:status:end -->

> Researched 2026-12-14 · Game version in sources: not stated per page (docs site shows 0.40.2.0; Road Architect page last modified Oct 2024). Inline markers like [S1] point to the Sources list at the end of this note.


Roads in a BeamNG map are something to see and drive on, and they also tell the AI where it may drive. Visual roads are usually `DecalRoad` (projected onto terrain) or `MeshRoad` (real geometry). The AI uses a navigation graph ("navgraph") built from DecalRoads with positive drivability, `BeamNGWaypoint` objects and optional `map.json` fixes. Traffic also needs vehicle groups and level settings. Use this note when adding roads, when AI traffic ignores or misuses roads, or when setting up traffic vehicles. Folder layout is in **Level Folder Anatomy & info.json**.

## Road types

- DecalRoad projects surfaces, lines and edges onto terrain; suits most roads [S1].
- MeshRoad is a spline of rectangular mesh segments with real thickness, used for bridges, overpasses and complex sections [S1][S2].
- Decals add markings, cracks and patches [S1].
- Road Architect builds procedural road networks with profiles, junctions, terraforming, and props such as barriers, lights and signs [S3].
- Spline tools (Road/Mesh/Decal/Assembly Spline, Master Spline) and a Drive Path Editor also exist in the World Editor tool list [S4].

## DecalRoad: placing and main fields

- In the Decal Road Editor, hold ALT and left-click to place nodes; release ALT to finish. A new road may stay invisible until you set a Material in the Inspector [S5].
- Fields: `material`, `nodes` (each `[x, y, z, width]`), `textureLength` (meters per texture repeat), `renderPriority`, `zBias`/`decalBias`, `distanceFade`, `startEndFade`, `overObjects` (project onto meshes, needed for bridges), spline settings `improvedSpline`, `smoothness`, `detail`, `looped`, legacy `breakAngle` [S6].
- `renderPriority` layering: lower values draw on top. The editor page says so directly ("lower values means higher priority") [S5], and the class page's "rendered in descending renderPriority order" means the same, since the lowest value is drawn last [S6]. Only the class page's example numbers (asphalt `10`, line `20`) conflict. Confirm in game with two overlapping roads (see **DecalRoad vs MeshRoad**).
- Same `renderPriority` on stacked roads causes z-fighting [S1].

## DecalRoad: AI / navigation fields

- `drivability`: `-1` = not in the AI map (visual only); `1` normal road; `0.5` rough/dirt; `0` very poor, generally avoided. Must be above 0 for traffic to use it [S6]. The editor page gives the range 0 to 1, and -1 to exclude [S5].
- `oneWay` (direction follows node order) and `flipDirection` [S6].
- `autoLanes`, or manual `lanesLeft`/`lanesRight`, interpreted with `roadRules.rightHandDrive` from `info.json` [S6].
- `gatedRoad`: private/restricted; traffic does not spawn there but AI can still drive it [S5][S6].
- `autoJunction`: auto-connect crossings; turn off for overpasses, tunnels and close parallel roads [S6].
- `useSubdivisions`: smoother navgraph on curves [S5][S6]. `hiddenInNavi`: hide in navigation display [S6].
- Editor toolbar option "Only AI Roads" limits selection to roads with drivability [S5].
- In official levels (game 0.40.6.0), only 4,226 of 44,513 DecalRoads write `drivability`, and `autoJunction` is set on 236 DecalRoads but in no `map.json` segment (**What Official Content Uses (game 0.40.6.0)**). Most roads are visual decals that leave the field at its default.

## MeshRoad

- Node layout and material fields are in **DecalRoad vs MeshRoad**; the editor uses the same ALT+click workflow [S2].
- Keep collision continuous over bridges. If curves look angular, lower `breakAngle` or add nodes [S1][S7].
- No `MeshRoad` object occurs in any official level of game 0.40.6.0, so its behaviour rests on the docs (**What Official Content Uses (game 0.40.6.0)**).

## Road Architect

- Open the World Editor (F11) and click the Road Architect mode button; "Add a new spline road", then click to place nodes [S8].
- Edit Mode and Render Mode: only Render Mode generates meshes, decals, the collision mesh and navigation graph so roads are drivable and usable by AI traffic [S3][S8].
- Road classes Urban, Highway, Dirt; cross-class links need transition pieces [S3].
- Sessions save as a `.json` network plus a 16-bit 1-channel terrain `.png`, and load only on the map they were made on. OpenDRIVE `.xodr` import/export is BeamNG.tech only and work in progress [S9].

## The navgraph

- Built from `BeamNGWaypoint` objects, DecalRoads with drivability > 0, and `map.json` segments [S10].
- `map.json` (optional, `levels/<levelName>/map.json`) adds manual connections; its segment fields are listed in **Navigation Map (map.json)** [S10]. `nodes` may be an array or a range string like `"a_1-a_10"`, and may name `BeamNGWaypoint` objects, nodes generated from DecalRoads, or other nav nodes [S10].
- Every node a segment names must exist or the segment fails [S10].
- After loading, the engine merges nodes, resolves junctions and simplifies, so the runtime graph differs from the file [S10].
- `BeamNGWaypoint`: `name` is what `map.json` refers to; `scale` acts as radius (keep uniform); `excludeFromMap: true` hides it from the AI map, which mission-only waypoints should use [S11].
- After editing roads, waypoints or `map.json`, reload the navgraph [S12].

A minimal `map.json` example (written for this note, not taken from the docs):

```json
{
  "segments": {
    "tunnel_link": {"nodes": "tun_1-tun_4", "drivability": 1, "oneWay": false}
  }
}
```

## Traffic and vehicle groups

- Traffic setup spans several files. It combines `info.json` (`supportsTraffic`, `roadRules`), drivable roads/waypoints, `map.json`, sites parking data, `signals.json` and vehicle groups [S12][S13].
- `*.vehGroup.json` lists which vehicles may spawn, not where. Locations: shared `vehicleGroups/**/*.vehGroup.json`, per level `levels/<levelName>/*.vehGroup.json` (commonly `traffic.vehGroup.json`, `police.vehGroup.json`), per mission `.../custom.vehGroup.json` [S14].
- Keys: `type` (`custom` for hand-made), `name`, `tags`, `data` (array of `{model, config, paintName}`); keep unknown fields [S14].
- The Vehicle Groups Manager window (Windows > Gameplay) saves all groups to `<user folder>/settings/editor/vehicleGroups.json`; File > Export writes a single group file [S15].
- Traffic Manager tool: lights it creates are obeyed by AI; signs it places are not [S16].

## Spawn points

- `SpawnSphere` objects named in `info.json`; rotate the sphere to set facing; give clearance and avoid steep slopes [S17].

## Common mistakes

- Road invisible after creation: no material assigned [S5].
- AI ignores a road: `drivability` is -1 or 0 [S6].
- AI drives the wrong way on a one-way: use `flipDirection` [S6].
- Bridges/overpasses joined to the road below: disable `autoJunction` [S6].
- Renamed waypoint breaks `map.json` segments [S10][S11].

## For AI agents

- Check `drivability > 0` on every road meant for traffic, and that `info.json` `supportsTraffic` is not false.
- Validate that every `map.json` node name matches a `BeamNGWaypoint` with `excludeFromMap` false, or another existing nav node [S10][S11].
- Put level traffic pools in `levels/<name>/traffic.vehGroup.json`; `model`/`config` must exist in the user's install (check `vehicles/<model>/`).
- Do not hand-edit Road Architect session JSON on a different map.

## Unconfirmed

- How DecalRoad `drivability` numerically weights against `map.json` segments: the map.json page does not say [S10].

## Sources
- [S1] Roads and drivable surfaces (§3): https://documentation.beamng.com/modding/levels/level_creation/section3/ (official)
- [S2] Meshroad Editor: https://documentation.beamng.com/world_editor/tools/meshroad_editor/ (official)
- [S3] Road Architect: Introduction: https://documentation.beamng.com/world_editor/tools/road_architect/introduction/ (official)
- [S4] World Editor Tools index: https://documentation.beamng.com/world_editor/tools/ (official)
- [S5] Decal Road Editor: https://documentation.beamng.com/world_editor/tools/decalroad_editor/ (official)
- [S6] DecalRoad (class): https://documentation.beamng.com/modding/levels/level_classes/decalorad/ (official)
- [S7] Troubleshooting FAQ (§12): https://documentation.beamng.com/modding/levels/level_creation/section12/ (official)
- [S8] Road Architect: Getting Started: https://documentation.beamng.com/world_editor/tools/road_architect/getting_started/ (official)
- [S9] Road Architect: Disk Options: https://documentation.beamng.com/world_editor/tools/road_architect/disk_options/ (official)
- [S10] Navigation Map (map.json): https://documentation.beamng.com/modding/levels/level_formats/map/ (official)
- [S11] BeamNGWaypoint: https://documentation.beamng.com/modding/levels/level_classes/beamngwaypoint/ (official)
- [S12] Level Gameplay Data: https://documentation.beamng.com/modding/levels/gameplay_data/ (official)
- [S13] Level Metadata (info.json): https://documentation.beamng.com/modding/levels/level_formats/info/ (official)
- [S14] Vehicle Groups (*.vehGroup.json): https://documentation.beamng.com/modding/file_formats/vehicle_groups/ (official)
- [S15] Vehicle Groups Manager: https://documentation.beamng.com/world_editor/windows/vehicle_groups_editor/ (official)
- [S16] Traffic Manager: https://documentation.beamng.com/world_editor/tools/traffic_manager/ (official)
- [S17] SpawnSphere: https://documentation.beamng.com/modding/levels/level_classes/spawn/ (official)

<!-- beamgraph:sources:start -->

---

## Sources & verification status

Checked claim by claim on 2026-12-14: 1 partly right, 22 confirmed. Anything not listed here has not been checked yet. Full table: **Verification Ledger**.

**Partly right**

- renderPriority semantics are inconsistent between the class page and editor page. ([official docs](https://documentation.beamng.com/modding/levels/level_classes/decalorad/))

**Confirmed**

- DecalRoad projects onto terrain; MeshRoad generates geometry for bridges and complex sections. ([official docs](https://documentation.beamng.com/modding/levels/level_creation/section3/))
- Decal roads are placed with ALT+left click and may be invisible until a material is set. ([official docs](https://documentation.beamng.com/world_editor/tools/decalroad_editor/))
- DecalRoad nodes are [x, y, z, width] entries. ([official docs](https://documentation.beamng.com/modding/levels/level_classes/decalorad/))
- DecalRoad drivability -1 excludes it from the AI map; must be above 0 for traffic. ([official docs](https://documentation.beamng.com/modding/levels/level_classes/decalorad/))
- overObjects lets a DecalRoad project onto static meshes. ([official docs](https://documentation.beamng.com/modding/levels/level_classes/decalorad/))
- autoJunction should be disabled for overpasses, tunnels and close parallel roads. ([official docs](https://documentation.beamng.com/modding/levels/level_classes/decalorad/))
- gatedRoad stops traffic spawning but AI can still drive the road. ([official docs](https://documentation.beamng.com/world_editor/tools/decalroad_editor/))
- lanesLeft/lanesRight are interpreted with roadRules.rightHandDrive. ([official docs](https://documentation.beamng.com/modding/levels/level_classes/decalorad/))
- MeshRoad uses topMaterial, bottomMaterial, sideMaterial and per-node Width/Depth. ([official docs](https://documentation.beamng.com/world_editor/tools/meshroad_editor/))
- Road Architect generates meshes, collision and navgraph only in Render Mode. ([official docs](https://documentation.beamng.com/world_editor/tools/road_architect/introduction/))
- Road Architect sessions are a JSON plus 16-bit terrain PNG, loadable only on the original map. ([official docs](https://documentation.beamng.com/world_editor/tools/road_architect/disk_options/))
- The navgraph combines BeamNGWaypoints, drivable DecalRoads and map.json segments. ([official docs](https://documentation.beamng.com/modding/levels/level_formats/map/))
- map.json top-level key is segments; each segment has nodes and optional drivability, oneWay, speedLimit etc. ([official docs](https://documentation.beamng.com/modding/levels/level_formats/map/))
- map.json speedLimit is in m/s; missing or <=0 is auto-estimated. ([official docs](https://documentation.beamng.com/modding/levels/level_formats/map/))
- A map.json segment fails if any referenced node is missing. ([official docs](https://documentation.beamng.com/modding/levels/level_formats/map/))
- BeamNGWaypoint excludeFromMap true removes it from AI navigation; scale acts as radius. ([official docs](https://documentation.beamng.com/modding/levels/level_classes/beamngwaypoint/))
- Reload the navgraph after editing roads, waypoints or map.json. ([official docs](https://documentation.beamng.com/modding/levels/gameplay_data/))
- vehGroup files list which vehicles may spawn, not where. ([official docs](https://documentation.beamng.com/modding/file_formats/vehicle_groups/))
- Level vehicle groups live at levels/<levelName>/*.vehGroup.json, commonly traffic and police. ([official docs](https://documentation.beamng.com/modding/file_formats/vehicle_groups/))
- vehGroup keys: type, name, tags, data with model, config, paintName. ([official docs](https://documentation.beamng.com/modding/file_formats/vehicle_groups/))
- Vehicle Groups Manager saves all groups to settings/editor/vehicleGroups.json in the user folder. ([official docs](https://documentation.beamng.com/world_editor/windows/vehicle_groups_editor/))
- Traffic Manager lights are obeyed by AI; its signs are not. ([official docs](https://documentation.beamng.com/world_editor/tools/traffic_manager/))

<!-- beamgraph:sources:end -->

---

## Sites, Traffic Signals & Level Decals

<!-- beamgraph:status:start -->
> [!success] Checked: 13 statements, last on 2026-12-12
> 8 confirmed, 3 corrected after the check, 2 advice. 2 of them measured in a game install. Details in **the list at the end**.
<!-- beamgraph:status:end -->

See also: **Roads, AI Navgraph & Traffic Data** (traffic setup), **Level Folder Anatomy & info.json** (where gameplay files sit), **Bus Routes (buslines.json)**.

Besides terrain, roads and static meshes, a complete BeamNG level uses three JSON systems: sites for gameplay zones, signals for traffic light timing, and decals for projected grime and markings on surfaces.

## Sites (`*.sites.json`): gameplay locations and zones

You edit sites in World Editor > Gameplay > Sites Editor. A `*.sites.json` file holds gameplay coordinates that are not rendered. Missions, Career facilities, traffic parking and quick-travel garages read them.

- Standard file paths:
  - `levels/<map>/city.sites.json`: default map-wide zones, locations and parking spots.
  - `levels/<map>/facilities.sites.json` / `garages.sites.json`: Career facility and garage zones.
  - `gameplay/missions/<...>/bounds.sites.json`: mission boundary zones.
- Entities:
  - Locations are named points for POIs and mission markers.
  - Zones are polygons. When zones overlap, a numeric `priority` custom field decides, and the highest wins.
  - Parking spots have a position and orientation, tags such as `banned`, `forwards`/`backwards`, `perfect`, `street`, `nightTime`/`dayTime`, and a `probability` custom field.
  - There are also tags and custom metadata fields.
- Keep zone and parking-spot names stable once missions, Career or `*.facilities.json` reference them (facilities reference `zoneNames` and `parkingSpotNames`). The Sites docs page does not cover references from `*.buslines.json` or `*.vehGroup.json`.

## Traffic signals (`levels/<map>/signals.json`)

This file defines signal controllers, phase timing sequences and intersection controllers. It links road intersections (`DecalRoad` + **Navigation Map (map.json)**) to the physical traffic light props, so AI traffic stops and goes at the right time. After editing `map.json` or road segments, reload the navgraph (signals are finalized again when it reloads) and run Tools > Check Signal Errors. A signal too far from a valid road segment fails.

## Level decals (`managedDecalData.json` & `*.decals.json`)

Projected surface details (road markings, oil stains, cracks, skid marks, graffiti) are split across two JSON files:

| File | Role |
| :--- | :--- |
| `art/decals/managedDecalData.json` | Defines DecalData datablocks (material reference, atlas grid, `clippingAngle`, render priority, `fadeStartPixelSize` / `fadeEndPixelSize`). |
| `*.decals.json` (commonly `main.decals.json`) | Stores arrays of placed decal instances (position, normal, tangent, size, frame, UID), grouped by DecalData name. |

### Decal tips

- Combine decal variations into one texture atlas instead of many separate materials. The official decal data page lists this as a best practice, without giving a performance reason. Atlases are set up through `texRows`/`texCols`/`textureCoords`. Keep the atlas frame count `<= 16`.
- A decal is fully visible above `fadeStartPixelSize` and hidden below `fadeEndPixelSize`. Tune `clippingAngle` so decals do not stretch down steep curbs and walls, and use cooked `.dds` textures (**Texture Suffixes & DDS Cooking**).
- Old binary `.decals` files are deprecated. Resave the level to write `*.decals.json`, reload the level and check that `main.decals.json` holds your decals, and only then delete the old binary `.decals` file (the docs say to remove it after verifying the new output). Keep a backup.

<!-- beamgraph:sources:start -->

---

## Sources & verification status

Checked claim by claim on 2026-12-12: 3 partly right, 2 advice (a recommendation, not a checkable fact), 8 confirmed. Anything not listed here has not been checked yet. Full table: **Verification Ledger**.

**Partly right**

- Zones have priority for overlap; parking spots have street and nightTime flags ([official docs](https://documentation.beamng.com/modding/levels/level_formats/sites/) § Zones / parking tags). **Correction:** priority is a custom field, and street/nightTime are tags; list the other tags.
- Keep zone/parking names stable once missions, facilities, buslines or vehGroup files reference them ([official docs](https://documentation.beamng.com/modding/levels/level_formats/sites/) § Stable names)
- Legacy binary .decals deprecated; resave to *.decals.json and delete binary ([official docs](https://documentation.beamng.com/modding/levels/level_formats/decals/) § Legacy binary .decals). **Correction:** Resave, then reload the level and check that main.decals.json holds the decals before deleting the binary .decals file (the docs say to remove it after verifying the new output). Keep a backup.

**Advice (a recommendation, not a checkable fact)**

- Always reload/re-save signals in Traffic Signals tool after editing map.json or roads (game install: lua/ge/extensions/core/trafficSignals.lua (onNavgraphReloaded, map.findClosestRoad), editor/trafficSignalsEditor.lua (Check Signal Errors)). Measured: Signals reload on navgraph reload and bind to the closest road at runtime; re-saving is not required by code. Checking errors after edits is good practice.
- Combine decal variations into an atlas rather than separate materials ([official docs](https://documentation.beamng.com/modding/levels/level_formats/decals/)). **Correction:** Official best practice (decal data page): use atlases for decal variations instead of many separate materials; no performance reason stated.

**Confirmed**

- Sites edited via World Editor -> Gameplay -> Sites Editor ([official docs](https://documentation.beamng.com/modding/levels/level_formats/sites/) § Editor)
- Standard sites files: city.sites.json, facilities.sites.json, garages.sites.json, mission bounds.sites.json ([official docs](https://documentation.beamng.com/modding/levels/level_formats/sites/) § Standard paths)
- signals.json at levels/<map>/signals.json defines controllers, phase sequences and links to traffic light props ([official docs](https://documentation.beamng.com/modding/levels/level_formats/signals/) § Structure)
- DecalData datablocks in art/decals/managedDecalData.json with material, atlas grid, clippingAngle, renderPriority, fadeStartPixelSize/fadeEndPixelSize ([official docs](https://documentation.beamng.com/modding/levels/level_formats/decals/) § managedDecalData.json)
- *.decals.json (commonly main.decals.json) stores instances grouped by DecalData name with position, normal, tangent, size, frame, UID ([official docs](https://documentation.beamng.com/modding/levels/level_formats/decals/) § .decals.json)
- Atlas frame count <= 16 ([official docs](https://documentation.beamng.com/modding/levels/level_formats/decals/) § Atlases)
- Above fadeStartPixelSize fully visible, below fadeEndPixelSize hidden ([official docs](https://documentation.beamng.com/modding/levels/level_formats/decals/) § Fade)
- *.decals.json, managedDecalData.json, *.sites.json and signals.json structure (game install: level archives). Measured: 21 main.decals.json files and no binary .decals. DecalData keys: material, textureCoordCount, size, fadeStartPixelSize, fadeEndPixelSize, renderPriority, texRows, texCols, frame, randomize, clippingAngle. signals.json keys: controllers, instances, sequences. Sites files include city, facilities, garages and bounds.

<!-- beamgraph:sources:end -->

---

## Sky, Atmosphere & Lighting (`v0.39+`)

<!-- beamgraph:status:start -->
> [!success] Checked: 13 statements, last on 2026-12-12
> 10 confirmed, 3 corrected after the check. 1 of them measured in a game install. Details in **the list at the end**.
<!-- beamgraph:status:end -->

See also: **World Editor Basics, Scene Objects & Lighting** (TimeOfDay time values, LevelInfo, lights).

Outdoor level lighting has long used one `TimeOfDay` and one `ScatterSky` object (both Torque3D classes). Since BeamNG.drive v0.39 they drive a physically based sky and night sky, which the docs describe as calibrated against JSON sky profiles that `core_celestial` loads. Most levels can leave the profile unset and use the built-in Earth defaults; no official level in 0.40.6.0 sets its own profile (see below).

## What `TimeOfDay` and `ScatterSky` each do

- `TimeOfDay` holds the main controls: local clock time (`time`, `startTime`), `latitude`, `longitude`, the calendar date (`year`, `month`, `day`), `utcOffset`, `dstRule` and an optional `celestialProfile`. Official levels in 0.40.6.0 set `utcOffset` on 13 of 19 `TimeOfDay` objects and `day` on 4; none sets `year` or `month`.
- `ScatterSky` renders the atmosphere: physically based sky scattering, sky ambient lighting, celestial bodies, the night sky and debug overlays. Older pre-0.39 day-sky fields can still appear in saved levels, but new levels should use the current atmosphere and celestial fields.
- Install check (0.40.6.0): no official level writes any `atmo*` field on `ScatterSky`, and all 19 still carry older fields such as `mieScattering` and `ambientScale` (**What Official Content Uses (game 0.40.6.0)**). The legacy fields are normal in shipped levels, so they do not only show up in old saves.
- Only `azimuth` and `elevation` are networked fields on `ScatterSky`. To change any other field, apply it through the World Editor or reload the level object.

## Packaging custom sky profiles (`celestialProfile`)

> Checked against game 0.40.6.0: no official level sets `celestialProfile` on its `TimeOfDay` object or ships a `celestial.json`. The shared profiles `earth.json` and `mars.json` exist in `gameengine.zip` under `art/skies/profiles/`, and the Lua names `celestialProfile` and `core_celestial` exist. The game Lua (`lua/ge/extensions/core/celestial.lua`) does implement the lookup: it first takes `TimeOfDay.celestialProfile` (a bare name becomes `/art/skies/profiles/<name>.json`, a value with a `/` is used as a path, and the file must exist), then falls back to a `celestial.json` in the level folder next to the mission file. With neither, no profile is loaded. Official levels just do not use it.

Put atmosphere presets in a JSON sky profile instead of overriding raw values across dozens of level fields. There are three ways to select one:
1. Set `TimeOfDay.celestialProfile` to a bare name (e.g. `"earth"`, which resolves to `/art/skies/profiles/<name>.json`).
2. Set `TimeOfDay.celestialProfile` to a direct VFS JSON path.
3. Place a level-local `celestial.json` next to the level's mission file.

## Calibration checklist

These steps help avoid blown-out skies and broken night lighting.

- Use one primary `TimeOfDay` and one primary `ScatterSky` per outdoor level.
- Tune camera exposure first, before raising sky, moon, star or local light intensities. Use EV offsets sparingly, because they break the calibrated relation between the sky elements.
- Check cloud and fog layers at the Low, Normal and High cloud quality presets.
- Judge the softness of the sun shadow penumbra at Lighting Quality: Ultra.
- Turn the constellation debug overlays off before you pack a release.

<!-- beamgraph:sources:start -->

---

## Sources & verification status

Checked claim by claim on 2026-12-12: 3 partly right, 10 confirmed. Anything not listed here has not been checked yet. Full table: **Verification Ledger**.

**Partly right**

- Modern sky/lighting model (TimeOfDay + ScatterSky + celestial profiles) starts with v0.39 ([patch notes](https://beamng.com/game/news/patch/beamng-drive-v0-39) § Graphics / Sky). **Correction:** TimeOfDay and ScatterSky are long-standing Torque3D classes. What v0.39 added is the physically based sky and night sky they now drive, calibrated by celestial profiles.
- Tune exposure first; large EV offsets break calibrated balance with vehicle emissiveIntensityNits headlights ([official docs](https://documentation.beamng.com/modding/lighting/sky/) § Exposure). **Correction:** Drop the headlight emissiveIntensityNits link (unsourced).
- Legacy pre-0.39 day-sky fields may appear in old levels; author against modern fields ([official docs](https://documentation.beamng.com/modding/levels/level_classes/skyweather/) § Legacy fields). **Correction:** Older ScatterSky fields are not limited to old saves: in game 0.40.6.0 all 19 official ScatterSky objects carry mieScattering and ambientScale and none writes an atmo* field (install, What Official Content Uses (game 0.40.6.0)). Docs (https://documentation.beamng.com/modding/levels/level_classes/skyweather/) still name the atmo* fields as the current authoring controls.

**Confirmed**

- TimeOfDay holds time, latitude, longitude, date, UTC offset and optional celestialProfile ([official docs](https://documentation.beamng.com/modding/levels/level_classes/tod/) § Fields)
- ScatterSky renders scattering, sky ambient, celestial bodies, night sky, debug overlays ([official docs](https://documentation.beamng.com/modding/levels/level_classes/skyweather/) § ScatterSky)
- Only azimuth and elevation are networked ScatterSky fields ([official docs](https://documentation.beamng.com/modding/levels/level_classes/skyweather/) § Networked fields)
- celestialProfile bare name -> /art/skies/profiles/<name>.json; direct path; or level-local celestial.json beside mission file ([official docs](https://documentation.beamng.com/modding/lighting/sky/) § Profile resolution)
- Use one primary TimeOfDay and one primary ScatterSky per outdoor level ([official docs](https://documentation.beamng.com/modding/levels/level_classes/skyweather/) § Recommended setup)
- Validate clouds/fog at Low, Normal, High cloud quality ([official docs](https://documentation.beamng.com/modding/levels/level_classes/skyweather/) § Cloud quality)
- Judge sun shadow penumbra at Lighting Quality Ultra ([official docs](https://documentation.beamng.com/modding/levels/level_classes/skyweather/) § Lighting quality)
- Keep constellation debug overlays off before release ([official docs](https://documentation.beamng.com/modding/lighting/sky/) § Overlays)
- Sky profiles loaded by core_celestial ([official docs](https://documentation.beamng.com/modding/levels/level_classes/tod/) § Relationship to ScatterSky)
- TimeOfDay.celestialProfile or a level-local celestial.json selects the sky profile (game install: lua/ge/extensions/core/celestial.lua resolveProfilePath; gameengine.zip art/skies/profiles). Measured: celestial.lua uses TimeOfDay.celestialProfile first (bare name maps to /art/skies/profiles/<name>.json, or a path), then celestial.json in the level folder. No official level uses either.

<!-- beamgraph:sources:end -->

---

## Sound Datablocks (`SFXTrack`, `SFXDescription`, `SFXAmbience`)

<!-- beamgraph:status:start -->
> [!success] Checked: 17 statements, last on 2026-12-19
> 16 confirmed, 1 corrected after the check. 2 of them measured in a game install. Details in **the list at the end**.
<!-- beamgraph:status:end -->

Level sound objects (**Level Audio (SFX & Audio Ribbons)**) do not hold audio settings themselves. They name sound datablocks, which sit in the same `*.datablocks.json` files as other datablocks (**Datablocks, Particles & Precipitation**). Four classes matter:

| Class | Role | Referenced by |
| :--- | :--- | :--- |
| `SFXTrack` | One sound: a file or FMOD event plus a playback description. | `SFXEmitter`, `SFXAmbience`, `PrecipitationData`, materials, Lua audio calls |
| `SFXDescription` | Playback settings: volume, looping, 3D distances, streaming. | `SFXTrack.description` |
| `SFXAmbience` | The ambient loop and reverb of a zone or the whole level. | `LevelInfo`, `SFXSpace` |
| `SFXEnvironment` | A reverb preset. | `SFXAmbience.environment` |

## `SFXTrack` (formerly `SFXProfile`)

`SFXProfile` is a deprecated alias. The engine maps `"class": "SFXProfile"` to `SFXTrack`, and the docs ask new files to use `"class": "SFXTrack"`.

| Field | Default | Notes |
| :--- | :--- | :--- |
| `description` | `"AudioEffects"` | Name of an `SFXDescription`. |
| `filename` | `""` | A sound file path or an FMOD event path such as `event:>Ambient>2D>...`. |
| `preload` | false | Loads the data on add to avoid a hitch on first play. Ignored for streaming tracks. |

Field names match case-insensitively, so older files that write `fileName` still work.

> Checked against game 0.41.0.0: every sound datablock in the core files still uses `"class": "SFXProfile"` (41 entries: 31 in `art/datablocks/audioProfiles.datablocks.json`, 7 in `managedDatablocks.datablocks.json`, 3 in `sounds` and `soundsGUI`). No core JSON file uses `SFXTrack`, and none defines an `SFXDescription` or `SFXEnvironment`.

## `SFXDescription`

The engine creates `AudioEffects`, `AudioDefault3D`, `AudioDefaultLoop3D` and `AudioLoop2D` itself. Write your own description only for playback those four do not cover.

| Group | Fields (default) |
| :--- | :--- |
| Playback | `volume` (1, range 0 to 1), `pitch` (1, must be above 0), `isLooping` (false), `loopStopsAfterNIterations` (false) with `maxLoopIterations` (0), `priority` (1), `useSimTime` (true), `sourceGroup` (`""`) |
| Fading | `fadeInTime` / `fadeOutTime` in seconds (0), `fadeInEase` / `fadeOutEase` (linear), `fadeLoops` (false) |
| 3D | `is3D` (false), `referenceDistance` (1 m), `maxDistance` (100 m, must be larger than `referenceDistance`), `scatterDistance` (`[0, 0, 0]`), `coneInsideAngle` / `coneOutsideAngle` (360), `coneOutsideVolume` (1), `rolloffFactor` (-1 uses the global setting) |
| Streaming | `isStreaming` (false), `streamPacketSize` (8 seconds per packet), `streamReadAhead` (3 packets) |
| Reverb | `useCustomReverb` (false). It is forced off when `is3D` is false, so per-sound reverb only works on 3D sounds. |

## `SFXAmbience`

Assign it to `LevelInfo` for the whole level, or to `SFXSpace` volumes for tunnels, forests or interiors. Several `SFXSpace` objects that share one ambience count as a single audio space.

| Field | Default | Notes |
| :--- | :--- | :--- |
| `soundTrack` | `""` | A 2D sound datablock or FMOD event path, played while the listener is inside. 3D tracks are rejected. |
| `environment` | `""` | Name of an `SFXEnvironment`. |
| `rolloffFactor` | 1 | Scales distance attenuation inside the space. |
| `dopplerFactor` | 0.5 | Scales the Doppler effect inside the space. |
| `vizColor` | orange, low alpha | RGBA color of the referencing `SFXSpace` zones in the World Editor. |

> Checked against game 0.41.0.0: `art/datablocks/managedDatablocks.datablocks.json` holds 78 `SFXAmbience` entries.

## `SFXEnvironment`

An EAX/I3DL2-style reverb preset. The docs list about 25 fields. The ones you will change most:

| Field | Default | Unit and range |
| :--- | :--- | :--- |
| `envSize` | 7.5 | m, 1 to 100 |
| `room` | -1000 | mB, -10000 to 0 |
| `roomHF` | -100 | mB, relative |
| `decayTime` | 1.49 | s, 0.1 to 20 |
| `decayHFRatio` | 0.83 | 0.1 to 2 |
| `reflections` | -2602 | mB, relative to `room` |
| `reflectionsDelay` | 0.007 | s |
| `reverb` | 200 | mB, relative to `room` |
| `reverbDelay` | 0.011 | s |
| `airAbsorptionHF` | -5 | mB per m |

The docs example is named `exampleTunnelReverb` and uses a long decay and a large `envSize` for an enclosed space.

## Example

A custom tunnel zone. Names and values are illustrative. Put the blocks in your level's datablock file and set `soundAmbience` on the `SFXSpace` to `myLevel_tunnelAmbience`.

```json
{
  "myLevel_tunnelLoop": {
    "name": "myLevel_tunnelLoop",
    "class": "SFXTrack",
    "description": "AudioLoop2D",
    "filename": "levels/my_level/art/sound/tunnel_hum.ogg"
  },
  "myLevel_tunnelReverb": {
    "name": "myLevel_tunnelReverb",
    "class": "SFXEnvironment",
    "envSize": 15,
    "decayTime": 2.8,
    "room": -700,
    "reverb": 350
  },
  "myLevel_tunnelAmbience": {
    "name": "myLevel_tunnelAmbience",
    "class": "SFXAmbience",
    "soundTrack": "myLevel_tunnelLoop",
    "environment": "myLevel_tunnelReverb"
  }
}
```

The loop uses `AudioLoop2D` because an ambience rejects 3D tracks. Vehicle engine sounds are set up elsewhere, in **Engine & Exhaust Audio (soundConfig)**.

<!-- beamgraph:sources:start -->

---

## Sources & verification status

Checked claim by claim on 2026-12-19: 1 partly right, 16 confirmed. Anything not listed here has not been checked yet. Full table: **Verification Ledger**.

**Partly right**

- The docs example is named exampleTunnelReverb with long decay and large envSize. ([official docs](https://documentation.beamng.com/modding/levels/level_formats/datablocks/sfxenvironment/) § JSON example). **Correction:** Report said the example is a tunnel; the page only names it exampleTunnelReverb and does not describe it.

**Confirmed**

- SFXTrack pairs a sound file or FMOD event with an SFXDescription; referenced by SFXEmitter, SFXAmbience, PrecipitationData, materials and Lua audio calls. ([official docs](https://documentation.beamng.com/modding/levels/level_formats/datablocks/sfxtrack/) § SFXTrack)
- SFXProfile is a deprecated alias mapped to SFXTrack; new files should use class SFXTrack. ([official docs](https://documentation.beamng.com/modding/levels/level_formats/datablocks/sfxtrack/) § SFXTrack)
- SFXTrack fields: description (default AudioEffects), filename (file or event:> path), preload false, ignored for streaming. ([official docs](https://documentation.beamng.com/modding/levels/level_formats/datablocks/sfxtrack/) § Properties)
- Field names match case-insensitively; older files use fileName. ([official docs](https://documentation.beamng.com/modding/levels/level_formats/datablocks/sfxtrack/) § Properties)
- Core sound datablocks all use class SFXProfile (41: 31 audioProfiles, 7 managedDatablocks, 3 sounds/soundsGUI); none use SFXTrack, none define SFXDescription or SFXEnvironment. (game install: gameengine.zip!art/datablocks/*.datablocks.json). Measured: Game 0.41.0.0: counted class values in core datablock JSON files.
- The engine auto-creates AudioEffects, AudioDefault3D, AudioDefaultLoop3D and AudioLoop2D. ([official docs](https://documentation.beamng.com/modding/levels/level_formats/datablocks/sfxdescription/) § SFXDescription)
- SFXDescription playback fields and defaults (volume 1, pitch 1 > 0, isLooping, loopStopsAfterNIterations, maxLoopIterations, priority 1, useSimTime true, sourceGroup). ([official docs](https://documentation.beamng.com/modding/levels/level_formats/datablocks/sfxdescription/) § Playback)
- Fading fields fadeInTime/fadeOutTime, fadeInEase/fadeOutEase linear, fadeLoops. ([official docs](https://documentation.beamng.com/modding/levels/level_formats/datablocks/sfxdescription/) § Fading)
- 3D fields: is3D false, referenceDistance 1, maxDistance 100 (> referenceDistance), scatterDistance, cone angles 360, coneOutsideVolume 1, rolloffFactor -1 = global. ([official docs](https://documentation.beamng.com/modding/levels/level_formats/datablocks/sfxdescription/) § 3D spatialization)
- Streaming: isStreaming, streamPacketSize 8 s, streamReadAhead 3. ([official docs](https://documentation.beamng.com/modding/levels/level_formats/datablocks/sfxdescription/) § Streaming)
- useCustomReverb is forced off when is3D is false. ([official docs](https://documentation.beamng.com/modding/levels/level_formats/datablocks/sfxdescription/) § Per-sound reverb)
- SFXAmbience is assigned to LevelInfo or SFXSpace; SFXSpaces sharing one ambience count as one space. ([official docs](https://documentation.beamng.com/modding/levels/level_formats/datablocks/sfxambience/) § SFXAmbience)
- SFXAmbience fields: soundTrack (2D only, 3D rejected), environment, rolloffFactor 1, dopplerFactor 0.5, vizColor. ([official docs](https://documentation.beamng.com/modding/levels/level_formats/datablocks/sfxambience/) § Properties)
- managedDatablocks.datablocks.json holds 78 SFXAmbience entries. (game install: gameengine.zip!art/datablocks/managedDatablocks.datablocks.json). Measured: Game 0.41.0.0: counted class SFXAmbience.
- SFXEnvironment is an EAX/I3DL2-style reverb preset; defaults envSize 7.5, room -1000, roomHF -100, decayTime 1.49, decayHFRatio 0.83, reflections -2602, reflectionsDelay 0.007, reverb 200, reverbDelay 0.011, airAbsorptionHF -5. ([official docs](https://documentation.beamng.com/modding/levels/level_formats/datablocks/sfxenvironment/) § Properties)
- SFXEnvironment is referenced by SFXAmbience.environment. ([official docs](https://documentation.beamng.com/modding/levels/level_formats/datablocks/sfxambience/) § Properties)

<!-- beamgraph:sources:end -->

---

## `TSStatic` & Forest System

<!-- beamgraph:status:start -->
> [!success] Checked: 13 statements, last on 2026-12-12
> 6 confirmed, 7 corrected after the check. 2 of them measured in a game install. Details in **the list at the end**.
<!-- beamgraph:status:end -->

See also: **World Editor Basics, Scene Objects & Lighting** (Forest Editor tools, brushes, prefabs, TSStatic fields).

Static 3D level assets are either `TSStatic` objects (individual scene objects) or `Forest` items (instanced scatter, stored in spatial buckets).

## Choosing between `TSStatic` and `Forest`

| System | Best for | Data storage |
| :--- | :--- | :--- |
| `TSStatic` | Buildings, bridges, unique landmarks, animated props (`playAmbient`), objects that need per-instance settings. | Individual lines in `main/**/items.level.json` (**Level Structure & items.level.json**). |
| `Forest` | Trees, bushes, rocks, grass clumps, logs, guardrails: anything repeated hundreds or thousands of times. | Type definitions in `art/forest/managedItemData.json` and instances in `forest/*.forest4.json`. |

## `TSStatic` fields

- `shapeName` is the full VFS path to the model, usually the `.dae` exported with **blender5-collada Workflow** (`.cdae` and `.dts` are also accepted).
- `collisionType`: the docs list `"Collision Mesh"` as the recommended setting (a low-poly `Colmesh-1` inside the `.dae`). Official levels (0.40.6.0) set this field on only about 4% of `TSStatic` objects, and the only values written are `"Visible Mesh Final"` and `"None"`. `"Collision Mesh"` never appears in a level file, presumably because it is the default, so leaving the field out or writing it should give the same result. `"Visible Mesh"` on high-poly props costs a lot of frame time (**Performance & Optimization Checklist**).
- `playAmbient: true` plays a looping Collada `ambient` animation track. Animated `TSStatic` objects become process-enabled and leave the static shape manager's batched path.

## How the forest system is organised

A level normally has one `Forest` object (`"name": "theForest"`) in `items.level.json`. Its own transform does not move the forest items. It links two files:

1. The item catalog, `levels/<map>/art/forest/managedItemData.json`:
```json
{
  "pine_large": {
    "class": "ForestItemData",
    "internalName": "pine_large",
    "shapeFile": "/levels/my_map/art/shapes/trees/pine_large.dae",
    "mass": 120,
    "rigidity": 12,
    "windScale": 1.0,
    "trunkBendScale": 0.4,
    "branchAmp": 1.0,
    "detailAmp": 0.25,
    "detailFreq": 1.0
  }
}
```
   - The documented fields also include `tightnessCoefficient` and `dampingCoefficient`.
2. The placed instances, `levels/<map>/forest/<internalName>.forest4.json`:
   - These are line-delimited JSON (one object per line, never `[...]`). On save, the Forest Editor writes one `.forest4.json` file per `ForestItemData` `internalName`, but the loader accepts any file name or grouping under `forest/`:
```json
{"type":"pine_large","pos":[10.5,24.0,101.2],"rotationMatrix":[1,0,0,0,1,0,0,0,1],"scale":1.05}
{"type":"pine_large","pos":[18.2,31.4,102.0],"rotationMatrix":[0,-1,0,1,0,0,0,0,1],"scale":0.92}
```
- The deprecated formats `*.forest` and `*.forest.json` log deprecation warnings. Resave in the Forest Editor and delete the old files.
- The biome tools scatter Forest brushes automatically by terrain material (Layer Material), custom mask images (Layer Mask), Slope Influence/Range, and border brushes.

<!-- beamgraph:sources:start -->

---

## Sources & verification status

Checked claim by claim on 2026-12-12: 7 partly right, 6 confirmed. Anything not listed here has not been checked yet. Full table: **Verification Ledger**.

**Partly right**

- Forest Editor saves one .forest4.json per ForestItemData internalName ([official docs](https://documentation.beamng.com/modding/levels/level_classes/forest/) § Saving). **Correction:** Editor writes one file per item type on save; the loader accepts any file name/grouping under forest/.
- ForestItemData example includes field "radius": 2.5 alongside mass, rigidity, windScale, trunkBendScale, branchAmp, detailAmp, detailFreq ([official docs](https://documentation.beamng.com/modding/levels/level_formats/forest/) § managedItemData fields table). **Correction:** The forest format page does not list 'radius' for ForestItemData, but the Forest Editor page (https://documentation.beamng.com/world_editor/tools/forest_editor/, Meshes section) lists it as 'Radius used during placement to ensure items are not crowded'. Keep it as an editor placement field; add tightnessCoefficient/dampingCoefficient.
- TSStatic collisionType should be "Collision Mesh"; "Visible Mesh" on high-poly props is expensive ([official docs](https://documentation.beamng.com/modding/levels/level_classes/tsstatic/) § collisionType). **Correction:** Docs: Collision Mesh is the recommended setting, Visible Mesh is expensive, None suits decorative props. Official levels omit the field (presumably because Collision Mesh is the default, so the effect is the same).
- shapeName is full VFS path to the .dae ([official docs](https://documentation.beamng.com/modding/levels/level_classes/tsstatic/) § shapeName). **Correction:** Mention .cdae/.dts are also accepted.
- playAmbient: true plays a Collada 'ambient' animation; animated TSStatics cannot be merged into static batches ([official docs](https://documentation.beamng.com/modding/levels/level_classes/tsstatic/) § playAmbient / static rendering). **Correction:** Say: animated statics leave the batched static shape manager path (not 'merged').
- Biome tools scatter by terrain material, slope, elevation and grayscale density masks ([official docs](https://documentation.beamng.com/world_editor/tools/biome_tool/) § Parameters). **Correction:** Remove 'elevation' and 'grayscale'; list Layer Material, Layer Mask, Slope Influence/Range, border brushes.
- TSStatic should set collisionType "Collision Mesh" (game install: TSStatic objects in items.level.json and *.prefab.json). Measured: 81,964 TSStatic objects; collisionType is written on about 4% of them and the only values are "Visible Mesh Final" (2,076) and "None" (1,895). The string "Collision Mesh" appears in no level file.. **Correction:** Docs recommend Collision Mesh; official levels omit the field, which presumably gives the same default. Either works; omit it to match official files.

**Confirmed**

- *.forest4.json instance lines use keys type, pos, rotationMatrix (9), scale (single uniform number) ([official docs](https://documentation.beamng.com/modding/levels/level_formats/forest/) § .forest4.json fields)
- managedItemData.json lives at levels/<map>/art/forest/managedItemData.json, keyed by item name, class ForestItemData ([official docs](https://documentation.beamng.com/modding/levels/level_formats/forest/) § managedItemData.json)
- Deprecated *.forest and *.forest.json formats log deprecation warnings; resave and delete ([official docs](https://documentation.beamng.com/modding/levels/level_classes/forest/) § Deprecated formats)
- Usually one Forest object named theForest; its transform does not move forest items ([official docs](https://documentation.beamng.com/modding/levels/level_classes/forest/) § Forest object)
- Collision mesh inside the .dae must be named Colmesh-1 ([official docs](https://documentation.beamng.com/modding/levels/export_dae/) § Collision mesh)
- *.forest4.json lines use type, pos, rotationMatrix (9) and a single scale number (game install: 1,081 *.forest4.json files (first 200 lines each)). Measured: Every sampled line has pos (3 values), rotationMatrix (9), type and scale (number); nearly all also have ctxid. 3 legacy *.forest.json files remain. ForestItemData fields in managedItemData.json include windScale, branchAmp, detailAmp, detailFreq, trunkBendScale, tightnessCoefficient and rigidity.

<!-- beamgraph:sources:end -->

---

## Terrain & Heightmap Import

<!-- beamgraph:status:start -->
> [!success] Checked: 22 statements, last on 2026-12-14
> 19 confirmed, 3 corrected after the check. Details in **the list at the end**.
<!-- beamgraph:status:end -->

> Researched 2026-12-14 · Game version in sources: terrain file version 9; docs last modified Jun 2026 (site shows 0.40.2.0). Inline markers like [S1] point to the Sources list at the end of this note.


The ground of a BeamNG map is one `TerrainBlock` built from a 16-bit grayscale heightmap, painted with terrain materials that each map to a ground model (surface physics). Use this note when importing a heightmap (including real-world elevation data), choosing size and height values, setting up terrain materials, or reading/writing `.ter` files from a tool. Level layout is in **Level Folder Anatomy & info.json**.

## Heightmap import

- Use a 16-bit grayscale PNG; 8-bit sources cause banding and resampling causes artifacts [S1][S2].
- Import happens in the World Editor's Terrain tools via the "Import terrain" icon. Fields: terrain name (keep `theTerrain`), Meters per Pixel, Max Height (meters), the heightmap image, optional hole map and texture maps, then an XY position, then Import [S1].
- The binary format page says imported terrain dimensions must be a power of two between 128 and 8192 [S3]. Section 2 only says to pick a resolution that suits the world size [S1].
- World units are meters, Z up [S1][S2].

## Main TerrainBlock fields

- `squareSize`: meters per height sample (the import's "Meters per Pixel") [S1][S4].
- `maxHeight`: total height range in meters [S1][S4].
- `position`: the block's lower-left corner [S1].
- `terrainFile` (the `.ter`), `minimapImage`, `materialTextureSet`, `castShadows` [S4].
- `baseTexSize`, `lightMapSize`, `screenError` are legacy; `lightMapSize` does nothing with deferred lighting [S1][S4].
- Do not add a `scale` field; size comes from `squareSize`, `maxHeight` and the heightmap [S4].
- Changing `position`, `squareSize` or `maxHeight` after building the map misaligns roads, forests, waypoints and spawns [S4].
- In official levels (game 0.40.6.0), `terrainFile` is on all 16 TerrainBlocks and `maxHeight`/`materialTextureSet` on 15, but `squareSize` is written on only 4. A parser must handle a missing `squareSize` (the default then applies). Counts: **What Official Content Uses (game 0.40.6.0)**.

World size math (follows from the definitions above): width in meters = heightmap pixels x `squareSize`. A 2048 px map at 1 m/px is about 2 km across.

## Files on disk

- `theTerrain.ter`, `theTerrain.terrain.json`, and `theTerrain.terrainheightmap.png` (written on save) in the level folder; terrain materials and textures in `art/terrains` [S1].
- Hole map `theTerrain_holemap.png`; per-layer exports `theTerrain_layerMap_*.png` [S1].

## .ter binary format (version 9)

Little-endian, read in order [S3]:
1. `version` u8
2. `size` u32 (square grid width)
3. heightmap: `size*size` u16 values
4. layer map: `size*size` u8 material indices; 255 = hole (no render, no collision)
5. `materialCount` u32
6. material names (strings), resolved via `TerrainMaterial::findOrCreate`

- Meters = stored value x (`maxHeight` / 65536) [S3].
- Files with a higher version than the engine supports fail to load; v7+ use the modern loader [S3].
- Up to 254 materials [S3].
- `.terrain.json` is companion metadata (`version`, `datafile`, `heightmapImage`, `size`, `materials`, ...). The engine reads the `.ter`; its `binaryFormat` string is descriptive only and may mention legacy fields [S3].

## Terrain materials and layers

- Terrain materials are separate from object materials (see **main.materials.json (PBR 1.5)**) [S1].
- Each terrain material combines Base (whole-map, satellite-like; 0.5k-4k), Macro (mid/far variation) and Detail (close range) textures; PNG source; usual path `YourMap/art/terrains` [S1].
- Texture pixel sizes come from the `TerrainMaterialTextureSet`; all textures in one slot must match that size, which need not match the heightmap [S1].
- Typical values from the guide: macro mapping scale 60 to 80 m, detail 2 to 8 m, detail near strength 0.2 to 0.3 with far 0 [S1].
- Upgrading an old terrain to v1.5 materials is one-way; classic assignments are lost and must be re-authored [S1].
- Painting: Terrain Painter window lists the level's materials; double-click opens the Terrain Material Editor [S5]. Keep the number of layers manageable [S1].
- Holes (caves, tunnels): paint with the hole brush / "Clear Terrain" sculpt mode or import a hole map [S1][S5].
- Sculpt modes include Raise, Lower, Smooth, Smooth Slope, Noise, Flatten, Set Height, plus Align with Mesh and Subtract Mesh [S5].

## Surface physics (ground models)

- Driving behaviour comes from each terrain material's `groundmodelName`, not from the height textures [S1][S6].
- Ground models are defined in `/art/groundmodels.json` and can be added/overridden per level in `levels/<levelName>/groundModels/*.json`; names are uppercased on load [S6].
- The Terrain Editor page instead says the material *name* must match a ground model name or alias, and warns not to edit the game's `groundmodels.json` [S5]. The install settles this for current content: all 191 official `TerrainMaterial` entries in game 0.40.6.0 set `groundmodelName`, while only 99 have a `name` key (**What Official Content Uses (game 0.40.6.0)**). Set `groundmodelName`. The name-matching rule on the editor page is probably older behaviour.

## Real-world elevation data

- Official: the Terrain And Road Importer (documented in the BeamNG.tech section) imports a 16-bit uncompressed grayscale PNG (1 px = 1 m, values 0 to 65535 scaled to a chosen prominence) plus a JSON road list, terraforms the terrain under the roads and creates Decal Roads. It recommends the 2048x2048 Tech Ground map. The page suggests sourcing roads from OpenStreetMap yourself [S7].
- Road Architect can terraform terrain to roads and, on BeamNG.tech only, import OpenDRIVE (.xodr) [S8][S9]. Its own terrain session PNGs must be 1-channel, 16-bit, uncompressed [S9].
- Community (forum, 2022 to 2023): one workflow uses Blender's BlenderGIS add-on with SRTM 30 m data, renders a top-down mist pass, inverts and converts it to a heightmap and imports it; the author reported scale and height were not 1:1. Replies say 8192x8192 imports, recommend uncompressed 16-bit export to avoid spikes, and a light blur against stair-stepping [S10].

## Common mistakes

- 8-bit or resampled heightmaps cause banding [S1][S2][S11].
- Terrain materials look wrong after import: check layer maps and the texture set [S11].
- Road Architect terraforming on banked bends can make roads bumpy, possibly due to ~1 m/px resolution [S12].

## For AI agents

- Before writing a heightmap: 16-bit single-channel PNG, square, no compression. Prefer a power of two from 128 to 8192: the binary format page asks for it, but it is unconfirmed whether the 0.40 importer enforces it.
- Report the implied world size (`pixels * squareSize`) and vertical resolution (`maxHeight/65536` m per step) to the user.
- When parsing `.ter`: follow the documented v9 layout, not the `binaryFormat` text in `.terrain.json`.
- Check each terrain material's `groundmodelName` exists in `/art/groundmodels.json` or the level's `groundModels/` folder.
- Never edit the game's own `groundmodels.json`; add level files instead.

## Unconfirmed

- Whether the in-editor importer in 0.40 still enforces power-of-two sizes: only the format page states it [S3].
- Whether Terrain And Road Importer is available in BeamNG.drive or only BeamNG.tech: page sits in the tech docs but does not say [S7].

## Sources
- [S1] Terrain, heightmaps, materials, and water (§2): https://documentation.beamng.com/modding/levels/level_creation/section2/ (official)
- [S2] Overview and requirements (§1): https://documentation.beamng.com/modding/levels/level_creation/section1/ (official)
- [S3] Terrain Files (.ter and .terrain.json): https://documentation.beamng.com/modding/levels/level_formats/terrain/ (official)
- [S4] TerrainBlock: https://documentation.beamng.com/modding/levels/level_classes/terrainblock/ (official)
- [S5] Terrain Editor: https://documentation.beamng.com/world_editor/tools/terrain_editor/ (official)
- [S6] Ground Models (groundmodels.json): https://documentation.beamng.com/modding/levels/level_formats/groundmodels/ (official)
- [S7] Terrain And Road Importer: https://documentation.beamng.com/beamng_tech/tools/terrainandroadimporter/ (official)
- [S8] Road Architect: Introduction: https://documentation.beamng.com/world_editor/tools/road_architect/introduction/ (official)
- [S9] Road Architect: Disk Options: https://documentation.beamng.com/world_editor/tools/road_architect/disk_options/ (official)
- [S10] Map making help: BlenderGIS to heightmap (forum thread): https://beamng.com/goto/post?id=1436880 (community)
- [S11] Troubleshooting FAQ (§12): https://documentation.beamng.com/modding/levels/level_creation/section12/ (official)
- [S12] Road Architect: Terraforming: https://documentation.beamng.com/world_editor/tools/road_architect/terraforming/ (official)

<!-- beamgraph:sources:start -->

---

## Sources & verification status

Checked claim by claim on 2026-12-14: 3 partly right, 19 confirmed. Anything not listed here has not been checked yet. Full table: **Verification Ledger**.

**Partly right**

- Imported terrain sizes must be a power of two between 128 and 8192. ([official docs](https://documentation.beamng.com/modding/levels/level_formats/terrain/))
- Terrain Editor page says material name must match a ground model name or alias. ([official docs](https://documentation.beamng.com/world_editor/tools/terrain_editor/))
- Community reports 8192x8192 heightmaps import and uncompressed 16-bit avoids spikes. ([community](https://beamng.com/goto/post?id=1436880))

**Confirmed**

- Heightmaps must be 16-bit grayscale PNG; 8-bit causes banding. ([official docs](https://documentation.beamng.com/modding/levels/level_creation/section2/))
- The heightmap import dialog asks for terrain name, Meters per Pixel, Max Height, image and position. ([official docs](https://documentation.beamng.com/modding/levels/level_creation/section2/))
- squareSize is meters per height sample and maxHeight the height range in meters. ([official docs](https://documentation.beamng.com/modding/levels/level_classes/terrainblock/))
- TerrainBlock position is the lower-left corner of the block. ([official docs](https://documentation.beamng.com/modding/levels/level_creation/section2/))
- TerrainBlock must not get a scale field; changing squareSize/maxHeight/position later misaligns content. ([official docs](https://documentation.beamng.com/modding/levels/level_classes/terrainblock/))
- lightMapSize has no effect under deferred lighting. ([official docs](https://documentation.beamng.com/modding/levels/level_creation/section2/))
- The current .ter version is 9 with layout version u8, size u32, u16 heights, u8 layer map, material count and names. ([official docs](https://documentation.beamng.com/modding/levels/level_formats/terrain/))
- Height in meters = stored value * maxHeight / 65536. ([official docs](https://documentation.beamng.com/modding/levels/level_formats/terrain/))
- Layer map value 255 marks a hole without render or collision; up to 254 materials. ([official docs](https://documentation.beamng.com/modding/levels/level_formats/terrain/))
- The engine reads .ter; .terrain.json is companion metadata and its binaryFormat string is descriptive only. ([official docs](https://documentation.beamng.com/modding/levels/level_formats/terrain/))
- Terrain files are theTerrain.ter, theTerrain.terrain.json and theTerrain.terrainheightmap.png; materials in art/terrains. ([official docs](https://documentation.beamng.com/modding/levels/level_creation/section2/))
- Terrain materials use Base, Macro and Detail textures sized by TerrainMaterialTextureSet. ([official docs](https://documentation.beamng.com/modding/levels/level_creation/section2/))
- Upgrading terrain to v1.5 materials is one-way and loses classic assignments. ([official docs](https://documentation.beamng.com/modding/levels/level_creation/section2/))
- Terrain material groundmodelName sets driving physics. ([official docs](https://documentation.beamng.com/modding/levels/level_formats/groundmodels/))
- Ground model names are uppercased on load. ([official docs](https://documentation.beamng.com/modding/levels/level_formats/groundmodels/))
- Terrain And Road Importer takes a 16-bit uncompressed PNG (1 px = 1 m) and a JSON road list and creates Decal Roads. ([official docs](https://documentation.beamng.com/beamng_tech/tools/terrainandroadimporter/))
- Road Architect OpenDRIVE import/export is BeamNG.tech only. ([official docs](https://documentation.beamng.com/world_editor/tools/road_architect/disk_options/))
- Community workflow: BlenderGIS SRTM data rendered to a heightmap; scale was not 1:1. ([community](https://beamng.com/goto/post?id=1436880))
- Road Architect terraforming can make banked roads bumpy, possibly due to ~1 m/px terrain. ([official docs](https://documentation.beamng.com/world_editor/tools/road_architect/terraforming/))

<!-- beamgraph:sources:end -->

---

## Terrain Materials & Groundmodels

<!-- beamgraph:status:start -->
> [!success] Checked: 14 statements, last on 2026-12-12
> 10 confirmed, 4 corrected after the check. 4 of them measured in a game install. Details in **the list at the end**.
<!-- beamgraph:status:end -->

See also: **Terrain & Heightmap Import** (heightmap import, `.ter` layout, TerrainBlock fields).

A BeamNG terrain links a `TerrainBlock` heightmap (`.ter` + `.terrain.json`) to PBR 1.5 `TerrainMaterial` definitions, and each material binds a painted layer to a physical groundmodel.

## From painted layer to surface physics

```text
items.level.json (TerrainBlock -> my_map.ter)
  └─ Painted Layer Index ─► art/terrains/main.materials.json (class: "TerrainMaterial")
                               ├─ 5 Texture Groups × 3 Scales -> **Texture Suffixes & DDS Cooking**
                               └─ "groundmodelName" ──────────► /art/groundmodels.json + levels/<map>/groundModels/*.json
```

## PBR 1.5 `TerrainMaterial` (5 groups × 3 scales)

Current terrain materials sample 5 texture groups (`baseColor`, `normal`, `roughness`, `ao`, `height`) at 3 scales:
- `Base` (`*BaseTex`): world size (often the full terrain width, e.g. `2048` m), for large-scale color variation.
- `Macro` (`*MacroTex`): mid-range tiling (`~30–120` m, typically `60–80` m) that breaks up repetition on hillsides.
- `Detail` (`*DetailTex`): close-range detail right around the tires (`~2–8` m as a starting point).

> The exact JSON key names below are not listed on any official docs page, but all of them occur in the `TerrainMaterial` entries of official levels in game 0.40.6.0 (**What Official Content Uses (game 0.40.6.0)**).

```json
{
  "my_map_gravel": {
    "class": "TerrainMaterial",
    "internalName": "my_map_gravel",
    "groundmodelName": "GRAVEL",
    "baseColorBaseTex": "/levels/my_map/art/terrains/t_terrain_base_b.color.png",
    "baseColorBaseTexSize": 2048,
    "baseColorMacroTex": "/levels/my_map/art/terrains/t_gravel_m_b.color.png",
    "baseColorMacroTexSize": 60,
    "baseColorDetailTex": "/levels/my_map/art/terrains/t_gravel_d_b.color.png",
    "baseColorDetailTexSize": 2,
    "normalDetailTex": "/levels/my_map/art/terrains/t_gravel_d_nm.normal.png",
    "roughnessDetailTex": "/levels/my_map/art/terrains/t_gravel_d_r.data.png"
  }
}
```

## Groundmodels (`groundmodels.json` and level overrides)

- Link by `groundmodelName`. The Terrain Editor docs page says to link by naming the material after the ground model, but the format page uses `groundmodelName`, and all 191 official terrain materials in 0.40.6.0 set it. Use `groundmodelName`.
- The common groundmodels live in `BeamNG.drive/gameengine.zip/art/groundmodels.json` (e.g. `ASPHALT_WET`, `GRASS`). The docs do not publish the full list, so check names such as `ASPHALT`, `GRAVEL`, `DIRT`, `MUD`, `SAND`, `ICE`, `SNOW`, `ROCK` in the vanilla file. Never edit `gameengine.zip`.
- For level-specific overrides, put your own JSON files in `levels/<levelname>/groundModels/*.json`. This is the clean way to mod surfaces. BeamNG merges them into the global set at level load: matching names override vanilla surfaces, and all keys and aliases are uppercased internally.
- For soft, deformable surfaces such as mud, sand and snow, use `defaultDepth` (e.g. `0.15` m) together with the fluid parameters. In most cases keep `staticFrictionCoefficient` higher than `slidingFrictionCoefficient`. This is a guideline, not a hard rule; the defaults are `1` and `0.7`.
- Replace the old misspelled keys: `hydrodnamicFriction` becomes `hydrodynamicFriction`, and `flowBehaviourIndex` becomes `flowBehaviorIndex`.
- You can inspect live surface contact in World Editor > Window > Debug > GroundModel Debug (the official docs do not describe this menu path; game 0.40.6.0 registers it there in `lua/ge/extensions/editor/groundModelDebugHelper.lua`) (**Hotkeys & Debug Overlays**).


> Checked against game 0.40.6.0: no official level ships a `groundModels/` folder, so the override location rests on the documentation. The shared file is `art/groundmodels.json` inside `gameengine.zip` and uses `hydrodynamicFriction` and `flowBehaviorIndex` (the misspelt forms do not occur). The `TerrainMaterial` key names used by all official levels are listed in **What Official Content Uses (game 0.40.6.0)**.

<!-- beamgraph:sources:start -->

---

## Sources & verification status

Checked claim by claim on 2026-12-12: 4 partly right, 10 confirmed. Anything not listed here has not been checked yet. Full table: **Verification Ledger**.

**Partly right**

- Vanilla groundmodels include ASPHALT, ASPHALT_WET, GRAVEL, DIRT, MUD, SAND, ICE, SNOW, GRASS, ROCK ([official docs](https://documentation.beamng.com/world_editor/tools/terrain_editor) § Ground models)
- Keep staticFrictionCoefficient > slidingFrictionCoefficient ([official docs](https://documentation.beamng.com/modding/levels/level_formats/groundmodels/) § Best practices). **Correction:** Soften to a guideline.
- Typical scales: Base = full map (e.g. 2048 m), Macro ~30-80 m, Detail ~1-4 m ([official docs](https://docs.beamng.com/modding/levels/level_creation/section2/) § Scales). **Correction:** Macro 30-120 m (typical 60-80); Detail ~2-8 m.
- Groundmodel keys hydrodynamicFriction / flowBehaviorIndex; level overrides in levels/<name>/groundModels/ (game install: gameengine.zip art/groundmodels.json; level archives). Measured: art/groundmodels.json uses hydrodynamicFriction (32) and flowBehaviorIndex (16); the misspelt forms do not occur. No official level contains a groundModels folder.. **Correction:** Keep the override location as documented; it is not demonstrated by official levels.

**Confirmed**

- Level groundmodel overrides go in levels/<levelname>/groundModels/*.json and merge into the global set (same name overrides) ([official docs](https://documentation.beamng.com/modding/levels/level_formats/groundmodels/) § File locations / merging)
- Names/aliases uppercased internally ([official docs](https://documentation.beamng.com/modding/levels/level_formats/groundmodels/) § Names)
- Old misspelled keys hydrodnamicFriction -> hydrodynamicFriction and flowBehaviourIndex -> flowBehaviorIndex ([official docs](https://documentation.beamng.com/modding/levels/level_formats/groundmodels/) § Legacy misspellings)
- Common groundmodels in gameengine.zip/art/groundmodels.json; never edit it ([official docs](https://documentation.beamng.com/world_editor/tools/terrain_editor) § Ground models)
- Soft surfaces use defaultDepth + fluid parameters ([official docs](https://documentation.beamng.com/modding/levels/level_formats/groundmodels/) § Keys)
- TerrainMaterial uses 5 texture groups (baseColor, normal, roughness, ao, height) x 3 scales (Base, Macro, Detail) ([official docs](https://docs.beamng.com/modding/levels/level_creation/section2/) § Terrain materials)
- TerrainMaterial JSON field names baseColorBaseTex, baseColorBaseTexSize, baseColorMacroTex(Size), baseColorDetailTex(Size), normalDetailTex, roughnessDetailTex (game install: content/levels/*.zip art/terrains/*materials.json, 191 TerrainMaterial entries (earlier measurement in What Official Content Uses)). Measured: baseColorBaseTex 189, baseColorBaseTexSize 186, baseColorMacroTex 189 / Size 143, baseColorDetailTex 189 / Size 47, normalDetailTex 189, roughnessDetailTex 189.
- Terrain materials file is art/terrains/main.materials.json with class TerrainMaterial; groundmodelName binds to a groundmodel ([official docs](https://documentation.beamng.com/modding/levels/level_formats/terrain/) § main.materials.json / groundmodelName)
- Inspect surfaces in World Editor -> Window -> Debug -> GroundModel Debug (game install: lua/ge/extensions/editor/groundModelDebugHelper.lua; editor/mainMenu.lua Window menu). Measured: Menu item 'GroundModel Debug' registered in World Editor Window menu, Debug group.
- TerrainMaterial key names (game install: art/terrains/*materials.json in 21 levels (191 materials)). Measured: Keys follow <map><Scale>Tex with maps baseColor, normal, roughness, ao, height and scales Base, Macro, Detail (e.g. baseColorBaseTex, normalMacroTex, heightDetailTex), plus *TexSize, *Strength, macroDistances, detailDistances, groundmodelName and internalName.

<!-- beamgraph:sources:end -->

---

## Water Objects (`WaterPlane`, `WaterBlock` & `River`)

<!-- beamgraph:status:start -->
> [!success] Checked: 19 statements, last on 2026-12-19
> 18 confirmed, 1 advice. 2 of them measured in a game install. Details in **the list at the end**.
<!-- beamgraph:status:end -->

Level water comes from three scene classes in `items.level.json`. All three inherit from `WaterObject`, which supplies the water material, underwater checks, fog and underwater effects, and optional planar reflections.

| Class | Shape | Use it for |
| :--- | :--- | :--- |
| `WaterPlane` | Infinite horizontal plane | Oceans and sea level |
| `WaterBlock` | Bounded box | Pools, ponds, lakes |
| `River` | Spline with width and depth per node | Streams, rivers, canals |

> Checked against game 0.41.0.0: the official levels contain 12 `WaterPlane`, 28 `WaterBlock` and 75 `River` objects. All 75 rivers store their nodes in a `nodes` array.

## `WaterPlane`

- Only `position[2]` (Z) matters: it is the water height. X and Y are not used for coverage. Rotation and scale are ignored and dropped from the saved fields.
- Fields: `material`, `gridSize` (render grid size), `gridElementSize` (vertex spacing).
- Its bounds are global and horizontally infinite, so it suits oceans and not small bodies of water.
- Artifacts can show near the far clip distance: high camera altitude, a tight far clip, or large terrain near the far clip.

## `WaterBlock`

- The surface height comes from the object's position.
- `rotationMatrix` (9 values) rotates the block. `scale` X and Y set the footprint, and Z sets the volume used for underwater and depth tests.
- `gridElementSize` sets vertex spacing. A value larger than the block's X or Y scale is clamped to the smaller of the two. `gridSize` is a compatibility alias for it.
- The mesh is rebuilt when `gridElementSize` or the scale changes.

## `River`

Each entry in `nodes` is `[x, y, z, width, depth, nx, ny, nz]`, in meters plus a surface normal. A Catmull-Rom spline runs through the node positions.

- A river needs at least two nodes.
- Width is clamped to 0.25 to 1000 m and depth to 0.25 to 500 m.
- Keep normals at `[0, 0, 1]`. Tilted normals change slice orientation, the surface plane, containment and reflections.
- Older TorqueScript-style files repeat a `Node` field with space-separated values. Modern JSON uses the `nodes` array.

| Field | Meaning |
| :--- | :--- |
| `SegmentLength` | Length of the generated volume segments, minimum about 1 m. Smaller gives more accurate containment queries. |
| `SubdivideLength` | Largest render subdivision. Smaller gives denser geometry. |
| `FlowMagnitudePhysics` | Flow speed in m/s. Vehicles inside the river are pushed by it. |
| `LowLODDistance` | Distance beyond which segments switch to a simple low-detail strip. |

Flow runs in node order, from the first node to the last. If the water flows uphill, reverse the node order.

> Checked against game 0.41.0.0: official level files write these fields with a lowercase first letter: `segmentLength` (33 rivers), `subdivideLength` (47), `flowMagnitudePhysics` (62), `lowLODDistance` (16). The River Editor page lists `foamDippleInfluence`, but official rivers write `foamRippleInfluence` (68). Copy the spellings from official files.

## Underwater checks

| Class | A point is underwater when |
| :--- | :--- |
| `WaterPlane` | It is below the plane height. |
| `WaterBlock` | It is inside the block volume, below the surface. |
| `River` | It is inside one of the generated volume segments. |

These checks drive underwater fog, water coverage and buoyancy-style queries. Vehicle flotation itself is set up in JBeam (**Aerodynamics, Buoyancy & Thrusters**).

## River Editor

The World Editor's River edit mode places and shapes `River` objects.

- The toolbar's Default Width and Default Depth apply to new rivers.
- Hold Alt and left-click to place nodes. Release Alt to finish the river.
- Click a river to show its nodes as red spheres. Move a node with the gizmo. Scaling a node changes the river's width at that point. Delete removes the selected node, or the whole river when the river is selected.
- Hold Alt to insert nodes or extend the river. A river extends from its last node. Select the first node to extend from the other end.
- To copy settings, select a river, press Ctrl+C, select another and press Ctrl+V.

### Inspector fields

| Group | Fields |
| :--- | :--- |
| Physics | `density` (default 1000, affects buoyancy), `viscosity` (drag), `liquidType` (only Water is usable), `FlowMagnitudePhysics` |
| Waves | `waveDir`, `waveSpeed`, `waveMagnitude`, `overallWaveMagnitude` |
| Ripples | `rippleTex` (normal map), `rippleDir`, `rippleSpeed`, `rippleTexScale`, `rippleMagnitude`, `overallRippleMagnitude` |
| Foam | `foamTex`, `foamDir`, `foamSpeed`, `foamTexScale`, `foamOpacity`, `overallFoamOpacity`, `foamMaxDepth`, `foamAmbientLerp`, `foamDippleInfluence` |
| Reflections | `fullReflect` (dynamic, expensive), `cubemap` (used when `fullReflect` is off), `reflectTexSize`, `reflectMaxRateMs`, `reflectDetailAdjust` (-1 reflects only sky and terrain) |
| Underwater | `waterFogDensity`, `wetDarkening`, `soundAmbience` (plays while the camera is underwater) |

`fullReflect` with a large `reflectTexSize` costs frame time. Prefer a static `cubemap` on small water (**Performance & Optimization Checklist**).

## Example

A short river line in `items.level.json`. Values are illustrative. Material and other inspector fields are left out.

```json
{"class": "River", "name": "myLevel_creek", "__parent": "water",
 "position": [120, -40, 31],
 "nodes": [[120, -40, 31, 6, 1.5, 0, 0, 1], [150, -32, 30.4, 8, 2, 0, 0, 1], [185, -30, 29.8, 7, 1.8, 0, 0, 1]],
 "segmentLength": 5, "subdivideLength": 2, "flowMagnitudePhysics": 1.2}
```

Audio Ribbons can snap to `River` and `WaterPlane` surfaces for water sound (**Level Audio (SFX & Audio Ribbons)**).

<!-- beamgraph:sources:start -->

---

## Sources & verification status

Checked claim by claim on 2026-12-19: 1 advice (a recommendation, not a checkable fact), 18 confirmed. Anything not listed here has not been checked yet. Full table: **Verification Ledger**.

**Advice (a recommendation, not a checkable fact)**

- Prefer a static cubemap over fullReflect on small water. ([official docs](https://documentation.beamng.com/world_editor/tools/river_editor/) § Inspector Window)

**Confirmed**

- WaterPlane, WaterBlock and River inherit WaterObject (material, underwater checks, fog, planar reflections). ([official docs](https://documentation.beamng.com/modding/levels/level_classes/water/) § Water)
- WaterPlane uses only position[2] as height; rotation and scale ignored; fields material, gridSize, gridElementSize. ([official docs](https://documentation.beamng.com/modding/levels/level_classes/water/) § WaterPlane)
- WaterPlane bounds are global/infinite; suited to oceans, not small water. ([official docs](https://documentation.beamng.com/modding/levels/level_classes/water/) § WaterPlane)
- WaterPlane can show far-clip artifacts (high camera, tight far clip, terrain near far clip). ([official docs](https://documentation.beamng.com/modding/levels/level_classes/water/) § WaterPlane limitations)
- WaterBlock: surface from position, rotationMatrix, scale X/Y footprint and Z volume; gridElementSize clamped to smaller XY scale; gridSize alias. ([official docs](https://documentation.beamng.com/modding/levels/level_classes/water/) § WaterBlock)
- River node format [x,y,z,width,depth,nx,ny,nz], Catmull-Rom spline, min 2 nodes, width 0.25-1000, depth 0.25-500, normals [0,0,1]. ([official docs](https://documentation.beamng.com/modding/levels/level_classes/water/) § River node data; River width and depth)
- Legacy repeated Node fields replaced by JSON nodes array. ([official docs](https://documentation.beamng.com/modding/levels/level_classes/water/) § Legacy River Node fields)
- River fields SegmentLength (min ~1 m), SubdivideLength, FlowMagnitudePhysics (m/s), LowLODDistance. ([official docs](https://documentation.beamng.com/modding/levels/level_classes/water/) § River fields)
- Flow runs from first to last node; reverse node order if backwards. ([official docs](https://documentation.beamng.com/modding/levels/level_classes/water/) § FlowMagnitudePhysics)
- Underwater tests per class; they drive fog, coverage and buoyancy-style queries. ([official docs](https://documentation.beamng.com/modding/levels/level_classes/water/) § Underwater checks)
- Official levels contain 12 WaterPlane, 28 WaterBlock, 75 River; all rivers use a nodes array. (game install: content/levels/*.zip!levels/*/main/**/items.level.json). Measured: Game 0.41.0.0: counted class values per line.
- Official rivers write segmentLength (33), subdivideLength (47), flowMagnitudePhysics (62), lowLODDistance (16) and foamRippleInfluence (68); the River Editor page writes foamDippleInfluence. (game install: content/levels/*.zip!levels/*/main/**/items.level.json). Measured: Game 0.41.0.0: counted key spellings on River objects.
- River Editor: Default Width/Depth toolbar; Alt+left-click places nodes, release Alt to finish; scaling a node changes width; Delete removes node or river. ([official docs](https://documentation.beamng.com/world_editor/tools/river_editor/) § Adding and Editing Rivers)
- Rivers extend from the last node; select the first node to extend from that end; Ctrl+C/Ctrl+V copies properties. ([official docs](https://documentation.beamng.com/world_editor/tools/river_editor/) § Adding and Editing Rivers)
- Inspector physics: density 1000 affects buoyancy, viscosity drag, liquidType only Water, FlowMagnitudePhysics pushes vehicles. ([official docs](https://documentation.beamng.com/world_editor/tools/river_editor/) § Inspector Window)
- Inspector wave, ripple and foam field lists. ([official docs](https://documentation.beamng.com/world_editor/tools/river_editor/) § Inspector Window)
- Reflections: fullReflect expensive, cubemap used otherwise, reflectTexSize, reflectMaxRateMs, reflectDetailAdjust -1 = sky and terrain only. ([official docs](https://documentation.beamng.com/world_editor/tools/river_editor/) § Inspector Window)
- Underwater: waterFogDensity, wetDarkening, soundAmbience when camera underwater. ([official docs](https://documentation.beamng.com/world_editor/tools/river_editor/) § Inspector Window)

<!-- beamgraph:sources:end -->

---

## World Editor Basics, Scene Objects & Lighting

<!-- beamgraph:status:start -->
> [!success] Checked: 18 statements, last on 2026-12-14
> 15 confirmed, 3 corrected after the check. Details in **the list at the end**.
<!-- beamgraph:status:end -->

> Researched 2026-12-14 · Game version in sources: sky/lights model since 0.39; docs last modified 2021 to 2026 (site shows 0.40.2.0). Inline markers like [S1] point to the Sources list at the end of this note.


The World Editor is BeamNG's in-game tool for building and changing levels. This note covers opening and saving, the main edit modes, and the scene objects most maps need: static meshes (`TSStatic`), prefabs, forest vegetation, and the sky/time-of-day/fog objects. Use it when placing props, painting trees, setting up lighting, or reading those objects in `items.level.json` (**Level Folder Anatomy & info.json**).

## Opening, layout and saving

- `F11` toggles the editor; `Ctrl+F11` opens a safe mode that loads only core editor extensions [S1].
- Top toolbar menus: File (open, load, save level), Edit (incl. Editor Preferences), Camera, Object, View, Window (all tools), Help [S1].
- Edit options: toggle driving in the editor, world/local gizmo, grid snap, rotate snap, terrain snap [S1].
- Edit modes: Object Select, Create Object, Camera Path, Decal, Forest, Mesh Road, Particle, River, Decal Road, Terrain Tools; each lists its shortcuts in the bottom bar. Camera speed and Time Of Day sliders sit on the far right [S1].
- Ctrl+click a field or slider to type a value [S1].
- Saving (BeamNG staff, 2020): a level is a folder; use "Save Level". Edits to a shipped map are saved under the user folder's `levels/<name>/`, only changed files are written, and they override the originals; delete them to restore the default [S2]. The File menu in game 0.40.6.0 and 0.41.0.0 has New Level (`Ctrl+N`), Open Level (`Ctrl+O`) and Save Level (`Ctrl+S`); Save Level As is commented out in `lua/ge/extensions/editor/mainMenu.lua` (see **Level Folder Anatomy & info.json**).
- Windows include Scene Tree, Inspector, Asset Browser, Material Editor, Level Validator, Sites Editor, Vehicle Groups Manager [S3].
- Level Validator: "Find issues with the level" lists floating objects/forest items, duplicates and material errors [S4].

## Scene Tree and groups

- Right-click menu: Clone, Delete, Hide/Show, Lock/Unlock, Put Into New Group, Pack Into Prefab, Inspect in new Window, Move Selection at Camera [S5].
- New objects are created next to the current Scene Tree selection, or at the root if nothing is selected [S6].

## TSStatic (static meshes)

- Main fields: `shapeName` (path to .dae/.cdae/.dts), `position`, `rotationMatrix`, `scale`, `collisionType` (None, Bounds, Collision Mesh, Visible Mesh, Visible Mesh Final), `decalType`, `useInstanceRenderData` + `instanceColor`/`instanceColor1`/`instanceColor2`, `meshCulling`, `forceDetail` (-1 = auto LOD) [S7].
- In official levels (game 0.40.6.0) `collisionType` is written on few objects, and only as `Visible Mesh Final` or `None`; leave it out to keep the default collision mesh. Details in **TSStatic & Forest System**.
- The level guide calls Collada `.dae` the only supported format for static meshes you author: Z-up, meters, apply transforms [S8]. The TSStatic page also lists `.cdae` and `.dts` as values `shapeName` accepts [S7].
- LOD naming: suffix `_L<number>` (pixel threshold); collision mesh `Colmesh-1` (the same page writes it as `Colmesh_<meshname>-1` and says only the `Colmesh-1` part is required, the mesh name in between is arbitrary); the last LOD should use material `lod_vertcol` [S9].
- Typical folders: `art/shapes/meshes`, `art/textures`, `art/prefabs` [S9].

## Prefabs

- Formats `.prefab` and `.prefab.json`; the editor page recommends `.prefab` [S10]. Sources disagree in practice: official levels in game 0.40.6.0 ship 146 `*.prefab.json` files (**What Official Content Uses (game 0.40.6.0)**). Both formats load. Either is fine; pick one and keep it consistent.
- Create: select the objects, use Put Into New Group, then right-click the group and choose Pack Prefab (grouping first avoids a position offset). Unpack to edit, re-pack to save the prefab file; packed prefabs are saved with the level [S10].
- Load: in the Asset Browser, right-click the file and choose Spawn Prefab at Origin [S10].

## Forest (vegetation)

- Forest Editor tools: Select Item, Paint, Erase, Erase Selected, Snap to Terrain, Size, Density [S11].
- Meshes tab defines item types (`shapeFile`, `collidable`, `radius`, wind values). The Forest Editor page describes `radius` as spacing used during placement; the forest file format page does not list it for `ForestItemData`; Brushes hold one mesh (Brush Entity) or many (Brush Group) with `probability`, `scaleMin`/`scaleMax`, `slopeMin`/`slopeMax`, `elevationMax`, sink settings [S11].
- Files: item types in `art/forest/managedItemData.json`, placements in `forest/*.forest4.json`; the formats are covered in **TSStatic & Forest System** [S12].
- `type` must match an `internalName`, or the placement cannot resolve [S12].
- Legacy: `managedItemData.cs` used only if the JSON is missing; `*.forest` / `*.forest.json` are deprecated [S12]. The Forest Editor page still names `managedItemData.cs` and `main.forestbrushes.json` and says not to edit them by hand [S11]; the format index names the brush file `.forestbrushes4.json` [S13]. The install settles this: official levels in 0.40.6.0 have 17 `managedItemData.json`, 17 `*.forestbrushes4.json`, 7 older `*.forestbrushes.json` and 3 `*.forest.json` files (**What Official Content Uses (game 0.40.6.0)**). Write `managedItemData.json` and `*.forestbrushes4.json`.
- Keep species and density limited for frame rate; trees need correct pivots and LODs [S14].

## Sky, time of day and fog

- Typical minimum per outdoor level: one `TimeOfDay`, one `ScatterSky`, one `CloudLayer`, one `LevelInfo`, grouped e.g. as `sky_and_sun` [S15].
- `TimeOfDay` does not draw anything itself: the `core_celestial` runtime pushes sun/moon/stars into `ScatterSky` [S16].
- Time runs from 0 to 1, starting at local noon: 0 = noon, 0.25 = 18:00, 0.5 = midnight, 0.75 = 06:00. Use `startTime` in level files; also `play`, `dayLength` (real seconds per day), `latitude`, `longitude`, `year`/`month`/`day`, `utcOffset`, `dstRule`, `celestialProfile` [S16][S17].
- Since 0.39, `ScatterSky` uses a physical atmosphere (`atmoRayleighScattering`, `atmoMieScattering`, `atmoSunIrradiance`, ...) plus `skyBrightness`, `exposure`, and night-sky star/moon/Milky Way fields; sun position is runtime-driven, not a fixed value [S15][S17].
- `CloudLayer`: `coverage`, `windSpeed`, `windDirection`, `altitudeKm` [S15].
- Official levels (game 0.40.6.0) write none of the `atmo*` fields on `ScatterSky`; they still carry older fields: `mieScattering` and `ambientScale` on all 19, `*GradientFile` keys on 17. `CloudLayer` uses `height` (20 of 22) far more than `altitudeKm` (1) (**What Official Content Uses (game 0.40.6.0)**). When the `atmo*` fields are missing, the defaults or the sky profile probably apply (an inference, not documented).
- `LevelInfo` (name it `theLevelInfo`, keep only one): `visibleDistance`, `nearClip`, `fogDensity`, `fogAtmosphereHeight`, `gravity` (default -9.80665), `globalEnviromentMap` (spelling as-is), `soundAmbience` [S18].
- Lights: `PointLight`/`SpotLight` with `intensity` + `intensityUnit` (lm or cd); since 0.39 inverse-square falloff, `brightness` is legacy [S19].
- Lighting docs index: PBL intro, Auto Exposure, Tone Mapping, Ambient Lighting, Lights and shadows, Sky/Atmosphere/Night Sky, Lighting Quality, Reflections [S20].

## Common mistakes

- Several `LevelInfo` objects: tools may read the wrong one; gravity only applies from the one named `theLevelInfo` [S18].
- Forest `type` that has no matching `internalName` [S12].
- Over-dense forests cause FPS drops [S14][S21].
- Editing a shipped map and expecting a new map: saves go to the user folder as overrides [S2].

## For AI agents

- In the template, sky objects usually live in `main/MissionGroup/level_objects/sky_and_sun/items.level.json` [S22]. Check the user's level before adding duplicates.
- Validate `.forest4.json` line by line; collect every `type` and diff against `internalName`s in `managedItemData.json`.
- Use `startTime` (0 to 1, 0 = noon), never wall-clock hours.
- For new lights write `intensity` + `intensityUnit`, not `brightness`.
- For TSStatic, check that the `shapeName` file exists in the mod or game (`.dae` or `.cdae`).

## Sources
- [S1] World Editor Overview: https://documentation.beamng.com/world_editor/overview/ (official)
- [S2] How do I save in the World Editor? (BeamNG Team reply): https://beamng.com/threads/how-do-i-save-in-the-world-editor.69094 (staff-post)
- [S3] World Editor Windows: https://documentation.beamng.com/world_editor/windows/ (official)
- [S4] Level Validator: https://documentation.beamng.com/world_editor/windows/level_validator/ (official)
- [S5] Scene Tree: https://documentation.beamng.com/world_editor/windows/scenetree/ (official)
- [S6] Create Object: https://documentation.beamng.com/world_editor/tools/create_object/ (official)
- [S7] TSStatic: https://documentation.beamng.com/modding/levels/level_classes/tsstatic/ (official)
- [S8] Overview and requirements (§1): https://documentation.beamng.com/modding/levels/level_creation/section1/ (official)
- [S9] Props, buildings, and prefabs (§5): https://documentation.beamng.com/modding/levels/level_creation/section5/ (official)
- [S10] Prefabs (World Editor): https://documentation.beamng.com/world_editor/tools/prefabs/ (official)
- [S11] Forest Editor: https://documentation.beamng.com/world_editor/tools/forest_editor/ (official)
- [S12] Forest Data (.forest4.json) and managedItemData.json: https://documentation.beamng.com/modding/levels/level_formats/forest/ (official)
- [S13] Level File Formats index: https://documentation.beamng.com/modding/levels/level_formats/ (official)
- [S14] Vegetation (§4): https://documentation.beamng.com/modding/levels/level_creation/section4/ (official)
- [S15] Sky and Weather: https://documentation.beamng.com/modding/levels/level_classes/skyweather/ (official)
- [S16] TimeOfDay: https://documentation.beamng.com/modding/levels/level_classes/tod/ (official)
- [S17] Sky, Atmosphere, and Night Sky: https://documentation.beamng.com/modding/lighting/sky/ (official)
- [S18] LevelInfo: https://documentation.beamng.com/modding/levels/level_classes/levelinfo/ (official)
- [S19] Atmosphere and lighting (§7): https://documentation.beamng.com/modding/levels/level_creation/section7/ (official)
- [S20] Lighting index: https://documentation.beamng.com/modding/lighting/ (official)
- [S21] Troubleshooting FAQ (§12): https://documentation.beamng.com/modding/levels/level_creation/section12/ (official)
- [S22] Atmosphere and lighting (§7), data location: https://documentation.beamng.com/modding/levels/level_creation/section7/ (official)

<!-- beamgraph:sources:start -->

---

## Sources & verification status

Checked claim by claim on 2026-12-14: 3 partly right, 15 confirmed. Anything not listed here has not been checked yet. Full table: **Verification Ledger**.

**Partly right**

- Collada .dae is the only supported static mesh format. ([official docs](https://documentation.beamng.com/modding/levels/level_creation/section1/)). **Correction:** Level guide §1.7 says this for authored static meshes, but the TSStatic page (https://documentation.beamng.com/modding/levels/level_classes/tsstatic/) lists .cdae and .dts as shapeName values too.
- LOD suffix _L<number>, collision Colmesh_<name>-1, last LOD material lod_vertcol. ([official docs](https://documentation.beamng.com/modding/levels/level_creation/section5/)). **Correction:** Same §5 page says the required convention is limited to 'Colmesh-1' and the mesh name is arbitrary; the export guide names it 'Colmesh-1' (https://documentation.beamng.com/modding/levels/level_creation/section5/, /modding/levels/export_dae/).
- Forest Editor page still names managedItemData.cs and main.forestbrushes.json. ([official docs](https://documentation.beamng.com/world_editor/tools/forest_editor/))

**Confirmed**

- F11 toggles the World Editor; Ctrl+F11 opens safe mode. ([official docs](https://documentation.beamng.com/world_editor/overview/))
- Editor edit modes include Decal Road, Mesh Road, Forest, River and Terrain Tools. ([official docs](https://documentation.beamng.com/world_editor/overview/))
- Level Validator finds floating objects, duplicates and material errors. ([official docs](https://documentation.beamng.com/world_editor/windows/level_validator/))
- TSStatic shapeName points to a .dae, .cdae or .dts; collisionType chooses collision data. ([official docs](https://documentation.beamng.com/modding/levels/level_classes/tsstatic/))
- Prefabs use .prefab or .prefab.json; create via Put Into New Group then Pack Prefab. ([official docs](https://documentation.beamng.com/world_editor/tools/prefabs/))
- managedItemData.json defines forest item types with internalName and shapeFile. ([official docs](https://documentation.beamng.com/modding/levels/level_formats/forest/))
- .forest4.json is line-delimited with type, pos, rotationMatrix and a single scale. ([official docs](https://documentation.beamng.com/modding/levels/level_formats/forest/))
- managedItemData.cs is a legacy fallback; .forest/.forest.json are deprecated. ([official docs](https://documentation.beamng.com/modding/levels/level_formats/forest/))
- TimeOfDay does not render; core_celestial pushes data into ScatterSky. ([official docs](https://documentation.beamng.com/modding/levels/level_classes/tod/))
- TimeOfDay time 0 = noon, 0.25 = 18:00, 0.5 = midnight, 0.75 = 06:00. ([official docs](https://documentation.beamng.com/modding/levels/level_classes/tod/))
- Since 0.39 ScatterSky uses physical atmosphere fields; sun position is runtime-driven. ([official docs](https://documentation.beamng.com/modding/lighting/sky/))
- Typical outdoor minimum: one TimeOfDay, ScatterSky, CloudLayer and LevelInfo. ([official docs](https://documentation.beamng.com/modding/levels/level_classes/skyweather/))
- Keep one LevelInfo named theLevelInfo; gravity applies only from that name. ([official docs](https://documentation.beamng.com/modding/levels/level_classes/levelinfo/))
- Since 0.39 lights use inverse-square falloff; use intensity+intensityUnit, brightness is legacy. ([official docs](https://documentation.beamng.com/modding/levels/level_creation/section7/))
- Template keeps sky objects in main/MissionGroup/level_objects/sky_and_sun/items.level.json. ([official docs](https://documentation.beamng.com/modding/levels/level_creation/section7/))

<!-- beamgraph:sources:end -->

---


# Section: 06 - Repair, Migration & Troubleshooting

## Console Error & Symptom Index

<!-- beamgraph:status:start -->
> [!success] Checked: 10 statements, last on 2026-12-12
> 4 confirmed, 6 corrected after the check. 2 of them measured in a game install. Details in **the list at the end**.
<!-- beamgraph:status:end -->

To match an exact line from your own `beamng.log`, see **Why Is It Broken (Log Messages)**: it lists what game 0.41.0.0 really writes for 22 common mistakes.

Quick lookup from common in-game bugs and console (`~`) errors to their causes and fixes.

See also: **User Folder, Mods Manager & Troubleshooting** (Safe Mode, Clear Cache, `beamng.log`), **Packing & Shipping a Mod**, **Avoiding Overwrites & Mod Conflicts** ("duplicate files found").

## Vehicle and 3D symptoms

| Symptom or console error | Cause | Fix |
| :--- | :--- | :--- |
| Bright orange `NO MATERIAL` on a mesh | The Blender material slot name doesn't match `mapTo`, or `main.materials.json` has a JSON syntax error. | Match `mapTo` exactly to Blender's material slot, and validate the JSON (no trailing commas). See **main.materials.json (PBR 1.5)**. |
| White seams around body panels | The base paint layer (Layer 1) is alpha-masked, which causes mipmap bleeding. | Keep Layer 1 as unmasked full-bleed paint and put masked trim and details on Layer 2. |
| Paint metallic / clearcoat sliders do nothing | `metallicFactor` or `clearCoatFactor` is left unset (defaults to `0`). | Set `"metallicFactor": 1` and `"clearCoatFactor": 1` on the paintable `Stages[0]` in **main.materials.json (PBR 1.5)**. |
| Headlights or taillights blindingly bright at night (v0.39+) | Legacy overbright emissive RGB values clash with v0.39 physically based lighting. | Keep the emissive texture in SDR range and control brightness with `emissiveIntensityNits` (**Mod Migration Guide (v0.37 to v0.40)**). |
| Lighting/bumps on normal maps look inverted | The normal map was exported as DirectX (`Y-`) instead of OpenGL (`Y+`). | Flip the green channel and re-save as `*.normal.png` (**Texture Suffixes & DDS Cooking**). |
| Light lens visibly "pops" before fading in | The `glowMap` `"on"` material looks different from the `"off"` material, or neighbouring light faces share welded vertices. | Copy the `"off"` material properties exactly onto `"on"` (except emissive), and split the light material faces in Blender (**GlowMaps & Vehicle Lighting**). |
| Flexbody mesh completely invisible | `.dae` object name mismatch, unequipped slot, or missing `.dae` path. | Compare the exact Blender Outliner name with `flexbodies`, and check the `~` console for `Failed to get render mesh <name>` (missing or misnamed mesh) or `FLEXBODY ERROR on mesh <name>: VY node not found`. |
| "Spaghetti" stretched vertices | Mesh vertices lie outside their assigned JBeam `[group]:`, or the node group spans detached parts. | Cover the mesh with at least 3 non-collinear nodes (docs) in a dedicated node `group`; 4 non-coplanar nodes is a rule of thumb. |
| Vehicle explodes or jitters on spawn | `beamSpring`/`beamDamp` too high for `nodeWeight`, zero-length beams, or `torsionbars` whose lever angle is far from 90° (the docs say stability drops the further it is from 90°). | Test in zero gravity and cycle the physics skeleton debug modes with `Ctrl+B` (one is beam stress). Look for zero-length beams: the docs list no message, but game 0.40.6.0 logs a warning "zero size beam between nodes" (`jbeam.pushToPhysics`) when both nodes sit at the same position, and an error "beam has same node at both ends" (the beam is then disabled) from `lua/vehicle/jbeam/stage2.lua`. Then lower spring/damp or raise `nodeWeight`. |
| Torsionbar or rail does not detach when the part breaks | `breakGroup` does not break `torsionbars`, `torsionHydros` or `rails` directly. | Add a zero-spring dummy beam (`breakGroupType: 1`) between 2 consecutive nodes of the torsionbar or rail (**Hydros, Torsionbars & Deformation**). |
| Vehicle spawns in the passenger seat / won't drive (v0.40+) | The driver seat is not marked on its occupant slot. The game Lua (0.40.6.0) gives every unmarked seat "passenger" permission, blocks driving input in it, and seats the player in `FL`/`FR` or the nearest free seat when no seat is marked as driver. | Set `$isDriver` to `"LHD"` or `"RHD"` on the driver's `seat_occupant` slot (**Occupant Slots & Split-Screen**). |
| A seat slot is missing, or the driver seat acts as a passenger seat | Two seats share one `$seatID`. They merge into one occupant slot without a log line, and the merged slot takes the later seat's settings (tested on game 0.41.0.0). Duplicate seats do not make the car unstable. | Give every seat a unique `$seatID` (**Occupant Slots & Split-Screen**). |
| GPU VRAM OOM crash on Intel D3D12 (v0.39.3+) | Known issue listed in the v0.39.3 notes: some Intel D3D12 drivers use excessive VRAM. | Temporary workaround, not a fix: switch the renderer to Vulkan or D3D11 in Graphics settings. |
| Mod doesn't appear in the Vehicle/Level Selector | An extra wrapper folder inside the ZIP (`my_mod/vehicles/...`), or the mod was placed in the deprecated `0.36` folder. | Make sure the game's top-level folders (`vehicles/`, `levels/`, `art/`, `lua/`, `ui/` ...; full list in **Packing & Shipping a Mod**) sit at the ZIP root, and that the zip is installed unextracted in `.../BeamNG/BeamNG.drive/current/mods/` (**Mod Folder Anatomy & VFS**). |

## Level and World Editor symptoms

| Symptom or console error | Cause | Fix |
| :--- | :--- | :--- |
| Objects from `items.level.json` missing | The file was wrapped in a JSON array `[...]` or contains multi-line formatted objects. An invalid line is skipped and logged. | Use line-delimited JSON: one compact JSON object per line, no outer brackets (**Level Structure & items.level.json**). |
| Subfolder `SimGroup` objects missing | The folder name doesn't match the `SimGroup` `"name"`, or the parent `items.level.json` lacks the `SimGroup` entry. | Add `{"class":"SimGroup","name":"FolderName"}` to the parent `items.level.json`. |
| `MeshRoad` twisted or missing sides | 4-value `DecalRoad` nodes were used instead of 8-value nodes, normals are not normalized, or `sideMaterial`/`bottomMaterial` is missing. | Provide `[x,y,z,width,depth,nx,ny,nz]` with normalized normals and all 3 material slots (**DecalRoad vs MeshRoad**). |
| AI cars jump off overpasses onto the road below | Automatic nav-graph junction merging linked nodes that overlap vertically. | Define a manual bridge segment in **Navigation Map (map.json)** with `"autoJunction": false`. |
| Forest trees invisible after an edit | `type` in `*.forest4.json` doesn't match `internalName` in `managedItemData.json`. | Make the `type` and `internalName` strings match, and check the `shapeFile` VFS path (**TSStatic & Forest System**). |

<!-- beamgraph:sources:start -->

---

## Sources & verification status

Checked claim by claim on 2026-12-12: 1 contradicted, 5 partly right, 4 confirmed. Anything not listed here has not been checked yet. Full table: **Verification Ledger**.

**Contradicted**

- Console error 'Flexbody mesh not found' for invisible flexbody ([official docs](https://documentation.beamng.com/modding/vehicle/intro_jbeam/common_issues)). **Correction:** Use 'Failed to get render mesh <name>' and 'FLEXBODY ERROR on mesh <name>: VY node not found'.

**Partly right**

- Vehicle spawns in passenger seat / won't drive (v0.40+) due to missing driver-seat occupant metadata (game install: lua/common/jbeam/sections/occupantSlots.lua, lua/ge/extensions/gameplay/seatOccupants.lua, common.zip occupant_generic.jbeam). Measured: $isDriver sets a slot to driver permission; others default to passenger. Driving input is blocked in a passenger seat. With no driver slot the game picks FL/FR, else nearest free seat.. **Correction:** The v0.40 notes say only the driver's seat occupant can drive and that the driver's seat is marked with $isDriver set to LHD or RHD. Without it the vehicle cannot be driven from that seat's camera (occupant docs). The player lands in a passenger seat only when no seat has ID FL/FR (by drive side) and the nearest free seat is a passenger seat.
- Spaghetti stretched vertices: enclose mesh with >=4 non-coplanar nodes ([official docs](https://documentation.beamng.com/modding/vehicle/intro_jbeam/common_issues)). **Correction:** At least 3 non-collinear nodes (docs); 4 non-coplanar is a rule of thumb.
- Test with Beam Stress debug (Ctrl+B) ([official docs](https://documentation.beamng.com/modding/input/default-keyboard-bindings/)). **Correction:** Ctrl+B cycles physics skeleton modes (one is beam stress).
- items.level.json fails if wrapped in [...] or multi-line; subfolder SimGroup requires matching name in parent ([official docs](https://documentation.beamng.com/modding/levels/level_formats/items/)). **Correction:** An invalid line is skipped and logged; don't claim the entire file fails.
- Mod not appearing: extra wrapper folder in ZIP or placed in deprecated 0.36 folder; install to .../BeamNG/BeamNG.drive/current/mods/ ([patch notes](https://beamng.com/game/news/announce/user-folder-migration-changes)). **Correction:** Wrapper folder cause is right, but the fix is too narrow: any valid top-level folder (vehicles, levels, art, assets, lua, scripts, ui, gameplay, settings, trackEditor, vehicleGroups) may sit at the zip root, not only vehicles/ or levels/. Source: https://documentation.beamng.com/modding/mod-support/mod_packing/

**Confirmed**

- GPU VRAM OOM crash on Intel D3D12 (v0.39.3+); switch to Vulkan or D3D11 ([patch notes](https://beamng.com/game/news/patch/beamng-drive-v0-39-3) § Rendering)
- Bright orange NO MATERIAL on mesh = mapTo mismatch or materials.json syntax error ([official docs](https://documentation.beamng.com/modding/materials/vehicle/common_issues) § No Material)
- Console errors exist for zero-length beams (game install: lua/vehicle/jbeam/stage2.lua (log W 'zero size beam between nodes', log E 'beam has same node at both ends')). Measured: Two console messages exist for zero-length or same-node beams.
- Missing textures / non-power-of-two cause errors ([official docs](https://documentation.beamng.com/modding/materials/vehicle/common_issues))

<!-- beamgraph:sources:end -->

---

## Mod Migration Guide (`v0.37` → `v0.40`)

<!-- beamgraph:status:start -->
> [!success] Checked: 19 statements, last on 2026-12-12
> 10 confirmed, 9 corrected after the check. 2 of them measured in a game install. Details in **the list at the end**.
<!-- beamgraph:status:end -->

Breaking changes and upgrade checklists for repairing older BeamNG mods so they run on v0.40.x.

See also: **User Folder, Mods Manager & Troubleshooting** (user folder, post-update backups) and **Avoiding Overwrites & Mod Conflicts** (0.37 shared `assets/` folder).

## v0.37: user folder moved

The default user folder moved from `%LOCALAPPDATA%\BeamNG.drive\0.36\` to `%LOCALAPPDATA%\BeamNG\BeamNG.drive\current\` (Linux: `~/.local/share/BeamNG/BeamNG.drive/current/`). Since v0.37 the game no longer uses the Windows Registry for the custom path. Settings live in plain-text files instead, and old registry entries are left untouched. The Version Information support page names the file: `BeamNG.drive.ini` next to the `BeamNG.drive` folder (`%LOCALAPPDATA%\BeamNG\BeamNG.drive.ini`, Linux `~/.local/share/BeamNG/BeamNG.drive.ini`), with a `userFolder = ...` key. An empty or missing value means the default path (https://documentation.beamng.com/support/version/).

What to do:

- Point all local build/export scripts and Blender output paths to `current/mods/unpacked/`. (`scripts/build_refs.py` and `python scripts/beamgraph.py extract` read the game install, not the user folder.)
- On every major update since then, mods are disabled and unknown files are backed up next to `current/`. Restore them a few at a time (**User Folder, Mods Manager & Troubleshooting**).

## v0.38: pressure limits and tire support beams

Changes in the v0.38 release notes:

- `pressureLimit` / `pressureLimitPSI` for pressured beams (plus air spring / bump stop pressure limits).
- `isInverted` option for `triggers2` event links.

From the official Pressure Wheels docs (not in the v0.38 release notes):

- New `pressureWheels` option in v0.38: `enableTireSupportBeams` (default `false`). It adds precompressed support beams from the wheel center to the tire nodes, so a deflated tire's nodes stay away from the rim. The docs call it useful on very thick tires. Tune it with the `tireSupportBeam*` arguments. It is opt-in, not a change to all tires.

Unconfirmed (not in the v0.38 notes or any v0.37 to v0.40 notes):

- No deprecation warning for references without full VFS paths exists in game 0.41: the often-quoted "file dependency ... will be depreciated soon" text is not in the game's Lua or executables. A bare texture name logs a D3D12 streaming warning instead ("dds load keeps failing for texture , pinning it at mip 3"). Use full paths.

What to do:

- As best practice (not a v0.38 requirement), audit `main.materials.json` and `items.level.json` so every texture and `.dae` uses a full root path (`/vehicles/...` or `/levels/...`).
- For custom `pressureWheels`, compare against modern vanilla tire JBeam blocks.

## v0.39: physically based lighting, D3D12 and shared light bulbs

Changes:

- Physically based light rendering and HDR: old mods that use overbright RGB emissive colors produce blinding bloom or blown-out headlights and taillights at night.
- D3D12 renderer and VRAM: D3D12 is the default on Windows since v0.39, and strict texture format discipline matters more. Since v0.39.3 the Launcher's Safe Mode offers DX11 as a fallback for GPUs with <= 4 GB VRAM. No automatic in-game fallback is documented.
- CEF welcome screens and screen dimming (v0.39.3 hotfix notes, not v0.39.0): welcome screens moved to CEF, which frees the glowmap for dimming, on the Cherrier Vivace/Tograc, Cherrier Ardente, Bruckell Bastion and Hirochi eSBR. The same notes add basic screen dimming to vehicles with LED screens and gauges.
- There is no "camera rings" feature switched with `Ctrl + C`. It is not in the v0.39 notes or blog, and game 0.40.6.0 has no camera ring code in `lua/ge/extensions/core/camera*.lua` and no `Ctrl + C` camera binding in `settings/inputmaps/keyboard.json`. What the notes do confirm is the v0.40 change below (legacy `dash` camera renamed `driver`).

Repair checklist for pre-0.39 vehicles:

1. Convert all light/emissive materials in **main.materials.json (PBR 1.5)** to SDR emissive textures plus physical `emissiveIntensityNits`.
2. Keep dummy materials where the glowMap docs still need them. The official glowMaps page (updated after v0.39) says a glowMap key material is generated automatically for each vehicle, so it needs no `materials.json` entry, but materials in the `common` folder still need dummy materials. No v0.39 note removes them.
3. Move hardcoded spotlight `props` to the shared common light-bulb parts that v0.39 vanilla vehicles use (**GlowMaps & Vehicle Lighting**). The notes do not describe the `slots2` / `coreSlot: true` / `$electric` / `$deformGroup` / `$breakGroup` setup, so copy it from a vanilla bulb part.
4. Check the smooth filament electrics (`brakelight_filament`, `lowhighbeam_filament`) and `materialEmissiveScaling: {"on_max": 1}`.

## v0.40: physical occupants, triggers and license plate sRGB

Changes:

- Physical occupants were introduced in v0.40. v0.40.4 moved the occupant system definition into vehicle frames/bodies (instead of `main` JBeam) so that fewer old mods become unusable. The Occupant Slots docs page (last modified 2026-10-19) predates v0.40.4 (release notes dated 2026-10-29) and still shows `occupantSystem` in `main`; check vanilla vehicles.
- Triggers: parking-brake triggers were added to all vehicles in v0.40. The generic headlight trigger (Bruckell Nine) and the ESC-mode trigger (Bruckell Bastion) were per-vehicle changes, not a global unification.
- Cameras: the legacy `dash` camera was renamed `driver`, and the driver camera was generalized into an `occupant` camera.
- License plates (v0.40.4 / v0.40.5): modded license plates render with accurate sRGB profiles (`v0.40.4`) and reduced normal map strength (`v0.40.5`) to prevent harsh lighting artifacts.
- UI modding (v0.40): `ChangeState` replaced by `extensions.ui_router.navigate`, new `onUiChangedState` hook, `v-bng-panel` removed, `createVueApp` deprecated (use `.vue` files). See the UI Stack note.
- Mod Manager (v0.40): the old "show possibly broken mods" toggle was removed. Audit legacy mods directly with `scripts/lint_mod.py`.

Repair checklist for v0.40:

1. Put the vehicle-level `occupantSystem` section in a part that is always loaded. The docs use the vehicle's main JBeam; vanilla 0.40.6.0 has it in body/frame parts (v0.40.4 moved it there to keep old mods working). `occupantSlots` sections belong only in `occupant_generic` files. Each seat gets a `seat_occupant` slot, and the driver seat is marked with `$isDriver` (**Occupant Slots & Split-Screen**). The v0.40 notes say only the driver's seat occupant can drive, and that the driver's seat is marked with `$isDriver` set to `LHD` or `RHD`.
2. Replace custom legacy Lua scripts for parking brake, ESC and headlight clicks with standard `triggers2` hooks (**Flowgraph & Missions**).
3. If your custom license plate textures compensated for darkened output, re-check them under the v0.40.4+ sRGB rendering.

## After 0.40

Game 0.41 changed nothing a mod has to follow; see **What Changed for Modders (0.41.0.0)**.

<!-- beamgraph:sources:start -->

---

## Sources & verification status

Checked claim by claim on 2026-12-12: 2 contradicted, 7 partly right, 10 confirmed. Anything not listed here has not been checked yet. Full table: **Verification Ledger**.

**Contradicted**

- v0.38: deprecation warning 'Warning, file dependency for location will be depreciated soon' for .dae/texture refs lacking explicit VFS paths (game install: Game 0.41.0.0 lua/ and Bin64 binaries; in-game bare-path test, 2026-12-19). Measured: The text 'file dependency' and 'depreciated soon' appears nowhere in the 0.41 game Lua or in the game's executables and DLLs. A material with a bare texture name did not log it in game 0.41. The v0.38 patch notes do not mention it. Whether 0.38 itself logged it cannot be checked here.. **Correction:** Game 0.41 has no such warning. A bare texture name logs a D3D12 streaming warning instead ('dds load keeps failing for texture , pinning it at mip 3').
- v0.39 Camera Rings: vehicle cameras and freeroam cameras split into two rings switched with Ctrl+C (game install: lua/ge/extensions/core/camera*.lua and cameraModes/ (no ring code); settings/inputmaps/keyboard.json (no ctrl c); core/input/actions/camera.json). Measured: No camera ring logic or Ctrl+C camera action exists in 0.40.6.0; matches absence from v0.39 notes.. **Correction:** There is no camera ring feature switched with Ctrl+C; the documented change is v0.40 renaming dash to driver.

**Partly right**

- v0.38: updated deflated tire physics with precompressed rim-to-tire support beams ([official docs](https://documentation.beamng.com/modding/vehicle/sections/wheels/)). **Correction:** v0.38 added an opt-in pressureWheels option enableTireSupportBeams (default false, tuned with tireSupportBeam*) that keeps deflated tire nodes away from the rim. It is not a general tire physics change and is in the docs, not the release notes.
- v0.39: D3D12 renderer; low-VRAM GPUs fall back to D3D11 automatically ([patch notes](https://beamng.com/game/news/patch/beamng-drive-v0-39-3)). **Correction:** D3D12 default since v0.39; since v0.39.3 the Launcher Safe Mode offers DX11 fallback for <=4 GB VRAM GPUs.
- v0.39: CEF welcome screens & screen dimming moved to CEF, freeing glowMap channels ([patch notes](https://beamng.com/game/news/patch/beamng-drive-v0-39-3/)). **Correction:** v0.39.3 hotfix (not v0.39.0): welcome screens moved to CEF on Cherrier Vivace/Tograc, Ardente, Bruckell Bastion, Hirochi eSBR, freeing the glowmap for dimming; basic screen dimming added to vehicles with LED screens and gauges.
- v0.39: remove obsolete dummy materials (no longer required for glowMap) ([official docs](https://documentation.beamng.com/modding/vehicle/sections/glowmaps/)). **Correction:** No v0.39 change. A glowMap key material needs no materials.json entry (generated per vehicle), but common-folder materials still need dummy materials; do not remove them wholesale.
- v0.39: vanilla vehicles moved to shared light-bulb parts (slots2 bulb parts) ([patch notes](https://beamng.com/game/news/patch/beamng-drive-v0-39))
- Mount occupantSlots inside the body/frame JBeam (not main) with driver-seat slots2 metadata ([official docs](https://documentation.beamng.com/modding/vehicle/sections/occupantslots/)). **Correction:** Distinguish occupantSystem (vehicle-level, body/frame since 0.40.4) from occupantSlots (only inside occupant_generic files). Driver seat is marked with $isDriver. Lint rule checking occupantSlots placement is mis-targeted.
- v0.40: official vehicles unified parking brake, ESC mode and headlight triggers into shared generic triggers ([patch notes](https://beamng.com/game/news/patch/beamng-drive-v0-40) § Vehicles). **Correction:** Parking brake triggers added to all vehicles in v0.40; generic headlight trigger and ESC trigger were per-vehicle changes, not a global unification.

**Confirmed**

- v0.37: default User Folder moved from %LOCALAPPDATA%\BeamNG.drive\0.36\ to %LOCALAPPDATA%\BeamNG\BeamNG.drive\current\ ([patch notes](https://beamng.com/game/news/announce/user-folder-migration-changes))
- Linux user folder is ~/.local/share/BeamNG/BeamNG.drive/current/ ([official docs](https://documentation.beamng.com/support/userfolder/))
- v0.37: custom user-folder path moved from Windows Registry to BeamNG.drive.ini (userFolder = ...) ([patch notes](https://beamng.com/game/news/announce/user-folder-migration-changes))
- v0.39: physically-based light rendering & HDR; vehicle lights now use nits ([patch notes](https://beamng.com/game/news/patch/beamng-drive-v0-39))
- Emissive materials use SDR emissive textures + emissiveIntensityNits ([official docs](https://documentation.beamng.com/modding/file_formats/materials/))
- materialEmissiveScaling: {"on_max": 1} ([official docs](https://documentation.beamng.com/modding/vehicle/smooth_lighting/))
- v0.40: Physical Occupants introduced; v0.40.4 moved occupant definitions into frames/bodies instead of main JBeam so old mods stay compatible ([patch notes](https://beamng.com/game/news/patch/beamng-drive-v0-40-4) § Vehicles > Occupants)
- License plate sRGB fix in v0.40.4 ([patch notes](https://beamng.com/game/news/patch/beamng-drive-v0-40-4) § Vehicles; Modding)
- License plate normal strength reduced in v0.40.5 ([patch notes](https://beamng.com/game/news/patch/beamng-drive-v0-40-5) § Vehicles)
- v0.40: legacy 'show possibly broken mods' toggle removed from Mod Manager ([patch notes](https://beamng.com/game/news/patch/beamng-drive-v0-40) § User Interface)

<!-- beamgraph:sources:end -->

---

## Performance & Optimization Checklist

<!-- beamgraph:status:start -->
> [!success] Checked: 8 statements, last on 2026-12-12
> 4 confirmed, 4 corrected after the check. 1 of them measured in a game install. Details in **the list at the end**.
<!-- beamgraph:status:end -->

Checklist to run before release, to keep VRAM use, GPU draw calls and 2000 Hz physics CPU load low on players' PCs (BeamNG.drive runs on Windows and Linux).

See also: **Packing & Shipping a Mod**, **Mod Repository Submission & Rules** (no unused files, keep file size small).

## Textures and VRAM

- [ ] Single-channel maps (roughness, metallic, AO, opacity, clearcoat, height) are saved as 8-bit grayscale `*.data.png` or `*.dataR.png`, so they cook to BC4. An RGB `*.data.png` cooks to BC7 and uses 2 to 4× the VRAM; the official docs give both figures.
- [ ] All resolutions are power-of-two (`>= 16×16`), with no unnecessary 4K maps. Every resolution step multiplies VRAM by 4×.
- [ ] The release ZIP ships the cooked `.dds` files instead of the original `.png` files, while `main.materials.json` still references the `.png` paths.
- [ ] The base paint layer (`Stages[0]`) is unmasked, with masked details on Layer 2, so lower Texture Quality settings stay free of artifacts.

## JBeam and 2000 Hz physics CPU

- [ ] `deformationTriggerRatio` never leaks into non-damage beams. Reset it with `{"deformGroup": "", "deformationTriggerRatio": ""}` right after each damage block.
- [ ] No zero-length beams, unused orphan nodes, or overly stiff springs that cause micro-jitter.
- [ ] `pressureWheels` disables the expensive `triangleCollision` on standard street tires, and the assembled wheel uses `numRays: 16`. The docs ask for an even count from `10` to `20`. In the game's wheel builder an odd count only stops hubcaps from being generated, and official hub and brake parts carry odd values that are merged into the wheel.
- [ ] Multi-axle trailers disable unnecessary `selfCollision` and inner-dually `hubSide*TriangleCollision` flags.
- [ ] `vlua` logic lives in `updateGFX(dt)` unless it really needs to run on every physics step. The official Virtual Machines page says vehicle physics steps at 2000 Hz (`onPhysicsStep`). A controller's per-step hook is `update(dt)`; its `updateFixedStep(dt)` runs at 100 Hz (`BG-LUA-004`, measured in `controller.lua`).

## Levels and 3D geometry

- [ ] `TSStatic` buildings and props collide through a simplified collision hull. The docs list `collisionType: "Collision Mesh"` as the recommended setting; official files usually omit the field, which in game 0.40.6.0 uses the shape's collision meshes (`Colmesh-*`, an install observation, not a docs statement). Avoid `"Visible Mesh"`/`"Visible Mesh Final"` on detailed props, and use `"None"` for decoration.
- [ ] Repeated vegetation, rocks and scatter use the `Forest` system (`*.forest4.json`) instead of thousands of individual `TSStatic` entries.
- [ ] Detailed meshes include screen-size LODs inside the `.dae`. Official level meshes use the `_a<N>` suffix on LOD nodes (for example `_a1000`, `_a400`, `_a90`): measured on game 0.40.6.0, 7,360 node names in 4,855 level `.dae` files. The same files also contain `start01`, `detail<N>` and `nulldetail` nodes.
- [ ] Batching through the Static Shape Manager needs `dynamic: false` and no playing `ambient` animation. `playAmbient: true` on a shape with an `ambient` sequence takes it off the batched path (TSStatic docs).

<!-- beamgraph:sources:start -->

---

## Sources & verification status

Checked claim by claim on 2026-12-12: 4 partly right, 4 confirmed. Anything not listed here has not been checked yet. Full table: **Verification Ledger**.

**Partly right**

- RGB data.png -> BC7 is a 4x VRAM penalty ([official docs](https://documentation.beamng.com/modding/vehicle/vehicle-art/optimization/materials-and-meshes/)). **Correction:** State it as 2x to 4x and cite both pages; the fix (save grayscale or use *.dataR.png) is the same either way.
- Bundle cooked .dds in release ZIP while materials reference .png ([official docs](https://documentation.beamng.com/modding/materials/texture_cooker/)). **Correction:** Ship DDS instead of (not alongside) the PNGs.
- TSStatic uses collisionType 'Collision Mesh' (not 'Visible Mesh') ([official docs](https://documentation.beamng.com/modding/levels/level_classes/tsstatic/)). **Correction:** Collision Mesh is the docs' recommended setting; official levels omit the field (same effect if it is the default). Colmesh-1 naming needs a separate source.
- Non-animated TSStatic with playAmbient false is batched by the Static Shape Manager ([official docs](https://documentation.beamng.com/modding/levels/level_classes/tsstatic/)). **Correction:** Batching through the Static Shape Manager needs dynamic false and no playing ambient animation: playAmbient true on a shape with an ambient sequence makes the object process-enabled and takes it off the batched path.

**Confirmed**

- Grayscale *.data.png / *.dataR.png cook to BC4; RGB *.data.png cooks to BC7 ([official docs](https://documentation.beamng.com/modding/materials/texture_cooker/))
- Power-of-two, >=16x16; each resolution step multiplies VRAM by 4x; avoid unnecessary 4K ([official docs](https://documentation.beamng.com/modding/materials/texture_cooker/))
- LODs named _a400, _a200, _a50 inside the .dae (game install: content/levels/*.zip: node names in 4,855 .dae files). Measured: 7,360 node names end in _a<N> (e.g. _a1000, _a400, _a180, _a90). The same files also have start01, detail<N> and nulldetail nodes.
- Physics runs at 2000 Hz ([official docs](https://documentation.beamng.com/modding/programming/virtualmachines/) § Update rates)

<!-- beamgraph:sources:end -->

---

## What changed for modders (0.41.0.0)

<!-- beamgraph:status:start -->
> [!success] Checked: 3 statements, last on 2026-12-19
> 3 confirmed. 1 of them measured in a game install. Details in **the list at the end**.
<!-- beamgraph:status:end -->

BeamNG.drive 0.41 came out on 2026-12-15. For a mod that worked on 0.40.6.0, nothing in it requires a change: the release notes list no change to JBeam, Lua, materials, UI apps, file formats, mod loading or the user folder, and reading the installed game found none either. This page lists what was checked and the few things that did change.

## What the release notes say

The [0.41 release notes](https://beamng.com/game/news/patch/beamng-drive-v0-41/) add two vehicles (the Hirochi Starlander and a mobile car crusher trailer), a work-in-progress 4 km by 4 km map called North Cascades with six missions, a mission on Jungle Rock Island, and a telescoping mast superstructure for the Hirochi WL-40. Other items that sit close to modding:

- US-size license plates get a Washington design.
- Planar reflections are off by default, so players see water without them unless they turn the option back on. Water objects and their reflection fields are in **Water Objects (WaterPlane, WaterBlock & River)**.
- The coupler camera modifier only applies to real towing couplers.

There are no items about vehicle Lua, game Lua, shaders, UI modding, Flowgraph, file formats, the repository or the user folder.

## What the installed game shows

Measured by reading game 0.41.0.0 and comparing with the counts recorded for 0.40.6.0:

- 127 official vehicle folders instead of 125 (the two new vehicles), all read without a parse error.
- One more level archive.
- The rule checks give the same results as on 0.40.6.0: 27 of 33 hold, and the ones that do not hold are the same kinds.
- Official vehicles dropped most of their placeholder materials for glowMap keys. Collada material slots with no entry in a `materials.json` rose from 137 to about 1,400, nearly all of them glowMap key names. The game generates those materials itself, so this is not a problem in a mod; the linter now treats glowMap keys as defined. See **GlowMaps & Vehicle Lighting**.

## Checked in the game

These were loaded in 0.41.0.0 with **In-Game Test Harness (ingame_test.py)**. None of them depends on something that changed in 0.41, but they are the behaviour a mod meets on this version:

- The three walkthrough mods load as written.
- A `.pc` file that lists only some slots fills the others with each slot's own JBeam default, not with the default config. See **Vehicle Configs (.pc & info.json)**.
- A part's controller file is looked up in `vehicles/<model>/lua/controller/` and the game's controller folders, not in the part's subfolder. See **Vehicle Lua (vlua) & Electrics**.
- The log lines for 22 common mistakes are in **Why Is It Broken (Log Messages)**.
- The start option `-windowed` crashes 0.41 at startup.

## Checking the next version

`python scripts/game_update.py` repeats these checks for a new release: it re-reads the install, compares vehicles, parts, slot types, configs, controllers, electrics names and level classes with the previous version, reruns the rule checks, the linter on official vehicles, the walkthroughs and the broken-mod log collection, and writes a report with what is left to do by hand. The comparison needs a snapshot of the previous version's index, which the routine keeps in `_ref/snapshots/`. 0.40.6.0 was replaced on this machine before the routine existed, so this page compares recorded counts, not names.

<!-- beamgraph:sources:start -->

---

## Sources & verification status

Checked claim by claim on 2026-12-19: 3 confirmed. Anything not listed here has not been checked yet. Full table: **Verification Ledger**.

**Confirmed**

- The 0.41 release notes (2026-12-15) list no change to vehicle or game Lua, shaders, UI modding, file formats, mod loading, the repository or the user folder ([patch notes](https://beamng.com/game/news/patch/beamng-drive-v0-41/) § BeamNG.drive v0.41 patch notes)
- Planar reflections are disabled by default from 0.41 ([patch notes](https://beamng.com/game/news/patch/beamng-drive-v0-41/) § BeamNG.drive v0.41 patch notes, graphics)
- Game 0.41.0.0 has 127 official vehicle folders (125 in 0.40.6.0) and one more level archive, all read without a parse error, and the rule checks give the same results as on 0.40.6.0 (game install: sources/install-checks/0.40.6.0.json and 0.41.0.0.json; scripts/game_update.py run 2026-12-19). Measured: extract: 127 vehicles from 128 archives, 0 parse errors; verify-rules: 27 of 33 hold, the same kinds fail as on 0.40.6.0; levels: 22 archives against 21.

<!-- beamgraph:sources:end -->

---

## Why is it broken? (log messages)

<!-- beamgraph:status:start -->
> [!note] Not checked claim by claim
> No statement on this page has been checked against a source yet. See **Verification Ledger** for what has been.
<!-- beamgraph:status:end -->

Each section below is one common mistake. A mod with exactly that mistake was loaded in BeamNG.drive 0.41.0.0, and the lines are what the game wrote to `beamng.log` in the user folder. Search this page for a phrase from your own log.

Paths are shortened to `<user folder>`. Lines that a clean start without mods also has are left out. When a mistake produced no line at all, the section says so: some mistakes fail without a word, and those are the ones to check by hand.

This page is generated by `scripts/build_log_lookup.py` from `sources/log-messages/0.41.0.0.json`. `scripts/collect_log_messages.py` re-records it on a new game version.

## Control: a correct part (should log nothing)

No error or warning in the log. The config loaded and the part was fitted (802 nodes).

Fix: Nothing to fix. This is the control: a correct part, to show which lines a clean spawn has.

## Missing comma between two rows (JBeam allows it)

No error or warning in the log. The config loaded and the part was fitted (802 nodes).

Fix: Nothing to fix: JBeam allows a missing comma between two rows, and the part loads. A missing bracket is a real error; see the section on a missing closing bracket.

## Beam to a node that does not exist

The config loaded and the part was fitted (802 nodes).

```
W|GELua.jbeam.prepareLinksDestructive| link target not found: beams/5093 > nodes/nosuchnode id1:nil, id2:nil, partPath: /covet_mod/bgfault_v02 - DATA DISCARDED
```

Fix: Rename the node in the beam row to one that exists. List the car's nodes with `beamgraph.py query <model> nodes` or the node overlay (`Ctrl+B`).

## Flexbody names a mesh that no .dae contains

The config loaded and the part was fitted (802 nodes).

```
W|engine::VehicleResourceContainer::getTSMeshByName| Mesh 'bgfault_nomesh' not found
E|GELua.jbeam.pushToPhysics| unable to create flexmesh: bgfault_nomesh
```

Fix: The flexbody's mesh name must match an object name inside one of the vehicle's `.dae` files, letter for letter. Check the name in Blender or with `beamgraph.py query <model> meshes`.

## Part's slotType is one the vehicle does not offer

The config loaded but the part was not fitted (800 nodes).

```
E|GELua.slotSystem| Chosen part has wrong slot type. Required is nil provided by part bgfault_v04 is "covet_nosuchslot". Resetting to default
```

Fix: Use a `slotType` the car offers. `beamgraph.py query <model> slots` lists them.

## Config names a part that does not exist

The config loaded but the part was not fitted (800 nodes).

```
E|GELua.jbeam.fillSlots| slot "covet_mod" reset to default part "" as the wished part "bgfault_doesnotexist" was not found
```

Fix: Correct the part name in the `.pc` file, or make sure the mod that defines that part is installed.

## Part defines a node id the body already has

No error or warning in the log. The config loaded and the part was fitted (801 nodes).

Fix: Give every node in your part a name with your own prefix. Node names are shared across all parts of a vehicle.

## Config file is not valid JSON

The config did not load; the game spawned something else.

```
E|GELua.jsonDecode| unable to decode JSON: /vehicles/covet/bgfault_v07/bgfault_v07.pc
E|GELua.jsonDecode| JSON decoding error: JSON error (line 1, col 71): '' - Expected end character: '}'
E|GELua.core_vehicles.vehicles| invalid PC file, ignoring: /vehicles/covet/bgfault_v07/bgfault_v07.pc
E|GELua.jsonDecode| unable to decode JSON: vehicles/covet/bgfault_v07/bgfault_v07.pc
E|GELua.| Unable to recognize opt.config "vehicles/covet/bgfault_v07/bgfault_v07.pc" for vehicle "covet"
W|GELua.core_vehicle_partmgmt.| Unable to read json contents for configData file path: "vehicles/covet/bgfault_v07/bgfault_v07.pc"
W|GELua.core_vehicle_partmgmt.| Problems reading requested configuration: "vehicles/covet/bgfault_v07/bgfault_v07.pc"
W|GELua.core_vehicle_partmgmt.main| Supplied config file: "vehicles/covet/bgfault_v07/bgfault_v07.pc" not found. Using default config instead.
```

Fix: A `.pc` file is strict JSON: no comments and no trailing commas. Check it with any JSON validator.

## Vehicle controller file that does not exist

The config loaded and the part was fitted (802 nodes).

```
E|libbeamng.controller.init:33207| Can't load controller 'bgfault_noctrl' at '/controller/bgfault_noctrl.lua', further info below:
E|libbeamng.controller.init:33207| lua/common/luaCore.lua:23: module 'controller/bgfault_noctrl' not found:
E|libbeamng.controller.init:33207| no field package.preload['controller/bgfault_noctrl']
E|libbeamng.controller.init:33207| no file '/vehicles/covet//lua/controller/bgfault_noctrl.lua'
E|libbeamng.controller.init:33207| no file 'lua/common/extensions/controller/bgfault_noctrl.lua'
E|libbeamng.controller.init:33207| no file 'lua/vehicle/extensions/controller/bgfault_noctrl.lua'
E|libbeamng.controller.init:33207| no file 'lua/vehicle/controller/bgfault_noctrl.lua'
E|libbeamng.controller.init:33207| no file 'controller/bgfault_noctrl.lua'
```

The log has 26 more lines for this mistake (a dump of the Lua data involved, or more search paths).

Fix: Put the controller in `vehicles/<model>/lua/controller/<name>.lua` and write `<name>` without `.lua` in the part's `controller` row. The log lists every place the game looked.

## Vehicle controller that raises a Lua error when it starts

The config loaded and the part was fitted (802 nodes).

```
E|libbeamng.controller.init:33207| Can't load controller 'bgfault_badctrl' at '/controller/bgfault_badctrl.lua', further info below:
E|libbeamng.controller.init:33207| /vehicles/covet//lua/controller/bgfault_badctrl.lua:4: attempt to index local 'x' (a nil value)
E|libbeamng.controller.init:33207| (2) Lua global 'initSystems' at file 'lua/vehicle/main.lua:158'
E|libbeamng.controller.init:33207| (3) Lua function 'init' at file 'lua/vehicle/main.lua:315' (best guess)
E|libbeamng.controller.init:33207| --------------- << END <<
E|libbeamng.controller.init:33207| =============== Stack Traceback >> START >>
E|libbeamng.controller.init:33207| (1) Lua field 'init' at file 'lua/vehicle/controller.lua:528'
```

The log has 22 more lines for this mistake (a dump of the Lua data involved, or more search paths).

Fix: Read the Lua error line: it names the file and line number. Fix the error and reload with `Ctrl+R`.

## Beam with the same node at both ends

The config loaded and the part was fitted (802 nodes).

```
E|libbeamng.jbeam.pushToPhysics:33207| beam has same node at both ends v101l and v101l, beam details are:
```

The log has 22 more lines for this mistake (a dump of the Lua data involved, or more search paths).

Fix: Remove the beam, or point one end at a different node.

## Two nodes at the same position joined by a beam (zero length)

The config loaded and the part was fitted (802 nodes).

```
W|libbeamng.jbeam.pushToPhysics:33207| zero size beam between nodes v111l and v111r, beam details are:
```

The log has 22 more lines for this mistake (a dump of the Lua data involved, or more search paths).

Fix: Move one of the two nodes. A beam needs a length above zero.

## JBeam syntax error (a closing bracket is missing)

The config loaded but the part was not fitted (800 nodes).

```
E|GELua.jsonDecode| unable to decode JSON: /vehicles/covet/bgfault_v13/bgfault_v13.jbeam
E|GELua.jsonDecode| JSON decoding error: JSON error (line 11, col 12): ': [' - Invalid comment
E|GELua.jbeam.parseFile| unable to read file: /vehicles/covet/bgfault_v13/bgfault_v13.jbeam
E|GELua.jbeam.fillSlots| slot "covet_mod" reset to default part "" as the wished part "bgfault_v13" was not found
```

Fix: Run `lint_mod.py` or open the file in an editor that shows JSON errors, and close the bracket the message points to.

## GE Lua extension with a syntax error, loaded by modScript.lua

```
E|GELua.| Unable to load extension 'bgfault/broken':
E|GELua.extensions| extension unavailable: "bgfault_broken" at location: "bgfault/broken"
```

Fix: The extension file has a Lua syntax error. An editor with Lua support marks it. Fix it and reload Lua with `Ctrl+L`.

## modScript.lua loads an extension that does not exist

```
E|GELua.extensions| extension unavailable: "bgfault_missing" at location: "bgfault/missing"
```

Fix: The name in `extensions.load` must match the file path under `lua/ge/extensions/`, with `_` in place of `/`.

## modScript.lua loads an extension without setExtensionUnloadMode

```
W|GELua.core_modmanager.initDB.modScript| Please make sure to call setExtensionUnloadMode("bgfault_nomode", "manual") to have this extension loaded properly. Script: /scripts/bgfault_g03/modScript.lua
```

Fix: Call `setExtensionUnloadMode("<name>", "manual")` before `extensions.load("<name>")` in `modScript.lua`, or the extension may be unloaded again.

## GE Lua extension that raises an error when it loads

```
E|GELua.core_modmanager.initDB.modScript| '[string "lua/ge/extensions/bgfault/raises.lua"]:2: bgfault raises on purpose'
```

Fix: Read the error and stack trace, fix the code in the named function and reload Lua with `Ctrl+L`.

## HUD app whose app.json is not valid JSON

No error or warning in the log.

Fix: `app.json` is strict JSON. Check it with a JSON validator.

## Translation file not named *.translation.json

No error or warning in the log.

Fix: Translation files must end in `.translation.json` and sit in `locales/`. See **Translations & Locales for Mods**.

## Translation file that is not valid JSON

No error or warning in the log.

Fix: Translation files are strict JSON. Check it with a JSON validator.

## Level info.json that is not valid JSON

```
E|GELua.core_levels.| No entry point for level found: /levels/bgfault_level. Ignoring level.
```

Fix: A level's `info.json` is strict JSON. Check it with a JSON validator.

## Vehicle info.json that is not valid JSON (new config's info file)

No error or warning in the log.

Fix: A config's `info_<name>.json` is strict JSON. Check it with a JSON validator.

---


# Section: 07 - Golden Starters

## Golden Starters Index

<!-- beamgraph:status:start -->
> [!success] Checked: 3 statements, last on 2026-12-19
> 3 confirmed. 3 of them measured in a game install. Details in **the list at the end**.
<!-- beamgraph:status:end -->

Minimal starter files to copy into a new mod. The starter files are MIT-licensed, so you can use them in any mod, open or closed; this note and the other notes are CC BY-SA 4.0. Every starter here was loaded in game 0.41.0.0 on 2026-12-19; `scripts/test_ingame_all.py` runs all of the tests in one game start. The UI, script and translation starters had been loaded in 0.40.6.0 before, and `scripts/test_ui_starters_ingame.py` loads them again on 0.41 together with the license plate starters. The vehicle part, materials, vehicle Lua and config starters were loaded in game 0.41.0.0 on 2026-12-19 by `scripts/test_starters_ingame.py`, put on the Ibishu Covet with only the slot type and model changed. The level snippets were loaded as a small level the same day by `scripts/test_level_starter_ingame.py`, after they were rewritten to the folder layout official levels use. The Flowgraph mission starter was written by the game itself and started as a mission by `scripts/test_flowgraph_starter_ingame.py`. That plate test found that the template's `{d}` token had no `charsets` entry, so the game would have printed the braces on the plate. The template now defines `d`.

That test found that the part starter's first node names (`h1rr`, `h1r` and so on) were also the Covet's own hood node names, so the starter silently replaced the Covet's nodes instead of adding its own. The names now start with `mycar_`. Give every node in your part a prefix of your own for the same reason; the game does not warn about a duplicate node name.

## Vehicle starters (in `07 - Golden Starters/`)

- `Starter - Minimal Vehicle Part.jbeam`: `slots2`, `flexbodies`, and scoped `nodes`/`beams`/`triangles` with correct scope resets (**JBeam Anatomy & Slots**).
- `Starter - PBR 1.5 Paint & Lights.materials.json`: 2-layer paint with an unmasked base, `metallicFactor: 1`/`clearCoatFactor: 1`, and a pair of v0.39+ light materials using `emissiveIntensityNits` (**main.materials.json (PBR 1.5)**).
- `Starter - Vehicle Lua Electrics.lua`: a safe `vlua` module with `onInit`/`onReset`/`updateGFX` (the hooks the game calls for files in `vehicles/<name>/lua/`) that publishes custom `electrics.values` (**Vehicle Lua (vlua) & Electrics**).
- `Starter - Vehicle Config.pc`: a Format 2 `.pc` configuration with `parts`, `$vars` and the 3-slot `paints` (**Vehicle Configs (.pc & info.json)**). Its tire pressures (30) are psi: each `$var` must fall inside the range your vehicle's `variables` section defines.
- `Starter - Skia License Plate.sktemplate.json` and `Starter - License Plate Part.jbeam`: a `version: 3` Skia plate template and its `licenseplate_design_2_1` part (**Skins, Dynamic Decals & License Plates**). Tested in game 0.41.0.0 on the Covet, whose main part has the `licenseplate_design_2_1` slot: with the part in `vehicles/common/` the car uses the template, and a newly spawned car gets plate text such as `AAA-8668`. The template names a background picture (`my_custom_plate_bg_d.png`, 512 × 256 for the `30-15` format) that you draw yourself.

## UI, script and translation starters

- `Starter - Vue HUD App/` (`app.json`, `app.vue`, `app.png`): a digital speed and gear readout that reads the `electrics` stream through `useStreams`, as the official Vue HUD apps do on 0.40.6. Tested in game: it appears under Dashboard and shows live speed and gear (0.40.6.0); on 0.41.0.0 it is in the game's app list under Dashboard. Copy the folder to `ui/modules/apps/<YourAppName>/` (**HUD Apps (UI Apps) - Structure & app.json**).
- `Starter - Vue UI Mod.vue`: a button mounted in the `mainmenu.top` slot. Tested in game: it shows at the top of the main menu and counts clicks (0.40.6.0); on 0.41.0.0 the game finds it as a Vue mod (**Vue UI Mods (game README, 0.40.6)**).
- `Starter - GE Lua Extension.lua`: the `local M = {}` module pattern with `onExtensionLoaded`, `onUpdate`, a throttled `guihooks.trigger` and a call into vehicle Lua. Tested in game: it loads and logs "loaded" (0.40.6.0); on 0.41.0.0 the modScript starter loaded it at startup (**Lua Extensions & Script Mods**, **Cross-VM Messaging (GELUA, VLUA & UI)**).
- `Starter - modScript.lua`: loads the extension at startup from `scripts/<your_mod>/modScript.lua`, with `setExtensionUnloadMode` before `extensions.load` as the game expects. Tested in game 0.40.6.0 and 0.41.0.0.
- `Starter - Flowgraph Mission/` (`info.json`, `flowgraph.flow.json`): a Flowgraph mission for gridmap_v2 whose graph writes one line to the log when the mission starts. The project file was created and saved by the game's own Flowgraph code, then trimmed of the date and editor history. Tested in game 0.41.0.0: the mission is listed, its Flowgraph file loads, and starting the mission runs the graph. Copy the folder to `gameplay/missions/<level>/flowgraph/<mission_name>/` and change the level and position in `startTrigger` (**Missions & Legacy Scenarios**, **Flowgraph Files & Editor (.flow.json)**).
- `Starter - Translation en-US.json`: flat keys with a mod prefix and a `{{placeholder}}`. Ship it as `locales/translations/en-US/<yourmod>.translation.json` (the game ignores files that do not end in `.translation.json`), with the same file name in every other language folder. Tested in game: it loads without errors, and on 0.41.0.0 its keys resolve in GE Lua, the placeholder through `core_locales.contextTranslate` (**Translations & Locales for Mods**).

`scripts/test_beamgraph.py` lints all starters.

## Level starters

- **Starter - Level Snippets**: line-delimited `items.level.json`, 8-value `MeshRoad`, `map.json` and `*.forest4.json` blocks to copy.

<!-- beamgraph:sources:start -->

---

## Sources & verification status

Checked claim by claim on 2026-12-19: 3 confirmed. Anything not listed here has not been checked yet. Full table: **Verification Ledger**.

**Confirmed**

- The vehicle part, materials, vehicle Lua and config starters load in game 0.41.0.0 on the Covet with only slotType and model changed (game install: scripts/test_starters_ingame.py, covet, game 0.41.0.0, 2026-12-19). Measured: Part my_car_hood_std fitted in covet_mod, 805 nodes against 796 (its 9 nodes); electrics myShiftLight and myActiveAero present; materials my_car_main, my_car_lights, my_car_lights_on loaded; config starter loaded with its tire pressure variables. Only log lines: the placeholder mesh my_car_hood not found. Before the node names were prefixed, the part reused 9 Covet node names and the count stayed at 796.
- The Flowgraph mission starter is listed, loads and runs in game 0.41.0.0 (game install: scripts/test_flowgraph_starter_ingame.py, gridmap_v2, game 0.41.0.0, 2026-12-19). Measured: Mission listed, type flowgraph, fgPath its flowgraph.flow.json, loadManager ok (5 nodes); after startInstant it was the foreground mission with its manager running. Run on its own, the log showed 'my flowgraph started' once the game closed.
- The Vue HUD app, Vue UI mod, GE Lua extension, modScript, translation and license plate starters load in game 0.41.0.0 (game install: scripts/test_ui_starters_ingame.py, covet on gridmap_v2, game 0.41.0.0, 2026-12-19). Measured: In one game start: the HUD app was in ui_apps.getUIAppsData() under Dashboard, ui_uiMods.getVueMods() listed the Vue mod, extensions.isExtensionLoaded('myhandle_hello') was true after the modScript ran, the translation keys resolved, and the Covet used the plate template. No log line named the mod.

<!-- beamgraph:sources:end -->

---

## Starter - Level Snippets

<!-- beamgraph:status:start -->
> [!success] Checked: 11 statements, last on 2026-12-19
> 10 confirmed, 1 corrected after the check. 7 of them measured in a game install. Details in **the list at the end**.
<!-- beamgraph:status:end -->

Templates to copy for level files. They follow BeamNG's line-delimited JSON and the folder layout of official levels. Replace `my_map` with your level's folder name. These snippets were loaded in game 0.41.0.0 as a small level; see the last section.

## 1. The scene tree: one file per group

Every line in an `items.level.json` file is one object, and every object except `MissionGroup` names its group in `__parent`. A `SimGroup` line makes the game load the file of the same name one folder down, so each group needs its own folder and file. Never wrap a file in `[...]`.

`levels/my_map/main/items.level.json`:
```json
{"name":"MissionGroup","class":"SimGroup","enabled":"1"}
```

`levels/my_map/main/MissionGroup/items.level.json`:
```json
{"name":"PlayerDropPoints","class":"SimGroup","__parent":"MissionGroup","enabled":"1"}
{"name":"Level_objects","class":"SimGroup","__parent":"MissionGroup"}
```

`levels/my_map/main/MissionGroup/PlayerDropPoints/items.level.json`:
```json
{"name":"spawn_default","class":"SpawnSphere","__parent":"PlayerDropPoints","dataBlock":"SpawnSphereMarker","position":[0,0,100.5],"rotationMatrix":[1,0,0,0,1,0,0,0,1],"radius":5}
```

`levels/my_map/main/MissionGroup/Level_objects/items.level.json`:
```json
{"name":"theLevelInfo","class":"LevelInfo","__parent":"Level_objects","canvasClearColor":"black","visibleDistance":2000,"globalEnviromentMap":"BNG_Sky_02_cubemap"}
{"name":"theForest","class":"Forest","__parent":"Level_objects","lodReflectScalar":2}
{"name":"garage_01","class":"TSStatic","__parent":"Level_objects","position":[14,22,100],"rotationMatrix":[1,0,0,0,1,0,0,0,1],"scale":[1,1,1],"shapeName":"/levels/my_map/art/shapes/garage_01.dae"}
```

Without `__parent`, the game still creates the object but logs an error for each one ("object has no parent, putting it into MissionGroup"). A `SpawnSphere` without `dataBlock` logs "no datablock on shape"; every official spawn sphere uses `SpawnSphereMarker`. A `LevelInfo` without `globalEnviromentMap` (spelled that way) logs an error when a vehicle spawns and falls back to `BNG_Sky_02_cubemap`. Name `spawn_default` in `info.json` as `defaultSpawnPointName`; see **Level Folder Anatomy & info.json**.

The `TSStatic` line leaves out `collisionType`, as most official `TSStatic` objects do. Where official level and prefab files in game 0.40.6.0 set it, the value is `Visible Mesh Final` or `None` (**What Official Content Uses (game 0.40.6.0)**). Leaving it out presumably gives the default collision mesh. The docs list `"Collision Mesh"` as the recommended setting and it is fine to write it; official level files simply never do.

Object names share one namespace with material names. A `GroundPlane` and a material both called `my_ground` clash, and the object is not created.

## 2. `MeshRoad` object with 8 values per node (one line in a group's file)
```json
{"name":"bridge_deck_01","class":"MeshRoad","__parent":"Level_objects","topMaterial":"road_asphalt","bottomMaterial":"road_concrete","sideMaterial":"road_concrete","textureLength":8,"breakAngle":3,"widthSubdivisions":2,"nodes":[[0,0,105,8,0.6,0,0,1],[40,0,105,8,0.6,0,0,1],[80,5,106,8,0.6,0,0,1]]}
```

No official level in 0.40.6.0 or 0.41.0.0 contains a `MeshRoad`; see **DecalRoad vs MeshRoad**. Define the three materials in your level, or use material names your level already has.

## 3. Manual AI segment (`levels/my_map/map.json`)
```json
{
  "segments": {
    "bridge_deck_01_ai": {
      "nodes": ["bridge_wp_1", "bridge_wp_2"],
      "drivability": 1,
      "autoJunction": false
    }
  }
}
```

The segment's nodes are waypoint objects in the scene tree; the radius is the waypoint's scale:
```json
{"name":"bridge_wp_1","class":"BeamNGWaypoint","__parent":"Level_objects","position":[0,0,105],"scale":[8,8,8]}
{"name":"bridge_wp_2","class":"BeamNGWaypoint","__parent":"Level_objects","position":[40,0,105],"scale":[8,8,8]}
```

## 4. Placed forest instances (`levels/my_map/forest/pine_large.forest4.json`)
```json
{"ctxid":0,"type":"pine_large","pos":[25.4,-18.2,100.1],"rotationMatrix":[1,0,0,0,1,0,0,0,1],"scale":1.0}
{"ctxid":0,"type":"pine_large","pos":[31.0,-24.6,100.4],"rotationMatrix":[0,-1,0,1,0,0,0,0,1],"scale":0.88}
```

`type` must name a forest item defined in the level, or the game skips the line ("unable to find forest data block"). Official levels define their items in `levels/<name>/art/forest/managedItemData.json`:
```json
{
  "pine_large": {
    "name": "pine_large",
    "internalName": "pine_large",
    "class": "TSForestItemData",
    "shapeFile": "/levels/my_map/art/shapes/trees/pine_large.dae",
    "mass": 30,
    "rigidity": 50,
    "windScale": 0.4
  }
}
```

## Loaded in game 0.41.0.0

`scripts/test_level_starter_ingame.py` builds a level from the code blocks on this page, with a shared game shape in place of the garage and tree models and a `GroundPlane` as the floor, starts it and spawns a Covet. On 2026-12-19 every object above existed, the car stood at `spawn_default`, both waypoints were in the AI road map and both forest instances were placed. The only log lines were warnings that the level has no license plate design of its own, which the game handles by using the default one.

The earlier version of these snippets put every object in one `main/items.level.json` without `__parent`, a `SpawnSphere` without `dataBlock` and forest lines without a defined item. In the game that level never finished loading.

<!-- beamgraph:sources:start -->

---

## Sources & verification status

Checked claim by claim on 2026-12-12: 1 contradicted, 10 confirmed. Anything not listed here has not been checked yet. Full table: **Verification Ledger**.

**Contradicted**

- Starter SpawnSphere / TSStatic lines include rotationMatrix, collisionType 'Collision Mesh' ([official docs](https://documentation.beamng.com/modding/levels/level_formats/items/) § Examples). **Correction:** The starter snippets no longer set collisionType. Official levels never write 'Collision Mesh' (it is presumably the default); only 'Visible Mesh Final' or 'None' appear. Writing 'Collision Mesh', the docs' recommended value, is fine too.

**Confirmed**

- Forest object line uses lodReflectScalar (example value 2) ([official docs](https://documentation.beamng.com/modding/levels/level_classes/forest/) § Fields)
- Starter MeshRoad line keys topMaterial/bottomMaterial/sideMaterial/textureLength/breakAngle/widthSubdivisions/nodes(8) ([official docs](https://documentation.beamng.com/modding/levels/level_classes/meshroad/) § Fields)
- Starter map.json segment with drivability 1 and autoJunction false ([official docs](https://documentation.beamng.com/modding/levels/level_formats/map/) § Segment fields)
- An items.level.json object without __parent is still created, and the game logs an error for it (game install: scripts/test_level_starter_ingame.py, level bgstarter_map, game 0.41.0.0, 2026-12-19). Measured: Log: engine::Sim::createObject 'object has no parent, putting it into MissionGroup' once per object without __parent.
- A SimGroup line makes the game load items.level.json from the folder of the same name one level down (game install: scripts/test_level_starter_ingame.py, level bgstarter_map, game 0.41.0.0, 2026-12-19). Measured: With SimGroups Environment and Buildings in main/items.level.json the log shows 'Unable to deserialize file /levels/bgstarter_map/main/Buildings/items.level.json: Path not found'.
- A SpawnSphere without dataBlock logs an error; official spawn spheres use SpawnSphereMarker (game install: scripts/test_level_starter_ingame.py, level bgstarter_map, game 0.41.0.0, 2026-12-19). Measured: Log: 'ShapeBase::onAdd - no datablock on shape ... SpawnSphere (spawn_default)'. Official levels: dataBlock set on all 111 SpawnSphere objects, value SpawnSphereMarker in those read.
- A forest4 line whose type names no TSForestItemData defined in the level is skipped (game install: scripts/test_level_starter_ingame.py, level bgstarter_map, game 0.41.0.0, 2026-12-19). Measured: Log: 'unable to find forest data block: pine_large, ignored'. With a TSForestItemData pine_large in art/forest/managedItemData.json both instances were placed (getItems returned 2).
- An object and a material with the same name clash and the object is not created (game install: scripts/test_level_starter_ingame.py, level bgstarter_map, game 0.41.0.0, 2026-12-19). Measured: Log: 'There is another object in /levels/bgstarter_map/main.materials.json with either an identical name bgstarter_ground ... expected classname: GroundPlane'.
- BeamNGWaypoint objects named in a map.json segment appear as nodes in the AI road map (game install: scripts/test_level_starter_ingame.py, level bgstarter_map, game 0.41.0.0, 2026-12-19). Measured: map.getMap().nodes had bridge_wp_1 and bridge_wp_2 after loading.
- A LevelInfo without globalEnviromentMap logs an error when a vehicle spawns and falls back to BNG_Sky_02_cubemap (game install: scripts/test_level_starter_ingame.py, level bgstarter_map, game 0.41.0.0, 2026-12-19). Measured: Log: 'LevelInfo dont have defined globalEnviromentMap for vehicle's static reflections' then 'Using $defaultLevelEnviromentMap: BNG_Sky_02_cubemap'.

<!-- beamgraph:sources:end -->

---


# Section: 08 - QA & Dogfood Test Report

## Agent Evaluation (2026-12-14)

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

---

## Agent Evaluation (2026-12-19)

<!-- beamgraph:status:start -->
> [!success] Checked: 1 statement, last on 2026-12-19
> 1 confirmed. 1 of them measured in a game install. Details in **the list at the end**.
<!-- beamgraph:status:end -->

The second test of whether BeamGraph helps an AI coding agent. The first one (**Agent Evaluation (2026-12-14)**) used tasks an agent could solve from the web, and every result was checked on file contents only. This one uses tasks that depend on the installed game, and every result is loaded in BeamNG.drive 0.41.0.0 and checked there. BeamGraph again made no measurable difference: both arms solved every task in both rounds.

## Tasks

Five tasks in `eval/TASKS-install.md`, each one a small mod:

- I01: a Bastion config that is the default config with the 6-speed sequential gearbox.
- I02: a 20 kg ballast part for the Vivace in the slot the car offers for add-ons, plus a config with it fitted.
- I03: a HUD app that shows engine oil temperature in °C.
- I04: repair a broken Covet roof box (`eval/input/i04/`) that uses a slot type the Covet does not have and beams to nodes that do not exist.
- I05: a Covet config with 28 psi front and 32 psi rear tire pressure.

## Scoring

`eval/score_install.py` loads every mod in the game with **In-Game Test Harness (ingame_test.py)** and compares the spawned vehicle with a baseline of the stock vehicle (`eval/baseline-0.41.json`). It checks 23 things, for example that the sequential gearbox is the active part, that the ballast adds 19.5 to 20.5 kg, that every other slot matches the default config, that the tire pressure variables have the asked values, and that the log has no errors or warnings naming the mod. A reference solution scores 23 of 23.

Writing the reference solution found a real trap. A `.pc` file whose `parts` map lists only some slots does not start from the default config: every slot it leaves out gets that slot's own default from the JBeam files. A Covet config with an empty parts map differed from the `DXi_M` default in 17 slots. The first reference solution scored 18 of 23 because of this. The finding is now in **Vehicle Configs (.pc & info.json)** and in rule BG-CFG-003.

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

Checked claim by claim on 2026-12-19: 1 confirmed. Anything not listed here has not been checked yet. Full table: **Verification Ledger**.

**Confirmed**

- The bolt-on ballast part a fresh agent wrote for the Covet's covet_mod slot (2026-12-14) loads in game 0.41.0.0 and adds 2 nodes, 21 beams and 30.0 kg (game install: in-game test (scripts/ingame_test.py), covet, game 0.41.0.0). Measured: With the part: 802 nodes, 4,846 beams, 1,049.47 kg; without: 800 nodes, 4,825 beams, 1,019.47 kg; no error or warning about the part in the log.

<!-- beamgraph:sources:end -->

---

## Case Study: Linting a Published Add-On Mod

BeamGraph's linter was first written against a self-contained example kart. This is its first run on a real, published add-on mod: Pillar Pod Digital Gauges by likeBloodMoon (commit `cc94e11`, 2026-12-13), checked against the index of game 0.40.6.0. The results below are from the linter as of 2026-12-13. Checks for electrics names and for the base vehicle's mesh names were added afterwards (see **Local Vehicle Data (beamgraph CLI)**), so the two mesh warnings and the missed electrics fault would come out differently today; the fault-injection table has not been re-run since.

## The mod

| | |
| :--- | :--- |
| Type | Add-on parts for two official cars (`vehicles/covet/`, `vehicles/bx/`) with shared assets in `vehicles/common/pillar_pod_gauges/` |
| JBeam | 55 parts, 754 flexbody rows, no nodes or beams of its own |
| Uses from the base cars | Node groups, reference nodes for `triggers2`, slot types, two interior meshes |
| Also ships | 3 vehicle controllers (Lua), HTML screens, materials, an interaction map, a UI app |

A mod like this defines almost nothing it refers to, which the old linter could not handle.

## Result

| Run | Errors | Warnings |
| :--- | ---: | ---: |
| With the index (`_ref/` built from the install) | 0 | 2 |
| Without the index | 0 | 20, including one line saying that 288 references could not be verified |

The two warnings with the index:

1. No pre-cooked `.dds` files. BeamNG's own note asks mods to ship the cooked DDS files.
2. Two mesh names are not in the mod's `.dae` (`covet_grp_dash_instrumentpanel` and its right-hand-drive twin). They are the base car's own meshes, which the linter cannot see yet.

Apart from these, the mod is clean: every slot type it targets is offered by the base cars, every node and node group it uses exists there, no part name collides with an official part, and every controller, HTML file, material and variable it names exists.

## Would it have caught mistakes?

A clean result is only useful if the linter also notices faults. Sixteen single faults were injected into a copy of the mod, one at a time:

| Injected fault | Result |
| :--- | :--- |
| Misspelt reference node in `triggers2` | Error |
| `slotType` that no slot accepts | Error |
| Slot default part that does not exist | Error |
| Controller file that does not exist | Error |
| `htmlPath` to a missing file | Error |
| Part named like an official part | Error |
| Broken JBeam syntax | Error |
| `triggerEventLinks2` pointing at a missing trigger | Error |
| Misspelt node group in a flexbody | Warning |
| Misspelt mesh name in a flexbody | Warning (counted in the mesh summary) |
| Screen material that does not exist | Warning |
| Use of an undefined `$variable` | Warning |
| `actionsEnabled` naming an action that does not exist | Warning |
| Material texture path to a missing file | Warning |
| Misspelt electrics name (the exact injected spelling is not in this report; `turboBoost`, named here before, is a real electrics value) | Missed |
| Lua syntax error in a controller | Missed |

The linter noticed 14 of the 16: 8 as errors and 6 as warnings. The two misses are outside what a static JBeam check can see today.

## What the linter learned from this mod

None of these checks existed before this run. Each was added because this mod needed it:

- Meshes, materials, parts and variables shared between folders of the same mod
- `slotType` must be accepted by a slot of the base vehicle, `vehicles/common` or the mod
- A part must not reuse the name of an official part
- Slot default parts must exist
- `controller` rows must name a module the game or the mod ships
- `local://local/...` paths must point to a file in the mod
- `@material` names must exist
- `$variables` must be defined
- `actionsEnabled` ids are compared with the mod's interaction maps

Re-running all 125 official vehicle folders with the new checks gave 12 errors in 7 folders on 2026-12-13. Six were unresolved node references, and six were official parts that list a controller file the game does not ship. After the warning review on 2026-12-14 the same run gave 10 error lines (**Linter Findings on Official Content (game 0.40.6.0)**).

## An agent extends the mod (2026-12-19)

A second test asked whether BeamGraph is enough to change this mod as well as check it. An agent got a copy of the mod and could use only the BeamGraph notes, the agent pack, `beamgraph.py query` and the linter. It could not read the game install, the user folder or the internet. The task was a new option for the left pod: a speedometer in km/h, in the style of the existing "Automatic Mounting" parts, plus a `.pc` a tester can spawn.

What it made:

| File | Change |
| :--- | :--- |
| `vehicles/covet/covet_pillar_pod_gauges.jbeam` | New part `covet_dbg_boost_speedo_auto`, copied from the black tachometer part, with title "SPEED", a 0 to 240 km/h scale and a new slider for the scale end |
| `vehicles/common/pillar_pod_gauges/screen.html` | About six lines for a new `source: "speed"` that reads the `wheelspeed` electrics value (m/s) and shows km/h. The page has a fixed list of sources, so no existing setting could show speed |
| `vehicles/covet/bg_agent_speedo.pc` | The Covet's full default config with the pods and the new part |

The linter gave the same result before and after the change: no errors, and only warnings the mod already had. Loaded in game 0.41.0.0 with `scripts/ingame_test.py`, the car spawned from the new `.pc` with the new part fitted, the `dbgGauge` controller and the mod's `dbgAmbient` module loaded, `wheelspeed` was in the car's electrics, and the log had no lines from the mod. The run did not show the screen from the driver's seat, so it does not prove the digits read correctly while driving.

The agent reported four gaps; two are fixed:

- The official Covet default config lists three slots that are not in the 0.41 slot tree. Copying it, as the walkthrough says, made the linter warn. `query <model> config` now names such keys, and Walkthrough 1 explains them.
- The `AGENTS.md` title still said v1.5.0-beta. The title no longer carries a version.
- `query electrics` lists names without units, so the agent found the m/s unit for `wheelspeed` only by searching the notes. Still open.
- The dashboard screens note does not say whether `displayData` can rename or scale an electrics value, which might have avoided the HTML change. Still open; the official docs do not say either.

## Limits

- The linter run is static. The agent test loaded a changed copy of the mod in game, but no run has read the screens from the driver's seat.
- At the time of this run, electrics names, Lua code and HTML were not checked. Electrics names are checked now (as warnings); Lua code and HTML still are not.
- At the time of this run, base-vehicle mesh names were not in the index, so a misspelt mesh was only a warning. The index holds them now.
- One mod is one data point. Mods with their own nodes and beams exercise other checks.

---

## Dogfood Mod Audit (`beamgraph_kart.zip`)

We wanted to know whether BeamGraph (originally v1.2.0) and `agent-pack/` can guide an AI agent to produce a clean BeamNG.drive vehicle mod from scratch. To test it, we generated a complete drop-in vehicle mod (`examples/beamgraph_kart.zip`) strictly from BeamGraph's rules and audited it with `scripts/lint_mod.py` plus a physics/geometry checker. The zip is a source example for `mods/unpacked/` use: it holds the source `.png` textures and no cooked `.dds`, so do not upload it as it is. A release zip ships the cooked DDS files instead (see **Texture Suffixes & DDS Cooking**). Its emissive maps use `.color.png`, as official content does.

## Bugs caught and fixed during the test loop

1. Vault catch, later reversed (`instanceDiffuse: true`): v1.1.0 added a rule that `colorPaletteMap` stages require `"instanceDiffuse": true`. The v1.4.0 source check found that the official Materials v1.5 page applies instance colour only to layers without a palette map, so the rule and its linter error were removed.
2. Vault catch (`vehicleController`): the docs ask every vehicle or prop to declare `vehicleController` (or `dummy` for props) inside `"controller"`. The later 0.40.6.0 install check narrowed this: the game adds `dummy` by itself when nothing is declared, and official vehicles declare `vehicleController` when they have a combustion engine or a gearbox. This led to **Slidenodes, Rails & Controllers** and a linter check.
3. Mod catch (`triggers2` local vs. global offset): pass 1 put global coordinates in the positional `baseTranslation`, which is relative to `idRef:`. Fixed to `"baseTranslationGlobal"` and documented in **Triggers2 & Interaction Maps**.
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
| `info.json` and `info_base.json` still use `default_color` and a `colors` list | Legacy keys; the 0.37 paint system uses `paints` and `defaultPaintName1` to `defaultPaintName3` (**Vehicle Configs (.pc & info.json)**) | Open |
| The spring/mass stability figure is a heuristic, not an official limit | The ratio above is informative only | Compare with vanilla cars via `beamgraph.py verify-rules` |

---


# Section: 09 - Sources & Verification

## How the Game Loads JBeam

What the game's own Lua does with your JBeam, read from the `lua/` folder of BeamNG.drive 0.40.6.0. BeamNG's `NOTE_FOR_MODDERS.md` says the game folder is the best documentation and that a function you cannot find in `lua/` does not exist. Below is where each behaviour lives, so you can read it yourself. Nothing is copied from those files. Paths are relative to the game folder.

## Where the code is

| What | File or folder |
| :--- | :--- |
| Loader entry point and stage order | `lua/common/jbeam/loader.lua` |
| Reading `.jbeam` files, part lookup | `lua/common/jbeam/io.lua` |
| Slots (`slots`, `slots2`, `coreSlot`, allow/deny) | `lua/common/jbeam/slotSystem.lua` |
| `$variables`, `$=` expressions, `$components` | `lua/common/jbeam/variables.lua`, `expressionParser.lua` |
| Table headers and modifier rows | `lua/common/jbeam/tableSchema.lua` |
| Resolving node names in beams, triangles and other tables | `lua/common/jbeam/links.lua` |
| Node groups | `lua/common/jbeam/groups.lua` |
| Wheels | `lua/common/jbeam/sections/wheels.lua`, `sections/wheelTypes/` |
| Nodes and beams | `lua/common/jbeam/sections/nodeBeam.lua` |
| Cameras, meshes, paints, license plates and skins, occupants | other files in `lua/common/jbeam/sections/` |
| Controllers | `lua/vehicle/controller.lua`, `lua/vehicle/controller/` |
| Powertrain devices (31 modules) | `lua/vehicle/powertrain/` |
| Energy storage (4 modules) | `lua/vehicle/energyStorage/` |
| Electrics values | `lua/vehicle/electrics.lua` |

## Order of loading

According to `loader.lua`, a vehicle goes through these steps:

1. Find parts. All JBeam files of the vehicle's folders are read and the slot system picks one part per slot, starting from the main part, using the config's choices or each slot's default.
2. Variables. Variables are collected, `$components` and `$=` expressions are evaluated, and values are substituted.
3. The parts are merged into one vehicle table.
4. Tables. Header rows and modifier rows are turned into per-row options.
5. Links. Node names in beams, triangles and similar tables are resolved to nodes.
6. Nodes and beams are built, then occupants and cameras.
7. Wheels are generated, then group links, rotators, groups and scaling.
8. Optimisation and interaction data are added.
9. After that, per-object steps apply events, license plates and skins, colours and paints, meshes (flexbodies and props), materials and mirrors.

So a part never needs to contain every node it mentions. Names are resolved after all chosen parts are merged, so a beam may join a node of this part to a node of any other fitted part.

## Behaviours worth knowing

| Behaviour | Where | What it means for a mod |
| :--- | :--- | :--- |
| `slots2` is used when present, otherwise `slots` | `slotSystem.lua` | Both formats work; 2,084 official parts still use `slots` |
| A part fits a slot when its `slotType` is in `allowTypes` and not in `denyTypes` | `slotSystem.lua` | Deny wins |
| `"$.name"` becomes `$prefix` + `name` + `$suffix` | `variables.lua` | This is how one shared part yields nodes like `log1_03`; plain names are untouched |
| `FLT_MAX` and `MINUS_FLT_MAX` are replaced by infinity | `tableSchema.lua` | Write them as strings, as official files do |
| A row with `optional` set is skipped quietly when one of its nodes is missing | `links.lua` | Use `{"optional": true}` for beams to nodes that only exist with another part (official 0.40.6.0 files use it about 11,400 times: 9,822 in `beams`, the rest in `props`, `triangles`, `torsionbars` and `triggers2`) |
| `numRays` defaults to `10`; a wheel with `numRays` `0` is not built; hubcaps are only generated when `numRays` is even | `sections/wheels.lua`, `wheelTypes/hubWheels.lua` | Even is required for hubcaps, not for the wheel itself |
| `hubcapOffset` and `hubcapWidth` are both read | `wheelTypes/hubWheels.lua` | Both are real keys |
| With no `controller` section at all, the game adds `dummy` | `lua/vehicle/controller.lua` | Props need no controller; vehicles with an engine or gearbox must declare `vehicleController` (BG-JBEAM-001), and other drivable vehicles should (BG-JBEAM-002) |
| `vehicleController` is relocated to `vehicleController/vehicleController` | `lua/vehicle/controller.lua` | The name in JBeam stays `vehicleController` |
| Occupant slots are read from the `occupantSlots` section, with duplicate ids logged as errors | `sections/occupantSlots.lua` | The section lives in the game's `occupant_generic` part; vehicles enable `occupantSystem` and offer `seat_occupant` slots |

## Writing a controller

`lua/vehicle/controller/controllerTemplate.lua` is the game's own starting point. It exports `init`, `reset` and `updateGFX`. `controller.lua` also calls `update(dt)` on every physics step (2000 Hz) and `updateFixedStep(dt)` at 100 Hz on controllers that export them (BG-LUA-004). Read the template before writing a controller, and reuse the helpers BeamNG names in its note: `lua/common/utils.lua`, `lua/common/mathlib.lua` and `lua/ge/ge_utils.lua`. The game runs LuaJIT (Lua 5.1).

## Electrics names

`lua/vehicle/electrics.lua` is where the shared values are written. For example `rpmTacho` is the smoothed engine speed, and `boost` is the sum of `turboBoost` and `superchargerBoost`. To see every value on a running vehicle, use `dump(electrics.values)` in the vehicle Lua console.

## Common pitfalls

- Checking one part in isolation. Node names resolve across the whole assembled vehicle. Use `python scripts/lint_mod.py` with the index, which follows the same idea.
- Assuming a documented key is used. `emissiveIgnoreExposure` exists in the material editor code, yet no official vehicle material sets it. See **What Official Content Uses (game 0.40.6.0)**.
- Version drift. These paths are from 0.40.6.0. After a game update, check them again.

---

## In-Game Test Harness (ingame_test.py)

<!-- beamgraph:status:start -->
> [!success] Checked: 3 statements, last on 2026-12-19
> 3 confirmed. 3 of them measured in a game install. Details in **the list at the end**.
<!-- beamgraph:status:end -->

`scripts/ingame_test.py` loads a mod in the real game and reports what the game did with it: which parts it fitted, what the vehicle weighs, and what the log says about the mod. The linter checks the files; this checks whether BeamNG.drive accepted them. Written for and tested on game 0.41.0.0 (Windows, Steam).

## What it does

1. Makes a throw-away user folder and starts the game with `-userpath <folder>`. Your own mods, settings and saves are not loaded or changed. The game uses `<folder>/current/` as its user folder.
2. Copies the mods you name into that folder (`mods/unpacked/<name>/` for a folder, `mods/<name>.zip` for a zip).
3. Adds a small harness mod: a GE Lua extension (`bgtest_harness`, loaded by its own `modScript.lua`) that starts a level, spawns the vehicle and config you asked for, waits for it to settle, and records what loaded.
4. The extension writes `bgtest_result.json` and quits the game. The script then reads `beamng.log` and lists the errors and warnings that mention your mod.

A run takes about 65 seconds, most of it the game starting and loading the level.

## Use

```
python scripts/ingame_test.py --mod path/to/my_mod --model covet \
    --config vehicles/covet/my_config.pc --expect-part my_part --screenshot --out result.json
```

| Option | Meaning |
| :--- | :--- |
| `--mod` | Mod folder or zip, laid out as the zip would be. Repeat for several mods. |
| `--model`, `--config` | Vehicle folder name and the `.pc` to spawn (a path in the game's file system). Leave both out to test a mod that has no vehicle. |
| `--spawn model:config` | Spawn several configs one after another in one game start. |
| `--expect-part` | A part that must be active; the run fails if it is not. |
| `--match` | Extra text that marks a log line as belonging to your mod. |
| `--level` | Level to load (default `gridmap_v2`). |
| `--screenshot` | Save a screenshot next to `--out`. |
| `--lua` | A GE Lua chunk to run once the vehicle has settled; its return value goes into the result. |
| `--keep`, `--keep-open` | Keep the throw-away folder; leave the game running. |

The exit code is 0 when the level (and vehicle) loaded, every `--expect-part` is active and no log error mentions the mod.

## What the result holds

- `vehicle`: node, beam, flexbody and wheel counts, the active parts (as slot paths such as `/covet_mod/my_part`), the slot-to-part map the game chose, the config's `vars`, and the config file name.
- `vehicle_side`: read inside the vehicle Lua: loaded controllers, the names in `electrics.values`, and the total node mass in kg.
- `log_mod_lines`: errors and warnings whose text or source names one of your mods (or a `--match` string). `log_other_errors`: the remaining errors, so you can see whether something unrelated failed.

Two runs, one with the part and one without, show what the part adds. The Covet ballast part from the first agent evaluation added 2 nodes, 21 beams and 30.0 kg, and the log had no lines about it.

## Several tests in one game start

Starting the game and loading a level takes most of each run, so the starter tests share one game. `ingame_test.Session` starts the game once with the harness in serve mode. The harness then waits for jobs instead of quitting: the script writes `/bgtest/next.json`, the harness runs it and writes `/bgtest_result_<id>.json`, and it skips the level load when the job asks for the level that is already loaded. Each result carries only the log lines written during that job.

```
python scripts/test_ingame_all.py
```

This runs the vehicle, level, Flowgraph and UI starter tests and a live reload check in one game start, in about four minutes. Each starter test also runs on its own (`scripts/test_starters_ingame.py`, `scripts/test_level_starter_ingame.py`, `scripts/test_flowgraph_starter_ingame.py`, `scripts/test_ui_starters_ingame.py`).

A job can name `lua_after`, a second Lua chunk that runs after `after_wait` seconds. The Flowgraph test uses it to ask whether the mission's graph is still running a few seconds after the start.

The game writes `beamng.log` in chunks. A line logged a moment before a job ends may reach the file only later, so a check that something ran is safer done in Lua than by searching the log.

## Live reload

Mods in `mods/unpacked/` are mounted as plain folders, and the game reads their files when it needs them. The game's mod manager skips that folder when it mounts zips for this reason. An edited JBeam file is used the next time the vehicle spawns: `Session.update_mod()` copies the changed files over the unpacked mod, and a respawn picks them up. In the live reload check the part starter got one extra node while the game ran, and the respawned Covet went from 805 to 806 nodes without a restart. In the game itself, Ctrl+R reloads the current vehicle the same way.

## Things learned while building it (game 0.41.0.0)

- `-windowed` crashes the game at startup: `lua/ge/client/parseArgs.lua` calls `setFullScreen`, which does not exist in this version. The harness does not pass it.
- Started from `Bin64/BeamNG.drive.x64.exe` without Steam, the game logs that the Steam online service could not start and carries on.
- A fresh user folder shows the first-start privacy questions over the game. The harness answers them with "off" (`onlineFeatures`, `telemetry`) and hides the UI before a screenshot.
- A `.pc` that lists only some slots does not start from the default config: the slots it leaves out get their own JBeam defaults. See **Vehicle Configs (.pc & info.json)**.
- A clean run with no mods still logs a few errors of the game's own (DLSS not available, a missing `track_builder_pieces` file on `gridmap_v2`). The script does not count them against your mod.

## Limits

- It needs the game installed on the same computer and takes over the screen while it runs.
- It checks that the mod loads. For looks, open the screenshot; for handling, drive the car yourself.
- Log lines are matched by name. A message that names neither your mod nor a `--match` string shows under `log_other_errors`, not under your mod.

<!-- beamgraph:sources:start -->

---

## Sources & verification status

Checked claim by claim on 2026-12-19: 3 confirmed. Anything not listed here has not been checked yet. Full table: **Verification Ledger**.

**Confirmed**

- Starting BeamNG.drive 0.41.0.0 with -windowed crashes at startup (parseArgs.lua calls a missing setFullScreen function) (game install: lua/ge/client/parseArgs.lua; game log of a -windowed start, game 0.41.0.0). Measured: The log shows a fatal Lua error 'attempt to call global setFullScreen (a nil value)' from parseArgs.lua, then the crash reporter.
- The game accepts -userpath <folder>; it then uses <folder>/current/ as the user folder and loads mods placed in its mods/ and mods/unpacked/ folders (game install: game log line 'Virtual Filesystem: user path ... (Command line argument (-userpath))', game 0.41.0.0). Measured: Harness runs with a fresh -userpath folder loaded the test mods from <folder>/current/mods/unpacked/ and wrote beamng.log to <folder>/current/.
- Files of a mod in mods/unpacked are read live: an edited JBeam part is used on the next vehicle respawn without restarting the game (game install: scripts/test_ingame_all.py, gridmap_v2, game 0.41.0.0, 2026-12-19). Measured: test_ingame_all.py added one node to the part starter in the unpacked mod while the game ran and respawned the Covet: 805 nodes before, 806 after, with one game start for all tests. The game's mod manager skips mods/unpacked when mounting because those folders are mounted directly.

<!-- beamgraph:sources:end -->

---

## Linter Findings on Official Content (game 0.40.6.0)

`python scripts/beamgraph.py lint-vanilla` runs the mod linter over every official vehicle archive. A rule that fires there is one of three things: a linter mistake, a rule the vault got wrong, or a real leftover in an official file. This note goes through every kind of finding from the run on game 0.40.6.0 (125 archives) and records what was decided. The index it relies on is described in **Local Vehicle Data (beamgraph CLI)**. The claims behind the rules are in the **Verification Ledger**.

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

- **Verification Ledger**: the claims behind the linter rules and their status.
- **Local Vehicle Data (beamgraph CLI)**: the index, `lint-vanilla` and how to run them.
- **What Official Content Uses (game 0.40.6.0)**: names and counts measured from the same install.

---

## Local Vehicle Data (`beamgraph` CLI)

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
## 1. Build the index (auto-detects Steam libraries; or pass --game "<path to BeamNG.drive>")
python scripts/beamgraph.py extract
python scripts/beamgraph.py extract --include-mods        # also index <user folder>/mods

## 2. Ask it things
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

## 3. Measure what official content really does, and test BeamGraph's rules against it
python scripts/beamgraph.py stats
python scripts/beamgraph.py verify-rules
python scripts/beamgraph.py lint-vanilla                    # linter false positives on official vehicles

## 4. Start an add-on part for a slot of an indexed vehicle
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

`query levels` prints the summary. `query find --class DecalRoad` prints the fields of one class and the levels that use it. An unknown class name fails and lists close matches. These are the numbers behind the level tables in **What Official Content Uses (game 0.40.6.0)**, so you can regenerate them for your own game version.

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

The index and the linter check files. To see what the game itself does with a mod, load it with `python scripts/ingame_test.py`: see **In-Game Test Harness (ingame_test.py)**.

## After a game update

`python scripts/beamgraph.py snapshot` saves a small summary of the index in `_ref/snapshots/<game version>.json.gz`: vehicle, part, slot type, config, controller, electrics and level class names, with node and beam counts per part. `python scripts/beamgraph.py diff OLD NEW` compares two snapshots or index folders and lists what was added, removed or moved to another slot type. Snapshots stay in `_ref/`, like the rest of the index, because they hold names from game content.

`python scripts/game_update.py` runs the whole routine after a game release: it snapshots the old index, re-extracts, diffs, reruns `verify-rules` and `lint-vanilla`, loads the three walkthrough mods in the game, runs the starter tests and the live reload check in one game start, re-records the log messages of the broken test mods, and writes a report with the remaining manual steps to `_ref/updates/<version>.md`. `--no-ingame` skips the game starts. The result for 0.41 is in **What Changed for Modders (0.41.0.0)**.

## Linting with the index

`python scripts/lint_mod.py <mod folder or zip>` uses `_ref/` automatically when it exists. Use `--ref <folder>` for another location, or `--no-ref` to ignore it.

| Mod type | Without index | With index |
| :--- | :--- | :--- |
| Own vehicle (has a `main` part) | Checked strictly against itself | Also resolves names from `vehicles/common` |
| Add-on part for an existing vehicle | Unresolved names are warnings, because the base vehicle is unknown | Nodes, groups, materials and parts are resolved against the base vehicle; a name defined nowhere is an error |

With `_ref/electrics.json` the linter also checks the electrics names a mod reads in `props` (`func`), `glowMap` (`simpleFunction`) and `hydros` (`inputSource`). A name is known when it is in the index, when a Lua file of the mod (`lua/` or `vehicles/<model>/lua/`) sets or reads it, or when the mod's JBeam declares it with `electricsName`. An unknown name is a warning with the closest known names, never an error, because a value can be created at run time. The check is off for official archives, and for a mod whose Lua writes values under a computed key.

Measured on game 0.40.6.0 after the 2026-12-14 review: all 125 official vehicle folders lint in about a minute with 10 error lines and 1,521 warning lines, all errors leftovers in official files (such as a misspelt node in the ATV roll cage), and 118 folders free of errors. On game 0.41.0.0 (127 folders) the linter prints 17 errors and 3,041 warnings counted as findings, a different count from the 0.40.6.0 lines; 119 folders are free of errors (see **Linter Findings on Official Content (game 0.40.6.0)**). The summaries are in `sources/install-checks/`.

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

---

## Rule Index

The 131 rules of `agent-pack/AGENTS.md`, each with a stable ID, its evidence and the claims behind it. The claims and their sources are in **Verification Ledger**, under the notes named in the last column, and in `sources/claims/`. This page and `AGENTS.md` are generated from `sources/rules.json` by `scripts/build_rules.py`.

| Evidence | Meaning | Rules |
| :--- | :--- | ---: |
| docs | Confirmed by official docs, patch notes or BeamNG staff | 68 |
| install | Confirmed by reading the files of a real install | 20 |
| docs+install | Both | 29 |
| community | Community reports only | 2 |
| heuristic | No confirmed source; treat it as advice and check the user's install | 2 |
| policy | How to work with BeamGraph, not a claim about the game | 10 |

Strength is `must` (hard rule, needs confirmed evidence), `should` (recommended) or `advice`. A claim counts as evidence when it is confirmed. A correction is a claim the source corrected; it counts when the rule states the corrected form.

## 0. Ground yourself on the user's install first

| ID | Rule | Strength | Evidence | Claims | Status | Claim IDs | Ledger section |
| :--- | :--- | :--- | :--- | ---: | :--- | :--- | :--- |
| BG-INSTALL-001 | BeamGraph ships no game data. Before relying on any part name, slot type, powertrain device or value for an official vehicle, look it up in the user's own install. | must | policy | 0 |  |  |  |
| BG-INSTALL-002 | `python scripts/beamgraph.py extract` builds a local, git-ignored index in `_ref/`. Re-run it when `_ref/manifest.json` `game_version` no longer matches the game. Ask the user for the game path if auto-detection fails. Commands in this file and in the skills are written as run from the BeamGraph root; from a mod repo, call them by the BeamGraph checkout's path (see `BG-INSTALL-007`). | should | policy | 0 |  |  |  |
| BG-INSTALL-003 | `python scripts/beamgraph.py query <model>` / `query <model> powertrain` / `query find --slot-type <type>` return the real values with their source file. | advice | policy | 0 |  |  |  |
| BG-INSTALL-004 | The game folder is **read-only**: never write, move or delete there. In the user folder, write only inside the mod's own folder (`mods/unpacked/<your_mod>/`, the official dev location) or the mod's own zip in `mods/`; never touch other files there (settings, cache, other mods, saves). | must | policy | 0 |  |  |  |
| BG-INSTALL-005 | Never copy official files wholesale into a mod or repo, and never commit `_ref/`. | must | policy | 0 |  |  |  |
| BG-INSTALL-006 | When a rule below and the local index disagree, the index wins. Report the conflict and run `python scripts/beamgraph.py verify-rules`. | must | policy | 0 |  |  |  |
| BG-INSTALL-007 | BeamGraph's scripts, notes and `_ref/` live in the BeamGraph checkout, not in the mod repo. Ask the user for its path once and run commands as `python "<BeamGraph>/scripts/lint_mod.py" <mod>`; read notes such as `07 - Golden Starters/...` from the same folder. Never report a check as passed if the script could not be found or run. | must | policy | 0 |  |  |  |

## 1. Coordinate system and packaging (VFS)

| ID | Rule | Strength | Evidence | Claims | Status | Claim IDs | Ledger section |
| :--- | :--- | :--- | :--- | ---: | :--- | :--- | :--- |
| BG-VFS-001 | Vehicle axes: `-Y` = forward, `+Y` = backward, `+X` = left, `-X` = right, `+Z` = up. Forward is **NOT** `+X`. | must | docs | 2 | 2 confirmed | A-jbeam-structure-024, C-materials-pipeline-059 | **RefNodes & Cameras**, **Blender Setup & Export Rules** |
| BG-VFS-002 | User folder (v0.37+): Windows `%LOCALAPPDATA%\BeamNG\BeamNG.drive\current\`, Linux `~/.local/share/BeamNG/BeamNG.drive/current/`. | must | docs | 4 | 4 confirmed | C-materials-pipeline-076, E-versions-ui-gameplay-003, E-versions-ui-gameplay-004, L-publishing-060 | **Mod Folder Anatomy & VFS**, **Mod Migration Guide (v0.37 to v0.40)**, **User Folder, Mods Manager & Troubleshooting** |
| BG-VFS-003 | Packed mods MUST place the game's root folders (`vehicles/`, `levels/`, `art/`, `ui/`, `lua/`, `scripts/`, ...) directly at ZIP root, never inside an extra wrapper folder. | must | docs | 7 | 6 confirmed, 1 partly | L-publishing-001, L-publishing-003, L-publishing-006, J-lua-mods-004, K-ui-apps-051, H-levels-019, C-materials-pipeline-079 (correction) | **Packing & Shipping a Mod**, **Lua Extensions & Script Mods**, **Worked Example - Digital Gauge HUD App**, **Level Folder Anatomy & info.json**, **Mod Folder Anatomy & VFS** |
| BG-VFS-004 | Best practice: write full virtual paths (`/vehicles/<name>/...` or `/levels/<name>/...`). | advice | heuristic | 2 | 1 partly, 1 advice | C-materials-pipeline-081, E-versions-ui-gameplay-007 | **Mod Folder Anatomy & VFS** |

## 2. JBeam (`*.jbeam`)

| ID | Rule | Strength | Evidence | Claims | Status | Claim IDs | Ledger section |
| :--- | :--- | :--- | :--- | ---: | :--- | :--- | :--- |
| BG-JBEAM-001 | A vehicle with a combustion engine or a gearbox MUST declare `["vehicleController", {}]` in `"controller"` (in any loaded part, not necessarily `main`): every such official vehicle in game 0.40.6.0 does. | must | docs+install | 5 | 2 confirmed, 3 partly | A-jbeam-structure-033, B-powertrain-lua-017, F-install-018, F-install-019 (correction), A-jbeam-structure-008 (correction) | **Slidenodes, Rails & Controllers**, **Forced Induction, Rotators & DSE**, **JBeam Anatomy & Slots** |
| BG-JBEAM-002 | Declare `vehicleController` on other drivable vehicles too; the install gives no counter-example, and the docs ask every vehicle or prop for `vehicleController` or `dummy`. | should | install | 2 | 2 partly | A-jbeam-structure-033, F-install-019 (correction) | **Slidenodes, Rails & Controllers** |
| BG-JBEAM-003 | When no controller is declared the game adds `dummy` by itself, which is what 81 official props and trailers rely on. | advice | install | 2 | 1 partly, 1 contradicted | G-install-015 (correction), F-install-019 (correction) | **Slidenodes, Rails & Controllers** |
| BG-JBEAM-004 | Only one part per vehicle may be `"slotType": "main"`. | should | docs | 1 | 1 partly | A-jbeam-structure-008 (correction) | **JBeam Anatomy & Slots** |
| BG-JBEAM-005 | Any `{"key": val}` scope modifier row in `nodes`/`beams`/`triangles`/`hydros` leaks to every row below it. | must | docs | 1 | 1 confirmed | A-jbeam-structure-002 | **JBeam Anatomy & Slots** |
| BG-JBEAM-006 | Reset `group`, `breakGroup`, `breakGroupType`, `deformGroup` and `deformationTriggerRatio` at block end. | should | docs | 1 | 1 confirmed | A-jbeam-structure-002 | **JBeam Anatomy & Slots** |
| BG-JBEAM-007 | Physics runs at `2000 Hz` (0.5 ms step). | must | docs | 4 | 4 confirmed | A-jbeam-structure-093, B-powertrain-lua-056, J-lua-mods-021, E-versions-ui-gameplay-072 | **JBeam Anatomy & Slots**, **Virtual Machines (VLUA, GELUA & UI)**, **Lua Extensions & Script Mods**, **Performance & Optimization Checklist** |
| BG-JBEAM-008 | Avoid zero-length beams: the loader warns `zero size beam between nodes` when both nodes share a position, and it errors and disables a beam that has the same node at both ends. | should | install | 2 | 2 confirmed | A-jbeam-structure-095, E-versions-ui-gameplay-061 | **JBeam Anatomy & Slots**, **Console Error & Symptom Index** |
| BG-JBEAM-009 | If a node jitters or explodes, raise `nodeWeight` or lower `beamSpring`/`beamDamp`. | advice | install | 1 | 1 partly | A-jbeam-structure-094 (correction) | **JBeam Anatomy & Slots** |
| BG-JBEAM-010 | There is no numeric stiffness limit: official content routinely exceeds `beamSpring / nodeWeight` of `1.5e6`, so any such threshold is only a heuristic, and `sqrt(sum k / m)` is in rad/s, not Hz. | advice | install | 2 | 1 partly, 1 contradicted | F-install-007 (correction), A-jbeam-structure-094 (correction) | **JBeam Anatomy & Slots** |
| BG-JBEAM-011 | Reset `deformationTriggerRatio` right after the target beams so it does not leak: continuous deformation checks are CPU-expensive (a performance cost, not an error). | should | docs+install | 2 | 1 confirmed, 1 partly | A-jbeam-structure-053, F-install-023 (correction) | **Hydros, Torsionbars & Deformation** |
| BG-JBEAM-012 | Torsionbars and rails are NOT broken directly by `breakGroup`. They break when a breakable beam between 2 consecutive nodes breaks (slidenodes cannot be broken by a group). | must | docs | 3 | 2 confirmed, 1 partly | A-jbeam-structure-040, A-jbeam-structure-050, A-jbeam-structure-048 (correction) | **Slidenodes, Rails & Controllers**, **Hydros, Torsionbars & Deformation** |
| BG-JBEAM-013 | A community technique (not in the docs) for breaking torsionbars and rails is a zero-spring dummy beam (`breakGroupType: 1`, `disableMeshBreaking: true`, `disableTriangleBreaking: true`) in the `breakGroup`. | advice | heuristic | 1 | 1 partly | A-jbeam-structure-051 | **Hydros, Torsionbars & Deformation** |
| BG-JBEAM-014 | Keep torsionbar lever angles close to `90°`. | should | docs | 1 | 1 confirmed | A-jbeam-structure-045 | **Hydros, Torsionbars & Deformation** |
| BG-JBEAM-015 | Pressure wheels: `numRays` on the assembled wheel should be an **even integer** (docs; `10` to `20` recommended, `16` in most official wheel parts). | should | install | 3 | 3 partly | A-jbeam-structure-056, F-install-005 (correction), G-install-013 (correction) | **Pressure Wheels & Hubs** |
| BG-JBEAM-016 | Official hub and brake parts also carry odd `numRays` values (`3`, `5`) that the wheel part replaces, so do not "fix" those. | should | install | 2 | 2 partly | F-install-005 (correction), G-install-013 (correction) | **Pressure Wheels & Hubs** |
| BG-JBEAM-017 | Don't set `hubcapWidth` (center node rigidifier) to `0` (`0.06` is common). | should | docs+install | 2 | 1 confirmed, 1 partly | F-install-006, A-jbeam-structure-060 (correction) | **Pressure Wheels & Hubs** |
| BG-JBEAM-018 | Keep hub beam damping `< 10`. | should | docs | 1 | 1 confirmed | A-jbeam-structure-059 | **Pressure Wheels & Hubs** |
| BG-JBEAM-019 | Every `powertrain` `connectedWheel` must match a wheel `name`. | must | docs | 2 | 1 confirmed, 1 partly | B-powertrain-lua-003, A-jbeam-structure-068 (correction) | **Powertrain Architecture**, **Pressure Wheels & Hubs** |
| BG-JBEAM-020 | The `slots2` header is `["name", "allowTypes", "denyTypes", "default", "description"]`. | must | docs+install | 2 | 1 confirmed, 1 partly | A-jbeam-structure-006, F-install-003 (correction) | **JBeam Anatomy & Slots** |
| BG-JBEAM-021 | `denyTypes` only checks parts whose `slotType` is a table. | should | docs | 1 | 1 confirmed | A-jbeam-structure-009 | **JBeam Anatomy & Slots** |
| BG-JBEAM-022 | `nodeOffset` requires explicit `pos` on flexbodies. | should | docs | 1 | 1 confirmed | A-jbeam-structure-010 | **JBeam Anatomy & Slots** |
| BG-JBEAM-023 | Avoid gimbal lock by putting only ONE axis per `nodeRotate1`/`nodeRotate2`. | should | docs | 1 | 1 confirmed | A-jbeam-structure-011 | **JBeam Anatomy & Slots** |
| BG-JBEAM-024 | v0.40 occupants: never write `occupantSlots` (it is internal to `occupant_generic`). | must | docs+install | 3 | 1 confirmed, 1 partly, 1 contradicted | F-install-004, A-jbeam-structure-070 (correction), E-versions-ui-gameplay-020 (correction) | **Occupant Slots & Split-Screen**, **Mod Migration Guide (v0.37 to v0.40)** |
| BG-JBEAM-025 | Add a `slots2` row per seat with `allowTypes` `["seat_occupant"]` and default `"occupant_generic"`, plus `"occupantSystem": {"enabled": true, "version": 1}`. The docs put `occupantSystem` in the vehicle's main JBeam; vanilla 0.40.6.0 has it in body/frame parts. Either works as long as the part is loaded. | must | docs+install | 6 | 3 confirmed, 2 partly, 1 contradicted | F-install-004, G-install-020, E-versions-ui-gameplay-019, A-jbeam-structure-071 (correction), A-jbeam-structure-074 (correction), E-versions-ui-gameplay-020 (correction) | **Occupant Slots & Split-Screen**, **Mod Migration Guide (v0.37 to v0.40)** |
| BG-JBEAM-026 | Pass the seat variables (`$seatID`, `$TriggerHighlightMesh`, 7 `$occupant_attachnode*` nodes) and set `$isDriver` (`"LHD"`/`"RHD"`) on the driver seat only. Without it the vehicle cannot be driven from that seat's camera (docs); only the driver's seat occupant controls steering and throttle (v0.40 notes). | must | docs+install | 5 | 2 confirmed, 3 partly | A-jbeam-structure-073, G-install-020, A-jbeam-structure-075 (correction), E-versions-ui-gameplay-021 (correction), E-versions-ui-gameplay-020 (correction) | **Occupant Slots & Split-Screen**, **Console Error & Symptom Index**, **Mod Migration Guide (v0.37 to v0.40)** |
| BG-JBEAM-027 | Reusing one seat part in the driver and passenger slots of a `.pc` config is normal in official configs. Give every seat its own `$seatID`: two seats with the same ID merge into one occupant slot without a log line, and in game 0.41 the merged slot took the later seat's settings (a driver slot became a passenger slot). Duplicate seats did not make the car unstable. | advice | install | 2 | 1 confirmed, 1 contradicted | N-ingame-027, A-jbeam-structure-080 (correction) | **Occupant Slots & Split-Screen** |
| BG-JBEAM-028 | `triggers2` supports unique `"mesh"` highlighting, `*.interaction.json` and `actionsEnabled`. | should | docs+install | 4 | 4 confirmed | E-versions-ui-gameplay-034, E-versions-ui-gameplay-038, E-versions-ui-gameplay-039, F-install-017 | **Triggers2 & Interaction Maps** |
| BG-JBEAM-029 | Couplers: `couplerLock: true` blocks manual detach (L key) but keeps discovery; `couplerWeld: true` blocks reattach and excludes the coupler from discovery. | should | docs+install | 3 | 3 confirmed | A-jbeam-structure-084, A-jbeam-structure-085, G-install-024 | **Couplers & Cargo Storage** |
| BG-JBEAM-030 | Career freight `cargoStorage` parts should include `"cargo_load_"` in their JBeam part name (this sets the shop purchase category). | should | docs+install | 2 | 1 confirmed, 1 partly | G-install-024, A-jbeam-structure-088 (correction) | **Couplers & Cargo Storage** |
| BG-JBEAM-031 | Never mix `"passenger"` (`[seatId]Occupant`, 89 kg default) with freight types in `cargoStorage`. | must | docs | 3 | 3 confirmed | A-jbeam-structure-089, A-jbeam-structure-078, A-jbeam-structure-091 | **Couplers & Cargo Storage**, **Occupant Slots & Split-Screen** |

## 3. Materials, textures and v0.39+ lighting (`main.materials.json`)

| ID | Rule | Strength | Evidence | Claims | Status | Claim IDs | Ledger section |
| :--- | :--- | :--- | :--- | ---: | :--- | :--- | :--- |
| BG-MAT-001 | Normal maps are OpenGL (`Y+`, `R=X, G=Y`), NOT DirectX (`Y-`). | must | docs | 1 | 1 confirmed | C-materials-pipeline-023 | **Texture Suffixes & DDS Cooking** |
| BG-MAT-002 | Single-channel maps (roughness, metallic, AO, opacity, clearcoat, height) MUST be **8-bit grayscale `*.data.png`** or **`*.dataR.png`** (cooks to BC4). | must | docs | 3 | 3 confirmed | C-materials-pipeline-024, C-materials-pipeline-025, E-versions-ui-gameplay-065 | **Texture Suffixes & DDS Cooking**, **Performance & Optimization Checklist** |
| BG-MAT-003 | An RGB `*.data.png` cooks to BC7 and uses 2 to 4× the VRAM. | should | docs | 3 | 2 confirmed, 1 partly | C-materials-pipeline-024, E-versions-ui-gameplay-065, E-versions-ui-gameplay-066 (correction) | **Texture Suffixes & DDS Cooking**, **Performance & Optimization Checklist** |
| BG-MAT-004 | Texture minimum size is `16×16`, power of two only. | must | docs | 3 | 3 confirmed | C-materials-pipeline-028, C-materials-pipeline-029, E-versions-ui-gameplay-067 | **Texture Suffixes & DDS Cooking**, **Performance & Optimization Checklist** |
| BG-MAT-005 | Always reference `.png` in JSON, never `.dds`. | must | docs | 1 | 1 confirmed | C-materials-pipeline-010 | **main.materials.json (PBR 1.5)** |
| BG-MAT-006 | `persistentId` is optional in vehicle materials (official ones almost all omit it). Do not strip it from level or terrain files, where it is a live object ID. | should | install | 1 | 1 contradicted | C-materials-pipeline-011 (correction) | **main.materials.json (PBR 1.5)** |
| BG-MAT-007 | Paintable stages MUST set `"metallicFactor": 1` and `"clearCoatFactor": 1`. | must | docs | 1 | 1 confirmed | C-materials-pipeline-006 | **main.materials.json (PBR 1.5)** |
| BG-MAT-008 | With a `colorPaletteMap` the paint comes from the palette. Instance colour is optional on palette stages (game 0.40.6.0: 520 of 831 set it, 311 do not) and needed on palette-less instance-coloured layers. | should | docs+install | 3 | 1 confirmed, 2 contradicted | C-materials-pipeline-007, F-install-011 (correction), C-materials-pipeline-004 (correction) | **main.materials.json (PBR 1.5)** |
| BG-MAT-009 | Use the key `instanceDiffuse`: `instanceBaseColor` appears in newer docs examples but in no official vehicle material or Lua file. | should | install | 2 | 1 confirmed, 1 contradicted | G-install-018, F-install-011 (correction) | **main.materials.json (PBR 1.5)** |
| BG-MAT-010 | Keep Layer 1 as unmasked paint and Layer 2 as alpha-masked details. | should | docs | 1 | 1 confirmed | C-materials-pipeline-008 | **main.materials.json (PBR 1.5)** |
| BG-MAT-011 | Glass uses `translucent: true`, `translucentBlendOp: "PreMulAlpha"`, `castShadows: false`. | should | docs | 1 | 1 confirmed | C-materials-pipeline-013 | **main.materials.json (PBR 1.5)** |
| BG-MAT-012 | For decals with `translucentZWrite: true`, `"LerpAlpha"` is recommended (not required). | advice | docs | 1 | 1 partly | C-materials-pipeline-014 (correction) | **main.materials.json (PBR 1.5)** |
| BG-MAT-013 | Foliage subsurface scattering requires BOTH Double Sided and Invert Backface Normals (JSON key casing unconfirmed). | should | docs | 1 | 1 partly | C-materials-pipeline-015 (correction) | **main.materials.json (PBR 1.5)** |
| BG-MAT-014 | v0.39+ emissive lights: keep emissive textures in SDR range and drive brightness with **`emissiveIntensityNits`**. | must | docs | 3 | 3 confirmed | C-materials-pipeline-016, E-versions-ui-gameplay-009, E-versions-ui-gameplay-010 | **main.materials.json (PBR 1.5)**, **Mod Migration Guide (v0.37 to v0.40)** |
| BG-MAT-015 | Leave `emissiveIgnoreExposure` **OFF** on vehicle lights. The key is real (per layer; `ignoreExposure` is not a key), but no official vehicle or level material sets it. | should | docs+install | 4 | 1 confirmed, 3 partly | G-install-018, C-materials-pipeline-017 (correction), E-versions-ui-gameplay-011 (correction), F-install-012 (correction) | **main.materials.json (PBR 1.5)** |
| BG-MAT-016 | A `glowMap` key material needs no `materials.json` entry (the game generates it per vehicle; most official vehicles dropped these dummies in 0.41), but materials in the common folder still need dummy materials, so do not remove dummies wholesale. | should | docs | 2 | 2 partly | C-materials-pipeline-012, E-versions-ui-gameplay-016 (correction) | **main.materials.json (PBR 1.5)**, **Mod Migration Guide (v0.37 to v0.40)** |
| BG-MAT-017 | `glowMap` thresholds: `<= 0.0001` = `off`, `> 0.0001 and < 0.5` = `on`, `>= 0.5` = `on_intense`. | should | docs | 1 | 1 confirmed | C-materials-pipeline-035 | **GlowMaps & Vehicle Lighting** |
| BG-MAT-018 | For `materialEmissiveScaling`, `"on"` must match `"off"` visually except for emissive. | must | docs | 1 | 1 confirmed | C-materials-pipeline-040 | **GlowMaps & Vehicle Lighting** |

## 4. Lua virtual machines (`VLUA` / `GELUA` / `UI`)

| ID | Rule | Strength | Evidence | Claims | Status | Claim IDs | Ledger section |
| :--- | :--- | :--- | :--- | ---: | :--- | :--- | :--- |
| BG-LUA-001 | Put 99% of vehicle logic in `updateGFX(dt)`. | should | docs | 1 | 1 confirmed | B-powertrain-lua-054 | **Vehicle Lua (vlua) & Electrics** |
| BG-LUA-002 | Reserve per-physics-step code for direct physics or torque overrides, with zero table allocations inside it. | should | docs | 1 | 1 confirmed | B-powertrain-lua-054 | **Vehicle Lua (vlua) & Electrics** |
| BG-LUA-003 | The official 2000 Hz step is `onPhysicsStep` in `lua/vehicle/main.lua`. A vehicle extension gets it only after calling `enablePhysicsStepHook()` once (for example in `onExtensionLoaded`) and exporting `M.onPhysicsStep(dtPhys)`; a controller exports `M.update(dt)` instead. | should | docs+install | 3 | 3 confirmed | B-powertrain-lua-056, J-lua-mods-021, M-install-ui-025 | **Virtual Machines (VLUA, GELUA & UI)**, **Lua Extensions & Script Mods**, **Vehicle Lua (vlua) & Electrics** |
| BG-LUA-004 | A controller's `updateFixedStep(dt)` runs at 100 Hz. The per-physics-step (2000 Hz) controller hook is `update(dt)`; `updatePhysicsStep` is only a profiler label, not a function the game calls. | should | install | 1 | 1 contradicted | B-powertrain-lua-053 (correction) | **Vehicle Lua (vlua) & Electrics** |
| BG-LUA-005 | Reset hooks: controllers export `M.reset` (when it is absent the game runs `init` again on reset), and vehicle extensions use the `onReset` hook. Files in `vehicles/<name>/lua/` load as vehicle extensions, so they get `onInit`, `onReset` and `updateGFX(dt)`, not `init`/`reset`. Neither reset hook is mandatory; use the one that fits the module type. | should | docs+install | 3 | 2 confirmed, 1 contradicted | J-lua-mods-022, B-powertrain-lua-051, B-powertrain-lua-052 (correction) | **Lua Extensions & Script Mods**, **Vehicle Lua (vlua) & Electrics** |
| BG-LUA-006 | Cross-VM calls must use async queues (`obj:queueGameEngineLua`, `be:getPlayerVehicle(0):queueLuaCommand`, `bngApi.engineLua`) or VLUA mailboxes. | must | docs | 5 | 5 confirmed | B-powertrain-lua-058, J-lua-mods-028, J-lua-mods-029, J-lua-mods-033, E-versions-ui-gameplay-054 | **Virtual Machines (VLUA, GELUA & UI)**, **Cross-VM Messaging (GELUA, VLUA & UI)**, **UI Stack & CEF Architecture** |
| BG-LUA-007 | Mailboxes are GELUA → VLUA only; for VLUA → UI telemetry use guihooks/streams. | should | docs | 3 | 2 confirmed, 1 partly | J-lua-mods-032, J-lua-mods-031, B-powertrain-lua-059 (correction) | **Cross-VM Messaging (GELUA, VLUA & UI)**, **Virtual Machines (VLUA, GELUA & UI)** |
| BG-LUA-008 | The game has three isolated VMs: `VLUA` (`/lua/vehicle/`, one per vehicle, own thread), `GELUA` (`/lua/ge/`, main thread) and `UI` (`/ui/`, separate process). `/lua/common/` holds shared libraries and is not a message channel. | should | docs | 2 | 2 confirmed | B-powertrain-lua-055, J-lua-mods-002 | **Virtual Machines (VLUA, GELUA & UI)**, **Lua Extensions & Script Mods** |
| BG-LUA-009 | VMs share no memory: never attempt direct cross-VM memory access. | must | docs | 1 | 1 confirmed | J-lua-mods-033 | **Cross-VM Messaging (GELUA, VLUA & UI)** |

## 5. Levels (`items.level.json`, `*.forest4.json`, `map.json`)

| ID | Rule | Strength | Evidence | Claims | Status | Claim IDs | Ledger section |
| :--- | :--- | :--- | :--- | ---: | :--- | :--- | :--- |
| BG-LEVEL-001 | `items.level.json` and `*.forest4.json` are line-delimited JSON only. NEVER wrap them in `[...]`. Write exactly one compact JSON object per line, with no trailing commas. | must | docs+install | 6 | 6 confirmed | D-levels-001, D-levels-009, H-levels-003, H-levels-076, G-install-001, G-install-004 | **Level Structure & items.level.json**, **Level Folder Anatomy & info.json**, **World Editor Basics, Scene Objects & Lighting**, **TSStatic & Forest System** |
| BG-LEVEL-002 | `MeshRoad` uses 8-value nodes: `[x, y, z, width, depth, nx, ny, nz]` (NOT the 4-value `DecalRoad` nodes). | must | docs | 3 | 3 confirmed | D-levels-022, D-levels-023, H-levels-047 | **DecalRoad vs MeshRoad**, **Roads, AI Navgraph & Traffic Data** |
| BG-LEVEL-003 | Normalize the `MeshRoad` node normal `(nx, ny, nz)` and supply `topMaterial`, `bottomMaterial` and `sideMaterial`. | should | docs | 3 | 3 confirmed | D-levels-024, D-levels-025, H-levels-054 | **DecalRoad vs MeshRoad**, **Roads, AI Navgraph & Traffic Data** |
| BG-LEVEL-004 | Put level groundmodel overrides in `levels/<levelname>/groundModels/*.json` and never edit `gameengine.zip`. | must | docs | 3 | 3 confirmed | D-levels-056, D-levels-059, H-levels-021 | **Terrain Materials & Groundmodels**, **Level Folder Anatomy & info.json** |
| BG-LEVEL-005 | Use the groundmodel keys `hydrodynamicFriction` and `flowBehaviorIndex` (not the old misspelled keys). | should | docs+install | 2 | 1 confirmed, 1 partly | D-levels-058, G-install-008 (correction) | **Terrain Materials & Groundmodels** |
| BG-LEVEL-006 | For overpasses and tunnels, set `"autoJunction": false` on the `DecalRoad` (what official levels do) or on the `map.json` segment (documented). | should | docs+install | 3 | 2 confirmed, 1 partly | D-levels-037, H-levels-051, G-install-005 (correction) | **Navigation Map (map.json)**, **Roads, AI Navgraph & Traffic Data** |
| BG-LEVEL-007 | `TSStatic` `collisionType`: the docs recommend `"Collision Mesh"`. Official levels only ever write `"Visible Mesh Final"` or `"None"` and otherwise omit the field, presumably because the default uses the shape's collision meshes (`Colmesh-*`). Omitting it or writing `"Collision Mesh"` should give the same result. | should | docs+install | 3 | 2 confirmed, 1 partly | D-levels-018, C-materials-pipeline-072, G-install-003 (correction) | **TSStatic & Forest System**, **blender5-collada Workflow** |
| BG-LEVEL-008 | `GroundCover` scatters grass and clutter procedurally; set `reflectScale: 0` and `shapesCastShadows: false` to protect FPS. | should | docs+install | 3 | 3 confirmed | D-levels-068, D-levels-070, G-install-010 | **GroundCover & Foliage Scatter** |
| BG-LEVEL-012 | A level subfolder's `items.level.json` is loaded only when the parent `items.level.json` has a `{"class":"SimGroup","name":"<FolderName>"}` line; the names must match exactly. | must | docs | 2 | 2 confirmed | D-levels-003, H-levels-004 | **Level Structure & items.level.json**, **Level Folder Anatomy & info.json** |
| BG-LEVEL-013 | Forest instances in `*.forest4.json` use item types defined by `internalName` in `art/forest/managedItemData.json`. Do not write the deprecated `*.forest` or `*.forest.json` formats. | should | docs | 4 | 4 confirmed | H-levels-075, D-levels-012, D-levels-014, H-levels-077 | **World Editor Basics, Scene Objects & Lighting**, **TSStatic & Forest System** |
| BG-LEVEL-014 | Every `items.level.json` object except `MissionGroup` SHOULD name its group in `__parent` and sit in that group's file (`main/MissionGroup/<Group>/items.level.json`). Without it the game still creates the object but logs an error for each one. | should | install | 2 | 2 confirmed | N-ingame-010, N-ingame-011 | **Starter - Level Snippets** |
| BG-LEVEL-015 | Give each `SpawnSphere` `"dataBlock":"SpawnSphereMarker"`, and define every forest `type` as a `TSForestItemData` in the level (`art/forest/managedItemData.json`). The game skips forest instances whose type it cannot find. | should | install | 2 | 2 confirmed | N-ingame-012, N-ingame-013 | **Starter - Level Snippets** |

## Plates, decals, sky, UI and configs

| ID | Rule | Strength | Evidence | Claims | Status | Claim IDs | Ledger section |
| :--- | :--- | :--- | :--- | ---: | :--- | :--- | :--- |
| BG-PLATE-001 | Skia license plates (`version: 3`): author modern plates as `*.sktemplate.json` (`"version": 3`, `"type": "licenseplate"`, formats `30-15` `512x256` / `52-11` `1024x196`), wired with `"slotType": "licenseplate_design_2_1"` and `"licenseplate_path"`. | must | docs+install | 4 | 4 confirmed | C-materials-pipeline-046, C-materials-pipeline-047, C-materials-pipeline-048, F-install-014 | **Skins, Dynamic Decals & License Plates** |
| BG-PLATE-002 | Never use legacy HTML license plate generators. | must | docs | 1 | 1 confirmed | C-materials-pipeline-050 | **Skins, Dynamic Decals & License Plates** |
| BG-LEVEL-009 | Level decals (`v0.39+`): decal datablocks live in `art/decals/managedDecalData.json` (atlas frames `<= 16`) and instances in `*.decals.json` (delete legacy binary `.decals`). | must | docs+install | 5 | 4 confirmed, 1 partly | D-levels-050, D-levels-051, D-levels-052, D-levels-054, G-install-011 | **Sites, Signals & Level Decals** |
| BG-LEVEL-010 | Outdoor skies (`v0.39+`) use one `TimeOfDay` and one `ScatterSky`. The sky profile comes from `TimeOfDay.celestialProfile` first, then from a `celestial.json` in the level folder (no official level uses either). | should | docs+install | 4 | 3 confirmed, 1 partly | D-levels-081, D-levels-085, D-levels-086, G-install-007 | **Sky, Atmosphere & Lighting (v0.39+)** |
| BG-LEVEL-011 | Calibrate sky exposure before EV offsets. | should | docs | 1 | 1 partly | D-levels-087 (correction) | **Sky, Atmosphere & Lighting (v0.39+)** |
| BG-UI-001 | UI stack (CEF): prefer Vue SFCs with DOM/CSS or Canvas 2D over legacy AngularJS or WebGL. | should | docs | 5 | 2 confirmed, 3 partly | K-ui-apps-007, K-ui-apps-010, E-versions-ui-gameplay-047 (correction), E-versions-ui-gameplay-052 (correction), K-ui-apps-072 (correction) | **HUD Apps (UI Apps) - Structure & app.json**, **UI Stack & CEF Architecture**, **Vehicle Dashboard Screens (HTML Textures)** |
| BG-UI-002 | Vue has been the primary UI framework since v0.39; start from `ui/ui-vue/mods/README.md`. | should | docs | 3 | 2 confirmed, 1 partly | K-ui-apps-007, K-ui-apps-008, E-versions-ui-gameplay-047 (correction) | **HUD Apps (UI Apps) - Structure & app.json**, **UI Stack & CEF Architecture** |
| BG-UI-003 | `createVueApp` is deprecated in v0.40. | should | docs | 1 | 1 confirmed | K-ui-apps-009 | **HUD Apps (UI Apps) - Structure & app.json** |
| BG-UI-004 | An install check of 0.40.6 found `"vue": true` in 41 of 108 official `app.json` files and `app.vue` in 59 of them. | advice | install | 2 | 2 confirmed | M-install-ui-008, M-install-ui-009 | **HUD Apps (UI Apps) - Structure & app.json** |
| BG-UI-005 | Bundle all UI assets locally (external resources are blocked by an allow-list, per community reports). | should | community | 1 | 1 partly | E-versions-ui-gameplay-051 (correction) | **UI Stack & CEF Architecture** |
| BG-UI-006 | Use Dear ImGui (`ui_imgui`) for heavy telemetry panels. | advice | docs | 1 | 1 partly | E-versions-ui-gameplay-053 (correction) | **UI Stack & CEF Architecture** |
| BG-CFG-001 | Config sanity (advice; `v0.40.5` fixed some vanilla Percheron configs, no new rule): keep `.pc` starting-fuel variables such as `$fuel` at or below the capacity of the storage they actually feed (`$fuel` may feed other tank names or an `electricBattery` in kWh). | advice | docs | 2 | 2 partly | B-powertrain-lua-068 (correction), E-versions-ui-gameplay-025 (correction) |  |
| BG-CFG-002 | Every JBeam part must declare a non-empty `slotType`: the loader logs `part does not have a slot type` and ignores a part without one (no official part lacks it). | must | install | 2 | 2 confirmed | F-install-002, B-powertrain-lua-069 | **JBeam Anatomy & Slots** |
| BG-INPUT-001 | Cameras: `C` cycles cameras. There is no camera ring feature, and Ctrl+C has no in-game camera function in 0.40.6.0. | advice | install | 2 | 1 partly, 1 contradicted | C-materials-pipeline-084 (correction), E-versions-ui-gameplay-015 (correction) | **Hotkeys & Debug Overlays**, **Mod Migration Guide (v0.37 to v0.40)** |
| BG-CFG-003 | A `.pc` config meant as "the default config with one change" must copy the whole `parts` map (and `vars`) of the default config and then change that one entry. Slots a `.pc` leaves out get each slot's own JBeam default, not the default config's choice (in game 0.41 a Covet `.pc` with an empty `parts` map differed from its default config in 17 slots). | must | install | 1 | 1 confirmed | N-ingame-001 | **Vehicle Configs (.pc & info.json)** |

## 6. Spec first, then verify before delivery

| ID | Rule | Strength | Evidence | Claims | Status | Claim IDs | Ledger section |
| :--- | :--- | :--- | :--- | ---: | :--- | :--- | :--- |
| BG-QA-001 | Before editing files, write a compact task spec listing target files, BeamNG constraints and pass criteria. Avoid dumping entire vaults into a single prompt. | should | policy | 0 |  |  |  |
| BG-QA-002 | Always run `python scripts/lint_mod.py <mod_folder_or_zip>` before claiming a mod is complete. It checks VFS layout and packing, HUD apps, Vue UI mods, level and mission `info.json`, translations, files that replace game files, JBeam cross-references, Collada `.dae` mesh/material bindings, PBR 1.5 rules, PNG BC4 grayscale/power-of-two headers, and physics stability ratios. | must | policy | 0 |  |  |  |

## 7. Script mods, input and protocols (details: `10 - Script Mods & Protocols/`)

| ID | Rule | Strength | Evidence | Claims | Status | Claim IDs | Ledger section |
| :--- | :--- | :--- | :--- | ---: | :--- | :--- | :--- |
| BG-SCRIPT-001 | GE extensions go in `lua/ge/extensions/<author>/<name>.lua` (loaded as `<author>_<name>`), vehicle ones in `lua/vehicle/extensions/`. | must | docs | 2 | 2 confirmed | J-lua-mods-001, J-lua-mods-009 | **Lua Extensions & Script Mods** |
| BG-SCRIPT-002 | Every extension module is `local M = {}` ... `return M` with hooks exported on `M`. | must | docs | 1 | 1 confirmed | J-lua-mods-006 | **Lua Extensions & Script Mods** |
| BG-SCRIPT-003 | Prefix extension and event names with a unique author or mod id. | should | community | 1 | 1 confirmed | K-ui-apps-041 | **HUD App Data Flow (Streams, bngApi & guihooks)** |
| BG-SCRIPT-004 | Load extensions explicitly: the game does not load them by itself. | must | docs | 1 | 1 confirmed | J-lua-mods-009 | **Lua Extensions & Script Mods** |
| BG-SCRIPT-005 | To load an extension at startup, put `setExtensionUnloadMode("<name>", "manual")` and then `extensions.load("<name>")` in `scripts/<mod>/modScript.lua`; without the first call the game logs a warning. | should | install | 5 | 4 confirmed, 1 partly | M-install-ui-018, M-install-ui-020, J-lua-mods-014, J-lua-mods-015, J-lua-mods-016 (correction) | **Lua Extensions & Script Mods** |
| BG-SCRIPT-006 | The game marks the modScript route as deprecated in a code comment, so check `core/modmanager.lua` on newer versions. | advice | install | 1 | 1 confirmed | M-install-ui-019 | **Lua Extensions & Script Mods** |
| BG-SCRIPT-007 | Use only hooks you can find in the install's `lua/` folder. | should | docs | 1 | 1 confirmed | J-lua-mods-019 | **Lua Extensions & Script Mods** |
| BG-SCRIPT-008 | Cross-VM calls are asynchronous Lua strings: GE to vehicle `:queueLuaCommand`, vehicle to GE `obj:queueGameEngineLua`, Lua to UI `guihooks.trigger`, UI to GE `bngApi.engineLua`. | must | docs | 5 | 5 confirmed | J-lua-mods-028, J-lua-mods-029, J-lua-mods-031, J-lua-mods-033, K-ui-apps-045 | **Cross-VM Messaging (GELUA, VLUA & UI)**, **HUD App Data Flow (Streams, bngApi & guihooks)** |
| BG-SCRIPT-009 | Never send cross-VM calls every frame. | must | docs | 1 | 1 confirmed | J-lua-mods-037 | **Cross-VM Messaging (GELUA, VLUA & UI)** |
| BG-SCRIPT-010 | For new key bindings, add your own JSON file of actions and never edit stock input files. | must | docs | 2 | 2 confirmed | J-lua-mods-041, J-lua-mods-058 | **Custom Input Actions & Key Bindings** |
| BG-SCRIPT-011 | Custom action maps start inactive and must be pushed. | must | docs | 1 | 1 confirmed | J-lua-mods-053 | **Custom Input Actions & Key Bindings** |
| BG-SCRIPT-012 | The official docs give no default OutGauge/MotionSim port; ask the user what is set under Options, Other, Protocols. Vendor guides commonly use `127.0.0.1` port `4444`, and SimHub uses `63392` (community reports). | should | docs | 3 | 3 confirmed | J-lua-mods-060, J-lua-mods-071, J-lua-mods-072 | **UDP Protocols (OutGauge, MotionSim & Custom)** |
| BG-SCRIPT-013 | Reload `lua/ge` with Ctrl+L, vehicle Lua with Ctrl+R, the UI with F5. | should | docs | 2 | 2 confirmed | J-lua-mods-073, B-powertrain-lua-057 | **Lua Debugging, Logs & Reloading**, **Virtual Machines (VLUA, GELUA & UI)** |

## 8. HUD apps, Vue UI mods and translations (details: `11 - UI & HUD Apps/`)

| ID | Rule | Strength | Evidence | Claims | Status | Claim IDs | Ledger section |
| :--- | :--- | :--- | :--- | ---: | :--- | :--- | :--- |
| BG-UI-007 | HUD apps live in `ui/modules/apps/<AppName>/` with `app.json` (strict JSON; official ones always have `domElement`, `name`, `directive`, `category`, `css`, `author`, `version`), `app.vue` or the legacy AngularJS `app.js`, and `app.png`. | must | docs+install | 5 | 5 confirmed | K-ui-apps-012, K-ui-apps-013, K-ui-apps-015, M-install-ui-008, M-install-ui-009 | **HUD Apps (UI Apps) - Structure & app.json** |
| BG-UI-008 | Menu changes are Vue UI mods in `ui/ui-vue/mods/<mod>/`. | must | docs+install | 2 | 1 confirmed, 1 partly | M-install-ui-001, E-versions-ui-gameplay-047 (correction) | **Vue UI Mods (game README, 0.40.6)**, **UI Stack & CEF Architecture** |
| BG-UI-009 | Read `ui/ui-vue/mods/README.md` and `ui/ui-vue/src/services/uiMods/slots.js` in the user's install before writing a Vue UI mod. | should | docs+install | 3 | 3 confirmed | K-ui-apps-008, M-install-ui-003, M-install-ui-004 | **HUD Apps (UI Apps) - Structure & app.json**, **Vue UI Mods (game README, 0.40.6)** |
| BG-UI-010 | Put `modInfo` in a plain `<script>` block and undo every registration in `onUnload`. | should | install | 2 | 2 confirmed | M-install-ui-002, M-install-ui-005 | **Vue UI Mods (game README, 0.40.6)** |
| BG-UI-011 | Do not invent stream keys; check them in DevTools (`-cefdev`, then Ctrl+U) or in the install. | should | docs | 3 | 3 confirmed | K-ui-apps-035, K-ui-apps-022, K-ui-apps-023 | **HUD App Data Flow (Streams, bngApi & guihooks)**, **HUD Apps (UI Apps) - Structure & app.json** |
| BG-UI-012 | Pair every stream add with a remove. | should | docs | 1 | 1 confirmed | K-ui-apps-031 | **HUD App Data Flow (Streams, bngApi & guihooks)** |
| BG-UI-013 | Since 0.39 `guihooks.trigger` reaches only the main UI, not in-car screens. | should | docs | 1 | 1 confirmed | K-ui-apps-043 | **HUD App Data Flow (Streams, bngApi & guihooks)** |
| BG-UI-014 | Translations go in `locales/translations/<lang>/<modid>.translation.json`, with the same file name in every language folder and `en-US` present. | must | docs+install | 5 | 4 confirmed, 1 partly | K-ui-apps-057, K-ui-apps-058, M-install-ui-014, M-install-ui-015, K-ui-apps-059 (correction) | **Translations & Locales for Mods** |
| BG-UI-015 | The game ignores files in the translation folders whose names do not end in `.translation.json` or `.translations.json`. | should | docs+install | 2 | 1 confirmed, 1 partly | M-install-ui-014, K-ui-apps-059 (correction) | **Translations & Locales for Mods** |
| BG-UI-016 | Never ship a whole `locales/<lang>.json`. | must | docs+install | 3 | 2 confirmed, 1 partly | K-ui-apps-057, M-install-ui-014, K-ui-apps-062 (correction) | **Translations & Locales for Mods** |

## 9. Gameplay content (details: `04 - Configs, Lua & Gameplay/`)

| ID | Rule | Strength | Evidence | Claims | Status | Claim IDs | Ledger section |
| :--- | :--- | :--- | :--- | ---: | :--- | :--- | :--- |
| BG-GAME-001 | Missions go in `gameplay/missions/<level>/<missionType>/<id>/info.json` with `.flow.json` next to it. | must | docs | 4 | 4 confirmed | I-gameplay-automation-003, I-gameplay-automation-004, H-levels-022, E-versions-ui-gameplay-045 | **Missions & Legacy Scenarios**, **Level Folder Anatomy & info.json**, **Flowgraph & Missions** |
| BG-GAME-002 | Copy mission `info.json` keys from an official mission in the user's install (all 544 official ones share 16 keys). | should | docs+install | 2 | 2 confirmed | M-install-ui-012, I-gameplay-automation-013 | **Missions & Legacy Scenarios** |
| BG-GAME-003 | Scenarios under `levels/<level>/scenarios/` are legacy. | should | docs | 2 | 2 confirmed | I-gameplay-automation-014, I-gameplay-automation-015 | **Missions & Legacy Scenarios** |

## 10. Packing and publishing (details: `12 - Publishing & Support/`)

| ID | Rule | Strength | Evidence | Claims | Status | Claim IDs | Ledger section |
| :--- | :--- | :--- | :--- | ---: | :--- | :--- | :--- |
| BG-PUB-001 | Zip names use letters, digits, `_` and `-` only, and carry no version number. | must | docs | 1 | 1 confirmed | L-publishing-038 | **Mod Repository Submission & Rules** |
| BG-PUB-002 | Zip names must be unique (add your username) and stay the same for every update. | must | docs | 3 | 3 confirmed | L-publishing-027, L-publishing-045, L-publishing-046 | **Avoiding Overwrites & Mod Conflicts**, **Mod Repository Submission & Rules** |
| BG-PUB-003 | Never ship a file at the same path as a game file unless replacing it is the point of the mod; rename copied parts, meshes and materials. | must | docs | 6 | 6 confirmed | L-publishing-018, L-publishing-019, L-publishing-020, L-publishing-021, L-publishing-022, L-publishing-024 | **Avoiding Overwrites & Mod Conflicts** |
| BG-PUB-004 | `lint_mod.py` reports `[OVERWRITE]` for files that replace game files when the index exists. | advice | policy | 0 |  |  |  |
| BG-PUB-005 | No readme or unused files in a repository zip. | should | docs | 1 | 1 confirmed | L-publishing-040 | **Mod Repository Submission & Rules** |
| BG-PUB-006 | Only ship assets you made or have permission to use (Modding Guidelines), and credit their authors (the forum Mods-section rules require credits). | should | docs | 3 | 3 confirmed | L-publishing-037, L-publishing-054, L-publishing-096 | **Mod Repository Submission & Rules**, **Mod Licensing, EULA & Asset Rights** |
| BG-PUB-007 | Read `<userfolder>/beamng.log` for errors and "duplicate files found" before calling a mod ready. | should | docs | 3 | 3 confirmed | L-publishing-026, L-publishing-041, L-publishing-078 | **Avoiding Overwrites & Mod Conflicts**, **Mod Repository Submission & Rules**, **User Folder, Mods Manager & Troubleshooting** |

---


# Section: 10 - Script Mods & Protocols

## Cross-VM Messaging (GELUA, VLUA & UI)

<!-- beamgraph:status:start -->
> [!success] Checked: 12 statements, last on 2026-12-14
> 12 confirmed. 1 of them measured in a game install. Details in **the list at the end**.
<!-- beamgraph:status:end -->

> Researched 2026-12-14 · Game version in sources: not stated (docs site navigation shows 0.40.2.0). Inline markers like [S1] point to the Sources list at the end of this note.

BeamNG runs several separate Lua and UI worlds at once: one game-engine Lua (GELUA), one vehicle Lua (VLUA) per spawned vehicle, and HTML/JS UIs. They share no memory, so a script mod that touches more than one of them has to send messages. Usually that is a string of Lua code queued into the other VM, or a named event pushed to the UI. Use this note whenever your GE extension needs to read or change something in a vehicle, or show something in the UI. Background: **Virtual Machines (VLUA, GELUA & UI)**; extension basics: **Lua Extensions & Script Mods**.

## The three worlds

- VLUA: one per vehicle, its own thread, code under `/lua/vehicle/` [S1].
- GELUA: a single instance on the main thread (career, traffic, replays…), code under `/lua/ge/` [S1].
- UI: HTML/JavaScript, each UI in its own process, code under `/ui/` [S1].
- All messaging is asynchronous. The engine has no mutexes or shared-memory primitives, by design [S1].
- Keep calculations in Lua and let the UI only display results [S2].

## Who calls what

| From → To | Function |
|---|---|
| UI → GELUA | `bngApi.engineLua('<lua>')` [S1] |
| VLUA → GELUA | `obj:queueGameEngineLua('<lua>')` [S1] |
| GELUA → one vehicle | `be:getPlayerVehicle(0):queueLuaCommand('<lua>')` [S1] |
| GELUA → all vehicles | `be:queueAllObjectLua('<lua>')` [S1] |
| VLUA → all vehicles | `BeamEngine:queueAllObjectLua('<lua>')` [S1] |
| VLUA → all but one | `BeamEngine:queueAllObjectLuaExcept('<lua>', exceptObjectID)` [S1] |
| GELUA or VLUA → UI | `guihooks.trigger("eventName", ...)` [S1]; since 0.39 only the main UI receives it, not vehicle HTML textures [S6] |
| UI → UI | `$scope.$emit("eventName")`; listen with `$scope.$on("eventName", fn)` [S1] |

Mailboxes (GELUA → VLUA, polled): GELUA writes with `be:sendToMailbox("address", data)` and VLUA reads with `obj:getLastMailbox("address")`. Reading does not clear the box, so the vehicle must poll to see changes [S1].

Example (own code): a GE extension asks the player's vehicle to send its speed electrics value back to GE.

```lua
-- inside a GE extension
local function askSpeed()
  local veh = getPlayerVehicle(0)
  if not veh then return end
  veh:queueLuaCommand('obj:queueGameEngineLua("myAuthor_hello.onSpeed(" .. tostring(electrics.values.wheelspeed or 0) .. ")")')
end
```

The functions used are the ones documented above [S1][S3]. `wheelspeed` is a documented electrics value (m/s at the wheels; see **Vehicle Lua (vlua) & Electrics**).

## UI apps and streams

HUD apps (called UI apps before 0.39) get vehicle data from streams (`StreamsManager.add` and the `streamsUpdate` event) [S4]. Files, `app.json` and the 0.39 Vue/Angular status are in **HUD Apps (UI Apps) - Structure & app.json**, and the data flow is in **HUD App Data Flow (Streams, bngApi & guihooks)**.

## Performance rules for messaging

- Avoid crossing VMs when you can. The docs call sending every graphics frame really bad [S3].
- Compute in VLUA and send the result instead of raw data [S3].
- Mailboxes are an option if they fit [S3].
- In GELUA prefer `getPlayerVehicle()`, `getAllVehicles()`, `vehiclesIterator()` and `activeVehiclesIterator()` over `be:getPlayerVehicle()`, which the docs say adds GC work [S3].
- Send UI updates at UI rate (`onGuiUpdate`) instead of every frame when a visual doesn't need more [S3].

## Common mistakes

- Expecting a return value from `queueLuaCommand`. Calls are asynchronous, so reply by queueing code back [S1].
- Using `lua/common/` as a message channel. It is only a shared library folder [S1].
- Pushing data to the UI or between VMs every frame [S3].
- Doing maths in JS instead of Lua [S2].

## For AI agents

- Command strings are Lua source. Quote and `tostring()` values carefully, and prefer short calls into an extension function.
- GE → vehicle: `getPlayerVehicle(0)` or `be:getPlayerVehicle(0)`, then `:queueLuaCommand(str)`.
- Vehicle → GE: `obj:queueGameEngineLua(str)`.
- Lua → UI: `guihooks.trigger(name, payload)`. UI → GE: `bngApi.engineLua(str)`.
- Verify function names by grepping `lua/ge/` and `ui/` in the user's install. The docs give no full API list.

## Unconfirmed

- `bngApi.activeObjectLua(cmd, callback)` (UI → player vehicle) is not on the official VM page, which lists UI → VLUA only "via `bngApi.engineLua`" [S1]. It exists in game 0.40.6.0: `ui/ui-vue/src/bridge/libs/BeamNGAPI.js` defines it to send the command to the active vehicle's Lua (with an optional callback), and stock apps such as CruiseControl and TorqueCurve call it.
- Whether `getPlayerVehicle(0)` takes the same argument as `be:getPlayerVehicle(0)`. The performance page names it without a signature [S3].

## Sources
- [S1] Virtual Machines: https://documentation.beamng.com/modding/programming/virtualmachines/ (official)
- [S2] Languages: https://documentation.beamng.com/modding/programming/languages/ (official)
- [S3] Improving framerate: https://documentation.beamng.com/modding/programming/performance/ (official)
- [S4] Creating an app: https://documentation.beamng.com/modding/ui/app_creation/ (official)
- [S5] Forum thread on getting the car name into a UI app (2018, includes a BeamNG Team reply): https://www.beamng.com/goto/post?id=950938 (community)
- [S6] BeamNG.drive v0.39 Release Notes: https://beamng.com/game/news/patch/beamng-drive-v0-39/ (patch-notes)

<!-- beamgraph:sources:start -->

---

## Sources & verification status

Checked claim by claim on 2026-12-14: 12 confirmed. Anything not listed here has not been checked yet. Full table: **Verification Ledger**.

**Confirmed**

- UI -> GELUA: bngApi.engineLua('...'); VLUA -> GELUA: obj:queueGameEngineLua('...'). ([official docs](https://documentation.beamng.com/modding/programming/virtualmachines/))
- GELUA -> one vehicle: be:getPlayerVehicle(0):queueLuaCommand('...'); all vehicles: be:queueAllObjectLua. ([official docs](https://documentation.beamng.com/modding/programming/virtualmachines/))
- VLUA -> all vehicles: BeamEngine:queueAllObjectLua; all but one: BeamEngine:queueAllObjectLuaExcept(cmd, id). ([official docs](https://documentation.beamng.com/modding/programming/virtualmachines/))
- guihooks.trigger('event') sends events from VLUA or GELUA to UI; UI uses $scope.$emit / $scope.$on. ([official docs](https://documentation.beamng.com/modding/programming/virtualmachines/))
- Mailboxes: be:sendToMailbox(addr,data) in GELUA, obj:getLastMailbox(addr) in VLUA; reading doesn't clear; recipient polls. ([official docs](https://documentation.beamng.com/modding/programming/virtualmachines/))
- All VM communication is asynchronous; no mutexes/shared memory. ([official docs](https://documentation.beamng.com/modding/programming/virtualmachines/))
- Keep calculations in Lua; UI only displays. ([official docs](https://documentation.beamng.com/modding/programming/languages/))
- UI apps are AngularJS 1.5.8 directives in beamng.apps using StreamsManager.add and 'streamsUpdate'. ([official docs](https://documentation.beamng.com/modding/ui/app_creation/))
- Required app.json fields: name, author, version, description, directive, domElement, css. ([official docs](https://documentation.beamng.com/modding/ui/app_creation/))
- Avoid cross-VM sends; per-frame sending is really bad; compute in VLUA and send results. ([official docs](https://documentation.beamng.com/modding/programming/performance/))
- Prefer getPlayerVehicle/getAllVehicles/vehiclesIterator/activeVehiclesIterator over be:getPlayerVehicle in GELUA. ([official docs](https://documentation.beamng.com/modding/programming/performance/))
- bngApi.activeObjectLua sends Lua to the player vehicle from UI. (game install: ui/ui-vue/src/bridge/libs/BeamNGAPI.js activeObjectLua; used in 9 ui/modules/apps/*/app.js and ui-vue dist bundles). Measured: bngApi.activeObjectLua sends a command to the active vehicle Lua, with optional callback.

<!-- beamgraph:sources:end -->

---

## Custom Input Actions & Key Bindings

<!-- beamgraph:status:start -->
> [!success] Checked: 20 statements, last on 2026-12-14
> 19 confirmed, 1 corrected after the check. 1 of them measured in a game install. Details in **the list at the end**.
<!-- beamgraph:status:end -->

> Researched 2026-12-14 · Game version in sources: features dated 0.7.0.0 and 0.25 on the pages; pages modified 2022–2026. Inline markers like [S1] point to the Sources list at the end of this note.

When a mod needs a key (or button, or axis) to do something, it defines an action in a JSON file and separately ships a binding that ties a control on a device to that action. The action says what Lua runs and where. The binding says which key. Action maps decide which bindings are active and in what priority. Use this note to add a hotkey for a GE script mod, or a vehicle-only control (winch, cannon, light bar) for a vehicle mod.

## Words

- Control: one key, button or axis. Action: an in-game activity. Binding: control → action(s). Action map: a group of bindings switched and prioritised together. InputMap: a file with one controller's bindings [S1].
- Default inputmaps are `.json`. A user's changes are stored as `.diff` (added, removed or changed bindings relative to the defaults) [S1][S2].

## 1. Defining actions

Regular (global) actions:
- Folder: `lua/ge/extensions/core/input/actions/*.json`. A mod adds its own new file there (e.g. `myMod.json`) and the actions appear in Options → Controls [S3].
- Categories are defined in `lua/ge/extensions/core/input/categories.lua` [S3].

Vehicle-specific actions (active only while that vehicle is driven):
- `vehicles/<vehicle_dir>/input_actions.json`, plus any `input_actions*.json` in the same folder. Since 0.7.0.0 the game reads all matching files, so add a suffixed file instead of replacing the original [S3][S4].

Keys of one action (the action name is the object key):

| Key | Required | Meaning |
|---|---|---|
| `title`, `desc` | yes | short name; description of about one sentence [S3] |
| `order` | yes | menu order, lower first [S3] |
| `cat` | yes for regular, optional vehicle-specific (default `"vehicle_specific"`) | category, cosmetic [S3] |
| `isBasic` | no (default `true`) | `false` hides it unless "List advanced bindings too" is ticked [S3] |
| `isCentered` | no (default `false`) | `false` → 0..1, `true` → -1..+1 [S3] |
| `ctx` | no (regular default `"tlua"`, vehicle default `"vlua"`) | where the code runs [S3] |
| `actionMap` | no (regular `"Normal"`, vehicle `"VehicleSpecific"`) | which action map gets the binding [S3] |
| `onDown`, `onUp`, `onChange`, `onRelative` | at least one | Lua code strings; axes only fire `onChange`; `onRelative` is for mouse movement [S3] |

Contexts: `tlua` (game engine Lua), `vlua` (active vehicle), `bvlua` (all vehicles), `elua` (async engine Lua, legacy/special). `ui`, `ts` and `slua` are deprecated [S3].

The game replaces these placeholders in the code string: `VALUE` (1 down, 0 up, float on change), `FILTERTYPE` (0 key, 1 pad, 2 direct), `PLAYER` (multiseat index), plus `ANGLE`, `LOCKTYPE`, `OSCLOCKHP` and `VEHICLEID` [S3][S4].

Example (own code), `lua/ge/extensions/core/input/actions/myAuthor_hello.json`:

```json
{
  "myAuthor_hello_toggle": {
    "cat": "gameplay",
    "order": 1,
    "title": "Toggle Hello overlay",
    "desc": "Shows or hides the Hello mod overlay.",
    "ctx": "tlua",
    "onDown": "myAuthor_hello.toggle()"
  }
}
```

`"gameplay"` is a placeholder category. Pick a real one from `categories.lua` in the install.

## 2. Making the action do something (vehicle side)

- The simplest way is to set an electrics value, e.g. `onChange` → `electrics.values.myInput = VALUE`, then reference it from JBeam (`"inputSource"` in hydros, `"control"` in thrusters) [S4]. Electrics basics are in **Vehicle Lua (vlua) & Electrics**.
- You can also call vehicle Lua directly, e.g. `input.event(...)` [S4], or a function exported from `vehicles/<vehicle>/lua/<file>.lua` [S4]. See **Lua Extensions & Script Mods**.
- Clickable cabin controls use `*.interaction.json` (same action-code format, `fileversion` 2, `actions` object), linked from JBeam `triggerEventLinks2` [S5]. The JBeam side is in **Triggers2 & Interaction Maps**.
- The official reference example is the `cannon` vehicle (`content/vehicles/cannon.zip` in the install) [S4].

## 3. Action maps

- Default priority (top wins): GlobalActionMap, MenuActionMap, GuiActionMap, (pushed maps go here), VehicleSpecificActionMap, VehicleCommonActionMap, NormalActionMap [S6].
- An `actionMap` value `"FunStuff"` creates `FunStuffActionMap`. Custom maps start inactive. Push one from GE Lua with `scenetree.findObject("FunStuffActionMap"):push()` and remove it with `:pop()` [S6].
- `"MenuIndependent"` gives the action its own map [S3].
- Debug: run `dump(ActionMap:getList())` in the GE console [S6].

## 4. Shipping default bindings

- File names are `<device><Suffix>.json`, where device is `keyboard`, `mouse`, `xidevice`, `joystick`, `wheel`, `gamepad`, `vinput`, or an 8-hex pidvid. The optional suffix exists since 0.25 so mods don't collide (e.g. `keyboardMyMod.json`) [S2][S4].
- Regular bindings go in `settings/inputmaps/*.json`, vehicle bindings in `vehicles/<vehicle_dir>/inputmaps/*.json` [S2].
- Content: a JSON object with a `"bindings"` array. Each entry has `"action"` and `"control"`, and optionally `"filterType"` and others [S2].
- Recommended workflow: bind the action in Options → Controls, take the `.diff` the game writes to the user folder (`settings/inputmaps/…`), rename it to `.json` with a suffix, and put it in the mod [S2][S4].
- Deleting all `.diff` files resets a user to the defaults [S2].

## Common mistakes

- Overriding the stock `input_actions.json`. It breaks with game updates; add a suffixed file instead [S3][S4].
- Non-unique action names. Names must be globally unique for regular actions and unique per vehicle for vehicle actions [S3].
- Shipping no binding file. Users then have to bind the action manually before anything works [S3][S4].
- Using `onDown`/`onUp` for an axis (only `onChange` fires) [S4].
- Copying the docs' vehicle sample with its trailing comma. Strict JSON rejects it [S4].
- Forgetting to push a custom action map [S6].

## For AI agents

- Global action: new file in `lua/ge/extensions/core/input/actions/`, `ctx:"tlua"`, action names prefixed with the mod id.
- Vehicle action: `vehicles/<dir>/input_actions_<mod>.json`, default `ctx:"vlua"`.
- Bindings: `settings/inputmaps/keyboard<ModSuffix>.json` or `vehicles/<dir>/inputmaps/keyboard<ModSuffix>.json`, `{"bindings":[{"action":..,"control":..}]}`.
- Validate JSON strictly, check that the category exists in `categories.lua`, and check `ActionMap:getList()` if the key does nothing.

## Unconfirmed

- The exact `control` string syntax for keyboard keys (e.g. how "ctrl" modifiers are written) is not on the pages opened. Copy it from a `.diff` the game writes.
- Adding a new category: a community forum post says to set `extensions.core_input_categories.<name>` with `order`, `icon`, `title`, `desc` from modScript.lua [S7]. Game 0.40.6.0 code supports the idea: `lua/ge/extensions/core/input/categories.lua` just returns a plain table of categories (stock entries carry `order`, `icon`, `title`, some `simplemenu`), `actions.lua` warns about any action whose `cat` is not a key in that table, and `bindings.lua` sends the table to the UI. A new entry must exist before the actions load. Not tested in game.

## Sources
- [S1] Input Introduction: https://documentation.beamng.com/modding/input/introduction/ (official)
- [S2] Bindings: https://documentation.beamng.com/modding/input/bindings/ (official)
- [S3] Actions: https://documentation.beamng.com/modding/input/actions/ (official)
- [S4] Vehicle-Specific Bindings: https://documentation.beamng.com/modding/input/vehicle-specific-bindings/ (official)
- [S5] Interaction Maps: https://documentation.beamng.com/modding/input/interaction-maps/ (official)
- [S6] Action Maps: https://documentation.beamng.com/modding/input/action-maps/ (official)
- [S7] "lua modScript documentation" forum thread: https://www.beamng.com/posts/1879215 (community)

<!-- beamgraph:sources:start -->

---

## Sources & verification status

Checked claim by claim on 2026-12-14: 1 partly right, 19 confirmed. Anything not listed here has not been checked yet. Full table: **Verification Ledger**.

**Partly right**

- A new input category can be added by setting extensions.core_input_categories.<name>. (game install: lua/ge/extensions/core/input/categories.lua (returns plain table), actions.lua (validates cat), bindings.lua (sends to UI)). Measured: Category module is a plain mutable table checked by actions and sent to UI, so adding a key should work; must precede action load. Not tested in game.. **Correction:** Code supports adding a key to core_input_categories (order, icon, title) before actions load; untested in game.

**Confirmed**

- Default inputmaps are .json; user changes are .diff files relative to defaults. ([official docs](https://documentation.beamng.com/modding/input/introduction/))
- Regular actions are defined in lua/ge/extensions/core/input/actions/*.json; mods add new files there. ([official docs](https://documentation.beamng.com/modding/input/actions/))
- Action categories are defined in lua/ge/extensions/core/input/categories.lua. ([official docs](https://documentation.beamng.com/modding/input/actions/))
- Vehicle-specific actions: vehicles/<dir>/input_actions.json plus input_actions*.json, all read since 0.7.0.0. ([official docs](https://documentation.beamng.com/modding/input/vehicle-specific-bindings/))
- Mandatory action keys: title, desc, order; cat mandatory for regular actions. ([official docs](https://documentation.beamng.com/modding/input/actions/))
- isBasic default true; isCentered default false (0..1) vs true (-1..1). ([official docs](https://documentation.beamng.com/modding/input/actions/))
- ctx defaults: tlua for regular, vlua for vehicle-specific; also bvlua, elua; ui/ts/slua deprecated. ([official docs](https://documentation.beamng.com/modding/input/actions/))
- At least one of onDown/onUp/onChange/onRelative; axes only trigger onChange. ([official docs](https://documentation.beamng.com/modding/input/actions/))
- Placeholders VALUE, FILTERTYPE, PLAYER, ANGLE, LOCKTYPE, OSCLOCKHP, VEHICLEID are substituted in code. ([official docs](https://documentation.beamng.com/modding/input/actions/))
- An action can set electrics.values.X = VALUE, used in JBeam as inputSource (hydros) or control (thrusters). ([official docs](https://documentation.beamng.com/modding/input/vehicle-specific-bindings/))
- *.interaction.json uses the same action-code format, fileversion 2, linked via triggerEventLinks2. ([official docs](https://documentation.beamng.com/modding/input/interaction-maps/))
- The official cannon vehicle is the recommended reference example. ([official docs](https://documentation.beamng.com/modding/input/vehicle-specific-bindings/))
- Action map priority: Global, Menu, Gui, pushed, VehicleSpecific, VehicleCommon, Normal. ([official docs](https://documentation.beamng.com/modding/input/action-maps/))
- Custom actionMap 'X' becomes XActionMap, starts inactive, push via scenetree.findObject(name):push(). ([official docs](https://documentation.beamng.com/modding/input/action-maps/))
- dump(ActionMap:getList()) shows active/inactive maps. ([official docs](https://documentation.beamng.com/modding/input/action-maps/))
- Binding file names: device type or pidvid plus optional suffix (since 0.25), e.g. keyboardMyMod.json. ([official docs](https://documentation.beamng.com/modding/input/bindings/))
- Binding files hold a 'bindings' array of {action, control, ...}; .diff may have 'removed'. ([official docs](https://documentation.beamng.com/modding/input/bindings/))
- Create bindings in Options->Controls, rename the .diff to .json and ship it in vehicles/<dir>/inputmaps/. ([official docs](https://documentation.beamng.com/modding/input/vehicle-specific-bindings/))
- Overriding stock input_actions.json is discouraged; names must be unique. ([official docs](https://documentation.beamng.com/modding/input/actions/))

<!-- beamgraph:sources:end -->

---

## Lua Debugging, Logs & Reloading

<!-- beamgraph:status:start -->
> [!success] Checked: 14 statements, last on 2026-12-14
> 14 confirmed. 1 of them measured in a game install. Details in **the list at the end**.
<!-- beamgraph:status:end -->

> Researched 2026-12-14 · Game version in sources: Lua debugger "0.27 and after"; other pages not version-stamped (docs site shows 0.40.2.0). Inline markers like [S1] point to the Sources list at the end of this note.

Script mod work is mostly a loop: edit a Lua file, reload the right VM, read the console or log, and repeat. This note lists the documented keys for reloading each VM, how to write log lines, how to open the consoles, the launch arguments that help with logging and debugging, and BeamNG's VS Code Lua debugger. Read it before you start a script mod, and point users here when they need to send you a log.
Debug overlays and camera keys are in **Hotkeys & Debug Overlays**; the VM overview is in **Virtual Machines (VLUA, GELUA & UI)**.

## Reloading while you work

| Key | Action name | Reloads |
|---|---|---|
| Ctrl+L | `lua_reload` | GELUA [S1][S2] |
| Ctrl+R | `reload_vehicle` | the selected vehicle's VLUA (vehicle reload) [S1][S2] |
| Ctrl+Shift+R | `reload_all_vehicles` | all vehicles [S1][S2] |
| F5 | `cefdev_reload_ui` | the main UI [S1][S2] |

- Reloads try to keep the previous state. Extensions can help with `M.state` / `onSerialize` (see **Lua Extensions & Script Mods**) [S1][S3].
- If buggy code breaks the reload system itself, quit the game fully and restart it [S4].

## Consoles

- In-game system console: `~` on US layouts. On other layouts, find "Toggle System Console" (`toggleConsoleNG`) under Options → Controls → Bindings → General Debug [S4][S2].
- UI (CEF) console: Ctrl+U (`cefdev_console_toggle`) [S2]. The `-cefdev` launch argument enables the HTML UI developer tools [S5].
- `-console` opens a separate window with the log and a Lua prompt (Windows) [S5].
- The standalone tool `Bin64/console.x64.exe` runs Lua strings (`cmd "<lua>"`) or files outside the game. Its doc is marked incomplete [S6].

## Writing log lines

- `log(level, origin, message)` with levels `E`, `W`, `I` (the standalone console doc also lists `D`) [S4][S6].
- `dump(...)` and `print(...)` also log. The Debugging page says both log "with the highest severity level" but does not say which level that is [S4].
- Put at least one variable in each message so the line is useful later, e.g. `log("W", "myAuthor_hello", "bad id: " .. tostring(id))` (own example) [S4].

## The log file

- The game writes `beamng.log`. `-loglevel <level>` sets the minimum level written to it [S5].
- Other logging switches: `-logeverything`, `-loglevelWhitelist`, `-loglevelBlacklist`, `-noLogsLimit`, `-flushLogErrors` (flushes after every line, which helps when a crash cuts the log short) [S5].
- For support tickets BeamNG prefers a Support ID (an archive of logs, mod list and settings) from supportid.beamng.com [S7].
- User folder: on Windows under `%LOCALAPPDATA%/BeamNG`, on Linux `~/.local/share/BeamNG/BeamNG.drive/current`. The reliable way to find it is Launcher → Manage User Folder → Open [S8][S9].

## Useful launch arguments for script work

- `-lua "<code>"`, `-luafile <module>`, `-onLevelLoad_ext <extension>`: run code or load an extension at startup or on each level load [S5].
- `-level <name>`, `-vehicle <name>`: skip the menus for fast test cycles [S5].
- `-safemode`: all mods off, to tell whether your mod is the culprit [S5].
- `-userpath <path>`: a separate, clean user folder for testing [S5].
- `-quitonfatalerror`, `-batch`: for automated runs [S5].
- `-profiling`: Lua profiler from startup [S5].

## Lua debugger (VS Code)

- BeamNG publishes `vscode-lrdb` (LRDB) for breakpoints and stepping. It is available since 0.27 [S10].
- Start the game with `-luadebug` (required) and optionally `-attachOnStart` (the game waits for VS Code). The default port is `21110` [S5][S10].
- From Lua: `attachDebugger(port)`, `detachDebugger()`, `debugBreak()` [S10].
- It only works with the GameEngine Lua VM and is slow. Keep breakpoints few and attach late [S10].
- Breakpoints fail if the file path has double slashes, is relative, or lies outside the VS Code workspace [S10].

## Profiling

- `timeprobe()`, `gcprobe()` and `lua/common/luaProfiler.lua` time sections of code [S3].
- Ctrl+Shift+F → Tools → "Log gelua profile" logs the garbage per GELUA extension for the last frame [S3].
- Test with Options → Display → Limit framerate at 20 FPS [S3].

## Common mistakes

- Pressing Ctrl+L after editing vehicle Lua or a custom protocol. Both need Ctrl+R [S1][S11].
- Log lines with no variable context [S4].
- Expecting the LRDB debugger to stop in vehicle Lua [S10].

## For AI agents

- Ask the user which VM the edited file belongs to (`lua/ge` → Ctrl+L, `lua/vehicle` or `vehicles/*/lua` → Ctrl+R, `ui/` → F5).
- Ask for `beamng.log` from the user folder (or a Support ID), then grep for your mod's `origin` string and for `E` lines.
- To isolate mod conflicts, suggest `-safemode`, then enable mods one at a time.
- Use `-flushLogErrors` when the game crashes before the log ends.

## Unconfirmed

- Where `beamng.log` sits: on a Windows Steam install of 0.40.6.0 it is directly in the user folder's `current/` folder (`%LOCALAPPDATA%\BeamNG\BeamNG.drive\current\beamng.log`), next to `beamng.1.log` to `beamng.3.log` from earlier sessions. The official pages only say "the user folder" (see **User Folder, Mods Manager & Troubleshooting**).

## Sources
- [S1] Virtual Machines: https://documentation.beamng.com/modding/programming/virtualmachines/ (official)
- [S2] Default Keyboard Bindings: https://documentation.beamng.com/modding/input/default-keyboard-bindings/ (official)
- [S3] Improving framerate: https://documentation.beamng.com/modding/programming/performance/ (official)
- [S4] Debugging: https://documentation.beamng.com/modding/programming/debugging/ (official)
- [S5] Launch Arguments: https://documentation.beamng.com/modding/programming/launch_arguments/ (official)
- [S6] Lua Console (standalone): https://documentation.beamng.com/modding/programming/console/ (official)
- [S7] How to report issues: https://documentation.beamng.com/support/reporting_issues/ (official)
- [S8] User Folder: https://documentation.beamng.com/support/userfolder/ (official)
- [S9] User Files (support portal): https://beamng.com/game/support/portal/user-files/userfolder/ (official)
- [S10] vscode-lrdb Readme_BeamNG.md: https://github.com/BeamNG/vscode-lrdb/blob/master/Readme_BeamNG.md (official-github)
- [S11] Protocols: https://documentation.beamng.com/modding/protocols/ (official)

<!-- beamgraph:sources:start -->

---

## Sources & verification status

Checked claim by claim on 2026-12-14: 14 confirmed. Anything not listed here has not been checked yet. Full table: **Verification Ledger**.

**Confirmed**

- Ctrl+L reloads GELUA, Ctrl+R the vehicle, Ctrl+Shift+R all vehicles, F5 the UI. ([official docs](https://documentation.beamng.com/modding/input/default-keyboard-bindings/))
- Reloads try to restore previous state. ([official docs](https://documentation.beamng.com/modding/programming/virtualmachines/))
- If buggy code breaks reload, restart the game. ([official docs](https://documentation.beamng.com/modding/programming/debugging/))
- ~ toggles the system console (toggleConsoleNG); Ctrl+U the UI console. ([official docs](https://documentation.beamng.com/modding/input/default-keyboard-bindings/))
- log(level, origin, msg) with E/W/I; dump and print log at highest severity. ([official docs](https://documentation.beamng.com/modding/programming/debugging/))
- -loglevel sets the minimum level written to beamng.log; -flushLogErrors flushes each message. ([official docs](https://documentation.beamng.com/modding/programming/launch_arguments/))
- -console opens a log window with Lua prompt (Windows); -cefdev enables UI devtools; -safemode disables all mods. ([official docs](https://documentation.beamng.com/modding/programming/launch_arguments/))
- Bin64/console.x64.exe runs Lua strings or files outside the game. ([official docs](https://documentation.beamng.com/modding/programming/console/))
- Support ID archives logs, mods list and settings for support. ([official docs](https://documentation.beamng.com/support/reporting_issues/))
- User folder: Windows %LOCALAPPDATA%/BeamNG; Linux ~/.local/share/BeamNG/BeamNG.drive/current; open via Launcher. ([official docs](https://documentation.beamng.com/support/userfolder/))
- LRDB debugger: -luadebug required, -attachOnStart optional, port 21110, since 0.27, GE VM only. ([official GitHub repo](https://github.com/BeamNG/vscode-lrdb/blob/master/Readme_BeamNG.md))
- Lua API attachDebugger(port), detachDebugger(), debugBreak(). ([official GitHub repo](https://github.com/BeamNG/vscode-lrdb/blob/master/Readme_BeamNG.md))
- timeprobe(), gcprobe(), lua/common/luaProfiler.lua and Ctrl+Shift+F > Tools > Log gelua profile for profiling. ([official docs](https://documentation.beamng.com/modding/programming/performance/))
- Exact folder of beamng.log inside the user folder. (game install: %LOCALAPPDATA%/BeamNG/BeamNG.drive/current/). Measured: Windows Steam install, game 0.40.6.0: beamng.log and beamng.1.log to beamng.3.log are in current/, not in a version subfolder.

<!-- beamgraph:sources:end -->

---

## Lua Extensions & Script Mods

<!-- beamgraph:status:start -->
> [!success] Checked: 30 statements, last on 2026-12-14
> 28 confirmed, 2 corrected after the check. 7 of them measured in a game install. Details in **the list at the end**.
<!-- beamgraph:status:end -->

> Researched 2026-12-14 · Game version in sources: not stated on the official pages (docs site shows 0.40.2.0 patch notes in its navigation); forum sources are from 2024–2025. Inline markers like [S1] point to the Sources list at the end of this note.

A "script mod" adds behaviour with Lua code instead of (or on top of) new vehicle physics. In BeamNG the unit of Lua code is an extension: a Lua file that returns a table of functions, which the game loads by name and then calls through event hooks. Use this note when you want a mod that runs code in the game engine (traffic tweaks, UI helpers, gameplay logic) or a small piece of Lua attached to one vehicle. How the separate Lua worlds talk to each other is in **Cross-VM Messaging (GELUA, VLUA & UI)**; background on the VMs themselves is in **Virtual Machines (VLUA, GELUA & UI)**.

## Where the files go

- An extension file goes in one of three folders inside the mod. The folder decides which Lua VM can use it [S1]:
  - `lua/ge/extensions/`: game engine Lua (GELUA)
  - `lua/vehicle/extensions/`: vehicle Lua (VLUA)
  - `lua/common/extensions/`: usable from both
- `lua/ge/` is the GELUA code root, `lua/vehicle/` the VLUA root and `ui/` the UI root. `lua/common/` holds shared libraries; it is not a way to pass messages [S2].
- In a packed zip, `lua` and `scripts` are valid top-level folders. `lua` holds regular Lua code, and `scripts` holds small scripts that are usually there to load Lua extensions [S3]. The first folder inside the zip must be such a content folder, not the mod's name [S3].
- Naming style from the official docs: lowerCamelCase folders and file names, camelCase functions and variables, two-space indentation [S4].

## The `M` module pattern

- An extension is a Lua file that builds a table (by convention called `M`), puts its public functions and data on it, and returns it at the end [S1].
- Other code calls it through the extension's name, e.g. `myMod_myExtension.myFunction()` [S1].
- The extension system is the preferred module mechanism. Plain Lua `module` is deprecated [S4][S5].
- `M.dependencies = { ... }` lists other extensions that load and unload together with yours. Hooks run in dependency order, so dependencies are called first [S1].

Minimal example (own code, follows the documented pattern):

```lua
-- lua/ge/extensions/myAuthor/hello.lua  -> extension name "myAuthor_hello"
local M = {}

local timer = 0

local function onExtensionLoaded()
  log("I", "myAuthor_hello", "loaded")
end

local function onUpdate(dtReal)
  timer = timer + dtReal
end

local function getTimer() return timer end

M.onExtensionLoaded = onExtensionLoaded
M.onUpdate = onUpdate
M.getTimer = getTimer
return M
```

The parameter name of `onUpdate` above is our own choice. The docs only say the hook runs once per graphics frame [S1].

## Loading and unloading

- An extension does nothing until code loads it. `extensions.load("myMod_myExtension")` loads the file `extensions/myMod/myExtension.lua`: the underscore in the name becomes a folder separator [S1].
- `extensions.unload(name)` removes it again. The docs say idle extensions waste resources and cost framerate [S1].
- `extensions.hook("eventName")` calls a function of that name in every loaded extension. Use it to broadcast your own events [S1].
- Avoid calling through `extensions.myMod_myExtension.foo()`. The docs say it costs framerate and silently loads the extension if it was not loaded [S1].
- The launch argument `-onLevelLoad_ext <extension>` loads an extension each time a level finishes loading, which is handy for testing [S6].

### `modScript.lua` (how a mod loads its extension at startup)

The official packing page only says the `scripts` folder holds basic scripts usually used to load Lua extensions [S3]. The game's own code and a test in game 0.40.6.0 fill in the rest [I1]:

- `core/modmanager.lua` searches `/scripts/` recursively for files named `modScript.lua` and runs each one once the mod manager is ready. The usual place is `scripts/<uniqueModName>/modScript.lua` [I1][S7][S9].
- A comment in that code marks loading extensions from a modScript as deprecated but kept for backward compatibility. It still works: a test mod's extension loaded this way on 0.40.6.0 [I1].
- If a modScript calls `extensions.load("<name>")` without first calling `setExtensionUnloadMode("<name>", "manual")`, the game logs a warning ("Please make sure to call setExtensionUnloadMode(...)") and sets manual mode itself after loading [I1].
- Unconfirmed: whether calling only `setExtensionUnloadMode` (without `extensions.load`) is enough to load the extension. Forum posts show both forms [S7][S8].

The form that loads cleanly without the warning (own code, tested on 0.40.6.0):

```lua
-- scripts/myAuthor_hello/modScript.lua
setExtensionUnloadMode("myAuthor_hello", "manual")
extensions.load("myAuthor_hello")
```

## Lifecycle hooks

Officially documented hook names [S1]:

| Name | When / what |
|---|---|
| `onExtensionLoaded` | when the extension is loaded |
| `onUpdate` | once per graphics frame |
| `onGuiUpdate` | once per UI frame |
| `state` | table saved/restored when the Lua VM reloads |
| `onSerialize` | custom save function for VM reloads |
| `dependencies` | other extensions to load with this one |

- The docs say there is no central list of hook names and point to `lua/ge/main.lua` and `lua/common/extensions.lua` in the game install as the reference [S1].
- BeamNG's own debugger example extension uses `onExtensionUnloaded` [S10].
- Vehicle Lua runs at the physics step (2000 Hz, `onPhysicsStep()` in `lua/vehicle/main.lua`) or the graphics step (`onGraphicsStep()`). GELUA runs from `update()` in `lua/ge/main.lua` or the `onGuiUpdate` event. Graphics updates are guaranteed at least 20 Hz [S2].

## Vehicle-side script pieces (not physics)

- A vehicle can carry its own Lua files at `vehicles/<vehicle>/lua/<file>.lua`. Input actions can call functions exported on `M` as `<file>.<function>(...)`, and the engine calls `M.onInit()`, `M.onReset()` and `M.updateGFX(dt)` [S11].
- The game settles the hook names. `lua/vehicle/main.lua` (game 0.41.0.0) loads every file in the vehicle's `lua/` folder as a vehicle extension (the `controller/`, `powertrain/` and `energyStorage/` subfolders excepted), then calls the extension hooks `onInit`, `updateGFX` and `onReset` on them. `init` / `reset` are controller hooks (the game's controller template), so the 2014 blog example that uses `init` [S15] is outdated for these files (see **Vehicle Lua (vlua) & Electrics**).
- Controllers are Lua sub-modules called from the JBeam `controller` section. Each entry starts with a controller name (`fileName` is the documented required argument) [S12][S13]. Vanilla controllers live in the install under `lua/vehicle/controller` [S13]. These pages do not document how to write a custom controller; see **Vehicle Lua (vlua) & Electrics**.

## Common mistakes

- Expecting a file in `lua/ge/extensions/` to run by itself. It must be loaded explicitly [S1].
- Using `extensions.someExt.fn()` as a lazy loader. It costs framerate and loads things you did not mean to load [S1].
- Leaving extensions loaded when idle [S1].
- Zipping the mod's own folder, so `lua/` or `scripts/` is not at the zip root [S3].
- Expecting the game to unload a mod's extensions when the mod is deactivated. In game 0.40.6.0, `deactivateMod` in `lua/ge/extensions/core/modmanager.lua` unmounts the mod, fires the `onModDeactivated` hook and reports the removed files, but it does not unload extensions. Unload them yourself, e.g. in an `onModDeactivated` handler.

## For AI agents

- Extension name `a_b_c` ⇔ file `lua/<vm>/extensions/a/b/c.lua`. Prefix every name with a unique author/mod string.
- Always `local M = {}` … `return M`, and export hooks as `M.onExtensionLoaded`, `M.onUpdate` and so on.
- Load with `extensions.load(name)`, unload with `extensions.unload(name)`, broadcast with `extensions.hook(evt)`.
- Startup loading: `scripts/<modName>/modScript.lua` with `setExtensionUnloadMode("<name>", "manual")` before `extensions.load("<name>")`. The game supports this but marks it as deprecated in a code comment, so check `core/modmanager.lua` in the user's install on newer versions.
- Before using any hook not in the table above, grep `lua/ge/main.lua` and `lua/common/extensions.lua` in the user's install for the name.
- Vehicle-local Lua: `vehicles/<model>/lua/*.lua` exports `updateGFX(dt)` plus `onInit` / `onReset` (Vehicle-Specific Bindings page; confirmed in `lua/vehicle/main.lua`, game 0.41.0.0). `init` / `reset` are only for controllers.

## Unconfirmed

- `onClientStartMission`, `onVehicleSpawned`: not on any official page opened. Forum users report `onVehicleSpawned` firing in GE extensions [S8]. Grep `lua/ge/` in the install before relying on them.

## Checked in the game install (0.40.6.0)

- `onWorldReadyState(state)`: `lua/ge/main.lua` fires it once a level has finished loading and the player vehicle's materials are ready (or after a 5 s timeout), with `state == 2`. That is the only call site in `main.lua`.
- `lua/vehicle/extensions/auto/`: `lua/vehicle/main.lua` loads every module in this folder for each vehicle after the JBeam is parsed. The folder does not exist in the stock install, so it is meant for mods.
- `setExtensionUnloadMode(ext, mode)` is defined in `lua/ge/main.lua` with two modes. `"auto"` (the default) lets the extension be unloaded on map switch, scenario load and similar. `"manual"` adds its name to the manual-unload list, which survives those unloads. After running all modScripts, `core/modmanager.lua` loads every extension on that list.

## Sources

- [I1] `lua/ge/extensions/core/modmanager.lua` in the 0.40.6.0 install, and `beamng.log` from loading a BeamGraph test mod on 2026-12-14 (install)
- [S1] Extensions: https://documentation.beamng.com/modding/programming/extensions/ (official)
- [S2] Virtual Machines: https://documentation.beamng.com/modding/programming/virtualmachines/ (official)
- [S3] Correctly packing mods: https://documentation.beamng.com/modding/mod-support/mod_packing/ (official)
- [S4] Languages: https://documentation.beamng.com/modding/programming/languages/ (official)
- [S5] Programming (developer documentation): https://documentation.beamng.com/modding/programming/ (official)
- [S6] Launch Arguments: https://documentation.beamng.com/modding/programming/launch_arguments/ (official)
- [S7] "lua modScript documentation" forum thread (Aug 2025): https://www.beamng.com/posts/1879215 (community)
- [S8] "onExtensionLoaded not being called" forum thread (2024–2025): https://www.beamng.com/posts/1783639/ (community)
- [S9] Forum bug thread on mod deactivation and modScript (2025): https://www.beamng.com/posts/1861280/ (community)
- [S10] vscode-lrdb Readme_BeamNG.md: https://github.com/BeamNG/vscode-lrdb/blob/master/Readme_BeamNG.md (official-github)
- [S11] Vehicle-Specific Bindings: https://documentation.beamng.com/modding/input/vehicle-specific-bindings/ (official)
- [S12] Controller (vehicle systems): https://documentation.beamng.com/modding/vehicle/vehicle_system/controller/ (official)
- [S13] JBeam controller section: https://documentation.beamng.com/modding/vehicle/sections/controller/ (official)
- [S14] "All About Lua - Tutorial For Beginners" forum thread (Apr 2025): https://www.beamng.com/posts/1935547/ (community)
- [S15] Your first vehicle Lua mod (blog): https://beamng.com/game/news/blog/first-vehicle-lua-mod (official)

<!-- beamgraph:sources:start -->

---

## Sources & verification status

Checked claim by claim on 2026-12-14: 2 partly right, 28 confirmed. Anything not listed here has not been checked yet. Full table: **Verification Ledger**.

**Partly right**

- modScript.lua typically calls load(...) and/or setExtensionUnloadMode(name, 'manual'). ([community](https://www.beamng.com/posts/1879215)). **Correction:** Install 0.40.6.0: the game expects setExtensionUnloadMode(name, 'manual') before extensions.load(name) and warns otherwise (core/modmanager.lua, beamng.log test 2026-12-14).
- setExtensionUnloadMode adds the extension to the list loaded after all mods. (game install: lua/ge/main.lua setExtensionUnloadMode, manualUnloadExtensions, loadManualUnloadExtensions; lua/ge/extensions/core/modmanager.lua modScript handling). Measured: 'manual' adds the name to the manual-unload list kept across map switches; modmanager loads that list after running all modScripts.. **Correction:** setExtensionUnloadMode(ext,'manual') adds it to the manual-unload list, which survives level unloads; modmanager loads that list after all modScripts run. 'auto' removes it.

**Confirmed**

- Extension files go in lua/ge/extensions/, lua/vehicle/extensions/ or lua/common/extensions/ inside a mod; the folder decides which VM can use them. ([official docs](https://documentation.beamng.com/modding/programming/extensions/))
- GELUA code lives under /lua/ge/, VLUA under /lua/vehicle/, UI under /ui/; /lua/common/ holds shared libraries but is not a message channel. ([official docs](https://documentation.beamng.com/modding/programming/virtualmachines/))
- In a packed zip, lua and scripts are valid top-level folders; scripts usually holds basic scripts that load Lua extensions. ([official docs](https://documentation.beamng.com/modding/mod-support/mod_packing/))
- The first folder inside a mod zip must be a content folder (vehicles, lua, scripts...), not the mod name. ([official docs](https://documentation.beamng.com/modding/mod-support/mod_packing/))
- Official code style: lowerCamelCase folders/files, camelCase functions and variables, two-space indent. ([official docs](https://documentation.beamng.com/modding/programming/languages/))
- An extension is a Lua file returning a table conventionally named M whose members are its public API. ([official docs](https://documentation.beamng.com/modding/programming/extensions/))
- Extensions are the preferred module system; Lua module is deprecated. ([official docs](https://documentation.beamng.com/modding/programming/languages/))
- M.dependencies lists extensions loaded/unloaded with yours, and hooks run in dependency order. ([official docs](https://documentation.beamng.com/modding/programming/extensions/))
- extensions.load('myMod_myExtension') loads extensions/myMod/myExtension.lua; extensions are not loaded until code loads them. ([official docs](https://documentation.beamng.com/modding/programming/extensions/))
- extensions.unload removes an extension; idle extensions waste resources and framerate. ([official docs](https://documentation.beamng.com/modding/programming/extensions/))
- extensions.hook('name') calls that function in every loaded extension. ([official docs](https://documentation.beamng.com/modding/programming/extensions/))
- Calling extensions.someExt.fn() is discouraged: lowers framerate and auto-loads the extension. ([official docs](https://documentation.beamng.com/modding/programming/extensions/))
- Launch argument -onLevelLoad_ext <extension> loads an extension each time a level finishes loading. ([official docs](https://documentation.beamng.com/modding/programming/launch_arguments/))
- modScript.lua goes at scripts/<uniqueName>/modScript.lua in the mod. ([community](https://www.beamng.com/posts/1879215))
- The mod manager mounts mod files and runs /scripts/*/modScript.lua. ([community](https://www.beamng.com/posts/1861280/))
- Documented hooks/fields: onExtensionLoaded, onUpdate (per graphics frame), onGuiUpdate (per UI frame), state, onSerialize, dependencies. ([official docs](https://documentation.beamng.com/modding/programming/extensions/))
- There is no central hook list; read lua/ge/main.lua and lua/common/extensions.lua. ([official docs](https://documentation.beamng.com/modding/programming/extensions/))
- onExtensionUnloaded is a hook used in BeamNG's debugger example extension. ([official GitHub repo](https://github.com/BeamNG/vscode-lrdb/blob/master/Readme_BeamNG.md))
- VLUA updates at physics step 2000 Hz (onPhysicsStep) or graphics step (onGraphicsStep); GELUA via update() in lua/ge/main.lua or onGuiUpdate; graphics >= 20 Hz. ([official docs](https://documentation.beamng.com/modding/programming/virtualmachines/))
- Vehicle-local Lua at vehicles/<vehicle>/lua/<file>.lua exports M functions callable from actions; engine calls onInit, onReset, updateGFX(dt). ([official docs](https://documentation.beamng.com/modding/input/vehicle-specific-bindings/))
- Controllers are Lua sub-modules called from the JBeam controller section; fileName is the documented required argument. ([official docs](https://documentation.beamng.com/modding/vehicle/sections/controller/))
- Vanilla controllers live in the install under lua/vehicle/controller. ([official docs](https://documentation.beamng.com/modding/vehicle/sections/controller/))
- Deactivating a mod does not unload its extensions; modders must unload them, e.g. in onModDeactivated. (game install: lua/ge/extensions/core/modmanager.lua deactivateMod). Measured: deactivateMod unmounts, fires onModDeactivated, signals file changes; no extension unload.
- onWorldReadyState(state) fires on level load with state 2 when in a level. (game install: lua/ge/main.lua worldReadyState handling). Measured: Hook fired with state 2 after level load completes and player vehicle materials are ready (or 5 s timeout).
- lua/vehicle/extensions/auto/ files load automatically for all vehicles. (game install: lua/vehicle/main.lua: extensions.loadModulesInDirectory('lua/vehicle/extensions/auto'); folder absent in stock install). Measured: Vehicle main loads every module in that folder for each vehicle after JBeam parsing.
- core/modmanager.lua finds every modScript.lua under /scripts/ (recursive) and runs it after the mod manager is ready (game install: lua/ge/extensions/core/modmanager.lua). Measured: FS:findFiles('/scripts/', 'modScript.lua', -1, ...) then dofile each, after onModManagerReady.
- Loading extensions from modScript is marked deprecated in a code comment but still supported (game install: lua/ge/extensions/core/modmanager.lua). Measured: Comment above the modScript block: deprecated, kept for backward compatibility; extensions.load is wrapped.
- extensions.load in a modScript without a prior setExtensionUnloadMode(name, 'manual') logs a warning; the game then sets manual mode itself (game install: beamng.log, BeamGraph test mod 2026-12-14). Measured: W initDB.modScript warning logged, extension bgtest_hello loaded and logged 'loaded'.

<!-- beamgraph:sources:end -->

---

## UDP Protocols (OutGauge, MotionSim & Custom)

<!-- beamgraph:status:start -->
> [!success] Checked: 13 statements, last on 2026-12-14
> 13 confirmed. Details in **the list at the end**.
<!-- beamgraph:status:end -->

> Researched 2026-12-14 · Game version in sources: custom protocols "since v0.32"; docs site navigation shows 0.40.2.0. Inline markers like [S1] point to the Sources list at the end of this note.

BeamNG.drive can stream live vehicle data over UDP to outside hardware and software such as dashboards, shift lights, motion rigs and wheel-base tools. Two protocols are built in: OutGauge (dashboard data, Live for Speed format) and MotionSim (motion-platform data). Since 0.32 anyone can add their own protocol as a small vehicle-Lua file shipped as a mod. Use this note to hook up external gauges, debug a telemetry tool, or write your own output format.
Custom protocols are vehicle Lua, so the VLUA rules in **Vehicle Lua (vlua) & Electrics** and the reload keys in **Lua Debugging, Logs & Reloading** apply.

## Turning it on

- Enable and configure protocols in the game under Options → Other → Protocols [S1].
- The official page does not state default IPs, ports or send rates (see Unconfirmed).

## OutGauge

- OutGauge uses the same packet layout as Live for Speed's OutGauge, so many existing LFS displays work. Some fields are not filled [S1].
- Fields in order [S1]: `time` (unsigned, always 0), `car` (char[4], `"beam"`), `flags` (unsigned short), `gear` (char: R=0, N=1, 1st=2…), `plid` (char, 0), `speed` (float m/s), `rpm` (float), `turbo` (float, bar), `engTemp` (float, °C), `fuel` (float 0–1), `oilPressure` (float, always 0), `oilTemp` (float, °C), `dashLights` (unsigned, available lights), `showLights` (unsigned, lit lights), `throttle`, `brake`, `clutch` (floats 0–1), `display1`, `display2` (char[16], empty), `id` (int, only sent if an OutGauge ID is set).
- Flag bits used: `OG_TURBO` 8192, `OG_KM` 16384 (unset = miles), `OG_BAR` 32768 (unset = PSI). `OG_SHIFT` and `OG_CTRL` are not implemented [S1].
- Dash-light bits are powers of two, 2^0…2^11. `DL_SHIFT`, `DL_FULLBEAM`, `DL_HANDBRAKE`, `DL_TC`, `DL_SIGNAL_L`, `DL_SIGNAL_R`, `DL_OILWARN`, `DL_BATTERY` and `DL_ABS` work; `DL_PITSPEED`, `DL_SIGNAL_ANY` and `DL_SPARE` are not implemented [S1].
- A BeamNG Team programmer confirmed in 2021 that OutGauge sends plain UDP packets that any UDP socket client can read [S2].

## MotionSim

- The packet starts with the 4-char marker `BNG1` [S1].
- Then come floats, in order: `posX/Y/Z` (world position), `velX/Y/Z`, `accX/Y/Z` (gravity excluded), `upX/Y/Z` (up vector relative to the vehicle), `rollPos/pitchPos/yawPos`, `rollVel/pitchVel/yawVel`, `rollAcc/pitchAcc/yawAcc` [S1].

Reading it (own Python sketch, layout from [S1]). The doc does not state the byte order; little-endian is an assumption.

```python
import socket, struct
s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
s.bind(("127.0.0.1", 4444))          # use the port you set in Options
data, _ = s.recvfrom(1024)
if data[:4] == b"BNG1":
    vals = struct.unpack("<21f", data[4:4 + 84])
    pos, vel, acc = vals[0:3], vals[3:6], vals[6:9]
```

## Custom protocols (0.32+)

- Location: `lua/vehicle/protocols/<name>.lua` inside a mod. During development use `USER_FOLDER/mods/unpacked/<name>/lua/vehicle/protocols/<name>.lua` [S1].
- Use a globally unique name (e.g. company + product). Protocols with the same name overwrite each other [S1].
- Reference implementations are the official files in `<install>/lua/vehicle/protocols/*.lua`, released under BeamNG's open source bCDDL licence. You may use them as references in a mod as long as you follow the bCDDL terms, which the docs page links to but does not list [S1][S3].
- Test by saving and reloading the vehicle with Ctrl+R. Several protocols can run at the same time [S1][S4].
- Package via ESC → Mods → Mods Manager → your mod → PACK, which writes `mods/<name>.zip`. Use UNPACK to edit it again [S1].
- Distribute through the official repository, or tell users to drop the zip unchanged into `USER_FOLDER/mods/` [S1].
- Start each packet with your own unique marker (like `BNG1`) so receivers can ignore packets from other protocols [S1].

## Common mistakes

- Expecting real values in OutGauge `time`, `plid`, `oilPressure` or `display1/2`. They are hardcoded [S1].
- Reading `speed` as km/h. It is m/s [S1].
- Reusing an official protocol's file name, which overwrites it [S1].
- No packet marker in a custom protocol [S1].
- Extracting the packed zip into `mods/` instead of copying the zip [S1].

## For AI agents

- Custom protocol file: `lua/vehicle/protocols/<uniqueName>.lua`. Copy the structure of an official file from the user's install. The required functions are not documented, so read `<install>/lua/vehicle/protocols/` first.
- Reload with Ctrl+R (vehicle Lua), not Ctrl+L.
- OutGauge parser: LFS layout, `gear` offset by +1 (0 = reverse), units m/s, bar, °C.
- MotionSim parser: check `BNG1`, then read 21 floats.
- Ask the user for the IP/port they set in Options → Other → Protocols.

## Unconfirmed

- Default ports: no official value found. Hardware vendors tell users to set `127.0.0.1` and port `4444` (Moza) [S5], and Simucube's guide forwards telemetry to its Tuner on port 4444. Simucube's guide also says SimHub's BeamNG telemetry uses port 63392 [S6], and a BeamNG forum user quotes SimHub's instructions as `127.0.0.1:63392`. No SimHub page stating the port was found.
- Send rate (packet frequency) and byte order: not stated in the official docs.
- "OutSim": no BeamNG page documents an OutSim protocol. MotionSim plays that role.

## Sources
- [S1] Protocols: https://documentation.beamng.com/modding/protocols/ (official)
- [S2] "OutGauge Support specifications" forum thread (reply by BeamNG Team programmer, 2021): https://www.beamng.com/goto/post?id=1377764 (staff-post)
- [S3] Protecting your mods (bCDDL): https://documentation.beamng.com/modding/programming/legal/ (official)
- [S4] Default Keyboard Bindings: https://documentation.beamng.com/modding/input/default-keyboard-bindings/ (official)
- [S5] Moza Racing support: BeamNG.drive: https://support.mozaracing.com/en/support/solutions/articles/70000628282-beamng-drive (community)
- [S6] Simucube docs: BeamNG: https://docs.simucube.com/TunerSoftware/games/BeamNG.html (community)

<!-- beamgraph:sources:start -->

---

## Sources & verification status

Checked claim by claim on 2026-12-14: 13 confirmed. Anything not listed here has not been checked yet. Full table: **Verification Ledger**.

**Confirmed**

- Protocols are enabled under Options > Other > Protocols. ([official docs](https://documentation.beamng.com/modding/protocols/))
- OutGauge uses Live for Speed's packet format; some fields unimplemented. ([official docs](https://documentation.beamng.com/modding/protocols/))
- OutGauge field order and types from time to id, with time/plid/oilPressure/display hardcoded. ([official docs](https://documentation.beamng.com/modding/protocols/))
- OutGauge speed is m/s, turbo bar, temps C, gear R=0 N=1. ([official docs](https://documentation.beamng.com/modding/protocols/))
- OG_TURBO 8192, OG_KM 16384, OG_BAR 32768; OG_SHIFT/OG_CTRL not implemented. ([official docs](https://documentation.beamng.com/modding/protocols/))
- MotionSim packets start with BNG1 then pos, vel, acc (no gravity), up, roll/pitch/yaw pos/vel/acc floats. ([official docs](https://documentation.beamng.com/modding/protocols/))
- Custom protocols since 0.32 at lua/vehicle/protocols/<name>.lua; unique names, duplicates overwrite. ([official docs](https://documentation.beamng.com/modding/protocols/))
- Test a custom protocol with Ctrl+R; multiple protocols can run together. ([official docs](https://documentation.beamng.com/modding/protocols/))
- Pack via ESC > Mods > Mods Manager > PACK; distribute zip unextracted into USER_FOLDER/mods. ([official docs](https://documentation.beamng.com/modding/protocols/))
- Official protocol files are bCDDL-licensed and may be used as references. ([official docs](https://documentation.beamng.com/modding/protocols/))
- OutGauge sends plain UDP packets readable by any UDP socket client. ([BeamNG staff (forum)](https://www.beamng.com/goto/post?id=1377764))
- Vendors configure IP 127.0.0.1 port 4444. ([community](https://support.mozaracing.com/en/support/solutions/articles/70000628282-beamng-drive))
- SimHub's BeamNG telemetry uses port 63392. ([community](https://docs.simucube.com/TunerSoftware/games/BeamNG.html))

<!-- beamgraph:sources:end -->

---

## World Editor Tool Extensions (editor API)

<!-- beamgraph:status:start -->
> [!success] Checked: 16 statements, last on 2026-12-19
> 13 confirmed, 3 advice. 2 of them measured in a game install. Details in **the list at the end**.
<!-- beamgraph:status:end -->

The World Editor is written in Lua, with a few basic operations in C++ exposed to Lua. Its code lives in `/lua/ge/extensions/editor`, and it is reachable from GELUA as the global table `editor`. A tool is a GELUA extension (**Lua Extensions & Script Mods**) that implements `onEditor*` hooks and draws its UI with ImGui.

## Where a tool file goes

The docs disagree with each other here. The API Reference index puts tools in `/lua/ge/extensions/editor/extensions` and names `test.lua` there as the template. The Tool Extensions page puts `test.lua` in `/lua/ge/extensions/editor/`. The tutorial creates `/lua/ge/extensions/editor/myCoolTool.lua` and puts UI-free operations in `/lua/ge/extensions/editor/api/`.

> Checked against game 0.41.0.0: there is no `editor/extensions/` folder and no `test.lua`. `lua/ge/extensions/editor/main.lua` (`loadAllEditorExtensions`) lists the `*.lua` files directly in `/lua/ge/extensions/editor/`, without subfolders. It loads each file whose text contains `M.onEditor` or `M.onExtension` as the extension `editor_<filename>`. Extensions can be disabled per name in the editor's extension settings, and safe mode loads only a fixed list.

So a mod can add `lua/ge/extensions/editor/<uniqueName>.lua` and the editor picks it up. No game file is replaced. Give the file a name no game tool uses, for example with your mod prefix.

## Lifecycle and windows

| Hook or call | What it does |
| :--- | :--- |
| `onEditorInitialized()` | Runs once per game session when the editor initializes, and again after Ctrl+L reloads Lua. It does not run each time the editor is shown. |
| `onEditorGui()` | Runs every frame while the editor is active. Draw your windows here. |
| `editor.addWindowMenuItem(text, callback, {experimental = false})` | Adds an entry to the Window menu. |
| `editor.registerWindow(name, imgui.ImVec2(w, h))` | Registers a window name and its default size. |
| `editor.isWindowVisible(name)`, `editor.showWindow(name)` | Visibility check and show. |
| `editor.beginWindow(name, title)` … `editor.endWindow()` | Wraps the window's widgets. |

ImGui is reached with `local imgui = ui_imgui`. Export the hooks on the module table (`M.onEditorInitialized = ...`).

Other hooks: `onEditorAuthChanged(user, chosenDomain)`, `onEditorObjectSelectionChanged()` and `onEditorInspectorHeaderGui(inspectorInfo)`. The hook list in the docs is marked as unfinished. The Tool Extensions page also names `onEditorVehicleCreated` and `onEditorCloudDelete` as examples. Naming rule from the docs: hooks named "Created" or "Changed" fire after the event, hooks named "Delete" or "Change" fire before it.

## Edit modes

Register an edit mode on `editor.editModes.<name>`:

| Field | Purpose |
| :--- | :--- |
| `onActivate`, `onDeactivate`, `onUpdate` | Mode lifecycle. |
| `onToolbar` | Draws the mode's toolbar, for example with `editor.uiIconImageButton(icon)`. |
| `icon`, `iconTooltip` | Toolbar button, for example `editor.icons.<name>`. |
| `onCut`, `onCopy`, `onPaste`, `onDuplicate`, `onSelectAll`, `onDeleteSelection`, `onDeselect` | Optional. While the mode is active they replace the default Edit menu and shortcut behavior. |
| `actionMap` | Name of an input action map whose shortcuts override the editor's while the mode is active (**Custom Input Actions & Key Bindings**). |

Users activate the mode from the toolbar. Code switches with `editor.selectEditMode`.

## Undo and redo

1. Define an action table with `undo(actionData)` and `redo(actionData)` methods. The tutorial declares these tables without `local`.
2. `undo` restores `actionData.oldValue`, `redo` applies `actionData.newValue`.
3. Record the change with `editor.history:addAction(name, {oldValue = ..., newValue = ...}, ActionTable)`, then run it with `editor.history:executeAction(action)`.

Ctrl+Z and Ctrl+Y then undo and redo it.

## Adding functions to the `editor` table

The docs describe this route for new core API functions:

1. Write `lua/ge/extensions/editor/api/<name>.lua`. Keep it to data operations, with no GUI code.
2. Give it an `initialize(editorInstance)` function that assigns your functions onto the editor table. Return a module table that holds only `initialize`.
3. In `lua/ge/extensions/editor/main.lua`, inside its `initialize` function, `require` the module and call its `initialize(M)`.

Step 3 edits a core game file. A mod that ships its own `lua/ge/extensions/editor/main.lua` replaces the game's copy for every player who installs it, along with any other mod's copy. It breaks when the next game update changes `main.lua`, and it is the kind of overwrite the repository rejects (**Avoiding Overwrites & Mod Conflicts**). The docs page does not mention this.

For a mod, avoid step 3:

- Put shared helper code in your own module, for example `lua/ge/extensions/editor/api/<prefix>_helpers.lua`, and `require` it from your tool file.
- If other code must reach the helpers through `editor`, assign them onto `editor` in your tool's `onEditorInitialized()`. Use prefixed names so you do not shadow a game function.

Reload with Ctrl+L after editing editor Lua, and read errors in the console (**Lua Debugging, Logs & Reloading**).

## Example

A minimal tool, `lua/ge/extensions/editor/myMod_notes.lua`. Names are illustrative.

```lua
local M = {}
local imgui = ui_imgui
local winName = "myMod_notes"

local function onEditorInitialized()
  editor.registerWindow(winName, imgui.ImVec2(300, 200))
  editor.addWindowMenuItem("My Mod Notes", function() editor.showWindow(winName) end, {experimental = false})
end

local function onEditorGui()
  if editor.isWindowVisible(winName) then
    if editor.beginWindow(winName, "My Mod Notes") then
      imgui.Text("Hello from a mod tool")
    end
    editor.endWindow()
  end
end

M.onEditorInitialized = onEditorInitialized
M.onEditorGui = onEditorGui
return M
```

<!-- beamgraph:sources:start -->

---

## Sources & verification status

Checked claim by claim on 2026-12-19: 3 advice (a recommendation, not a checkable fact), 13 confirmed. Anything not listed here has not been checked yet. Full table: **Verification Ledger**.

**Advice (a recommendation, not a checkable fact)**

- A mod can add a uniquely named file in lua/ge/extensions/editor/ without replacing a game file. (game install: lua/ge/extensions/editor/main.lua (loadAllEditorExtensions)). Measured: Follows from the install loading logic; BeamGraph advice.
- Shipping a modified editor/main.lua replaces a core game file; avoid it (the docs page does not mention this). ([official docs](https://documentation.beamng.com/world_editor/api_reference/extending_editor/) § Extending Editor API)
- Keep helpers in your own module and assign them onto editor in onEditorInitialized with prefixed names. ([official docs](https://documentation.beamng.com/world_editor/api_reference/create_editor_tool/) § Step 2)

**Confirmed**

- Editor written in Lua with a few C++ ops, under /lua/ge/extensions/editor, exposed as global editor. ([official docs](https://documentation.beamng.com/world_editor/api_reference/) § API Reference)
- Docs inconsistency: API Reference puts tools and test.lua in editor/extensions; Tool Extensions page puts test.lua in editor/. ([official docs](https://documentation.beamng.com/world_editor/api_reference/tool_extensions/) § Tool Extensions)
- No editor/extensions folder or test.lua; main.lua loadAllEditorExtensions loads top-level editor/*.lua files containing M.onEditor or M.onExtension as editor_<name>; per-name disable and safe mode. (game install: lua/ge/extensions/editor/main.lua (loadAllEditorExtensions, isFileAnEditorExtension)). Measured: Game 0.41.0.0: read loadAllEditorExtensions and isFileAnEditorExtension; listed folder.
- Tutorial puts the tool at /lua/ge/extensions/editor/myCoolTool.lua and UI-free ops in editor/api/. ([official docs](https://documentation.beamng.com/world_editor/api_reference/create_editor_tool/) § Step 1)
- onEditorInitialized runs once per session and after Ctrl+L, not per visibility toggle; onEditorGui every frame while active. ([official docs](https://documentation.beamng.com/world_editor/api_reference/create_editor_tool/) § Step 2)
- Window API addWindowMenuItem(text, callback, {experimental}), registerWindow(name, ImVec2), isWindowVisible, showWindow, beginWindow/endWindow; imgui = ui_imgui. ([official docs](https://documentation.beamng.com/world_editor/api_reference/create_editor_tool/) § Step 2)
- Extension hooks onEditorAuthChanged, onEditorObjectSelectionChanged, onEditorInspectorHeaderGui; list unfinished; Created/Changed after, Delete/Change before. ([official docs](https://documentation.beamng.com/world_editor/api_reference/extension_event_hooks/) § Extension Event Hooks)
- Tool Extensions page names onEditorVehicleCreated and onEditorCloudDelete as example hooks. ([official docs](https://documentation.beamng.com/world_editor/api_reference/tool_extensions/) § Tool Extensions)
- Edit mode fields onActivate, onDeactivate, onUpdate, icon, iconTooltip, onToolbar; selectEditMode. ([official docs](https://documentation.beamng.com/world_editor/api_reference/create_editor_tool/) § Steps 3-4)
- Clipboard callbacks onCut, onCopy, onPaste, onDuplicate, onSelectAll, onDeleteSelection, onDeselect replace Edit menu behaviour while active. ([official docs](https://documentation.beamng.com/world_editor/api_reference/create_editor_tool/) § Step 6)
- actionMap on the edit mode overrides editor shortcuts while active. ([official docs](https://documentation.beamng.com/world_editor/api_reference/create_editor_tool/) § Step 8)
- Undo: action tables declared without local with undo/redo(actionData); editor.history:addAction then executeAction; Ctrl+Z/Ctrl+Y. ([official docs](https://documentation.beamng.com/world_editor/api_reference/create_editor_tool/) § Step 5)
- Extending API: editor/api/<name>.lua with initialize(editorInstance) returning only initialize; data ops only; register by editing editor/main.lua initialize. ([official docs](https://documentation.beamng.com/world_editor/api_reference/extending_editor/) § Extending Editor API)

<!-- beamgraph:sources:end -->

---


# Section: 11 - UI & HUD Apps

## HUD App Data Flow (Streams, bngApi & guihooks)

<!-- beamgraph:status:start -->
> [!success] Checked: 22 statements, last on 2026-12-14
> 19 confirmed, 3 corrected after the check. Details in **the list at the end**.
<!-- beamgraph:status:end -->

> Researched 2026-12-14 · Game version in sources: VM page last modified Sep 2024 (site nav 0.40.2.0); guihooks change from 0.39 notes; ChangeState change from 0.40 notes. Inline markers like [S1] point to the Sources list at the end of this note.


A HUD app runs in the UI virtual machine, which is a separate process from the game-engine Lua (GELUA) and the per-vehicle Lua (VLUA). It cannot read vehicle variables directly. Live data has to be sent to it, and commands go back as Lua strings. There are three channels: streams (regular data pushed to apps that ask for it), `guihooks` events (one-off messages from Lua), and `bngApi.engineLua` (UI running Lua). Any app that shows live values, such as a gauge, needs them. See **Virtual Machines (VLUA, GELUA & UI)** for the VM overview and **UI Stack & CEF Architecture** for the UI stack.

## The UI virtual machine

- The UI VM runs JavaScript and HTML for interfaces such as the main menu. Its code lives under `/ui/` [S1].
- Each UI VM runs in its own process, isolated from the other VMs [S1].
- Its update rate varies: ideally 60 FPS, often 30 FPS or lower. Secondary UIs such as in-vehicle dashboards are often slower [S1].
- BeamNG recommends using JavaScript/HTML only for display and keeping logic in Lua [S2].

## Channel 1: streams (Lua to app, every frame or so)

Streams are named data packages the game sends to the UI. An app subscribes to the ones it needs.

- In the Angular app format, the directive injects `StreamsManager`, builds an array of stream names, and calls `StreamsManager.add(list)` when it starts [S3].
- It must call `StreamsManager.remove(list)` in the `$destroy` handler, so the game stops sending data nobody reads [S3].
- Values arrive through the scope event `streamsUpdate`, whose handler receives `(event, streams)` [S3].
- Vehicle streams are the usual case [S3]. Stream names seen in sources:
  - `electrics`: a forum example reads `streams.electrics.altitude` inside the handler [S4] (community).
  - `engineInfo`: the community BeamMP example reads the gear from `streams.engineInfo[5]`, so this stream is an array [S5] (community).
  - `sensors`: used in the official settings example [S3].
- There is no official list of streams. A BeamNG programmer said in 2024 that streams change too often to document and that modders should search the source for each update [S6] (staff post). Inspect the incoming `streams` object in DevTools instead of assuming keys.
- A community post describes a bridge file in the install, `ui/ui-vue/src/bridge/libs/Hooks.js`, that forwards stream updates to Vue code as `onStreamsUpdate`, and says `on`-prefixed methods are registered automatically [S6] (community). This is not officially documented. Most stock HUD apps on 0.40.6.0 are Vue (`app.vue`), so a stock Vue app in the install is the best place to see how they receive streams (see **HUD Apps (UI Apps) - Structure & app.json**).

### Electrics values useful for gauges

The `electrics` table on the vehicle side is documented in **Vehicle Lua (vlua) & Electrics**. Values that fit a dashboard [S7]:

| Key | Unit / type |
|---|---|
| `wheelspeed` | m/s, measured at the wheels |
| `airspeed` | m/s, relative to the world |
| `rpmTacho` | rpm, smoothed for tachometers |
| `gear` | string, the displayed gear |
| `gearIndex` | number; reverse negative, neutral 0 |
| `fuel` | 0 to 1, fraction of tank |
| `lowfuel` | 0 or 1, under 10 % fuel |
| `boost` | PSI, current boost |
| `boostMax` | PSI, maximum boost |

Electrics can come from several sources, so the list is not complete. Type `dump(electrics)` in the console with the vehicle selected to see the current set [S7]. Whether every electrics key is copied into the `electrics` UI stream is not documented; check in DevTools.

## Channel 2: guihooks (Lua to UI, event-driven)

- From GELUA or VLUA, `guihooks.trigger("EventName", payload)` sends an event to the UI [S1][S5].
- In an Angular app you listen with `scope.$on("EventName", function (event, data) { ... })` [S1].
- The community BeamMP guide recommends an Array, Object or String payload, and prefixing event names (e.g. with your initials) to avoid clashing with built-in events [S5] (community).
- Lua arrays start at 1 and JavaScript arrays at 0, so numeric indices shift by one when tables cross over [S8] (community).
- Since 0.39, `guihooks.trigger` only goes to the main UI HTML, so its events no longer reach a vehicle dashboard screen. Before, it reached every HTML texture, which hurt performance with many in-vehicle dashboards [S9].
- Since 0.40, use `extensions.ui_router.navigate(routeName, params)` instead of `guihooks.trigger('ChangeState', ...)`. `ChangeState` still works but only forwards to the router, so the name must be a registered route. The game also no longer sends `ChangeState` on screen changes; listen to the Lua hook `onUiChangedState` instead [S10].

## Channel 3: bngApi (UI to Lua)

The VM page lists these UI calls [S1]. The full call table for all VMs is in **Cross-VM Messaging (GELUA, VLUA & UI)**.

| Direction | Call |
|---|---|
| UI to GELUA | `bngApi.engineLua('someLua()')` |
| UI to the player vehicle's VLUA | `bngApi.engineLua("be:getPlayerVehicle(0):queueLuaCommand('someLua()')")` |
| UI to every vehicle's VLUA | `bngApi.engineLua("be:queueAllObjectLua('someLua()')")` |
| UI event inside the UI | `$scope.$emit("myEvent")` / `$scope.$on("myEvent", ...)` |

- The argument is a Lua source string, so quote and escape carefully.
- A GE extension called from the UI must return a module table and export every function the UI calls (e.g. `M.myFunc = myFunc`). The BeamMP example keeps it in `lua/ge/extensions/<name>.lua` [S5] (community).

## App settings (official helper)

- Put a `settings.json` in the app folder, add `require: '^bngApp'` to the directive, and take `ctrl` as the fourth argument of `link` [S3].
- Call `ctrl.getSettings()`, which returns a promise, once the element is ready, and `ctrl.saveSettings(obj)` in the `$destroy` handler [S3].
- A community user reported errors when storing data through the link function's fourth argument (2023) [S6] (community). Test it on your version.

## Common mistakes

- Forgetting `StreamsManager.remove` in `$destroy` [S3].
- Expecting a stream key that does not exist in the current version. Streams are undocumented and change [S6].
- Using `guihooks.trigger` to feed an in-vehicle HTML screen on 0.39+. It no longer reaches HTML textures [S9].
- Relying on the `ChangeState` event on 0.40 [S10].
- Off-by-one errors when passing Lua arrays to JS [S8].

## For AI agents

- Subscribe with `StreamsManager.add(['electrics'])`, handle `scope.$on('streamsUpdate', (e, streams) => ...)`, and unsubscribe in `scope.$on('$destroy', ...)`.
- Before using a stream key, have the user check it in DevTools (`-cefdev`, `Ctrl+U`) or search their install's `lua/` and `ui/` folders. Do not invent keys.
- Units: `wheelspeed`/`airspeed` are m/s (x3.6 for km/h, x2.23694 for mph), `boost` is PSI, `fuel` is 0..1.
- UI to Lua is always a Lua string via `bngApi.engineLua`. Vehicle Lua goes through `be:getPlayerVehicle(0):queueLuaCommand(...)`.
- Prefix custom guihooks event names. On 0.39+ do not rely on guihooks for vehicle screens.

## Sources
- [S1] Virtual Machines: https://documentation.beamng.com/modding/programming/virtualmachines/ (official)
- [S2] Languages: https://documentation.beamng.com/modding/programming/languages/ (official)
- [S3] Creating an app: https://documentation.beamng.com/modding/ui/app_creation/ (official)
- [S4] Help with streams in UI (forum, 2017): https://www.beamng.com/goto/post?id=649854 (community)
- [S5] UI apps (BeamMP docs): https://docs.beammp.com/beamng/dev/modding/ui-apps/ (community)
- [S6] Documentation feedback thread (stenyak, BeamNG Team; onics, community): https://beamng.com/goto/post?id=1695349 (staff-post / community)
- [S7] Electrics: https://documentation.beamng.com/modding/vehicle/vehicle_system/electrics/ (official)
- [S8] Tutorials for UI App creation? (forum, r3eckon): https://beamng.com/goto/post?id=1736302 (community)
- [S9] BeamNG.drive v0.39 Release Notes: https://beamng.com/game/news/patch/beamng-drive-v0-39/ (patch-notes)
- [S10] BeamNG.drive v0.40 Release Notes: https://beamng.com/game/news/patch/beamng-drive-v0-40/ (patch-notes)

<!-- beamgraph:sources:start -->

---

## Sources & verification status

Checked claim by claim on 2026-12-14: 3 partly right, 19 confirmed. Anything not listed here has not been checked yet. Full table: **Verification Ledger**.

**Partly right**

- electrics stream values are read as streams.electrics.<key>. ([community](https://www.beamng.com/goto/post?id=649854))
- engineInfo stream is an array; gear at index 5 in community example. ([community](https://docs.beammp.com/beamng/dev/modding/ui-apps/))
- A Vue bridge Hooks.js forwards stream updates as onStreamsUpdate. ([community](https://beamng.com/goto/post?id=1695349))

**Confirmed**

- The UI VM runs JS/HTML, code under /ui/, in its own isolated process. ([official docs](https://documentation.beamng.com/modding/programming/virtualmachines/))
- UI VM runs ideally 60 FPS, often 30 or less; dashboards often slower. ([official docs](https://documentation.beamng.com/modding/programming/virtualmachines/))
- BeamNG recommends JS/HTML only for display. ([official docs](https://documentation.beamng.com/modding/programming/languages/))
- Apps subscribe with StreamsManager.add(list) and unsubscribe with StreamsManager.remove(list) on $destroy. ([official docs](https://documentation.beamng.com/modding/ui/app_creation/))
- Stream values arrive via scope event streamsUpdate (event, streams). ([official docs](https://documentation.beamng.com/modding/ui/app_creation/))
- Streams are not officially documented because they change often. ([BeamNG staff (forum)](https://beamng.com/goto/post?id=1695349))
- Electrics: wheelspeed and airspeed in m/s, rpmTacho smoothed rpm, gear string, gearIndex number. ([official docs](https://documentation.beamng.com/modding/vehicle/vehicle_system/electrics/))
- Electrics: fuel 0..1, lowfuel under 10%, boost and boostMax in PSI. ([official docs](https://documentation.beamng.com/modding/vehicle/vehicle_system/electrics/))
- dump(electrics) in the console lists current electrics. ([official docs](https://documentation.beamng.com/modding/vehicle/vehicle_system/electrics/))
- guihooks.trigger(event, payload) sends events from GELUA/VLUA to the UI. ([official docs](https://documentation.beamng.com/modding/programming/virtualmachines/))
- Prefix custom guihooks event names to avoid clashes. ([community](https://docs.beammp.com/beamng/dev/modding/ui-apps/))
- Lua arrays are 1-based and JS 0-based so indices shift. ([community](https://beamng.com/goto/post?id=1736302))
- Since 0.39 guihooks.trigger only reaches the main UI HTML, not HTML textures. ([patch notes](https://beamng.com/game/news/patch/beamng-drive-v0-39/))
- 0.40: use extensions.ui_router.navigate instead of guihooks ChangeState; use onUiChangedState hook. ([patch notes](https://beamng.com/game/news/patch/beamng-drive-v0-40/))
- UI to GELUA: bngApi.engineLua('code'). ([official docs](https://documentation.beamng.com/modding/programming/virtualmachines/))
- UI to player vehicle: bngApi.engineLua with be:getPlayerVehicle(0):queueLuaCommand. ([official docs](https://documentation.beamng.com/modding/programming/virtualmachines/))
- VLUA to GELUA obj:queueGameEngineLua; GELUA to all VLUA be:queueAllObjectLua. ([official docs](https://documentation.beamng.com/modding/programming/virtualmachines/))
- GE extension called from UI must export functions on returned module table. ([community](https://docs.beammp.com/beamng/dev/modding/ui-apps/))
- App settings: settings.json, require ^bngApp, ctrl.getSettings() promise, ctrl.saveSettings in $destroy. ([official docs](https://documentation.beamng.com/modding/ui/app_creation/))

<!-- beamgraph:sources:end -->

---

## HUD Apps (UI Apps) - Structure & app.json

<!-- beamgraph:status:start -->
> [!success] Checked: 34 statements, last on 2026-12-14
> 31 confirmed, 3 corrected after the check. 8 of them measured in a game install. Details in **the list at the end**.
<!-- beamgraph:status:end -->

> Researched 2026-12-14 · Game version in sources: app-creation page not version-specific (last modified Aug 2025, site nav shows 0.40.2.0); UI changes from 0.39 and 0.40 release notes. Inline markers like [S1] point to the Sources list at the end of this note.


A HUD app (called a "UI app" before 0.39) is a small HTML/JavaScript widget drawn over the game, such as a speedometer, a pedal display or a debug readout. Players add them to a screen layout and can move and resize them. Use this note when you want to ship your own on-screen widget in a mod, for example a digital gauge that reads live vehicle data. The official tutorial still describes the older AngularJS way of building an app. The game itself has been moving to Vue since around 0.34 and made Vue its primary UI framework in 0.39, so read the "Angular vs Vue" section before you start.
For the overall UI stack (CEF, Vue, Angular, ImGui) see **UI Stack & CEF Architecture**.

## Naming: UI apps became HUD apps in 0.39

- In 0.39, "UI Apps" were renamed "HUD Apps" because they are part of the gameplay HUD, not interface-wide modules [S4].
- In 0.39 the HUD app management screen and the layout editor were ported to Vue, with a controller-first flow for browsing, adding, positioning and configuring apps [S4]. The layout editor now lives in the Pause menu's System tab [S5].
- Since 0.39 all UI layouts can be opened and edited at any time, not only a subset [S4].
- Since 0.40 the HUD apps list shows thumbnails, and an app can ship sample data in `mockdata/snapshot.json`, which the layout editor displays [S6].

## Angular vs Vue: what the sources say

- The official "Creating an app" tutorial says apps use AngularJS 1.5.8 and that every app is a directive registered in the `beamng.apps` Angular module [S1].
- The 0.39 release notes say Vue is now the primary UI framework, and that legacy Angular screens still run through an Angular host while they are migrated [S4].
- The same notes tell modders to start from `ui/ui-vue/mods/README.md` in the game install. It covers folder setup, Vue single-file components, `index.js` load/unload hooks, Pause-menu tabs, rail buttons and routes [S4].
- 0.40 deprecated `createVueApp` (it now logs a warning) in favour of `.vue` files, removed the `v-bng-panel` directive (breaking), and added the drag-and-drop directives `v-bng-drag-container` and `v-bng-drag-item` [S6].
- Several official HUD apps were ported to Vue in 0.39 (AI Control, Race Countdown, Bus Line, Weight Distribution) [S4]. 0.40 rebuilt more apps for performance (for example Simple Digital Speedometer and Simple Pedals); the notes do not name the framework [S6].
- BeamNG staff on the forum said in 2023 and 2024 that the game was slowly moving to Vue and advised against investing everything in AngularJS [S7][S8].
- The Known Issues page has carried a notice since 0.34 that mods adding custom buttons to the main menu must be updated for the new Vue system [S9].

In practice, the Angular directive format from the official tutorial is the only HUD-app format with a public step-by-step guide. The release notes do not say whether Angular HUD apps from mods are still loaded in 0.40, so test in your target version.

What a 0.40.6.0 install shows (read-only count, 2026-12-14) [S16]:

- 108 official HUD app folders have an `app.json`. 59 ship `app.vue` and 40 ship `app.js` (Angular), so Vue apps are now the majority.
- 41 of the 108 `app.json` files set `"vue": true`.
- The in-install `ui/ui-vue/mods/README.md` describes Vue UI mods (menu slots, pause-menu actions, routes), a separate system from HUD apps; see **Vue UI Mods (game README, 0.40.6)**. It has no step-by-step HUD app guide, so for a Vue HUD app compare against a stock app that ships `app.vue`.

## Folder layout inside a mod

The official tutorial tells you to copy the app folder into `<Userfolder>\ui\modules\apps`, after which the app shows up in the app list (you may need to close and reopen the list once) [S1]. In a mod zip the same virtual path is used, so the app lives at:

```
<your_mod>.zip
└─ ui/modules/apps/<AppName>/
   ├─ app.js        all app code (Angular; official tutorial). Stock Vue apps ship app.vue instead [S16]
   ├─ app.json      metadata (required)
   ├─ app.png       picture shown in the app selector (required)
   ├─ settings.json optional, saved app settings
   └─ app.html      optional, community pattern (see below)
```

- The three required parts are `app.js`, `app.json` and `app.png` [S1]. That list comes from the Angular tutorial. In 0.40.6.0, 59 of 108 stock apps ship `app.vue` instead of `app.js` [S16].
- The recommended `app.png` size is 250 x 120 px [S1].
- An optional `settings.json` in the app folder holds per-app settings. It is read with `ctrl.getSettings()` and written with `ctrl.saveSettings(...)` (see **HUD App Data Flow (Streams, bngApi & guihooks)**) [S1].
- The community BeamMP docs use the folder form `ui\modules\apps\<AppName>\` and put the markup in a separate `app.html`, loaded via the directive's `templateUrl` [S2] (community). The official tutorial puts the markup in a `template` string inside `app.js` instead [S1].
- The game's own apps sit in the install under `ui/modules/apps`, and both staff and community suggest reading them as working examples [S8][S7].

See **Mod Folder Anatomy & VFS** for how mod zips overlay the game's virtual file system.

## app.json fields

Documented as required by the official tutorial [S1]:

| Key | Meaning |
|---|---|
| `name` | Name shown to the player |
| `author` | App author(s) |
| `version` | Version number |
| `description` | Short description |
| `directive` | Name of the Angular directive in `app.js`. Must match exactly |
| `domElement` | HTML tag that hosts the app: the directive name converted from camelCase to lisp-case, e.g. `myApp` becomes `<my-app></my-app>` |
| `css` | Default placement: `width`, `height`, plus one of `top`/`bottom` and one of `left`/`right` to pick the screen corner the app anchors to |

Other keys seen in sources:

- `preserveAspectRatio` (boolean) appears in the official example but is not explained [S1].
- `types` appears in the community BeamMP example with a value like `"ui.apps.categories.debug"`, and `css` there also carries `min-width` and `min-height` [S2] (community). The official translation table contains keys `ui.apps.categories.<category>` [S10]. The 0.40.6.0 install shows that stock `types` values have the form `ui.apps.categories.*` (106 of 108 files have `types`) [S16]. It shows the format only, not that each value resolves to a translation entry.
- Keys found in all 108 stock `app.json` files on 0.40.6.0: `name`, `author`, `version`, `directive`, `domElement`, `css`, `category` [S16]. `description` and `isAuxiliary` are in 107, `interactive` in 98 [S16]. `category` values seen: `Gameplay`, `Dashboard`, `Debug`, `Telemetry`, `General`, `Photomode` [S16].
- `"vue": true` is set in 41 stock files [S16]. The tutorial does not mention it; copy the pattern from a stock Vue app.
- 39 stock apps ship `mockdata/snapshot.json` for the layout editor preview [S16].

The tutorial warns that a typo or a missing field can stop the app from working [S1].

## Adding the app to the screen

- Once the files are in place the app appears in the app selection list [S1].
- The older Getting Started page (last modified March 2025) describes the pre-0.39 flow: ESC, then "UI Apps" to enter UI Edit mode, then "Add App". Each app can appear only once per layout, and different activities load different predefined layouts [S3].
- In 0.39 and later, use the HUD Apps layout editor in the Pause menu [S4][S5]. The 0.39 notes describe the selectors (vehicle, level, gameplay, app) as sharing a grid flow with search [S4].

## Debugging

- Launch argument `-cefdev` turns on developer tools for the HTML UI [S11].
- `Ctrl+U` opens the CEF DevTools; 0.39 fixed the right-click context menu inside them [S4].
- A BeamNG programmer described opening the console by running `toggleCEFDevConsole()` in the GE Lua console (2021) [S12] (staff post).
- `F5` reloads the main UI [S13]. A community post says F5 or Shift+F5 reloads after editing JS files [S15] (community).
- In DevTools, a community member checks `angular.version` and `Vue.version` to see which framework versions are loaded [S15] (community).
- 0.39 also added a World Editor tool that opens a UI console for a specific vehicle UI texture [S14].

## Common mistakes

- `directive` in app.json does not match the directive name in app.js, or `domElement` is not the lisp-case form of it [S1].
- Typos or missing required keys in app.json [S1].
- Following the pre-0.39 "UI Apps" sidebar instructions on a 0.39+ install. The editor moved to the Pause menu [S4][S5].
- Main-menu button mods written for the Angular menu stop working since the Vue menu [S9].
- Using `v-bng-panel` or `createVueApp` in Vue code for 0.40 [S6].

## For AI agents

- Path: `ui/modules/apps/<AppName>/` with `app.js`, `app.json`, `app.png` (250x120). Optional `settings.json`, optional `mockdata/snapshot.json` (0.40+).
- app.json required keys: `name`, `author`, `version`, `description`, `directive`, `domElement`, `css`. Check `directive` and `domElement` agree (camelCase to lisp-case). Stock 0.40 files also all set `category`; include it.
- Ask which game version the user targets. For a Vue HUD app on 0.39+, open a stock app that ships `app.vue` (and its `app.json`, which may set `"vue": true` and `category`) in the user's install, and do not guess Vue APIs. `ui/ui-vue/mods/README.md` covers Vue UI mods (menus), not HUD apps; see **Vue UI Mods (game README, 0.40.6)**.
- Compare against a stock app in the user's install (`ui/modules/apps/`) for current conventions, but do not copy its code into the mod.
- Debug with `-cefdev` and `Ctrl+U`, and reload with F5.
- Never put the user's full real name in `author` unless they ask. Use their handle.

## Sources
- [S1] Creating an app: https://documentation.beamng.com/modding/ui/app_creation/ (official)
- [S2] UI apps (BeamMP docs): https://docs.beammp.com/beamng/dev/modding/ui-apps/ (community)
- [S3] User Interface (Getting Started): https://documentation.beamng.com/getting_started/user_interface (official)
- [S4] BeamNG.drive v0.39 Release Notes: https://beamng.com/game/news/patch/beamng-drive-v0-39/ (patch-notes)
- [S5] Long Time, Now See v0.39 (blog): https://beamng.com/game/news/blog/beamng-drive-v0-39/ (patch-notes)
- [S6] BeamNG.drive v0.40 Release Notes: https://beamng.com/game/news/patch/beamng-drive-v0-40/ (patch-notes)
- [S7] Simple UI App (forum thread, reply by daniel-w, BeamNG Team): https://www.beamng.com/threads/simple-ui-app.94704 (staff-post)
- [S8] Tutorials for UI App creation? (forum, daniel-w BeamNG Team; tips from community): https://beamng.com/goto/post?id=1736302 (staff-post / community)
- [S9] Known Issues: https://documentation.beamng.com/known-issues/ (official)
- [S10] BeamNG/i18n repository (en-US.json): https://github.com/BeamNG/i18n (official-github)
- [S11] Launch Arguments: https://documentation.beamng.com/modding/programming/launch_arguments/ (official)
- [S12] Forum thread on CEF hardware acceleration (angelo234, BeamNG Team): https://beamng.com/goto/post?id=1378616 (staff-post)
- [S13] Virtual Machines: https://documentation.beamng.com/modding/programming/virtualmachines/ (official)
- [S14] BeamNG.drive v0.39 Release Notes (tools section): https://beamng.com/game/news/patch/beamng-drive-v0-39/ (patch-notes)
- [S15] Documentation feedback thread (posts by onics, community; replies by stenyak, BeamNG Team): https://beamng.com/goto/post?id=1695349 (community)
- [S16] Install check, game 0.40.6.0 (read-only count of `ui/modules/apps`, 2026-12-14): `sources/claims/M-install-ui-0.40.6.json` (install)

<!-- beamgraph:sources:start -->

---

## Sources & verification status

Checked claim by claim on 2026-12-14: 3 partly right, 31 confirmed. Anything not listed here has not been checked yet. Full table: **Verification Ledger**.

**Partly right**

- preserveAspectRatio appears in the official example but is undefined. ([official docs](https://documentation.beamng.com/modding/ui/app_creation/))
- toggleCEFDevConsole() in GE Lua console opens the CEF devtools. ([BeamNG staff (forum)](https://beamng.com/goto/post?id=1378616))
- angular.version and Vue.version in DevTools show loaded framework versions. ([community](https://beamng.com/goto/post?id=1695349))

**Confirmed**

- UI apps were renamed HUD apps in 0.39. ([patch notes](https://beamng.com/game/news/patch/beamng-drive-v0-39/))
- In 0.39 HUD app management and the layout editor were ported to Vue with a controller-first flow. ([patch notes](https://beamng.com/game/news/patch/beamng-drive-v0-39/))
- The HUD app layout editor is in the Pause menu System tab (0.39+). ([patch notes](https://beamng.com/game/news/blog/beamng-drive-v0-39/))
- Since 0.39 all UI layouts can be accessed and edited at any time. ([patch notes](https://beamng.com/game/news/patch/beamng-drive-v0-39/))
- Since 0.40 HUD apps can ship sample data in mockdata/snapshot.json shown by the layout editor. ([patch notes](https://beamng.com/game/news/patch/beamng-drive-v0-40/))
- The official tutorial says apps use AngularJS 1.5.8 and are directives in module beamng.apps. ([official docs](https://documentation.beamng.com/modding/ui/app_creation/))
- Vue became the primary UI framework in 0.39; legacy Angular screens run through an Angular host. ([patch notes](https://beamng.com/game/news/patch/beamng-drive-v0-39/))
- Modders should start Vue UI mods from ui/ui-vue/mods/README.md in the install. ([patch notes](https://beamng.com/game/news/patch/beamng-drive-v0-39/))
- 0.40 deprecated createVueApp, removed v-bng-panel and added v-bng-drag-container/v-bng-drag-item. ([patch notes](https://beamng.com/game/news/patch/beamng-drive-v0-40/))
- BeamNG staff said the UI is slowly moving to Vue and advised not to invest everything in AngularJS. ([BeamNG staff (forum)](https://beamng.com/goto/post?id=1736302))
- Main-menu button mods must be updated for the Vue system (known issue since 0.34). ([official docs](https://documentation.beamng.com/known-issues/))
- Copying an app folder to <Userfolder>/ui/modules/apps makes it appear in the app list, possibly after reopening the list. ([official docs](https://documentation.beamng.com/modding/ui/app_creation/))
- Required app files are app.js, app.json and app.png; recommended png size 250x120. ([official docs](https://documentation.beamng.com/modding/ui/app_creation/))
- Community guide puts markup in a separate app.html loaded via templateUrl. ([community](https://docs.beammp.com/beamng/dev/modding/ui-apps/))
- app.json required fields: name, author, version, description, directive, domElement, css. ([official docs](https://documentation.beamng.com/modding/ui/app_creation/))
- domElement is the directive name converted from camelCase to lisp-case. ([official docs](https://documentation.beamng.com/modding/ui/app_creation/))
- css holds width, height and a top/bottom plus left/right anchor pair. ([official docs](https://documentation.beamng.com/modding/ui/app_creation/))
- Community example app.json has a types key like ui.apps.categories.debug. ([community](https://docs.beammp.com/beamng/dev/modding/ui-apps/))
- types maps to official ui.apps.categories.* translation keys (inference). (game install: ui/modules/apps/*/app.json: 108 files, 106 have types, all 106 use ui.apps.categories.* values). Measured: Stock types arrays literally hold ui.apps.categories.<x> keys (vehicle_info 31, debug 23, racing 15...). Not an inference.
- Pre-0.39 docs describe ESC > UI Apps > Add App, one instance per layout, activity-based layouts. ([official docs](https://documentation.beamng.com/getting_started/user_interface))
- Launch argument -cefdev enables HTML UI developer tools. ([official docs](https://documentation.beamng.com/modding/programming/launch_arguments/))
- Ctrl+U opens CEF DevTools; context menu fixed in 0.39. ([patch notes](https://beamng.com/game/news/patch/beamng-drive-v0-39/))
- F5 reloads the main UI. ([official docs](https://documentation.beamng.com/modding/programming/virtualmachines/))
- 0.39 added a World Editor tool to open a UI console for a vehicle UI texture. ([patch notes](https://beamng.com/game/news/patch/beamng-drive-v0-39/))
- Of 108 official HUD apps with app.json, 59 ship app.vue and 40 ship app.js (game install: ui/modules/apps/*). Measured: 117 app folders, 108 with app.json; file listing counted.
- All 108 official app.json files have domElement, name, css, author, version, directive, category; 41 set vue: true (game install: ui/modules/apps/*/app.json). Measured: Key counts over 108 files; description 107, isAuxiliary 107, types 106, interactive 98.
- Official app.json category values: Gameplay, Dashboard, Debug, Telemetry, General, Photomode; types are ui.apps.categories.* keys (game install: ui/modules/apps/*/app.json). Measured: Gameplay 43, Dashboard 25, Debug 18, Telemetry 15, General 5, Photomode 2.
- 39 official apps ship mockdata/snapshot.json for the layout editor preview (game install: ui/modules/apps/*/mockdata/). Measured: snapshot.json present in 39 app folders.
- 9 official app folders set "vue": true with no app.vue beside app.json, and 9 folders have no app.json (game install: ui/modules/apps/*). Measured: BeamGraph's new HUD app checks run over the official apps folder.
- The Vue HUD app starter is listed under Dashboard in the HUD app selector with its app.png preview (game install: in-game screenshot 2026-12-14). Measured: Test mod bgtest_starters_likebloodmoon on 0.40.6.0.
- The Vue HUD app starter (useStreams on the electrics stream) shows live speed and gear in game (game install: in-game test 2026-12-14). Measured: Owner confirmed km/h and gear update while driving, 0.40.6.0.

<!-- beamgraph:sources:end -->

---

## Translations & Locales for Mods

<!-- beamgraph:status:start -->
> [!success] Checked: 19 statements, last on 2026-12-19
> 17 confirmed, 2 corrected after the check. 4 of them measured in a game install. Details in **the list at the end**.
<!-- beamgraph:status:end -->

> Researched 2026-12-14 · Game version in sources: per-language folder system introduced in 0.39; older behaviour from 2021–2025 forum posts. Inline markers like [S1] point to the Sources list at the end of this note.


BeamNG shows UI text through translation keys: short dotted IDs such as `levels.<map>.info.title` that the game looks up in a per-language table. Mods can use keys in their UI, level `info.json` and (since 0.39) vehicle part names and config info, and can ship their own strings. Since 0.39 you do this by dropping extra JSON files into per-language folders, which the game merges. Before 0.39 a mod's locale file replaced the whole language file, so older advice says mod translations are not possible. The community translation program, where volunteers translate the base game, is a separate thing and runs on translate.beamng.com.

## How the game stores translations

- BeamNG's official translation strings are published in the MIT-licensed `BeamNG/i18n` GitHub repo, one JSON file per language code, e.g. `en-US.json`, `de_AT.json`, `sr_Cyrl.json`, `zh_Hant.json` [S1]. Language codes mix hyphens and underscores, and some carry a script tag [S1].
- Each file is a flat JSON object. The key is the full dotted ID and the value is the text (checked in `en-US.json`, about 31,000 keys) [S1].
- Main key prefixes in that file include `ui.vehicleconfig.*`, `ui.career.*`, `ui.inputActions.*`, `ui.options.*`, `ui.apps.*`, `missions.<level>.*`, `levels.<level>.*`, `vehiclesData.*` and `vehicle.*` [S1].
- HUD app keys follow `ui.apps.<app_id>.name` and `ui.apps.<app_id>.description`. Selector categories are `ui.apps.categories.<category>` (e.g. `dashboard`, `telemetry`, `debug`, `vehicle_info`, `racing`) [S1].
- Many values hold placeholders in double braces, `{{variable}}` [S1][S2].
- In GE Lua, fill a placeholder with `core_locales.contextTranslate(key, {variable = value})`. Plain `core_locales.translate(key)` treats `{{variable}}` as another key to translate, so `"Lap time: {{time}}"` comes back as `"Lap time: time"` when no key `time` exists. Both were checked in game 0.41.0.0 with the translation starter; the code is in `lua/ge/extensions/core/locales.lua`.
- Level `info.json` should normally use translation IDs for `title` and `description`, e.g. `levels.west_coast_usa.info.title` [S3].

## Shipping translations in a mod (0.39 and later)

The 0.39 release notes describe the new system [S4]:

- One folder per language, e.g. `locales/translations/en-US/`, replacing the old single file per language such as `locales/en-US.json`.
- A language folder can hold any number of translation files, and the game merges them into one table. That is how mods add strings.
- To add your own, place a file in the English folder and a file with the same name in each other language folder.
- The file name must end in `.translation.json` (or `.translations.json`). The game's loader (`lua/ge/extensions/core/locales.lua` in 0.40.6.0) lists every `*.json` in `/locales/translations/<lang>/` but keeps only names ending in those two suffixes. A plain `<lang>.json` is used only as a legacy fallback when a folder has no translation file at all, so a mod file named `my_mod.json` is ignored. Official files follow this rule: `main.translation.json`, `discover.translation.json` and so on [I1].
- Also new in 0.39: JBeam part names, slot descriptions and tuning-variable titles, and the `info.json` Configuration, Name, Description and Slogan fields accept translation keys. Literal strings still work in those fields [S4].
- The radial menu's slot names support translations since 0.39 [S4].

Suggested mod layout (paths from [S4]; file content format inferred from [S1]):

```
my_mod.zip
└─ locales/translations/
   ├─ en-US/my_mod.translation.json     {"ui.apps.my_digital_dash.name": "My Digital Dash", ...}
   ├─ de_DE/my_mod.translation.json
   └─ pl_PL/my_mod.translation.json
```

Keep keys unique to your mod (for example, include the mod's ID) so merged tables do not collide. The release notes do not say what happens when two files define the same key, so avoid reusing official keys.

## Before 0.39 (why old threads say it does not work)

- In 2021 a community modder asked to add a suffixed file such as `locales/en-US_<name>_core.json` for his mod's keys and suggested a merge scheme like `input_actions_suffix.json`. A BeamNG staff member replied that such files used to be merged years ago but no longer were [S5] (staff post).
- In 2025 a community test with `locales/en-US.json` in a map mod made the map's key work but broke every other translation, consistent with the file replacing the whole language table [S6] (community).
- Another forum reply relayed that "translations are for internal use only" [S7] (community).
- Community language-pack mods replace the game's translation files and are then picked under Settings > Language [S8] (community).

These describe pre-0.39 behaviour. The 0.39 notes do not state whether the old single-file `locales/<lang>.json` still loads [S4].

## Community Translation Program (base game)

- Translation happens on a Weblate instance at translate.beamng.com. The docs link the Weblate 4.6.2 documentation [S2].
- Each language has two components: a glossary of shared terms and the in-game strings [S2].
- Anyone can view, but proposing translations needs an account. You log in, open the BeamNG.drive project, choose the `game` component and a language, then submit suggestions [S2].
- Mentors review, approve or reject suggestions and can translate directly. Mentors apply via a form [S2]. Requirements: no ToS violations, age 18+, willing to sign an NDA, native-level speaker [S9].
- Rules: translate only languages you are fluent in, no machine translation, follow the glossary, keep `{{variable}}` placeholders, BBCode such as `[action=foo]` and HTML exactly as they are [S2].
- To use community translations in the game, enable them in the game settings, download them with the button that appears, then pick the language [S10].

## Common mistakes

- Shipping a full `locales/<lang>.json` that overrides the whole language (pre-0.39 behaviour broke all other text) [S6].
- Changing or translating `{{placeholders}}`, BBCode or HTML in strings [S2].
- Machine-translating strings for the official program [S2].
- Raw keys or `{{ txt | translate }}` showing in the UI usually means a missing key or a mod interfering. Known Issues lists such cases caused by mods [S11].

## For AI agents

- 0.39+: write `locales/translations/<lang>/<modid>.translation.json`, flat `{ "key": "text" }`. The `.translation.json` ending is required, otherwise the file is ignored. Use the same file name in every language folder. The English folder is `en-US`. Official language folders on 0.40.6.0: de_DE, en-US, es_419, es_ES, fr_FR, ja_JP, ko_KR, pl_PL, pt_BR, pt_PT, ru_RU, zh_Hans, zh_Hant.
- Use unique key prefixes containing the mod ID, and never redefine official keys.
- For HUD apps follow `ui.apps.<app_id>.name` / `.description`, and for levels `levels.<level>.info.title` / `.description`.
- Check the user's install: does `locales/translations/` exist (0.39+) or only `locales/<lang>.json` (older)? Match the folder names used there exactly (e.g. `de_DE` vs `de-DE`).
- Keep `{{...}}` placeholders intact in every language.

## Sources

- [I1] `lua/ge/extensions/core/locales.lua` and `locales/translations/*/` in the BeamNG.drive 0.40.6.0 install (read-only, file names and loader logic only): install
- [S1] BeamNG/i18n repository (README and en-US.json structure): https://github.com/BeamNG/i18n (official-github)
- [S2] How to contribute (translations): https://documentation.beamng.com/modding/translations/how-to-contribute/ (official)
- [S3] Level Metadata (info.json): https://documentation.beamng.com/modding/levels/level_formats/info/ (official)
- [S4] BeamNG.drive v0.39 Release Notes: https://beamng.com/game/news/patch/beamng-drive-v0-39/ (patch-notes)
- [S5] Flexibility of mod input actions and translation text (forum, Agent_Y BeamNG Team reply): https://www.beamng.com/posts/1372650/ (staff-post)
- [S6] Translating custom map (forum, 2025): https://www.beamng.com/posts/1868783 (community)
- [S7] Add translations for my scenario (forum): https://www.beamng.com/threads/add-translations-for-my-scenario.98629 (community)
- [S8] Ravox Turkish Language Pack (mod page): https://www.beamng.com/resources/ravox-turkish-language-pack.38332/ (community)
- [S9] Community Translation Program: https://www.beamng.com/game/community/translation-program/ (official)
- [S10] How to use community translations: https://documentation.beamng.com/modding/translations/how-to-use-community-translations/ (official)
- [S11] Known Issues: https://documentation.beamng.com/known-issues/ (official)

<!-- beamgraph:sources:start -->

---

## Sources & verification status

Checked claim by claim on 2026-12-14: 2 partly right, 17 confirmed. Anything not listed here has not been checked yet. Full table: **Verification Ledger**.

**Partly right**

- Mods add locales/translations/en-US/<name>.json and same-named files per language. ([patch notes](https://beamng.com/game/news/patch/beamng-drive-v0-39/)). **Correction:** File names must end in .translation.json (or .translations.json); the game ignores other names in /locales/translations/<lang>/ (install 0.40.6.0: lua/ge/extensions/core/locales.lua).
- In 2025 a mod locales/en-US.json replaced the whole language table. ([community](https://www.beamng.com/posts/1868783))

**Confirmed**

- Official translations are in MIT-licensed BeamNG/i18n, one JSON per language code. ([official GitHub repo](https://github.com/BeamNG/i18n))
- Language files are flat objects of dotted keys to strings. ([official GitHub repo](https://github.com/BeamNG/i18n))
- HUD app keys use ui.apps.<id>.name/.description and ui.apps.categories.<cat>. ([official GitHub repo](https://github.com/BeamNG/i18n))
- Strings use {{variable}} placeholders that must be kept. ([official docs](https://documentation.beamng.com/modding/translations/how-to-contribute/))
- Level info.json title/description should be translation IDs like levels.<level>.info.title. ([official docs](https://documentation.beamng.com/modding/levels/level_formats/info/))
- 0.39 uses per-language folders locales/translations/<lang>/ replacing locales/<lang>.json. ([patch notes](https://beamng.com/game/news/patch/beamng-drive-v0-39/))
- Each language folder's JSON files are merged so mods can add translations. ([patch notes](https://beamng.com/game/news/patch/beamng-drive-v0-39/))
- 0.39: JBeam part names, slot descriptions, tuning titles and info.json fields accept translation keys; literals still work. ([patch notes](https://beamng.com/game/news/patch/beamng-drive-v0-39/))
- In 2021 staff said locale merging for mods no longer worked. ([BeamNG staff (forum)](https://www.beamng.com/posts/1372650/))
- Translation program uses Weblate at translate.beamng.com with glossary and strings components. ([official docs](https://documentation.beamng.com/modding/translations/how-to-contribute/))
- Mentors approve suggestions; requirements 18+, NDA, native speaker, no ToS violations. ([official docs](https://www.beamng.com/game/community/translation-program/))
- No machine translation; keep BBCode and HTML unchanged. ([official docs](https://documentation.beamng.com/modding/translations/how-to-contribute/))
- Community translations are enabled in settings, downloaded with a button, then selected. ([official docs](https://documentation.beamng.com/modding/translations/how-to-use-community-translations/))
- The game loads only files ending in .translation.json or .translations.json from /locales/translations/<lang>/; <lang>.json is a legacy fallback used only when a folder has no such file (game install: lua/ge/extensions/core/locales.lua). Measured: isTranslationFile() matches the two suffixes; loadLocaleFiles() falls back to <id>.json only when none match.
- Official translation files are named <name>.translation.json (main, discover, celestial, vehicleSystems, vehiclesGenerated) plus careerTutorial.translations.json (game install: locales/translations/en-US/). Measured: File listing; other language folders hold main.translation.json.
- Official language folders on 0.40.6.0: de_DE, en-US, es_419, es_ES, fr_FR, ja_JP, ko_KR, pl_PL, pt_BR, pt_PT, ru_RU, zh_Hans, zh_Hant (game install: locales/translations/). Measured: Folder listing.
- In GE Lua, core_locales.contextTranslate(key, vars) fills {{name}} placeholders, while core_locales.translate(key) translates {{name}} as a nested key (game install: scripts/test_ui_starters_ingame.py, covet on gridmap_v2, game 0.41.0.0, 2026-12-19). Measured: With the translation starter: translate('myhandle.mymod.lapTime') returned 'Lap time: time'; contextTranslate('myhandle.mymod.lapTime', {time = '1:23.4'}) returned 'Lap time: 1:23.4'.

<!-- beamgraph:sources:end -->

---

## Vehicle Dashboard Screens (HTML Textures)

<!-- beamgraph:status:start -->
> [!success] Checked: 6 statements, last on 2026-12-14
> 4 confirmed, 2 corrected after the check. Details in **the list at the end**.
<!-- beamgraph:status:end -->

> Researched 2026-12-14 · Game version in sources: controller pages not version-specific (ETK page last modified Nov 2021); genericGauges from a 2021 staff post; guihooks change in 0.39. Inline markers like [S1] point to the Sources list at the end of this note.


Many BeamNG cars have digital screens in the cockpit (gauge clusters, navigation). These are HTML pages rendered onto a texture and shown on a material of the 3D model, driven by vehicle Lua controllers configured in JBeam. A HUD app floats over the game screen; a dashboard screen lives on the car. Public documentation is thin. It covers the controller settings but not the JavaScript interface of the page, so study the stock cars in your install for the HTML side.
Electrics values are covered in **Vehicle Lua (vlua) & Electrics** and the CEF/UI side in **UI Stack & CEF Architecture**.

## Documented controllers

### ETK Gauges

The ETK Gauges controller (`lua/vehicle/controller/etkGauges.lua`, auxiliary) adds an animated screen to a gauge cluster [S1]. JBeam keys inside an `"etkGauges"` block [S1]:

| Key | Default | Meaning |
|---|---|---|
| `materialName` | nil | Material that shows the screen |
| `htmlPath` | nil | HTML file to display, `local://local/...` form in the example |
| `unitType` | metric | `metric` or `imperial` presets |
| `textureWidth` | 512 | Texture width |
| `textureHeight` | 256 | Texture height |

### Beam Navigator

The Beam Navigator controller is `lua/vehicle/controller/beamNavigator.lua` (auxiliary, can be used multiple times) [S2]:

| Key | Default |
|---|---|
| `screenMaterialName` | `@screen_gps` |
| `htmlFilePath` | `local://local/vehicles/common/navi_screen.html` |
| `textureWidth` | 256 |
| `textureHeight` | 128 |
| `textureFPS` | 30 |

The screen only shows if its material is set up correctly [S2]. See **main.materials.json (PBR 1.5)**.

## genericGauges (shared dashboard system, staff post)

A BeamNG Vehicle Systems Lead described in September 2021 how all official dashboards were moved to one shared controller configured in JBeam [S3] (staff post):

- The controller is `gauges/genericGauges`, added to the `controller` list with a name (the example used `gauge`), plus optional custom modules.
- The named block has `configuration` (`materialName`, `htmlPath`, `displayWidth`, `displayHeight`) and `displayData`.
- `displayData` lists what the screen receives: `electrics` (names of electrics values), `powertrain` (`[device, property]` pairs) and `customModules` (`[module, property]` pairs). Example modules mentioned: combustionEngineData, electricMotorData, environmentData, navigationData, accelerationData.
- Screens get only the values they ask for, which lowers cost. The JavaScript of each screen stays screen-specific. The older per-car controller method still works.

The post does not say which game version shipped this, and the official docs do not cover it. Confirm the exact key spelling in a stock vehicle's JBeam.

## What changed in 0.39 and 0.40

- 0.39: `guihooks.trigger` now goes only to the main UI instead of every HTML texture, because many vehicle dashboards caused performance problems [S4]. Feed dashboard screens through their controller.
- 0.39: a World Editor tool can open a UI console for a single vehicle UI texture, save the texture to a file and show some of its parameters [S4]. Use it to debug a screen.
- 0.40 changed several stock dashboards (e.g. the Covet race dashboard can now use common digital gauges) [S5], so expect stock gauge files to change between versions.

## Not documented (where to look)

- No official page found describes the JavaScript functions the controller calls in the HTML page or the data shape it passes. The old community wiki pages on vehicle HTML now redirect to the main docs [S6].
- A BeamNG programmer noted in 2021 that the CEF UI ran without GPU rasterisation (hardware acceleration off), which also meant WebGL was unavailable in UI pages [S7] (staff post). Check this on your version before relying on WebGL. Community reports on CEF GPU flags are collected in **UI Stack & CEF Architecture**.

## Common mistakes

- Wrong or missing screen material, so nothing shows [S2].
- Expecting guihooks events inside a dashboard page on 0.39+ [S4].

## For AI agents

- Before writing a screen, open a stock car's JBeam in the user's install and search for `genericGauges`, `etkGauges` or `beamNavigator` to copy the current key spelling (do not paste game files into the output).
- `htmlPath` values use the `local://local/vehicles/...` form [S1][S2].
- Ask the user to verify the HTML-side function names against a stock screen. They are undocumented.
- Debug with the World Editor vehicle UI texture tool (0.39+) [S4].

## Sources
- [S1] ETK Gauges: https://documentation.beamng.com/modding/vehicle/vehicle_system/controller/gauges/etk_gauges/ (official)
- [S2] Beam Navigator: https://documentation.beamng.com/modding/vehicle/vehicle_system/controller/gauges/beam_navigator/ (official)
- [S3] Unified dashboards / genericGauges (forum, Diamondback, BeamNG Team, Sep 2021): https://www.beamng.com/posts/1375164/ (staff-post)
- [S4] BeamNG.drive v0.39 Release Notes: https://beamng.com/game/news/patch/beamng-drive-v0-39/ (patch-notes)
- [S5] BeamNG.drive v0.40 Release Notes: https://beamng.com/game/news/patch/beamng-drive-v0-40/ (patch-notes)
- [S6] Vehicle HTML (old wiki, now redirects): https://wiki.beamng.com/Vehicle_HTML (community)
- [S7] CEF hardware acceleration thread (angelo234, BeamNG Team): https://beamng.com/goto/post?id=1378616 (staff-post)

<!-- beamgraph:sources:start -->

---

## Sources & verification status

Checked claim by claim on 2026-12-14: 2 partly right, 4 confirmed. Anything not listed here has not been checked yet. Full table: **Verification Ledger**.

**Partly right**

- genericGauges controller uses configuration (materialName, htmlPath, displayWidth, displayHeight) and displayData (electrics, powertrain, customModules). ([BeamNG staff (forum)](https://www.beamng.com/posts/1375164/))
- In 2021 the CEF UI ran without GPU rasterisation, disabling WebGL. ([BeamNG staff (forum)](https://beamng.com/goto/post?id=1378616))

**Confirmed**

- etkGauges controller keys: materialName, htmlPath, unitType, textureWidth 512, textureHeight 256. ([official docs](https://documentation.beamng.com/modding/vehicle/vehicle_system/controller/gauges/etk_gauges/))
- beamNavigator keys: screenMaterialName, htmlFilePath, textureWidth, textureHeight, textureFPS. ([official docs](https://documentation.beamng.com/modding/vehicle/vehicle_system/controller/gauges/beam_navigator/))
- Dashboard screens only receive requested values; per-screen JS stays specific. ([BeamNG staff (forum)](https://www.beamng.com/posts/1375164/))
- Stock car dashboards changed in 0.40 (e.g. Covet race dash common digital gauges). ([patch notes](https://beamng.com/game/news/patch/beamng-drive-v0-40/))

<!-- beamgraph:sources:end -->

---

## Vue UI Mods (game README, 0.40.6)

<!-- beamgraph:status:start -->
> [!success] Checked: 8 statements, last on 2026-12-14
> 8 confirmed. 8 of them measured in a game install. Details in **the list at the end**.
<!-- beamgraph:status:end -->

> Written from the modding README that ships inside the game (`ui/ui-vue/mods/README.md`) and from a read-only look at a 0.40.6.0 install on 2026-12-14. The README is BeamNG's text and is not copied here; this is a summary in our own words with our own examples. Read the original in your install for the full detail.

Since 0.39 the game's interface is built mainly with Vue. Besides HUD apps (see **HUD Apps (UI Apps) - Structure & app.json**), there is a separate, newer way to change the interface: Vue UI mods. A Vue UI mod is a folder of Vue single-file components (`.vue`) that the game compiles at runtime. It can put a component into a named spot in the menus, add buttons and tabs to the pause menu, or add whole new screens.

Use this note when you want to add something to the menus. For a gauge on the driving HUD, write a HUD app.

## Where the files go

- Each mod gets its own folder under `/ui/ui-vue/mods/<your_mod_name>/`.
- Inside, you write normal Vue single-file components with `<template>`, `<script setup>` and `<style lang="scss">`.
- A component may import Vue itself (`"vue"`), the game's own UI code through the `@/` alias (for example the base button component), and local `.vue`, `.js`, `.mjs`, `.json`, style and asset files from your folder.
- The game discovers mod files with a Lua module (`uiMods.lua`), compiles the `.vue` files and their imports, and mounts them.

The README points to an official example mod called "Anna's Toolbox" for a complete reference.

## Three ways to plug in

### 1. UI slots (mount a component in a fixed place)

A component declares which named slot it wants through a `modInfo` object with a `uiSlots` list in a plain `<script>` block (not `<script setup>`).

On 0.40.6.0 the slot names are built from the `MODSLOTS` table in `ui/ui-vue/src/services/uiMods/slots.js`:

| Slot | Where it appears (by name) |
| --- | --- |
| `mainmenu.top` | main menu, top area |
| `mainmenu.button` | main menu buttons |
| `vehconfig.parts.bottom` | bottom of the vehicle configuration Parts screen |
| `vehconfig.tuning.bottom` | bottom of the vehicle configuration Tuning screen |
| `test` | test slot |

The README says the slot list lives in `src/services/modManager/slots.js`, but on 0.40.6.0 that folder does not exist and the file is at `src/services/uiMods/slots.js`. Check your own install, since this may move again.

### 2. Entry point (`index.js`, no visible component)

A root `index.js` can export `onLoad` and `onUnload` (both may be async). Use it to subscribe to UI events and to register buttons or routes. The runtime calls `onUnload`, re-evaluates the module and calls `onLoad` again on every reload, so the file must not do work at the top level. Undo everything in `onUnload` that you did in `onLoad`.

### 3. Pause menu tabs and buttons, and new screens

- Pause menu: the Lua extension `ui_pause_actions` exposes `registerModTab` / `unregisterModTab` and `registerModButton` / `unregisterModButton`. A button names the `.vue` component to show by its full path under `/ui/ui-vue/mods/...`. Prefer the shared `"mods"` tab, which only appears while at least one button is registered. Tab and button IDs are global, so prefix them with your mod name.
- New screens (routes): a route is registered twice, once on the Vue side (`window.bngRoutes.add`) and once on the Lua side (`ui_router_routeManager.registerModRoutes`), with a stable, unique source ID. Remove both registrations on unload (check the README in your install for the exact steps), and pass a fallback route so the UI does not stay on a removed screen.

## Minimal example (our own)

`/ui/ui-vue/mods/bg_hello/Hello.vue`:

```vue
<script>
const modInfo = { uiSlots: ["mainmenu.top"] }
</script>

<script setup>
import { ref } from "vue"
const clicks = ref(0)
</script>

<template>
  <button class="bg-hello" @click="clicks++">BeamGraph hello: {{ clicks }}</button>
</template>

<style lang="scss" scoped>
.bg-hello { padding: 0.5em 1em; }
</style>
```

Untested in game. Pack it like any mod, with `ui/` at the zip root (see **Packing & Shipping a Mod**).

## Developing and debugging

- The Vue debug overlay has a Mods panel that reloads one mod or all mods. File changes are picked up while developing.
- Compile and runtime errors show in the UI and in the DevTools console (start the game with `-cefdev`, see **HUD Apps (UI Apps) - Structure & app.json**).

## What the install shows about HUD apps (0.40.6.0)

Counted read-only in `ui/modules/apps/` (117 folders, 108 with an `app.json`):

- 59 official HUD apps ship an `app.vue`, 40 still ship an `app.js` (AngularJS). Vue is now the majority, but both kinds still ship in official content. A file count does not show whether Angular apps from mods still load.
- All 108 `app.json` files have `domElement`, `name`, `css`, `author`, `version`, `directive` and `category`. Nearly all have `description`, `isAuxiliary` and `types`. 41 set `"vue": true`.
- `category` values used: `Gameplay`, `Dashboard`, `Debug`, `Telemetry`, `General`, `Photomode`. `types` entries have the form `ui.apps.categories.vehicle_info`, the same form as keys in the official translation table. That they resolve to those translation entries is an inference.
- 39 apps ship `mockdata/snapshot.json`, the preview data for the layout editor added in 0.40.

## Common mistakes

- Putting `modInfo` inside `<script setup>`. It must be in a normal `<script>` block.
- Doing work at the top level of `index.js`. It runs again on every reload, so registrations pile up.
- Generic tab, button or route IDs. They are global, and registering an existing ID replaces someone else's.

## For AI agents

- Before writing a Vue UI mod, read `ui/ui-vue/mods/README.md` and `ui/ui-vue/src/services/uiMods/slots.js` in the user's install. Slot names change between versions.
- Use a mod-specific prefix for every ID (`<modname>-...`).
- Pair every register call in `onLoad` with an unregister in `onUnload`.
- For a gauge on the driving HUD, write a HUD app instead (**HUD Apps (UI Apps) - Structure & app.json**).

## Sources

- [S1] `ui/ui-vue/mods/README.md` in the BeamNG.drive 0.40.6.0 install (read-only): install
- [S2] `ui/ui-vue/src/services/uiMods/slots.js`, `ui/modules/apps/*/app.json` in the same install (counts and names only): install
- [S3] BeamNG.drive v0.39 patch notes: https://beamng.com/game/news/patch/beamng-drive-v0-39/ (patch-notes)

<!-- beamgraph:sources:start -->

---

## Sources & verification status

Checked claim by claim on 2026-12-14: 8 confirmed. Anything not listed here has not been checked yet. Full table: **Verification Ledger**.

**Confirmed**

- Vue UI mods live in /ui/ui-vue/mods/<mod_name>/ and are Vue single-file components compiled at runtime (game install: ui/ui-vue/mods/README.md). Measured: The game's own modding README states the folder and that SFCs are compiled by the runtime.
- A component claims a UI slot through modInfo.uiSlots in a plain <script> block (game install: ui/ui-vue/mods/README.md). Measured: README section 'UI slots'.
- Slot names on 0.40.6.0: test, mainmenu.top, mainmenu.button, vehconfig.parts.bottom, vehconfig.tuning.bottom (game install: ui/ui-vue/src/services/uiMods/slots.js). Measured: MODSLOTS table, 30-line file; names built by joining nested keys with dots.
- The README's path src/services/modManager/slots.js is stale; the file is src/services/uiMods/slots.js (game install: ui/ui-vue/src/services/). Measured: No modManager folder exists; uiMods/ holds compiler.js, index.js, manager.js, meta.js, slots.js, source.js.
- index.js entry point exports onLoad/onUnload; runtime calls onUnload, re-evaluates, then onLoad on reload (game install: ui/ui-vue/mods/README.md). Measured: README section 'Entry point'.
- Pause menu buttons/tabs register through the ui_pause_actions Lua extension; IDs are global (game install: ui/ui-vue/mods/README.md). Measured: README section 'Pause menu'.
- Standalone routes are registered on the Vue side (window.bngRoutes) and the Lua side (ui_router_routeManager.registerModRoutes) (game install: ui/ui-vue/mods/README.md). Measured: README section 'Standalone routes'.
- A Vue UI mod component with modInfo.uiSlots ['mainmenu.top'] mounts at the top of the main menu (game install: in-game test 2026-12-14). Measured: Owner confirmed the button appears and counts clicks, 0.40.6.0.

<!-- beamgraph:sources:end -->

---

## Worked Example - Digital Gauge HUD App

<!-- beamgraph:status:start -->
> [!success] Checked: 2 statements, last on 2026-12-14
> 1 confirmed, 1 corrected after the check. Details in **the list at the end**.
<!-- beamgraph:status:end -->

> Researched 2026-12-14 · Game version in sources: app format from the official AngularJS tutorial (not version-specific); Vue status from 0.39/0.40 release notes. Inline markers like [S1] point to the Sources list at the end of this note.


This is a minimal, original digital dashboard app: speed, RPM, gear, fuel and boost as text plus one RPM bar. It uses the documented AngularJS app format, because that is the only HUD app format with a public official tutorial [S1].

Since 0.39 Vue is the game's primary UI framework and Angular screens run through a compatibility host [S2], so test this app on your target version. In a 0.40.6.0 install, 59 of 108 stock HUD apps ship `app.vue` and 40 ship `app.js` [S13]. For a Vue version, copy the structure of a stock `app.vue` app. The in-install `ui/ui-vue/mods/README.md` [S2] covers Vue UI mods for menus, which are a separate system (**Vue UI Mods (game README, 0.40.6)**). Background: **HUD Apps (UI Apps) - Structure & app.json** and **HUD App Data Flow (Streams, bngApi & guihooks)**.

## Files

```
my_digital_dash.zip
└─ ui/modules/apps/MyDigitalDash/
   ├─ app.json
   ├─ app.js
   └─ app.png        250 x 120 picture for the selector
```

The folder and required files [S1] and the image size [S1] come from the official tutorial.

## app.json

```json
{
  "name": "My Digital Dash",
  "author": "YourHandle",
  "version": "1.0",
  "description": "Speed, RPM, gear, fuel and boost readout",
  "directive": "myDigitalDash",
  "domElement": "<my-digital-dash></my-digital-dash>",
  "css": { "width": "260px", "height": "120px", "bottom": "20px", "right": "20px" },
  "category": "Dashboard",
  "types": ["ui.apps.categories.dashboard"],
  "preserveAspectRatio": true
}
```

- `directive` must equal the name passed to `.directive(...)` in app.js, and `domElement` is that name in lisp-case [S1].
- `css` gives a default size and one vertical plus one horizontal anchor [S1].
- `category` and `types` are not in the official (AngularJS-era) tutorial's key list, but all 108 stock app.json files on 0.40.6.0 carry `category`, and the 0.39+ app selector groups apps by it [S13]. The example sets both, with `types` holding the category translation key (`ui.apps.categories.dashboard`) [S3][S4]. This Angular example has not been loaded in game yet; the Vue starter has.

## app.js

```js
angular.module('beamng.apps')
.directive('myDigitalDash', ['StreamsManager', function (StreamsManager) {
  return {
    restrict: 'EA',
    replace: true,
    template:
      '<div style="font-family:monospace;color:#eee;background:rgba(0,0,0,.6);padding:6px;height:100%">' +
      '  <div style="font-size:2em">{{ speed }} <small>{{ unit }}</small></div>' +
      '  <div>RPM {{ rpm }} · Gear {{ gear }}</div>' +
      '  <div style="height:6px;background:#333"><div style="height:6px;background:#e33;width:{{ rpmPct }}%"></div></div>' +
      '  <div>Fuel {{ fuelPct }}% · Boost {{ boost }} psi</div>' +
      '</div>',
    link: function (scope, element, attrs) {
      var streams = ['electrics'];
      var RPM_FULL_SCALE = 8000;   // set to your car's redline
      var USE_KMH = true;

      scope.unit = USE_KMH ? 'km/h' : 'mph';
      StreamsManager.add(streams);

      scope.$on('$destroy', function () {
        StreamsManager.remove(streams);
      });

      scope.$on('streamsUpdate', function (event, data) {
        var e = data.electrics;
        if (!e) { return; }                       // stream not ready yet
        scope.$evalAsync(function () {
          var ms = e.wheelspeed || 0;             // m/s
          scope.speed  = Math.round(ms * (USE_KMH ? 3.6 : 2.23694));
          scope.rpm    = Math.round(e.rpmTacho || 0);
          scope.rpmPct = Math.min(100, Math.round(100 * (e.rpmTacho || 0) / RPM_FULL_SCALE));
          scope.gear   = (e.gear !== undefined) ? e.gear : '-';
          scope.fuelPct = Math.round(100 * (e.fuel || 0));
          scope.boost  = (e.boost || 0).toFixed(1);
        });
      });
    }
  };
}]);
```

What each part relies on:

- Module `beamng.apps`, `StreamsManager` injection, `restrict: 'EA'`, `replace: true`, `template` and `link(scope, element, attrs)` follow the official tutorial [S1].
- `StreamsManager.add` at start, `StreamsManager.remove` in `$destroy`, values from the `streamsUpdate` event [S1].
- Key names and units (`wheelspeed` m/s, `rpmTacho` rpm, `gear` string, `fuel` 0..1, `boost` PSI) come from the electrics documentation [S5]. The assumption that the `electrics` stream exposes them under the same names comes from the community pattern `streams.electrics.<key>` [S6] (community). Confirm it in DevTools, since streams are not formally documented [S7].
- `scope.$evalAsync` and the guard for a missing `electrics` object are ordinary AngularJS defensive coding. BeamNG does not document them.
- The inline `width:{{ rpmPct }}%` style keeps the example simple. `ng-style` is the more usual AngularJS way.

## Testing it

1. Zip the mod so `ui/` sits at the zip root (no extra top folder), or drop the folder into the user folder's `ui/modules/apps` for quick tests [S1][S8].
2. Start the game with `-cefdev` so the UI devtools are available [S9], and press `Ctrl+U` to open them [S2].
3. Add the app through the HUD Apps layout editor in the Pause menu (0.39+) [S2][S10]. If it is missing, close and reopen the list [S1].
4. In DevTools, log `data.electrics` once inside the handler to see which keys your version actually sends.
5. After editing `app.js`, reload the UI with `F5` [S11].

## Variations

- Settings such as unit choice or redline: add `settings.json` and `require: '^bngApp'`, then use `ctrl.getSettings()` and `ctrl.saveSettings()` [S1].
- Sample data for the 0.40 layout editor preview: `mockdata/snapshot.json` inside the app folder [S12]. Its schema is not documented publicly.
- A gauge drawn on the car's own dashboard screen uses a different system (vehicle HTML textures); see **Vehicle Dashboard Screens (HTML Textures)**.

## Common mistakes

- `directive`/`domElement` mismatch with app.js [S1].
- No `StreamsManager.remove` on destroy [S1].
- Treating `wheelspeed` as km/h. It is m/s [S5].
- Zipping with an extra folder level or leaving files at the zip root in the wrong structure [S8].

## For AI agents

- Generate exactly three files under `ui/modules/apps/<AppName>/`. Keep the directive name camelCase and domElement lisp-case. Include `category` in app.json: stock 0.40 files all set it.
- Convert speeds from m/s, and keep `fuel` as a 0..1 fraction.
- Guard against a missing `streams.electrics` on the first updates.
- Ask the user for the target game version. On 0.39+, warn that this is the legacy Angular format (still used by 40 of 108 stock apps on 0.40.6.0 [S13]) and offer to model a Vue version on a stock app that ships `app.vue`.
- Put the user's handle, not full legal name, in `author`.

## Sources
- [S1] Creating an app: https://documentation.beamng.com/modding/ui/app_creation/ (official)
- [S2] BeamNG.drive v0.39 Release Notes: https://beamng.com/game/news/patch/beamng-drive-v0-39/ (patch-notes)
- [S3] UI apps (BeamMP docs): https://docs.beammp.com/beamng/dev/modding/ui-apps/ (community)
- [S4] BeamNG/i18n repository: https://github.com/BeamNG/i18n (official-github)
- [S5] Electrics: https://documentation.beamng.com/modding/vehicle/vehicle_system/electrics/ (official)
- [S6] Help with streams in UI (forum, 2017): https://www.beamng.com/goto/post?id=649854 (community)
- [S7] Documentation feedback thread (stenyak, BeamNG Team): https://beamng.com/goto/post?id=1695349 (staff-post)
- [S8] Mod Support: https://documentation.beamng.com/modding/mod-support/ (official)
- [S9] Launch Arguments: https://documentation.beamng.com/modding/programming/launch_arguments/ (official)
- [S10] Long Time, Now See v0.39 (blog): https://beamng.com/game/news/blog/beamng-drive-v0-39/ (patch-notes)
- [S11] Virtual Machines: https://documentation.beamng.com/modding/programming/virtualmachines/ (official)
- [S12] BeamNG.drive v0.40 Release Notes: https://beamng.com/game/news/patch/beamng-drive-v0-40/ (patch-notes)
- [S13] Install check, game 0.40.6.0 (read-only count of `ui/modules/apps`, 2026-12-14): `sources/claims/M-install-ui-0.40.6.json` (install)

<!-- beamgraph:sources:start -->

---

## Sources & verification status

Checked claim by claim on 2026-12-14: 1 partly right, 1 confirmed. Anything not listed here has not been checked yet. Full table: **Verification Ledger**.

**Partly right**

- Worked example uses only documented Angular app API and electrics keys. ([official docs](https://documentation.beamng.com/modding/ui/app_creation/))

**Confirmed**

- Mods must not leave files at zip root or add extra folder layers. ([official docs](https://documentation.beamng.com/modding/mod-support/))

<!-- beamgraph:sources:end -->

---


# Section: 12 - Publishing & Support

## Avoiding Overwrites & Mod Conflicts

<!-- beamgraph:status:start -->
> [!success] Checked: 18 statements, last on 2026-12-14
> 17 confirmed, 1 corrected after the check. Details in **the list at the end**.
<!-- beamgraph:status:end -->

> Researched 2026-12-14 · Game version in sources: docs April 2026; asset system from 0.37 (Sept 2025); known-issues list for 0.39/0.40. Inline markers like [S1] point to the Sources list at the end of this note.

Every mod is mounted into the same virtual file system as the game, so a file, JBeam part, mesh or material that shares a name with official content (or with another mod) replaces it. That can break official vehicles and other mods, and it can get your upload rejected from the repository. Below is what BeamNG checks for and how to keep your content unique. For how files are merged, see **Mod Folder Anatomy & VFS**; for packing, see **Packing & Shipping a Mod**. The game's own rule file asks for the same unique names: **BeamNG's Own Rules for Modders**.

## Why it matters

- The repository only approves mods that do not conflict with original game files, so that players' games keep working and mods do not break after a game update. [S1]
- The modding guidelines forbid overwriting default game data, and they name JBeam parts, mesh names in `.dae` files and objects in `materials.json` files explicitly. [S2]
- The guidelines also ask for unique file and part names so you do not overwrite the game or other modders, and so nobody overwrites you later. [S2]
- Files load by priority: anything in the user folder at the same relative path as a game file wins over the game file. [S3] A mod that replaces core game files can stop the game from working at all, or leave you stuck on a loading screen. [S4]

## What to rename

JBeam part names must be unique. When you copy an official part to modify it, rename it. Also delete any other parts left over in the copied file (for example, unused intakes or internals below an engine part you edited). [S1] See **Vehicle Configs (.pc & info.json)** for how part names are referenced.

For meshes, export only the mesh objects you changed or added in your `.dae`, and give them unique names, so no official mesh is replaced. [S1]

Do not copy a whole vehicle model and its material file into another vehicle's folder. These assets are not always cleared from memory between spawns, so an outdated copy can break the original vehicle later in the same session. Keep only the meshes you use, and rename both the mesh objects and their material names in your 3D software. [S1]

In material files, keep only the materials your mod uses. Rename the material's main key, `name` and `mapTo` to match the renamed material on the mesh. [S1] Use `materials.json`, not the deprecated `materials.cs`. You can also give the file itself a unique name, such as `mymod.materials.json`, to avoid clashing with base files. [S5] See **main.materials.json (PBR 1.5)**.

Put vehicle content in its own subfolder under `/vehicles/`, and watch the console for "duplicate files found" warnings. [S5] Give the zip a unique file name; the guidelines suggest adding your username, for example `pickupengine_username`. [S2] Skins need their textures and `materials.json` in a subfolder, and a unique subfolder and "Global Skin" name. [S2]

A Blender tip from the docs: *Object > Clean up > Remove Unused Material Slots* shows which material slots a mesh really uses, which helps when meshes taken from BeamNG still carry unused development materials. [S1]

## When overwriting can't be avoided

- Rebuild the change as an alternate part instead of editing an official part in place. It is less convenient, but it survives game updates. [S1]
- If there is truly no way to avoid replacing stock content, post the mod in the Mods section of the forums instead of the repository. Forum mods do not have to meet repository standards. [S1]

## Shared assets (0.37+)

- Since 0.37, shared map assets live in a central `/assets` folder, and `.link` files in level folders point to them. Old paths keep working through these links. [S6][S7]
- BeamNG staff said in Sept 2025 that modders cannot make their own `.link` files yet. If you change a shared asset, copy it into your own mod and edit it there. Never overwrite files in `assets/`. [S7]

## Mod-vs-mod conflicts (player side)

- BeamNG's docs list conflicts between mods, mods replacing core files, and outdated or broken mods as common causes of mod problems. [S4]
- They recommend running no more than 20 to 30 mods at once, because some will conflict. [S8]
- A known issue in 0.39 and 0.40: somewhere between about 300 and 500 mods, the game stops loading more. Keep active mods under 300. [S9]
- In 2018 a staff member suspected that two repository mods sharing a zip name (both `dragstrip.zip`) could cause problems. Their fix was to turn off automatic mod updates in the options, then remove one mod with the X in the Mods Manager. [S10] (Old post; the UI may differ now.)
- 0.40 removed the "show possibly broken mods" button because it gave too many false positives. [S11]

## Common mistakes

- Copying a part file and leaving the original part name, or leaving extra unmodified parts in it. [S1]
- Exporting the whole donor vehicle mesh instead of only the changed objects. [S1]
- Shipping a full copied material file with unchanged material names. [S1]
- Using `materials.cs`. [S5]
- Installing a mod into the game install folder instead of the user folder, which can corrupt the installation. [S4]

## For AI agents

- Before packing, collect every JBeam part name, every `.dae` mesh object name and every material key/`name`/`mapTo` in the mod. Compare them against the user's game install (`<install>/vehicles/**` and the content zips there). Any match is an overwrite: rename it.
- Make sure the mod has no file at the same relative path as a game file, unless the user wants a forum-only mod and accepts that.
- Prefer `<modname>.materials.json` over a generic `main.materials.json` in folders the game already uses.
- Never write into `assets/` paths that the game owns.
- After loading, search the console or `beamng.log` for "duplicate files found".
- Suggest a zip name with the author's username as a suffix.

## Sources
- [S1] Overwriting game files issues: https://documentation.beamng.com/modding/mod-support/overwritting/ (official)
- [S2] Modding Guidelines: https://www.beamng.com/game/support/policies/modding-guidelines/ (official)
- [S3] Userfolder (Structure & Priority): https://documentation.beamng.com/support/userfolder/ (official)
- [S4] Common issues with mods: https://documentation.beamng.com/tutorials/mods/troubleshooting-mods/ (official)
- [S5] Mod Support (FAQ #5, #11): https://documentation.beamng.com/modding/mod-support/ (official)
- [S6] Indulge the Luxury in BeamNG.drive v0.37: https://beamng.com/game/news/blog/beamng-drive-v0-37/ (patch-notes)
- [S7] OFFICIAL – New Asset Management System (Brigo, BeamNG Team): https://www.beamng.com/threads/106367/ (staff-post)
- [S8] How to install mods: https://documentation.beamng.com/tutorials/mods/installing-mods/ (official)
- [S9] Known Issues (0.39, 0.40): https://documentation.beamng.com/known-issues/ (official)
- [S10] Conflicting mods from repo cannot be unsubscribed from (Nadeox1, BeamNG Team, 2018): https://www.beamng.com/threads/conflicting-mods-from-repo-cannot-be-unsubscribed-from.58987 (staff-post)
- [S11] Get Comfy and Split the Screen in v0.40: https://beamng.com/game/news/blog/beamng-drive-v0-40/ (patch-notes)

<!-- beamgraph:sources:start -->

---

## Sources & verification status

Checked claim by claim on 2026-12-14: 1 partly right, 17 confirmed. Anything not listed here has not been checked yet. Full table: **Verification Ledger**.

**Partly right**

- A staff member suspected same-named repo zips could cause issues; workaround was disabling automatic mod updates and removing via Mods Manager X. ([BeamNG staff (forum)](https://www.beamng.com/threads/conflicting-mods-from-repo-cannot-be-unsubscribed-from.58987))

**Confirmed**

- Repository approval requires that a mod not conflict with original game files. ([official docs](https://documentation.beamng.com/modding/mod-support/overwritting/))
- Guidelines forbid overwriting default data including jbeam parts, .dae mesh names and materials.json objects. ([official docs](https://www.beamng.com/game/support/policies/modding-guidelines/))
- Files in the user folder at the same relative path as game files load instead of the game files. ([official docs](https://documentation.beamng.com/support/userfolder/))
- Copied JBeam parts must be renamed and leftover unmodified parts removed from the file. ([official docs](https://documentation.beamng.com/modding/mod-support/overwritting/))
- Export only modified mesh objects to the .dae and rename them uniquely. ([official docs](https://documentation.beamng.com/modding/mod-support/overwritting/))
- Copying a full vehicle model and material file to another vehicle can break the original in the same session because assets are not always cleared from memory. ([official docs](https://documentation.beamng.com/modding/mod-support/overwritting/))
- Material files should contain only used materials, with key, name and mapTo renamed to match the mesh material. ([official docs](https://documentation.beamng.com/modding/mod-support/overwritting/))
- Use materials.json instead of deprecated materials.cs; a uniquely named file like mymod.materials.json avoids conflicts. ([official docs](https://documentation.beamng.com/modding/mod-support/))
- Check the console for 'duplicate files found' warnings and use subfolders inside /vehicles/. ([official docs](https://documentation.beamng.com/modding/mod-support/))
- Unique zip filenames are required; adding the username is suggested. ([official docs](https://www.beamng.com/game/support/policies/modding-guidelines/))
- If overwriting is unavoidable, implement as alternate part or post on the forums instead of the repository. ([official docs](https://documentation.beamng.com/modding/mod-support/overwritting/))
- Since 0.37 shared map assets are centralised under /assets with .link files keeping old paths valid. ([BeamNG staff (forum)](https://www.beamng.com/threads/106367/))
- Custom .link files are not yet available to modders; modified assets must be copied into the mod, not overwritten in assets/. ([BeamNG staff (forum)](https://www.beamng.com/threads/106367/))
- BeamNG recommends not using more than 20-30 mods at once. ([official docs](https://documentation.beamng.com/tutorials/mods/installing-mods/))
- Known issue (0.39, 0.40): beyond roughly 300-500 mods the game refuses to load more; keep under 300. ([official docs](https://documentation.beamng.com/known-issues/))
- v0.40 removed the 'show possibly broken mods' button. ([patch notes](https://beamng.com/game/news/blog/beamng-drive-v0-40/))
- Mods replacing core files can break game logic and installing into the install folder can corrupt the install. ([official docs](https://documentation.beamng.com/tutorials/mods/troubleshooting-mods/))

<!-- beamgraph:sources:end -->

---

## Mod Licensing, EULA & Asset Rights

<!-- beamgraph:status:start -->
> [!success] Checked: 18 statements, last on 2026-12-14
> 17 confirmed, 1 corrected after the check. Details in **the list at the end**.
<!-- beamgraph:status:end -->

> Researched 2026-12-14 · Game version in sources: not stated (EULA and policy pages are not tied to a game version). Inline markers like [S1] point to the Sources list at the end of this note.

This note covers what BeamNG's legal texts say about making and sharing mods: what the EULA lets you do with the game's files, what rights you give BeamNG when you upload, which official code you may reuse, and when you need permission. It is a plain summary of the official texts and is not legal advice. Read the linked pages yourself before acting on it. For the repository rules that come from these terms, see **Mod Repository Submission & Rules**. The game also ships its own short rule file, summarised in **BeamNG's Own Rules for Modders**; its content-rights rule agrees with this page.

## What the EULA says about modding

- The licence does not let you change the game's source code or build parts of the game into another work, except where the modding guidelines allow it (EULA §3.3). [S1]
- The ban on reverse engineering or decompiling explicitly says that modding the game's content files is not reverse engineering (§4.2). [S1]
- Modding is allowed only as the modding guidelines permit (§4.2). The EULA points to the guidelines by link to define what modding is permitted (§3.3, §4.2), so breaking them may also mean acting outside the licence. That is a reading of the text, not something the EULA states. [S1][S2]
- Without permission you may not copy or distribute the Software or parts of it beyond what the EULA allows (§4.1/§4.2), and you may not use the Software or any part of it commercially (§4.2). [S1]
- You may not remove or change BeamNG logos in the game's interface. A UI skin may show your own logo only if BeamNG's logo stays at least the same size (§4.2). [S1]
- BeamNG may change the game in ways that stop older content from working (§2.3). Keeping user content working is the creator's job, not BeamNG's (§11.8). [S1]

## User Generated Content (EULA §11)

- Mods, skins, textures and replays all count as "User Generated Content" (§11.1). [S1]
- You keep ownership of your UGC, assuming you have the rights to it. Uploading or sharing it on beamng.com or BeamNG services gives BeamNG a worldwide, royalty-free, perpetual, irrevocable, non-exclusive, sublicensable licence to use, copy, distribute, modify and make derivative works from it (§11.2). [S1]
- If BeamNG sells your UGC or adds it to the game, it will pay the creator and make a separate licence agreement (§11.2). [S1]
- You waive your moral rights towards BeamNG for content you give them (§11.3). [S1]
- You should not set special usage terms or licence fees for UGC distributed or promoted on beamng.com and BeamNG services (§11.4). [S1]
- Sharing UGC anywhere on the internet means you accept that other users may use, copy and archive it and make derivative works (§11.5). BeamNG will not enforce your rights against other users; you must deal with disputes yourself (§11.6). [S1]
- To have your mod published on BeamNG's site you must fix bugs when BeamNG asks. You can remove your content at any time, but people who already have a copy keep their rights (§11.7). [S1]
- BeamNG may modify, re-upload or take down UGC without notice (§11.9). [S1]
- You promise your UGC does not infringe anyone else's rights or break any law, and you indemnify BeamNG if it does (§11.10). [S1]

## Picking a licence and reusing other people's work

- BeamNG's docs recommend choosing a licence for your mod. Work you made entirely yourself can go under any licence you like, as far as your own rights go. They advise naming an explicit licence instead of saying "public domain", which does not exist legally everywhere. [S3]
- For mods listed on beamng.com the EULA adds two terms. §11.4: creators "should not setup special usage terms or license fees" for UGC distributed or advertised within beamng.com and BeamNG services. §11.5: anyone who shares UGC on the internet accepts that other users may use, copy and archive it and create derivative works. A licence that matches these terms (a permissive licence, or bCDDL for code based on BeamNG's) fits a repository listing. A restrictive licence (no re-uploads, no derivatives, non-commercial only) is in tension with §11.4 and §11.5 there; how the two interact has not been tested. This is a reading of the text, not legal advice. [S1]
- For anything you did not make from scratch, check its original licence and follow it. If its terms don't fit your plans, get explicit permission or use different assets. BeamNG can consider your mod for the repository when it respects licences and the law. [S3]
- Much of BeamNG's official source code is released under the open-source bCDDL licence. You may copy or modify it in your mod as long as you follow bCDDL. [S3] The protocols page names `lua/vehicle/protocols/*.lua` as an example: you may copy and modify them and redistribute the result under bCDDL or a compatible licence. [S4]
- bCDDL v1.1 §3.1: Covered Software you distribute must be available in Source Code form, only under bCDDL, with a copy of the licence included. For Lua shipped as plain source that means keeping it under bCDDL with the licence text; compiled or obfuscated forms must come with the source as well. Your own separate files may use other licences (see the licence text on larger works). [S5]
- The documented bCDDL permission covers source code. The docs found do not say that official meshes, textures or sounds are under bCDDL. For reusing BeamNG assets outside BeamNG (for example in other games), a BeamNG Team member said in 2022 that it is decided case by case through BeamNG's licensing team. [S3][S6]

## Trademarks

- BeamNG's trademark guidelines let others use BeamNG's *word* marks to refer to its products. The logos are not covered by this. [S7]
- You may not put BeamNG trademarks into your own product names, logos, company names or domains, or use marks that could be confused with them. [S7]

## Common mistakes

- Treating "free mod" as permission to reuse game rips or other modders' work. The guidelines and forum rules require permission. [S2][S8]
- Releasing with no stated licence when you want others to be allowed to reuse your work outside BeamNG's community (inside it, §11.5 already lets other users reuse shared UGC). [S1][S3]
- Copying official Lua without keeping bCDDL terms and source availability. [S4][S5]
- Adding paid or special usage terms to a listing hosted on beamng.com. [S1]

## For AI agents

- When you copy or adapt official `.lua` code into a mod, keep a bCDDL notice, include the licence text (or a link to https://beamng.com/bCDDL-1.1.txt), and keep the source readable. Do not obfuscate it.
- Do not put extracted official meshes, textures or sounds into a mod meant to be shared outside BeamNG. Inside a BeamNG mod, reference official assets by path where possible instead of copying them (see **Avoiding Overwrites & Mod Conflicts**).
- Ask the user to name a licence for their own work, and add a LICENSE note to the repository listing text (the guidelines say no readme files inside the zip). For a beamng.com listing, suggest only permissive or bCDDL-compatible terms (EULA §11.4 and §11.5); mention that this is not legal advice.
- If the mod contains third-party assets, record where each came from and whether there is permission. Stop before publishing if permission is missing.
- Do not name the mod or its branding after BeamNG trademarks.

## Unconfirmed

- Whether a LICENSE file inside the zip counts as a disallowed "readme". The guidelines ban readmes and unused files but do not mention licence files.
- Which official non-code assets (if any) are under bCDDL. The pages checked do not say.

## Sources
- [S1] End User License and Warranty Agreement: https://www.beamng.com/game/support/policies/eula/ (official)
- [S2] Modding Guidelines: https://www.beamng.com/game/support/policies/modding-guidelines/ (official)
- [S3] Protecting your mods: https://documentation.beamng.com/modding/programming/legal/ (official)
- [S4] Protocols: https://documentation.beamng.com/modding/protocols/ (official)
- [S5] bCDDL v1.1 licence text: https://beamng.com/bCDDL-1.1.txt (official)
- [S6] What is BeamNG's stance in terms of the use of their assets? (Leeloo, BeamNG Team, 2022): https://www.beamng.com/threads/what-is-beamngs-stance-in-terms-of-the-use-of-their-assets.84563/ (staff-post)
- [S7] Trademark Usage Guidelines: https://www.beamng.com/game/support/policies/trademark-guidelines/ (official)
- [S8] Forum Rules: https://www.beamng.com/game/support/policies/forum-rules/ (official)

<!-- beamgraph:sources:start -->

---

## Sources & verification status

Checked claim by claim on 2026-12-14: 1 partly right, 17 confirmed. Anything not listed here has not been checked yet. Full table: **Verification Ledger**.

**Partly right**

- bCDDL 1.1 §3.1 requires distributing source form under bCDDL and including a copy of the licence. ([official docs](https://beamng.com/bCDDL-1.1.txt)). **Correction:** §3.1: Covered Software you distribute must be available in Source Code form, only under bCDDL, with a copy of the licence. For Lua shipped as plain source that means keeping it under bCDDL with the licence text; compiled or obfuscated forms need the source too. Your own separate files may use other licences.

**Confirmed**

- EULA §3.3: license does not permit modifying source or integrating game parts into other works except as permitted by modding guidelines. ([official docs](https://www.beamng.com/game/support/policies/eula/))
- EULA §4.2: modding content files is not reverse engineering; modding allowed only as permitted by guidelines. ([official docs](https://www.beamng.com/game/support/policies/eula/))
- EULA §4.2 forbids commercial exploitation of the Software or its parts without written approval. ([official docs](https://www.beamng.com/game/support/policies/eula/))
- EULA §4.2: UI skins may show own logos only if BeamNG logos stay at least the same size. ([official docs](https://www.beamng.com/game/support/policies/eula/))
- UGC (mods, skins, textures etc.) stays the creator's but grants BeamNG a broad perpetual sublicensable licence when shared on BeamNG services. ([official docs](https://www.beamng.com/game/support/policies/eula/))
- If BeamNG sells or integrates UGC, it compensates creators with a separate agreement. ([official docs](https://www.beamng.com/game/support/policies/eula/))
- Users should not set special usage terms or licence fees for UGC distributed on beamng.com. ([official docs](https://www.beamng.com/game/support/policies/eula/))
- Sharing UGC online means other users may use, copy, archive and derive; BeamNG won't enforce creator rights. ([official docs](https://www.beamng.com/game/support/policies/eula/))
- Creators must fix bugs on request to be published; removal doesn't revoke existing copies; BeamNG may take down UGC. ([official docs](https://www.beamng.com/game/support/policies/eula/))
- Creators are responsible for keeping UGC up to date; BeamNG need not fix broken UGC. ([official docs](https://www.beamng.com/game/support/policies/eula/))
- Creators warrant UGC doesn't infringe rights and indemnify BeamNG. ([official docs](https://www.beamng.com/game/support/policies/eula/))
- BeamNG advises choosing an explicit licence; public domain does not exist in all jurisdictions. ([official docs](https://documentation.beamng.com/modding/programming/legal/))
- For non-original assets you must comply with original licence or get explicit permission; this enables repository consideration. ([official docs](https://documentation.beamng.com/modding/programming/legal/))
- Much official BeamNG source code is under the open-source bCDDL; you may reuse it in mods under bCDDL terms. ([official docs](https://documentation.beamng.com/modding/programming/legal/))
- Official lua/vehicle/protocols/*.lua are bCDDL and may be copied, modified and redistributed under bCDDL or compatible licence. ([official docs](https://documentation.beamng.com/modding/protocols/))
- Trademark guidelines allow referential use of BeamNG word marks but not logos; marks may not be incorporated into own product names. ([official docs](https://www.beamng.com/game/support/policies/trademark-guidelines/))
- Whether official non-code assets are bCDDL, or whether a LICENSE file counts as a disallowed readme, is not documented. ([official docs](https://documentation.beamng.com/modding/programming/legal/))

<!-- beamgraph:sources:end -->

---

## Mod Repository Submission & Rules

<!-- beamgraph:status:start -->
> [!success] Checked: 23 statements, last on 2026-12-14
> 21 confirmed, 2 corrected after the check. Details in **the list at the end**.
<!-- beamgraph:status:end -->

> Researched 2026-12-14 · Game version in sources: not stated. The guidelines page has no version or date; the staff posts date from 2015 to 2023. Inline markers like [S1] point to the Sources list at the end of this note.

The official mod repository at beamng.com/resources is the "Mods" tab of the BeamNG site and the in-game Repository. Players can subscribe there and get updates automatically. Every upload is reviewed by hand before it goes public. Below are BeamNG's own rules for what you may upload, how a listing should look, how updates work, and what is rejected. It also covers the separate rules for posting mods in the forum's Mods section, which is the fallback for mods the repository will not accept. Before uploading, read **Packing & Shipping a Mod** and **Avoiding Overwrites & Mod Conflicts**. For the legal side, read **Mod Licensing, EULA & Asset Rights**. The game folder's own rule file says much the same; see **BeamNG's Own Rules for Modders**.

## What a repository mod must be (Modding Guidelines)

- It works with no extra steps. Players install it by dropping the zip into `mods` or pressing the install button. It must use the correct folder structure. [S1]
- It is yours, or you have permission. You must be the author, or have permission to use other users' content. Copyrighted content, and other users' content without permission, is not allowed. [S1]
- Use a unique zip file name (adding your username is suggested) and unique file and part names. [S1]
- File names may only use `A-Z a-z 0-9 - _`, and must not contain a version number. [S1]
- Check before uploading that the mod does not print error messages to the console. [S1]
- Describe the mod in the overview and include at least two images where that makes sense. Add short usage notes if they are needed. Upload pictures only with the "Upload Images" button. [S1]
- Leave out unused files and readme files (use the overview instead), and keep the file size as small as possible. [S1]
- Do not copy a whole map or car just to add one detail. [S1]
- Do not spam lots of tiny mods; group them sensibly. [S1]
- Do not upload inappropriate content. [S1]
- For skins, textures and `materials.json` go in a subfolder. DDS textures are strongly recommended. Use a unique subfolder name and a unique "Global Skin" name. [S1]
- BeamNG keeps the right to approve only mods of a certain quality. Mods that are not kept working with the current game may get an "Outdated" tag or be archived. [S1]

## Uploading (staff guide)

This follows a staff guide from 2015, last edited 2017. The UI may have changed since, so treat these steps as a rough guide, not current rules. [S2]

1. While logged in, open the Mods page and click Add Resource.
2. Pick the category.
3. Fill in the title, description, version and tagline, and upload the zip. It must work when simply placed in `mods`.
4. Set tags and the support thread link. You can tick "Upload Resource Icon" to add a 96×96 thumbnail.
5. If your mod already has a forum thread, put the link in the description, and moderators will connect the two.

Current repository categories include Vehicles (e.g. Land), Props, Terrains/Levels/Maps, Scenarios, Skins, Sounds, User Interface Apps, License Plates, Track Builder, Automation, and Mods of Mods. [S3]

## Review and approval

- Moderators check every mod by hand before it goes public. This can take a few working days, and longer over weekends. [S1][S4]
- If your mod leaves "pending approval" without being published, you get a private message explaining what to fix. [S4]
- A staff member wrote in 2015 that reviewers test the mod themselves. They look for errors and broken content and may fix small problems themselves. Obviously low-effort mods are less likely to be approved. [S5] This is an old forum reply, not a current policy statement.
- The packing and overwriting help pages are written for authors sent there by a moderator. Bad packing and overwriting game files are common reasons for rejection. [S6][S7]
- BeamNG's mod-support hours are Monday to Friday, 10:00 to 15:00 CET. They aim to answer within 1 to 2 working days. [S4]
- If BeamNG asks you to fix bugs, you must do so for the mod to be published on their site (EULA §11.7). [S8]

## Updating a mod

- Use the blue Post resource update button on your mod's page. [S1]
- Keep exactly the same zip file name. The new file then replaces the old one for players, instead of both being installed side by side. [S1]
- Increase the version number (for example 0.1 to 0.2) and summarise what changed. [S1]
- Players who subscribed get updates automatically. [S9]

## Ripped, ported and third-party content

- The repository guidelines ban copyrighted content and other users' content without permission. [S1]
- The forum rules ban content published without the author's explicit permission. [S10]
- The forum Mods-section rules (staff, updated January 2023) apply to mods posted as threads instead of repository uploads [S11]:
  - The uploader is fully responsible for what they post, and needs all permissions and credits for content they did not make.
  - Using assets from other sources without credit gets the thread removed. Credit is required whether or not the asset was modified.
  - Using credited assets from other sources is the uploader's own risk. The thread is removed if the copyright holder files a claim.
  - Using assets from other community users needs their explicit permission first.
  - Deliberately false credits count as stealing.
  - Do not open a thread for a downloaded 3D model with little or no work done, or for a model you have only just started.
  - Downloads may be forum attachments or file-host links. Links to third-party mod websites are not allowed unless an admin agrees.
- On reusing BeamNG's own assets outside the game, a BeamNG Team member said in 2022 that it depends on the case and you should contact BeamNG's licensing team. [S12]

## Common mistakes

- Putting a version number in the zip name, or changing the zip name in an update. [S1]
- Adding a readme file instead of using the overview. [S1]
- Uploading with console errors. [S1]
- Uploading an Automation `.car` file. [S4]
- Uploading content you have no permission to use. [S1][S11]

## For AI agents

- Check the zip name against `^[A-Za-z0-9_-]+\.zip$`, and make sure it has no version-like suffix (`_v1`, `1.2`).
- Remove `readme*`, `*.txt` notes, `.blend`/`.psd` sources and any other unused files from the package.
- Keep the zip name the same across updates, and remind the user to raise the repository "Version" field.
- Write the description in the listing text, and ask the user for at least 2 in-game screenshots.
- If the mod has assets the user did not make, ask where they came from and whether there is permission. Do not prepare a repository upload for ripped game models.
- Ask the user to check the console for errors after a clean load before uploading: launch with `-userpath <fresh folder>` holding only this mod, or disable every other mod in the Mods Manager. (Safe Mode loads no mods at all, so it cannot test one.)

## Unconfirmed

- Mod IDs. Repository URLs contain a number (e.g. `resources/<slug>.<id>/`), but no official page explains how this number relates to anything inside the mod or game.
- Size limits. No current official maximum upload size was found. The only mentions are 2013 forum posts.
- AI-generated content. The web Modding Guidelines have no rule on it. A 2026 forum thread asking for AI tags had no staff reply. The game's own `NOTE_FOR_MODDERS.md` (0.40.6.0) says generated content based on copyrighted brands, models or textures does not pass approval without the owner's permission [S13]. Nothing official covers other AI content.

## Sources
- [S1] Modding Guidelines: https://www.beamng.com/game/support/policies/modding-guidelines/ (official)
- [S2] Uploading mods to the Repository (Nadeox1, BeamNG Team): https://www.beamng.com/threads/uploading-mods-to-the-repository.16555/ (staff-post)
- [S3] Mods (repository index): https://www.beamng.com/resources/ (official)
- [S4] Mod Support: https://documentation.beamng.com/modding/mod-support/ (official)
- [S5] The mod review process (Nadeox1 reply, 2015): https://beamng.com/threads/the-mod-review-process.16902 (staff-post)
- [S6] Correctly packing mods: https://documentation.beamng.com/modding/mod-support/mod_packing/ (official)
- [S7] Overwriting game files issues: https://documentation.beamng.com/modding/mod-support/overwritting/ (official)
- [S8] EULA: https://www.beamng.com/game/support/policies/eula/ (official)
- [S9] How to install mods: https://documentation.beamng.com/tutorials/mods/installing-mods/ (official)
- [S10] Forum Rules: https://www.beamng.com/game/support/policies/forum-rules/ (official)
- [S11] Mods Section Rules – Updated January 2023 (Nadeox1, BeamNG Team): https://www.beamng.com/threads/61804 (staff-post)
- [S12] What is BeamNG's stance in terms of the use of their assets? (Leeloo, BeamNG Team, 2022): https://www.beamng.com/threads/what-is-beamngs-stance-in-terms-of-the-use-of-their-assets.84563/ (staff-post)
- [S13] `NOTE_FOR_MODDERS.md` in the game folder root (seen in 0.40.6.0): install file, summarised in **BeamNG's Own Rules for Modders** (install)

<!-- beamgraph:sources:start -->

---

## Sources & verification status

Checked claim by claim on 2026-12-14: 2 partly right, 21 confirmed. Anything not listed here has not been checked yet. Full table: **Verification Ledger**.

**Partly right**

- Upload flow: Add Resource, choose category, set title/description/version/tagline, upload zip, tags, optional 96x96 icon. ([BeamNG staff (forum)](https://www.beamng.com/threads/uploading-mods-to-the-repository.16555/))
- Reviewers test mods themselves, may fix quick issues, and low-effort mods are less likely approved. ([BeamNG staff (forum)](https://beamng.com/threads/the-mod-review-process.16902))

**Confirmed**

- Repository mods must work just by dropping the zip into mods or pressing install. ([official docs](https://www.beamng.com/game/support/policies/modding-guidelines/))
- Uploader must be author or have permission; copyrighted or others' content without permission is not allowed. ([official docs](https://www.beamng.com/game/support/policies/modding-guidelines/))
- Mod file names may only use A-Z, a-z, 0-9, - and _, and must not include a version number. ([official docs](https://www.beamng.com/game/support/policies/modding-guidelines/))
- Listings need an overview description and at least two images where applicable, uploaded via 'Upload Images'. ([official docs](https://www.beamng.com/game/support/policies/modding-guidelines/))
- No readme files, no unused files; minimise file size. ([official docs](https://www.beamng.com/game/support/policies/modding-guidelines/))
- Check for console errors before uploading. ([official docs](https://www.beamng.com/game/support/policies/modding-guidelines/))
- Do not upload many simple mods separately or copy a whole map/car to add one detail. ([official docs](https://www.beamng.com/game/support/policies/modding-guidelines/))
- Skins need textures and materials.json in a subfolder, DDS textures recommended, unique subfolder and Global Skin names. ([official docs](https://www.beamng.com/game/support/policies/modding-guidelines/))
- Outdated mods may receive an Outdated tag or be archived; BeamNG may approve only mods of certain quality. ([official docs](https://www.beamng.com/game/support/policies/modding-guidelines/))
- Updates use 'Post resource update', the exact same zip filename, an incremented version and a change summary. ([official docs](https://www.beamng.com/game/support/policies/modding-guidelines/))
- Changing the zip name on update makes old and new versions coexist instead of replacing. ([official docs](https://www.beamng.com/game/support/policies/modding-guidelines/))
- Repository categories include Vehicles/Land, Props, Terrains Levels Maps, Scenarios, Skins, Sounds, UI Apps, License Plates, Track Builder, Automation, Mods of Mods. ([official docs](https://www.beamng.com/resources/))
- All submissions are manually reviewed, which can take a few working days; rejected authors get a private message. ([official docs](https://documentation.beamng.com/modding/mod-support/))
- Official mod support hours are Mon-Fri 10:00-15:00 CET with 1-2 working day response target. ([official docs](https://documentation.beamng.com/modding/mod-support/))
- Subscribed repository mods receive automatic updates. ([official docs](https://documentation.beamng.com/tutorials/mods/installing-mods/))
- Forum rules prohibit content published without the author's explicit permission. ([official docs](https://www.beamng.com/game/support/policies/forum-rules/))
- Forum Mods-section: credits required for all external assets (modified or not); uncredited assets get threads removed; community assets need explicit prior permission. ([BeamNG staff (forum)](https://www.beamng.com/threads/61804))
- Forum Mods-section: credited external assets are at uploader's risk and removed on copyright claim; deliberate wrong credits treated as stealing. ([BeamNG staff (forum)](https://www.beamng.com/threads/61804))
- Forum Mods-section: links to third-party mod websites are not allowed without admin approval. ([BeamNG staff (forum)](https://www.beamng.com/threads/61804))
- BeamNG staff said reuse of BeamNG assets elsewhere is case by case via the licensing team. ([BeamNG staff (forum)](https://www.beamng.com/threads/what-is-beamngs-stance-in-terms-of-the-use-of-their-assets.84563/))
- No official documentation found explaining repository mod IDs, upload size limits, or AI-content policy. ([official docs](https://beamng.com/game/support/policies/modding-guidelines/))

<!-- beamgraph:sources:end -->

---

## Packing & Shipping a Mod

<!-- beamgraph:status:start -->
> [!success] Checked: 17 statements, last on 2026-12-14
> 17 confirmed. Details in **the list at the end**.
<!-- beamgraph:status:end -->

> Researched 2026-12-14 · Game version in sources: docs pages last modified April 2026 (0.38/0.39 era); applies to 0.40.x unless noted. Inline markers like [S1] point to the Sources list at the end of this note.

A BeamNG mod is shipped as a single `.zip` that the game mounts straight from the `mods` folder of the user folder, without extracting it. Whether a mod works for other people depends almost entirely on how that zip is laid out. Use this note when you turn a mod that works on your machine (usually sitting in `mods/unpacked/`) into a file you give to someone else or upload to the repository. See **Mod Folder Anatomy & VFS** for how the game merges the zip into its virtual file system, and **Avoiding Overwrites & Mod Conflicts** for naming rules inside the zip. The game's own rule file (**BeamNG's Own Rules for Modders**) and **Mod Repository Submission & Rules** cover zip names and what to leave out.

## Top-level folders go at the zip root

- When someone opens your zip, the first thing they see must be the game's own top-level folders (`vehicles`, `levels`, `lua`, `ui`, `art`, ...), not a folder named after your mod. [S1]
- If the first entry in the zip is your mod's name, it is packed wrong. [S1]
- Select the top-level folder(s) inside your mod folder and compress those. Do not compress the mod folder itself. [S1]
- You can name the zip file anything (keep it relevant to the mod). The zip stands in for the folder that held the content. [S1]
- The mod support FAQ says the same: files go in a proper structure such as `/vehicles/yourmod/`, with no loose files at the zip root and no extra wrapper folders. [S2]

For example, while developing, a config mod might live at `mods/unpacked/my_new_config/vehicles/pessima/<config>.pc`. You zip the `vehicles` folder, so the zip contains `vehicles/pessima/<config>.pc`. [S1]

## Valid top-level folders

The packing guide lists these as the top-level folders a mod can use [S1]:

| Folder | Holds |
|---|---|
| `vehicles` | individual vehicles |
| `levels` | individual levels |
| `art` | common assets for levels and missions, always loaded |
| `assets` | assets shared between levels, used with the asset linking system |
| `lua` | regular Lua scripts and code |
| `scripts` | basic scripts, usually for loading Lua extensions |
| `ui` | UI app content |
| `gameplay` | mission files |
| `settings` | settings files such as extra input maps |
| `trackEditor` | saved Track Builder files |
| `vehicleGroups` | files made in the Vehicle Groups Editor |

## Several top-level folders, or several mods in one file

- If a mod has more than one top-level folder (an Automation car usually has `vehicles` and `art`), select all of them together and compress them into one zip. [S1]
- To ship several vehicles in one file, merge them so every vehicle folder sits under one shared `vehicles` folder, then zip that. Do not put zips inside a zip. [S1][S3]
- For vehicle packs, the FAQ says to use one zip with each vehicle in its own folder inside it. Automation `art` folders may sit at the root. [S2]

## Packing from inside the game (Mods Manager)

- The in-game Mods Manager has Pack and Unpack buttons. Pack compresses `mods/unpacked/<name>/` into `mods/<name>.zip`; Unpack extracts it back into `mods/unpacked/<name>/` so you can keep editing. [S4]
- The docs reach it through ESC menu > Mods > Mods Manager > select the mod > PACK. [S4] The skin tutorial reaches the same button through Repository > Mod Manager. [S5]
- Close code editors and file explorer windows first so no file is locked during packing. [S4]
- Working mods are developed under `mods/unpacked/<your_mod>/`; the protocol and skin tutorials both start there. [S4][S5]

## Automation (Camshaft) exports

- Upload the BeamNG export of the car, not the Automation `.car` save file. The repository does not accept raw `.car` files. [S3][S2]
- By default, Automation's export button writes an already correctly packed zip into your BeamNG mods folder, ready to upload. [S3]
- If you exported as an unpacked mod or edited the files by hand, re-pack: select the `vehicles` and `art` folders and zip them together. [S3]
- To combine several Automation cars, extract each one and merge their `vehicles` and `art` contents. Duplicate-file prompts during that merge can be ignored, because the shared Automation files are identical. [S3]

## Shipping outside the repository

- Users install a manual download by dropping the zip, unextracted, into `<user folder>/mods/`, creating the `mods` folder if it does not exist. [S6]
- An installer you write should find the user folder and copy the zip as-is into `USER_FOLDER/mods/` without extracting it. For manual installs, BeamNG suggests linking users to `https://go.beamng.com/installing-mods-manually`. [S4]
- The docs warn players to be careful with mods shipped as EXE or other non-zip formats, as these can hide malware. [S6]

## Common mistakes

- Zipping the mod folder that contains `vehicles`/`levels` instead of the top-level folders themselves. [S1]
- Shipping lone changed files (for example a single `.pc`) without their folder structure. [S1]
- Putting unrelated files or folders outside the valid top-level directories. [S1]
- Uploading an Automation `.car` file instead of the exported zip. [S3]
- Nesting separate zips inside one zip instead of merging folders. [S3]
- A badly packed mod does not show up in game; in rare cases it can also leave the in-game repository stuck on "Loading..". [S6][S7]

## For AI agents

- After building a zip, list its entries (`unzip -l` / `zipfile.namelist()`): every entry must start with one of `vehicles/ levels/ art/ assets/ lua/ scripts/ ui/ gameplay/ settings/ trackEditor/ vehicleGroups/`. Fail if any entry starts with a mod-name folder or sits loose at the root. A readme at the root breaks the repository guidelines: warn and suggest moving the text to the listing overview. Treat a LICENSE file as a warning, since its status is not documented. Ignore a root `mod_info/` folder: zips downloaded from the repository are reported to carry it (not confirmed by an official source). BeamGraph's `scripts/lint_content.py` follows these rules.
- Pack from `<user folder>/mods/unpacked/<mod>/`. The output goes to `<user folder>/mods/<mod>.zip`.
- For Automation exports expect exactly `vehicles/` and `art/` at the root.
- To merge packs, merge the folder trees. Do not put a zip inside a zip.
- Never extract the zip into `mods/` when installing; copy the file.
- Check the user's install: open the user folder (see **User Folder, Mods Manager & Troubleshooting**) and confirm the zip sits directly in `mods/`, not in a subfolder.

## Sources
- [S1] Correctly packing mods: https://documentation.beamng.com/modding/mod-support/mod_packing/ (official)
- [S2] Mod Support (FAQ): https://documentation.beamng.com/modding/mod-support/ (official)
- [S3] Common Automation export issues: https://documentation.beamng.com/modding/mod-support/automation/ (official)
- [S4] Protocols (programming / distributing your protocol): https://documentation.beamng.com/modding/protocols/ (official)
- [S5] Skin tutorial: https://documentation.beamng.com/modding/materials/vehicle/skinsystem/skintutorial/ (official)
- [S6] How to install mods: https://documentation.beamng.com/tutorials/mods/installing-mods/ (official)
- [S7] Repository Troubleshooting: https://documentation.beamng.com/support/troubleshooting/repository_troubleshooting/ (official)

<!-- beamgraph:sources:start -->

---

## Sources & verification status

Checked claim by claim on 2026-12-14: 17 confirmed. Anything not listed here has not been checked yet. Full table: **Verification Ledger**.

**Confirmed**

- The first entries inside a mod zip must be top-level game folders (vehicles, levels, lua, ui, art...), not a folder named after the mod. ([official docs](https://documentation.beamng.com/modding/mod-support/mod_packing/))
- You compress the top-level folder(s) inside the mod folder, not the mod folder itself; the zip name itself is free. ([official docs](https://documentation.beamng.com/modding/mod-support/mod_packing/))
- Valid top-level mod folders are vehicles, levels, art, assets, lua, scripts, ui, gameplay, settings, trackEditor, vehicleGroups. ([official docs](https://documentation.beamng.com/modding/mod-support/mod_packing/))
- Mods with several top-level folders (e.g. Automation vehicles + art) must have all of them selected and zipped together. ([official docs](https://documentation.beamng.com/modding/mod-support/mod_packing/))
- Several vehicles in one file are packed by merging their folders under a single vehicles folder, not by zipping zips. ([official docs](https://documentation.beamng.com/modding/mod-support/automation/))
- The mod-support FAQ says to use /vehicles/yourmod/ structure without loose root files or extra folder layers. ([official docs](https://documentation.beamng.com/modding/mod-support/))
- The in-game Mods Manager can Pack mods/unpacked/<name>/ into mods/<name>.zip and Unpack it back. ([official docs](https://documentation.beamng.com/modding/protocols/))
- Close editors and explorer windows before packing to avoid locked files. ([official docs](https://documentation.beamng.com/modding/protocols/))
- The skin tutorial reaches Pack via Repository > Mod Manager and starts work in the unpacked folder. ([official docs](https://documentation.beamng.com/modding/materials/vehicle/skinsystem/skintutorial/))
- Repository needs the BeamNG export of an Automation car, not the .car file. ([official docs](https://documentation.beamng.com/modding/mod-support/automation/))
- Automation's default export writes a correctly packed zip into the BeamNG mods folder. ([official docs](https://documentation.beamng.com/modding/mod-support/automation/))
- Unpacked/hand-edited Automation exports must be re-zipped from vehicles and art folders. ([official docs](https://documentation.beamng.com/modding/mod-support/automation/))
- Duplicate-file warnings when merging Automation vehicle folders can be ignored. ([official docs](https://documentation.beamng.com/modding/mod-support/automation/))
- Manual install means placing the unextracted zip in <userfolder>/mods (create the folder if missing). ([official docs](https://documentation.beamng.com/tutorials/mods/installing-mods/))
- Third-party installers should copy the zip as-is into USER_FOLDER/mods and may link go.beamng.com/installing-mods-manually. ([official docs](https://documentation.beamng.com/modding/protocols/))
- Mods in EXE or other non-zip formats should be treated with suspicion. ([official docs](https://documentation.beamng.com/tutorials/mods/installing-mods/))
- Incorrectly packed mods do not appear in game and rarely can stall the in-game repository loading. ([official docs](https://documentation.beamng.com/support/troubleshooting/repository_troubleshooting/))

<!-- beamgraph:sources:end -->

---

## User Folder, Mods Manager & Troubleshooting

<!-- beamgraph:status:start -->
> [!success] Checked: 26 statements, last on 2026-12-14
> 24 confirmed, 2 corrected after the check. 1 of them measured in a game install. Details in **the list at the end**.
<!-- beamgraph:status:end -->

> Researched 2026-12-14 · Game version in sources: user-folder layout from 0.37 (Sept 2025); docs updated through July–Oct 2026; known issues for 0.40. Inline markers like [S1] point to the Sources list at the end of this note.

Every mod you test or support ends up in the player's user folder. Most "my mod is broken" reports are solved with BeamNG's own launcher tools: Safe Mode, Clear Cache and Clean Install. This note covers where the user folder lives since 0.37, how repository mods and manual mods are installed and managed, which support steps BeamNG documents, and where the logs are. Use it to debug your own mod or to answer bug reports from players. For background, see **Mod Folder Anatomy & VFS** and **New to BeamNG Modding**. To look up an error, see **Console Error & Symptom Index**. For version changes, see **Mod Migration Guide (v0.37 to v0.40)**.

## Where the user folder is (0.37 and later)

- From 0.37 the user folder no longer changes with each version. The old location was `AppData/Local/BeamNG.drive/0.36/`; the new one is `AppData/Local/BeamNG/BeamNG.drive/current/`. Note the extra `BeamNG/` level. [S1]
- Windows default: `%LOCALAPPDATA%\BeamNG\BeamNG.drive\current`. Linux default: `~/.local/share/BeamNG/BeamNG.drive/current`. [S2]
- The reliable way to open it is the launcher: Manage User Folder > Open in Explorer / Open user folder. [S1][S3]
- A tool should read `BeamNG.drive.ini` (Windows `%LOCALAPPDATA%\BeamNG\BeamNG.drive.ini`, Linux `~/.local/share/BeamNG/BeamNG.drive.ini`). The `userFolder` key, if present, gives the location: an absolute path is used as is, a relative path is relative to the ini's folder, and an empty value means the default. The `version` key holds the installed game version. [S2]
- On Windows, the game stopped storing this information in the registry in 0.37 and now uses plain text files. [S1]
- Do not put the user folder inside the install folder. Steam may delete unknown files there when it updates, verifies or reinstalls the game. [S3]

The user folder holds [S3] `mods/` (all mods, including repository downloads), `temp/` (cache), `settings/`, `replays/`, `screenshots/`, `vehicles/…` (user configs), `levels/…` and `flowEditor/` (editor saves).

The user folder mirrors the game folder's layout. A file at the same relative path in the user folder is loaded instead of the game's file. [S3]

## Major updates and mods

- A major update changes the second number (0.39 to 0.40); a minor update changes the third (0.38.4 to 0.38.5). [S3]
- After a major update the user folder is cleaned up automatically. Unknown files are backed up to a folder next to `current/`, named by date and version. [S3] The 0.37 announcement says this cleanup also deactivates mods on purpose. [S1]
- A known issue in 0.39 and 0.40: the automatic mod-disable after an update may not work in every case. [S4]
- To bring files back by hand, go to Launcher > Manage User Folder > Manage backups, pick a version and click Open backup folder. Move files a few at a time, not all at once. [S5]

## Repository mods vs manual mods

- Repository mods install automatically. Open the in-game Repository from the main menu or sidebar, or use the website's buttons. Subscribe downloads the mod, turns it on, and gives you automatic updates. On the website, View ingame opens the mod in the game, and Download Now saves the zip, which you then install by hand. [S6]
- For a manual install, do not extract the zip. Put it in `<user folder>/mods/`, creating the folder if needed. If the mod has no errors it then shows up in the Mods Manager. [S6]
- Community reports (2018) say repository downloads are stored in a `mods/repo/` subfolder. Official docs only say that `mods/` holds repository downloads too. [S19]
- Copy mods while the game is closed. On 0.40.6.0 the mod manager notices a zip added to `mods/` while the game runs and activates it at once, running its `modScript.lua`. In a test on 2026-12-14 it read a zip that was still being copied and logged a Lua error, although the finished file was fine [I1].
- From the in-game Mods Manager you can update, enable and disable mods, and manage each one. [S6] It also has Pack/Unpack for mods in `mods/unpacked/` (see **Packing & Shipping a Mod**). [S7]
- Where installed mods show up in game: levels in the level selector, scenarios in the scenario menu, vehicles and configs in the vehicle selector, parts in the vehicle configuration menu, liveries under vehicle configuration > Paint Design. [S6]
- A 2018 staff reply mentions an options setting that turns off automatic mod updates, and an X button in the Mods Manager that removes and unsubscribes a mod. [S8] (Old; the current UI was not checked.)

## Documented troubleshooting steps

Safe Mode is in Launcher > Support Tools. It starts the game with a temporary, empty user folder, so no mods, settings or saved configs are used, and nothing is saved when you quit. If a problem goes away in Safe Mode, something in the user folder is the cause. [S9] The `-safemode` launch argument starts the game with all mods disabled and the file system in safe mode; the docs do not say it uses a temporary user folder like the launcher option, so settings and saving may behave differently. [S10]

If the problem is gone in Safe Mode, the documented bisection is [S9]:
1. Open the user folder, go up one level, and rename the folder for the latest game version as a backup (for example add `_backup`). Since 0.37 that folder is `current/` [S1]; the Safe Mode page still describes it as the latest version's folder. The game creates a fresh one.
2. Move your files back a few at a time, testing after each move.
3. When the problem comes back, split the last batch of mods into groups and repeat until you find the broken mod.

Clear Cache is also in Launcher > Support Tools. It moves cache and other selected files into a backup folder inside the user folder, where you can delete them or keep them. It helps with broken textures or materials, levels that won't load, and mod problems. The next start may be slower. [S11] The mod-support FAQ says to try this first when a mod is broken in several ways, since old cached data causes many material and model problems. [S12]

If a mod shows "No texture / No material", disable all mods, Clear Cache, and check with mods still off. If the problem is gone, turn mods back on. If one mod brings it back, delete that mod and Clear Cache again. [S13]

For a Clean Install, back up anything you want to keep, uninstall, delete the user folder, delete the leftover BeamNG.drive folder from Steam's `common` games folder, then reinstall. [S14]

Launch arguments skip the launcher, so Safe Mode, Clear Cache and Clean Install are not available while they are set. [S10]

## Logs and debugging

- The current session's log is `beamng.log` in the user folder. [S15] On native Linux, files such as `beamng.1.log` are logs from earlier sessions. [S16]
- Press `~` to open the console and see errors. Most spawn failures come from JBeam errors. [S12]
- Useful launch arguments [S10]:
  - `-console`: separate log and Lua console window (Windows only)
  - `-userpath <path>`: use a separate, clean test user folder
  - `-flushLogErrors`: keep the end of the log when the game crashes
  - `-debugVehicleLoading`: log details of JBeam loading
  - `-profileVehicleLoading`: log vehicle loading times
  - `-luadebug`: start the Lua debugger on port 21110

## Reporting bugs

- Before reporting, test in Safe Mode and check the Known Issues page. If the problem still happens in Safe Mode, Clear Cache, verify game files, and check for third-party software that blocks the game. [S17]
- Forum bug reports should give exact steps to reproduce, the vehicle, map and settings, hardware specs where relevant, and for map problems a location link copied with Alt+O. [S17]
- For support tickets, use the launcher's Support button (it packs only the game logs into a ZIP) or support.beamng.com, and include a Support ID from supportid.beamng.com. A Support ID bundles launcher logs, DxDiag, game logs, the mod list, settings and the temp folder, and only developers can open it. [S17][S18]
- BeamNG does not help with problems caused by mods. Disable all mods before contacting support. [S18]
- For help with your own mod, post in the Mod Support forum (the preferred route) or ask on Discord. [S12]

## Common mistakes

- Installing mods into the install folder, which can corrupt the game. [S13]
- Moving all backed-up files back at once, so you cannot tell which one breaks things. [S9][S5]
- Keeping the user folder inside the Steam install folder. [S3]

## For AI agents

- Find the user folder by reading `BeamNG.drive.ini` (`userFolder=`), then fall back to `%LOCALAPPDATA%\BeamNG\BeamNG.drive\current` or `~/.local/share/BeamNG/BeamNG.drive/current`. Do not assume the old `BeamNG.drive\0.xx` path.
- Read `version=` from the same ini before giving version-specific advice.
- Install mods by copying the zip into `<userfolder>/mods/`. Develop in `<userfolder>/mods/unpacked/<mod>/`.
- To reproduce a bug, ask for Safe Mode first. To test one mod alone, use `-userpath` with a fresh folder holding only that mod.
- Read `beamng.log` from the user folder and search it for errors and "duplicate files found".
- Do not suggest deleting the user folder without a backup. Point users to the launcher's Clear Cache instead of deleting `temp/` by hand.

## Sources

- [I1] `beamng.log` from a BeamGraph test mod copied into `mods/` while BeamNG.drive 0.40.6.0 was running, 2026-12-14 (install)
- [S1] User Folder and Migration Changes (Sept 16, 2025): https://beamng.com/game/news/announce/user-folder-migration-changes (patch-notes)
- [S2] Version Information: https://documentation.beamng.com/support/version/ (official)
- [S3] Userfolder: https://documentation.beamng.com/support/userfolder/ (official)
- [S4] Known Issues: https://documentation.beamng.com/known-issues/ (official)
- [S5] Data Migration: https://beamng.com/game/support/portal/user-files/data-migration/ (official)
- [S6] How to install mods: https://documentation.beamng.com/tutorials/mods/installing-mods/ (official)
- [S7] Protocols: https://documentation.beamng.com/modding/protocols/ (official)
- [S8] Conflicting mods from repo cannot be unsubscribed from (Nadeox1, BeamNG Team, 2018): https://www.beamng.com/threads/conflicting-mods-from-repo-cannot-be-unsubscribed-from.58987 (staff-post)
- [S9] Safe Mode: https://documentation.beamng.com/support/launcher_support_tools/safe_mode/ (official)
- [S10] Launch Arguments: https://documentation.beamng.com/modding/programming/launch_arguments/ (official)
- [S11] Clear Cache: https://documentation.beamng.com/support/launcher_support_tools/clear_cache/ (official)
- [S12] Mod Support: https://documentation.beamng.com/modding/mod-support/ (official)
- [S13] Common issues with mods: https://documentation.beamng.com/tutorials/mods/troubleshooting-mods/ (official)
- [S14] Clean Install: https://documentation.beamng.com/support/launcher_support_tools/clean_install/ (official)
- [S15] Direct3D 12 troubleshooting: https://documentation.beamng.com/support/troubleshooting/direct3d12/ (official)
- [S16] Steam Deck / Linux: https://documentation.beamng.com/support/troubleshooting/steamdeck_linux/ (official)
- [S17] How to report issues: https://documentation.beamng.com/support/reporting_issues/ (official)
- [S18] Support: https://documentation.beamng.com/support/ (official)
- [S19] Why is there a "repo" folder in my main mods folder? (2018): https://beamng.com/threads/why-is-there-a-repo-folder-in-my-main-mods-folder.54520 (community)

<!-- beamgraph:sources:start -->

---

## Sources & verification status

Checked claim by claim on 2026-12-14: 2 partly right, 24 confirmed. Anything not listed here has not been checked yet. Full table: **Verification Ledger**.

**Partly right**

- Repository downloads are stored in a mods/repo subfolder. ([community](https://beamng.com/threads/why-is-there-a-repo-folder-in-my-main-mods-folder.54520))
- -safemode launch argument equals launcher Safe Mode; launch arguments make launcher tools unavailable. ([official docs](https://documentation.beamng.com/modding/programming/launch_arguments/)). **Correction:** The docs describe -safemode as 'start with all mods disabled and the file system in safe mode'. They do not say it uses a temporary user folder like the launcher option, so settings and saving may differ. Launch arguments do make the launcher tools unavailable.

**Confirmed**

- 0.37 moved the default user folder from AppData/Local/BeamNG.drive/0.36/ to AppData/Local/BeamNG/BeamNG.drive/current/. ([patch notes](https://beamng.com/game/news/announce/user-folder-migration-changes))
- Default user folder: Windows %LOCALAPPDATA%\BeamNG\BeamNG.drive\current, Linux ~/.local/share/BeamNG/BeamNG.drive/current. ([official docs](https://documentation.beamng.com/support/version/))
- BeamNG.drive.ini userFolder key determines the user folder (absolute, relative to ini, or empty = default); version key gives game version. ([official docs](https://documentation.beamng.com/support/version/))
- Since 0.37 the Windows build no longer stores info in the registry. ([patch notes](https://beamng.com/game/news/announce/user-folder-migration-changes))
- Do not store the user folder in the install folder; Steam may delete unknown files. ([official docs](https://documentation.beamng.com/support/userfolder/))
- User folder contains mods (incl. repository downloads), temp (cache), settings, replays, screenshots, vehicles, levels, flowEditor. ([official docs](https://documentation.beamng.com/support/userfolder/))
- Major updates (second digit) trigger an automatic user folder cleanup backing up unknown files next to current/. ([official docs](https://documentation.beamng.com/support/userfolder/))
- Post-update cleanup intentionally deactivates mods. ([patch notes](https://beamng.com/game/news/announce/user-folder-migration-changes))
- Known issue: the post-update mod-disable system may not work in all cases. ([official docs](https://documentation.beamng.com/known-issues/))
- Manual migration: Launcher > Manage User Folder > Manage backups > Open backup folder, move files gradually. ([official docs](https://beamng.com/game/support/portal/user-files/data-migration/))
- In-game repository Subscribe downloads, activates and auto-updates a mod; web buttons are Subscribe, View ingame, Download Now. ([official docs](https://documentation.beamng.com/tutorials/mods/installing-mods/))
- The Mods Manager lets users update, enable/disable and manage installed mods. ([official docs](https://documentation.beamng.com/tutorials/mods/installing-mods/))
- Safe Mode launches with a temporary empty user folder; nothing is saved. ([official docs](https://documentation.beamng.com/support/launcher_support_tools/safe_mode/))
- Documented bisection: rename version folder to backup, let game recreate, move files back in groups. ([official docs](https://documentation.beamng.com/support/launcher_support_tools/safe_mode/))
- Clear Cache moves files to a backup folder inside the user folder and is in the launcher Support Tools. ([official docs](https://documentation.beamng.com/support/launcher_support_tools/clear_cache/))
- For No texture/No material: disable mods, Clear Cache, test; if a mod reintroduces it, delete it and clear cache again. ([official docs](https://documentation.beamng.com/tutorials/mods/troubleshooting-mods/))
- Clean install on Steam: uninstall, delete user folder, delete game folder, reinstall. ([official docs](https://documentation.beamng.com/support/launcher_support_tools/clean_install/))
- The current session log is beamng.log in the user folder. ([official docs](https://documentation.beamng.com/support/troubleshooting/direct3d12/))
- On native Linux, numbered logs like beamng.1.log are earlier sessions. ([official docs](https://documentation.beamng.com/support/troubleshooting/steamdeck_linux/))
- Launch args -console, -userpath, -flushLogErrors, -debugVehicleLoading, -profileVehicleLoading, -luadebug exist for debugging. ([official docs](https://documentation.beamng.com/modding/programming/launch_arguments/))
- Before reporting bugs use Safe Mode and Known Issues; include repro steps, vehicle/map/settings, Alt+O location link. ([official docs](https://documentation.beamng.com/support/reporting_issues/))
- Support ID bundles launcher logs, DxDiag, game logs, mod list, settings and temp folder; only developers can access it. ([official docs](https://documentation.beamng.com/support/reporting_issues/))
- Support does not help with mod-caused problems; disable mods before contacting support. ([official docs](https://documentation.beamng.com/support/))
- The mod manager activates a zip added to mods/ while the game runs and runs its modScript immediately (game install: beamng.log 2026-12-14). Measured: 'added > zip', 'activateMod', modScripts{...} logged about 300 s into the session; a partly written zip gave a Lua parse error.

<!-- beamgraph:sources:end -->

---
