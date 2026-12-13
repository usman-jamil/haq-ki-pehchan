"""Draw the chapter 3 diagrams.

Run: python3 tools/ch3_figures.py en/figures
English labels are placeholders; the printed edition sets them in Urdu.

Colour note: green, terracotta and saffron carry fixed meanings (checking,
finding, true). The subsets and slips diagrams are about neither, so they
use ink and its tints only.
"""
import itertools
import math
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from ch1_figures import (INK, GREEN, TERRACOTTA, SAFFRON,  # noqa: E402
                         PAPER, SAFFRON_TINT, GREY, svg)
from ch2_figures import (GREEN_TINT, TERRACOTTA_TINT,  # noqa: E402
                         tick, sun, lantern)

INK_TINT = "#E3E6EE"
CITIES = ["Lahore", "Quetta", "Gwadar"]


def text(x, y, s, size=16, colour=INK, anchor="middle", bold=False):
    weight = ' font-weight="bold"' if bold else ""
    return (f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" '
            f'font-size="{size}"{weight} fill="{colour}">{s}</text>')


def bag(x, y, w, h, members):
    """A small drawstring bag holding the given city names."""
    out = [f'<path d="M{x + 14},{y + 16} Q{x + w / 2},{y + 2} {x + w - 14},{y + 16}" '
           f'fill="none" stroke="{INK}" stroke-width="2"/>',
           f'<rect x="{x}" y="{y + 14}" width="{w}" height="{h - 14}" rx="18" '
           f'fill="{INK_TINT}" stroke="{INK}" stroke-width="2"/>',
           f'<line x1="{x + 10}" y1="{y + 24}" x2="{x + w - 10}" y2="{y + 24}" '
           f'stroke="{INK}" stroke-width="1.5" stroke-dasharray="3 4"/>']
    if not members:
        out.append(text(x + w / 2, y + h / 2 + 14, "(empty)", 14, GREY))
    for i, m in enumerate(members):
        ty = y + 50 + i * 21 + (3 - len(members)) * 10
        out.append(text(x + w / 2, ty, m, 15))
    return "".join(out)


def subsets():
    """Figure 3.3: the eight subsets of {Lahore, Quetta, Gwadar}."""
    b = [text(380, 34, "{Lahore, Quetta, Gwadar}: 3 members, 8 subsets",
              19, bold=True)]
    subs = [list(c) for n in range(4) for c in itertools.combinations(CITIES, n)]
    w, h, gap = 160, 120, 24
    for i, s in enumerate(subs):
        col, row = i % 4, i // 4
        x = 28 + col * (w + gap)
        y = 62 + row * (h + 46)
        b.append(bag(x, y, w, h, s))
    b.append(text(380, 382, "Each member is either in or out of a bag: "
                  "2 × 2 × 2 = 8.", 15, GREY))
    return svg(760, 400, b)


# Figure 3.5: which names are on which slip. Diagonal: student meets own name.
SLIPS = [
    {1, 3},     # student 1: own name on
    {1},        # student 2: own name off
    {2, 3, 4},  # student 3: own name on
    set(),      # student 4: own name off
]


def dot(x, y):
    return f'<circle cx="{x}" cy="{y}" r="9" fill="{INK}"/>'


def slips():
    n = len(SLIPS)
    teacher = {k for k in range(1, n + 1) if k not in SLIPS[k - 1]}
    cell, x0, y0 = 62, 250, 96
    b = [text(x0 + n * cell / 2, 36, "Whose names are on each slip", 17,
              bold=True),
         text(x0 + n * cell / 2, 60, "(names of students 1 to 4)", 14, GREY)]
    for c in range(1, n + 1):
        b.append(text(x0 + (c - 0.5) * cell, y0 - 12, str(c), 16, bold=True))
    rows = [(f"Slip of student {r}", SLIPS[r - 1]) for r in range(1, n + 1)]
    rows.append(("The teacher's slip", teacher))
    for r, (label, names) in enumerate(rows):
        y = y0 + r * cell + (22 if r == n else 0)
        bold = r == n
        b.append(text(x0 - 16, y + cell / 2 + 6, label, 15, anchor="end",
                      bold=bold))
        for c in range(1, n + 1):
            x = x0 + (c - 1) * cell
            own = r < n and c == r + 1
            fill = INK_TINT if own else PAPER
            b.append(f'<rect x="{x}" y="{y}" width="{cell}" height="{cell}" '
                     f'fill="{fill}" stroke="{INK}" stroke-width="1.2"/>')
            if c in names:
                b.append(dot(x + cell / 2, y + cell / 2))
        if r == n:
            b.append(f'<rect x="{x0}" y="{y}" width="{n * cell}" '
                     f'height="{cell}" fill="none" stroke="{INK}" '
                     f'stroke-width="3.5"/>')
    # Second pass, so the thick outlines of the shaded squares stay on top.
    for r in range(n):
        b.append(f'<rect x="{x0 + r * cell}" y="{y0 + r * cell}" '
                 f'width="{cell}" height="{cell}" fill="none" stroke="{INK}" '
                 f'stroke-width="3.5"/>')
    ty = y0 + n * cell + 22
    note_y = ty + cell + 40
    b.append(text(310, note_y,
                  "Shaded squares: each student meets their own name.",
                  15, GREY))
    b.append(text(310, note_y + 24,
                  "The teacher's slip flips every shaded square,", 15, GREY))
    b.append(text(310, note_y + 48,
                  "so it differs from every slip.", 15, GREY))
    return svg(620, note_y + 70, b)


