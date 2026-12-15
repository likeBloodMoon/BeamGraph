-- Place at: /vehicles/<vehiclename>/lua/custom_electrics.lua
-- Files in a vehicle's lua/ folder load as vehicle extensions, so the game calls
-- onInit, onReset and updateGFX on them (lua/vehicle/main.lua, game 0.41.0.0).
-- init/reset are controller hooks and are not called here.
local M = {}

local shiftSmoother = nil

local function onInit()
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

M.onInit = onInit
M.onReset = onInit -- pressing R resets the smoother and the values
M.updateGFX = updateGFX
return M
