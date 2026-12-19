#!/usr/bin/env python3
"""Run the in-game starter tests (vehicle, level, Flowgraph, UI, script, translation and plate starters) in one game start.

The harness stays in the game between tests (session mode). At the end it checks live reloading: it adds a
node to the part starter's copy in mods/unpacked/, spawns the car again in the same game and expects one
node more. Writes the usual reports to _ref/ and _ref/live-reload-ingame.json.

    python scripts/test_ingame_all.py

MIT licence.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
import ingame_test  # noqa: E402
import test_flowgraph_starter_ingame  # noqa: E402
import test_level_starter_ingame  # noqa: E402
import test_starters_ingame  # noqa: E402
import test_ui_starters_ingame  # noqa: E402


def live_reload(ses, dirs, infos) -> dict:
    vt = test_starters_ingame
    jb = {"level": "gridmap_v2", "spawns": ["covet:vehicles/covet/bgstarter_part.pc"], "match": ["bgstarter"]}
    before = ses.run(jb, timeout=300)
    part = dirs[vt.MOD_NAME] / "vehicles" / "covet" / "bgstarter" / "bgstarter_part.jbeam"
    text = part.read_text(encoding="utf-8")
    marker = '["id", "posX", "posY", "posZ"],'
    assert marker in text, "node header not found in the part starter"
    part.write_text(text.replace(marker, marker + '\n            ["mycar_live", 0.0, -1.0, 1.2],', 1), encoding="utf-8")
    ses.update_mod(dirs[vt.MOD_NAME])
    after = ses.run(jb, timeout=300)
    n0 = ((before.get("spawns") or [{}])[0].get("vehicle") or {}).get("nodes")
    n1 = ((after.get("spawns") or [{}])[0].get("vehicle") or {}).get("nodes")
    checks = {"nodes before the edit": n0, "nodes after the edit": n1,
              "one node more without a restart": bool(n0 and n1 == n0 + 1),
              "game started once for all tests": after.get("game_starts") == 1}
    rep = {"name": "live reload", "game_version": after.get("game_version"), "checks": checks,
           "ok": checks["one node more without a restart"] and checks["game started once for all tests"],
           "seconds_respawn": after.get("seconds")}
    out = ROOT / "_ref" / "live-reload-ingame.json"
    out.write_text(json.dumps(rep, indent=1), encoding="utf-8")
    return rep


def main() -> int:
    return ingame_test.run_starter_tests([test_starters_ingame, test_level_starter_ingame, test_flowgraph_starter_ingame,
                                          test_ui_starters_ingame],
                                         extra=live_reload)


if __name__ == "__main__":
    sys.exit(main())
