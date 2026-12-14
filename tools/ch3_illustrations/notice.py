"""3.7 The notice on the wall (after the cut list: chapter 3's new puzzle).

A notice board in a college corridor. One notice in the middle has a bold
ink border; a student stands reading it, head tilted, unconvinced. No
readable words, no lantern, tick or sun: the picture is about trust, not
about finding, checking or truth.
"""
import colorsys
import random
from lib import *


def ink_light(l):
    """ink made lighter but keeping its blue: tint() fades towards the warm
    paper, which at low strength reads as a neutral grey"""
    h, _, s = colorsys.rgb_to_hls(*(int(INK[i:i + 2], 16) / 255 for i in (1, 3, 5)))
    return '#%02X%02X%02X' % tuple(round(c * 255) for c in colorsys.hls_to_rgb(h, l, s))


W, H = 800, 1000
o = []
rnd = random.Random(7)
WALLC = tint(SAFF, .07)
DADO = tint(TERRA, .14)
FLOOR = tint(SAFF, .2)
FRAME = tint(TERRA, .5)
CORK = tint(TERRA, .27)
NOTE_LINE = ink_light(.76)
CLOTH = tint(TERRA, .2)            # the student's shalwar kameez, a pale terracotta
CLOTH_D = tint(TERRA, .32)         # folds and the inside of the side slits
BAG = ink_light(.3)

# ---- corridor: wall, a painted dado band, floor ------------------------------------------
o.append(rect(0, 0, W, 860, WALLC, stroke='none', sw=0))
o.append(rect(0, 660, W, 200, DADO, stroke='none', sw=0))
o.append(line(0, 660, W, 660, sw=2.2))
o.append(rect(0, 860, W, H - 860, FLOOR, stroke='none', sw=0))
o.append(line(0, 860, W, 860, sw=2.5))
for x in (-40, 220, 480, 740):                                  # floor tiles, in perspective
    o.append(line(x + 60, 860, x - 10, H, stroke=tint(SAFF, .38), sw=2))
o.append(line(0, 930, W, 930, stroke=tint(SAFF, .38), sw=2))
# a tube light on the wall above the board, with a soft glow
o.append(f'<ellipse cx="345" cy="72" rx="230" ry="46" fill="{tint(SAFF, .14)}"/>')
o.append(rect(215, 62, 260, 14, PAPER, sw=2.4, rx=7))
o.append(rect(205, 66, 12, 8, ink_light(.62), sw=1.6))
o.append(rect(473, 66, 12, 8, ink_light(.62), sw=1.6))

# ---- the notice board --------------------------------------------------------------------
BX0, BY0, BX1, BY1 = 70, 140, 600, 600
o.append(rect(BX0 - 16, BY0 - 16, BX1 - BX0 + 32, BY1 - BY0 + 32, FRAME, sw=SW, rx=4))
o.append(rect(BX0, BY0, BX1 - BX0, BY1 - BY0, CORK, sw=2.4))
for _ in range(260):                                             # the cork's grain
    x, y = rnd.uniform(BX0 + 4, BX1 - 4), rnd.uniform(BY0 + 4, BY1 - 4)
    o.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{rnd.choice([1, 1.3, 1.7])}" fill="{tint(TERRA, .4)}" opacity=".55"/>')


