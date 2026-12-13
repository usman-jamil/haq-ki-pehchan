"""3.2 Seeing from outside: three levels of view."""
from lib import *

W, H = 800, 1000
o = []
ROOF = tint(SAFF, .2)          # roofs catch the evening light
ROOF2 = blend((SAFF, .16), (TERRA, .06), (PAPER, .78))
WALL = STONE
WALL_D = STONE_D
LANE = tint(INK, .3)           # lanes in shadow
ROAD = tint(INK, .1)

o.append('<defs><linearGradient id="sky" x1="0" y1="0" x2="0" y2="1">'
         f'<stop offset="0" stop-color="{tint(INK, .22)}"/><stop offset=".55" stop-color="{tint(INK, .08)}"/>'
         f'<stop offset="1" stop-color="{tint(SAFF, .38)}"/></linearGradient></defs>')
o.append(f'<rect width="{W}" height="430" fill="url(#sky)"/>')

# far roofs, faint
for (x0, x1, top) in [(0, 90, 262), (90, 200, 246), (200, 300, 270), (330, 430, 252), (430, 520, 238), (520, 640, 266), (640, 720, 244), (720, 800, 258)]:
    o.append(rect(x0, top, x1 - x0, 430 - top, tint(INK, .1), stroke=tint(INK, .22), sw=1.5))
for (x, y) in [(150, 246), (470, 238), (690, 244)]:
    o.append(rect(x - 9, y - 16, 18, 16, tint(INK, .16), stroke=tint(INK, .22), sw=1.5))
# birds going home
for (x, y, s) in [(520, 120, 1), (556, 104, .8), (590, 132, .9), (150, 160, .7)]:
    o.append(path(f'M{x - 12 * s},{y} q{6 * s},{-7 * s} {12 * s},0 q{6 * s},{-7 * s} {12 * s},0', stroke=INK55, sw=2))
# distant skyline
for (x0, x1, top) in [(320, 400, 352), (400, 470, 330), (470, 560, 360), (560, 640, 342), (640, 720, 364), (720, 800, 338), (0, 60, 330)]:
    o.append(rect(x0, top, x1 - x0, 430 - top, tint(INK, .2), stroke=tint(INK, .35), sw=2))
    for wx in range(x0 + 12, x1 - 12, 24):
        o.append(rect(wx, top + 14, 8, 10, tint(SAFF, .45), stroke='none', sw=0))

# ground: everything below is lanes unless a block covers it
o.append(rect(0, 430, W, H - 430, LANE, stroke='none', sw=0))
# the open road on the right, lit
o.append(rect(692, 430, 108, H - 430, ROAD, stroke=INK, sw=2.5))
for y in range(470, 1000, 70):
    o.append(line(746, y, 746, y + 34, stroke=PAPER, sw=4))


def block(x0, x1, r0, r1, wh, roof=ROOF, wall=WALL, windows=0, balcony=False, door=False):
    out = rect(x0, r1, x1 - x0, wh, wall)
    n = windows
    for i in range(n):
        wx = x0 + (x1 - x0) * (i + .5) / n
        if wh > 30:
            out += rect(wx - 7, r1 + 8, 14, min(18, wh - 14), INK55, sw=2)
            if balcony and i % 2 == 0:
                out += rect(wx - 13, r1 + 8 + min(18, wh - 14) - 6, 26, 8, WOOD, sw=2)
    if door:
        out += rect((x0 + x1) / 2 - 10, r1 + wh - 26, 20, 26, WOOD_D, sw=2)
    out += rect(x0, r0, x1 - x0, r1 - r0, roof)
    out += line(x0 + 6, r1 - 6, x1 - 6, r1 - 6, stroke=WALL_D, sw=2)   # parapet line
    return out


def tank(x, y, s=1):
    return (path(f'M{x - 16 * s},{y} L{x - 16 * s},{y - 26 * s} A{16 * s},{6 * s} 0 0 1 {x + 16 * s},{y - 26 * s} L{x + 16 * s},{y} '
                 f'A{16 * s},{6 * s} 0 0 1 {x - 16 * s},{y} Z', fill=INK20, sw=2.4) +
            f'<ellipse cx="{x}" cy="{y - 26 * s}" rx="{16 * s}" ry="{6 * s}" fill="{INK10}" stroke="{INK}" stroke-width="2.4"/>')


def washing(x1, y1, x2, y2, cols):
    out = path(f'M{x1},{y1} Q{(x1 + x2) / 2},{max(y1, y2) + 8} {x2},{y2}', sw=1.6)
    for i, c in enumerate(cols):
        t = (i + 1) / (len(cols) + 1)
        x = x1 + (x2 - x1) * t
        y = y1 + (y2 - y1) * t + 7
        out += rect(x - 7, y, 14, 18, c, sw=1.8, rx=1)
    return out


# ---- the boy's taller building, further back -------------------------------
o.append(block(30, 330, 300, 372, 110, roof=ROOF2, windows=5, balcony=True))
o.append(tank(80, 330))
o.append(washing(120, 318, 210, 314, [TERRA25, PAPER, GREEN15]))

