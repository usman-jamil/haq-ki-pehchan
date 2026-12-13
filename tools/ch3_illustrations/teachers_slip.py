"""3.4 The teacher's slip."""
from lib import *

W, H = 800, 1000
o = []
# Round 2 colour: cream walls, a light saffron floor, desks in terracotta
# tints (not brown); boys in white with a dark sleeveless school sweater.
WALLC = tint(SAFF, .06)
FLOOR = tint(SAFF, .2)
BOARD = blend((GREEN, .55), (INK, .35), (PAPER, .1))
LIGHT = tint(SAFF, .34)
BOY = PAPER
SWEATER = INK75
WOOD, WOOD_D = tint(TERRA, .3), tint(TERRA, .46)

o.append(rect(0, 0, W, 560, WALLC, stroke='none', sw=0))
o.append(rect(0, 560, W, H - 560, FLOOR, stroke='none', sw=0))
o.append(line(0, 560, W, 560, sw=2.5))
# light from the window falling on the floor
o.append(poly([(600, 300), (760, 300), (700, 1000), (300, 1000)], LIGHT, stroke='none', sw=0))

# window
o.append(rect(590, 70, 180, 230, tint(SAFF, .3), sw=SW))
o.append(line(680, 70, 680, 300, sw=SW))
o.append(line(590, 185, 770, 185, sw=SW))
o.append(rect(580, 296, 200, 12, tint(TERRA, .35), sw=2.5))
for x in (612, 702):
    o.append(line(x, 88, x + 20, 88, stroke=PAPER, sw=4))

# blackboard, blank
o.append(rect(30, 80, 370, 250, INK75, sw=SW, rx=4))
o.append(rect(44, 94, 342, 222, BOARD, sw=0, stroke='none'))
for (x1, y1, x2, y2) in [(70, 130, 150, 126), (240, 270, 340, 274), (90, 290, 130, 288)]:
    o.append(path(f'M{x1},{y1} Q{(x1 + x2) / 2},{y1 - 5} {x2},{y2}', stroke=tint(GREEN, .45), sw=3, extra='opacity=".6"'))
o.append(rect(24, 330, 382, 10, INK75, sw=2.5))
o.append(rect(70, 323, 18, 6, PAPER, sw=1.2))
o.append(rect(310, 323, 30, 7, INK20, sw=1.2))


def slip(x, y, w=26, h=18, rot=0, sw=1.6):
    g = f'<g transform="translate({x:.1f},{y:.1f}) rotate({rot})">'
    g += rect(-w / 2, -h / 2, w, h, PAPER, sw=sw, rx=1.5)
    for i in range(1, 3):
        yy = -h / 2 + h * i / 3
        g += line(-w / 2 + 4, yy, w / 2 - 4, yy, stroke=INK20, sw=1.1)
    # a fold line
    g += line(0, -h / 2 + 1, 0, h / 2 - 1, stroke=INK20, sw=.8)
    return g + '</g>'


def desk(x0, x1, y, depth, front):
    out = poly([(x0 + depth * .6, y - depth), (x1 + depth * .6, y - depth), (x1, y), (x0, y)], WOOD, sw=2.6)
    out += rect(x0, y, x1 - x0, front, WOOD_D, sw=2.6)
    return out


def student(x, y, r, girl, look=(-1, 0), expr='smile', top=None, cap=False, braid=True):
    """seated student, upper body; y is head centre."""
    top = top or (PAPER if girl else BOY)
    sh = y + r * 1.35
    out = kameez(x, sh, r * 2.5, r * 2.8, sh + r * 2.6, top, sw=max(2, r * .11))
    if not girl:
        # dark sleeveless school sweater over the white kameez, V neck
        out += kameez(x, sh + r * .1, r * 1.9, r * 2.5, sh + r * 2.6, SWEATER, sw=max(2, r * .11), neck=False)
        out += poly([(x - r * .42, sh + r * .1), (x + r * .42, sh + r * .1), (x, sh + r * 1.05)], PAPER, sw=max(1.6, r * .08))
        out += path(f'M{x - r * .2:.1f},{sh + r * .1:.1f} L{x:.1f},{sh + r * .45:.1f} L{x + r * .2:.1f},{sh + r * .1:.1f}', fill=SKIN2, sw=max(1.4, r * .07))
    if girl:
        # white dupatta over the shoulders, crossing at the chest
        out += limbq(f'M{x - r * 1.15},{sh + r * .25} Q{x},{sh + r * 1.55} {x + r * 1.15},{sh + r * .25}',
                     PAPER, r * .34, sw=max(1.8, r * .09))
    out += head(x, y, r, SKIN if girl else SKIN2, hair='braid' if girl else ('cap' if cap else 'short'),
                expr=expr, look=look, sw=max(2, r * .11))
    return out


def pass_slip(xg, xr, y, r, gtop=PAPER, rtop=PAPER, gskin=SKIN, rskin=SKIN):
    """student at xg hands a slip leftwards to the student at xr, at chest height."""
    sh = y + r * 1.35
    cy = sh + r * 1.25
    mid = (xg + xr) / 2
    out = limb([(xg - r * 1.0, sh + r * .5), (xg - r * 1.5, cy + r * .3), (mid + r * .35, cy)], gtop, r * .38, sw=max(2, r * .1))
    out += limb([(xr + r * 1.0, sh + r * .5), (xr + r * 1.5, cy + r * .4), (mid - r * .35, cy + r * .1)], rtop, r * .38, sw=max(2, r * .1))
    out += slip(mid, cy - r * .05, r * 1.1, r * .75, -6, sw=max(1.4, r * .07))
    out += hand(mid + r * .4, cy, r * .26, gskin, sw=max(2, r * .1))
    out += hand(mid - r * .4, cy + r * .1, r * .26, rskin, sw=max(2, r * .1))
    return out


