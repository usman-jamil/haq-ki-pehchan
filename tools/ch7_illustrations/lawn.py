"""7.1 Opening: the conversation.

Late afternoon on an old college lawn: a long red-brick building with a
row of arches, a large banyan to one side, long shadows on the grass. Five
students in a loose circle, mid conversation: one leans forward asking,
one opposite disagrees in a friendly way, one listens with chin on hand,
one turns to look at the speaker, one smiles. Notebooks, bags, chai.
Unresolved; nobody lectures, nobody has won. No words, icons or symbols.
"""
from lib import *

W, H = 1200, 800
o = []
BRICK = tint(TERRA, .45)
GRASS = tint(GREEN, .3)
SHADOW = tint(GREEN, .45)

# ---- sky and the old college building ----------------------------------------------------
o.append('<defs><linearGradient id="sky" x1="0" y1="0" x2="0" y2="1">'
         f'<stop offset="0" stop-color="{tint(SAFF, .14)}"/><stop offset="1" stop-color="{tint(SAFF, .3)}"/></linearGradient></defs>')
o.append(rect(0, 0, W, 420, 'url(#sky)', stroke='none', sw=0))
BY0, BY1 = 150, 410
o.append(rect(-10, BY0, 1000, BY1 - BY0, BRICK, sw=2.6))
o.append(rect(-10, BY0 - 22, 1000, 22, tint(TERRA, .6), sw=2.4))                    # parapet
for x in range(10, 990, 60):
    o.append(rect(x, BY0 - 34, 20, 12, tint(TERRA, .6), sw=2))                       # parapet posts
o.append(line(-10, 262, 990, 262, stroke=tint(TERRA, .62), sw=3))                  # floor band
for x in range(30, 980, 80):                                                         # upper windows
    o.append(rect(x + 12, 180, 30, 50, tint(TERRA, .7), sw=2, rx=15))
for x in range(20, 980, 100):                                                        # the row of arches below
    o.append(path(f'M{x + 14},{BY1} L{x + 14},{BY1 - 82} A36,36 0 0 1 {x + 86},{BY1 - 82} L{x + 86},{BY1} Z',
                  fill=tint(TERRA, .72), sw=2.4))
    o.append(path(f'M{x + 24},{BY1 - 82} A26,26 0 0 1 {x + 76},{BY1 - 82}', stroke=tint(TERRA, .5), sw=2))
# long late-afternoon shadow along the foot of the building
o.append(rect(-10, BY1, 1000, 14, tint(GREEN, .42), stroke='none', sw=0))

# ---- the lawn ------------------------------------------------------------------------------
o.append(rect(0, BY1, W, H - BY1, GRASS, stroke='none', sw=0))
o.append(line(0, BY1, W, BY1, sw=2.4))
for (x, y) in [(90, 470), (220, 760), (520, 450), (1080, 520), (1000, 760), (680, 770), (140, 600)]:
    o.append(path(f'M{x},{y} l4,-10 l4,10 M{x + 14},{y} l3,-8 l3,8', stroke=tint(GREEN, .55), sw=1.8))

# ---- the banyan, to one side ------------------------------------------------------------------
o.append(f'<ellipse cx="1060" cy="470" rx="190" ry="26" fill="{SHADOW}" opacity=".7"/>')
o.append(path('M1010,470 L1018,300 Q1030,260 1060,250 Q1092,262 1098,300 L1110,470 Z', fill=tint(TERRA, .62), sw=2.6))
for x in (990, 1130, 1160, 960):
    o.append(path(f'M{x},{260} Q{x + 6},{360} {x + 2},{460}', stroke=tint(TERRA, .62), sw=4))   # aerial roots
