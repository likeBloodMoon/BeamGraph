---
name: write-lua-extension
description: Write a game-engine (GE) or vehicle Lua extension for BeamNG.drive that loads cleanly, talks to other Lua VMs and the UI correctly, and can be reloaded while developing.
---

# Skill: Write a Lua extension

Read first: `10 - Script Mods & Protocols/Lua Extensions & Script Mods.md`, `Cross-VM Messaging (GELUA, VLUA & UI).md` and `Lua Debugging, Logs & Reloading.md`.

## Steps
1. Pick the VM. Logic about the world, missions or UI goes in GE Lua (`lua/ge/extensions/<author>/<name>.lua`, loaded as `<author>_<name>`). Logic inside one car goes in vehicle Lua (`lua/vehicle/extensions/` or a controller). Per-vehicle physics changes belong in JBeam, not Lua.
2. Start from `07 - Golden Starters/Starter - GE Lua Extension.lua`: `local M = {}`, local functions, hooks exported on `M`, `return M`.
3. Use only hooks you can find in the user's install (`lua/ge/main.lua`, `lua/common/extensions.lua`). `onExtensionLoaded` and `onUpdate` are documented.
4. Cross-VM calls are strings that run later: `be:getPlayerVehicle(0):queueLuaCommand(...)` (GE to car), `obj:queueGameEngineLua(...)` (car to GE), `guihooks.trigger(...)` (Lua to UI). Throttle anything sent to the UI.
5. Load the extension explicitly with `extensions.load("<author>_<name>")`. To load it at startup, use `07 - Golden Starters/Starter - modScript.lua` in `scripts/<mod>/modScript.lua`: `setExtensionUnloadMode("<author>_<name>", "manual")` first, then `extensions.load(...)`. Tested on 0.40.6.0; the game marks this route as deprecated in a code comment.
6. Log with your mod id: `log("I"|"W"|"E", "<modid>", message)`. Reload GE Lua with Ctrl+L, vehicle Lua with Ctrl+R.

## Done when
- The extension loads without errors in `beamng.log` (search for your mod id and lines marked `E`).
- `python scripts/lint_mod.py <mod>` reports no packing problems and no `[OVERWRITE]` of game Lua files.
