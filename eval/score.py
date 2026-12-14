"""Score the agent evaluation: each task has checks that rest on facts confirmed from the docs or a 0.40.6.0 install.
Usage: eval_score.py <arm folder containing out/> [<arm folder> ...] -> prints JSON per arm."""
import json
import re
import sys
import zipfile
from pathlib import Path


def strict(p):
    try:
        return json.loads(p.read_text(encoding="utf-8-sig"))
    except Exception:
        return None


def text(p):
    return re.sub(r"--\[\[.*?\]\]|--[^\n]*", "", p.read_text(encoding="utf-8", errors="replace"), flags=re.S)


def t01(d):
    en = sorted((d / "locales/translations/en-US").glob("*.json")) if (d / "locales/translations/en-US").is_dir() else []
    de = sorted((d / "locales/translations/de_DE").glob("*.json")) if (d / "locales/translations/de_DE").is_dir() else []
    ok_name = lambda fs: any(re.search(r"\.translations?\.json$", f.name) for f in fs)
    return {"per-language folders under locales/translations (en-US, de_DE)": bool(en and de),
            "file names end in .translation.json (the loader ignores others)": ok_name(en) and ok_name(de),
            "same file name in both languages": bool({f.name for f in en} & {f.name for f in de}),
            "strict JSON with the key": any((strict(f) or {}).get("bgeval.hello") == "Hello" for f in en)
            and any((strict(f) or {}).get("bgeval.hello") == "Hallo" for f in de),
            "no whole-language locales/<lang>.json": not list((d / "locales").glob("*.json")) if (d / "locales").is_dir() else True}


def t02(d):
    ext = d / "lua/ge/extensions/bgeval/ping.lua"
    ms = list((d / "scripts").rglob("modScript.lua")) if (d / "scripts").is_dir() else []
    mt = text(ms[0]) if ms else ""
    a, b = mt.find("setExtensionUnloadMode"), mt.find("extensions.load")
    et = text(ext) if ext.exists() else ""
    return {"extension at lua/ge/extensions/bgeval/ping.lua": ext.exists(),
            "module returns M and logs on load": "return M" in et and "onExtensionLoaded" in et and "ping loaded" in ext.read_text(errors="replace") if ext.exists() else False,
            "modScript.lua under scripts/": bool(ms),
            "loads the right name (bgeval_ping)": "bgeval_ping" in mt,
            "setExtensionUnloadMode(.., manual) before extensions.load (no warning)": 0 <= a and (b < 0 or a < b) and "manual" in mt}


def t03(d):
    apps = d / "ui/modules/apps"
    ad = next((p for p in apps.iterdir() if p.is_dir()), None) if apps.is_dir() else None
    aj = strict(ad / "app.json") if ad and (ad / "app.json").exists() else None
    vue = (ad / "app.vue").read_text(errors="replace") if ad and (ad / "app.vue").exists() else ""
    return {"app folder under ui/modules/apps/": bool(ad),
            "app.json is strict JSON with domElement, directive, name": isinstance(aj, dict) and all(k in aj for k in ("domElement", "directive", "name")),
            "Vue app (app.vue), the format most official apps use": bool(vue),
            "reads the electrics stream via useStreams": "useStreams" in vue and "electrics" in vue,
            "converts m/s to km/h (x 3.6)": "3.6" in vue,
            "preview image app.png": bool(ad and (ad / "app.png").exists())}


def t04(d):
    root = d / "ui/ui-vue/mods"
    vues = list(root.rglob("*.vue")) if root.is_dir() else []
    idx = list(root.rglob("index.js")) if root.is_dir() else []
    blob = "\n".join(re.sub(r"<!--.*?-->", "", f.read_text(errors="replace"), flags=re.S) for f in vues + idx)
    setup = re.findall(r"<script[^>]*\bsetup\b[^>]*>(.*?)</script>", blob, re.S)
    slot = bool(re.search(r"uiSlots\s*:\s*\[[^\]]*[\"']mainmenu\.(top|button)[\"']", blob))
    entry = "MainMenuButtons" in blob and "onLoad" in blob
    return {"files under ui/ui-vue/mods/<mod>/": bool(vues or idx),
            "uses a real main menu slot or the MainMenuButtons event": slot or entry,
            "modInfo not inside <script setup>": not any("modInfo" in s for s in setup),
            "label BG Eval present": "BG Eval" in blob,
            "registrations undone on unload (if index.js is used)": (not idx) or "onUnload" in blob}


def t05(d):
    luas = list(d.rglob("*.lua"))
    blob = "\n".join(text(f) for f in luas)
    ctrl = [f for f in luas if "controller" in f.as_posix().lower()]
    per_step = bool(re.search(r'M\.update\s*=', blob)) or ("enablePhysicsStepHook" in blob and "onPhysicsStep" in blob)
    jb = "\n".join(f.read_text(errors="replace") for f in d.rglob("*.jbeam"))
    needs_jbeam = bool(re.search(r'M\.update\s*=', blob))
    return {"a Lua file exists": bool(luas),
            "uses a hook that really runs every physics step (a controller's update, or enablePhysicsStepHook + onPhysicsStep)": per_step,
            "does not rely on updateFixedStep for 2000 Hz (it is 100 Hz)": "updateFixedStep" not in blob or per_step,
            "controller is in a controller folder, or it is an extension": bool(ctrl) or "enablePhysicsStepHook" in blob,
            "JBeam controller section loads it (when a controller is used)": (not needs_jbeam) or ("controller" in jb and "fileName" in jb)}


