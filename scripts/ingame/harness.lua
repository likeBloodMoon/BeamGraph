-- BeamGraph in-game test harness (GE Lua extension: bgtest_harness).
-- Loaded by the harness mod's modScript.lua. Reads /bgtest/job.json, starts a level,
-- spawns the vehicle and config named there, records what the game loaded, takes a
-- screenshot, writes /bgtest_result.json in the user folder and quits the game.
-- Session mode (job.serve): after a job it stays in the game and runs /bgtest/next.json when that file
-- appears, writing /bgtest_result_<id>.json; mods in mods/unpacked/ are read live, so changed files are
-- used by the next job without a restart. {"quit": true} in next.json ends the game.
-- Written for BeamNG.drive 0.41. MIT licence, part of BeamGraph.

local M = {}

local job = nil
local state = 'wait_menu'
local t = 0
local stateT = 0
local result = {harness = 'bgtest', steps = {}}
local vehReply = nil
local spawnIndex = 0
local spawnStart = 0
local serving = false
local currentLevel = nil
local pollT = 0

local function step(msg)
  log('I', 'bgtest', msg)
  table.insert(result.steps, string.format('%.1f %s', t, msg))
end

local function setState(s)
  state = s
  stateT = 0
  step('state ' .. s)
end

local function finish(ok, why)
  result.ok = ok
  result.reason = why
  result.game_version = beamng_versiond or (Engine and Engine.getVersionString and Engine.getVersionString()) or nil
  step('done ok=' .. tostring(ok) .. ' ' .. tostring(why))
  if serving then
    jsonWriteFile('/bgtest_result_' .. tostring(job and job.id or 0) .. '.json', result, true)
    return
  end
  jsonWriteFile('/bgtest_result.json', result, true)
  if not (job and job.keep_open) then
    shutdown(0)
  end
end

local function keys(tbl)
  local out = {}
  if type(tbl) ~= 'table' then return out end
  for k in pairs(tbl) do table.insert(out, tostring(k)) end
  table.sort(out)
  return out
end

local function count(tbl)
  local n = 0
  if type(tbl) ~= 'table' then return 0 end
  for _ in pairs(tbl) do n = n + 1 end
  return n
end

-- flatten the chosen parts tree into slot -> part
local function flattenTree(node, out, path)
  if type(node) ~= 'table' then return end
  if node.chosenPartName and node.id then
    out[path ~= '' and path or node.id] = node.chosenPartName
  end
  if type(node.children) == 'table' then
    for slotName, child in pairs(node.children) do
      flattenTree(child, out, (path ~= '' and (path .. '/') or '') .. tostring(slotName))
    end
  end
end

local function collect()
  local vdata = core_vehicle_manager.getPlayerVehicleData()
  if not vdata then return false end
  local info = {}
  local vd = vdata.vdata or {}
  local cfg = vdata.config or {}
  info.model = vd.model or (vd.vehicleDirectory or '')
  info.vehicleDirectory = vd.vehicleDirectory
  info.nodes = count(vd.nodes)
  info.beams = count(vd.beams)
  info.flexbodies = count(vd.flexbodies)
  info.props = count(vd.props)
  info.wheels = count(vd.wheels)
  info.activeParts = keys(vd.activeParts)
  local slots = {}
  flattenTree(cfg.partsTree, slots, '')
  info.slots = slots
  info.vars = cfg.vars
  info.paints = cfg.paints and #cfg.paints or 0
  info.partConfigFilename = cfg.partConfigFilename
  -- flexbody mesh names that the game could not find in any loaded .dae
  local missing = {}
  if type(vd.flexbodies) == 'table' then
    for _, fb in pairs(vd.flexbodies) do
      if type(fb) == 'table' and fb.mesh and fb.meshFound == false then table.insert(missing, fb.mesh) end
    end
  end
  info.flexbodiesMissing = missing
  result.vehicle = info
  return true
end

local function askVehicle()
  local veh = be:getPlayerVehicle(0)
  if not veh then return end
  -- vehicle-side facts: controllers loaded, whether a driver seat exists, electrics keys
  veh:queueLuaCommand([[
    local r = {}
    r.controllers = {}
    if controller and controller.getAllControllers then
      for name in pairs(controller.getAllControllers()) do table.insert(r.controllers, name) end
    end
    r.electrics = {}
    if electrics and electrics.values then
      for k in pairs(electrics.values) do table.insert(r.electrics, k) end
    end
    r.wheelspeed = electrics and electrics.values and electrics.values.wheelspeed or nil
    r.mass = 0
    if obj and obj.calcBeamStats then end
    for _, n in pairs(v.data.nodes or {}) do r.mass = r.mass + (n.nodeWeight or 0) end
    obj:queueGameEngineLua('bgtest_harness.vehicleReply(' .. serialize(r) .. ')')
  ]])
end

local function vehicleReply(r)
  vehReply = r
end

local function startJob(j)
  job = j
  t, stateT, spawnIndex, vehReply = 0, 0, 0, nil
  result = {harness = 'bgtest', steps = {}, job = job}
  if type(job.spawns) == 'table' and #job.spawns > 0 then
    result.spawns = {}
    spawnIndex = 1
    job.model, job.config = job.spawns[1].model, job.spawns[1].config
  end
  if serving and currentLevel and (job.level or 'gridmap_v2') == currentLevel then
    step('level ' .. tostring(currentLevel) .. ' already loaded')
    setState('level_ready')
  else
    setState('wait_menu')
  end
