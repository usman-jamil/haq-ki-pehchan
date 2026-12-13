"""3.2 Seeing from outside: three levels of view.

Round 2: dusk sky (saffron at the horizon to pale terracotta above), warm
roofs and walls in clean single-colour tints, a few glowing windows, long
soft shadows; the lanes now wind (bends, a dead end, a lane that doubles
back) with exactly one way out to the road; the boy is turned to look
across and down at the girl.
"""
import math
from lib import *

W, H = 800, 1000
o = []
ROOF = tint(SAFF, .2)          # roofs catch the evening light
ROOF2 = tint(TERRA, .12)
WALL = tint(TERRA, .24)
WALL_D = tint(TERRA, .4)
BALC = tint(TERRA, .45)
DOOR = tint(TERRA, .6)
LANE = tint(SAFF, .45)         # lanes a deeper saffron than the roofs
ROAD = tint(SAFF, .3)
GLOW = tint(SAFF, .6)          # lit windows
DIMWIN = tint(INK, .3)         # unlit window glass (small)
SHADOW = tint(INK, .11)        # long soft shadows
TANK, TANK_TOP = tint(TERRA, .3), tint(TERRA, .15)

o.append('<defs><linearGradient id="sky" x1="0" y1="0" x2="0" y2="1">'
         f'<stop offset="0" stop-color="{tint(TERRA, .2)}"/><stop offset=".5" stop-color="{tint(SAFF, .3)}"/>'
         f'<stop offset="1" stop-color="{tint(SAFF, .6)}"/></linearGradient></defs>')
o.append(f'<rect width="{W}" height="430" fill="url(#sky)"/>')

# far roofs, faint
for (x0, x1, top) in [(0, 90, 262), (90, 200, 246), (200, 300, 270), (330, 430, 252), (430, 520, 238), (520, 640, 266), (640, 720, 244), (720, 800, 258)]:
    o.append(rect(x0, top, x1 - x0, 430 - top, tint(TERRA, .14), stroke=tint(TERRA, .3), sw=1.5))
for (x, y) in [(150, 246), (470, 238), (690, 244)]:
    o.append(rect(x - 9, y - 16, 18, 16, tint(TERRA, .2), stroke=tint(TERRA, .3), sw=1.5))
# birds going home
for (x, y, s) in [(520, 120, 1), (556, 104, .8), (590, 132, .9), (150, 160, .7)]:
    o.append(path(f'M{x - 12 * s},{y} q{6 * s},{-7 * s} {12 * s},0 q{6 * s},{-7 * s} {12 * s},0', stroke=INK55, sw=2))
# distant skyline, some windows lit
for k, (x0, x1, top) in enumerate([(320, 400, 352), (400, 470, 330), (470, 560, 360), (560, 640, 342), (640, 720, 364), (720, 800, 338), (0, 60, 330)]):
    o.append(rect(x0, top, x1 - x0, 430 - top, tint(TERRA, .24), stroke=tint(TERRA, .42), sw=2))
    for j, wx in enumerate(range(x0 + 12, x1 - 12, 24)):
        lit = (j + k) % 3 != 1
        o.append(rect(wx, top + 14, 8, 10, GLOW if lit else tint(TERRA, .4), stroke='none', sw=0))

# ground: a dense mass of roofs; lanes are cut through it below
o.append(rect(0, 430, W, H - 430, ROOF2, stroke='none', sw=0))


def block(x0, x1, r0, r1, wh, roof=ROOF, wall=WALL, windows=0, balcony=False, door=False, lit=()):
    out = rect(x0, r1, x1 - x0, wh, wall)
    n = windows
    for i in range(n):
        wx = x0 + (x1 - x0) * (i + .5) / n
        if wh > 30:
            out += rect(wx - 7, r1 + 8, 14, min(18, wh - 14), GLOW if i in lit else DIMWIN, sw=2)
            if balcony and i % 2 == 0:
                out += rect(wx - 13, r1 + 8 + min(18, wh - 14) - 6, 26, 8, BALC, sw=2)
    if door:
        out += rect((x0 + x1) / 2 - 10, r1 + wh - 26, 20, 26, DOOR, sw=2)
    out += rect(x0, r0, x1 - x0, r1 - r0, roof)
    out += line(x0 + 6, r1 - 6, x1 - 6, r1 - 6, stroke=WALL_D, sw=2)   # parapet line
    return out


