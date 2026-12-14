# BeamGraph Agent Pack

Rules, skills and MCP configuration for AI coding agents (Claude Code, Cursor, OpenAI Codex, GitHub Copilot) that work on BeamNG.drive mods. They keep agents from inventing BeamNG.drive syntax and getting normals, textures and level JSON wrong.

## Option 1: copy the files into your project
Copy these into the root of your BeamNG mod repo:
- `AGENTS.md`, the rulebook read by Cursor, Codex, Copilot and Claude Code.
- `CLAUDE.md` for Claude Code users. It imports `@AGENTS.md`.
- `.cursor/rules/*.mdc`: `beamng-core.mdc` always applies. The others are glob-scoped and load only for matching files (`.jbeam`, `*.materials.json` and `*.sktemplate.json`, Lua files under `lua/`, and level files such as `items.level.json`, `map.json` and `*.forest4.json`), so they do not use context tokens otherwise.
- `skills/`, portable `SKILL.md` playbooks: add a config, add a bolt-on part, build a HUD app, write a Lua extension, start a level from a heightmap, repair a mod after an update, prepare a release, plus the older focused ones.

## Option 2: connect through MCP
Attach the `BeamGraph` vault once to Claude Code or Cursor through an Obsidian MCP server. Your agent can then search any note from every mod project on your machine without copying files. The repo's own MCP server, `scripts/beamgraph_mcp.py`, adds tools over the local `_ref/` index (vehicles, slot trees, powertrain, parts, rule checks). `mcp-config.example.json` shows both.

## Option 3: ground your agent on your local BeamNG install
Run `python scripts/beamgraph.py extract` from the `BeamGraph` root to build the `_ref/` index from your installed game version. The older `python scripts/build_refs.py` writes extra reference indexes into the same folder: the exact `lua/vehicle/` functions, powertrain devices, `groundmodels.json` keys and `slots2` bulb names.
