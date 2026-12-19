"""Score evaluation round 4 (TASKS-round4.md) by loading each arm's mods in the game.

Usage:
    python eval/score_round4.py <arm folder containing out/> [<arm folder> ...]
    python eval/score_round4.py --make-reference <folder>    # write a reference solution to <folder>/out/

All four tasks of one arm are loaded together in one game start (scripts/ingame_test.py Session). Every check
rests on what BeamNG.drive 0.41.0.0 does with the files: the plate text a new car gets, the string the
extension returns, where the car stands on the new level, and whether the mission starts. Prints JSON per arm.
"""
import json
import re
import shutil
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
import ingame_test  # noqa: E402

PLATE_PC = "vehicles/covet/bgeval_plate.pc"
MISSION_ID = "gridmap_v2/flowgraph/bgeval_fg"
OTHER_TASKS = re.compile(r"bgeval_lap|bgeval\.lap|bgeval_plate|bgeval_fg", re.I)
ALWAYS = re.compile(r"online service provider|NGX init|track_builder_pieces", re.I)

LUA_R01 = """
local out = {}
-- rawset: a plain new global makes the game log a warning that would count against the mod
rawset(_G, 'bgevalR4Plates', {})
for i = 1, 2 do
  local ok, err = pcall(function()
    local v = core_vehicles.spawnNewVehicle('covet', {config = '%s', pos = vec3(6 * i, 0, 100.5),
      rot = quat(0, 0, 0, 1), autoEnterVehicle = false})
    if v then table.insert(bgevalR4Plates, v:getId()) end
  end)
  if not ok then out.spawn_error = tostring(err) end
end
return out
""" % PLATE_PC

LUA_R01_AFTER = """
local out = {}
for i, id in ipairs(bgevalR4Plates or {}) do
  local v = getObjectByID(id)
  if v then
    out[i] = {design = v:getDynDataFieldbyName('licenseDesign', 0), text = v:getDynDataFieldbyName('licenseText', 0),
              config = v.partConfig}
    v:delete()
  end
end
rawset(_G, 'bgevalR4Plates', nil)
return out
"""

LUA_R02 = """
local out = {}
local ok, err = pcall(function() extensions.load('bgeval_lap') end)
if not ok then out.load_error = tostring(err) end
out.loaded = extensions.isExtensionLoaded('bgeval_lap') and true or false
local ext = extensions.bgeval_lap
out.has_lapText = (ext and type(ext.lapText) == 'function') and true or false
if out.has_lapText then
  local ok2, res = pcall(ext.lapText, '1:23.4')
  out.lapText = ok2 and tostring(res) or ('error: ' .. tostring(res))
end
out.key_resolves = core_locales.translate('bgeval.lap') ~= 'bgeval.lap'
return out
"""

LUA_R03 = """
local out = {}
local s = scenetree.findObject('spawn_default')
if s then local p = s:getPosition() out.spawn = {p.x, p.y, p.z} out.spawn_class = s:getClassName() end
local v = be:getPlayerVehicle(0)
if v then local p = v:getPosition() out.car = {p.x, p.y, p.z} end
out.level = getMissionFilename and getMissionFilename() or nil
return out
"""

LUA_R03_AFTER = """
local v = be:getPlayerVehicle(0)
if v then local p = v:getPosition() return {car = {p.x, p.y, p.z}} end
return {}
"""

LUA_R04 = """
local out = {}
local m = gameplay_missions_missions.getMissionById('%s')
out.listed = m ~= nil
if m then
  out.missionType = m.missionType
  out.name = m.name
  local ok, err = pcall(function() gameplay_missions_missionManager.startInstant(m) end)
  out.start_called = ok and true or tostring(err)
end
return out
""" % MISSION_ID

LUA_R04_AFTER = """
local out = {foreground = gameplay_missions_missionManager.getForegroundMissionId(), managers = {}}
for _, mgr in ipairs(core_flowgraphManager.getAllManagers() or {}) do
  table.insert(out.managers, {name = mgr.name, runningState = mgr.runningState})
end
pcall(function() gameplay_missions_missionManager.stopForegroundMissionInstantly() end)
return out
"""

KEYS = {
    "R01": ["config file vehicles/covet/bgeval_plate.pc", "a new Covet with the config uses a bgeval_plate design",
            "plate text is BG- and four digits", "two new Covets get different numbers",
            "no errors or warnings about the mod in the log"],
    "R02": ["extension bgeval_lap loads", "lapText is a function", "translation key bgeval.lap resolves",
            "lapText(\"1:23.4\") returns \"Lap time: 1:23.4\"", "no errors or warnings about the mod in the log"],
    "R03": ["level bgeval_r4 loads", "spawn_default exists", "car appears within 3 m of spawn_default",
            "car still within 3 m of the spawn height after 5 s", "no errors in the log while the level loads"],
    "R04": ["mission listed under gridmap_v2/flowgraph/bgeval_fg", "mission type flowgraph", "mission called BG Eval Drive",
            "mission in the foreground after starting", "a Flowgraph runs", "no errors or warnings about the mission in the log"],
}


