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
o.append(rect(0, 60, W, 14, tint(INK, .62), sw=2))                                    # luggage rack
for x in range(40, W, 60):
    o.append(line(x, 74, x, 90, sw=2))
# curtains tied back at each pillar
for x in (64, 432, 792):
    o.append(path(f'M{x},{WY0} Q{x + 60},{WY0 + 40} {x + 22},{WY0 + 150} Q{x + 34},{WY0 + 230} {x + 4},{WY1} L{x},{WY1} Z',
                  fill=tint(TERRA, .48), sw=2.4))
    o.append(path(f'M{x + 6},{WY0 + 150} q18,4 26,-4', stroke=tint(TERRA, .75), sw=4))
# the small reading light above the young man
o.append(rect(566, 90, 44, 16, tint(INK, .62), sw=2, rx=6))
o.append(f'<ellipse cx="588" cy="106" rx="10" ry="4" fill="{tint(SAFF, .7)}" stroke="{INK}" stroke-width="1.6"/>')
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


# ---- round 2: the pair of seats in front holds the woman; our pair holds the young man (window
# seat, further from us) and the older man (aisle seat, nearer), each in a different pose.

# the row in front: a woman in a chadar dozing against the window, partly hidden by her seat back
X3 = 230
CH = tint(TERRA, .6)
o.append(seat_base(X3))
o.append(path(f'M{X3 + 34},606 L{X3 + 30},476 Q{X3 + 2},454 {X3 - 28},478 L{X3 - 40},560 L{X3 - 80},606 Z', fill=CH, sw=2.6))
o.append(limb([(X3 + 10, 594), (X3 - 90, 592), (X3 - 96, 690)], tint(SAFF, .45), 32, sw=2.6))
o.append(f'<ellipse cx="{X3 - 108}" cy="694" rx="20" ry="8" fill="{INK}"/>')
o.append(limb([(X3 + 4, 490), (X3 - 30, 540), (X3 - 66, 576)], CH, 20, sw=2.4) + hand(X3 - 70, 578, 10, SKIN))
o.append(f'<g transform="rotate(-22 {X3} 440)">' + head(X3 - 4, 428, 30, SKIN, hair='none', expr='flat', cover=CH)
         + shut_eyes(X3 - 4, 428, 30, SKIN) + '</g>')
o.append(seat_back(X3 - 26))                                                     # her seat back, in front of her shoulder

# our pair: the window seat (further back, a little smaller and higher) and the aisle seat
XY, XO = 600, 690
o.append(f'<g transform="translate({XY} 600) scale(.92) translate({-XY} -620)">')
o.append(seat_back(XY))
o.append(seat_base(XY))
kY = tint(TERRA, .32)
o.append(limb([(XY + 10, 594), (XY - 90, 590), (XY - 96, 690)], PAPER, 32, sw=2.6))
o.append(f'<ellipse cx="{XY - 108}" cy="694" rx="20" ry="8" fill="{INK}"/>')
# body turned towards the window: shoulders angled away from us
o.append(path(f'M{XY + 34},606 L{XY + 34},472 Q{XY + 8},446 {XY - 30},462 L{XY - 44},560 L{XY - 80},606 Z', fill=kY, sw=2.6))
o.append(rect(XY - 106, 566, 56, 18, tint(TERRA, .4), sw=2.2, rx=2))          # the closed plain booklet on his knee
o.append(line(XY - 102, 575, XY - 54, 575, stroke=PAPER, sw=1.4))
o.append(limb([(XY + 4, 482), (XY - 12, 546), (XY - 70, 566)], kY, 20, sw=2.4) + hand(XY - 74, 568, 10, SKIN))   # his hand on it
# head in profile, turned to the window, chin a little raised, eyes open on the village
hx, hy = XY - 6, 408
o.append(rect(hx - 6, 430, 26, 36, SKIN, sw=2.4))
o.append(f'<g transform="rotate(8 {hx} {hy})">')
o.append(circle(hx, hy, 32, SKIN, sw=2.4))
o.append(path(f'M{hx - 30},{hy - 6} q-12,10 -1,18', fill=SKIN, stroke=INK, sw=2.4))      # nose, to the left
o.append(path(f'M{hx - 26},{hy + 20} q4,2 8,0', stroke=INK, sw=2))                       # mouth
o.append(circle(hx - 18, hy - 8, 3, INK, stroke='none', sw=0))                           # eye, open, looking out
o.append(path(f'M{hx - 26},{hy - 17} q7,-4 14,-1', stroke=INK, sw=2))                    # brow
o.append(path(f'M{hx - 30},{hy - 14} A32,32 0 0 1 {hx + 31},{hy + 6} Q{hx + 24},{hy - 4} {hx + 10},{hy - 6} Q{hx - 8},{hy - 20} {hx - 30},{hy - 14} Z', fill=INK, sw=2))   # hair
o.append(f'<ellipse cx="{hx + 10}" cy="{hy + 4}" rx="6" ry="9" fill="{SKIN}" stroke="{INK}" stroke-width="2.2"/>')   # ear
o.append('</g></g>')

# the older man in the aisle seat, nearer to us: slumped, arms folded, head back against the seat, asleep
o.append(seat_back(XO))
o.append(seat_base(XO))
kO = PAPER
o.append(limb([(XO + 10, 600), (XO - 84, 604), (XO - 108, 692)], PAPER, 34, sw=2.6))
o.append(f'<ellipse cx="{XO - 120}" cy="696" rx="20" ry="8" fill="{INK}"/>')
o.append(path(f'M{XO + 40},612 L{XO + 46},486 Q{XO + 22},462 {XO - 12},480 L{XO - 36},566 L{XO - 76},612 Z', fill=kO, sw=2.6))
o.append(limb([(XO + 26, 500), (XO - 2, 560), (XO + 36, 548)], kO, 20, sw=2.4))   # arms folded across his chest
o.append(limb([(XO + 16, 498), (XO - 16, 540), (XO + 24, 534)], kO, 20, sw=2.4))
o.append(hand(XO + 30, 532, 9, SKIN2))
o.append(f'<g transform="rotate(24 {XO + 30} 450)">' + rect(XO + 10, 446, 26, 30, SKIN2, sw=2.4)
         + head(XO + 26, 422, 30, SKIN2, hair='cap', expr='o') + beard(XO + 26, 422, 30, col=tint(INK, .2))
         + shut_eyes(XO + 26, 422, 30, SKIN2) + '</g>')

open(OUT + '/7.4-coach.svg', 'w').write(svg(W, H, ''.join(o)))
print('ok')
