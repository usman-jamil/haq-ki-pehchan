"""Draw the chapter 7 diagrams.

Run: python3 tools/ch7_figures.py en/figures
English labels are placeholders; the printed edition sets them in Urdu.

Colour note: green, terracotta and saffron carry fixed meanings (checking,
finding, true). In figure 7.2 only the proven common ground carries a
colour (green with the tick, as proven results do elsewhere). The two
readings are ink only and drawn exactly alike, so that neither is lit,
coloured or placed above the other. Figure 7.3 is ink on cream.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from ch1_figures import INK, GREEN, PAPER, GREY, svg  # noqa: E402
from ch2_figures import GREEN_TINT, tick, box  # noqa: E402
from ch3_figures import text  # noqa: E402


def readings():
    b = []
    # Common ground.
    b.append(f'<rect x="90" y="330" width="720" height="100" rx="12" '
             f'fill="{GREEN_TINT}" stroke="{GREEN}" stroke-width="2.5"/>')
    b.append(tick(325, 362, 1.0))
    b.append(text(460, 370, "Common ground (proven)", 18, bold=True))
    items = [["In mathematics, truth", "is larger than proof"],
             ["No such system proves", "its own consistency"],
             ["No machine escapes this"]]
    for i, lines in enumerate(items):
        y0 = 408 - 9 * (len(lines) - 1)
        for k, line in enumerate(lines):
            b.append(text(210 + i * 240, y0 + 18 * k, line, 15))
    # Two paths, mirror images of each other.
    for side in (-1, 1):
        x2 = 450 + side * 220
        b.append(f'<path d="M450,330 L450,290 C450,240 {x2},230 {x2},175" '
                 f'fill="none" stroke="{INK}" stroke-width="3"/>')
        b.append(f'<path d="M{x2 - 7},{183} L{x2},{171} L{x2 + 7},{183}" '
                 f'fill="none" stroke="{INK}" stroke-width="3" '
                 f'stroke-linejoin="round"/>')
    b.append(box(60, 60, 340, 105, ["The limits of finite minds",
                                    "in a world that simply is"]))
    b.append(box(500, 60, 340, 105, ["A sign of a truth greater than us,",
                                     "that could point to a Creator"]))
    b.append(text(450, 200, "You decide", 18, bold=True))
    return svg(900, 460, b)


QUESTIONS = [
    ["What do I trust,", "and why?"],
    ["Where does recognition", "come from?"],
    ["What do I hold true", "without proof?"],
    ["Where does my", "method stop?"],
    ["What would change", "my mind?"],
]


def bookmark():
    b = [f'<rect x="20" y="20" width="260" height="540" rx="16" '
         f'fill="{PAPER}" stroke="{INK}" stroke-width="2"/>',
         f'<circle cx="150" cy="52" r="9" fill="none" stroke="{INK}" '
         f'stroke-width="2"/>',
         text(150, 104, "Questions to carry", 20, bold=True),
         f'<line x1="60" y1="124" x2="240" y2="124" stroke="{INK}" '
         f'stroke-width="1.5"/>']
    for i, (a, c) in enumerate(QUESTIONS):
        y = 176 + i * 80
        b.append(text(44, y, f"{i + 1}", 16, GREY, anchor="start", bold=True))
        b.append(text(64, y, a, 15, anchor="start"))
        b.append(text(64, y + 22, c, 15, anchor="start"))
    return svg(300, 580, b)


if __name__ == "__main__":
    out = sys.argv[1]
    files = {
        "ch7-readings.svg": readings(),
        "ch7-bookmark.svg": bookmark(),
    }
    for name, body in files.items():
        with open(os.path.join(out, name), "w", encoding="utf-8") as f:
            f.write(body)
        print("wrote", name)
