---
type: gameplay
system: lua
file: "*.jbeam (triggers2) & *.interaction.json"
connects_from:
  - "[[JBeam Anatomy & Slots]]"
  - "[[Flexbodies & Props Binding]]"
  - "[[Flowgraph & Missions]]"
connects_to:
  - "[[Vehicle Lua (vlua) & Electrics]]"
  - "[[Mod Migration Guide (v0.37 to v0.40)]]"
  - "[[Bus Routes (buslines.json)]]"
---

# `triggers2` & Interaction Maps (v0.31–v0.40)

<!-- beamgraph:status:start -->
> [!success] Checked: 11 statements, last on 2026-12-12
> 10 confirmed, 1 corrected after the check. 1 of them measured in a game install. Details in [[#Sources & verification status|the list at the end]].
<!-- beamgraph:status:end -->

See also: [[Bus Routes (buslines.json)]] uses level LUA Triggers for bus stops. Those are scene objects, not this vehicle `triggers2` section.

`triggers2` places clickable 3D hot-spots on a vehicle and wires them to action maps in `*.interaction.json` files.

```jsonc
"actionsEnabled": [
  ["id"],
  ["ignition_toggle"]
],
"triggers2": [
  ["id", "idRef:", "idX:", "idY:", "type", "size", "baseRotation", "rotation", "translation", "baseTranslation"],
  ["sw_ignition", "f1r", "f1l", "f2r", "box", {"x": 0.06, "y": 0.06, "z": 0.06}, {"x": 0, "y": 0, "z": 0}, {"x": 0, "y": 0, "z": 0}, {"x": 0, "y": 0, "z": 0}, {"x": 0, "y": 0, "z": 0}, {
    "baseTranslationGlobal": {"x": 0.25, "y": -0.35, "z": 0.55},
    "mesh": "my_car_ignition_switch"
  }]
],
"triggerEventLinks2": [
  ["triggerId:triggers2", "triggerInput", "inputAction"],
  ["sw_ignition", "action0", "ignition_toggle"]
]
```

- Global placement: the positional `baseTranslation` is relative to `idRef:`. To place the trigger at exact Blender/JBeam coordinates, pass `"baseTranslationGlobal"` (or `baseTranslationGlobalElastic` / `baseTranslationGlobalRigid`) in the options dictionary.
- Mesh triggers (`"mesh"`, v0.40): the wireframe box is hidden and the named flexbody/prop is highlighted on hover. The box stays in place as the hitbox.
- Rotation: `triggers2` `baseRotation` uses intrinsic Euler `-X -Z -Y` (pivot at the box corner), while `props` `baseRotation` uses `-X -Z +Y`. `baseRotationGlobal` (on `props`) uses intrinsic Euler `+Y +Z +X`.
- `triggerInput`: `action0` = LMB, `action1` = Shift+LMB, `action2` = MMB.
- Action `ctx` values in `*.interaction.json`: `"vlua"` (active vehicle), `"tlua"` (GELUA), `"bvlua"` (all vehicles), `"elua"` (async GELUA).

<!-- beamgraph:sources:start -->

---

## Sources & verification status

Checked claim by claim on 2026-12-12: 1 partly right, 10 confirmed. Anything not listed here has not been checked yet. Full table: [[Verification Ledger]].

**Partly right**

- baseRotation uses intrinsic Euler -X -Z -Y ([official docs](https://documentation.beamng.com/modding/vehicle/sections/triggers/triggers2/) § baseRotation). **Correction:** Specify: triggers2 baseRotation = -X -Z -Y; props baseRotation = -X -Z +Y.

**Confirmed**

- triggers2 header is [id, idRef:, idX:, idY:, type, size, baseRotation, rotation, translation, baseTranslation] with optional trailing options dict ([official docs](https://documentation.beamng.com/modding/vehicle/sections/triggers/triggers2/))
- triggers2 introduced in v0.31 ([official docs](https://documentation.beamng.com/modding/vehicle/sections/triggers/triggers2/))
- baseTranslation is relative to idRef; use baseTranslationGlobal / baseTranslationGlobalElastic / baseTranslationGlobalRigid for absolute JBeam coords ([official docs](https://documentation.beamng.com/modding/vehicle/sections/triggers/triggers2/) § Optional keys)
- v0.40 mesh triggers: "mesh" option hides the box and highlights named mesh while box remains the hitbox ([official docs](https://documentation.beamng.com/modding/vehicle/sections/triggers/triggers2/) § Optional keys)
- baseRotationGlobal (on props) uses intrinsic Euler +Y +Z +X ([official docs](https://documentation.beamng.com/modding/vehicle/sections/props/))
- triggerEventLinks2 header [triggerId:triggers2, triggerInput, inputAction]; action0=LMB, action1=Shift+LMB, action2=MMB ([official docs](https://documentation.beamng.com/modding/vehicle/sections/triggers/triggers2/) § triggerEventLinks2)
- actionsEnabled section (["id"] header + action IDs) enables interaction actions ([official docs](https://documentation.beamng.com/modding/vehicle/sections/triggers/triggers2/) § actionsEnabled)
- *.interaction.json action maps live with the vehicle and define actions ([official docs](https://documentation.beamng.com/modding/input/interaction-maps/))
- Action ctx values: vlua (active vehicle), tlua (GELUA), bvlua (all vehicles), elua (async GELUA) ([official docs](https://documentation.beamng.com/modding/input/actions/) § Writing Action Code)
- triggers2, triggerEventLinks2, actionsEnabled sections and *.interaction.json files exist in official vehicles (game install: content/vehicles). Measured: triggers2 in 909 parts, triggerEventLinks2 in 910, actionsEnabled in 825; 35 .interaction.json files.

<!-- beamgraph:sources:end -->
