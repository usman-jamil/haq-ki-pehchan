"""Draw the chapter 5 diagrams.

Run: python3 tools/ch5_figures.py en/figures
English labels are placeholders; the printed edition sets them in Urdu.

Colour note: green, terracotta and saffron carry fixed meanings (checking,
finding, true). Figure 5.2 is about neither, so it uses ink and its tints
only. In figure 5.5 the mathematics side repeats figure 2.6 (green inside
saffron); the life side is ink only, because the booklet does not claim
that "what we live by" is the same as "true".
"""
import math
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from ch1_figures import (INK, GREEN, SAFFRON,  # noqa: E402
                         PAPER, SAFFRON_TINT, GREY, svg)
from ch2_figures import GREEN_TINT, tick, sun  # noqa: E402
from ch3_figures import INK_TINT, text  # noqa: E402

INK_TINT2 = "#C9CED9"


def thermometer(x, y):
    return (f'<rect x="{x - 6}" y="{y - 30}" width="12" height="40" rx="6" '
            f'fill="{PAPER}" stroke="{INK}" stroke-width="2"/>'
            f'<circle cx="{x}" cy="{y + 14}" r="9" fill="{INK}"/>'
            f'<rect x="{x - 2}" y="{y - 14}" width="4" height="26" '
            f'fill="{INK}"/>')


def pulse(x, y):
    return (f'<path d="M{x - 24},{y} h12 l5,-16 l7,30 l6,-22 l4,8 h14" '
            f'fill="none" stroke="{INK}" stroke-width="2.5"/>')


def scale(x, y):
    return (f'<rect x="{x - 22}" y="{y - 4}" width="44" height="18" rx="4" '
            f'fill="{PAPER}" stroke="{INK}" stroke-width="2"/>'
            f'<path d="M{x - 16},{y - 4} a16,16 0 0 1 32,0" fill="{INK_TINT}" '
            f'stroke="{INK}" stroke-width="2"/>'
            f'<line x1="{x}" y1="{y - 4}" x2="{x + 8}" y2="{y - 14}" '
            f'stroke="{INK}" stroke-width="2"/>')


def ruler(x, y):
    out = [f'<rect x="{x - 26}" y="{y - 8}" width="52" height="16" '
           f'fill="{PAPER}" stroke="{INK}" stroke-width="2"/>']
    for k in range(7):
        h = 7 if k % 2 == 0 else 4
        out.append(f'<line x1="{x - 20 + k * 7}" y1="{y - 8}" '
                   f'x2="{x - 20 + k * 7}" y2="{y - 8 + h}" stroke="{INK}" '
                   f'stroke-width="1.5"/>')
    return "".join(out)


def measured():
    """Figure 5.2: what is measured, and what is lived by but not measured."""
    b = []
    left = [(thermometer, "Temperature", "38.5 °C"),
            (pulse, "Pulse", "92 a minute"),
            (scale, "Weight", "64 kg"),
            (ruler, "Lahore to Karachi, straight line", "1,030 km")]
    right = ["Cruelty is wrong", "Every person has worth",
             "A promise should be kept", "A life can have meaning"]
    for x, title in ((30, "Measured"), (440, "Not measured, yet lived by")):
        b.append(f'<rect x="{x}" y="20" width="390" height="400" rx="14" '
                 f'fill="{PAPER}" stroke="{INK}" stroke-width="2"/>')
        b.append(text(x + 195, 56, title, 19, bold=True))
    for i, (icon, name, reading) in enumerate(left):
        y = 120 + i * 80
        b.append(f'<rect x="60" y="{y - 30}" width="80" height="60" rx="10" '
                 f'fill="{INK_TINT}" stroke="{INK}" stroke-width="1.5"/>')
        b.append(icon(100, y))
        b.append(text(160, y - 4, name, 15, anchor="start"))
        b.append(text(160, y + 18, reading, 16, anchor="start", bold=True))
    for i, line in enumerate(right):
        y = 120 + i * 80
        b.append(f'<rect x="470" y="{y - 30}" width="80" height="60" rx="10" '
                 f'fill="none" stroke="{INK}" stroke-width="1.5" '
                 f'stroke-dasharray="5 5"/>')
        b.append(text(570, y + 6, line, 16, anchor="start", bold=True))
    b.append(text(440, 452, "Dashed boxes: no instrument gives a reading for these.",
                  14, GREY))
    return svg(860, 470, b)


def parallel():
    """Figure 5.5: a parallel, not a proof."""
    b = []
    # Left: mathematics, as in figure 2.6.
    b.append(text(190, 36, "In mathematics", 19, bold=True))
    b.append(f'<ellipse cx="190" cy="200" rx="150" ry="130" '
             f'fill="{SAFFRON_TINT}" stroke="{SAFFRON}" stroke-width="3"/>')
    b.append(sun(116, 112, 9))
    b.append(text(146, 118, "True", 17, anchor="start", bold=True))
    b.append(f'<ellipse cx="190" cy="225" rx="92" ry="70" '
             f'fill="{GREEN_TINT}" stroke="{GREEN}" stroke-width="3"/>')
    b.append(tick(132, 222, 0.8))
    b.append(text(148, 228, "Proved", 17, GREEN, "start", True))
    b.append(f'<rect x="120" y="350" width="140" height="28" rx="14" '
             f'fill="{INK}"/>')
    b.append(text(190, 369, "Proven (Gödel)", 15, PAPER, bold=True))
    # Middle: the dashed divider.
    b.append(f'<line x1="430" y1="70" x2="430" y2="380" stroke="{INK}" '
             f'stroke-width="2" stroke-dasharray="8 8"/>')
    b.append(f'<rect x="352" y="196" width="156" height="58" rx="10" '
             f'fill="{PAPER}" stroke="{INK}" stroke-width="2"/>')
    b.append(text(430, 220, "Similar shape,", 15, bold=True))
    b.append(text(430, 242, "not a proof", 15, bold=True))
    # Right: life, ink only.
    b.append(text(670, 36, "In life", 19, bold=True))
    b.append(f'<ellipse cx="670" cy="200" rx="150" ry="130" '
             f'fill="{INK_TINT}" stroke="{INK}" stroke-width="2.5"/>')
    b.append(text(670, 116, "What we live by", 17, bold=True))
    b.append(f'<ellipse cx="670" cy="225" rx="92" ry="70" '
             f'fill="{PAPER}" stroke="{INK}" stroke-width="2.5"/>')
    b.append(text(670, 231, "Measured", 17, bold=True))
    b.append(f'<rect x="600" y="350" width="140" height="28" rx="14" '
             f'fill="{PAPER}" stroke="{INK}" stroke-width="2" '
             f'stroke-dasharray="5 4"/>')
    b.append(text(670, 369, "A parallel", 15, bold=True))
    return svg(860, 400, b)


if __name__ == "__main__":
    out = sys.argv[1]
    files = {
        "ch5-measured.svg": measured(),
        "ch5-parallel.svg": parallel(),
    }
    for name, body in files.items():
        with open(os.path.join(out, name), "w", encoding="utf-8") as f:
            f.write(body)
        print("wrote", name)
