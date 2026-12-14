"""5.4 Means and ends: the blank signpost.

A road junction at the edge of a city, evening: a wide new road, lights
coming on, traffic in soft streaks, a flyover beyond. A young man on a new
motorbike, helmet on his knee, a phone with a simple map shape in his hand,
looks up at a tall signpost whose arms are all blank. No sun in the sky;
no lantern, tick or sun anywhere; no words.
"""
import math
from lib import *

W, H = 800, 1000
HZ = 520                    # horizon
VX = 330                    # vanishing point x
o = []

# ---- evening sky, no sun disc ------------------------------------------------------------
o.append('<defs><linearGradient id="sky" x1="0" y1="0" x2="0" y2="1">'
         f'<stop offset="0" stop-color="{tint(TERRA, .26)}"/><stop offset=".6" stop-color="{tint(TERRA, .14)}"/>'
         f'<stop offset="1" stop-color="{tint(SAFF, .34)}"/></linearGradient></defs>')
o.append(f'<rect x="0" y="0" width="{W}" height="{HZ}" fill="url(#sky)"/>')
# the city beyond: towers in terracotta tints, a few lit windows
for (x, w, h, t) in [(0, 70, 120, .3), (64, 50, 170, .36), (120, 80, 100, .3), (430, 60, 150, .34), (486, 90, 110, .3),
                     (570, 50, 190, .38), (616, 80, 130, .32), (690, 110, 90, .3)]:
    o.append(rect(x, HZ - h, w, h, tint(TERRA, t), stroke=tint(TERRA, .5), sw=1.4))
    for k in range(int(h / 34)):
        if (x + k) % 3:
            o.append(rect(x + 12, HZ - h + 14 + k * 30, 8, 8, tint(SAFF, .6), stroke='none', sw=0))
# the flyover in the distance
o.append(poly([(0, 436), (W, 410), (W, 430), (0, 456)], tint(TERRA, .4), sw=2))
for x in (90, 260, 470, 660):
    y = 456 - x * 26 / W
    o.append(rect(x - 7, y, 14, HZ - y, tint(TERRA, .4), stroke=tint(TERRA, .6), sw=1.4))
for i, x in enumerate(range(40, W, 110)):      # cars on the flyover as small light streaks
    y = 440 - x * 26 / W
    o.append(path(f'M{x},{y} h{30 + (i % 2) * 14}', stroke=tint(SAFF, .7), sw=4))

# ---- the ground and the wide road ------------------------------------------------------------
o.append(rect(0, HZ, W, H - HZ, tint(GREEN, .12), stroke='none', sw=0))
o.append(poly([(VX - 40, HZ), (VX + 40, HZ), (W + 380, H), (-460, H)], tint(SAFF, .22), sw=2.6))
o.append(poly([(0, 640), (W, 640), (W, 700), (0, 700)], tint(SAFF, .22), stroke='none', sw=0))   # the cross road
o.append(line(0, 640, VX - 116, 640, sw=2.4))
o.append(line(VX + 134, 640, W, 640, sw=2.4))
for t in (.2, .45, .7):                       # lane dashes towards the horizon
    for k in range(6):
        a, b = .1 + k * .16, .16 + k * .16
        xa = VX + (W * t - 150 - VX) * a
        xb = VX + (W * t - 150 - VX) * b
        o.append(line(xa, HZ + (H - HZ) * a, xb, HZ + (H - HZ) * b, stroke=PAPER, sw=2 + 4 * a))
# traffic: soft streaks along the lanes, a few cars as simple shapes inside them
for (x0, y0, x1, y1, w) in [(VX + 6, HZ + 20, VX + 60, HZ + 120, 10), (VX - 20, HZ + 26, VX - 120, HZ + 150, 12),
                             (40, 664, 300, 664, 14), (470, 676, 790, 676, 14)]:
    o.append(line(x0, y0, x1, y1, stroke=tint(SAFF, .5), sw=w, extra='opacity=".7"'))
    o.append(line(x0, y0, x1, y1, stroke=tint(TERRA, .3), sw=w * .4))
o.append(rect(250, 652, 54, 22, tint(TERRA, .45), sw=2, rx=8))
o.append(rect(560, 662, 54, 22, tint(GREEN, .3), sw=2, rx=8))
# street lights coming on along the road
for (x, top, s) in [(VX - 70, HZ - 52, .4), (VX - 150, HZ - 90, .6), (VX + 86, HZ - 56, .4), (VX + 190, HZ - 104, .62)]:
    o.append(line(x, HZ + 60 * s, x, top, stroke=INK, sw=3 * s + 1))
    o.append(circle(x, top, 18 * s, tint(SAFF, .5), stroke='none', sw=0))
    o.append(circle(x, top, 7 * s, tint(SAFF, .85), sw=1.4))

