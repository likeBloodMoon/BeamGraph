---
title: BeamGraph Home
type: moc
system: core
version: 1.5.0-beta
sources_checked: "2026-12-12"
beamng_latest_at_check: "0.41.0"
---

# BeamGraph: BeamNG.drive modding knowledge graph

BeamGraph (`v1.7.0-beta`) is a set of notes on BeamNG.drive modding. Its claims were checked against sources on 2026-12-12 and against a game 0.40.6.0 install; see [[Verification Ledger]]. BeamNG.drive 0.41 came out on 2026-12-15: its release notes list no JBeam, Lua, material, UI-app, level or World Editor changes, and a re-run of the install checks on 0.41.0.0 found one change that matters to modders (official vehicles dropped most dummy glowMap-key materials; see [[Linter Findings on Official Content (game 0.40.6.0)]]). Counts in the notes are from 0.40.6.0 unless they say otherwise. The notes describe how the files connect across Blender, JBeam, PBR 1.5 materials, the Lua VMs and World Editor levels.

Diagrams of how the files connect: [[Pipeline Diagrams]] shows all five as pictures (also on the website). In Obsidian you can open them as canvases:

- [[Vehicle Pipeline.canvas]]: the whole vehicle chain, from the 3D model through JBeam and the powertrain to materials and Lua.
- [[Level Pipeline.canvas]]: terrain, roads, `TSStatic`, `Forest` and tire groundmodels.
- [[Lighting & Electrics Flow.canvas]]: how a `vlua` value in `electrics.values` drives `glowMap` and `slots2` bulbs, up to the PBR 1.5 brightness in nits.
- [[Occupants, Triggers & Cargo Flow.canvas]]: seats in `slots2` on the body or frame, `occupantSystem`, `triggers2` and `cargoStorage`.
- [[Powertrain, Audio & DSE Flow.canvas]]: `energyStorage` feeding the `powertrain`, `turbocharger` and `DSE`, plus `soundConfig` and `pressureWheels`.

## Two ways in

- If you want to learn modding yourself, start with [[New to BeamNG Modding]] and keep the [[Glossary]] open.
- If you work with an AI coding agent, follow [[Using BeamGraph with AI Agents]].

## 00 - Start here

