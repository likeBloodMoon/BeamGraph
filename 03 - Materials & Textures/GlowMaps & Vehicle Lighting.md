---
type: lighting
system: materials
file: "*.jbeam (glowMap & slots2 bulbs)"
connects_from:
  - "[[JBeam Anatomy & Slots]]"
  - "[[Vehicle Lua (vlua) & Electrics]]"
  - "[[Hydros, Torsionbars & Deformation]]"
connects_to:
  - "[[main.materials.json (PBR 1.5)]]"
  - "[[Mod Migration Guide (v0.37 to v0.40)]]"
---

# GlowMaps & Vehicle Lighting

<!-- beamgraph:status:start -->
> [!success] Checked: 11 statements, last on 2026-12-12
> 8 confirmed, 3 corrected after the check. 1 of them measured in a game install. Details in [[#Sources & verification status|the list at the end]].
<!-- beamgraph:status:end -->

Vehicle lighting in current BeamNG uses four parts together:

- smoothed filament electrics (for example `brakelight_filament`, `lowhighbeam_filament`), which the modder declares in the JBeam `components` > `electrics` > `customValues` list and smooths through `smoothers` ([Smooth Lighting docs](https://documentation.beamng.com/modding/vehicle/smooth_lighting/));
- JBeam `glowMap` entries that swap materials;
- PBR 1.5 materials with `emissiveIntensityNits`;
- bulbs mounted through `slots2`.

## 1. `glowMap` thresholds and syntax

`glowMap` adds up weighted `electrics.values` inputs. Negative multipliers and totals `> 1` are both valid:

| Computed sum | Active material slot |
| :--- | :--- |
| `<= 0.0001` | `"off"` |
| `> 0.0001` and `< 0.5` | `"on"` |
| `>= 0.5` | `"on_intense"` *(falls back to `"on"` if omitted)* |

```jsonc
"glowMap": {
  // Smooth-fading dual-intensity taillight + brake
  "my_car_taillight": {
    "simpleFunction": {"lowhighbeam_filament": 0.49, "brakelight_filament": 1.0},
    "off": "my_car_lights",
    "on": "my_car_lights_on",
    "on_intense": "my_car_lights_on_intense",
    // on_max = electrics value at which "on" reaches full emissive; 1 is typical, 0.49 for dual-intensity lamps
    "materialEmissiveScaling": {"on_max": 1}
  },
  // Combined DRL + Turn Signal (negative modifier dims DRL during signal)
  // signal_right_input, running and signal_R are standard electrics; *_filament values must be defined by the vehicle (components.electrics.customValues + smoothers)
  "my_car_drl_signal_R": {
    "simpleFunction": {"signal_right_input": -1, "running": 0.49, "signal_R": 2},
    "off": "my_car_lights",
    "on": "my_car_lights_on",
    "on_intense": "my_car_lights_on_intense"
  },
  // Inline Lua snippet (triggers is a dictionary; keys are disregarded)
  "my_car_gear_2": {
    "advancedFunction": {
      "triggers": {"": "gearIndex"},
      "cmd": "gearIndex==2 and 1 or 0"
    },
    "off": "invis",
    "on": "my_car_dash_gear_on"
  }
}
```

### Avoiding a visible "pop" and bleed between meshes

1. `glowMap` swaps the material before the emissive fade ramps up. Your `"on"` material in [[main.materials.json (PBR 1.5)]] must therefore match `"off"` exactly in base colour, roughness and normal, and differ only in the emissive map and `emissiveIntensityNits`.
2. Separate neighbouring light lens faces in Blender so different light materials do not share welded vertices ([[Blender Setup & Export Rules]]).

## 2. Bulbs in `slots2`

The standard vanilla bulbs (`headlightBulb_halogen_55W`, `incandescent_white_21W`, etc.) are mounted through `slots2` with `coreSlot: true` and `$variables` per slot:

```jsonc
"slots2": [
  ["name", "allowTypes", "denyTypes", "default", "description"],
  ["my_car_headlight_R_low_bulb", ["headlightBulb_halogen_55W"], [], "headlightBulb_halogen_55W", "Right Lowbeam", {
    "coreSlot": true,
    "variables": {
      // also mandatory: $nodeRef, $nodeX, $nodeY and $rotX/$rotY/$rotZ
      "$electric": "lowhighbeam_filament",
      "$deformGroup": "headlightglass_R_break",
      "$breakGroup": "headlight_R",
      "$posX": -0.62, "$posY": -2.05, "$posZ": 0.68
    }
  }]
]
```
- `$electric`, `$nodeRef`/`$nodeX`/`$nodeY`, `$posX/Y/Z` and `$rotX/Y/Z` are mandatory. `$deformGroup` makes the bulb follow damage to the housing. `$breakGroup` is optional and is passed to the spotlight prop ([[Hydros, Torsionbars & Deformation]]).
- To list every vanilla bulb part in your BeamNG install, run `scripts/build_refs.py`. This older generator writes a bulb index into the `_ref/` folder, which `python scripts/beamgraph.py extract` builds.

<!-- beamgraph:sources:start -->

---

## Sources & verification status

Checked claim by claim on 2026-12-12: 3 partly right, 8 confirmed. Anything not listed here has not been checked yet. Full table: [[Verification Ledger]].

**Partly right**

- materialEmissiveScaling {"on_max": 1} ([official docs](https://documentation.beamng.com/modding/vehicle/sections/glowmaps/) § materialEmissiveScaling). **Correction:** on_max value is the electrics threshold for full emissive; 1 is typical, 0.49 used for dual-intensity lamps.
- Filament electrics such as brake_filament, running, signal_right_input exist ([official docs](https://docs.beamng.com/modding/vehicle/sections/electrics/) § light electrics). **Correction:** running, signal_right_input and signal_R are standard documented electrics. The *_filament values (brakelight_filament, lowhighbeam_filament) are not: the vehicle declares them in JBeam components > electrics > customValues and smooths them through smoothers.
- Bulb $variables $electric, $deformGroup, $breakGroup, $posX/Y/Z ([official docs](https://documentation.beamng.com/modding/lighting/vehicle_lights/) § Variables). **Correction:** Add the mandatory $nodeRef/$nodeX/$nodeY and $rotX/Y/Z vars; describe $breakGroup as optional.

**Confirmed**

- glowMap thresholds: <=0.0001 off, >0.0001 and <0.5 on, >=0.5 on_intense ([official docs](https://documentation.beamng.com/modding/vehicle/sections/glowmaps/) § Thresholds)
- on_intense falls back to on if omitted ([official docs](https://documentation.beamng.com/modding/vehicle/sections/glowmaps/) § Fallback)
- simpleFunction dict sums electrics*multiplier; negative multipliers and totals >1 valid ([official docs](https://documentation.beamng.com/modding/vehicle/sections/glowmaps/) § simpleFunction)
- advancedFunction triggers may be a dictionary whose keys are disregarded; cmd is a Lua expression ([official docs](https://documentation.beamng.com/modding/vehicle/sections/glowmaps/) § advancedFunction)
- 'on' material must equal 'off' except emissive map/intensity to avoid pop ([official docs](https://documentation.beamng.com/modding/vehicle/smooth_lighting/))
- Split faces of different light materials so they don't share vertices; don't Merge by Distance ([official docs](https://documentation.beamng.com/modding/vehicle/smooth_lighting/) § Mesh advice)
- Vanilla bulbs headlightBulb_halogen_55W and incandescent_white_21W mounted via slots2 with coreSlot: true ([official docs](https://documentation.beamng.com/modding/lighting/vehicle_lights/))
- Filament electrics and vanilla bulb parts (game install: vehicle JBeam files). Measured: brakelight_filament (284 uses) and lowhighbeam_filament (1,060) exist; brake_filament does not. Bulb parts headlightBulb_halogen_55W (344) and incandescent_white_21W (364) exist. materialEmissiveScaling 2,067 uses, on_intense 2,738, simpleFunction 4,547, advancedFunction 44.

<!-- beamgraph:sources:end -->
