"""5.1 Opening: the monitor and the hand.

A hospital ward at night. An old man propped up in bed; on his left a
bedside monitor (pulse line in ink, readings as plain marks), on his right
a young woman holding his hand in both of hers. Monitor and hand get the
same weight. No lantern, tick or sun; no words or numbers.
"""
import math
from lib import *

W, H = 1200, 800
FLOOR_Y = 500
WALLC = tint(SAFF, .08)
FLOOR = tint(GREEN, .1)
CURTAIN = tint(GREEN, .18)
BLANKET = tint(TERRA, .2)
SHEET = PAPER
GOWN = tint(SAFF, .2)
FRAME = tint(INK, .35)
LAMP = tint(SAFF, .5)
o = []

# ---- room ---------------------------------------------------------------------------
o.append(rect(0, 0, W, FLOOR_Y, WALLC, stroke='none', sw=0))
o.append(rect(0, FLOOR_Y, W, H - FLOOR_Y, FLOOR, stroke='none', sw=0))
o.append(line(0, FLOOR_Y, W, FLOOR_Y, sw=2.4))
o.append(rect(0, 0, W, 26, tint(SAFF, .14), stroke='none', sw=0))
o.append(line(0, 26, W, 26, sw=2))
for x in range(0, W, 80):       # floor tiles, a few joints
    o.append(line(x, FLOOR_Y, x - (x - 600) * .5, H, stroke=tint(GREEN, .2), sw=1.4))
for y in (560, 650):
    o.append(line(0, y, W, y, stroke=tint(GREEN, .2), sw=1.4))

# window with the night outside
o.append(rect(70, 90, 200, 170, tint(INK, .82), sw=3, rx=4))
o.append(line(170, 90, 170, 260, sw=3))
o.append(line(70, 175, 270, 175, sw=3))
for (x, y) in [(100, 120), (220, 112), (140, 210), (240, 230), (198, 150)]:
    o.append(circle(x, y, 1.6, tint(INK, .3), stroke='none', sw=0))
o.append(rect(60, 258, 220, 10, PAPER, sw=2))

# ceiling fan
o.append(line(600, 26, 600, 64, sw=3))
o.append(circle(600, 68, 10, PAPER, sw=2.4))
o.append(f'<ellipse cx="530" cy="72" rx="62" ry="8" fill="{PAPER}" stroke="{INK}" stroke-width="2.4"/>')
o.append(f'<ellipse cx="670" cy="72" rx="62" ry="8" fill="{PAPER}" stroke="{INK}" stroke-width="2.4"/>')

# curtain rail and pale curtains between the beds at the back
o.append(line(20, 300, 820, 300, sw=2.4))
for (x0, x1) in [(20, 90), (330, 410)]:
    d = f'M{x0},302 '
    n = 5
    for k in range(n):
        xa = x0 + (x1 - x0) * k / n
        d += f'Q{xa + (x1 - x0) / n / 2:.1f},312 {xa + (x1 - x0) / n:.1f},302 '
    d += f'L{x1 + 6},{FLOOR_Y - 10} L{x0 - 6},{FLOOR_Y - 10} Z'
    o.append(path(d, fill=CURTAIN, sw=2.2))
    for k in range(1, n):
        xa = x0 + (x1 - x0) * k / n
        o.append(line(xa, 312, xa + (k - n / 2) * 2, FLOOR_Y - 14, stroke=tint(GREEN, .32), sw=1.4))


def back_bed(x, w):
    out = rect(x, 420, w, 34, SHEET, sw=2.2, rx=4)
    out += rect(x, 440, w, 16, BLANKET, sw=2.2)
    out += rect(x - 6, 390, 10, 98, FRAME, sw=1.6, rx=2)
    out += rect(x + w - 4, 418, 10, 70, FRAME, sw=1.6, rx=2)
    out += f'<ellipse cx="{x + 30}" cy="420" rx="22" ry="10" fill="{PAPER}" stroke="{INK}" stroke-width="2"/>'
    return out


o.append(back_bed(120, 190))
o.append(back_bed(440, 120))

# ---- the nurses' desk at the far end, with its lamp -------------------------------------
# round 2: a soft cone of lamplight falling onto the desk (no round glow, which reads as a sun or halo)
o.append('<defs><linearGradient id="cone" x1="0" y1="0" x2="0" y2="1">'
         f'<stop offset="0" stop-color="{tint(SAFF, .5)}" stop-opacity=".9"/>'
         f'<stop offset="1" stop-color="{tint(SAFF, .4)}" stop-opacity=".45"/></linearGradient></defs>')
