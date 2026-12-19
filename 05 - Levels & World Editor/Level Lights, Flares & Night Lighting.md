---
type: level-system
system: levels
file: "items.level.json (PointLight / SpotLight) / lights.datablocks.json"
connects_from:
  - "[[World Editor Basics, Scene Objects & Lighting]]"
  - "[[Level Structure & items.level.json]]"
connects_to:
  - "[[Sky, Atmosphere & Lighting (v0.39+)]]"
  - "[[TSStatic & Forest System]]"
  - "[[Datablocks, Particles & Precipitation]]"
  - "[[GlowMaps & Vehicle Lighting]]"
---

# Level Lights, Flares & Night Lighting

<!-- beamgraph:status:start -->
> [!success] Checked: 27 statements, last on 2026-12-19
> 26 confirmed, 1 corrected after the check. 3 of them measured in a game install. Details in [[#Sources & verification status|the list at the end]].
<!-- beamgraph:status:end -->

[[World Editor Basics, Scene Objects & Lighting]] gives the basics: `PointLight` and `SpotLight`, `intensity` with `intensityUnit` (lm or cd), and inverse-square falloff since 0.39. Sun, sky and exposure are in [[Sky, Atmosphere & Lighting (v0.39+)]].

## Light fields

`PointLight` defaults to lumens and `SpotLight` to candelas. `radius` (point) and `range` (spot) only clamp how far a light contributes. They do not define a custom falloff curve.

Fields shared by both classes (`LightBase`): `isEnabled`, `color`, `intensity`, `intensityUnit`, `brightness` (legacy), `castShadows`, `priority`, `sourceRadius`, `cookie`, `animate`, `animationType`, `animationPeriod`, `animationPhase`, `flareType`, `flareScale`.

`sourceRadius` (since 0.40) is the emitting radius in meters, used to soften clustered shadows:

| Value | Shadow |
| :--- | :--- |
| `-1` (default) | Legacy filtering |
| `0` | Hard shadows |
| above `0` | Distance-aware penumbra |

It does not change range or intensity.

### `SpotLight` cone

- `range` is the cone length in meters. `innerAngle` is the full-intensity cone, `outerAngle` the angle where light fades to nothing, both in degrees. `innerAngle` is clamped so it never exceeds `outerAngle`.
- In `cd`, widening the cone does not lower the center-beam value. In `lm`, the same flux spreads over a wider cone and the beam looks weaker.
- Rough check for a spotlight aimed at a surface: lux ≈ candela / distance². The docs example: 25,000 cd at 25 m gives about 40 lux.

### Cookies, IES and scale

- A cookie is a projected grayscale mask. White passes full light, 50% gray about half, black blocks it. It shapes the beam and leaves the physical intensity alone.
- The IES Cookie Importer turns an IES file into a cookie texture. Intensity stays controlled by `lm` or `cd`.
- Lights have no `scale` field in the Inspector. Size comes from `radius`, or from `range`, `innerAngle` and `outerAngle`. Editor scaling may write those fields, but saved content should set them directly.

> Checked against game 0.41.0.0: official levels contain 4,566 `PointLight` and 9,631 `SpotLight` objects. 196 of them set `flareType` and 29 set `cookie`.

## `LightAnimData`

Lights name a `LightAnimData` datablock to animate. It has four channels: brightness (one value), color (RGB), offset (meters, per axis) and rotation (degrees, per axis).

Each channel uses the same pattern. `brightnessA` is the value for letter `a`, `brightnessZ` the value for `z`. `brightnessKeys` is a string of letters `a` to `z` (case-insensitive); letters in between interpolate linearly. The string plays over `brightnessPeriod` seconds. `brightnessSmooth` chooses gliding or stepping between keys. A channel with empty keys or a period of 0 does not animate.

The color, offset and rotation channels (`colorA`, `offsetKeys`, `rotPeriod` and so on) take arrays of three, one entry per axis or color channel, including the `*Smooth` flags.

## `LightFlareData`

A flare is a lens effect drawn from one sprite sheet. It adds no real light, so light the scene with the light's own intensity. Lights reference a flare with `flareType` and scale it with `flareScale`.

| Field | Default | Notes |
| :--- | :--- | :--- |
| `flareEnabled` | true | Turns the flare off for every light that uses it. |
| `flareTexture` | `""` | Sprite sheet for all elements. |
| `overallScale` | 1 | Size multiplier for all elements. |
| `occlusionRadius` | 0 | Above 0: GPU occlusion query with smooth fading. 0: simple raycasts. |
| `renderReflectPass` | true | Draws the corona elements in reflection passes. |
| `Elements` | `[]` | Up to 20 elements. |

Element fields: `elementRect` (pixel rectangle in the sheet), `elementDist`, `elementScale`, `elementTint`, `elementRotate`, `elementUseLightColor` (takes the light's color in place of `elementTint`). `elementDist` places the element on the flare axis: `0` sits on the light (corona), `1` at screen center, `2` mirrored across the center. `-1` marks an unused slot and ends the list.

> Checked against game 0.41.0.0: the core files define 18 `LightFlareData` and 8 `LightAnimData` blocks, in `art/datablocks/lights.datablocks.json` and `core/art/datablocks/lights.datablocks.json`.

## Night lighting

`core_environment` switches level lights and glowing meshes between a day and a night state. It scans for:

- `PointLight`, `SpotLight` and other `LightBase` objects with `nightLight`,
- lights with `dayIntensity` or `nightIntensity`,
- `TSStatic` meshes with `nightEmissive`, and `TSStatic` meshes linked to lights through `child`.

The list refreshes when a mission starts, when you leave the editor, and when you edit Night Lighting fields in the Inspector. The switch is a hard change with no fade. Lua can read the state with `core_environment.getLightState()`.

### Fields

| Field | On | Meaning |
| :--- | :--- | :--- |
| `nightLight` | lights | Puts the light under automatic control. Accepted true values: `1`, `true`, `yes`, `on`. |
| `dayIntensity` / `nightIntensity` | lights | `intensity` for each period, in the light's unit. If only one is set, only that period changes. |
| `nightEmissive` | `TSStatic` | Sets the mesh `instanceColor` RGB to the emissive color at night and to black by day. Alpha is kept. The mesh should support instance color and normally uses `useInstanceRenderData`. |
| `nightEmissiveColor` | `TSStatic` | `"0.74 0.88 1"` (normalized) or `"189 225 255"` (8-bit style). |
| `child`, `child1`, `child2`… | `TSStatic` | Names of linked lights, separated by spaces or commas, up to 256 indexed fields. The first linked light's color overrides `nightEmissiveColor`. |

Save controlled lights switched off: `"isEnabled": false` with `"nightLight": "1"`. These are dynamic fields stored in `items.level.json`. The Inspector edits them in its Night Lighting section, for a selection of one object type. Before saving, the system applies the daytime state so the night preview is not written to the file. The registry stores object IDs, so renaming a linked light means updating the mesh's `child` field.

### Night window

By default night runs from the calculated sunset to sunrise. To override it, set `nightLightsNightStart` and `nightLightsNightEnd` as dynamic fields on `theLevelInfo`, in `TimeOfDay` units (0.25 ≈ 18:00, 0.75 ≈ 06:00). The window can wrap past midnight. If only one field is set, the other uses its default (0.25 for start, 0.75 for end). Equal start and end values turn automatic night lighting off.

West Coast USA keeps its night lights under `levels/west_coast_usa/main/MissionGroup/nightlights/`, in subfolders by fixture type. It is the reference to copy from.

> Checked against game 0.41.0.0: 8 official levels have lights with a true `nightLight` (11,804 lights in total, 8,188 of them in Italy and 3,253 in West Coast USA), and 5,662 `TSStatic` objects set `nightEmissive`. No official `LevelInfo` sets `nightLightsNightStart` or `nightLightsNightEnd`.

## Example

A street lamp mesh and its light, two lines in `items.level.json`. Names and values are illustrative.

```json
{"class": "SpotLight", "name": "myLevel_lamp01_light", "__parent": "nightlights",
 "position": [210.5, -88.2, 36.4], "isEnabled": false, "nightLight": "1",
 "intensity": 4000, "intensityUnit": "cd", "range": 18, "innerAngle": 50, "outerAngle": 80,
 "color": [1, 0.85, 0.65, 1], "sourceRadius": 0.1}
{"class": "TSStatic", "name": "myLevel_lamp01", "__parent": "nightlights",
 "shapeName": "/levels/my_level/art/shapes/lamp.dae", "position": [210.5, -88.2, 30],
 "useInstanceRenderData": true, "nightEmissive": "1", "child": "myLevel_lamp01_light"}
```

The mesh takes its night glow color from the linked light. Vehicle lights work differently; see [[GlowMaps & Vehicle Lighting]].

<!-- beamgraph:sources:start -->

---

## Sources & verification status

Checked claim by claim on 2026-12-19: 1 partly right, 26 confirmed. Anything not listed here has not been checked yet. Full table: [[Verification Ledger]].

**Partly right**

- Night window: sunset to sunrise by default; nightLightsNightStart/End on theLevelInfo (0.25 ~ 18:00, 0.75 ~ 06:00); wraps midnight; single field falls back to default; equal values disable. ([official docs](https://documentation.beamng.com/modding/levels/night_lighting/) § Time of day window). **Correction:** Report omitted that the fallback defaults are 0.25 and 0.75 and that the window can wrap past midnight; fields sit on theLevelInfo.

**Confirmed**

- PointLight defaults to lumens, SpotLight to candelas; radius/range only clamp contribution, no custom falloff curve. ([official docs](https://documentation.beamng.com/modding/levels/level_classes/lights/) § Overview)
- LightBase shared field list. ([official docs](https://documentation.beamng.com/modding/levels/level_classes/lights/) § Common LightBase fields)
- sourceRadius (0.40+): -1 legacy default, 0 hard, >0 penumbra; no change to range or intensity. ([official docs](https://documentation.beamng.com/modding/levels/level_classes/lights/) § Common LightBase fields)
- SpotLight range, innerAngle, outerAngle; innerAngle clamped to outerAngle. ([official docs](https://documentation.beamng.com/modding/levels/level_classes/lights/) § SpotLight fields)
- In cd the cone width does not lower centre intensity; in lm a wider cone spreads the flux. ([official docs](https://documentation.beamng.com/modding/levels/level_classes/lights/) § Cone angle and intensity)
- lux ~ cd / distance^2; 25,000 cd at 25 m ~ 40 lux. ([official docs](https://documentation.beamng.com/modding/levels/level_classes/lights/) § Cone angle and intensity)
- Cookies are grayscale masks: white full, 50% gray half, black blocks; intensity stays physical. ([official docs](https://documentation.beamng.com/modding/levels/level_classes/lights/) § Light cookies)
- IES Cookie Importer converts IES files to cookies; intensity still from lm/cd. ([official docs](https://documentation.beamng.com/modding/levels/level_classes/lights/) § IES profiles)
- Lights have no scale field in the Inspector; size from radius or range and angles. ([official docs](https://documentation.beamng.com/modding/levels/level_classes/lights/) § Scale behavior)
- flareType references LightFlareData, flareScale scales it; flares add no real light. ([official docs](https://documentation.beamng.com/modding/levels/level_classes/lights/) § Light flares)
- Official levels: 4,566 PointLight, 9,631 SpotLight; 196 set flareType, 29 set cookie. (game install: content/levels/*.zip!levels/*/main/**/items.level.json). Measured: Game 0.41.0.0: counted classes and non-empty fields.
- LightAnimData channels brightness, color, offset, rotation with *A/*Z values, a-z *Keys over *Period, *Smooth; empty keys or period 0 = no animation. ([official docs](https://documentation.beamng.com/modding/levels/level_formats/datablocks/lightanimdata/) § Properties)
- Color, offset and rot channels use arrays of three including *Smooth. ([official docs](https://documentation.beamng.com/modding/levels/level_formats/datablocks/lightanimdata/) § Properties)
- LightFlareData fields flareEnabled, flareTexture, overallScale, occlusionRadius (>0 GPU query, 0 raycasts), renderReflectPass, Elements up to 20. ([official docs](https://documentation.beamng.com/modding/levels/level_formats/datablocks/lightflaredata/) § Properties)
- elementDist 0 corona, 1 screen centre, 2 mirrored, -1 ends list; element fields incl. elementUseLightColor. ([official docs](https://documentation.beamng.com/modding/levels/level_formats/datablocks/lightflaredata/) § Properties)
- Core files define 18 LightFlareData and 8 LightAnimData. (game install: gameengine.zip!art/datablocks/lights.datablocks.json; gameengine.zip!core/art/datablocks/lights.datablocks.json). Measured: Game 0.41.0.0: counted classes (10+8 flares, 1+7 anims).
- core_environment scans nightLight lights, dayIntensity/nightIntensity lights, nightEmissive TSStatics and child-linked TSStatics. ([official docs](https://documentation.beamng.com/modding/levels/night_lighting/) § Overview)
- Registry refreshes on mission start, editor deactivation and Inspector edits; switch has no fade; core_environment.getLightState(). ([official docs](https://documentation.beamng.com/modding/levels/night_lighting/) § Overview; Advanced notes)
- nightLight truthy values 1, true, yes, on; save with isEnabled false and nightLight "1". ([official docs](https://documentation.beamng.com/modding/levels/night_lighting/) § Object fields)
- dayIntensity/nightIntensity set intensity per period; one side only changes that side. ([official docs](https://documentation.beamng.com/modding/levels/night_lighting/) § Object fields)
- nightEmissive switches instanceColor (night RGB, day black, alpha kept); mesh normally uses useInstanceRenderData. ([official docs](https://documentation.beamng.com/modding/levels/night_lighting/) § Object fields)
- nightEmissiveColor accepts normalized or 8-bit style strings. ([official docs](https://documentation.beamng.com/modding/levels/night_lighting/) § Object fields)
- child, child1... up to 256, space or comma separated; first linked light colour overrides nightEmissiveColor. ([official docs](https://documentation.beamng.com/modding/levels/night_lighting/) § Object fields)
- Fields saved in items.level.json, edited in Inspector Night Lighting section; save applies daytime state; renaming linked light needs child update. ([official docs](https://documentation.beamng.com/modding/levels/night_lighting/) § Storage and editing; Advanced notes)
- West Coast USA night lights under levels/west_coast_usa/main/MissionGroup/nightlights/ in fixture subfolders. ([official docs](https://documentation.beamng.com/modding/levels/night_lighting/) § West Coast USA reference)
- 8 levels have true nightLight (11,804 lights; 8,188 Italy, 3,253 WCUSA); 5,662 TSStatic set nightEmissive; no LevelInfo sets the window fields. (game install: content/levels/*.zip!levels/*/main/**/items.level.json). Measured: Game 0.41.0.0: counted per line.

<!-- beamgraph:sources:end -->
