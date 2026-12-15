"""Checks for the parts of a mod that are not vehicle physics: packing, HUD apps, Vue UI mods, levels,
missions, translations and files that replace official game files.

Called by lint_mod.lint_mod(). Each rule cites where it comes from:
  docs    = official documentation (URL in the message's rule list below)
  install = measured read-only on game 0.40.6.0 (sources/claims/M-install-ui-0.40.6.json)
Findings that rest on install counts are warnings, because the next game version may differ.
"""

from __future__ import annotations

import gzip
import json
import re
from pathlib import Path

GAME_ROOTS = ("vehicles", "levels", "art", "assets", "lua", "scripts", "ui", "gameplay", "settings",
              "trackEditor", "vehicleGroups", "locales")  # docs: modding/mod-support/mod_packing/
ALLOWED_ROOT_FILES = {"mod_info"}
README_NAMES = {"readme", "readme.txt", "readme.md"}  # Modding Guidelines: no readme files; use the overview
LICENSE_NAMES = {"license", "license.txt", "license.md"}  # not mentioned by the guidelines

APP_KEYS = ("domElement", "name", "directive", "category", "css", "author", "version")  # install: all 108 official
APP_CATEGORIES = {"Gameplay", "Dashboard", "Debug", "Telemetry", "General", "Photomode"}  # install: values used
VUE_SLOTS_0406 = {"test", "mainmenu.top", "mainmenu.button", "vehconfig.parts.bottom",
                  "vehconfig.tuning.bottom"}  # install: ui/ui-vue/src/services/uiMods/slots.js
LEVEL_INFO_KEYS = ("title", "description", "authors", "previews", "defaultDate")  # install: all 21 official
MISSION_KEYS = ("name", "description", "missionType", "startTrigger")  # install: all 544 official

LANG_FILE = re.compile(r"[a-z]{2}([-_][A-Za-z]{2,4})?\.json")  # e.g. en-US.json, de_DE.json
TRANSLATION_FILE = re.compile(r"\.translations?\.json$")  # install: lua/ge/extensions/core/locales.lua

OFFICIAL_PATHS_FILE = "official_paths.json.gz"


def _strict(path: Path) -> tuple[bool, str]:
    try:
        json.loads(path.read_text(encoding="utf-8-sig"))
        return True, ""
    except Exception as exc:  # noqa: BLE001 - any parse problem is a finding
        return False, str(exc)


def _tolerant(path: Path, load_sloppy):
    try:
        return load_sloppy(path)
    except Exception:  # noqa: BLE001
        return None


def load_official_paths(ref: Path | None) -> set[str]:
    if not ref:
        return set()
    p = Path(ref) / OFFICIAL_PATHS_FILE
    if not p.exists():
        return set()
    try:
        return set(json.loads(gzip.decompress(p.read_bytes()).decode("utf-8")))
    except Exception:  # noqa: BLE001
        return set()


def check_packing(work_root: Path, top_entries: list[str], errors: list[str], warnings: list[str]) -> None:
    if not any(d in top_entries for d in GAME_ROOTS):
        dirs = [e for e in top_entries if (work_root / e).is_dir()]
        if len(dirs) == 1 and any((work_root / dirs[0] / g).is_dir() for g in GAME_ROOTS):
            errors.append(f"[PACKING] Wrapper folder '{dirs[0]}/' at the zip root. Zip the folders inside it "
                          f"(e.g. vehicles/, ui/) so they are the first thing in the archive.")
        return
    for e in top_entries:
        p = work_root / e
        if p.is_file() and e.lower() in README_NAMES:
            warnings.append(f"[PACKING] Readme at the archive root: {e}. The Modding Guidelines ask for no readme files "
                            f"in repository mods; put the text in the listing overview instead.")
        elif p.is_file() and e.lower() in LICENSE_NAMES:
            warnings.append(f"[PACKING] Licence file at the archive root: {e}. Whether the repository allows it is not "
                            f"documented (the guidelines ban readmes and unused files); consider the listing text instead.")
        elif p.is_file() and e.lower() not in ALLOWED_ROOT_FILES:
            warnings.append(f"[PACKING] Loose file at the archive root: {e}. Files belong inside a game folder "
                            f"such as vehicles/<name>/.")
        elif p.is_dir() and e not in GAME_ROOTS and e.lower() in {g.lower() for g in GAME_ROOTS}:
            warnings.append(f"[PACKING] Top folder '{e}' differs in case from the game folder name; "
                            f"use the exact name.")


