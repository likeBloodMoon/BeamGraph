---
type: audio-system
system: levels
file: "items.level.json (SFXEmitter / Audio Ribbon)"
connects_from:
  - "[[Level Structure & items.level.json]]"
connects_to:
  - "[[Engine & Exhaust Audio (soundConfig)]]"
---

# Level Audio (`SFXSpace`, `SFXEmitter` & Audio Ribbons)

<!-- beamgraph:status:start -->
> [!success] Checked: 8 statements, last on 2026-12-12
> 5 confirmed, 3 corrected after the check. 1 of them measured in a game install. Details in [[#Sources & verification status|the list at the end]].
<!-- beamgraph:status:end -->

BeamNG levels play environmental FMOD audio through point and zone emitters (`SFXEmitter` / `SFXSpace`) and through Audio Ribbons, which follow a spline.

## `SFXEmitter` and `SFXSpace`

- `SFXEmitter` plays an FMOD sound event at a fixed world position, for example HVAC units, generators, birds or waterfalls.
- `SFXSpace` is a box volume that assigns a `soundAmbience` to a zone such as a tunnel, garage or canyon. The docs do not describe any reverb or filter processing of vehicle audio.

## Audio Ribbon Editor (spline-tracking FMOD audio)

A river, coastline or busy highway would otherwise need dozens of overlapping `SFXEmitter` spheres. An Audio Ribbon replaces them with one spline path and moves the emitter every frame to the point on the spline closest to the listener.

| Ribbon mode | FMOD events | Best use |
| :--- | :--- | :--- |
| Single Emitter (ambient) | 1 FMOD event | General wind, distant highway hum, coastal background. The docs call it simple to set up, with a lower performance cost. |
| Quad Emitter (4-channel) | 4 FMOD events (Front, Rear, Left, Right) | Rushing rivers and other directional flows. The virtual emitters are oriented relative to the listener. The docs call this mode suited to volumetric sounds and give the example of hearing water rush towards you (Front) differently from water flowing away (Rear). |

### How ribbon parameters map to FMOD

- Conform to Surface snaps nodes to the highest of terrain, River objects or `WaterPlane` surfaces.
- Separately, you choose Surface or Volume mode. In Surface mode an Up/Down toggle sets emission from the top or the bottom (underwater).
- The ribbon's `Speed` slider drives pitch.
- Volume is `Speed × Width × Depth`. Width is interpolated between spline nodes, so wide rapids sound louder than narrow streams.
- The interpolated Width goes to the FMOD parameter `Color`, and Distance Attenuation goes to the FMOD parameter `Texture`.


> Checked against game 0.40.6.0: official levels contain 1,363 `SFXSpace` and 139 `SFXEmitter` objects. Audio Ribbons are not scene objects in `items.level.json`. Each level stores them in its own file, `levels/<level>/dynamicAudioEmitters/ribbonData.audioSFX.json` (one JSON object per line), which `lua/ge/extensions/core/audioRibbon.lua` writes when the level is saved and reads on load. 13 official levels ship this file and 6 of them have ribbons in it. The same folder holds `forestData.audioSFX.json`, read by `core/audioForest.lua`.

<!-- beamgraph:sources:start -->

---

## Sources & verification status

Checked claim by claim on 2026-12-12: 3 partly right, 5 confirmed. Anything not listed here has not been checked yet. Full table: [[Verification Ledger]].

**Partly right**

- SFXSpace defines reverb/filter spaces that process vehicle and ambient audio ([official docs](https://documentation.beamng.com/modding/levels/level_classes/sound/) § SFXSpace). **Correction:** Describe as an ambience zone via soundAmbience; reverb/vehicle processing unverified.
- Surface Conformity snaps to terrain, rivers or WaterPlane with Top/Bottom underwater emission ([official docs](https://documentation.beamng.com/world_editor/tools/audio_ribbon_editor/interface/) § General controls). **Correction:** Split: conformity snapping vs Up/Down orientation vs Surface/Volume mode.
- Width and Distance Attenuation passed to FMOD parameters for real-time EQ filtering ([official docs](https://documentation.beamng.com/world_editor/tools/audio_ribbon_editor/overview/) § FMOD parameters). **Correction:** Name the parameters Color and Texture; drop 'EQ filtering'.

**Confirmed**

- SFXEmitter plays a sound at a fixed world position ([official docs](https://documentation.beamng.com/modding/levels/level_classes/sound/) § SFXEmitter)
- Audio Ribbon moves emitter each frame to closest spline point to listener ([official docs](https://documentation.beamng.com/world_editor/tools/audio_ribbon_editor/overview/) § Overview)
- Single Emitter = 1 FMOD event; Quad = 4 events Front/Rear/Left/Right oriented relative to listener ([official docs](https://documentation.beamng.com/world_editor/tools/audio_ribbon_editor/overview/) § Modes)
- Pitch driven by Speed; volume = Speed x Width x Depth ([official docs](https://documentation.beamng.com/world_editor/tools/audio_ribbon_editor/overview/) § Pitch/volume)
- Audio Ribbons are stored in level files (game install: content/levels/*.zip levels/<lvl>/dynamicAudioEmitters/ribbonData.audioSFX.json; lua/ge/extensions/core/audioRibbon.lua). Measured: 13 levels ship ribbonData.audioSFX.json (6 non-empty), with ribbon fields like nodes, eventNameF, isUpRibbon. audioRibbon.lua saves and loads it. Ribbons are not in items.level.json.

<!-- beamgraph:sources:end -->
