"""3.1 Opening: every clock is set by something outside it."""
from lib import *

W, H = 1200, 800
o = []

# Round 2 colour: large areas in clean tints of ONE palette colour over paper
# (no ink mixed into terracotta or saffron); ink tints only for small things.
STONE, STONE_D = tint(SAFF, .14), tint(SAFF, .32)   # walls, ledges
TOWER = tint(SAFF, .24)                            # the clock tower
BRICK = tint(TERRA, .3)                            # brick courses
WOOD, WOOD_D = tint(TERRA, .3), tint(TERRA, .48)   # balconies, shutters, table
GLASS = tint(INK, .3)                              # window glass (small)
STREET, STREET_L = tint(SAFF, .2), tint(SAFF, .4)
SHOP = {GREEN15: tint(SAFF, .32), TERRA25: tint(GREEN, .2), SAFF30: tint(GREEN, .2)}  # shop inside vs awning

# sky
o.append(rect(0, 0, W, H, tint(SAFF, .06), stroke='none', sw=0))

# ---- left buildings -------------------------------------------------------
NEAR_T, NEAR_B, FAR_X, FAR_T, FAR_B = 20, 730, 748, 360, 622


def L(u, v):
    """left wall: u 0 near .. 1 far; v 0 bottom .. 1 top"""
    x = u * FAR_X
    yb = NEAR_B + u * (FAR_B - NEAR_B)
    yt = NEAR_T + u * (FAR_T - NEAR_T)
    return (x, yb + (yt - yb) * v)


o.append(poly([L(0, 0), L(1, 0), L(1, 1), L(0, 1)], STONE))
# roofline parapet
o.append(poly([L(0, 1), L(1, 1), (FAR_X, FAR_T - 10), (0, NEAR_T - 22)], STONE_D, sw=2.5))
# storey line
o.append(path('M' + ' L'.join('%.1f,%.1f' % L(u / 20, .52) for u in range(21)), sw=2))

shops_l = [(.02, .26, GREEN15), (.32, .52, TERRA25), (.58, .73, SAFF30), (.78, .9, GREEN15), (.93, .99, TERRA25)]
for (u1, u2, aw) in shops_l:
    # opening
    o.append(poly([L(u1, 0), L(u2, 0), L(u2, .4), L(u1, .4)], SHOP[aw], sw=2.5))
    # shelves and goods inside
    for v in (.12, .25):
        o.append(path('M%.1f,%.1f L%.1f,%.1f' % (*L(u1, v), *L(u2, v)), stroke=WOOD_D, sw=2))
    n = max(2, int((u2 - u1) * 26))
    for i in range(n):
        uu = u1 + (u2 - u1) * (i + .5) / n
        x, y = L(uu, .25)
        sz = 9 * (1 - uu * .6)
        o.append(rect(x - sz / 2, y - sz * 1.5, sz, sz * 1.5, [SAFF30, TERRA25, GREEN15, PAPER][i % 4], sw=1.2))
        x, y = L(uu, .12)
        o.append(circle(x, y - sz * .55, sz * .55, [TERRA25, PAPER, SAFF30][i % 3], sw=1.2))
    # rolled-up wooden shutter
    o.append(poly([L(u1, .4), L(u2, .4), L(u2, .45), L(u1, .45)], WOOD, sw=2))
    # awning, striped
    k = 1 - (u1 + u2) / 2
    dx, dy = 34 * k + 8, 26 * k + 6
    a1, a2 = L(u1, .47), L(u2, .47)
    o.append(poly([a1, a2, (a2[0] + dx, a2[1] + dy), (a1[0] + dx, a1[1] + dy)], aw, sw=2.5))
    for i in range(1, 6):
        t = i / 6
        px, py = a1[0] + (a2[0] - a1[0]) * t, a1[1] + (a2[1] - a1[1]) * t
        o.append(line(px, py, px + dx, py + dy, stroke=PAPER, sw=4 * k + 2))
    o.append(poly([a1, a2, (a2[0] + dx, a2[1] + dy), (a1[0] + dx, a1[1] + dy)], 'none', sw=2.5))
    # blank sign board above
    o.append(poly([L(u1 + .01, .5), L(u2 - .01, .5), L(u2 - .01, .58), L(u1 + .01, .58)], PAPER, sw=2))
    # upper window with wooden balcony
    um = (u1 + u2) / 2
    w1, w2 = um - (u2 - u1) * .22, um + (u2 - u1) * .22
    o.append(poly([L(w1, .64), L(w2, .64), L(w2, .86), L(w1, .86)], GLASS, sw=2.5))
    o.append(poly([L(w1 - .01, .6), L(w2 + .01, .6), L(w2 + .01, .7), L(w1 - .01, .7)], WOOD, sw=2.5))
    for i in range(1, 5):
        uu = w1 - .01 + (w2 - w1 + .02) * i / 5
        o.append(path('M%.1f,%.1f L%.1f,%.1f' % (*L(uu, .6), *L(uu, .7)), stroke=WOOD_D, sw=2))

