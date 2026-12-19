---
type: architecture
system: lua
file: /lua/vehicle/ & /lua/ge/ & /ui/
connects_from:
  - "[[index]]"
  - "[[Hotkeys & Debug Overlays]]"
connects_to:
  - "[[Vehicle Lua (vlua) & Electrics]]"
  - "[[Flowgraph & Missions]]"
  - "[[Cross-VM Messaging (GELUA, VLUA & UI)]]"
  - "[[Lua Extensions & Script Mods]]"
  - "[[Lua Debugging, Logs & Reloading]]"
  - "[[HUD App Data Flow (Streams, bngApi & guihooks)]]"
---

# Virtual Machines (`VLUA`, `GELUA` & `UI`)

<!-- beamgraph:status:start -->
> [!success] Checked: 5 statements, last on 2026-12-12
> 4 confirmed, 1 corrected after the check. Details in [[#Sources & verification status|the list at the end]].
<!-- beamgraph:status:end -->

See also: [[Cross-VM Messaging (GELUA, VLUA & UI)]] (full call table and performance rules), [[Lua Extensions & Script Mods]], [[HUD App Data Flow (Streams, bngApi & guihooks)]].

BeamNG runs scripts in three types of virtual machine. One VM cannot read another VM's variables in memory.

## How the VMs compare

| VM | Folder | Thread / process | Update rates | Hot reload |
| :--- | :--- | :--- | :--- | :--- |
| `VLUA` (Vehicle Lua) | `/lua/vehicle/` | One thread per spawned vehicle | Physics (`2000 Hz` via `onPhysicsStep`) + graphics (`onGraphicsStep`) | `Ctrl + R` (active) / `Ctrl + Shift + R` (all) |
| `GELUA` (GameEngine Lua) | `/lua/ge/` | Single main thread | Graphics (`update`) + UI (`onGuiUpdate`) | `Ctrl + L` |
| `UI` (HTML/JS CEF) | `/ui/` | Separate process per UI (Main Menu, Dashboard, GPS) | Variable (ideally 60 FPS, often 30 or less; secondary UIs such as dashboards run slower) | `F5` (main UI) |

Shared libraries in `/lua/common/` can be loaded with `require()` from both `VLUA` and `GELUA`.

## Calling between VMs

Because the VMs are isolated, they send commands to each other asynchronously, either through queues or through VLUA mailboxes (higher throughput, GELUA → VLUA only):

| Direction | API call |
| :--- | :--- |
| VLUA → GELUA | `obj:queueGameEngineLua("myFunc()")` |
| GELUA → specific VLUA | `be:getPlayerVehicle(0):queueLuaCommand("myFunc()")` |
| GELUA → all VLUA | `be:queueAllObjectLua("myFunc()")` |
| VLUA → all VLUA | `BeamEngine:queueAllObjectLua("myFunc()")` |
| UI (JS) → GELUA | `bngApi.engineLua("myFunc()")` |
| UI (JS) → specific VLUA | `bngApi.engineLua("be:getPlayerVehicle(0):queueLuaCommand('myFunc()')")` |

For high-frequency data sent into a vehicle, prefer VLUA mailboxes over compiling queued Lua code strings every frame. GELUA writes with `be:sendToMailbox(addr, data)` and VLUA polls `obj:getLastMailbox(addr)`. Mailboxes carry data only and are faster than queues. Only the GELUA → VLUA direction is documented, so mailboxes cannot send telemetry out of a vehicle. For HUD app gauges, use streams or `guihooks` ([[HUD App Data Flow (Streams, bngApi & guihooks)]]). Since v0.39 `guihooks.trigger` reaches only the main UI, not vehicle HTML textures, so in-car dashboard screens get their data from their JBeam controller ([[Vehicle Dashboard Screens (HTML Textures)]]; [v0.39 notes](https://beamng.com/game/news/patch/beamng-drive-v0-39/)).

<!-- beamgraph:sources:start -->

---

## Sources & verification status

Checked claim by claim on 2026-12-12: 1 partly right, 4 confirmed. Anything not listed here has not been checked yet. Full table: [[Verification Ledger]].

**Partly right**

- Use VLUA mailboxes for high-frequency telemetry (gauges, external bridges) ([official docs](https://documentation.beamng.com/modding/programming/virtualmachines/) § Mailboxes). **Correction:** Mailboxes are GELUA->VLUA only. For HUD apps use streams or guihooks; since v0.39 guihooks.trigger reaches only the main UI, not vehicle HTML textures (https://beamng.com/game/news/patch/beamng-drive-v0-39/), so dashboard screens get data from their JBeam controller.

**Confirmed**

- Three VM types VLUA (/lua/vehicle/, one per vehicle, own thread), GELUA (/lua/ge/, main thread), UI (/ui/, separate process each); /lua/common shared ([official docs](https://documentation.beamng.com/modding/programming/virtualmachines/))
- VLUA 2000 Hz via onPhysicsStep and onGraphicsStep; GELUA update and onGuiUpdate ([official docs](https://documentation.beamng.com/modding/programming/virtualmachines/))
- Reload hotkeys Ctrl+R (active vehicle), Ctrl+Shift+R (all), Ctrl+L (GELUA), F5 (UI) ([official docs](https://documentation.beamng.com/modding/programming/virtualmachines/))
- Cross-VM calls: obj:queueGameEngineLua, be:getPlayerVehicle(0):queueLuaCommand, be:queueAllObjectLua, BeamEngine:queueAllObjectLua, bngApi.engineLua ([official docs](https://documentation.beamng.com/modding/programming/virtualmachines/) § Communication)

<!-- beamgraph:sources:end -->
