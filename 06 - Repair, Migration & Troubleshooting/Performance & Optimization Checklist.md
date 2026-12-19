---
type: optimization
system: repair
file: "textures / jbeam / levels"
connects_from:
  - "[[index]]"
  - "[[Texture Suffixes & DDS Cooking]]"
  - "[[Pressure Wheels & Hubs]]"
  - "[[Hydros, Torsionbars & Deformation]]"
  - "[[TSStatic & Forest System]]"
connects_to:
  - "[[Packing & Shipping a Mod]]"
  - "[[Mod Repository Submission & Rules]]"
---

# Performance & Optimization Checklist

<!-- beamgraph:status:start -->
> [!success] Checked: 8 statements, last on 2026-12-12
> 4 confirmed, 4 corrected after the check. 1 of them measured in a game install. Details in [[#Sources & verification status|the list at the end]].
<!-- beamgraph:status:end -->

Checklist to run before release, to keep VRAM use, GPU draw calls and 2000 Hz physics CPU load low on players' PCs (BeamNG.drive runs on Windows and Linux).

See also: [[Packing & Shipping a Mod]], [[Mod Repository Submission & Rules]] (no unused files, keep file size small).

## Textures and VRAM

- [ ] Single-channel maps (roughness, metallic, AO, opacity, clearcoat, height) are saved as 8-bit grayscale `*.data.png` or `*.dataR.png`, so they cook to BC4. An RGB `*.data.png` cooks to BC7 and uses 2 to 4× the VRAM; the official docs give both figures.
- [ ] All resolutions are power-of-two (`>= 16×16`), with no unnecessary 4K maps. Every resolution step multiplies VRAM by 4×.
- [ ] The release ZIP ships the cooked `.dds` files instead of the original `.png` files, while `main.materials.json` still references the `.png` paths.
- [ ] The base paint layer (`Stages[0]`) is unmasked, with masked details on Layer 2, so lower Texture Quality settings stay free of artifacts.

## JBeam and 2000 Hz physics CPU

- [ ] `deformationTriggerRatio` never leaks into non-damage beams. Reset it with `{"deformGroup": "", "deformationTriggerRatio": ""}` right after each damage block.
- [ ] No zero-length beams, unused orphan nodes, or overly stiff springs that cause micro-jitter.
- [ ] `pressureWheels` disables the expensive `triangleCollision` on standard street tires, and the assembled wheel uses `numRays: 16`. The docs ask for an even count from `10` to `20`. In the game's wheel builder an odd count only stops hubcaps from being generated, and official hub and brake parts carry odd values that are merged into the wheel.
- [ ] Multi-axle trailers disable unnecessary `selfCollision` and inner-dually `hubSide*TriangleCollision` flags.
- [ ] `vlua` logic lives in `updateGFX(dt)` unless it really needs to run on every physics step. The official Virtual Machines page says vehicle physics steps at 2000 Hz (`onPhysicsStep`). A controller's per-step hook is `update(dt)`; its `updateFixedStep(dt)` runs at 100 Hz (`BG-LUA-004`, measured in `controller.lua`).

## Levels and 3D geometry

- [ ] `TSStatic` buildings and props collide through a simplified collision hull. The docs list `collisionType: "Collision Mesh"` as the recommended setting; official files usually omit the field, which in game 0.40.6.0 uses the shape's collision meshes (`Colmesh-*`, an install observation, not a docs statement). Avoid `"Visible Mesh"`/`"Visible Mesh Final"` on detailed props, and use `"None"` for decoration.
- [ ] Repeated vegetation, rocks and scatter use the `Forest` system (`*.forest4.json`) instead of thousands of individual `TSStatic` entries.
- [ ] Detailed meshes include screen-size LODs inside the `.dae`. Official level meshes use the `_a<N>` suffix on LOD nodes (for example `_a1000`, `_a400`, `_a90`): measured on game 0.40.6.0, 7,360 node names in 4,855 level `.dae` files. The same files also contain `start01`, `detail<N>` and `nulldetail` nodes.
- [ ] Batching through the Static Shape Manager needs `dynamic: false` and no playing `ambient` animation. `playAmbient: true` on a shape with an `ambient` sequence takes it off the batched path (TSStatic docs).

<!-- beamgraph:sources:start -->

---

## Sources & verification status

Checked claim by claim on 2026-12-12: 4 partly right, 4 confirmed. Anything not listed here has not been checked yet. Full table: [[Verification Ledger]].

**Partly right**

- RGB data.png -> BC7 is a 4x VRAM penalty ([official docs](https://documentation.beamng.com/modding/vehicle/vehicle-art/optimization/materials-and-meshes/)). **Correction:** State it as 2x to 4x and cite both pages; the fix (save grayscale or use *.dataR.png) is the same either way.
- Bundle cooked .dds in release ZIP while materials reference .png ([official docs](https://documentation.beamng.com/modding/materials/texture_cooker/)). **Correction:** Ship DDS instead of (not alongside) the PNGs.
- TSStatic uses collisionType 'Collision Mesh' (not 'Visible Mesh') ([official docs](https://documentation.beamng.com/modding/levels/level_classes/tsstatic/)). **Correction:** Collision Mesh is the docs' recommended setting; official levels omit the field (same effect if it is the default). Colmesh-1 naming needs a separate source.
- Non-animated TSStatic with playAmbient false is batched by the Static Shape Manager ([official docs](https://documentation.beamng.com/modding/levels/level_classes/tsstatic/)). **Correction:** Batching through the Static Shape Manager needs dynamic false and no playing ambient animation: playAmbient true on a shape with an ambient sequence makes the object process-enabled and takes it off the batched path.

**Confirmed**

- Grayscale *.data.png / *.dataR.png cook to BC4; RGB *.data.png cooks to BC7 ([official docs](https://documentation.beamng.com/modding/materials/texture_cooker/))
- Power-of-two, >=16x16; each resolution step multiplies VRAM by 4x; avoid unnecessary 4K ([official docs](https://documentation.beamng.com/modding/materials/texture_cooker/))
- LODs named _a400, _a200, _a50 inside the .dae (game install: content/levels/*.zip: node names in 4,855 .dae files). Measured: 7,360 node names end in _a<N> (e.g. _a1000, _a400, _a180, _a90). The same files also have start01, detail<N> and nulldetail nodes.
- Physics runs at 2000 Hz ([official docs](https://documentation.beamng.com/modding/programming/virtualmachines/) § Update rates)

<!-- beamgraph:sources:end -->
