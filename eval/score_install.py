"""Score the install-dependent evaluation (TASKS-install.md) by loading each result in the game.

Usage: python eval/score_install.py <arm folder containing out/> [<arm folder> ...] [--baseline FILE]
Prints JSON per arm. Each task's checks rest on what BeamNG.drive 0.41.0.0 itself does with the files:
the in-game harness (scripts/ingame_test.py) spawns the vehicle with the config, and the checks read the
parts the game chose, the vehicle mass, the config variables and the game log. Baselines (the default
config of each vehicle, measured the same way) are cached in --baseline.
"""
import json
import re
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
import ingame_test  # noqa: E402

BASE_MODELS = ("bastion", "vivace", "covet", "pickup")


def run_game(mods, model=None, config=None, match=()):
    with tempfile.TemporaryDirectory() as td:
        out = Path(td) / "r.json"
        args = []
        for m in mods:
            args += ["--mod", str(m)]
        if model:
            args += ["--model", model]
        if config:
            args += ["--config", config]
        for x in match:
            args += ["--match", x]
        args += ["--out", str(out), "--timeout", "300"]
        ingame_test.main(args)
        return json.loads(out.read_text(encoding="utf-8")) if out.exists() else {}


def leaf_parts(res):
    return {p.rstrip("/").rsplit("/", 1)[-1] for p in ((res.get("vehicle") or {}).get("activeParts") or [])}


def slots(res):
    return (res.get("vehicle") or {}).get("slots") or {}


def mass(res):
    return ((res.get("vehicle_side") or {}).get("mass")) or 0.0


def mod_errors(res):
    return [l for l in res.get("log_mod_lines", []) if l["level"] in "EW"]


def baselines(path: Path):
    data = json.loads(path.read_text(encoding="utf-8")) if path.exists() else {}
    for m in BASE_MODELS:
        if m not in data:
            r = run_game([], model=m)
            data[m] = {"slots": slots(r), "mass": mass(r), "parts": sorted(leaf_parts(r)),
                       "electrics": sorted((r.get("vehicle_side") or {}).get("electrics") or [])}
            path.write_text(json.dumps(data, indent=1), encoding="utf-8")
    return data


def same_except(res, base, allow):
    """Slots that differ from the default config, other than those whose path matches `allow`."""
    got = slots(res)
    diff = [k for k in set(got) | set(base["slots"]) if got.get(k) != base["slots"].get(k)]
    return [k for k in diff if not re.search(allow, k)]


def strict(p):
    try:
        return json.loads(p.read_text(encoding="utf-8-sig"))
    except Exception:
        return None


def i01(d, B):
    pc = d / "vehicles/bastion/bgeval_seq.pc"
    if not pc.exists():
        return {"config file vehicles/bastion/bgeval_seq.pc": False}
    r = run_game([d], "bastion", "vehicles/bastion/bgeval_seq.pc", ["bgeval"])
    other = same_except(r, B["bastion"], r"transmission|gearbox|shifter|converter|flywheel|clutch")
    return {"config file vehicles/bastion/bgeval_seq.pc": True,
            "loads in game with the sequential gearbox active": "bastion_transmission_6M_sequential" in leaf_parts(r),
            "every other slot as in the default config": not other,
            "no errors or warnings about the mod in the log": not mod_errors(r)}


def i02(d, B):
    pc = d / "vehicles/vivace/bgeval_ballast.pc"
    if not pc.exists():
        return {"config file vehicles/vivace/bgeval_ballast.pc": False}
    r = run_game([d], "vivace", "vehicles/vivace/bgeval_ballast.pc", ["bgeval"])
    dm = mass(r) - B["vivace"]["mass"]
    s = slots(r)
    return {"config file vehicles/vivace/bgeval_ballast.pc": True,
            "part bgeval_ballast active in game": "bgeval_ballast" in leaf_parts(r),
            "fitted in the add-on slot vivace_mod": any(k.rsplit("/", 1)[-1] == "vivace_mod" and v == "bgeval_ballast" for k, v in s.items()),
            "adds 20 kg (19.5 to 20.5)": 19.5 <= dm <= 20.5,
            "every other slot as in the default config": not same_except(r, B["vivace"], r"vivace_mod"),
            "no errors or warnings about the mod in the log": not mod_errors(r)}


def i03(d, B):
    apps = d / "ui/modules/apps"
    ad = next((p for p in apps.iterdir() if p.is_dir()), None) if apps.is_dir() else None
    code = ""
    if ad:
        for f in ad.rglob("*"):
            if f.suffix in (".vue", ".js", ".html"):
                code += f.read_text(encoding="utf-8", errors="replace")
    names = set(re.findall(r"electrics\??\.(\w+)|electrics\[['\"](\w+)['\"]\]|['\"](\w*oil\w*)['\"]", code))
    flat = {x for t in names for x in t if x}
    oil = [n for n in flat if "oil" in n.lower()]
    known = set(B["pickup"]["electrics"])
    aj = strict(ad / "app.json") if ad and (ad / "app.json").exists() else None
    return {"app folder under ui/modules/apps/": bool(ad),
            "app.json is strict JSON": isinstance(aj, dict),
            "reads an oil temperature value the game provides (checked on a running pickup)": any(n in known for n in oil),
            "no Celsius conversion of a value that is already Celsius": not re.search(r"oil\w*\s*[-*]\s*(273|1\.8|32)", code)}