o.append('<path d="M1052,360 L1084,360 L1170,412 L1006,412 Z" fill="url(#cone)"/>')
o.append(head(1100, 346, 17, SKIN, hair='none', expr='flat', look=(.2, 1), sw=2.2, cover=PAPER))
o.append(kameez(1100, 366, 50, 60, 420, PAPER, sw=2.2))
o.append(limb([(1118, 376), (1130, 404), (1142, 408)], PAPER, 9, sw=2))
o.append(rect(1136, 402, 30, 14, PAPER, sw=1.6))          # the chart
o.append(rect(1040, 412, 160, 76, tint(TERRA, .28), sw=2.4, rx=3))
o.append(line(1040, 430, 1200, 430, stroke=tint(TERRA, .45), sw=2))
o.append(line(1060, 412, 1068, 360, sw=2.4))              # lamp arm
o.append(path('M1050,360 L1086,360 L1076,338 L1060,338 Z', fill=LAMP, sw=2.2))

# ---- the drip stand ------------------------------------------------------------------------
o.append(line(776, 150, 776, 700, stroke=FRAME, sw=5))
o.append(line(776, 150, 776, 700, stroke=INK, sw=1.2))
o.append(line(754, 150, 798, 150, sw=3))
o.append(path('M782,156 q12,0 12,14 v52 q0,14 -14,14 h-8 q-14,0 -14,-14 v-52 q0,-14 12,-14 Z', fill=tint(INK, .06), sw=2.2))
o.append(rect(772, 236, 8, 14, PAPER, sw=1.6))
for (x, y) in [(760, 700), (792, 700)]:
    o.append(circle(x, y, 5, INK, stroke='none', sw=0))

# ---- the bedside monitor on its stand ----------------------------------------------------
MX, MY, MW, MH = 846, 250, 180, 130
o.append(line(MX + MW / 2, MY + MH, MX + MW / 2, 730, stroke=FRAME, sw=7))
o.append(line(MX + MW / 2, MY + MH, MX + MW / 2, 730, stroke=INK, sw=1.4))
o.append(line(MX + 60, 730, MX + MW - 60, 730, sw=3.5))
for x in (MX + 60, MX + MW - 60):
    o.append(circle(x, 738, 7, INK, stroke='none', sw=0))
o.append(rect(MX - 10, MY - 10, MW + 20, MH + 20, tint(INK, .3), sw=3, rx=12))
o.append(rect(MX, MY, MW, MH, tint(GREEN, .06), sw=2, rx=6))
# the pulse line, in ink
o.append(path(f'M{MX + 12},{MY + 48} h22 l8,-26 l10,48 l9,-36 l6,14 h26 l8,-26 l10,48 l9,-36 l6,14 h18', sw=2.6))
# two readings as plain marks
o.append(rect(MX + 16, MY + 88, 62, 14, INK, stroke='none', sw=0, rx=3))
o.append(rect(MX + 16, MY + 108, 40, 8, tint(INK, .45), stroke='none', sw=0, rx=3))
o.append(rect(MX + 100, MY + 88, 46, 14, INK, stroke='none', sw=0, rx=3))
o.append(rect(MX + 100, MY + 108, 64, 8, tint(INK, .45), stroke='none', sw=0, rx=3))

# ---- the bed, seen from its foot ------------------------------------------------------------
BX0, BX1 = 470, 790
o.append(rect(BX0 - 10, 300, BX1 - BX0 + 20, 140, tint(SAFF, .34), sw=2.6, rx=8))               # headboard
o.append(rect(BX0 + 8, 314, BX1 - BX0 - 16, 112, tint(SAFF, .14), stroke='none', sw=0, rx=4))
o.append(poly([(BX0, 440), (BX1, 440), (BX1 + 50, 690), (BX0 - 50, 690)], SHEET, sw=2.8))   # mattress top
o.append(poly([(BX0 - 50, 690), (BX1 + 50, 690), (BX1 + 50, 724), (BX0 - 50, 724)], tint(SAFF, .14), sw=2.8))
for x in (BX0 - 44, BX1 + 44):
    o.append(line(x, 724, x, 770, stroke=INK, sw=6))
# pillows
o.append(f'<ellipse cx="630" cy="384" rx="120" ry="46" fill="{PAPER}" stroke="{INK}" stroke-width="2.6"/>')
o.append(f'<ellipse cx="630" cy="430" rx="132" ry="40" fill="{PAPER}" stroke="{INK}" stroke-width="2.6"/>')

