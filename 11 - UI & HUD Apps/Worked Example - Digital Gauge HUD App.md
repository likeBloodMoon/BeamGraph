---
type: reference
system: ui
researched: 2026-12-14
connects_to:
  - "[[HUD App Data Flow (Streams, bngApi & guihooks)]]"
  - "[[HUD Apps (UI Apps) - Structure & app.json]]"
  - "[[Vehicle Dashboard Screens (HTML Textures)]]"
  - "[[UI Stack & CEF Architecture]]"
  - "[[Vehicle Lua (vlua) & Electrics]]"
  - "[[Vue UI Mods (game README, 0.40.6)]]"
---
# Worked Example - Digital Gauge HUD App

<!-- beamgraph:status:start -->
> [!success] Checked: 2 statements, last on 2026-12-14
> 1 confirmed, 1 corrected after the check. Details in [[#Sources & verification status|the list at the end]].
<!-- beamgraph:status:end -->

> Researched 2026-12-14 · Game version in sources: app format from the official AngularJS tutorial (not version-specific); Vue status from 0.39/0.40 release notes. Inline markers like [S1] point to the Sources list at the end of this note.


This is a minimal, original digital dashboard app: speed, RPM, gear, fuel and boost as text plus one RPM bar. It uses the documented AngularJS app format, because that is the only HUD app format with a public official tutorial [S1].

Since 0.39 Vue is the game's primary UI framework and Angular screens run through a compatibility host [S2], so test this app on your target version. In a 0.40.6.0 install, 59 of 108 stock HUD apps ship `app.vue` and 40 ship `app.js` [S13]. For a Vue version, copy the structure of a stock `app.vue` app. The in-install `ui/ui-vue/mods/README.md` [S2] covers Vue UI mods for menus, which are a separate system ([[Vue UI Mods (game README, 0.40.6)]]). Background: [[HUD Apps (UI Apps) - Structure & app.json]] and [[HUD App Data Flow (Streams, bngApi & guihooks)]].

## Files

```
my_digital_dash.zip
└─ ui/modules/apps/MyDigitalDash/
   ├─ app.json
   ├─ app.js
   └─ app.png        250 x 120 picture for the selector
```

The folder and required files [S1] and the image size [S1] come from the official tutorial.

## app.json

```json
{
  "name": "My Digital Dash",
  "author": "YourHandle",
  "version": "1.0",
  "description": "Speed, RPM, gear, fuel and boost readout",
  "directive": "myDigitalDash",
  "domElement": "<my-digital-dash></my-digital-dash>",
  "css": { "width": "260px", "height": "120px", "bottom": "20px", "right": "20px" },
  "category": "Dashboard",
  "types": ["ui.apps.categories.dashboard"],
  "preserveAspectRatio": true
}
```

- `directive` must equal the name passed to `.directive(...)` in app.js, and `domElement` is that name in lisp-case [S1].
- `css` gives a default size and one vertical plus one horizontal anchor [S1].
- `category` and `types` are not in the official (AngularJS-era) tutorial's key list, but all 108 stock app.json files on 0.40.6.0 carry `category`, and the 0.39+ app selector groups apps by it [S13]. The example sets both, with `types` holding the category translation key (`ui.apps.categories.dashboard`) [S3][S4]. This Angular example has not been loaded in game yet; the Vue starter has.

## app.js

```js
angular.module('beamng.apps')
.directive('myDigitalDash', ['StreamsManager', function (StreamsManager) {
  return {
    restrict: 'EA',
    replace: true,
    template:
      '<div style="font-family:monospace;color:#eee;background:rgba(0,0,0,.6);padding:6px;height:100%">' +
      '  <div style="font-size:2em">{{ speed }} <small>{{ unit }}</small></div>' +
      '  <div>RPM {{ rpm }} · Gear {{ gear }}</div>' +
      '  <div style="height:6px;background:#333"><div style="height:6px;background:#e33;width:{{ rpmPct }}%"></div></div>' +
      '  <div>Fuel {{ fuelPct }}% · Boost {{ boost }} psi</div>' +
      '</div>',
    link: function (scope, element, attrs) {
      var streams = ['electrics'];
      var RPM_FULL_SCALE = 8000;   // set to your car's redline
      var USE_KMH = true;

      scope.unit = USE_KMH ? 'km/h' : 'mph';
      StreamsManager.add(streams);

      scope.$on('$destroy', function () {
        StreamsManager.remove(streams);
      });

      scope.$on('streamsUpdate', function (event, data) {
        var e = data.electrics;
        if (!e) { return; }                       // stream not ready yet
        scope.$evalAsync(function () {
          var ms = e.wheelspeed || 0;             // m/s
          scope.speed  = Math.round(ms * (USE_KMH ? 3.6 : 2.23694));
          scope.rpm    = Math.round(e.rpmTacho || 0);
          scope.rpmPct = Math.min(100, Math.round(100 * (e.rpmTacho || 0) / RPM_FULL_SCALE));
          scope.gear   = (e.gear !== undefined) ? e.gear : '-';
          scope.fuelPct = Math.round(100 * (e.fuel || 0));
          scope.boost  = (e.boost || 0).toFixed(1);
        });
      });
    }
  };
}]);
```

What each part relies on:

- Module `beamng.apps`, `StreamsManager` injection, `restrict: 'EA'`, `replace: true`, `template` and `link(scope, element, attrs)` follow the official tutorial [S1].
- `StreamsManager.add` at start, `StreamsManager.remove` in `$destroy`, values from the `streamsUpdate` event [S1].
- Key names and units (`wheelspeed` m/s, `rpmTacho` rpm, `gear` string, `fuel` 0..1, `boost` PSI) come from the electrics documentation [S5]. The assumption that the `electrics` stream exposes them under the same names comes from the community pattern `streams.electrics.<key>` [S6] (community). Confirm it in DevTools, since streams are not formally documented [S7].
- `scope.$evalAsync` and the guard for a missing `electrics` object are ordinary AngularJS defensive coding. BeamNG does not document them.
- The inline `width:{{ rpmPct }}%` style keeps the example simple. `ng-style` is the more usual AngularJS way.

## Testing it

1. Zip the mod so `ui/` sits at the zip root (no extra top folder), or drop the folder into the user folder's `ui/modules/apps` for quick tests [S1][S8].
2. Start the game with `-cefdev` so the UI devtools are available [S9], and press `Ctrl+U` to open them [S2].
3. Add the app through the HUD Apps layout editor in the Pause menu (0.39+) [S2][S10]. If it is missing, close and reopen the list [S1].
4. In DevTools, log `data.electrics` once inside the handler to see which keys your version actually sends.
5. After editing `app.js`, reload the UI with `F5` [S11].

## Variations

- Settings such as unit choice or redline: add `settings.json` and `require: '^bngApp'`, then use `ctrl.getSettings()` and `ctrl.saveSettings()` [S1].
- Sample data for the 0.40 layout editor preview: `mockdata/snapshot.json` inside the app folder [S12]. Its schema is not documented publicly.
- A gauge drawn on the car's own dashboard screen uses a different system (vehicle HTML textures); see [[Vehicle Dashboard Screens (HTML Textures)]].

## Common mistakes

- `directive`/`domElement` mismatch with app.js [S1].
- No `StreamsManager.remove` on destroy [S1].
- Treating `wheelspeed` as km/h. It is m/s [S5].
- Zipping with an extra folder level or leaving files at the zip root in the wrong structure [S8].

## For AI agents

- Generate exactly three files under `ui/modules/apps/<AppName>/`. Keep the directive name camelCase and domElement lisp-case. Include `category` in app.json: stock 0.40 files all set it.
- Convert speeds from m/s, and keep `fuel` as a 0..1 fraction.
- Guard against a missing `streams.electrics` on the first updates.
- Ask the user for the target game version. On 0.39+, warn that this is the legacy Angular format (still used by 40 of 108 stock apps on 0.40.6.0 [S13]) and offer to model a Vue version on a stock app that ships `app.vue`.
- Put the user's handle, not full legal name, in `author`.

## Sources
- [S1] Creating an app: https://documentation.beamng.com/modding/ui/app_creation/ (official)
- [S2] BeamNG.drive v0.39 Release Notes: https://beamng.com/game/news/patch/beamng-drive-v0-39/ (patch-notes)
- [S3] UI apps (BeamMP docs): https://docs.beammp.com/beamng/dev/modding/ui-apps/ (community)
- [S4] BeamNG/i18n repository: https://github.com/BeamNG/i18n (official-github)
- [S5] Electrics: https://documentation.beamng.com/modding/vehicle/vehicle_system/electrics/ (official)
- [S6] Help with streams in UI (forum, 2017): https://www.beamng.com/goto/post?id=649854 (community)
- [S7] Documentation feedback thread (stenyak, BeamNG Team): https://beamng.com/goto/post?id=1695349 (staff-post)
- [S8] Mod Support: https://documentation.beamng.com/modding/mod-support/ (official)
- [S9] Launch Arguments: https://documentation.beamng.com/modding/programming/launch_arguments/ (official)
- [S10] Long Time, Now See v0.39 (blog): https://beamng.com/game/news/blog/beamng-drive-v0-39/ (patch-notes)
- [S11] Virtual Machines: https://documentation.beamng.com/modding/programming/virtualmachines/ (official)
- [S12] BeamNG.drive v0.40 Release Notes: https://beamng.com/game/news/patch/beamng-drive-v0-40/ (patch-notes)
- [S13] Install check, game 0.40.6.0 (read-only count of `ui/modules/apps`, 2026-12-14): `sources/claims/M-install-ui-0.40.6.json` (install)

<!-- beamgraph:sources:start -->

---

## Sources & verification status

Checked claim by claim on 2026-12-14: 1 partly right, 1 confirmed. Anything not listed here has not been checked yet. Full table: [[Verification Ledger]].

**Partly right**

- Worked example uses only documented Angular app API and electrics keys. ([official docs](https://documentation.beamng.com/modding/ui/app_creation/))

**Confirmed**

- Mods must not leave files at zip root or add extra folder layers. ([official docs](https://documentation.beamng.com/modding/mod-support/))

<!-- beamgraph:sources:end -->