def eye(x, y):
    return (f'<path d="M{x - 26},{y} Q{x},{y - 22} {x + 26},{y} '
            f'Q{x},{y + 22} {x - 26},{y} Z" fill="{PAPER}" stroke="{INK}" '
            f'stroke-width="2.5"/>'
            f'<circle cx="{x}" cy="{y}" r="8" fill="{INK}"/>')


def bridge():
    """Figure 3.6: the three layers, with the bridge from checked to true."""
    b = []
    cx = 300
    b.append(f'<ellipse cx="{cx}" cy="250" rx="280" ry="210" '
             f'fill="{SAFFRON_TINT}" stroke="{SAFFRON}" stroke-width="3"/>')
    b.append(sun(cx - 70, 80))
    b.append(text(cx - 40, 87, "True", 20, anchor="start", bold=True))
    b.append(f'<ellipse cx="{cx}" cy="285" rx="200" ry="150" '
             f'fill="{GREEN_TINT}" stroke="{GREEN}" stroke-width="3"/>')
    b.append(tick(cx - 105, 175))
    b.append(text(cx - 88, 182, "Checked (proved)", 19, GREEN, "start", True))
    b.append(f'<ellipse cx="{cx}" cy="330" rx="100" ry="70" '
             f'fill="{TERRACOTTA_TINT}" stroke="{TERRACOTTA}" stroke-width="3"/>')
    b.append(lantern(cx - 30, 328))
    b.append(text(cx - 12, 336, "Found", 19, TERRACOTTA, "start", True))
    # The bridge: an ink arrow from inside "checked" out into "true".
    x1, y1, x2, y2 = cx + 120, 250, cx + 228, 172
    qx, qy = x1 + 70, y1 - 10
    dx, dy = x2 - qx, y2 - qy
    d = math.hypot(dx, dy)
    ux, uy = dx / d, dy / d
    bx, by = x2 - 16 * ux, y2 - 16 * uy  # base of the arrowhead
    b.append(f'<path d="M{x1},{y1} Q{qx},{qy} {bx:.1f},{by:.1f}" '
             f'fill="none" stroke="{INK}" stroke-width="3"/>')
    b.append(f'<polygon points="{x2},{y2} {bx - 7 * uy:.1f},{by + 7 * ux:.1f} '
             f'{bx + 7 * uy:.1f},{by - 7 * ux:.1f}" fill="{INK}"/>')
    # Labels for the bridge, set outside the layers so they sit on no line.
    lx = 610
    b.append(f'<rect x="{lx - 6}" y="60" width="216" height="58" rx="10" '
             f'fill="{PAPER}" stroke="{INK}" stroke-width="2"/>')
    b.append(text(lx + 102, 84, "Whatever checks out", 15, bold=True))
    b.append(text(lx + 102, 106, "is true", 15, bold=True))
    b.append(f'<line x1="{lx - 6}" y1="100" x2="{x2 + 6}" y2="{y2 - 4}" '
             f'stroke="{INK}" stroke-width="1.5"/>')
    b.append(text(lx + 102, 150, "Cannot be proved from", 14, GREY))
    b.append(text(lx + 102, 170, "inside the rules", 14, GREY))
    # The eye, outside every layer.
    ex, ey = lx + 102, 300
    b.append(eye(ex, ey))
    b.append(f'<line x1="{ex - 30}" y1="{ey - 6}" x2="{x1 + 80}" y2="{y1 - 14}" '
             f'stroke="{INK}" stroke-width="1.5" stroke-dasharray="5 5"/>')
    b.append(text(ex, ey + 46, "Assumed", 15, bold=True))
    b.append(text(ex, ey + 66, "from outside", 15, bold=True))
    return svg(840, 480, b)


if __name__ == "__main__":
    out = sys.argv[1]
    files = {
        "ch3-subsets.svg": subsets(),
        "ch3-slips.svg": slips(),
        "ch3-bridge.svg": bridge(),
    }
    for name, body in files.items():
        with open(os.path.join(out, name), "w", encoding="utf-8") as f:
            f.write(body)
        print("wrote", name)