# ---- back row ------------------------------------------------------------------
o.append(block(0, 300, 470, 540, 60, windows=5, balcony=True))
o.append(block(300, 432, 520, 580, 30, roof=ROOF2, windows=3))
# the girl's building
GX0, GX1, GR0, GR1 = 432, 692, 404, 504
o.append(block(GX0, GX1, GR0, GR1, 70, windows=6, balcony=True))
# stairway hut behind her: the way down to the stairs
o.append(rect(604, 372, 72, 42, WALL))
o.append(rect(604, 352, 72, 20, ROOF2))
o.append(rect(616, 380, 24, 34, INK75, sw=2.4))
for i in range(4):
    o.append(line(618, 408 - i * 7, 638, 408 - i * 7, stroke=INK20, sw=2))
o.append(tank(662, 352, .7))

# ---- the girl on the rooftop, leaning on the parapet ---------------------------
gx = 500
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

# ---- middle row --------------------------------------------------------------
o.append(block(0, 30, 598, 700, 40))
o.append(block(70, 300, 600, 700, 40, windows=4, balcony=True))
o.append(block(340, 692, 590, 700, 40, windows=6, balcony=True))
# washing on a middle roof
o.append(washing(400, 620, 500, 616, [SAFF30, PAPER, TERRA25, GREEN15]))
o.append(tank(640, 640, .8))

# ---- front row ---------------------------------------------------------------
o.append(block(0, 150, 796, 950, 50, roof=ROOF2, door=True))
o.append(block(200, 692, 796, 950, 50, roof=ROOF2, door=True, windows=5))
o.append(tank(270, 846))
o.append(washing(420, 830, 560, 826, [PAPER, TERRA25, SAFF30]))

# ---- a rickshaw passing on the open road ---------------------------------------
rx, ry = 744, 560
o.append(path(f'M{rx - 20},{ry + 34} L{rx - 20},{ry - 6} Q{rx - 20},{ry - 24} {rx},{ry - 24} Q{rx + 20},{ry - 24} {rx + 20},{ry - 6} L{rx + 20},{ry + 34} Z',
              fill=TERRA25, sw=2.4))
o.append(rect(rx - 14, ry - 4, 28, 20, INK35, sw=2))
o.append(circle(rx, ry + 44, 6, INK, sw=2))
o.append(rect(rx - 25, ry + 18, 6, 14, INK, sw=1.5))
o.append(rect(rx + 19, ry + 18, 6, 14, INK, sw=1.5))

# ---- the man with the fruit cart at the fork ------------------------------------
mx = 176
# cart in his lane, below him
o.append(rect(154, 812, 46, 74, WOOD, sw=2.6, rx=3))
for i, (fx, fy) in enumerate([(166, 826), (186, 826), (166, 846), (186, 846), (166, 866), (186, 866), (176, 836), (176, 856)]):
    o.append(circle(fx, fy, 8, [SAFF55, TERRA45, SAFF55, GREEN25][i % 4], sw=1.8))
for wy in (830, 868):
    o.append(rect(146, wy - 9, 8, 18, INK, sw=1.5, rx=2))
    o.append(rect(200, wy - 9, 8, 18, INK, sw=1.5, rx=2))
# the man, standing at the cart's handles, turning his head
o.append(kameez(mx, 762, 34, 40, 800, PAPER, sw=2.4))
o.append(limb([(mx - 15, 768), (mx - 20, 788), (mx - 12, 808)], PAPER, 7, sw=2.2))
o.append(limb([(mx + 15, 768), (mx + 20, 788), (mx + 12, 808)], PAPER, 7, sw=2.2))
o.append(hand(mx - 12, 810, 4.5, SKIN2, sw=2.2))
o.append(hand(mx + 12, 810, 4.5, SKIN2, sw=2.2))
o.append(head(mx, 744, 14, SKIN2, hair='short', expr='think', look=(-1, 0), sw=2.4))
# little marks of looking one way, then the other
o.append(path(f'M{mx - 30},{734} q-6,8 0,16', stroke=INK, sw=2))
o.append(path(f'M{mx + 30},{734} q6,8 0,16', stroke=INK, sw=2))

# ---- the boy on the taller rooftop, looking across at her ------------------------
bx = 250
o.append(shalwar(bx, 338, 364, 24, PAPER, sw=2.2))
o.append(kameez(bx, 300, 32, 38, 344, SAFF30, sw=2.4))
o.append(limb([(bx - 14, 306), (bx - 18, 326), (bx - 14, 342)], SAFF30, 7, sw=2.2))
o.append(limb([(bx + 14, 306), (bx + 18, 326), (bx + 14, 342)], SAFF30, 7, sw=2.2))
o.append(hand(bx + 14, 344, 4.5, SKIN, sw=2.2))
o.append(hand(bx - 14, 344, 4.5, SKIN, sw=2.2))
o.append(head(bx, 284, 14, SKIN, hair='cap', expr='smile', look=(1, .6), sw=2.4))

open(OUT + '/3.2-rooftops.svg', 'w').write(svg(W, H, ''.join(o)))
print('ok')
