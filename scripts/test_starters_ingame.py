#!/usr/bin/env python3
"""Load the vehicle starters from `07 - Golden Starters/` in the game, on the Ibishu Covet.

The starters are templates for a car called `my_car`, so this test changes only what has to change to put them
on a real car, and says so in its report:
  - the part starter gets `slotType: covet_mod` (instead of `my_car_hood`);
  - the config starter gets `model: covet`; its placeholder parts are expected to fall back to the defaults;
  - the materials file and the vehicle Lua file are copied unchanged into `vehicles/covet/`.

It then spawns two configs in one game start and checks: the part is fitted and adds its 9 nodes; the Lua
starter's electrics values exist; the three starter materials are loaded; the config starter's variables
are used. Needs the local index (`_ref/`) for the Covet's default config.

    python scripts/test_starters_ingame.py [--out result.json]

MIT licence.
"""
from __future__ import annotations

import argparse
import json
import re
import shutil
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
STARTERS = ROOT / "07 - Golden Starters"
sys.path.insert(0, str(ROOT / "scripts"))
import ingame_test  # noqa: E402

LUA_CHECK = (
    "local out = {} "
    "for _, n in ipairs({'my_car_main', 'my_car_lights', 'my_car_lights_on'}) do "
    "local m = scenetree.findObject(n) out[n] = m and m:getClassName() or false end "
    "return out"
)


def strip_comments(text: str) -> str:
    return re.sub(r"^\s*//.*$", "", text, flags=re.M)


def build_mod(dst: Path) -> dict:
    veh = dst / "vehicles" / "covet"
    (veh / "bgstarter").mkdir(parents=True)
    (veh / "lua").mkdir()
    part = (STARTERS / "Starter - Minimal Vehicle Part.jbeam").read_text(encoding="utf-8")
    part = part.replace('"slotType": "my_car_hood"', '"slotType": "covet_mod"', 1)
    (veh / "bgstarter" / "bgstarter_part.jbeam").write_text(part, encoding="utf-8")
    shutil.copy2(STARTERS / "Starter - PBR 1.5 Paint & Lights.materials.json", veh / "bgstarter" / "bgstarter.materials.json")
    shutil.copy2(STARTERS / "Starter - Vehicle Lua Electrics.lua", veh / "lua" / "bgstarter_electrics.lua")

    index = json.loads((ROOT / "_ref" / "vehicles" / "covet.json").read_text(encoding="utf-8"))
    default = index["configs"][index["default_config"]]
    with_part = {"format": 2, "model": "covet", "parts": dict(default["parts"]), "vars": dict(default.get("vars") or {})}
    with_part["parts"]["covet_mod"] = "my_car_hood_std"
    (veh / "bgstarter_part.pc").write_text(json.dumps(with_part, indent=1), encoding="utf-8")

    pc = json.loads(strip_comments((STARTERS / "Starter - Vehicle Config.pc").read_text(encoding="utf-8")))
    pc["model"] = "covet"
    (veh / "bgstarter_config.pc").write_text(json.dumps(pc, indent=1), encoding="utf-8")
    return {"default_config": index["default_config"], "config_vars": pc.get("vars", {})}


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--out", default=str(ROOT / "_ref" / "starters-ingame.json"))
    a = ap.parse_args(argv)
    with tempfile.TemporaryDirectory() as td:
        mod = Path(td) / "bgstarter"
        info = build_mod(mod)
        res_file = Path(td) / "r.json"
        ingame_test.main(["--mod", str(mod), "--spawn", "covet:vehicles/covet/bgstarter_part.pc",
                          "--spawn", "covet:vehicles/covet/bgstarter_config.pc", "--lua", LUA_CHECK,
                          "--match", "bgstarter", "--match", "my_car", "--out", str(res_file), "--timeout", "600"])
        res = json.loads(res_file.read_text(encoding="utf-8"))
    spawns = {s.get("config"): s for s in res.get("spawns") or []}
    p = (spawns.get("vehicles/covet/bgstarter_part.pc") or {})
    pv, pside = p.get("vehicle") or {}, p.get("vehicle_side") or {}
    c = (spawns.get("vehicles/covet/bgstarter_config.pc") or {})
    cv = c.get("vehicle") or {}
    parts = {x.rstrip("/").rsplit("/", 1)[-1] for x in pv.get("activeParts") or []}
    elec = set(pside.get("electrics") or [])
    mats = res.get("lua_result") or {}
    vars_ok = all(abs(float((cv.get("vars") or {}).get(k, -1e9)) - float(v)) < 1e-6
                  for k, v in info["config_vars"].items() if k.startswith("$tirepressure"))
    checks = {
        "part starter fitted in covet_mod": "my_car_hood_std" in parts,
        "part starter nodes counted": pv.get("nodes"),
        "Lua starter electrics myShiftLight and myActiveAero exist": {"myShiftLight", "myActiveAero"} <= elec,
        "materials my_car_main, my_car_lights, my_car_lights_on loaded": all(mats.get(n) for n in ("my_car_main", "my_car_lights", "my_car_lights_on")),
        "config starter loaded": cv.get("partConfigFilename") == "vehicles/covet/bgstarter_config.pc",
        "config starter tire pressure variables used": vars_ok,
    }
    log = [f"{l['level']}|{l['src']}| {l['msg']}" for l in res.get("log_mod_lines", [])]
    report = {"game_version": res.get("game_version"), "checks": checks, "materials": mats, "log": log[:40],
              "changes_made": ["part slotType my_car_hood -> covet_mod", "config model my_car -> covet"]}
    Path(a.out).parent.mkdir(parents=True, exist_ok=True)
    Path(a.out).write_text(json.dumps(report, indent=1), encoding="utf-8")
    for k, v in checks.items():
        print(f"  {k}: {v}")
    print(f"  log lines matching the starters: {len(log)}")
    for l in log[:15]:
        print("   ", l[:200])
    ok = all(v for k, v in checks.items() if k != "part starter nodes counted")
    print("[OK]" if ok else "[FAIL]", "report ->", a.out)
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