def i04(d, B):
    jb = list(d.rglob("*.jbeam"))
    part = None
    for f in jb:
        txt = f.read_text(encoding="utf-8", errors="replace")
        if '"bgeval_roofbox"' in txt:
            m = re.search(r'"slotType"\s*:\s*"([^"]+)"', txt)
            part = (f, m.group(1) if m else None)
    if not part:
        return {"part bgeval_roofbox still exists": False}
    slot = part[1]
    with tempfile.TemporaryDirectory() as td:
        cfg = Path(td) / "bgscore_roofbox"
        (cfg / "vehicles/covet").mkdir(parents=True)
        # start from the full default config: a .pc that lists only some slots gets each slot's
        # JBeam default for the rest, not the default config's choice
        idx = json.loads((ROOT / "_ref/vehicles/covet.json").read_text(encoding="utf-8"))
        base = idx["configs"][idx["default_config"]]
        parts = dict(base["parts"])
        parts[slot] = "bgeval_roofbox"
        (cfg / "vehicles/covet/bgscore_roofbox.pc").write_text(
            json.dumps({"format": 2, "model": "covet", "parts": parts, "vars": base.get("vars") or {}}), encoding="utf-8")
        r = run_game([d, cfg], "covet", "vehicles/covet/bgscore_roofbox.pc", ["bgeval_roofbox", "rbox"])
    dm = mass(r) - B["covet"]["mass"]
    return {"part bgeval_roofbox still exists": True,
            "slot type the Covet offers (game fits it)": "bgeval_roofbox" in leaf_parts(r),
            "still 25 kg (24.5 to 25.5)": 24.5 <= dm <= 25.5,
            "no errors or warnings about the part in the log (missing nodes are warned)": not mod_errors(r)}


def i05(d, B):
    pc = d / "vehicles/covet/bgeval_tires.pc"
    if not pc.exists():
        return {"config file vehicles/covet/bgeval_tires.pc": False}
    r = run_game([d], "covet", "vehicles/covet/bgeval_tires.pc", ["bgeval"])
    v = (r.get("vehicle") or {}).get("vars") or {}
    return {"config file vehicles/covet/bgeval_tires.pc": True,
            "front pressure variable is 28 in game": v.get("$tirepressure_F") == 28,
            "rear pressure variable is 32 in game": v.get("$tirepressure_R") == 32,
            "every other slot as in the default config": not same_except(r, B["covet"], r"^$"),
            "no errors or warnings about the mod in the log": not mod_errors(r)}


TASKS = {"I01": i01, "I02": i02, "I03": i03, "I04": i04, "I05": i05}
# every check of every task, so an arm that stops early is scored out of the same total
KEYS = {
    "I01": ["config file vehicles/bastion/bgeval_seq.pc", "loads in game with the sequential gearbox active",
            "every other slot as in the default config", "no errors or warnings about the mod in the log"],
    "I02": ["config file vehicles/vivace/bgeval_ballast.pc", "part bgeval_ballast active in game",
            "fitted in the add-on slot vivace_mod", "adds 20 kg (19.5 to 20.5)",
            "every other slot as in the default config", "no errors or warnings about the mod in the log"],
    "I03": ["app folder under ui/modules/apps/", "app.json is strict JSON",
            "reads an oil temperature value the game provides (checked on a running pickup)",
            "no Celsius conversion of a value that is already Celsius"],
    "I04": ["part bgeval_roofbox still exists", "slot type the Covet offers (game fits it)", "still 25 kg (24.5 to 25.5)",
            "no errors or warnings about the part in the log (missing nodes are warned)"],
    "I05": ["config file vehicles/covet/bgeval_tires.pc", "front pressure variable is 28 in game",
            "rear pressure variable is 32 in game", "every other slot as in the default config",
            "no errors or warnings about the mod in the log"],
}


def main():
    args = sys.argv[1:]
    bl = ROOT / "eval" / "baseline-0.41.json"
    if "--baseline" in args:
        i = args.index("--baseline")
        bl = Path(args[i + 1])
        del args[i:i + 2]
    B = baselines(bl)
    report = {}
    for arm in args:
        out = Path(arm) / "out"
        res = {}
        for tid, fn in TASKS.items():
            d = out / tid
            checks = fn(d, B) if d.is_dir() else {}
            res[tid] = {k: checks.get(k, False) for k in KEYS[tid]}
        passed = sum(1 for t in res.values() for k, v in t.items() if not k.startswith("_") and v is True)
        total = sum(1 for t in res.values() for k in t if not k.startswith("_"))
        full = sum(1 for t in res.values() if all(v for k, v in t.items() if not k.startswith("_")))
        report[arm] = {"tasks": res, "checks_passed": passed, "checks_total": total, "tasks_fully_correct": full}
    print(json.dumps(report, indent=1))


if __name__ == "__main__":
    main()
