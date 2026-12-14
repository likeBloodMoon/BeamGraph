---
type: checklist
system: qa
file: "_ref/rule-check.json"
connects_from:
  - "[[Verification Ledger]]"
connects_to:
  - "[[Local Vehicle Data (beamgraph CLI)]]"
---

# Install Cross-Check List

Claims that can be settled by reading the files of a real BeamNG.drive install. Online sources come first in this list when they disagreed with the vault or said nothing. Run `python scripts/beamgraph.py extract` then `verify-rules` for the automated subset (see [[Local Vehicle Data (beamgraph CLI)]]); the rest are manual look-ups.

| # | Online status | Claim | How to check in the install | Note |
| ---: | :--- | :--- | :--- | :--- |
| 1 | Contradicted | "DSE" means "Driving & Safety Electronics" and is the drivingDynamics/driveModes system | ls lua/vehicle/controller/ and lua/vehicle/controller/drivingDynamics/ | Forced Induction, Rotators & DSE |
| 2 | Contradicted | $prefix and $suffix passed in slot variables apply automatically inside child parts without explicit references | grep '"\$\.' in vanilla jbeam to see usage. | JBeam Anatomy & Slots |
| 3 | Contradicted | Mods author an 'occupantSlots' section (and AGENTS: 'mount occupantSlots in body/frame JBeam') | Inspect vehicles/common/passengers/*.jbeam in content/vehicles/common.zip and grep 'occupantSystem' in vanilla vehicles. | Occupant Slots & Split-Screen |
| 4 | Contradicted | enableTireSideSupportBeams key | grep 'enableTire' in vanilla jbeam to list real keys. | Pressure Wheels & Hubs |
| 5 | Contradicted | "instanceDiffuse": true is REQUIRED on paintable stages, else the paint selector will not colorize | Count stages in vanilla main.materials.json that have colorPaletteMap but no instanceDiffuse/instanceBaseColor | main.materials.json (PBR 1.5) |
| 6 | Contradicted | v1.5 key for instance colour is instanceDiffuse | grep -c instanceBaseColor vs instanceDiffuse across vanilla vehicles/*.materials.json | main.materials.json (PBR 1.5) |
| 7 | Contradicted | rightHandDrive is a map.json option adjusting lane-side interpretation | grep rightHandDrive in vanilla levels/*/info.json | Navigation Map (map.json) |
| 8 | Contradicted | Console error 'Flexbody mesh not found' for invisible flexbody | grep game log after spawning a mod with a misnamed flexbody. | Console Error & Symptom Index |
| 9 | Outdated | info_<config>.json fields Configuration, Description, Transmission, Value, default_color | open vanilla info_*.json | Vehicle Configs (.pc & info.json) |
| 10 | Partly right | ZIP root must be vehicles/ or levels/ directly, never a wrapper folder | Compare to vanilla content zip roots | Mod Folder Anatomy & VFS |
| 11 | Partly right | Config info file info_<config>.json and 16:9 thumbnail <config>.png | ls vehicles/<car>/*.jpg in vanilla zips | Mod Folder Anatomy & VFS |
| 12 | Partly right | Career delivery parts MUST include cargo_load_ in part key | grep -o '"[a-z_]*cargo_load_[a-z_]*"' in vanilla vehicles jbeam. | Couplers & Cargo Storage |
| 13 | Partly right | "isExhaust" goes on beams forming the exhaust path; damage moves where exhaust sound and smoke emit | grep isExhaust in vanilla *_exhaust*.jbeam | Engine & Exhaust Audio (soundConfig) |
| 14 | Partly right | Controller "drivingDynamics/CMU" and "driveModes" files exist | ls lua/vehicle/controller/drivingDynamics/ ; grep -l driveModes vehicles/*/*.jbeam | Forced Induction, Rotators & DSE |
| 15 | Partly right | pressurePSI and engineDef tables have header rows ["turbineRPM","pressure"] / ["rpm","efficiency","exhaustFactor"] | Inspect pressurePSI/engineDef in a vanilla turbo jbeam | Forced Induction, Rotators & DSE |
| 16 | Partly right | wastegateLimit = PSI of peak regulated boost | read lua/vehicle/powertrain/turbocharger.lua | Forced Induction, Rotators & DSE |
| 17 | Partly right | Workaround: zero-spring/zero-damp dummy beam (breakGroupType 1, disableMeshBreaking, disableTriangleBreaking) between two consecutive nodes in the breakGroup breaks torsionbars/torsionHydros/rails | Search vanilla jbeam for beams with beamSpring 0 and breakGroupType 1 next to torsionbars. | Hydros, Torsionbars & Deformation |
| 18 | Partly right | $=include('vehicles/common/engines/...') imports reusable data tables | grep -r 'include(' in vanilla jbeam to see what file types are included. | JBeam Anatomy & Slots |
| 19 | Partly right | Exactly one part must declare slotType main and include a controller (vehicleController or dummy) | Check vanilla main parts (e.g. vehicles/pickup/pickup.jbeam) for where 'controller' with vehicleController lives. | JBeam Anatomy & Slots |
| 20 | Partly right | Triangles: counter-clockwise winding defines outward normal; also called coltris; used for collision and aero | Use triangle debug view in game on a vanilla car. | JBeam Anatomy & Slots |
| 21 | Partly right | v0.40.4: occupant definitions live in body/frame JBeam, never root main, so pre-0.40 mods stay compatible | grep -l 'occupantSystem' in vanilla vehicles/* jbeam to see which part files hold it. | Occupant Slots & Split-Screen |
| 22 | Partly right | Device types dctGearbox, sequentialGearbox, cvtGearbox, transferCase, rangeBox and electricMotor exist | ls lua/vehicle/powertrain/ for transferCase.lua / rangeBox.lua / splitShaft.lua | Powertrain Architecture |
| 23 | Partly right | diffType values: open, lsd, locked, viscous | grep -oh '"diffType" *: *"[a-zA-Z]*"' across vehicles/*/*.jbeam; read lua/vehicle/powertrain/differential.lua | Powertrain Architecture |
| 24 | Partly right | LSD keys lsdPreload, lsdLockCoef, lsdRevLockCoef, gearRatio, diffTorqueSplit | grep diffTorqueSplit in vanilla jbeams / lua/vehicle/powertrain/differential.lua | Powertrain Architecture |
| 25 | Partly right | Powertrain publishes rpm, gear, gearIndex, wheelspeed, turboBoost and fluid temps to electrics.values | In console: dump(electrics.values) on a turbo vanilla car; grep 'electrics.values.' in lua/vehicle/powertrain/*.lua | Powertrain Architecture |
| 26 | Partly right | Centre-node rigidifier offset must be non-zero, 0.06 standard; positive inside, negative outside | grep 'hubcapWidth' in vanilla wheel jbeam. | Pressure Wheels & Hubs |
| 27 | Partly right | Tire friction params are multipliers of groundmodel friction; stribeckVelocity softens breakaway; stribeckExponent shapes curve | grep 'stribeckVel' in vanilla tire jbeam. | Pressure Wheels & Hubs |
| 28 | Partly right | Rim deflation support (v0.38+): vanilla tires include precompressed support beams from wheel centre to tire nodes | grep 'enableTireSupportBeams' in vanilla tire jbeam. | Pressure Wheels & Hubs |
| 29 | Partly right | Wheel name (e.g. RL) binds to powertrain connectedWheel | grep 'connectedWheel' in vanilla powertrain jbeam and compare with pressureWheels names. | Pressure Wheels & Hubs |
| 30 | Partly right | Filament electrics such as brake_filament, running, signal_right_input exist | grep -r '_filament' vehicles/common/**/*.jbeam / vehicle lua | GlowMaps & Vehicle Lighting |
| 31 | Partly right | Color Palette maps use *.color.png (sRGB BC7) | List vanilla *_p.* palette textures and their suffix in content/vehicles/*.zip | Texture Suffixes & DDS Cooking |
| 32 | Partly right | Emissive maps belong under RGB .data.png (BC7 linear) | List suffixes of emissiveMap values in vanilla materials | Texture Suffixes & DDS Cooking |
| 33 | Partly right | Ship cooked .dds files alongside .png references in release ZIPs | Vanilla zips: check whether *.color.png exist next to *.color.dds | Texture Suffixes & DDS Cooking |
| 34 | Partly right | Material format is called 'PBR 1.5' with "version": 1.5 | grep -h '"version"' in vehicles/*/*.materials.json inside content/vehicles/*.zip | main.materials.json (PBR 1.5) |
| 35 | Partly right | Decals with translucentZWrite: true should use LerpAlpha | grep -B2 -A2 translucentZWrite in vanilla materials | main.materials.json (PBR 1.5) |
| 36 | Partly right | Subsurface scattering requires doubleSided: true and invertBackFaceNormals: true | grep -ri 'invertBackFaceNormals\\|doubleSided' levels/*/art/**/main.materials.json | main.materials.json (PBR 1.5) |
| 37 | Partly right | Leave 'ignoreExposure' OFF for vehicle lights; it makes brightness display-relative (1 ~ white) for UI markers | grep -r emissiveIgnoreExposure vs ignoreExposure in vanilla files | main.materials.json (PBR 1.5) |
| 38 | Partly right | A bus scenario file selects the default route via busdriver.routeID and busdriver.variance and loads the busdriver extension. | Look for scenarios/bus in a stock level | Bus Routes (buslines.json) |
| 39 | Partly right | Scenario-like template prefab must be in the mission folder under a predefined name not given. | Inspect a template-created mission folder | Flowgraph Files & Editor (.flow.json) |
| 40 | Partly right | Vue is the current primary UI stack; mod Vue code lives under /ui/ui-vue/mods/<name>/ as SFCs | Read ui/ui-vue/mods/README.md in the game install; check package version in ui/ui-vue bundle. | UI Stack & CEF Architecture |
| 41 | Partly right | Vue HUD apps opt in with "vue": true in app.json | grep ui/modules/apps/*/app.json in install for "vue". | UI Stack & CEF Architecture |
| 42 | Partly right | CEF runs with disable-gpu/disable-gpu-compositing; WebGL unreliable; 'CEF 148' builds | Check CEF version string via CEF DevTools (Ctrl+U) navigator.userAgent. | UI Stack & CEF Architecture |
| 43 | Partly right | Developer/editor overlays use Dear ImGui via GELUA (im.ImTextureHandler) | grep lua/common/extensions/ui/imgui*.lua for ImTextureHandler. | UI Stack & CEF Architecture |
| 44 | Partly right | .pc file has "format": 2, model, parts, vars, paints | open any vanilla vehicles/*/*.pc and check 'format' value | Vehicle Configs (.pc & info.json) |
| 45 | Partly right | info.json fields Name, Brand, Country, Body Style, Type | open vehicles/<vanilla>/info.json | Vehicle Configs (.pc & info.json) |
| 46 | Partly right | Thumbnail: 16:9 .png named like config | ls vehicles/<vanilla>/*.jpg *.png | Vehicle Configs (.pc & info.json) |
| 47 | Partly right | Vehicle-folder lua uses callbacks M.onInit / M.onReset / M.updateGFX | grep -n 'reset\\|onReset' lua/vehicle/main.lua and lua/vehicle/extensions/*.lua | Vehicle Lua (vlua) & Electrics |
| 48 | Partly right | A level folder contains info.json, preview.png, level.json, main/, art/ and an unpackaged source/ folder. | List files in a vanilla levels/<name>/ folder (inside content/levels zips). | Level Folder Anatomy & info.json |
| 49 | Partly right | Each line must have a "class" field | grep -c '"class"' vs line count in a vanilla items.level.json | Level Structure & items.level.json |
| 50 | Partly right | Terrain is stored as <name>.ter + <name>.terrain.json (heightmap + painted material layers) | Open levels/<map>/*.terrain.json in a vanilla zip and check it only has metadata keys. | Level Structure & items.level.json |
| 51 | Partly right | renderPriority semantics are inconsistent between the class page and editor page. | Test two overlapping roads in game. | Roads, AI Navgraph & Traffic Data |
| 52 | Partly right | Forest Editor saves one .forest4.json per ForestItemData internalName | Check whether vanilla forest/*.forest4.json filenames match single item names and each file has one 'type'. | TSStatic & Forest System |
| 53 | Partly right | ForestItemData example includes field "radius": 2.5 alongside mass, rigidity, windScale, trunkBendScale, branchAmp, detailAmp, detailFreq | grep -o '"radius"' in vanilla art/forest/managedItemData.json files. | TSStatic & Forest System |
| 54 | Partly right | Imported terrain sizes must be a power of two between 128 and 8192. | Try importing a non-power-of-two PNG in 0.40. | Terrain & Heightmap Import |
| 55 | Partly right | Vanilla groundmodels include ASPHALT, ASPHALT_WET, GRAVEL, DIRT, MUD, SAND, ICE, SNOW, GRASS, ROCK | jq 'keys' gameengine.zip:/art/groundmodels.json and compare to list. | Terrain Materials & Groundmodels |
| 56 | Partly right | Forest Editor page still names managedItemData.cs and main.forestbrushes.json. | Check filenames in a vanilla level. | World Editor Basics, Scene Objects & Lighting |
| 57 | Partly right | v0.39: vanilla vehicles moved to shared light-bulb parts (slots2 bulb parts) | List vehicles/common/*light*bulb* jbeam in content/vehicles/common.zip. | Mod Migration Guide (v0.37 to v0.40) |
| 58 | Partly right | Mount occupantSlots inside the body/frame JBeam (not main) with driver-seat slots2 metadata | grep vehicles/common for occupant_generic*.jbeam and seat_occupant slots in vanilla seat parts. | Mod Migration Guide (v0.37 to v0.40) |
| 59 | Partly right | v0.40: official vehicles unified parking brake, ESC mode and headlight triggers into shared generic triggers | grep vehicles/common/*.interaction.json and *.jbeam triggers2 for parkingbrake/esc. | Mod Migration Guide (v0.37 to v0.40) |
| 60 | Partly right | RGB data.png -> BC7 is a 4x VRAM penalty | Compare file sizes of a cooked BC7 .dds and a BC4 .dds of the same resolution in a vanilla vehicle zip. | Performance & Optimization Checklist |
| 61 | Partly right | modScript.lua typically calls load(...) and/or setExtensionUnloadMode(name, 'manual'). | grep -r setExtensionUnloadMode lua/ | Lua Extensions & Script Mods |
| 62 | Partly right | engineInfo stream is an array; gear at index 5 in community example. | Log streams.engineInfo in DevTools | HUD App Data Flow (Streams, bngApi & guihooks) |
| 63 | Partly right | A Vue bridge Hooks.js forwards stream updates as onStreamsUpdate. | Look at ui/ui-vue/src/bridge/libs/Hooks.js | HUD App Data Flow (Streams, bngApi & guihooks) |
| 64 | Partly right | toggleCEFDevConsole() in GE Lua console opens the CEF devtools. | Run toggleCEFDevConsole() in the console | HUD Apps (UI Apps) - Structure & app.json |
| 65 | Partly right | genericGauges controller uses configuration (materialName, htmlPath, displayWidth, displayHeight) and displayData (electrics, powertrain, customModules). | grep genericGauges in stock vehicle jbeam | Vehicle Dashboard Screens (HTML Textures) |
| 66 | Partly right | A staff member suspected same-named repo zips could cause issues; workaround was disabling automatic mod updates and removing via Mods Manager X. | current options menu for auto-update setting | Avoiding Overwrites & Mod Conflicts |
| 67 | Partly right | Repository downloads are stored in a mods/repo subfolder. | check <userfolder>/mods/repo | User Folder, Mods Manager & Troubleshooting |
| 68 | Partly right | Config Sanity (v0.40.5): .pc $fuel must never exceed mainTank.fuelCapacity | grep '\$fuel' in vehicles/*/*.jbeam to see which storages use it | AGENTS |
| 69 | Partly right | Leave ignoreExposure OFF for vehicle lights | grep vanilla main.materials.json for emissiveIgnoreExposure. | AGENTS |
| 70 | Partly right | Config Sanity (v0.40.5): .pc $fuel values must never exceed mainTank.fuelCapacity | Compare $fuel in vehicles/*/*.pc with energyStorage fuelCapacity in the same vehicle jbeam. | AGENTS |
| 71 | No source found | v0.38+ explicit full VFS paths required instead of bare filenames | In-game test on 0.40: a material with a bare texture filename vs a full /vehicles/... path, then check beamng.log for warnings or missing textures. | Mod Folder Anatomy & VFS |
| 72 | No source found | Pitfall: duplicate driver and passenger seat parts in .pc cause spawn instability | In-game test: spawn a config with two seat parts that create occupant slots with the same seatID, and one with two different driver-marked seats; watch the console and vehicle stability for 30 s. | Occupant Slots & Split-Screen |
| 73 | No source found | GroundCover queries lightmap color from terrain | Official docs or staff statement, or an in-game test: paint GroundCover across a terrain area with strong baked shadow and compare billboard colour with and without the shadow caster. | GroundCover & Foliage Scatter |
| 74 | No source found | v0.38: deprecation warning 'Warning, file dependency for location will be depreciated soon' for .dae/texture refs lacking explicit VFS paths | Install check: grep lua/ and a real beamng.log for 'depreciated soon' / 'file dependency'. | Mod Migration Guide (v0.37 to v0.40) |
| 75 | Confirmed | Cargo densities and parcel rules (power of 2 slots, 1-300 L x 0.9-1.1, 1 kg/L) | Check gameplay/delivery data files in the install. | Couplers & Cargo Storage |
| 76 | Confirmed | props header order func, mesh, idRef:, idX:, idY:, baseRotation, rotation, translation, min, max, offset, multiplier | grep '"props"' in vanilla interior jbeam. | Flexbodies & Props Binding |
| 77 | Confirmed | Turbo linked via mainEngine {"turbocharger":"turbocharger"} and turbo keys wastegateStart, wastegateLimit, maxExhaustPower, backPressureCoef, frictionCoef, inertia, pressureRatePSI, damageThresholdTemperature, pressurePSI, engineDef, bovSoundFileName, hissLoopEvent, whineLoopEvent | grep -A40 '"turbocharger" *:' in vanilla *_turbo*.jbeam (e.g. vehicles/covet) | Forced Induction, Rotators & DSE |
| 78 | Confirmed | deformationTriggerRatio is CPU-expensive; reset it after target beams | grep '"deformationTriggerRatio":""' in vanilla jbeam to confirm reset idiom. | Hydros, Torsionbars & Deformation |
| 79 | Confirmed | .jbeam uses relaxed JSON: // comments, optional commas | Open any vanilla vehicles/*/*.jbeam inside content/vehicles/*.zip and look for // comments and missing commas. | JBeam Anatomy & Slots |
| 80 | Confirmed | A standalone {key:value} row persists to every row below it in that section until overridden; reset group/breakGroup/etc. at block end | grep vanilla jbeam for '{"group":""}' / '{"breakGroup":""}' reset rows at block ends. | JBeam Anatomy & Slots |
| 81 | Confirmed | $= expressions use Lua math without math. prefix, e.g. $=clamp($var,0,1), $=case(...) | grep '\$=' in vanilla jbeam files; check lua/common/jbeam/expressionParser.lua (or similar) for function list. | JBeam Anatomy & Slots |
| 82 | Confirmed | slots2 header is ["name","allowTypes","denyTypes","default","description"] with optional options dict | grep -A1 '"slots2"' in vanilla jbeam; first row should be the header. | JBeam Anatomy & Slots |
| 83 | Confirmed | nodeMove translates uniformly; nodeOffset mirrors X from centerline (wheels); nodeOffset fails on flexbodies without explicit pos | grep 'nodeOffset' in vanilla wheel/suspension jbeam and confirm matching flexbodies define pos. | JBeam Anatomy & Slots |
| 84 | Confirmed | powertrain table header is ["type","name","inputName","inputIndex"] | grep -h '"powertrain"' -A2 in vehicles/*/*.jbeam of any vanilla zip (e.g. vehicles/pickup) | Powertrain Architecture |
| 85 | Confirmed | Root engine row is ["combustionEngine","mainEngine","dummy",0] | grep combustionEngine in vanilla engine jbeams (e.g. vehicles/etk800/*engine*.jbeam) | Powertrain Architecture |
| 86 | Confirmed | Differential outputs are inputIndex 1 and 2; half-shafts use {"connectedWheel":"RL"/"RR"} matching pressureWheel names | grep connectedWheel in vanilla *_differential*.jbeam / *_halfshafts*.jbeam | Powertrain Architecture |
| 87 | Confirmed | Device types frictionClutch, torqueConverter, manualGearbox, automaticGearbox, shaft, differential exist | ls lua/vehicle/powertrain/*.lua in the game install (filenames = device type names) | Powertrain Architecture |
| 88 | Confirmed | mainEngine references "energyStorage": "mainTank" | grep '"energyStorage"' in vanilla engine jbeams | Powertrain Architecture |
| 89 | Confirmed | numRays must be an even integer, 10-20, vanilla 16 | grep '"numRays"' in vanilla wheel jbeam (vehicles/common). | Pressure Wheels & Hubs |
| 90 | Confirmed | refNodes header ["ref:","back:","left:","up:"] | grep -A1 '"refNodes"' in vanilla vehicles/*/*.jbeam | RefNodes & Cameras |
| 91 | Confirmed | Vehicle axes: forward -Y, back +Y, left +X, right -X, up +Z | Compare refNodes node coordinates in a vanilla car: back node should have larger Y than ref. | RefNodes & Cameras |
| 92 | Confirmed | Every vehicle or prop MUST declare vehicleController or dummy | grep '"dummy"' and '"vehicleController"' in vanilla props (vehicles/*/ with prop type) and cars. | Slidenodes, Rails & Controllers |
| 93 | Confirmed | Vanilla bulbs headlightBulb_halogen_55W and incandescent_white_21W mounted via slots2 with coreSlot: true | ls vehicles/common/lightEmitters/ in content/vehicles/common.zip | GlowMaps & Vehicle Lighting |
| 94 | Confirmed | Skia plate templates are *.sktemplate.json with "version": 3 and "type": "licenseplate" | ls vehicles/common/licenseplates/**/*.sktemplate.json in common.zip | Skins, Dynamic Decals & License Plates |
| 95 | Confirmed | Formats 30-15 = 512x256 (US) and 52-11 = 1024x196 (EU) | Read format sizes in vanilla *.sktemplate.json | Skins, Dynamic Decals & License Plates |
| 96 | Confirmed | .color.png -> sRGB BC7 | Compare *.color.png vs cooked *.color.dds header (DXGI_FORMAT_BC7_UNORM_SRGB) in vanilla zips | Texture Suffixes & DDS Cooking |
| 97 | Confirmed | .normal.png -> linear BC5, OpenGL Y+ (R=X, G=Y) | Cooked *.normal.dds should be BC5 | Texture Suffixes & DDS Cooking |
| 98 | Confirmed | Grayscale .data.png -> BC4; RGB/RGBA .data.png -> BC7; mis-saved RGB single-channel maps cost 4x memory | Check PNG colour type of vanilla *.data.png and DDS format of cooked *.data.dds | Texture Suffixes & DDS Cooking |
| 99 | Confirmed | Stage key names baseColorMap, normalMap, roughnessMap, metallicMap, ambientOcclusionMap, opacityMap, colorPaletteMap, colorPaletteMapUseUV, metallicFactor, roughnessFactor, clearCoatFactor exist | Open content/vehicles/vivace.zip -> vehicles/vivace/**/main.materials.json and grep the keys | main.materials.json (PBR 1.5) |
| 100 | Confirmed | clearCoatRoughnessFactor is a valid stage key | grep -r clearCoatRoughnessFactor in vanilla vehicles/*/main.materials.json | main.materials.json (PBR 1.5) |
| 101 | Confirmed | metallicFactor and clearCoatFactor default to 0 and must be 1 on paintable layers | Check vanilla paint stages have metallicFactor 1 and clearCoatFactor 1 | main.materials.json (PBR 1.5) |
| 102 | Confirmed | paletteBaseColor, paletteMetallic, paletteRoughness, paletteClearCoat, paletteClearCoatRoughness all default true | grep palette* keys in vanilla materials | main.materials.json (PBR 1.5) |
| 103 | Confirmed | Layer 1 unmasked paint, Layer 2 alpha-masked details; masking base paint causes white/bright seams at lower Texture Quality mips | Inspect vanilla *_main materials: Stage 0 has no opacityMap, Stage 1 has opacityMap | main.materials.json (PBR 1.5) |
| 104 | Confirmed | Always reference .png (never .dds) in materials; game loads cooked .dds automatically | Confirm vanilla materials reference .png while zip contains *.color.dds etc. | main.materials.json (PBR 1.5) |
| 105 | Confirmed | Glass: translucent true, translucentBlendOp PreMulAlpha, castShadows false, translucentRecvShadows true, opacityMap | grep translucentBlendOp in vanilla glass materials | main.materials.json (PBR 1.5) |
| 106 | Confirmed | v0.39+ emissive: keep textures SDR, set brightness via emissiveIntensityNits | grep emissiveIntensityNits in vanilla vehicles | main.materials.json (PBR 1.5) |
| 107 | Confirmed | Dynamic skin tokens @DynamicTextureBaseColor, @DynamicTextureColorPalette, @DynamicTextureMetallic, @DynamicTextureRoughness | grep -r @DynamicTexture vehicles/*/*.materials.json | main.materials.json (PBR 1.5) |
| 108 | Confirmed | Bus routes are defined in <levelName>.buslines.json inside the level's buslines folder. | ls levels/*/buslines/ | Bus Routes (buslines.json) |
| 109 | Confirmed | Route keys include routeID (string), variance, direction, routeColor, vehicle, tasklist, spawnLocation. | Compare a stock buslines file | Bus Routes (buslines.json) |
| 110 | Confirmed | Flowgraph files are *.flow.json; missions live under gameplay/missions/... with info.json | List gameplay/missions/ inside content/levels/<level>.zip. | Flowgraph & Missions |
| 111 | Confirmed | Flowgraph projects are plain JSON files with extension .flow.json. | find . -name '*.flow.json' | Flowgraph Files & Editor (.flow.json) |
| 112 | Confirmed | Modern missions are stored at gameplay/missions/<levelName>/<missionType>/<missionName>/. | List gameplay/missions/ in the game content | Missions & Legacy Scenarios |
| 113 | Confirmed | A mission folder typically holds info.json, path files like race.race.json, *.flow.json and *.sites.json. | Open a stock mission folder | Missions & Legacy Scenarios |
| 114 | Confirmed | Mission type folder names include busMode, crawl, drift, dragStripRace, delivery, garageToGarage, timeTrial, aiRace, rallyStage, flowgraph. | ls gameplay/missions/<level>/ | Missions & Legacy Scenarios |
| 115 | Confirmed | triggers2 header is [id, idRef:, idX:, idY:, type, size, baseRotation, rotation, translation, baseTranslation] with optional trailing options dict | grep content/vehicles/*.zip *.jbeam for "triggers2" header rows. | Triggers2 & Interaction Maps |
| 116 | Confirmed | baseTranslation is relative to idRef; use baseTranslationGlobal / baseTranslationGlobalElastic / baseTranslationGlobalRigid for absolute JBeam coords | grep vanilla jbeam for baseTranslationGlobal inside triggers2 rows. | Triggers2 & Interaction Maps |
| 117 | Confirmed | *.interaction.json action maps live with the vehicle and define actions | Open vehicles/common/common_default.interaction.json in content/vehicles/common.zip. | Triggers2 & Interaction Maps |
| 118 | Confirmed | Any .lua under /vehicles/<name>/lua/ auto-loads for that vehicle | check a vanilla vehicle folder for lua/*.lua and how lua/vehicle/main.lua loads them | Vehicle Lua (vlua) & Electrics |
| 119 | Confirmed | MeshRoad nodes have 8 values [x,y,z,width,depth,nx,ny,nz] | grep '"class":"MeshRoad"' in vanilla items.level.json and count node values. | DecalRoad vs MeshRoad |
| 120 | Confirmed | DecalRoad nodes have 4 values [x,y,z,width] | Inspect DecalRoad lines in vanilla items.level.json. | DecalRoad vs MeshRoad |
| 121 | Confirmed | GroundCover fields material, radius, dissolveRadius, gridSize, maxElements, zOffset, seed, reflectScale, shapesCastShadows exist | grep '"class":"GroundCover"' in vanilla items.level.json. | GroundCover & Foliage Scatter |
| 122 | Confirmed | items.level.json is line-delimited JSON with one object per line and no surrounding array. | Open any main/items.level.json. | Level Folder Anatomy & info.json |
| 123 | Confirmed | A SimGroup whose name matches a subfolder makes the loader read that subfolder's items.level.json. | Compare SimGroup names with folders under main/. | Level Folder Anatomy & info.json |
| 124 | Confirmed | info.json spawnPoints entries reference scene objects through objectname. | grep objectname levels/*/info.json | Level Folder Anatomy & info.json |
| 125 | Confirmed | Saving a shipped level writes only changed files to the user folder, overriding the originals. | Check userfolder levels/<name>/ after saving. | Level Folder Anatomy & info.json |
| 126 | Confirmed | A .link file is JSON named after the original file plus .link, with a path key to the real file. | find levels -name '*.link' | Level Folder Anatomy & info.json |
| 127 | Confirmed | items.level.json is line-delimited JSON: one standalone JSON object per line, never wrapped in [...], no trailing commas | Open any vanilla levels/*/main/items.level.json inside content/levels/<map>.zip; confirm first char is '{' and each line parses alone. | Level Structure & items.level.json |
| 128 | Confirmed | Root scene lives in main/items.level.json; a SimGroup line named X causes <dir>/X/items.level.json to be loaded recursively | In a vanilla level zip, compare SimGroup names in main/items.level.json with subfolders under main/. | Level Structure & items.level.json |
| 129 | Confirmed | Transform keys: position [x,y,z], rotationMatrix 9 values, scale [x,y,z] | Inspect TSStatic lines in a vanilla items.level.json. | Level Structure & items.level.json |
| 130 | Confirmed | info.json holds title, description, previews, size, and spawnPoints pointing to SpawnSphere names | Read levels/<map>/info.json in a vanilla level zip. | Level Structure & items.level.json |
| 131 | Confirmed | map.json is an optional manual AI navigation graph file at level root | Check which vanilla levels ship levels/<map>/map.json. | Level Structure & items.level.json |
| 132 | Confirmed | forest/*.forest4.json holds line-delimited placed vegetation instances | List levels/<map>/forest/ in a vanilla level zip. | Level Structure & items.level.json |
| 133 | Confirmed | DecalRoad nodes are [x, y, z, width] entries. | Inspect a DecalRoad line in items.level.json. | Roads, AI Navgraph & Traffic Data |
| 134 | Confirmed | map.json top-level key is segments; each segment has nodes and optional drivability, oneWay, speedLimit etc. | Open levels/*/map.json if present. | Roads, AI Navgraph & Traffic Data |
| 135 | Confirmed | Level vehicle groups live at levels/<levelName>/*.vehGroup.json, commonly traffic and police. | ls levels/*/*.vehGroup.json | Roads, AI Navgraph & Traffic Data |
| 136 | Confirmed | Standard sites files: city.sites.json, facilities.sites.json, garages.sites.json, mission bounds.sites.json | List *.sites.json in vanilla level zips. | Sites, Signals & Level Decals |
| 137 | Confirmed | signals.json at levels/<map>/signals.json defines controllers, phase sequences and links to traffic light props | Read levels/west_coast_usa/signals.json in vanilla. | Sites, Signals & Level Decals |
| 138 | Confirmed | DecalData datablocks in art/decals/managedDecalData.json with material, atlas grid, clippingAngle, renderPriority, fadeStartPixelSize/fadeEndPixelSize | Read art/decals/managedDecalData.json in a vanilla level zip. | Sites, Signals & Level Decals |
| 139 | Confirmed | *.decals.json (commonly main.decals.json) stores instances grouped by DecalData name with position, normal, tangent, size, frame, UID | Inspect levels/<map>/main.decals.json header.version and array length. | Sites, Signals & Level Decals |
| 140 | Confirmed | Legacy binary .decals deprecated; resave to *.decals.json and delete binary | Search vanilla level zips for *.decals (should be none). | Sites, Signals & Level Decals |
| 141 | Confirmed | celestialProfile bare name -> /art/skies/profiles/<name>.json; direct path; or level-local celestial.json beside mission file | List art/skies/profiles/ in game content. | Sky, Atmosphere & Lighting (v0.39+) |
| 142 | Confirmed | *.forest4.json instance lines use keys type, pos, rotationMatrix (9), scale (single uniform number) | head -2 of any vanilla levels/<map>/forest/*.forest4.json | TSStatic & Forest System |
| 143 | Confirmed | managedItemData.json lives at levels/<map>/art/forest/managedItemData.json, keyed by item name, class ForestItemData | Read levels/<map>/art/forest/managedItemData.json in a vanilla zip. | TSStatic & Forest System |
| 144 | Confirmed | Usually one Forest object named theForest; its transform does not move forest items | grep '"class":"Forest"' in vanilla main/items.level.json. | TSStatic & Forest System |
| 145 | Confirmed | TSStatic collisionType should be "Collision Mesh"; "Visible Mesh" on high-poly props is expensive | grep -o '"collisionType":"[^"]*"' across vanilla items.level.json files to see value distribution. | TSStatic & Forest System |
| 146 | Confirmed | Collision mesh inside the .dae must be named Colmesh-1 | Open a vanilla level .dae (or .cdae node names) and search for Colmesh-1. | TSStatic & Forest System |
| 147 | Confirmed | The current .ter version is 9 with layout version u8, size u32, u16 heights, u8 layer map, material count and names. | Hex-dump first byte of a .ter (expect 9). | Terrain & Heightmap Import |
| 148 | Confirmed | Terrain material groundmodelName sets driving physics. | grep groundmodelName in art/terrains/*.json | Terrain & Heightmap Import |
| 149 | Confirmed | Level groundmodel overrides go in levels/<levelname>/groundModels/*.json and merge into the global set (same name overrides) | Look for groundModels/ folders in vanilla level zips. | Terrain Materials & Groundmodels |
| 150 | Confirmed | Old misspelled keys hydrodnamicFriction -> hydrodynamicFriction and flowBehaviourIndex -> flowBehaviorIndex | grep -l 'hydrodnamicFriction\\|flowBehaviourIndex' in gameengine.zip art/groundmodels.json and level groundModels/*.json. | Terrain Materials & Groundmodels |
| 151 | Confirmed | Common groundmodels in gameengine.zip/art/groundmodels.json; never edit it | Open gameengine.zip and list art/groundmodels.json top-level keys. | Terrain Materials & Groundmodels |
| 152 | Confirmed | managedItemData.json defines forest item types with internalName and shapeFile. | Open levels/*/art/forest/managedItemData.json | World Editor Basics, Scene Objects & Lighting |
| 153 | Confirmed | .forest4.json is line-delimited with type, pos, rotationMatrix and a single scale. | Open levels/*/forest/*.forest4.json | World Editor Basics, Scene Objects & Lighting |
| 154 | Confirmed | v0.37: default User Folder moved from %LOCALAPPDATA%\BeamNG.drive\0.36\ to %LOCALAPPDATA%\BeamNG\BeamNG.drive\current\ | Launcher > Manage User Folder > Open in Explorer; confirm 'current' folder. | Mod Migration Guide (v0.37 to v0.40) |
| 155 | Confirmed | v0.37: custom user-folder path moved from Windows Registry to BeamNG.drive.ini (userFolder = ...) | Check install root / %LOCALAPPDATA%\BeamNG for an .ini containing a userFolder entry. | Mod Migration Guide (v0.37 to v0.40) |
| 156 | Confirmed | Emissive materials use SDR emissive textures + emissiveIntensityNits | grep vehicles/*/main.materials.json in content/vehicles/*.zip for emissiveIntensityNits. | Mod Migration Guide (v0.37 to v0.40) |
| 157 | Confirmed | v0.40: Physical Occupants introduced; v0.40.4 moved occupant definitions into frames/bodies instead of main JBeam so old mods stay compatible | grep content/vehicles/*.zip jbeam for "occupantSystem" and check whether it sits in body/frame parts or main part. | Mod Migration Guide (v0.37 to v0.40) |
| 158 | Confirmed | Starter MeshRoad line keys topMaterial/bottomMaterial/sideMaterial/textureLength/breakAngle/widthSubdivisions/nodes(8) | Compare with a vanilla MeshRoad line. | Starter - Level Snippets |
| 159 | Confirmed | UI apps are AngularJS 1.5.8 directives in beamng.apps using StreamsManager.add and 'streamsUpdate'. | ls ui/modules/apps | Cross-VM Messaging (GELUA, VLUA & UI) |
| 160 | Confirmed | Prefer getPlayerVehicle/getAllVehicles/vehiclesIterator/activeVehiclesIterator over be:getPlayerVehicle in GELUA. | grep -r activeVehiclesIterator lua/ge | Cross-VM Messaging (GELUA, VLUA & UI) |
| 161 | Confirmed | Regular actions are defined in lua/ge/extensions/core/input/actions/*.json; mods add new files there. | ls lua/ge/extensions/core/input/actions | Custom Input Actions & Key Bindings |
| 162 | Confirmed | Action categories are defined in lua/ge/extensions/core/input/categories.lua. | open categories.lua | Custom Input Actions & Key Bindings |
| 163 | Confirmed | The official cannon vehicle is the recommended reference example. | open content/vehicles/cannon.zip | Custom Input Actions & Key Bindings |
| 164 | Confirmed | Bin64/console.x64.exe runs Lua strings or files outside the game. | ls Bin64/console.x64.exe | Lua Debugging, Logs & Reloading |
| 165 | Confirmed | timeprobe(), gcprobe(), lua/common/luaProfiler.lua and Ctrl+Shift+F > Tools > Log gelua profile for profiling. | ls lua/common/luaProfiler.lua | Lua Debugging, Logs & Reloading |
| 166 | Confirmed | Exact folder of beamng.log inside the user folder. | Look for beamng.log in the user folder root | Lua Debugging, Logs & Reloading |
| 167 | Confirmed | Extension files go in lua/ge/extensions/, lua/vehicle/extensions/ or lua/common/extensions/ inside a mod; the folder decides which VM can use them. | ls lua/ge/extensions lua/vehicle/extensions lua/common/extensions in install | Lua Extensions & Script Mods |
| 168 | Confirmed | extensions.load('myMod_myExtension') loads extensions/myMod/myExtension.lua; extensions are not loaded until code loads them. | grep -r "extensions.load" lua/ge | Lua Extensions & Script Mods |
| 169 | Confirmed | modScript.lua goes at scripts/<uniqueName>/modScript.lua in the mod. | Look at scripts/*/modScript.lua in an installed script mod | Lua Extensions & Script Mods |
| 170 | Confirmed | There is no central hook list; read lua/ge/main.lua and lua/common/extensions.lua. | Open lua/ge/main.lua and lua/common/extensions.lua | Lua Extensions & Script Mods |
| 171 | Confirmed | VLUA updates at physics step 2000 Hz (onPhysicsStep) or graphics step (onGraphicsStep); GELUA via update() in lua/ge/main.lua or onGuiUpdate; graphics >= 20 Hz. | grep onPhysicsStep lua/vehicle/main.lua | Lua Extensions & Script Mods |
| 172 | Confirmed | Vanilla controllers live in the install under lua/vehicle/controller. | ls lua/vehicle/controller | Lua Extensions & Script Mods |
| 173 | Confirmed | OutGauge field order and types from time to id, with time/plid/oilPressure/display hardcoded. | read lua/vehicle/protocols/ outgauge file | UDP Protocols (OutGauge, MotionSim & Custom) |
| 174 | Confirmed | Custom protocols since 0.32 at lua/vehicle/protocols/<name>.lua; unique names, duplicates overwrite. | ls lua/vehicle/protocols | UDP Protocols (OutGauge, MotionSim & Custom) |
| 175 | Confirmed | dump(electrics) in the console lists current electrics. | Run dump(electrics) in vehicle Lua console | HUD App Data Flow (Streams, bngApi & guihooks) |
| 176 | Confirmed | Since 0.40 HUD apps can ship sample data in mockdata/snapshot.json shown by the layout editor. | Look for mockdata/snapshot.json in stock ui/modules/apps folders | HUD Apps (UI Apps) - Structure & app.json |
| 177 | Confirmed | Modders should start Vue UI mods from ui/ui-vue/mods/README.md in the install. | Open ui/ui-vue/mods/README.md in the install | HUD Apps (UI Apps) - Structure & app.json |
| 178 | Confirmed | Community example app.json has a types key like ui.apps.categories.debug. | Check app.json of stock apps for a types key | HUD Apps (UI Apps) - Structure & app.json |
| 179 | Confirmed | 0.39 uses per-language folders locales/translations/<lang>/ replacing locales/<lang>.json. | Check for locales/translations/ in install | Translations & Locales for Mods |
| 180 | Confirmed | etkGauges controller keys: materialName, htmlPath, unitType, textureWidth 512, textureHeight 256. | grep etkGauges in stock vehicle jbeam | Vehicle Dashboard Screens (HTML Textures) |
| 181 | Confirmed | Copied JBeam parts must be renamed and leftover unmodified parts removed from the file. | grep part names of mod against install vehicles jbeam | Avoiding Overwrites & Mod Conflicts |
| 182 | Confirmed | Check the console for 'duplicate files found' warnings and use subfolders inside /vehicles/. | search beamng.log for 'duplicate' | Avoiding Overwrites & Mod Conflicts |
| 183 | Confirmed | Since 0.37 shared map assets are centralised under /assets with .link files keeping old paths valid. | look for assets/ folder and .link files in levels of install | Avoiding Overwrites & Mod Conflicts |
| 184 | Confirmed | Official lua/vehicle/protocols/*.lua are bCDDL and may be copied, modified and redistributed under bCDDL or compatible licence. | check licence header in <install>/lua/vehicle/protocols/*.lua | Mod Licensing, EULA & Asset Rights |
| 185 | Confirmed | The first entries inside a mod zip must be top-level game folders (vehicles, levels, lua, ui, art...), not a folder named after the mod. | unzip -l any working repo mod in mods/repo or mods/ and inspect first path segment | Packing & Shipping a Mod |
| 186 | Confirmed | Valid top-level mod folders are vehicles, levels, art, assets, lua, scripts, ui, gameplay, settings, trackEditor, vehicleGroups. | compare with top-level folders of the game install content | Packing & Shipping a Mod |
| 187 | Confirmed | The in-game Mods Manager can Pack mods/unpacked/<name>/ into mods/<name>.zip and Unpack it back. | open Mods Manager and look for Pack/Unpack on an unpacked mod | Packing & Shipping a Mod |
| 188 | Confirmed | Automation's default export writes a correctly packed zip into the BeamNG mods folder. | check <userfolder>/mods after an Automation export | Packing & Shipping a Mod |
| 189 | Confirmed | 0.37 moved the default user folder from AppData/Local/BeamNG.drive/0.36/ to AppData/Local/BeamNG/BeamNG.drive/current/. | check %LOCALAPPDATA%\BeamNG\BeamNG.drive\current exists | User Folder, Mods Manager & Troubleshooting |
| 190 | Confirmed | BeamNG.drive.ini userFolder key determines the user folder (absolute, relative to ini, or empty = default); version key gives game version. | read %LOCALAPPDATA%\BeamNG\BeamNG.drive.ini | User Folder, Mods Manager & Troubleshooting |
| 191 | Confirmed | Major updates (second digit) trigger an automatic user folder cleanup backing up unknown files next to current/. | look for dated backup folders beside current/ | User Folder, Mods Manager & Troubleshooting |
| 192 | Confirmed | The current session log is beamng.log in the user folder. | open <userfolder>/beamng.log | User Folder, Mods Manager & Troubleshooting |
