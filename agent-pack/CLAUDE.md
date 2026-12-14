# Claude Code instructions for BeamNG.drive modding

Read and strictly follow `@AGENTS.md` before modifying any `.jbeam`, `main.materials.json`, `.lua`, `.pc`, `items.level.json`, `map.json` or `.forest4.json` file.

## Local grounding rule
If a `_ref/` directory exists in this workspace (built by `python scripts/beamgraph.py extract`; the older `scripts/build_refs.py` writes extra reference indexes into the same folder), check `_ref/` before inventing any `lua/vehicle/` function name, powertrain device type, groundmodel key or vanilla `slots2` light bulb name.
