---
type: level-system
system: levels
file: "items.level.json (TimeOfDay / ScatterSky) & celestial.json"
connects_from:
  - "[[Level Structure & items.level.json]]"
  - "[[Mod Migration Guide (v0.37 to v0.40)]]"
connects_to:
  - "[[main.materials.json (PBR 1.5)]]"
  - "[[Performance & Optimization Checklist]]"
  - "[[World Editor Basics, Scene Objects & Lighting]]"
---

# Sky, Atmosphere & Lighting (`v0.39+`)

<!-- beamgraph:status:start -->
> [!success] Checked: 13 statements, last on 2026-12-12
> 10 confirmed, 3 corrected after the check. 1 of them measured in a game install. Details in [[#Sources & verification status|the list at the end]].
<!-- beamgraph:status:end -->

See also: [[World Editor Basics, Scene Objects & Lighting]] (TimeOfDay time values, LevelInfo, lights).

Outdoor level lighting has long used one `TimeOfDay` and one `ScatterSky` object (both Torque3D classes). Since BeamNG.drive v0.39 they drive a physically based sky and night sky, which the docs describe as calibrated against JSON sky profiles that `core_celestial` loads. Most levels can leave the profile unset and use the built-in Earth defaults; no official level in 0.40.6.0 sets its own profile (see below).

## What `TimeOfDay` and `ScatterSky` each do

- `TimeOfDay` holds the main controls: local clock time (`time`, `startTime`), `latitude`, `longitude`, the calendar date (`year`, `month`, `day`), `utcOffset`, `dstRule` and an optional `celestialProfile`. Official levels in 0.40.6.0 set `utcOffset` on 13 of 19 `TimeOfDay` objects and `day` on 4; none sets `year` or `month`.
- `ScatterSky` renders the atmosphere: physically based sky scattering, sky ambient lighting, celestial bodies, the night sky and debug overlays. Older pre-0.39 day-sky fields can still appear in saved levels, but new levels should use the current atmosphere and celestial fields.
- Install check (0.40.6.0): no official level writes any `atmo*` field on `ScatterSky`, and all 19 still carry older fields such as `mieScattering` and `ambientScale` ([[What Official Content Uses (game 0.40.6.0)]]). The legacy fields are normal in shipped levels, so they do not only show up in old saves.
- Only `azimuth` and `elevation` are networked fields on `ScatterSky`. To change any other field, apply it through the World Editor or reload the level object.

## Packaging custom sky profiles (`celestialProfile`)

> Checked against game 0.40.6.0: no official level sets `celestialProfile` on its `TimeOfDay` object or ships a `celestial.json`. The shared profiles `earth.json` and `mars.json` exist in `gameengine.zip` under `art/skies/profiles/`, and the Lua names `celestialProfile` and `core_celestial` exist. The game Lua (`lua/ge/extensions/core/celestial.lua`) does implement the lookup: it first takes `TimeOfDay.celestialProfile` (a bare name becomes `/art/skies/profiles/<name>.json`, a value with a `/` is used as a path, and the file must exist), then falls back to a `celestial.json` in the level folder next to the mission file. With neither, no profile is loaded. Official levels just do not use it.

Put atmosphere presets in a JSON sky profile instead of overriding raw values across dozens of level fields. There are three ways to select one:
1. Set `TimeOfDay.celestialProfile` to a bare name (e.g. `"earth"`, which resolves to `/art/skies/profiles/<name>.json`).
2. Set `TimeOfDay.celestialProfile` to a direct VFS JSON path.
3. Place a level-local `celestial.json` next to the level's mission file.

## Calibration checklist

These steps help avoid blown-out skies and broken night lighting.

- Use one primary `TimeOfDay` and one primary `ScatterSky` per outdoor level.
- Tune camera exposure first, before raising sky, moon, star or local light intensities. Use EV offsets sparingly, because they break the calibrated relation between the sky elements.
- Check cloud and fog layers at the Low, Normal and High cloud quality presets.
- Judge the softness of the sun shadow penumbra at Lighting Quality: Ultra.
- Turn the constellation debug overlays off before you pack a release.

<!-- beamgraph:sources:start -->

---

## Sources & verification status

Checked claim by claim on 2026-12-12: 3 partly right, 10 confirmed. Anything not listed here has not been checked yet. Full table: [[Verification Ledger]].

**Partly right**

- Modern sky/lighting model (TimeOfDay + ScatterSky + celestial profiles) starts with v0.39 ([patch notes](https://beamng.com/game/news/patch/beamng-drive-v0-39) § Graphics / Sky). **Correction:** TimeOfDay and ScatterSky are long-standing Torque3D classes. What v0.39 added is the physically based sky and night sky they now drive, calibrated by celestial profiles.
- Tune exposure first; large EV offsets break calibrated balance with vehicle emissiveIntensityNits headlights ([official docs](https://documentation.beamng.com/modding/lighting/sky/) § Exposure). **Correction:** Drop the headlight emissiveIntensityNits link (unsourced).
- Legacy pre-0.39 day-sky fields may appear in old levels; author against modern fields ([official docs](https://documentation.beamng.com/modding/levels/level_classes/skyweather/) § Legacy fields). **Correction:** Older ScatterSky fields are not limited to old saves: in game 0.40.6.0 all 19 official ScatterSky objects carry mieScattering and ambientScale and none writes an atmo* field (install, What Official Content Uses (game 0.40.6.0)). Docs (https://documentation.beamng.com/modding/levels/level_classes/skyweather/) still name the atmo* fields as the current authoring controls.

**Confirmed**

- TimeOfDay holds time, latitude, longitude, date, UTC offset and optional celestialProfile ([official docs](https://documentation.beamng.com/modding/levels/level_classes/tod/) § Fields)
- ScatterSky renders scattering, sky ambient, celestial bodies, night sky, debug overlays ([official docs](https://documentation.beamng.com/modding/levels/level_classes/skyweather/) § ScatterSky)
- Only azimuth and elevation are networked ScatterSky fields ([official docs](https://documentation.beamng.com/modding/levels/level_classes/skyweather/) § Networked fields)
- celestialProfile bare name -> /art/skies/profiles/<name>.json; direct path; or level-local celestial.json beside mission file ([official docs](https://documentation.beamng.com/modding/lighting/sky/) § Profile resolution)
- Use one primary TimeOfDay and one primary ScatterSky per outdoor level ([official docs](https://documentation.beamng.com/modding/levels/level_classes/skyweather/) § Recommended setup)
- Validate clouds/fog at Low, Normal, High cloud quality ([official docs](https://documentation.beamng.com/modding/levels/level_classes/skyweather/) § Cloud quality)
- Judge sun shadow penumbra at Lighting Quality Ultra ([official docs](https://documentation.beamng.com/modding/levels/level_classes/skyweather/) § Lighting quality)
- Keep constellation debug overlays off before release ([official docs](https://documentation.beamng.com/modding/lighting/sky/) § Overlays)
- Sky profiles loaded by core_celestial ([official docs](https://documentation.beamng.com/modding/levels/level_classes/tod/) § Relationship to ScatterSky)
- TimeOfDay.celestialProfile or a level-local celestial.json selects the sky profile (game install: lua/ge/extensions/core/celestial.lua resolveProfilePath; gameengine.zip art/skies/profiles). Measured: celestial.lua uses TimeOfDay.celestialProfile first (bare name maps to /art/skies/profiles/<name>.json, or a path), then celestial.json in the level folder. No official level uses either.

<!-- beamgraph:sources:end -->
