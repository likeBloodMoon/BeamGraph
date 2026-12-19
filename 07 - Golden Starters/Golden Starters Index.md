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
> [!success] Checked: 3 statements, last on 2026-12-19
> 3 confirmed. 3 of them measured in a game install. Details in [[#Sources & verification status|the list at the end]].
<!-- beamgraph:status:end -->

Minimal starter files to copy into a new mod. The starter files are MIT-licensed, so you can use them in any mod, open or closed; this note and the other notes are CC BY-SA 4.0. Every starter here was loaded in game 0.41.0.0 on 2026-12-19; `scripts/test_ingame_all.py` runs all of the tests in one game start. The UI, script and translation starters had been loaded in 0.40.6.0 before, and `scripts/test_ui_starters_ingame.py` loads them again on 0.41 together with the license plate starters. The vehicle part, materials, vehicle Lua and config starters were loaded in game 0.41.0.0 on 2026-12-19 by `scripts/test_starters_ingame.py`, put on the Ibishu Covet with only the slot type and model changed. The level snippets were loaded as a small level the same day by `scripts/test_level_starter_ingame.py`, after they were rewritten to the folder layout official levels use. The Flowgraph mission starter was written by the game itself and started as a mission by `scripts/test_flowgraph_starter_ingame.py`. That plate test found that the template's `{d}` token had no `charsets` entry, so the game would have printed the braces on the plate. The template now defines `d`.

That test found that the part starter's first node names (`h1rr`, `h1r` and so on) were also the Covet's own hood node names, so the starter silently replaced the Covet's nodes instead of adding its own. The names now start with `mycar_`. Give every node in your part a prefix of your own for the same reason; the game does not warn about a duplicate node name.

## Vehicle starters (in `07 - Golden Starters/`)

- `Starter - Minimal Vehicle Part.jbeam`: `slots2`, `flexbodies`, and scoped `nodes`/`beams`/`triangles` with correct scope resets ([[JBeam Anatomy & Slots]]).
- `Starter - PBR 1.5 Paint & Lights.materials.json`: 2-layer paint with an unmasked base, `metallicFactor: 1`/`clearCoatFactor: 1`, and a pair of v0.39+ light materials using `emissiveIntensityNits` ([[main.materials.json (PBR 1.5)]]).
- `Starter - Vehicle Lua Electrics.lua`: a safe `vlua` module with `onInit`/`onReset`/`updateGFX` (the hooks the game calls for files in `vehicles/<name>/lua/`) that publishes custom `electrics.values` ([[Vehicle Lua (vlua) & Electrics]]).
- `Starter - Vehicle Config.pc`: a Format 2 `.pc` configuration with `parts`, `$vars` and the 3-slot `paints` ([[Vehicle Configs (.pc & info.json)]]). Its tire pressures (30) are psi: each `$var` must fall inside the range your vehicle's `variables` section defines.
- `Starter - Skia License Plate.sktemplate.json` and `Starter - License Plate Part.jbeam`: a `version: 3` Skia plate template and its `licenseplate_design_2_1` part ([[Skins, Dynamic Decals & License Plates]]). Tested in game 0.41.0.0 on the Covet, whose main part has the `licenseplate_design_2_1` slot: with the part in `vehicles/common/` the car uses the template, and a newly spawned car gets plate text such as `AAA-8668`. The template names a background picture (`my_custom_plate_bg_d.png`, 512 × 256 for the `30-15` format) that you draw yourself.

## UI, script and translation starters

- `Starter - Vue HUD App/` (`app.json`, `app.vue`, `app.png`): a digital speed and gear readout that reads the `electrics` stream through `useStreams`, as the official Vue HUD apps do on 0.40.6. Tested in game: it appears under Dashboard and shows live speed and gear (0.40.6.0); on 0.41.0.0 it is in the game's app list under Dashboard. Copy the folder to `ui/modules/apps/<YourAppName>/` ([[HUD Apps (UI Apps) - Structure & app.json]]).
- `Starter - Vue UI Mod.vue`: a button mounted in the `mainmenu.top` slot. Tested in game: it shows at the top of the main menu and counts clicks (0.40.6.0); on 0.41.0.0 the game finds it as a Vue mod ([[Vue UI Mods (game README, 0.40.6)]]).
- `Starter - GE Lua Extension.lua`: the `local M = {}` module pattern with `onExtensionLoaded`, `onUpdate`, a throttled `guihooks.trigger` and a call into vehicle Lua. Tested in game: it loads and logs "loaded" (0.40.6.0); on 0.41.0.0 the modScript starter loaded it at startup ([[Lua Extensions & Script Mods]], [[Cross-VM Messaging (GELUA, VLUA & UI)]]).
- `Starter - modScript.lua`: loads the extension at startup from `scripts/<your_mod>/modScript.lua`, with `setExtensionUnloadMode` before `extensions.load` as the game expects. Tested in game 0.40.6.0 and 0.41.0.0.
- `Starter - Flowgraph Mission/` (`info.json`, `flowgraph.flow.json`): a Flowgraph mission for gridmap_v2 whose graph writes one line to the log when the mission starts. The project file was created and saved by the game's own Flowgraph code, then trimmed of the date and editor history. Tested in game 0.41.0.0: the mission is listed, its Flowgraph file loads, and starting the mission runs the graph. Copy the folder to `gameplay/missions/<level>/flowgraph/<mission_name>/` and change the level and position in `startTrigger` ([[Missions & Legacy Scenarios]], [[Flowgraph Files & Editor (.flow.json)]]).
- `Starter - Translation en-US.json`: flat keys with a mod prefix and a `{{placeholder}}`. Ship it as `locales/translations/en-US/<yourmod>.translation.json` (the game ignores files that do not end in `.translation.json`), with the same file name in every other language folder. Tested in game: it loads without errors, and on 0.41.0.0 its keys resolve in GE Lua, the placeholder through `core_locales.contextTranslate` ([[Translations & Locales for Mods]]).

`scripts/test_beamgraph.py` lints all starters.

## Level starters

- [[Starter - Level Snippets]]: line-delimited `items.level.json`, 8-value `MeshRoad`, `map.json` and `*.forest4.json` blocks to copy.

<!-- beamgraph:sources:start -->

---

## Sources & verification status

Checked claim by claim on 2026-12-19: 3 confirmed. Anything not listed here has not been checked yet. Full table: [[Verification Ledger]].

**Confirmed**

- The vehicle part, materials, vehicle Lua and config starters load in game 0.41.0.0 on the Covet with only slotType and model changed (game install: scripts/test_starters_ingame.py, covet, game 0.41.0.0, 2026-12-19). Measured: Part my_car_hood_std fitted in covet_mod, 805 nodes against 796 (its 9 nodes); electrics myShiftLight and myActiveAero present; materials my_car_main, my_car_lights, my_car_lights_on loaded; config starter loaded with its tire pressure variables. Only log lines: the placeholder mesh my_car_hood not found. Before the node names were prefixed, the part reused 9 Covet node names and the count stayed at 796.
- The Flowgraph mission starter is listed, loads and runs in game 0.41.0.0 (game install: scripts/test_flowgraph_starter_ingame.py, gridmap_v2, game 0.41.0.0, 2026-12-19). Measured: Mission listed, type flowgraph, fgPath its flowgraph.flow.json, loadManager ok (5 nodes); after startInstant it was the foreground mission with its manager running. Run on its own, the log showed 'my flowgraph started' once the game closed.
- The Vue HUD app, Vue UI mod, GE Lua extension, modScript, translation and license plate starters load in game 0.41.0.0 (game install: scripts/test_ui_starters_ingame.py, covet on gridmap_v2, game 0.41.0.0, 2026-12-19). Measured: In one game start: the HUD app was in ui_apps.getUIAppsData() under Dashboard, ui_uiMods.getVueMods() listed the Vue mod, extensions.isExtensionLoaded('myhandle_hello') was true after the modScript ran, the translation keys resolved, and the Covet used the plate template. No log line named the mod.

<!-- beamgraph:sources:end -->
