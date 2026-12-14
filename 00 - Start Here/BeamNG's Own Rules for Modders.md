---
type: guide
system: core
file: "NOTE_FOR_MODDERS.md (game folder root)"
connects_from:
  - "[[index]]"
  - "[[New to BeamNG Modding]]"
connects_to:
  - "[[Mod Folder Anatomy & VFS]]"
  - "[[Texture Suffixes & DDS Cooking]]"
  - "[[How the Game Loads JBeam]]"
  - "[[Mod Repository Submission & Rules]]"
  - "[[Mod Licensing, EULA & Asset Rights]]"
  - "[[Packing & Shipping a Mod]]"
  - "[[Avoiding Overwrites & Mod Conflicts]]"
---

# BeamNG's Own Rules for Modders

BeamNG.drive ships a file called `NOTE_FOR_MODDERS.md` in the root of the game folder (seen in 0.40.6.0). It is the developers' own short list of rules, and it asks that coding tools follow it too. This page summarises it in our words; open the file in your install for the original. The official web policy is the Modding Guidelines at beamng.com, summarised in [[Mod Repository Submission & Rules]]. The EULA side is in [[Mod Licensing, EULA & Asset Rights]].

See also: [[Mod Repository Submission & Rules]] · [[Mod Licensing, EULA & Asset Rights]] · [[Packing & Shipping a Mod]] · [[Avoiding Overwrites & Mod Conflicts]]

## The rules in short

| Topic | What BeamNG asks |
| :--- | :--- |
| Game folder | Read only. Never change, add or delete files there; updates overwrite it. |
| Where to work | `mods/unpacked/<modname>/` in the user folder. Pack to a `.zip` to release. The zip must work when dropped into `mods/`, with no extra steps. |
| Layout | The mod folder mirrors the game folder: `vehicles/<model>/`, `levels/<level>/`, `lua/ge/extensions/<mod>/`, `lua/vehicle/extensions/`, `scripts/<mod>/modScript.lua`, `ui/modules/apps/<AppName>/`. The full list of valid zip-root folders is in [[Packing & Shipping a Mod]]. |
| Names | Everything unique: zips, folders, files, JBeam parts, meshes, materials, extensions. The file suggests a `name_username` pattern. |
| No overrides | Do not overwrite default files, parts, meshes or materials. Add a new part, slot or skin instead of copying a whole car or map. |
| Zip names | Only letters, digits, `-` and `_`. No version in the name; keep the same name across updates. |
| Work from the game | Before writing a file, find a game file of the same type and follow its structure. Only use Lua functions that exist in the game's `lua/` folder. Reuse the game's helper libraries. |
| Lua version | LuaJIT (Lua 5.1). Log with `log('I', 'mymod', 'message')`. |
| JBeam | Check node and beam names against the base vehicle and keep them unique. |
| Testing | Fix every console error and warning your mod causes; the full log is `beamng.log` in the user folder. Test with only your mod enabled. Run it in game before you call it done. |
| Content rights | Only content you made or may use. Generated content based on copyrighted brands, models or textures does not pass approval without the owner's permission. |
| Size | Remove unused files, notes, logs and readmes. |
| Textures | Name PNGs `*.color.png`, `*.normal.png` or `*.data.png`. The game converts them to DDS in the user folder's `temp/`. Ship those DDS files where the PNGs were and keep referencing `.png` in `materials.json`. |
| Skins | Textures and `materials.json` go in a uniquely named subfolder. |
| Repository | Add a description and at least two screenshots. On an update, bump the version and summarise the changes. |

## How it compares with the official Modding Guidelines

The file and the web [Modding Guidelines](https://www.beamng.com/game/support/policies/modding-guidelines/) agree on these points: the zip works when dropped into `mods/`; zip names use only letters, digits, `-` and `_`, with no version number; names are unique; default parts, meshes and materials are not overwritten; a whole car or map is not copied for one detail; console errors are fixed; there are no readmes or unused files; skins sit in a unique subfolder; an update keeps the zip name and raises the version. Details: [[Mod Repository Submission & Rules]].

They differ in two small ways:
- The guidelines ask for "at least two images" in the listing, not specifically screenshots.
- The file mentions generated content based on copyrighted brands, models or textures. The web guidelines have no rule on generated or AI content; they only ban copyrighted content and other users' content without permission. See [[Mod Licensing, EULA & Asset Rights]].

## How BeamGraph follows it

- Read-only game folder: `scripts/beamgraph.py` only reads the install and refuses to write its index there.
- Work from real game files: the local index and [[What Official Content Uses (game 0.40.6.0)]] exist for this.
- Check names against the base vehicle: `scripts/lint_mod.py` does this for add-on parts when the index exists.
- Test in game before calling it done: the linter is static and cannot replace this step.

## Common pitfalls

- A part name that already exists in the base game: the two silently replace each other. Prefix your part, mesh and material names.
- A version number in the zip name: players end up with two copies of the mod.
