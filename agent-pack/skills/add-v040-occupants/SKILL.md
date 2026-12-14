---
name: add-v040-occupants
description: Add v0.40.4+ physical occupant (seat_occupant + occupantSystem) driver/passenger seat support to a BeamNG.drive vehicle without breaking pre-0.40 compatibility or spawning in the passenger seat.
---

# Skill: Add v0.40.4+ physical occupants (`seat_occupant` / `occupantSystem`)

## Steps
1. Place the occupant system in the body or frame JBeam, as vanilla does since v0.40.4.
   - Add `"occupantSystem": {"enabled": true, "version": 1}`. Since `v0.40.4` vanilla defines it in the frame/body JBeam instead of `main` (to reduce old mods breaking); a hard "never `main`" rule is not documented. Never write an `occupantSlots` section (it is internal to `occupant_generic`).
2. Define the 7 seat attachment nodes (`sFL*`).
   - Create non-colliding attachment nodes (`sFL1l`, `sFL1r`, `sFL2l`, `sFL2r`, `sFL3l`, `sFL3r`, `sFL_rig`), braced to the floorpan and seatback with stable (non-jittering) `beamSpring`/`nodeWeight` values.
3. Wire the seat occupant slot variables.
   - In the seat part's `slots2`, add a row per seat with `allowTypes` `["seat_occupant"]` and default `"occupant_generic"`.
   - On that row set `nodeMove` (occupant position) and `nodeRotate1` (occupant rotation), then tune both in-game so the occupant does not collide with the seat.
   - Set `$isDriver` (`"LHD"`/`"RHD"`, driver seat only) in the `variables` of the parent slot row that holds the driver seat part, as the docs example does.
   - Pass `$seatID` (`"FL"` for driver), `$TriggerHighlightMesh` (unique seat mesh in `.dae`), `$occupant_camPitch` (`-nodeRotate1.x`), `$occupantDragCoef` (`1` enclosed / `50` open-top), `$seatAttachmentStrength` (`"FLT_MAX"` enclosed / `150000` open-top), and all 7 `$occupant_attachnode*` IDs.
4. Check the `.pc` configs and run the linter.
   - Check that no `.pc` file equips duplicate driver/passenger seats at the same time (anecdotal pitfall, not documented).
   - Run `python scripts/lint_mod.py <mod_path>` and confirm 0 errors.
