---
type: reference
system: jbeam
file: "*.jbeam (components)"
connects_from:
  - "[[JBeam Anatomy & Slots]]"
  - "[[Tuning Variables & Part Information]]"
connects_to:
  - "[[Flexbodies & Props Binding]]"
  - "[[Vehicle Lua (vlua) & Electrics]]"
  - "[[RefNodes & Cameras]]"
  - "[[Pressure Wheels & Hubs]]"
---

# JBeam components (cross-part data)

<!-- beamgraph:status:start -->
> [!success] Checked: 9 statements, last on 2026-12-19
> 7 confirmed, 2 corrected after the check. Details in [[#Sources & verification status|the list at the end]].
<!-- beamgraph:status:end -->

`components` is a generic key-value store written in JSON dictionary syntax. It extends or overwrites JBeam data, and its main job is to keep parts that the player picks independently compatible with each other. The docs list it as supported from game version 0.32.

## Reading a component

You read components inside expressions with `$components`. Dots reach nested keys:

- `"$= $components.cameras.MyDefault"`
- `$components.parentComponent.childComponent`

## Extending and overriding

A later part can add keys to a component that an earlier part defined, or overwrite existing ones. Keys it does not mention stay as they were. In the docs example the main part defines `wheels.FL` with a `diameter`. A sub-part then changes `FL.diameter`, adds a new key next to it and adds a whole `wheels.RR` entry.

```jsonc
// main part
"components": {
  "rimData": {"FL": {"width": 0.20}, "FR": {"width": 0.20}}
}

// sub-part chosen later
"components": {
  "rimData": {"FL": {"width": 0.24}, "RL": {"width": 0.26}}
}
// result: FL.width 0.24, FR.width 0.20, RL.width 0.26
```

## Where components can go

- As a value in a table, for example a node coordinate.
- As a modifier value: `{"collision": "$= $components.collisionEnabled"}`.
- As a whole table row, for example a full node row stored in a component and placed in `nodes`.
- Inside another component that is used as a table row.

## Expressions

Components work in arithmetic, such as `"$= $components.posZ + 0.20"` or a nested `pos.X` times 2. The docs say vec3, quat and `concat` operations also work on nested components. The page only shows a `concat` example.

## Electrics inside components

A component can hold an `electrics` block with `customValues` and `smoothers`. The game reads it like a normal electrics section. Because components merge deeply, a different part can add custom values or smoothers this way. See [[Vehicle Lua (vlua) & Electrics]] for what electrics values are.

## Official patterns from the docs

- Frame end nodes. Each frame variant of the semi truck stores its own end node names in a component called `frontFrameEndNodes` (keys like `lastTopRight`). The dump upfit's beams read them with `$=$components.frontFrameEndNodes.lastTopRight`, so the same upfit attaches to whichever frame is fitted.
- Dually offsets. The wheel stores `offsetInner` and `offsetOuter` in a component, and the tire flexbody position reads them (see [[Flexbodies & Props Binding]] and [[Pressure Wheels & Hubs]]). The docs' wheel example names the component `dualyOffsets_R`, while their tire example reads `dualyOffsets_RR`. That mismatch is in the docs.
- Driveshaft variants. The Gavril T-Series driveshaft depends on the frame, the rear axle position and the transmission position. Its props take mesh names from components, and each prop has a `disable` expression that tests something like `$components.driveshaft_R_tridem.enable == nil`. The parts that need a given variant set `"enable": true` in that component, so only the matching prop stays visible.

<!-- beamgraph:sources:start -->

---

## Sources & verification status

Checked claim by claim on 2026-12-19: 2 partly right, 7 confirmed. Anything not listed here has not been checked yet. Full table: [[Verification Ledger]].

**Partly right**

- Components work in arithmetic; vec3, quat and concat are said to work, only concat is shown. ([official docs](https://documentation.beamng.com/modding/vehicle/sections/components/) § Expressions). **Correction:** Report implied vec3/quat examples; page only states support and shows concat.
- Wheel stores dually offsets that the tire flexbody reads; docs name it dualyOffsets_R in one place and dualyOffsets_RR in the other. ([official docs](https://documentation.beamng.com/modding/vehicle/sections/components/) § Basic examples). **Correction:** Report did not mention the R/RR name mismatch on the page.

**Confirmed**

- components is a key-value store in JSON dict syntax that extends or overwrites JBeam data, for compatibility of independently chosen parts; supported from 0.32. ([official docs](https://documentation.beamng.com/modding/vehicle/sections/components/) § Components)
- Components are read in expressions as $components.<name>, dots for nested keys. ([official docs](https://documentation.beamng.com/modding/vehicle/sections/components/) § Usage; Expressions)
- A later part can add or overwrite component keys; unmentioned keys are kept (FL.diameter changed, RR added). ([official docs](https://documentation.beamng.com/modding/vehicle/sections/components/) § Extending and overriding)
- Components can be used as table values, modifier values, whole table rows and inside other row components. ([official docs](https://documentation.beamng.com/modding/vehicle/sections/components/) § Scope)
- A component can carry an electrics block (customValues, smoothers) read as a normal electrics section, mergeable from other parts. ([official docs](https://documentation.beamng.com/modding/vehicle/sections/components/) § Electrics section)
- Semi frame variants store end node names in frontFrameEndNodes; the dump upfit beams read them. ([official docs](https://documentation.beamng.com/modding/vehicle/sections/components/) § Basic examples)
- T-Series driveshaft props take mesh names from components and use disable expressions testing .enable == nil; other parts set enable true. ([official docs](https://documentation.beamng.com/modding/vehicle/sections/components/) § Advanced example)

<!-- beamgraph:sources:end -->