# ---- the old man, propped up ----------------------------------------------------------------
cx = 630
o.append(kameez(cx, 432, 150, 176, 560, GOWN, sw=2.8))
o.append(head(cx, 380, 40, SKIN2, hair='grey', expr='smile', look=(-.6, .2)))
o.append(beard(cx, 380, 40, col=PAPER))
o.append(path(f'M{cx - 18},{392} q18,10 36,0', stroke=INK, sw=2))
# blanket over his legs, to the foot of the bed
o.append(poly([(BX0 - 6, 540), (BX1 + 6, 540), (BX1 + 48, 690), (BX0 - 48, 690)], BLANKET, sw=2.8))
o.append(path(f'M{BX0 - 6},540 Q630,560 {BX1 + 6},540', stroke=tint(TERRA, .4), sw=2))
o.append(path(f'M{BX0 + 20},610 Q630,628 {BX1 - 20},610', stroke=tint(TERRA, .35), sw=1.8))
# his left arm (our right) on the blanket, with the drip taped at the wrist
o.append(limb([(cx + 66, 448), (cx + 86, 510), (cx + 64, 560)], GOWN, 26, sw=2.6))
o.append(limb([(cx + 64, 556), (690, 486)], SKIN2, 0.1, sw=0.1))
o.append(hand(cx + 60, 566, 13, SKIN2))
o.append(path('M776,250 C776,380 730,450 704,522', stroke=INK, sw=1.6))   # the drip line to his arm
o.append(rect(cx + 64, 520, 16, 10, PAPER, sw=1.6, rx=2))
# his right arm (our left) reaches to her
o.append(limb([(cx - 66, 448), (cx - 104, 524), (cx - 162, 598)], GOWN, 26, sw=2.6))

# ---- the young woman on a stool, holding his hand in both of hers ------------------------------
wx = 330
DUP = tint(TERRA, .38)
o.append(rect(wx - 40, 650, 84, 14, tint(TERRA, .45), sw=2.4, rx=3))
for x in (wx - 32, wx + 36):
    o.append(line(x, 664, x, 760, sw=4))
o.append(limbq(f'M{wx - 6},646 L{wx + 58},652 L{wx + 60},752', PAPER, 26))
o.append(f'<ellipse cx="{wx + 68}" cy="758" rx="16" ry="6" fill="{INK}"/>')
o.append(kameez(wx, 452, 92, 112, 660, tint(SAFF, .3), sw=2.8))
# dupatta over the head and down the back
o.append(path(f'M{wx - 52},460 Q{wx - 64},560 {wx - 54},650 L{wx - 30},650 Q{wx - 40},560 {wx - 20},470 Z', fill=DUP, sw=2.6))
o.append(head(wx, 404, 36, SKIN, hair='none', expr='smile', look=(.8, .4), cover=DUP))
# round 2: the joined hands larger, at the front edge of the bed: her two hands round his one
HX, HY = 452, 604
SL = tint(SAFF, .3)
o.append(limbq(f'M{wx + 30},470 Q{wx + 60},566 {HX - 18},{HY + 16}', SL, 22))   # her lower arm
o.append(f'<ellipse cx="{HX - 2}" cy="{HY + 16}" rx="26" ry="11" fill="{SKIN}" stroke="{INK}" stroke-width="2.4"/>')   # her hand, under his
# his hand: larger, darker, lying across hers
o.append(f'<g transform="rotate(-16 {HX + 8} {HY})"><ellipse cx="{HX + 8}" cy="{HY}" rx="32" ry="16" fill="{SKIN2}" stroke="{INK}" stroke-width="2.6"/>'
         f'<path d="M{HX - 14},{HY - 4} q-6,6 0,12 M{HX - 20},{HY + 2} h-6" fill="none" stroke="{INK}" stroke-width="2"/></g>')
o.append(limbq(f'M{wx + 38},494 Q{wx + 86},556 {HX - 26},{HY - 12}', SL, 22))   # her upper arm
# her other hand over his, thumb along the top, fingers curling down over the back of his hand
o.append(f'<ellipse cx="{HX - 16}" cy="{HY - 10}" rx="20" ry="13" fill="{SKIN}" stroke="{INK}" stroke-width="2.4"/>')
for k in range(3):                                                                # three fingers over the back of his hand
    x = HX + 2 + k * 9
    o.append(f'<ellipse cx="{x}" cy="{HY - 4 + k}" rx="5" ry="10" fill="{SKIN}" stroke="{INK}" stroke-width="2" transform="rotate(-24 {x} {HY - 4 + k})"/>')
o.append(path(f'M{HX - 30},{HY - 20} q12,-8 26,-2', stroke=INK, sw=2))          # her thumb

open(OUT + '/5.1-monitor-and-hand.svg', 'w').write(svg(W, H, ''.join(o)))
print('ok')
