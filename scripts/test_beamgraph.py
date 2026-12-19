#!/usr/bin/env python3
"""
BeamGraph End-to-End Automated Test & Regression Suite (v1.9.0-beta)
Verifies:
  1. Vault bundle generation (build_bundle.py) & full vault validation (validate_vault.py)
  2. Dogfood mod clean pass (examples/beamgraph_kart.zip -> 0 errors, no warning about the game's occupant part)
  3. Negative regression tests: proves lint_mod.py catches 8 distinct broken-mod failure modes
  4. Mock BeamNG install indexing (build_refs.py -> all 8 reference indexes)
  5. Linter crash resistance (malformed JSON, wrong types, null tables)
  6. beamgraph.py on a mock install (extract, query, MCP server, doctor, scaffold, add-on linting)
  7. Content checks (packing, HUD apps, Vue UI mods, levels, missions, translations, overwrites)
  8. Rulebook (scripts/test_rules.py)
  9. Index-aware linting and lint-vanilla on a mock install (mesh names, powertrain inputs, official-content mode)
 10. Electrics value names (Lua scan patterns, _ref/electrics.json, query, MCP tool, linter warnings)

Usage:
    python scripts/test_beamgraph.py
"""

import json
import os
import shutil
import subprocess
import sys
import tempfile
import zipfile
from pathlib import Path
from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
import lint_mod  # noqa: E402


def run_cmd(args: list[str]) -> subprocess.CompletedProcess:
    return subprocess.run(args, capture_output=True, text=True)


def test_vault_pipeline() -> None:
    r1 = run_cmd([sys.executable, str(ROOT / "scripts" / "build_bundle.py")])
    assert r1.returncode == 0, f"build_bundle failed: {r1.stdout} {r1.stderr}"

    # Remove bytecode created by importing lint_mod before validate_vault runs
    pycache = ROOT / "scripts" / "__pycache__"
    if pycache.exists():
        shutil.rmtree(pycache)

    r2 = run_cmd([sys.executable, str(ROOT / "scripts" / "validate_vault.py")])
    assert r2.returncode == 0, f"validate_vault failed: {r2.stdout} {r2.stderr}"
    print("[PASS] 1. Vault bundle + validate_vault.py (0 errors, 0 orphans, 0 empty files)")


def test_dogfood_mod() -> None:
    kart = ROOT / "examples" / "beamgraph_kart.zip"
    assert kart.exists(), "Missing examples/beamgraph_kart.zip"
    res = lint_mod.lint_mod(kart)
    assert len(res["errors"]) == 0, f"beamgraph_kart.zip has errors: {res['errors']}"
    assert res["metrics"]["max_cfl_stability_ratio"] < 0.85
    # occupant_generic is the game's own part: without an index it is not reported as undefined
    assert not any("occupant_generic" in w for w in res["warnings"]), res["warnings"]
    print(f"[PASS] 2. Dogfood mod lint ({res['metrics']['node_count']} nodes, {res['metrics']['beam_count']} beams, 0 errors)")


def test_linter_negative_cases() -> None:
    with tempfile.TemporaryDirectory() as td:
        base = Path(td)

        # Case A: Wrapper folder ZIP
        bad_zip = base / "wrapper.zip"
        with zipfile.ZipFile(bad_zip, "w") as zf:
            zf.writestr("my_mod_wrapper/vehicles/car/info.json", "{}")
        r = lint_mod.lint_mod(bad_zip)
        assert any("[VFS]" in e for e in r["errors"]), "Failed to catch wrapper folder ZIP"

        # Case B: Missing vehicleController + missing slotType + leaked deformationTriggerRatio + $fuel > fuelCapacity
        veh = base / "bad_veh" / "vehicles" / "badcar"
        veh.mkdir(parents=True)
        (veh / "info.json").write_text('{"Name":"Bad","Brand":"X","Type":"Car"}', encoding="utf-8")
        (veh / "main.materials.json").write_text(json.dumps({
            "mat1": {
                "name": "mat1", "mapTo": "mat1", "version": 1.5,
                "Stages": [{
                    "baseColorMap": "/vehicles/badcar/tex_b.color.png",
                    "roughnessMap": "/vehicles/badcar/tex_r.data.png",
                    "colorPaletteMap": "/vehicles/badcar/tex_p.color.png"
                }]
            }
        }), encoding="utf-8")
        Image.new("RGB", (64, 64), (128, 128, 128)).save(veh / "tex_b.color.png")
        Image.new("RGB", (64, 64), (255, 0, 0)).save(veh / "tex_p.color.png")
        # Intentionally RGB (not Grayscale!) roughness .data.png -> VRAM trap
        Image.new("RGB", (64, 64), (100, 100, 100)).save(veh / "tex_r.data.png")
        (veh / "badcar.jbeam").write_text(json.dumps({
            "badcar": {
                "slotType": "main",
                "mainTank": {"fuelCapacity": 30},
                "nodes": [["id", "posX", "posY", "posZ"], ["n1", 0, 0, 0], ["n2", 1, 0, 0]],
                "beams": [["id1:", "id2:"], {"deformationTriggerRatio": 0.05}, ["n1", "n2"]]
            },
            "bad_part_no_slottype": {}
        }), encoding="utf-8")
        (veh / "base.pc").write_text(json.dumps({
            "format": 2, "model": "badcar", "parts": {}, "vars": {"$fuel": 60}
        }), encoding="utf-8")
        (veh / "bad_plate.sktemplate.json").write_text(json.dumps({
            "name": "p", "version": 2, "type": "licenseplate",
            "format": {"30-15": {"background": "C:\\bad\\path.png"}}
        }), encoding="utf-8")

        r2 = lint_mod.lint_mod(base / "bad_veh")
        joined = "\n".join(r2["errors"])
        assert "vehicleController" in joined, "Missed missing vehicleController"
        assert any("LEAKED deformationTriggerRatio" in w for w in r2["warnings"]), "Missed leaked deformationTriggerRatio"
        assert "NOT 8-bit Grayscale" in joined, "Missed RGB .data.png VRAM trap"
        assert "missing required 'slotType'" in joined, "Missed missing slotType"
        assert any("$fuel=60 > fuelCapacity=30" in w for w in r2["warnings"]), "Missed $fuel > fuelCapacity"
        assert "must set version: 3" in joined, "Missed Skia version != 3"

        # Case C: Level array-wrapped items.level.json + 4-value MeshRoad
        lvl = base / "bad_lvl" / "levels" / "badmap" / "main"
        lvl.mkdir(parents=True)
        (lvl / "items.level.json").write_text('[{"class":"SimGroup","name":"Bad"}]', encoding="utf-8")
        r3 = lint_mod.lint_mod(base / "bad_lvl")
        assert any("wrapped in a JSON array" in e for e in r3["errors"]), "Missed array-wrapped items.level.json"

        (lvl / "items.level.json").write_text('{"class":"MeshRoad","name":"mr1","nodes":[[0,0,0,5]]}\n', encoding="utf-8")
        r4 = lint_mod.lint_mod(base / "bad_lvl")
        assert any("expected 8" in e for e in r4["errors"]), "Missed 4-value MeshRoad node"

        # Case D: level mistakes found by loading the level starter in game 0.41.0.0
        (lvl / "items.level.json").write_text('{"class":"SimGroup","name":"MissionGroup"}\n'
                                              '{"class":"SimGroup","name":"Props","__parent":"MissionGroup"}\n'
                                              '{"class":"SpawnSphere","name":"spawn_default","position":[0,0,100]}\n', encoding="utf-8")
        (lvl.parent / "forest").mkdir()
        (lvl.parent / "forest" / "pine.forest4.json").write_text('{"ctxid":0,"type":"pine","pos":[0,0,0]}\n', encoding="utf-8")
        w5 = " ".join(lint_mod.lint_mod(base / "bad_lvl")["warnings"])
        assert "'spawn_default' has no __parent" in w5 and "'MissionGroup' has no __parent" not in w5, w5
        assert "SimGroup 'Props'" in w5 and "SpawnSphere 'spawn_default' has no dataBlock" in w5, w5
        assert "forest type 'pine'" in w5, w5
        (lvl.parent / "art" / "forest").mkdir(parents=True)
        (lvl.parent / "art" / "forest" / "managedItemData.json").write_text(
            '{"pine": {"name": "pine", "class": "forestItemData", "shapeFile": "/x.dae"}}', encoding="utf-8")
        assert "forest type 'pine'" not in " ".join(lint_mod.lint_mod(base / "bad_lvl")["warnings"])

    print("[PASS] 3. Linter negative regression suite (8/8 synthetic bugs caught)")


def test_build_refs_mock() -> None:
    with tempfile.TemporaryDirectory() as mock_dir:
        m = Path(mock_dir)
        (m / "lua" / "vehicle" / "powertrain").mkdir(parents=True)
        (m / "content" / "vehicles").mkdir(parents=True)
        (m / "lua" / "vehicle" / "electrics.lua").write_text("local M = {}\nfunction M.updateGFX(dt) end\nreturn M\n", encoding="utf-8")
        (m / "lua" / "vehicle" / "powertrain" / "combustionEngine.lua").write_text("local M = {}\nfunction M.new(d) end\nreturn M\n", encoding="utf-8")
        with zipfile.ZipFile(m / "gameengine.zip", "w") as zf:
            zf.writestr("art/groundmodels.json", '{"ASPHALT": {"staticFrictionCoefficient": 0.98}} // inline')
        with zipfile.ZipFile(m / "content" / "vehicles" / "common.zip", "w") as zf:
            zf.writestr("vehicles/common/bulbs.jbeam", '{"headlightBulb_halogen_55W": {"slotType": "headlightBulb_halogen_55W", "sampleName": "I4_2_engine"}}')
            zf.writestr("vehicles/common/default.interaction.json", '{"parkingbrake_toggle": {"ctx": "vlua"}} // inline')
            zf.writestr("vehicles/common/licenseplates/demo.sktemplate.json", '{"name":"demo","version":3,"format":{"30-15":{}}}')
            zf.writestr("vehicles/common/occupant_seat.jbeam", '{"occupant_seat_FL": {"variables": {"$seatID": "FL", "$occupant_camPitch": 0}}}')

        # Write to a temporary folder: the real _ref/ may hold the user's game index
        ref_dir = m / "out_ref"
        r = subprocess.run([sys.executable, str(ROOT / "scripts" / "build_refs.py"), mock_dir], capture_output=True,
                           text=True, env={**os.environ, "BEAMGRAPH_REF_DIR": str(ref_dir)})
        assert r.returncode == 0, f"build_refs failed: {r.stdout} {r.stderr}"
        expected = [
            "00 - Local vlua Index.md",
            "00 - Local Powertrain Index.md",
            "00 - Local Groundmodels Index.md",
            "00 - Local Common Bulbs Index.md",
            "00 - Local Common Interactions Index.md",
            "00 - Local Audio Samples Index.md",
            "00 - Local Skia Plates Index.md",
            "00 - Local Occupant Variables Index.md",
        ]
        for fname in expected:
            assert (ref_dir / fname).exists(), f"Missing generated ref index: {fname}"

    print("[PASS] 4. build_refs.py mock install test (8/8 local reference indexes verified)")




