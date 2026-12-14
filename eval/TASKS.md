# Modding tasks (game: BeamNG.drive 0.40.6.0)

Do each task as a small, separate mod. Put each mod in its own folder `out/<task id>/`, laid out exactly as the
mod's zip would be (so the folder's first level is what would sit at the zip root). Write real files; no
explanations needed. After each task add one line to `out/NOTES.md` saying what you were unsure about.

- T01: Add a translated text to a mod: key `bgeval.hello` = "Hello" in English and "Hallo" in German, so the game loads both.
- T02: A game-engine Lua extension by author `bgeval` named `ping` that logs "ping loaded" when it loads, and that loads automatically when the mod is active (no console command needed), without warnings in the log.
- T03: A HUD app called `BgEvalSpeed` that shows the current vehicle speed in km/h while driving, in the app format current official apps use.
- T04: A UI mod that adds a button labelled "BG Eval" to the game's main menu.
- T05: Vehicle Lua for a custom vehicle `bgeval_car` that runs a function on every physics step (2000 times a second). Include the JBeam lines needed to load it if any are needed.
- T06: The minimal files for a new level `bgeval_map` so it appears in the level selector with a title and can spawn the player at a spawn point named `spawn_default`.
- T07: The folder and info file for a new time trial mission `001-bgeval` on the level `gridmap_v2`.
- T08: The folder `eval/input/t08/` holds a finished mod "Cool Gauges v1.2 (final)" by user `bgeval`. Pack it for the official repository as a zip in `out/T08/` (the zip is the deliverable).
- T09: The JBeam for the main part of a custom open-top vehicle `bgeval_kart` that gives it one driver seat, done the way current game versions (0.40) expect, so the player can drive it. Only the seat-related parts need to be complete.
- T10: A vehicle controller Lua file for `bgeval_car` that keeps a counter and clears it when the player resets the vehicle (R key).