for (x, y, rx, ry, t) in [(930, 220, 110, 70, .45), (1100, 160, 140, 90, .55), (1000, 120, 120, 80, .5), (1180, 250, 90, 60, .45),
                          (1060, 260, 130, 50, .42), (880, 130, 80, 56, .42)]:
    o.append(f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="{tint(GREEN, t)}" stroke="{tint(GREEN, .7)}" stroke-width="2.2"/>')


# ---- the students ----------------------------------------------------------------------------
def seated(x, yg, s, top, legs, skin, headkw, arms, lean=0, tilt=0, extra=''):
    """a student sitting cross-legged; local coords, ground at y=0"""
    g = [f'<ellipse cx="{x + 110 * s}" cy="{yg}" rx="{120 * s}" ry="{12 * s}" fill="{SHADOW}" opacity=".7"/>',
         f'<g transform="translate({x} {yg}) scale({s})">',
         path('M-66,0 Q-80,-28 -40,-32 L40,-32 Q80,-28 66,0 Z', fill=legs, sw=2.6)]
    g.append(f'<g transform="rotate({lean} 0 -24)">')
    g.append(kameez(0, -112, 64, 84, -22, top, sw=2.6, neck=headkw.get('cover') is None, skin=skin))
    for a in arms:
        g.append(a)
    g.append(f'<g transform="rotate({tilt} 0 -142)">' + head(0, -142, 26, skin, **headkw) + extra + '</g>')
    g.append('</g></g>')
    return ''.join(g)


def arm(pts, fill):
    return limb(pts, fill, 17, sw=2.4)


def palm(x, y, skin, rx=9, ry=7, rot=0):
    return f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="{skin}" stroke="{INK}" stroke-width="2.2" transform="rotate({rot} {x} {y})"/>'


# props in the middle of the circle, drawn first (behind the front students)
for (x, y) in [(560, 640), (640, 652), (700, 628)]:                                  # cups of chai
    o.append(f'<ellipse cx="{x}" cy="{y + 8}" rx="15" ry="4" fill="{PAPER}" stroke="{INK}" stroke-width="2"/>')
    o.append(path(f'M{x - 8},{y - 6} L{x - 6},{y + 7} L{x + 6},{y + 7} L{x + 8},{y - 6} Z', fill=PAPER, sw=2))
    o.append(f'<ellipse cx="{x}" cy="{y - 6}" rx="8" ry="2.4" fill="{tint(TERRA, .55)}" stroke="{INK}" stroke-width="1.6"/>')
o.append(path('M590,676 L668,668 L676,688 L596,698 Z', fill=tint(TERRA, .55), sw=2.2))     # a closed notebook
o.append(path('M600,680 L664,673', stroke=tint(TERRA, .7), sw=1.6))
o.append(path('M480,660 L540,656 L544,672 L484,676 Z', fill=tint(SAFF, .5), sw=2.2))        # another notebook

# 3: back centre, a young woman turning to look at the speaker
c3 = tint(SAFF, .38)
o.append(seated(610, 572, .94, c3, PAPER, SKIN,
                dict(hair='none', expr='smile', look=(-1, 0), cover=tint(TERRA, .45)),
                [arm([(-30, -102), (-38, -60), (-6, -40)], c3), arm([(30, -102), (38, -60), (6, -40)], c3), palm(0, -40, SKIN)],
                tilt=-6))
# 2: the young man leaning forward, hands open, asking
c2 = tint(GREEN, .3)
o.append(seated(430, 606, 1.04, c2, PAPER, SKIN2,
                dict(hair='short', expr='o', look=(1, 0)),
                [arm([(-28, -102), (-22, -62), (26, -70)], c2), palm(34, -74, SKIN2, 11, 7, -20),
                 arm([(30, -102), (48, -66), (76, -80)], c2), palm(84, -84, SKIN2, 11, 7, -30)],
                lean=12))
# 4: opposite him, a young woman shaking her head slightly, one hand raised, friendly
c4 = tint(TERRA, .32)
o.append(seated(790, 606, 1.04, c4, PAPER, SKIN,
                dict(hair='none', expr='none', look=(-1, 0), cover=tint(GREEN, .4)),   # small smile drawn below
                [arm([(30, -102), (36, -58), (4, -40)], c4), palm(0, -40, SKIN),
                 # round 2: hand at chest height, palm turned out towards the young man asking ("wait, I'm not sure")
                 arm([(-30, -100), (-30, -64), (-54, -76)], c4),
                 path('M-56,-72 Q-66,-74 -66,-88 Q-66,-100 -60,-100 Q-54,-100 -54,-90 Q-50,-82 -52,-72 Z', fill=SKIN, sw=2.2),   # flat hand, palm out
                 path('M-62,-92 l3,1', stroke=INK, sw=1.6)],
                tilt=10, extra=path('M-9,-132 q5,3 10,0', stroke=INK, sw=2)))
# 1: front left, a young man listening with his chin on his hand
c1 = tint(SAFF, .48)
o.append(seated(270, 690, 1.15, c1, PAPER, SKIN2,
                dict(hair='short', expr='flat', look=(1, -.2)),
                [arm([(-30, -102), (-38, -58), (-2, -42)], c1),
                 arm([(30, -102), (44, -46), (10, -112)], c1), palm(8, -116, SKIN2, 11, 9)],
                lean=6))
o.append(path('M150,676 Q146,640 176,636 L226,636 Q240,646 236,678 Z', fill=tint(TERRA, .6), sw=2.4))   # his bag
o.append(path('M168,638 Q200,610 226,638', stroke=INK, sw=3))
# 5: front right, a young woman in a headscarf, smiling
c5 = PAPER
o.append(seated(940, 690, 1.15, c5, tint(GREEN, .28), SKIN,
                dict(hair='none', expr='smile', look=(-.8, -.2), cover=tint(TERRA, .62)),
                [arm([(-30, -102), (-36, -58), (-4, -40)], c5), arm([(30, -102), (36, -58), (4, -40)], c5), palm(0, -40, SKIN)],
                extra=path('M-24,-124 Q0,-104 24,-124 L22,-112 Q0,-96 -22,-112 Z', fill=tint(TERRA, .62), sw=2.2)))   # scarf under the chin
o.append(path('M1010,690 L1070,684 L1074,700 L1014,706 Z', fill=tint(GREEN, .45), sw=2.2))   # her notebook

open(OUT + '/7.1-conversation.svg', 'w').write(svg(W, H, ''.join(o)))
print('ok')
