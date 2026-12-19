---
type: reference
system: ui
researched: 2026-12-14
connects_to:
  - "[[HUD App Data Flow (Streams, bngApi & guihooks)]]"
  - "[[Mod Folder Anatomy & VFS]]"
  - "[[UI Stack & CEF Architecture]]"
  - "[[Virtual Machines (VLUA, GELUA & UI)]]"
  - "[[Translations & Locales for Mods]]"
  - "[[Vue UI Mods (game README, 0.40.6)]]"
---
# HUD Apps (UI Apps) - Structure & app.json

<!-- beamgraph:status:start -->
> [!success] Checked: 34 statements, last on 2026-12-14
> 31 confirmed, 3 corrected after the check. 8 of them measured in a game install. Details in [[#Sources & verification status|the list at the end]].
<!-- beamgraph:status:end -->

> Researched 2026-12-14 · Game version in sources: app-creation page not version-specific (last modified Aug 2025, site nav shows 0.40.2.0); UI changes from 0.39 and 0.40 release notes. Inline markers like [S1] point to the Sources list at the end of this note.


A HUD app (called a "UI app" before 0.39) is a small HTML/JavaScript widget drawn over the game, such as a speedometer, a pedal display or a debug readout. Players add them to a screen layout and can move and resize them. Use this note when you want to ship your own on-screen widget in a mod, for example a digital gauge that reads live vehicle data. The official tutorial still describes the older AngularJS way of building an app. The game itself has been moving to Vue since around 0.34 and made Vue its primary UI framework in 0.39, so read the "Angular vs Vue" section before you start.
For the overall UI stack (CEF, Vue, Angular, ImGui) see [[UI Stack & CEF Architecture]].

## Naming: UI apps became HUD apps in 0.39

- In 0.39, "UI Apps" were renamed "HUD Apps" because they are part of the gameplay HUD, not interface-wide modules [S4].
- In 0.39 the HUD app management screen and the layout editor were ported to Vue, with a controller-first flow for browsing, adding, positioning and configuring apps [S4]. The layout editor now lives in the Pause menu's System tab [S5].
- Since 0.39 all UI layouts can be opened and edited at any time, not only a subset [S4].
- Since 0.40 the HUD apps list shows thumbnails, and an app can ship sample data in `mockdata/snapshot.json`, which the layout editor displays [S6].

## Angular vs Vue: what the sources say

- The official "Creating an app" tutorial says apps use AngularJS 1.5.8 and that every app is a directive registered in the `beamng.apps` Angular module [S1].
- The 0.39 release notes say Vue is now the primary UI framework, and that legacy Angular screens still run through an Angular host while they are migrated [S4].
- The same notes tell modders to start from `ui/ui-vue/mods/README.md` in the game install. It covers folder setup, Vue single-file components, `index.js` load/unload hooks, Pause-menu tabs, rail buttons and routes [S4].
- 0.40 deprecated `createVueApp` (it now logs a warning) in favour of `.vue` files, removed the `v-bng-panel` directive (breaking), and added the drag-and-drop directives `v-bng-drag-container` and `v-bng-drag-item` [S6].
- Several official HUD apps were ported to Vue in 0.39 (AI Control, Race Countdown, Bus Line, Weight Distribution) [S4]. 0.40 rebuilt more apps for performance (for example Simple Digital Speedometer and Simple Pedals); the notes do not name the framework [S6].
- BeamNG staff on the forum said in 2023 and 2024 that the game was slowly moving to Vue and advised against investing everything in AngularJS [S7][S8].
- The Known Issues page has carried a notice since 0.34 that mods adding custom buttons to the main menu must be updated for the new Vue system [S9].

In practice, the Angular directive format from the official tutorial is the only HUD-app format with a public step-by-step guide. The release notes do not say whether Angular HUD apps from mods are still loaded in 0.40, so test in your target version.

What a 0.40.6.0 install shows (read-only count, 2026-12-14) [S16]:

- 108 official HUD app folders have an `app.json`. 59 ship `app.vue` and 40 ship `app.js` (Angular), so Vue apps are now the majority.
- 41 of the 108 `app.json` files set `"vue": true`.
- The in-install `ui/ui-vue/mods/README.md` describes Vue UI mods (menu slots, pause-menu actions, routes), a separate system from HUD apps; see [[Vue UI Mods (game README, 0.40.6)]]. It has no step-by-step HUD app guide, so for a Vue HUD app compare against a stock app that ships `app.vue`.

## Folder layout inside a mod

The official tutorial tells you to copy the app folder into `<Userfolder>\ui\modules\apps`, after which the app shows up in the app list (you may need to close and reopen the list once) [S1]. In a mod zip the same virtual path is used, so the app lives at:

```
<your_mod>.zip
└─ ui/modules/apps/<AppName>/
   ├─ app.js        all app code (Angular; official tutorial). Stock Vue apps ship app.vue instead [S16]
   ├─ app.json      metadata (required)
   ├─ app.png       picture shown in the app selector (required)
   ├─ settings.json optional, saved app settings
   └─ app.html      optional, community pattern (see below)
```

- The three required parts are `app.js`, `app.json` and `app.png` [S1]. That list comes from the Angular tutorial. In 0.40.6.0, 59 of 108 stock apps ship `app.vue` instead of `app.js` [S16].
- The recommended `app.png` size is 250 x 120 px [S1].
- An optional `settings.json` in the app folder holds per-app settings. It is read with `ctrl.getSettings()` and written with `ctrl.saveSettings(...)` (see [[HUD App Data Flow (Streams, bngApi & guihooks)]]) [S1].
- The community BeamMP docs use the folder form `ui\modules\apps\<AppName>\` and put the markup in a separate `app.html`, loaded via the directive's `templateUrl` [S2] (community). The official tutorial puts the markup in a `template` string inside `app.js` instead [S1].
- The game's own apps sit in the install under `ui/modules/apps`, and both staff and community suggest reading them as working examples [S8][S7].

See [[Mod Folder Anatomy & VFS]] for how mod zips overlay the game's virtual file system.

## app.json fields

Documented as required by the official tutorial [S1]:

| Key | Meaning |
|---|---|
| `name` | Name shown to the player |
| `author` | App author(s) |
| `version` | Version number |
| `description` | Short description |
| `directive` | Name of the Angular directive in `app.js`. Must match exactly |
| `domElement` | HTML tag that hosts the app: the directive name converted from camelCase to lisp-case, e.g. `myApp` becomes `<my-app></my-app>` |
| `css` | Default placement: `width`, `height`, plus one of `top`/`bottom` and one of `left`/`right` to pick the screen corner the app anchors to |

Other keys seen in sources:

- `preserveAspectRatio` (boolean) appears in the official example but is not explained [S1].
- `types` appears in the community BeamMP example with a value like `"ui.apps.categories.debug"`, and `css` there also carries `min-width` and `min-height` [S2] (community). The official translation table contains keys `ui.apps.categories.<category>` [S10]. The 0.40.6.0 install shows that stock `types` values have the form `ui.apps.categories.*` (106 of 108 files have `types`) [S16]. It shows the format only, not that each value resolves to a translation entry.
- Keys found in all 108 stock `app.json` files on 0.40.6.0: `name`, `author`, `version`, `directive`, `domElement`, `css`, `category` [S16]. `description` and `isAuxiliary` are in 107, `interactive` in 98 [S16]. `category` values seen: `Gameplay`, `Dashboard`, `Debug`, `Telemetry`, `General`, `Photomode` [S16].
- `"vue": true` is set in 41 stock files [S16]. The tutorial does not mention it; copy the pattern from a stock Vue app.
- 39 stock apps ship `mockdata/snapshot.json` for the layout editor preview [S16].

The tutorial warns that a typo or a missing field can stop the app from working [S1].

## Adding the app to the screen

- Once the files are in place the app appears in the app selection list [S1].
- The older Getting Started page (last modified March 2025) describes the pre-0.39 flow: ESC, then "UI Apps" to enter UI Edit mode, then "Add App". Each app can appear only once per layout, and different activities load different predefined layouts [S3].
- In 0.39 and later, use the HUD Apps layout editor in the Pause menu [S4][S5]. The 0.39 notes describe the selectors (vehicle, level, gameplay, app) as sharing a grid flow with search [S4].

## Debugging

- Launch argument `-cefdev` turns on developer tools for the HTML UI [S11].
- `Ctrl+U` opens the CEF DevTools; 0.39 fixed the right-click context menu inside them [S4].
- A BeamNG programmer described opening the console by running `toggleCEFDevConsole()` in the GE Lua console (2021) [S12] (staff post).
- `F5` reloads the main UI [S13]. A community post says F5 or Shift+F5 reloads after editing JS files [S15] (community).
- In DevTools, a community member checks `angular.version` and `Vue.version` to see which framework versions are loaded [S15] (community).
- 0.39 also added a World Editor tool that opens a UI console for a specific vehicle UI texture [S14].

## Common mistakes

- `directive` in app.json does not match the directive name in app.js, or `domElement` is not the lisp-case form of it [S1].
- Typos or missing required keys in app.json [S1].
- Following the pre-0.39 "UI Apps" sidebar instructions on a 0.39+ install. The editor moved to the Pause menu [S4][S5].
- Main-menu button mods written for the Angular menu stop working since the Vue menu [S9].
- Using `v-bng-panel` or `createVueApp` in Vue code for 0.40 [S6].

## For AI agents

- Path: `ui/modules/apps/<AppName>/` with `app.js`, `app.json`, `app.png` (250x120). Optional `settings.json`, optional `mockdata/snapshot.json` (0.40+).
- app.json required keys: `name`, `author`, `version`, `description`, `directive`, `domElement`, `css`. Check `directive` and `domElement` agree (camelCase to lisp-case). Stock 0.40 files also all set `category`; include it.
- Ask which game version the user targets. For a Vue HUD app on 0.39+, open a stock app that ships `app.vue` (and its `app.json`, which may set `"vue": true` and `category`) in the user's install, and do not guess Vue APIs. `ui/ui-vue/mods/README.md` covers Vue UI mods (menus), not HUD apps; see [[Vue UI Mods (game README, 0.40.6)]].
- Compare against a stock app in the user's install (`ui/modules/apps/`) for current conventions, but do not copy its code into the mod.
- Debug with `-cefdev` and `Ctrl+U`, and reload with F5.
- Never put the user's full real name in `author` unless they ask. Use their handle.

## Sources
- [S1] Creating an app: https://documentation.beamng.com/modding/ui/app_creation/ (official)
- [S2] UI apps (BeamMP docs): https://docs.beammp.com/beamng/dev/modding/ui-apps/ (community)
- [S3] User Interface (Getting Started): https://documentation.beamng.com/getting_started/user_interface (official)
- [S4] BeamNG.drive v0.39 Release Notes: https://beamng.com/game/news/patch/beamng-drive-v0-39/ (patch-notes)
- [S5] Long Time, Now See v0.39 (blog): https://beamng.com/game/news/blog/beamng-drive-v0-39/ (patch-notes)
- [S6] BeamNG.drive v0.40 Release Notes: https://beamng.com/game/news/patch/beamng-drive-v0-40/ (patch-notes)
- [S7] Simple UI App (forum thread, reply by daniel-w, BeamNG Team): https://www.beamng.com/threads/simple-ui-app.94704 (staff-post)
- [S8] Tutorials for UI App creation? (forum, daniel-w BeamNG Team; tips from community): https://beamng.com/goto/post?id=1736302 (staff-post / community)
- [S9] Known Issues: https://documentation.beamng.com/known-issues/ (official)
- [S10] BeamNG/i18n repository (en-US.json): https://github.com/BeamNG/i18n (official-github)
- [S11] Launch Arguments: https://documentation.beamng.com/modding/programming/launch_arguments/ (official)
- [S12] Forum thread on CEF hardware acceleration (angelo234, BeamNG Team): https://beamng.com/goto/post?id=1378616 (staff-post)
- [S13] Virtual Machines: https://documentation.beamng.com/modding/programming/virtualmachines/ (official)
- [S14] BeamNG.drive v0.39 Release Notes (tools section): https://beamng.com/game/news/patch/beamng-drive-v0-39/ (patch-notes)
- [S15] Documentation feedback thread (posts by onics, community; replies by stenyak, BeamNG Team): https://beamng.com/goto/post?id=1695349 (community)
- [S16] Install check, game 0.40.6.0 (read-only count of `ui/modules/apps`, 2026-12-14): `sources/claims/M-install-ui-0.40.6.json` (install)

<!-- beamgraph:sources:start -->

---

## Sources & verification status

Checked claim by claim on 2026-12-14: 3 partly right, 31 confirmed. Anything not listed here has not been checked yet. Full table: [[Verification Ledger]].

**Partly right**

- preserveAspectRatio appears in the official example but is undefined. ([official docs](https://documentation.beamng.com/modding/ui/app_creation/))
- toggleCEFDevConsole() in GE Lua console opens the CEF devtools. ([BeamNG staff (forum)](https://beamng.com/goto/post?id=1378616))
- angular.version and Vue.version in DevTools show loaded framework versions. ([community](https://beamng.com/goto/post?id=1695349))

**Confirmed**

- UI apps were renamed HUD apps in 0.39. ([patch notes](https://beamng.com/game/news/patch/beamng-drive-v0-39/))
- In 0.39 HUD app management and the layout editor were ported to Vue with a controller-first flow. ([patch notes](https://beamng.com/game/news/patch/beamng-drive-v0-39/))
- The HUD app layout editor is in the Pause menu System tab (0.39+). ([patch notes](https://beamng.com/game/news/blog/beamng-drive-v0-39/))
- Since 0.39 all UI layouts can be accessed and edited at any time. ([patch notes](https://beamng.com/game/news/patch/beamng-drive-v0-39/))
- Since 0.40 HUD apps can ship sample data in mockdata/snapshot.json shown by the layout editor. ([patch notes](https://beamng.com/game/news/patch/beamng-drive-v0-40/))
- The official tutorial says apps use AngularJS 1.5.8 and are directives in module beamng.apps. ([official docs](https://documentation.beamng.com/modding/ui/app_creation/))
- Vue became the primary UI framework in 0.39; legacy Angular screens run through an Angular host. ([patch notes](https://beamng.com/game/news/patch/beamng-drive-v0-39/))
- Modders should start Vue UI mods from ui/ui-vue/mods/README.md in the install. ([patch notes](https://beamng.com/game/news/patch/beamng-drive-v0-39/))
- 0.40 deprecated createVueApp, removed v-bng-panel and added v-bng-drag-container/v-bng-drag-item. ([patch notes](https://beamng.com/game/news/patch/beamng-drive-v0-40/))
- BeamNG staff said the UI is slowly moving to Vue and advised not to invest everything in AngularJS. ([BeamNG staff (forum)](https://beamng.com/goto/post?id=1736302))
- Main-menu button mods must be updated for the Vue system (known issue since 0.34). ([official docs](https://documentation.beamng.com/known-issues/))
- Copying an app folder to <Userfolder>/ui/modules/apps makes it appear in the app list, possibly after reopening the list. ([official docs](https://documentation.beamng.com/modding/ui/app_creation/))
- Required app files are app.js, app.json and app.png; recommended png size 250x120. ([official docs](https://documentation.beamng.com/modding/ui/app_creation/))
- Community guide puts markup in a separate app.html loaded via templateUrl. ([community](https://docs.beammp.com/beamng/dev/modding/ui-apps/))
- app.json required fields: name, author, version, description, directive, domElement, css. ([official docs](https://documentation.beamng.com/modding/ui/app_creation/))
- domElement is the directive name converted from camelCase to lisp-case. ([official docs](https://documentation.beamng.com/modding/ui/app_creation/))
- css holds width, height and a top/bottom plus left/right anchor pair. ([official docs](https://documentation.beamng.com/modding/ui/app_creation/))
- Community example app.json has a types key like ui.apps.categories.debug. ([community](https://docs.beammp.com/beamng/dev/modding/ui-apps/))
- types maps to official ui.apps.categories.* translation keys (inference). (game install: ui/modules/apps/*/app.json: 108 files, 106 have types, all 106 use ui.apps.categories.* values). Measured: Stock types arrays literally hold ui.apps.categories.<x> keys (vehicle_info 31, debug 23, racing 15...). Not an inference.
- Pre-0.39 docs describe ESC > UI Apps > Add App, one instance per layout, activity-based layouts. ([official docs](https://documentation.beamng.com/getting_started/user_interface))
- Launch argument -cefdev enables HTML UI developer tools. ([official docs](https://documentation.beamng.com/modding/programming/launch_arguments/))
- Ctrl+U opens CEF DevTools; context menu fixed in 0.39. ([patch notes](https://beamng.com/game/news/patch/beamng-drive-v0-39/))
- F5 reloads the main UI. ([official docs](https://documentation.beamng.com/modding/programming/virtualmachines/))
- 0.39 added a World Editor tool to open a UI console for a vehicle UI texture. ([patch notes](https://beamng.com/game/news/patch/beamng-drive-v0-39/))
- Of 108 official HUD apps with app.json, 59 ship app.vue and 40 ship app.js (game install: ui/modules/apps/*). Measured: 117 app folders, 108 with app.json; file listing counted.
- All 108 official app.json files have domElement, name, css, author, version, directive, category; 41 set vue: true (game install: ui/modules/apps/*/app.json). Measured: Key counts over 108 files; description 107, isAuxiliary 107, types 106, interactive 98.
- Official app.json category values: Gameplay, Dashboard, Debug, Telemetry, General, Photomode; types are ui.apps.categories.* keys (game install: ui/modules/apps/*/app.json). Measured: Gameplay 43, Dashboard 25, Debug 18, Telemetry 15, General 5, Photomode 2.
- 39 official apps ship mockdata/snapshot.json for the layout editor preview (game install: ui/modules/apps/*/mockdata/). Measured: snapshot.json present in 39 app folders.
- 9 official app folders set "vue": true with no app.vue beside app.json, and 9 folders have no app.json (game install: ui/modules/apps/*). Measured: BeamGraph's new HUD app checks run over the official apps folder.
- The Vue HUD app starter is listed under Dashboard in the HUD app selector with its app.png preview (game install: in-game screenshot 2026-12-14). Measured: Test mod bgtest_starters_likebloodmoon on 0.40.6.0.
- The Vue HUD app starter (useStreams on the electrics stream) shows live speed and gear in game (game install: in-game test 2026-12-14). Measured: Owner confirmed km/h and gear update while driving, 0.40.6.0.

<!-- beamgraph:sources:end -->
