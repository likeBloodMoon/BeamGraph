---
type: guide
system: core
file: "examples/walkthroughs/first_skin/"
connects_from:
  - "[[Walkthrough 2 - First Bolt-On Part]]"
connects_to:
  - "[[Skins & License Plates in JBeam (globalSkin, skinType, licenseplateFormat)]]"
  - "[[Skins, Dynamic Decals & License Plates]]"
  - "[[main.materials.json (PBR 1.5)]]"
---

# Walkthrough 3: first skin

<!-- beamgraph:status:start -->
> [!success] Checked: 1 statement, last on 2026-12-19
> 1 confirmed. 1 of them measured in a game install. Details in [[#Sources & verification status|the list at the end]].
<!-- beamgraph:status:end -->

A skin is a picture painted over a car's body. In BeamNG it is three things: an image, a material that lays the image over the car's paint, and a small part that the player picks in the paint design slot. Here you make a blue Covet with yellow stripes.

The finished mod is in `examples/walkthroughs/first_skin/`. It was loaded in BeamNG.drive 0.41.0.0 on 2026-12-19: the part `covet_skin_myfirst` was active, the game had loaded the material `covet.skin.myfirst` with the mod's image, and the car looked like this:

![[walkthrough-first-skin.png]]

## What you make

```
first_skin/
  vehicles/covet/
    myfirst_skin/myfirst_skin_b.color.png
    myfirst_skin/myfirst_skin.materials.json
    myfirst_skin/myfirst_skin.jbeam
    myfirst_skin.pc
    info_myfirst_skin.json
```

## Step 1: the image

The skin image is laid over the car using the body's second UV map (UV1), the same layout the official skins use. The example image is 1024 by 1024 pixels: blue with yellow bands. Its name ends in `.color.png` so the game treats it as a colour texture; see [[Texture Suffixes & DDS Cooking]]. Sizes must be powers of two.

To paint a real design you need the car's UV1 layout. Open an official skin image from the Covet's folder to see where the doors, roof and bonnet are.

## Step 2: the material

The material is named `<car>.skin.<skin name>`, here `covet.skin.myfirst`. It has two layers. The first is the car's normal body material. The second is your image, shown only where the car's skin mask allows:

```json
{
 "covet.skin.myfirst": {
  "name": "covet.skin.myfirst",
  "mapTo": "covet.skin.myfirst",
  "class": "Material",
  "version": 1.5,
  "activeLayers": 2,
  "Stages": [
   { "baseColorMap": "/vehicles/covet/covet_main_b.color.png", "...": "the body's own maps" },
   {
    "baseColorMap": "/vehicles/covet/myfirst_skin/myfirst_skin_b.color.png",
    "diffuseMapUseUV": 1,
    "opacityMap": "/vehicles/covet/covet_main_c.data.png",
    "clearCoatFactor": 1,
    "clearCoatRoughnessFactor": 0.07
   },
   {}, {}
  ]
 }
}
```

`diffuseMapUseUV: 1` tells the second layer to use UV1. The `opacityMap` is the Covet's own mask, which keeps the skin off windows and trim. The full file in the example folder copies the first layer from the official Covet skins.

## Step 3: the part

```json
{
"covet_skin_myfirst": {
    "information": { "authors": "myfirst", "name": "My First Skin", "value": 100 },
    "slotType": "paint_design",
    "globalSkin": "myfirst"
}
}
```

`paint_design` is the slot the Covet offers for skins. `globalSkin` is the skin name. When this part is fitted, the body uses the material whose name ends in `.skin.myfirst`, so the material name has to follow the pattern in step 2.

## Step 4: test it

Make a config from the full default config with `"paint_design": "covet_skin_myfirst"`, as in [[Walkthrough 1 - First Config]], then:

```
python scripts/ingame_test.py --mod examples/walkthroughs/first_skin --model covet --config vehicles/covet/myfirst_skin.pc --expect-part covet_skin_myfirst --screenshot
```

The screenshot is saved next to the report. In the game you can also pick the skin from the parts selector (`Ctrl+W`) under the paint design slot. If the car stays plain, check the material name against `globalSkin`. If the skin covers the windows, the `opacityMap` is missing.

The linter gives two warnings on this mod: it has no `.dds` files, which the game makes from the `.png` itself, and it cannot find `covet_shifter_M` from the copied config in the index. Neither stops the skin from working.

## Next

The JBeam keys for skins and plates are in [[Skins & License Plates in JBeam (globalSkin, skinType, licenseplateFormat)]]. Paint, clear coat and the other material fields are in [[main.materials.json (PBR 1.5)]].

<!-- beamgraph:sources:start -->

---

## Sources & verification status

Checked claim by claim on 2026-12-19: 1 confirmed. Anything not listed here has not been checked yet. Full table: [[Verification Ledger]].

**Confirmed**

- The walkthrough skin (paint_design part with globalSkin myfirst, material covet.skin.myfirst) shows on the Covet in game 0.41.0.0 (game install: in-game test (scripts/ingame_test.py --screenshot --lua), covet, game 0.41.0.0, 2026-12-19). Measured: paint_design = covet_skin_myfirst active; scenetree material covet.skin.myfirst found with activeLayers 2 and baseColorMap /vehicles/covet/myfirst_skin/myfirst_skin_b.color.png; screenshot shows the blue and yellow design.

<!-- beamgraph:sources:end -->
