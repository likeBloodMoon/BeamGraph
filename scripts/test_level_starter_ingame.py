#!/usr/bin/env python3
"""Load the level snippets from `07 - Golden Starters/Starter - Level Snippets.md` in the game as a small level.

The level `bgstarter_map` is built from the snippets' code blocks with these changes, listed in the report:
  - a `LevelInfo`, a `GroundPlane` with its own material, and two `BeamNGWaypoint` objects for the AI segment
    are added, because a level needs a floor and the segment names waypoints the snippets do not create;
  - the `TSStatic` uses the game's shared `/art/shapes/common/bsp_box.dae` instead of a shape of your own.

It starts the level, spawns a Covet and checks which snippet objects exist, where the car stands, whether the
AI segment's nodes are in the road map and how many forest instances were placed. Read-only for the game.

    python scripts/test_level_starter_ingame.py [--out result.json]

MIT licence.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SNIPPETS = ROOT / "07 - Golden Starters" / "Starter - Level Snippets.md"
sys.path.insert(0, str(ROOT / "scripts"))
import ingame_test  # noqa: E402

LEVEL = "bgstarter_map"
NAMES = ["spawn_default", "theLevelInfo", "garage_01", "bridge_deck_01", "theForest", "bgstarter_ground_plane", "bridge_wp_1", "bridge_wp_2"]
LUA_CHECK = """
local out = {objects = {}}
for _, n in ipairs(%s) do
  local o = scenetree.findObject(n)
  out.objects[n] = o and o:getClassName() or false
end
local v = be:getPlayerVehicle(0)
if v then local p = v:getPosition() out.vehicle_pos = {p.x, p.y, p.z} end
pcall(function()
  local m = map.getMap()
  out.map_has_wp1 = m.nodes['bridge_wp_1'] ~= nil
  out.map_has_wp2 = m.nodes['bridge_wp_2'] ~= nil
end)
pcall(function()
  local f = scenetree.findObject('theForest')
  out.forest_items = #f:getData():getItems()
end)
out.level = getMissionFilename and getMissionFilename() or nil
return out
""" % ("{" + ", ".join(f"'{n}'" for n in NAMES) + "}")


def blocks() -> list[str]:
    return re.findall(r"```json\n(.*?)```", SNIPPETS.read_text(encoding="utf-8"), flags=re.S)


def build_mod(dst: Path) -> dict:
    """Blocks in page order: main, MissionGroup, PlayerDropPoints, Level_objects, MeshRoad, map.json,
    waypoints, forest4, managedItemData."""
    b = [x.replace("my_map", LEVEL) for x in blocks()]
    lvl = dst / "levels" / LEVEL
    mg = lvl / "main" / "MissionGroup"
    for d in (mg / "PlayerDropPoints", mg / "Level_objects", lvl / "forest", lvl / "art" / "forest"):
        d.mkdir(parents=True, exist_ok=True)
    changes = []
    objects = b[3].replace(f"/levels/{LEVEL}/art/shapes/garage_01.dae", "/art/shapes/common/bsp_box.dae")
    changes.append("TSStatic shapeName -> /art/shapes/common/bsp_box.dae (a shared game shape)")
    ground = {"name": "bgstarter_ground_plane", "class": "GroundPlane", "__parent": "Level_objects",
              "material": "bgstarter_ground", "squareSize": 128, "position": [0, 0, 100]}
    changes.append("added GroundPlane bgstarter_ground_plane with material bgstarter_ground (a floor)")
    (lvl / "main" / "items.level.json").write_text(b[0], encoding="utf-8")
    (mg / "items.level.json").write_text(b[1], encoding="utf-8")
    (mg / "PlayerDropPoints" / "items.level.json").write_text(b[2], encoding="utf-8")
    (mg / "Level_objects" / "items.level.json").write_text(
        objects.rstrip() + "\n" + b[4].strip() + "\n" + b[6].strip() + "\n" + json.dumps(ground) + "\n", encoding="utf-8")
    (lvl / "map.json").write_text(b[5], encoding="utf-8")
    (lvl / "forest" / "pine_large.forest4.json").write_text(b[7], encoding="utf-8")
    (lvl / "art" / "forest" / "managedItemData.json").write_text(
        b[8].replace(f"/levels/{LEVEL}/art/shapes/trees/pine_large.dae", "/art/shapes/common/bsp_cylinder.dae"), encoding="utf-8")
    changes.append("forest item shapeFile -> /art/shapes/common/bsp_cylinder.dae (a shared game shape)")
    (lvl / "main.materials.json").write_text(json.dumps({"bgstarter_ground": {
        "name": "bgstarter_ground", "mapTo": "bgstarter_ground", "class": "Material", "version": 1.5,
        "Stages": [{"baseColorFactor": [0.35, 0.4, 0.35, 1]}, {}, {}, {}]}}, indent=1), encoding="utf-8")
    (lvl / "info.json").write_text(json.dumps({
        "title": "BeamGraph level starter test", "authors": "BeamGraph", "size": [256, 256],
        "defaultSpawnPointName": "spawn_default",
        "spawnPoints": [{"objectname": "spawn_default", "translationId": "Default spawn"}]}, indent=1), encoding="utf-8")
    return {"changes": changes}


MOD_NAME = "bgstarter_map"
OUT = ROOT / "_ref" / "level-starter-ingame.json"


def job(info: dict) -> dict:
    return {"level": LEVEL, "model": "covet", "lua": LUA_CHECK,
            "match": [LEVEL, "bridge_", "pine_large", "road_", "garage_01", "spawn_default"]}


def evaluate(res: dict, info: dict) -> dict:
    lr = res.get("lua_result") or {}
    objs = lr.get("objects") or {}
    pos = lr.get("vehicle_pos") or [0, 0, 0]
    checks = {"level loaded": bool(res.get("ok"))}
    for n in NAMES:
        checks[f"object {n} exists"] = bool(objs.get(n))
    checks["car stands on the floor at spawn_default"] = abs(pos[0]) < 3 and abs(pos[1]) < 3 and 99.5 < pos[2] < 101.5
    checks["AI map has both waypoints"] = bool(lr.get("map_has_wp1") and lr.get("map_has_wp2"))
    checks["both forest instances placed"] = lr.get("forest_items") == 2
    log = [f"{l['level']}|{l['src']}| {l['msg']}" for l in res.get("log_mod_lines", [])]
    other = [f"{l['level']}|{l['src']}| {l['msg']}" for l in res.get("log_other_errors", [])]
    return {"game_version": res.get("game_version"), "ok": all(checks.values()), "checks": checks, "lua_result": lr,
            "lua_error": res.get("lua_error"), "changes_made": info["changes"], "log": log[:60], "other_errors": other[:30]}


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--out", default=str(OUT))
    a = ap.parse_args(argv)
    return ingame_test.run_starter_tests([sys.modules[__name__]], {MOD_NAME: a.out})


if __name__ == "__main__":
    sys.exit(main())
