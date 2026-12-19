#!/usr/bin/env python3
"""Draw each Obsidian canvas in `99 - Templates & Canvases/` as an SVG picture.

The website (Quartz) cannot show `.canvas` files, so the pipeline diagrams are also kept as SVG in
`99 - Templates & Canvases/images/`, drawn from the canvases themselves: boxes are the notes the
canvas links, grey frames are its groups, arrows are its edges with their labels.

    python scripts/canvas_to_svg.py          # write the SVGs
    python scripts/canvas_to_svg.py --check  # exit 1 if an SVG is missing or out of date
Standard library only. MIT licence.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path
from xml.sax.saxutils import escape

ROOT = Path(__file__).resolve().parent.parent
CANVAS_DIR = ROOT / "99 - Templates & Canvases"
OUT = CANVAS_DIR / "images"

# Obsidian's preset canvas colours 1-6
COLORS = {"1": "#e5484d", "2": "#f0883e", "3": "#e0b000", "4": "#30a46c", "5": "#0b9fc4", "6": "#8e4ec6"}
PAD = 30
FONT = "Segoe UI, Helvetica, Arial, sans-serif"


def wrap(text: str, width_px: float, size: float) -> list[str]:
    per_line = max(8, int(width_px / (size * 0.55)))
    words, lines, cur = text.split(), [], ""
    for w in words:
        if cur and len(cur) + 1 + len(w) > per_line:
            lines.append(cur)
            cur = w
        else:
            cur = (cur + " " + w).strip()
    if cur:
        lines.append(cur)
    return lines


def side_point(n: dict, side: str) -> tuple[float, float]:
    x, y, w, h = n["x"], n["y"], n["width"], n["height"]
    return {"top": (x + w / 2, y), "bottom": (x + w / 2, y + h), "left": (x, y + h / 2),
            "right": (x + w, y + h / 2)}.get(side, (x + w / 2, y + h / 2))


def nearest_sides(a: dict, b: dict) -> tuple[str, str]:
    ax, ay = a["x"] + a["width"] / 2, a["y"] + a["height"] / 2
    bx, by = b["x"] + b["width"] / 2, b["y"] + b["height"] / 2
    if abs(bx - ax) > abs(by - ay):
        return ("right", "left") if bx > ax else ("left", "right")
    return ("bottom", "top") if by > ay else ("top", "bottom")


def control(p: tuple[float, float], side: str, d: float = 60) -> tuple[float, float]:
    dx, dy = {"top": (0, -d), "bottom": (0, d), "left": (-d, 0), "right": (d, 0)}.get(side, (0, 0))
    return p[0] + dx, p[1] + dy


def render(canvas: Path) -> str:
    data = json.loads(canvas.read_text(encoding="utf-8"))
    nodes = data.get("nodes", [])
    by_id = {n["id"]: n for n in nodes}
    x0 = min(n["x"] for n in nodes) - PAD
    y0 = min(n["y"] for n in nodes) - PAD - 40
    x1 = max(n["x"] + n["width"] for n in nodes) + PAD
    y1 = max(n["y"] + n["height"] for n in nodes) + PAD
    W, H = x1 - x0, y1 - y0
    title = canvas.stem
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{x0} {y0} {W} {H}" width="{W}" height="{H}" '
           f'font-family="{FONT}" role="img" aria-label="{escape(title)}">',
           f"<title>{escape(title)}</title>",
           '<defs><marker id="arrow" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" '
           'orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="#555"/></marker></defs>',
           f'<rect x="{x0}" y="{y0}" width="{W}" height="{H}" fill="#ffffff"/>',
           f'<text x="{x0 + PAD}" y="{y0 + 32}" font-size="22" font-weight="700" fill="#222">{escape(title)}</text>']
    for n in nodes:
        if n["type"] != "group":
            continue
        col = COLORS.get(str(n.get("color", "")), "#888")
        out.append(f'<rect x="{n["x"]}" y="{n["y"]}" width="{n["width"]}" height="{n["height"]}" rx="14" '
                   f'fill="{col}" fill-opacity="0.08" stroke="{col}" stroke-width="2"/>')
        out.append(f'<text x="{n["x"] + 14}" y="{n["y"] + 24}" font-size="15" font-weight="600" fill="{col}">'
                   f'{escape(n.get("label", ""))}</text>')
    for e in data.get("edges", []):
        a, b = by_id.get(e["fromNode"]), by_id.get(e["toNode"])
        if not a or not b:
            continue
        sa, sb = nearest_sides(a, b)
        sa, sb = e.get("fromSide", sa), e.get("toSide", sb)
        p, q = side_point(a, sa), side_point(b, sb)
        c1, c2 = control(p, sa), control(q, sb)
        out.append(f'<path d="M{p[0]},{p[1]} C{c1[0]},{c1[1]} {c2[0]},{c2[1]} {q[0]},{q[1]}" fill="none" '
                   f'stroke="#555" stroke-width="2" marker-end="url(#arrow)"/>')
        if e.get("label"):
            mx = (p[0] + 3 * c1[0] + 3 * c2[0] + q[0]) / 8
            my = (p[1] + 3 * c1[1] + 3 * c2[1] + q[1]) / 8
            lab = escape(e["label"])
            w = len(e["label"]) * 7 + 12
            out.append(f'<rect x="{mx - w / 2}" y="{my - 11}" width="{w}" height="20" rx="4" fill="#fff" '
                       f'fill-opacity="0.92" stroke="#ccc"/>')
            out.append(f'<text x="{mx}" y="{my + 4}" font-size="12" text-anchor="middle" fill="#333">{lab}</text>')
    for n in nodes:
        if n["type"] == "group":
            continue
        if n["type"] == "file":
            path = Path(n["file"])
            head, sub = path.stem, path.parent.name.split(" - ", 1)[-1]
        else:
            head, sub = (n.get("text") or n.get("label") or "").splitlines()[0].lstrip("# "), ""
        out.append(f'<rect x="{n["x"]}" y="{n["y"]}" width="{n["width"]}" height="{n["height"]}" rx="10" '
                   f'fill="#fbfbfd" stroke="#4a4a5a" stroke-width="1.5"/>')
        lines = wrap(head, n["width"] - 24, 16)
        ty = n["y"] + n["height"] / 2 - (len(lines) - 1) * 10 - (8 if sub else 0)
        for i, line in enumerate(lines):
            out.append(f'<text x="{n["x"] + n["width"] / 2}" y="{ty + i * 20 + 5}" font-size="16" font-weight="600" '
                       f'text-anchor="middle" fill="#1d1d28">{escape(line)}</text>')
        if sub:
            out.append(f'<text x="{n["x"] + n["width"] / 2}" y="{ty + len(lines) * 20 + 8}" font-size="12" '
                       f'text-anchor="middle" fill="#666">{escape(sub)}</text>')
    out.append("</svg>")
    return "\n".join(out) + "\n"


def main() -> int:
    check = "--check" in sys.argv
    OUT.mkdir(exist_ok=True)
    stale = []
    for canvas in sorted(CANVAS_DIR.glob("*.canvas")):
        svg = render(canvas)
        dst = OUT / (canvas.stem + ".svg")
        if check:
            if not dst.exists() or dst.read_text(encoding="utf-8") != svg:
                stale.append(dst.name)
        else:
            dst.write_text(svg, encoding="utf-8", newline="\n")
            print("[OK]", dst.relative_to(ROOT))
    if stale:
        print("[!] out of date, run python scripts/canvas_to_svg.py:", ", ".join(stale))
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
