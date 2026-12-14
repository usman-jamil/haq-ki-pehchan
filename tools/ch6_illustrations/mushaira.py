"""6.4 Recognising what you could not have made.

A small evening mushaira in a courtyard: string bulbs between two walls,
durries on the floor, plain chairs at the back, a neem tree, cups of chai.
An old poet in sherwani and cap on a low platform with a bolster, reciting,
one hand raised, eyes half closed. Nearest to us a young woman with her eyes
closed and a hand at her heart, and a young man leaning forward, absorbed.
No lantern, tick or sun; no words or letters; no symbols.
"""
from lib import *

W, H = 800, 1000
o = []
WALL = tint(TERRA, .3)
SHER = tint(INK, .85)                 # round 2: deep ink sherwani (green means checking)


def shut_eyes(cx, cy, r, skin, half=False):
    """cover the head() eye dots and draw closed (or half-closed) eyes"""
    out = []
    ex, ey = r * .36, cy - r * .02
    for s in (-1, 1):
        x = cx + s * ex
        out.append(circle(x, ey, r * .16, skin, stroke='none', sw=0))
        if half:
            out.append(path(f'M{x - r * .14:.1f},{ey:.1f} q{r * .14:.1f},{r * .06:.1f} {r * .28:.1f},0', stroke=INK, sw=max(1.6, r * .07)))
            out.append(circle(x, ey + r * .04, max(1.4, r * .06), INK, stroke='none', sw=0))
        else:
            out.append(path(f'M{x - r * .14:.1f},{ey - r * .02:.1f} q{r * .14:.1f},{r * .1:.1f} {r * .28:.1f},0', stroke=INK, sw=max(1.6, r * .07)))
    return ''.join(out)


def cup(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})">'
            + f'<ellipse cx="0" cy="8" rx="16" ry="4" fill="{PAPER}" stroke="{INK}" stroke-width="2"/>'
            + path('M-9,-6 L-7,7 L7,7 L9,-6 Z', fill=PAPER, sw=2)
            + f'<ellipse cx="0" cy="-6" rx="9" ry="2.6" fill="{tint(TERRA, .55)}" stroke="{INK}" stroke-width="1.6"/>'
            + path('M9,-3 q6,1 4,7 l-5,0', stroke=INK, sw=1.8) + '</g>')


def listener(x, y, r, skin, cover=None, hair='short', top=PAPER, expr='smile', look=(0, -.6), beard_col=None):
    """a seated listener, head and shoulders above the crowd line"""
    out = [kameez(x, y + r * 1.05, r * 3, r * 3.4, y + r * 4.2, top, sw=2.4, neck=cover is None, skin=skin)]
    out.append(head(x, y, r, skin, hair=hair, expr=expr, look=look, cover=cover, sw=2.4))
    if beard_col:
        out.append(beard(x, y, r, col=beard_col, sw=2.2))
    return ''.join(out)


o.append('<defs><linearGradient id="dusk" x1="0" y1="0" x2="0" y2="1">'
         f'<stop offset="0" stop-color="{INK}"/><stop offset=".45" stop-color="{tint(INK, .8)}"/><stop offset="1" stop-color="{tint(TERRA, .3)}"/></linearGradient>'
         '<radialGradient id="warm" cx="0.5" cy="0" r="0.8">'
         f'<stop offset="0" stop-color="{tint(SAFF, .35)}" stop-opacity=".55"/><stop offset="1" stop-color="{tint(SAFF, .35)}" stop-opacity="0"/></radialGradient>'
         '</defs>')

# ---- evening sky, back wall, side walls ---------------------------------------------
o.append(rect(0, 0, W, 330, 'url(#dusk)', stroke='none', sw=0))
o.append(rect(0, 300, W, 330, WALL, stroke='none', sw=0))
o.append(line(0, 300, W, 300, stroke=tint(TERRA, .55), sw=3))
for y in (360, 430, 500, 570):
    o.append(line(90, y, 710, y, stroke=tint(TERRA, .38), sw=1.4))
