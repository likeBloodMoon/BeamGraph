---
type: file-format
system: materials
file: main.materials.json
connects_from:
  - "[[Blender Setup & Export Rules]]"
  - "[[blender5-collada Workflow]]"
  - "[[Flexbodies & Props Binding]]"
  - "[[Vehicle Configs (.pc & info.json)]]"
  - "[[TSStatic & Forest System]]"
connects_to:
  - "[[Texture Suffixes & DDS Cooking]]"
  - "[[GlowMaps & Vehicle Lighting]]"
  - "[[Mod Migration Guide (v0.37 to v0.40)]]"
---

# `main.materials.json` (PBR 1.5)

<!-- beamgraph:status:start -->
> [!success] Checked: 24 statements, last on 2026-12-12
> 14 confirmed, 10 corrected after the check. 6 of them measured in a game install. Details in [[#Sources & verification status|the list at the end]].
<!-- beamgraph:status:end -->

`main.materials.json` defines the surface materials for vehicles, props and level meshes in the Materials v1.5 format (`"version": 1.5`). "PBR 1.5" is shorthand used in this vault, not an official BeamNG name.

## How it connects

- Incoming (`mapTo`): matches the exact Blender material slot name exported by [[blender5-collada Workflow]].
- Outgoing (textures): always give full VFS `.png` paths (for example `/vehicles/my_car/my_car_main_b.color.png`). BeamNG loads the cooked `.dds` files on disk automatically ([[Texture Suffixes & DDS Cooking]]).
- Outgoing (lighting): JBeam `glowMap` swaps in the emissive `"on"` and `"on_intense"` variants ([[GlowMaps & Vehicle Lighting]]). Dummy materials are no longer needed for a vehicle's own glowMap key materials, which the game generates, but the glowMaps page says materials in the `common` folder still need them (the docs disagree; see [[Mod Migration Guide (v0.37 to v0.40)]]). In game 0.41.0.0 most official vehicles ship no material for their glowMap keys.
- `persistentId`: optional in vehicle materials, but not dead. Measured on game 0.40.6.0: 11 of 3,652 official vehicle materials carry it, level `materials.json` files carry it about 1,700 times, and all 191 terrain materials have it. The world editor Lua treats it as the object's persistent ID and reads and sets it. Leaving it out of a vehicle material is fine; do not strip it from level files.

## 2-layer vehicle paint setup

Keep layer 1 unmasked (paint over the whole surface) and put the alpha-masked details of layer 2 (trim, seals, panel lines) on top of it. If you mask the base paint layer, white seams appear around body panels when lower mipmaps load at lower Texture Quality settings:

```json
{
  "my_car_main": {
    "name": "my_car_main",
    "mapTo": "my_car_main",
    "class": "Material",
    "version": 1.5,
    "dynamicCubemap": true,
    "activeLayers": 2,
    "Stages": [
      {
        "baseColorMap": "/vehicles/my_car/my_car_main_b.color.png",
        "normalMap": "/vehicles/my_car/my_car_main_nm.normal.png",
        "ambientOcclusionMap": "/vehicles/my_car/my_car_main_ao.data.png",
        "roughnessMap": "/vehicles/my_car/my_car_main_r.data.png",
        "metallicMap": "/vehicles/my_car/my_car_main_m.data.png",
        "colorPaletteMap": "/vehicles/my_car/my_car_main_palette.color.png",
        "colorPaletteMapUseUV": 1,
        "metallicFactor": 1,
        "roughnessFactor": 1,
        "clearCoatFactor": 1,
        "clearCoatRoughnessFactor": 0.05
      },
      {
        "baseColorMap": "/vehicles/my_car/my_car_details_b.color.png",
        "normalMap": "/vehicles/my_car/my_car_details_nm.normal.png",
        "opacityMap": "/vehicles/my_car/my_car_details_o.data.png",
        "roughnessMap": "/vehicles/my_car/my_car_details_r.data.png",
        "metallicMap": "/vehicles/my_car/my_car_details_m.data.png"
      },
      {},
      {}
    ]
  }
}
```

## Materials v1.5 rules and special surfaces

- Paintable layers (palette and factors):
  1. With a `colorPaletteMap`, the paint comes from the palette (R/G/B → paints 1 to 3). Setting instance colour on top is optional, and official content ships both patterns: in game 0.40.6.0, 520 of 831 palette stages set `"instanceDiffuse": true` and 311 do not. The docs paint example leaves it out. A layer without a palette needs instance colour to take the player's paint. Use the key `instanceDiffuse`. Newer docs examples write `instanceBaseColor`, but no official vehicle material or Lua file in 0.40.6.0 uses that name.
  2. Set `"metallicFactor": 1` and `"clearCoatFactor": 1`. Both default to `0`, which multiplies the player's paint metallic and clearcoat down to zero.
  3. To separate individual paint channels, use `paletteBaseColor`, `paletteMetallic`, `paletteRoughness`, `paletteClearCoat` and `paletteClearCoatRoughness` (all default to `true`).
- Glass and translucent surfaces: set `"translucent": true`, `"translucentBlendOp": "PreMulAlpha"`, `"castShadows": false`, `"translucentRecvShadows": true`, and supply an `opacityMap`. For decals and stickers with `"translucentZWrite": true`, `"LerpAlpha"` is recommended (not required; the official decal example leaves out the blend op).
- Foliage and subsurface scattering: subsurface scattering needs both Double Sided and Invert Backface Normals. The JSON key spellings `doubleSided` / `invertBackFaceNormals` are not yet confirmed against vanilla files.
- Physical emissives (v0.39+): keep the RGB values of emissive textures in the normal SDR range and set the brightness only with `emissiveIntensityNits`. Leave `emissiveIgnoreExposure` off for vehicle lights. It switches brightness to display-relative units, where `1` ≈ white, and is meant for UI markers only. It is a per-layer flag (the Material Editor's "Ignore Exposure" checkbox and a shader flag in game 0.40.6.0). No official vehicle or level material sets it, and the shorter name `ignoreExposure` does not exist.
- Retroreflectivity: use `retroreflectivity` (`0`–`1`), plus an optional `retroreflectiveColor` filter, for plates, signs and taillight reflectors. Retroreflective materials do not support translucency.
- Dynamic skin textures: livery and decal setups bind `@DynamicTextureBaseColor`, `@DynamicTextureColorPalette`, `@DynamicTextureMetallic` and `@DynamicTextureRoughness`.

<!-- beamgraph:sources:start -->

---

## Sources & verification status

Checked claim by claim on 2026-12-12: 4 contradicted, 6 partly right, 14 confirmed. Anything not listed here has not been checked yet. Full table: [[Verification Ledger]].

**Contradicted**

- "instanceDiffuse": true is REQUIRED on paintable stages, else the paint selector will not colorize ([official docs](https://documentation.beamng.com/modding/materials/materials_1.5/) § Instance BaseColor). **Correction:** With colorPaletteMap, paint comes from the palette (R/G/B -> paints 1-3) plus metallicFactor/clearCoatFactor = 1, and instanceDiffuse is optional there: game 0.40.6.0 ships 520 palette stages with it and 311 without (F-install-011). Palette-less instance-coloured layers need it. Remove lint error 'colorPaletteMap without instanceDiffuse'.
- v1.5 key for instance colour is instanceDiffuse ([official docs](https://documentation.beamng.com/modding/materials/vehicle/typicalmaterials/) § Dynamic texture (skin) example). **Correction:** Install beats docs: in game 0.40.6.0 instanceDiffuse is set on 520 of 831 palette stages and instanceBaseColor occurs in no official vehicle material or Lua file (F-install-011, G-install-018). Use instanceDiffuse; instanceBaseColor appears only in newer docs examples.
- persistentId fields are no longer used by the engine and should be removed (game install: vehicle *materials.json (3,652 materials), level non-terrain materials.json (479 files), art/terrains materials (191); lua/ge/extensions/editor/api/material.lua, terrainMaterialsEditor.lua). Measured: persistentId: 11 vehicle materials, ~1,682 entries in level materials, 191/191 terrain materials, tens of thousands of level objects. Editor Lua treats it as the SimObject persistent ID and sets/reads it.. **Correction:** persistentId is a live object ID field. It is optional in vehicle materials (official ones almost all omit it) but should not be stripped from level files.
- instanceDiffuse is required on colorPaletteMap stages (game install: 358 *materials.json files, 831 stages with colorPaletteMap). Measured: 520 palette stages set instanceDiffuse and 311 do not. instanceBaseColor is not used in any official vehicle material in this version. metallicFactor is 1 on 710 of the 831 and clearCoatFactor is 1 on 597.. **Correction:** Optional: both patterns ship in official content. Use the key instanceDiffuse (instanceBaseColor does not occur in 0.40.6.0 vehicle files).

**Partly right**

- Material format is called 'PBR 1.5' with "version": 1.5 ([official docs](https://documentation.beamng.com/modding/materials/materials_1.5/) § Materials v1.5). **Correction:** Call it 'Materials v1.5' ("version": 1.5); 'PBR 1.5' is vault shorthand, not an official name.
- Dummy (empty) materials for glowMap are no longer needed ([official docs](https://documentation.beamng.com/modding/materials/vehicle/typicalmaterials/) § Dummy). **Correction:** Remove a dummy only when it is a vehicle-local glowMap key material that the game generates; keep dummy materials for anything in vehicles/common/. In game 0.41.0.0 most official vehicles no longer ship dummies for their glowMap keys.
- Decals with translucentZWrite: true should use LerpAlpha ([official docs](https://documentation.beamng.com/modding/materials/materials_1.5/) § Alpha Blend Mode / Z-Write). **Correction:** LerpAlpha is recommended (not required) with Z-Write; official decal example omits the blend op.
- Subsurface scattering requires doubleSided: true and invertBackFaceNormals: true ([official docs](https://documentation.beamng.com/modding/materials/materials_1.5/) § Subsurface Scattering). **Correction:** Rule is right; verify exact JSON key casing against vanilla files.
- Leave 'ignoreExposure' OFF for vehicle lights; it makes brightness display-relative (1 ~ white) for UI markers ([official docs](https://documentation.beamng.com/modding/file_formats/materials/) § emissiveIgnoreExposure). **Correction:** Use key name emissiveIgnoreExposure; fix lint_mod.py which checks st.get('ignoreExposure').
- Exposure key emissiveIgnoreExposure (or ignoreExposure) on emissive stages (game install: vehicle and level materials.json (keys counted); shaders/common/material/shadergen/*.hlsl; lua/ge/extensions/editor/materialEditor.lua). Measured: emissiveIgnoreExposure is a real per-layer field (Material Editor 'Ignore Exposure' checkbox, shader flag) but no official vehicle or level material sets it. 'ignoreExposure' exists nowhere.. **Correction:** The key is emissiveIgnoreExposure only (per layer). ignoreExposure is not a key. Official emissive stages do not use it.

**Confirmed**

- Stage key names baseColorMap, normalMap, roughnessMap, metallicMap, ambientOcclusionMap, opacityMap, colorPaletteMap, colorPaletteMapUseUV, metallicFactor, roughnessFactor, clearCoatFactor exist ([official docs](https://documentation.beamng.com/modding/materials/vehicle/typicalmaterials/) § Main paint (ardente_main) / palette example)
- clearCoatRoughnessFactor is a valid stage key (game install: vehicles/*/main.materials.json, game 0.40.6.0 (What Official Content Uses)). Measured: Not seen in the file-format field table or examples fetched (clearCoatMap and paletteClearCoatRoughness appear instead).
- metallicFactor and clearCoatFactor default to 0 and must be 1 on paintable layers ([official docs](https://documentation.beamng.com/modding/materials/materials_1.5/) § Palette Metallic / Palette Clear Coat)
- paletteBaseColor, paletteMetallic, paletteRoughness, paletteClearCoat, paletteClearCoatRoughness all default true ([official docs](https://documentation.beamng.com/modding/file_formats/materials/) § field table)
- Layer 1 unmasked paint, Layer 2 alpha-masked details; masking base paint causes white/bright seams at lower Texture Quality mips ([official docs](https://documentation.beamng.com/modding/materials/vehicle/typicalmaterials/) § Main paint example)
- activeLayers: 2 and dynamicCubemap: true used on 2-layer vehicle materials ([official docs](https://documentation.beamng.com/modding/materials/vehicle/typicalmaterials/) § Main paint example)
- Always reference .png (never .dds) in materials; game loads cooked .dds automatically ([official docs](https://documentation.beamng.com/modding/materials/texture_cooker/) § Material references)
- Glass: translucent true, translucentBlendOp PreMulAlpha, castShadows false, translucentRecvShadows true, opacityMap ([official docs](https://documentation.beamng.com/modding/materials/vehicle/typicalmaterials/) § Transparent glass)
- v0.39+ emissive: keep textures SDR, set brightness via emissiveIntensityNits ([official docs](https://documentation.beamng.com/modding/materials/vehicle/typicalmaterials/) § Emissive (lights))
- retroreflectivity 0-1 with optional retroreflectiveColor ([official docs](https://documentation.beamng.com/modding/materials/materials_1.5/) § Retro Reflectivity)
- Dynamic skin tokens @DynamicTextureBaseColor, @DynamicTextureColorPalette, @DynamicTextureMetallic, @DynamicTextureRoughness ([official docs](https://documentation.beamng.com/modding/materials/vehicle/typicalmaterials/) § Dynamic texture (skin) / common references)
- mapTo must match the exact mesh material slot name ([official docs](https://documentation.beamng.com/modding/materials/vehicle/common_issues/) § NO MATERIAL)
- Materials declare version 1.5 (game install: 3,652 materials). Measured: 3,200 materials have version 1.5; 452 have no version key. persistentId appears on 11 materials.
- emissiveIgnoreExposure is a material key (game install: lua/ge/extensions/editor/materialEditor.lua). Measured: The material editor exposes emissiveIgnoreExposure as the 'Ignore Exposure' checkbox. No official vehicle material sets it. instanceBaseColor occurs nowhere in the Lua folder or vehicle files; instanceDiffuse does.

<!-- beamgraph:sources:end -->
