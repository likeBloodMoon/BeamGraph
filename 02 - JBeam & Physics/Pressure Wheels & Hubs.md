---
type: physics-system
system: jbeam
file: "*.jbeam (pressureWheels)"
connects_from:
  - "[[JBeam Anatomy & Slots]]"
  - "[[Powertrain Architecture]]"
  - "[[Blender Setup & Export Rules]]"
connects_to:
  - "[[Terrain Materials & Groundmodels]]"
  - "[[Performance & Optimization Checklist]]"
---

# Pressure Wheels & Hubs

<!-- beamgraph:status:start -->
> [!success] Checked: 17 statements, last on 2026-12-12
> 7 confirmed, 10 corrected after the check. 3 of them measured in a game install. Details in [[#Sources & verification status|the list at the end]].
<!-- beamgraph:status:end -->

`pressureWheels` generates a soft-body rim and pneumatic tire at load time (nodes, rim/hub beams, sidewall/tread beams and collision triangles) around an axle pair of suspension nodes (`node1:` and `node2:`).

## Structural wiring example

```jsonc
"pressureWheels": [
  ["name", "hubGroup", "group", "node1:", "node2:", "nodeS", "nodeArm:", "wheelDir"],
  {"enableTireLbeams": true},
  {"numRays": 16},
  {"pressurePSI": 32},
  {"radius": 0.33, "hubRadius": 0.22},
  {"tireWidth": 0.225, "hubWidth": 0.205, "wheelOffset": 0.0},
  // Tire compound & Stribeck transition (multiplies groundmodel friction)
  {"softnessCoef": 0.75, "treadCoef": 0.7, "stribeckVelMult": 5.5, "stribeckExponent": 1.6},
  // Keep hub springs as stiff as stable; keep hub damp < 10
  {"hubTreadBeamSpring": 901000, "hubTreadBeamDamp": 10},
  {"hubPeripheryBeamSpring": 901000, "hubPeripheryBeamDamp": 10},
  {"hubSideBeamSpring": 901000, "hubSideBeamDamp": 10},
  {"enableTireSideReinfBeams": true},
  // Wheel name "RL" binds to powertrain shaft connectedWheel
  ["RL", "wheelhub_RL", "tire_RL", "rw1rr", "rw1r", 9999, "rx2r", -1]
]
```

## Physics rules and ranges

- `numRays` is the number of spokes per wheel side. Keep it between `10` (small or basic wheels) and `20` (smoothest); most vanilla cars use `16`. Higher counts mainly smooth rolling below `10 km/h`, cost CPU, and can make the tire expand more at high speed (docs).
  - The docs say the count must be even on the assembled wheel. Official hub and brake parts still contain odd values such as `3` and `5`, because per-part values are merged when the wheel is assembled.
  - In the game's wheel builder, an odd count only stops hubcaps from being generated. The default is `10`, and `0` skips the wheel.
- Typical real-world `pressurePSI` ranges:
  - Road car: `25–35 PSI` | Racing slick: `22–27 PSI`
  - Light truck: `30–50 PSI` | Rock crawler: `5–15 PSI`
  - Heavy truck: `50–100 PSI` | Aircraft: `100+ PSI`
- Hub beams: make `hubTreadBeamSpring`, `hubPeripheryBeamSpring` and `hubSideBeamSpring` as stiff as stays stable, so the rim does not flex or expand at high speed. Keep their damping low (`< 10`).
- Center node rigidifier (`hubcapWidth`): do not set `hubcapWidth` to `0`, because the center node works as a rigidifier. `0.06` is a common value. A positive value moves the center node inside the wheel, a negative one moves it outside. The docs describe `hubcapWidth` as the offset of the center node from the outside rim of the hubcap. `hubcapOffset` is a separate key that the docs describe as the hubcap's offset from the wheel face (default `0`); official parts in game 0.40.6.0 use each key 114 times.
- Friction and groundmodels: the tire friction parameters multiply the active surface's static/sliding friction and its `stribeckVelocity` from [[Terrain Materials & Groundmodels]]. On the wheel, the argument list in the docs names the key `stribeckVelMult` (a multiplier). The page is inconsistent, so check vanilla files. A larger Stribeck velocity gives a slower breakaway transition. `stribeckExponent` (default `1.75`) shapes the top and bottom of the bell curve.
- Rim support when deflated (v0.38+): `enableTireSupportBeams` (new in v0.38, default `false`, opt-in) adds support beams from the wheel center to the tire nodes. They keep deflated rubber away from the rim, which helps on very thick tires.

## Performance flags (see [[Performance & Optimization Checklist]])

`triangleCollision`, `hubSide1TriangleCollision` and `hubSide2TriangleCollision` default to `false`, and `selfCollision` is usually `false`. Leave them off unless you need them:

- `triangleCollision`: only for oversized off-road or monster tires that are meant to climb over vehicles.
- `hubSide1TriangleCollision` / `hubSide2TriangleCollision`: keep them off on shielded inner dually hubs.
- `selfCollision`: keep it off on multi-axle trailers where tire-to-frame self-collision is not needed.

<!-- beamgraph:sources:start -->

---

## Sources & verification status

Checked claim by claim on 2026-12-12: 1 contradicted, 9 partly right, 7 confirmed. Anything not listed here has not been checked yet. Full table: [[Verification Ledger]].

**Contradicted**

- enableTireSideSupportBeams key ([official docs](https://documentation.beamng.com/modding/vehicle/sections/wheels/) § Optional arguments). **Correction:** Replace with enableTireSideReinfBeams or enableTireSupportBeams as intended.

**Partly right**

- numRays must be an even integer, 10-20, vanilla 16 ([official docs](https://documentation.beamng.com/modding/vehicle/sections/wheels/) § numRays). **Correction:** Even numRays is needed for hubcaps on the assembled wheel; 10-20 with 16 typical. Official hub and brake parts carry odd placeholder values (3, 5): leave those alone (BG-JBEAM-016).
- Higher numRays smooth rolling mainly <10 km/h but reduce high-speed stability ([official docs](https://documentation.beamng.com/modding/vehicle/sections/wheels/) § numRays). **Correction:** The docs say more rays smooth rolling (mostly below 10 km/h), cost CPU and can make the tire expand more at high speed. They state no stability limit.
- Centre-node rigidifier offset must be non-zero, 0.06 standard; positive inside, negative outside ([official docs](https://documentation.beamng.com/modding/vehicle/sections/wheels/) § hubcapWidth). **Correction:** Name the key: hubcapWidth (docs: offset of the center node from the outside rim of the hubcap). hubcapOffset is a separate real key (docs: hubcap offset from the wheel face, default 0; 114 uses in game 0.40.6.0, F-install-006), so lint_mod.py's hubcapOffset default is not a non-existent key.
- Tire friction params are multipliers of groundmodel friction; stribeckVelocity softens breakaway; stribeckExponent shapes curve ([official docs](https://documentation.beamng.com/modding/vehicle/sections/wheels/) § Friction). **Correction:** Use stribeckVelMult as the key name (multiplier) per argument list; verify in vanilla files.
- Rim deflation support (v0.38+): vanilla tires include precompressed support beams from wheel centre to tire nodes ([official docs](https://documentation.beamng.com/modding/vehicle/sections/wheels/) § enableTireSupportBeams). **Correction:** Name the key enableTireSupportBeams (0.38, default false, opt-in).
- triangleCollision / hubSide1/2TriangleCollision / selfCollision performance flags ([official docs](https://documentation.beamng.com/modding/vehicle/sections/wheels/) § Optional arguments). **Correction:** Say these default to false; leave off unless needed.
- Wheel name (e.g. RL) binds to powertrain connectedWheel ([official docs](https://documentation.beamng.com/modding/vehicle/sections/wheels/) § name)
- numRays must be an even integer (game install: pressureWheels tables incl. modifier rows (2,025 numRays settings)). Measured: Most settings are even (16: 1,611; 10: 156; 20: 106; 18, 12, 14, 8, 24, 0 also occur) but odd values exist in official hub and brake parts (5: 65 settings, 3: 2 settings), and 21 settings are $= expressions. These per-part values are merged with wheel and tire parts when the vehicle is assembled.. **Correction:** Apply the even rule to the final assembled wheel, not to every part; do not flag hub/brake parts for an odd numRays.
- numRays must be even (game install: lua/common/jbeam/sections/wheelTypes/hubWheels.lua, sections/wheels.lua). Measured: The game's wheel builder defaults numRays to 10, skips a wheel whose numRays is 0, and only requires an even count for generating hubcaps (enableHubcaps is ignored when the count is odd).. **Correction:** Even is needed for hubcaps and advised by the docs; an odd count does not stop the wheel from being built.

**Confirmed**

- pressureWheels header [name, hubGroup, group, node1:, node2:, nodeS, nodeArm:, wheelDir] ([official docs](https://documentation.beamng.com/modding/vehicle/sections/wheels/) § Pressure Wheels)
- pressurePSI real-world ranges (road 25-35, slick 22-27, light truck 30-50, crawler 5-15, heavy 50-100, aircraft 100+) ([official docs](https://documentation.beamng.com/modding/vehicle/sections/wheels/) § pressurePSI)
- Hub beams as stiff as stable; hub damping < 10 ([official docs](https://documentation.beamng.com/modding/vehicle/sections/wheels/) § hub beams)
- softnessCoef and treadCoef semantics (example 0.75/0.7) ([official docs](https://documentation.beamng.com/modding/vehicle/sections/wheels/) § softnessCoef/treadCoef)
- enableTireLbeams adds L-beams ([official docs](https://documentation.beamng.com/modding/vehicle/sections/wheels/) § enableTireLbeams)
- nodeS 9999 disables; wheelDir; nodeArm ([official docs](https://documentation.beamng.com/modding/vehicle/sections/wheels/) § Required arguments)
- Wheel keys: enableTireSideSupportBeams does not exist; hubcapWidth vs hubcapOffset (game install: pressureWheels tables). Measured: enableTireSideSupportBeams: 0 uses. enableTireSideReinfBeams: 1,366; enableTireLbeams: 1,510; enableTireSupportBeams: 4; stribeckVelMult: 305; stribeckExponent: 438. hubcapOffset and hubcapWidth both occur (114 each), so hubcapOffset is a real key.

<!-- beamgraph:sources:end -->
