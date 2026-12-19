---
type: physics-system
system: jbeam
file: "*.jbeam (occupantSlots & triggers2)"
connects_from:
  - "[[JBeam Anatomy & Slots]]"
  - "[[Triggers2 & Interaction Maps]]"
  - "[[RefNodes & Cameras]]"
connects_to:
  - "[[Couplers & Cargo Storage]]"
  - "[[Vehicle Configs (.pc & info.json)]]"
  - "[[Mod Migration Guide (v0.37 to v0.40)]]"
---

# Occupant Slots & Split-Screen

<!-- beamgraph:status:start -->
> [!success] Checked: 16 statements, last on 2026-12-19
> 11 confirmed, 5 corrected after the check. 4 of them measured in a game install. Details in [[#Sources & verification status|the list at the end]].
<!-- beamgraph:status:end -->

BeamNG.drive v0.40 added the occupant system. It puts physical driver and passenger characters (or test dummies, up to 6 seats per vehicle) into the seats. Local split-screen multiplayer, interior camera alignment, appearance sync with walking mode and occupant mass distribution all depend on it. Modders do not write an `occupantSlots` section: that is an advanced internal section of the default `occupant_generic` part in `vehicles/common/passengers`. Instead, add one `seat_occupant` `slots2` row per seat, plus `"occupantSystem": {"enabled": true, "version": 1}`.

## How it connects

- Incoming, body and frame slots (v0.40.4+): from v0.40.4 on, vanilla vehicles define the `occupantSystem` section in the frame or body JBeam instead of the main JBeam, so that fewer old mods become unusable. The occupant docs page is dated before v0.40.4 and still says main. No source states a strict "never main" rule.
- Incoming, [[Triggers2 & Interaction Maps]]: hovering over a seat highlights `$TriggerHighlightMesh`, and clicking puts an occupant in or takes them out through `triggerEventLinks2`.
- Outgoing, [[Couplers & Cargo Storage]]: occupant weight is simulated through `cargoStorage` with `"cargoTypes": ["passenger"]` and a `groupId` named `[seatId]Occupant` (for example `FLOccupant`, `89 kg` by default).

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
- Camera pitch and exit overrides: set `$occupant_camPitch` to the negative of `nodeRotate1` on the X axis (confirmed in the occupant docs, see [[RefNodes & Cameras]]). Set `$seatSide`, `$seatExitSide`, `$rightHandDoor`, `$seatExitNode` or `$occupant_camNodeRef` only if automatic detection fails.

## Common pitfalls

- The vehicle will not drive from the occupant camera (v0.40+): the seat slot is missing driver-seat metadata. Set `"$isDriver": "LHD"` or `"RHD"` in the variables of the parent driver-seat slot; the docs say that without it the vehicle cannot be driven from the occupant camera. The game Lua (0.40.6.0) explains both symptoms: a seat gets the "driver" permission only when `$isDriver` marks it, every other seat gets "passenger", and driving input is blocked while the player sits in a "passenger" seat. When no seat is marked as driver, the game looks for a seat with ID `FL` (or `FR` for right-hand drive) and otherwise picks the nearest free seat, which can be a passenger seat. Copy a vanilla `v0.40.4+` body/interior driver-seat `slots2` entry.
- The occupant docs list these pitfalls: seat attachment too weak (the seat shakes), the added occupant weight, the vehicle pulling to one side, and occupant nodes fighting the seat triangles.
- Duplicate seats do not make a car unstable. Reusing one seat part in the driver and passenger slots is normal: measured on game 0.40.6.0, 71 of 1,767 official `.pc` files put the same seat part (for example one vintage or race seat, or `occupant_generic`) in both seat slots. Two seats with the same `$seatID` are a real problem, though. In a test on game 0.41.0.0, a Covet whose front-right seat was set to `$seatID` "FL" stood as still as the default car for 30 s, but it had three occupant slots instead of four, and the FL slot's default permission was passenger instead of driver: the merged slot took the later seat's settings. Nothing was logged; the loader's "Duplicate occupant slot id" error did not fire, because the slots merged before that check. Give every seat its own `$seatID`.

<!-- beamgraph:sources:start -->

---

## Sources & verification status

Checked claim by claim on 2026-12-12: 3 contradicted, 2 partly right, 11 confirmed. Anything not listed here has not been checked yet. Full table: [[Verification Ledger]].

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
