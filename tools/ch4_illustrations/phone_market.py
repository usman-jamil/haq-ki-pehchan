"""4.1 Opening: still working, or stuck?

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
rx, ry = 410, 268                 # head centre
o.append(kameez(rx, 322, 150, 172, 640, tint(SAFF, .28)))
o.append(poly([(rx - 72, 330), (rx - 26, 326), (rx - 20, 640), (rx - 84, 640)], INK75))     # waistcoat
o.append(poly([(rx + 72, 330), (rx + 26, 326), (rx + 20, 640), (rx + 84, 640)], INK75))
o.append(circle(rx + 40, 372, 3.5, PAPER, sw=1))
o.append(circle(rx + 42, 404, 3.5, PAPER, sw=1))
o.append(head(rx, ry, 42, SKIN2, hair='grey', expr='flat', look=(1, 0)))
# raised, curious eyebrows and a grey moustache
o.append(path(f'M{rx - 16},{ry - 15} q9,-9 18,0 M{rx + 14},{ry - 15} q9,-9 18,0', sw=2.6))
o.append(path(f'M{rx - 8},{ry + 14} q14,-6 28,0 q-14,6 -28,0 Z', fill=INK20, sw=2))
# jeweller's loupe pushed up on the forehead, on a band
o.append(path(f'M{rx - 41},{ry - 24} Q{rx},{ry - 40} {rx + 41},{ry - 24}', stroke=INK, sw=3))
o.append(poly([(rx - 4, ry - 30), (rx + 18, ry - 32), (rx + 19, ry - 46), (rx - 5, ry - 44)], INK75, sw=2.2))
o.append(f'<ellipse cx="{rx + 7}" cy="{ry - 45}" rx="13" ry="4" fill="{tint(INK, .3)}" stroke="{INK}" stroke-width="2"/>')

# ---- the counter: glass top, a few tiny tools and an opened phone back ---------------------
o.append(poly([(70, 528), (800, 528), (780, 566), (92, 566)], GLASS, sw=2.6))
o.append(rect(92, 566, 688, 234, WOOD, sw=2.6))
o.append(line(92, 600, 780, 600, stroke=WOOD_D, sw=2))
for x in (300, 540):
    o.append(line(x, 600, x, 800, stroke=WOOD_D, sw=2))
# phones on display under the glass
for i, x in enumerate(range(130, 760, 74)):
    o.append(poly([(x, 536), (x + 30, 536), (x + 28, 552), (x - 2, 552)], [tint(INK, .3), PAPER, tint(TERRA, .3)][i % 3], sw=1.2))
# tools on the glass: two tiny screwdrivers, a tweezer, the opened phone back
for (x, y, a, col) in [(160, 546, -8, tint(TERRA, .5)), (204, 552, 6, tint(GREEN, .4))]:
    o.append(f'<g transform="rotate({a} {x} {y})">' + rect(x - 18, y - 3, 18, 6, col, sw=1.2, rx=2)
             + line(x, y, x + 26, y, sw=1.6) + '</g>')
o.append(path('M250,548 l40,-6 M250,550 l40,-2', sw=1.4))
o.append(f'<g transform="rotate(-6 680 546)">' + rect(640, 536, 80, 20, tint(INK, .2), sw=2, rx=6)
         + circle(708, 541, 4, PAPER, sw=1.2) + '</g>')

# ---- the phone, held up at eye level; screen shows only a loading circle ------------------
PX, PY, PW, PH = 556, 196, 108, 196
o.append(f'<g transform="rotate(-4 {PX + PW / 2} {PY + PH / 2})">')
o.append(rect(PX, PY, PW, PH, INK, sw=2.5, rx=16))
o.append(rect(PX + 8, PY + 14, PW - 16, PH - 28, PAPER, stroke='none', sw=0, rx=6))
cx, cy, rr = PX + PW / 2, PY + PH / 2, 24
for i in range(8):
    a = math.radians(-90 + i * 45)
    shade = INK if i == 0 else tint(INK, .62 - i * .06)
    o.append(circle(cx + rr * math.cos(a), cy + rr * math.sin(a), 5.2 if i == 0 else 4.4, shade, stroke='none', sw=0))
o.append('</g>')
# his near hand holds the phone from below, the other rests on the glass with a screwdriver
o.append(limbq(f'M{rx + 66},338 Q{rx + 120},420 {PX + 30},{PY + PH - 6}', tint(SAFF, .28), 22))
o.append(hand(PX + 34, PY + PH - 8, 13, SKIN2))
o.append(limbq(f'M{rx - 66},340 Q{rx - 96},470 {rx - 40},532', tint(SAFF, .28), 22))
o.append(hand(rx - 36, 534, 12, SKIN2))
o.append(line(rx - 26, 532, rx + 10, 520, sw=2.2))

# ---- the customer, about twenty, leaning in at the end of the counter --------------------
qx = 880
o.append(f'<g transform="rotate(-9 {qx} 790)">')
o.append(shalwar(qx, 640, 792, 70, PAPER))
o.append(kameez(qx, 352, 116, 132, 660, tint(GREEN, .22)))
o.append(limbq(f'M{qx - 52},372 Q{qx - 92},460 {qx - 104},540', tint(GREEN, .22), 20))
o.append(hand(qx - 104, 546, 11))
o.append(limbq(f'M{qx + 52},372 Q{qx + 66},470 {qx + 52},560', tint(GREEN, .22), 20))
o.append(hand(qx + 50, 566, 11))
o.append(head(qx, 300, 38, SKIN, hair='short', expr='o', look=(-1, 0)))
o.append(path(f'M{qx - 30},{286} q7,-6 14,-1 M{qx - 4},{285} q7,-6 14,-1', sw=2.4))
o.append('</g>')

open(OUT + '/4.1-phone-market.svg', 'w').write(svg(W, H, ''.join(o)))
print('ok')
