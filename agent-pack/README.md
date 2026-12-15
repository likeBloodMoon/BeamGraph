# BeamGraph Agent Pack

Rules, skills and MCP configuration for AI coding agents (Claude Code, Cursor, OpenAI Codex, GitHub Copilot) that work on BeamNG.drive mods. They keep agents from inventing BeamNG.drive syntax and getting normals, textures and level JSON wrong.

## Option 1: copy the files into your project
Keep the BeamGraph checkout on disk: the scripts, the notes and the `_ref/` index stay there and are not copied. Then copy these into the root of your BeamNG mod repo:
- `AGENTS.md`, the rulebook read by Cursor, Codex, Copilot and Claude Code.
- `CLAUDE.md` for Claude Code users. Its bare `@AGENTS.md` line (outside backticks) imports the rulebook (Claude Code reads `AGENTS.md` by itself only when there is no `CLAUDE.md`).
- `.cursor/rules/*.mdc`: `beamng-core.mdc` always applies. The others are glob-scoped and load only for matching files (`.jbeam`, `*.materials.json` and `*.sktemplate.json`, Lua files under `lua/`, and level files such as `items.level.json`, `map.json` and `*.forest4.json`), so they do not use context tokens otherwise.
- `skills/*`, portable `SKILL.md` playbooks: add a config, add a bolt-on part, build a HUD app, write a Lua extension, start a level from a heightmap, repair a mod after an update, prepare a release, plus the older focused ones. Claude Code finds them only in `.claude/skills/<name>/SKILL.md`, so copy each skill folder there. For other agents, put them where that tool looks for skills, or point to them from `AGENTS.md`.

The rules and skills write commands as `python scripts/...` and note paths as `07 - Golden Starters/...`, relative to the BeamGraph checkout. Tell your agent where the checkout is; it then runs `python "<BeamGraph>/scripts/lint_mod.py" <mod>` from your mod repo (rule `BG-INSTALL-007`).

## Option 2: connect through MCP
Attach the `BeamGraph` vault once to Claude Code or Cursor through an Obsidian MCP server. Your agent can then search any note from every mod project on your machine without copying files. The repo's own MCP server, `scripts/beamgraph_mcp.py`, adds tools over the local `_ref/` index (vehicles, slot trees, powertrain, parts, rule checks). `mcp-config.example.json` shows both. Save it as `.mcp.json` in your project root for Claude Code (or add the servers with `claude mcp add`), or as `.cursor/mcp.json` for Cursor, and replace the placeholder paths. On macOS and Linux, use `python3` where the example says `python`. The example pins `@bitbonsai/mcpvault` to a fixed version so a new release cannot change what runs; update the pin on purpose.

## Option 3: ground your agent on your local BeamNG install
Run `python scripts/beamgraph.py extract` from the `BeamGraph` root to build the `_ref/` index from your installed game version. The older `python scripts/build_refs.py` writes extra reference indexes into the same folder: the exact `lua/vehicle/` functions, powertrain devices, `groundmodels.json` keys and `slots2` bulb names.
