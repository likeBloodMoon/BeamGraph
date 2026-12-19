---
type: reference
system: ui
researched: 2026-12-14
connects_to:
  - "[[HUD Apps (UI Apps) - Structure & app.json]]"
  - "[[HUD App Data Flow (Streams, bngApi & guihooks)]]"
  - "[[UI Stack & CEF Architecture]]"
  - "[[Worked Example - Digital Gauge HUD App]]"
---

# Vue UI Mods (game README, 0.40.6)

<!-- beamgraph:status:start -->
> [!success] Checked: 8 statements, last on 2026-12-14
> 8 confirmed. 8 of them measured in a game install. Details in [[#Sources & verification status|the list at the end]].
<!-- beamgraph:status:end -->

> Written from the modding README that ships inside the game (`ui/ui-vue/mods/README.md`) and from a read-only look at a 0.40.6.0 install on 2026-12-14. The README is BeamNG's text and is not copied here; this is a summary in our own words with our own examples. Read the original in your install for the full detail.

Since 0.39 the game's interface is built mainly with Vue. Besides HUD apps (see [[HUD Apps (UI Apps) - Structure & app.json]]), there is a separate, newer way to change the interface: Vue UI mods. A Vue UI mod is a folder of Vue single-file components (`.vue`) that the game compiles at runtime. It can put a component into a named spot in the menus, add buttons and tabs to the pause menu, or add whole new screens.

Use this note when you want to add something to the menus. For a gauge on the driving HUD, write a HUD app.

## Where the files go

- Each mod gets its own folder under `/ui/ui-vue/mods/<your_mod_name>/`.
- Inside, you write normal Vue single-file components with `<template>`, `<script setup>` and `<style lang="scss">`.
- A component may import Vue itself (`"vue"`), the game's own UI code through the `@/` alias (for example the base button component), and local `.vue`, `.js`, `.mjs`, `.json`, style and asset files from your folder.
- The game discovers mod files with a Lua module (`uiMods.lua`), compiles the `.vue` files and their imports, and mounts them.

The README points to an official example mod called "Anna's Toolbox" for a complete reference.

## Three ways to plug in

### 1. UI slots (mount a component in a fixed place)

A component declares which named slot it wants through a `modInfo` object with a `uiSlots` list in a plain `<script>` block (not `<script setup>`).

On 0.40.6.0 the slot names are built from the `MODSLOTS` table in `ui/ui-vue/src/services/uiMods/slots.js`:

| Slot | Where it appears (by name) |
| --- | --- |
| `mainmenu.top` | main menu, top area |
| `mainmenu.button` | main menu buttons |
| `vehconfig.parts.bottom` | bottom of the vehicle configuration Parts screen |
| `vehconfig.tuning.bottom` | bottom of the vehicle configuration Tuning screen |
| `test` | test slot |

The README says the slot list lives in `src/services/modManager/slots.js`, but on 0.40.6.0 that folder does not exist and the file is at `src/services/uiMods/slots.js`. Check your own install, since this may move again.

### 2. Entry point (`index.js`, no visible component)

A root `index.js` can export `onLoad` and `onUnload` (both may be async). Use it to subscribe to UI events and to register buttons or routes. The runtime calls `onUnload`, re-evaluates the module and calls `onLoad` again on every reload, so the file must not do work at the top level. Undo everything in `onUnload` that you did in `onLoad`.

### 3. Pause menu tabs and buttons, and new screens

- Pause menu: the Lua extension `ui_pause_actions` exposes `registerModTab` / `unregisterModTab` and `registerModButton` / `unregisterModButton`. A button names the `.vue` component to show by its full path under `/ui/ui-vue/mods/...`. Prefer the shared `"mods"` tab, which only appears while at least one button is registered. Tab and button IDs are global, so prefix them with your mod name.
- New screens (routes): a route is registered twice, once on the Vue side (`window.bngRoutes.add`) and once on the Lua side (`ui_router_routeManager.registerModRoutes`), with a stable, unique source ID. Remove both registrations on unload (check the README in your install for the exact steps), and pass a fallback route so the UI does not stay on a removed screen.

## Minimal example (our own)

`/ui/ui-vue/mods/bg_hello/Hello.vue`:

```vue
<script>
const modInfo = { uiSlots: ["mainmenu.top"] }
</script>

<script setup>
import { ref } from "vue"
const clicks = ref(0)
</script>

<template>
  <button class="bg-hello" @click="clicks++">BeamGraph hello: {{ clicks }}</button>
</template>

<style lang="scss" scoped>
.bg-hello { padding: 0.5em 1em; }
</style>
```

Untested in game. Pack it like any mod, with `ui/` at the zip root (see [[Packing & Shipping a Mod]]).

## Developing and debugging

- The Vue debug overlay has a Mods panel that reloads one mod or all mods. File changes are picked up while developing.
- Compile and runtime errors show in the UI and in the DevTools console (start the game with `-cefdev`, see [[HUD Apps (UI Apps) - Structure & app.json]]).

## What the install shows about HUD apps (0.40.6.0)

Counted read-only in `ui/modules/apps/` (117 folders, 108 with an `app.json`):

- 59 official HUD apps ship an `app.vue`, 40 still ship an `app.js` (AngularJS). Vue is now the majority, but both kinds still ship in official content. A file count does not show whether Angular apps from mods still load.
- All 108 `app.json` files have `domElement`, `name`, `css`, `author`, `version`, `directive` and `category`. Nearly all have `description`, `isAuxiliary` and `types`. 41 set `"vue": true`.
- `category` values used: `Gameplay`, `Dashboard`, `Debug`, `Telemetry`, `General`, `Photomode`. `types` entries have the form `ui.apps.categories.vehicle_info`, the same form as keys in the official translation table. That they resolve to those translation entries is an inference.
- 39 apps ship `mockdata/snapshot.json`, the preview data for the layout editor added in 0.40.

## Common mistakes

- Putting `modInfo` inside `<script setup>`. It must be in a normal `<script>` block.
- Doing work at the top level of `index.js`. It runs again on every reload, so registrations pile up.
- Generic tab, button or route IDs. They are global, and registering an existing ID replaces someone else's.

## For AI agents

- Before writing a Vue UI mod, read `ui/ui-vue/mods/README.md` and `ui/ui-vue/src/services/uiMods/slots.js` in the user's install. Slot names change between versions.
- Use a mod-specific prefix for every ID (`<modname>-...`).
- Pair every register call in `onLoad` with an unregister in `onUnload`.
- For a gauge on the driving HUD, write a HUD app instead ([[HUD Apps (UI Apps) - Structure & app.json]]).

## Sources

- [S1] `ui/ui-vue/mods/README.md` in the BeamNG.drive 0.40.6.0 install (read-only): install
- [S2] `ui/ui-vue/src/services/uiMods/slots.js`, `ui/modules/apps/*/app.json` in the same install (counts and names only): install
- [S3] BeamNG.drive v0.39 patch notes: https://beamng.com/game/news/patch/beamng-drive-v0-39/ (patch-notes)

<!-- beamgraph:sources:start -->

---

## Sources & verification status

Checked claim by claim on 2026-12-14: 8 confirmed. Anything not listed here has not been checked yet. Full table: [[Verification Ledger]].

**Confirmed**

- Vue UI mods live in /ui/ui-vue/mods/<mod_name>/ and are Vue single-file components compiled at runtime (game install: ui/ui-vue/mods/README.md). Measured: The game's own modding README states the folder and that SFCs are compiled by the runtime.
- A component claims a UI slot through modInfo.uiSlots in a plain <script> block (game install: ui/ui-vue/mods/README.md). Measured: README section 'UI slots'.
- Slot names on 0.40.6.0: test, mainmenu.top, mainmenu.button, vehconfig.parts.bottom, vehconfig.tuning.bottom (game install: ui/ui-vue/src/services/uiMods/slots.js). Measured: MODSLOTS table, 30-line file; names built by joining nested keys with dots.
- The README's path src/services/modManager/slots.js is stale; the file is src/services/uiMods/slots.js (game install: ui/ui-vue/src/services/). Measured: No modManager folder exists; uiMods/ holds compiler.js, index.js, manager.js, meta.js, slots.js, source.js.
- index.js entry point exports onLoad/onUnload; runtime calls onUnload, re-evaluates, then onLoad on reload (game install: ui/ui-vue/mods/README.md). Measured: README section 'Entry point'.
- Pause menu buttons/tabs register through the ui_pause_actions Lua extension; IDs are global (game install: ui/ui-vue/mods/README.md). Measured: README section 'Pause menu'.
- Standalone routes are registered on the Vue side (window.bngRoutes) and the Lua side (ui_router_routeManager.registerModRoutes) (game install: ui/ui-vue/mods/README.md). Measured: README section 'Standalone routes'.
- A Vue UI mod component with modInfo.uiSlots ['mainmenu.top'] mounts at the top of the main menu (game install: in-game test 2026-12-14). Measured: Owner confirmed the button appears and counts clicks, 0.40.6.0.

<!-- beamgraph:sources:end -->