end

local function onExtensionLoaded()
  job = jsonReadFile('/bgtest/job.json')
  if not job then
    log('E', 'bgtest', 'no /bgtest/job.json, harness idle')
    return
  end
  if job.serve then
    serving = true
    job = nil
    pcall(function() settings.setValue('onlineFeatures', 'disable') end)
    pcall(function() settings.setValue('telemetry', 'disable') end)
    log('I', 'bgtest', 'harness loaded in session mode, waiting for /bgtest/next.json')
    return
  end
  result.job = job
  -- several spawns in one run: job.spawns = {{model=..., config=...}, ...}
  if type(job.spawns) == 'table' and #job.spawns > 0 then
    result.spawns = {}
    spawnIndex = 1
    job.model, job.config = job.spawns[1].model, job.spawns[1].config
  end
  -- throw-away user folder: answer the first-start privacy questions with "off"
  pcall(function() settings.setValue('onlineFeatures', 'disable') end)
  pcall(function() settings.setValue('telemetry', 'disable') end)
  step('harness loaded, job ' .. tostring(job.name))
end

local function poll(dtReal)
  pollT = pollT + dtReal
  if pollT < 0.5 then return end
  pollT = 0
  if not FS:fileExists('/bgtest/next.json') then return end
  local j = jsonReadFile('/bgtest/next.json')
  FS:removeFile('/bgtest/next.json')
  if not j then return end
  if j.quit then shutdown(0) return end
  startJob(j)
end

local function onUpdate(dtReal)
  if not job then
    if serving then poll(dtReal) end
    return
  end
  t = t + dtReal
  stateT = stateT + dtReal
  if t > (job.timeout or 240) then
    finish(false, 'timeout in state ' .. state)
    job = nil
    return
  end

  if state == 'wait_menu' then
    if stateT > (job.menu_wait or 8) then
      currentLevel = nil
      setState('loading_level')
      freeroam_freeroam.startFreeroam(path.getPathLevelMain(job.level or 'gridmap_v2'))
    end
  elseif state == 'loading_level' then
    -- onWorldReadyState moves us on
  elseif state == 'level_ready' then
    if stateT > 3 then
      if job.model then
        spawnStart = t
        step('spawn ' .. tostring(job.model) .. ' ' .. tostring(job.config))
        setState('spawning')
        local opt = {}
        if job.config then opt.config = job.config end
        local ok, err = pcall(function() core_vehicles.replaceVehicle(job.model, opt) end)
        if not ok then
          result.spawn_error = tostring(err)
          finish(false, 'spawn raised an error')
          job = nil
          return
        end
      else
        setState('settle')
      end
    end
  elseif state == 'spawning' then
    if stateT > 2 and be:getPlayerVehicle(0) then
      setState('settle')
    elseif stateT > 60 then
      if spawnIndex > 0 then
        -- a broken config may spawn nothing; record it and go on
        setState('settle')
      else
        finish(false, 'no vehicle after spawn')
        job = nil
      end
    end
  elseif state == 'settle' then
    if stateT > (job.settle or 6) then
      if job.model then
        collect()
        askVehicle()
      end
      if job.lua then
        local ok, err = pcall(function() result.lua_result = load(job.lua)() end)
        if not ok then result.lua_error = tostring(err) end
      end
      setState('screenshot')
      if job.screenshot then
        pcall(function() ui_visibility.set(false) end)
        screenshot.doScreenshot(nil, nil, job.screenshot, 'png')
      end
    end
  elseif state == 'screenshot' then
    local shotDone = not job.screenshot or FS:fileExists(job.screenshot .. '.png')
    if shotDone and job.screenshot and result.screenshot_ok == nil then
      result.screenshot_ok = true
      step('screenshot written after ' .. string.format('%.1f', stateT) .. ' s')
    end
    if (shotDone and stateT > (job.after_wait or 2)) or stateT > math.max(job.after_wait or 2, job.screenshot and 40 or 2) then
      if job.screenshot and not shotDone then
        result.screenshot_ok = false
        step('screenshot not written after 40 s')
      end
      result.vehicle_side = vehReply
      if job.lua_after and result.lua_after_result == nil then
        local ok, err = pcall(function() result.lua_after_result = load(job.lua_after)() end)
        if not ok then result.lua_after_error = tostring(err) end
      end
      if spawnIndex > 0 then
        table.insert(result.spawns, {model = job.model, config = job.config, t_start = spawnStart, t_end = t,
                                     vehicle = result.vehicle, vehicle_side = vehReply})
        result.vehicle, result.vehicle_side, vehReply = nil, nil, nil
        spawnIndex = spawnIndex + 1
        if spawnIndex <= #job.spawns then
          job.model, job.config = job.spawns[spawnIndex].model, job.spawns[spawnIndex].config
          setState('level_ready')
          return
        end
      end
      finish(true, 'completed')
      job = nil
    end
  end
end

local function onWorldReadyState(s)
  if job and s == 2 and state == 'loading_level' then
    currentLevel = job.level or 'gridmap_v2'
    setState('level_ready')
  end
end

local function onClientStartMission()
  if job and state == 'loading_level' then
    currentLevel = job.level or 'gridmap_v2'
    setState('level_ready')
  end
end

M.onExtensionLoaded = onExtensionLoaded
M.onUpdate = onUpdate
M.onWorldReadyState = onWorldReadyState
M.onClientStartMission = onClientStartMission
M.vehicleReply = vehicleReply

return M
