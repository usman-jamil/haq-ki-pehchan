"""5.3 The puzzle: instruments and a card.

A student's desk by a window in daylight, seen from above at a slight
angle: ruler, thermometer, kitchen scale, stopwatch, measuring tape and
pencil laid round a plain white card (left empty for the Urdu words). A
girl in school uniform rests her chin on her hand and looks from the
instruments to the card. No lantern, tick or sun; no words or numbers.
"""
import math
from lib import *

W, H = 800, 1000
o = []
WALLC = tint(SAFF, .1)
DESK = tint(TERRA, .24)
DESK_E = tint(TERRA, .4)
SKY = tint(GREEN, .1)

# ---- wall and window (daylight) ---------------------------------------------------------
o.append(rect(0, 0, W, 260, WALLC, stroke='none', sw=0))
o.append(rect(170, 20, 460, 210, SKY, sw=3, rx=4))
o.append(f'<path d="M170,190 Q260,150 340,176 Q430,140 520,170 Q580,150 630,168 L630,230 L170,230 Z" fill="{tint(GREEN, .2)}"/>')
o.append(line(400, 20, 400, 230, sw=3))
o.append(rect(160, 226, 480, 12, PAPER, sw=2.4))
# the daylight falling on the desk
o.append(poly([(170, 260), (630, 260), (720, 760), (80, 760)], tint(SAFF, .1), stroke='none', sw=0))

# ---- the desk, its top seen from above at a slight angle -------------------------------------
o.append(poly([(40, 250), (760, 250), (800, 930), (0, 930)], DESK, sw=3))
o.append(poly([(170, 252), (630, 252), (700, 800), (100, 800)], tint(SAFF, .16), stroke='none', sw=0, extra='opacity=".6"'))
o.append(rect(0, 930, W, 70, DESK_E, sw=3))
for k in range(3):            # a few grain lines
    y = 380 + k * 170
    o.append(path(f'M{60 - k * 10},{y} q200,-14 340,0 t340,0', stroke=tint(TERRA, .34), sw=1.6))

# ---- the card in the middle, left empty for the words ---------------------------------------
CX, CY = 392, 540
o.append(f'<g transform="rotate(-3 {CX} {CY})">')
o.append(rect(CX - 124, CY - 70 + 6, 248, 140, tint(INK, .12), stroke='none', sw=0, rx=6))
o.append(rect(CX - 130, CY - 76, 260, 146, PAPER, sw=2.6, rx=6))
o.append('</g>')

# ---- the instruments round it -------------------------------------------------------------------
# wooden ruler, top left
o.append(f'<g transform="rotate(-12 220 330)">')
o.append(rect(90, 312, 280, 36, tint(SAFF, .4), sw=2.4, rx=3))
for k in range(27):
    x = 100 + k * 10
    o.append(line(x, 312, x, 312 + (14 if k % 5 == 0 else 8), sw=1.4))
o.append('</g>')

# glass thermometer, right
o.append(f'<g transform="rotate(20 610 380)">')
o.append(rect(600, 300, 20, 150, PAPER, sw=2.2, rx=10))
o.append(circle(610, 456, 14, tint(TERRA, .55), sw=2.2))
o.append(rect(607, 360, 6, 96, tint(TERRA, .55), stroke='none', sw=0))
for k in range(6):
    o.append(line(620, 318 + k * 18, 628, 318 + k * 18, sw=1.4))
o.append('</g>')

# kitchen scale, bottom left
sx, sy = 170, 720
o.append(rect(sx - 92, sy - 40, 184, 120, tint(GREEN, .2), sw=2.6, rx=14))
o.append(f'<ellipse cx="{sx}" cy="{sy - 36}" rx="88" ry="26" fill="{PAPER}" stroke="{INK}" stroke-width="2.6"/>')
o.append(circle(sx, sy + 28, 34, PAPER, sw=2.4))
for k in range(9):
    a = math.radians(-200 + k * 27.5)
    o.append(line(sx + 26 * math.cos(a), sy + 28 + 26 * math.sin(a), sx + 31 * math.cos(a), sy + 28 + 31 * math.sin(a), sw=1.6))
o.append(line(sx, sy + 28, sx + 16, sy + 12, sw=2.4))

# stopwatch, right of the card
wx, wy = 650, 600
o.append(rect(wx - 8, wy - 66, 16, 14, tint(INK, .3), sw=2, rx=3))
o.append(path(f'M{wx + 26},{wy - 46} l10,-10', sw=4))
o.append(clock_face(wx, wy, 52, h=12, m=10, fill=PAPER, sw=2.4))

# rolled measuring tape, top centre
tx, ty = 470, 340
o.append(path(f'M{tx + 30},{ty + 14} Q{tx + 70},{ty + 40} {tx + 60},{ty + 92}', stroke=INK, sw=16))
o.append(path(f'M{tx + 30},{ty + 14} Q{tx + 70},{ty + 40} {tx + 60},{ty + 92}', stroke=tint(SAFF, .55), sw=12))
o.append(circle(tx, ty, 38, tint(TERRA, .45), sw=2.6))
o.append(circle(tx, ty, 14, PAPER, sw=2.2))

# pencil, lower middle
o.append(f'<g transform="rotate(8 420 720)">')
o.append(rect(330, 712, 170, 16, tint(TERRA, .5), sw=2, rx=2))
o.append(poly([(500, 712), (528, 720), (500, 728)], tint(SAFF, .3), sw=2))
o.append(poly([(518, 717), (528, 720), (518, 723)], INK, sw=1))
o.append(rect(318, 712, 14, 16, tint(TERRA, .25), sw=2, rx=3))
o.append('</g>')

# ---- the girl at the near edge, chin on her fist ---------------------------------------------------
gx = 610
o.append(rect(gx - 14, 820, 28, 36, SKIN, sw=2.4))            # the neck
o.append(kameez(gx, 846, 150, 176, 1010, PAPER, sw=2.8))
# round 2: her left forearm rests along the near edge of the desk, hand relaxed
o.append(limb([(gx - 62, 866), (gx - 88, 914), (gx - 20, 930)], PAPER, 26, sw=2.6))
o.append(f'<ellipse cx="{gx - 8}" cy="932" rx="15" ry="10" fill="{SKIN}" stroke="{INK}" stroke-width="2.4"/>')
o.append(head(gx, 790, 46, SKIN, hair='none', expr='think', look=(-.8, -.6), cover=PAPER))
# elbow on the desk edge, forearm straight up, fist under the chin
o.append(limb([(gx + 60, 866), (gx + 58, 924), (gx + 22, 848)], PAPER, 26, sw=2.6))
o.append(f'<ellipse cx="{gx + 18}" cy="838" rx="17" ry="13" fill="{SKIN}" stroke="{INK}" stroke-width="2.4"/>')

open(OUT + '/5.3-instruments-and-card.svg', 'w').write(svg(W, H, ''.join(o)))
print('ok')
