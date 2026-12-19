-- BeamGraph starter: load a GE extension when the mod loads (tested in game 0.40.6.0 and 0.41.0.0).
-- Location in your mod: scripts/<your_mod>/modScript.lua
-- The game runs every modScript.lua under /scripts/ once the mod manager is ready.
-- Call setExtensionUnloadMode first; without it the game logs a warning.
-- Note: core/modmanager.lua marks loading extensions this way as deprecated but still supports it.

setExtensionUnloadMode("myhandle_hello", "manual")
extensions.load("myhandle_hello")