def notice(cx, cy, w, h, rot, fill=PAPER, border=2, bold=False, pin=TERRA):
    """a paper notice with lines that stand for text, pinned at the top"""
    g = f'<g transform="translate({cx},{cy}) rotate({rot})">'
    g += rect(-w / 2 + 3, -h / 2 + 4, w, h, tint(TERRA, .45), stroke='none', sw=0, extra='opacity=".45"')   # shadow
    g += rect(-w / 2, -h / 2, w, h, fill, sw=border)
    top = -h / 2 + 18
    if bold:                                                     # a heavy heading bar, as a title would be
        g += rect(-w / 2 + 18, -h / 2 + 22, w - 36, 12, ink_light(.34), stroke='none', sw=0, rx=2)
        top = -h / 2 + 52
    n = int((h / 2 - 14 - top) // 14) + 1
    for k in range(n):
        y = top + k * 14
        ln = (w - 30) * (.55 if k == n - 1 else rnd.uniform(.78, 1))
        g += line(-w / 2 + 15, y, -w / 2 + 15 + ln, y, stroke=NOTE_LINE, sw=3)
    g += circle(0, -h / 2 + 6, 5, pin, sw=1.6)
    return g + '</g>'


# rows of ordinary notices round the edges of the board
for (cx, cy, w, h, rot, fill, pin) in [
        (138, 214, 100, 120, -3, PAPER, INK), (252, 206, 92, 104, 2, tint(TERRA, .08), TERRA),
        (420, 210, 96, 112, -2, PAPER, TERRA), (532, 220, 90, 130, 3, tint(TERRA, .08), INK),
        (130, 372, 92, 118, 2, tint(TERRA, .08), TERRA), (540, 380, 92, 112, -3, PAPER, TERRA),
        (140, 520, 104, 100, -2, PAPER, INK), (262, 530, 96, 92, 3, tint(TERRA, .08), INK),
        (420, 528, 100, 96, -1, PAPER, TERRA), (538, 526, 88, 104, 2, PAPER, INK)]:
    o.append(notice(cx, cy, w, h, rot, fill, pin=pin))
# the one in the middle, with a bold ink border
o.append(notice(336, 368, 150, 164, 0, PAPER, border=6, bold=True, pin=INK))

# ---- the student, reading it, head tilted, unconvinced ------------------------------------
sx, hy, r = 684, 372, 40
sh = hy + r * 1.4                                                # shoulder line
o.append(f'<ellipse cx="{sx + 10}" cy="908" rx="70" ry="10" fill="{tint(SAFF, .38)}" opacity=".6"/>')
# shalwar: loose legs gathered into a cuff at the ankle
for sgn in (-1, 1):
    xi, xo = sx + sgn * 4, sx + sgn * 62
    o.append(path(f'M{xi},{740} L{xo},{740} C{sx + sgn * 80},{800} {sx + sgn * 74},{850} {sx + sgn * 50},{884} '
                  f'L{sx + sgn * 20},{884} C{sx + sgn * 14},{850} {xi},{800} {xi},{740} Z', fill=CLOTH, sw=2.6))
    for k, (a, b) in enumerate([(30, 820), (52, 846), (40, 862)]):    # folds
        o.append(path(f'M{sx + sgn * a},{b - 30} Q{sx + sgn * (a + 8)},{b - 8} {sx + sgn * (a - 2)},{b + 14}',
                      stroke=CLOTH_D, sw=2))
    o.append(rect(min(sx + sgn * 18, sx + sgn * 52), 882, 34, 11, CLOTH_D, sw=2.2, rx=3))   # the gathered cuff
    o.append(f'<ellipse cx="{sx + sgn * 37:.1f}" cy="899" rx="20" ry="7" fill="{INK}" stroke="{INK}" stroke-width="1.8"/>')
# the bag's strap, from his far shoulder across the back, the bag at his hip
# kameez: knee length, slit up each side; the back panel shows through the slits
SL, HEM = 712, 792
for sgn in (-1, 1):
    o.append(poly([(sx + sgn * 78, SL), (sx + sgn * 96, HEM - 10), (sx + sgn * 80, HEM - 4)], CLOTH_D, sw=2.4))
o.append(path(f'M{sx - 56},{sh + 14} Q{sx - 56},{sh} {sx - 42},{sh} L{sx + 42},{sh} Q{sx + 56},{sh} {sx + 56},{sh + 14} '
              f'L{sx + 78},{SL} L{sx + 82},{HEM} Q{sx},{HEM + 8} {sx - 82},{HEM} L{sx - 78},{SL} Z', fill=CLOTH, sw=2.6))
# round collar band and a short buttoned placket, not a V neck
o.append(path(f'M{sx - 17},{sh} Q{sx},{sh + 14} {sx + 17},{sh}', fill=SKIN2, sw=2.2))
o.append(path(f'M{sx - 20},{sh - 2} Q{sx},{sh + 17} {sx + 20},{sh - 2}', sw=2.2))
o.append(line(sx + 3, sh + 10, sx + 3, sh + 66, sw=2))
for k in range(3):
    o.append(circle(sx + 9, sh + 22 + k * 17, 2.3, CLOTH_D, sw=1.2))
o.append(limbq(f'M{sx + 40},{sh + 4} Q{sx + 14},{sh + 100} {sx + 62},{sh + 170}', BAG, 9, sw=2))   # strap
o.append(path(f'M{sx + 40},{sh + 156} L{sx + 96},{sh + 150} Q{sx + 104},{sh + 206} {sx + 94},{sh + 236} '
              f'L{sx + 44},{sh + 240} Q{sx + 34},{sh + 204} {sx + 40},{sh + 156} Z', fill=BAG, sw=2.6))
o.append(path(f'M{sx + 44},{sh + 176} Q{sx + 70},{sh + 186} {sx + 98},{sh + 172}', stroke=ink_light(.55), sw=2))
# far arm down, hand holding the strap
o.append(limb([(sx + 48, sh + 14), (sx + 58, sh + 96), (sx + 52, sh + 148)], CLOTH, 22, sw=2.6))
o.append(hand(sx + 52, sh + 152, 11, SKIN2))
# near arm bent, fingers at the chin: thinking it over
o.append(limb([(sx - 48, sh + 14), (sx - 60, sh + 100), (sx - 22, sh + 22)], CLOTH, 21, sw=2.6))
o.append(hand(sx - 20, hy + r * .98, 11, SKIN2))
# the head, turned towards the board and tilted
# one eyebrow raised a little: not yet convinced
o.append(f'<g transform="rotate(-13 {sx} {hy})">' +
         head(sx, hy, r, SKIN2, hair='short', expr='think', look=(-1, -.25)) +
         path(f'M{sx - 25},{hy - 11} Q{sx - 18},{hy - 15} {sx - 9},{hy - 12}', sw=2.2) +
         path(f'M{sx + 4},{hy - 15} Q{sx + 12},{hy - 21} {sx + 21},{hy - 16}', sw=2.2) + '</g>')

open(OUT + '/3.7-notice.svg', 'w').write(svg(W, H, ''.join(o)))
print('ok')