# the neem tree behind the wall, on the right
o.append(path('M612,300 Q606,240 620,190 M616,236 Q648,214 670,180 M612,262 Q584,236 566,214', stroke=tint(TERRA, .7), sw=12))
for (x, y, rx, ry, t) in [(560, 200, 60, 38, .5), (640, 160, 70, 44, .6), (700, 220, 56, 36, .5), (600, 250, 64, 32, .42), (680, 270, 50, 28, .42),
                          (620, 120, 54, 34, .5)]:
    o.append(f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="{tint(GREEN, t)}" stroke="{tint(GREEN, .75)}" stroke-width="2"/>')
o.append(rect(0, 140, 90, 500, tint(TERRA, .42), sw=2.4))
o.append(rect(710, 160, 90, 480, tint(TERRA, .42), sw=2.4))
o.append(f'<rect x="90" y="300" width="620" height="300" fill="url(#warm)"/>')   # warm light on the wall only, not the sky


# ---- string bulbs between the two walls --------------------------------------------------
def bulbs(x0, y0, x1, y1, sag, n):
    out = [path(f'M{x0},{y0} Q{(x0 + x1) / 2},{(y0 + y1) / 2 + sag * 2} {x1},{y1}', stroke=INK, sw=1.6)]
    for k in range(1, n):
        t = k / n
        x = (1 - t) ** 2 * x0 + 2 * t * (1 - t) * (x0 + x1) / 2 + t * t * x1
        y = (1 - t) ** 2 * y0 + 2 * t * (1 - t) * ((y0 + y1) / 2 + sag * 2) + t * t * y1
        out.append(f'<circle cx="{x:.1f}" cy="{y + 11:.1f}" r="12" fill="{tint(SAFF, .55)}" opacity=".35"/>')
        out.append(rect(x - 3, y, 6, 5, INK, stroke='none', sw=0))
        out.append(f'<ellipse cx="{x:.1f}" cy="{y + 11:.1f}" rx="5" ry="6.5" fill="{tint(SAFF, .7)}" stroke="{INK}" stroke-width="1.4"/>')
    return ''.join(out)


o.append(bulbs(90, 170, 710, 190, 40, 12))
o.append(bulbs(90, 250, 710, 236, 26, 10))

# ---- plain chairs at the back, one with an older listener ------------------------------------------
for cx in (140, 664):
    o.append(rect(cx - 26, 500, 52, 8, tint(TERRA, .6), sw=2))
    o.append(line(cx - 22, 508, cx - 22, 560, sw=3))
    o.append(line(cx + 22, 508, cx + 22, 560, sw=3))
    o.append(line(cx - 22, 500, cx - 22, 444, sw=3))
    o.append(line(cx + 22, 500, cx + 22, 444, sw=3))
    o.append(rect(cx - 24, 448, 48, 22, tint(TERRA, .6), sw=2))
o.append(listener(664, 440, 18, SKIN2, hair='cap', top=PAPER, expr='smile', look=(-.8, 0), beard_col=tint(INK, .2)))

# ---- the durries ----------------------------------------------------------------------------
o.append(rect(0, 600, W, 400, tint(TERRA, .3), stroke='none', sw=0))
for k, y in enumerate(range(640, 1000, 64)):
    o.append(rect(0, y, W, 10, tint(GREEN, .28) if k % 2 else tint(TERRA, .44), stroke='none', sw=0))
o.append(line(0, 600, W, 600, sw=2.4))

# ---- the platform, bolster and poet ---------------------------------------------------------------
o.append(rect(250, 548, 300, 44, tint(TERRA, .6), sw=2.6))                 # platform side
o.append(path('M262,520 L538,520 L560,550 L240,550 Z', fill=PAPER, sw=2.6))   # white sheet on top
o.append(rect(318, 448, 164, 44, tint(SAFF, .5), sw=2.6, rx=22))           # bolster behind him
for x in (360, 400, 440):
    o.append(line(x, 450, x, 490, stroke=tint(SAFF, .75), sw=2))
PX, PY = 400, 410
o.append(path(f'M{PX - 82},{PY + 140} Q{PX - 92},{PY + 112} {PX - 50},{PY + 108} L{PX + 50},{PY + 108} Q{PX + 92},{PY + 112} {PX + 82},{PY + 140} Z',
              fill=PAPER, sw=2.6))                                              # crossed legs
o.append(kameez(PX, PY + 32, 80, 100, PY + 124, SHER, sw=2.6, skin=SKIN2))       # sherwani
for y in (PY + 52, PY + 70, PY + 88, PY + 106):
    o.append(circle(PX, y, 2.6, tint(SAFF, .7), sw=1.2))                       # buttons
o.append(limb([(PX - 36, PY + 44), (PX - 46, PY + 92), (PX - 20, PY + 112)], SHER, 18, sw=2.4))   # hand resting on his knee
o.append(hand(PX - 16, PY + 112, 9, SKIN2))
o.append(limb([(PX + 36, PY + 44), (PX + 66, PY + 78), (PX + 76, PY + 34)], SHER, 18, sw=2.4))    # one hand raised gently
o.append(f'<ellipse cx="{PX + 78}" cy="{PY + 26}" rx="9" ry="12" fill="{SKIN2}" stroke="{INK}" stroke-width="2.4"/>')
o.append(head(PX, PY, 30, SKIN2, hair='jinnah', expr='smile', sw=2.6))
o.append(beard(PX, PY, 30, col=PAPER, sw=2.4))
o.append(shut_eyes(PX, PY, 30, SKIN2, half=True))

# ---- the middle row of listeners on the durrie ------------------------------------------------------
o.append(listener(110, 640, 22, SKIN, cover=tint(GREEN, .4), top=tint(GREEN, .25), look=(.8, -.6)))
o.append(listener(196, 650, 20, SKIN2, hair='short', top=tint(SAFF, .45), look=(.9, -.6), expr='o'))
o.append(listener(604, 648, 21, SKIN2, hair='grey', top=PAPER, look=(-.9, -.6), beard_col=tint(INK, .2)))
o.append(listener(700, 642, 22, SKIN, cover=tint(TERRA, .55), top=tint(TERRA, .3), look=(-.9, -.6)))
o.append(cup(156, 736))
o.append(cup(650, 744))

# ---- nearest to us: the young woman, eyes closed, hand at her heart -------------------------------------
WX, WY = 230, 790
o.append(kameez(WX, WY + 46, 150, 180, 1040, tint(SAFF, .42), sw=2.8, neck=False))
o.append(head(WX, WY, 42, SKIN, hair='none', expr='smile', cover=tint(TERRA, .5), sw=2.8))
o.append(shut_eyes(WX, WY, 42, SKIN))
o.append(limb([(WX + 60, WY + 66), (WX + 64, WY + 140), (WX + 10, WY + 112)], tint(SAFF, .42), 26, sw=2.6))   # hand at her heart
o.append(f'<ellipse cx="{WX + 2}" cy="{WY + 108}" rx="17" ry="14" fill="{SKIN}" stroke="{INK}" stroke-width="2.6"/>')
o.append(path(f'M{WX - 8},{WY + 100} h14 M{WX - 10},{WY + 108} h14', stroke=INK, sw=1.8))

# ---- beside her, the young man in kurta, leaning forward, absorbed ---------------------------------------
MX, MY = 540, 780
KUR = tint(GREEN, .3)
o.append(f'<g transform="rotate(-9 {MX} 1000)">')
o.append(kameez(MX, MY + 48, 156, 176, 1040, KUR, sw=2.8, skin=SKIN2))
o.append(limb([(MX - 60, MY + 74), (MX - 74, MY + 150), (MX - 30, MY + 180)], KUR, 26, sw=2.6))   # forearms on his knees
o.append(limb([(MX + 60, MY + 74), (MX + 50, MY + 150), (MX - 4, MY + 180)], KUR, 26, sw=2.6))
o.append(hand(MX - 18, MY + 182, 14, SKIN2))
o.append(head(MX, MY, 42, SKIN2, hair='short', expr='flat', look=(-.6, -1), sw=2.8))
o.append('</g>')

open(OUT + '/6.4-mushaira.svg', 'w').write(svg(W, H, ''.join(o)))
print('ok')
