"""6.1 Opening: the desert sky.

Cholistan at night: low dunes, three camels resting, a small thorn fire.
An old camel herder by the fire; a girl lying back on the sand, looking
straight up. Most of the picture is sky: the Milky Way as a soft band and
more small stars than anyone could count, thinning towards the edges.
Stars are points and tiny four-point sparkles only: no sun, moon or
crescent, no beams, no buildings or symbols, no lantern.
"""
import math
import random
from lib import *

W, H = 1200, 800
o = []
rnd = random.Random(6)
SKY = INK
HZ = 560

# ---- the sky ----------------------------------------------------------------------------
o.append('<defs>'
         '<radialGradient id="fire" cx="0.5" cy="0.5" r="0.5">'
         f'<stop offset="0" stop-color="{tint(SAFF, .7)}" stop-opacity=".9"/>'
         f'<stop offset=".5" stop-color="{tint(SAFF, .5)}" stop-opacity=".35"/>'
         f'<stop offset="1" stop-color="{tint(SAFF, .4)}" stop-opacity="0"/></radialGradient>'
         '<linearGradient id="band" x1="0" y1="0" x2="1" y2="0">'
         f'<stop offset="0" stop-color="{tint(INK, .55)}" stop-opacity="0"/>'
         f'<stop offset=".5" stop-color="{tint(INK, .62)}" stop-opacity=".55"/>'
         f'<stop offset="1" stop-color="{tint(INK, .55)}" stop-opacity="0"/></linearGradient>'
         '<filter id="soft"><feGaussianBlur stdDeviation="18"/></filter>'
         '</defs>')
o.append(rect(0, 0, W, HZ + 40, SKY, stroke='none', sw=0))
# the Milky Way: a soft, blurred band across the sky
o.append(f'<g transform="rotate(-24 600 300)" filter="url(#soft)">'
         f'<ellipse cx="600" cy="300" rx="760" ry="70" fill="url(#band)"/>'
         f'<ellipse cx="640" cy="290" rx="460" ry="34" fill="{tint(INK, .55)}" opacity=".35"/></g>')


def band_dist(x, y):
    """distance from the Milky Way's centre line"""
    a = math.radians(-24)
    dx, dy = x - 600, y - 300
    return abs(-dx * math.sin(a) + dy * math.cos(a))


# stars: dense in the band and towards the middle, thinning to the edges
for _ in range(1500):
    x, y = rnd.uniform(0, W), rnd.uniform(0, HZ - 30)
    edge = min(x, W - x, y + 200) / 400          # 0 at the edges
    d = band_dist(x, y)
    keep = (.25 + .75 * min(1, edge)) * (1.0 if d < 70 else .55 if d < 160 else .3)
    if rnd.random() > keep:
        continue
    r = rnd.choice([.6, .7, .8, .9, 1.1, 1.4]) * (1.15 if d < 70 else 1)
    col = rnd.choice([PAPER, PAPER, tint(SAFF, .25), tint(INK, .2)])
    op = .35 + .65 * min(1, edge) * rnd.random()
    o.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{col}" opacity="{op:.2f}"/>')
# a few tiny four-point sparkles
for (x, y, s) in [(180, 90, 7), (420, 160, 6), (760, 70, 8), (980, 200, 6), (560, 260, 5), (1080, 110, 7), (300, 330, 5), (860, 380, 5)]:
    o.append(f'<path d="M{x},{y - s} Q{x},{y} {x + s},{y} Q{x},{y} {x},{y + s} Q{x},{y} {x - s},{y} Q{x},{y} {x},{y - s} Z" fill="{PAPER}" opacity=".9"/>')

# ---- the dunes ------------------------------------------------------------------------------
o.append(path(f'M0,{HZ} Q220,{HZ - 40} 420,{HZ - 8} Q640,{HZ - 50} 860,{HZ - 14} Q1040,{HZ - 40} {W},{HZ - 12} L{W},{H} L0,{H} Z',
              fill=tint(TERRA, .42), stroke=tint(TERRA, .6), sw=2))
o.append(path(f'M0,{HZ + 50} Q300,{HZ + 10} 560,{HZ + 46} Q860,{HZ + 6} {W},{HZ + 40} L{W},{H} L0,{H} Z',
              fill=tint(SAFF, .38), stroke=tint(SAFF, .6), sw=2))
o.append(path(f'M0,{HZ + 130} Q360,{HZ + 96} 700,{HZ + 128} Q960,{HZ + 150} {W},{HZ + 120} L{W},{H} L0,{H} Z',
              fill=tint(SAFF, .3), stroke='none', sw=0))
