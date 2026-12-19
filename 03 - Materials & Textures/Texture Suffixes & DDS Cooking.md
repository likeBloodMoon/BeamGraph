---
type: asset-pipeline
system: materials
file: "*.color.png / *.normal.png / *.data.png / *.dataR.png"
connects_from:
  - "[[Blender Setup & Export Rules]]"
  - "[[main.materials.json (PBR 1.5)]]"
  - "[[Terrain Materials & Groundmodels]]"
connects_to:
  - "[[Performance & Optimization Checklist]]"
---

# Texture Suffixes, DDS Cooking & Streaming

<!-- beamgraph:status:start -->
> [!success] Checked: 14 statements, last on 2026-12-12
> 11 confirmed, 3 corrected after the check. Details in [[#Sources & verification status|the list at the end]].
<!-- beamgraph:status:end -->

BeamNG's Texture Cooker reads the suffix in the file name of each 8-bit PNG source texture. From it, the cooker sets the colour space, channel handling, mipmaps and the GPU block compression of the `.dds` file.

## Texture Cooker suffixes (official table)

| Postfix | Source PNG format | Colour space | Cooked DDS | Typical maps |
| :--- | :--- | :--- | :--- | :--- |
| `*.color.png` | RGB / RGBA 8-bit | sRGB | BC7 sRGB | Base Color, Detail Base Color, Color Palette (official examples; see the note below) |
| `*.normal.png` | RGB 8-bit (OpenGL `Y+`) | Linear | BC5 (`R=X, G=Y`) | Normal, Detail Normal, Clear Coat Normal |
| `*.data.png` (grayscale) | Grayscale 8-bit | Linear | BC4 | Roughness, Metallic, AO, Opacity, Clear Coat, Height |
| `*.data.png` (RGB/RGBA) | RGB / RGBA 8-bit | Linear | BC7 | Emissive (per the Cooker table; see the note below), multi-channel linear data |
| `*.dataR.png` | RGB / RGBA 8-bit | Linear | BC4 (red only) | A single-channel map exported from a tool that only writes RGB |

> The docs disagree with themselves here. The Texture Cooker table lists Color Palette and Emissive under `.data.png`, but the official material examples use `.color.png` for palette maps (e.g. `ardente_main_p.color.png`) and emissive maps (`example_lights_g.color.png`). Follow the vanilla files: in game 0.41.0.0, official vehicle materials name a `.color.png` emissive map 448 times and a `.data.png` one 13 times. BeamGraph's starters and the example kart use `.color.png`.

## Rules and converting old textures

1. Normal maps are OpenGL (`Y+`), cooked to BC5 (`R=X, G=Y`):
   - If bumps look upside down in sunlight, flip the green channel (`Y`) and save again as `*.normal.png`.
   - Converting old DDS normals: `GFXFormat3Dc` stores the channels swapped as `G, R` (swap R ↔ G). `GFXFormatDXT5nm` stores `A=X, G=Y` (repack as `R=A, G=G`). Save the result as an 8-bit linear RGB `*.normal.png`.
2. RGB `.data.png` files waste VRAM. A roughness, metallic, AO or opacity map saved as an RGB PNG makes `*.data.png` cook to BC7, which takes 2 to 4× the VRAM of BC4. The official docs give both figures: the Texture Cooker page says four times, and the Material and Mesh Optimization page says about twice. Export single-channel maps as true 8-bit grayscale `*.data.png`, or rename them to `*.dataR.png` (always BC4 from the red channel).
3. Sizes and streaming:
   - The minimum size is `16×16`. Use power-of-two sizes (`128`–`4096`), no indexed PNG-8, and no spaces in file names.
   - Texture streaming requires Vulkan or Direct3D 12 and uses the mipmaps in the cooked `.dds` files (`Low` = half resolution, `Lowest` = quarter resolution). Keep `.png` paths in the JSON. Release ZIPs ship the cooked `.dds` files and leave out the source PNGs.

<!-- beamgraph:sources:start -->

---

## Sources & verification status

Checked claim by claim on 2026-12-12: 3 partly right, 11 confirmed. Anything not listed here has not been checked yet. Full table: [[Verification Ledger]].

**Partly right**

- Color Palette maps use *.color.png (sRGB BC7) ([official docs](https://documentation.beamng.com/modding/materials/texture_cooker/) § suffix table). **Correction:** Flag as docs-inconsistent; follow vanilla files (examples use .color.png).
- Emissive maps belong under RGB .data.png (BC7 linear) ([official docs](https://documentation.beamng.com/modding/materials/texture_cooker/) § suffix table). **Correction:** The docs disagree: the cooker table puts emissive under RGB .data.png, the official emissive example uses .color.png. BeamGraph's starters follow the example (.color.png).
- Ship cooked .dds files alongside .png references in release ZIPs ([official docs](https://documentation.beamng.com/modding/materials/texture_cooker/) § Shipping cooked files). **Correction:** Ship cooked .dds and omit source PNGs from release zips (JSON still references .png).

**Confirmed**

- .color.png -> sRGB BC7 ([official docs](https://documentation.beamng.com/modding/materials/texture_cooker/) § suffix table)
- .normal.png -> linear BC5, OpenGL Y+ (R=X, G=Y) ([official docs](https://documentation.beamng.com/modding/materials/texture_cooker/) § suffix table / normal maps)
- Grayscale .data.png -> BC4; RGB/RGBA .data.png -> BC7; mis-saved RGB single-channel maps cost 4x memory ([official docs](https://documentation.beamng.com/modding/materials/texture_cooker/) § Grayscale vs RGB .data.png)
- .dataR.png -> BC4 from red channel only ([official docs](https://documentation.beamng.com/modding/materials/texture_cooker/) § suffix table)
- Legacy GFXFormat3Dc stores G,R (swap); GFXFormatDXT5nm stores A=X,G=Y (repack R=A); save as 8-bit RGB *.normal.png ([official docs](https://documentation.beamng.com/modding/materials/legacy_normals/) § Legacy conversions)
- Minimum texture size 16x16 ([official docs](https://documentation.beamng.com/modding/materials/texture_cooker/) § Minimum size)
- Power-of-two sizes only (128-4096) ([official docs](https://documentation.beamng.com/modding/materials/vehicle/common_issues/) § NO TEXTURE)
- No indexed PNG-8, no spaces in filenames ([official docs](https://documentation.beamng.com/modding/materials/texture_cooker/) § Key points)
- Texture streaming requires Vulkan or Direct3D 12 ([official docs](https://documentation.beamng.com/modding/materials/texture_streaming/))
- Texture Quality Low = half res, Lowest = quarter res ([official docs](https://documentation.beamng.com/modding/materials/texture_streaming/) § Texture Quality)
- Texture Cooker relies on filename postfixes on 8-bit PNGs ([official docs](https://documentation.beamng.com/modding/materials/texture_cooker/))

<!-- beamgraph:sources:end -->
