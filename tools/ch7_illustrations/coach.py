"""7.4 Closing: the journey goes on.

Evening just after sunset, inside a long-distance coach on a highway, seen
across the aisle. A young man by the window, a closed plain booklet on his
knee, head turned to look out. Around him an older man dozing against the
seat and a woman in a chadar asleep. Plain seats, a curtain tied back, a
small reading light. Through the window: flat fields, a canal, a line of
trees and a distant village with a few lit windows, the sky from pale
terracotta at the horizon to deep ink above. No sun, words or symbols.
"""
from lib import *

W, H = 1200, 800
o = []
WY0, WY1 = 120, 470                 # the window band
HZ = 380                            # horizon seen through the window
SEAT = tint(GREEN, .5)
SEAT_D = tint(GREEN, .65)


def shut_eyes(cx, cy, r, skin):
    out = []
    ex, ey = r * .36, cy - r * .02
    for s in (-1, 1):
        x = cx + s * ex
        out.append(circle(x, ey, r * .16, skin, stroke='none', sw=0))
        out.append(path(f'M{x - r * .14:.1f},{ey - r * .02:.1f} q{r * .14:.1f},{r * .1:.1f} {r * .28:.1f},0', stroke=INK, sw=max(1.6, r * .07)))
    return ''.join(out)


# ---- the view through the window ---------------------------------------------------------
o.append('<defs><linearGradient id="dusk" x1="0" y1="0" x2="0" y2="1">'
         f'<stop offset="0" stop-color="{INK}"/><stop offset=".55" stop-color="{tint(INK, .75)}"/>'
         f'<stop offset="1" stop-color="{tint(TERRA, .32)}"/></linearGradient>'
         f'<clipPath id="win"><rect x="60" y="{WY0}" width="1080" height="{WY1 - WY0}"/></clipPath></defs>')
o.append('<g clip-path="url(#win)">')
o.append(rect(60, WY0, 1080, HZ - WY0, 'url(#dusk)', stroke='none', sw=0))
for (x, y) in [(220, 160), (470, 140), (760, 170), (990, 150), (1080, 200), (360, 210)]:      # first faint stars
    o.append(circle(x, y, 1.4, PAPER, stroke='none', sw=0, extra='opacity=".7"'))
# distant village with a few lit windows
for (x, w, h) in [(450, 40, 26), (492, 30, 34), (526, 46, 22), (576, 28, 30)]:
    o.append(rect(x, HZ - h, w, h, tint(INK, .62), stroke='none', sw=0))
for (x, y) in [(462, HZ - 14), (502, HZ - 22), (540, HZ - 12), (584, HZ - 18)]:
    o.append(rect(x, y, 6, 6, tint(SAFF, .8), stroke='none', sw=0))
# a line of trees
for x in range(70, 1140, 34):
    if 430 < x < 620:
        continue
    r = 14 + (x * 7) % 9
    o.append(f'<ellipse cx="{x}" cy="{HZ - r + 4}" rx="{r + 4}" ry="{r}" fill="{tint(GREEN, .72)}"/>')
# fields and the canal catching the last light
o.append(rect(60, HZ, 1080, WY1 - HZ, tint(GREEN, .58), stroke='none', sw=0))
o.append(path(f'M60,{HZ + 34} L1140,{HZ + 22} L1140,{HZ + 40} L60,{HZ + 56} Z', fill=tint(TERRA, .3), stroke='none', sw=0))
for k in range(5):
    y = HZ + 64 + k * 9
    o.append(line(60, y, 1140, y - 6, stroke=tint(GREEN, .66), sw=2))
o.append('</g>')

# ---- the coach interior: wall, window frames, curtains, rack, light ---------------------------
o.append(rect(0, 0, W, WY0, tint(SAFF, .3), stroke='none', sw=0))                 # ceiling
o.append(rect(0, WY1, W, 230, tint(SAFF, .38), stroke='none', sw=0))             # wall under the window
o.append(rect(0, 0, 60, WY1, tint(SAFF, .38), stroke='none', sw=0))
o.append(rect(1140, 0, 60, WY1, tint(SAFF, .38), stroke='none', sw=0))
o.append(rect(60, WY0, 1080, WY1 - WY0, 'none', sw=4, rx=10))
for x in (420, 780):                                                                 # window pillars
    o.append(rect(x - 12, WY0, 24, WY1 - WY0, tint(SAFF, .38), sw=2.6))
o.append(rect(0, 60, W, 14, tint(INK, .3), sw=2))                                    # luggage rack
for x in range(40, W, 60):
    o.append(line(x, 74, x, 90, sw=2))
# curtains tied back at each pillar
for x in (64, 432, 792):
    o.append(path(f'M{x},{WY0} Q{x + 60},{WY0 + 40} {x + 22},{WY0 + 150} Q{x + 34},{WY0 + 230} {x + 4},{WY1} L{x},{WY1} Z',
                  fill=tint(TERRA, .48), sw=2.4))
    o.append(path(f'M{x + 6},{WY0 + 150} q18,4 26,-4', stroke=tint(TERRA, .75), sw=4))