- [[New to BeamNG Modding]]: a reading path for people. What a mod is made of and what to learn first.
- [[Glossary]]: short definitions of the terms used across the notes.
- [[Walkthrough 1 - First Config]], [[Walkthrough 2 - First Bolt-On Part]] and [[Walkthrough 3 - First Skin]]: three small mods for the Covet, each tested in game 0.41.0.0.
- [[BeamNG's Own Rules for Modders]]: a summary of the `NOTE_FOR_MODDERS.md` file that ships in the game folder.
- [[Using BeamGraph with AI Agents]]: setup for Claude Code, Cursor and others (rulebook, local index, MCP server).
- [[Mod Folder Anatomy & VFS]]: the Virtual File System (VFS) layout, the v0.37+ user folder (`current`) and ZIP packaging rules.
- [[Hotkeys & Debug Overlays]]: reload keys (`Ctrl+R`, `Ctrl+L`, `F5`), cameras (`C` next camera, `Shift+C` free camera; `Ctrl+C` has no in-game camera function) and the JBeam and editor debug views.

## 01 - 3D and Collada pipeline

- [[Blender Tooling Matrix]]: how `blender5-collada`, `Blender_BeamNG_CDAE` and the official `Blender-JBeam-Editor` compare.
- [[Blender Setup & Export Rules]]: scale (`1m`), BeamNG axes (`-Y` forward, `+X` left, `+Z` up), `ZXY Euler`, `UV0`/`UV1` and splitting light faces.
- [[blender5-collada Workflow]]: the Collada (`.dae`) pipeline for Blender 5.0+, split normals, LODs (`_a400`/`_a200`), `Colmesh-1` and `ambient` animations.

## 02 - JBeam and physics

- [[Aerodynamics, Buoyancy & Thrusters]]: special beam types (`SUPPORT`, `BOUNDED`, `LBEAM`), aero and flotation triangles, `spike_strip` and `thrusters`.
- [[JBeam Anatomy & Slots]]: scope modifiers, `$=` expressions, `slots` vs. `slots2`, numbered `nodeRotate1..9` transforms, and nodes, beams and triangles.
- [[Flexbodies & Props Binding]]: binding meshes to node groups, `baseTranslationGlobal`, and the visibility rules for `props` vs. `flexbodies`.
- [[RefNodes & Cameras]]: the `refNodes` coordinate frame, `cameraExternal`, `camerasInternal` and the door flags for RHD walking mode.
- [[Powertrain Architecture]]: the torque tree (`combustionEngine` / `electricMotor`, then clutch, gearbox, diff, shafts and wheels).
- [[Forced Induction, Rotators & DSE]]: `turbocharger`/`supercharger`, automatic shift logic, `driveModes`, DSE and `rotators`.
- [[Pressure Wheels & Hubs]]: the physical tire model, even `numRays`, PSI ranges, Stribeck friction curves and rim deflation.
- [[Hydros, Torsionbars & Deformation]]: `hydros`, `torsionHydros`, anisotropic `torsionbars`, which sections support `breakGroup`, and the CPU cost of `deformGroup`.
- [[Energy Storage & Fire Simulation]]: `fuelTank`, `n2oTank`, `electricBattery`, `pressureTank`, `flashPoint` and `containerBeam` ruptures.
- [[Engine & Exhaust Audio (soundConfig)]]: the two layers `soundConfig` and `soundConfigExhaust`, exhaust node muffling and afterfire, and Engine Audio Debug.
- [[Tuning Variables & Part Information]]: the `variables` section behind the tuning sliders, and the `information` block of a part.
- [[JBeam Components (Cross-Part Data)]]: the `components` key-value store that keeps parts the player picks separately compatible with each other.
- [[Vehicle Mirrors (mirrors section)]]: extra cameras drawn onto mirror faces, the required columns and the Detailed Mirrors option.
- [[Soundscape & Audiovisual Controllers]]: event sounds from the `soundscape` section and the small controllers for lightbars, beacons, beeps and shift lights.

## 03 - Materials and textures

- [[main.materials.json (PBR 1.5)]]: the 2-layer paint setup with an unmasked base, the `metallicFactor`/`clearCoatFactor` rules, `emissiveIntensityNits` and `@DynamicTexture`.
- [[Texture Suffixes & DDS Cooking]]: what the Texture Cooker does with each suffix (`*.color.png`, OpenGL `Y+` `*.normal.png`, grayscale `*.data.png` to BC4, and `*.dataR.png`).
- [[GlowMaps & Vehicle Lighting]]: `glowMap` thresholds (`0.0001` / `0.5`), `materialEmissiveScaling` and `slots2` bulbs.
- [[Skins, Dynamic Decals & License Plates]]: liveries on `UV1`, `@DynamicTexture*` tokens, and Skia plates in `version: 3` `*.sktemplate.json` files.
- [[Skins & License Plates in JBeam (globalSkin, skinType, licenseplateFormat)]]: the JBeam keys that make a skin selectable and choose the plate format.

## 04 - Configs, Lua and gameplay

- [[Vehicle Configs (.pc & info.json)]]: Format 2 `.pc` files, tuning `$vars`, the 3-slot `paints` and Vehicle Selector thumbnails.
- [[Virtual Machines (VLUA, GELUA & UI)]]: update rates (`2000 Hz` vs. GFX vs. UI), hot reloading, queues between VMs and mailboxes.
- [[UI Stack & CEF Architecture]]: Vue SFCs vs. AngularJS, `guihooks`/`bngApi`, CEF sandbox limits and Dear ImGui.
- [[Vehicle Lua (vlua) & Electrics]]: `onInit`/`onReset`/`updateGFX` for vehicle-folder Lua, controller hooks (`init`/`reset`/`update`/`updateFixedStep`), the `electrics.values` bus and custom controllers.
- [[Flowgraph & Missions]]: node-based mission templates and reset loops.
- [[Triggers2 & Interaction Maps]]: clickable `triggers2`, v0.40 mesh triggers, `baseTranslationGlobal` and `*.interaction.json`.
- [[Missions & Legacy Scenarios]]: where missions live (`gameplay/missions/<level>/<type>/<id>/`), the keys official `info.json` files use, and legacy scenarios.
- [[Flowgraph Files & Editor (.flow.json)]]: the Flowgraph editor and how projects are saved and shipped.
- [[Bus Routes (buslines.json)]]: bus line files and bus stop triggers.

## 05 - Levels and World Editor

- [[Level Structure & items.level.json]]: line-delimited JSON, nested `SimGroup` subfolders and `SpawnSphere` binding.
- [[Terrain Materials & Groundmodels]]: `.ter` / `.terrain.json`, the PBR `TerrainMaterial` with 5 groups at 3 scales, and `groundmodelName` physics.
- [[DecalRoad vs MeshRoad]]: 2D roads projected for AI vs. `MeshRoad` 3D geometry with 8 values per Catmull-Rom node.
- [[Navigation Map (map.json)]]: manual AI path `segments`, `BeamNGWaypoint`, `oneWay`/`flipDirection` and `autoJunction: false`.
- [[TSStatic & Forest System]]: batching with `TSStatic` + `Colmesh-1` vs. `Forest` (`managedItemData.json` + line-delimited `*.forest4.json`).
- [[GroundCover & Foliage Scatter]]: procedural grass and clutter grids around the camera, `billboardUVs` and GPU performance flags.
- [[Sites, Signals & Level Decals]]: `*.sites.json`, `signals.json`, and `managedDecalData.json` + `*.decals.json`.
- [[Sky, Atmosphere & Lighting (v0.39+)]]: the current `TimeOfDay`, `ScatterSky`, and calibrating `celestialProfile` / `celestial.json`.
- [[Level Audio (SFX & Audio Ribbons)]]: `SFXSpace`/`SFXEmitter` and the Audio Ribbon Editor (FMOD splines, single ambient and 4-channel quad).
- [[Level Folder Anatomy & info.json]]: what goes where in `levels/<name>/`, every `info.json` key, assets and link files.
- [[Terrain & Heightmap Import]]: heightmap rules, the `.ter` format, square size and height, and real-world elevation data.
- [[Roads, AI Navgraph & Traffic Data]]: road tools, how AI traffic finds roads, vehicle groups and the Traffic Manager.
- [[World Editor Basics, Scene Objects & Lighting]]: opening and saving in the World Editor, TSStatic, prefabs, forest, sky and lights.
- [[Datablocks, Particles & Precipitation]]: datablock files, particle emitters and rain or snow objects.
- [[Sound Datablocks (SFXTrack, SFXDescription, SFXAmbience)]]: the sound datablock classes official levels and vehicles use.
- [[Water Objects (WaterPlane, WaterBlock & River)]]: the three water classes in `items.level.json` and the fields they share from `WaterObject`.
- [[Level Lights, Flares & Night Lighting]]: point and spot lights, light flares and what makes a level work at night.

## 06 - Repair, migration and troubleshooting

- [[Console Error & Symptom Index]]: a lookup table from symptom to cause to fix.
- [[Why Is It Broken (Log Messages)]]: the real log lines game 0.41.0.0 writes for 22 common mistakes, each with its fix.
- [[Mod Migration Guide (v0.37 to v0.40)]]: breaking changes to the user folder, DAE paths, PBR lighting in nits, CEF screens and occupants.
- [[What Changed for Modders (0.41.0.0)]]: what 0.41 changed for mods (almost nothing), what was checked, and how to check the next version.
- [[Performance & Optimization Checklist]]: texture VRAM (BC4), `pressureWheels` flags, `Colmesh-1` and `deformGroup` budgets.

## 07 - Golden starters and templates

- [[Golden Starters Index]]: JBeam, PBR 1.5 material, `vlua`, `.pc` and level snippets to copy.
- [[Note Template]]: the template for new BeamGraph notes.

## 08 - QA and dogfood test report

- [[Dogfood Mod Audit & Rating]]: an automated audit and a frank rating of `examples/beamgraph_kart.zip`.
- [[Case Study - Pillar Pod Digital Gauges]]: the first linter run on a published add-on mod, with a fault-injection test.
- [[Agent Evaluation (2026-12-14)]]: ten tasks done by agents with and without BeamGraph, and what the result showed.
- [[Agent Evaluation (2026-12-19)]]: five tasks that need the installed game, each result loaded and checked in game.

## 09 - Sources and verification

- [[Verification Ledger]]: every checked claim with its status (confirmed, partly right, contradicted, no source) and a link to the source.
- [[Rule Index]]: every rule of the agent pack with its ID, its evidence and the claims behind it.
- [[Linter Findings on Official Content (game 0.40.6.0)]]: what the linter reports on the official vehicles, kind by kind, and what was decided for each.
- [[Install Cross-Check List]]: claims to settle by reading a real BeamNG.drive install.
- [[Local Vehicle Data (beamgraph CLI)]]: a read-only extractor and query tool for your own install. It lists parts, slots, node and beam counts and powertrain values, with the file each came from.
- [[In-Game Test Harness (ingame_test.py)]]: starts the game with a mod, spawns a config and reports the parts, mass and log lines it got.
- [[What Official Content Uses (game 0.40.6.0)]]: section, key, class and file names with counts, measured from the official vehicles and levels.
- [[How the Game Loads JBeam]]: what the game's own Lua does with JBeam: load order, slots, `$.` names, `optional`, wheel defaults and the controller fallback.

## 10 - Script mods and protocols

- [[Lua Extensions & Script Mods]]: GE and vehicle extensions, the module pattern, loading and hooks.
- [[Cross-VM Messaging (GELUA, VLUA & UI)]]: how game, vehicle and UI code call each other.
- [[Custom Input Actions & Key Bindings]]: new actions, action maps and default bindings in a mod.
- [[UDP Protocols (OutGauge, MotionSim & Custom)]]: telemetry output for dashboards and motion rigs.
- [[Lua Debugging, Logs & Reloading]]: logging, the console, the Lua debugger and reload keys.
- [[World Editor Tool Extensions (editor API)]]: adding your own tool window to the World Editor from Lua.

## 11 - UI and HUD apps

- [[HUD Apps (UI Apps) - Structure & app.json]]: HUD app folders and `app.json` (Vue and legacy AngularJS).
- [[HUD App Data Flow (Streams, bngApi & guihooks)]]: how apps get live data and talk to Lua.
- [[Worked Example - Digital Gauge HUD App]]: a complete small gauge app, explained.
- [[Vue UI Mods (game README, 0.40.6)]]: menu mods with Vue: slots, pause menu buttons and new screens.
- [[Vehicle Dashboard Screens (HTML Textures)]]: in-car screens driven by vehicle controllers.
- [[Translations & Locales for Mods]]: shipping translations since 0.39 (`*.translation.json`).

## 12 - Publishing and support

- [[Packing & Shipping a Mod]]: zip layout, the 11 allowed top folders and Automation exports.
- [[Avoiding Overwrites & Mod Conflicts]]: unique names, and why replacing game files breaks other mods.
- [[Mod Repository Submission & Rules]]: uploading to the official repository, naming, updates and review.
- [[User Folder, Mods Manager & Troubleshooting]]: the user folder, Safe Mode, cache, logs and bug reports.
- [[Mod Licensing, EULA & Asset Rights]]: what the EULA and guidelines say about mods and assets.
