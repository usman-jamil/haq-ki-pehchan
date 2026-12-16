"""Draw the chapter 2 diagrams.

Run: python3 tools/ch2_figures.py en/figures
English labels are placeholders; the printed edition sets them in Urdu.
"""
import math
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from ch1_figures import (FONT, INK, GREEN, TERRACOTTA, SAFFRON,  # noqa: E402
                         PAPER, SAFFRON_TINT, GREY, svg)

GREEN_TINT = "#D6E5DB"
TERRACOTTA_TINT = "#F1DCD3"


def tick(x, y, s=1.0, colour=GREEN):
    return (f'<path d="M{x - 9 * s:.1f},{y:.1f} l{6 * s:.1f},{7 * s:.1f} '
            f'l{12 * s:.1f},{-14 * s:.1f}" fill="none" stroke="{colour}" '
            f'stroke-width="{4 * s:.1f}" stroke-linecap="round" '
            f'stroke-linejoin="round"/>')


def cross(x, y, s=1.0, colour=INK):
    d = 8 * s
    return (f'<path d="M{x - d},{y - d} L{x + d},{y + d} M{x + d},{y - d} '
            f'L{x - d},{y + d}" stroke="{colour}" stroke-width="{4 * s:.1f}" '
            f'stroke-linecap="round"/>')


def sun(x, y, r=11):
    rays = []
    for i in range(8):
        a = math.radians(i * 45)
        rays.append(f'<line x1="{x + (r + 4) * math.cos(a):.1f}" '
                    f'y1="{y + (r + 4) * math.sin(a):.1f}" '
                    f'x2="{x + (r + 10) * math.cos(a):.1f}" '
                    f'y2="{y + (r + 10) * math.sin(a):.1f}" stroke="{SAFFRON}" '
                    f'stroke-width="3" stroke-linecap="round"/>')
    return (f'<circle cx="{x}" cy="{y}" r="{r}" fill="{SAFFRON}" '
            f'stroke="{INK}" stroke-width="1.5"/>' + "".join(rays))


def lantern(x, y):
    return (f'<path d="M{x - 5},{y - 14} a5,5 0 0 1 10,0" fill="none" '
            f'stroke="{INK}" stroke-width="2"/>'
            f'<rect x="{x - 8}" y="{y - 12}" width="16" height="22" rx="3" '
            f'fill="{SAFFRON_TINT}" stroke="{TERRACOTTA}" stroke-width="2.5"/>'
            f'<path d="M{x},{y - 6} q4,6 0,10 q-4,-4 0,-10" fill="{SAFFRON}"/>')


def box(x, y, w, h, lines, stroke=INK, fill=PAPER, colour=INK, bold=False):
    out = [f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="10" '
           f'fill="{fill}" stroke="{stroke}" stroke-width="2"/>']
    n = len(lines)
    for i, line in enumerate(lines):
        ty = y + h / 2 + (i - (n - 1) / 2) * 22 + 6
        weight = ' font-weight="bold"' if bold else ""
        out.append(f'<text x="{x + w / 2}" y="{ty:.1f}" text-anchor="middle" '
                   f'font-size="17"{weight} fill="{colour}">{line}</text>')
    return "".join(out)


def arrow(x1, y1, x2, y2, label=None, lx=0):
    out = [f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2 - 8}" '
           f'stroke="{INK}" stroke-width="2"/>',
           f'<polygon points="{x2 - 6},{y2 - 10} {x2 + 6},{y2 - 10} {x2},{y2}" '
           f'fill="{INK}"/>']
    if label:
        out.append(f'<text x="{(x1 + x2) / 2 + lx}" y="{(y1 + y2) / 2 + 5}" '
                   f'text-anchor="middle" font-size="16" font-weight="bold" '
                   f'fill="{INK}">{label}</text>')
    return "".join(out)


