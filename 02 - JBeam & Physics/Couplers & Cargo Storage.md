---
type: physics-system
system: jbeam
file: "*.jbeam (nodes couplers & cargoStorage)"
connects_from:
  - "[[JBeam Anatomy & Slots]]"
  - "[[Vehicle Lua (vlua) & Electrics]]"
connects_to:
  - "[[Occupant Slots & Split-Screen]]"
  - "[[Hydros, Torsionbars & Deformation]]"
---

# Couplers & Cargo Storage

<!-- beamgraph:status:start -->
> [!success] Checked: 13 statements, last on 2026-12-12
> 10 confirmed, 3 corrected after the check. 2 of them measured in a game install. Details in [[#Sources & verification status|the list at the end]].
<!-- beamgraph:status:end -->

Couplers weld or latch two nodes together, either between a vehicle and a trailer or between body panels. `cargoStorage` scales node weights and beam properties at runtime for Career Mode deliveries and for vehicle occupants.

## Node couplers (`couplerTag`, `couplerLock`, `couplerWeld`)

To connect a tow vehicle to a trailer, put the coupler node on the tow hitch and the tag node on the trailer receiver. The example below shows the same keys on a different job, a welded hood latch on a body panel:

```jsonc
"nodes": [
  ["id", "posX", "posY", "posZ"],
  ["hd4l4", 1.15, -1.26, 1.20, {
    "couplerTag": "hood_side_latch_L",
    "breakGroup": "hood_side_latch_L",
    "couplerStrength": 12000,
    "couplerRadius": 0.01,
    "couplerStartRadius": 0.01,
    "couplerWeld": true
  }]
]
```

| Flag | Manual detach | Reconnectable | `L` key and auto-coupling | Typical use |
| :--- | :--- | :--- | :--- | :--- |
| *(None)* | Allowed | Yes | Enabled | Tow hitches and fifth wheels |
| `couplerLock: true` | Requires `forceLocked = true` | Yes | Disabled (`L` key) / included in discovery | Dump truck tailgates and latches |
| `couplerWeld: true` | Requires `forceWelded = true` | Direct API call only | Disabled and excluded | Panel joints within one vehicle |

From Lua, call `beamstate.toggleCouplers(_nodetag, forceLocked, forceWelded, forceAutoCoupling)` (an empty tag means all couplers), `beamstate.attachCouplers(_nodetag)` or `beamstate.detachCouplers(_nodetag, forceLocked, forceWelded)`.

## Cargo storage (`cargoStorage`)

`cargoStorage` is supported since `v0.31`. A part that players can buy for Career Mode deliveries should have `"cargo_load_"` in its internal JBeam part key, so that it shows up in the right shop purchase category. `"passenger"` cargo cannot share a container with freight types.

| `cargoTypes` | Capacity unit | Density and weight rules |
| :--- | :--- | :--- |
| `"parcel"` | Slots (a power of 2 is recommended) | `1 kg/L`, packages `1–300 L` (`× 0.9–1.1`) |
| `"fluid"` | Liters | Gasoline `0.75`, diesel `0.83`, water `1.0`, hazardous `1.25 kg/L` |
| `"dryBulk"` | Liters | Soil `1.3`, sand `1.6`, gravel `1.8 kg/L` |
| `"passenger"` | Max kg (`150` typical); standalone only | `49–119 L` (`89 L` default = `89 kg`); `groupId` must be `[seatId]Occupant` |

Bind container nodes with `"cargoGroup"` together with `$volume` and `$density`.

## Common pitfalls

- The trailer coupler does not release on the `L` key: `couplerLock` or `couplerWeld` is set. Remove both flags on standard tow hitches.
- A delivery part is missing from its Career shop category: the internal JBeam part key lacks `"cargo_load_"`, or `"passenger"` is mixed with freight types in the same `cargoTypes` array.

<!-- beamgraph:sources:start -->

---

## Sources & verification status

Checked claim by claim on 2026-12-12: 1 contradicted, 2 partly right, 10 confirmed. Anything not listed here has not been checked yet. Full table: [[Verification Ledger]].

**Contradicted**

- A JBeam section named 'couplers' exists (game install: all 21,336 parts). Measured: No official part has a section named couplers; coupling is declared through node properties and controllers (advancedCouplerControl is listed in 686 parts).. **Correction:** Describe couplers as node properties plus a controller, not as a section.

**Partly right**

- Lua: beamstate.toggleCouplers(), attachCouplers(_nodetag), detachCouplers(_nodetag, forceLocked, forceWelded) ([official docs](https://documentation.beamng.com/modding/vehicle/sections/nodes/couplers/) § Lua functions). **Correction:** Give full toggleCouplers signature.
- Career delivery parts MUST include cargo_load_ in part key ([official docs](https://documentation.beamng.com/modding/vehicle/sections/cargostorage/) § Career). **Correction:** Use 'should'; it controls the shop purchase category.

**Confirmed**

- Coupler node on tow hitch (couplerTag), tag node on trailer (tag) ([official docs](https://documentation.beamng.com/modding/vehicle/sections/nodes/couplers/) § Coupler System)
- couplerStrength / couplerRadius / couplerStartRadius ([official docs](https://documentation.beamng.com/modding/vehicle/sections/nodes/couplers/) § Properties)
- couplerLock: manual detach needs forceLocked, reconnectable, no L key, included in discovery ([official docs](https://documentation.beamng.com/modding/vehicle/sections/nodes/couplers/) § couplerLock/couplerWeld)
- couplerWeld: needs forceWelded, reattach only via direct API, excluded from discovery ([official docs](https://documentation.beamng.com/modding/vehicle/sections/nodes/couplers/) § couplerLock/couplerWeld)
- cargoStorage supported since v0.31 ([official docs](https://documentation.beamng.com/modding/vehicle/sections/cargostorage/) § Cargo Storage)
- passenger cargo cannot share a container with freight types ([official docs](https://documentation.beamng.com/modding/vehicle/sections/cargostorage/) § cargoTypes)
- Cargo densities and parcel rules (power of 2 slots, 1-300 L x 0.9-1.1, 1 kg/L) ([official docs](https://documentation.beamng.com/modding/vehicle/sections/cargostorage/) § cargoTypes)
- passenger: capacity 150 kg typical, 49-119 L, 89 default = 89 kg, groupId [seatId]Occupant ([official docs](https://documentation.beamng.com/modding/vehicle/sections/cargostorage/) § passenger)
- Bind container nodes via cargoGroup with $volume and $density ([official docs](https://documentation.beamng.com/modding/vehicle/sections/nodes/) § cargoGroup / nodeWeightFunction)
- Coupler properties and cargo_load_ naming (game install: vehicle JBeam files). Measured: couplerTag 1,279 uses, couplerStrength 1,353, couplerLock 490, couplerWeld 830; cargo_load_ appears 3,330 times in part and slot names.

<!-- beamgraph:sources:end -->
