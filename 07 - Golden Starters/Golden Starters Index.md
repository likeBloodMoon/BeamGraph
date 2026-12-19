---
type: moc
system: starters
file: "07 - Golden Starters/"
connects_from:
  - "[[index]]"
connects_to:
  - "[[JBeam Anatomy & Slots]]"
  - "[[main.materials.json (PBR 1.5)]]"
  - "[[Vehicle Lua (vlua) & Electrics]]"
  - "[[Vehicle Configs (.pc & info.json)]]"
  - "[[Level Structure & items.level.json]]"
  - "[[Starter - Level Snippets]]"
---

# Golden Starters Index

<!-- beamgraph:status:start -->
> [!note] Not checked claim by claim
> No statement on this page has been checked against a source yet. See [[Verification Ledger]] for what has been.
<!-- beamgraph:status:end -->

Minimal starter files to copy into a new mod. The UI, script and translation starters below were loaded in game 0.40.6.0 on 2026-12-14; the vehicle and level starters have not been tested in game yet.

## Vehicle starters (in `07 - Golden Starters/`)

- `Starter - Minimal Vehicle Part.jbeam`: `slots2`, `flexbodies`, and scoped `nodes`/`beams`/`triangles` with correct scope resets ([[JBeam Anatomy & Slots]]).
- `Starter - PBR 1.5 Paint & Lights.materials.json`: 2-layer paint with an unmasked base, `metallicFactor: 1`/`clearCoatFactor: 1`, and a pair of v0.39+ light materials using `emissiveIntensityNits` ([[main.materials.json (PBR 1.5)]]).
- `Starter - Vehicle Lua Electrics.lua`: a safe `vlua` module with `onInit`/`onReset`/`updateGFX` (the hooks the game calls for files in `vehicles/<name>/lua/`) that publishes custom `electrics.values` ([[Vehicle Lua (vlua) & Electrics]]).
- `Starter - Vehicle Config.pc`: a Format 2 `.pc` configuration with `parts`, `$vars` and the 3-slot `paints` ([[Vehicle Configs (.pc & info.json)]]). Its tire pressures (30) are psi: each `$var` must fall inside the range your vehicle's `variables` section defines.
- `Starter - Skia License Plate.sktemplate.json` and `Starter - License Plate Part.jbeam`: a `version: 3` Skia plate template and its `licenseplate_design_2_1` part ([[Skins, Dynamic Decals & License Plates]]).

## UI, script and translation starters

- `Starter - Vue HUD App/` (`app.json`, `app.vue`, `app.png`): a digital speed and gear readout that reads the `electrics` stream through `useStreams`, as the official Vue HUD apps do on 0.40.6. Tested in game: it appears under Dashboard and shows live speed and gear. Copy the folder to `ui/modules/apps/<YourAppName>/` ([[HUD Apps (UI Apps) - Structure & app.json]]).
- `Starter - Vue UI Mod.vue`: a button mounted in the `mainmenu.top` slot. Tested in game: it shows at the top of the main menu and counts clicks ([[Vue UI Mods (game README, 0.40.6)]]).
- `Starter - GE Lua Extension.lua`: the `local M = {}` module pattern with `onExtensionLoaded`, `onUpdate`, a throttled `guihooks.trigger` and a call into vehicle Lua. Tested in game: it loads and logs "loaded" ([[Lua Extensions & Script Mods]], [[Cross-VM Messaging (GELUA, VLUA & UI)]]).
- `Starter - modScript.lua`: loads the extension at startup from `scripts/<your_mod>/modScript.lua`, with `setExtensionUnloadMode` before `extensions.load` as the game expects. Tested in game 0.40.6.0.
- `Starter - Translation en-US.json`: flat keys with a mod prefix and a `{{placeholder}}`. Ship it as `locales/translations/en-US/<yourmod>.translation.json` (the game ignores files that do not end in `.translation.json`), with the same file name in every other language folder. Tested in game: it loads without errors; nothing in the starters displays its keys ([[Translations & Locales for Mods]]).

`scripts/test_beamgraph.py` lints all starters.

## Level starters

- [[Starter - Level Snippets]]: line-delimited `items.level.json`, 8-value `MeshRoad`, `map.json` and `*.forest4.json` blocks to copy.
