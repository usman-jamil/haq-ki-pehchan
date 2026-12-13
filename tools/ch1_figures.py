"""Draw the chapter 1 diagrams.

Run: python3 tools/ch1_figures.py en/figures
The map has city dots only; the illustrator adds the outline of Pakistan
from the official map.
"""
import math
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from ch1_route import CITIES, FRIENDS_ROUTE, straight_line_km  # noqa: E402

FONT = 'font-family="Noto Sans, Helvetica, Arial, sans-serif"'
# Palette from notes/design.md
INK, GREEN, TERRACOTTA, SAFFRON = "#1E2A44", "#1F6B4A", "#B4462B", "#E2A01B"
PAPER = "#FBF6EC"
SAFFRON_TINT = "#F6E2B0"
GREY = "#5E6678"  # tint of ink, for captions
FILL = SAFFRON_TINT


def svg(w, h, body):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" '
            f'width="{w}" height="{h}" {FONT}>\n'
            f'<rect width="{w}" height="{h}" fill="{PAPER}"/>\n'
            + "\n".join(body) + "\n</svg>\n")


def xy(city):
    lat, lon = CITIES[city]
    k = 40
    return (70 + (lon - 61.5) * k * math.cos(math.radians(30)),
            75 + (35.5 - lat) * k)


# Labels to the left or right of the dot, to keep them clear of lines.
LEFT = {"Gwadar", "Quetta", "Peshawar"}
BELOW = {"Karachi"}


def city_layer(body):
    for c in CITIES:
        x, y = xy(c)
        body.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="8" fill="{INK}"/>')
        dx, dy, anchor = (-14, 6, "end") if c in LEFT else (14, 6, "start")
        if c in BELOW:
            dx, dy, anchor = 0, 30, "middle"
        body.append(f'<text x="{x + dx:.1f}" y="{y + dy:.1f}" '
                    f'text-anchor="{anchor}" font-size="18" fill="{INK}">'
                    f'{c}</text>')


def map_figure(title, route=None):
    body = [f'<text x="300" y="36" text-anchor="middle" font-size="22" '
            f'font-weight="bold" fill="{INK}">{title}</text>']
    if route:
        for i, a in enumerate(route):
            b = route[(i + 1) % len(route)]
            (x1, y1), (x2, y2) = xy(a), xy(b)
            body.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" '
                        f'y2="{y2:.1f}" stroke="{GREEN}" stroke-width="3"/>')
            # Direction arrow at 72% of the leg, clear of the distance label.
            ax, ay = x1 + (x2 - x1) * 0.72, y1 + (y2 - y1) * 0.72
            ang = math.degrees(math.atan2(y2 - y1, x2 - x1))
            body.append(f'<polygon points="7,0 -6,-6 -6,6" fill="{GREEN}" '
                        f'transform="translate({ax:.1f},{ay:.1f}) '
                        f'rotate({ang:.1f})"/>')
            mx, my = (x1 + x2) / 2, (y1 + y2) / 2
            if math.hypot(x2 - x1, y2 - y1) < 90:  # short leg: label above
                my -= 24
            body.append(f'<rect x="{mx - 24:.1f}" y="{my - 12:.1f}" width="48" '
                        f'height="22" rx="4" fill="{PAPER}" stroke="{GREEN}"/>')
            body.append(f'<text x="{mx:.1f}" y="{my + 5:.1f}" '
                        f'text-anchor="middle" font-size="14" fill="{GREEN}">'
                        f'{straight_line_km(a, b)}</text>')
    city_layer(body)
    body.append(f'<text x="300" y="585" text-anchor="middle" font-size="14" '
                f'fill="{GREY}">Straight-line distances in km. '
                f'Outline of Pakistan to be added from the official map.</text>')
    return svg(600, 600, body)


def chart_figure():
    order = ["Lahore", "Islamabad", "Peshawar", "Quetta", "Gwadar",
             "Karachi", "Sukkur", "Multan"]
    cell, left, top = 66, 120, 70
    n = len(order)
    body = [f'<text x="{(left + cell * (n - 1) + 30) / 2:.0f}" y="36" '
            f'text-anchor="middle" font-size="22" font-weight="bold" '
            f'fill="{INK}">Distances in km (straight line)</text>']
    for i, a in enumerate(order):
        if i == 0:
            continue
        y = top + cell * (i - 1)
        body.append(f'<text x="{left - 10}" y="{y + cell / 2 + 6:.0f}" '
                    f'text-anchor="end" font-size="16" font-weight="bold" '
                    f'fill="{INK}">{a}</text>')
        for j in range(i):
            b = order[j]
            x = left + cell * j
            body.append(f'<rect x="{x}" y="{y}" width="{cell}" height="{cell}" '
                        f'fill="{FILL if (i + j) % 2 else PAPER}" '
                        f'stroke="{GREY}"/>')
            body.append(f'<text x="{x + cell / 2:.0f}" y="{y + cell / 2 + 6:.0f}" '
                        f'text-anchor="middle" font-size="17" fill="{INK}">'
                        f'{straight_line_km(a, b):,}</text>')
    # Column labels along the foot of the chart.
    for j, b in enumerate(order[:-1]):
        x = left + cell * j + cell / 2
        y = top + cell * (n - 1) + 14
        body.append(f'<text x="{x:.0f}" y="{y:.0f}" text-anchor="end" '
                    f'font-weight="bold" font-size="15" fill="{INK}" '
                    f'transform="rotate(-45 {x:.0f} {y:.0f})">{b}</text>')
    return svg(left + cell * (n - 1) + 30, top + cell * (n - 1) + 100, body)


if __name__ == "__main__":
    out = sys.argv[1]
    files = {
        "ch1-map-cities.svg": map_figure("Eight cities"),
        "ch1-friends-route.svg": map_figure("\u2713 Checking your friend's route",
                                            FRIENDS_ROUTE),
        "ch1-distance-chart.svg": chart_figure(),
    }
    for name, text in files.items():
        with open(os.path.join(out, name), "w", encoding="utf-8") as f:
            f.write(text)
        print("wrote", name)
