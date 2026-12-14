"""Restyles of figures 4.2, 4.3 and 4.5 (structure and wording as in
en/figures/ch4-*.svg, drawn by tools/ch4_figures.py)."""
import math
from lib import *

FONT = 'font-family="Noto Sans, Helvetica, Arial, sans-serif"'
NOTE = tint(INK, .78)


def ink_light(l):
    """ink made lighter but keeping its blue: tint() fades towards the warm
    paper, which at light strengths reads as a neutral grey"""
    import colorsys
    h, _, s = colorsys.rgb_to_hls(*(int(INK[i:i + 2], 16) / 255 for i in (1, 3, 5)))
    return '#%02X%02X%02X' % tuple(round(c * 255) for c in colorsys.hls_to_rgb(h, l, s))


# 4.3 after review: its notes, cards and road in ink that keeps its blue
NOTE43, BOX43 = ink_light(.36), ink_light(.86)
BOX = BOX43   # 4.2's shaded boxes too: tint(INK, .1) read as grey


def text(x, y, s, size=15, col=INK, anchor='middle', bold=False):
    s = s.replace('&', '&amp;').replace('<', '&lt;')
    w = ' font-weight="700"' if bold else ''
    return f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" font-size="{size}"{w} fill="{col}" {FONT}>{s}</text>'


def fig_svg(w, h, body):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" '
            f'stroke-linejoin="round" stroke-linecap="round" {FONT}><rect width="{w}" height="{h}" fill="{PAPER}"/>{body}</svg>')


def arrow(x1, y1, x2, y2, col=INK, sw=2.2, head=10):
    a = math.atan2(y2 - y1, x2 - x1)
    bx, by = x2 - head * math.cos(a), y2 - head * math.sin(a)
    p1 = (bx + head * .55 * math.sin(a), by - head * .55 * math.cos(a))
    p2 = (bx - head * .55 * math.sin(a), by + head * .55 * math.cos(a))
    return (line(x1, y1, bx, by, stroke=col, sw=sw)
            + poly([(x2, y2), p1, p2], col, stroke=col, sw=1.2))


# ---- 4.2 Ulta -------------------------------------------------------------------
def ulta():
    W, H = 600, 500
    o = []
    o.append(rect(170, 20, 260, 52, BOX, sw=2.2, rx=12))
    o.append(text(300, 52, 'Ulta reads a program', 17, bold=True))
    o.append(arrow(300, 72, 300, 104))
    o.append(rect(100, 104, 400, 74, PAPER, sw=2.2, rx=12))
    o.append(text(300, 136, 'Ulta asks the checker: “Will this', 17))
    o.append(text(300, 159, 'program finish if it reads its own text?”', 17))
    o.append(arrow(240, 178, 158, 236))
    o.append(arrow(360, 178, 442, 236))
    for cx, s in ((150, 'Checker: “it finishes”'), (450, 'Checker: “it never finishes”')):
        o.append(rect(cx - 122, 236, 244, 52, PAPER, sw=2.2, rx=12))
        o.append(text(cx, 268, s, 17))
        o.append(arrow(cx, 288, cx, 322))
        o.append(rect(cx - 122, 322, 244, 70, BOX, sw=2.2, rx=12))
    # the two outcomes, equal boxes, each with its small ink sign at the left
    o.append(text(166, 351, 'Ulta loops', 17, bold=True))
    o.append(text(166, 374, 'for ever', 17, bold=True))
    cx, cy, r = 66, 357, 17
    a0, a1 = math.radians(-60), math.radians(250)
    o.append(path(f'M{cx + r * math.cos(a0):.1f},{cy + r * math.sin(a0):.1f} '
                  f'A{r},{r} 0 1 1 {cx + r * math.cos(a1):.1f},{cy + r * math.sin(a1):.1f}', sw=3))
    tx, ty = cx + r * math.cos(a0), cy + r * math.sin(a0)
    o.append(poly([(tx + 7, ty - 7), (tx + 3, ty + 8), (tx - 8, ty - 2)], INK, sw=1.2))
    o.append(text(466, 351, 'Ulta stops', 17, bold=True))
    o.append(text(466, 374, 'at once', 17, bold=True))
    sx, sy, sr = 366, 357, 19
    pts = [(sx + sr * math.cos(math.radians(22.5 + 45 * i)), sy + sr * math.sin(math.radians(22.5 + 45 * i))) for i in range(8)]
    o.append(poly(pts, PAPER, sw=3))
    o.append(rect(sx - 10, sy - 3, 20, 6, INK, stroke='none', sw=0, rx=1))
    o.append(rect(30, 414, 540, 66, BOX, sw=2.2, rx=12))
    o.append(text(300, 442, 'Give Ulta its own text: it does the opposite', 16, bold=True))
    o.append(text(300, 465, 'of whatever the checker says about it.', 16, bold=True))
    return fig_svg(W, H, ''.join(o))


