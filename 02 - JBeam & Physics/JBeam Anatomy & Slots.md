---
type: file-format
system: jbeam
file: "*.jbeam"
connects_from:
  - "[[Mod Folder Anatomy & VFS]]"
connects_to:
  - "[[Flexbodies & Props Binding]]"
  - "[[RefNodes & Cameras]]"
  - "[[Powertrain Architecture]]"
  - "[[Pressure Wheels & Hubs]]"
  - "[[Hydros, Torsionbars & Deformation]]"
  - "[[Slidenodes, Rails & Controllers]]"
  - "[[Energy Storage & Fire Simulation]]"
  - "[[Engine & Exhaust Audio (soundConfig)]]"
  - "[[GlowMaps & Vehicle Lighting]]"
  - "[[Triggers2 & Interaction Maps]]"
  - "[[Vehicle Configs (.pc & info.json)]]"
  - "[[Vehicle Lua (vlua) & Electrics]]"
---

# JBeam Anatomy & Slots

<!-- beamgraph:status:start -->
> [!success] Checked: 25 statements, last on 2026-12-12
> 18 confirmed, 7 corrected after the check. 10 of them measured in a game install. Details in [[#Sources & verification status|the list at the end]].
<!-- beamgraph:status:end -->

`.jbeam` files define a vehicle's physics skeleton, its modular slot hierarchy and its runtime controllers. They use a relaxed JSON syntax that allows `//` comments, optional commas, `$=` math expressions and `$=include(...)` for loading table data from CSV/XLSX.

## Scope modifiers, `$=` expressions and namespace variables

- Scope modifiers: a `{"key": value}` dictionary inside a table (`nodes`, `beams`, `triangles`, `hydros`, `torsionbars`) applies to every row below it, in the same level and below, until something overrides it. Per the docs, an un-reset scope modifier can leak into JBeam files loaded afterwards, which is why you reset it at the end of the block. Reset `group`, `breakGroup`, `breakGroupType`, `deformGroup`, `deformationTriggerRatio` and `beamPrecompression` at the end of each block.
- Expressions (`$=`) take Lua-style math without the `math.` prefix, for example `"$=clamp($var, 0, 1)"` or `"$=case($var == nil, 0.25, $var)"`. `$=include(...)` (since v0.34, replacing `includeCSV`) loads table data from CSV (or XLSX for prototyping). It does not import other `.jbeam` parts.
- Special namespace variables (v0.38+): when a slot's `variables` dictionary passes `$prefix` and `$suffix`, they are added only to strings written as `"$.name"` in child parts (for example `"$.node1"`). Plain ids stay as they are.

## Classic `slots` and newer `slots2`

You can mix `slots` and `slots2` across different `.jbeam` files of the same vehicle.

```jsonc
"slots2": [
  ["name", "allowTypes", "denyTypes", "default", "description"],
  ["my_car_frame", ["my_car_frame"], [], "my_car_frame", "Frame", {"coreSlot": true}],
  ["my_car_headlight_R_low_bulb", ["headlightBulb_halogen_55W"], [], "headlightBulb_halogen_55W", "Right Lowbeam", {
    "coreSlot": true,
    "variables": {
      "$electric": "lowhighbeam_filament",
      "$posX": -0.62, "$posY": -2.05, "$posZ": 0.68
    }
  }]
]
```

- Root part: only one part per vehicle may declare `"slotType": "main"`. This root part loads first. Drivable vehicles need a `vehicleController` in some loaded part; the docs do not require it to be in the main part. If no controller is declared at all, the game adds `dummy` by itself, which is what official props rely on (see [[Slidenodes, Rails & Controllers]]).
- `denyTypes` outranks `allowTypes`, but the game checks it only when a part defines `slotType` as a table. If `slotType` is a plain string, `denyTypes` is ignored.
- `nodeMove` and `nodeOffset`: `nodeMove` moves nodes the same amount in XYZ. `nodeOffset` mirrors X outward or inward from the centerline, which is how wheel track width is set. Watch out: `nodeOffset` finds a flexbody's center from `pos.x == 0`, so it does not work properly on flexbodies that have no explicit `pos` argument.
- Ordered node transforms (`1` to `9`) and gimbal lock: you can add a digit from `1` to `9` to a transform (`nodeRotate1`, `nodeMove2`, `nodeOffset3`). Lower numbers run first, and an unnumbered transform counts as `0`. With the same number the order is `nodeRotate` → `nodeOffset` → `nodeMove`. On an identical suffix, the child slot overrides the parent slot. To avoid gimbal lock, rotate only one axis per `nodeRotate` entry (for example `nodeRotate1` on X, `nodeRotate2` on Y).

## Core structural tables

- `nodes` are point masses (`["id", "posX", "posY", "posZ"]`) with `nodeWeight` (kg), collision flags, fire properties ([[Energy Storage & Fire Simulation]]) and `group` tags for [[Flexbodies & Props Binding]].
- `beams` are spring-damper links (`["id1:", "id2:"]`) with `beamSpring`, `beamDamp`, `beamDeform`, `beamStrength` and damage groups ([[Hydros, Torsionbars & Deformation]]).
- `triangles` are collision faces (`coltris`) and aero faces (`["id1:", "id2:", "id3:"]`). Nodes listed counter-clockwise define the front (green) side. Point the front side outward; swap two nodes to flip a triangle. For aero and flotation triangles and for `thrusters`, see [[Aerodynamics, Buoyancy & Thrusters]].
- `refNodes` are four chassis nodes that set up the vehicle's frame of reference ([[RefNodes & Cameras]]).

<!-- beamgraph:sources:start -->

---

## Sources & verification status

Checked claim by claim on 2026-12-12: 2 contradicted, 5 partly right, 18 confirmed. Anything not listed here has not been checked yet. Full table: [[Verification Ledger]].

**Contradicted**

- $prefix and $suffix passed in slot variables apply automatically inside child parts without explicit references ([official docs](https://documentation.beamng.com/modding/vehicle/intro_jbeam/jbeamsyntax) § Namespace variables ($prefix/$suffix, 0.38)). **Correction:** $prefix/$suffix (0.38+) are only applied to strings written as "$.name"; plain ids are untouched.
- beamSpring / nodeWeight below 1,500,000 is a safe stability limit (game install: 538,528 beams whose two nodes and literal values are in the same part). Measured: Median ratio 666,722; 90th percentile 1,250,000; 99th 2,004,004; 99.9th 3,890,000; maximum 49,545,455. 27,145 official beams (5.0%) exceed 1,500,000.. **Correction:** Not a limit. Official content exceeds it routinely; treat only ratios far above the 99.9th percentile (about 3.9 million) as worth a look.

**Partly right**

- $=include('vehicles/common/engines/...') imports reusable data tables ([official docs](https://documentation.beamng.com/modding/vehicle/intro_jbeam/jbeamsyntax) § include()). **Correction:** $=include() loads CSV/XLSX table data (since 0.34); it is not a way to import other .jbeam parts.
- Exactly one part must declare slotType main and include a controller (vehicleController or dummy) ([official docs](https://documentation.beamng.com/modding/vehicle/intro_jbeam/partslotsystem/) § slotType main). **Correction:** Only one part may be slotType main; the vehicle needs a vehicleController or dummy controller somewhere in the loaded parts (location not mandated).
- Triangles: counter-clockwise winding defines outward normal; also called coltris; used for collision and aero ([official docs](https://documentation.beamng.com/modding/vehicle/sections/triangles/) § Triangles). **Correction:** Counter-clockwise node order defines the front (green) side; expose front side outward.
- Stability rule: keep sqrt(beamSpring/nodeWeight) well below 2000 Hz; beamSpring/nodeWeight < 1,500,000 (game install: content/vehicles/*.zip: 791,292 beams with literal beamSpring and both node weights resolved per vehicle; pressureWheels hubBeamSpring/hubNodeWeight (8 numeric rows)). Measured: 52,807 official beams (6.7%) exceed k/min(nodeWeight) 1.5e6; max 4.95e7. Numeric hub rows: 1.5e6 to 2.5e6 (most wheels use variables). sqrt(k/m) is rad/s, so 1.5e6 is about 195 Hz.. **Correction:** No hard numeric limit: official content routinely exceeds k/m 1.5e6. sqrt(k/m) is an angular frequency in rad/s, not Hz. Keep it qualitative: lower beamSpring/beamDamp or raise nodeWeight if a part jitters. Body text no longer states the rule.
- slots2 header is [name, allowTypes, denyTypes, default, description] (game install: 6,119 slots2 tables). Measured: 6,113 tables use exactly this header; 6 use 'type' as the first column name. 2,084 parts still use the legacy slots table [type, default, description].. **Correction:** Say the first column is normally 'name'; legacy slots tables remain common in official content.

**Confirmed**

- .jbeam uses relaxed JSON: // comments, optional commas ([official docs](https://documentation.beamng.com/modding/vehicle/intro_jbeam/jbeamsyntax) § JBeam Syntax)
- A standalone {key:value} row persists to every row below it in that section until overridden; reset group/breakGroup/etc. at block end ([official docs](https://documentation.beamng.com/modding/vehicle/intro_jbeam/jbeamsyntax) § JBeam Syntax (modifier rows))
- $= expressions use Lua math without math. prefix, e.g. $=clamp($var,0,1), $=case(...) ([official docs](https://documentation.beamng.com/modding/vehicle/intro_jbeam/jbeamsyntax) § Expressions)
- slots2 header is ["name","allowTypes","denyTypes","default","description"] with optional options dict ([official docs](https://documentation.beamng.com/modding/vehicle/sections/slots/slots2/) § Slots2 arguments)
- slots and slots2 can be mixed across different .jbeam files of one vehicle ([official docs](https://documentation.beamng.com/modding/vehicle/sections/slots/slots2/) § Slots2)
- denyTypes outranks allowTypes and is only checked when a part's slotType is a table ([official docs](https://documentation.beamng.com/modding/vehicle/sections/slots/slots2/) § denyTypes)
- nodeMove translates uniformly; nodeOffset mirrors X from centerline (wheels); nodeOffset fails on flexbodies without explicit pos ([official docs](https://documentation.beamng.com/modding/vehicle/sections/slots/slots2/) § nodeMove / nodeOffset)
- Numbered transforms 1-9: lower first, unnumbered=0, same-number order nodeRotate->nodeOffset->nodeMove, child overrides parent, one axis per nodeRotate to avoid gimbal lock ([official docs](https://documentation.beamng.com/modding/vehicle/sections/slots/slots2/) § Transform order)
- nodeWeight is in kg ([official docs](https://documentation.beamng.com/modding/vehicle/sections/nodes/) § nodeWeight)
- refNodes are four chassis nodes establishing the vehicle frame ([official docs](https://documentation.beamng.com/modding/vehicle/sections/refnodes/) § Refnodes)
- Physics solver runs at 2000 Hz ([official docs](https://documentation.beamng.com/beamng_tech/tools/cosimulationeditor/tight_coupling/) § Tight Coupling)
- No zero-length beams (game install: lua/vehicle/jbeam/stage2.lua (beam push to physics checks)). Measured: Loader warns 'zero size beam between nodes' when both nodes share a position, and errors and disables a beam with the same node at both ends. Rule is backed by game code.
- Official .jbeam files are relaxed JSON and cannot be read by a strict JSON parser (game install: content/vehicles/*.zip, all 5,294 .jbeam files). Measured: 5,282 of 5,294 official .jbeam files fail strict JSON parsing; all 5,294 parse with a tolerant parser (comments, optional commas).
- Every JBeam part declares a slotType (game install: all 21,336 parts in content/vehicles). Measured: 0 of 21,336 official parts lack slotType.
- Node ids can be built when the vehicle loads (game install: vehicles/common and trailer/cargo parts). Measured: Official parts define nodes with ids such as "$='seatGeneric1l_'..$seatID" and "$.03", where the game puts a prefix in place of "$." (other parts then refer to them as e.g. log1_03). A static check must accept these shapes.
- Parts may reference nodes defined in other parts, in vehicles/common or in another vehicle folder; {"optional":true} marks beams whose nodes may be absent (game install: lint-vanilla over all 125 vehicle folders). Measured: Checked part by part, the four vehicles sampled first produced 6,822 'missing node' findings. Resolving against the whole vehicle folder plus vehicles/common, honouring optional and dynamic ids, leaves 6 unresolved references in 3 vehicles (e.g. a misspelt 'cg4;' in the ATV roll cage); a further set resolve only against another official vehicle folder.
- Strings written as "$.name" get $prefix and $suffix (game install: lua/common/jbeam/variables.lua). Measured: A value starting with "$." is replaced by the $prefix variable + the rest of the string + the $suffix variable.
- $=include() replaced includeCSV (game install: vehicle JBeam files). Measured: include( occurs 60 times in official JBeam; includeCSV does not occur.

<!-- beamgraph:sources:end -->
