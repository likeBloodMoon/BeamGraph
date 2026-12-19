#!/usr/bin/env python3
"""Build the note "Why Is It Broken? (Log Messages)" from sources/log-messages/<game version>.json.

The JSON is written by scripts/collect_log_messages.py, which loads the broken mods in eval/faults/ in the
game and records what the log said. This script only formats it and adds the fix for each mistake.

    python scripts/build_log_lookup.py [--check]

MIT licence.
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "sources" / "log-messages"
NOTE = ROOT / "06 - Repair, Migration & Troubleshooting" / "Why Is It Broken (Log Messages).md"

FIX = {
    "v00": "Nothing to fix. This is the control: a correct part, to show which lines a clean spawn has.",
    "v01": "Nothing to fix: JBeam allows a missing comma between two rows, and the part loads. A missing bracket is a real error; see the section on a missing closing bracket.",
    "v02": "Rename the node in the beam row to one that exists. List the car's nodes with `beamgraph.py query <model> nodes` or the node overlay (`Ctrl+B`).",
    "v03": "The flexbody's mesh name must match an object name inside one of the vehicle's `.dae` files, letter for letter. Check the name in Blender or with `beamgraph.py query <model> meshes`.",
    "v04": "Use a `slotType` the car offers. `beamgraph.py query <model> slots` lists them.",
    "v05": "Correct the part name in the `.pc` file, or make sure the mod that defines that part is installed.",
    "v06": "Give every node in your part a name with your own prefix. Node names are shared across all parts of a vehicle.",
    "v07": "A `.pc` file is strict JSON: no comments and no trailing commas. Check it with any JSON validator.",
    "v08": "Put the controller in `vehicles/<model>/lua/controller/<name>.lua` and write `<name>` without `.lua` in the part's `controller` row. The log lists every place the game looked.",
    "v09": "Read the Lua error line: it names the file and line number. Fix the error and reload with `Ctrl+R`.",
    "v10": "Remove the beam, or point one end at a different node.",
    "v11": "Move one of the two nodes. A beam needs a length above zero.",
    "v13": "Run `lint_mod.py` or open the file in an editor that shows JSON errors, and close the bracket the message points to.",
    "g01": "The extension file has a Lua syntax error. An editor with Lua support marks it. Fix it and reload Lua with `Ctrl+L`.",
    "g02": "The name in `extensions.load` must match the file path under `lua/ge/extensions/`, with `_` in place of `/`.",
    "g03": "Call `setExtensionUnloadMode(\"<name>\", \"manual\")` before `extensions.load(\"<name>\")` in `modScript.lua`, or the extension may be unloaded again.",
    "g04": "Read the error and stack trace, fix the code in the named function and reload Lua with `Ctrl+L`.",
    "u01": "`app.json` is strict JSON. Check it with a JSON validator.",
    "u02": "Translation files must end in `.translation.json` and sit in `locales/`. See [[Translations & Locales for Mods]].",
    "u03": "Translation files are strict JSON. Check it with a JSON validator.",
    "l01": "A level's `info.json` is strict JSON. Check it with a JSON validator.",
    "p01": "A config's `info_<name>.json` is strict JSON. Check it with a JSON validator.",
}


S_START, S_END = "<!-- beamgraph:status:start -->", "<!-- beamgraph:status:end -->"


def strip_status(t: str) -> str:
    if S_START in t and S_END in t:
        a, b = t.index(S_START), t.index(S_END) + len(S_END)
        t = t[:a].rstrip("\n") + "\n" + t[b:]
        t = t.replace("\n\n\n", "\n\n")
    return t


DUMP = re.compile(r"^\s*([{}]|[\w\[\]\"'() ]+ = .*)$")
MAX_LINES = 8


def shown(messages):
    """Drop the table dumps that follow some errors, keep the first lines of the rest."""
    keep = [m for m in messages if not DUMP.match(m["message"])]
    return keep[:MAX_LINES], len(messages) - len(keep[:MAX_LINES])


def outcome_text(o: dict) -> str:
    if not o:
        return ""
    if not o.get("config_loaded"):
        return "The config did not load; the game spawned something else."
    if o.get("part_active"):
        return f"The config loaded and the part was fitted ({o.get('nodes')} nodes)."
    return f"The config loaded but the part was not fitted ({o.get('nodes')} nodes)."


def render(data: dict) -> str:
    gv = data["game_version"]
    out = ["---", "type: troubleshooting", "system: core", 'file: "sources/log-messages/' + gv + '.json"',
           "connects_from:", '  - "[[Console Error & Symptom Index]]"', "connects_to:",
           '  - "[[In-Game Test Harness (ingame_test.py)]]"', '  - "[[Lua Debugging, Logs & Reloading]]"',
           '  - "[[User Folder, Mods Manager & Troubleshooting]]"', "---", "",
           "# Why is it broken? (log messages)", "",
           f"Each section below is one common mistake. A mod with exactly that mistake was loaded in BeamNG.drive {gv}, "
           "and the lines are what the game wrote to `beamng.log` in the user folder. Search this page for a phrase from your own log.",
           "",
           "Paths are shortened to `<user folder>`. Lines that a clean start without mods also has are left out. "
           "When a mistake produced no line at all, the section says so: some mistakes fail without a word, and those are the ones to check by hand.",
           "",
           "This page is generated by `scripts/build_log_lookup.py` from `sources/log-messages/" + gv + ".json`. "
           "`scripts/collect_log_messages.py` re-records it on a new game version.", ""]
    for r in data["records"]:
        out += [f"## {r['title']}", ""]
        o = outcome_text(r.get("outcome") or {})
        if r["messages"]:
            if o:
                out += [o, ""]
            msgs, hidden = shown(r["messages"])
            hidden += r.get("dump_lines", 0)
            out += ["```"]
            for m in msgs:
                out.append(f"{m['level']}|{m['source']}| {m['message']}")
            out += ["```", ""]
            if hidden:
                out += [f"The log has {hidden} more lines for this mistake (a dump of the Lua data involved, or more search paths).", ""]
        else:
            out += [("No error or warning in the log. " + o).strip(), ""]
        fix = FIX.get(r["id"])
        if fix:
            out += ["Fix: " + fix, ""]
    return "\n".join(out).rstrip() + "\n"


def main() -> int:
    files = sorted(SRC.glob("*.json"))
    if not files:
        print("[SKIP] no sources/log-messages/*.json")
        return 0
    data = json.loads(files[-1].read_text(encoding="utf-8"))
    text = render(data)
    if "--check" in sys.argv:
        cur = strip_status(NOTE.read_text(encoding="utf-8")) if NOTE.exists() else ""
        if cur != text:
            print("[FAIL] log lookup note is out of date; run scripts/build_log_lookup.py")
            return 1
        print("[OK] log lookup note up to date")
        return 0
    if NOTE.exists():
        old = NOTE.read_text(encoding="utf-8")
        if S_START in old and S_END in old:  # keep the status box that build_sources.py adds after the title
            box = old[old.index(S_START):old.index(S_END) + len(S_END)]
            h1 = text.index("\n", text.index("\n# ")+1) + 1
            text = text[:h1] + "\n" + box + "\n" + text[h1:]
    NOTE.write_text(text, encoding="utf-8", newline="\n")
    print(f"[OK] {len(data['records'])} mistakes -> {NOTE.relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
