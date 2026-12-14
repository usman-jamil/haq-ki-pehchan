"""Draw the chapter 4 diagrams.

Run: python3 tools/ch4_figures.py en/figures
English labels are placeholders; the printed edition sets them in Urdu.

Colour note: green, terracotta and saffron carry fixed meanings (checking,
finding, true). Figures 4.2 and 4.3 are about neither, so they use ink and
its tints only. Figure 4.5 is the three layers and uses all three.
"""
import math
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from ch1_figures import (INK, GREEN, TERRACOTTA, SAFFRON,  # noqa: E402
                         PAPER, SAFFRON_TINT, GREY, svg)
from ch2_figures import (GREEN_TINT, TERRACOTTA_TINT,  # noqa: E402
                         tick, sun, lantern, box, arrow)
from ch3_figures import INK_TINT, text  # noqa: E402


def loop_arrow(x, y, r=20):
    """A circular arrow: going round for ever."""
    a0, a1 = math.radians(-60), math.radians(240)
    sx, sy = x + r * math.cos(a0), y + r * math.sin(a0)
    ex, ey = x + r * math.cos(a1), y + r * math.sin(a1)
    return (f'<path d="M{sx:.1f},{sy:.1f} A{r},{r} 0 1 1 {ex:.1f},{ey:.1f}" '
            f'fill="none" stroke="{INK}" stroke-width="3"/>'
            f'<polygon points="{sx - 7:.1f},{sy - 3:.1f} {sx + 5:.1f},{sy - 9:.1f} '
            f'{sx + 3:.1f},{sy + 5:.1f}" fill="{INK}"/>')


def stop_bar(x, y):
    """A stop sign: an octagon with a bar."""
    pts = " ".join(f"{x + 20 * math.cos(math.radians(22.5 + 45 * k)):.1f},"
                   f"{y + 20 * math.sin(math.radians(22.5 + 45 * k)):.1f}"
                   for k in range(8))
    return (f'<polygon points="{pts}" fill="{PAPER}" stroke="{INK}" '
            f'stroke-width="3"/>'
            f'<rect x="{x - 11}" y="{y - 3}" width="22" height="6" '
            f'fill="{INK}"/>')


def ulta():
    """Figure 4.2: how Ulta works."""
    b = []
    b.append(box(170, 20, 260, 50, ["Ulta reads a program"], fill=INK_TINT,
                 bold=True))
    b.append(arrow(300, 70, 300, 104))
    b.append(box(110, 104, 380, 72, ["Ulta asks the checker: “Will this",
                                     "program finish if it reads its own text?”"]))
    b.append(arrow(230, 176, 150, 236))
    b.append(arrow(370, 176, 450, 236))
    b.append(box(30, 236, 240, 50, ["Checker: “it finishes”"]))
    b.append(box(330, 236, 240, 50, ["Checker: “it never finishes”"]))
    b.append(arrow(150, 286, 150, 320))
    b.append(arrow(450, 286, 450, 320))
    b.append(box(30, 320, 240, 66, ["Ulta loops", "for ever"], bold=True))
    b.append(loop_arrow(72, 353))
    b.append(box(330, 320, 240, 66, ["Ulta stops", "at once"], bold=True))
    b.append(stop_bar(372, 353))
    b.append(f'<rect x="30" y="412" width="540" height="62" rx="10" '
             f'fill="{INK_TINT}" stroke="{INK}" stroke-width="2"/>')
    b.append(text(300, 438, "Give Ulta its own text: it does the opposite", 16,
                  bold=True))
    b.append(text(300, 461, "of whatever the checker says about it.", 16,
                  bold=True))
    return svg(600, 492, b)


def two_limits():
    """Figure 4.3: limits time can fix, and limits time cannot fix."""
    b = []
    # Left panel.
    b.append(f'<rect x="20" y="20" width="400" height="330" rx="14" '
             f'fill="{PAPER}" stroke="{INK}" stroke-width="2"/>')
    b.append(text(220, 56, "Limits of time", 19, bold=True))
    b.append(text(220, 80, "30 cities: a finite list of routes", 15, GREY))
    # A long row of route cards running into the distance.
    x, w = 44, 26
    for i in range(14):
        s = 1 - i * 0.045
        cw, ch = w * s, 38 * s
        b.append(f'<rect x="{x:.1f}" y="{150 - ch / 2:.1f}" width="{cw:.1f}" '
                 f'height="{ch:.1f}" rx="3" fill="{INK_TINT}" stroke="{INK}" '
                 f'stroke-width="1.5"/>')
        x += cw + 4
    b.append(text(x + 14, 156, "…", 22, bold=True))
    # The list ends: a last card, then a stop line.
    b.append(f'<rect x="{x + 30:.1f}" y="141" width="12" height="18" rx="2" '
             f'fill="{INK_TINT}" stroke="{INK}" stroke-width="1.5"/>'
             f'<line x1="{x + 48:.1f}" y1="132" x2="{x + 48:.1f}" y2="168" '
             f'stroke="{INK}" stroke-width="2.5"/>')
    # Markers: slow and fast machines.
    for mx, label in ((100, "a slow machine"), (250, "a faster machine")):
        b.append(f'<line x1="{mx}" y1="176" x2="{mx}" y2="196" '
                 f'stroke="{INK}" stroke-width="2"/>'
                 f'<polygon points="{mx - 6},178 {mx + 6},178 {mx},170" '
                 f'fill="{INK}"/>')
        b.append(text(mx, 216, label, 14))
        b.append(text(mx, 236, "gets this far", 14, GREY))
    b.append(text(220, 296, "A faster machine, or a cleverer", 15))
    b.append(text(220, 318, "method, gets further.", 15))
    # Right panel.
    b.append(f'<rect x="440" y="20" width="400" height="330" rx="14" '
             f'fill="{PAPER}" stroke="{INK}" stroke-width="2"/>')
    b.append(text(640, 56, "Limits that time does not touch", 19, bold=True))
    b.append(text(640, 80, "A perfect checker", 15, GREY))
    # A road ending at a barrier.
    b.append(f'<path d="M470,220 L700,160 L700,200 L470,250 Z" '
             f'fill="{INK_TINT}" stroke="{INK}" stroke-width="2"/>')
    b.append(f'<line x1="480" y1="235" x2="690" y2="181" stroke="{PAPER}" '
             f'stroke-width="3" stroke-dasharray="12 10"/>')
    for k, (y1, y2) in enumerate(((128, 232), (128, 232))):
        px = 712 + k * 64
        b.append(f'<line x1="{px}" y1="{y1}" x2="{px}" y2="{y2}" '
                 f'stroke="{INK}" stroke-width="4"/>')
    for y in (142, 170):
        b.append(f'<rect x="704" y="{y}" width="88" height="18" '
                 f'fill="{PAPER}" stroke="{INK}" stroke-width="2.5"/>')
        for sx in (716, 740, 764):
            b.append(f'<path d="M{sx},{y + 18} l12,-18 h10 l-12,18 Z" '
                     f'fill="{INK}"/>')
    b.append(text(640, 296, "No method exists, however fast", 15))
    b.append(text(640, 318, "the machine or long the wait.", 15))
    return svg(860, 370, b)