def holds_slip(x, y, r, top=PAPER, skin=SKIN):
    sh = y + r * 1.35
    cy = sh + r * 1.3
    out = limb([(x + r * 1.0, sh + r * .5), (x + r * .9, cy + r * .2), (x + r * .1, cy)], top, r * .38, sw=max(2, r * .1))
    out += slip(x - r * .25, cy - r * .1, r * 1.1, r * .75, 4, sw=max(1.4, r * .07))
    out += hand(x + r * .2, cy, r * .26, skin, sw=max(2, r * .1))
    return out


# ---- back row ------------------------------------------------------------------
o.append(student(500, 512, 18, True, look=(-1, .2)))
o.append(student(612, 512, 18, False, look=(-1, .2), cap=True))
o.append(student(722, 512, 18, True, look=(-1, .2), expr='o'))
o.append(holds_slip(500, 512, 18))
o.append(pass_slip(722, 612, 512, 18, rtop=BOY, rskin=SKIN2))
o.append(desk(440, 800, 590, 18, 26))

# ---- middle row ----------------------------------------------------------------
o.append(student(470, 640, 22, False, look=(-1, .1)))
o.append(student(598, 640, 22, True, look=(-1, .1)))
o.append(student(726, 640, 22, False, look=(-.8, .1)))
o.append(holds_slip(470, 640, 22, top=BOY, skin=SKIN2))
o.append(pass_slip(726, 598, 640, 22, gtop=BOY, gskin=SKIN2))
o.append(desk(410, 800, 738, 22, 34))

# ---- front row -----------------------------------------------------------------
# the girl who leans forward to see what the teacher writes
lx, ly, lr = 442, 790, 28
sh = ly + lr * 1.35
o.append(f'<g transform="rotate(-12 {lx} {sh + lr * 2})">' + student(lx, ly, lr, True, look=(-1, .7), expr='o') + '</g>')
o.append(student(588, 796, 28, False, look=(-1, 0)))
o.append(student(726, 794, 28, True, look=(-.8, 0)))
o.append(pass_slip(726, 588, 794, 28, rtop=BOY, rskin=SKIN2))
o.append(desk(380, 800, 912, 26, 60))
# the leaning girl's hands on the desk edge

# ---- the teacher -------------------------------------------------------------
tx, ty = 200, 420
DUP = tint(TERRA, .3)
o.append(kameez(tx, 462, 92, 120, 640, tint(GREEN, .2)))
o.append(head(tx, ty, 32, SKIN, hair='none', expr='knowing', look=(.2, .9)))
# dupatta over the head and shoulders
o.append(path(f'M{tx - 35},{ty + 20} C{tx - 44},{ty - 14} {tx - 30},{ty - 42} {tx},{ty - 44} '
              f'C{tx + 30},{ty - 42} {tx + 44},{ty - 14} {tx + 35},{ty + 20} '
              f'C{tx + 52},{ty - 30} {tx + 28},{ty - 56} {tx},{ty - 56} C{tx - 28},{ty - 56} {tx - 52},{ty - 30} {tx - 35},{ty + 20} Z',
              fill=DUP, sw=2.6))
o.append(path(f'M{tx - 35},{ty + 18} Q{tx - 52},{ty + 60} {tx - 40},{ty + 120} L{tx - 22},{ty + 118} Q{tx - 30},{ty + 70} {tx - 30},{ty + 30} Z', fill=DUP, sw=2.6))
o.append(path(f'M{tx + 35},{ty + 18} Q{tx + 50},{ty + 50} {tx + 56},{ty + 74} L{tx + 40},{ty + 82} Q{tx + 34},{ty + 56} {tx + 28},{ty + 32} Z', fill=DUP, sw=2.6))
# her left hand holds the collected slips, fanned like playing cards
fx, fy = 300, 500
o.append(limbq(f'M{tx + 40},{474} Q{tx + 70},{540} {fx - 6},{fy + 18}', tint(GREEN, .2), 20))
for i, a in enumerate(range(-40, 41, 16)):
    o.append(f'<g transform="translate({fx},{fy + 20}) rotate({a})">' +
             slip(0, -26, 22, 34, 0, sw=1.8).replace(f'translate(0.0,-26.0)', 'translate(0,-26)') + '</g>')
o.append(hand(fx - 4, fy + 20, 10))
# table
o.append(poly([(40, 586), (360, 586), (390, 620), (14, 620)], WOOD))
o.append(rect(24, 620, 356, 150, WOOD_D))
o.append(rect(70, 770, 20, 160, WOOD_D))
o.append(rect(314, 770, 20, 160, WOOD_D))
# her new slip on the table; round 2: the writing arm is shorter, elbow bent,
# hand resting on the slip
o.append(slip(184, 602, 46, 22, -4, sw=2))
o.append(limbq(f'M{tx - 40},{478} Q{tx - 70},{548} {tx - 14},{596}', tint(GREEN, .2), 20))
o.append(hand(tx - 10, 598, 10))
o.append(line(tx - 4, 602, tx + 12, 576, sw=4))
o.append(line(tx - 4, 602, tx + 12, 576, stroke=SAFF, sw=1.5))
# books on the table
o.append(rect(270, 572, 64, 14, TERRA25, sw=2.2, rx=2))
o.append(rect(276, 560, 54, 12, PAPER, sw=2.2, rx=2))

open(OUT + '/3.4-teachers-slip.svg', 'w').write(svg(W, H, ''.join(o)))
print('ok')