for (x, y) in [(120, 640), (380, 618), (900, 626), (1060, 660)]:        # ripples in the sand
    o.append(path(f'M{x},{y} q30,-8 60,0', stroke=tint(SAFF, .55), sw=1.8))


# ---- three camels resting, folded on the sand -----------------------------------------------------
def camel(x, y, s, flip=False):
    col, dark = tint(TERRA, .5), tint(TERRA, .68)
    g = f'<g transform="translate({x} {y}) scale({-s if flip else s} {s})">'
    g += f'<ellipse cx="0" cy="18" rx="74" ry="12" fill="{tint(INK, .25)}" opacity=".5"/>'
    g += path('M-70,16 Q-74,-14 -40,-26 Q-18,-58 8,-30 Q30,-34 52,-18 Q70,-6 68,16 Z', fill=col, sw=3)     # folded body and hump
    g += limbq('M50,-4 Q78,-12 80,-50', col, 22, sw=3)                       # thick neck
    g += f'<ellipse cx="94" cy="-56" rx="22" ry="12" fill="{col}" stroke="{INK}" stroke-width="3" transform="rotate(14 94 -56)"/>'   # head
    g += path('M76,-66 l-4,-8', stroke=INK, sw=2.4)                         # ear
    g += circle(92, -60, 2, INK, stroke='none', sw=0)
    g += path('M-56,16 h40 M10,16 h44', stroke=dark, sw=4)                 # folded legs
    g += path('M-70,0 q-10,6 -8,16', stroke=INK, sw=2.4)                    # tail
    return g + '</g>'


o.append(camel(150, 622, .95))
o.append(camel(320, 604, .8))
o.append(camel(1040, 640, .9, flip=True))

# ---- the thorn fire and its glow ---------------------------------------------------------------------
FX, FY = 600, 706
o.append(f'<ellipse cx="{FX}" cy="{FY - 10}" rx="260" ry="150" fill="url(#fire)"/>')
for (a, b) in [((-30, 10), (26, -8)), ((-24, -8), (30, 12)), ((-8, 14), (6, -14))]:
    o.append(line(FX + a[0], FY + a[1], FX + b[0], FY + b[1], stroke=tint(TERRA, .7), sw=5))
    o.append(path(f'M{FX + a[0] + 10},{FY + a[1]} l-4,-6 M{FX + b[0] - 8},{FY + b[1]} l5,-5', stroke=INK, sw=1.6))
o.append(path(f'M{FX - 20},{FY + 2} Q{FX - 24},{FY - 30} {FX - 6},{FY - 48} Q{FX - 2},{FY - 26} {FX + 6},{FY - 36} '
              f'Q{FX + 18},{FY - 54} {FX + 14},{FY - 70} Q{FX + 34},{FY - 40} {FX + 22},{FY + 2} Z', fill=SAFF, stroke=TERRA, sw=2.2))
o.append(path(f'M{FX - 8},{FY} Q{FX - 10},{FY - 18} {FX + 2},{FY - 28} Q{FX + 12},{FY - 14} {FX + 8},{FY} Z', fill=tint(SAFF, .4), stroke='none', sw=0))

# ---- the old herder by the fire, looking into it ---------------------------------------------------------
hx, hy = 470, 640
CHADAR = tint(TERRA, .55)
o.append(path(f'M{hx - 74},{hy + 98} Q{hx - 86},{hy + 70} {hx - 46},{hy + 70} L{hx + 46},{hy + 70} Q{hx + 86},{hy + 70} {hx + 74},{hy + 98} Z', fill=PAPER, sw=2.6))   # folded legs, shalwar
o.append(kameez(hx, hy - 4, 96, 118, hy + 82, CHADAR, sw=2.8))                    # chadar round the shoulders
o.append(path(f'M{hx - 18},{hy - 4} L{hx - 12},{hy + 82} L{hx + 12},{hy + 82} L{hx + 18},{hy - 4} Z', fill=PAPER, sw=2.2))   # kameez at the front
o.append(limb([(hx + 40, hy + 8), (hx + 50, hy + 48), (hx + 30, hy + 68)], CHADAR, 18, sw=2.4))
o.append(hand(hx + 30, hy + 70, 9, SKIN2))
o.append(head(hx, hy - 30, 28, SKIN2, hair='none', expr='smile', look=(.9, .6)))
o.append(beard(hx, hy - 30, 28, col=tint(INK, .2)))
o.append(path(f'M{hx - 6},{hy - 14} q10,6 18,0', stroke=INK, sw=2))
# turban
o.append(path(f'M{hx - 30},{hy - 38} Q{hx - 34},{hy - 72} {hx},{hy - 74} Q{hx + 34},{hy - 72} {hx + 30},{hy - 38} '
              f'Q{hx},{hy - 50} {hx - 30},{hy - 38} Z', fill=PAPER, sw=2.6))
