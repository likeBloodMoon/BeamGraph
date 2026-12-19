---
type: reference
system: packaging
researched: 2026-12-14
connects_to:
  - "[[Avoiding Overwrites & Mod Conflicts]]"
  - "[[Mod Folder Anatomy & VFS]]"
  - "[[User Folder, Mods Manager & Troubleshooting]]"
  - "[[BeamNG's Own Rules for Modders]]"
---
# Packing & Shipping a Mod

<!-- beamgraph:status:start -->
> [!success] Checked: 17 statements, last on 2026-12-14
> 17 confirmed. Details in [[#Sources & verification status|the list at the end]].
<!-- beamgraph:status:end -->

> Researched 2026-12-14 · Game version in sources: docs pages last modified April 2026 (0.38/0.39 era); applies to 0.40.x unless noted. Inline markers like [S1] point to the Sources list at the end of this note.

A BeamNG mod is shipped as a single `.zip` that the game mounts straight from the `mods` folder of the user folder, without extracting it. Whether a mod works for other people depends almost entirely on how that zip is laid out. Use this note when you turn a mod that works on your machine (usually sitting in `mods/unpacked/`) into a file you give to someone else or upload to the repository. See [[Mod Folder Anatomy & VFS]] for how the game merges the zip into its virtual file system, and [[Avoiding Overwrites & Mod Conflicts]] for naming rules inside the zip. The game's own rule file ([[BeamNG's Own Rules for Modders]]) and [[Mod Repository Submission & Rules]] cover zip names and what to leave out.

## Top-level folders go at the zip root

- When someone opens your zip, the first thing they see must be the game's own top-level folders (`vehicles`, `levels`, `lua`, `ui`, `art`, ...), not a folder named after your mod. [S1]
- If the first entry in the zip is your mod's name, it is packed wrong. [S1]
- Select the top-level folder(s) inside your mod folder and compress those. Do not compress the mod folder itself. [S1]
- You can name the zip file anything (keep it relevant to the mod). The zip stands in for the folder that held the content. [S1]
- The mod support FAQ says the same: files go in a proper structure such as `/vehicles/yourmod/`, with no loose files at the zip root and no extra wrapper folders. [S2]

For example, while developing, a config mod might live at `mods/unpacked/my_new_config/vehicles/pessima/<config>.pc`. You zip the `vehicles` folder, so the zip contains `vehicles/pessima/<config>.pc`. [S1]

## Valid top-level folders

The packing guide lists these as the top-level folders a mod can use [S1]:

| Folder | Holds |
|---|---|
| `vehicles` | individual vehicles |
| `levels` | individual levels |
| `art` | common assets for levels and missions, always loaded |
| `assets` | assets shared between levels, used with the asset linking system |
| `lua` | regular Lua scripts and code |
| `scripts` | basic scripts, usually for loading Lua extensions |
| `ui` | UI app content |
| `gameplay` | mission files |
| `settings` | settings files such as extra input maps |
| `trackEditor` | saved Track Builder files |
| `vehicleGroups` | files made in the Vehicle Groups Editor |

## Several top-level folders, or several mods in one file

- If a mod has more than one top-level folder (an Automation car usually has `vehicles` and `art`), select all of them together and compress them into one zip. [S1]
- To ship several vehicles in one file, merge them so every vehicle folder sits under one shared `vehicles` folder, then zip that. Do not put zips inside a zip. [S1][S3]
- For vehicle packs, the FAQ says to use one zip with each vehicle in its own folder inside it. Automation `art` folders may sit at the root. [S2]

## Packing from inside the game (Mods Manager)

- The in-game Mods Manager has Pack and Unpack buttons. Pack compresses `mods/unpacked/<name>/` into `mods/<name>.zip`; Unpack extracts it back into `mods/unpacked/<name>/` so you can keep editing. [S4]
- The docs reach it through ESC menu > Mods > Mods Manager > select the mod > PACK. [S4] The skin tutorial reaches the same button through Repository > Mod Manager. [S5]
- Close code editors and file explorer windows first so no file is locked during packing. [S4]
- Working mods are developed under `mods/unpacked/<your_mod>/`; the protocol and skin tutorials both start there. [S4][S5]

## Automation (Camshaft) exports

- Upload the BeamNG export of the car, not the Automation `.car` save file. The repository does not accept raw `.car` files. [S3][S2]
- By default, Automation's export button writes an already correctly packed zip into your BeamNG mods folder, ready to upload. [S3]
- If you exported as an unpacked mod or edited the files by hand, re-pack: select the `vehicles` and `art` folders and zip them together. [S3]
- To combine several Automation cars, extract each one and merge their `vehicles` and `art` contents. Duplicate-file prompts during that merge can be ignored, because the shared Automation files are identical. [S3]

## Shipping outside the repository

- Users install a manual download by dropping the zip, unextracted, into `<user folder>/mods/`, creating the `mods` folder if it does not exist. [S6]
- An installer you write should find the user folder and copy the zip as-is into `USER_FOLDER/mods/` without extracting it. For manual installs, BeamNG suggests linking users to `https://go.beamng.com/installing-mods-manually`. [S4]
- The docs warn players to be careful with mods shipped as EXE or other non-zip formats, as these can hide malware. [S6]

## Common mistakes

