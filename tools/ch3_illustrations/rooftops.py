"""3.2 Seeing from outside: three levels of view.

Round 2: dusk sky (saffron at the horizon to pale terracotta above), warm
roofs and walls in clean single-colour tints, a few glowing windows, long
soft shadows; the boy is turned to look across and down at the girl.
Round 3: the lower town is redrawn as blocks of houses seen from the same
angle as the buildings behind, with the lanes as narrow gaps between them
(a dead end, a lane that doubles back, one way out to the road).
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

# ---- the lower town ------------------------------------------------------------
# Round 3: blocks of houses seen from above at an angle, like the buildings
# behind (roof top plus one front wall each); the lanes are the narrow gaps
# between the blocks. Grid of 15 x 9 cells; '.' is a lane cell.
#   the man stands at the fork (7,5), having come up the lane from the bottom;
#   left: a lane that winds up and stops at a dead end (3,3);
#   up: to a fork (5,7); from there one lane doubles back round to the man
#   (5,8)-(7,6), and one goes on up to (3,7), where a short lane ends at a
#   second dead end (1,5) and the only way out winds round to the road (4,14).
TOWN = [
    '###############',
    '#####...##...##',
    '#######.##.#.##',
    '#...###....#.##',
    '#.#####.####...',
    '#.###.....#####',
    '#.###.###.#####',
    '#.........#####',
    '#####.#########',
]
CW, CH, TY0, HB = 46, 46, 590, 16   # cell size, top of the town, roof lift
assert all(len(r) == 15 for r in TOWN)
o.append(rect(0, TY0 - HB, 692, H - TY0 + HB, LANE, stroke='none', sw=0))   # lanes are the ground


def is_house(r, c):
    return 0 <= r < len(TOWN) and 0 <= c < 15 and TOWN[r][c] == '#'


def town_row(r):
    out = ''
    y = TY0 + r * CH
    c = 0
    while c < 15:
        if not is_house(r, c):
            c += 1
            continue
        c0 = c
        while c < 15 and is_house(r, c):
            c += 1
        x0, x1 = c0 * CW, c * CW
        # front wall, only where the cell in front is a lane (else it is hidden)
        out += rect(x0, y + CH - HB, x1 - x0, HB, WALL, sw=2)
        for k in range(c0, c):
            if (r * 7 + k * 3) % 5 == 0:
                out += rect(k * CW + 18, y + CH - HB + 4, 10, 9, GLOW if (r + k) % 2 else DIMWIN, sw=1.4)
        # roofs, one per house, two cells to a house where the block allows
        k = c0
        while k < c:
            n = 2 if k + 1 < c and (r + k) % 3 else 1
            out += rect(k * CW, y - HB, n * CW, CH, ROOF if (r + k) % 2 else tint(SAFF, .12), sw=2)
            out += rect(k * CW + 5, y - HB + 5, n * CW - 10, CH - 10, 'none', stroke=WALL_D, sw=1)
            k += n
    return out


# things on the roofs: (row, col, kind)
ROOFSTUFF = {(0, 2): 'tank', (2, 4): 'wash', (6, 3): 'tank', (2, 13): 'tank', (5, 12): 'wash', (8, 9): 'tank',
             (0, 9): 'wash', (6, 7): 'tank', (8, 1): 'tank', (3, 5): 'tank'}


def roof_things(r):
    out = ''
    for (rr, cc), kind in ROOFSTUFF.items():
        if rr != r:
            continue
        assert is_house(rr, cc), (rr, cc)
        x, y = cc * CW + CW / 2, TY0 + rr * CH - HB + CH / 2
        if kind == 'tank':
            out += tank(x, y + 10, .55)
        else:
            assert is_house(rr, cc + 1), (rr, cc)
            out += washing(x - 16, y - 8, x + CW + 16, y - 10, [PAPER, TERRA25, GREEN15])
    return out


for r in range(len(TOWN) - 1):
    o.append(town_row(r) + roof_things(r))

# the man with the fruit cart at the fork, between house walls
mx, my = 5 * CW + CW / 2, TY0 + 7 * CH + 30        # his feet
o.append(f'<path d="M{mx - 12},{my} L{mx + 12},{my} L{mx + 18},{my + 14} L{mx - 6},{my + 14} Z" fill="{SHADOW}"/>')
o.append(kameez(mx, my - 36, 26, 30, my - 8, PAPER, sw=2))
o.append(shalwar(mx, my - 10, my + 2, 20, PAPER, sw=1.8))
o.append(limb([(mx - 11, my - 32), (mx - 14, my - 18), (mx - 9, my - 6)], PAPER, 5, sw=1.8))
o.append(limb([(mx + 11, my - 32), (mx + 14, my - 18), (mx + 9, my - 6)], PAPER, 5, sw=1.8))
o.append(hand(mx - 9, my - 5, 3.5, SKIN2, sw=1.8))
o.append(hand(mx + 9, my - 5, 3.5, SKIN2, sw=1.8))
o.append(head(mx, my - 48, 11, SKIN2, hair='short', expr='think', look=(-1, 0), sw=2))
o.append(path(f'M{mx - 22},{my - 56} q-5,6 0,12', stroke=INK, sw=1.8))
o.append(path(f'M{mx + 22},{my - 56} q5,6 0,12', stroke=INK, sw=1.8))
# cart in the lane behind him (he came up this lane)
cx0, cy0 = mx - 15, my + 4
o.append(rect(cx0, cy0, 30, 44, tint(TERRA, .4), sw=2, rx=2))
for i, (fx, fy) in enumerate([(7, 9), (21, 9), (7, 21), (21, 21), (7, 33), (21, 33), (14, 15), (14, 27)]):
    o.append(circle(cx0 + fx, cy0 + fy, 5.5, [SAFF55, TERRA45, SAFF55, GREEN25][i % 4], sw=1.4))
for wy in (12, 34):
    o.append(rect(cx0 - 5, cy0 + wy - 6, 5, 12, INK, sw=1.2, rx=1.5))
    o.append(rect(cx0 + 30, cy0 + wy - 6, 5, 12, INK, sw=1.2, rx=1.5))
o.append(town_row(len(TOWN) - 1) + roof_things(len(TOWN) - 1))

# ---- the open road on the right, lit ------------------------------------------
o.append(rect(692, 430, 108, H - 430, ROAD, stroke=INK, sw=2.5))
for y in range(470, 1000, 70):
    o.append(line(746, y, 746, y + 34, stroke=PAPER, sw=4))

# ---- a rickshaw passing on the open road, near the way out -----------------------
rx, ry = 744, 790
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
