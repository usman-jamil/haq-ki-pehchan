"""Restyles of figures 5.2 and 5.5 (structure and wording as in
en/figures/ch5-*.svg, drawn by tools/ch5_figures.py)."""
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


# ---- 5.2 measured, and lived by -------------------------------------------------
def thermometer(x, y):
    return (rect(x + 34, y + 6, 12, 36, PAPER, sw=2, rx=6) + circle(x + 40, y + 46, 8.5, INK, sw=2)
            + rect(x + 38, y + 20, 4, 24, INK, stroke='none', sw=0)
            + ''.join(line(x + 47, y + 14 + k * 7, x + 51, y + 14 + k * 7, sw=1.4) for k in range(4)))


def pulse(x, y):
    return path(f'M{x + 12},{y + 32} h14 l6,-16 l7,30 l6,-22 l5,8 h18', sw=2.6)


def scale(x, y):
    return (rect(x + 16, y + 30, 48, 20, PAPER, sw=2, rx=4)
            + path(f'M{x + 22},{y + 30} a18,16 0 0 1 36,0 Z', fill=BOX, sw=2)
            + line(x + 40, y + 30, x + 48, y + 19, sw=2) + line(x + 22, y + 52, x + 58, y + 52, sw=2))


def ruler(x, y):
    out = rect(x + 12, y + 22, 56, 18, PAPER, sw=2, rx=2)
    for k in range(8):
        out += line(x + 18 + k * 7, y + 22, x + 18 + k * 7, y + 22 + (8 if k % 2 == 0 else 5), sw=1.5)
    return out


def measured():
    W, H = 860, 470
    o = []
    for x0, title in ((30, 'Measured'), (440, 'Not measured, yet lived by')):
        o.append(rect(x0, 20, 390, 400, PAPER, sw=2.2, rx=16))
        o.append(text(x0 + 195, 56, title, 19, bold=True))
    rows = [(thermometer, 'Temperature', '38.5 °C'), (pulse, 'Pulse', '92 a minute'),
            (scale, 'Weight', '64 kg'), (ruler, 'Lahore to Karachi, straight line', '1,030 km')]
    for i, (fn, name, val) in enumerate(rows):
        y = 90 + i * 80
        o.append(rect(60, y, 80, 60, BOX, sw=1.8, rx=10))
        o.append(fn(60, y))
        o.append(text(160, y + 26, name, 15, anchor='start'))
        o.append(text(160, y + 48, val, 16, anchor='start', bold=True))
    for i, s in enumerate(['Cruelty is wrong', 'Every person has worth', 'A promise should be kept', 'A life can have meaning']):
        y = 90 + i * 80
        o.append(rect(470, y, 80, 60, 'none', sw=1.8, rx=10, extra='stroke-dasharray="6 6"'))
        o.append(text(570, y + 36, s, 16, anchor='start', bold=True))
    o.append(text(440, 452, 'Dashed boxes: no instrument gives a reading for these.', 14, NOTE))
    return fig_svg(W, H, ''.join(o))


# ---- 5.5 a parallel, not a proof ----------------------------------------------------
def parallel():
    W, H = 860, 400
    o = []
    o.append(text(190, 36, 'In mathematics', 19, bold=True))
    o.append(f'<ellipse cx="190" cy="200" rx="150" ry="130" fill="{SAFF30}" stroke="{SAFF}" stroke-width="3.5"/>')
    o.append(sun_icon(116, 114, .6))
    o.append(text(140, 121, 'True', 18, bold=True, anchor='start'))
    o.append(f'<ellipse cx="190" cy="225" rx="92" ry="70" fill="{GREEN15}" stroke="{GREEN}" stroke-width="3.5"/>')
    o.append(tick_icon(136, 222, .7))
    o.append(text(156, 230, 'Proved', 18, bold=True, anchor='start'))
    o.append(rect(118, 350, 144, 30, INK, stroke='none', sw=0, rx=15))
    o.append(text(190, 370, 'Proven (Gödel)', 15, PAPER, bold=True))
    o.append(line(430, 64, 430, 384, sw=2, extra='stroke-dasharray="8 8"'))
    o.append(rect(352, 196, 156, 58, PAPER, sw=2.2, rx=10))
    o.append(text(430, 220, 'Similar shape,', 15, bold=True))
    o.append(text(430, 242, 'not a proof', 15, bold=True))
    o.append(text(670, 36, 'In life', 19, bold=True))
    o.append(f'<ellipse cx="670" cy="200" rx="150" ry="130" fill="{tint(INK, .1)}" stroke="{INK}" stroke-width="3"/>')
    o.append(text(670, 118, 'What we live by', 18, bold=True))
    o.append(f'<ellipse cx="670" cy="225" rx="92" ry="70" fill="{PAPER}" stroke="{INK}" stroke-width="3"/>')
    o.append(text(670, 231, 'Measured', 18, bold=True))
    o.append(rect(598, 350, 144, 30, PAPER, sw=2, rx=15, extra='stroke-dasharray="6 5"'))
    o.append(text(670, 370, 'A parallel', 15, bold=True))
    return fig_svg(W, H, ''.join(o))


for name, fn in [('5.2-measured', measured), ('5.5-parallel', parallel)]:
    open(OUT + f'/{name}.svg', 'w').write(fn())
print('ok')
