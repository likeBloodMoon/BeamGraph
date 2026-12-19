---
type: physics-system
system: jbeam
file: "*.jbeam (energyStorage / nodes fire)"
connects_from:
  - "[[JBeam Anatomy & Slots]]"
connects_to:
  - "[[Powertrain Architecture]]"
  - "[[Hydros, Torsionbars & Deformation]]"
---

# Energy Storage & Fire Simulation

<!-- beamgraph:status:start -->
> [!success] Checked: 9 statements, last on 2026-12-12
> 8 confirmed, 1 corrected after the check. 1 of them measured in a game install. Details in [[#Sources & verification status|the list at the end]].
<!-- beamgraph:status:end -->

`energyStorage` models fuel tanks, nitrous bottles, EV battery packs and compressed air tanks. It ties fluid mass to node weights, supplies [[Powertrain Architecture]], and works with BeamNG's node-based fire simulation.

## `energyStorage` types

```jsonc
// Standard Gasoline Fuel Tank
"energyStorage": [
  ["type", "name"],
  ["fuelTank", "mainTank"]
],
"mainTank": {
  "energyType": "gasoline",          // presets: "gasoline", "diesel", "kerosene"
  "fuelCapacity": 45,                // Liters
  "startingFuelCapacity": "$fuel",   // Bound to tuning variable
  "fuel": {"[engineGroup]:": ["fuel"]}, // Distributes fuel mass across these nodes
  "breakTriggerBeam": "fuelTank"     // Beam name(s) that rupture tank on break
}
```

| Storage `type` | Main fields and units | Notes |
| :--- | :--- | :--- |
| `fuelTank` | `energyType` (`gasoline`/`diesel`/`kerosene`), `fuelCapacity` (L), `startingFuelCapacity`, `breakTriggerBeam` | Custom fuels must set `energyDensity` (J/kg) and `fuelLiquidDensity` (kg/L). |
| `n2oTank` | `capacity` (kg), `startingCapacity` (kg; a 10 lb bottle = 4.54), `energyDensity` (default `41500000 / 5` J/kg) | The default accounts for a 1:5 N2O-to-fuel ratio. |
| `electricBattery` | `energyType: "electricEnergy"`, `batteryCapacity` (kWh), `startingCapacity` | Connects to `electricMotor` devices in [[Powertrain Architecture]]. |
| `pressureTank` | `startingPressure` (Pa), `maxPressure` (Pa), `breakTriggerBeam`, `tankDamageDeformGroup` | Watch the altitude: the game adds ambient air pressure internally (about `100 kPa`, about `80 kPa` on high mountain maps), so keep `startingPressure + ambient < maxPressure`. |

## Node fire simulation and fuel tank rupture

Fire simulation is turned on per node by setting `flashPoint`, the temperature in °C at which the node catches fire. The docs add that this is often called the auto-ignition temperature, although in physics flash point and auto-ignition temperature are different quantities. Burning nodes pass heat on by conduction (`conductionRadius`, in meters) and radiation, and can heat the wheel brakes and burst tires.

- Main node properties: `flashPoint`, `smokePoint`, `baseTemp` (set it to `"thermals"` to tie it to engine temperature), `burnRate`, `conductionRadius`, `selfIgnitionCoef` (heating from crash impacts), `chemEnergy` (J), `specHeat` (J/kg/°C) and `vaporPoint`.
- Container rupture (`containerBeam`): give the fuel nodes and the beam that encloses the tank the same `"containerBeam"` name. When that beam snaps, fuel spills as particles and the vapor can ignite. On auxiliary jerry cans, add `"ignoreContainerBeamBreakMessage": true` so they spill fuel without showing the vehicle's main fuel-tank alert in the UI.

<!-- beamgraph:sources:start -->

---

## Sources & verification status

Checked claim by claim on 2026-12-12: 1 partly right, 8 confirmed. Anything not listed here has not been checked yet. Full table: [[Verification Ledger]].

**Partly right**

- n2oTank capacity is in litres (L), default energyDensity 41500000/5 J/kg ([official docs](https://documentation.beamng.com/modding/vehicle/sections/energystorage/) § N2O tank). **Correction:** n2oTank capacity/startingCapacity are kilograms.

**Confirmed**

- energyStorage header ["type","name"] with types fuelTank, n2oTank, electricBattery, pressureTank ([official docs](https://documentation.beamng.com/modding/vehicle/sections/energystorage/))
- fuelTank keys energyType (gasoline/diesel/kerosene), fuelCapacity (L), startingFuelCapacity, fuel node dict, breakTriggerBeam; custom fuels need energyDensity (J/kg) and fuelLiquidDensity (kg/L) ([official docs](https://documentation.beamng.com/modding/vehicle/sections/energystorage/) § Fuel tank)
- electricBattery uses energyType "electricEnergy", batteryCapacity (kWh), startingCapacity ([official docs](https://documentation.beamng.com/modding/vehicle/sections/energystorage/) § Electric battery)
- pressureTank startingPressure/maxPressure in Pa; ambient (~100 kPa, ~80 kPa on mountain maps) added internally; keep startingPressure+ambient < maxPressure ([official docs](https://documentation.beamng.com/modding/vehicle/sections/energystorage/) § Pressure tank)
- Fire enabled per node via flashPoint; props smokePoint, baseTemp ('thermals'), burnRate, conductionRadius (m), selfIgnitionCoef, chemEnergy (J), specHeat (J/kg/C), vaporPoint ([official docs](https://documentation.beamng.com/modding/vehicle/sections/nodes/fire/))
- Fire heats wheel brakes and can burst tires ([official docs](https://documentation.beamng.com/modding/vehicle/sections/nodes/fire/))
- containerBeam on nodes+beam causes spill/vaporization; ignoreContainerBeamBreakMessage suppresses tank rupture UI message (jerry cans) ([official docs](https://documentation.beamng.com/modding/vehicle/sections/nodes/fire/))
- energyStorage types fuelTank, n2oTank, electricBattery, pressureTank (game install: energyStorage tables). Measured: fuelTank 147, n2oTank 58, pressureTank 28, electricBattery 10; no other types.

<!-- beamgraph:sources:end -->
