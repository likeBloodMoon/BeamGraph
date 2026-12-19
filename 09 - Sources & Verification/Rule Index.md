---
type: reference
system: qa
file: "sources/rules.json"
connects_from:
  - "[[index]]"
connects_to:
  - "[[Verification Ledger]]"
---

# Rule Index

The 131 rules of `agent-pack/AGENTS.md`, each with a stable ID, its evidence and the claims behind it. The claims and their sources are in [[Verification Ledger]], under the notes named in the last column, and in `sources/claims/`. This page and `AGENTS.md` are generated from `sources/rules.json` by `scripts/build_rules.py`.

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
| BG-VFS-001 | Vehicle axes: `-Y` = forward, `+Y` = backward, `+X` = left, `-X` = right, `+Z` = up. Forward is **NOT** `+X`. | must | docs | 2 | 2 confirmed | A-jbeam-structure-024, C-materials-pipeline-059 | [[RefNodes & Cameras]], [[Blender Setup & Export Rules]] |
| BG-VFS-002 | User folder (v0.37+): Windows `%LOCALAPPDATA%\BeamNG\BeamNG.drive\current\`, Linux `~/.local/share/BeamNG/BeamNG.drive/current/`. | must | docs | 4 | 4 confirmed | C-materials-pipeline-076, E-versions-ui-gameplay-003, E-versions-ui-gameplay-004, L-publishing-060 | [[Mod Folder Anatomy & VFS]], [[Mod Migration Guide (v0.37 to v0.40)]], [[User Folder, Mods Manager & Troubleshooting]] |
| BG-VFS-003 | Packed mods MUST place the game's root folders (`vehicles/`, `levels/`, `art/`, `ui/`, `lua/`, `scripts/`, ...) directly at ZIP root, never inside an extra wrapper folder. | must | docs | 7 | 6 confirmed, 1 partly | L-publishing-001, L-publishing-003, L-publishing-006, J-lua-mods-004, K-ui-apps-051, H-levels-019, C-materials-pipeline-079 (correction) | [[Packing & Shipping a Mod]], [[Lua Extensions & Script Mods]], [[Worked Example - Digital Gauge HUD App]], [[Level Folder Anatomy & info.json]], [[Mod Folder Anatomy & VFS]] |
| BG-VFS-004 | Best practice: write full virtual paths (`/vehicles/<name>/...` or `/levels/<name>/...`). | advice | heuristic | 2 | 1 partly, 1 advice | C-materials-pipeline-081, E-versions-ui-gameplay-007 | [[Mod Folder Anatomy & VFS]] |

## 2. JBeam (`*.jbeam`)

| ID | Rule | Strength | Evidence | Claims | Status | Claim IDs | Ledger section |
| :--- | :--- | :--- | :--- | ---: | :--- | :--- | :--- |
| BG-JBEAM-001 | A vehicle with a combustion engine or a gearbox MUST declare `["vehicleController", {}]` in `"controller"` (in any loaded part, not necessarily `main`): every such official vehicle in game 0.40.6.0 does. | must | docs+install | 5 | 2 confirmed, 3 partly | A-jbeam-structure-033, B-powertrain-lua-017, F-install-018, F-install-019 (correction), A-jbeam-structure-008 (correction) | [[Slidenodes, Rails & Controllers]], [[Forced Induction, Rotators & DSE]], [[JBeam Anatomy & Slots]] |
| BG-JBEAM-002 | Declare `vehicleController` on other drivable vehicles too; the install gives no counter-example, and the docs ask every vehicle or prop for `vehicleController` or `dummy`. | should | install | 2 | 2 partly | A-jbeam-structure-033, F-install-019 (correction) | [[Slidenodes, Rails & Controllers]] |
| BG-JBEAM-003 | When no controller is declared the game adds `dummy` by itself, which is what 81 official props and trailers rely on. | advice | install | 2 | 1 partly, 1 contradicted | G-install-015 (correction), F-install-019 (correction) | [[Slidenodes, Rails & Controllers]] |
| BG-JBEAM-004 | Only one part per vehicle may be `"slotType": "main"`. | should | docs | 1 | 1 partly | A-jbeam-structure-008 (correction) | [[JBeam Anatomy & Slots]] |
| BG-JBEAM-005 | Any `{"key": val}` scope modifier row in `nodes`/`beams`/`triangles`/`hydros` leaks to every row below it. | must | docs | 1 | 1 confirmed | A-jbeam-structure-002 | [[JBeam Anatomy & Slots]] |
| BG-JBEAM-006 | Reset `group`, `breakGroup`, `breakGroupType`, `deformGroup` and `deformationTriggerRatio` at block end. | should | docs | 1 | 1 confirmed | A-jbeam-structure-002 | [[JBeam Anatomy & Slots]] |
| BG-JBEAM-007 | Physics runs at `2000 Hz` (0.5 ms step). | must | docs | 4 | 4 confirmed | A-jbeam-structure-093, B-powertrain-lua-056, J-lua-mods-021, E-versions-ui-gameplay-072 | [[JBeam Anatomy & Slots]], [[Virtual Machines (VLUA, GELUA & UI)]], [[Lua Extensions & Script Mods]], [[Performance & Optimization Checklist]] |
| BG-JBEAM-008 | Avoid zero-length beams: the loader warns `zero size beam between nodes` when both nodes share a position, and it errors and disables a beam that has the same node at both ends. | should | install | 2 | 2 confirmed | A-jbeam-structure-095, E-versions-ui-gameplay-061 | [[JBeam Anatomy & Slots]], [[Console Error & Symptom Index]] |
| BG-JBEAM-009 | If a node jitters or explodes, raise `nodeWeight` or lower `beamSpring`/`beamDamp`. | advice | install | 1 | 1 partly | A-jbeam-structure-094 (correction) | [[JBeam Anatomy & Slots]] |
| BG-JBEAM-010 | There is no numeric stiffness limit: official content routinely exceeds `beamSpring / nodeWeight` of `1.5e6`, so any such threshold is only a heuristic, and `sqrt(sum k / m)` is in rad/s, not Hz. | advice | install | 2 | 1 partly, 1 contradicted | F-install-007 (correction), A-jbeam-structure-094 (correction) | [[JBeam Anatomy & Slots]] |
| BG-JBEAM-011 | Reset `deformationTriggerRatio` right after the target beams so it does not leak: continuous deformation checks are CPU-expensive (a performance cost, not an error). | should | docs+install | 2 | 1 confirmed, 1 partly | A-jbeam-structure-053, F-install-023 (correction) | [[Hydros, Torsionbars & Deformation]] |
| BG-JBEAM-012 | Torsionbars and rails are NOT broken directly by `breakGroup`. They break when a breakable beam between 2 consecutive nodes breaks (slidenodes cannot be broken by a group). | must | docs | 3 | 2 confirmed, 1 partly | A-jbeam-structure-040, A-jbeam-structure-050, A-jbeam-structure-048 (correction) | [[Slidenodes, Rails & Controllers]], [[Hydros, Torsionbars & Deformation]] |
| BG-JBEAM-013 | A community technique (not in the docs) for breaking torsionbars and rails is a zero-spring dummy beam (`breakGroupType: 1`, `disableMeshBreaking: true`, `disableTriangleBreaking: true`) in the `breakGroup`. | advice | heuristic | 1 | 1 partly | A-jbeam-structure-051 | [[Hydros, Torsionbars & Deformation]] |
| BG-JBEAM-014 | Keep torsionbar lever angles close to `90°`. | should | docs | 1 | 1 confirmed | A-jbeam-structure-045 | [[Hydros, Torsionbars & Deformation]] |
| BG-JBEAM-015 | Pressure wheels: `numRays` on the assembled wheel should be an **even integer** (docs; `10` to `20` recommended, `16` in most official wheel parts). | should | install | 3 | 3 partly | A-jbeam-structure-056, F-install-005 (correction), G-install-013 (correction) | [[Pressure Wheels & Hubs]] |
| BG-JBEAM-016 | Official hub and brake parts also carry odd `numRays` values (`3`, `5`) that the wheel part replaces, so do not "fix" those. | should | install | 2 | 2 partly | F-install-005 (correction), G-install-013 (correction) | [[Pressure Wheels & Hubs]] |
| BG-JBEAM-017 | Don't set `hubcapWidth` (center node rigidifier) to `0` (`0.06` is common). | should | docs+install | 2 | 1 confirmed, 1 partly | F-install-006, A-jbeam-structure-060 (correction) | [[Pressure Wheels & Hubs]] |
| BG-JBEAM-018 | Keep hub beam damping `< 10`. | should | docs | 1 | 1 confirmed | A-jbeam-structure-059 | [[Pressure Wheels & Hubs]] |
| BG-JBEAM-019 | Every `powertrain` `connectedWheel` must match a wheel `name`. | must | docs | 2 | 1 confirmed, 1 partly | B-powertrain-lua-003, A-jbeam-structure-068 (correction) | [[Powertrain Architecture]], [[Pressure Wheels & Hubs]] |
| BG-JBEAM-020 | The `slots2` header is `["name", "allowTypes", "denyTypes", "default", "description"]`. | must | docs+install | 2 | 1 confirmed, 1 partly | A-jbeam-structure-006, F-install-003 (correction) | [[JBeam Anatomy & Slots]] |
| BG-JBEAM-021 | `denyTypes` only checks parts whose `slotType` is a table. | should | docs | 1 | 1 confirmed | A-jbeam-structure-009 | [[JBeam Anatomy & Slots]] |
| BG-JBEAM-022 | `nodeOffset` requires explicit `pos` on flexbodies. | should | docs | 1 | 1 confirmed | A-jbeam-structure-010 | [[JBeam Anatomy & Slots]] |
| BG-JBEAM-023 | Avoid gimbal lock by putting only ONE axis per `nodeRotate1`/`nodeRotate2`. | should | docs | 1 | 1 confirmed | A-jbeam-structure-011 | [[JBeam Anatomy & Slots]] |
| BG-JBEAM-024 | v0.40 occupants: never write `occupantSlots` (it is internal to `occupant_generic`). | must | docs+install | 3 | 1 confirmed, 1 partly, 1 contradicted | F-install-004, A-jbeam-structure-070 (correction), E-versions-ui-gameplay-020 (correction) | [[Occupant Slots & Split-Screen]], [[Mod Migration Guide (v0.37 to v0.40)]] |
| BG-JBEAM-025 | Add a `slots2` row per seat with `allowTypes` `["seat_occupant"]` and default `"occupant_generic"`, plus `"occupantSystem": {"enabled": true, "version": 1}`. The docs put `occupantSystem` in the vehicle's main JBeam; vanilla 0.40.6.0 has it in body/frame parts. Either works as long as the part is loaded. | must | docs+install | 6 | 3 confirmed, 2 partly, 1 contradicted | F-install-004, G-install-020, E-versions-ui-gameplay-019, A-jbeam-structure-071 (correction), A-jbeam-structure-074 (correction), E-versions-ui-gameplay-020 (correction) | [[Occupant Slots & Split-Screen]], [[Mod Migration Guide (v0.37 to v0.40)]] |
| BG-JBEAM-026 | Pass the seat variables (`$seatID`, `$TriggerHighlightMesh`, 7 `$occupant_attachnode*` nodes) and set `$isDriver` (`"LHD"`/`"RHD"`) on the driver seat only. Without it the vehicle cannot be driven from that seat's camera (docs); only the driver's seat occupant controls steering and throttle (v0.40 notes). | must | docs+install | 5 | 2 confirmed, 3 partly | A-jbeam-structure-073, G-install-020, A-jbeam-structure-075 (correction), E-versions-ui-gameplay-021 (correction), E-versions-ui-gameplay-020 (correction) | [[Occupant Slots & Split-Screen]], [[Console Error & Symptom Index]], [[Mod Migration Guide (v0.37 to v0.40)]] |
| BG-JBEAM-027 | Reusing one seat part in the driver and passenger slots of a `.pc` config is normal in official configs. Give every seat its own `$seatID`: two seats with the same ID merge into one occupant slot without a log line, and in game 0.41 the merged slot took the later seat's settings (a driver slot became a passenger slot). Duplicate seats did not make the car unstable. | advice | install | 2 | 1 confirmed, 1 contradicted | N-ingame-027, A-jbeam-structure-080 (correction) | [[Occupant Slots & Split-Screen]] |
| BG-JBEAM-028 | `triggers2` supports unique `"mesh"` highlighting, `*.interaction.json` and `actionsEnabled`. | should | docs+install | 4 | 4 confirmed | E-versions-ui-gameplay-034, E-versions-ui-gameplay-038, E-versions-ui-gameplay-039, F-install-017 | [[Triggers2 & Interaction Maps]] |
| BG-JBEAM-029 | Couplers: `couplerLock: true` blocks manual detach (L key) but keeps discovery; `couplerWeld: true` blocks reattach and excludes the coupler from discovery. | should | docs+install | 3 | 3 confirmed | A-jbeam-structure-084, A-jbeam-structure-085, G-install-024 | [[Couplers & Cargo Storage]] |
| BG-JBEAM-030 | Career freight `cargoStorage` parts should include `"cargo_load_"` in their JBeam part name (this sets the shop purchase category). | should | docs+install | 2 | 1 confirmed, 1 partly | G-install-024, A-jbeam-structure-088 (correction) | [[Couplers & Cargo Storage]] |
| BG-JBEAM-031 | Never mix `"passenger"` (`[seatId]Occupant`, 89 kg default) with freight types in `cargoStorage`. | must | docs | 3 | 3 confirmed | A-jbeam-structure-089, A-jbeam-structure-078, A-jbeam-structure-091 | [[Couplers & Cargo Storage]], [[Occupant Slots & Split-Screen]] |

## 3. Materials, textures and v0.39+ lighting (`main.materials.json`)

| ID | Rule | Strength | Evidence | Claims | Status | Claim IDs | Ledger section |
| :--- | :--- | :--- | :--- | ---: | :--- | :--- | :--- |
| BG-MAT-001 | Normal maps are OpenGL (`Y+`, `R=X, G=Y`), NOT DirectX (`Y-`). | must | docs | 1 | 1 confirmed | C-materials-pipeline-023 | [[Texture Suffixes & DDS Cooking]] |
| BG-MAT-002 | Single-channel maps (roughness, metallic, AO, opacity, clearcoat, height) MUST be **8-bit grayscale `*.data.png`** or **`*.dataR.png`** (cooks to BC4). | must | docs | 3 | 3 confirmed | C-materials-pipeline-024, C-materials-pipeline-025, E-versions-ui-gameplay-065 | [[Texture Suffixes & DDS Cooking]], [[Performance & Optimization Checklist]] |
| BG-MAT-003 | An RGB `*.data.png` cooks to BC7 and uses 2 to 4× the VRAM. | should | docs | 3 | 2 confirmed, 1 partly | C-materials-pipeline-024, E-versions-ui-gameplay-065, E-versions-ui-gameplay-066 (correction) | [[Texture Suffixes & DDS Cooking]], [[Performance & Optimization Checklist]] |
| BG-MAT-004 | Texture minimum size is `16×16`, power of two only. | must | docs | 3 | 3 confirmed | C-materials-pipeline-028, C-materials-pipeline-029, E-versions-ui-gameplay-067 | [[Texture Suffixes & DDS Cooking]], [[Performance & Optimization Checklist]] |
| BG-MAT-005 | Always reference `.png` in JSON, never `.dds`. | must | docs | 1 | 1 confirmed | C-materials-pipeline-010 | [[main.materials.json (PBR 1.5)]] |
| BG-MAT-006 | `persistentId` is optional in vehicle materials (official ones almost all omit it). Do not strip it from level or terrain files, where it is a live object ID. | should | install | 1 | 1 contradicted | C-materials-pipeline-011 (correction) | [[main.materials.json (PBR 1.5)]] |
| BG-MAT-007 | Paintable stages MUST set `"metallicFactor": 1` and `"clearCoatFactor": 1`. | must | docs | 1 | 1 confirmed | C-materials-pipeline-006 | [[main.materials.json (PBR 1.5)]] |
| BG-MAT-008 | With a `colorPaletteMap` the paint comes from the palette. Instance colour is optional on palette stages (game 0.40.6.0: 520 of 831 set it, 311 do not) and needed on palette-less instance-coloured layers. | should | docs+install | 3 | 1 confirmed, 2 contradicted | C-materials-pipeline-007, F-install-011 (correction), C-materials-pipeline-004 (correction) | [[main.materials.json (PBR 1.5)]] |
| BG-MAT-009 | Use the key `instanceDiffuse`: `instanceBaseColor` appears in newer docs examples but in no official vehicle material or Lua file. | should | install | 2 | 1 confirmed, 1 contradicted | G-install-018, F-install-011 (correction) | [[main.materials.json (PBR 1.5)]] |
| BG-MAT-010 | Keep Layer 1 as unmasked paint and Layer 2 as alpha-masked details. | should | docs | 1 | 1 confirmed | C-materials-pipeline-008 | [[main.materials.json (PBR 1.5)]] |
| BG-MAT-011 | Glass uses `translucent: true`, `translucentBlendOp: "PreMulAlpha"`, `castShadows: false`. | should | docs | 1 | 1 confirmed | C-materials-pipeline-013 | [[main.materials.json (PBR 1.5)]] |
| BG-MAT-012 | For decals with `translucentZWrite: true`, `"LerpAlpha"` is recommended (not required). | advice | docs | 1 | 1 partly | C-materials-pipeline-014 (correction) | [[main.materials.json (PBR 1.5)]] |
| BG-MAT-013 | Foliage subsurface scattering requires BOTH Double Sided and Invert Backface Normals (JSON key casing unconfirmed). | should | docs | 1 | 1 partly | C-materials-pipeline-015 (correction) | [[main.materials.json (PBR 1.5)]] |
| BG-MAT-014 | v0.39+ emissive lights: keep emissive textures in SDR range and drive brightness with **`emissiveIntensityNits`**. | must | docs | 3 | 3 confirmed | C-materials-pipeline-016, E-versions-ui-gameplay-009, E-versions-ui-gameplay-010 | [[main.materials.json (PBR 1.5)]], [[Mod Migration Guide (v0.37 to v0.40)]] |
| BG-MAT-015 | Leave `emissiveIgnoreExposure` **OFF** on vehicle lights. The key is real (per layer; `ignoreExposure` is not a key), but no official vehicle or level material sets it. | should | docs+install | 4 | 1 confirmed, 3 partly | G-install-018, C-materials-pipeline-017 (correction), E-versions-ui-gameplay-011 (correction), F-install-012 (correction) | [[main.materials.json (PBR 1.5)]] |
| BG-MAT-016 | A `glowMap` key material needs no `materials.json` entry (the game generates it per vehicle; most official vehicles dropped these dummies in 0.41), but materials in the common folder still need dummy materials, so do not remove dummies wholesale. | should | docs | 2 | 2 partly | C-materials-pipeline-012, E-versions-ui-gameplay-016 (correction) | [[main.materials.json (PBR 1.5)]], [[Mod Migration Guide (v0.37 to v0.40)]] |
| BG-MAT-017 | `glowMap` thresholds: `<= 0.0001` = `off`, `> 0.0001 and < 0.5` = `on`, `>= 0.5` = `on_intense`. | should | docs | 1 | 1 confirmed | C-materials-pipeline-035 | [[GlowMaps & Vehicle Lighting]] |
| BG-MAT-018 | For `materialEmissiveScaling`, `"on"` must match `"off"` visually except for emissive. | must | docs | 1 | 1 confirmed | C-materials-pipeline-040 | [[GlowMaps & Vehicle Lighting]] |

## 4. Lua virtual machines (`VLUA` / `GELUA` / `UI`)

| ID | Rule | Strength | Evidence | Claims | Status | Claim IDs | Ledger section |
| :--- | :--- | :--- | :--- | ---: | :--- | :--- | :--- |
| BG-LUA-001 | Put 99% of vehicle logic in `updateGFX(dt)`. | should | docs | 1 | 1 confirmed | B-powertrain-lua-054 | [[Vehicle Lua (vlua) & Electrics]] |
| BG-LUA-002 | Reserve per-physics-step code for direct physics or torque overrides, with zero table allocations inside it. | should | docs | 1 | 1 confirmed | B-powertrain-lua-054 | [[Vehicle Lua (vlua) & Electrics]] |
| BG-LUA-003 | The official 2000 Hz step is `onPhysicsStep` in `lua/vehicle/main.lua`. A vehicle extension gets it only after calling `enablePhysicsStepHook()` once (for example in `onExtensionLoaded`) and exporting `M.onPhysicsStep(dtPhys)`; a controller exports `M.update(dt)` instead. | should | docs+install | 3 | 3 confirmed | B-powertrain-lua-056, J-lua-mods-021, M-install-ui-025 | [[Virtual Machines (VLUA, GELUA & UI)]], [[Lua Extensions & Script Mods]], [[Vehicle Lua (vlua) & Electrics]] |
| BG-LUA-004 | A controller's `updateFixedStep(dt)` runs at 100 Hz. The per-physics-step (2000 Hz) controller hook is `update(dt)`; `updatePhysicsStep` is only a profiler label, not a function the game calls. | should | install | 1 | 1 contradicted | B-powertrain-lua-053 (correction) | [[Vehicle Lua (vlua) & Electrics]] |
| BG-LUA-005 | Reset hooks: controllers export `M.reset` (when it is absent the game runs `init` again on reset), and vehicle extensions use the `onReset` hook. Files in `vehicles/<name>/lua/` load as vehicle extensions, so they get `onInit`, `onReset` and `updateGFX(dt)`, not `init`/`reset`. Neither reset hook is mandatory; use the one that fits the module type. | should | docs+install | 3 | 2 confirmed, 1 contradicted | J-lua-mods-022, B-powertrain-lua-051, B-powertrain-lua-052 (correction) | [[Lua Extensions & Script Mods]], [[Vehicle Lua (vlua) & Electrics]] |
| BG-LUA-006 | Cross-VM calls must use async queues (`obj:queueGameEngineLua`, `be:getPlayerVehicle(0):queueLuaCommand`, `bngApi.engineLua`) or VLUA mailboxes. | must | docs | 5 | 5 confirmed | B-powertrain-lua-058, J-lua-mods-028, J-lua-mods-029, J-lua-mods-033, E-versions-ui-gameplay-054 | [[Virtual Machines (VLUA, GELUA & UI)]], [[Cross-VM Messaging (GELUA, VLUA & UI)]], [[UI Stack & CEF Architecture]] |
| BG-LUA-007 | Mailboxes are GELUA → VLUA only; for VLUA → UI telemetry use guihooks/streams. | should | docs | 3 | 2 confirmed, 1 partly | J-lua-mods-032, J-lua-mods-031, B-powertrain-lua-059 (correction) | [[Cross-VM Messaging (GELUA, VLUA & UI)]], [[Virtual Machines (VLUA, GELUA & UI)]] |
| BG-LUA-008 | The game has three isolated VMs: `VLUA` (`/lua/vehicle/`, one per vehicle, own thread), `GELUA` (`/lua/ge/`, main thread) and `UI` (`/ui/`, separate process). `/lua/common/` holds shared libraries and is not a message channel. | should | docs | 2 | 2 confirmed | B-powertrain-lua-055, J-lua-mods-002 | [[Virtual Machines (VLUA, GELUA & UI)]], [[Lua Extensions & Script Mods]] |
| BG-LUA-009 | VMs share no memory: never attempt direct cross-VM memory access. | must | docs | 1 | 1 confirmed | J-lua-mods-033 | [[Cross-VM Messaging (GELUA, VLUA & UI)]] |

## 5. Levels (`items.level.json`, `*.forest4.json`, `map.json`)

| ID | Rule | Strength | Evidence | Claims | Status | Claim IDs | Ledger section |
| :--- | :--- | :--- | :--- | ---: | :--- | :--- | :--- |
| BG-LEVEL-001 | `items.level.json` and `*.forest4.json` are line-delimited JSON only. NEVER wrap them in `[...]`. Write exactly one compact JSON object per line, with no trailing commas. | must | docs+install | 6 | 6 confirmed | D-levels-001, D-levels-009, H-levels-003, H-levels-076, G-install-001, G-install-004 | [[Level Structure & items.level.json]], [[Level Folder Anatomy & info.json]], [[World Editor Basics, Scene Objects & Lighting]], [[TSStatic & Forest System]] |
| BG-LEVEL-002 | `MeshRoad` uses 8-value nodes: `[x, y, z, width, depth, nx, ny, nz]` (NOT the 4-value `DecalRoad` nodes). | must | docs | 3 | 3 confirmed | D-levels-022, D-levels-023, H-levels-047 | [[DecalRoad vs MeshRoad]], [[Roads, AI Navgraph & Traffic Data]] |
| BG-LEVEL-003 | Normalize the `MeshRoad` node normal `(nx, ny, nz)` and supply `topMaterial`, `bottomMaterial` and `sideMaterial`. | should | docs | 3 | 3 confirmed | D-levels-024, D-levels-025, H-levels-054 | [[DecalRoad vs MeshRoad]], [[Roads, AI Navgraph & Traffic Data]] |
| BG-LEVEL-004 | Put level groundmodel overrides in `levels/<levelname>/groundModels/*.json` and never edit `gameengine.zip`. | must | docs | 3 | 3 confirmed | D-levels-056, D-levels-059, H-levels-021 | [[Terrain Materials & Groundmodels]], [[Level Folder Anatomy & info.json]] |
| BG-LEVEL-005 | Use the groundmodel keys `hydrodynamicFriction` and `flowBehaviorIndex` (not the old misspelled keys). | should | docs+install | 2 | 1 confirmed, 1 partly | D-levels-058, G-install-008 (correction) | [[Terrain Materials & Groundmodels]] |
| BG-LEVEL-006 | For overpasses and tunnels, set `"autoJunction": false` on the `DecalRoad` (what official levels do) or on the `map.json` segment (documented). | should | docs+install | 3 | 2 confirmed, 1 partly | D-levels-037, H-levels-051, G-install-005 (correction) | [[Navigation Map (map.json)]], [[Roads, AI Navgraph & Traffic Data]] |
| BG-LEVEL-007 | `TSStatic` `collisionType`: the docs recommend `"Collision Mesh"`. Official levels only ever write `"Visible Mesh Final"` or `"None"` and otherwise omit the field, presumably because the default uses the shape's collision meshes (`Colmesh-*`). Omitting it or writing `"Collision Mesh"` should give the same result. | should | docs+install | 3 | 2 confirmed, 1 partly | D-levels-018, C-materials-pipeline-072, G-install-003 (correction) | [[TSStatic & Forest System]], [[blender5-collada Workflow]] |
| BG-LEVEL-008 | `GroundCover` scatters grass and clutter procedurally; set `reflectScale: 0` and `shapesCastShadows: false` to protect FPS. | should | docs+install | 3 | 3 confirmed | D-levels-068, D-levels-070, G-install-010 | [[GroundCover & Foliage Scatter]] |
| BG-LEVEL-012 | A level subfolder's `items.level.json` is loaded only when the parent `items.level.json` has a `{"class":"SimGroup","name":"<FolderName>"}` line; the names must match exactly. | must | docs | 2 | 2 confirmed | D-levels-003, H-levels-004 | [[Level Structure & items.level.json]], [[Level Folder Anatomy & info.json]] |
| BG-LEVEL-013 | Forest instances in `*.forest4.json` use item types defined by `internalName` in `art/forest/managedItemData.json`. Do not write the deprecated `*.forest` or `*.forest.json` formats. | should | docs | 4 | 4 confirmed | H-levels-075, D-levels-012, D-levels-014, H-levels-077 | [[World Editor Basics, Scene Objects & Lighting]], [[TSStatic & Forest System]] |
| BG-LEVEL-014 | Every `items.level.json` object except `MissionGroup` SHOULD name its group in `__parent` and sit in that group's file (`main/MissionGroup/<Group>/items.level.json`). Without it the game still creates the object but logs an error for each one. | should | install | 2 | 2 confirmed | N-ingame-010, N-ingame-011 | [[Starter - Level Snippets]] |
| BG-LEVEL-015 | Give each `SpawnSphere` `"dataBlock":"SpawnSphereMarker"`, and define every forest `type` as a `TSForestItemData` in the level (`art/forest/managedItemData.json`). The game skips forest instances whose type it cannot find. | should | install | 2 | 2 confirmed | N-ingame-012, N-ingame-013 | [[Starter - Level Snippets]] |

## Plates, decals, sky, UI and configs

| ID | Rule | Strength | Evidence | Claims | Status | Claim IDs | Ledger section |
| :--- | :--- | :--- | :--- | ---: | :--- | :--- | :--- |
| BG-PLATE-001 | Skia license plates (`version: 3`): author modern plates as `*.sktemplate.json` (`"version": 3`, `"type": "licenseplate"`, formats `30-15` `512x256` / `52-11` `1024x196`), wired with `"slotType": "licenseplate_design_2_1"` and `"licenseplate_path"`. | must | docs+install | 4 | 4 confirmed | C-materials-pipeline-046, C-materials-pipeline-047, C-materials-pipeline-048, F-install-014 | [[Skins, Dynamic Decals & License Plates]] |
| BG-PLATE-002 | Never use legacy HTML license plate generators. | must | docs | 1 | 1 confirmed | C-materials-pipeline-050 | [[Skins, Dynamic Decals & License Plates]] |
| BG-LEVEL-009 | Level decals (`v0.39+`): decal datablocks live in `art/decals/managedDecalData.json` (atlas frames `<= 16`) and instances in `*.decals.json` (delete legacy binary `.decals`). | must | docs+install | 5 | 4 confirmed, 1 partly | D-levels-050, D-levels-051, D-levels-052, D-levels-054, G-install-011 | [[Sites, Signals & Level Decals]] |
| BG-LEVEL-010 | Outdoor skies (`v0.39+`) use one `TimeOfDay` and one `ScatterSky`. The sky profile comes from `TimeOfDay.celestialProfile` first, then from a `celestial.json` in the level folder (no official level uses either). | should | docs+install | 4 | 3 confirmed, 1 partly | D-levels-081, D-levels-085, D-levels-086, G-install-007 | [[Sky, Atmosphere & Lighting (v0.39+)]] |
| BG-LEVEL-011 | Calibrate sky exposure before EV offsets. | should | docs | 1 | 1 partly | D-levels-087 (correction) | [[Sky, Atmosphere & Lighting (v0.39+)]] |
| BG-UI-001 | UI stack (CEF): prefer Vue SFCs with DOM/CSS or Canvas 2D over legacy AngularJS or WebGL. | should | docs | 5 | 2 confirmed, 3 partly | K-ui-apps-007, K-ui-apps-010, E-versions-ui-gameplay-047 (correction), E-versions-ui-gameplay-052 (correction), K-ui-apps-072 (correction) | [[HUD Apps (UI Apps) - Structure & app.json]], [[UI Stack & CEF Architecture]], [[Vehicle Dashboard Screens (HTML Textures)]] |
| BG-UI-002 | Vue has been the primary UI framework since v0.39; start from `ui/ui-vue/mods/README.md`. | should | docs | 3 | 2 confirmed, 1 partly | K-ui-apps-007, K-ui-apps-008, E-versions-ui-gameplay-047 (correction) | [[HUD Apps (UI Apps) - Structure & app.json]], [[UI Stack & CEF Architecture]] |
| BG-UI-003 | `createVueApp` is deprecated in v0.40. | should | docs | 1 | 1 confirmed | K-ui-apps-009 | [[HUD Apps (UI Apps) - Structure & app.json]] |
| BG-UI-004 | An install check of 0.40.6 found `"vue": true` in 41 of 108 official `app.json` files and `app.vue` in 59 of them. | advice | install | 2 | 2 confirmed | M-install-ui-008, M-install-ui-009 | [[HUD Apps (UI Apps) - Structure & app.json]] |
| BG-UI-005 | Bundle all UI assets locally (external resources are blocked by an allow-list, per community reports). | should | community | 1 | 1 partly | E-versions-ui-gameplay-051 (correction) | [[UI Stack & CEF Architecture]] |
| BG-UI-006 | Use Dear ImGui (`ui_imgui`) for heavy telemetry panels. | advice | docs | 1 | 1 partly | E-versions-ui-gameplay-053 (correction) | [[UI Stack & CEF Architecture]] |
| BG-CFG-001 | Config sanity (advice; `v0.40.5` fixed some vanilla Percheron configs, no new rule): keep `.pc` starting-fuel variables such as `$fuel` at or below the capacity of the storage they actually feed (`$fuel` may feed other tank names or an `electricBattery` in kWh). | advice | docs | 2 | 2 partly | B-powertrain-lua-068 (correction), E-versions-ui-gameplay-025 (correction) |  |
| BG-CFG-002 | Every JBeam part must declare a non-empty `slotType`: the loader logs `part does not have a slot type` and ignores a part without one (no official part lacks it). | must | install | 2 | 2 confirmed | F-install-002, B-powertrain-lua-069 | [[JBeam Anatomy & Slots]] |
| BG-INPUT-001 | Cameras: `C` cycles cameras. There is no camera ring feature, and Ctrl+C has no in-game camera function in 0.40.6.0. | advice | install | 2 | 1 partly, 1 contradicted | C-materials-pipeline-084 (correction), E-versions-ui-gameplay-015 (correction) | [[Hotkeys & Debug Overlays]], [[Mod Migration Guide (v0.37 to v0.40)]] |
| BG-CFG-003 | A `.pc` config meant as "the default config with one change" must copy the whole `parts` map (and `vars`) of the default config and then change that one entry. Slots a `.pc` leaves out get each slot's own JBeam default, not the default config's choice (in game 0.41 a Covet `.pc` with an empty `parts` map differed from its default config in 17 slots). | must | install | 1 | 1 confirmed | N-ingame-001 | [[Vehicle Configs (.pc & info.json)]] |

## 6. Spec first, then verify before delivery

| ID | Rule | Strength | Evidence | Claims | Status | Claim IDs | Ledger section |
| :--- | :--- | :--- | :--- | ---: | :--- | :--- | :--- |
| BG-QA-001 | Before editing files, write a compact task spec listing target files, BeamNG constraints and pass criteria. Avoid dumping entire vaults into a single prompt. | should | policy | 0 |  |  |  |
| BG-QA-002 | Always run `python scripts/lint_mod.py <mod_folder_or_zip>` before claiming a mod is complete. It checks VFS layout and packing, HUD apps, Vue UI mods, level and mission `info.json`, translations, files that replace game files, JBeam cross-references, Collada `.dae` mesh/material bindings, PBR 1.5 rules, PNG BC4 grayscale/power-of-two headers, and physics stability ratios. | must | policy | 0 |  |  |  |

## 7. Script mods, input and protocols (details: `10 - Script Mods & Protocols/`)

| ID | Rule | Strength | Evidence | Claims | Status | Claim IDs | Ledger section |
| :--- | :--- | :--- | :--- | ---: | :--- | :--- | :--- |
| BG-SCRIPT-001 | GE extensions go in `lua/ge/extensions/<author>/<name>.lua` (loaded as `<author>_<name>`), vehicle ones in `lua/vehicle/extensions/`. | must | docs | 2 | 2 confirmed | J-lua-mods-001, J-lua-mods-009 | [[Lua Extensions & Script Mods]] |
| BG-SCRIPT-002 | Every extension module is `local M = {}` ... `return M` with hooks exported on `M`. | must | docs | 1 | 1 confirmed | J-lua-mods-006 | [[Lua Extensions & Script Mods]] |
| BG-SCRIPT-003 | Prefix extension and event names with a unique author or mod id. | should | community | 1 | 1 confirmed | K-ui-apps-041 | [[HUD App Data Flow (Streams, bngApi & guihooks)]] |
| BG-SCRIPT-004 | Load extensions explicitly: the game does not load them by itself. | must | docs | 1 | 1 confirmed | J-lua-mods-009 | [[Lua Extensions & Script Mods]] |
| BG-SCRIPT-005 | To load an extension at startup, put `setExtensionUnloadMode("<name>", "manual")` and then `extensions.load("<name>")` in `scripts/<mod>/modScript.lua`; without the first call the game logs a warning. | should | install | 5 | 4 confirmed, 1 partly | M-install-ui-018, M-install-ui-020, J-lua-mods-014, J-lua-mods-015, J-lua-mods-016 (correction) | [[Lua Extensions & Script Mods]] |
| BG-SCRIPT-006 | The game marks the modScript route as deprecated in a code comment, so check `core/modmanager.lua` on newer versions. | advice | install | 1 | 1 confirmed | M-install-ui-019 | [[Lua Extensions & Script Mods]] |
| BG-SCRIPT-007 | Use only hooks you can find in the install's `lua/` folder. | should | docs | 1 | 1 confirmed | J-lua-mods-019 | [[Lua Extensions & Script Mods]] |
| BG-SCRIPT-008 | Cross-VM calls are asynchronous Lua strings: GE to vehicle `:queueLuaCommand`, vehicle to GE `obj:queueGameEngineLua`, Lua to UI `guihooks.trigger`, UI to GE `bngApi.engineLua`. | must | docs | 5 | 5 confirmed | J-lua-mods-028, J-lua-mods-029, J-lua-mods-031, J-lua-mods-033, K-ui-apps-045 | [[Cross-VM Messaging (GELUA, VLUA & UI)]], [[HUD App Data Flow (Streams, bngApi & guihooks)]] |
| BG-SCRIPT-009 | Never send cross-VM calls every frame. | must | docs | 1 | 1 confirmed | J-lua-mods-037 | [[Cross-VM Messaging (GELUA, VLUA & UI)]] |
| BG-SCRIPT-010 | For new key bindings, add your own JSON file of actions and never edit stock input files. | must | docs | 2 | 2 confirmed | J-lua-mods-041, J-lua-mods-058 | [[Custom Input Actions & Key Bindings]] |
| BG-SCRIPT-011 | Custom action maps start inactive and must be pushed. | must | docs | 1 | 1 confirmed | J-lua-mods-053 | [[Custom Input Actions & Key Bindings]] |
| BG-SCRIPT-012 | The official docs give no default OutGauge/MotionSim port; ask the user what is set under Options, Other, Protocols. Vendor guides commonly use `127.0.0.1` port `4444`, and SimHub uses `63392` (community reports). | should | docs | 3 | 3 confirmed | J-lua-mods-060, J-lua-mods-071, J-lua-mods-072 | [[UDP Protocols (OutGauge, MotionSim & Custom)]] |
| BG-SCRIPT-013 | Reload `lua/ge` with Ctrl+L, vehicle Lua with Ctrl+R, the UI with F5. | should | docs | 2 | 2 confirmed | J-lua-mods-073, B-powertrain-lua-057 | [[Lua Debugging, Logs & Reloading]], [[Virtual Machines (VLUA, GELUA & UI)]] |

## 8. HUD apps, Vue UI mods and translations (details: `11 - UI & HUD Apps/`)

| ID | Rule | Strength | Evidence | Claims | Status | Claim IDs | Ledger section |
| :--- | :--- | :--- | :--- | ---: | :--- | :--- | :--- |
| BG-UI-007 | HUD apps live in `ui/modules/apps/<AppName>/` with `app.json` (strict JSON; official ones always have `domElement`, `name`, `directive`, `category`, `css`, `author`, `version`), `app.vue` or the legacy AngularJS `app.js`, and `app.png`. | must | docs+install | 5 | 5 confirmed | K-ui-apps-012, K-ui-apps-013, K-ui-apps-015, M-install-ui-008, M-install-ui-009 | [[HUD Apps (UI Apps) - Structure & app.json]] |
| BG-UI-008 | Menu changes are Vue UI mods in `ui/ui-vue/mods/<mod>/`. | must | docs+install | 2 | 1 confirmed, 1 partly | M-install-ui-001, E-versions-ui-gameplay-047 (correction) | [[Vue UI Mods (game README, 0.40.6)]], [[UI Stack & CEF Architecture]] |
| BG-UI-009 | Read `ui/ui-vue/mods/README.md` and `ui/ui-vue/src/services/uiMods/slots.js` in the user's install before writing a Vue UI mod. | should | docs+install | 3 | 3 confirmed | K-ui-apps-008, M-install-ui-003, M-install-ui-004 | [[HUD Apps (UI Apps) - Structure & app.json]], [[Vue UI Mods (game README, 0.40.6)]] |
| BG-UI-010 | Put `modInfo` in a plain `<script>` block and undo every registration in `onUnload`. | should | install | 2 | 2 confirmed | M-install-ui-002, M-install-ui-005 | [[Vue UI Mods (game README, 0.40.6)]] |
| BG-UI-011 | Do not invent stream keys; check them in DevTools (`-cefdev`, then Ctrl+U) or in the install. | should | docs | 3 | 3 confirmed | K-ui-apps-035, K-ui-apps-022, K-ui-apps-023 | [[HUD App Data Flow (Streams, bngApi & guihooks)]], [[HUD Apps (UI Apps) - Structure & app.json]] |
| BG-UI-012 | Pair every stream add with a remove. | should | docs | 1 | 1 confirmed | K-ui-apps-031 | [[HUD App Data Flow (Streams, bngApi & guihooks)]] |
| BG-UI-013 | Since 0.39 `guihooks.trigger` reaches only the main UI, not in-car screens. | should | docs | 1 | 1 confirmed | K-ui-apps-043 | [[HUD App Data Flow (Streams, bngApi & guihooks)]] |
| BG-UI-014 | Translations go in `locales/translations/<lang>/<modid>.translation.json`, with the same file name in every language folder and `en-US` present. | must | docs+install | 5 | 4 confirmed, 1 partly | K-ui-apps-057, K-ui-apps-058, M-install-ui-014, M-install-ui-015, K-ui-apps-059 (correction) | [[Translations & Locales for Mods]] |
| BG-UI-015 | The game ignores files in the translation folders whose names do not end in `.translation.json` or `.translations.json`. | should | docs+install | 2 | 1 confirmed, 1 partly | M-install-ui-014, K-ui-apps-059 (correction) | [[Translations & Locales for Mods]] |
| BG-UI-016 | Never ship a whole `locales/<lang>.json`. | must | docs+install | 3 | 2 confirmed, 1 partly | K-ui-apps-057, M-install-ui-014, K-ui-apps-062 (correction) | [[Translations & Locales for Mods]] |

## 9. Gameplay content (details: `04 - Configs, Lua & Gameplay/`)

| ID | Rule | Strength | Evidence | Claims | Status | Claim IDs | Ledger section |
| :--- | :--- | :--- | :--- | ---: | :--- | :--- | :--- |
| BG-GAME-001 | Missions go in `gameplay/missions/<level>/<missionType>/<id>/info.json` with `.flow.json` next to it. | must | docs | 4 | 4 confirmed | I-gameplay-automation-003, I-gameplay-automation-004, H-levels-022, E-versions-ui-gameplay-045 | [[Missions & Legacy Scenarios]], [[Level Folder Anatomy & info.json]], [[Flowgraph & Missions]] |
| BG-GAME-002 | Copy mission `info.json` keys from an official mission in the user's install (all 544 official ones share 16 keys). | should | docs+install | 2 | 2 confirmed | M-install-ui-012, I-gameplay-automation-013 | [[Missions & Legacy Scenarios]] |
| BG-GAME-003 | Scenarios under `levels/<level>/scenarios/` are legacy. | should | docs | 2 | 2 confirmed | I-gameplay-automation-014, I-gameplay-automation-015 | [[Missions & Legacy Scenarios]] |

## 10. Packing and publishing (details: `12 - Publishing & Support/`)

| ID | Rule | Strength | Evidence | Claims | Status | Claim IDs | Ledger section |
| :--- | :--- | :--- | :--- | ---: | :--- | :--- | :--- |
| BG-PUB-001 | Zip names use letters, digits, `_` and `-` only, and carry no version number. | must | docs | 1 | 1 confirmed | L-publishing-038 | [[Mod Repository Submission & Rules]] |
| BG-PUB-002 | Zip names must be unique (add your username) and stay the same for every update. | must | docs | 3 | 3 confirmed | L-publishing-027, L-publishing-045, L-publishing-046 | [[Avoiding Overwrites & Mod Conflicts]], [[Mod Repository Submission & Rules]] |
| BG-PUB-003 | Never ship a file at the same path as a game file unless replacing it is the point of the mod; rename copied parts, meshes and materials. | must | docs | 6 | 6 confirmed | L-publishing-018, L-publishing-019, L-publishing-020, L-publishing-021, L-publishing-022, L-publishing-024 | [[Avoiding Overwrites & Mod Conflicts]] |
| BG-PUB-004 | `lint_mod.py` reports `[OVERWRITE]` for files that replace game files when the index exists. | advice | policy | 0 |  |  |  |
| BG-PUB-005 | No readme or unused files in a repository zip. | should | docs | 1 | 1 confirmed | L-publishing-040 | [[Mod Repository Submission & Rules]] |
| BG-PUB-006 | Only ship assets you made or have permission to use (Modding Guidelines), and credit their authors (the forum Mods-section rules require credits). | should | docs | 3 | 3 confirmed | L-publishing-037, L-publishing-054, L-publishing-096 | [[Mod Repository Submission & Rules]], [[Mod Licensing, EULA & Asset Rights]] |
| BG-PUB-007 | Read `<userfolder>/beamng.log` for errors and "duplicate files found" before calling a mod ready. | should | docs | 3 | 3 confirmed | L-publishing-026, L-publishing-041, L-publishing-078 | [[Avoiding Overwrites & Mod Conflicts]], [[Mod Repository Submission & Rules]], [[User Folder, Mods Manager & Troubleshooting]] |
