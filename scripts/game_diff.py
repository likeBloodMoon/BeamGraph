#!/usr/bin/env python3
"""What changed for modders between two BeamNG.drive versions.

A snapshot is a small summary of a local index (`_ref/`): vehicle, part, slot type, config, controller,
electrics, JBeam section and level class names, with counts. It is built from your own install and stays in
`_ref/snapshots/` (gitignored), like the rest of the index.

    python scripts/beamgraph.py snapshot              # writes _ref/snapshots/<game version>.json.gz
    python scripts/beamgraph.py diff OLD NEW [--json] # OLD and NEW: snapshot files or index folders

MIT licence.
"""
from __future__ import annotations

import gzip
import json
from collections import Counter
from pathlib import Path


def _read(p: Path):
    op = gzip.open if p.suffix == ".gz" else open
    with op(p, "rt", encoding="utf-8") as f:
        return json.load(f)


def _int(x) -> int:
    try:
        return int(float(x))
    except (TypeError, ValueError):
        return 0


def snapshot(ref: Path) -> dict:
    """Summarise an index folder. Names and counts only."""
    ref = Path(ref)
    manifest = _read(ref / "manifest.json")
    vehicles = {}
    sections = Counter()
    for f in sorted((ref / "vehicles").glob("*.json")):
        d = _read(f)
        if d.get("origin", "vanilla") != "vanilla":
            continue
        parts = {}
        for name, p in (d.get("parts") or {}).items():
            secs = p.get("sections") or {}
            if isinstance(secs, str):  # never expected, but keep the snapshot robust
                secs = {}
            sections.update(secs.keys())
            st = p.get("slotType")
            if isinstance(st, list):  # a part may fit several slot types
                st = sorted(str(x) for x in st)
            parts[name] = {"slotType": st, "nodes": _int(p.get("nodes")),
                           "beams": _int(p.get("beams")), "sections": sorted(secs)}
        vehicles[d["model"]] = {
            "default_config": d.get("default_config"),
            "configs": sorted((d.get("configs") or {}).keys()),
            "parts": parts,
            "slot_types": sorted({t for p in parts.values() for t in
                                  (p["slotType"] if isinstance(p["slotType"], list) else [p["slotType"]]) if t}),
        }
    snap = {"kind": "beamgraph-snapshot", "game_version": manifest.get("game_version"),
            "tool_version": manifest.get("tool_version"), "vehicles": vehicles,
            "section_parts": dict(sorted(sections.items()))}
    for name, key in (("controllers.json", "controllers"),):
        p = ref / name
        if p.exists():
            snap[key] = sorted(_read(p))
    p = ref / "electrics.json"
    if p.exists():
        snap["electrics"] = sorted(_read(p).get("names") or [])
    p = ref / "levels.json"
    if p.exists():
        lv = _read(p)
        snap["level_classes"] = lv.get("classes") or {}
        snap["level_fields"] = {c: sorted(k for k in f if not k.startswith("__")) for c, f in (lv.get("fields") or {}).items()}
    return snap


def load(arg: str | Path) -> dict:
    p = Path(arg)
    if p.is_dir():
        return snapshot(p)
    d = _read(p)
    if d.get("kind") != "beamgraph-snapshot":
        raise SystemExit(f"not a BeamGraph snapshot or index folder: {p}")
    return d


def write_snapshot(ref: Path) -> Path:
    snap = snapshot(ref)
    out = Path(ref) / "snapshots" / f"{snap['game_version'] or 'unknown'}.json.gz"
    out.parent.mkdir(parents=True, exist_ok=True)
    with gzip.open(out, "wt", encoding="utf-8") as f:
        json.dump(snap, f, separators=(",", ":"), sort_keys=True)
    return out


def _setdiff(a, b):
    a, b = set(a or []), set(b or [])
    return {"added": sorted(b - a), "removed": sorted(a - b)}