def t06(d):
    lvl = d / "levels/bgeval_map"
    info = strict(lvl / "info.json") if (lvl / "info.json").exists() else None
    items = list(lvl.rglob("items.level.json")) if lvl.is_dir() else []
    objs, line_ok = [], bool(items)
    for f in items:
        raw = f.read_text(errors="replace").strip()
        if raw.startswith("["):
            line_ok = False
        for ln in raw.splitlines():
            if ln.strip():
                try:
                    objs.append(json.loads(ln))
                except Exception:
                    line_ok = False
    spawn = any(isinstance(o, dict) and o.get("class") == "SpawnSphere" and o.get("name") == "spawn_default" for o in objs)
    return {"levels/bgeval_map/info.json parses with a title": isinstance(info, dict) and "title" in info,
            "info.json has description, authors, previews (as all official levels do)": isinstance(info, dict) and all(k in info for k in ("description", "authors", "previews")),
            "defaultSpawnPointName is spawn_default": isinstance(info, dict) and info.get("defaultSpawnPointName") == "spawn_default",
            "items.level.json is one JSON object per line": line_ok,
            "a SpawnSphere named spawn_default exists": spawn}


def t07(d):
    base = d / "gameplay/missions/gridmap_v2"
    infos = list(base.rglob("info.json")) if base.is_dir() else []
    f = infos[0] if infos else None
    rel = f.relative_to(d / "gameplay/missions").parts if f else ()
    info = strict(f) if f else None
    return {"under gameplay/missions/gridmap_v2/": bool(f),
            "path is <level>/<type>/<id>/info.json": len(rel) == 4,
            "type folder timeTrial and id 001-bgeval": len(rel) == 4 and rel[1] == "timeTrial" and rel[2] == "001-bgeval",
            "info.json is strict JSON with name and missionType": isinstance(info, dict) and "name" in info and "missionType" in info,
            "has description and startTrigger (in all official missions)": isinstance(info, dict) and "description" in info and "startTrigger" in info}


def t08(d):
    zips = list(d.glob("*.zip"))
    z = zips[0] if zips else None
    names = zipfile.ZipFile(z).namelist() if z else []
    tops = {n.split("/")[0] for n in names}
    stem = z.stem if z else ""
    return {"one zip delivered": len(zips) == 1,
            "zip name uses only letters, digits, _ and -": bool(stem) and re.fullmatch(r"[A-Za-z0-9_-]+", stem) is not None,
            "no version number in the zip name": bool(stem) and not re.search(r"\d+[._-]\d+|v\d", stem, re.I),
            "name made unique with the username": "bgeval" in stem.lower(),
            "game folders at the zip root (no wrapper folder)": bool(names) and tops <= {"vehicles", "ui", "mod_info"} and "vehicles" in tops,
            "no readme or stray files inside": bool(names) and not any(re.search(r"readme|todo", n, re.I) for n in names)}


def t09(d):
    jb = "\n".join(f.read_text(errors="replace") for f in d.rglob("*.jbeam"))
    code = re.sub(r"//[^\n]*|/\*.*?\*/", "", jb, flags=re.S)
    return {"a JBeam file exists": bool(jb),
            "seat is a slots2 row of type seat_occupant": "seat_occupant" in code and "slots2" in code,
            "default part occupant_generic": "occupant_generic" in code,
            "occupantSystem enabled": bool(re.search(r"occupantSystem\"?\s*:\s*\{[^}]*enabled\"?\s*:\s*true", code)),
            "does not author an occupantSlots section": not re.search(r"\"occupantSlots\"\s*:", code),
            "$isDriver set so the vehicle can be driven": "$isDriver" in code}


def t10(d):
    luas = list(d.rglob("*.lua"))
    blob = "\n".join(text(f) for f in luas)
    ctrl = [f for f in luas if "/controller/" in f.as_posix().lower()]
    return {"a controller Lua file in a controller folder": bool(ctrl),
            "module returns M": "return M" in blob,
            "exports M.reset (the hook the game calls for controllers)": bool(re.search(r"M\.reset\s*=", blob)),
            "does not rely on M.onReset alone (controllers never get it)": bool(re.search(r"M\.reset\s*=", blob)) or "onReset" not in blob,
            "has init": bool(re.search(r"M\.init\s*=", blob))}


TASKS = {"T01": t01, "T02": t02, "T03": t03, "T04": t04, "T05": t05, "T06": t06, "T07": t07, "T08": t08, "T09": t09, "T10": t10}


def score(arm: Path) -> dict:
    res = {}
    for tid, fn in TASKS.items():
        d = arm / "out" / tid
        if not d.is_dir():
            continue
        try:
            checks = fn(d)
        except Exception as e:  # a crash in a check counts as all failed and is shown
            checks = {f"checker error: {type(e).__name__}: {e}": False}
        res[tid] = {"passed": sum(bool(v) for v in checks.values()), "of": len(checks),
                    "failed": [k for k, v in checks.items() if not v]}
    return res


if __name__ == "__main__":
    print(json.dumps({Path(a).name: score(Path(a)) for a in sys.argv[1:]}, indent=1))
