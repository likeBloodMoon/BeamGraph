---
type: physics-system
system: jbeam
file: "*.jbeam (hydros / torsionbars / beams)"
connects_from:
  - "[[JBeam Anatomy & Slots]]"
  - "[[Vehicle Lua (vlua) & Electrics]]"
connects_to:
  - "[[Powertrain Architecture]]"
  - "[[GlowMaps & Vehicle Lighting]]"
  - "[[Flexbodies & Props Binding]]"
  - "[[Performance & Optimization Checklist]]"
---

# Hydros, Torsionbars & Deformation

<!-- beamgraph:status:start -->
> [!success] Checked: 16 statements, last on 2026-12-12
> 12 confirmed, 4 corrected after the check. 2 of them measured in a game install. Details in [[#Sources & verification status|the list at the end]].
<!-- beamgraph:status:end -->

Actuated elements (`hydros`, `torsionHydros`), rotational springs (`torsionbars`) and damage groups (`breakGroup`, `deformGroup`) control steering, suspension articulation and what comes off in a crash.

## `hydros` and `torsionHydros`

### `hydros` (beams with variable length)

```jsonc
"hydros": [
  ["id1:", "id2:"],
  {"beamSpring": 10001000, "beamDamp": 50, "beamDeform": 85000, "beamStrength": 150000},
  ["fh6r", "st2r", {
    "factor": -0.18,
    "steeringWheelLock": 450,
    "inRate": 5, "outRate": 5,
    "inputSource": "steering"
  }]
]
```

`factor` sets a proportional extension or contraction (a negative value flips the direction) and overrides `inLimit`/`outLimit`.

### `torsionHydros` (4-node levers with variable angle)

- Nodes: `id1:` (lever 1), `id2:`/`id3:` (rotation axis), `id4:` (lever 2).
- Limits (`factor`, `inLimit`, `outLimit`) are in radians. Speeds (`inRate`, `outRate`, `autoCenterRate`) are in `rad/s`.
- Input mapping: `inputSource` (default `"steering"`), `inputCenter`, `inputInLimit`, `inputOutLimit`.

## `torsionbars`

```jsonc
"torsionbars": [
  ["id1:", "id2:", "id3:", "id4:"],
  {"spring": 10000000, "damp": 100, "deform": 25000, "strength": 100000},
  ["fh3r", "fax2r", "fax1r", "fax3r"]
]
```

- Keep the angle between the levers and the axis through `id2:` and `id3:` as close to `90°` as you can. Acute angles make the JBeam less stable.
- For a one-sided rotational bump stop (anisotropic support stop), set `spring`/`damp` to `0`, add `precompressionAngle` (rad), and give `spring2`/`damp2`.
- Set `"optional": true` when any of the 4 nodes are in a removable slot part.

## `breakGroup` support matrix

| JBeam element | Broken by `breakGroup`? | Triggers `breakGroup`? | Supports `breakGroupType: 1`? |
| :--- | :---: | :---: | :---: |
| Beams / Hydros / Couplers | Yes | Yes | Yes |
| Advanced Couplers | Yes | No | No |
| Torsionbars / Torsion Hydros | No* | Yes | Yes *(Type 1 = no breakGroup)* |
| Rails | No* | No | No |
| Slidenodes | No | No | No |
| Triangles / Quads | Yes | No | No |
| Flexbodies | No | No | No |
| Props | Yes *(turns invisible)* | No | No |

- `breakGroupType: 0` (default): the element both triggers the group and is broken by it.
- `breakGroupType: 1`: the element is broken by the group but never triggers it. Use this for support beams between parts.
- \*Workaround for torsionbars, torsionHydros and rails: a `breakGroup` does not break them directly. According to the docs, they break when a breakable beam between two of their consecutive nodes breaks. Slidenodes have no such workaround. A community/vault technique (the exact recipe is not in the official docs) is to add a dummy beam with zero spring and zero damp (`"breakGroupType": 1`, `"disableMeshBreaking": true`, `"disableTriangleBreaking": true`) between two consecutive nodes, in the same `breakGroup`.

## `deformGroup` and `deformationTriggerRatio`

A `deformGroup` fires when its tagged beams break or deform past `deformationTriggerRatio`. Use it to shatter glass, switch off broken [[GlowMaps & Vehicle Lighting]] bulbs, and make radiators and air tanks leak.

`deformationTriggerRatio` is evaluated all the time and costs CPU. Reset it with `{"deformGroup": "", "deformationTriggerRatio": ""}` right after the target beams ([[Performance & Optimization Checklist]]).

<!-- beamgraph:sources:start -->

---

## Sources & verification status

Checked claim by claim on 2026-12-12: 4 partly right, 12 confirmed. Anything not listed here has not been checked yet. Full table: [[Verification Ledger]].

**Partly right**

- hydros factor sets proportional extension; negative flips; overrides inLimit/outLimit/inputFactor ([official docs](https://documentation.beamng.com/modding/vehicle/sections/hydros/) § factor). **Correction:** Remove inputFactor from the override list.
- breakGroup support matrix (beams/hydros/couplers yes/yes/yes; advanced couplers yes/no/no; torsionbars no*/yes/yes; rails no*/no/no; triangles yes/no/no; flexbodies no; props yes-invisible/no/no) ([official docs](https://documentation.beamng.com/modding/vehicle/sections/beams/) § breakGroup support table). **Correction:** Split Rails (No*) and Slidenodes (No, no workaround) into separate rows.
- Workaround: zero-spring/zero-damp dummy beam (breakGroupType 1, disableMeshBreaking, disableTriangleBreaking) between two consecutive nodes in the breakGroup breaks torsionbars/torsionHydros/rails ([official docs](https://documentation.beamng.com/modding/vehicle/sections/beams/) § breakGroup table footnote). **Correction:** State the documented mechanism; label the specific dummy-beam recipe as a community/vault technique.
- Leaving deformationTriggerRatio set at the end of a beams table is an error (game install: beams tables). Measured: 116 official parts end their beams table with deformationTriggerRatio still set.. **Correction:** Treat as a performance warning, not an error.

**Confirmed**

- steeringWheelLock (e.g. 450) on steering hydros ([official docs](https://documentation.beamng.com/modding/vehicle/sections/hydros/) § steeringWheelLock)
- torsionHydros nodes id1 lever, id2/id3 axis, id4 lever; limits in rad, rates in rad/s; inputSource default steering; inputCenter/inputInLimit/inputOutLimit ([official docs](https://documentation.beamng.com/modding/vehicle/sections/torsionhydros/) § Torsion Hydros)
- torsionbars: id1-id4, spring/damp/deform/strength ([official docs](https://documentation.beamng.com/modding/vehicle/sections/torsionbars/) § Torsionbars)
- Keep torsionbar lever angle close to 90 deg ([official docs](https://documentation.beamng.com/modding/vehicle/sections/torsionbars/) § Torsionbars)
- Anisotropic stop: spring/damp 0 + precompressionAngle + spring2/damp2 ([official docs](https://documentation.beamng.com/modding/vehicle/sections/torsionbars/) § spring2/damp2)
- optional:true when torsionbar nodes live in a removable part ([official docs](https://documentation.beamng.com/modding/vehicle/sections/torsionbars/) § optional)
- breakGroupType 0 = triggers and is broken; 1 = broken by group but never triggers ([official docs](https://documentation.beamng.com/modding/vehicle/sections/beams/) § breakGroupType)
- Torsionbar breakGroupType 1 = same as no breakGroup ([official docs](https://documentation.beamng.com/modding/vehicle/sections/torsionbars/) § breakGroupType)
- deformGroup fires on break or when deformation passes deformationTriggerRatio ([official docs](https://documentation.beamng.com/modding/vehicle/sections/flexbodies/) § deformGroup)
- deformationTriggerRatio is CPU-expensive; reset it after target beams ([official docs](https://documentation.beamng.com/modding/vehicle/sections/beams/) § deformationTriggerRatio)
- disableMeshBreaking / disableTriangleBreaking flags ([official docs](https://documentation.beamng.com/modding/vehicle/sections/beams/) § Optional)
- breakGroupType values 0 and 1 (game install: beams tables). Measured: breakGroupType 0 on 49,080 beams, 1 on 9,320, empty string on 151.

<!-- beamgraph:sources:end -->