def _tree_hash(root: Path) -> str:
    import hashlib
    h = hashlib.sha256()
    for f in sorted(p for p in root.rglob("*") if p.is_file()):
        h.update(f.relative_to(root).as_posix().encode())
        h.update(f.read_bytes())
    return h.hexdigest()


def test_vehicle_extractor() -> None:
    """beamgraph.py: tolerant JBeam parsing, read-only extraction, slot/powertrain resolution, queries."""
    import beamgraph

    # tolerant parser: comments, missing commas, trailing commas, '=' separator
    sloppy = """{ // comment
      "p": { "slotType" : "x"  "nodes": [["id","posX","posY","posZ"] {"nodeWeight":2}
              ["a", 0, 0, 0] ["b", 1, -.5, 1e-1,],,] /* block */ "flag" = true }
    }"""
    data = beamgraph.parse_sjson(sloppy)
    assert data["p"]["nodes"][3] == ["b", 1, -0.5, 0.1] and data["p"]["flag"] is True, data
    assert beamgraph.resolve_value("$=$a*2+1", {"$a": 3}) == 7.0
    assert beamgraph.resolve_value("$=os.system(1)", {}) == "$=os.system(1)", "expression sandbox leaked"

    with tempfile.TemporaryDirectory() as td:
        game = Path(td) / "game"
        (game / "content" / "vehicles").mkdir(parents=True)
        (game / "lua").mkdir()
        (game / "integrity.json").write_text('{"version": "9.9.9-test"}', encoding="utf-8")
        shutil.copy(ROOT / "examples" / "beamgraph_kart.zip", game / "content" / "vehicles" / "beamgraph_kart.zip")
        with zipfile.ZipFile(game / "content" / "vehicles" / "common.zip", "w") as zf:
            zf.writestr("vehicles/common/sloppy.jbeam", sloppy.replace('"p"', '"common_part"'))
            # meshes: a .dae with its .cdae cache (names known) and a .cdae shipped alone (names unknown)
            zf.writestr("vehicles/common/wheels/both.DAE", '<COLLADA><library_geometries><geometry id="w-mesh" '
                        'name="wheel_a&amp;b"><mesh>0 1 2</mesh></geometry></library_geometries><visual_scene>'
                        '<node id="hub_only_id" type="NODE"/></visual_scene></COLLADA>')
            zf.writestr("vehicles/common/wheels/both.cdae", b"\x00\x01")
            zf.writestr("vehicles/common/wheels/cache_only.cdae", b"\x00\x01<node name=\"not_parsed\">")
        (game / "content" / "levels").mkdir()
        with zipfile.ZipFile(game / "content" / "levels" / "mock_level.zip", "w") as zf:
            zf.writestr("levels/mock_level/info.json", '{"title": "Mock", "authors": "t", // comment\n "size": [1, 1]}')
            zf.writestr("levels/mock_level/main/items.level.json",
                        '{"name":"MissionGroup","class":"SimGroup"}\n\n'
                        '{"class":"DecalRoad","material":"m","nodes":[[0,0,0,5],[1,1,0,5]]}\n'
                        '{"class":"TSStatic","shapeName":"secret_shape.dae"}\nnot json\n')
            zf.writestr("levels/mock_level/main/MissionGroup/items.level.json", '[{"class":"TSStatic"}]\n')
        before = _tree_hash(game)
        ref = Path(td) / "ref"
        manifest = beamgraph.extract(game, None, ref, False, None, None, quiet=True)
        assert _tree_hash(game) == before, "extract modified the game folder"
        assert manifest["game_version"] == "9.9.9-test" and not manifest["parse_errors"], manifest
        import gzip
        official = json.loads(gzip.decompress((ref / "official_paths.json.gz").read_bytes()))
        assert "vehicles/common/sloppy.jbeam" in official, "official_paths.json.gz misses archive contents"

        doc = json.loads((ref / "vehicles" / "beamgraph_kart.json").read_text(encoding="utf-8"))
        res = doc["default_resolved"]

        # mesh names: read from the archives, complete for the kart, marked unknown for a lone .cdae
        assert {"bgk_chassis", "bgk_wheel_FL"} <= set(doc["mesh_names"]) and doc["mesh_names_complete"], doc["mesh_names"]
        assert [(f["status"], f["names"]) for f in doc["mesh_files"]] == [("parsed", len(doc["mesh_names"]))], doc["mesh_files"]
        assert doc["mesh_files"][0]["source"] == "content/vehicles/beamgraph_kart.zip!/vehicles/beamgraph_kart/beamgraph_kart.dae"
        common = json.loads((ref / "vehicles" / "common.json").read_text(encoding="utf-8"))
        assert common["mesh_names"] == ["hub_only_id", "wheel_a&b"] and common["mesh_names_complete"] is False, common["mesh_names"]
        assert {Path(f["file"]).name: f["status"] for f in common["mesh_files"]} == {"both.DAE": "parsed", "cache_only.cdae": "cdae-only"}
        assert manifest["meshes"]["cdae-only"] == 1 and manifest["meshes"]["parsed"] == 2 and "meshes" in manifest["timings_s"]
        import io
        split = io.BytesIO(b"0 " * ((1 << 19) - 5) + b'<node  id="a" name="split tag"><geometry id="g-mesh"/>')
        assert beamgraph.dae_mesh_names(split) == {"split tag", "g-mesh"}, "tag split across chunks was lost"
        r = run_cmd([sys.executable, str(ROOT / "scripts" / "beamgraph.py"), "--ref", str(ref), "query", "beamgraph_kart", "meshes", "WHEEL_f"])
        assert r.returncode == 0 and "bgk_wheel_FL" in r.stdout and "bgk_chassis" not in r.stdout, r.stdout + r.stderr
        r = run_cmd([sys.executable, str(ROOT / "scripts" / "beamgraph.py"), "--ref", str(ref), "query", "common", "meshes"])
        assert r.returncode == 0 and "[cdae-only]" in r.stdout and "cache_only.cdae" in r.stdout, r.stdout + r.stderr

        # level statistics: counts and names only, line-delimited check, info.json keys
        levels_text = (ref / "levels.json").read_text(encoding="utf-8")
        lv = json.loads(levels_text)
        assert (lv["archives"], lv["files"], lv["lines"], lv["invalid_lines"], lv["array_wrapped_files"]) == (1, 2, 5, 2, 1), lv
        assert lv["classes"] == {"SimGroup": 1, "DecalRoad": 1, "TSStatic": 1} and lv["node_lengths"] == {"DecalRoad": {"4": 2}}, lv
        assert lv["fields"]["DecalRoad"] == {"class": 1, "material": 1, "nodes": 1} and set(lv["info_keys"]) == {"title", "authors", "size"}, lv
        assert lv["levels"]["mock_level"]["objects"] == 3 and len(lv["invalid_examples"]) == 2, lv
        assert "secret_shape" not in levels_text and "MissionGroup\"" not in levels_text, "levels.json holds object data"
        r = run_cmd([sys.executable, str(ROOT / "scripts" / "beamgraph.py"), "--ref", str(ref), "query", "levels"])
        assert r.returncode == 0 and "2 line(s) are not one JSON object" in r.stdout and "TSStatic: 1" in r.stdout, r.stdout + r.stderr
        r = run_cmd([sys.executable, str(ROOT / "scripts" / "beamgraph.py"), "--ref", str(ref), "query", "find", "--class", "DecalRoad", "--json"])
        assert r.returncode == 0 and json.loads(r.stdout)["levels"] == {"mock_level": 1}, r.stdout + r.stderr
        r = run_cmd([sys.executable, str(ROOT / "scripts" / "beamgraph.py"), "--ref", str(ref), "query", "find", "--class", "decalroads"])
        assert r.returncode != 0 and "DecalRoad" in r.stderr, r.stdout + r.stderr
        lint = lint_mod.lint_mod(ROOT / "examples" / "beamgraph_kart.zip")
        assert res["totals"]["nodes"] == lint["metrics"]["node_count"], "node count disagrees with linter"
        assert res["totals"]["beams"] == lint["metrics"]["beam_count"], "beam count disagrees with linter"
        assert len(res["powertrain"]) == lint["metrics"]["powertrain_devices"]
        engine = next(d for d in res["powertrain"] if d["type"] == "combustionEngine")
        assert engine["source"].startswith("content/vehicles/beamgraph_kart.zip!/vehicles/beamgraph_kart/")
        assert engine["curve_summary"]["peak_torque_Nm"] > 0
        wheels = {d["params"].get("connectedWheel") for d in res["powertrain"]} - {None}
        assert wheels == {"RL", "RR"}, wheels

        rules = beamgraph.verify_rules(json.loads((ref / "stats.json").read_text(encoding="utf-8")), manifest)
        assert any(r["verdict"] == "HOLDS" and "numRays" in r["rule"] for r in rules)

        r = run_cmd([sys.executable, str(ROOT / "scripts" / "beamgraph.py"), "--ref", str(ref), "query",
                     "beamgraph_kart", "powertrain", "--json"])
        assert r.returncode == 0 and '"combustionEngine"' in r.stdout, r.stderr
        # MCP server over stdio: initialize -> tools/list -> tools/call
        reqs = [{"jsonrpc": "2.0", "id": 1, "method": "initialize", "params": {"protocolVersion": "2025-06-18", "capabilities": {}, "clientInfo": {"name": "t", "version": "0"}}},
                {"jsonrpc": "2.0", "method": "notifications/initialized"},
                {"jsonrpc": "2.0", "id": 2, "method": "tools/list"},
                {"jsonrpc": "2.0", "id": 3, "method": "tools/call", "params": {"name": "powertrain", "arguments": {"model": "beamgraph_kart"}}},
                {"jsonrpc": "2.0", "id": 4, "method": "tools/call", "params": {"name": "vehicle_summary", "arguments": {"model": "does_not_exist"}}},
                {"jsonrpc": "2.0", "id": 5, "method": "tools/call", "params": {"name": "index_status", "arguments": {}}},
                {"jsonrpc": "2.0", "id": 6, "method": "tools/call", "params": {"name": "list_meshes", "arguments": {"model": "beamgraph_kart", "filter": "seat"}}},
                {"jsonrpc": "2.0", "id": 7, "method": "tools/call", "params": {"name": "level_stats", "arguments": {"class": "TSStatic"}}}]
        mcp = subprocess.run([sys.executable, str(ROOT / "scripts" / "beamgraph_mcp.py"), "--ref", str(ref)],
                             input="\n".join(json.dumps(x) for x in reqs) + "\n", capture_output=True, text=True, timeout=60)
        replies = {r["id"]: r for r in (json.loads(l) for l in mcp.stdout.splitlines() if l.strip())}
        assert set(replies) == {1, 2, 3, 4, 5, 6, 7}, f"MCP replies: {mcp.stdout[:400]} {mcp.stderr[:400]}"
        assert replies[1]["result"]["protocolVersion"] == "2025-06-18" and "tools" in replies[1]["result"]["capabilities"]
        assert len(replies[2]["result"]["tools"]) >= 9
        assert "combustionEngine" in replies[3]["result"]["content"][0]["text"] and not replies[3]["result"]["isError"]
        assert replies[4]["result"]["isError"] is True
        assert "9.9.9-test" in replies[5]["result"]["content"][0]["text"]
        assert "bgk_seat" in replies[6]["result"]["content"][0]["text"] and not replies[6]["result"]["isError"]
        assert "shapeName: 1" in replies[7]["result"]["content"][0]["text"] and not replies[7]["result"]["isError"]
        assert not any("scaffold" in t["name"] for t in replies[2]["result"]["tools"]), "scaffold writes files: CLI only"
        d = run_cmd([sys.executable, str(ROOT / "scripts" / "beamgraph.py"), "--ref", str(ref), "doctor", "--game", str(game)])
        assert d.returncode == 0 and "9.9.9-test" in d.stdout, d.stdout + d.stderr
        # doctor without the game: a usable index is not a failure; no game and no index is
        d = run_cmd([sys.executable, str(ROOT / "scripts" / "beamgraph.py"), "--ref", str(ref), "doctor", "--game", str(Path(td) / "nowhere")])
        assert d.returncode == 0 and "FAIL" not in d.stdout and "Game folder not found, but the index is present" in d.stdout, d.stdout + d.stderr
        d = run_cmd([sys.executable, str(ROOT / "scripts" / "beamgraph.py"), "--ref", str(Path(td) / "no_ref"), "doctor", "--game", str(Path(td) / "nowhere")])
        assert d.returncode == 1 and "[FAIL] BeamNG.drive not found and there is no index" in d.stdout, d.stdout + d.stderr
        assert _tree_hash(game) == before, "MCP/doctor modified the game folder"

        # node positions: stored per part as written, resolved and searched by `query <model> nodes`
        def nodes(*argv):
            return run_cmd([sys.executable, str(ROOT / "scripts" / "beamgraph.py"), "--ref", str(ref), "query", "beamgraph_kart", "nodes", *argv])

        doc = json.loads((ref / "vehicles" / "beamgraph_kart.json").read_text(encoding="utf-8"))
        body = doc["parts"]["bgk_body_std"]
        rows = {r[0]: r for r in body["node_rows"]}
        assert len(body["node_rows"]) == body["nodes"] and rows["n1r"] == ["n1r", -0.4, -0.95, 0.2, ["bgk_nose_grp"]], rows["n1r"]
        assert sorted({r[0] for p in doc["parts"].values() for r in p["node_rows"]}) == doc["node_ids"]
        common = json.loads((ref / "vehicles" / "common.json").read_text(encoding="utf-8"))
        assert common["parts"]["common_part"]["node_rows"] == [["a", 0, 0, 0, []], ["b", 1, -0.5, 0.1, []]], common["parts"]["common_part"]
        allj = json.loads(nodes("--json", "--limit", "9999").stdout)
        assert len(allj["nodes"]) == len(doc["node_ids"]) and all(n["fitted"] for n in allj["nodes"] if n["part"] == "bgk_body_std"), allj["nodes"][:3]
        near = json.loads(nodes("--near=-0.4,-0.95,0.26", "--radius", "0.3", "--json").stdout)["nodes"]
        assert [n["id"] for n in near[:2]] == ["n1r", "n2r"] and near[0]["distance"] == 0.06 and near[0]["part"] == "bgk_body_std", near
        assert all(n["distance"] <= 0.3 for n in near) and "n1l" not in [n["id"] for n in near], near
        out = nodes("--part", "bgk_body_std", "--group", "bgk_nose_grp", "n1")
        assert out.returncode == 0 and "n1r" in out.stdout and "n1l" in out.stdout and "n2r" not in out.stdout \
            and "groups: bgk_nose_grp" in out.stdout and "fitted" in out.stdout, out.stdout + out.stderr
        out = nodes("--part", "common_part")
        assert out.returncode == 0 and "not fitted  common_part" in out.stdout, out.stdout + out.stderr
        bad = nodes("--part", "bgk_body_sdt")
        assert bad.returncode != 0 and "Close matches: bgk_body_std" in bad.stderr, bad.stdout + bad.stderr
        assert nodes("--near", "1,2").returncode != 0
        mcp_nodes = subprocess.run([sys.executable, str(ROOT / "scripts" / "beamgraph_mcp.py"), "--ref", str(ref)], capture_output=True, text=True,
                                   input=json.dumps({"jsonrpc": "2.0", "id": 1, "method": "tools/call", "params": {"name": "list_nodes", "arguments": {
                                       "model": "beamgraph_kart", "near": "-0.4,-0.95,0.26", "radius": 0.1}}}) + "\n")
        reply = json.loads(mcp_nodes.stdout.strip())["result"]
        assert not reply["isError"] and "n1r" in reply["content"][0]["text"] and "n1l" not in reply["content"][0]["text"], reply
        assert beamgraph.vehicle_nodes({"p": {"name": "p", "variables": {"$w": {"default": 0.5}}, "node_rows": [
            ["v1", "$w", "$=$w*2", "$unknown", []]]}}, {"tree": None, "variables": {}})[0]["pos"] == [0.5, 1.0, "$unknown"]
        assert _tree_hash(game) == before, "query nodes modified the game folder"

        # Add-on mod (no main part) that bolts onto the indexed kart: one valid beam, one misspelt node
        any_node = sorted(doc["node_ids"])[0]
        addon = Path(td) / "addon" / "vehicles" / "beamgraph_kart"
        addon.mkdir(parents=True)
        (addon / "addon_part.jbeam").write_text("""{
          // relaxed JSON on purpose: comments, no commas between rows
          "bgk_addon_bar": {
            "information": {"authors": "test", "name": "Addon bar"}
            "slotType": "bgk_addon"
            "nodes": [["id", "posX", "posY", "posZ"] {"nodeWeight": 1.0} ["ad1", 0, 0, 0.5]]
            "beams": [["id1:", "id2:"] ["ad1", "%s"] ["ad1", "no_such_node_xyz"] {"optional": true} ["ad1", "maybe_absent"]]
          }
        }""" % any_node, encoding="utf-8")
        with_index = lint_mod.lint_mod(Path(td) / "addon", ref=ref)
        assert with_index["metrics"]["mode"] == "add-on+index", with_index["metrics"]
        node_errs = [e for e in with_index["errors"] if "missing node" in e]
        assert len(node_errs) == 1 and "no_such_node_xyz" in node_errs[0], with_index["errors"]
        assert not any("info.json" in e or "main.materials" in e or "vehicleController" in e for e in with_index["errors"]), with_index["errors"]
        no_index = lint_mod.lint_mod(Path(td) / "addon")
        assert not no_index["errors"], no_index["errors"]
        assert any("could not be verified" in w for w in no_index["warnings"]), no_index["warnings"]

        # scaffold: a part for a slot type taken from the index; lints clean against the same index
        def scaffold(*argv):
            return run_cmd([sys.executable, str(ROOT / "scripts" / "beamgraph.py"), "--ref", str(ref), "scaffold", *argv])

        mod = Path(td) / "scaffolded"
        made = mod / "vehicles" / "beamgraph_kart" / "bgt" / "bgt_bgk_body.jbeam"
        r = scaffold("beamgraph_kart", "bgk_body", "--name", "bgt", "--out", str(mod))
        assert r.returncode == 0 and made.exists() and "bgk_body_std" in r.stdout, r.stdout + r.stderr
        text = made.read_text(encoding="utf-8")
        part = beamgraph.load_sjson(text.encode("utf-8"))["bgt_bgk_body"]
        assert part["slotType"] == "bgk_body" and part["nodes"] == [["id", "posX", "posY", "posZ"]], part
        assert part["beams"] == [["id1:", "id2:"]] and "// Attach to the vehicle" in text, text
        assert "query beamgraph_kart nodes --near" in text and "query beamgraph_kart nodes --near" in r.stdout, r.stdout
        assert part["flexbodies"] == [["mesh", "[group]:", "nonFlexMaterials"]] and part["information"]["name"], part
        linted = lint_mod.lint_mod(mod, ref=ref)
        assert not linted["errors"] and not linted["warnings"] and linted["metrics"]["mode"] == "add-on+index", linted
        made.write_text("edited by the user", encoding="utf-8")
        r = scaffold("beamgraph_kart", "bgk_body", "--name", "bgt", "--out", str(mod))
        assert r.returncode != 0 and made.read_text(encoding="utf-8") == "edited by the user", "scaffold overwrote a file"
        r = scaffold("beamgraph_kart", "bgk_bodi", "--name", "bgt", "--out", str(mod))
        assert r.returncode != 0 and "Close matches: bgk_body" in r.stderr, r.stdout + r.stderr
        r = scaffold("beamgraph_kart", "bgk_body", "--name", "../x", "--out", str(mod))
        assert r.returncode != 0 and len(list(mod.rglob("*.jbeam"))) == 1, r.stdout + r.stderr
        r = scaffold("beamgraph_kart", "bgk_body", "--name", "bgt", "--out", str(game / "mods"))
        assert r.returncode != 0 and "Refusing" in r.stderr, r.stdout + r.stderr
        assert _tree_hash(game) == before, "scaffold wrote inside the game folder"

        # refuses to write its index into the game folder
        try:
            beamgraph.extract(game, None, game / "_ref", False, None, None, quiet=True)
            raise AssertionError("extract wrote inside the game folder")
        except SystemExit:
            pass
        assert _tree_hash(game) == before

    print("[PASS] 6. Vehicle extractor (tolerant parser, read-only install, counts match linter, provenance, query CLI, MCP server, doctor, add-on mod linting against the index, mesh names, node positions, level statistics, scaffold)")


