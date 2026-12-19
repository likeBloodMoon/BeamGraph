---
type: reference
system: lua
researched: 2026-12-14
connects_to:
  - "[[Lua Extensions & Script Mods]]"
  - "[[User Folder, Mods Manager & Troubleshooting]]"
  - "[[Hotkeys & Debug Overlays]]"
  - "[[Virtual Machines (VLUA, GELUA & UI)]]"
---
# Lua Debugging, Logs & Reloading

<!-- beamgraph:status:start -->
> [!success] Checked: 14 statements, last on 2026-12-14
> 14 confirmed. 1 of them measured in a game install. Details in [[#Sources & verification status|the list at the end]].
<!-- beamgraph:status:end -->

> Researched 2026-12-14 · Game version in sources: Lua debugger "0.27 and after"; other pages not version-stamped (docs site shows 0.40.2.0). Inline markers like [S1] point to the Sources list at the end of this note.

Script mod work is mostly a loop: edit a Lua file, reload the right VM, read the console or log, and repeat. This note lists the documented keys for reloading each VM, how to write log lines, how to open the consoles, the launch arguments that help with logging and debugging, and BeamNG's VS Code Lua debugger. Read it before you start a script mod, and point users here when they need to send you a log.
Debug overlays and camera keys are in [[Hotkeys & Debug Overlays]]; the VM overview is in [[Virtual Machines (VLUA, GELUA & UI)]].

## Reloading while you work

| Key | Action name | Reloads |
|---|---|---|
| Ctrl+L | `lua_reload` | GELUA [S1][S2] |
| Ctrl+R | `reload_vehicle` | the selected vehicle's VLUA (vehicle reload) [S1][S2] |
| Ctrl+Shift+R | `reload_all_vehicles` | all vehicles [S1][S2] |
| F5 | `cefdev_reload_ui` | the main UI [S1][S2] |

- Reloads try to keep the previous state. Extensions can help with `M.state` / `onSerialize` (see [[Lua Extensions & Script Mods]]) [S1][S3].
- If buggy code breaks the reload system itself, quit the game fully and restart it [S4].

## Consoles

- In-game system console: `~` on US layouts. On other layouts, find "Toggle System Console" (`toggleConsoleNG`) under Options → Controls → Bindings → General Debug [S4][S2].
- UI (CEF) console: Ctrl+U (`cefdev_console_toggle`) [S2]. The `-cefdev` launch argument enables the HTML UI developer tools [S5].
- `-console` opens a separate window with the log and a Lua prompt (Windows) [S5].
- The standalone tool `Bin64/console.x64.exe` runs Lua strings (`cmd "<lua>"`) or files outside the game. Its doc is marked incomplete [S6].

## Writing log lines

- `log(level, origin, message)` with levels `E`, `W`, `I` (the standalone console doc also lists `D`) [S4][S6].
- `dump(...)` and `print(...)` also log. The Debugging page says both log "with the highest severity level" but does not say which level that is [S4].
- Put at least one variable in each message so the line is useful later, e.g. `log("W", "myAuthor_hello", "bad id: " .. tostring(id))` (own example) [S4].

## The log file

- The game writes `beamng.log`. `-loglevel <level>` sets the minimum level written to it [S5].
- Other logging switches: `-logeverything`, `-loglevelWhitelist`, `-loglevelBlacklist`, `-noLogsLimit`, `-flushLogErrors` (flushes after every line, which helps when a crash cuts the log short) [S5].
- For support tickets BeamNG prefers a Support ID (an archive of logs, mod list and settings) from supportid.beamng.com [S7].
- User folder: on Windows under `%LOCALAPPDATA%/BeamNG`, on Linux `~/.local/share/BeamNG/BeamNG.drive/current`. The reliable way to find it is Launcher → Manage User Folder → Open [S8][S9].

## Useful launch arguments for script work

- `-lua "<code>"`, `-luafile <module>`, `-onLevelLoad_ext <extension>`: run code or load an extension at startup or on each level load [S5].
- `-level <name>`, `-vehicle <name>`: skip the menus for fast test cycles [S5].
- `-safemode`: all mods off, to tell whether your mod is the culprit [S5].
- `-userpath <path>`: a separate, clean user folder for testing [S5].
- `-quitonfatalerror`, `-batch`: for automated runs [S5].
- `-profiling`: Lua profiler from startup [S5].

## Lua debugger (VS Code)

- BeamNG publishes `vscode-lrdb` (LRDB) for breakpoints and stepping. It is available since 0.27 [S10].
- Start the game with `-luadebug` (required) and optionally `-attachOnStart` (the game waits for VS Code). The default port is `21110` [S5][S10].
- From Lua: `attachDebugger(port)`, `detachDebugger()`, `debugBreak()` [S10].
- It only works with the GameEngine Lua VM and is slow. Keep breakpoints few and attach late [S10].
- Breakpoints fail if the file path has double slashes, is relative, or lies outside the VS Code workspace [S10].

## Profiling

- `timeprobe()`, `gcprobe()` and `lua/common/luaProfiler.lua` time sections of code [S3].
- Ctrl+Shift+F → Tools → "Log gelua profile" logs the garbage per GELUA extension for the last frame [S3].
- Test with Options → Display → Limit framerate at 20 FPS [S3].

## Common mistakes

- Pressing Ctrl+L after editing vehicle Lua or a custom protocol. Both need Ctrl+R [S1][S11].
- Log lines with no variable context [S4].
- Expecting the LRDB debugger to stop in vehicle Lua [S10].

## For AI agents

- Ask the user which VM the edited file belongs to (`lua/ge` → Ctrl+L, `lua/vehicle` or `vehicles/*/lua` → Ctrl+R, `ui/` → F5).
- Ask for `beamng.log` from the user folder (or a Support ID), then grep for your mod's `origin` string and for `E` lines.
- To isolate mod conflicts, suggest `-safemode`, then enable mods one at a time.
- Use `-flushLogErrors` when the game crashes before the log ends.

## Unconfirmed

- Where `beamng.log` sits: on a Windows Steam install of 0.40.6.0 it is directly in the user folder's `current/` folder (`%LOCALAPPDATA%\BeamNG\BeamNG.drive\current\beamng.log`), next to `beamng.1.log` to `beamng.3.log` from earlier sessions. The official pages only say "the user folder" (see [[User Folder, Mods Manager & Troubleshooting]]).

## Sources
- [S1] Virtual Machines: https://documentation.beamng.com/modding/programming/virtualmachines/ (official)
- [S2] Default Keyboard Bindings: https://documentation.beamng.com/modding/input/default-keyboard-bindings/ (official)
- [S3] Improving framerate: https://documentation.beamng.com/modding/programming/performance/ (official)
- [S4] Debugging: https://documentation.beamng.com/modding/programming/debugging/ (official)
- [S5] Launch Arguments: https://documentation.beamng.com/modding/programming/launch_arguments/ (official)
- [S6] Lua Console (standalone): https://documentation.beamng.com/modding/programming/console/ (official)
- [S7] How to report issues: https://documentation.beamng.com/support/reporting_issues/ (official)
- [S8] User Folder: https://documentation.beamng.com/support/userfolder/ (official)
- [S9] User Files (support portal): https://beamng.com/game/support/portal/user-files/userfolder/ (official)
- [S10] vscode-lrdb Readme_BeamNG.md: https://github.com/BeamNG/vscode-lrdb/blob/master/Readme_BeamNG.md (official-github)
- [S11] Protocols: https://documentation.beamng.com/modding/protocols/ (official)

<!-- beamgraph:sources:start -->

---

## Sources & verification status

Checked claim by claim on 2026-12-14: 14 confirmed. Anything not listed here has not been checked yet. Full table: [[Verification Ledger]].

**Confirmed**

- Ctrl+L reloads GELUA, Ctrl+R the vehicle, Ctrl+Shift+R all vehicles, F5 the UI. ([official docs](https://documentation.beamng.com/modding/input/default-keyboard-bindings/))
- Reloads try to restore previous state. ([official docs](https://documentation.beamng.com/modding/programming/virtualmachines/))
- If buggy code breaks reload, restart the game. ([official docs](https://documentation.beamng.com/modding/programming/debugging/))
- ~ toggles the system console (toggleConsoleNG); Ctrl+U the UI console. ([official docs](https://documentation.beamng.com/modding/input/default-keyboard-bindings/))
- log(level, origin, msg) with E/W/I; dump and print log at highest severity. ([official docs](https://documentation.beamng.com/modding/programming/debugging/))
- -loglevel sets the minimum level written to beamng.log; -flushLogErrors flushes each message. ([official docs](https://documentation.beamng.com/modding/programming/launch_arguments/))
- -console opens a log window with Lua prompt (Windows); -cefdev enables UI devtools; -safemode disables all mods. ([official docs](https://documentation.beamng.com/modding/programming/launch_arguments/))
- Bin64/console.x64.exe runs Lua strings or files outside the game. ([official docs](https://documentation.beamng.com/modding/programming/console/))
- Support ID archives logs, mods list and settings for support. ([official docs](https://documentation.beamng.com/support/reporting_issues/))
- User folder: Windows %LOCALAPPDATA%/BeamNG; Linux ~/.local/share/BeamNG/BeamNG.drive/current; open via Launcher. ([official docs](https://documentation.beamng.com/support/userfolder/))
- LRDB debugger: -luadebug required, -attachOnStart optional, port 21110, since 0.27, GE VM only. ([official GitHub repo](https://github.com/BeamNG/vscode-lrdb/blob/master/Readme_BeamNG.md))
- Lua API attachDebugger(port), detachDebugger(), debugBreak(). ([official GitHub repo](https://github.com/BeamNG/vscode-lrdb/blob/master/Readme_BeamNG.md))
- timeprobe(), gcprobe(), lua/common/luaProfiler.lua and Ctrl+Shift+F > Tools > Log gelua profile for profiling. ([official docs](https://documentation.beamng.com/modding/programming/performance/))
- Exact folder of beamng.log inside the user folder. (game install: %LOCALAPPDATA%/BeamNG/BeamNG.drive/current/). Measured: Windows Steam install, game 0.40.6.0: beamng.log and beamng.1.log to beamng.3.log are in current/, not in a version subfolder.

<!-- beamgraph:sources:end -->