# ---- right buildings --------------------------------------------------------
R_NEAR_T, R_NEAR_B, R_FAR_X, R_FAR_T, R_FAR_B = 0, 745, 928, 380, 622


def R(u, v):
    x = W - u * (W - R_FAR_X)
    yb = R_NEAR_B + u * (R_FAR_B - R_NEAR_B)
    yt = R_NEAR_T + u * (R_FAR_T - R_NEAR_T)
    return (x, yb + (yt - yb) * v)


o.append(poly([R(0, 0), R(1, 0), R(1, 1), R(0, 1)], STONE))
o.append(path('M' + ' L'.join('%.1f,%.1f' % R(u / 20, .52) for u in range(21)), sw=2))
for (u1, u2, aw) in [(.05, .4, SAFF30), (.48, .8, GREEN15)]:
    o.append(poly([R(u1, 0), R(u2, 0), R(u2, .4), R(u1, .4)], SHOP[aw], sw=2.5))
    for v in (.12, .25):
        o.append(path('M%.1f,%.1f L%.1f,%.1f' % (*R(u1, v), *R(u2, v)), stroke=WOOD_D, sw=2))
    n = int((u2 - u1) * 20)
    for i in range(n):
        uu = u1 + (u2 - u1) * (i + .5) / n
        x, y = R(uu, .25)
        sz = 10 * (1 - uu * .5)
        o.append(rect(x - sz / 2, y - sz * 1.4, sz, sz * 1.4, [TERRA25, PAPER, SAFF30][i % 3], sw=1.2))
    o.append(poly([R(u1, .4), R(u2, .4), R(u2, .45), R(u1, .45)], WOOD, sw=2))
    k = 1 - (u1 + u2) / 2
    dx, dy = -(34 * k + 8), 26 * k + 6
    a1, a2 = R(u1, .47), R(u2, .47)
    o.append(poly([a1, a2, (a2[0] + dx, a2[1] + dy), (a1[0] + dx, a1[1] + dy)], aw, sw=2.5))
    for i in range(1, 6):
        t = i / 6
        px, py = a1[0] + (a2[0] - a1[0]) * t, a1[1] + (a2[1] - a1[1]) * t
        o.append(line(px, py, px + dx, py + dy, stroke=PAPER, sw=4 * k + 2))
    o.append(poly([a1, a2, (a2[0] + dx, a2[1] + dy), (a1[0] + dx, a1[1] + dy)], 'none', sw=2.5))
    um = (u1 + u2) / 2
    w1, w2 = um - (u2 - u1) * .2, um + (u2 - u1) * .2
    o.append(poly([R(w1, .64), R(w2, .64), R(w2, .86), R(w1, .86)], GLASS, sw=2.5))
    o.append(poly([R(w1 - .01, .6), R(w2 + .01, .6), R(w2 + .01, .7), R(w1 - .01, .7)], WOOD, sw=2.5))

