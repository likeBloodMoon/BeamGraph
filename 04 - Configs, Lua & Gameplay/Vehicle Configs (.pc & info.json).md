---
type: file-format
system: configs
file: "*.pc & info_*.json"
connects_from:
  - "[[Mod Folder Anatomy & VFS]]"
  - "[[JBeam Anatomy & Slots]]"
connects_to:
  - "[[main.materials.json (PBR 1.5)]]"
  - "[[Hotkeys & Debug Overlays]]"
---

# Vehicle Configs (`.pc` & `info.json`)

<!-- beamgraph:status:start -->
> [!success] Checked: 12 statements, last on 2026-12-19
> 5 confirmed, 7 corrected after the check. 4 of them measured in a game install. Details in [[#Sources & verification status|the list at the end]].
<!-- beamgraph:status:end -->

Each trim you can pick in BeamNG's Vehicle Selector is made of three files in `/vehicles/<vehiclename>/`: a `.pc` configuration file, an `info_<configname>.json` card, and a thumbnail image (`.jpg` or `.png`).

## Format 2 `.pc` file (`sport.pc`)

Save it from the Parts Configurator (`Ctrl + W` -> *Save & Load*):

```json
{
  "format": 2,
  "model": "my_car",
  "parts": {
    "my_car_body": "my_car_body",
    "my_car_hood": "my_car_hood_carbon",
    "my_car_engine": "my_car_engine_i4_turbo"
  },
  "vars": {
    "$tirepressure_F": 30,
    "$tirepressure_R": 30
  },
  "paints": [
    {
      "baseColor": [0.75, 0.08, 0.08, 1.0],
      "metallic": 0.8,
      "roughness": 0.15,
      "clearcoat": 1.0,
      "clearcoatRoughness": 0.05
    }
  ]
}
```

- `parts` maps every `slotType` or `slots2` `name` ([[JBeam Anatomy & Slots]]) to the active part key.
- A slot that `parts` leaves out does not take the part the default config chose. It takes that slot's own default from the JBeam `slots`/`slots2` row. Tested in game 0.41.0.0: a Covet `.pc` with an empty `parts` map spawned with 17 slots different from the default config `DXi_M` (a 4-speed gearbox instead of the 5-speed, steel wheels instead of alloys, other bumpers). So to make "the default config with one change", copy the whole `parts` map and `vars` of the default `.pc` (named by `default_pc` in `info.json`), then change the one entry. `python scripts/beamgraph.py query <model> config` prints the default config's parts.
- `vars` overrides tuning `$variables` (tire pressures, gear ratios, alignment, fuel). A value must use the unit and fall inside the range that the vehicle's `variables` section gives for it. `$tirepressure_F`/`_R` are psi by convention: they feed `pressurePSI`, and official configs set values such as 26 (the BeamGraph kart uses 24, range 12 to 36). Writing pascals here (for example 210000) gives an absurd or clamped pressure.
- `paints` holds up to 3 RGBA + PBR paint definitions, multiplied onto the `R`/`G`/`B` channels of `colorPaletteMap` in [[main.materials.json (PBR 1.5)]]. The alpha channel is a legacy chrominess value that PBR does not use; keep it at `1`.
- `licenseName` is also written to saved configs. For mod configs, the docs say to remove `paints` and `licenseName` and to set default paints in the info file with `defaultPaintName1` to `defaultPaintName3` instead.

## Metadata and thumbnails

- `info.json` holds vehicle-level metadata: `Name`, `Brand`, `default_pc`, `paints`. Official files also carry `Type` (all 125 vehicle folders in game 0.40.6.0), `Country` (42) and `Body Style` (32). The configs tutorial calls these filter fields (used by the Vehicle Selector filters) but does not list each key. It also documents many more per-config fields in `info_<config>.json` (Drivetrain, Fuel Type, Power, Weight, Years, Population and others). Some vehicle-level `info.json` files also set `defaultPaintName1` to `defaultPaintName3` (53, 12 and 8 files).
- `info_sport.json` holds trim-level metadata: `Configuration`, `Description`, `Transmission`, `Value`, and `defaultPaintName1` to `defaultPaintName3`. `default_color` is legacy and survives in only 16 official files. Avoid it since the 0.37 paint system.
- `sport.jpg` or `sport.png` is the selector thumbnail, kept in the same folder as the config. The docs do not give an aspect ratio. Default captures are very large, so resize them and convert to JPG. For the same studio lighting on every trim, load the Thumbnail Generator Showroom level and use its thumbnail generator (select the vehicle, press the green play button). It broke in 0.39 and was fixed and improved in v0.40.

<!-- beamgraph:sources:start -->

---

## Sources & verification status

Checked claim by claim on 2026-12-12: 1 outdated, 6 partly right, 5 confirmed. Anything not listed here has not been checked yet. Full table: [[Verification Ledger]].

**Outdated**

- info_<config>.json fields Configuration, Description, Transmission, Value, default_color ([official docs](https://documentation.beamng.com/modding/vehicle/vehicle_paints/paint_definition)). **Correction:** Replace default_color with defaultPaintName1..3.

**Partly right**

- .pc file has "format": 2, model, parts, vars, paints ([official docs](https://documentation.beamng.com/modding/vehicle/tutorials/configs/)). **Correction:** Mention licenseName; for mods remove paints/licenseName and use defaultPaintName1-3 in info file.
- paints entries have baseColor RGBA, metallic, roughness, clearcoat, clearcoatRoughness; up to 3 ([official docs](https://documentation.beamng.com/modding/vehicle/vehicle_paints/paint_definition)). **Correction:** Use alpha 1 (legacy); prefer named paints via defaultPaintName1-3 for mods.
- Saved via Parts Configurator (Ctrl+W) > Save & Load ([official docs](https://documentation.beamng.com/modding/vehicle/tutorials/configs/))
- info.json fields Name, Brand, Country, Body Style, Type ([official docs](https://documentation.beamng.com/modding/vehicle/tutorials/configs/)). **Correction:** The configs tutorial lists 'filter fields' among the info.json contents (used by the Vehicle Selector filters) but does not name each key. Install (game 0.40.6.0): Type is in all 125 vehicle info.json files, Country in 42 and Body Style in 32.
- Thumbnail: 16:9 .png named like config ([official docs](https://documentation.beamng.com/modding/vehicle/tutorials/configs/)). **Correction:** Allow .jpg; aspect ratio unverified.
- default_color is gone from info files (game install: info*.json files). Measured: defaultPaintName1 occurs 1,182 times; default_color still occurs in 16 official files.. **Correction:** Call default_color legacy rather than removed.

**Confirmed**

- Paints multiply onto R/G/B channels of colorPaletteMap ([official docs](https://documentation.beamng.com/modding/vehicle/vehicle_paints/paint_materials_intro/))
- Thumbnail Generator fixed and updated in v0.40 ([patch notes](https://beamng.com/game/news/patch/beamng-drive-v0-40/))
- .pc files use format 2 with parts and vars (game install: 1,767 .pc files). Measured: 1,760 have format 2 (7 have no format key). Top-level keys: parts (1,760), model (1,474), vars (1,400), mainPartName (1,062), mainPartPath (345), coupledNodes (73), licenseName (25). No partsTree key occurs.
- info.json uses defaultPaintName1-3 and default_pc (game install: 125 vehicles/<model>/info.json files). Measured: Name, Author, Type on all 125; default_pc on 88; defaultPaintName1 on 53, defaultPaintName2 on 12, defaultPaintName3 on 8; default_color does not occur.
- A .pc whose parts map lists only some slots does not start from the vehicle's default config: every slot it leaves out gets that slot's own JBeam default part (game install: in-game test (scripts/ingame_test.py), covet, game 0.41.0.0). Measured: A format 2 .pc with only two tire-pressure vars and an empty parts map spawned the Covet with 17 slots different from its default config DXi_M (for example a 4-speed instead of a 5-speed gearbox, steel wheels instead of alloy wheels).

<!-- beamgraph:sources:end -->
