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
# Round 2: a street bike at real size, the rider seated on the saddle with
# both feet down, his head turned up towards the signpost (three-quarter view).
GY = 950
BIKE = tint(TERRA, .55)
KAM = tint(GREEN, .28)
RW, FW, WR = 110, 410, 62                  # rear and front wheel centres, radius
WY = GY - WR
o.append(f'<ellipse cx="260" cy="{GY + 2}" rx="250" ry="10" fill="{tint(INK, .14)}"/>')
# far leg, behind the bike
o.append(limb([(262, 812), (252, 936)], PAPER, 22, sw=2.6))
o.append(f'<ellipse cx="262" cy="{GY - 6}" rx="20" ry="8" fill="{INK}"/>')
for wx in (RW, FW):                         # wheels with spokes
    o.append(circle(wx, WY, WR, INK, sw=2))
    o.append(circle(wx, WY, WR - 12, tint(SAFF, .2), sw=2))
    for k in range(8):
        t = math.radians(k * 45)
        o.append(line(wx, WY, wx + (WR - 13) * math.cos(t), WY + (WR - 13) * math.sin(t), sw=1.2))
    o.append(circle(wx, WY, 9, INK, stroke='none', sw=0))
o.append(line(RW, WY, 236, 858, sw=7))                                     # swing arm
o.append(path(f'M60,872 Q66,808 140,810', stroke=INK, sw=13))              # rear mudguard
o.append(path(f'M60,872 Q66,808 140,810', stroke=BIKE, sw=9))
o.append(rect(54, 820, 16, 12, tint(TERRA, .7), sw=2, rx=2))                # tail lamp
o.append(limb([(292, 876), (210, 878), (84, 856)], tint(SAFF, .45), 12, sw=2.4))   # exhaust
o.append(rect(214, 816, 92, 58, tint(TERRA, .3), sw=2.6, rx=10))           # engine
for k in range(4):
    o.append(line(226 + k * 20, 822, 226 + k * 20, 868, stroke=tint(TERRA, .5), sw=2))
o.append(line(352, 750, 284, 826, sw=8))                                   # down tube
o.append(line(FW, WY, 362, 730, sw=10))                                    # front fork
o.append(line(FW, WY, 362, 730, stroke=tint(SAFF, .45), sw=5))
o.append(path(f'M350,846 Q410,812 468,850', stroke=INK, sw=13))            # front mudguard
o.append(path(f'M350,846 Q410,812 468,850', stroke=BIKE, sw=9))
o.append(path('M130,816 L236,810 L246,852 L150,854 Z', fill=BIKE, sw=2.6))   # side panel
o.append(path('M236,796 Q246,752 300,744 L352,742 Q368,752 358,790 L300,800 Z', fill=BIKE, sw=2.8))   # tank
o.append(path('M104,806 Q112,786 176,782 L246,786 Q256,798 244,808 L118,814 Z', fill=INK, sw=2))       # saddle
o.append(circle(386, 752, 15, tint(SAFF, .6), sw=2.6))                     # headlamp
o.append(line(340, 722, 396, 712, sw=7))                                   # handlebar
o.append(rect(386, 706, 20, 12, INK, stroke='none', sw=0, rx=4))

# the rider, seated on the saddle
o.append(path('M162,842 Q150,740 178,664 Q206,650 240,656 Q256,720 260,838 Z', fill=KAM, sw=2.8))      # kameez, side on
o.append(limbq('M206,800 L292,800 L288,936', PAPER, 30))                    # near leg, foot down
o.append(f'<ellipse cx="302" cy="{GY - 6}" rx="22" ry="8" fill="{INK}"/>')
o.append(path('M240,784 a34,30 0 0 1 68,0 Z', fill=tint(TERRA, .3), sw=2.6))   # helmet on his knee
o.append(path('M268,762 q22,0 36,18', stroke=INK, sw=2))
# the arm holding the phone low over the helmet
o.append(limb([(216, 676), (228, 744), (270, 748)], KAM, 22, sw=2.6))
o.append(f'<g transform="rotate(-24 284 738)">' + rect(272, 718, 24, 40, INK, sw=2, rx=5)
         + rect(275, 723, 18, 30, tint(GREEN, .14), stroke='none', sw=0, rx=2)
         + path('M278,748 q5,-7 9,-2 t7,-10', stroke=TERRA, sw=1.8) + circle(291, 734, 2.2, TERRA, stroke='none', sw=0)
         + '</g>')
o.append(hand(272, 750, 11))
# head turned up towards the signpost: three-quarter view, chin raised
o.append(rect(206, 630, 30, 34, SKIN2, sw=2.4))                            # neck
o.append(f'<g transform="rotate(-22 222 618)">')
o.append(head(222, 618, 31, SKIN2, hair='short', expr='flat', look=(1, -1)))
o.append(f'<ellipse cx="198" cy="624" rx="6" ry="9" fill="{SKIN2}" stroke="{INK}" stroke-width="2.2"/>')   # ear, on the far side of the face
o.append(path('M252,616 q8,6 1,10', fill=SKIN2, stroke=INK, sw=2.2))        # nose, turned to the right
o.append('</g>')

open(OUT + '/5.4-blank-signpost.svg', 'w').write(svg(W, H, ''.join(o)))
print('ok')
