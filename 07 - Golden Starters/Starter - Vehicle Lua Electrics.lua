-- Place at: /vehicles/<vehiclename>/lua/custom_electrics.lua
local M = {}

local shiftSmoother = nil

local function init()
  shiftSmoother = newTemporalSmoothing(10, 15)
  electrics.values.myShiftLight = 0
  electrics.values.myActiveAero = 0
end

local function updateGFX(dt)
  local rpm = electrics.values.rpmTacho or 0 -- documented key; `rpm` is not in the official electrics list
  local speed = electrics.values.wheelspeed or 0 -- m/s

  local shiftTarget = (rpm > 6800) and 1 or 0
  electrics.values.myShiftLight = shiftSmoother:getUncapped(shiftTarget, dt)

  -- Deploy active aero above 30 m/s (~108 km/h)
  electrics.values.myActiveAero = (speed > 30) and 1 or 0
end

-- Hook names per the official first-vehicle-Lua-mod blog (init/reset/updateGFX); verify in-game
M.init = init
M.reset = init
M.updateGFX = updateGFX
return M
