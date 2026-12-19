---
type: troubleshooting
system: repair
file: "console (~)"
connects_from:
  - "[[index]]"
  - "[[Hotkeys & Debug Overlays]]"
  - "[[Flexbodies & Props Binding]]"
connects_to:
  - "[[Mod Migration Guide (v0.37 to v0.40)]]"
  - "[[main.materials.json (PBR 1.5)]]"
  - "[[Texture Suffixes & DDS Cooking]]"
  - "[[Hydros, Torsionbars & Deformation]]"
  - "[[Level Structure & items.level.json]]"
  - "[[User Folder, Mods Manager & Troubleshooting]]"
  - "[[Packing & Shipping a Mod]]"
  - "[[Avoiding Overwrites & Mod Conflicts]]"
  - "[[Why Is It Broken (Log Messages)]]"
---

# Console Error & Symptom Index

<!-- beamgraph:status:start -->
> [!success] Checked: 10 statements, last on 2026-12-12
> 4 confirmed, 6 corrected after the check. 2 of them measured in a game install. Details in [[#Sources & verification status|the list at the end]].
<!-- beamgraph:status:end -->

To match an exact line from your own `beamng.log`, see [[Why Is It Broken (Log Messages)]]: it lists what game 0.41.0.0 really writes for 22 common mistakes.

Quick lookup from common in-game bugs and console (`~`) errors to their causes and fixes.

See also: [[User Folder, Mods Manager & Troubleshooting]] (Safe Mode, Clear Cache, `beamng.log`), [[Packing & Shipping a Mod]], [[Avoiding Overwrites & Mod Conflicts]] ("duplicate files found").

## Vehicle and 3D symptoms

| Symptom or console error | Cause | Fix |
| :--- | :--- | :--- |
| Bright orange `NO MATERIAL` on a mesh | The Blender material slot name doesn't match `mapTo`, or `main.materials.json` has a JSON syntax error. | Match `mapTo` exactly to Blender's material slot, and validate the JSON (no trailing commas). See [[main.materials.json (PBR 1.5)]]. |
| White seams around body panels | The base paint layer (Layer 1) is alpha-masked, which causes mipmap bleeding. | Keep Layer 1 as unmasked full-bleed paint and put masked trim and details on Layer 2. |
| Paint metallic / clearcoat sliders do nothing | `metallicFactor` or `clearCoatFactor` is left unset (defaults to `0`). | Set `"metallicFactor": 1` and `"clearCoatFactor": 1` on the paintable `Stages[0]` in [[main.materials.json (PBR 1.5)]]. |
| Headlights or taillights blindingly bright at night (v0.39+) | Legacy overbright emissive RGB values clash with v0.39 physically based lighting. | Keep the emissive texture in SDR range and control brightness with `emissiveIntensityNits` ([[Mod Migration Guide (v0.37 to v0.40)]]). |
| Lighting/bumps on normal maps look inverted | The normal map was exported as DirectX (`Y-`) instead of OpenGL (`Y+`). | Flip the green channel and re-save as `*.normal.png` ([[Texture Suffixes & DDS Cooking]]). |
| Light lens visibly "pops" before fading in | The `glowMap` `"on"` material looks different from the `"off"` material, or neighbouring light faces share welded vertices. | Copy the `"off"` material properties exactly onto `"on"` (except emissive), and split the light material faces in Blender ([[GlowMaps & Vehicle Lighting]]). |
| Flexbody mesh completely invisible | `.dae` object name mismatch, unequipped slot, or missing `.dae` path. | Compare the exact Blender Outliner name with `flexbodies`, and check the `~` console for `Failed to get render mesh <name>` (missing or misnamed mesh) or `FLEXBODY ERROR on mesh <name>: VY node not found`. |
| "Spaghetti" stretched vertices | Mesh vertices lie outside their assigned JBeam `[group]:`, or the node group spans detached parts. | Cover the mesh with at least 3 non-collinear nodes (docs) in a dedicated node `group`; 4 non-coplanar nodes is a rule of thumb. |
| Vehicle explodes or jitters on spawn | `beamSpring`/`beamDamp` too high for `nodeWeight`, zero-length beams, or `torsionbars` whose lever angle is far from 90° (the docs say stability drops the further it is from 90°). | Test in zero gravity and cycle the physics skeleton debug modes with `Ctrl+B` (one is beam stress). Look for zero-length beams: the docs list no message, but game 0.40.6.0 logs a warning "zero size beam between nodes" (`jbeam.pushToPhysics`) when both nodes sit at the same position, and an error "beam has same node at both ends" (the beam is then disabled) from `lua/vehicle/jbeam/stage2.lua`. Then lower spring/damp or raise `nodeWeight`. |
| Torsionbar or rail does not detach when the part breaks | `breakGroup` does not break `torsionbars`, `torsionHydros` or `rails` directly. | Add a zero-spring dummy beam (`breakGroupType: 1`) between 2 consecutive nodes of the torsionbar or rail ([[Hydros, Torsionbars & Deformation]]). |
| Vehicle spawns in the passenger seat / won't drive (v0.40+) | The driver seat is not marked on its occupant slot. The game Lua (0.40.6.0) gives every unmarked seat "passenger" permission, blocks driving input in it, and seats the player in `FL`/`FR` or the nearest free seat when no seat is marked as driver. | Set `$isDriver` to `"LHD"` or `"RHD"` on the driver's `seat_occupant` slot ([[Occupant Slots & Split-Screen]]). |
| Spawn instability with duplicate seats (unconfirmed, not in the docs or patch notes) | Unclear. Reusing one seat part in the driver and passenger slots is normal: 71 official `.pc` files do it (game 0.40.6.0). Two occupant slots with the same seat ID do log "Duplicate occupant slot id". | Give every seat a unique `$seatID`, then test the config with and without the extra seat ([[Vehicle Configs (.pc & info.json)]]). |
| GPU VRAM OOM crash on Intel D3D12 (v0.39.3+) | Known issue listed in the v0.39.3 notes: some Intel D3D12 drivers use excessive VRAM. | Temporary workaround, not a fix: switch the renderer to Vulkan or D3D11 in Graphics settings. |
| Mod doesn't appear in the Vehicle/Level Selector | An extra wrapper folder inside the ZIP (`my_mod/vehicles/...`), or the mod was placed in the deprecated `0.36` folder. | Make sure the game's top-level folders (`vehicles/`, `levels/`, `art/`, `lua/`, `ui/` ...; full list in [[Packing & Shipping a Mod]]) sit at the ZIP root, and that the zip is installed unextracted in `.../BeamNG/BeamNG.drive/current/mods/` ([[Mod Folder Anatomy & VFS]]). |

## Level and World Editor symptoms

| Symptom or console error | Cause | Fix |
| :--- | :--- | :--- |
| Objects from `items.level.json` missing | The file was wrapped in a JSON array `[...]` or contains multi-line formatted objects. An invalid line is skipped and logged. | Use line-delimited JSON: one compact JSON object per line, no outer brackets ([[Level Structure & items.level.json]]). |
| Subfolder `SimGroup` objects missing | The folder name doesn't match the `SimGroup` `"name"`, or the parent `items.level.json` lacks the `SimGroup` entry. | Add `{"class":"SimGroup","name":"FolderName"}` to the parent `items.level.json`. |
| `MeshRoad` twisted or missing sides | 4-value `DecalRoad` nodes were used instead of 8-value nodes, normals are not normalized, or `sideMaterial`/`bottomMaterial` is missing. | Provide `[x,y,z,width,depth,nx,ny,nz]` with normalized normals and all 3 material slots ([[DecalRoad vs MeshRoad]]). |
| AI cars jump off overpasses onto the road below | Automatic nav-graph junction merging linked nodes that overlap vertically. | Define a manual bridge segment in [[Navigation Map (map.json)]] with `"autoJunction": false`. |
| Forest trees invisible after an edit | `type` in `*.forest4.json` doesn't match `internalName` in `managedItemData.json`. | Make the `type` and `internalName` strings match, and check the `shapeFile` VFS path ([[TSStatic & Forest System]]). |

<!-- beamgraph:sources:start -->

---

## Sources & verification status

Checked claim by claim on 2026-12-12: 1 contradicted, 5 partly right, 4 confirmed. Anything not listed here has not been checked yet. Full table: [[Verification Ledger]].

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
