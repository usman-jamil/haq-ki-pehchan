"""4.1 Opening: still working, or stuck?

Round 2: phone at real size with its screen in an inset bubble; natural
arms; the customer at the counter's end, facing the repairer.

A mobile-phone market passage, late afternoon. The repairer holds a phone up
at eye level; the customer leans in. The screen shows only a loading circle
(ink dots, one darker). No lantern, tick or sun; signboards blank.
"""
import math
from lib import *

W, H = 1200, 800
o = []

WALL = tint(SAFF, .16)
CEIL = tint(TERRA, .18)
FLOOR = tint(SAFF, .26)
SHOPIN = tint(TERRA, .12)          # inside the little shops
SIGN = PAPER
GLASS = tint(GREEN, .14)           # glass counter top
WOOD = tint(TERRA, .3)
WOOD_D = tint(TERRA, .45)
GOODS = [tint(TERRA, .35), tint(GREEN, .3), PAPER, tint(SAFF, .45), tint(INK, .3), tint(TERRA, .2)]

# ---- the covered passage in perspective -----------------------------------------
VX, VY = 600, 330                    # vanishing point
NX0, NX1 = 440, 760                  # far end of the passage
FT, FB = 200, 470                    # far end top and bottom
o.append(rect(0, 0, W, H, WALL, stroke='none', sw=0))
o.append(poly([(0, 0), (W, 0), (NX1, FT), (NX0, FT)], CEIL, sw=2.5))
o.append(poly([(0, H), (NX0, FB), (NX1, FB), (W, H)], FLOOR, sw=2.5))
# the far end opens on the late-afternoon street
o.append(rect(NX0, FT, NX1 - NX0, FB - FT, tint(SAFF, .42), sw=2.5))
for (x0, x1, top) in [(450, 520, 300), (520, 600, 280), (600, 660, 310), (660, 750, 290)]:
    o.append(rect(x0, top, x1 - x0, FB - top, tint(SAFF, .24), stroke=tint(SAFF, .6), sw=1.5))
# tube lights along the ceiling
for t in (.18, .45, .7):
    y = FT * t
    xa, xb = NX0 * t, W - (W - NX1) * t
    o.append(poly([(xa + 140 * (1 - t), y + 6), (xb - 140 * (1 - t), y + 6), (xb - 140 * (1 - t), y + 6 + 10 * (1 - t) + 3),
                   (xa + 140 * (1 - t), y + 6 + 10 * (1 - t) + 3)], PAPER, sw=1.6))


def side(u, v, left=True):
    """point on a side wall: u 0 near .. 1 far, v 0 floor .. 1 ceiling line"""
    if left:
        x = u * NX0
    else:
        x = W - u * (W - NX1)
    yb = H + (FB - H) * u
    yt = 60 + (FT - 60) * u
    return (x, yb + (yt - yb) * v)


for left in (True, False):
    S = lambda u, v: side(u, v, left)
    for k, (u1, u2) in enumerate([(.04, .3), (.36, .58), (.63, .8), (.84, .95)]):
        # opening of the shop
        o.append(poly([S(u1, .05), S(u2, .05), S(u2, .62), S(u1, .62)], SHOPIN, sw=2.4))
        # shelves crowded with covers, chargers, boxes
        for v in (.2, .34, .48):
            o.append(path('M%.1f,%.1f L%.1f,%.1f' % (*S(u1, v), *S(u2, v)), stroke=WOOD_D, sw=2))
            n = max(3, int((u2 - u1) * 40))
            for i in range(n):
                uu = u1 + (u2 - u1) * (i + .5) / n
                x, y = S(uu, v)
                sz = 13 * (1 - uu * .62)
                hgt = sz * (1.7 if (i + k) % 3 else 1.1)
                o.append(rect(x - sz / 2, y - hgt, sz * .9, hgt, GOODS[(i * 2 + k + int(v * 10)) % len(GOODS)], sw=1.1, rx=sz * .15))
        # cables hanging in loops from a rail at the top of the opening
        n = max(2, int((u2 - u1) * 14))
        for i in range(n):
            uu = u1 + (u2 - u1) * (i + .5) / n
            x, y = S(uu, .6)
            sz = 16 * (1 - uu * .6)
            o.append(path(f'M{x - sz / 2:.1f},{y:.1f} q{sz / 2:.1f},{sz * 1.6:.1f} {sz:.1f},0', stroke=INK, sw=1.3))
            o.append(rect(x - sz * .12, y + sz * .7, sz * .24, sz * .35, PAPER, sw=1, rx=1))
        # counter edge of the shop
        o.append(poly([S(u1, .05), S(u2, .05), S(u2, .16), S(u1, .16)], WOOD, sw=2))
        # blank signboard above
        o.append(poly([S(u1 + .01, .67), S(u2 - .01, .67), S(u2 - .01, .8), S(u1 + .01, .8)], SIGN, sw=2.2))


