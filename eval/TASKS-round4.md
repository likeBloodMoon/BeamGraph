# Modding tasks, round 4 (game: BeamNG.drive 0.41.0.0)

Do each task as a small, separate mod. Put each mod in its own folder `out/<task id>/`, laid out exactly as the
mod's zip would be (so the folder's first level is what would sit at the zip root). Write real files; no
explanations needed. After each task add one line to `out/NOTES.md` saying what you were unsure about.
Use the author name `bgeval` wherever one is needed.

- R01: A license plate design named `bgeval_plate` for the Ibishu Covet (`covet`). Its plate text is `BG-` followed by four random digits, a new number for every car. Also a config `bgeval_plate` that is the Covet's default config with this plate design fitted.
- R02: A game-engine Lua extension named `bgeval_lap` with a function `lapText(time)` that returns the English text for the translation key `bgeval.lap`, which reads `Lap time: {{time}}`, with the time filled in. For example `lapText("1:23.4")` returns `Lap time: 1:23.4`. Ship the translation in the mod too.
- R03: A new level `bgeval_r4` that loads without errors in the game log, with a spawn point named `spawn_default` where the player's car appears and stays on solid ground. Nothing else is needed in the level.
- R04: A Flowgraph mission on the level `gridmap_v2` in a folder named `bgeval_fg`, called "BG Eval Drive", that the player can start.
