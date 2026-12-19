---
type: reference
system: packaging
researched: 2026-12-14
connects_to:
  - "[[Mod Folder Anatomy & VFS]]"
  - "[[Packing & Shipping a Mod]]"
  - "[[Vehicle Configs (.pc & info.json)]]"
  - "[[main.materials.json (PBR 1.5)]]"
  - "[[BeamNG's Own Rules for Modders]]"
---
# Avoiding Overwrites & Mod Conflicts

<!-- beamgraph:status:start -->
> [!success] Checked: 18 statements, last on 2026-12-14
> 17 confirmed, 1 corrected after the check. Details in [[#Sources & verification status|the list at the end]].
<!-- beamgraph:status:end -->

> Researched 2026-12-14 · Game version in sources: docs April 2026; asset system from 0.37 (Sept 2025); known-issues list for 0.39/0.40. Inline markers like [S1] point to the Sources list at the end of this note.

Every mod is mounted into the same virtual file system as the game, so a file, JBeam part, mesh or material that shares a name with official content (or with another mod) replaces it. That can break official vehicles and other mods, and it can get your upload rejected from the repository. Below is what BeamNG checks for and how to keep your content unique. For how files are merged, see [[Mod Folder Anatomy & VFS]]; for packing, see [[Packing & Shipping a Mod]]. The game's own rule file asks for the same unique names: [[BeamNG's Own Rules for Modders]].

## Why it matters

- The repository only approves mods that do not conflict with original game files, so that players' games keep working and mods do not break after a game update. [S1]
- The modding guidelines forbid overwriting default game data, and they name JBeam parts, mesh names in `.dae` files and objects in `materials.json` files explicitly. [S2]
- The guidelines also ask for unique file and part names so you do not overwrite the game or other modders, and so nobody overwrites you later. [S2]
- Files load by priority: anything in the user folder at the same relative path as a game file wins over the game file. [S3] A mod that replaces core game files can stop the game from working at all, or leave you stuck on a loading screen. [S4]

## What to rename

JBeam part names must be unique. When you copy an official part to modify it, rename it. Also delete any other parts left over in the copied file (for example, unused intakes or internals below an engine part you edited). [S1] See [[Vehicle Configs (.pc & info.json)]] for how part names are referenced.

For meshes, export only the mesh objects you changed or added in your `.dae`, and give them unique names, so no official mesh is replaced. [S1]

Do not copy a whole vehicle model and its material file into another vehicle's folder. These assets are not always cleared from memory between spawns, so an outdated copy can break the original vehicle later in the same session. Keep only the meshes you use, and rename both the mesh objects and their material names in your 3D software. [S1]

In material files, keep only the materials your mod uses. Rename the material's main key, `name` and `mapTo` to match the renamed material on the mesh. [S1] Use `materials.json`, not the deprecated `materials.cs`. You can also give the file itself a unique name, such as `mymod.materials.json`, to avoid clashing with base files. [S5] See [[main.materials.json (PBR 1.5)]].

Put vehicle content in its own subfolder under `/vehicles/`, and watch the console for "duplicate files found" warnings. [S5] Give the zip a unique file name; the guidelines suggest adding your username, for example `pickupengine_username`. [S2] Skins need their textures and `materials.json` in a subfolder, and a unique subfolder and "Global Skin" name. [S2]

A Blender tip from the docs: *Object > Clean up > Remove Unused Material Slots* shows which material slots a mesh really uses, which helps when meshes taken from BeamNG still carry unused development materials. [S1]

## When overwriting can't be avoided

- Rebuild the change as an alternate part instead of editing an official part in place. It is less convenient, but it survives game updates. [S1]
- If there is truly no way to avoid replacing stock content, post the mod in the Mods section of the forums instead of the repository. Forum mods do not have to meet repository standards. [S1]

## Shared assets (0.37+)

- Since 0.37, shared map assets live in a central `/assets` folder, and `.link` files in level folders point to them. Old paths keep working through these links. [S6][S7]
- BeamNG staff said in Sept 2025 that modders cannot make their own `.link` files yet. If you change a shared asset, copy it into your own mod and edit it there. Never overwrite files in `assets/`. [S7]

## Mod-vs-mod conflicts (player side)

- BeamNG's docs list conflicts between mods, mods replacing core files, and outdated or broken mods as common causes of mod problems. [S4]
- They recommend running no more than 20 to 30 mods at once, because some will conflict. [S8]
- A known issue in 0.39 and 0.40: somewhere between about 300 and 500 mods, the game stops loading more. Keep active mods under 300. [S9]
- In 2018 a staff member suspected that two repository mods sharing a zip name (both `dragstrip.zip`) could cause problems. Their fix was to turn off automatic mod updates in the options, then remove one mod with the X in the Mods Manager. [S10] (Old post; the UI may differ now.)
- 0.40 removed the "show possibly broken mods" button because it gave too many false positives. [S11]

## Common mistakes

- Copying a part file and leaving the original part name, or leaving extra unmodified parts in it. [S1]
- Exporting the whole donor vehicle mesh instead of only the changed objects. [S1]
- Shipping a full copied material file with unchanged material names. [S1]
- Using `materials.cs`. [S5]
- Installing a mod into the game install folder instead of the user folder, which can corrupt the installation. [S4]

## For AI agents

