-- BeamGraph starter: a minimal game-engine (GE) Lua extension (tested in game 0.40.6.0 on 2026-12-14).
-- Location in your mod: lua/ge/extensions/<author>/<name>.lua
-- It is loaded as "<author>_<name>", e.g. lua/ge/extensions/myhandle/hello.lua -> myhandle_hello
-- Load it explicitly, e.g. from the console:  extensions.load("myhandle_hello")
-- Reload GE Lua while developing with Ctrl+L.

local M = {}

local logTag = "myhandle_hello"   -- use your own mod id in every log line
local elapsed = 0

local function onExtensionLoaded()
  log("I", logTag, "loaded")
end

local function onUpdate(dtReal)  -- runs once per graphics frame; the parameter name is our choice
  elapsed = elapsed + dtReal
  if elapsed >= 10 then
    elapsed = 0
    -- Talk to the UI sparingly; never every frame.
    guihooks.trigger("MyHandleHelloTick", { message = "still running" })
  end
end

-- Example of calling vehicle Lua in the player's car (runs asynchronously as a string).
local function helloFromCar()
  local veh = be:getPlayerVehicle(0)
  if veh then
    veh:queueLuaCommand('log("I", "myhandle_hello", "hello from vehicle Lua")')
  end
end

M.onExtensionLoaded = onExtensionLoaded
M.onUpdate = onUpdate
M.helloFromCar = helloFromCar

return M