def two_cases():
    b = []
    b.append(box(130, 20, 340, 56, ["“This statement cannot be proved.”"],
                 fill=SAFFRON_TINT, bold=True))
    b.append(arrow(300, 76, 300, 112))
    b.append(box(170, 112, 260, 50, ["Can the rules prove it?"]))
    b.append(arrow(240, 162, 150, 222, "Yes", lx=-38))
    b.append(arrow(360, 162, 450, 222, "No", lx=34))
    # Left branch: impossible.
    b.append(box(30, 222, 240, 80, ["Then the rules have", "proved something false."]))
    b.append(arrow(150, 302, 150, 340))
    b.append(box(30, 340, 240, 70, ["Impossible: we assumed", "they never do."],
                 fill=PAPER))
    b.append(f'<circle cx="34" cy="344" r="16" fill="{PAPER}" stroke="{INK}" '
             f'stroke-width="2"/>')
    b.append(cross(34, 344, 0.8))
    # Right branch: true and beyond proof.
    # Plain ink: true but not proved, so no green (green means checked).
    b.append(box(330, 222, 240, 80, ["Then what it says", "is true."]))
    b.append(arrow(450, 302, 450, 340))
    b.append(box(330, 340, 240, 70, ["True, and", "beyond proof."],
                 fill=SAFFRON_TINT, bold=True))
    b.append(f'<circle cx="334" cy="344" r="22" fill="{PAPER}" stroke="{INK}" '
             f'stroke-width="2"/>')
    b.append(sun(334, 344, 8))
    b.append(f'<text x="300" y="450" text-anchor="middle" font-size="14" '
             f'fill="{GREY}">Assumption: the rules never prove anything false.'
             f'</text>')
    return svg(600, 470, b)


def three_layers():
    b = []
    cx = 300
    # Outer: true.
    b.append(f'<ellipse cx="{cx}" cy="250" rx="280" ry="210" fill="{SAFFRON_TINT}" '
             f'stroke="{SAFFRON}" stroke-width="3"/>')
    b.append(sun(cx - 70, 80))
    b.append(f'<text x="{cx - 40}" y="87" font-size="20" font-weight="bold" '
             f'fill="{INK}">True</text>')
    # Middle: checked / proved.
    b.append(f'<ellipse cx="{cx}" cy="285" rx="200" ry="150" fill="{GREEN_TINT}" '
             f'stroke="{GREEN}" stroke-width="3"/>')
    b.append(tick(cx - 105, 175))
    b.append(f'<text x="{cx - 88}" y="182" font-size="19" font-weight="bold" '
             f'fill="{GREEN}">Checked (step by step)</text>')
    # Inner: found.
    b.append(f'<ellipse cx="{cx}" cy="320" rx="110" ry="80" fill="{TERRACOTTA_TINT}" '
             f'stroke="{TERRACOTTA}" stroke-width="3"/>')
    b.append(lantern(cx - 78, 318))
    b.append(f'<text x="{cx - 60}" y="326" font-size="19" font-weight="bold" '
             f'fill="{TERRACOTTA}">Found quickly</text>')
    # Gap markers.
    b.append(f'<circle cx="{cx + 110}" cy="320" r="16" fill="{PAPER}" '
             f'stroke="{INK}" stroke-width="2"/>'
             f'<text x="{cx + 110}" y="327" text-anchor="middle" font-size="20" '
             f'font-weight="bold" fill="{INK}">?</text>')
    b.append(f'<text x="{cx + 132}" y="326" font-size="15" fill="{INK}">'
             f'unknown</text>')
    b.append(f'<rect x="{cx + 128}" y="104" width="166" height="46" rx="12" '
             f'fill="{INK}"/>')
    for i, line in enumerate(["No one set of rules", "reaches all of it"]):
        b.append(f'<text x="{cx + 211}" y="{123 + i * 18}" text-anchor="middle" '
                 f'font-size="13" font-weight="bold" fill="{PAPER}">{line}</text>')
    b.append(f'<line x1="{cx + 175}" y1="150" x2="{cx + 158}" y2="197" '
             f'stroke="{INK}" stroke-width="2"/>')
    # The soundness note on the outer border (13.3 of the revision proposal).
    for i, line in enumerate(["if the rules never", "prove anything false"]):
        b.append(f'<text x="{cx + 211}" y="{72 + i * 16}" text-anchor="middle" '
                 f'font-size="12" font-style="italic" fill="{INK}">{line}</text>')
    b.append(f'<text x="{cx}" y="500" text-anchor="middle" font-size="14" '
             f'font-style="italic" fill="{INK}">A picture of how the ideas '
             f'sit, not a theorem</text>')
    return svg(600, 520, b)


if __name__ == "__main__":
    out = sys.argv[1]
    files = {
        "ch2-two-cases.svg": two_cases(),
        "ch2-three-layers.svg": three_layers(),
    }
    for name, text in files.items():
        with open(os.path.join(out, name), "w", encoding="utf-8") as f:
            f.write(text)
        print("wrote", name)
