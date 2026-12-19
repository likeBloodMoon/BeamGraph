---
type: asset-pipeline
system: materials
file: "*.sktemplate.json / *.jbeam (licenseplate_design_2_1) / main.materials.json"
connects_from:
  - "[[main.materials.json (PBR 1.5)]]"
  - "[[Texture Suffixes & DDS Cooking]]"
  - "[[Mod Migration Guide (v0.37 to v0.40)]]"
connects_to:
  - "[[Vehicle Configs (.pc & info.json)]]"
  - "[[Golden Starters Index]]"
---

# Skins, Dynamic Decals & Skia License Plates

<!-- beamgraph:status:start -->
> [!success] Checked: 18 statements, last on 2026-12-19
> 15 confirmed, 3 corrected after the check. 4 of them measured in a game install. Details in [[#Sources & verification status|the list at the end]].
<!-- beamgraph:status:end -->

BeamNG draws custom vehicle liveries with `UV1` + `colorPaletteMap`, plus `@DynamicTexture*` tokens for the Livery Creator. Custom license plates are rendered from Skia templates (`*.sktemplate.json`, `version: 3`).

## 1. Skins and dynamic decal material tokens

- Static skins (`UV1`): make a second UV channel (`UVMap.001`) with no overlapping shells. On paintable stages, use `colorPaletteMap` (`*.color.png`, sRGB BC7) with `"colorPaletteMapUseUV": 1`, `"metallicFactor": 1` and `"clearCoatFactor": 1`. Instance colour (`instanceDiffuse`) is optional on palette stages, and official content ships with and without it. Layers without a palette need it ([[main.materials.json (PBR 1.5)]]).
- Livery Creator and dynamic decals: reference the runtime tokens `@DynamicTextureBaseColor`, `@DynamicTextureColorPalette`, `@DynamicTextureMetallic` and `@DynamicTextureRoughness` in your skin material, so decals the player places are composited onto `UV1`.

## 2. Skia license plates (`version: 3`)

The old HTML/JSON plate generators are deprecated. Current plate mods live under `/vehicles/common/licenseplates/<plate_name>/` and pair a `.sktemplate.json` layout with a small `.jbeam` part (`slotType: "licenseplate_design_2_1"`).

### Plate formats and sizes

| Format code | Pixel size | Region |
| :--- | :--- | :--- |
| `30-15` | `512 × 256` | Standard US / North American plate |
| `52-11` | `1024 × 196` | Standard EU / elongated plate |

### Minimal `*.sktemplate.json` (`version: 3`)

```json
{
  "name": "my_plate",
  "version": 3,
  "type": "licenseplate",
  "vars": {
    "plate": { "type": "string", "charsets": { "d": "0123456789" }, "default": "AAA-{d}{d}{d}{d}", "maxLength": 8 },
    "stickerColor": { "preset": ["#2b6cff", "#24a148", "#f1c21b"] }
  },
  "format": {
    "30-15": {
      "size": [512, 256],
      "background": "vehicles/common/licenseplates/my_plate/my_plate_bg_d.png",
      "finish": { "metallic": 0.15, "fgRoughness": 0.35 },
      "root": {
        "style": { "flexDirection": "column", "justifyContent": "center", "alignItems": "center", "width": "100%", "height": "100%" },
        "children": [
          { "type": "text", "text": "{plate}", "font": "plate", "style": { "color": "#1c2430" } }
        ]
      }
    }
  }
}
```
- Each `{token}` in `plate.default` needs an entry in `charsets`, and the game picks one random character from it. There is no built-in `{d}`: without `charsets` the game leaves the braces in the text (game 0.41.0.0, `lua/ge/extensions/core/skiaTemplate.lua`). The official templates define `d` as `0123456789`, `c` as `A` to `Z` and sometimes `D` as `123456789`. Text outside braces, such as `AAA-`, is kept as it is.
- A vehicle that is replaced keeps the plate text it already had. A new design changes the look of the plate, not the text on it.
- The `stickerColor` variable follows the `preset` pattern from the docs' plate text page. No official template in 0.40.6.0 has a `stickerColor` variable, so treat it as an example name.
- Flexbox layout (`style`): supports `flexDirection`, `justifyContent`, `width`/`height` (pixels or `"50%"`), `flexGrow` (documented; no official vehicle plate template uses it, but the game's own `art/sktemplates/multiplayer-nametag.sktemplate.json` in `gameengine.zip` does, game 0.40.6.0), `aspectRatio`, and `#rrggbb`/`rgb()`/named colours.
- Fonts: use the built-in `"plate"`, a vector font file, or a BMFont JSON (`chars`: `id`, `x`, `y`, `width`, `height`, `xoffset`, `yoffset`, `xadvance`) together with `fontAtlas`.
- Optional Lua logic: add `"logic": "vehicles/common/licenseplates/my_plate/plate_logic"` to change variables from the text the player types.
- Fallback for a custom physical format: name the material `licenseplate-WIDTH-HEIGHT` (cm) and supply `/vehicles/common/licenseplates/default/licensePlate-default-%NEW_FORMAT%.sktemplate.json`.
- Rendering changes in v0.40.4 and v0.40.5: modded plates render with correct sRGB colour profiles (`v0.40.4`) and a reduced normal strength (`v0.40.5`). See `07 - Golden Starters/Starter - Skia License Plate.sktemplate.json` and `Starter - License Plate Part.jbeam`.

<!-- beamgraph:sources:start -->

---

## Sources & verification status

Checked claim by claim on 2026-12-12: 1 contradicted, 2 partly right, 15 confirmed. Anything not listed here has not been checked yet. Full table: [[Verification Ledger]].

**Contradicted**

- vars.plate uses a "pattern" key (e.g. AAA-0000) ([official docs](https://documentation.beamng.com/modding/vehicle/tutorials/license-plate-tutorial/generating-plate-text/)). **Correction:** Use "plate": {"default": "AAA-{d}{d}{d}{d}", "charsets": {...}}.

**Partly right**

- Format block keys metallic and fgRoughness directly under the format ([official docs](https://documentation.beamng.com/modding/vehicle/tutorials/license-plate-tutorial/template-reference/) § Per-format fields). **Correction:** Move metallic/fgRoughness into "finish": {...}.
- Skia template keys flexGrow and stickerColor (game install: gameengine.zip art/sktemplates/*.sktemplate.json (2 files); vehicle *.sktemplate.json; lua/ge/extensions/core/skiaTemplate.lua). Measured: flexGrow is used once in multiplayer-nametag.sktemplate.json. stickerColor occurs in no official template or Lua; it is a template variable name from a docs example, not a layout key.. **Correction:** flexGrow is a real style key (used in an official game template). stickerColor is only an example variable name.

**Confirmed**

- colorPaletteMapUseUV: 1 uses the second UV set (UV1) for skins/palette ([official docs](https://documentation.beamng.com/modding/file_formats/materials/) § colorPaletteMapUseUV)
- Skia plate templates are *.sktemplate.json with "version": 3 and "type": "licenseplate" ([official docs](https://documentation.beamng.com/modding/vehicle/tutorials/license-plate-tutorial/creating-your-first-plate/))
- Formats 30-15 = 512x256 (US) and 52-11 = 1024x196 (EU) ([official docs](https://documentation.beamng.com/modding/vehicle/tutorials/license-plate-tutorial/creating-your-first-plate/) § Formats)
- Plate part uses slotType licenseplate_design_2_1 and key licenseplate_path ([official docs](https://documentation.beamng.com/modding/vehicle/tutorials/license-plate-tutorial/creating-your-first-plate/) § JBeam part)
- Plate mods live under /vehicles/common/licenseplates/<plate_name>/ ([official docs](https://documentation.beamng.com/modding/vehicle/tutorials/license-plate-tutorial/creating-your-first-plate/) § Folder)
- Legacy HTML/JSON plate generators deprecated ([patch notes](https://beamng.com/game/news/patch/beamng-drive-v0-39) § Modding)
- stickerColor-like vars use "preset" list ([official docs](https://documentation.beamng.com/modding/vehicle/tutorials/license-plate-tutorial/generating-plate-text/))
- Flexbox style supports flexDirection, justifyContent, width/height px or %, flexGrow, aspectRatio; colours #rrggbb/rgb()/named ([official docs](https://documentation.beamng.com/modding/vehicle/tutorials/license-plate-tutorial/template-reference/) § Flexbox / Colour)
- Fonts: built-in 'plate', vector font file, or BMFont JSON (chars id,x,y,width,height,xoffset,yoffset,xadvance) with fontAtlas ([official docs](https://documentation.beamng.com/modding/vehicle/tutorials/license-plate-tutorial/template-reference/) § Font options)
- Optional "logic" Lua path ([official docs](https://documentation.beamng.com/modding/vehicle/tutorials/license-plate-tutorial/template-reference/) § Top-level fields)
- Custom format: material licenseplate-WIDTH-HEIGHT (cm) + /vehicles/common/licenseplates/default/licensePlate-default-%NEW_FORMAT%.sktemplate.json ([official docs](https://documentation.beamng.com/modding/vehicle/tutorials/license-plate-tutorial/template-reference/) § Custom format naming)
- v0.40.4 modded plates render with correct sRGB; v0.40.5 toned down plate normal strength ([patch notes](https://beamng.com/game/news/patch/beamng-drive-v0-40-4) § Vehicles / Modding)
- Skia plate templates: *.sktemplate.json, version 3, type licenseplate, format 30-15 (game install: vehicles/common/licenseplates/*/licensePlate-default.sktemplate.json). Measured: 19 .sktemplate.json files; the sampled one has version 3, type 'licenseplate', format ['30-15'] and top-level keys format, name, preview, type, vars, version. licenseplate_path occurs as a part key in 10 parts.
- Every {token} in a plate template's vars.plate.default needs a charsets entry; there is no built-in {d}, and an undefined token stays in the text with its braces (game install: scripts/test_ui_starters_ingame.py, covet on gridmap_v2, game 0.41.0.0, 2026-12-19). Measured: skiaTemplate.lua generateVarText replaces a token only from vars.plate.charsets (or the vid and vname tokens) and otherwise returns '{token}'. With charsets d = 0123456789 the starter gave the text AAA-8668 on a newly spawned Covet. Official templates define c, d and sometimes D.
- A replaced vehicle keeps its plate text; a new plate design changes the plate's look, not its text (game install: scripts/test_ui_starters_ingame.py, covet on gridmap_v2, game 0.41.0.0, 2026-12-19). Measured: After core_vehicles.replaceVehicle with the plate part, licenseDesign was the starter's template but licenseText was still the earlier car's '33207-pi'; makeVehicleLicenseText in core/vehicles.lua returns the existing licenseText before it generates one.

<!-- beamgraph:sources:end -->
