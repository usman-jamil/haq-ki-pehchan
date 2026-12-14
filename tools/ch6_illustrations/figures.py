"""Restyles of figures 6.2 and 6.3 (structure and wording as in
en/figures/ch6-*.svg, drawn by tools/ch6_figures.py)."""
import math
from lib import *

FONT = 'font-family="Noto Sans, Helvetica, Arial, sans-serif"'
NOTE = tint(INK, .78)
BOX = tint(INK, .1)


def text(x, y, s, size=15, col=INK, anchor='middle', bold=False):
    s = s.replace('&', '&amp;').replace('<', '&lt;')
    w = ' font-weight="700"' if bold else ''
    return f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" font-size="{size}"{w} fill="{col}" {FONT}>{s}</text>'


def fig_svg(w, h, body):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" '
            f'stroke-linejoin="round" stroke-linecap="round" {FONT}><rect width="{w}" height="{h}" fill="{PAPER}"/>{body}</svg>')


# ---- 6.2 the path so far ---------------------------------------------------------
def path_so_far():
    W, H = 1180, 300            # round 3: seven stones, after the review
    o = []
    steps = [(90, '1', ['Finding may be', 'harder than checking'], 'Unproven', 'outline'),
             (250, '2', ['Truth is larger', 'than proof'], 'Proven', 'solid'),
             (410, '3', ['No system vouches', 'for itself'], 'Proven', 'solid'),
             (570, '4', ['No machine', 'escapes this'], 'Proven', 'solid'),
             (730, '5', ['What matters most', 'is not measured'], 'A parallel', 'dashed'),
             (890, '6', ['Some truth is beyond', 'comprehension'], 'Widely agreed', 'dashdot'),
             (1090, '7', ['This could point', 'to a Creator'], 'A step of faith', 'dotted')]
    GAP = 990
    for cx, n, lines, pill, kind in steps:
        last = n == '7'
        # a flat stone seen slightly from above: its side, then its top
        dash = ' stroke-dasharray="7 5"' if last else ''
        if not last:
            o.append(f'<ellipse cx="{cx}" cy="128" rx="74" ry="20" fill="{tint(INK, .22)}" stroke="{INK}" stroke-width="2"/>')
        o.append(f'<ellipse cx="{cx}" cy="120" rx="74" ry="20" fill="{PAPER if last else BOX}" stroke="{INK}" stroke-width="2.2"{dash}/>')
        o.append(circle(cx, 68, 17, PAPER, sw=2))
        o.append(text(cx, 74, n, 17, bold=True))
        for i, l in enumerate(lines):
            o.append(text(cx, 170 + i * 20, l, 14))
        x0 = cx - 75
        if kind == 'solid':
            o.append(rect(x0, 210, 150, 28, INK, stroke='none', sw=0, rx=14))
            o.append(text(cx, 229, pill, 14, PAPER, bold=True))
        else:
            extra = {'outline': '', 'dashed': 'stroke-dasharray="7 5"', 'dashdot': 'stroke-dasharray="11 4 2 4"',
                     'dotted': 'stroke-dasharray="1 5"'}[kind]
            o.append(rect(x0, 210, 150, 28, PAPER, sw=2.2, rx=14, extra=extra))
            o.append(text(cx, 229, pill, 14, bold=True))
    o.append(line(GAP, 50, GAP, 244, sw=1.6, extra='stroke-dasharray="4 6"'))
    o.append(text(GAP, 36, 'a gap', 14, NOTE))
    o.append(text(W / 2, 282, 'Steps 2 to 4 are mathematics. Step 5 leaves it. Step 6 is widely agreed. '
                              'Step 7 is not a result.', 14, NOTE))
    return fig_svg(W, H, ''.join(o))


# ---- 6.3 beyond proof, and beyond comprehension -----------------------------------------
def step():
    W, H = 960, 520
    CX, CY, R = 330, 260, 190
    TX, TY, TRX, TRY = 470, 260, 300, 225
    o = ['<defs>'
         f'<clipPath id="u"><circle cx="{CX}" cy="{CY}" r="{R}"/></clipPath>'
         f'<mask id="out"><rect width="{W}" height="{H}" fill="white"/><circle cx="{CX}" cy="{CY}" r="{R}" fill="black"/></mask>'
         f'<linearGradient id="fade" x1="{CX + R - 40}" y1="0" x2="{TX + TRX}" y2="0" gradientUnits="userSpaceOnUse">'
         f'<stop offset="0" stop-color="{tint(SAFF, .2)}"/><stop offset="1" stop-color="{tint(SAFF, .05)}"/></linearGradient>'
         '</defs>']
    # True outside the circle: dashed edge, paler fill, fading
    o.append(f'<ellipse cx="{TX}" cy="{TY}" rx="{TRX}" ry="{TRY}" fill="url(#fade)" stroke="{SAFF}" stroke-width="3" '
             f'stroke-dasharray="10 8" mask="url(#out)"/>')
    # True inside the circle: solid edge, pale saffron
    o.append(f'<ellipse cx="{TX}" cy="{TY}" rx="{TRX}" ry="{TRY}" fill="{SAFF30}" stroke="{SAFF}" stroke-width="3.5" clip-path="url(#u)"/>')
    o.append(circle(CX, CY, R, 'none', sw=3.2))
    o.append(text(CX - 140, 52, 'What we can understand', 17, bold=True))
    o.append(f'<ellipse cx="300" cy="290" rx="105" ry="75" fill="{GREEN15}" stroke="{GREEN}" stroke-width="3.5"/>')
    o.append(tick_icon(246, 290, .75))
    o.append(text(266, 297, 'Proved', 18, bold=True, anchor='start'))
    o.append(sun_icon(262, 158, .6))
    o.append(text(284, 165, 'True', 18, bold=True, anchor='start'))
    # Goedel's statement: a small ink star, beyond proof yet understood
    sx, sy = 440, 168   # round 2: well inside the circle, away from its edge
    pts = []
    for k in range(10):
        r = 11 if k % 2 == 0 else 4.6
        a = math.radians(-90 + k * 36)
        pts.append((sx + r * math.cos(a), sy + r * math.sin(a)))
    o.append(poly(pts, INK, sw=1))
    o.append(text(sx, 204, 'Beyond proof,', 14, bold=True))
    o.append(text(sx, 222, 'yet understood', 14, bold=True))
    # label for the part outside, leader to a dot on the dashed edge
    t = math.radians(34)
    dx, dy = TX + TRX * math.cos(t), TY - TRY * math.sin(t)
    o.append(line(752, 128, dx, dy, sw=1.6))
    o.append(circle(dx, dy, 4.5, INK, stroke='none', sw=0))
    o.append(text(758, 92, 'Beyond comprehension:', 15, anchor='start', bold=True))   # round 3, after the review
    o.append(text(758, 114, 'not a theorem,', 15, anchor='start'))
    o.append(text(758, 134, 'but hard to deny', 15, anchor='start'))
    return fig_svg(W, H, ''.join(o))


for name, fn in [('6.2-path', path_so_far), ('6.3-step', step)]:
    open(OUT + f'/{name}.svg', 'w').write(fn())
print('ok')
