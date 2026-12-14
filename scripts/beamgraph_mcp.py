#!/usr/bin/env python3
"""
BeamGraph MCP server — exposes the local vehicle and level index (`_ref/`, built by `beamgraph.py extract`)
to MCP clients such as Claude Code or Cursor over stdio. Standard library only.

It never touches the game folder and writes no mod files: every tool reads the index. (`beamgraph.py scaffold`
writes files, so it stays a CLI command.) Build the index first:
    python scripts/beamgraph.py extract

Register it (see agent-pack/mcp-config.example.json):
    {"mcpServers": {"beamgraph": {"command": "python", "args": ["/ABS/PATH/BeamGraph/scripts/beamgraph_mcp.py"]}}}

Optional: --ref <index folder> (default: <vault>/_ref)
"""

from __future__ import annotations

import contextlib
import io
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import beamgraph  # noqa: E402

PROTOCOL_FALLBACK = "2024-11-05"
SERVER_INFO = {"name": "beamgraph", "version": beamgraph.TOOL_VERSION}
MAX_CHARS = 60000

_MODEL = {"type": "string", "description": "Vehicle folder name under vehicles/ (see list_vehicles), e.g. 'covet'"}
_CONFIG = {"type": "string", "description": "Config (.pc) name without extension; omit for the vehicle's default config"}

TOOLS = [
    {"name": "index_status",
     "description": "Whether the local BeamNG.drive index exists, which game version it was built from, and how many "
                    "vehicles it holds. Call this first; if the index is missing, ask the user to run "
                    "`python scripts/beamgraph.py extract`.",
     "inputSchema": {"type": "object", "properties": {}}},
    {"name": "list_vehicles",
     "description": "List every indexed vehicle with brand, name, part count, config count and default config.",
     "inputSchema": {"type": "object", "properties": {}}},
    {"name": "vehicle_summary",
     "description": "Overview of one vehicle for one config: node/beam totals, controllers, wheels, game-measured "
                    "stats, powertrain tree, energy storage and the top of the slot tree, with source files.",
     "inputSchema": {"type": "object", "properties": {"model": _MODEL, "config": _CONFIG}, "required": ["model"]}},
    {"name": "slot_tree",
     "description": "Full resolved slot tree of a vehicle config: which part sits in which slot, with node and beam "
                    "counts per part.",
     "inputSchema": {"type": "object", "properties": {"model": _MODEL, "config": _CONFIG}, "required": ["model"]}},
    {"name": "powertrain",
     "description": "Powertrain device tree of a vehicle config with parameters (gear ratios, differential settings, "
                    "torque curve summary, connected wheels) and the JBeam file each device is defined in. "
                    "Set verbose=true for every parameter.",
     "inputSchema": {"type": "object", "properties": {"model": _MODEL, "config": _CONFIG,
                                                      "verbose": {"type": "boolean"}}, "required": ["model"]}},
    {"name": "list_parts",
     "description": "All JBeam parts in a vehicle's folder with slotType, node/beam counts and source file.",
     "inputSchema": {"type": "object", "properties": {"model": _MODEL}, "required": ["model"]}},
    {"name": "get_part",
     "description": "One part in detail (slots it offers, variables, powertrain rows, device sections, source file). "
                    "Also finds parts from vehicles/common.",
     "inputSchema": {"type": "object", "properties": {"model": _MODEL, "part": {"type": "string"}},
                     "required": ["model", "part"]}},
    {"name": "list_configs",
     "description": "All configs (.pc) of a vehicle with their in-game configuration name, power, torque and weight.",
     "inputSchema": {"type": "object", "properties": {"model": _MODEL}, "required": ["model"]}},
    {"name": "find",
     "description": "Search all indexed vehicles. slot_type: parts that fit or offer a slot type. section: parts that "
                    "use a JBeam section (e.g. 'turbocharger', 'triggers2'). part: part names containing a string.",
     "inputSchema": {"type": "object", "properties": {"slot_type": {"type": "string"}, "section": {"type": "string"},
                                                      "part": {"type": "string"},
                                                      "limit": {"type": "integer", "default": 40}}}},
    {"name": "list_meshes",
     "description": "Mesh names defined by the .dae files of a vehicle folder (use model 'common' for meshes shared "
                    "between vehicles), to check a flexbody or prop mesh name. Says when names are unknown because "
                    "a file ships only as a .cdae cache. filter: only names containing this text.",
     "inputSchema": {"type": "object", "properties": {"model": _MODEL, "filter": {"type": "string"},
                                                      "limit": {"type": "integer", "default": 200}},
                     "required": ["model"]}},
    {"name": "level_stats",
     "description": "Counts measured from the official levels: object classes in items.level.json, whether every "
                    "line is one JSON object, objects per level and info.json keys. Give class (e.g. 'TSStatic') "
                    "for the fields that class uses and the levels it occurs in. Counts and names only.",
     "inputSchema": {"type": "object", "properties": {"class": {"type": "string"}}}},
    {"name": "list_nodes",
     "description": "Node ids of a vehicle with position (metres; +X left, +Y backward, +Z up), defining part, node "
                    "groups and whether that part is fitted in the config. Use it to find nodes to attach an add-on "
                    "part to. near: 'x,y,z' lists nodes within radius (default 0.3 m), nearest first. part: only "
                    "nodes of that part. group: only that node group. filter: only ids containing this text.",
     "inputSchema": {"type": "object", "properties": {"model": _MODEL, "config": _CONFIG, "part": {"type": "string"},
                                                      "near": {"type": "string"}, "radius": {"type": "number"},
                                                      "group": {"type": "string"}, "filter": {"type": "string"},
                                                      "limit": {"type": "integer", "default": 100}},
                     "required": ["model"]}},
    {"name": "list_electrics",
     "description": "Electrics value names (electrics.values.<name>) that the game's vehicle Lua sets or reads and "
                    "that official JBeam names, with the number of Lua files that assign each. Use it to check a "
                    "props func, glowMap or hydro input name. Names only; a value can also be created at run time. "
                    "filter: only names containing this text.",
     "inputSchema": {"type": "object", "properties": {"filter": {"type": "string"},
                                                      "limit": {"type": "integer", "default": 200}}}},
    {"name": "verify_rules",
     "description": "Test BeamGraph's own hard rules against statistics measured from the indexed official content. "
                    "Use when a rule in AGENTS.md seems to conflict with what the game files show.",
     "inputSchema": {"type": "object", "properties": {}}},
]


