---
type: guide
system: core
file: "examples/walkthroughs/first_config/"
connects_from:
  - "[[New to BeamNG Modding]]"
connects_to:
  - "[[Vehicle Configs (.pc & info.json)]]"
  - "[[Walkthrough 2 - First Bolt-On Part]]"
  - "[[Mod Folder Anatomy & VFS]]"
---

# Walkthrough 1: first config

<!-- beamgraph:status:start -->
> [!success] Checked: 1 statement, last on 2026-12-19
> 1 confirmed. 1 of them measured in a game install. Details in [[#Sources & verification status|the list at the end]].
<!-- beamgraph:status:end -->

A config is a saved choice of parts and tuning values for a car that already exists. You change no car files, so nothing can break. In this walkthrough you make the Ibishu Covet's default config with 30 psi in all four tires and give it its own name in the vehicle selector.

The finished mod is in `examples/walkthroughs/first_config/`. It was loaded in BeamNG.drive 0.41.0.0 on 2026-12-19: the config appears, spawns with 796 nodes and 1016.21 kg, and the front and rear tire pressure variables read 30.

## What you make

```
first_config/
  vehicles/covet/
    myfirst_config.pc
    info_myfirst_config.json
```

The folder `vehicles/covet/` is the Covet's own folder. Files you put there are added to the car; they do not replace the game's files as long as their names are new. See [[Mod Folder Anatomy & VFS]] for where a mod folder goes.

## Step 1: start from the full default config

Open the game's default Covet config and copy it. The easiest way is in the game: spawn the Covet, open the parts selector with `Ctrl+W`, and save the config under a new name. You can also run `python scripts/beamgraph.py query covet config` if you have built the local index.

Copy every slot. A `.pc` file that lists only some slots does not fall back to the default config: each slot it leaves out takes that slot's own default from the JBeam files, which is often a different part. A Covet config with an empty parts list differed from the default in 17 slots when this was tested.

Official configs can also list slots that no longer exist. The Covet's default config in 0.41 has `covet_shifter`, `covet_shiftlight` and `covet_strut_bar`, which are not in the current slot tree. The game reads the parts list only for slots it finds in the tree, so it never looks at them. `query covet config` names such keys under the config; leave them out of your copy, or the linter warns about a part that fits no slot.

## Step 2: change the values

A `.pc` file is JSON with three main keys:

```json
{
  "format": 2,
  "model": "covet",
  "parts": { "covet_body": "covet_body", "...": "..." },
  "vars": { "$tirepressure_F": 30, "$tirepressure_R": 30 }
}
```

`parts` maps each slot to the part fitted in it. `vars` holds the tuning values, the same ones you see as sliders in the Tuning menu. Tire pressures are in psi. Keep every other variable that the default config has, such as `$headlightPitchComp` on the Covet.

## Step 3: give it a name

`info_myfirst_config.json` sits next to the `.pc` and has the same name after `info_`. The vehicle selector shows its `Configuration` text:

```json
{
  "Configuration": "My First Config",
  "Description": "The DXi with 30 psi in all four tires.",
  "Value": 4500
}
```

## Step 4: test it

Put the `first_config` folder in `mods/unpacked/` in your user folder, start the game and find "My First Config" under the Covet. Or let BeamGraph start the game for you and report what it loaded:

```
python scripts/ingame_test.py --mod examples/walkthroughs/first_config --model covet --config vehicles/covet/myfirst_config.pc
```

The report lists the parts the game chose and the variables it used. If a slot holds a part you did not expect, check that your `parts` list has every slot of the default config.

## Next

[[Walkthrough 2 - First Bolt-On Part]] adds a part of your own to the same car. The format of `.pc` and `info` files in full is in [[Vehicle Configs (.pc & info.json)]].

<!-- beamgraph:sources:start -->

---

## Sources & verification status

Checked claim by claim on 2026-12-19: 1 confirmed. Anything not listed here has not been checked yet. Full table: [[Verification Ledger]].

**Confirmed**

- The walkthrough config myfirst_config (full DXi_M parts, 30 psi front and rear) loads in game 0.41.0.0 (game install: in-game test (scripts/ingame_test.py --spawn), covet, game 0.41.0.0, 2026-12-19). Measured: Config loaded: 796 nodes, 1016.21 kg, $tirepressure_F and $tirepressure_R read 30.

<!-- beamgraph:sources:end -->