- Zipping the mod folder that contains `vehicles`/`levels` instead of the top-level folders themselves. [S1]
- Shipping lone changed files (for example a single `.pc`) without their folder structure. [S1]
- Putting unrelated files or folders outside the valid top-level directories. [S1]
- Uploading an Automation `.car` file instead of the exported zip. [S3]
- Nesting separate zips inside one zip instead of merging folders. [S3]
- A badly packed mod does not show up in game; in rare cases it can also leave the in-game repository stuck on "Loading..". [S6][S7]

## For AI agents

- After building a zip, list its entries (`unzip -l` / `zipfile.namelist()`): every entry must start with one of `vehicles/ levels/ art/ assets/ lua/ scripts/ ui/ gameplay/ settings/ trackEditor/ vehicleGroups/`. Fail if any entry starts with a mod-name folder or sits loose at the root. A readme at the root breaks the repository guidelines: warn and suggest moving the text to the listing overview. Treat a LICENSE file as a warning, since its status is not documented. Ignore a root `mod_info/` folder: zips downloaded from the repository are reported to carry it (not confirmed by an official source). BeamGraph's `scripts/lint_content.py` follows these rules.
- Pack from `<user folder>/mods/unpacked/<mod>/`. The output goes to `<user folder>/mods/<mod>.zip`.
- For Automation exports expect exactly `vehicles/` and `art/` at the root.
- To merge packs, merge the folder trees. Do not put a zip inside a zip.
- Never extract the zip into `mods/` when installing; copy the file.
- Check the user's install: open the user folder (see [[User Folder, Mods Manager & Troubleshooting]]) and confirm the zip sits directly in `mods/`, not in a subfolder.

## Sources
- [S1] Correctly packing mods: https://documentation.beamng.com/modding/mod-support/mod_packing/ (official)
- [S2] Mod Support (FAQ): https://documentation.beamng.com/modding/mod-support/ (official)
- [S3] Common Automation export issues: https://documentation.beamng.com/modding/mod-support/automation/ (official)
- [S4] Protocols (programming / distributing your protocol): https://documentation.beamng.com/modding/protocols/ (official)
- [S5] Skin tutorial: https://documentation.beamng.com/modding/materials/vehicle/skinsystem/skintutorial/ (official)
- [S6] How to install mods: https://documentation.beamng.com/tutorials/mods/installing-mods/ (official)
- [S7] Repository Troubleshooting: https://documentation.beamng.com/support/troubleshooting/repository_troubleshooting/ (official)

<!-- beamgraph:sources:start -->

---

## Sources & verification status

Checked claim by claim on 2026-12-14: 17 confirmed. Anything not listed here has not been checked yet. Full table: [[Verification Ledger]].

**Confirmed**

- The first entries inside a mod zip must be top-level game folders (vehicles, levels, lua, ui, art...), not a folder named after the mod. ([official docs](https://documentation.beamng.com/modding/mod-support/mod_packing/))
- You compress the top-level folder(s) inside the mod folder, not the mod folder itself; the zip name itself is free. ([official docs](https://documentation.beamng.com/modding/mod-support/mod_packing/))
- Valid top-level mod folders are vehicles, levels, art, assets, lua, scripts, ui, gameplay, settings, trackEditor, vehicleGroups. ([official docs](https://documentation.beamng.com/modding/mod-support/mod_packing/))
- Mods with several top-level folders (e.g. Automation vehicles + art) must have all of them selected and zipped together. ([official docs](https://documentation.beamng.com/modding/mod-support/mod_packing/))
- Several vehicles in one file are packed by merging their folders under a single vehicles folder, not by zipping zips. ([official docs](https://documentation.beamng.com/modding/mod-support/automation/))
- The mod-support FAQ says to use /vehicles/yourmod/ structure without loose root files or extra folder layers. ([official docs](https://documentation.beamng.com/modding/mod-support/))
- The in-game Mods Manager can Pack mods/unpacked/<name>/ into mods/<name>.zip and Unpack it back. ([official docs](https://documentation.beamng.com/modding/protocols/))
- Close editors and explorer windows before packing to avoid locked files. ([official docs](https://documentation.beamng.com/modding/protocols/))
- The skin tutorial reaches Pack via Repository > Mod Manager and starts work in the unpacked folder. ([official docs](https://documentation.beamng.com/modding/materials/vehicle/skinsystem/skintutorial/))
- Repository needs the BeamNG export of an Automation car, not the .car file. ([official docs](https://documentation.beamng.com/modding/mod-support/automation/))
- Automation's default export writes a correctly packed zip into the BeamNG mods folder. ([official docs](https://documentation.beamng.com/modding/mod-support/automation/))
- Unpacked/hand-edited Automation exports must be re-zipped from vehicles and art folders. ([official docs](https://documentation.beamng.com/modding/mod-support/automation/))
- Duplicate-file warnings when merging Automation vehicle folders can be ignored. ([official docs](https://documentation.beamng.com/modding/mod-support/automation/))
- Manual install means placing the unextracted zip in <userfolder>/mods (create the folder if missing). ([official docs](https://documentation.beamng.com/tutorials/mods/installing-mods/))
- Third-party installers should copy the zip as-is into USER_FOLDER/mods and may link go.beamng.com/installing-mods-manually. ([official docs](https://documentation.beamng.com/modding/protocols/))
- Mods in EXE or other non-zip formats should be treated with suspicion. ([official docs](https://documentation.beamng.com/tutorials/mods/installing-mods/))
- Incorrectly packed mods do not appear in game and rarely can stall the in-game repository loading. ([official docs](https://documentation.beamng.com/support/troubleshooting/repository_troubleshooting/))

<!-- beamgraph:sources:end -->
