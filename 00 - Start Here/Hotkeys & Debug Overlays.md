---
type: reference
system: core
file: runtime
connects_from:
  - "[[index]]"
connects_to:
  - "[[Virtual Machines (VLUA, GELUA & UI)]]"
  - "[[Flexbodies & Props Binding]]"
  - "[[Engine & Exhaust Audio (soundConfig)]]"
  - "[[Terrain Materials & Groundmodels]]"
  - "[[Console Error & Symptom Index]]"
  - "[[Lua Debugging, Logs & Reloading]]"
  - "[[Custom Input Actions & Key Bindings]]"
  - "[[HUD Apps (UI Apps) - Structure & app.json]]"
---

# Hotkeys & Debug Overlays

<!-- beamgraph:status:start -->
> [!success] Checked: 10 statements, last on 2026-12-12
> 7 confirmed, 3 corrected after the check. 3 of them measured in a game install. Details in [[#Sources & verification status|the list at the end]].
<!-- beamgraph:status:end -->

See also: [[Lua Debugging, Logs & Reloading]] (action names, log levels, launch arguments, VS Code debugger), [[Custom Input Actions & Key Bindings]] (adding your own keys).

To test changes quickly in BeamNG, reload the virtual machine you changed instead of restarting the game, and use the live physics and audio debug views.

## Reload keys for VMs and assets

| Hotkey | Target | Effect |
| :--- | :--- | :--- |
| `Ctrl + R` | Active vehicle (`VLUA` + JBeam) | Reloads JBeam, flexbodies, props and vehicle Lua for the focused vehicle. |
| `Ctrl + Shift + R` | All spawned vehicles | Reloads the `VLUA` VM of every active vehicle. |
| `Ctrl + L` | Game Engine Lua (`GELUA`) | Reloads global Lua extensions, scenarios and World Editor scripts. |
| `F5` | Main UI (`UI VM`) | Reloads HTML/JS HUD apps (called UI apps before v0.39) and menus. |
| `~` (tilde) | System console | Opens the live error log and the interactive Lua console (switchable between `GELUA` and the active `VLUA`). On non-US keyboard layouts, look for "Toggle System Console" under Options → Controls → Bindings → General Debug. |
| `Ctrl + U` | UI (CEF) console | Toggles the UI console (`cefdev_console_toggle`, [default bindings](https://documentation.beamng.com/modding/input/default-keyboard-bindings/)). The 0.39 notes call it the CEF DevTools. |

## Cameras and navigation

- `C` switches to the next camera (`switch_camera_next`).
- `Shift + C` toggles the free camera.
- `Ctrl + C` has no in-game camera binding. In game 0.40.6.0 the default `settings/inputmaps/keyboard.json` does not bind it, the camera action list has no camera ring action, and `Ctrl + C` is only bound in the World Editor map (copy). Older community reports of "camera rings" switched with `Ctrl + C` do not match the install.
- `Ctrl + E` opens the Vehicle Selector and `Ctrl + W` the Parts Configurator.
- `F11` toggles the World Editor.

## Debug tools for modders

| Tool / mode | Where to open it | What it is for |
| :--- | :--- | :--- |
| JBeam node/beam/stress overlay | `Ctrl + B` / `Ctrl + N`, or Vehicle Configurator → Debug | Finds exploding beams, over-stiff `beamSpring`, missing `refNodes` and gaps in node groups. Test in zero gravity to isolate internal stress. |
| Collision triangle view | `Ctrl + T` (Debug UI; the Debug Actions tab appears after you enable debug in Vehicle Config) | Checks that triangle normals face outward (counter-clockwise) and shows self-collision clipping. |
| Engine Audio Debug | World Editor (`F11`) → Audio → Engine Audio Debug | Tunes `soundConfig` and `soundConfigExhaust` gains, muffling and EQ live, then copies the JBeam back ([[Engine & Exhaust Audio (soundConfig)]]). |
| GroundModel Debug | World Editor (`F11`) → Window → Debug → GroundModel Debug | Shows the live surface friction, fluid depth and groundmodel under the tires ([[Terrain Materials & Groundmodels]]). |
| Navigation graph debug | World Editor (`F11`): a navgraph road-drivability checkbox in the *View* menu, and in the *Visualization* window the modes Navgraph: Road Type, Road Drivability, Speed Limit and Hidden in Navi (read from `lua/ge/extensions/editor/mainMenu.lua` and `visualization.lua`, game 0.41.0.0; labels may be translated) | Draws road widths, lane directions, junctions and drivability colours from `DecalRoad` + [[Navigation Map (map.json)]]. |
| Thumbnail generator | Load the Showroom map, select the vehicle and press its green play button | Renders consistent selector images for [[Vehicle Configs (.pc & info.json)]]. |

<!-- beamgraph:sources:start -->

---

## Sources & verification status

Checked claim by claim on 2026-12-12: 1 contradicted, 2 partly right, 7 confirmed. Anything not listed here has not been checked yet. Full table: [[Verification Ledger]].

**Contradicted**

- Thumbnail Generator is a UI App ([official docs](https://documentation.beamng.com/modding/vehicle/tutorials/configs/)). **Correction:** Say: load the Showroom map and use its thumbnail generator.

**Partly right**

- C cycles cameras; Ctrl+C switches camera rings (v0.39+) (game install: settings/inputmaps/keyboard.json (c, shift c bindings; no ctrl c), keyboard_editor.json (ctrl c = editorCopy), lua/ge/extensions/core/input/actions/camera.json action names). Measured: C = switch_camera_next and Shift+C = toggleCamera exist; no Ctrl+C game binding and no camera ring action.. **Correction:** C cycles cameras. Ctrl+C has no in-game camera function in 0.40.6.0 (only editor copy); camera rings do not exist.
- Collision triangles via Vehicle Configurator -> Debug ([official docs](https://documentation.beamng.com/modding/vehicle/intro_jbeam/debugtools)). **Correction:** Use Ctrl+T.

**Confirmed**

- Ctrl+R reload vehicle; Ctrl+Shift+R reload all vehicles; Ctrl+L reload Lua; F5 reload UI; ~ console ([official docs](https://documentation.beamng.com/modding/input/default-keyboard-bindings/))
- Ctrl+E vehicle selector, Ctrl+W parts selector ([official docs](https://documentation.beamng.com/modding/input/default-keyboard-bindings/))
- F11 toggles World Editor ([official docs](https://documentation.beamng.com/world_editor/overview))
- Ctrl+B / Ctrl+N node/beam overlays ([official docs](https://documentation.beamng.com/modding/vehicle/intro_jbeam/debugtools))
- Engine Audio Debug in World Editor -> Audio, copies JBeam back ([official docs](https://documentation.beamng.com/modding/vehicle/sections/sounds/engine_audio/))
- GroundModel Debug at World Editor -> Window -> Debug -> GroundModel Debug (game install: lua/ge/extensions/editor/groundModelDebugHelper.lua (addWindowMenuItem 'GroundModel Debug', groupMenuName Debug); editor/mainMenu.lua Window menu). Measured: Editor registers 'GroundModel Debug' in the Window menu under the Debug group.
- Console switchable between GELUA and active VLUA (game install: lua/ge/extensions/ui/console.lua (context combo and exec branches)). Measured: Console context combo offers GE Lua, GE TorqueScript, CEF/UI JS, the current vehicle and every active vehicle (queueLuaCommand).

<!-- beamgraph:sources:end -->
