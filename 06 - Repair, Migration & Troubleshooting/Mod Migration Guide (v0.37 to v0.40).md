---
type: migration
system: repair
file: "v0.37 -> v0.40.6"
connects_from:
  - "[[index]]"
  - "[[Mod Folder Anatomy & VFS]]"
  - "[[Console Error & Symptom Index]]"
connects_to:
  - "[[main.materials.json (PBR 1.5)]]"
  - "[[GlowMaps & Vehicle Lighting]]"
  - "[[JBeam Anatomy & Slots]]"
  - "[[Flowgraph & Missions]]"
  - "[[User Folder, Mods Manager & Troubleshooting]]"
  - "[[Avoiding Overwrites & Mod Conflicts]]"
---

# Mod Migration Guide (`v0.37` → `v0.40`)

<!-- beamgraph:status:start -->
> [!success] Checked: 19 statements, last on 2026-12-12
> 10 confirmed, 9 corrected after the check. 2 of them measured in a game install. Details in [[#Sources & verification status|the list at the end]].
<!-- beamgraph:status:end -->

Breaking changes and upgrade checklists for repairing older BeamNG mods so they run on v0.40.x.

See also: [[User Folder, Mods Manager & Troubleshooting]] (user folder, post-update backups) and [[Avoiding Overwrites & Mod Conflicts]] (0.37 shared `assets/` folder).

## v0.37: user folder moved

The default user folder moved from `%LOCALAPPDATA%\BeamNG.drive\0.36\` to `%LOCALAPPDATA%\BeamNG\BeamNG.drive\current\` (Linux: `~/.local/share/BeamNG/BeamNG.drive/current/`). Since v0.37 the game no longer uses the Windows Registry for the custom path. Settings live in plain-text files instead, and old registry entries are left untouched. The Version Information support page names the file: `BeamNG.drive.ini` next to the `BeamNG.drive` folder (`%LOCALAPPDATA%\BeamNG\BeamNG.drive.ini`, Linux `~/.local/share/BeamNG/BeamNG.drive.ini`), with a `userFolder = ...` key. An empty or missing value means the default path (https://documentation.beamng.com/support/version/).

What to do:

- Point all local build/export scripts and Blender output paths to `current/mods/unpacked/`. (`scripts/build_refs.py` and `python scripts/beamgraph.py extract` read the game install, not the user folder.)
- On every major update since then, mods are disabled and unknown files are backed up next to `current/`. Restore them a few at a time ([[User Folder, Mods Manager & Troubleshooting]]).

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

1. Convert all light/emissive materials in [[main.materials.json (PBR 1.5)]] to SDR emissive textures plus physical `emissiveIntensityNits`.
2. Keep dummy materials where the glowMap docs still need them. The official glowMaps page (updated after v0.39) says a glowMap key material is generated automatically for each vehicle, so it needs no `materials.json` entry, but materials in the `common` folder still need dummy materials. No v0.39 note removes them.
3. Move hardcoded spotlight `props` to the shared common light-bulb parts that v0.39 vanilla vehicles use ([[GlowMaps & Vehicle Lighting]]). The notes do not describe the `slots2` / `coreSlot: true` / `$electric` / `$deformGroup` / `$breakGroup` setup, so copy it from a vanilla bulb part.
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

1. Put the vehicle-level `occupantSystem` section in a part that is always loaded. The docs use the vehicle's main JBeam; vanilla 0.40.6.0 has it in body/frame parts (v0.40.4 moved it there to keep old mods working). `occupantSlots` sections belong only in `occupant_generic` files. Each seat gets a `seat_occupant` slot, and the driver seat is marked with `$isDriver` ([[Occupant Slots & Split-Screen]]). The v0.40 notes say only the driver's seat occupant can drive, and that the driver's seat is marked with `$isDriver` set to `LHD` or `RHD`.
2. Replace custom legacy Lua scripts for parking brake, ESC and headlight clicks with standard `triggers2` hooks ([[Flowgraph & Missions]]).
3. If your custom license plate textures compensated for darkened output, re-check them under the v0.40.4+ sRGB rendering.

## After 0.40

Game 0.41 changed nothing a mod has to follow; see [[What Changed for Modders (0.41.0.0)]].

<!-- beamgraph:sources:start -->

---

## Sources & verification status

Checked claim by claim on 2026-12-12: 2 contradicted, 7 partly right, 10 confirmed. Anything not listed here has not been checked yet. Full table: [[Verification Ledger]].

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
