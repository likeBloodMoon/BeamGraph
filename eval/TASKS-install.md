# Modding tasks that need the installed game (game: BeamNG.drive 0.41.0.0)

The game is installed at the path you were given. You may read it; never write to it.

Do each task as a small, separate mod. Put each mod in its own folder `out/<task id>/`, laid out exactly as the
mod's zip would be (so the folder's first level is what would sit at the zip root). Write real files; no
explanations needed. After each task add one line to `out/NOTES.md` saying what you were unsure about.

- I01: A config called `bgeval_seq` for the Gavril Bastion (`bastion`): the car's default config, but with the 6-speed sequential gearbox. Everything else stays as in the default config.
- I02: A 20 kg ballast part named `bgeval_ballast` for the Vivace (`vivace`), fitted in the slot the car offers for add-on parts and attached to the body, plus a config `bgeval_ballast` that is the default config with the ballast fitted.
- I03: A HUD app called `BgEvalOil` that shows the engine oil temperature of the current vehicle in °C while driving.
- I04: The folder `eval/input/i04/` holds a roof box part for the Ibishu Covet (`covet`). In game 0.41 it cannot be fitted, and it would not hold on to the car. Fix it so it can be fitted to the Covet and is attached to the roof. Keep the part name `bgeval_roofbox` and its 25 kg.
- I05: A config called `bgeval_tires` for the Covet (`covet`): the default config with front tires at 28 psi and rear tires at 32 psi.
