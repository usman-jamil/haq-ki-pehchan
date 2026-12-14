"""Restyles of figures 7.2 and 7.3 (structure and wording as in
en/figures/ch7-*.svg, drawn by tools/ch7_figures.py)."""
from lib import *

FONT = 'font-family="Noto Sans, Helvetica, Arial, sans-serif"'
NOTE = tint(INK, .62)


def text(x, y, s, size=15, col=INK, anchor='middle', bold=False):
    s = s.replace('&', '&amp;').replace('<', '&lt;')
    w = ' font-weight="700"' if bold else ''
    return f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" font-size="{size}"{w} fill="{col}" {FONT}>{s}</text>'


def fig_svg(w, h, body):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" '
            f'stroke-linejoin="round" stroke-linecap="round" {FONT}><rect width="{w}" height="{h}" fill="{PAPER}"/>{body}</svg>')


# ---- 7.2 common ground, two readings ------------------------------------------------------
def readings():
    W, H = 900, 460
    o = []
    o.append(rect(90, 330, 720, 100, GREEN15, stroke=GREEN, sw=3, rx=14))
    o.append(tick_icon(322, 362, .75))
    o.append(text(460, 370, 'Common ground (proven)', 18, bold=True))
    for x, s in [(210, 'Truth is larger than proof'), (450, 'No system vouches for itself'), (690, 'No machine escapes this')]:
        o.append(text(x, 408, s, 15))
    # one line rising from the base, splitting into two mirror-image paths
    for sgn in (-1, 1):
        x = 450 + sgn * 220
        o.append(path(f'M450,330 L450,290 C450,240 {x},230 {x},180', stroke=INK, sw=3))
        o.append(path(f'M{x - 8},{184} L{x},{170} L{x + 8},{184}', stroke=INK, sw=3))
    for x0, lines in [(60, ['The limits of finite minds', 'in a world that simply is']),
                      (500, ['A sign of a truth greater than us,', 'that could point to a Creator'])]:
        o.append(rect(x0, 60, 340, 105, PAPER, sw=2.4, rx=12))
        for i, l in enumerate(lines):
            o.append(text(x0 + 170, 107.5 + i * 22, l, 17))
    o.append(text(450, 206, 'You decide', 18, bold=True))
    return fig_svg(W, H, ''.join(o))


# ---- 7.3 the bookmark ---------------------------------------------------------------------
def bookmark():
    W, H = 300, 580          # after the cut list: five questions, a shorter card (as the source)
    o = [rect(20, 20, 260, 540, PAPER, sw=2.4, rx=18),
         circle(150, 52, 9, 'none', sw=2.2),
         text(150, 106, 'Questions to carry', 20, bold=True),
         line(110, 124, 190, 124, sw=2)]
    qs = [('What do I trust,', 'and why?'), ('Where does recognition', 'come from?'),
          ('What do I hold true', 'without proof?'),
          ('What might progress', 'be missing?'), ('What would change', 'my mind?')]
    for k, (a, b) in enumerate(qs):
        y = 178 + k * 80
        o.append(text(44, y, str(k + 1), 17, NOTE, anchor='start', bold=True))
        o.append(text(66, y, a, 15, anchor='start'))
        o.append(text(66, y + 22, b, 15, anchor='start'))
    return fig_svg(W, H, ''.join(o))


for name, fn in [('7.2-readings', readings), ('7.3-bookmark', bookmark)]:
    open(OUT + f'/{name}.svg', 'w').write(fn())
print('ok')