# ---- the tall signpost, every arm blank ------------------------------------------------------
PX = 610
o.append(rect(PX - 9, 150, 18, 830, tint(TERRA, .5), sw=2.6, rx=4))
o.append(rect(PX - 22, 960, 44, 16, tint(TERRA, .5), sw=2.4))


def arm(y, angle, length, right=True):
    """a blank board pointing one way, pivoted on the post"""
    w, h = length, 40
    sgn = 1 if right else -1
    x0 = PX + sgn * 8
    xt = x0 + sgn * w
    pts = [(x0, y - h / 2), (xt - sgn * 22, y - h / 2), (xt, y), (xt - sgn * 22, y + h / 2), (x0, y + h / 2)]
    return f'<g transform="rotate({angle} {PX} {y})">' + poly(pts, PAPER, sw=2.6) + '</g>'


for (y, a, L, r) in [(190, -14, 170, True), (250, 10, 200, False), (318, 8, 160, True), (380, -18, 190, False), (444, 22, 150, True)]:
    o.append(arm(y, a, L, r))
o.append(circle(PX, 150, 10, tint(TERRA, .5), sw=2.4))

# ---- the young man on a new motorbike, stopped at the junction ---------------------------------
GY = 950
BIKE = tint(TERRA, .55)
for wx in (120, 360):                     # wheels
    o.append(circle(wx, GY - 50, 50, INK, sw=2.6))
    o.append(circle(wx, GY - 50, 32, tint(SAFF, .2), sw=2))
    o.append(circle(wx, GY - 50, 8, INK, stroke='none', sw=0))
o.append(f'<ellipse cx="240" cy="{GY + 2}" rx="210" ry="10" fill="{tint(INK, .14)}"/>')
o.append(path(f'M120,{GY - 50} L180,{GY - 120} L300,{GY - 124} L360,{GY - 50}', stroke=INK, sw=6))     # frame
o.append(path(f'M150,{GY - 120} Q160,{GY - 160} 240,{GY - 160} L330,{GY - 150} Q352,{GY - 130} 330,{GY - 110} L180,{GY - 104} Z',
              fill=BIKE, sw=2.6))                                                                   # tank and body
o.append(path(f'M120,{GY - 150} Q140,{GY - 168} 190,{GY - 162} L200,{GY - 146} L130,{GY - 140} Z', fill=INK, sw=2))  # seat
o.append(line(352, GY - 150, 384, GY - 200, sw=5))          # fork up to the bars
o.append(line(370, GY - 204, 404, GY - 196, sw=6))          # handlebar
o.append(rect(386, GY - 186, 22, 16, tint(SAFF, .6), sw=2, rx=4))     # headlamp
o.append(path(f'M70,{GY - 90} Q90,{GY - 112} 130,{GY - 108}', stroke=INK, sw=5))   # rear mudguard

# the rider, seated, facing right, looking up at the signpost
KAM = tint(GREEN, .28)
LEG = "o.append(limbq(f'M196,{GY - 168} L282,{GY - 176} L262,{GY - 74}', PAPER, 32))"
o.append(path(f'M140,{GY - 170} Q130,{GY - 260} 160,{GY - 330} L230,{GY - 334} Q250,{GY - 260} 252,{GY - 170} Z',
              fill=KAM, sw=2.8))                                                        # kameez, side on
# helmet resting on his knee
exec(LEG)
o.append(f'<ellipse cx="272" cy="{GY - 68}" rx="22" ry="8" fill="{INK}"/>')
o.append(path(f'M248,{GY - 190} a36,32 0 0 1 72,0 Z', fill=tint(TERRA, .3), sw=2.6))
o.append(path(f'M288,{GY - 212} q20,4 28,20', stroke=INK, sw=2))
# the arm holding the phone up in front of him
o.append(limbq(f'M210,{GY - 320} Q256,{GY - 270} 266,{GY - 300}', KAM, 22))
o.append(hand(272, GY - 304, 12))
o.append(f'<g transform="rotate(-20 286 {GY - 316})">' + rect(274, GY - 344, 26, 44, INK, sw=2, rx=5)
         + rect(277, GY - 339, 20, 34, tint(GREEN, .14), stroke='none', sw=0, rx=2)
         + path(f'M280,{GY - 312} q6,-8 10,-2 t8,-10', stroke=TERRA, sw=1.8) + circle(296, GY - 324, 2.4, TERRA, stroke='none', sw=0)
         + '</g>')
o.append(head(206, GY - 370, 36, SKIN2, hair='short', expr='flat', look=(.9, -.8)))

open(OUT + '/5.4-blank-signpost.svg', 'w').write(svg(W, H, ''.join(o)))
print('ok')
