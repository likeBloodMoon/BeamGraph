---
type: physics-system
system: jbeam
file: "*.jbeam (rails / rails2 / slidenodes / controller)"
connects_from:
  - "[[JBeam Anatomy & Slots]]"
  - "[[Powertrain Architecture]]"
connects_to:
  - "[[Hydros, Torsionbars & Deformation]]"
  - "[[Vehicle Lua (vlua) & Electrics]]"
---

# Slidenodes, Rails & Controllers

<!-- beamgraph:status:start -->
> [!success] Checked: 11 statements, last on 2026-12-12
> 7 confirmed, 4 corrected after the check. 4 of them measured in a game install. Details in [[#Sources & verification status|the list at the end]].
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
- `breakGroup`: rails and slidenodes are not broken directly by a `breakGroup`. A rail can be broken by a breakable beam between consecutive rail nodes (see [[Hydros, Torsionbars & Deformation]]); slidenodes cannot be broken by a group.

<!-- beamgraph:sources:start -->

---

## Sources & verification status

Checked claim by claim on 2026-12-12: 1 contradicted, 3 partly right, 7 confirmed. Anything not listed here has not been checked yet. Full table: [[Verification Ledger]].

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