def test_linter_crash_resistance() -> None:
    """Regression suite for v1.3.1 crash fixes (occupantSlots/cargoStorage fname, non-dict JSON, null tables, $= exprs)."""
    with tempfile.TemporaryDirectory() as td:
        base = Path(td)

        # Case 1: occupantSlots on root 'main' + cargoStorage violations (previously crashed with NameError: fname)
        v1 = base / "occ_mod" / "vehicles" / "occ_car"
        v1.mkdir(parents=True)
        (v1 / "info.json").write_text('{"Name":"Occ","Brand":"BG","Type":"Car"}', encoding="utf-8")
        (v1 / "main.materials.json").write_text("{}", encoding="utf-8")
        (v1 / "occ_car.jbeam").write_text(json.dumps({
            "occ_car": {
                "slotType": "main",
                "controller": [["fileName"], ["vehicleController", {}]],
                "occupantSlots": [["name", "allowTypes", "denyTypes", "default", "description"]],
                "cargoStorage": [["type", "name"], ["cargoStorage", "mixedBox"], ["cargoStorage", "parcelBox"]],
                "mixedBox": {"cargoTypes": ["passenger", "parcel"]},
                "parcelBox": {"cargoTypes": ["parcel"]},
                "nodes": [["id", "posX", "posY", "posZ"], ["n1", "$=-0.5", 0, 0], ["n2", 0.5, 0, 0]],
                "beams": [["id1:", "id2:"], ["n1", "n2"]]
            }
        }), encoding="utf-8")
        r1 = lint_mod.lint_mod(base / "occ_mod")
        assert any("authors an 'occupantSlots' section" in w for w in r1["warnings"]), f"Missed occupantSlots warning: {r1}"
        assert any("mixes 'passenger' with freight types" in e for e in r1["errors"]), f"Missed mixed cargoStorage error: {r1}"
        assert any("without 'cargo_load_'" in w for w in r1["warnings"]), f"Missed cargo_load_ warning: {r1}"

        # Case 2: Non-dict main.materials.json, info.json, .pc, .sktemplate.json, .interaction.json, .jbeam, null Stages/tables
        v2 = base / "malformed_mod" / "vehicles" / "bad_types"
        v2.mkdir(parents=True)
        (v2 / "info.json").write_text("[]", encoding="utf-8")
        (v2 / "main.materials.json").write_text("[]", encoding="utf-8")
        (v2 / "bad_root.jbeam").write_text("[]", encoding="utf-8")
        (v2 / "null_tables.jbeam").write_text(json.dumps({
            "p1": {
                "slotType": "main",
                "nodes": None,
                "beams": None,
                "rails": None,
                "glowMap": None,
                "controller": None
            }
        }), encoding="utf-8")
        (v2 / "bad.pc").write_text("[]", encoding="utf-8")
        (v2 / "bad.sktemplate.json").write_text("[]", encoding="utf-8")
        (v2 / "bad.interaction.json").write_text("[]", encoding="utf-8")
        r2 = lint_mod.lint_mod(base / "malformed_mod")
        joined2 = "\n".join(r2["errors"])
        assert "Invalid main.materials.json: root must be a JSON object" in joined2
        assert "Invalid info.json: root must be a JSON object" in joined2
        assert "bad_root.jbeam root must be a JSON object" in joined2
        assert "Invalid bad.pc: root must be a JSON object" in joined2
        assert "Invalid Skia template bad.sktemplate.json: root must be a JSON object" in joined2
        assert "Invalid bad.interaction.json: root must be a JSON object" in joined2

        # Case 3: Dict main.materials.json with non-dict entry & null Stages + non-dict level JSON line
        v3 = base / "bad_stages" / "vehicles" / "car3"
        v3.mkdir(parents=True)
        (v3 / "info.json").write_text('{"Name":"C3","Brand":"X","Type":"Car"}', encoding="utf-8")
        (v3 / "main.materials.json").write_text(json.dumps({"m_bad": "not_an_obj", "m_null": {"version": 1.5, "Stages": None}}), encoding="utf-8")
        (v3 / "car3.jbeam").write_text('{"car3":{"slotType":"main","controller":[["fileName"],["dummy",{}]]}}', encoding="utf-8")
        lvl3 = base / "bad_stages" / "levels" / "m3" / "main"
        lvl3.mkdir(parents=True)
        (lvl3 / "items.level.json").write_text('123\n{"class":"MeshRoad","name":"r1","nodes":null}\n', encoding="utf-8")
        r3 = lint_mod.lint_mod(base / "bad_stages")
        joined3 = "\n".join(r3["errors"])
        assert "Material 'm_bad' must be a JSON object" in joined3
        assert "Stages must be a list" in joined3
        assert "line must be a JSON object" in joined3
        assert "nodes must be a list" in joined3

    print("[PASS] 5. Linter crash-resistance suite (occupantSlots, cargoStorage, non-dict JSON, null Stages/tables, $= coords)")


