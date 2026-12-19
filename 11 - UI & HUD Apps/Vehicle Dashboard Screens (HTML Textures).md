---
type: reference
system: ui
researched: 2026-12-14
connects_to:
  - "[[main.materials.json (PBR 1.5)]]"
  - "[[Vehicle Lua (vlua) & Electrics]]"
  - "[[UI Stack & CEF Architecture]]"
  - "[[HUD App Data Flow (Streams, bngApi & guihooks)]]"
---
# Vehicle Dashboard Screens (HTML Textures)

<!-- beamgraph:status:start -->
> [!success] Checked: 6 statements, last on 2026-12-14
> 4 confirmed, 2 corrected after the check. Details in [[#Sources & verification status|the list at the end]].
<!-- beamgraph:status:end -->

> Researched 2026-12-14 · Game version in sources: controller pages not version-specific (ETK page last modified Nov 2021); genericGauges from a 2021 staff post; guihooks change in 0.39. Inline markers like [S1] point to the Sources list at the end of this note.


Many BeamNG cars have digital screens in the cockpit (gauge clusters, navigation). These are HTML pages rendered onto a texture and shown on a material of the 3D model, driven by vehicle Lua controllers configured in JBeam. A HUD app floats over the game screen; a dashboard screen lives on the car. Public documentation is thin. It covers the controller settings but not the JavaScript interface of the page, so study the stock cars in your install for the HTML side.
Electrics values are covered in [[Vehicle Lua (vlua) & Electrics]] and the CEF/UI side in [[UI Stack & CEF Architecture]].

## Documented controllers

### ETK Gauges

The ETK Gauges controller (`lua/vehicle/controller/etkGauges.lua`, auxiliary) adds an animated screen to a gauge cluster [S1]. JBeam keys inside an `"etkGauges"` block [S1]:

| Key | Default | Meaning |
|---|---|---|
| `materialName` | nil | Material that shows the screen |
| `htmlPath` | nil | HTML file to display, `local://local/...` form in the example |
| `unitType` | metric | `metric` or `imperial` presets |
| `textureWidth` | 512 | Texture width |
| `textureHeight` | 256 | Texture height |

### Beam Navigator

The Beam Navigator controller is `lua/vehicle/controller/beamNavigator.lua` (auxiliary, can be used multiple times) [S2]:

| Key | Default |
|---|---|
| `screenMaterialName` | `@screen_gps` |
| `htmlFilePath` | `local://local/vehicles/common/navi_screen.html` |
| `textureWidth` | 256 |
| `textureHeight` | 128 |
| `textureFPS` | 30 |

The screen only shows if its material is set up correctly [S2]. See [[main.materials.json (PBR 1.5)]].

## genericGauges (shared dashboard system, staff post)

A BeamNG Vehicle Systems Lead described in September 2021 how all official dashboards were moved to one shared controller configured in JBeam [S3] (staff post):

- The controller is `gauges/genericGauges`, added to the `controller` list with a name (the example used `gauge`), plus optional custom modules.
- The named block has `configuration` (`materialName`, `htmlPath`, `displayWidth`, `displayHeight`) and `displayData`.
- `displayData` lists what the screen receives: `electrics` (names of electrics values), `powertrain` (`[device, property]` pairs) and `customModules` (`[module, property]` pairs). Example modules mentioned: combustionEngineData, electricMotorData, environmentData, navigationData, accelerationData.
- Screens get only the values they ask for, which lowers cost. The JavaScript of each screen stays screen-specific. The older per-car controller method still works.

The post does not say which game version shipped this, and the official docs do not cover it. Confirm the exact key spelling in a stock vehicle's JBeam.

## What changed in 0.39 and 0.40

- 0.39: `guihooks.trigger` now goes only to the main UI instead of every HTML texture, because many vehicle dashboards caused performance problems [S4]. Feed dashboard screens through their controller.
- 0.39: a World Editor tool can open a UI console for a single vehicle UI texture, save the texture to a file and show some of its parameters [S4]. Use it to debug a screen.
- 0.40 changed several stock dashboards (e.g. the Covet race dashboard can now use common digital gauges) [S5], so expect stock gauge files to change between versions.

## Not documented (where to look)

- No official page found describes the JavaScript functions the controller calls in the HTML page or the data shape it passes. The old community wiki pages on vehicle HTML now redirect to the main docs [S6].
- A BeamNG programmer noted in 2021 that the CEF UI ran without GPU rasterisation (hardware acceleration off), which also meant WebGL was unavailable in UI pages [S7] (staff post). Check this on your version before relying on WebGL. Community reports on CEF GPU flags are collected in [[UI Stack & CEF Architecture]].

## Common mistakes

- Wrong or missing screen material, so nothing shows [S2].
- Expecting guihooks events inside a dashboard page on 0.39+ [S4].

## For AI agents

- Before writing a screen, open a stock car's JBeam in the user's install and search for `genericGauges`, `etkGauges` or `beamNavigator` to copy the current key spelling (do not paste game files into the output).
- `htmlPath` values use the `local://local/vehicles/...` form [S1][S2].
- Ask the user to verify the HTML-side function names against a stock screen. They are undocumented.
- Debug with the World Editor vehicle UI texture tool (0.39+) [S4].

## Sources
- [S1] ETK Gauges: https://documentation.beamng.com/modding/vehicle/vehicle_system/controller/gauges/etk_gauges/ (official)
- [S2] Beam Navigator: https://documentation.beamng.com/modding/vehicle/vehicle_system/controller/gauges/beam_navigator/ (official)
- [S3] Unified dashboards / genericGauges (forum, Diamondback, BeamNG Team, Sep 2021): https://www.beamng.com/posts/1375164/ (staff-post)
- [S4] BeamNG.drive v0.39 Release Notes: https://beamng.com/game/news/patch/beamng-drive-v0-39/ (patch-notes)
- [S5] BeamNG.drive v0.40 Release Notes: https://beamng.com/game/news/patch/beamng-drive-v0-40/ (patch-notes)
- [S6] Vehicle HTML (old wiki, now redirects): https://wiki.beamng.com/Vehicle_HTML (community)
- [S7] CEF hardware acceleration thread (angelo234, BeamNG Team): https://beamng.com/goto/post?id=1378616 (staff-post)

<!-- beamgraph:sources:start -->

---

## Sources & verification status

Checked claim by claim on 2026-12-14: 2 partly right, 4 confirmed. Anything not listed here has not been checked yet. Full table: [[Verification Ledger]].

**Partly right**

- genericGauges controller uses configuration (materialName, htmlPath, displayWidth, displayHeight) and displayData (electrics, powertrain, customModules). ([BeamNG staff (forum)](https://www.beamng.com/posts/1375164/))
- In 2021 the CEF UI ran without GPU rasterisation, disabling WebGL. ([BeamNG staff (forum)](https://beamng.com/goto/post?id=1378616))

**Confirmed**

- etkGauges controller keys: materialName, htmlPath, unitType, textureWidth 512, textureHeight 256. ([official docs](https://documentation.beamng.com/modding/vehicle/vehicle_system/controller/gauges/etk_gauges/))
- beamNavigator keys: screenMaterialName, htmlFilePath, textureWidth, textureHeight, textureFPS. ([official docs](https://documentation.beamng.com/modding/vehicle/vehicle_system/controller/gauges/beam_navigator/))
- Dashboard screens only receive requested values; per-screen JS stays specific. ([BeamNG staff (forum)](https://www.beamng.com/posts/1375164/))
- Stock car dashboards changed in 0.40 (e.g. Covet race dash common digital gauges). ([patch notes](https://beamng.com/game/news/patch/beamng-drive-v0-40/))

<!-- beamgraph:sources:end -->
