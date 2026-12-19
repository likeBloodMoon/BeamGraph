---
type: physics-system
system: jbeam
file: "*.jbeam (powertrain)"
connects_from:
  - "[[JBeam Anatomy & Slots]]"
  - "[[Energy Storage & Fire Simulation]]"
connects_to:
  - "[[Pressure Wheels & Hubs]]"
  - "[[Hydros, Torsionbars & Deformation]]"
  - "[[Engine & Exhaust Audio (soundConfig)]]"
  - "[[Vehicle Lua (vlua) & Electrics]]"
---

# Powertrain Architecture

<!-- beamgraph:status:start -->
> [!success] Checked: 14 statements, last on 2026-12-12
> 12 confirmed, 2 corrected after the check. 7 of them measured in a game install. Details in [[#Sources & verification status|the list at the end]].
<!-- beamgraph:status:end -->

BeamNG simulates a drivetrain as a directed tree of devices that pass torque along. The tree is declared in JBeam `"powertrain"` tables, and Lua modules in `lua/vehicle/powertrain/` run it.

## Tree wiring example (engine → clutch → gearbox → diff → wheels)

Every row declares `["type", "name", "inputName", "inputIndex"]`. Devices that split torque, such as differentials, have an output `1` and an output `2`:

```jsonc
// Engine part
"powertrain": [
  ["type", "name", "inputName", "inputIndex"],
  ["combustionEngine", "mainEngine", "dummy", 0]
],

// Transmission part
"powertrain": [
  ["type", "name", "inputName", "inputIndex"],
  ["frictionClutch", "clutch", "mainEngine", 1],
  ["manualGearbox", "gearbox", "clutch", 1]
],

// Rear differential part
"powertrain": [
  ["type", "name", "inputName", "inputIndex"],
  ["shaft", "driveshaft", "gearbox", 1, {"breakTriggerBeam": "driveshaft", "electricsName": "driveshaft"}],
  ["differential", "differential_R", "driveshaft", 1, {
    "diffType": "lsd",
    "gearRatio": 3.73,
    "diffTorqueSplit": 0.5,      // share of torque sent to output 1 (game default 0.5); mainly changed on centre diffs
    "lsdPreload": 100,
    "lsdLockCoef": 0.15,
    "lsdRevLockCoef": 0.10
  }]
],

// Half-shafts terminating at pressureWheels
"powertrain": [
  ["type", "name", "inputName", "inputIndex"],
  ["shaft", "wheelaxleRL", "differential_R", 1, {"connectedWheel": "RL", "breakTriggerBeam": "axle_RL"}],
  ["shaft", "wheelaxleRR", "differential_R", 2, {"connectedWheel": "RR", "breakTriggerBeam": "axle_RR"}]
]
```

## Core device types

| `type` | Role | Companion JBeam block |
| :--- | :--- | :--- |
| `combustionEngine` / `electricMotor` | Root torque source (`inputName: "dummy"`, `inputIndex: 0`). | `"mainEngine"` (torque table, idle/max RPM, thermals, energyStorage link, [[Engine & Exhaust Audio (soundConfig)]]). |
| `frictionClutch` / `torqueConverter` | Couples the engine to the gearbox. | `"clutch"` / `"torqueConverter"`. |
| `manualGearbox` / `automaticGearbox` / `dctGearbox` / `sequentialGearbox` / `cvtGearbox` | Multiplies torque by the gear ratio (`gearRatios: [-3.5, 0, 3.8, ...]`). | `"gearbox"` + `"vehicleController"`. |
| `differential` / `rangeBox` / `splitShaft` | `differential` splits torque across outputs `1` and `2`. `rangeBox` is the device the official 4WD controller docs refer to; no source says how its outputs are numbered. For `diffType`, `lua/vehicle/powertrain/differential.lua` (game 0.41.0.0) accepts `open` (the default), `lsd`, `viscous`, `locked`, `dually` (locked, for dual rear wheels) and `activeLock`, and logs an error for anything else; a list of modes lets the driver switch between them. No docs page lists them. The same file reads `lsdPreload`, `lsdLockCoef`, `lsdRevLockCoef`, `gearRatio` and `diffTorqueSplit`. There is no `transferCase` device: the 31 modules in `lua/vehicle/powertrain/` of game 0.40.6.0 do not include one. | Inline dictionary or named block. |
| `shaft` | Connects parts across JBeam slots and ends at the wheel hubs through `"connectedWheel"`. | Supports `"breakTriggerBeam"` and `"electricsName"`; `shaft.lua` reads both (game 0.40.6.0). `electricsName` publishes the shaft's visual rotation angle to `electrics.values` under that name. Official vehicles set them inline on shaft rows: `breakTriggerBeam` 622 times in 45 vehicles, `electricsName` 198 times in 41 vehicles. |

## Connections to other systems

- [[Energy Storage & Fire Simulation]]: `"mainEngine"` refers to `"energyStorage": "mainTank"`. EVs refer to a battery storage instead: the `electricMotor` block's `"energyStorage"` names an `electricBattery` storage device. Every official motor uses the name `"mainBattery"` (10 motor blocks in 3 vehicles, measured on game 0.40.6.0). The name is a convention; it only has to match the battery device's name. EVs also need `"shiftLogicName": "electricMotor"` in `vehicleController` (official).
- [[Pressure Wheels & Hubs]]: the last shafts in the tree match the exact wheel `name` (`"FL"`, `"FR"`, `"RL"`, `"RR"`) through `"connectedWheel"`.
- [[Hydros, Torsionbars & Deformation]]: `"breakTriggerBeam"` cuts torque delivery when a named suspension or axle beam snaps, and `"deformGroups"` triggers engine and radiator damage.
- [[Vehicle Lua (vlua) & Electrics]]: the powertrain publishes documented keys such as `gear`, `gearIndex`, `wheelspeed`, `rpmTacho`, `boost` and the `oil` warning flag to `electrics.values`. `rpm`, `watertemp` and `oiltemp` are not in the official electrics list, but `vehicleController.lua` writes them in game 0.40.6.0 and 0.41.0.0 (measured; see [[Slidenodes, Rails & Controllers]]).

<!-- beamgraph:sources:start -->

---

## Sources & verification status

Checked claim by claim on 2026-12-12: 2 partly right, 12 confirmed. Anything not listed here has not been checked yet. Full table: [[Verification Ledger]].

**Partly right**

- Device types dctGearbox, sequentialGearbox, cvtGearbox, transferCase, rangeBox and electricMotor exist ([official docs](https://documentation.beamng.com/modding/vehicle/vehicle_system/controller/main/vehiclecontroller/) § Shift Logic subpages). **Correction:** Keep gearbox/electricMotor/rangeBox names. transferCase does not exist: the 31 modules in lua/vehicle/powertrain/ of game 0.40.6.0 include no transferCase device (G-install-016, F-install-008).
- Powertrain publishes rpm, gear, gearIndex, wheelspeed, turboBoost and fluid temps to electrics.values ([official docs](https://documentation.beamng.com/modding/vehicle/vehicle_system/electrics/)). **Correction:** rpm, watertemp and oiltemp are not in the official electrics list, but vehicleController.lua writes them in game 0.40.6.0 (measured; see Slidenodes, Rails & Controllers). Documented names: rpmTacho, boost, oil (warning flag).

**Confirmed**

- powertrain table header is ["type","name","inputName","inputIndex"] ([BeamNG staff (forum)](https://www.beamng.com/goto/post?id=1437593))
- Root engine row is ["combustionEngine","mainEngine","dummy",0] ([BeamNG staff (forum)](https://www.beamng.com/posts/533966))
- Differential outputs are inputIndex 1 and 2; half-shafts use {"connectedWheel":"RL"/"RR"} matching pressureWheel names ([BeamNG staff (forum)](https://www.beamng.com/goto/post?id=1437593))
- Device types frictionClutch, torqueConverter, manualGearbox, automaticGearbox, shaft, differential exist ([BeamNG staff (forum)](https://www.beamng.com/goto/post?id=1437593))
- Powertrain devices are Lua modules in lua/vehicle/powertrain/ (game install: lua/vehicle/powertrain/ listed: 31 .lua device modules (combustionEngine, manualGearbox, supercharger, turbocharger, etc.)). Measured: Folder exists with 31 device modules.
- diffType values: open, lsd, locked, viscous (game install: lua/vehicle/powertrain/differential.lua). Measured: Game 0.41.0.0 differential.lua selects a torque update for diffType open (default), lsd, viscous, locked, dually (locked, used for dual rear wheels) and activeLock, and logs 'Found unknown differential type' for anything else. diffType may also be a list of modes the driver can switch between.
- LSD keys lsdPreload, lsdLockCoef, lsdRevLockCoef, gearRatio, diffTorqueSplit (game install: lua/vehicle/powertrain/differential.lua). Measured: Game 0.41.0.0 differential.lua reads lsdPreload, lsdLockCoef, lsdRevLockCoef and gearRatio, and diffTorqueSplit (default 0.5): output 1 gets diffTorqueSplit of the torque and output 2 the rest. Community configs use it mainly on centre differentials (forum post 1694896).
- shaft supports "breakTriggerBeam" and "electricsName" (game install: lua/vehicle/powertrain/shaft.lua, lua/vehicle/powertrain.lua; content/vehicles/*.zip shaft rows in powertrain sections). Measured: shaft.lua reads jbeamData.breakTriggerBeam and electricsName; powertrain.lua maps break beams to devices and writes the visual shaft angle to electrics under electricsName. Official shaft rows: breakTriggerBeam 622x/45 vehicles, electricsName 198x/41.
- mainEngine references "energyStorage": "mainTank" ([community](https://www.beamng.com/goto/post?id=535501))
- EVs reference "mainBattery" from the motor (game install: content/vehicles/*.zip: electricMotor device config blocks, energyStorage values; lua/vehicle/powertrain/electricMotor.lua). Measured: All 10 official electricMotor blocks (3 vehicles) set energyStorage to mainBattery. electricMotor.lua looks storage up by that name, so it is a naming convention matching the electricBattery device.
- powertrain header is [type, name, inputName, inputIndex]; device type names (game install: 1,184 powertrain tables). Measured: All 1,184 tables use this header. Device types in use: shaft, differential, torsionReactor, combustionEngine, frictionClutch, manualGearbox, torqueConverter, automaticGearbox, electricMotor, rangeBox, hydraulicPump, sequentialGearbox, splitShaft, linearActuator, dctGearbox, cvtGearbox, compressor, centrifugalClutch, hydrodynamicRetarder, multiShaft, hydraulicAccumulator, electricServo.
- Powertrain device types (game install: lua/vehicle/powertrain/*.lua (31 files)). Measured: Device modules shipped: automaticGearbox, centrifugalClutch, combustionEngine, compressor, cvtGearbox, dctGearbox, differential, electricMotor, electricServo, electricWinch, frictionClutch, genericTorqueProvider, hydraulicAccumulator, hydraulicCylinder, hydraulicPump, hydraulicWinch, hydrodynamicRetarder, linearActuator, manualGearbox, multiShaft, rangeBox, sequentialGearbox, shaft, splitShaft, torqueConverter, torsionReactor, viscousClutch (plus combustionEngineThermals, nitrousOxideInjection, supercharger, turbocharger helpers). There is no transferCase device.

<!-- beamgraph:sources:end -->