def _run_cli(ref: str, argv: list[str]) -> tuple[str, bool]:
    buf = io.StringIO()
    try:
        with contextlib.redirect_stdout(buf):
            beamgraph.main(["--ref", ref] + argv)
        return buf.getvalue(), False
    except SystemExit as e:
        msg = buf.getvalue() + (str(e.code) if isinstance(e.code, str) else "")
        return msg or "command failed", not (e.code in (0, None))
    except Exception as e:  # never crash the server on a bad index or argument
        return f"{type(e).__name__}: {e}", True


def call_tool(ref: str, name: str, args: dict) -> tuple[str, bool]:
    cfg = ["--config", args["config"]] if args.get("config") else []
    if name == "index_status":
        mf = Path(ref) / "manifest.json"
        if not mf.exists():
            return ("No index found. Ask the user to run `python scripts/beamgraph.py extract` "
                    "(add --game \"<path to BeamNG.drive>\" if auto-detection fails). The game folder is read-only."), False
        m = json.loads(mf.read_text(encoding="utf-8"))
        return json.dumps({k: m.get(k) for k in ("game_version", "game_version_source", "extracted_at", "include_mods",
                                                  "archives")} | {"vehicles": len(m.get("vehicles", [])),
                                                                  "parse_errors": len(m.get("parse_errors", []))}, indent=1), False
    if name == "list_vehicles":
        return _run_cli(ref, ["query", "list"])
    if name == "vehicle_summary":
        return _run_cli(ref, ["query", args["model"], "summary"] + cfg)
    if name == "slot_tree":
        return _run_cli(ref, ["query", args["model"], "slots"] + cfg)
    if name == "powertrain":
        return _run_cli(ref, ["query", args["model"], "powertrain"] + cfg + (["--verbose"] if args.get("verbose") else []))
    if name == "list_parts":
        return _run_cli(ref, ["query", args["model"], "parts"])
    if name == "get_part":
        return _run_cli(ref, ["query", args["model"], "part", args["part"]])
    if name == "list_configs":
        return _run_cli(ref, ["query", args["model"], "configs"])
    if name == "find":
        argv = ["query", "find", "--limit", str(int(args.get("limit") or 40))]
        for key, flag in (("slot_type", "--slot-type"), ("section", "--section"), ("part", "--part")):
            if args.get(key):
                argv += [flag, str(args[key])]
        if len(argv) == 4:
            return "Give at least one of slot_type, section or part.", True
        return _run_cli(ref, argv)
    if name == "list_meshes":
        return _run_cli(ref, ["query", args["model"], "meshes"] + ([str(args["filter"])] if args.get("filter") else [])
                        + ["--limit", str(int(args.get("limit") or 200))])
    if name == "level_stats":
        if args.get("class"):
            return _run_cli(ref, ["query", "find", "--class", str(args["class"])])
        return _run_cli(ref, ["query", "levels"])
    if name == "list_nodes":
        argv = ["query", args["model"], "nodes"] + ([str(args["filter"])] if args.get("filter") else []) + cfg
        for key, flag in (("part", "--part"), ("near", "--near"), ("radius", "--radius"), ("group", "--group")):
            if args.get(key) is not None and args.get(key) != "":
                argv.append(f"{flag}={args[key]}")
        return _run_cli(ref, argv + ["--limit", str(int(args.get("limit") or 100))])
    if name == "list_electrics":
        return _run_cli(ref, ["query", "electrics"] + ([str(args["filter"])] if args.get("filter") else [])
                        + ["--limit", str(int(args.get("limit") or 200))])
    if name == "verify_rules":
        return _run_cli(ref, ["verify-rules"])
    return f"Unknown tool: {name}", True


