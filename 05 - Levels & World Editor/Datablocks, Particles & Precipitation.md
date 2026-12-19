---
type: file-format
system: levels
file: "*.datablocks.json / managedParticleData.json / managedParticleEmitterData.json"
connects_from:
  - "[[Level Structure & items.level.json]]"
  - "[[Level Folder Anatomy & info.json]]"
connects_to:
  - "[[World Editor Basics, Scene Objects & Lighting]]"
  - "[[Sound Datablocks (SFXTrack, SFXDescription, SFXAmbience)]]"
  - "[[Level Lights, Flares & Night Lighting]]"
  - "[[Sky, Atmosphere & Lighting (v0.39+)]]"
  - "[[Packing & Shipping a Mod]]"
---

# Datablocks, Particles & Precipitation

<!-- beamgraph:status:start -->
> [!success] Checked: 30 statements, last on 2026-12-19
> 28 confirmed, 1 corrected after the check, 1 advice. 1 of them measured in a game install. Details in [[#Sources & verification status|the list at the end]].
<!-- beamgraph:status:end -->

A datablock is a reusable, named engine definition. Particles, emitters, precipitation, light flares, light animations, sounds, ambience and decals are all datablocks. A datablock is usually not a visible object on its own. Scene objects and gameplay systems point at it by name.

Sound datablocks have their own note: [[Sound Datablocks (SFXTrack, SFXDescription, SFXAmbience)]]. Flares and light animations are in [[Level Lights, Flares & Night Lighting]]. `DecalData` is covered in [[Sites, Signals & Level Decals]] and forest item data in [[TSStatic & Forest System]].

## File format

- A datablock file is one JSON object. Each top-level key is one datablock.
- Each entry has `name` (keep it equal to the key), `class` (the datablock type) and the fields of that class.
- Datablocks refer to each other by name. A `ParticleEmitterData` lists `ParticleData` names in `particles`. If the referenced block is missing, the effect fails or falls back to defaults.
- Asset paths sit in fields such as `textureName`, `flareTexture`, `dropTexture` and `filename`. Some classes spell it `fileName`, others `filename`. Copy the spelling from existing content of the same class.
- Saved files can carry a `persistentId`. Never copy one to another datablock. When you write a datablock by hand, leave the field out and let the editor generate it.
- Saved files may also hold `null` values or empty `{}` entries for unused slots. Tools can usually skip them.

## File names and loading

| Location | What loads |
| :--- | :--- |
| Core files | `art/shapes/particles/managedParticleData.json`, `managedParticleEmitterData.json` and the `art/datablocks/*.datablocks.json` files (`audioProfiles`, `sounds`, `lights`, `managedDatablocks` and others). They load before level objects, so scene objects can name them. |
| Level folder | When a level loads, the engine searches the level folder for `*.datablocks.json` and `*Data.json`. These load before the level's scene objects are created. |
| Suggested level path | `levels/<level>/datablocks/<topic>.datablocks.json`, one file per group of related blocks. |

The editor saves only datablocks it marked dirty. A block created in the editor with no file chosen may land in `art/datablocks/managedDatablocks.datablocks.json` or in a class-specific managed file. Older content defines datablocks in TorqueScript `.cs` files (`datablockExec.cs`). Some of those load paths still work, but new content should be JSON.

> Checked against game 0.41.0.0: no official level ships a `*.datablocks.json` file. Level-specific datablocks live in files that match `*Data.json`: `art/decals/managedDecalData.json` (`DecalData`) and `art/forest/managedItemData.json` (`TSForestItemData`, `ForestItemData`). The core blocks are in `gameengine.zip` (`art/datablocks/`, 7 files, and `core/art/datablocks/`, 4 files) and in `content/art_shapes.zip` (`art/shapes/particles/managedParticleData.json` and `managedParticleEmitterData.json`). Across those core files there are 88 `ParticleData`, 85 `ParticleEmitterData`, 3 `PrecipitationData` and 1 `ParticleEmitterNodeData`.

## Common problems

| Symptom | Usual causes |
| :--- | :--- |
| Datablock not found | File not loaded, wrong suffix, misspelled `name`, or referenced before it loaded. |
| Asset missing | Wrong path, file not in the mod, path that only works unpacked, or capitalization that fails on a case-sensitive system. |
| Loads but does nothing | Nothing references it, a required field or child datablock is missing, or it was saved to the wrong file. |
| Duplicate names | Two objects use one name. Rename one and update its references. |
| Persistent ID conflict | Remove the duplicate `persistentId` fields and let the editor regenerate them. |

Give level datablocks a level prefix (`myLevel_dust`) so they cannot collide with core names or another mod. See [[Avoiding Overwrites & Mod Conflicts]].

## `ParticleData`

One particle: how it moves, how long it lives and how it looks.

| Field | Default | Notes |
| :--- | :--- | :--- |
| `lifetimeMS` | 1000 | Minimum 1. |
| `lifetimeVarianceMS` | 0 | Up to `lifetimeMS - 1`. |
| `dragCoefficient` | 0 | 0 to 5. |
| `gravityCoefficient` | 0 | -10 to 10. |
| `inheritedVelFactor` | 0 | 0 to 1. |
| `constantAcceleration` | 0 | Negative values slow the particle down. |
| `colors` | four white keys | Four RGBA keys, values 0 to 1. |
| `sizes` | `[1, 1, 1, 1]` | Four keys in meters, 0 to 50. |
| `times` | `[0, 0.33, 0.66, 1]` | Four normalized keys, never decreasing. `times[0]` is always 0. |
| `textureName` | `""` | `animTexName` is a deprecated alias. |
| `textureCoords` | full quad | Four UV pairs. |
| `useInvAlpha` | false | `true` gives normal alpha blending, `false` additive. The emitter's `blendStyle` wins if set. |
| `spinSpeed`, `spinRandomMin/Max`, `spinInitialMin/Max` | | `spinSpeed` is ignored when the emitter sets `orientParticles`. |

Flip-book animation uses `animateTexture: true`, `animTexTiling` as `[columns, rows]` (256 tiles at most), `animTexFrames` (a frame string, 255 characters at most) and `framesPerSec` (0 to 255).

All `ParticleData` blocks used by one emitter should share one texture.

## `ParticleEmitterData`

How particles leave the emitter and how they render.

| Field | Default | Notes |
| :--- | :--- | :--- |
| `particles` | `""` | Space-separated `ParticleData` names. One is picked at random for each particle. |
| `lifetimeMS` | 0 | 0 emits forever. |
| `ejectionPeriodMS` | 100 | 1 to 2047. |
| `ejectionVelocity` | 2 | m/s. |
| `velocityVariance` | 1 | At most `ejectionVelocity`. |
| `ejectionOffset` | 0 | Spawn distance along the ejection direction, in m. |
| `thetaMin` / `thetaMax` | 0 / 90 | Degrees, 0 to 180. |
| `phiVariance` | 360 | Degrees. |
| `blendStyle` | from `useInvAlpha` | `NORMAL`, `ADDITIVE`, `SUBTRACTIVE` or `PREMULTALPHA`. |
| `sortParticles` | false | Sorts back to front before drawing. |
| `softnessDistance` | 1 | Depth fade where particles meet geometry, in m. |
| `useLighting` | true | Scene lighting on particles. |
| `ambientFactor` | 0 | 0 to 1. |
| `renderReflection` | true | Draws the particles in reflection passes such as water. |
| `highResOnly` | true | `false` moves the emitter to the low-res offscreen pass, which shares a global cap of roughly 400 particles (scaled by detail settings). |

The docs disagree on `particles`. The format page allows a space-separated list. The Particle Editor page says only one datablock per emitter is officially supported. One name per emitter is the safe choice.

## Emitter nodes and precipitation

- `ParticleEmitterNodeData` has no fields of its own, only `category` (the group in the World Editor Library). A `ParticleEmitterNode` scene object needs one. Position, orientation, `active`, `emitter` and `velocity` live on the node object.
- `PrecipitationData` holds the assets for a `Precipitation` object: `soundProfile` (a looping sound datablock), `dropTexture` and `splashTexture` (sprite sheets), `dropsPerSide` (4) and `splashesPerSide` (2) for the sheet grid, and optional `dropShader` / `splashShader`. Drop count, fall speed, box size, collision and wind are set on the `Precipitation` object.

## Particle Editor

The World Editor has a Particle edit mode with an Emitter tab and a Particle tab. It needs the Inspector window open. Entering the mode spawns a temporary emitter in front of the camera, which is deleted when you leave. Create the emitter first, then its particle. The Emitter tab saves either to the emitter's own file or into the current level's folder. The Particle tab has a save button, and the page does not say where it writes.

## Example

Two blocks in `levels/my_level/datablocks/dust.datablocks.json`. Values are illustrative.

```json
{
  "myLevel_dustParticle": {
    "name": "myLevel_dustParticle",
    "class": "ParticleData",
    "textureName": "levels/my_level/art/particles/dust.png",
    "lifetimeMS": 2500,
    "lifetimeVarianceMS": 400,
    "dragCoefficient": 1.5,
    "gravityCoefficient": -0.05,
    "colors": [[0.6, 0.55, 0.5, 0], [0.6, 0.55, 0.5, 0.4], [0.6, 0.55, 0.5, 0.2], [0.6, 0.55, 0.5, 0]],
    "sizes": [1, 3, 5, 6],
    "times": [0, 0.2, 0.7, 1],
    "useInvAlpha": true
  },
  "myLevel_dustEmitter": {
    "name": "myLevel_dustEmitter",
    "class": "ParticleEmitterData",
    "particles": "myLevel_dustParticle",
    "ejectionPeriodMS": 200,
    "ejectionVelocity": 0.5,
    "velocityVariance": 0.3,
    "thetaMax": 60,
    "softnessDistance": 2
  }
}
```

Pack the texture with the level and test the mod as a zip, since some paths only fail when packed ([[Packing & Shipping a Mod]]).

<!-- beamgraph:sources:start -->

---

## Sources & verification status

Checked claim by claim on 2026-12-19: 1 partly right, 1 advice (a recommendation, not a checkable fact), 28 confirmed. Anything not listed here has not been checked yet. Full table: [[Verification Ledger]].

**Partly right**

- The Emitter tab saves to the emitter's own file or the level folder; the page does not say where the Particle tab saves. ([official docs](https://documentation.beamng.com/world_editor/tools/particle_editor/) § Emitter; Particle). **Correction:** Report said each tab can save to its own file or the level folder; only the Emitter tab is documented that way.

**Advice (a recommendation, not a checkable fact)**

- Prefix level datablock names with the level name to avoid collisions. ([official docs](https://documentation.beamng.com/modding/levels/level_formats/datablocks/) § Best practices)

**Confirmed**

- Datablocks are reusable named definitions (particles, emitters, precipitation, flares, light animations, sounds, ambience, decals), usually not visible objects, referenced by name. ([official docs](https://documentation.beamng.com/modding/levels/level_formats/datablocks/) § Overview)
- A datablock file is one JSON object; each top-level key is one datablock with name (matching the key) and class. ([official docs](https://documentation.beamng.com/modding/levels/level_formats/datablocks/) § Overview)
- Datablocks reference each other by name; a missing referenced block makes the effect fail or fall back to defaults. ([official docs](https://documentation.beamng.com/modding/levels/level_formats/datablocks/) § References between datablocks)
- Some classes use fileName, others filename; copy the spelling from existing content. ([official docs](https://documentation.beamng.com/modding/levels/level_formats/datablocks/) § Texture and audio paths)
- Never copy a persistentId to another datablock; omit it when writing by hand so the editor generates it. ([official docs](https://documentation.beamng.com/modding/levels/level_formats/datablocks/) § Persistent IDs)
- Saved files may contain null values or empty {} entries that tools can usually ignore. ([official docs](https://documentation.beamng.com/modding/levels/level_formats/datablocks/) § Null and placeholder values)
- Core files (managedParticleData.json, managedParticleEmitterData.json, art/datablocks/*.datablocks.json) load before level objects. ([official docs](https://documentation.beamng.com/modding/levels/level_formats/datablocks/) § Loading behavior; File naming)
- On level load the engine searches the level folder for *.datablocks.json and *Data.json and loads them before scene objects. ([official docs](https://documentation.beamng.com/modding/levels/level_formats/datablocks/) § Loading behavior)
- Level-specific datablock files can go in levels/<level>/datablocks/. ([official docs](https://documentation.beamng.com/modding/levels/level_formats/datablocks/) § File naming)
- The editor saves only dirty datablocks; unnamed ones may go to art/datablocks/managedDatablocks.datablocks.json or a class-specific managed file. ([official docs](https://documentation.beamng.com/modding/levels/level_formats/datablocks/) § Editor workflow; Default managed datablock file)
- Legacy TorqueScript .cs datablocks still load in some paths; new content should use JSON. ([official docs](https://documentation.beamng.com/modding/levels/level_formats/datablocks/) § Legacy .cs datablocks)
- Common problems table: not found, asset missing, loads but does nothing, duplicate names, persistent ID conflict, with causes. ([official docs](https://documentation.beamng.com/modding/levels/level_formats/datablocks/) § Common issues)
- Official levels ship no *.datablocks.json; level datablocks are art/decals/managedDecalData.json and art/forest/managedItemData.json. Core: 7 files in art/datablocks, 4 in core/art/datablocks, particles in art_shapes.zip; 88 ParticleData, 85 ParticleEmitterData, 3 PrecipitationData, 1 ParticleEmitterNodeData. (game install: content/levels/*.zip!levels/*/art/{decals,forest}/managed*Data.json; gameengine.zip!art/datablocks/*.datablocks.json; gameengine.zip!core/art/datablocks/*.datablocks.json; content/art_shapes.zip!art/shapes/particles/managedParticle*Data.json). Measured: Game 0.41.0.0: scanned all level zips and core zips for datablock JSON files and counted class values.
- ParticleData motion fields and defaults: lifetimeMS 1000, lifetimeVarianceMS 0, dragCoefficient 0 (0-5), gravityCoefficient 0 (-10..10), inheritedVelFactor 0 (0-1), constantAcceleration 0. ([official docs](https://documentation.beamng.com/modding/levels/level_formats/datablocks/particledata/) § Properties)
- colors, sizes (m, 0-50) and times take four keys; times[0] is always 0; textureName with deprecated alias animTexName. ([official docs](https://documentation.beamng.com/modding/levels/level_formats/datablocks/particledata/) § Properties)
- Flip-book: animateTexture, animTexTiling [cols, rows] max 256 tiles, animTexFrames string max 255 chars, framesPerSec 0-255. ([official docs](https://documentation.beamng.com/modding/levels/level_formats/datablocks/particledata/) § Properties)
- useInvAlpha true = normal alpha blending, false = additive; emitter blendStyle overrides. ([official docs](https://documentation.beamng.com/modding/levels/level_formats/datablocks/particledata/) § Properties)
- spinSpeed is ignored when the emitter enables orientParticles. ([official docs](https://documentation.beamng.com/modding/levels/level_formats/datablocks/particledata/) § Properties)
- All ParticleData used by one emitter should share one texture. ([official docs](https://documentation.beamng.com/modding/levels/level_formats/datablocks/particledata/) § Properties)
- ParticleEmitterData particles is a space-separated list; one picked at random per particle. ([official docs](https://documentation.beamng.com/modding/levels/level_formats/datablocks/particleemitterdata/) § Properties)
- Emitter emission defaults: lifetimeMS 0 = forever, ejectionPeriodMS 100 (1-2047), ejectionVelocity 2, velocityVariance 1, ejectionOffset 0, thetaMin/Max 0/90, phiVariance 360. ([official docs](https://documentation.beamng.com/modding/levels/level_formats/datablocks/particleemitterdata/) § Properties)
- blendStyle NORMAL/ADDITIVE/SUBTRACTIVE/PREMULTALPHA, derived from useInvAlpha if omitted. ([official docs](https://documentation.beamng.com/modding/levels/level_formats/datablocks/particleemitterdata/) § Properties)
- Rendering fields sortParticles, softnessDistance 1 m, useLighting true, ambientFactor 0, renderReflection true; highResOnly false uses low-res pass with ~400 particle global cap. ([official docs](https://documentation.beamng.com/modding/levels/level_formats/datablocks/particleemitterdata/) § Properties)
- Docs inconsistency: Particle Editor says only one particle datablock per emitter is officially supported, while the format page allows a list. ([official docs](https://documentation.beamng.com/world_editor/tools/particle_editor/) § Emitter)
- ParticleEmitterNodeData has only category; position, orientation, active, emitter, velocity live on ParticleEmitterNode. ([official docs](https://documentation.beamng.com/modding/levels/level_formats/datablocks/particleemitternodedata/) § ParticleEmitterNodeData)
- PrecipitationData fields: soundProfile, dropTexture, splashTexture, dropsPerSide 4, splashesPerSide 2, optional dropShader/splashShader. ([official docs](https://documentation.beamng.com/modding/levels/level_formats/datablocks/precipitationdata/) § Properties)
- Drop count, fall speed, box size, collision and wind are set on the Precipitation object. ([official docs](https://documentation.beamng.com/modding/levels/level_formats/datablocks/precipitationdata/) § Properties)
- Particle Editor needs the Inspector open; it spawns a temporary emitter in front of the camera that is deleted on leaving the mode. ([official docs](https://documentation.beamng.com/world_editor/tools/particle_editor/) § Basics)

<!-- beamgraph:sources:end -->