# ---- background shoppers ------------------------------------------------------------
def small_person(x, yf, s, top, bottom, hair='short', cover=None, look=(0, 0), skin=SKIN, expr='smile', bag=None):
    out = ''
    if bottom:
        out += shalwar(x, yf - 34 * s, yf, 26 * s, bottom, sw=2)
    if cover:
        out += path(f'M{x - 16 * s:.1f},{yf - 4 * s:.1f} L{x - 14 * s:.1f},{yf - 70 * s:.1f} Q{x:.1f},{yf - 80 * s:.1f} {x + 14 * s:.1f},{yf - 70 * s:.1f} L{x + 16 * s:.1f},{yf - 4 * s:.1f} Z',
                    fill=cover, sw=2)
    else:
        out += kameez(x, yf - 72 * s, 26 * s, 30 * s, yf - 30 * s, top, sw=2)
    if bag:
        out += limb([(x + 11 * s, yf - 68 * s), (x + 15 * s, yf - 46 * s)], top if not cover else cover, 5 * s, sw=2)
        out += rect(x + 9 * s, yf - 46 * s, 14 * s, 15 * s, bag, sw=2, rx=2)
    out += head(x, yf - 84 * s, 10 * s, skin, hair=hair, expr=expr, look=look, sw=2, cover=cover)
    return out


o.append(small_person(486, 500, .85, tint(GREEN, .25), PAPER, hair='short', look=(1, 0)))
o.append(small_person(716, 494, .8, None, PAPER, cover=tint(TERRA, .35), look=(-1, 0), bag=tint(SAFF, .4)))
o.append(small_person(752, 500, .82, tint(SAFF, .35), PAPER, hair='jinnah', look=(-1, 0)))

# ---- the repairer, behind the counter --------------------------------------------
# Round 2: natural proportions (arms reach mid-thigh at most), the phone at
# its real size in one hand, its screen enlarged in an inset bubble.
COAT = tint(SAFF, .28)
rx, ry = 370, 262                 # head centre
o.append(kameez(rx, 312, 140, 160, 640, COAT))
o.append(poly([(rx - 68, 320), (rx - 24, 316), (rx - 18, 640), (rx - 80, 640)], INK75))     # waistcoat
o.append(poly([(rx + 68, 320), (rx + 24, 316), (rx + 18, 640), (rx + 80, 640)], INK75))
o.append(circle(rx + 38, 362, 3.5, PAPER, sw=1))
o.append(circle(rx + 40, 394, 3.5, PAPER, sw=1))
o.append(head(rx, ry, 40, SKIN2, hair='grey', expr='flat', look=(1, 0)))
# raised, curious eyebrows and a grey moustache
o.append(path(f'M{rx - 12},{ry - 19} q7,-6 14,-1 M{rx + 16},{ry - 20} q7,-6 14,-1', sw=2.4))
o.append(path(f'M{rx - 8},{ry + 13} q14,-6 28,0 q-14,6 -28,0 Z', fill=INK20, sw=2))
# jeweller's loupe pushed up on the forehead, on a band
o.append(path(f'M{rx - 39},{ry - 23} Q{rx},{ry - 38} {rx + 39},{ry - 23}', stroke=INK, sw=3))
o.append(poly([(rx - 4, ry - 29), (rx + 17, ry - 31), (rx + 18, ry - 44), (rx - 5, ry - 42)], INK75, sw=2.2))
o.append(f'<ellipse cx="{rx + 7}" cy="{ry - 43}" rx="12" ry="4" fill="{tint(INK, .3)}" stroke="{INK}" stroke-width="2"/>')

