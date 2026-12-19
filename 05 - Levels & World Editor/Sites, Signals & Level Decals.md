---
type: level-system
system: levels
file: "*.sites.json / signals.json / managedDecalData.json / *.decals.json"
connects_from:
  - "[[Level Structure & items.level.json]]"
  - "[[Navigation Map (map.json)]]"
connects_to:
  - "[[main.materials.json (PBR 1.5)]]"
  - "[[Texture Suffixes & DDS Cooking]]"
  - "[[Flowgraph & Missions]]"
  - "[[Roads, AI Navgraph & Traffic Data]]"
  - "[[Level Folder Anatomy & info.json]]"
  - "[[Bus Routes (buslines.json)]]"
---

# Sites, Traffic Signals & Level Decals

<!-- beamgraph:status:start -->
> [!success] Checked: 13 statements, last on 2026-12-12
> 8 confirmed, 3 corrected after the check, 2 advice. 2 of them measured in a game install. Details in [[#Sources & verification status|the list at the end]].
<!-- beamgraph:status:end -->

See also: [[Roads, AI Navgraph & Traffic Data]] (traffic setup), [[Level Folder Anatomy & info.json]] (where gameplay files sit), [[Bus Routes (buslines.json)]].

Besides terrain, roads and static meshes, a complete BeamNG level uses three JSON systems: sites for gameplay zones, signals for traffic light timing, and decals for projected grime and markings on surfaces.

## Sites (`*.sites.json`): gameplay locations and zones

You edit sites in World Editor > Gameplay > Sites Editor. A `*.sites.json` file holds gameplay coordinates that are not rendered. Missions, Career facilities, traffic parking and quick-travel garages read them.

- Standard file paths:
  - `levels/<map>/city.sites.json`: default map-wide zones, locations and parking spots.
  - `levels/<map>/facilities.sites.json` / `garages.sites.json`: Career facility and garage zones.
  - `gameplay/missions/<...>/bounds.sites.json`: mission boundary zones.
- Entities:
  - Locations are named points for POIs and mission markers.
  - Zones are polygons. When zones overlap, a numeric `priority` custom field decides, and the highest wins.
  - Parking spots have a position and orientation, tags such as `banned`, `forwards`/`backwards`, `perfect`, `street`, `nightTime`/`dayTime`, and a `probability` custom field.
  - There are also tags and custom metadata fields.
- Keep zone and parking-spot names stable once missions, Career or `*.facilities.json` reference them (facilities reference `zoneNames` and `parkingSpotNames`). The Sites docs page does not cover references from `*.buslines.json` or `*.vehGroup.json`.

## Traffic signals (`levels/<map>/signals.json`)

This file defines signal controllers, phase timing sequences and intersection controllers. It links road intersections (`DecalRoad` + [[Navigation Map (map.json)]]) to the physical traffic light props, so AI traffic stops and goes at the right time. After editing `map.json` or road segments, reload the navgraph (signals are finalized again when it reloads) and run Tools > Check Signal Errors. A signal too far from a valid road segment fails.

## Level decals (`managedDecalData.json` & `*.decals.json`)

Projected surface details (road markings, oil stains, cracks, skid marks, graffiti) are split across two JSON files:

| File | Role |
| :--- | :--- |
| `art/decals/managedDecalData.json` | Defines DecalData datablocks (material reference, atlas grid, `clippingAngle`, render priority, `fadeStartPixelSize` / `fadeEndPixelSize`). |
| `*.decals.json` (commonly `main.decals.json`) | Stores arrays of placed decal instances (position, normal, tangent, size, frame, UID), grouped by DecalData name. |

### Decal tips

- Combine decal variations into one texture atlas instead of many separate materials. The official decal data page lists this as a best practice, without giving a performance reason. Atlases are set up through `texRows`/`texCols`/`textureCoords`. Keep the atlas frame count `<= 16`.
- A decal is fully visible above `fadeStartPixelSize` and hidden below `fadeEndPixelSize`. Tune `clippingAngle` so decals do not stretch down steep curbs and walls, and use cooked `.dds` textures ([[Texture Suffixes & DDS Cooking]]).
- Old binary `.decals` files are deprecated. Resave the level to write `*.decals.json`, reload the level and check that `main.decals.json` holds your decals, and only then delete the old binary `.decals` file (the docs say to remove it after verifying the new output). Keep a backup.

<!-- beamgraph:sources:start -->

---

## Sources & verification status

Checked claim by claim on 2026-12-12: 3 partly right, 2 advice (a recommendation, not a checkable fact), 8 confirmed. Anything not listed here has not been checked yet. Full table: [[Verification Ledger]].

**Partly right**

- Zones have priority for overlap; parking spots have street and nightTime flags ([official docs](https://documentation.beamng.com/modding/levels/level_formats/sites/) § Zones / parking tags). **Correction:** priority is a custom field, and street/nightTime are tags; list the other tags.
- Keep zone/parking names stable once missions, facilities, buslines or vehGroup files reference them ([official docs](https://documentation.beamng.com/modding/levels/level_formats/sites/) § Stable names)
- Legacy binary .decals deprecated; resave to *.decals.json and delete binary ([official docs](https://documentation.beamng.com/modding/levels/level_formats/decals/) § Legacy binary .decals). **Correction:** Resave, then reload the level and check that main.decals.json holds the decals before deleting the binary .decals file (the docs say to remove it after verifying the new output). Keep a backup.

**Advice (a recommendation, not a checkable fact)**

- Always reload/re-save signals in Traffic Signals tool after editing map.json or roads (game install: lua/ge/extensions/core/trafficSignals.lua (onNavgraphReloaded, map.findClosestRoad), editor/trafficSignalsEditor.lua (Check Signal Errors)). Measured: Signals reload on navgraph reload and bind to the closest road at runtime; re-saving is not required by code. Checking errors after edits is good practice.
- Combine decal variations into an atlas rather than separate materials ([official docs](https://documentation.beamng.com/modding/levels/level_formats/decals/)). **Correction:** Official best practice (decal data page): use atlases for decal variations instead of many separate materials; no performance reason stated.

**Confirmed**

- Sites edited via World Editor -> Gameplay -> Sites Editor ([official docs](https://documentation.beamng.com/modding/levels/level_formats/sites/) § Editor)
- Standard sites files: city.sites.json, facilities.sites.json, garages.sites.json, mission bounds.sites.json ([official docs](https://documentation.beamng.com/modding/levels/level_formats/sites/) § Standard paths)
- signals.json at levels/<map>/signals.json defines controllers, phase sequences and links to traffic light props ([official docs](https://documentation.beamng.com/modding/levels/level_formats/signals/) § Structure)
- DecalData datablocks in art/decals/managedDecalData.json with material, atlas grid, clippingAngle, renderPriority, fadeStartPixelSize/fadeEndPixelSize ([official docs](https://documentation.beamng.com/modding/levels/level_formats/decals/) § managedDecalData.json)
- *.decals.json (commonly main.decals.json) stores instances grouped by DecalData name with position, normal, tangent, size, frame, UID ([official docs](https://documentation.beamng.com/modding/levels/level_formats/decals/) § .decals.json)
- Atlas frame count <= 16 ([official docs](https://documentation.beamng.com/modding/levels/level_formats/decals/) § Atlases)
- Above fadeStartPixelSize fully visible, below fadeEndPixelSize hidden ([official docs](https://documentation.beamng.com/modding/levels/level_formats/decals/) § Fade)
- *.decals.json, managedDecalData.json, *.sites.json and signals.json structure (game install: level archives). Measured: 21 main.decals.json files and no binary .decals. DecalData keys: material, textureCoordCount, size, fadeStartPixelSize, fadeEndPixelSize, renderPriority, texRows, texCols, frame, randomize, clippingAngle. signals.json keys: controllers, instances, sequences. Sites files include city, facilities, garages and bounds.

<!-- beamgraph:sources:end -->
