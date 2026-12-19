---
type: architecture
system: lua
file: /ui/ui-vue/mods/<name>/ & /ui/modules/apps/
connects_from:
  - "[[Virtual Machines (VLUA, GELUA & UI)]]"
  - "[[Hotkeys & Debug Overlays]]"
connects_to:
  - "[[Flowgraph & Missions]]"
  - "[[Performance & Optimization Checklist]]"
  - "[[HUD Apps (UI Apps) - Structure & app.json]]"
  - "[[HUD App Data Flow (Streams, bngApi & guihooks)]]"
  - "[[Worked Example - Digital Gauge HUD App]]"
  - "[[Vehicle Dashboard Screens (HTML Textures)]]"
  - "[[Cross-VM Messaging (GELUA, VLUA & UI)]]"
  - "[[Translations & Locales for Mods]]"
  - "[[Vue UI Mods (game README, 0.40.6)]]"
---

# UI Stack & CEF Architecture

<!-- beamgraph:status:start -->
> [!success] Checked: 12 statements, last on 2026-12-12
> 5 confirmed, 7 corrected after the check. Details in [[#Sources & verification status|the list at the end]].
<!-- beamgraph:status:end -->

See also: [[HUD Apps (UI Apps) - Structure & app.json]], [[Vue UI Mods (game README, 0.40.6)]], [[HUD App Data Flow (Streams, bngApi & guihooks)]], [[Vehicle Dashboard Screens (HTML Textures)]].

BeamNG's UI VM runs inside an embedded Chromium Embedded Framework (CEF) process. Since v0.39 Vue is the main UI framework, and legacy Angular screens still run through an Angular host while they are migrated ([v0.39 notes](https://beamng.com/game/news/patch/beamng-drive-v0-39/)). Check the Vue major version in your install. Developer and editor overlays run natively in Dear ImGui.

In v0.39 "UI Apps" were renamed HUD Apps ([v0.39 notes](https://beamng.com/game/news/patch/beamng-drive-v0-39/)). Older docs and forum posts still say "UI apps"; they mean the same widgets.

## Vue and legacy AngularJS HUD apps

Vue has been the main stack since v0.39. Modern screens and most HUD apps use Vue SFCs, and there are two separate systems:

- Vue UI mods (menu slots, pause-menu actions, routes) go under `/ui/ui-vue/mods/<mod>/`. The in-install `ui/ui-vue/mods/README.md` describes them (see [[Vue UI Mods (game README, 0.40.6)]]).
- HUD apps stay under `ui/modules/apps/<App>/` with an `app.json` ([[HUD Apps (UI Apps) - Structure & app.json]]).

Since v0.40 `createVueApp` is deprecated in favour of `.vue` files. An install check on 0.40.6.0 found that 59 of 108 stock HUD apps ship `app.vue`, 40 ship `app.js`, and 41 `app.json` files set `"vue": true` (`sources/claims/M-install-ui-0.40.6.json`). The key is not in the app creation docs, and not every `app.vue` app sets it, so copy the pattern from a stock Vue app.

AngularJS 1.5.8 is the legacy stack, kept for backwards compatibility. Since v0.39 legacy Angular screens run through an Angular host. The official "Creating an app" tutorial still uses the Angular directive format, and it is the only HUD app format with a public step-by-step guide ([[HUD Apps (UI Apps) - Structure & app.json]], [[Worked Example - Digital Gauge HUD App]]). BeamNG staff advise not to invest everything in AngularJS; test Angular apps on your target version.

UI changes in v0.39.3 to v0.40.4:

- `v0.39.3`: a new scalable metrics system for HUD apps and an improved layout editor UI. The notes give no detail on how it works.
- `v0.40`: layout editor polish (developer layouts hidden, app thumbnails in the apps list). Separately, split-screen gained multiple selectable layouts, and mods can add new ones. As a general precaution, do not feed raw screen-pixel pointer deltas (`clientX`/`clientY`) directly into layout-pixel CSS inline widths without scaling.
- Listed under Virtual Reality (PC) in `v0.40.4`: a sharper dedicated UI rendering layer is enabled by default when supported. Separately, traditional UI rendering (without the dedicated layer) uses about 100 MB less VRAM.
- `v0.40` UI modding breaking changes: `ChangeState` replaced by `extensions.ui_router.navigate`, new `onUiChangedState` hook, `v-bng-panel` removed.

## Passing data between UI, GELUA and VLUA

- UI to GELUA: `bngApi.engineLua("myExt.doThing()")`. `beamng.sendEngineLua(...)` in Vue bridge helpers is unverified.
- GELUA to UI: `guihooks.trigger("MyCustomEvent", payloadTable)` is the preferred call; `be:executeJS(...)` for direct JS execution is unverified. Since v0.39 `guihooks.trigger` reaches only the main UI HTML, not vehicle HTML textures (dashboard screens) ([v0.39 notes](https://beamng.com/game/news/patch/beamng-drive-v0-39/)).
- UI to a specific vehicle (`VLUA`): route the call through GELUA (`be:getPlayerVehicle(0):queueLuaCommand(...)`).
- Vehicle data to UI: HUD apps subscribe to streams (`StreamsManager.add`) or listen for `guihooks` events ([[HUD App Data Flow (Streams, bngApi & guihooks)]]). VLUA mailboxes only carry data from GELUA to VLUA, so they cannot feed the UI ([[Virtual Machines (VLUA, GELUA & UI)]]).
- Hot reload: press `F5` to reload the main UI process without restarting the game.

## CEF sandboxing and rendering limits

Community reports suggest three practical rules for mod UI apps. They are unverified: no official CEF version or GPU flags are published, and the v0.39 notes only say CEF was updated.

1. Use local assets only. An allow-list blocks external resources (community forum reports), so bundle all fonts, icons and scripts inside your mod's `/ui/` directory.
2. Prefer DOM/CSS or Canvas 2D to WebGL. CEF runs with software/headless GPU restrictions (`disable-gpu` / `disable-gpu-compositing` flags reported by community probes, unverified), which makes WebGL unreliable in HUD apps. A BeamNG programmer reported in October 2021 that GPU raster was off in the CEF DevTools and WebGL appeared disabled ([staff post](https://beamng.com/goto/post?id=1378616)); check this on your version.
3. Move heavy visualizations to Dear ImGui. For real-time telemetry graphs, World Editor panels or texture overlays, write a `GELUA` ImGui extension (through the `ui_imgui` binding, e.g. `local im = ui_imgui`; the `im.ImTextureHandler` name is unverified) instead of forcing 60 FPS canvas repaints through CEF.

<!-- beamgraph:sources:start -->

---

## Sources & verification status

Checked claim by claim on 2026-12-12: 7 partly right, 5 confirmed. Anything not listed here has not been checked yet. Full table: [[Verification Ledger]].

**Partly right**

- v0.40: scalable HUD layout metrics system (avoid mixing clientX/clientY into layout-pixel widths) ([patch notes](https://beamng.com/game/news/patch/beamng-drive-v0-39-3/)). **Correction:** The scalable HUD app metrics system came in v0.39.3, not v0.40. The clientX/clientY advice is a general precaution, not documented.
- v0.40.4: sharper dedicated UI rendering layer enabled by default, saving ~100 MB VRAM on traditional fallback paths ([patch notes](https://beamng.com/game/news/patch/beamng-drive-v0-40-4) § Virtual Reality). **Correction:** Note the items are in the VR section; the 100MB saving applies to the traditional (non-layer) path, it is not a result of the new layer.
- Vue is the current primary UI stack; mod Vue code lives under /ui/ui-vue/mods/<name>/ as SFCs ([patch notes](https://beamng.com/game/news/patch/beamng-drive-v0-39) § User Interface / Modding). **Correction:** Vue is primary since v0.39 and legacy Angular screens run through an Angular host (https://beamng.com/game/news/patch/beamng-drive-v0-39/). /ui/ui-vue/mods/<mod>/ is for Vue UI mods (menu slots, pause actions, routes) per ui/ui-vue/mods/README.md; HUD apps stay in ui/modules/apps (59 of 108 stock apps ship app.vue on 0.40.6.0, see M-install-ui-008).
- Vue HUD apps opt in with "vue": true in app.json ([official docs](https://documentation.beamng.com/modding/ui/app_creation/)). **Correction:** Install 0.40.6.0: 41 of 108 stock app.json files set "vue": true, while 59 ship app.vue, so not every Vue app sets it (see M-install-ui-008/009). Not in https://documentation.beamng.com/modding/ui/app_creation/; copy the pattern from a stock Vue app.
- OnBeforeResourceLoad filters external URLs; CSP worker-src 'none'; bundle assets locally ([community](https://www.beamng.com/goto/post?id=1741404)). **Correction:** State: external resources are blocked by an allow-list (community reports); drop the CEF callback name and CSP detail unless probed.
- CEF runs with disable-gpu/disable-gpu-compositing; WebGL unreliable; 'CEF 148' builds ([BeamNG staff (forum)](https://beamng.com/goto/post?id=1378616)). **Correction:** Only a 2021 BeamNG staff report: GPU raster was off in CEF DevTools and WebGL appeared disabled (https://beamng.com/goto/post?id=1378616). The disable-gpu flag names and CEF version remain unsourced; check on your version.
- Developer/editor overlays use Dear ImGui via GELUA (im.ImTextureHandler) ([official docs](https://web.archive.org/web/20230322165636/https://documentation.beamng.com/world_editor/api_reference/gui_api/)). **Correction:** Cite ui_imgui binding; verify ImTextureHandler name in install.

**Confirmed**

- AngularJS 1.5.8 legacy stack kept for backwards compatibility ([official docs](https://documentation.beamng.com/modding/ui/app_creation/))
- UI app app.json structure ([official docs](https://documentation.beamng.com/modding/ui/app_creation/))
- UI->GELUA via bngApi.engineLua; GELUA->UI via guihooks.trigger; GELUA->VLUA via be:getPlayerVehicle(0):queueLuaCommand ([official docs](https://documentation.beamng.com/modding/programming/virtualmachines/))
- F5 reloads the main UI ([official docs](https://documentation.beamng.com/modding/input/default-keyboard-bindings/))
- v0.40 UI modding: ChangeState replaced by extensions.ui_router.navigate; onUiChangedState hook; v-bng-panel removed ([patch notes](https://beamng.com/game/news/patch/beamng-drive-v0-40) § UI Modding Improvements)

<!-- beamgraph:sources:end -->