def diff(old: dict, new: dict) -> dict:
    ov, nv = old["vehicles"], new["vehicles"]
    out = {"old": old.get("game_version"), "new": new.get("game_version"),
           "vehicles": _setdiff(ov, nv), "changed_vehicles": {}}
    for m in sorted(set(ov) & set(nv)):
        a, b = ov[m], nv[m]
        ch = {}
        pd = _setdiff(a["parts"], b["parts"])
        if pd["added"] or pd["removed"]:
            ch["parts"] = pd
        moved = {n: [a["parts"][n]["slotType"], b["parts"][n]["slotType"]]
                 for n in set(a["parts"]) & set(b["parts"]) if a["parts"][n]["slotType"] != b["parts"][n]["slotType"]}
        if moved:
            ch["slot_type_changed"] = dict(sorted(moved.items()))
        resized = {n: {"nodes": [a["parts"][n]["nodes"], b["parts"][n]["nodes"]], "beams": [a["parts"][n]["beams"], b["parts"][n]["beams"]]}
                   for n in set(a["parts"]) & set(b["parts"])
                   if (a["parts"][n]["nodes"], a["parts"][n]["beams"]) != (b["parts"][n]["nodes"], b["parts"][n]["beams"])}
        if resized:
            ch["parts_resized"] = dict(sorted(resized.items()))
        sd = _setdiff(a["slot_types"], b["slot_types"])
        if sd["added"] or sd["removed"]:
            ch["slot_types"] = sd
        cd = _setdiff(a["configs"], b["configs"])
        if cd["added"] or cd["removed"]:
            ch["configs"] = cd
        if a.get("default_config") != b.get("default_config"):
            ch["default_config"] = [a.get("default_config"), b.get("default_config")]
        if ch:
            out["changed_vehicles"][m] = ch
    out["sections"] = {"added": sorted(set(new["section_parts"]) - set(old["section_parts"])),
                       "removed": sorted(set(old["section_parts"]) - set(new["section_parts"])),
                       "counts": {s: [old["section_parts"].get(s, 0), new["section_parts"].get(s, 0)]
                                  for s in sorted(set(old["section_parts"]) | set(new["section_parts"]))
                                  if old["section_parts"].get(s, 0) != new["section_parts"].get(s, 0)}}
    for key in ("controllers", "electrics"):
        if key in old and key in new:
            out[key] = _setdiff(old[key], new[key])
    if "level_classes" in old and "level_classes" in new:
        out["level_classes"] = _setdiff(old["level_classes"], new["level_classes"])
        fields = {}
        for c in set(old.get("level_fields", {})) & set(new.get("level_fields", {})):
            fd = _setdiff(old["level_fields"][c], new["level_fields"][c])
            if fd["added"] or fd["removed"]:
                fields[c] = fd
        out["level_fields"] = dict(sorted(fields.items()))
    out["totals"] = {
        "vehicles_added": len(out["vehicles"]["added"]), "vehicles_removed": len(out["vehicles"]["removed"]),
        "vehicles_changed": len(out["changed_vehicles"]),
        "parts_added": sum(len(v.get("parts", {}).get("added", [])) for v in out["changed_vehicles"].values()),
        "parts_removed": sum(len(v.get("parts", {}).get("removed", [])) for v in out["changed_vehicles"].values()),
        "parts_slot_type_changed": sum(len(v.get("slot_type_changed", {})) for v in out["changed_vehicles"].values()),
        "configs_added": sum(len(v.get("configs", {}).get("added", [])) for v in out["changed_vehicles"].values()),
        "configs_removed": sum(len(v.get("configs", {}).get("removed", [])) for v in out["changed_vehicles"].values()),
    }
    return out


def _names(xs, limit=12):
    xs = list(xs)
    s = ", ".join(xs[:limit])
    return s + (f" and {len(xs) - limit} more" if len(xs) > limit else "")


def render(d: dict) -> str:
    t = d["totals"]
    L = [f"Changes from {d['old']} to {d['new']}", ""]
    L.append(f"Vehicles: {t['vehicles_added']} added, {t['vehicles_removed']} removed, {t['vehicles_changed']} changed.")
    if d["vehicles"]["added"]:
        L.append("  added: " + _names(d["vehicles"]["added"]))
    if d["vehicles"]["removed"]:
        L.append("  removed: " + _names(d["vehicles"]["removed"]))
    L.append(f"Parts: {t['parts_added']} added, {t['parts_removed']} removed, {t['parts_slot_type_changed']} moved to another slot type.")
    L.append(f"Configs: {t['configs_added']} added, {t['configs_removed']} removed.")
    for m, ch in d["changed_vehicles"].items():
        bits = []
        if "parts" in ch:
            bits.append(f"parts +{len(ch['parts']['added'])} -{len(ch['parts']['removed'])}")
        if "slot_types" in ch:
            st = ch["slot_types"]
            if st["removed"]:
                bits.append("slot types gone: " + _names(st["removed"], 6))
            if st["added"]:
                bits.append("new slot types: " + _names(st["added"], 6))
        if "slot_type_changed" in ch:
            bits.append(f"{len(ch['slot_type_changed'])} parts moved slot type")
        if "configs" in ch:
            bits.append(f"configs +{len(ch['configs']['added'])} -{len(ch['configs']['removed'])}")
        if "default_config" in ch:
            bits.append("default config {} -> {}".format(*ch["default_config"]))
        if "parts_resized" in ch:
            bits.append(f"{len(ch['parts_resized'])} parts changed node or beam count")
        L.append(f"  {m}: " + "; ".join(bits))
    s = d["sections"]
    if s["added"] or s["removed"]:
        L.append("JBeam sections: new " + (_names(s["added"]) or "none") + "; gone " + (_names(s["removed"]) or "none"))
    for key, label in (("controllers", "Game controller files"), ("electrics", "Electrics names"),
                       ("level_classes", "Level object classes")):
        if key in d:
            L.append(f"{label}: {len(d[key]['added'])} added, {len(d[key]['removed'])} removed."
                     + (" New: " + _names(d[key]["added"]) + "." if d[key]["added"] else "")
                     + (" Gone: " + _names(d[key]["removed"]) + "." if d[key]["removed"] else ""))
    if d.get("level_fields"):
        L.append("Level object fields changed in: " + _names(d["level_fields"]))
    return "\n".join(L)
