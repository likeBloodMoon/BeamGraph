---
type: architecture
system: core
file: /vehicles/ & /levels/
connects_from:
  - "[[index]]"
connects_to:
  - "[[blender5-collada Workflow]]"
  - "[[JBeam Anatomy & Slots]]"
  - "[[main.materials.json (PBR 1.5)]]"
  - "[[Vehicle Configs (.pc & info.json)]]"
  - "[[Level Structure & items.level.json]]"
  - "[[Mod Migration Guide (v0.37 to v0.40)]]"
  - "[[Packing & Shipping a Mod]]"
  - "[[Avoiding Overwrites & Mod Conflicts]]"
  - "[[User Folder, Mods Manager & Troubleshooting]]"
---

# Mod Folder Anatomy & VFS

<!-- beamgraph:status:start -->
> [!warning] Checked: 7 statements, last on 2026-12-12
> 4 confirmed, 2 corrected after the check, 1 still without a source. Details in [[#Sources & verification status|the list at the end]].
<!-- beamgraph:status:end -->

See also: [[Packing & Shipping a Mod]] · [[Avoiding Overwrites & Mod Conflicts]] · [[User Folder, Mods Manager & Troubleshooting]]

At runtime BeamNG.drive overlays the base archives, unpacked mod folders and packed `.zip` mods into one Virtual File System (VFS). Every path in JBeam, `main.materials.json`, `items.level.json` and Lua resolves from that virtual root.

## User folder locations (v0.37+)

Since v0.37 BeamNG no longer creates numbered version folders (`0.36/`). It uses a single `current/` folder nested under `BeamNG/BeamNG.drive/`, and a custom location is set in an `.ini` file instead of the Windows Registry:

| OS | Default user folder | File for a custom path |
| :--- | :--- | :--- |
| Windows | `%LOCALAPPDATA%\BeamNG\BeamNG.drive\current\` | `%LOCALAPPDATA%\BeamNG\BeamNG.drive.ini` (`userFolder = ...`) |
| Linux | `~/.local/share/BeamNG/BeamNG.drive/current/` | `~/.local/share/BeamNG/BeamNG.drive.ini` |

> After a major update (0.39 → 0.40), BeamNG clears temporary caches and cleans up `current/`. Unknown files are backed up to a dated folder next to it, and mods are disabled on purpose. Known issue in 0.39/0.40: the step that disables mods may not work in every case. Details: [[User Folder, Mods Manager & Troubleshooting]].

## Vehicle mod layout

Inside a release `.zip`, the top level must be the game's root folders (here `vehicles/`). The official packing guide lists `vehicles`, `levels`, `art`, `assets`, `lua`, `scripts`, `ui`, `gameplay`, `settings`, `trackEditor` and `vehicleGroups` ([[Packing & Shipping a Mod]]). Never wrap them in an extra `my_mod_v1/` folder:

```text
my_vehicle_mod.zip
└── vehicles/
    └── my_car/
        ├── info.json                     # Vehicle selector card
        ├── info_sport.json               # Trim card -> [[Vehicle Configs (.pc & info.json)]]
        ├── sport.pc                      # Part tree, $vars, paints
        ├── sport.jpg                     # Thumbnail (.jpg recommended; aspect ratio not documented)
        ├── my_car.dae                    # Meshes -> [[blender5-collada Workflow]]
        ├── my_car.jbeam                  # Root JBeam ("slotType": "main")
        ├── my_car_engine.jbeam           # Powertrain -> [[Powertrain Architecture]]
        ├── main.materials.json           # PBR 1.5 -> [[main.materials.json (PBR 1.5)]]
        ├── my_car_main_b.color.png       # Textures -> [[Texture Suffixes & DDS Cooking]]
        ├── my_car_main_nm.normal.png
        ├── my_car_main_r.data.png
        └── lua/
            └── custom_electrics.lua      # VLUA -> [[Vehicle Lua (vlua) & Electrics]]
```

## Level mod layout

A level mod sits directly under `levels/<levelname>/` at the ZIP root ([[Level Structure & items.level.json]]):

```text
my_level_mod.zip                      # typical layout, not exhaustive
└── levels/
    └── my_map/
        ├── info.json                     # Level title, previews, spawnPoints
        ├── my_map_preview.jpg            # Preview image (the docs call preview.png required)
        ├── map.json                      # Optional manual AI graph -> [[Navigation Map (map.json)]]
        ├── my_map.ter                    # Terrain heightmap + layer mask
        ├── main/
        │   └── items.level.json          # Line-delimited scene objects
        ├── forest/
        │   └── *.forest4.json            # Placed forest instances
        └── art/
            ├── forest/managedItemData.json
            ├── terrains/main.materials.json
            ├── roads/main.materials.json
            └── shapes/
```

## Unpacked for development vs. packed for release

| Mode | Path | Use |
| :--- | :--- | :--- |
| Unpacked (dev) | `<UserFolder>/mods/unpacked/<mod_name>/vehicles/my_car/` | Quick iteration with `Ctrl + R` (vehicle reload) and `Ctrl + L` (GELUA reload). |
| Packed (release) | `<UserFolder>/mods/<mod_name>.zip` | Distribution. Ship the cooked `.dds` textures and leave out the source PNGs (the JSON keeps its `.png` references), so players do not have to cook textures locally. |

> Use full VFS paths, as all official doc examples do (for example `/vehicles/my_car/my_car_main_b.color.png` or `/levels/my_map/art/shapes/...`), instead of bare file names without folders. This is best practice.

<!-- beamgraph:sources:start -->

---

## Sources & verification status

Checked claim by claim on 2026-12-12: 2 partly right, 1 no source found, 4 confirmed. Anything not listed here has not been checked yet. Full table: [[Verification Ledger]].

**Partly right**

- ZIP root must be vehicles/ or levels/ directly, never a wrapper folder ([official docs](https://documentation.beamng.com/modding/mod-support/mod_packing/)). **Correction:** Top level must be the game's root folders; the official packing guide lists vehicles, levels, art, assets, lua, scripts, ui, gameplay, settings, trackEditor, vehicleGroups. Lint should not error on ui/ or lua/ only mods. Source: https://documentation.beamng.com/modding/mod-support/mod_packing/
- Config info file info_<config>.json and 16:9 thumbnail <config>.png ([official docs](https://documentation.beamng.com/modding/vehicle/tutorials/configs/)). **Correction:** Thumbnails can be .jpg (recommended smaller); aspect ratio not documented.

**No source found**

- v0.38+ explicit full VFS paths required instead of bare filenames ([source](https://beamng.com/game/news/patch/beamng-drive-v0-38)). Check in your install: In-game test on 0.40: a material with a bare texture filename vs a full /vehicles/... path, then check beamng.log for warnings or missing textures.

**Confirmed**

- v0.37+ user folder %LOCALAPPDATA%\BeamNG\BeamNG.drive\current\ (Linux ~/.local/share/BeamNG/BeamNG.drive/current/) ([official docs](https://beamng.com/game/news/announce/user-folder-migration-changes))
- Custom path via BeamNG.drive.ini (userFolder = ...); registry no longer used ([official docs](https://beamng.com/game/support/portal/user-files/userfolder/))
- After major updates caches cleared and mods disabled ([patch notes](https://beamng.com/game/news/patch/beamng-drive-v0-38) § Game Engine)
- Unpacked dev mods at <UserFolder>/mods/unpacked/<mod_name>/ ([official docs](https://documentation.beamng.com/modding/mod-support/mod_packing/))

<!-- beamgraph:sources:end -->