# ---- street ----------------------------------------------------------------
o.append(poly([(0, NEAR_B), (FAR_X, FAR_B), (R_FAR_X, R_FAR_B), (W, R_NEAR_B), (W, H), (0, H)], STREET))
for x0 in (120, 330, 560, 800, 1040):
    o.append(line(x0, H, 838 + (x0 - 600) * .05, 624, stroke=STREET_L, sw=2))

# ---- clock tower -----------------------------------------------------------
TX, TW = 838, 180
o.append(poly([(TX - TW / 2 - 14, 624), (TX + TW / 2 + 14, 624), (TX + TW / 2 + 14, 596), (TX - TW / 2 - 14, 596)], STONE_D))
o.append(rect(TX - TW / 2, 268, TW, 330, TOWER))
for y in range(292, 596, 22):  # brick courses
    o.append(line(TX - TW / 2 + 3, y, TX + TW / 2 - 3, y, stroke=BRICK, sw=1.6))
# arched opening at foot of tower
o.append(path(f'M{TX - 34},598 L{TX - 34},540 A34,34 0 0 1 {TX + 34},540 L{TX + 34},598 Z', fill=GLASS))
# clock stage
o.append(rect(TX - TW / 2 - 14, 256, TW + 28, 16, STONE_D))
o.append(rect(TX - TW / 2 - 6, 108, TW + 12, 148, TOWER))
o.append(rect(TX - TW / 2 - 18, 96, TW + 36, 16, STONE_D))
o.append(path(f'M{TX - 78},96 Q{TX - 70},22 {TX},14 Q{TX + 70},22 {TX + 78},96 Z', fill=STONE_D))
o.append(line(TX, 14, TX, 2, sw=3))
o.append(circle(TX, 4, 4, STONE_D, sw=2.2))
o.append(clock_face(TX, 182, 62, h=12, m=5))

# small door below the clock, open, with gears inside. Round 2: the door and
# the caretaker are drawn at twice their round 1 size (scaled about the top of
# the door) so his head and the radio read at full page width.
DX0, DX1, DY0, DY1 = TX - 30, TX + 30, 292, 384
o.append(line(TX, 244, TX, DY0, stroke=INK55, sw=4))   # rod from the mechanism up to the clock
o.append(f'<g transform="translate({TX},{DY0}) scale(2) translate({-TX},{-DY0})">')
o.append(rect(DX0, DY0, DX1 - DX0, DY1 - DY0, INK55, sw=1.5))
o.append(circle(DX0 + 16, DY0 + 18, 12, 'none', stroke=tint(SAFF, .45), sw=1.5, extra='stroke-dasharray="4 3"'))
o.append(poly([(DX0, DY0), (DX0 - 12, DY0 + 5), (DX0 - 12, DY1 + 4), (DX0, DY1)], WOOD, sw=1.5))
o.append(line(DX0 - 10, DY0 + 30, DX0 - 3, DY0 + 28, stroke=WOOD_D, sw=1))
# caretaker leaning out
cx, cy = TX + 6, 328
o.append(kameez(cx + 2, 348, 50, 58, DY1 + 2, PAPER, sw=1.5))
o.append(poly([(cx - 21, 352), (cx - 6, 352), (cx - 4, DY1 + 2), (cx - 25, DY1 + 2)], INK75, sw=1.2))
o.append(poly([(cx + 25, 352), (cx + 10, 352), (cx + 8, DY1 + 2), (cx + 29, DY1 + 2)], INK75, sw=1.2))
# left hand on the mechanism
o.append(circle(TX - 26, 356, 10, tint(SAFF, .45), stroke=INK, sw=1))
o.append(circle(TX - 26, 356, 3, INK, stroke='none', sw=0))
o.append(limb([(cx - 18, 362), (cx - 26, 368), (TX - 22, 360)], PAPER, 9, sw=1.5))
o.append(hand(TX - 22, 359, 6, SKIN2, sw=1.5))
o.append(head(cx, cy, 17, SKIN2, hair='grey', expr='flat', look=(-.4, -1), sw=1.2))
o.append(beard(cx, cy, 17, INK20, sw=1.2))
# radio to the ear
o.append(limb([(cx + 22, 360), (cx + 34, 344), (cx + 28, 322)], PAPER, 9, sw=1.5))
o.append(rect(cx + 18, 306, 26, 17, INK35, sw=1.2, rx=3))
o.append(circle(cx + 37, 314.5, 4.5, PAPER, sw=.8))
o.append(rect(cx + 21, 309, 9, 2, INK, stroke='none', sw=0))
o.append(line(cx + 22, 306, cx + 16, 284, sw=1))
o.append(hand(cx + 28, 324, 6, SKIN2, sw=1.5))
for i, rr in enumerate((10, 18, 26)):
    o.append(path(f'M{cx + 50 + rr * .2:.1f},{314 - rr * .7:.1f} A{rr},{rr} 0 0 1 {cx + 50 + rr * .2:.1f},{314 + rr * .7:.1f}',
                  stroke=INK, sw=1.6 - i * .3))
