---
type: reference
system: packaging
researched: 2026-12-14
connects_to:
  - "[[Mod Folder Anatomy & VFS]]"
  - "[[New to BeamNG Modding]]"
  - "[[Packing & Shipping a Mod]]"
  - "[[Console Error & Symptom Index]]"
  - "[[Mod Migration Guide (v0.37 to v0.40)]]"
---
# User Folder, Mods Manager & Troubleshooting

<!-- beamgraph:status:start -->
> [!success] Checked: 26 statements, last on 2026-12-14
> 24 confirmed, 2 corrected after the check. 1 of them measured in a game install. Details in [[#Sources & verification status|the list at the end]].
<!-- beamgraph:status:end -->

> Researched 2026-12-14 · Game version in sources: user-folder layout from 0.37 (Sept 2025); docs updated through July–Oct 2026; known issues for 0.40. Inline markers like [S1] point to the Sources list at the end of this note.

Every mod you test or support ends up in the player's user folder. Most "my mod is broken" reports are solved with BeamNG's own launcher tools: Safe Mode, Clear Cache and Clean Install. This note covers where the user folder lives since 0.37, how repository mods and manual mods are installed and managed, which support steps BeamNG documents, and where the logs are. Use it to debug your own mod or to answer bug reports from players. For background, see [[Mod Folder Anatomy & VFS]] and [[New to BeamNG Modding]]. To look up an error, see [[Console Error & Symptom Index]]. For version changes, see [[Mod Migration Guide (v0.37 to v0.40)]].

## Where the user folder is (0.37 and later)

- From 0.37 the user folder no longer changes with each version. The old location was `AppData/Local/BeamNG.drive/0.36/`; the new one is `AppData/Local/BeamNG/BeamNG.drive/current/`. Note the extra `BeamNG/` level. [S1]
- Windows default: `%LOCALAPPDATA%\BeamNG\BeamNG.drive\current`. Linux default: `~/.local/share/BeamNG/BeamNG.drive/current`. [S2]
- The reliable way to open it is the launcher: Manage User Folder > Open in Explorer / Open user folder. [S1][S3]
- A tool should read `BeamNG.drive.ini` (Windows `%LOCALAPPDATA%\BeamNG\BeamNG.drive.ini`, Linux `~/.local/share/BeamNG/BeamNG.drive.ini`). The `userFolder` key, if present, gives the location: an absolute path is used as is, a relative path is relative to the ini's folder, and an empty value means the default. The `version` key holds the installed game version. [S2]
- On Windows, the game stopped storing this information in the registry in 0.37 and now uses plain text files. [S1]
- Do not put the user folder inside the install folder. Steam may delete unknown files there when it updates, verifies or reinstalls the game. [S3]

The user folder holds [S3] `mods/` (all mods, including repository downloads), `temp/` (cache), `settings/`, `replays/`, `screenshots/`, `vehicles/…` (user configs), `levels/…` and `flowEditor/` (editor saves).

The user folder mirrors the game folder's layout. A file at the same relative path in the user folder is loaded instead of the game's file. [S3]

## Major updates and mods

- A major update changes the second number (0.39 to 0.40); a minor update changes the third (0.38.4 to 0.38.5). [S3]
- After a major update the user folder is cleaned up automatically. Unknown files are backed up to a folder next to `current/`, named by date and version. [S3] The 0.37 announcement says this cleanup also deactivates mods on purpose. [S1]
- A known issue in 0.39 and 0.40: the automatic mod-disable after an update may not work in every case. [S4]
- To bring files back by hand, go to Launcher > Manage User Folder > Manage backups, pick a version and click Open backup folder. Move files a few at a time, not all at once. [S5]

## Repository mods vs manual mods

- Repository mods install automatically. Open the in-game Repository from the main menu or sidebar, or use the website's buttons. Subscribe downloads the mod, turns it on, and gives you automatic updates. On the website, View ingame opens the mod in the game, and Download Now saves the zip, which you then install by hand. [S6]
- For a manual install, do not extract the zip. Put it in `<user folder>/mods/`, creating the folder if needed. If the mod has no errors it then shows up in the Mods Manager. [S6]
- Community reports (2018) say repository downloads are stored in a `mods/repo/` subfolder. Official docs only say that `mods/` holds repository downloads too. [S19]
- Copy mods while the game is closed. On 0.40.6.0 the mod manager notices a zip added to `mods/` while the game runs and activates it at once, running its `modScript.lua`. In a test on 2026-12-14 it read a zip that was still being copied and logged a Lua error, although the finished file was fine [I1].
- From the in-game Mods Manager you can update, enable and disable mods, and manage each one. [S6] It also has Pack/Unpack for mods in `mods/unpacked/` (see [[Packing & Shipping a Mod]]). [S7]
- Where installed mods show up in game: levels in the level selector, scenarios in the scenario menu, vehicles and configs in the vehicle selector, parts in the vehicle configuration menu, liveries under vehicle configuration > Paint Design. [S6]
- A 2018 staff reply mentions an options setting that turns off automatic mod updates, and an X button in the Mods Manager that removes and unsubscribes a mod. [S8] (Old; the current UI was not checked.)

## Documented troubleshooting steps

Safe Mode is in Launcher > Support Tools. It starts the game with a temporary, empty user folder, so no mods, settings or saved configs are used, and nothing is saved when you quit. If a problem goes away in Safe Mode, something in the user folder is the cause. [S9] The `-safemode` launch argument starts the game with all mods disabled and the file system in safe mode; the docs do not say it uses a temporary user folder like the launcher option, so settings and saving may behave differently. [S10]

If the problem is gone in Safe Mode, the documented bisection is [S9]:
1. Open the user folder, go up one level, and rename the folder for the latest game version as a backup (for example add `_backup`). Since 0.37 that folder is `current/` [S1]; the Safe Mode page still describes it as the latest version's folder. The game creates a fresh one.
2. Move your files back a few at a time, testing after each move.
3. When the problem comes back, split the last batch of mods into groups and repeat until you find the broken mod.

Clear Cache is also in Launcher > Support Tools. It moves cache and other selected files into a backup folder inside the user folder, where you can delete them or keep them. It helps with broken textures or materials, levels that won't load, and mod problems. The next start may be slower. [S11] The mod-support FAQ says to try this first when a mod is broken in several ways, since old cached data causes many material and model problems. [S12]

If a mod shows "No texture / No material", disable all mods, Clear Cache, and check with mods still off. If the problem is gone, turn mods back on. If one mod brings it back, delete that mod and Clear Cache again. [S13]

For a Clean Install, back up anything you want to keep, uninstall, delete the user folder, delete the leftover BeamNG.drive folder from Steam's `common` games folder, then reinstall. [S14]

Launch arguments skip the launcher, so Safe Mode, Clear Cache and Clean Install are not available while they are set. [S10]

## Logs and debugging

- The current session's log is `beamng.log` in the user folder. [S15] On native Linux, files such as `beamng.1.log` are logs from earlier sessions. [S16]
- Press `~` to open the console and see errors. Most spawn failures come from JBeam errors. [S12]
- Useful launch arguments [S10]:
  - `-console`: separate log and Lua console window (Windows only)
  - `-userpath <path>`: use a separate, clean test user folder
  - `-flushLogErrors`: keep the end of the log when the game crashes
  - `-debugVehicleLoading`: log details of JBeam loading
  - `-profileVehicleLoading`: log vehicle loading times
  - `-luadebug`: start the Lua debugger on port 21110

## Reporting bugs

- Before reporting, test in Safe Mode and check the Known Issues page. If the problem still happens in Safe Mode, Clear Cache, verify game files, and check for third-party software that blocks the game. [S17]
- Forum bug reports should give exact steps to reproduce, the vehicle, map and settings, hardware specs where relevant, and for map problems a location link copied with Alt+O. [S17]
- For support tickets, use the launcher's Support button (it packs only the game logs into a ZIP) or support.beamng.com, and include a Support ID from supportid.beamng.com. A Support ID bundles launcher logs, DxDiag, game logs, the mod list, settings and the temp folder, and only developers can open it. [S17][S18]
- BeamNG does not help with problems caused by mods. Disable all mods before contacting support. [S18]
- For help with your own mod, post in the Mod Support forum (the preferred route) or ask on Discord. [S12]

## Common mistakes

- Installing mods into the install folder, which can corrupt the game. [S13]
- Moving all backed-up files back at once, so you cannot tell which one breaks things. [S9][S5]
- Keeping the user folder inside the Steam install folder. [S3]

## For AI agents

- Find the user folder by reading `BeamNG.drive.ini` (`userFolder=`), then fall back to `%LOCALAPPDATA%\BeamNG\BeamNG.drive\current` or `~/.local/share/BeamNG/BeamNG.drive/current`. Do not assume the old `BeamNG.drive\0.xx` path.
- Read `version=` from the same ini before giving version-specific advice.
- Install mods by copying the zip into `<userfolder>/mods/`. Develop in `<userfolder>/mods/unpacked/<mod>/`.
- To reproduce a bug, ask for Safe Mode first. To test one mod alone, use `-userpath` with a fresh folder holding only that mod.
- Read `beamng.log` from the user folder and search it for errors and "duplicate files found".
- Do not suggest deleting the user folder without a backup. Point users to the launcher's Clear Cache instead of deleting `temp/` by hand.

## Sources

- [I1] `beamng.log` from a BeamGraph test mod copied into `mods/` while BeamNG.drive 0.40.6.0 was running, 2026-12-14 (install)
- [S1] User Folder and Migration Changes (Sept 16, 2025): https://beamng.com/game/news/announce/user-folder-migration-changes (patch-notes)
- [S2] Version Information: https://documentation.beamng.com/support/version/ (official)
- [S3] Userfolder: https://documentation.beamng.com/support/userfolder/ (official)
- [S4] Known Issues: https://documentation.beamng.com/known-issues/ (official)
- [S5] Data Migration: https://beamng.com/game/support/portal/user-files/data-migration/ (official)
- [S6] How to install mods: https://documentation.beamng.com/tutorials/mods/installing-mods/ (official)
- [S7] Protocols: https://documentation.beamng.com/modding/protocols/ (official)
- [S8] Conflicting mods from repo cannot be unsubscribed from (Nadeox1, BeamNG Team, 2018): https://www.beamng.com/threads/conflicting-mods-from-repo-cannot-be-unsubscribed-from.58987 (staff-post)
- [S9] Safe Mode: https://documentation.beamng.com/support/launcher_support_tools/safe_mode/ (official)
- [S10] Launch Arguments: https://documentation.beamng.com/modding/programming/launch_arguments/ (official)
- [S11] Clear Cache: https://documentation.beamng.com/support/launcher_support_tools/clear_cache/ (official)
- [S12] Mod Support: https://documentation.beamng.com/modding/mod-support/ (official)
- [S13] Common issues with mods: https://documentation.beamng.com/tutorials/mods/troubleshooting-mods/ (official)
- [S14] Clean Install: https://documentation.beamng.com/support/launcher_support_tools/clean_install/ (official)
- [S15] Direct3D 12 troubleshooting: https://documentation.beamng.com/support/troubleshooting/direct3d12/ (official)
- [S16] Steam Deck / Linux: https://documentation.beamng.com/support/troubleshooting/steamdeck_linux/ (official)
- [S17] How to report issues: https://documentation.beamng.com/support/reporting_issues/ (official)
- [S18] Support: https://documentation.beamng.com/support/ (official)
- [S19] Why is there a "repo" folder in my main mods folder? (2018): https://beamng.com/threads/why-is-there-a-repo-folder-in-my-main-mods-folder.54520 (community)

<!-- beamgraph:sources:start -->

---

## Sources & verification status

Checked claim by claim on 2026-12-14: 2 partly right, 24 confirmed. Anything not listed here has not been checked yet. Full table: [[Verification Ledger]].

**Partly right**

- Repository downloads are stored in a mods/repo subfolder. ([community](https://beamng.com/threads/why-is-there-a-repo-folder-in-my-main-mods-folder.54520))
- -safemode launch argument equals launcher Safe Mode; launch arguments make launcher tools unavailable. ([official docs](https://documentation.beamng.com/modding/programming/launch_arguments/)). **Correction:** The docs describe -safemode as 'start with all mods disabled and the file system in safe mode'. They do not say it uses a temporary user folder like the launcher option, so settings and saving may differ. Launch arguments do make the launcher tools unavailable.

**Confirmed**

- 0.37 moved the default user folder from AppData/Local/BeamNG.drive/0.36/ to AppData/Local/BeamNG/BeamNG.drive/current/. ([patch notes](https://beamng.com/game/news/announce/user-folder-migration-changes))
- Default user folder: Windows %LOCALAPPDATA%\BeamNG\BeamNG.drive\current, Linux ~/.local/share/BeamNG/BeamNG.drive/current. ([official docs](https://documentation.beamng.com/support/version/))
- BeamNG.drive.ini userFolder key determines the user folder (absolute, relative to ini, or empty = default); version key gives game version. ([official docs](https://documentation.beamng.com/support/version/))
- Since 0.37 the Windows build no longer stores info in the registry. ([patch notes](https://beamng.com/game/news/announce/user-folder-migration-changes))
- Do not store the user folder in the install folder; Steam may delete unknown files. ([official docs](https://documentation.beamng.com/support/userfolder/))
- User folder contains mods (incl. repository downloads), temp (cache), settings, replays, screenshots, vehicles, levels, flowEditor. ([official docs](https://documentation.beamng.com/support/userfolder/))
- Major updates (second digit) trigger an automatic user folder cleanup backing up unknown files next to current/. ([official docs](https://documentation.beamng.com/support/userfolder/))
- Post-update cleanup intentionally deactivates mods. ([patch notes](https://beamng.com/game/news/announce/user-folder-migration-changes))
- Known issue: the post-update mod-disable system may not work in all cases. ([official docs](https://documentation.beamng.com/known-issues/))
- Manual migration: Launcher > Manage User Folder > Manage backups > Open backup folder, move files gradually. ([official docs](https://beamng.com/game/support/portal/user-files/data-migration/))
- In-game repository Subscribe downloads, activates and auto-updates a mod; web buttons are Subscribe, View ingame, Download Now. ([official docs](https://documentation.beamng.com/tutorials/mods/installing-mods/))
- The Mods Manager lets users update, enable/disable and manage installed mods. ([official docs](https://documentation.beamng.com/tutorials/mods/installing-mods/))
- Safe Mode launches with a temporary empty user folder; nothing is saved. ([official docs](https://documentation.beamng.com/support/launcher_support_tools/safe_mode/))
- Documented bisection: rename version folder to backup, let game recreate, move files back in groups. ([official docs](https://documentation.beamng.com/support/launcher_support_tools/safe_mode/))
- Clear Cache moves files to a backup folder inside the user folder and is in the launcher Support Tools. ([official docs](https://documentation.beamng.com/support/launcher_support_tools/clear_cache/))
- For No texture/No material: disable mods, Clear Cache, test; if a mod reintroduces it, delete it and clear cache again. ([official docs](https://documentation.beamng.com/tutorials/mods/troubleshooting-mods/))
- Clean install on Steam: uninstall, delete user folder, delete game folder, reinstall. ([official docs](https://documentation.beamng.com/support/launcher_support_tools/clean_install/))
- The current session log is beamng.log in the user folder. ([official docs](https://documentation.beamng.com/support/troubleshooting/direct3d12/))
- On native Linux, numbered logs like beamng.1.log are earlier sessions. ([official docs](https://documentation.beamng.com/support/troubleshooting/steamdeck_linux/))
- Launch args -console, -userpath, -flushLogErrors, -debugVehicleLoading, -profileVehicleLoading, -luadebug exist for debugging. ([official docs](https://documentation.beamng.com/modding/programming/launch_arguments/))
- Before reporting bugs use Safe Mode and Known Issues; include repro steps, vehicle/map/settings, Alt+O location link. ([official docs](https://documentation.beamng.com/support/reporting_issues/))
- Support ID bundles launcher logs, DxDiag, game logs, mod list, settings and temp folder; only developers can access it. ([official docs](https://documentation.beamng.com/support/reporting_issues/))
- Support does not help with mod-caused problems; disable mods before contacting support. ([official docs](https://documentation.beamng.com/support/))
- The mod manager activates a zip added to mods/ while the game runs and runs its modScript immediately (game install: beamng.log 2026-12-14). Measured: 'added > zip', 'activateMod', modScripts{...} logged about 300 s into the session; a partly written zip gave a Lua parse error.

<!-- beamgraph:sources:end -->
