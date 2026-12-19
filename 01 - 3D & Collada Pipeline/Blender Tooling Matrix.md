---
type: comparison
system: blender
file: "*.blend / *.dae / *.cdae / *.jbeam"
connects_from:
  - "[[index]]"
  - "[[Blender Setup & Export Rules]]"
connects_to:
  - "[[blender5-collada Workflow]]"
  - "[[JBeam Anatomy & Slots]]"
  - "[[main.materials.json (PBR 1.5)]]"
---

# Blender Tooling Matrix (Blender 4.5 / 5.0+)

<!-- beamgraph:status:start -->
> [!success] Checked: 4 statements, last on 2026-12-12
> 3 confirmed, 1 corrected after the check. Details in [[#Sources & verification status|the list at the end]].
<!-- beamgraph:status:end -->

Blender 5.0+ no longer has its built-in C++ OpenCOLLADA module. BeamNG modders use three Blender add-ons instead, depending on whether they need general `.dae` import and export, access to binary `.cdae` files, or direct `.jbeam` editing.

## How the tools compare

| Tool | Supported formats | Strengths | Limits and best use |
| :--- | :--- | :--- | :--- |
| `likeBloodMoon/blender5-collada` | `.dae` import/export (pure-Python port of Blender 4.5.1's Collada I/O) + `.cdae` import, and experimental `.cdae` export (static meshes only), as stated in the project's own README | Full `.dae` round trip, keeps custom split normals (Keep Normals) and sharp edges, also reads `.zae`/`.kmz`/`.zip` and (experimental) whole vehicle configs from game zips (the maintainer's description; no independent test yet) | Check complex multi-part vehicle imports for missing sub-parts. Best for general `.dae` round trips ([[blender5-collada Workflow]]) |
| `Grille/Blender_BeamNG_CDAE` | `.cdae` import/export (work in progress: mesh import works, mesh export is partial, CDAE animation export is planned) + BeamNG `.dae` export only (meshes and animations) | Exports PBR v1.5 material node setups, Matrix4x4 transforms, normals, 2 UV sets and Vec4 vertex colours | Cannot import `.dae`, and writes BeamNG's subset of Collada, not general Collada. Best for importing `.cdae` meshes or exporting Materials v1.5 from Blender |
| `BeamNG/Blender-JBeam-Editor` (official) | `.jbeam` import, editing in the viewport, and export | Edits JBeam nodes and beams in Blender, on top of the 3D vehicle meshes | Saves copying coordinates by hand between Blender vertices and the `nodes`/`beams` tables ([[JBeam Anatomy & Slots]]) |

## Using them together

1. Model, UV-unwrap (`UV0` + `UV1`) and mark sharp edges in Blender as described in [[Blender Setup & Export Rules]].
2. Export the `.dae` geometry as in [[blender5-collada Workflow]]. Both `blender5-collada` and `Blender_BeamNG_CDAE` can also write `.cdae`, but both mark that export as experimental or partial, so ship `.dae` unless you have tested the `.cdae` in game.
3. Build and align the JBeam skeleton in `Blender-JBeam-Editor`, then check the finished mod package with `scripts/lint_mod.py`.

<!-- beamgraph:sources:start -->

---

## Sources & verification status

Checked claim by claim on 2026-12-12: 1 partly right, 3 confirmed. Anything not listed here has not been checked yet. Full table: [[Verification Ledger]].

**Partly right**

- Grille/Blender_BeamNG_CDAE: .cdae import/export (meshes & animations) + .dae export only; PBR v1.5 materials, Matrix4x4, normals, 2 UV sets, Vec4 vertex colours ([community](https://github.com/Grille/Blender_BeamNG_CDAE) § README). **Correction:** CDAE support is WIP (import works, export partial, no CDAE animation yet); animations are DAE-export only.

**Confirmed**

- Blender 5.0 removed built-in OpenCOLLADA import/export ([community](https://digitalproduction.com/2025/06/09/blender-4-5-beta-nodes-get-nifty-collada-gets-the-boot))
- BeamNG/Blender-JBeam-Editor is official and imports/edits/exports JBeam in Blender ([community](https://github.com/BeamNG/Blender-JBeam-Editor) § README)
- likeBloodMoon/blender5-collada exists ([community](https://github.com/likeBloodMoon/blender5-collada))

<!-- beamgraph:sources:end -->