- Before packing, collect every JBeam part name, every `.dae` mesh object name and every material key/`name`/`mapTo` in the mod. Compare them against the user's game install (`<install>/vehicles/**` and the content zips there). Any match is an overwrite: rename it.
- Make sure the mod has no file at the same relative path as a game file, unless the user wants a forum-only mod and accepts that.
- Prefer `<modname>.materials.json` over a generic `main.materials.json` in folders the game already uses.
- Never write into `assets/` paths that the game owns.
- After loading, search the console or `beamng.log` for "duplicate files found".
- Suggest a zip name with the author's username as a suffix.

## Sources
- [S1] Overwriting game files issues: https://documentation.beamng.com/modding/mod-support/overwritting/ (official)
- [S2] Modding Guidelines: https://www.beamng.com/game/support/policies/modding-guidelines/ (official)
- [S3] Userfolder (Structure & Priority): https://documentation.beamng.com/support/userfolder/ (official)
- [S4] Common issues with mods: https://documentation.beamng.com/tutorials/mods/troubleshooting-mods/ (official)
- [S5] Mod Support (FAQ #5, #11): https://documentation.beamng.com/modding/mod-support/ (official)
- [S6] Indulge the Luxury in BeamNG.drive v0.37: https://beamng.com/game/news/blog/beamng-drive-v0-37/ (patch-notes)
- [S7] OFFICIAL – New Asset Management System (Brigo, BeamNG Team): https://www.beamng.com/threads/106367/ (staff-post)
- [S8] How to install mods: https://documentation.beamng.com/tutorials/mods/installing-mods/ (official)
- [S9] Known Issues (0.39, 0.40): https://documentation.beamng.com/known-issues/ (official)
- [S10] Conflicting mods from repo cannot be unsubscribed from (Nadeox1, BeamNG Team, 2018): https://www.beamng.com/threads/conflicting-mods-from-repo-cannot-be-unsubscribed-from.58987 (staff-post)
- [S11] Get Comfy and Split the Screen in v0.40: https://beamng.com/game/news/blog/beamng-drive-v0-40/ (patch-notes)

<!-- beamgraph:sources:start -->

---

## Sources & verification status

Checked claim by claim on 2026-12-14: 1 partly right, 17 confirmed. Anything not listed here has not been checked yet. Full table: [[Verification Ledger]].

**Partly right**

- A staff member suspected same-named repo zips could cause issues; workaround was disabling automatic mod updates and removing via Mods Manager X. ([BeamNG staff (forum)](https://www.beamng.com/threads/conflicting-mods-from-repo-cannot-be-unsubscribed-from.58987))

**Confirmed**

- Repository approval requires that a mod not conflict with original game files. ([official docs](https://documentation.beamng.com/modding/mod-support/overwritting/))
- Guidelines forbid overwriting default data including jbeam parts, .dae mesh names and materials.json objects. ([official docs](https://www.beamng.com/game/support/policies/modding-guidelines/))
- Files in the user folder at the same relative path as game files load instead of the game files. ([official docs](https://documentation.beamng.com/support/userfolder/))
- Copied JBeam parts must be renamed and leftover unmodified parts removed from the file. ([official docs](https://documentation.beamng.com/modding/mod-support/overwritting/))
- Export only modified mesh objects to the .dae and rename them uniquely. ([official docs](https://documentation.beamng.com/modding/mod-support/overwritting/))
- Copying a full vehicle model and material file to another vehicle can break the original in the same session because assets are not always cleared from memory. ([official docs](https://documentation.beamng.com/modding/mod-support/overwritting/))
- Material files should contain only used materials, with key, name and mapTo renamed to match the mesh material. ([official docs](https://documentation.beamng.com/modding/mod-support/overwritting/))
- Use materials.json instead of deprecated materials.cs; a uniquely named file like mymod.materials.json avoids conflicts. ([official docs](https://documentation.beamng.com/modding/mod-support/))
- Check the console for 'duplicate files found' warnings and use subfolders inside /vehicles/. ([official docs](https://documentation.beamng.com/modding/mod-support/))
- Unique zip filenames are required; adding the username is suggested. ([official docs](https://www.beamng.com/game/support/policies/modding-guidelines/))
- If overwriting is unavoidable, implement as alternate part or post on the forums instead of the repository. ([official docs](https://documentation.beamng.com/modding/mod-support/overwritting/))
- Since 0.37 shared map assets are centralised under /assets with .link files keeping old paths valid. ([BeamNG staff (forum)](https://www.beamng.com/threads/106367/))
- Custom .link files are not yet available to modders; modified assets must be copied into the mod, not overwritten in assets/. ([BeamNG staff (forum)](https://www.beamng.com/threads/106367/))
- BeamNG recommends not using more than 20-30 mods at once. ([official docs](https://documentation.beamng.com/tutorials/mods/installing-mods/))
- Known issue (0.39, 0.40): beyond roughly 300-500 mods the game refuses to load more; keep under 300. ([official docs](https://documentation.beamng.com/known-issues/))
- v0.40 removed the 'show possibly broken mods' button. ([patch notes](https://beamng.com/game/news/blog/beamng-drive-v0-40/))
- Mods replacing core files can break game logic and installing into the install folder can corrupt the install. ([official docs](https://documentation.beamng.com/tutorials/mods/troubleshooting-mods/))

<!-- beamgraph:sources:end -->