# the small reading light above the young man
o.append(rect(586, 90, 44, 16, tint(INK, .3), sw=2, rx=6))
o.append(f'<ellipse cx="608" cy="106" rx="10" ry="4" fill="{tint(SAFF, .7)}" stroke="{INK}" stroke-width="1.6"/>')
o.append(rect(0, 700, W, 100, tint(TERRA, .5), stroke='none', sw=0))               # aisle floor
o.append(line(0, 700, W, 700, sw=2.4))


# ---- seats and passengers, all facing left (the way the coach is going) ------------------------------
def seat_back(x):
    """the back of a seat, behind a passenger whose hip is at x"""
    return (path(f'M{x + 40},620 L{x + 58},300 Q{x + 62},268 {x + 92},272 Q{x + 116},280 {x + 112},310 L{x + 96},640 Z', fill=SEAT, sw=2.6)
            + rect(x + 54, 262, 50, 40, SEAT_D, sw=2.4, rx=12))


def seat_base(x):
    return (rect(x - 100, 600, 210, 40, SEAT, sw=2.6, rx=12)
            + line(x - 80, 640, x - 80, 700, sw=5) + line(x + 80, 640, x + 80, 700, sw=5))


def sitter(x, top, legs, skin, headfn, arms, book=False):
    """side-on seated passenger, facing left, hip at (x, 600)"""
    out = [limb([(x + 10, 594), (x - 90, 590), (x - 96, 690)], legs, 32, sw=2.6),          # thigh and shin
           f'<ellipse cx="{x - 108}" cy="{694}" rx="20" ry="8" fill="{INK}"/>',
           path(f'M{x + 34},606 L{x + 30},470 Q{x + 4},450 {x - 26},470 L{x - 44},560 L{x - 80},606 Z', fill=top, sw=2.6)]   # kameez, side on
    if book:
        out.append(rect(x - 104, 566, 54, 18, tint(TERRA, .4), sw=2.2, rx=2))              # the closed booklet on his knee
        out.append(line(x - 100, 575, x - 54, 575, stroke=PAPER, sw=1.4))
    out.append(arms)
    out.append(headfn)
    return ''.join(out)


# row 1: an older man dozing, head against the seat
X1 = 230
o.append(seat_back(X1))
o.append(seat_base(X1))
k1 = PAPER
o.append(sitter(X1, k1, PAPER, SKIN2,
                f'<g transform="rotate(16 {X1 + 30} 430)">' + rect(X1 + 2, 440, 26, 30, SKIN2, sw=2.4)
                + head(X1 + 20, 414, 30, SKIN2, hair='cap', expr='flat') + beard(X1 + 20, 414, 30, col=tint(INK, .2))
                + shut_eyes(X1 + 20, 414, 30, SKIN2) + '</g>',
                limb([(X1 + 6, 480), (X1 - 6, 548), (X1 - 60, 570)], k1, 20, sw=2.4) + hand(X1 - 64, 572, 10, SKIN2)))

# row 2: the young man by the window, a closed booklet on his knee, looking out
X2 = 610
o.append(seat_back(X2))
o.append(seat_base(X2))
k2 = tint(TERRA, .32)
o.append(sitter(X2, k2, PAPER, SKIN,
                rect(X2 - 10, 438, 26, 34, SKIN, sw=2.4)
                + f'<g transform="rotate(6 {X2 + 2} 410)">' + head(X2 + 2, 410, 32, SKIN, hair='short', expr='flat', look=(-1, -.7))
                + f'<ellipse cx="{X2 + 34}" cy="{414}" rx="6" ry="9" fill="{SKIN}" stroke="{INK}" stroke-width="2.2"/>' + '</g>',
                limb([(X2 + 6, 480), (X2 - 8, 548), (X2 - 66, 566)], k2, 20, sw=2.4) + hand(X2 - 70, 568, 10, SKIN),
                book=True))

# row 3: a woman in a chadar, asleep
X3 = 990
o.append(seat_back(X3))
o.append(seat_base(X3))
CH = tint(TERRA, .6)
o.append(sitter(X3, CH, tint(SAFF, .45), SKIN,
                f'<g transform="rotate(16 {X3 + 34} 420)">'
                + head(X3 + 10, 420, 30, SKIN, hair='none', expr='flat', cover=CH) + shut_eyes(X3 + 10, 420, 30, SKIN) + '</g>',
                limb([(X3 + 6, 484), (X3 - 10, 548), (X3 - 64, 566)], CH, 20, sw=2.4) + hand(X3 - 68, 568, 10, SKIN)))

open(OUT + '/7.4-coach.svg', 'w').write(svg(W, H, ''.join(o)))
print('ok')