def check_hud_apps(work_root: Path, load_sloppy, errors: list[str], warnings: list[str]) -> None:
    apps = work_root / "ui" / "modules" / "apps"
    if not apps.is_dir():
        return
    for app_dir in sorted(p for p in apps.iterdir() if p.is_dir()):
        tag = f"[HUD APP {app_dir.name}]"
        aj = app_dir / "app.json"
        if not aj.exists():
            warnings.append(f"{tag} No app.json; the app will not be listed.")
            continue
        ok, msg = _strict(aj)
        data = json.loads(aj.read_text(encoding="utf-8-sig")) if ok else _tolerant(aj, load_sloppy)
        if not isinstance(data, dict):
            errors.append(f"{tag} app.json is not a JSON object ({msg or 'wrong type'}).")
            continue
        if not ok:
            warnings.append(f"{tag} app.json is not strict JSON ({msg}). Every official app.json is strict JSON.")
        missing = [k for k in APP_KEYS if k not in data]
        if missing:
            warnings.append(f"{tag} app.json lacks {', '.join(missing)} (present in every official app on 0.40.6).")
        cat = data.get("category")
        if isinstance(cat, str) and cat not in APP_CATEGORIES:
            warnings.append(f"{tag} category '{cat}' is not one the official apps use "
                            f"({', '.join(sorted(APP_CATEGORIES))}).")
        files = {f.name for f in app_dir.iterdir() if f.is_file()}
        # Official apps with "vue": true may keep their component elsewhere (9 on 0.40.6 have no app.vue).
        if data.get("vue") is not True and not files & {"app.vue", "app.js"}:
            warnings.append(f"{tag} No app.vue or app.js next to app.json.")
        if "app.png" not in files:
            warnings.append(f"{tag} No app.png preview image (105 of 108 official apps ship one).")


def check_vue_mods(work_root: Path, warnings: list[str]) -> None:
    root = work_root / "ui" / "ui-vue" / "mods"
    if not root.is_dir():
        return
    for vue in sorted(root.rglob("*.vue")):
        text = re.sub(r"<!--.*?-->", "", vue.read_text(encoding="utf-8", errors="replace"), flags=re.S)
        rel = vue.relative_to(work_root).as_posix()
        setup_blocks = re.findall(r"<script[^>]*\bsetup\b[^>]*>(.*?)</script>", text, re.S)
        if any("modInfo" in b for b in setup_blocks):
            warnings.append(f"[VUE MOD] {rel}: modInfo is inside <script setup>; it must be in a plain <script> block.")
        for block in re.findall(r"uiSlots\s*:\s*\[(.*?)\]", text, re.S):
            for slot in re.findall(r"[\"']([^\"']+)[\"']", block):
                if slot not in VUE_SLOTS_0406:
                    warnings.append(f"[VUE MOD] {rel}: UI slot '{slot}' does not exist on 0.40.6.0 "
                                    f"(known: {', '.join(sorted(VUE_SLOTS_0406))}). Check slots.js in your install.")


def check_levels(work_root: Path, load_sloppy, errors: list[str], warnings: list[str]) -> None:
    base = work_root / "levels"
    if not base.is_dir():
        return
    for lvl in sorted(p for p in base.iterdir() if p.is_dir()):
        info = lvl / "info.json"
        if not info.exists():
            warnings.append(f"[LEVEL {lvl.name}] No info.json; the level will lack a title and preview in the menu.")
            continue
        data = _tolerant(info, load_sloppy)
        if not isinstance(data, dict):
            errors.append(f"[LEVEL {lvl.name}] info.json does not parse to a JSON object.")
            continue
        missing = [k for k in LEVEL_INFO_KEYS if k not in data]
        if missing:
            warnings.append(f"[LEVEL {lvl.name}] info.json lacks {', '.join(missing)} (in all 21 official levels).")
        previews = data.get("previews")
        if isinstance(previews, list):
            for pv in previews:
                if isinstance(pv, str) and not (lvl / pv).exists() and not (work_root / pv.lstrip("/")).exists():
                    warnings.append(f"[LEVEL {lvl.name}] Preview image '{pv}' listed in info.json was not found.")


def check_missions(work_root: Path, load_sloppy, errors: list[str], warnings: list[str]) -> None:
    base = work_root / "gameplay" / "missions"
    if not base.is_dir():
        return
    for info in sorted(base.rglob("info.json")):
        rel = info.relative_to(base).parts
        tag = f"[MISSION {'/'.join(rel[:-1])}]"
        if len(rel) != 4:
            warnings.append(f"{tag} info.json should sit at gameplay/missions/<level>/<type>/<id>/info.json "
                            f"(every official mission does).")
        data = _tolerant(info, load_sloppy)
        if not isinstance(data, dict):
            errors.append(f"{tag} info.json does not parse to a JSON object.")
            continue
        missing = [k for k in MISSION_KEYS if k not in data]
        if missing:
            warnings.append(f"{tag} info.json lacks {', '.join(missing)} (present in all 544 official missions).")