def handle(ref: str, msg: dict) -> dict | None:
    mid, method, params = msg.get("id"), msg.get("method"), msg.get("params") or {}
    if method == "initialize":
        return {"jsonrpc": "2.0", "id": mid, "result": {
            "protocolVersion": params.get("protocolVersion") or PROTOCOL_FALLBACK,
            "capabilities": {"tools": {}}, "serverInfo": SERVER_INFO,
            "instructions": "Local index of the user's own BeamNG.drive install. Call index_status first. Values come "
                            "with their source file; cite it. Never write to the game folder."}}
    if method == "ping":
        return {"jsonrpc": "2.0", "id": mid, "result": {}}
    if method == "tools/list":
        return {"jsonrpc": "2.0", "id": mid, "result": {"tools": TOOLS}}
    if method == "tools/call":
        name, args = params.get("name"), params.get("arguments") or {}
        try:
            text, is_error = call_tool(ref, name, args)
        except KeyError as e:
            text, is_error = f"Missing argument: {e}", True
        if len(text) > MAX_CHARS:
            text = text[:MAX_CHARS] + "\n… output truncated; narrow the query."
        return {"jsonrpc": "2.0", "id": mid, "result": {"content": [{"type": "text", "text": text}], "isError": is_error}}
    if mid is None:  # notification (e.g. notifications/initialized): no reply
        return None
    return {"jsonrpc": "2.0", "id": mid, "error": {"code": -32601, "message": f"Method not found: {method}"}}


def main() -> None:
    ref = str(beamgraph.DEFAULT_REF)
    if "--ref" in sys.argv:
        ref = sys.argv[sys.argv.index("--ref") + 1]
    for line in sys.stdin:
        line = line.strip()
        if not line:
            continue
        try:
            msg = json.loads(line)
        except ValueError:
            reply = {"jsonrpc": "2.0", "id": None, "error": {"code": -32700, "message": "Parse error"}}
        else:
            reply = handle(ref, msg) if isinstance(msg, dict) else None
        if reply is not None:
            sys.stdout.write(json.dumps(reply) + "\n")
            sys.stdout.flush()


if __name__ == "__main__":
    main()