# ---- 4.3 two kinds of limit ---------------------------------------------------------
def two_limits():
    W, H = 860, 370
    o = []
    for x0, title, sub in ((20, 'Limits of time', '30 cities: a finite list of routes'),
                           (440, 'Limits that time does not touch', 'A perfect checker')):
        o.append(rect(x0, 20, 400, 330, PAPER, sw=2.2, rx=16))
        o.append(text(x0 + 200, 56, title, 19, bold=True))
        o.append(text(x0 + 200, 80, sub, 15, NOTE43))
    # cards shrinking into the distance, then "...", a last card and a firm stop line
    x, w, h = 44.0, 26.0, 38.0
    for i in range(14):
        o.append(rect(x, 150 - h / 2, w, h, BOX43 if i % 2 else PAPER, stroke=INK, sw=1.6, rx=3))
        x += w + 4
        w -= 1.18
        h -= 1.7
    o.append(text(371.5, 156, '…', 22, bold=True))
    o.append(rect(387.5, 141, 12, 18, BOX43, sw=1.6, rx=2))
    o.append(line(406, 128, 406, 172, sw=3.5))
    for ax, a, b in ((100, 'a slow machine', 'gets this far'), (250, 'a faster machine', 'gets this far')):
        o.append(arrow(ax, 198, ax, 174, sw=2))
        o.append(text(ax, 218, a, 14))
        o.append(text(ax, 238, b, 14, NOTE43))
    o.append(text(220, 296, 'A faster machine, or a cleverer', 15))
    o.append(text(220, 318, 'method, gets further.', 15))
    # a road running into a striped barrier
    o.append(path('M470,252 L700,196 L700,164 L470,222 Z', fill=BOX43, sw=2.2))
    o.append(line(482, 236, 690, 182, stroke=PAPER, sw=3, extra='stroke-dasharray="12 10"'))
    for px in (714, 778):
        o.append(rect(px - 3, 130, 6, 104, INK, stroke='none', sw=0, rx=2))
    for by in (142, 172):
        o.append(rect(702, by, 88, 20, PAPER, sw=2.4, rx=2))
        o.append(f'<clipPath id="b{by}"><rect x="702" y="{by}" width="88" height="20"/></clipPath>')
        o.append(f'<g clip-path="url(#b{by})">' + ''.join(
            path(f'M{702 + k},{by + 20} l12,-20 h10 l-12,20 Z', fill=INK, stroke='none', sw=0) for k in range(-8, 96, 24)) + '</g>')
        o.append(rect(702, by, 88, 20, 'none', sw=2.4, rx=2))
    o.append(text(640, 296, 'No method exists, however fast', 15))
    o.append(text(640, 318, 'the machine or long the wait.', 15))
    return fig_svg(W, H, ''.join(o))