def ai_layers():
    """Figure 4.5: the three layers; AI widens what we find."""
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
    # Found, grown: new border firm, old border faint and dashed.
    b.append(f'<ellipse cx="{cx}" cy="318" rx="140" ry="92" '
             f'fill="{TERRACOTTA_TINT}" stroke="{TERRACOTTA}" stroke-width="3"/>')
    b.append(f'<ellipse cx="{cx}" cy="330" rx="88" ry="58" fill="none" '
             f'stroke="{TERRACOTTA}" stroke-width="1.5" stroke-dasharray="5 6" '
             f'opacity="0.7"/>')
    b.append(lantern(cx - 30, 328))
    b.append(text(cx - 12, 336, "Found", 19, TERRACOTTA, "start", True))
    # Small arrows pushing outwards from the old border to the new.
    for deg in (200, 250, 290, 340):
        t = math.radians(deg)
        x1, y1 = cx + 94 * math.cos(t), 330 - 62 * math.sin(t) * -1
        x2, y2 = cx + 130 * math.cos(t), 330 - 84 * math.sin(t) * -1
        ang = math.atan2(y2 - y1, x2 - x1)
        hx, hy = x2, y2
        p1 = (hx - 9 * math.cos(ang - 0.5), hy - 9 * math.sin(ang - 0.5))
        p2 = (hx - 9 * math.cos(ang + 0.5), hy - 9 * math.sin(ang + 0.5))
        b.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" '
                 f'stroke="{TERRACOTTA}" stroke-width="2"/>'
                 f'<polygon points="{hx:.1f},{hy:.1f} {p1[0]:.1f},{p1[1]:.1f} '
                 f'{p2[0]:.1f},{p2[1]:.1f}" fill="{TERRACOTTA}"/>')
    # Label outside every layer, joined to the new border by a leader line.
    t = math.radians(-20)
    fx, fy = cx + 140 * math.cos(t), 318 - 92 * math.sin(t)
    b.append(f'<line x1="636" y1="372" x2="{fx:.1f}" y2="{fy:.1f}" '
             f'stroke="{TERRACOTTA}" stroke-width="1.5"/>'
             f'<circle cx="{fx:.1f}" cy="{fy:.1f}" r="4" fill="{TERRACOTTA}"/>')
    b.append(text(640, 370, "AI widens", 15, TERRACOTTA, "start", True))
    b.append(text(640, 390, "what we find", 15, TERRACOTTA, "start", True))
    # "?" on the border between found and checked, as in figure 2.6.
    b.append(f'<circle cx="{cx + 132}" cy="285" r="16" fill="{PAPER}" '
             f'stroke="{INK}" stroke-width="2"/>')
    b.append(text(cx + 132, 292, "?", 20, bold=True))
    b.append(text(cx + 154, 291, "unknown", 15, anchor="start"))
    # The gap between checked and true, labelled as in figure 2.6.
    b.append(f'<rect x="{cx + 120}" y="102" width="166" height="46" rx="12" '
             f'fill="{INK}"/>')
    b.append(text(cx + 203, 121, "No one set of rules", 13, PAPER, bold=True))
    b.append(text(cx + 203, 139, "reaches all of it", 13, PAPER, bold=True))
    b.append(f'<line x1="{cx + 175}" y1="148" x2="{cx + 158}" y2="197" '
             f'stroke="{INK}" stroke-width="2"/>')
    b.append(f'<line x1="{cx + 286}" y1="125" x2="636" y2="125" '
             f'stroke="{INK}" stroke-width="1.5"/>')
    b.append(text(640, 121, "No machine", 15, anchor="start", bold=True))
    b.append(text(640, 141, "closes this gap", 15, anchor="start", bold=True))
    return svg(800, 480, b)


if __name__ == "__main__":
    out = sys.argv[1]
    files = {
        "ch4-ulta.svg": ulta(),
        "ch4-two-limits.svg": two_limits(),
        "ch4-ai-layers.svg": ai_layers(),
    }
    for name, body in files.items():
        with open(os.path.join(out, name), "w", encoding="utf-8") as f:
            f.write(body)
        print("wrote", name)