def test_content_checks() -> None:
    """lint_content.py: packing, HUD apps, Vue UI mods, levels, missions, translations, overwrites."""
    import gzip
    with tempfile.TemporaryDirectory() as td:
        base = Path(td)
        # wrapper folder inside a zip
        wrap = base / "wrapped.zip"
        with zipfile.ZipFile(wrap, "w") as zf:
            zf.writestr("my_mod/ui/modules/apps/X/app.json", "{}")
        r = lint_mod.lint_mod(wrap)
        assert any("Wrapper folder 'my_mod/'" in e for e in r["errors"]), r["errors"]

        m = base / "content_mod"
        app = m / "ui" / "modules" / "apps" / "MyGauge"
        app.mkdir(parents=True)
        (app / "app.json").write_text('{"name": "g", "vue": true, "category": "Gauges",}', encoding="utf-8")
        vue = m / "ui" / "ui-vue" / "mods" / "bg_hello"
        vue.mkdir(parents=True)
        (vue / "Hello.vue").write_text('<script setup>\nconst modInfo = { uiSlots: ["mainmenu.side"] }\n</script>',
                                      encoding="utf-8")
        lvl = m / "levels" / "my_map"
        lvl.mkdir(parents=True)
        (lvl / "info.json").write_text('{"title": "My map", "previews": ["my_map_preview.jpg"]}', encoding="utf-8")
        mis = m / "gameplay" / "missions" / "my_map" / "timeTrial" / "001-test"
        mis.mkdir(parents=True)
        (mis / "info.json").write_text('{"name": "t", "missionType": "aiRace"}', encoding="utf-8")
        loc = m / "locales"
        (loc / "translations" / "de_DE").mkdir(parents=True)
        (loc / "en-US.json").write_text("{}", encoding="utf-8")
        (loc / "translations" / "de_DE" / "bg.translation.json").write_text('{"a": "b"}', encoding="utf-8")
        (loc / "translations" / "de_DE" / "plain.json").write_text('{"a": "b"}', encoding="utf-8")
        (loc / "unit_spacing_policies.json").write_text("{}", encoding="utf-8")
        (m / "notes.txt").write_text("x", encoding="utf-8")
        (m / "scripts" / "bg").mkdir(parents=True)
        (m / "scripts" / "bg" / "modScript.lua").write_text('extensions.load("bg_hello")\n', encoding="utf-8")
        (m / "ui" / "modules" / "apps" / "MyGauge" / "extra.json").write_text('{"a": 1,}', encoding="utf-8")
        ref = base / "ref"
        ref.mkdir()
        (ref / "official_paths.json.gz").write_bytes(gzip.compress(json.dumps(["levels/my_map/info.json"]).encode()))

        r = lint_mod.lint_mod(m, ref=ref)
        errs, warns = "\n".join(r["errors"]), "\n".join(r["warnings"])
        for needle in ("app.json is not strict JSON", "lacks domElement", "category 'Gauges'", "No app.png",
                       "modInfo is inside <script setup>", "UI slot 'mainmenu.side' does not exist",
                       "info.json lacks description, authors", "Preview image 'my_map_preview.jpg'",
                       "lacks description, startTrigger",
                        "locales/en-US.json looks like a pre-0.39 language file",
                       "no matching en-US/bg.translation.json", "plain.json will not be loaded",
                       "Loose file at the archive root: notes.txt",
                       "extra.json is not strict JSON", 'call setExtensionUnloadMode("bg_hello", "manual")', "[OVERWRITE] levels/my_map/info.json"):
            assert needle in warns, f"missing warning: {needle}\n{warns}"
        assert "unit_spacing_policies" not in warns and "bg.translation.json will not be loaded" not in warns, warns

        # a clean content mod raises none of these
        ok = base / "clean_mod"
        oapp = ok / "ui" / "modules" / "apps" / "Clean"
        oapp.mkdir(parents=True)
        (oapp / "app.json").write_text(json.dumps({"domElement": "<clean></clean>", "name": "Clean", "directive": "clean",
                                                   "category": "Dashboard", "css": {}, "author": "x", "version": "1",
                                                   "vue": True}), encoding="utf-8")
        (oapp / "app.vue").write_text("<template><div/></template>", encoding="utf-8")
        Image.new("RGB", (250, 120)).save(oapp / "app.png")
        r = lint_mod.lint_mod(ok)
        assert not r["errors"] and not [w for w in r["warnings"] if "HUD APP" in w], r

        # the shipped starters lint clean when placed where they belong in a mod
        st = ROOT / "07 - Golden Starters"
        sm = base / "starter_mod"
        shutil.copytree(st / "Starter - Vue HUD App", sm / "ui" / "modules" / "apps" / "BgDigitalDash")
        (sm / "ui" / "ui-vue" / "mods" / "bg_hello").mkdir(parents=True)
        shutil.copy(st / "Starter - Vue UI Mod.vue", sm / "ui" / "ui-vue" / "mods" / "bg_hello" / "Hello.vue")
        (sm / "lua" / "ge" / "extensions" / "myhandle").mkdir(parents=True)
        shutil.copy(st / "Starter - GE Lua Extension.lua", sm / "lua" / "ge" / "extensions" / "myhandle" / "hello.lua")
        (sm / "locales" / "translations" / "en-US").mkdir(parents=True)
        shutil.copy(st / "Starter - Translation en-US.json", sm / "locales" / "translations" / "en-US" / "bg.translation.json")
        (sm / "scripts" / "bg").mkdir(parents=True)
        shutil.copy(st / "Starter - modScript.lua", sm / "scripts" / "bg" / "modScript.lua")
        r = lint_mod.lint_mod(sm)
        assert not r["errors"] and not r["warnings"], r

    print("[PASS] 7. Content checks (packing, HUD apps, Vue UI mods, levels, missions, translations, overwrites)")


