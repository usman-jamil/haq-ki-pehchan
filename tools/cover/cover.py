"""The booklet's front cover.

Title and subtitle as in README.md, set in Nastaliq over a night sky. Round 4:
the shorter subtitle; under a night sky of stars, the Badshahi Mosque in
Lahore seen from the front, smaller and in its true proportions, mirrored in
rainwater on the courtyard; at the foot, in Urdu, a two-sentence note: the
words were written by AI, the thinking behind them is the author's.
No figures, no other buildings.
"""
import math
import random
from lib import *

W, H = 800, 1132                     # A5 proportion
o = []
rnd = random.Random(11)
TITLE = 'کیا حق کی پہچان ثبوت کی محتاج ہے؟'
SUB1 = 'ریاضی اور جدید تحقیق کی روشنی میں'
URDU = "font-family=\"'Noto Nastaliq Urdu', 'Jameel Noori Nastaleeq', serif\""

o.append('<defs>'
         '<linearGradient id="sky" x1="0" y1="0" x2="0" y2="1">'
         f'<stop offset="0" stop-color="{INK}"/><stop offset=".7" stop-color="{INK}"/>'
         f'<stop offset="1" stop-color="{tint(INK, .78)}"/></linearGradient>'
         '<linearGradient id="band" x1="0" y1="0" x2="1" y2="0">'
         f'<stop offset="0" stop-color="{tint(INK, .6)}" stop-opacity="0"/>'
         f'<stop offset=".5" stop-color="{tint(INK, .6)}" stop-opacity=".5"/>'
         f'<stop offset="1" stop-color="{tint(INK, .6)}" stop-opacity="0"/></linearGradient>'
         '<filter id="soft"><feGaussianBlur stdDeviation="20"/></filter>'
         '</defs>')
o.append(rect(0, 0, W, H, 'url(#sky)', stroke='none', sw=0))

# ---- the sky: a soft Milky Way and many small stars ------------------------------------------------
o.append('<g transform="rotate(-18 400 520)" filter="url(#soft)">'
         '<ellipse cx="400" cy="520" rx="700" ry="60" fill="url(#band)"/></g>')       # a soft band across the sky, not a beam
for _ in range(900):
    x, y = rnd.uniform(0, W), rnd.uniform(330, 880)
    if rnd.random() > .75:
        continue
    r = rnd.choice([.6, .7, .9, 1.1, 1.4])
    col = rnd.choice([PAPER, PAPER, tint(SAFF, .25)])
    o.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{col}" opacity="{.3 + .6 * rnd.random():.2f}"/>')
for _ in range(220):                                  # fewer, fainter stars behind the title
    x, y = rnd.uniform(0, W), rnd.uniform(0, 330)
    o.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{rnd.choice([.6, .8, 1])}" fill="{PAPER}" opacity="{.15 + .3 * rnd.random():.2f}"/>')
for (x, y, s) in [(120, 420, 7), (640, 380, 8), (520, 520, 5), (220, 600, 6), (700, 640, 6), (360, 470, 5)]:
    o.append(f'<path d="M{x},{y - s} Q{x},{y} {x + s},{y} Q{x},{y} {x},{y + s} Q{x},{y} {x - s},{y} Q{x},{y} {x},{y - s} Z" fill="{PAPER}" opacity=".9"/>')

# ---- title and subtitle -------------------------------------------------------------------------------
o.append(f'<text x="{W / 2}" y="150" text-anchor="middle" direction="rtl" font-size="54" fill="{PAPER}" {URDU}>{TITLE}</text>')
o.append(line(330, 210, 470, 210, stroke=tint(SAFF, .7), sw=2.4))
o.append(f'<text x="{W / 2}" y="270" text-anchor="middle" direction="rtl" font-size="28" fill="{tint(SAFF, .22)}" {URDU}>{SUB1}</text>')

# ---- the Badshahi Mosque, Lahore, from the front, mirrored in the wet courtyard (round 4) -------------------
# Proportions follow a photograph of the prayer hall: a long low façade of five arches a side, the taller
# central iwan, three domes, slim turrets with chhatris, and minarets at the ends. Drawn in local units
# (ground at 0, centre at 0), then scaled down as a whole so the proportions stay true.
SAND = tint(TERRA, .64)            # red sandstone
SAND_L = tint(TERRA, .5)           # lit faces
SAND_D = tint(TERRA, .82)          # recesses
OPEN = tint(INK, .86)              # dark arch openings
MARBLE = PAPER                     # white marble inlay lines
DOMEC = tint(TERRA, .16)           # the domes' pale, pinkish marble
DOME_S = tint(TERRA, .3)
FIN = tint(SAFF, .8)
GY = 770                           # ground line on the page
S = .9                             # scale of the whole building
NB = 1022                          # top of the note band

