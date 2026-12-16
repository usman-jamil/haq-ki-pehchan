"""Draw the chapter 6 diagrams.

Run: python3 tools/ch6_figures.py en/figures
English labels are placeholders; the printed edition sets them in Urdu.

Colour note: green, terracotta and saffron carry fixed meanings (checking,
finding, true). Figure 6.2 is about the standing of each step, so it uses
ink only, with the standings told apart by shape (solid, outlined,
dashed, dash-dot, dotted), never by colour alone. Figure 6.3 uses green for "proved" and
saffron for "true", as in figure 2.6.
"""
import math
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from ch1_figures import (INK, GREEN, SAFFRON,  # noqa: E402
                         PAPER, SAFFRON_TINT, GREY, svg)
from ch2_figures import GREEN_TINT, tick, sun  # noqa: E402
from ch3_figures import INK_TINT, text  # noqa: E402

STEPS = [
    ("1", ["Finding may be", "harder than checking"], "Unproven", "open"),
    ("2", ["In mathematics, truth", "is larger than proof"], "Proven", "proven"),
    ("3", ["Rules cannot prove", "they are consistent"], "Proven", "proven"),
    ("4", ["No machine", "escapes this"], "Proven", "proven"),
    ("5", ["Truth may reach", "past a method"], "Argued", "parallel"),
    ("6", ["Some truth may be", "beyond comprehension"], "Widely held", "agreed"),
    ("7", ["Signs could point", "to a Creator"], "A step of faith", "faith"),
]


def pill(x, y, label, kind):
    w = 140
    if kind == "proven":
        return (f'<rect x="{x - w / 2}" y="{y}" width="{w}" height="28" '
                f'rx="14" fill="{INK}"/>'
                + text(x, y + 19, label, 14, PAPER, bold=True))
    dash = {"open": "", "parallel": ' stroke-dasharray="6 4"',
            "agreed": ' stroke-dasharray="10 4 2 4"',
            "faith": ' stroke-dasharray="2 4"'}[kind]
    return (f'<rect x="{x - w / 2}" y="{y}" width="{w}" height="28" rx="14" '
            f'fill="{PAPER}" stroke="{INK}" stroke-width="2"{dash}/>'
            + text(x, y + 19, label, 14, bold=True))


def path():
    """Figure 7.1 (was 6.2, then I.2): the path as seven stepping stones."""
    b = []
    xs = [85, 235, 385, 535, 685, 835, 1035]
    ys = [70] * 7
    for i, (n, lines, standing, kind) in enumerate(STEPS):
        x, y = xs[i], ys[i]
        fill = INK_TINT if kind != "faith" else PAPER
        dash = ' stroke-dasharray="7 5"' if kind == "faith" else ""
        b.append(f'<ellipse cx="{x}" cy="{y + 52}" rx="66" ry="20" '
                 f'fill="{fill}" stroke="{INK}" stroke-width="2"{dash}/>')
        b.append(f'<circle cx="{x}" cy="{y}" r="17" fill="{PAPER}" '
                 f'stroke="{INK}" stroke-width="2"/>')
        b.append(text(x, y + 6, n, 17, bold=True))
        for k, line in enumerate(lines):
            b.append(text(x, y + 98 + k * 20, line, 14))
        b.append(pill(x, y + 136, standing, kind))
    # The gap before the seventh step.
    b.append(f'<line x1="935" y1="50" x2="935" y2="240" stroke="{INK}" '
             f'stroke-width="1.5" stroke-dasharray="4 6"/>')
    b.append(text(935, 36, "a gap", 14, GREY))
    b.append(text(560, 280, "Steps 2 to 4 are mathematics. Step 5 leaves it. "
                  "Step 6 is widely held, not a theorem. Step 7 is not a result.", 14,
                  GREY))
    return svg(1120, 300, b)


def star(x, y, r=11):
    pts = []
    for k in range(10):
        rr = r if k % 2 == 0 else r * 0.45
        a = math.radians(-90 + 36 * k)
        pts.append(f"{x + rr * math.cos(a):.1f},{y + rr * math.sin(a):.1f}")
    return (f'<polygon points="{" ".join(pts)}" fill="{INK}" '
            f'stroke="{INK}" stroke-width="1"/>')


def step():
    """Figure 6.1 (was 6.3, then I.6): beyond proof, and beyond comprehension."""
    b = []
    cx, cy = 330, 260
    # True: larger than understanding. Inside part solid, outside dashed.
    b.append('<defs><clipPath id="u"><circle cx="330" cy="260" r="190"/>'
             '</clipPath><mask id="out"><rect width="900" height="520" '
             'fill="white"/><circle cx="330" cy="260" r="190" fill="black"/>'
             '</mask></defs>')
    b.append(f'<ellipse cx="{cx + 140}" cy="{cy}" rx="300" ry="225" '
             f'fill="{SAFFRON_TINT}" opacity="0.45" stroke="{SAFFRON}" '
             f'stroke-width="3" stroke-dasharray="10 8" mask="url(#out)"/>')
    b.append(f'<ellipse cx="{cx + 140}" cy="{cy}" rx="300" ry="225" '
             f'fill="{SAFFRON_TINT}" stroke="{SAFFRON}" stroke-width="3" '
             f'clip-path="url(#u)"/>')
    # Understanding: a firm ink circle.
    b.append(f'<circle cx="{cx}" cy="{cy}" r="190" fill="none" '
             f'stroke="{INK}" stroke-width="3"/>')
    b.append(text(cx - 60, cy - 205, "What we can understand", 17, bold=True))
    # Proved, inside.
    b.append(f'<ellipse cx="{cx - 30}" cy="{cy + 30}" rx="105" ry="75" '
             f'fill="{GREEN_TINT}" stroke="{GREEN}" stroke-width="3"/>')
    b.append(tick(cx - 80, cy + 30))
    b.append(text(cx - 62, cy + 37, "Proved", 18, GREEN, "start", True))
    # Gödel's statement: outside proved, inside understanding.
    gx, gy = cx + 120, cy - 40
    b.append(star(gx, gy))
    b.append(text(gx, gy + 32, "Beyond proof,", 14, bold=True))
    b.append(text(gx, gy + 50, "recognised", 14, bold=True))
    b.append(text(gx, gy + 68, "for a reason", 14, bold=True))
    # Sun for true, inside the understood part.
    b.append(sun(cx - 70, cy - 105, 10))
    b.append(text(cx - 52, cy - 99, "True", 17, anchor="start", bold=True))
    # Label for the part beyond.
    lx = 740
    b.append(f'<line x1="{lx - 8}" y1="120" x2="680" y2="200" stroke="{INK}" '
             f'stroke-width="1.5"/>'
             f'<circle cx="680" cy="200" r="4" fill="{INK}"/>')
    b.append(text(lx, 96, "Beyond comprehension:", 15, anchor="start",
                  bold=True))
    b.append(text(lx, 118, "held by many,", 15, anchor="start"))
    b.append(text(lx, 138, "not a theorem", 15, anchor="start"))
    return svg(960, 520, b)


if __name__ == "__main__":
    out = sys.argv[1]
    files = {
        "ch6-path.svg": path(),
        "ch6-step.svg": step(),
    }
    for name, body in files.items():
        with open(os.path.join(out, name), "w", encoding="utf-8") as f:
            f.write(body)
        print("wrote", name)