def test_rulebook() -> None:
    """scripts/test_rules.py: AGENTS.md and the Rule Index match sources/rules.json and the claims."""
    res = run_cmd([sys.executable, str(ROOT / "scripts" / "test_rules.py")])
    assert res.returncode == 0, res.stdout + res.stderr
    print("[PASS] 8. Rulebook (rule IDs unique, claims exist, no 'must' rule without confirmed evidence, AGENTS.md up to date)")


def _mock_dae(nodes: list[str], material: str = "") -> str:
    mat = f'<instance_material symbol="{material}"/>' if material else ""
    return ('<COLLADA><asset><up_axis>Z_UP</up_axis></asset><library_visual_scenes><visual_scene>'
            + "".join(f'<node name="{n}">{mat}</node>' for n in nodes) + '</visual_scene></library_visual_scenes></COLLADA>')


def test_index_aware_linting() -> None:
    """lint_mod.py with the index (mesh names, powertrain inputs), official-content mode and lint-vanilla totals."""
    import beamgraph

    with tempfile.TemporaryDirectory() as td:
        base = Path(td)
        game = base / "game"
        (game / "content" / "vehicles").mkdir(parents=True)
        (game / "lua" / "vehicle" / "controller").mkdir(parents=True)
        (game / "lua" / "vehicle" / "controller" / "vehicleController.lua").write_text("return {}", encoding="utf-8")
        (game / "integrity.json").write_text('{"version": "9.9.9-test"}', encoding="utf-8")
        shutil.copy(ROOT / "examples" / "beamgraph_kart.zip", game / "content" / "vehicles" / "beamgraph_kart.zip")
        table = ["type", "name", "inputName", "inputIndex"]
        with zipfile.ZipFile(game / "content" / "vehicles" / "common.zip", "w") as zf:
            zf.writestr("vehicles/common/common.jbeam", json.dumps({
                "occupant_generic": {"slotType": "seat_occupant"},
                "common_gearbox": {"slotType": "common_gearbox", "powertrain": [table, ["manualGearbox", "gearbox", "mainEngine", 1]]}}))
            zf.writestr("vehicles/common/common.dae", _mock_dae(["common_wheel"]))
            zf.writestr("vehicles/common/lua/controller/bgoControl.lua", "return {}")
        # A second "official" vehicle. It names things of the kart, things of common and things nobody defines.
        other_zip = game / "content" / "vehicles" / "bg_other.zip"
        zero = [f"z{i}" for i in range(1, 7)]
        with zipfile.ZipFile(other_zip, "w") as zf:
            zf.writestr("vehicles/bg_other/info.json", '{"Name": "Other", "Type": "Prop"}')
            zf.writestr("vehicles/bg_other/bg_other.dae", _mock_dae(["other_body"], "other_paint-material"))
            zf.writestr("vehicles/bg_other/paint.dds", b"DDS ")
            zf.writestr("vehicles/bg_other/bg_other.interaction.json", '{"own_action": {}}')
            zf.writestr("vehicles/bg_other/main.materials.json", json.dumps({"Other_Paint": {
                "mapTo": "Other_Paint", "version": 1.5,
                "Stages": [{"baseColorMap": "vehicles/bg_other/paint.dds", "emissiveMap": "@bgo_screen", "emissiveIntensityNits": 1}]}}))
            zf.writestr("vehicles/bg_other/bg_other.jbeam", json.dumps({"bg_other": {
                "slotType": "main",
                "controller": [["fileName"], ["bgoControl"]],
                "actionsEnabled": [["name"], ["bgo_game_action"]],
                "screens": {"a": "@bgo_screen", "b": "@bgo_missing"},
                "slots2": [["name", "allowTypes", "denyTypes", "default", "description"],
                           ["bgo_body", ["bgk_body"], [], "bgk_body_std", "Body of another vehicle"],
                           ["bgo_none", ["bgo_none"], [], "bgo_nowhere", "Defined nowhere"]],
                "nodes": [["id", "posX", "posY", "posZ"], {"group": "bgo_grp"}] + [[n, 0, 0, 0] for n in zero],
                "beams": [["id1:", "id2:"]] + [["z1", n] for n in zero[1:]],
                "flexbodies": [["mesh", "[group]:"], ["other_body", ["bgo_grp"]], ["bgk_seat", ["bgo_grp"]],
                               ["common_wheel", ["bgo_grp"]], ["ghost_mesh", ["bgo_grp"]], ["$mesh", ["bgo_grp"]]],
                "rotators": [["name", "[group]:", "node1:", "node2:"], ["drum", ["bgo_grp"], "z1", "z2"]],
                "pressureWheels": [["name", "hubGroup", "group", "node1:", "node2:", "nodeS", "nodeArm:", "wheelDir"],
                                   ["W", "bgo_grp", "bgo_grp", "z1", "z2", 9999, "z3", 1]],
                "powertrain": [table, ["shaft", "axle", "gearbox", 1, {"connectedWheel": "drum"}],
                               ["shaft", "axle2", "nodevice", 1]]}}))
            zf.writestr("vehicles/bg_other/base.pc", json.dumps({"format": 2, "parts": {
                "bgo_body": "bgk_body_std", "bgo_none": "none", "bgo_x": "bgo_stale_part"}}))
        ref = base / "ref"
        beamgraph.extract(game, None, ref, False, None, None, quiet=True)

        # 1. Official-content mode: what another official archive or common resolves is silent, the rest is reported
        r = lint_mod.lint_mod(other_zip, ref=ref, base_from_index=False)
        warns = "\n".join(r["warnings"])
        assert not r["errors"], r["errors"]  # bgoControl is found in vehicles/common/lua/controller
        for gone in ("[OVERWRITE]", "lacks leading VFS", "Collada material slot", "bgk_body_std", "bgk_seat", "common_wheel",
                     "$mesh", "enables action", "connectedWheel", "'gearbox'", "@bgo", "Missing main.materials", "e.g. 'none'"):
            assert gone not in warns, f"official-content mode still reports {gone}:\n{warns}"
        for kept in ("default part 'bgo_nowhere'", "flexbody mesh 'ghost_mesh' is not in", "inputName 'nodevice'",
                     "1 material texture path(s) name a .dds file", "equip 1 part name(s)", "'bgo_stale_part'"):
            assert kept in warns, f"official-content mode lost a true finding: {kept}\n{warns}"
        assert r["metrics"]["resolved_elsewhere"] == {"parts": 2, "meshes": 1}, r["metrics"]
        assert [(s["level"], s["count"]) for s in r["suppressed"]] == [("warning", 2)] and "zero-length" in r["suppressed"][0]["sample"], r["suppressed"]

        # The same archive as a mod: it replaces game files, and its unknown action and texture target are reported
        as_mod = "\n".join(lint_mod.lint_mod(other_zip, ref=ref)["warnings"])
        assert "[OVERWRITE] vehicles/bg_other/bg_other.jbeam" in as_mod and "enables action 'bgo_game_action'" in as_mod, as_mod
        assert "draws to '@bgo_missing'" in as_mod and "@bgo_screen" not in as_mod, as_mod

        # 2. lint-vanilla: summary lines are counted under their kind, not as findings of their own
        cli = run_cmd([sys.executable, str(ROOT / "scripts" / "beamgraph.py"), "--ref", str(ref), "lint-vanilla", "--game", str(game)])
        assert cli.returncode == 0, cli.stdout + cli.stderr
        lv = json.loads((ref / "lint-vanilla.json").read_text(encoding="utf-8"))
        zero_kinds = [k for k in lv["by_rule"] if "zero-length" in k]
        assert len(zero_kinds) == 1 and lv["by_rule"][zero_kinds[0]] == 5, lv["by_rule"]
        assert not any("more finding" in k or "OVERWRITE" in k or "same path" in k for k in lv["by_rule"]), lv["by_rule"]
        assert lv["totals"]["vehicles"] == 2 and lv["totals"]["errors"] == 0 and lv["totals"]["error_free"] == 2, lv["totals"]
        assert lv["totals"]["warnings"] == sum(lv["by_rule"].values()), lv["totals"]
        assert lv["resolved_elsewhere"] == {"parts": 2, "meshes": 1}, lv["resolved_elsewhere"]
        assert f"0 errors and {lv['totals']['warnings']} warnings in 2 official archives (2 error-free)" in cli.stdout, cli.stdout
        assert not any("occupant_generic" in w for v in lv["vehicles"] for w in v["warnings"]), "common part not resolved"

        # 3. Add-on mod for the indexed kart: meshes and powertrain inputs are looked up in the mod, the kart and common
        kart = json.loads((ref / "vehicles" / "beamgraph_kart.json").read_text(encoding="utf-8"))
        grp = kart["node_groups"][0]
        device = next(d["name"] for p in kart["parts"].values() for d in p.get("powertrain", []))
        addon = base / "addon" / "vehicles" / "beamgraph_kart"
        addon.mkdir(parents=True)
        (addon / "bgt_addon.jbeam").write_text(json.dumps({"bgt_addon": {
            "slotType": "bgk_body",
            "flexbodies": [["mesh", "[group]:"], ["bgk_seat", [grp]], ["common_wheel", [grp]], ["bgk_seta", [grp]]],
            "powertrain": [table, ["shaft", "bgt_a", device, 1], ["shaft", "bgt_b", "gearbox", 1],
                           ["shaft", "bgt_c", "no_such_device", 1]]}}), encoding="utf-8")
        r = lint_mod.lint_mod(base / "addon", ref=ref)
        assert r["metrics"]["mode"] == "add-on+index", r["metrics"]
        mesh_errs = [e for e in r["errors"] if "mesh" in e]
        assert len(mesh_errs) == 1 and "'bgk_seta' is not in this mod's .dae files, 'beamgraph_kart' or vehicles/common" in mesh_errs[0], r["errors"]
        pt = [w for w in r["warnings"] if "inputName" in w]
        assert len(pt) == 1 and "'no_such_device'" in pt[0] and "'beamgraph_kart' or vehicles/common" in pt[0], r["warnings"]

        # The base vehicle or common ships a cached mesh that could not be read: a warning that says so, no error
        ref2 = base / "ref_cdae"
        shutil.copytree(ref, ref2)
        cj = ref2 / "vehicles" / "common.json"
        common = json.loads(cj.read_text(encoding="utf-8"))
        common["mesh_names_complete"] = False
        common["mesh_files"].append({"file": "vehicles/common/cache_only.cdae", "source": "x", "status": "cdae-only"})
        cj.write_text(json.dumps(common), encoding="utf-8")
        r = lint_mod.lint_mod(base / "addon", ref=ref2)
        assert not [e for e in r["errors"] if "mesh" in e], r["errors"]
        cached = [w for w in r["warnings"] if "cached meshes" in w]
        assert len(cached) == 1 and "'bgk_seta'" in cached[0] and "vehicles/common ship(s)" in cached[0], r["warnings"]

        # An index written before mesh names were stored: the mesh check is skipped, nothing else changes
        ref3 = base / "ref_old"
        shutil.copytree(ref, ref3)
        kj = ref3 / "vehicles" / "beamgraph_kart.json"
        old = {k: v for k, v in json.loads(kj.read_text(encoding="utf-8")).items() if not k.startswith("mesh_")}
        kj.write_text(json.dumps(old), encoding="utf-8")
        r = lint_mod.lint_mod(base / "addon", ref=ref3)
        assert not r["errors"] and len([w for w in r["warnings"] if "inputName" in w]) == 1, r

        # 4. Without an index: the game's occupant part is accepted, any other undefined default part is still reported
        solo = base / "solo" / "vehicles" / "solo"
        solo.mkdir(parents=True)
        (solo / "solo.jbeam").write_text(json.dumps({"solo_seat": {"slotType": "solo_seat", "slots2": [
            ["name", "allowTypes", "denyTypes", "default", "description"],
            ["seat_occupant_FL", ["seat_occupant"], [], "occupant_generic", "Driver"],
            ["solo_extra", ["solo_extra"], [], "solo_missing_part", "Extra"]]}}), encoding="utf-8")
        r = lint_mod.lint_mod(base / "solo")
        assert not any("occupant_generic" in w for w in r["warnings"]) and any("solo_missing_part" in w for w in r["warnings"]), r

    print("[PASS] 9. Index-aware linting (mesh names, powertrain inputs, cached meshes, official-content mode, lint-vanilla totals, occupant_generic without index)")