o.append('<defs><pattern id="mosaic" width="9" height="9" patternUnits="userSpaceOnUse">'
         f'<path d="M4.5,0 L9,4.5 L4.5,9 L0,4.5 Z" fill="none" stroke="{PAPER}" stroke-width=".5" opacity=".25"/></pattern>'
         f'<clipPath id="water"><rect x="0" y="{GY + 7}" width="{W}" height="{NB - GY - 7}"/></clipPath>'
         '<linearGradient id="fade" x1="0" y1="0" x2="0" y2="1">'
         f'<stop offset="0" stop-color="{INK}" stop-opacity="0"/><stop offset="1" stop-color="{INK}" stop-opacity=".85"/></linearGradient>'
         '</defs>')
M = []


def stone(x, y, w, h, fill=SAND, sw=1.6):
    return rect(x, y, w, h, fill, sw=sw) + rect(x, y, w, h, 'url(#mosaic)', stroke='none', sw=0)


def crenels(x0, x1, y, step=8, w=5, h=6):
    return ''.join(rect(x, y - h, w, h, SAND, sw=.8) for x in range(int(x0), int(x1) - w + 1, step))


def pointed_arch(x0, x1, yb, yspring, fill, sw=1.2):
    w = x1 - x0
    apex = yspring - w * .62
    return path(f'M{x0},{yb} L{x0},{yspring} Q{x0},{apex + w * .18} {(x0 + x1) / 2},{apex} Q{x1},{apex + w * .18} {x1},{yspring} L{x1},{yb} Z',
                fill=fill, sw=sw)


def dome(cx, base, w, h, finial):
    hw = w / 2
    out = [path(f'M{cx - hw * .8},{base} C{cx - hw * 1.1},{base - h * .45} {cx - hw * .6},{base - h * .88} {cx},{base - h} '
                f'C{cx + hw * .6},{base - h * .88} {cx + hw * 1.1},{base - h * .45} {cx + hw * .8},{base} Z', fill=DOMEC, sw=1.6),
           path(f'M{cx - hw * .55},{base - 3} C{cx - hw * .85},{base - h * .45} {cx - hw * .45},{base - h * .85} {cx - hw * .08},{base - h * .97} '
                f'C{cx - hw * .4},{base - h * .7} {cx - hw * .52},{base - h * .35} {cx - hw * .34},{base - 3} Z', fill=DOME_S, stroke='none', sw=0),
           line(cx - hw * .8, base - 4, cx + hw * .8, base - 4, stroke=DOME_S, sw=1)]
    t = base - h
    out.append(line(cx, t, cx, t - finial, stroke=FIN, sw=1.8))
    for k, r in enumerate((3, 2.4, 1.8)):
        out.append(circle(cx, t - 4 - k * finial * .25, r, FIN, sw=.8))
    return ''.join(out)


def kiosk(cx, top, w, h):
    """a small domed pavilion (chhatri) on a turret or minaret; its floor is at top + h"""
    out = [rect(cx - w / 2 - 2, top + h - 3, w + 4, 4, SAND_L, sw=1)]
    for s in (-1, 1):
        out.append(line(cx + s * w * .36, top + h - 3, cx + s * w * .36, top + h * .5, stroke=SAND_L, sw=1.8))
    out.append(line(cx, top + h - 3, cx, top + h * .5, stroke=SAND_L, sw=1.4))
    out.append(rect(cx - w / 2 - 1.5, top + h * .42, w + 3, 3, SAND_L, sw=.9))
    out.append(path(f'M{cx - w / 2},{top + h * .44} C{cx - w / 2},{top + h * .05} {cx + w / 2},{top + h * .05} {cx + w / 2},{top + h * .44} Z', fill=DOMEC, sw=1.2))
    out.append(line(cx, top + h * .12, cx, top - 5, stroke=FIN, sw=1.2))
    return ''.join(out)


def turret(cx, w, top, fill=SAND):
    out = [stone(cx - w / 2, top, w, -top, fill, sw=1.2)]
    for y in range(int(top) + 12, 0, 18):
        out.append(line(cx - w / 2 + 1, y, cx + w / 2 - 1, y, stroke=MARBLE, sw=.7))
    return ''.join(out)


def minaret(cx, top=-218):
    out = [poly([(cx - 15, 0), (cx - 11, top + 30), (cx + 11, top + 30), (cx + 15, 0)], SAND, sw=1.6),
           poly([(cx - 15, 0), (cx - 11, top + 30), (cx - 4, top + 30), (cx - 5, 0)], SAND_L, stroke='none', sw=0)]
    for k in range(1, 10):
        y = k * (top + 30) / 10
        out.append(line(cx - 15 + k * .4, y, cx + 15 - k * .4, y, stroke=MARBLE, sw=.7))
    for y in (-72, -140, top + 34):                          # three balconies
        out.append(rect(cx - 18, y - 3, 36, 5, SAND_D, sw=1))
        out.append(line(cx - 18, y - 9, cx + 18, y - 9, stroke=SAND_L, sw=1))
        for x in range(int(cx - 16), int(cx + 18), 5):
            out.append(line(x, y - 3, x, y - 9, stroke=SAND_L, sw=.8))
    out.append(kiosk(cx, top, 22, 32))
    return ''.join(out)


