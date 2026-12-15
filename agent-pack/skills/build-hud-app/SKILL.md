---
name: build-hud-app
description: Build a BeamNG.drive HUD app (gauge, readout, telemetry panel) shown on the driving HUD, using the Vue app format that most official apps use since 0.39.
---

# Skill: Build a HUD app

Paths: `python scripts/...` commands, `_ref/` and note paths such as `07 - Golden Starters/...` are relative to the BeamGraph checkout. From a mod repo, run them as `python "<BeamGraph>/scripts/..."` and read the notes from that folder; ask the user for its path once (`BG-INSTALL-007`).

Read first: `11 - UI & HUD Apps/HUD Apps (UI Apps) - Structure & app.json.md` and `HUD App Data Flow (Streams, bngApi & guihooks).md`. For menu changes instead of a HUD gauge, use a Vue UI mod (`Vue UI Mods (game README, 0.40.6).md`).

## Steps
1. Copy `07 - Golden Starters/Starter - Vue HUD App/` to `ui/modules/apps/<AppName>/` in the mod.
2. In `app.json`, rename `directive` (camelCase) and `domElement` (the same name in kebab-case, as a tag), and set `name`, `description`, `author` (the user's handle) and `category` (one of `Gameplay`, `Dashboard`, `Debug`, `Telemetry`, `General`, `Photomode`).
3. Read data with `useStreams([...], callback)` from `@/services/events`, as official Vue apps do. Only use stream names and keys you have seen in the user's install (`ui/modules/apps/*/app.vue`) or in DevTools. Electrics speeds are in m/s.
4. Keep the app light: no work outside the stream callback, and no timers that outlive the app.
5. Add a 250x120 `app.png` as the preview image.
6. To test, start the game with `-cefdev`, open DevTools with Ctrl+U, reload the UI with F5, and add the app through the HUD app editor.

## Done when
- `python scripts/lint_mod.py <mod>` reports no `[HUD APP]` errors or warnings.
- The app appears in the app list and shows changing values while driving (ask the user to confirm).
