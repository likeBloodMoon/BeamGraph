---
type: physics-system
system: jbeam
file: "*.jbeam (turbocharger / supercharger / rotators / controller)"
connects_from:
  - "[[JBeam Anatomy & Slots]]"
  - "[[Powertrain Architecture]]"
  - "[[Slidenodes, Rails & Controllers]]"
connects_to:
  - "[[Engine & Exhaust Audio (soundConfig)]]"
  - "[[Pressure Wheels & Hubs]]"
  - "[[Vehicle Lua (vlua) & Electrics]]"
---

# Forced Induction, Rotators & Driver Safety Electronics (DSE)

Besides the base engine and tires, detailed vehicles also wire up forced induction (`turbocharger` / `supercharger`), automatic shift logic and drive modes (`vehicleController` / `driveModes`), Driver Safety & Electronics (DSE, the official controller category that covers for example Post Crash Brake and Power Steering), and `rotators` for driven parts that are not tires.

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
  "wastegateStart": 14.5,       // PSI where wastegate begins opening
  "wastegateLimit": 16.5,       // PSI where wastegate is fully open
  "maxExhaustPower": 14000,
  "backPressureCoef": 0.000035,
  "frictionCoef": 25.0,
  "inertia": 1.2,
  "pressureRatePSI": 45,
  "damageThresholdTemperature": 650,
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

- Audio mixing order: balance the base `soundConfig` and `soundConfigExhaust` first. Then mix the turbo spool/BOV or supercharger whine underneath, so forced induction never masks combustion or the tires ([[Engine & Exhaust Audio (soundConfig)]]).
- Superchargers: in game 0.40.6.0, `lua/vehicle/powertrain/supercharger.lua` sets whine pitch in proportion to blower speed (`whinePitchPer10kRPM`). Volume is the larger of two terms, boost pressure times `whineVolumePerPSI` and blower RPM times `whineVolumePer10kRPM`, each capped. Blower speed follows engine RPM through the drive ratio, so the whine follows RPM and boost, not engine load directly. Check the cabin view separately so the high-frequency whine does not get tiring inside the cockpit.

## Automatic shift logic, `driveModes` and DSE controllers

Vanilla controllers live under `lua/vehicle/controller/` in the game install. You attach them in JBeam `"controller"` arrays ([[Slidenodes, Rails & Controllers]]):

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

- Automatic shift logic turns on by itself when an `automaticGearbox` is present in [[Powertrain Architecture]]. For a classic manual-valve racing automatic, you can try a mode string such as `automaticModes: "PRN123"` or manual-only modes. No source documents that particular string; the documented default is `"PRNDS21M"`.
- `driveModes` and `drivingDynamics` are separate from DSE and undocumented. Both names are real: official parts in game 0.40.6.0 use `driveModes` in 63 controller rows and `drivingDynamics/CMU` in 9, but no docs page explains them. They reportedly coordinate selectable Sport/Comfort/Drift/Offroad presets that switch ESC/TCS thresholds, active differentials, exhaust valves and suspension damping at the same time.

## `rotators` (driven parts that are not tires)

Use `rotators` instead of [[Pressure Wheels & Hubs]] when powertrain torque has to spin something that is not a tire and you do not want tire or wheel generation (like `pressureWheels` without the tire). The official docs list propellers, paddle wheels, train wheels, track sprockets, spinners and rollers. The powertrain refers to a rotator by its `name`.

<!-- beamgraph:sources:start -->

---

## Sources & verification status

Checked claim by claim on 2026-12-12: 1 contradicted, 5 partly right, 5 confirmed. Anything not listed here has not been checked yet. Full table: [[Verification Ledger]].

**Contradicted**

- "DSE" means "Driving & Safety Electronics" and is the drivingDynamics/driveModes system ([official docs](https://documentation.beamng.com/modding/vehicle/vehicle_system/controller/) § Driver Safety and Electronics). **Correction:** DSE = Driver Safety & Electronics (official controller category). Treat drivingDynamics/CMU/driveModes as separate, undocumented controllers.

**Partly right**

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
- Turbo linked via mainEngine {"turbocharger":"turbocharger"} and turbo keys wastegateStart, wastegateLimit, maxExhaustPower, backPressureCoef, frictionCoef, inertia, pressureRatePSI, damageThresholdTemperature, pressurePSI, engineDef, bovSoundFileName, hissLoopEvent, whineLoopEvent ([community](https://www.beamng.com/threads/turbo-jbeam-options.107882))

<!-- beamgraph:sources:end -->
