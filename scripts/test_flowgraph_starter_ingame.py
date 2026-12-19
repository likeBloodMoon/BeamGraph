#!/usr/bin/env python3
"""Load the Flowgraph mission starter from `07 - Golden Starters/Starter - Flowgraph Mission/` in the game.

The two files are copied unchanged to `gameplay/missions/gridmap_v2/flowgraph/bgstarter_fg/` in a temporary mod.
On gridmap_v2 with a Covet the test checks that the mission system lists the mission, which Flowgraph file it
picked, that the file loads as a Flowgraph project, and that starting the mission puts it in the foreground with
its graph running. Whether the Log node's line "my flowgraph started" already reached beamng.log is reported too.
Read-only for the game.

    python scripts/test_flowgraph_starter_ingame.py [--out result.json]

MIT licence.
"""
from __future__ import annotations

import argparse
import json
import shutil
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
STARTER = ROOT / "07 - Golden Starters" / "Starter - Flowgraph Mission"
sys.path.insert(0, str(ROOT / "scripts"))
import ingame_test  # noqa: E402

MISSION_ID = "gridmap_v2/flowgraph/bgstarter_fg"
LUA_CHECK = """
local out = {}
local m = gameplay_missions_missions.getMissionById('%s')
out.listed = m ~= nil
if m then
  out.missionType = m.missionType
  out.name = m.name
  out.fgPath = m.fgPath
  local mgr, ok = core_flowgraphManager.loadManager(m.fgPath or '', true)
  out.loads = ok and true or false
  if mgr then
    local n = 0
    for _, g in pairs(mgr.graphs or {}) do for _ in pairs(g.nodes or {}) do n = n + 1 end end
    out.nodes = n
    core_flowgraphManager.removeManager(mgr)
  end
  local okStart, err = pcall(function() gameplay_missions_missionManager.startInstant(m) end)
  out.start_called = okStart and true or tostring(err)
end
return out
""" % MISSION_ID

# Runs after the wait: which mission is in the foreground, and which Flowgraph managers run.
LUA_AFTER = """
local out = {foreground = gameplay_missions_missionManager.getForegroundMissionId(), managers = {}}
for _, mgr in ipairs(core_flowgraphManager.getAllManagers() or {}) do
  table.insert(out.managers, {name = mgr.name, runningState = mgr.runningState, savedFilename = mgr.savedFilename})
end
return out
"""


MOD_NAME = "bgstarter_fg"
OUT = ROOT / "_ref" / "flowgraph-starter-ingame.json"


def build_mod(dst: Path) -> dict:
    mission = dst / "gameplay" / "missions" / "gridmap_v2" / "flowgraph" / "bgstarter_fg"
    mission.mkdir(parents=True)
    for f in ("info.json", "flowgraph.flow.json"):
        shutil.copy2(STARTER / f, mission / f)
    return {}


def job(info: dict) -> dict:
    return {"level": "gridmap_v2", "model": "covet", "lua": LUA_CHECK, "lua_after": LUA_AFTER, "after_wait": 10,
            "match": ["bgstarter_fg", "my_flowgraph"]}


def evaluate(res: dict, info: dict) -> dict:
    lr = res.get("lua_result") or {}
    ran = [l for l in res.get("log_all", []) if "my flowgraph started" in l["msg"]]
    after = res.get("lua_after_result") or {}
    # The mission's manager takes the mission name from info.json, not the name inside the project file.
    names = {json.loads((STARTER / f).read_text(encoding="utf-8")).get("name") for f in ("info.json", "flowgraph.flow.json")}
    running = [m for m in after.get("managers") or [] if m.get("runningState") == "running" and m.get("name") in names]
    related = [f"{l['level']}|{l['src']}| {l['msg']}" for l in res.get("log_all", [])
               if l["level"] in "EW" and any(k in (l["msg"] + l["src"]).lower() for k in ("bgstarter_fg", "my_flowgraph", "flowgraph", "mission"))]
    checks = {
        "mission listed": lr.get("listed") is True,
        "mission type flowgraph": lr.get("missionType") == "flowgraph",
        "flowgraph file found in the mission folder": str(lr.get("fgPath", "")).endswith("bgstarter_fg/flowgraph.flow.json"),
        "flowgraph file loads": lr.get("loads") is True,
        "mission in the foreground": after.get("foreground") == MISSION_ID,
        "graph running": bool(running),
    }
    # The Log node's line reaches beamng.log only when the game flushes the file, which in a shared
    # session can be after the job ends. It is reported, not required; the running graph is the check.
    return {"game_version": res.get("game_version"), "ok": all(checks.values()), "checks": checks, "lua_result": lr,
            "lua_error": res.get("lua_error"), "after": after,
            "lua_after_error": res.get("lua_after_error"), "log_line_seen": bool(ran), "ran_line": ran[0] if ran else None, "log": related[:40]}


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--out", default=str(OUT))
    a = ap.parse_args(argv)
    return ingame_test.run_starter_tests([sys.modules[__name__]], {MOD_NAME: a.out})


if __name__ == "__main__":
    sys.exit(main())
