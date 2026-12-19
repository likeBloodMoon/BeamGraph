---
type: audio-system
system: jbeam
file: "*.jbeam (soundscape / controller: lightbar, beaconSpin, adaptiveBrakeLights, reverseWarn, airbrakes, shiftLights)"
connects_from:
  - "[[Engine & Exhaust Audio (soundConfig)]]"
  - "[[Slidenodes, Rails & Controllers]]"
connects_to:
  - "[[Vehicle Lua (vlua) & Electrics]]"
  - "[[GlowMaps & Vehicle Lighting]]"
  - "[[Vehicle Dashboard Screens (HTML Textures)]]"
---

# Soundscape & audiovisual controllers

<!-- beamgraph:status:start -->
> [!success] Checked: 16 statements, last on 2026-12-19
> 15 confirmed, 1 advice. 5 of them measured in a game install. Details in [[#Sources & verification status|the list at the end]].
<!-- beamgraph:status:end -->

Engine and exhaust sound come from [[Engine & Exhaust Audio (soundConfig)]]. The smaller event sounds (horn, indicator clicks, handbrake) come from the `soundscape` section, and a group of small controllers drives lightbars, beacons, flashing brake lights, warning beeps and shift lights.

## `soundscape`

Each row maps an event to a sound clip and, optionally, an emitter node.

| Column | Required | Default | Meaning |
| :--- | :--- | :--- | :--- |
| `name` | yes | | The event or function that triggers the sound. The docs point to the electrics page for these |
| `src` | yes | | The clip. In the examples it is an FMOD path starting with `event:>` |
| `node:` | no | the refnode | Emitter node, usually set with a row modifier such as `{"node:": "int1l"}` |
| `descriptor` | no | `AudioDefaultLoop3D` | Audio descriptor |

Define the horn's emitter node in the same part that references the horn slot.

Event names used in the docs' examples: `horn`, `indicatorStart`, `indicatorStop`, `indLoop1`, `indLoop2`, `LightOn`, `LightOff`, `handbrakeDisengaged`, `handbrakeEngaging`.

```jsonc
"soundscape": [
  ["name", "src"],
  {"node:": "dash1"},
  ["indicatorStart", "event:>Vehicle>Interior>Indicator>MyClick_On"],
  ["indicatorStop", "event:>Vehicle>Interior>Indicator>MyClick_Off"],
  {"node:": ""}
]
```

## Controllers

All of these are loaded through the `controller` section like any other controller (see [[Slidenodes, Rails & Controllers]]) and work on electrics values (see [[Vehicle Lua (vlua) & Electrics]]).

In game 0.41.0.0 three of them have moved: `adaptiveBrakeLights` is in `lua/vehicle/controller/braking/`, while `reverseWarn` and `airbrakes` are in `lua/vehicle/controller/sound/`. The docs still give the old top-level paths. `controller.lua` redirects the old names, so `["reverseWarn"]` and `["adaptiveBrakeLights"]` still load, and that is how official vehicles write them. The `pneumatics/airbrakes` controller is a different file from the sound one.

### `lightbar`

`lua/vehicle/controller/lightbar.lua`, auxiliary, can be used more than once. It plays custom flash patterns and can cycle between several modes.

| Key | Type | Default | Meaning |
| :--- | :--- | :--- | :--- |
| `modes` | array | | Rows of `["name", "config"]`, one per mode |
| `defaultModeIndex` | number | `1` | Mode the lightbar starts in |

Each `config` holds rows of `["electric", "value", "duration"]`: the electrics value to set, the value, and how long it holds before the next value for that electric. The public function `toggleMode()` switches between modes.

### `beaconSpin`

`lua/vehicle/controller/beaconSpin.lua`. Spins a beacon light while the lightbar is active.

| Key | Default |
| :--- | :--- |
| `spinSpeed` | `320` |
| `electricsName` | `beaconspin` |

### `adaptiveBrakeLights`

Flashes the brake lights under very hard braking, starting once ABS steps in. It can also show ESC intervention on the brake lights.

| Key | Type | Default |
| :--- | :--- | :--- |
| `electricsName` | string | `brakelights` |
| `indicateESCUsageWithBrakelights` | bool | `true` |
| `activateHazardsAfterEmergencyBraking` | bool | `true` |
| `hazardArmSpeed` | number | `10` m/s |
| `hazardActivateSpeed` | number | `3` m/s |
| `hazardDeactivateThrottle` | number | `0.3` |
| `hazardDeactivateSpeed` | number | `3` m/s |
| `blinkOnTime` | number | `0.1` s |
| `blinkOffTime` | number | `0.1` s |

The docs' example writes `blinkOnffTime`. That is a typo on the page: the property table says `blinkOffTime`, and so does the Lua file in game 0.41.0.0. Use `blinkOffTime`.

```jsonc
"controller": [
  ["fileName"],
  ["adaptiveBrakeLights", {"blinkOnTime": 0.15, "blinkOffTime": 0.1, "activateHazardsAfterEmergencyBraking": false}]
]
```

### `reverseWarn`

Plays a looping beep while the vehicle is in reverse. Mostly used on trucks, buses and machinery.

| Key | Default |
| :--- | :--- |
| `electricsName` | `reverse` |
| `beepLoopName` | `event:>Vehicle>Electrics>Reverse>Beep_01` |
| `beepVolume` | `1` |
| `soundNode` | none (emitter node) |

### `airbrakes`

Plays a release sound on pneumatic brakes. The louder the sound, the more the brakes were released.

| Key | Default |
| :--- | :--- |
| `soundNode` | none (emitter node) |
| `soundEvent` | `event:>Vehicle>Pneumatics>Air_Brakes` |
| `soundCoolDown` | `0.5` s, the shortest gap between two sounds |
| `electricsBrakeName` | `brake` |

For both `reverseWarn` and `airbrakes`, the docs' tables write `soundNode` while the examples write `"soundNode:": ["ac1r"]`. Follow the examples. In game 0.41.0.0 both Lua files read `soundNode_nodes`, the node list that a key ending in `:` turns into. Without it the sound plays from node 0.

### `shiftLights`

`lua/vehicle/controller/shiftLights.lua`. Lights LEDs in stages as RPM rises. Dashboard displays that show these values are in [[Vehicle Dashboard Screens (HTML Textures)]].

| Key | Type | Default | Meaning |
| :--- | :--- | :--- | :--- |
| `rpmRange` | number | `3000` | Lights start at `maxRPM - rpmRange` |
| `engineName` | string | | Needed for the stall warning and the automatic `maxRPM` |
| `maxEngineRPMOffset` | number | | Shifts the automatic `maxRPM`, so flashing can start before the redline |
| `hasStallWarning` | bool | `false` | Stall warning |
| `maxRPM` | number | engine's maxRPM | RPM at which the lights flash |
| `minRPM` | number | | RPM where lighting starts. Overrides `rpmRange` |
| `inputElectricsName` | string | `rpm` | Input value |
| `keepLEDsActive` | bool | `true` | Earlier stages stay lit. With `false`, only the current stage is lit |
| `flashDuration` | number | `0.1` s | One flash cycle |
| `outputElectrics` | array | | One electric per stage, lit in order. The list length sets the stage count |
| `flashingOutputElectrics` | array | | Electrics that blink at `maxRPM` |
| `flashingAlternateOutputElectrics` | array | | Blink in opposite phase to the first set |

The docs call their multi-stage example 7 stages, but its `outputElectrics` list has 8 entries (`led0` to `led7`). By the page's own rule that is 8 stages.

To make the LEDs glow, bind the output electrics to glowMap materials as in [[GlowMaps & Vehicle Lighting]].

<!-- beamgraph:sources:start -->

---

## Sources & verification status

Checked claim by claim on 2026-12-19: 1 advice (a recommendation, not a checkable fact), 15 confirmed. Anything not listed here has not been checked yet. Full table: [[Verification Ledger]].

**Advice (a recommendation, not a checkable fact)**

- Write soundNode as "soundNode:": ["node"] as in the docs examples. (game install: lua/vehicle/controller/sound/reverseWarn.lua). Measured: Follows from the code reading soundNode_nodes.

**Confirmed**

- soundscape maps events to clips and emitter nodes; required name and src. ([official docs](https://documentation.beamng.com/modding/vehicle/sections/soundscape/) § Required arguments)
- Optional node: (default refnode) and descriptor (default AudioDefaultLoop3D); define horn node in the part referencing the horn slot. ([official docs](https://documentation.beamng.com/modding/vehicle/sections/soundscape/) § Optional arguments)
- Docs example event names: horn, indicatorStart, indicatorStop, indLoop1, indLoop2, LightOn, LightOff, handbrakeDisengaged, handbrakeEngaging. ([official docs](https://documentation.beamng.com/modding/vehicle/sections/soundscape/) § Advanced Example)
- lightbar: lightbar.lua, auxiliary, multiple; modes rows name/config, config rows electric/value/duration, defaultModeIndex 1, toggleMode(). ([official docs](https://documentation.beamng.com/modding/vehicle/vehicle_system/controller/audiovisualsystems/lightbar/) § JBeam Properties; Public Functions)
- beaconSpin spins while lightbar is active; spinSpeed 320, electricsName beaconspin. ([official docs](https://documentation.beamng.com/modding/vehicle/vehicle_system/controller/audiovisualsystems/beacon_spin/) § JBeam Properties)
- adaptiveBrakeLights flashes brake lights once ABS engages, optional ESC indication; documented defaults. ([official docs](https://documentation.beamng.com/modding/vehicle/vehicle_system/controller/audiovisualsystems/adaptive_brake_lights/) § JBeam Properties)
- Docs example misspells blinkOffTime as blinkOnffTime. ([official docs](https://documentation.beamng.com/modding/vehicle/vehicle_system/controller/audiovisualsystems/adaptive_brake_lights/) § Example Usage)
- adaptiveBrakeLights.lua reads blinkOffTime. (game install: lua/vehicle/controller/braking/adaptiveBrakeLights.lua). Measured: Key blinkOffTime present, no blinkOnffTime (game 0.41.0.0).
- reverseWarn plays a looping beep in reverse; electricsName reverse, beepLoopName Beep_01, beepVolume 1, soundNode. ([official docs](https://documentation.beamng.com/modding/vehicle/vehicle_system/controller/audiovisualsystems/reversewarn/) § JBeam Properties)
- airbrakes release sound scales with release; soundEvent Air_Brakes, soundCoolDown 0.5, electricsBrakeName brake. ([official docs](https://documentation.beamng.com/modding/vehicle/vehicle_system/controller/audiovisualsystems/airbrakes/) § JBeam Properties)
- adaptiveBrakeLights, reverseWarn and airbrakes moved to braking/ and sound/; controller.lua redirects old names; official vehicles use the old names. (game install: lua/vehicle/controller.lua (registerRelocatedControllers); content/vehicles/*.zip!**/*.jbeam). Measured: registerRelocatedController maps airbrakes/reverseWarn to sound/, adaptiveBrakeLights to braking/; jbeam uses reverseWarn 8x, adaptiveBrakeLights 7x (game 0.41.0.0).
- pneumatics/airbrakes is a separate controller from the sound airbrakes. (game install: lua/vehicle/controller/pneumatics/airbrakes.lua; lua/vehicle/controller/sound/airbrakes.lua). Measured: Two different files; official jbeam references pneumatics/airbrakes 17x (game 0.41.0.0).
- reverseWarn/airbrakes read soundNode_nodes, produced from a "soundNode:" key; without it the sound uses node 0. (game install: lua/vehicle/controller/sound/reverseWarn.lua; lua/vehicle/controller/sound/airbrakes.lua; lua/common/jbeam/links.lua). Measured: Controllers read jbeamData.soundNode_nodes else 0; links.lua stores 'name:' node lists as name_nodes (game 0.41.0.0).
- shiftLights: lights start at maxRPM - rpmRange (3000), minRPM overrides; outputElectrics length sets stage count; other documented defaults. ([official docs](https://documentation.beamng.com/modding/vehicle/vehicle_system/controller/gauges/shiftlights/) § JBeam Properties)
- Docs call the multi-stage example 7 stages but list 8 outputElectrics. ([official docs](https://documentation.beamng.com/modding/vehicle/vehicle_system/controller/gauges/shiftlights/) § Example Usage)

<!-- beamgraph:sources:end -->
