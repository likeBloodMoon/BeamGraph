---
type: audio-system
system: jbeam
file: "*.jbeam (soundConfig / soundConfigExhaust)"
connects_from:
  - "[[JBeam Anatomy & Slots]]"
  - "[[Powertrain Architecture]]"
  - "[[Forced Induction, Rotators & DSE]]"
connects_to:
  - "[[Hotkeys & Debug Overlays]]"
---

# Engine & Exhaust Audio (`soundConfig`)

<!-- beamgraph:status:start -->
> [!success] Checked: 8 statements, last on 2026-12-12
> 5 confirmed, 3 corrected after the check. 1 of them measured in a game install. Details in [[#Sources & verification status|the list at the end]].
<!-- beamgraph:status:end -->

A combustion vehicle has two main engine audio layers in JBeam. The docs give sound paths as `event:` references; they do not name the audio engine. The game install does: game 0.40.6.0 ships FMOD bank files under `art/sound/fmod/desktop/` (30 `.bank` files in `content/art_sound.zip`) and FMOD plugin libraries in `Bin64`, so the audio engine is FMOD (measured on game 0.40.6.0). Starter, shutoff, afterfire, turbo, supercharger, transmission, tire, wind and impact sounds are mixed around them.

1. `soundConfig` is the engine bay layer: valvetrain and intake/induction sound, emitted near the engine block.
2. `soundConfigExhaust` is the exhaust outlet layer: the main exterior exhaust note, emitted from the exhaust tip nodes.

## Mixing order (official BeamNG workflow)

Start from a vanilla engine with the same cylinder count, layout, fuel type and role. Then tune live in World Editor (`F11`) → Audio → Engine Audio Debug ([[Hotkeys & Debug Overlays]]):

1. Match the base sample and cylinder order first. Set `sampleName` and `fundamentalFrequencyCylinderCount` before you touch the EQ, because a wrong cylinder count puts the engine order at the wrong pitch.
2. Leave headroom in `mainGain` (dB). Balance the engine `mainGain` (mechanical and intake presence) against the exhaust `mainGain` (tailpipe presence), and keep enough headroom that the starter, afterfire, forced induction, tires, wind and impacts can still be heard separately.
3. Shape the throttle load. Tune `onLoadGain`, `offLoadGain`, `maxLoadMix` and `minLoadMix` at idle, light throttle, snap throttle open and close, the rev limiter and shutdown, in both exterior and interior cameras.
4. Set muffling before EQ. Adjust `intakeMuffling` (engine layer; lower is more open) and `exhaustAudioMufflingBaseCoef` (exhaust base) before `eqFundamentalGain` or the high/low EQ shelves.
5. EQ. Only now adjust `eqFundamentalGain` and the high/low EQ shelves.
6. Check all cameras: exterior, hood and interior.

Two separate notes that are not steps of the official order:

- Mix forced induction underneath. Tune the base engine and exhaust first, then bring the turbo spool/BOV or supercharger whine forward ([[Forced Induction, Rotators & DSE]]). Check the cabin views too, so the supercharger whine is not harsh in the interior.
- Tag the exhaust flow with `isExhaust`. Mark the beams of the exhaust path with `"isExhaust"`, so that crash damage and broken pipes can move the point where exhaust sound and effects come from (to the break point).

## Per-outlet exhaust node modifiers

Aftermarket mufflers, straight pipes and dual tips shape each outlet in the `nodes` table of the exhaust part:

| Exhaust node property | Effect |
| :--- | :--- |
| `exhaustAudioMufflingCoef` | Changes the muffling at that outlet only. |
| `exhaustAudioGainChange` | Shifts outlet loudness (dB). |
| `afterFireAudioCoef` | Amount of afterfire/pop events generated. |
| `afterFireVolumeCoef` | Loudness of afterfire pops. |
| `afterFireMufflingCoef` | Muffling/filtering applied to afterfire pops. |
| `afterFireVisualCoef` | Controls the visible exhaust flames separately from the audio. |

<!-- beamgraph:sources:start -->

---

## Sources & verification status

Checked claim by claim on 2026-12-12: 3 partly right, 5 confirmed. Anything not listed here has not been checked yet. Full table: [[Verification Ledger]].

**Partly right**

- "Verified mixing order (official)": sample+cyl count, mainGain, load shaping, muffling before EQ, forced induction, isExhaust ([official docs](https://documentation.beamng.com/modding/vehicle/sections/sounds/engine_audio/) § tuning order). **Correction:** Replace steps 5-6 with: EQ, then check exterior/hood/interior cameras; keep FI and isExhaust as separate notes.
- Live-tune in World Editor (F11) > Audio > Engine Audio Debug ([official docs](https://documentation.beamng.com/modding/vehicle/sections/sounds/engine_audio/))
- "isExhaust" goes on beams forming the exhaust path; damage moves where exhaust sound and smoke emit ([official docs](https://documentation.beamng.com/modding/vehicle/sections/sounds/engine_audio/))

**Confirmed**

- soundConfig = engine-bay/induction layer; soundConfigExhaust = exhaust outlet layer ([official docs](https://documentation.beamng.com/modding/vehicle/sections/sounds/engine_audio/))
- Engine audio uses FMOD (game install: content/art_sound.zip: 30 .bank files under art/sound/fmod/desktop/; Bin64: fmodGain.dll, fmodDistanceFilter.dll, logi_fmod.dll, BeamNGBlendLayerDSP.dll). Measured: FMOD Studio bank files and FMOD plugin DLLs ship with the game; no separate fmod.dll, so the core is likely linked into the engine binary.
- Keys sampleName, fundamentalFrequencyCylinderCount, mainGain (dB), onLoadGain, offLoadGain, maxLoadMix, minLoadMix, intakeMuffling (lower=more open), exhaustAudioMufflingBaseCoef, eqFundamentalGain ([official docs](https://documentation.beamng.com/modding/vehicle/sections/sounds/engine_audio/))
- Start from a vanilla engine matching cylinders/layout and leave mainGain headroom; tune base before forced induction ([official docs](https://documentation.beamng.com/modding/vehicle/sections/sounds/engine_audio/))
- Per-outlet node modifiers exhaustAudioMufflingCoef, exhaustAudioGainChange, afterFireAudioCoef, afterFireVolumeCoef, afterFireMufflingCoef, afterFireVisualCoef ([official docs](https://documentation.beamng.com/modding/vehicle/sections/sounds/engine_audio/))

<!-- beamgraph:sources:end -->