def errs(res, levels="EW"):
    return [f"{l['level']}|{l['src']}| {l['msg']}" for l in res.get("log_mod_lines") or [] if l["level"] in levels]


def near(a, b, d):
    return bool(a and b) and ((a[0] - b[0]) ** 2 + (a[1] - b[1]) ** 2) ** 0.5 <= d


def score_arm(out: Path, timeout=300) -> dict:
    res = {t: {} for t in KEYS}
    with tempfile.TemporaryDirectory() as td:
        mods = []
        for t in KEYS:
            if (out / t).is_dir():
                dst = Path(td) / f"bgeval_{t.lower()}"
                shutil.copytree(out / t, dst)
                mods.append(dst)
        detail = {}
        with ingame_test.Session(mods, match=["bgeval"]) as ses:
            if (out / "R01" / PLATE_PC).exists():
                r = ses.run({"level": "gridmap_v2", "lua": LUA_R01, "lua_after": LUA_R01_AFTER, "after_wait": 8,
                             "match": ["bgeval_plate"]}, timeout)
                cars = [c for c in (r.get("lua_after_result") or {}).values()] if isinstance(r.get("lua_after_result"), dict) else list(r.get("lua_after_result") or [])
                texts = [str(c.get("text") or "") for c in cars]
                res["R01"] = {KEYS["R01"][0]: True,
                              KEYS["R01"][1]: bool(cars) and all("bgeval_plate" in str(c.get("design") or "") for c in cars),
                              KEYS["R01"][2]: len(texts) == 2 and all(re.fullmatch(r"BG-\d{4}", x) for x in texts),
                              KEYS["R01"][3]: len(texts) == 2 and texts[0] != texts[1],
                              KEYS["R01"][4]: not errs(r)}
                detail["R01"] = {"cars": cars, "lua": r.get("lua_result"), "log": errs(r)}
            if (out / "R02").is_dir():
                r = ses.run({"level": "gridmap_v2", "lua": LUA_R02, "match": ["bgeval_lap", "bgeval.lap"]}, timeout)
                lr = r.get("lua_result") or {}
                res["R02"] = {KEYS["R02"][0]: lr.get("loaded") is True, KEYS["R02"][1]: lr.get("has_lapText") is True,
                              KEYS["R02"][2]: lr.get("key_resolves") is True,
                              KEYS["R02"][3]: lr.get("lapText") == "Lap time: 1:23.4", KEYS["R02"][4]: not errs(r)}
                detail["R02"] = {"lua": lr, "log": errs(r)}
            if (out / "R03" / "levels" / "bgeval_r4").is_dir():
                r = ses.run({"level": "bgeval_r4", "model": "covet", "lua": LUA_R03, "lua_after": LUA_R03_AFTER,
                             "after_wait": 5, "match": ["bgeval_r4", "spawn_default"]}, timeout)
                lr, la = r.get("lua_result") or {}, r.get("lua_after_result") or {}
                load_errs = [f"{l['src']}| {l['msg']}" for l in r.get("log_all") or [] if l["level"] == "E" and not ALWAYS.search(l["msg"])
                             # all four mods share one game session: skip lines about the other tasks
                             and not OTHER_TASKS.search(l["msg"] + l["src"])]
                sp, car2 = lr.get("spawn"), la.get("car")
                res["R03"] = {KEYS["R03"][0]: bool(r.get("ok")) and "bgeval_r4" in str(lr.get("level") or ""),
                              KEYS["R03"][1]: bool(sp), KEYS["R03"][2]: near(sp, lr.get("car"), 3),
                              KEYS["R03"][3]: bool(sp and car2) and abs(car2[2] - sp[2]) <= 3 and near(sp, car2, 3),
                              KEYS["R03"][4]: not load_errs and not errs(r, "E")}
                detail["R03"] = {"lua": lr, "after": la, "errors": load_errs[:20] + errs(r, "E")[:20]}
            if (out / "R04").is_dir():
                r = ses.run({"level": "gridmap_v2", "model": "covet", "lua": LUA_R04, "lua_after": LUA_R04_AFTER,
                             "after_wait": 10, "match": ["bgeval_fg", "BG Eval Drive"]}, timeout)
                lr, la = r.get("lua_result") or {}, r.get("lua_after_result") or {}
                related = [f"{l['level']}|{l['src']}| {l['msg']}" for l in r.get("log_all") or []
                           if l["level"] in "EW" and not ALWAYS.search(l["msg"]) and any(k in (l["msg"] + l["src"]).lower() for k in ("bgeval_fg", "bg eval drive", "flowgraph", "mission"))]
                res["R04"] = {KEYS["R04"][0]: lr.get("listed") is True, KEYS["R04"][1]: lr.get("missionType") == "flowgraph",
                              KEYS["R04"][2]: lr.get("name") == "BG Eval Drive",
                              KEYS["R04"][3]: la.get("foreground") == MISSION_ID,
                              KEYS["R04"][4]: any(m.get("runningState") == "running" for m in la.get("managers") or []),
                              KEYS["R04"][5]: not related}
                detail["R04"] = {"lua": lr, "after": la, "log": related[:20]}
    tasks = {t: {k: res[t].get(k, False) is True for k in KEYS[t]} for t in KEYS}
    return {"tasks": tasks, "checks_passed": sum(v for t in tasks.values() for v in t.values()),
            "checks_total": sum(len(t) for t in tasks.values()),
            "tasks_fully_correct": sum(all(t.values()) for t in tasks.values()), "detail": detail}