def test_electrics_names() -> None:
    """Electrics names: Lua scan patterns, the index file, query and MCP tool, and the linter check for mods."""
    import beamgraph

    found, computed = beamgraph.lua_electrics_names(
        "local ev = electrics.values\n-- electrics.values.in_comment = 1\nelectrics.values.rpm = 1\n"
        "if electrics.values.gear == 2 then ev.fuel = electrics.values['lights'] end\n"
        'electrics.values["signal_L"] = ev[key]\nother.ev.not_this = 1\nlocal w = electrics.values.wheelspeed\n')
    assert found == {("rpm", "dotted", True), ("gear", "dotted", False), ("fuel", "alias", True), ("lights", "bracket", False),
                     ("signal_L", "bracket", True), ("wheelspeed", "dotted", False)} and computed == 1, (found, computed)

    with tempfile.TemporaryDirectory() as td:
        base = Path(td)
        game = base / "game"
        (game / "content" / "vehicles").mkdir(parents=True)
        lua = game / "lua" / "vehicle"
        (lua / "controller").mkdir(parents=True)
        (lua / "powertrain").mkdir()
        (game / "integrity.json").write_text('{"version": "9.9.9-test"}', encoding="utf-8")
        marker = "BG_LUA_SOURCE_MARKER"
        # electrics.lua owns the table: it writes through M.values and a local alias of it
        (lua / "electrics.lua").write_text(
            f"local M = {{}}\nlocal values = {{}}\nM.values = values\n-- {marker}\n"
            "local function updateGFX(dt)\n  values.signal_L = 0\n  M.values.lights = values.lights_state or 0\n"
            "  values.steering = 0\nend\nreturn M\n", encoding="utf-8")
        (lua / "controller" / "vehicleController.lua").write_text(
            "local electricsValues = electrics.values\nlocal function update()\n  electrics.values.rpm = 1\n"
            "  electricsValues.gear = 2\n  electricsValues['fuel'] = 1\n  electrics.values[dynamicName] = 0\nend\n", encoding="utf-8")
        (lua / "powertrain" / "engine.lua").write_text(
            "local function f()\n  electrics.values.rpm = 2\n  return electrics.values.wheelspeed == 0 or electrics.values[\"oiltemp\"]\nend\n", encoding="utf-8")
        (game / "lua" / "common").mkdir()
        (game / "lua" / "common" / "notlua.txt").write_text("electrics.values.from_txt = 1", encoding="utf-8")
        shutil.copy(ROOT / "examples" / "beamgraph_kart.zip", game / "content" / "vehicles" / "beamgraph_kart.zip")
        with zipfile.ZipFile(game / "content" / "vehicles" / "common.zip", "w") as zf:
            zf.writestr("vehicles/common/common.jbeam", json.dumps({"common_shaft": {
                "slotType": "common_shaft",
                "powertrain": [["type", "name", "inputName", "inputIndex"],
                               ["shaft", "propshaft", "gearbox", 1, {"electricsName": "propshaft_angle"}]],
                "electrics": {"customValues": [["electricsName", "electricsFunction"], ["jbeam_custom", "rpm"]]}}}))
        ref = base / "ref"
        before = _tree_hash(game)
        manifest = beamgraph.extract(game, None, ref, False, None, None, quiet=True)
        assert _tree_hash(game) == before, "extract modified the game folder"

        raw = (ref / "electrics.json").read_text(encoding="utf-8")
        el = json.loads(raw)
        assert marker not in raw and "updateGFX" not in raw and "function" not in raw, "Lua source text stored in the index"
        assert el["game_version"] == "9.9.9-test" and el["names"] == sorted(el["names"]), el
        for name in ("rpm", "gear", "fuel", "wheelspeed", "lights", "signal_L", "steering", "lights_state",
                     "propshaft_angle", "jbeam_custom", "brake_filament", "lowhighbeam"):
            assert name in el["names"], f"{name} missing from {el['names']}"
        assert "from_txt" not in el["names"] and "dynamicName" not in el["names"], el["names"]
        assert el["set_by"]["rpm"] == 2 and el["set_by"]["gear"] == 1 and el["set_by"]["signal_L"] == 1, el["set_by"]
        assert "wheelspeed" not in el["set_by"] and el["read_by"]["wheelspeed"] == 1, el
        assert el["set_by"]["brake_filament"] == 1, "Lua shipped inside a vehicle archive was not scanned"
        assert el["jbeam"]["propshaft_angle"] == 1 and el["jbeam"]["steering"] == 1, el["jbeam"]
        # 3 loose Lua files + the kart's own, 1 computed key; names per pattern (a name can come from several)
        assert el["lua_files"] == 4 and el["dynamic_keys"] == 1, el
        assert el["patterns"] == {"alias": 5, "bracket": 1, "dotted": 8, "module": 1, "jbeam": len(el["jbeam"])}, el["patterns"]
        assert manifest["electrics"]["names"] == len(el["names"]) and "electrics" in manifest["timings_s"], manifest["electrics"]

        cli = [sys.executable, str(ROOT / "scripts" / "beamgraph.py"), "--ref", str(ref), "query", "electrics"]
        out = run_cmd(cli + ["signal"])
        assert out.returncode == 0 and "signal_L" in out.stdout and "set in 1 Lua file(s)" in out.stdout \
            and "\nrpm " not in out.stdout, out.stdout + out.stderr
        js = json.loads(run_cmd(cli + ["rpm", "--json"]).stdout)
        assert js["names"] == ["rpm"] and js["set_by"] == {"rpm": 2}, js
        bad = run_cmd([sys.executable, str(ROOT / "scripts" / "beamgraph.py"), "--ref", str(ref), "query", "beamgraph_kart", "nonsense"])
        assert bad.returncode != 0 and "Unknown query 'nonsense'" in bad.stdout + bad.stderr, bad.stdout + bad.stderr
        mcp = subprocess.run([sys.executable, str(ROOT / "scripts" / "beamgraph_mcp.py"), "--ref", str(ref)], capture_output=True, text=True,
                             input=json.dumps({"jsonrpc": "2.0", "id": 1, "method": "tools/call", "params": {
                                 "name": "list_electrics", "arguments": {"filter": "wheel"}}}) + "\n")
        reply = json.loads(mcp.stdout.strip())["result"]
        assert not reply["isError"] and "wheelspeed" in reply["content"][0]["text"], reply

        # A mod for the kart: game names, names its own Lua sets and names its JBeam declares are known; a typo is not
        mod = base / "mod"
        veh = mod / "vehicles" / "beamgraph_kart"
        (veh / "lua").mkdir(parents=True)
        (veh / "lua" / "bgt_gauge.lua").write_text(
            "local ev = electrics.values\nlocal function updateGFX(dt)\n  ev.bgt_boost_needle = (ev.rpm or 0) / 8000\nend\n", encoding="utf-8")
        kart = json.loads((ref / "vehicles" / "beamgraph_kart.json").read_text(encoding="utf-8"))
        n1, n2, n3 = kart["node_ids"][:3]
        props = ["func", "mesh", "idRef:", "idX:", "idY:"]
        (veh / "bgt_gauge.jbeam").write_text(json.dumps({"bgt_gauge": {
            "slotType": "bgk_body",
            "props": [props, ["bgt_boost_needle", "SPOTLIGHT", n1, n2, n3], ["wheelspeed", "SPOTLIGHT", n1, n2, n3],
                      ["wheelspeeed", "SPOTLIGHT", n1, n2, n3], ["bgt_shaft_angle", "SPOTLIGHT", n1, n2, n3],
                      ["$bgt_var", "SPOTLIGHT", n1, n2, n3], ["bgt_runtime_only", "SPOTLIGHT", n1, n2, n3]],
            "glowMap": {"bgt_lamp": {"simpleFunction": {"signal_L": 1, "signal_l": 1}, "off": "invis", "on": "invis"}},
            "powertrain": [["type", "name", "inputName", "inputIndex"],
                           ["shaft", "bgt_shaft", "dummy", 1, {"electricsName": "bgt_shaft_angle"}]]},
            "bgt_steer": {"slotType": "bgk_body", "hydros": [["id1:", "id2:"], [n1, n2, {"inputSource": "steerin"}]]}}),
            encoding="utf-8")
        r = lint_mod.lint_mod(mod, ref=ref)
        ew = [w for w in r["warnings"] if "electrics value" in w]
        assert not [e for e in r["errors"] if "electrics" in e], r["errors"]
        assert len(ew) == 4, ew
        joined = "\n".join(ew)
        assert "props func reads electrics value 'wheelspeeed'" in joined and "Closest known: 'wheelspeed'" in joined, joined
        assert "glowMap 'bgt_lamp' simpleFunction reads electrics value 'signal_l'" in joined and "'signal_L'" in joined, joined
        assert "hydros inputSource reads electrics value 'steerin'" in joined and "'steering'" in joined, joined
        assert "'bgt_runtime_only'" in joined, joined
        for known in ("'bgt_boost_needle'", "'bgt_shaft_angle'", "'$bgt_var'", "'wheelspeed',"):
            assert f"value {known}" not in joined, f"{known} reported:\n{joined}"

        # Without the index, with an index that has no electrics names, and as an official archive: silent
        no_el = base / "ref_no_electrics"
        shutil.copytree(ref, no_el)
        (no_el / "electrics.json").unlink()
        for res in (lint_mod.lint_mod(mod), lint_mod.lint_mod(mod, ref=no_el), lint_mod.lint_mod(mod, ref=ref, base_from_index=False)):
            assert not [w for w in res["warnings"] + res["errors"] if "electrics value" in w], res["warnings"]
        missing = run_cmd([sys.executable, str(ROOT / "scripts" / "beamgraph.py"), "--ref", str(no_el), "query", "electrics"])
        assert missing.returncode != 0 and "no electrics names" in missing.stdout + missing.stderr, missing.stdout + missing.stderr
        # The kart itself (it reads values that only its own Lua sets) is clean as a mod and as an official archive
        kart_zip = ROOT / "examples" / "beamgraph_kart.zip"
        for res in (lint_mod.lint_mod(kart_zip, ref=ref), lint_mod.lint_mod(kart_zip, ref=ref, base_from_index=False)):
            assert not [w for w in res["warnings"] if "electrics value" in w], res["warnings"]
        # A mod whose Lua writes values under a computed key: its names cannot be listed, so nothing is reported
        (veh / "lua" / "bgt_dynamic.lua").write_text("electrics.values[prefix .. '_needle'] = 0\n", encoding="utf-8")
        r = lint_mod.lint_mod(mod, ref=ref)
        assert not [w for w in r["warnings"] if "electrics value" in w], r["warnings"]

    print("[PASS] 10. Electrics names (dotted, bracket, alias and module patterns, electrics.json without Lua text, query, MCP tool, own Lua value, typo suggestion, silent without index)")


