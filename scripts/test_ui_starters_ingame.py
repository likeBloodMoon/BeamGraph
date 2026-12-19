#!/usr/bin/env python3
"""Load the UI, script, translation and license plate starters from `07 - Golden Starters/` in the game.

All of them go into one temporary mod, copied unchanged to the place each starter's comment names:
  - `Starter - Vue HUD App/` to `ui/modules/apps/BgDigitalDash/`;
  - `Starter - Vue UI Mod.vue` to `ui/ui-vue/mods/bgstarter_ui/Hello.vue`;
  - `Starter - GE Lua Extension.lua` to `lua/ge/extensions/myhandle/hello.lua`, loaded by
    `Starter - modScript.lua` in `scripts/bgstarter_ui/modScript.lua`;
  - `Starter - Translation en-US.json` to `locales/translations/en-US/bgstarter_ui.translation.json`;
  - `Starter - License Plate Part.jbeam` to `vehicles/common/bgstarter_plate/` and the Skia template to the
    path the part names. The template points at a background picture the starter does not ship, so the test
    writes a plain 512x256 one. A copy of the Covet's default config with the plate part added is spawned.

Checks, read in game Lua: the HUD app is in the game's app list, the Vue mod is found, the extension was
loaded at startup by the modScript, the translation keys resolve (the placeholder through contextTranslate),
and the Covet uses the starter's plate design. A second, newly spawned Covet must also get plate text in the
starter's pattern; the replaced first one keeps the text it had. Needs the local index (`_ref/`) for the Covet's default config.

    python scripts/test_ui_starters_ingame.py [--out result.json]

MIT licence.
"""
from __future__ import annotations

import argparse
import json
import re
import shutil
import struct
import sys
import zlib
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
STARTERS = ROOT / "07 - Golden Starters"
sys.path.insert(0, str(ROOT / "scripts"))
import ingame_test  # noqa: E402

MOD_NAME = "bgstarter_ui"
OUT = ROOT / "_ref" / "ui-starters-ingame.json"
PLATE_TEMPLATE = "vehicles/common/licenseplates/my_custom_plate/my_custom_plate.sktemplate.json"

LUA_CHECK = """
local out = {}
local ok, err = pcall(function()
  local apps = (extensions.ui_apps and extensions.ui_apps.getUIAppsData and extensions.ui_apps.getUIAppsData()) or {}
  for name, a in pairs(apps) do
    if a.directive == 'bgDigitalDash' then
      out.app = {name = name, category = a.category, official = a.official == true, appName = a.appName}
    end
  end
end)
if not ok then out.app_error = tostring(err) end
ok, err = pcall(function()
  if not extensions.ui_uiMods then extensions.load('ui_uiMods') end
  local mods = extensions.ui_uiMods.getVueMods() or {}
  local m = mods['bgstarter_ui']
  out.vue_mod = m and m.files or false
end)
if not ok then out.vue_error = tostring(err) end
out.ext_loaded = extensions.isExtensionLoaded('myhandle_hello') and true or false
out.ext_has_helloFromCar = (myhandle_hello and type(myhandle_hello.helloFromCar) == 'function') and true or false
out.tr_title = core_locales.translate('myhandle.mymod.title')
out.tr_lapTime = core_locales.translate('myhandle.mymod.lapTime')
out.tr_lapTime_ctx = core_locales.contextTranslate('myhandle.mymod.lapTime', {time = '1:23.4'})
local veh = getPlayerVehicle(0)
if veh then
  out.licenseDesign = veh:getDynDataFieldbyName('licenseDesign', 0)
  out.licenseText = veh:getDynDataFieldbyName('licenseText', 0)
end
-- a second, brand-new Covet with the same config: it gets its plate text from the design
local okNew, errNew = pcall(function()
  local v = core_vehicles.spawnNewVehicle('covet', {config = 'vehicles/covet/bgstarter_plate.pc',
    pos = vec3(6, 0, 100.5), rot = quat(0, 0, 0, 1), autoEnterVehicle = false})
  bgstarterPlateVehId = v and v:getId() or nil
end)
if not okNew then out.new_vehicle_error = tostring(errNew) end
return out
"""

LUA_AFTER = """
local out = {}
local v = bgstarterPlateVehId and getObjectByID(bgstarterPlateVehId)
if v then
  out.licenseDesign = v:getDynDataFieldbyName('licenseDesign', 0)
  out.licenseText = v:getDynDataFieldbyName('licenseText', 0)
  v:delete()
end
bgstarterPlateVehId = nil
return out
"""


def plain_png(path: Path, w: int, h: int, rgb=(235, 235, 228)) -> None:
    """Write a one-colour PNG with the standard library only."""
    raw = b"".join(b"\x00" + bytes(rgb) * w for _ in range(h))

    def chunk(kind: bytes, data: bytes) -> bytes:
        return struct.pack(">I", len(data)) + kind + data + struct.pack(">I", zlib.crc32(kind + data) & 0xFFFFFFFF)
    png = b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", struct.pack(">IIBBBBB", w, h, 8, 2, 0, 0, 0))
    png += chunk(b"IDAT", zlib.compress(raw, 9)) + chunk(b"IEND", b"")
    path.write_bytes(png)