o.append(path(f'M{hx - 26},{hy - 52} Q{hx},{hy - 66} {hx + 28},{hy - 50} M{hx - 22},{hy - 62} Q{hx + 4},{hy - 74} {hx + 24},{hy - 60}',
              stroke=tint(INK, .35), sw=1.8))

# ---- the girl lying on her back, seen from the side, looking up at the stars (round 2) -------------------
gx, gy = 712, 722            # her head
DUP = tint(TERRA, .42)
GKAM = tint(GREEN, .25)
o.append(f'<ellipse cx="{gx + 110}" cy="{gy + 22}" rx="150" ry="9" fill="{tint(INK, .2)}" opacity=".4"/>')
# legs, knees bent: shalwar, feet flat on the sand
o.append(limb([(gx + 120, gy + 10), (gx + 176, gy - 34), (gx + 222, gy + 14)], PAPER, 24, sw=2.6))
o.append(f'<ellipse cx="{gx + 230}" cy="{gy + 20}" rx="14" ry="6" fill="{INK}"/>')
# body along the sand: kameez
o.append(limb([(gx + 30, gy + 6), (gx + 128, gy + 8)], GKAM, 34, sw=2.6))
o.append(path(f'M{gx + 112},{gy - 10} Q{gx + 140},{gy - 18} {gx + 152},{gy - 6} L{gx + 138},{gy + 22} L{gx + 112},{gy + 24} Z', fill=GKAM, sw=2.4))   # kameez hem over the thigh
# far arm, then near arm: elbows up beside her head, hands folded behind it
o.append(limb([(gx + 34, gy - 4), (gx - 2, gy - 66), (gx - 22, gy + 2)], tint(GREEN, .35), 13, sw=2.2))
o.append(limb([(gx + 40, gy - 2), (gx + 8, gy - 64), (gx - 18, gy + 6)], GKAM, 14, sw=2.4))
# dupatta behind her head, on the sand
o.append(f'<ellipse cx="{gx - 6}" cy="{gy + 6}" rx="34" ry="22" fill="{DUP}" stroke="{INK}" stroke-width="2.4"/>')
# head in profile, face turned up to the sky: forehead, nose, lips, chin along the top
o.append(path(f'M{gx - 17},{gy - 14} Q{gx - 12},{gy - 22} {gx - 4},{gy - 22} L{gx + 2},{gy - 31} Q{gx + 6},{gy - 30} {gx + 7},{gy - 23} '
              f'Q{gx + 11},{gy - 25} {gx + 12},{gy - 21} Q{gx + 17},{gy - 22} {gx + 20},{gy - 16} Q{gx + 25},{gy - 8} {gx + 22},{gy - 2} '
              f'A22,22 0 1 1 {gx - 17},{gy - 14} Z', fill=SKIN, sw=2.4))
o.append(circle(gx - 6, gy - 13, 2.4, INK, stroke='none', sw=0))                         # eye, open, looking up
o.append(path(f'M{gx - 12},{gy - 18} q4,-3 9,-2', stroke=INK, sw=1.8))                   # brow
o.append(path(f'M{gx + 8},{gy - 22} l3,1', stroke=INK, sw=1.6))                           # lips
# dupatta round the back of her head and over her shoulders
o.append(path(f'M{gx - 21},{gy - 7} A22,22 0 0 0 {gx + 17},{gy + 14}', stroke=INK, sw=13))
o.append(path(f'M{gx - 21},{gy - 7} A22,22 0 0 0 {gx + 17},{gy + 14}', stroke=DUP, sw=8))
o.append(path(f'M{gx + 16},{gy + 10} Q{gx + 24},{gy - 4} {gx + 34},{gy - 10} Q{gx + 58},{gy - 16} {gx + 80},{gy - 8} '
              f'L{gx + 80},{gy + 22} Q{gx + 54},{gy + 28} {gx + 18},{gy + 20} Z', fill=DUP, sw=2.4))

open(OUT + '/6.1-desert-sky.svg', 'w').write(svg(W, H, ''.join(o)))
print('ok')