def make_reference(dst: Path) -> None:
    """A maintainer's solution built from BeamGraph's tested starters, used to check this scorer."""
    out = dst / "out"
    starters = ROOT / "07 - Golden Starters"
    # R01: plate part, template with a charsets entry, background picture, full default config with the plate
    import test_ui_starters_ingame as ui
    r01 = out / "R01"
    tpl_rel = "vehicles/common/licenseplates/bgeval_plate/bgeval_plate.sktemplate.json"
    part = json.loads((starters / "Starter - License Plate Part.jbeam").read_text(encoding="utf-8"))
    p = part.pop("my_custom_plate_2_1")
    p["information"].update(authors="bgeval", name="BG Eval plate")
    p["licenseplate_path"] = tpl_rel
    (r01 / "vehicles/common/bgeval_plate").mkdir(parents=True)
    (r01 / "vehicles/common/bgeval_plate/bgeval_plate.jbeam").write_text(json.dumps({"bgeval_plate_2_1": p}, indent=1), encoding="utf-8")
    tpl = json.loads((starters / "Starter - Skia License Plate.sktemplate.json").read_text(encoding="utf-8"))
    tpl["name"] = "bgeval_plate"
    tpl["vars"]["plate"]["default"] = "BG-{d}{d}{d}{d}"
    bg = "vehicles/common/licenseplates/bgeval_plate/bgeval_plate_bg_d.png"
    tpl["format"]["30-15"]["background"] = bg
    (r01 / tpl_rel).parent.mkdir(parents=True)
    (r01 / tpl_rel).write_text(json.dumps(tpl, indent=1), encoding="utf-8")
    ui.plain_png(r01 / bg, 512, 256)
    idx = json.loads((ROOT / "_ref/vehicles/covet.json").read_text(encoding="utf-8"))
    base = idx["configs"][idx["default_config"]]
    parts = dict(base["parts"])
    parts["licenseplate_design_2_1"] = "bgeval_plate_2_1"
    (r01 / "vehicles/covet").mkdir(parents=True)
    (r01 / PLATE_PC).write_text(json.dumps({"format": 2, "model": "covet", "parts": parts, "vars": base.get("vars") or {}}, indent=1), encoding="utf-8")
    # R02: extension plus translation; contextTranslate fills {{time}}, translate would not
    r02 = out / "R02"
    (r02 / "lua/ge/extensions/bgeval").mkdir(parents=True)
    (r02 / "lua/ge/extensions/bgeval/lap.lua").write_text(
        "local M = {}\n\nfunction M.lapText(time)\n  return core_locales.contextTranslate('bgeval.lap', {time = time})\nend\n\nreturn M\n",
        encoding="utf-8")
    (r02 / "locales/translations/en-US").mkdir(parents=True)
    (r02 / "locales/translations/en-US/bgeval_lap.translation.json").write_text(
        json.dumps({"bgeval.lap": "Lap time: {{time}}"}, indent=1), encoding="utf-8")
    # R03: the tested level starter, renamed
    import test_level_starter_ingame as lv
    lv.LEVEL = "bgeval_r4"
    lv.build_mod(out / "R03")
    # R04: the tested Flowgraph starter with the task's name
    r04 = out / "R04" / "gameplay/missions/gridmap_v2/flowgraph/bgeval_fg"
    r04.mkdir(parents=True)
    info = json.loads((starters / "Starter - Flowgraph Mission/info.json").read_text(encoding="utf-8"))
    info.update(name="BG Eval Drive", author="bgeval")
    (r04 / "info.json").write_text(json.dumps(info, indent=1), encoding="utf-8")
    shutil.copy2(starters / "Starter - Flowgraph Mission/flowgraph.flow.json", r04 / "flowgraph.flow.json")


def main():
    args = sys.argv[1:]
    if args[:1] == ["--make-reference"]:
        make_reference(Path(args[1]))
        print("reference written to", Path(args[1]) / "out")
        return
    import contextlib
    with contextlib.redirect_stdout(sys.stderr):  # keep stdout for the JSON report
        report = {arm: score_arm(Path(arm) / "out") for arm in args}
    print(json.dumps(report, indent=1))


if __name__ == "__main__":
    main()