# ---- 4.5 AI widens what we find -------------------------------------------------------
def ai_layers():
    """Same frame, sizes and icons as 3.6 (tools/ch3_illustrations/figures.py)."""
    W, H = 840, 480
    o = []
    o.append(f'<ellipse cx="300" cy="250" rx="282" ry="212" fill="{SAFF30}" stroke="{SAFF}" stroke-width="3.5"/>')
    o.append(sun_icon(206, 86, .72))
    o.append(text(232, 94, 'True', 21, bold=True, anchor='start'))
    o.append(f'<ellipse cx="300" cy="285" rx="200" ry="150" fill="{GREEN15}" stroke="{GREEN}" stroke-width="3.5"/>')
    o.append(tick_icon(194, 184, .85))
    o.append(text(214, 191, 'Checked (proved)', 20, bold=True, anchor='start'))
    # Found has grown: the new border, then the old one as a faint dashed line inside
    FX, FY, FRX, FRY = 300, 322, 140, 92
    o.append(f'<ellipse cx="{FX}" cy="{FY}" rx="{FRX}" ry="{FRY}" fill="{TERRA15}" stroke="{TERRA}" stroke-width="3.5"/>')
    o.append(f'<ellipse cx="300" cy="330" rx="100" ry="70" fill="none" stroke="{TERRA45}" stroke-width="2" stroke-dasharray="6 7"/>')
    o.append(lantern_icon(262, 326, 1.1))
    o.append(text(280, 334, 'Found', 20, bold=True, anchor='start'))
    # four small arrows pushing outwards, from the old border to the new
    for deg in (200, 125, 55, 340):
        t = math.radians(deg)
        ox, oy = 300 + 104 * math.cos(t), 330 - 74 * math.sin(t)
        nx, ny = FX + (FRX - 8) * math.cos(t), FY - (FRY - 8) * math.sin(t)
        o.append(arrow(ox, oy, nx, ny, col=TERRA, sw=2.2, head=9))
    # "?" on the Found / Checked border, as in 2.6 and 3.6
    t = math.radians(22)
    qx, qy = FX + FRX * math.cos(t), FY - FRY * math.sin(t)
    o.append(circle(qx, qy, 17, PAPER, sw=2.2))
    o.append(text(qx, qy + 7, '?', 21, bold=True))
    o.append(text(qx + 23, qy + 6, 'unknown', 15, anchor='start'))
    # label for the growth, outside to the right, leader ending in a dot on the new border
    t = math.radians(-28)
    lx, ly = FX + FRX * math.cos(t), FY - FRY * math.sin(t)
    o.append(line(612, 372, lx, ly, stroke=TERRA, sw=1.6))
    o.append(circle(lx, ly, 4.5, TERRA, stroke='none', sw=0))
    o.append(text(618, 368, 'AI widens', 16, TERRA, anchor='start', bold=True))
    o.append(text(618, 389, 'what we find', 16, TERRA, anchor='start', bold=True))
    # the pill for the gap between Checked and True, two lines as in 2.6 after the review.
    # It sits in the cream corner outside True: its lower-left corner (530, 108) is about
    # 20 px clear of True's edge, which at y = 108 is at x = 300 + 282 * sqrt(1 - (142/212)^2), about 509
    PX, PY, PW, PH = 530, 62, 156, 46
    o.append(rect(PX, PY, PW, PH, INK, stroke='none', sw=0, rx=14))
    o.append(text(PX + PW / 2, PY + 19, 'No one set of rules', 13, PAPER, bold=True))
    o.append(text(PX + PW / 2, PY + 36, 'reaches all of it', 13, PAPER, bold=True))
    t = math.radians(60)
    gx, gy = 300 + 200 * math.cos(t), 285 - 150 * math.sin(t)
    o.append(line(PX + 40, PY + PH, gx, gy, sw=2))
    o.append(circle(gx, gy, 4.5, INK, stroke='none', sw=0))
    o.append(line(PX + PW, PY + PH / 2, 706, PY + PH / 2, sw=1.6))
    o.append(text(712, PY + PH / 2 - 4, 'No machine', 16, anchor='start', bold=True))
    o.append(text(712, PY + PH / 2 + 17, 'closes this gap', 16, anchor='start', bold=True))
    return fig_svg(W, H, ''.join(o))


for name, fn in [('4.2-ulta', ulta), ('4.3-two-limits', two_limits), ('4.5-ai-layers', ai_layers)]:
    open(OUT + f'/{name}.svg', 'w').write(fn())
print('ok')