o.append('</g>')

# ---- background shoppers ----------------------------------------------------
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


o.append(small_person(640, 652, .95, GREEN15, PAPER, hair='jinnah', look=(1, 0)))
o.append(small_person(690, 640, .8, None, PAPER, cover=TERRA25, look=(-1, 0), bag=SAFF30))
o.append(small_person(720, 642, .82, SAFF30, PAPER, hair='short', look=(-1, 0)))
o.append(small_person(1010, 700, 1.15, PAPER, PAPER, hair='cap', look=(-1, 0), bag=GREEN15))
o.append(small_person(1080, 712, 1.2, None, PAPER, cover=GREEN25, look=(-1, 0)))

# pots on the ground by the right shop
for (x, y, c) in [(1150, 760, TERRA25), (1118, 768, SAFF30)]:
    o.append(path(f'M{x - 16},{y} Q{x - 24},{y - 22} {x - 8},{y - 30} L{x + 8},{y - 30} Q{x + 24},{y - 22} {x + 16},{y} Z', fill=c))

# ---- line of sight: watch -> tower clock -----------------------------------
o.append(line(352, 474, 786, 216, stroke=INK, sw=2, extra='stroke-dasharray="3 9" opacity=".7"'))

# ---- foreground stall and watch repairer -----------------------------------
# repairer (behind the table)
rx, ry = 244, 512
o.append(kameez(rx, 556, 116, 132, 690, TERRA15))
o.append(poly([(rx - 54, 562), (rx - 20, 560), (rx - 16, 690), (rx - 62, 690)], INK75, sw=SW))   # waistcoat
o.append(poly([(rx + 54, 562), (rx + 20, 560), (rx + 16, 690), (rx + 62, 690)], INK75, sw=SW))
o.append(head(rx, ry, 33, SKIN, hair='cap', expr='flat', look=(1, -1)))
o.append(beard(rx, ry, 33, INK20))
o.append(path(f'M{rx - 12},{ry + 15} Q{rx},{ry + 19} {rx + 12},{ry + 15}', sw=2.2))
# arm 2: resting on the table
o.append(limbq(f'M{rx - 50},{580} Q{rx - 74},{652} {rx + 14},{654}', TERRA15, 18))
o.append(hand(rx + 18, 654, 10))
# arm 1: holds the watch up at eye level, thumb on the crown
o.append(limbq(f'M{rx + 52},{578} Q{rx + 96},{652} {rx + 100},{510}', TERRA15, 18))
# watch
o.append(path(f'M{rx + 104},{470} L{rx + 104},{508}', stroke=INK, sw=13))
o.append(path(f'M{rx + 104},{470} L{rx + 104},{508}', stroke=WOOD, sw=8))
o.append(clock_face(rx + 104, 488, 12, h=11, m=55, sw=1.6))
o.append(rect(rx + 115, 485, 5, 6, INK35, sw=1.2, rx=1))   # crown
o.append(hand(rx + 102, 508, 10))
o.append(hand(rx + 118, 494, 5))
# table
o.append(poly([(70, 640), (520, 640), (548, 676), (42, 676)], WOOD_D))
o.append(rect(52, 676, 486, 124, WOOD))
for x in (150, 290, 430):
    o.append(line(x, 690, x, 800, stroke=WOOD_D, sw=2))