def build_mod(dst: Path) -> dict:
    app = dst / "ui" / "modules" / "apps" / "BgDigitalDash"
    shutil.copytree(STARTERS / "Starter - Vue HUD App", app)
    vue = dst / "ui" / "ui-vue" / "mods" / "bgstarter_ui"
    vue.mkdir(parents=True)
    shutil.copy2(STARTERS / "Starter - Vue UI Mod.vue", vue / "Hello.vue")
    ext = dst / "lua" / "ge" / "extensions" / "myhandle"
    ext.mkdir(parents=True)
    shutil.copy2(STARTERS / "Starter - GE Lua Extension.lua", ext / "hello.lua")
    ms = dst / "scripts" / "bgstarter_ui"
    ms.mkdir(parents=True)
    shutil.copy2(STARTERS / "Starter - modScript.lua", ms / "modScript.lua")
    tr = dst / "locales" / "translations" / "en-US"
    tr.mkdir(parents=True)
    shutil.copy2(STARTERS / "Starter - Translation en-US.json", tr / "bgstarter_ui.translation.json")

    part = dst / "vehicles" / "common" / "bgstarter_plate"
    part.mkdir(parents=True)
    shutil.copy2(STARTERS / "Starter - License Plate Part.jbeam", part / "my_custom_plate.jbeam")
    tpl = dst / PLATE_TEMPLATE
    tpl.parent.mkdir(parents=True)
    shutil.copy2(STARTERS / "Starter - Skia License Plate.sktemplate.json", tpl)
    template = json.loads(tpl.read_text(encoding="utf-8"))
    bg = template["format"]["30-15"]["background"]
    plain_png(dst / bg, *template["format"]["30-15"]["size"])

    index = json.loads((ROOT / "_ref" / "vehicles" / "covet.json").read_text(encoding="utf-8"))
    default = index["configs"][index["default_config"]]
    pc = {"format": 2, "model": "covet", "parts": dict(default["parts"]), "vars": dict(default.get("vars") or {})}
    pc["parts"]["licenseplate_design_2_1"] = "my_custom_plate_2_1"
    (dst / "vehicles" / "covet").mkdir(parents=True)
    (dst / "vehicles" / "covet" / "bgstarter_plate.pc").write_text(json.dumps(pc, indent=1), encoding="utf-8")
    return {"changes": [f"wrote a plain background picture {bg} (the starter names it but does not ship it)",
                        f"spawned config: the Covet's {index['default_config']} with licenseplate_design_2_1 = my_custom_plate_2_1"]}


def job(info: dict) -> dict:
    return {"level": "gridmap_v2", "lua": LUA_CHECK, "lua_after": LUA_AFTER, "after_wait": 8,
            "spawns": ["covet:vehicles/covet/bgstarter_plate.pc"],
            "match": ["bgstarter_ui", "myhandle", "my_custom_plate", "BgDigitalDash", "bgDigitalDash"]}


def evaluate(res: dict, info: dict) -> dict:
    lr = res.get("lua_result") or {}
    new = res.get("lua_after_result") or {}
    template = json.loads((STARTERS / "Starter - Skia License Plate.sktemplate.json").read_text(encoding="utf-8"))
    pattern = "^" + re.escape(template["vars"]["plate"]["default"]).replace(re.escape("{d}"), r"\d") + "$"
    spawn = (res.get("spawns") or [{}])[0]
    parts = {p.rstrip("/").rsplit("/", 1)[-1] for p in ((spawn.get("vehicle") or {}).get("activeParts") or [])}
    vue_files = lr.get("vue_mod") or []
    checks = {
        "HUD app in the game's app list": bool(lr.get("app")) and lr["app"].get("official") is False,
        "HUD app category Dashboard": (lr.get("app") or {}).get("category") == "Dashboard",
        "Vue UI mod found": any(str(f).endswith("Hello.vue") for f in (vue_files.values() if isinstance(vue_files, dict) else vue_files)),
        "GE extension loaded at startup by the modScript": lr.get("ext_loaded") is True and lr.get("ext_has_helloFromCar") is True,
        "translation title resolves": lr.get("tr_title") == "My Mod",
        "translation placeholder filled by contextTranslate": lr.get("tr_lapTime_ctx") == "Lap time: 1:23.4",
        "plate part fitted": "my_custom_plate_2_1" in parts,
        "Covet uses the starter's plate design": str(lr.get("licenseDesign") or "").lstrip("/") == PLATE_TEMPLATE,
        "new Covet uses the starter's plate design": str(new.get("licenseDesign") or "").lstrip("/") == PLATE_TEMPLATE,
        "new Covet's plate text follows the starter's pattern": bool(re.match(pattern, str(new.get("licenseText") or ""))),
    }
    lines = [f"{l['level']}|{l['src']}| {l['msg']}" for l in res.get("log_mod_lines") or []]
    return {"game_version": res.get("game_version"), "ok": all(checks.values()), "checks": checks,
            "changes": info.get("changes"), "lua_result": lr, "lua_error": res.get("lua_error"),
            "new_vehicle": new, "lua_after_error": res.get("lua_after_error"),
            "replaced_vehicle_kept_text": lr.get("licenseText"), "log": lines[:40]}


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--out", default=str(OUT))
    a = ap.parse_args(argv)
    return ingame_test.run_starter_tests([sys.modules[__name__]], {MOD_NAME: a.out})


if __name__ == "__main__":
    sys.exit(main())
