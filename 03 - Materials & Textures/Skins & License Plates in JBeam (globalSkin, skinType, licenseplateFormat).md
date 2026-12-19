---
type: reference
system: materials
file: "*.jbeam (globalSkin / skinName / licenseplateFormat) / skin.materials.json"
connects_from:
  - "[[Skins, Dynamic Decals & License Plates]]"
  - "[[JBeam Anatomy & Slots]]"
connects_to:
  - "[[GlowMaps & Vehicle Lighting]]"
  - "[[Hydros, Torsionbars & Deformation]]"
  - "[[Flexbodies & Props Binding]]"
---

# Skins & license plates in JBeam

<!-- beamgraph:status:start -->
> [!success] Checked: 17 statements, last on 2026-12-19
> 16 confirmed, 1 corrected after the check. 5 of them measured in a game install. Details in [[#Sources & verification status|the list at the end]].
<!-- beamgraph:status:end -->

A skin is a part that swaps certain materials for others while it is equipped. Liveries, paint designs and interior colours all work this way. The texture and material side (UV1, palette maps, Skia plate templates) is in [[Skins, Dynamic Decals & License Plates]].

## Priority rules

Skins rank below glowMaps. To reskin a material that a glowMap drives, replace all 3 output materials of that glowMap (see [[GlowMaps & Vehicle Lighting]]).

Skins also rank below deformGroups, so the damaged variant of a material needs its own skin version too (see [[Hydros, Torsionbars & Deformation]]).

## `globalSkin` and `skinName`

Both are global modifiers set in the root of the skin part, and both take the skin name as a string. They do the same thing. The only difference the docs give is that some systems leave `skinName` out when they dump data to the console. The convention is `globalSkin` for skins that change the main exterior paint and `skinName` for everything else.

## Material naming: three-part `mapTo`

A skin material's `mapTo` has three parts joined by dots:

```
<mapTo of the material being replaced>.<material slot>.<skin name>
```

The docs' example is `pickup.skin.ambulance`. Skin materials usually sit in a separate file called `skin.materials.json`.

The material slot comes from the part's `slotType`:

| `slotType` | Material slot |
| :--- | :--- |
| contains `skin_` (for example `skin_lights`) | the `slotType` itself |
| `paint_design` | `skin` |
| any, with a `skinType` key set | the `skinType` value |

`skinType` matters when `slotType` is a table, because a table cannot be a material slot. The docs' example gives a part the slot types `skin_nine_van` and `skin_nine_pickup`, sets `skinType` to `skin_body` and `skinName` to `van_a`, and so uses the material `nine_main.skin_body.van_a`.

```jsonc
"myvan_skin_stripes": {
  "information": {"authors": "Your Name", "name": "Stripes Livery", "value": 300},
  "slotType": "paint_design",
  "globalSkin": "stripes"
}
// skin.materials.json then defines a material whose mapTo is "myvan.skin.stripes"
```

In game 0.41.0.0 the Covet follows this pattern. Its 14 paint skins in `covet.jbeam` use `"slotType": "paint_design"` with a `globalSkin` value each, and `vehicles/covet/skin.materials.json` has a matching `covet.skin.<name>` material for each of the 14.

For a light skin (`slotType` `skin_lights`, `globalSkin` `lights_alt`), the docs replace four materials: `etki_lights`, `etki_lights_dmg`, `etki_lights_on` and `etki_lights_on_intense`, each with the suffix `.skin_lights.lights_alt`.

## Dynamic Textures

Dynamic Textures is the auxiliary skin behind the career livery editor. It is a part with `"slotType": "paint_design"`, `"globalSkin": "dynamicTextures"` and `"isAuxiliary": true` in its information block.

- `dynDecalMaterials` is an optional table of the materials it affects. Without it, the material named after the vehicle is used.
- It only works with slotType `paint_design` and does not work with `skinType`.

The Covet's version is `vehicles/covet/dynamicDecals/main.jbeam` in game 0.41.0.0.

## License plate modifiers

Both keys are global modifiers in the part root.

| Key | Default | Condition |
| :--- | :--- | :--- |
| `licenseplate_path` | `vehicles/common/licenseplates/default/licensePlate-default.json` | Only works when the part's slotType contains `licenseplate_design`. The common slot is `licenseplate_design_2_1` |
| `licenseplateFormat` | `30-15` | Picks a format from that JSON |

The official formats are `30-15` (US) and `52-11` (EU). Custom formats must be defined in the JSON. US plate parts usually leave `licenseplateFormat` out, and EU parts set `52-11`. The default only applies when the slotType contains `_licenseplate`, and because of part loading order you sometimes have to write `30-15` explicitly.

## Plate meshes

| Plate | Mesh | File (game 0.41.0.0) |
| :--- | :--- | :--- |
| US | `licenseplate` | `vehicles/common/licenseplate.dae` |
| EU | `licenseplate-52-11` and variants | `vehicles/common/licenseplates/driver_training/licenseplate-52-11.dae` |

The docs say the US mesh is in `empty.dae` in the root of the common folder. In game 0.41.0.0 there is no `empty.dae` in `common.zip`, and the `licenseplate` mesh is in `vehicles/common/licenseplate.dae`.

EU variants differ in curve. The suffix is the radius in metres, so smaller means more curved: `-r4`, `-r2`, `-r1_5`, `-r1`, `-r0_5`, `-r0_3`, plus `-b45`, which is bent in the middle. The docs list those 7 next to the straight plate. The 0.41.0.0 file also has a `-r0_2` variant.

If no variant fits the bumper, edit one and keep its material and UV map unchanged.

## Placing a plate

Add the plate mesh as a flexbody in the group of the bumper (or whatever part it hangs on), then place it with `pos` and turn it with `rot`. Rear plates are rotated 180 degrees on Z. EU plates may need different positions from US ones. See [[Flexbodies & Props Binding]].

```jsonc
"flexbodies": [
  ["mesh", "[group]:", "nonFlexMaterials"],
  ["licenseplate-52-11-r2", ["myvan_bumper_R"], [], {"pos": {"x": 0, "y": 2.31, "z": 0.48}, "rot": {"x": 0, "y": 0, "z": 180}, "scale": {"x": 1, "y": 1, "z": 1}}]
]
```

<!-- beamgraph:sources:start -->

---

## Sources & verification status

Checked claim by claim on 2026-12-19: 1 partly right, 16 confirmed. Anything not listed here has not been checked yet. Full table: [[Verification Ledger]].

**Partly right**

- US plate mesh licenseplate is in vehicles/common/licenseplate.dae; the docs' empty.dae does not exist. (game install: content/vehicles/common.zip!vehicles/common/licenseplate.dae). Measured: No empty.dae in common.zip; licenseplate.dae holds the licenseplate mesh (game 0.41.0.0).. **Correction:** Docs/report say the mesh is in empty.dae at the common root; in 0.41.0.0 it is vehicles/common/licenseplate.dae.

**Confirmed**

- Skins swap materials while equipped; they rank below glowMaps (replace all 3 outputs) and deformGroups (replace damaged variant). ([official docs](https://documentation.beamng.com/modding/vehicle/sections/skins/) § Skins)
- globalSkin and skinName are interchangeable; some systems omit skinName in console dumps; globalSkin for main exterior paint by convention. ([official docs](https://documentation.beamng.com/modding/vehicle/sections/skins/) § Global modifiers)
- Skin mapTo is <original mapTo>.<material slot>.<skin name>, e.g. pickup.skin.ambulance, usually in skin.materials.json. ([official docs](https://documentation.beamng.com/modding/vehicle/sections/skins/) § Material syntax)
- Material slot: slotType containing skin_ is the slot; paint_design gives skin; skinType overrides, needed when slotType is a table. ([official docs](https://documentation.beamng.com/modding/vehicle/sections/skins/) § Material syntax)
- Docs skinType example: slotType table skin_nine_van/skin_nine_pickup, skinType skin_body, skinName van_a uses nine_main.skin_body.van_a. ([official docs](https://documentation.beamng.com/modding/vehicle/sections/skins/) § Advanced examples)
- Covet's 14 paint skins in covet.jbeam use slotType paint_design with globalSkin, and skin.materials.json has 14 matching covet.skin.<name> materials. (game install: content/vehicles/covet.zip!vehicles/covet/covet.jbeam; content/vehicles/covet.zip!vehicles/covet/skin.materials.json). Measured: 14 globalSkin values (zxi, gtz, ... police) and 14 covet.skin.* mapTo values match (game 0.41.0.0).
- Light skin example replaces etki_lights, _dmg, _on and _on_intense with suffix .skin_lights.lights_alt. ([official docs](https://documentation.beamng.com/modding/vehicle/sections/skins/) § Advanced examples)
- Dynamic Textures: auxiliary skin, slotType paint_design, globalSkin dynamicTextures; dynDecalMaterials optional (default material named after vehicle); not compatible with skinType. ([official docs](https://documentation.beamng.com/modding/vehicle/sections/skins/) § Dynamic Textures)
- Covet's Dynamic Textures part is dynamicDecals/main.jbeam with paint_design, dynamicTextures and isAuxiliary. (game install: content/vehicles/covet.zip!vehicles/covet/dynamicDecals/main.jbeam). Measured: slotType paint_design, globalSkin dynamicTextures, isAuxiliary present (game 0.41.0.0).
- licenseplate_path defaults to vehicles/common/licenseplates/default/licensePlate-default.json and only works if slotType contains licenseplate_design. ([official docs](https://documentation.beamng.com/modding/vehicle/sections/licenseplates/) § Global modifiers)
- licenseplateFormat defaults to 30-15; official 30-15 (US) and 52-11 (EU); default only applies with _licenseplate in slotType, so 30-15 is sometimes set explicitly. ([official docs](https://documentation.beamng.com/modding/vehicle/sections/licenseplates/) § Global modifiers)
- EU plates are in vehicles/common/licenseplates/driver_training/licenseplate-52-11.dae. (game install: content/vehicles/common.zip!vehicles/common/licenseplates/driver_training/licenseplate-52-11.dae). Measured: File present at this path (game 0.41.0.0).
- Docs list straight plus r4, r2, r1_5, r1, r0_5, r0_3 (radius m) and b45 (bent). ([official docs](https://documentation.beamng.com/modding/vehicle/sections/licenseplates/) § License plate models)
- The 0.41 EU plate file also contains a licenseplate-52-11-r0_2 variant. (game install: content/vehicles/common.zip!vehicles/common/licenseplates/driver_training/licenseplate-52-11.dae). Measured: Node ids include licenseplate-52-11-r0_2 besides the documented ones (game 0.41.0.0).
- Custom plate variants work if material and UV map stay unchanged. ([official docs](https://documentation.beamng.com/modding/vehicle/sections/licenseplates/) § License plate models)
- Plate mesh goes in as a flexbody in the bumper's group, placed with pos, rear plates rotated 180 on Z. ([official docs](https://documentation.beamng.com/modding/vehicle/sections/licenseplates/) § Examples)

<!-- beamgraph:sources:end -->
