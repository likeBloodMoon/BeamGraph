---
type: guide
system: core
file: "examples/walkthroughs/first_part/"
connects_from:
  - "[[Walkthrough 1 - First Config]]"
connects_to:
  - "[[JBeam Anatomy & Slots]]"
  - "[[Walkthrough 3 - First Skin]]"
  - "[[Vehicle Configs (.pc & info.json)]]"
---

# Walkthrough 2: first bolt-on part

<!-- beamgraph:status:start -->
> [!success] Checked: 1 statement, last on 2026-12-19
> 1 confirmed. 1 of them measured in a game install. Details in [[#Sources & verification status|the list at the end]].
<!-- beamgraph:status:end -->

A part is a piece of JBeam that fits into a slot the car already offers. Here you make a 20 kg weight for the Covet's trunk: two nodes of 10 kg each, held to the body by beams. It has no mesh, so you will not see it, but the car gets heavier and the game lists it in the parts selector.

The finished mod is in `examples/walkthroughs/first_part/`. It was loaded in BeamNG.drive 0.41.0.0 on 2026-12-19. With the part fitted the Covet had 798 nodes and 4817 beams and weighed 1036.21 kg, 20.0 kg more than the same config without it, and the log had no lines about the part.

## What you make

```
first_part/
  vehicles/covet/
    myfirst/myfirst_covet_mod.jbeam
    myfirst_weight.pc
    info_myfirst_weight.json
```

## Step 1: find a free slot

Each car offers slots, and each slot accepts parts with a matching `slotType`. The Covet has a slot called `covet_mod` that is empty in its default config and is meant for add-ons. To list a car's slots, open the parts selector with `Ctrl+W`, or run `python scripts/beamgraph.py query covet slots` with the local index.

## Step 2: write the part

```json
{
"myfirst_covet_mod": {
    "information": { "authors": "myfirst", "name": "Trunk Weight (20 kg)", "value": 50 },
    "slotType": "covet_mod",
    "nodes": [
        ["id", "posX", "posY", "posZ"],
        {"nodeMaterial": "|NM_METAL"},
        {"collision": false, "selfCollision": false},
        {"nodeWeight": 10},
        ["myfirst1l",  0.20, 1.50, 0.55],
        ["myfirst1r", -0.20, 1.50, 0.55]
    ],
    "beams": [
        ["id1:", "id2:"],
        {"beamSpring": 1001000, "beamDamp": 100},
        {"beamDeform": 60000, "beamStrength": "FLT_MAX"},
        ["myfirst1l", "myfirst1r"],
        ["myfirst1l", "r3l"], ["myfirst1l", "r3r"], ["myfirst1l", "r4l"], ["myfirst1l", "r4"],
        ["myfirst1r", "r3l"], ["myfirst1r", "r3r"], ["myfirst1r", "r4r"], ["myfirst1r", "r4"]
    ]
}
}
```

The file in the example folder has a few more setting rows; the ones above are what matters.

- The outer key `myfirst_covet_mod` is the part's name. Start it with a prefix of your own so it never clashes with another mod.
- `slotType` must match the slot exactly.
- Node positions are in metres. On a vehicle, `-Y` is forward, `+X` is left and `+Z` is up, so `posY` 1.50 is towards the rear.
- A row like `{"nodeWeight": 10}` applies to every node below it. Both nodes weigh 10 kg.
- Every node needs beams to the car, or it falls through the body. `r3l`, `r3r`, `r4l`, `r4r` and `r4` are nodes of the Covet's body near the trunk floor. Pick at least three body nodes that are not in a line, so the part cannot swing. You can see node names in game with the node overlay (`Ctrl+B`) or list them with `python scripts/beamgraph.py query covet nodes`.

## Step 3: a config with the part fitted

Copy the Covet's full default config, as in [[Walkthrough 1 - First Config]], and set one slot:

```json
"covet_mod": "myfirst_covet_mod"
```

Add `info_myfirst_weight.json` with a `Configuration` name so you can find it.

## Step 4: test it

```
python scripts/ingame_test.py --mod examples/walkthroughs/first_part --model covet --config vehicles/covet/myfirst_weight.pc --expect-part myfirst_covet_mod
```

The report says whether the part is active and lists the node count, beam count and mass. Compare them with the default config: two more nodes, nine more beams and 20 kg more. If the part is missing, check `slotType`. If the log names a missing node, one of your beams points at a node the car does not have.

You can also check by hand: put the folder in `mods/unpacked/`, spawn the config, open `Ctrl+W` and look for "Trunk Weight (20 kg)" in the slot.

## Next

[[Walkthrough 3 - First Skin]] changes how the car looks. More on JBeam sections and slots in [[JBeam Anatomy & Slots]].

<!-- beamgraph:sources:start -->

---

## Sources & verification status

Checked claim by claim on 2026-12-19: 1 confirmed. Anything not listed here has not been checked yet. Full table: [[Verification Ledger]].

**Confirmed**

- The walkthrough part myfirst_covet_mod fits the covet_mod slot and adds 2 nodes and 20.0 kg in game 0.41.0.0 (game install: in-game test (scripts/ingame_test.py --spawn), covet, game 0.41.0.0, 2026-12-19). Measured: myfirst_weight config: covet_mod = myfirst_covet_mod, 798 nodes, 4817 beams, 1036.21 kg against 1016.21 kg without; no log lines naming myfirst.

<!-- beamgraph:sources:end -->