def tank(x, y, s=1, shadow=True):
    out = ''
    if shadow:   # low sun behind the skyline: shadows fall long towards the viewer
        out += f'<path d="M{x - 16 * s},{y} L{x + 16 * s},{y} L{x + 20 * s},{y + 40 * s} L{x - 12 * s},{y + 40 * s} Z" fill="{SHADOW}"/>'
    out += (path(f'M{x - 16 * s},{y} L{x - 16 * s},{y - 26 * s} A{16 * s},{6 * s} 0 0 1 {x + 16 * s},{y - 26 * s} L{x + 16 * s},{y} '
                 f'A{16 * s},{6 * s} 0 0 1 {x - 16 * s},{y} Z', fill=TANK, sw=2.4) +
            f'<ellipse cx="{x}" cy="{y - 26 * s}" rx="{16 * s}" ry="{6 * s}" fill="{TANK_TOP}" stroke="{INK}" stroke-width="2.4"/>')
    return out


def washing(x1, y1, x2, y2, cols):
    out = path(f'M{x1},{y1} Q{(x1 + x2) / 2},{max(y1, y2) + 8} {x2},{y2}', sw=1.6)
    for i, c in enumerate(cols):
        t = (i + 1) / (len(cols) + 1)
        x = x1 + (x2 - x1) * t
        y = y1 + (y2 - y1) * t + 7
        out += rect(x - 7, y, 14, 18, c, sw=1.8, rx=1)
    return out


# ---- the boy's taller building, further back -------------------------------
o.append(block(30, 330, 300, 372, 110, roof=ROOF2, windows=5, balcony=True, lit=(1, 4)))
o.append(tank(80, 330))
o.append(washing(120, 318, 210, 314, [TERRA25, PAPER, GREEN15]))

# ---- back row ------------------------------------------------------------------
o.append(block(0, 300, 470, 540, 60, windows=5, balcony=True, lit=(2,)))
o.append(block(300, 432, 520, 580, 30, roof=ROOF2, windows=3))
# the girl's building
GX0, GX1, GR0, GR1 = 432, 692, 404, 504
o.append(block(GX0, GX1, GR0, GR1, 70, windows=6, balcony=True, lit=(0, 3)))
# stairway hut behind her: the way down to the stairs, with its long shadow
o.append(f'<path d="M604,414 L676,414 L690,470 L618,470 Z" fill="{SHADOW}"/>')
o.append(rect(604, 372, 72, 42, WALL))
o.append(rect(604, 352, 72, 20, ROOF2))
o.append(rect(616, 380, 24, 34, INK75, sw=2.4))
for i in range(4):
    o.append(line(618, 408 - i * 7, 638, 408 - i * 7, stroke=WALL_D, sw=2))
o.append(tank(662, 352, .7, shadow=False))

# ---- the lower town: roofs, then the winding lanes cut through them -------------
# Lane centre lines. The man's lane comes up from the bottom to a fork at
# (176, 880). Left (B) winds round and stops at a dead end. Right (C) bends up
# to a second fork (470, 724): from there D is the only way out, round two
# bends to the road; E doubles back down and round to C near the man.
LW = 54
A = [(176, 1012), (176, 880)]
B = [(176, 880), (100, 860), (84, 790), (130, 752), (214, 748)]
C = [(176, 880), (300, 884), (352, 840), (352, 770), (400, 726), (470, 724)]
D = [(470, 724), (560, 720), (604, 760), (604, 830), (640, 852), (704, 852)]
E = [(470, 724), (470, 800), (450, 880), (400, 940), (320, 950), (298, 884)]
LANES = [A, B, C, D, E]


def dist_to_lanes(x, y):
    best = 1e9
    for pts in LANES:
        for (x1, y1), (x2, y2) in zip(pts, pts[1:]):
            dx, dy = x2 - x1, y2 - y1
            t = max(0, min(1, ((x - x1) * dx + (y - y1) * dy) / (dx * dx + dy * dy)))
            best = min(best, math.hypot(x - x1 - t * dx, y - y1 - t * dy))
    return best


