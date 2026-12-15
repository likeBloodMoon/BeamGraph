---
name: add-v040-occupants
description: Add v0.40.4+ physical occupant (seat_occupant + occupantSystem) driver/passenger seat support to a BeamNG.drive vehicle without spawning in the passenger seat.
---

# Skill: Add v0.40.4+ physical occupants (`seat_occupant` / `occupantSystem`)

Paths: `python scripts/...` commands, `_ref/` and note paths such as `07 - Golden Starters/...` are relative to the BeamGraph checkout. From a mod repo, run them as `python "<BeamGraph>/scripts/..."` and read the notes from that folder; ask the user for its path once (`BG-INSTALL-007`).

## Steps
1. Add the occupant system to a part that is always loaded.
   - Add `"occupantSystem": {"enabled": true, "version": 1}`. The docs put it in the vehicle's main JBeam; vanilla 0.40.6.0 has it in body/frame parts. Either works as long as the part is loaded. Never write an `occupantSlots` section (it is internal to `occupant_generic`).
2. Define the 7 seat attachment nodes (`sFL*`).
   - Create non-colliding attachment nodes (`sFL1l`, `sFL1r`, `sFL2l`, `sFL2r`, `sFL3l`, `sFL3r`, `sFL_rig`), braced to the floorpan and seatback with stable (non-jittering) `beamSpring`/`nodeWeight` values.
3. Wire the seat occupant slot variables.
   - In the seat part's `slots2`, add a row per seat with `allowTypes` `["seat_occupant"]` and default `"occupant_generic"`.
   - On that row set `nodeMove` (occupant position) and `nodeRotate1` (occupant rotation), then tune both in-game so the occupant does not collide with the seat.
   - Set `$isDriver` (`"LHD"`/`"RHD"`, driver seat only) in the `variables` of the parent slot row that holds the driver seat part, as the docs example does.
   - Pass `$seatID` (`"FL"` for driver), `$TriggerHighlightMesh` (unique seat mesh in `.dae`), `$occupant_camPitch` (`-nodeRotate1.x`), `$occupantDragCoef` (`1` enclosed / `50` open-top), `$seatAttachmentStrength` (`"FLT_MAX"` enclosed / `150000` open-top), and all 7 `$occupant_attachnode*` IDs.
4. Check the `.pc` configs and run the linter.
   - Check that every seat slot passes a unique `$seatID` (duplicates log `Duplicate occupant slot id` and drop the second slot). Reusing one seat part in several seat slots is fine; official configs do it.
   - Run `python scripts/lint_mod.py <mod_path>` and confirm 0 errors.