def test_ingame_harness_offline() -> None:
    """The in-game harness without the game: log parsing, harness mod layout, job fields."""
    import importlib.util, tempfile
    spec = importlib.util.spec_from_file_location("ingame_test", ROOT / "scripts" / "ingame_test.py")
    it = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(it)
    with tempfile.TemporaryDirectory() as td:
        td = Path(td)
        log = td / "beamng.log"
        log.write_text("  1.50000|I|GELua.bgtest_harness.bgtest| state settle\n"
                       " 12.25000|E|libs.jbeam| missing node 'rf5l' in part bgeval_roofbox\n"
                       "not a log line\n", encoding="utf-8")
        rows = it.read_log(log)
        assert len(rows) == 2, rows
        assert rows[1]["level"] == "E" and rows[1]["src"] == "libs.jbeam" and "rf5l" in rows[1]["msg"]
        assert it.read_log(td / "missing.log") == []
        assert it.NOISE.search("D3D12MA warning") and not it.NOISE.search("missing node")
        mods = td / "mods"
        it.build_harness(mods, {"model": "covet", "config": "vehicles/covet/x.pc"})
        root = mods / "unpacked" / "bgtest_harness"
        for rel in ("lua/ge/extensions/bgtest/harness.lua", "scripts/bgtest_harness/modScript.lua", "bgtest/job.json"):
            assert (root / rel).is_file(), rel
        assert json.loads((root / "bgtest/job.json").read_text(encoding="utf-8"))["model"] == "covet"
        ms = (root / "scripts/bgtest_harness/modScript.lua").read_text(encoding="utf-8")
        assert "setExtensionUnloadMode" in ms
    lua = (ROOT / "scripts" / "ingame" / "harness.lua").read_text(encoding="utf-8")
    for needle in ("bgtest_result.json", "replaceVehicle", "doScreenshot", "screenshot_ok", "spawns"):
        assert needle in lua, needle
    print("[PASS] 11. In-game harness offline checks (log parsing, harness mod layout, job file, screenshot wait)")


def test_generated_pages() -> None:
    """Pipeline diagram images and the log lookup note match their sources."""
    for script in ("canvas_to_svg.py", "build_log_lookup.py"):
        r = subprocess.run([sys.executable, str(ROOT / "scripts" / script), "--check"], capture_output=True, text=True)
        assert r.returncode == 0, f"{script} --check failed: {r.stdout}{r.stderr}"
    faults = json.loads((ROOT / "eval" / "faults" / "faults.json").read_text(encoding="utf-8"))["faults"]
    for f in faults:
        assert (ROOT / "eval" / "faults" / f["mod"]).is_dir(), f["mod"]
    print("[PASS] 12. Generated pages (pipeline SVGs, log lookup note, fault mods present)")