# house roofs: a loose grid of flat roofs, each with its parapet line
for row, y0 in enumerate(range(596, 1000, 68)):
    x = -20 + (row % 2) * 34
    k = 0
    while x < 692:
        w = 74 + ((row * 3 + k * 5) % 4) * 12
        o.append(rect(x, y0, w, 68, ROOF if (row + k) % 2 else tint(SAFF, .13), stroke=tint(TERRA, .45), sw=1.5))
        o.append(rect(x + 5, y0 + 5, w - 10, 58, 'none', stroke=tint(TERRA, .3), sw=1))
        x += w
        k += 1

d_lane = ' '.join('M' + ' L'.join(f'{x},{y}' for x, y in pts) for pts in LANES)
o.append(path(d_lane, stroke=INK, sw=LW + 5, extra='stroke-linecap="butt"'))
o.append(path(d_lane, stroke=LANE, sw=LW, extra='stroke-linecap="butt"'))
# the dead end is closed by a wall
o.append(line(214, 748 - LW / 2 - 2, 214, 748 + LW / 2 + 2, sw=3))

# things on the roofs, kept clear of the lanes
for (x, y, s) in [(60, 680, .9), (250, 820, .8), (430, 640, .8), (650, 960, .8), (40, 980, .8), (560, 640, .7)]:
    assert dist_to_lanes(x, y) > LW / 2 + 18 * s, (x, y)
    o.append(tank(x, y, s))
o.append(washing(530, 892, 600, 890, [SAFF30, PAPER, TERRA25]))
o.append(washing(240, 655, 320, 650, [PAPER, GREEN15, TERRA25]))
for (x, y) in [(530, 900), (600, 898), (240, 662), (320, 657)]:
    assert dist_to_lanes(x, y) > LW / 2 + 6, (x, y)

# ---- the open road on the right, lit ------------------------------------------
o.append(rect(692, 430, 108, H - 430, ROAD, stroke=INK, sw=2.5))
for y in range(470, 1000, 70):
    o.append(line(746, y, 746, y + 34, stroke=PAPER, sw=4))

# ---- a rickshaw passing on the open road, near the way out -----------------------
rx, ry = 744, 760
o.append(f'<path d="M{rx - 22},{ry + 40} L{rx + 18},{ry + 40} L{rx + 22},{ry + 84} L{rx - 18},{ry + 84} Z" fill="{SHADOW}"/>')
o.append(path(f'M{rx - 20},{ry + 34} L{rx - 20},{ry - 6} Q{rx - 20},{ry - 24} {rx},{ry - 24} Q{rx + 20},{ry - 24} {rx + 20},{ry - 6} L{rx + 20},{ry + 34} Z',
              fill=TERRA25, sw=2.4))
o.append(rect(rx - 14, ry - 4, 28, 20, DIMWIN, sw=2))
o.append(circle(rx, ry + 44, 6, INK, sw=2))
o.append(rect(rx - 25, ry + 18, 6, 14, INK, sw=1.5))
o.append(rect(rx + 19, ry + 18, 6, 14, INK, sw=1.5))

# ---- the girl on the rooftop, leaning on the parapet ---------------------------
gx = 500
o.append(f'<path d="M{gx - 18},{494} L{gx + 18},{494} L{gx + 24},{503} L{gx - 12},{503} Z" fill="{SHADOW}"/>')
o.append(kameez(gx, 446, 34, 40, 494, GREEN15, sw=2.4))
o.append(head(gx, 428, 14, SKIN, hair='none', expr='smile', look=(-.7, 1), sw=2.4, cover=PAPER))
# front of the dupatta falling over the shoulders
o.append(path(f'M{gx - 17},{448} Q{gx - 4},{462} {gx + 17},{448}', stroke=INK, sw=2))
# parapet in front of her body, arms resting on it
o.append(rect(GX0, GR1 - 18, GX1 - GX0, 12, WALL_D, sw=2.4))
o.append(limb([(gx - 14, 452), (gx - 22, 472), (gx - 10, 484)], GREEN15, 7, sw=2.2))
o.append(limb([(gx + 14, 452), (gx + 20, 472), (gx + 8, 484)], GREEN15, 7, sw=2.2))
o.append(hand(gx - 6, 484, 4.5, SKIN, sw=2.4))
o.append(hand(gx + 4, 484, 4.5, SKIN, sw=2.4))