# glass case of watches
o.append(rect(330, 590, 176, 52, tint(INK, .05), sw=2.6, rx=3))
for i in range(5):
    o.append(clock_face(352 + i * 33, 618, 10, h=(i * 3) % 12, m=(i * 17) % 60, fill=PAPER, sw=1.3, ticks=4))
o.append(line(338, 598, 380, 598, stroke=PAPER, sw=3))
# tools on the table
o.append(line(96, 660, 150, 652, sw=3))
o.append(circle(190, 658, 9, SAFF30, sw=2))

# ---- customer: young woman in a chador --------------------------------------
wx, wy = 612, 508
CH = tint(TERRA, .4)
o.append(shalwar(wx, 740, 792, 46, PAPER))
o.append(path(f'M{wx - 44},{752} C{wx - 62},{640} {wx - 60},{520} {wx - 36},{472} '
              f'Q{wx},{448} {wx + 36},{472} C{wx + 60},{520} {wx + 62},{640} {wx + 44},{752} Z', fill=CH))
o.append(head(wx, wy, 29, SKIN2, hair='none', expr='o', look=(-1, -.2)))
# chador edge round the face
o.append(path(f'M{wx - 30},{wy + 20} C{wx - 38},{wy - 10} {wx - 26},{wy - 36} {wx},{wy - 38} '
              f'C{wx + 26},{wy - 36} {wx + 38},{wy - 10} {wx + 30},{wy + 20}', stroke=INK, sw=SW))
o.append(path(f'M{wx - 31},{wy + 4} C{wx - 30},{wy - 26} {wx - 18},{wy - 34} {wx},{wy - 35} '
              f'C{wx + 18},{wy - 34} {wx + 30},{wy - 26} {wx + 31},{wy + 4} '
              f'C{wx + 40},{wy - 30} {wx + 24},{wy - 46} {wx},{wy - 46} C{wx - 24},{wy - 46} {wx - 40},{wy - 30} {wx - 31},{wy + 4} Z',
              fill=CH, sw=2))
# Round 2: natural hands. One holds the edge of the chador at the chest
# (fingers curled over the cloth); the other hangs relaxed at her side,
# just out from under the chador.
o.append(path(f'M{wx - 2},{wy + 34} Q{wx - 8},{560} {wx - 22},{600} Q{wx - 30},{660} {wx - 24},{748}', stroke=INK, sw=2.4))
o.append(path(f'M{wx - 18},{566} Q{wx - 4},{556} {wx + 8},{566} Q{wx + 12},{580} {wx + 2},{588} Q{wx - 12},{594} {wx - 20},{584} Z', fill=SKIN2, sw=2.4))
o.append(path(f'M{wx - 8},{566} Q{wx - 12},{576} {wx - 6},{586} M{wx + 1},{564} Q{wx - 3},{574} {wx + 2},{584}', stroke=INK, sw=1.6))
o.append(path(f'M{wx - 18},{568} Q{wx - 26},{574} {wx - 22},{584}', fill=CH, sw=2))
o.append(path(f'M{wx + 36},{626} L{wx + 52},{622} L{wx + 56},{640} L{wx + 40},{646} Z', fill=PAPER, sw=2.2))   # kameez cuff
o.append(path(f'M{wx + 42},{644} Q{wx + 40},{664} {wx + 44},{676} Q{wx + 50},{684} {wx + 56},{676} Q{wx + 60},{660} {wx + 55},{640} Z', fill=SKIN2, sw=2.2))
o.append(path(f'M{wx + 42},{652} Q{wx + 36},{658} {wx + 39},{666}', fill=SKIN2, sw=1.8))   # thumb
o.append(path(f'M{wx + 48},{664} L{wx + 48},{678} M{wx + 52},{662} L{wx + 53},{677}', stroke=INK, sw=1.2))

open(OUT + '/3.1-clock-tower.svg', 'w').write(svg(W, H, ''.join(o)))
print('ok')