def test_game_diff_offline() -> None:
    """Snapshot and diff on two small made-up indexes; coverage table and update report helpers."""
    import importlib.util, tempfile
    spec = importlib.util.spec_from_file_location("game_diff", ROOT / "scripts" / "game_diff.py")
    gd = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(gd)

    def make(ref: Path, version: str, parts: dict, configs: list, controllers: list, extra_vehicle: bool):
        (ref / "vehicles").mkdir(parents=True)
        (ref / "manifest.json").write_text(json.dumps({"game_version": version, "tool_version": "t"}), encoding="utf-8")
        doc = {"model": "car", "origin": "vanilla", "default_config": configs[0],
               "configs": {c: {} for c in configs},
               "parts": {n: {"slotType": st, "nodes": "4", "beams": "6", "sections": {"nodes": 4, "beams": 6}}
                         for n, st in parts.items()}}
        (ref / "vehicles" / "car.json").write_text(json.dumps(doc), encoding="utf-8")
        if extra_vehicle:
            (ref / "vehicles" / "truck.json").write_text(json.dumps({"model": "truck", "parts": {}, "configs": {}}), encoding="utf-8")
        (ref / "controllers.json").write_text(json.dumps(controllers), encoding="utf-8")
        (ref / "electrics.json").write_text(json.dumps({"names": ["rpm", "wheelspeed"]}), encoding="utf-8")
        (ref / "levels.json").write_text(json.dumps({"classes": {"TSStatic": 3}, "fields": {"TSStatic": {"shapeName": 3}}}), encoding="utf-8")

    with tempfile.TemporaryDirectory() as td:
        td = Path(td)
        make(td / "old", "1.0", {"car_body": "car_body", "car_hood": "car_hood"}, ["base"], ["a"], False)
        make(td / "new", "1.1", {"car_body": "car_body", "car_hood": ["car_hood", "car_hood_alt"], "car_wing": "car_wing"},
             ["base", "sport"], ["a", "b"], True)
        snap = gd.write_snapshot(td / "old")
        assert snap.name == "1.0.json.gz" and gd.load(snap)["game_version"] == "1.0"
        d = gd.diff(gd.load(snap), gd.load(td / "new"))
        t = d["totals"]
        assert d["vehicles"]["added"] == ["truck"], d["vehicles"]
        assert t["parts_added"] == 1 and t["parts_slot_type_changed"] == 1 and t["configs_added"] == 1, t
        assert d["controllers"]["added"] == ["b"]
        assert "car_wing" in d["changed_vehicles"]["car"]["slot_types"]["added"]
        text = gd.render(d)
        assert "1.0 to 1.1" in text and "truck" in text
        r = subprocess.run([sys.executable, str(ROOT / "scripts" / "beamgraph.py"), "diff", str(snap), str(td / "new"), "--json"],
                           capture_output=True, text=True)
        assert r.returncode == 0 and json.loads(r.stdout)["new"] == "1.1", r.stderr
    spec = importlib.util.spec_from_file_location("game_update", ROOT / "scripts" / "game_update.py")
    gu = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(gu)
    before = {"records": [{"id": "x", "title": "X", "messages": [{"message": "table: 0x1234 took 12 ms"}]}]}
    after = {"records": [{"id": "x", "title": "X", "messages": [{"message": "table: 0x9999 took 15 ms"}]}]}
    assert gu.log_message_change(before, after) == []
    after["records"][0]["messages"].append({"message": "new error"})
    assert gu.log_message_change(before, after) == ["x (X)"]
    r = subprocess.run([sys.executable, str(ROOT / "scripts" / "build_coverage.py"), "--check"], capture_output=True, text=True)
    assert r.returncode == 0, r.stdout + r.stderr
    print("[PASS] 13. Game diff and update routine offline checks (snapshot, diff, CLI, log comparison, coverage table)")


def test_claim_records() -> None:
    """The real claim records pass the source check; made-up broken records are each caught."""
    import tempfile
    import build_sources as bs
    assert bs.check_claims() == [], bs.check_claims()[:5]
    with tempfile.TemporaryDirectory() as td:
        vault = Path(td)
        (vault / "Note.md").write_text("x", encoding="utf-8")
        cdir = vault / "sources" / "claims"
        cdir.mkdir(parents=True)
        base = {"note": "Note.md", "claim": "c", "evidence": "e"}
        claims = [
            dict(base, id="t-1", status="confirmed", source_type="official-docs", source_url="https://example.org"),
            dict(base, id="t-2", status="confirmed", source_type="official-docs", source_url=None),
            dict(base, id="t-3", status="partly", source_type="install", source_section=None),
            dict(base, id="t-4", status="unverified", source_type="none"),
            dict(base, id="t-5", status="maybe", source_type="none"),
            dict(base, id="t-1", status="advice", source_type="none"),
            dict(base, id="t-6", status="advice", source_type="none", note="Missing note.md"),
        ]
        (cdir / "T.json").write_text(json.dumps({"pages_consulted": 3, "claims": claims}), encoding="utf-8")
        errs = bs.check_claims(cdir, vault)
        joined = "\n".join(errs)
        for needle in ("pages_consulted", "t-2: status confirmed needs", "t-3: install claim needs",
                       "t-5: unknown status", "t-1: id also used", "t-6: note"):
            assert needle in joined, (needle, errs)
        assert "t-4" not in joined, errs
        assert len(errs) == 6, errs
    print("[PASS] 14. Claim records: every real record has a source where its status needs one; 6 broken records caught")


def test_install_detection() -> None:
    """Game and user folder detection on made-up Windows and Linux layouts, with Steam libraries and manual paths."""
    import tempfile
    import beamgraph as bg

    def game(at: Path) -> Path:
        (at / "content" / "vehicles").mkdir(parents=True)
        return at

    with tempfile.TemporaryDirectory() as td:
        td = Path(td)
        # Windows: Steam on D:, the game in a second library on E: listed in libraryfolders.vdf
        steam = td / "D" / "Steam"
        (steam / "steamapps").mkdir(parents=True)
        lib = td / "E" / "SteamLibrary"
        g = game(lib / "steamapps" / "common" / "BeamNG.drive")
        escaped = str(lib).replace("\\", "\\\\")
        (steam / "steamapps" / "libraryfolders.vdf").write_text(
            '"libraryfolders"\n{\n "0" { "path" "%s" }\n "1" { "path" "%s" }\n}\n' % (str(steam).replace("\\", "\\\\"), escaped),
            encoding="utf-8")
        found = bg.detect_install(platform="windows", drives=[str(td / "D"), str(td / "C")], env={})
        assert found is not None and found.resolve() == g.resolve(), found
        # manual path wins
        other = game(td / "manual" / "BeamNG.drive")
        assert bg.detect_install(platform="windows", drives=[], env={"BEAMNG_HOME": str(other)}) == other
        assert bg.detect_install(platform="windows", drives=[], env={}) is None

        # Linux: Steam in ~/.steam/steam, the game in an extra library folder
        home = td / "home"
        lsteam = home / ".steam" / "steam"
        (lsteam / "steamapps").mkdir(parents=True)
        llib = td / "games"
        lg = game(llib / "steamapps" / "common" / "BeamNG.drive")
        (lsteam / "steamapps" / "libraryfolders.vdf").write_text(
            '"libraryfolders" { "0" { "path" "%s" } "1" { "path" "%s" } }' % (lsteam.as_posix(), llib.as_posix()), encoding="utf-8")
        found = bg.detect_install(platform="posix", home=home, env={})
        assert found is not None and found.resolve() == lg.resolve(), found

        # Linux user folder: default, then a userFolder relative to the ini
        share = home / ".local" / "share" / "BeamNG"
        (share / "BeamNG.drive" / "current").mkdir(parents=True)
        assert bg.detect_user_folder(platform="posix", home=home, env={}) == share / "BeamNG.drive" / "current"
        (td / "mybeam" / "current").mkdir(parents=True)
        rel = Path("..") / ".." / ".." / ".." / "mybeam"
        (share / "BeamNG.drive.ini").write_text("version = 0.41\nuserFolder = %s\n" % rel.as_posix(), encoding="utf-8")
        u = bg.detect_user_folder(platform="posix", home=home, env={})
        assert u is not None and u.resolve() == (td / "mybeam" / "current").resolve(), u
        (share / "BeamNG.drive.ini").write_text("userFolder =\n", encoding="utf-8")
        assert bg.detect_user_folder(platform="posix", home=home, env={}) == share / "BeamNG.drive" / "current"

        # Windows user folder: absolute userFolder in the ini, and BEAMNG_USER override
        local = td / "LocalAppData"
        (local / "BeamNG").mkdir(parents=True)
        custom = td / "BeamUser"
        (custom / "current").mkdir(parents=True)
        (local / "BeamNG" / "BeamNG.drive.ini").write_text('userFolder = "%s"\n' % custom, encoding="utf-8")
        assert bg.detect_user_folder(platform="windows", env={"LOCALAPPDATA": str(local)}) == custom / "current"
        assert bg.detect_user_folder(platform="windows", env={"LOCALAPPDATA": str(local), "BEAMNG_USER": str(td)}) == td
    print("[PASS] 15. Install detection (Windows and Linux layouts, libraryfolders.vdf, BEAMNG_HOME, BeamNG.drive.ini userFolder, BEAMNG_USER)")


def test_licences() -> None:
    """Every tracked file falls under exactly one licence in LICENSE; the rules sort sample paths correctly."""
    import check_licences as cl
    bad = cl.problems(cl.tracked())
    assert not bad, bad[:10]
    samples = {"07 - Golden Starters/Starter - modScript.lua": ["MIT"],
               "07 - Golden Starters/Golden Starters Index.md": ["CC BY-SA 4.0"],
               "02 - JBeam & Physics/x.md": ["CC BY-SA 4.0"], "examples/beamgraph_kart.zip": ["MIT"],
               "eval/score.py": ["MIT"], "eval/TASKS.md": ["CC BY-SA 4.0"], "eval/faults/a/b.jbeam": ["MIT"],
               "sources/rules.json": ["CC BY-SA 4.0"], "random/file.txt": []}
    for p, want in samples.items():
        assert cl.licence_for(p) == want, (p, cl.licence_for(p))
    tree = {"slot": "car", "part": "car_body", "children": [{"slot": "car_engine", "part": "e", "children": []},
                                                              {"slot": "car_seat", "part": None, "children": []}]}
    import beamgraph as bgm
    assert bgm._stale_config_slots({"parts": {"car_engine": "e", "car_seat": "", "car_old": "x"}}, tree) == ["car_old"]
    print("[PASS] 16. Licences: every tracked file matches exactly one licence rule in LICENSE; stale config slot keys are found")


if __name__ == "__main__":
    test_vault_pipeline()
    test_dogfood_mod()
    test_linter_negative_cases()
    test_build_refs_mock()
    test_linter_crash_resistance()
    test_vehicle_extractor()
    test_content_checks()
    test_rulebook()
    test_index_aware_linting()
    test_electrics_names()
    test_ingame_harness_offline()
    test_generated_pages()
    test_game_diff_offline()
    test_claim_records()
    test_install_detection()
    test_licences()
    print("\nALL BEAMGRAPH v1.9.0-beta QA TESTS PASSED.")