# low walls out to the minarets
for s in (-1, 1):
    x0 = 288 if s > 0 else -326
    M.append(stone(x0, -42, 38, 42))
    M.append(crenels(x0, x0 + 38, -42))
    M.append(pointed_arch(x0 + 12, x0 + 26, 0, -14, OPEN, sw=1))
# the domes, behind the façade and the iwan
for s in (-1, 1):
    M.append(stone(s * 172 - 40, -114, 80, 14))
    M.append(dome(s * 172, -112, 100, 74, 20))
M.append(stone(-48, -166, 96, 16))
M.append(dome(0, -164, 118, 70, 26))
# the façade
M.append(stone(-280, -100, 560, 100))
M.append(crenels(-280, 280, -100, step=9))
M.append(line(-280, -94, 280, -94, stroke=MARBLE, sw=.9))
for side in (-1, 1):
    for k in range(5):
        cx = side * (96 + k * 38)
        M.append(rect(cx - 15, -88, 30, 24, SAND_L, stroke=MARBLE, sw=.8))              # framed panel above
        M.append(pointed_arch(cx - 7, cx + 7, -70, -76, SAND_D, sw=.7))
        M.append(rect(cx - 17, -60, 34, 60, 'none', stroke=MARBLE, sw=.8))              # frame round the arch
        M.append(pointed_arch(cx - 12, cx + 12, 0, -30, OPEN, sw=1.2))
# the central iwan
M.append(stone(-62, -152, 124, 152))
M.append(crenels(-62, 62, -152))
M.append(rect(-54, -144, 108, 144, 'none', stroke=MARBLE, sw=1.1))
M.append(rect(-50, -140, 100, 140, 'none', stroke=MARBLE, sw=.6))
M.append(pointed_arch(-38, 38, 0, -72, SAND_D, sw=1.5))
M.append(pointed_arch(-32, 32, 0, -76, tint(TERRA, .9), sw=.9))
for r in range(3):                                                   # small niches in the half-dome
    for k in range(5 - r):
        x = -20 + r * 5 + k * 10
        y = -104 + r * 10
        M.append(pointed_arch(x - 3.5, x + 3.5, y + 7, y + 3, SAND_D, sw=.6))
M.append(rect(-20, -62, 40, 24, OPEN, stroke=MARBLE, sw=.7))                      # grille
for k in range(1, 5):
    M.append(line(-20 + k * 8, -62, -20 + k * 8, -38, stroke=MARBLE, sw=.5))
M.append(line(-20, -50, 20, -50, stroke=MARBLE, sw=.5))
M.append(pointed_arch(-12, 12, 0, -20, OPEN, sw=1))                               # doorway
for s in (-1, 1):
    M.append(circle(s * 44, -130, 4.5, 'none', stroke=MARBLE, sw=.9))
# turrets with chhatris: flanking the iwan and at the façade corners
for s in (-1, 1):
    M.append(turret(s * 66, 10, -170, SAND_L))
    M.append(kiosk(s * 66, -192, 14, 24))
    M.append(turret(s * 280, 16, -150))
    M.append(kiosk(s * 280, -180, 20, 30))
# the minarets at the ends
M.append(minaret(-342))
M.append(minaret(342))
MOSQUE = ''.join(M)

# the courtyard: a strip of red paving, then rainwater that mirrors the mosque and the sky
o.append(f'<g transform="translate({W / 2},{GY}) scale({S})">{MOSQUE}</g>')
o.append(rect(0, GY, W, 7, tint(TERRA, .7), stroke='none', sw=0))
o.append(rect(0, GY + 7, W, NB - GY - 7, tint(INK, .92), stroke='none', sw=0))
o.append(f'<g clip-path="url(#water)" opacity=".42"><g transform="translate({W / 2},{GY + 7}) scale({S},{-S})">{MOSQUE}</g></g>')
o.append(rect(0, GY + 7, W, NB - GY - 7, 'url(#fade)', stroke='none', sw=0))
for (x, y, w) in [(120, 812, 90), (520, 828, 120), (300, 862, 70), (640, 896, 80), (180, 930, 110), (460, 960, 90)]:
    o.append(line(x, y, x + w, y, stroke=PAPER, sw=1, extra='opacity=".18"'))

# ---- the note on who wrote the booklet ----------------------------------------------------------------------
NOTE = ['اس کتابچے کے الفاظ AI نے لکھے ہیں۔',
        'ان الفاظ کے پیچھے فکر محمد عثمان جمیل بھٹی کی ہے۔']
o.append(rect(0, NB, W, H - NB, INK, stroke='none', sw=0))
o.append(line(330, NB, 470, NB, stroke=tint(SAFF, .7), sw=2))
for k, t in enumerate(NOTE):
    o.append(f'<text x="{W / 2}" y="{NB + 44 + k * 40}" text-anchor="middle" direction="rtl" unicode-bidi="embed" '
             f'font-size="20" fill="{tint(SAFF, .18)}" {URDU}>{t}</text>')

open(OUT + '/cover.svg', 'w').write(svg(W, H, ''.join(o)))
print('ok')
