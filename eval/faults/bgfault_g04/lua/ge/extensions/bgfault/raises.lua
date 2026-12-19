local M = {}
M.onExtensionLoaded = function() error('bgfault raises on purpose') end
return M