def check_translations(work_root: Path, warnings: list[str]) -> None:
    loc = work_root / "locales"
    if not loc.is_dir():
        return
    for f in sorted(loc.glob("*.json")):
        if LANG_FILE.fullmatch(f.name):
            warnings.append(f"[LOCALE] locales/{f.name} looks like a pre-0.39 language file. Since 0.39 mods add "
                            f"locales/translations/<lang>/<yourmod>.translation.json instead.")
    tdir = loc / "translations"
    if tdir.is_dir():
        langs = {d.name: {f.name for f in d.glob('*.json')} for d in tdir.iterdir() if d.is_dir()}
        for lang, names in langs.items():
            for n in sorted(names):
                if not TRANSLATION_FILE.search(n.lower()) and n != f"{lang}.json":
                    warnings.append(f"[LOCALE] {lang}/{n} will not be loaded: the game only reads files ending in "
                                    f".translation.json or .translations.json (core/locales.lua).")
        en = langs.get("en-US", set())
        if langs and not en:
            warnings.append("[LOCALE] No locales/translations/en-US/ file; English is the fallback language.")
        for lang, names in langs.items():
            for n in sorted(names - en):
                warnings.append(f"[LOCALE] {lang}/{n} has no matching en-US/{n}.")


def check_strict_ui_json(work_root: Path, warnings: list[str]) -> None:
    for sub in ("ui", "gameplay"):
        base = work_root / sub
        if not base.is_dir():
            continue
        for f in sorted(base.rglob("*.json")):
            if f.name == "app.json" or f.name.endswith(".flow.json"):
                continue
            ok, msg = _strict(f)
            if not ok:
                warnings.append(f"[JSON] {f.relative_to(work_root).as_posix()} is not strict JSON ({msg}). "
                                f"Official files in ui/ and gameplay/ are strict JSON.")


def check_overwrites(work_root: Path, official: set[str], warnings: list[str]) -> None:
    if not official:
        return
    hits = []
    for f in work_root.rglob("*"):
        if f.is_file():
            rel = f.relative_to(work_root).as_posix().lower()
            if rel in official:
                hits.append(rel)
    for rel in sorted(hits)[:20]:
        warnings.append(f"[OVERWRITE] {rel} has the same path as a game file and replaces it for every player. "
                        f"Use your own file name unless replacing it is the point of the mod.")
    if len(hits) > 20:
        warnings.append(f"[OVERWRITE] ... and {len(hits) - 20} more files that replace game files.")


def check_modscripts(work_root: Path, warnings: list[str]) -> None:
    """install 0.40.6.0, core/modmanager.lua: extensions.load in a modScript without a prior
    setExtensionUnloadMode(name, "manual") logs a warning."""
    base = work_root / "scripts"
    if not base.is_dir():
        return
    for ms in sorted(base.rglob("modScript.lua")):
        text = re.sub(r"--[^\n]*", "", ms.read_text(encoding="utf-8", errors="replace"))
        manual = set(re.findall(r"setExtensionUnloadMode\(\s*[\"']([^\"']+)[\"']\s*,\s*[\"']manual[\"']", text))
        for name in re.findall(r"extensions\.load\(\s*[\"']([^\"']+)[\"']", text):
            if name not in manual:
                warnings.append(f"[MODSCRIPT] {ms.relative_to(work_root).as_posix()}: call "
                                f"setExtensionUnloadMode(\"{name}\", \"manual\") before extensions.load; "
                                f"otherwise the game logs a warning.")


def run_all(work_root: Path, top_entries: list[str], official: set[str], load_sloppy,
            errors: list[str], warnings: list[str]) -> None:
    """official: lower-case paths of the game's own files (load_official_paths); empty turns the overwrite check off."""
    check_packing(work_root, top_entries, errors, warnings)
    check_hud_apps(work_root, load_sloppy, errors, warnings)
    check_vue_mods(work_root, warnings)
    check_levels(work_root, load_sloppy, errors, warnings)
    check_missions(work_root, load_sloppy, errors, warnings)
    check_translations(work_root, warnings)
    check_modscripts(work_root, warnings)
    check_strict_ui_json(work_root, warnings)
    check_overwrites(work_root, official, warnings)
