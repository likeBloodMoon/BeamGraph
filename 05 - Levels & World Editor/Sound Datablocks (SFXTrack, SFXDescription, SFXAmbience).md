---
type: file-format
system: levels
file: "*.datablocks.json (SFXTrack / SFXDescription / SFXAmbience / SFXEnvironment)"
connects_from:
  - "[[Level Audio (SFX & Audio Ribbons)]]"
  - "[[Datablocks, Particles & Precipitation]]"
connects_to:
  - "[[Level Structure & items.level.json]]"
  - "[[Engine & Exhaust Audio (soundConfig)]]"
---

# Sound Datablocks (`SFXTrack`, `SFXDescription`, `SFXAmbience`)

<!-- beamgraph:status:start -->
> [!success] Checked: 17 statements, last on 2026-12-19
> 16 confirmed, 1 corrected after the check. 2 of them measured in a game install. Details in [[#Sources & verification status|the list at the end]].
<!-- beamgraph:status:end -->

Level sound objects ([[Level Audio (SFX & Audio Ribbons)]]) do not hold audio settings themselves. They name sound datablocks, which sit in the same `*.datablocks.json` files as other datablocks ([[Datablocks, Particles & Precipitation]]). Four classes matter:

| Class | Role | Referenced by |
| :--- | :--- | :--- |
| `SFXTrack` | One sound: a file or FMOD event plus a playback description. | `SFXEmitter`, `SFXAmbience`, `PrecipitationData`, materials, Lua audio calls |
| `SFXDescription` | Playback settings: volume, looping, 3D distances, streaming. | `SFXTrack.description` |
| `SFXAmbience` | The ambient loop and reverb of a zone or the whole level. | `LevelInfo`, `SFXSpace` |
| `SFXEnvironment` | A reverb preset. | `SFXAmbience.environment` |

## `SFXTrack` (formerly `SFXProfile`)

`SFXProfile` is a deprecated alias. The engine maps `"class": "SFXProfile"` to `SFXTrack`, and the docs ask new files to use `"class": "SFXTrack"`.

| Field | Default | Notes |
| :--- | :--- | :--- |
| `description` | `"AudioEffects"` | Name of an `SFXDescription`. |
| `filename` | `""` | A sound file path or an FMOD event path such as `event:>Ambient>2D>...`. |
| `preload` | false | Loads the data on add to avoid a hitch on first play. Ignored for streaming tracks. |

Field names match case-insensitively, so older files that write `fileName` still work.

> Checked against game 0.41.0.0: every sound datablock in the core files still uses `"class": "SFXProfile"` (41 entries: 31 in `art/datablocks/audioProfiles.datablocks.json`, 7 in `managedDatablocks.datablocks.json`, 3 in `sounds` and `soundsGUI`). No core JSON file uses `SFXTrack`, and none defines an `SFXDescription` or `SFXEnvironment`.

## `SFXDescription`

The engine creates `AudioEffects`, `AudioDefault3D`, `AudioDefaultLoop3D` and `AudioLoop2D` itself. Write your own description only for playback those four do not cover.

| Group | Fields (default) |
| :--- | :--- |
| Playback | `volume` (1, range 0 to 1), `pitch` (1, must be above 0), `isLooping` (false), `loopStopsAfterNIterations` (false) with `maxLoopIterations` (0), `priority` (1), `useSimTime` (true), `sourceGroup` (`""`) |
| Fading | `fadeInTime` / `fadeOutTime` in seconds (0), `fadeInEase` / `fadeOutEase` (linear), `fadeLoops` (false) |
| 3D | `is3D` (false), `referenceDistance` (1 m), `maxDistance` (100 m, must be larger than `referenceDistance`), `scatterDistance` (`[0, 0, 0]`), `coneInsideAngle` / `coneOutsideAngle` (360), `coneOutsideVolume` (1), `rolloffFactor` (-1 uses the global setting) |
| Streaming | `isStreaming` (false), `streamPacketSize` (8 seconds per packet), `streamReadAhead` (3 packets) |
| Reverb | `useCustomReverb` (false). It is forced off when `is3D` is false, so per-sound reverb only works on 3D sounds. |

## `SFXAmbience`

Assign it to `LevelInfo` for the whole level, or to `SFXSpace` volumes for tunnels, forests or interiors. Several `SFXSpace` objects that share one ambience count as a single audio space.

| Field | Default | Notes |
| :--- | :--- | :--- |
| `soundTrack` | `""` | A 2D sound datablock or FMOD event path, played while the listener is inside. 3D tracks are rejected. |
| `environment` | `""` | Name of an `SFXEnvironment`. |
| `rolloffFactor` | 1 | Scales distance attenuation inside the space. |
| `dopplerFactor` | 0.5 | Scales the Doppler effect inside the space. |
| `vizColor` | orange, low alpha | RGBA color of the referencing `SFXSpace` zones in the World Editor. |

> Checked against game 0.41.0.0: `art/datablocks/managedDatablocks.datablocks.json` holds 78 `SFXAmbience` entries.

## `SFXEnvironment`

An EAX/I3DL2-style reverb preset. The docs list about 25 fields. The ones you will change most:

| Field | Default | Unit and range |
| :--- | :--- | :--- |
| `envSize` | 7.5 | m, 1 to 100 |
| `room` | -1000 | mB, -10000 to 0 |
| `roomHF` | -100 | mB, relative |
| `decayTime` | 1.49 | s, 0.1 to 20 |
| `decayHFRatio` | 0.83 | 0.1 to 2 |
| `reflections` | -2602 | mB, relative to `room` |
| `reflectionsDelay` | 0.007 | s |
| `reverb` | 200 | mB, relative to `room` |
| `reverbDelay` | 0.011 | s |
| `airAbsorptionHF` | -5 | mB per m |

The docs example is named `exampleTunnelReverb` and uses a long decay and a large `envSize` for an enclosed space.

## Example

A custom tunnel zone. Names and values are illustrative. Put the blocks in your level's datablock file and set `soundAmbience` on the `SFXSpace` to `myLevel_tunnelAmbience`.

```json
{
  "myLevel_tunnelLoop": {
    "name": "myLevel_tunnelLoop",
    "class": "SFXTrack",
    "description": "AudioLoop2D",
    "filename": "levels/my_level/art/sound/tunnel_hum.ogg"
  },
  "myLevel_tunnelReverb": {
    "name": "myLevel_tunnelReverb",
    "class": "SFXEnvironment",
    "envSize": 15,
    "decayTime": 2.8,
    "room": -700,
    "reverb": 350
  },
  "myLevel_tunnelAmbience": {
    "name": "myLevel_tunnelAmbience",
    "class": "SFXAmbience",
    "soundTrack": "myLevel_tunnelLoop",
    "environment": "myLevel_tunnelReverb"
  }
}
```

The loop uses `AudioLoop2D` because an ambience rejects 3D tracks. Vehicle engine sounds are set up elsewhere, in [[Engine & Exhaust Audio (soundConfig)]].

<!-- beamgraph:sources:start -->

---

## Sources & verification status

Checked claim by claim on 2026-12-19: 1 partly right, 16 confirmed. Anything not listed here has not been checked yet. Full table: [[Verification Ledger]].

**Partly right**

- The docs example is named exampleTunnelReverb with long decay and large envSize. ([official docs](https://documentation.beamng.com/modding/levels/level_formats/datablocks/sfxenvironment/) § JSON example). **Correction:** Report said the example is a tunnel; the page only names it exampleTunnelReverb and does not describe it.

**Confirmed**

- SFXTrack pairs a sound file or FMOD event with an SFXDescription; referenced by SFXEmitter, SFXAmbience, PrecipitationData, materials and Lua audio calls. ([official docs](https://documentation.beamng.com/modding/levels/level_formats/datablocks/sfxtrack/) § SFXTrack)
- SFXProfile is a deprecated alias mapped to SFXTrack; new files should use class SFXTrack. ([official docs](https://documentation.beamng.com/modding/levels/level_formats/datablocks/sfxtrack/) § SFXTrack)
- SFXTrack fields: description (default AudioEffects), filename (file or event:> path), preload false, ignored for streaming. ([official docs](https://documentation.beamng.com/modding/levels/level_formats/datablocks/sfxtrack/) § Properties)
- Field names match case-insensitively; older files use fileName. ([official docs](https://documentation.beamng.com/modding/levels/level_formats/datablocks/sfxtrack/) § Properties)
- Core sound datablocks all use class SFXProfile (41: 31 audioProfiles, 7 managedDatablocks, 3 sounds/soundsGUI); none use SFXTrack, none define SFXDescription or SFXEnvironment. (game install: gameengine.zip!art/datablocks/*.datablocks.json). Measured: Game 0.41.0.0: counted class values in core datablock JSON files.
- The engine auto-creates AudioEffects, AudioDefault3D, AudioDefaultLoop3D and AudioLoop2D. ([official docs](https://documentation.beamng.com/modding/levels/level_formats/datablocks/sfxdescription/) § SFXDescription)
- SFXDescription playback fields and defaults (volume 1, pitch 1 > 0, isLooping, loopStopsAfterNIterations, maxLoopIterations, priority 1, useSimTime true, sourceGroup). ([official docs](https://documentation.beamng.com/modding/levels/level_formats/datablocks/sfxdescription/) § Playback)
- Fading fields fadeInTime/fadeOutTime, fadeInEase/fadeOutEase linear, fadeLoops. ([official docs](https://documentation.beamng.com/modding/levels/level_formats/datablocks/sfxdescription/) § Fading)
- 3D fields: is3D false, referenceDistance 1, maxDistance 100 (> referenceDistance), scatterDistance, cone angles 360, coneOutsideVolume 1, rolloffFactor -1 = global. ([official docs](https://documentation.beamng.com/modding/levels/level_formats/datablocks/sfxdescription/) § 3D spatialization)
- Streaming: isStreaming, streamPacketSize 8 s, streamReadAhead 3. ([official docs](https://documentation.beamng.com/modding/levels/level_formats/datablocks/sfxdescription/) § Streaming)
- useCustomReverb is forced off when is3D is false. ([official docs](https://documentation.beamng.com/modding/levels/level_formats/datablocks/sfxdescription/) § Per-sound reverb)
- SFXAmbience is assigned to LevelInfo or SFXSpace; SFXSpaces sharing one ambience count as one space. ([official docs](https://documentation.beamng.com/modding/levels/level_formats/datablocks/sfxambience/) § SFXAmbience)
- SFXAmbience fields: soundTrack (2D only, 3D rejected), environment, rolloffFactor 1, dopplerFactor 0.5, vizColor. ([official docs](https://documentation.beamng.com/modding/levels/level_formats/datablocks/sfxambience/) § Properties)
- managedDatablocks.datablocks.json holds 78 SFXAmbience entries. (game install: gameengine.zip!art/datablocks/managedDatablocks.datablocks.json). Measured: Game 0.41.0.0: counted class SFXAmbience.
- SFXEnvironment is an EAX/I3DL2-style reverb preset; defaults envSize 7.5, room -1000, roomHF -100, decayTime 1.49, decayHFRatio 0.83, reflections -2602, reflectionsDelay 0.007, reverb 200, reverbDelay 0.011, airAbsorptionHF -5. ([official docs](https://documentation.beamng.com/modding/levels/level_formats/datablocks/sfxenvironment/) § Properties)
- SFXEnvironment is referenced by SFXAmbience.environment. ([official docs](https://documentation.beamng.com/modding/levels/level_formats/datablocks/sfxambience/) § Properties)

<!-- beamgraph:sources:end -->