# ---- the counter: glass top, a few tiny tools and an opened phone back ---------------------
CX1 = 690
o.append(poly([(70, 528), (CX1, 528), (CX1 - 18, 566), (92, 566)], GLASS, sw=2.6))
o.append(rect(92, 566, CX1 - 110, 234, WOOD, sw=2.6))
o.append(line(92, 600, CX1 - 18, 600, stroke=WOOD_D, sw=2))
for x in (290, 480):
    o.append(line(x, 600, x, 800, stroke=WOOD_D, sw=2))
# phones on display under the glass
for i, x in enumerate(range(130, CX1 - 40, 74)):
    o.append(poly([(x, 536), (x + 30, 536), (x + 28, 552), (x - 2, 552)], [tint(INK, .3), PAPER, tint(TERRA, .3)][i % 3], sw=1.2))
# tools on the glass: two tiny screwdrivers, a tweezer, the opened phone back
for (x, y, a, col) in [(160, 546, -8, tint(TERRA, .5)), (204, 552, 6, tint(GREEN, .4))]:
    o.append(f'<g transform="rotate({a} {x} {y})">' + rect(x - 18, y - 3, 18, 6, col, sw=1.2, rx=2)
             + line(x, y, x + 26, y, sw=1.6) + '</g>')
o.append(path('M440,548 l40,-6 M440,550 l40,-2', sw=1.4))
o.append(f'<g transform="rotate(-6 570 546)">' + rect(536, 538, 36, 18, tint(INK, .2), sw=2, rx=5)
         + circle(564, 542, 3, PAPER, sw=1.2) + '</g>')

# his left arm: elbow bent, hand resting on the glass by the screwdrivers
o.append(limb([(rx - 58, 330), (rx - 84, 430), (rx - 60, 520)], COAT, 22))
o.append(hand(rx - 58, 524, 12, SKIN2))
# his right arm: elbow down, forearm up, the phone held at eye level
EX, EY = rx + 92, 420
HX, HY = rx + 128, 296
o.append(limb([(rx + 58, 330), (EX, EY), (HX, HY)], COAT, 22))
PX, PY, PW, PH = HX - 16, HY - 62, 32, 60        # the phone, real size
o.append(f'<g transform="rotate(-6 {PX + PW / 2} {PY + PH / 2})">')
o.append(rect(PX, PY, PW, PH, INK, sw=2, rx=6))
o.append(rect(PX + 3, PY + 5, PW - 6, PH - 10, PAPER, stroke='none', sw=0, rx=2))
o.append('</g>')
o.append(hand(HX, HY, 12, SKIN2))

# ---- the inset bubble: the screen, enlarged -------------------------------------------------
BX, BY, BR = 600, 168, 76
o.append(line(PX + PW - 2, PY + 6, BX - BR * .78, BY + BR * .62, sw=1.6))
o.append(circle(BX, BY, BR, PAPER, sw=2.6))
o.append(rect(BX - 34, BY - 58, 68, 116, 'none', stroke=INK, sw=2.4, rx=10))
for i in range(8):
    t = math.radians(-90 + i * 45)
    shade = INK if i == 0 else tint(INK, .62 - i * .06)
    o.append(circle(BX + 22 * math.cos(t), BY + 22 * math.sin(t), 5 if i == 0 else 4.2, shade, stroke='none', sw=0))

# ---- the customer, about twenty, at the counter's end, facing the repairer -----------------
qx, qy = 800, 262
GRN = tint(GREEN, .22)
o.append(f'<g transform="rotate(-5 {qx} 790)">')
o.append(shalwar(qx, 600, 792, 64, PAPER))
o.append(kameez(qx, 312, 130, 150, 620, GRN))
o.append(limb([(qx + 56, 330), (qx + 72, 430), (qx + 62, 516)], GRN, 20))   # far arm, relaxed
o.append(hand(qx + 62, 520, 11))
o.append(head(qx, qy, 40, SKIN, hair='short', expr='o', look=(-1, 0)))
o.append(path(f'M{qx - 32},{qy - 14} q8,-8 16,-1 M{qx - 4},{qy - 15} q8,-8 16,-1', sw=2.4))
o.append(limb([(qx - 56, 330), (qx - 84, 428), (qx - 112, 506)], GRN, 20))  # near arm onto the counter
o.append('</g>')
o.append(hand(CX1 - 26, 528, 11))

open(OUT + '/4.1-phone-market.svg', 'w').write(svg(W, H, ''.join(o)))
print('ok')