# ---- the man with the fruit cart at the fork ------------------------------------
mx = 176
o.append(f'<path d="M{mx - 18},{896} L{mx + 18},{896} L{mx + 24},{930} L{mx - 12},{930} Z" fill="{SHADOW}"/>')
# cart in his lane, below him
o.append(rect(154, 912, 46, 74, tint(TERRA, .4), sw=2.6, rx=3))
for i, (fx, fy) in enumerate([(166, 926), (186, 926), (166, 946), (186, 946), (166, 966), (186, 966), (176, 936), (176, 956)]):
    o.append(circle(fx, fy, 8, [SAFF55, TERRA45, SAFF55, GREEN25][i % 4], sw=1.8))
for wy in (930, 968):
    o.append(rect(146, wy - 9, 8, 18, INK, sw=1.5, rx=2))
    o.append(rect(200, wy - 9, 8, 18, INK, sw=1.5, rx=2))
# the man, standing at the cart's handles, turning his head
o.append(kameez(mx, 862, 34, 40, 900, PAPER, sw=2.4))
o.append(limb([(mx - 15, 868), (mx - 20, 888), (mx - 12, 908)], PAPER, 7, sw=2.2))
o.append(limb([(mx + 15, 868), (mx + 20, 888), (mx + 12, 908)], PAPER, 7, sw=2.2))
o.append(hand(mx - 12, 910, 4.5, SKIN2, sw=2.2))
o.append(hand(mx + 12, 910, 4.5, SKIN2, sw=2.2))
o.append(head(mx, 844, 14, SKIN2, hair='short', expr='think', look=(-1, 0), sw=2.4))
# little marks of looking one way, then the other
o.append(path(f'M{mx - 30},{834} q-6,8 0,16', stroke=INK, sw=2))
o.append(path(f'M{mx + 30},{834} q6,8 0,16', stroke=INK, sw=2))

# ---- the boy on the taller rooftop, turned to look across and down at her --------
bx = 262
o.append(f'<path d="M{bx - 14},{364} L{bx + 14},{364} L{bx + 22},{372} L{bx - 6},{372} Z" fill="{SHADOW}"/>')
o.append(shalwar(bx, 338, 364, 22, PAPER, sw=2.2))
# kameez seen from the side, leaning a little forward (to the right)
o.append(path(f'M{bx - 10},{300} Q{bx + 6},{296} {bx + 13},{304} L{bx + 17},{344} L{bx - 13},{344} L{bx - 14},{312} Q{bx - 14},{302} {bx - 10},{300} Z',
              fill=SAFF30, sw=2.4))
# near arm resting forward on the parapet edge
o.append(limb([(bx + 4, 306), (bx + 14, 326), (bx + 28, 330)], SAFF30, 7, sw=2.2))
o.append(hand(bx + 31, 330, 4.5, SKIN, sw=2.2))
# head in profile, tilted down towards her: cap, ear, eye, nose, mouth
hx, hy = bx + 6, 285
o.append(f'<g transform="rotate(16 {hx} {hy})">')
o.append(circle(hx, hy, 14, SKIN, sw=2.4))
o.append(path(f'M{hx - 13},{hy - 4} Q{hx - 15},{hy + 8} {hx - 8},{hy + 11} Q{hx - 10},{hy + 2} {hx - 6},{hy - 4} Z', fill=INK, sw=1))
o.append(path(f'M{hx - 13.5},{hy - 4} A14,14 0 0 1 {hx + 13.5},{hy - 4} Z', fill=PAPER, sw=2.2))
o.append(path(f'M{hx - 4},{hy + 1} q-4,1 -3,6 q2,1 4,-1', fill=SKIN, sw=1.4))
o.append(circle(hx + 8, hy + 1, 1.8, INK, stroke='none', sw=0))
o.append(path(f'M{hx + 13},{hy + 1} l4,4 l-4,1.5', fill=SKIN, sw=1.6))
o.append(path(f'M{hx + 6},{hy + 9} q3,1.5 6,-.5', sw=1.6))
o.append('</g>')

open(OUT + '/3.2-rooftops.svg', 'w').write(svg(W, H, ''.join(o)))
print('ok')
