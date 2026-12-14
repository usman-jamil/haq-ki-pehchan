"""4.4 The circle and its edge.

Night in a village courtyard. A woman on a low stool with a diya (an open
clay saucer, not a lantern) lighting a small circle; a boy lifting a lantern
(the 1.6 icon, larger) on a bamboo pole, lighting a much wider circle. The
scene is drawn twice, once dark and once lit, and the lit copy is clipped to
the two pools of light so their rims are crisp. The lantern is the only icon.
Round 2: pole on the boy's far side in both hands, clear of his face; the
woman's shawl terracotta; a soft glow round the lantern instead of a disc.
"""
import math
from lib import *

W, H = 800, 1000
GY = 590                                  # foot of the wall / back of the ground
SMALL = (185, 915, 100, 38)               # diya's pool: cx, cy, rx, ry
BIG = (500, 745, 285, 205)                # lantern's pool on the ground
half = BIG[2] * math.sqrt(1 - ((BIG[1] - GY) / BIG[3]) ** 2)
WALLPOOL = (BIG[0], GY, half, 175)        # where the same light climbs the wall
o = []

o.append('<defs>'
         f'<clipPath id="pools"><ellipse cx="{SMALL[0]}" cy="{SMALL[1]}" rx="{SMALL[2]}" ry="{SMALL[3]}"/>'
         f'<ellipse cx="{BIG[0]}" cy="{BIG[1]}" rx="{BIG[2]}" ry="{BIG[3]}"/></clipPath>'
         f'<clipPath id="wallpool"><ellipse cx="{WALLPOOL[0]}" cy="{WALLPOOL[1]}" rx="{WALLPOOL[2]:.1f}" ry="{WALLPOOL[3]}"/></clipPath>'
         f'<clipPath id="wall"><rect x="0" y="0" width="{W}" height="{GY}"/></clipPath>'
         f'<clipPath id="ground"><rect x="0" y="{GY}" width="{W}" height="{H - GY}"/></clipPath>'
         '</defs>')


def scene(lit):
    """The courtyard without people, in night colours or in lamplight."""
    st = INK if lit else tint(INK, .55)
    C = (lambda day, night: day if lit else night)
    out = []
    out.append(rect(0, GY, W, H - GY, C(tint(SAFF, .42), tint(INK, .9)), stroke='none', sw=0))
    # mud wall with an uneven top, and the wooden door
    out.append(path(f'M0,{GY} L0,352 Q120,340 220,350 Q360,338 480,348 Q620,336 800,350 L800,{GY} Z',
                    fill=C(tint(TERRA, .3), tint(INK, .8)), stroke=st, sw=2.5))
    for (x, y) in [(90, 420), (300, 470), (420, 400), (700, 450), (150, 520)]:
        out.append(path(f'M{x},{y} q12,-4 24,0', stroke=C(tint(TERRA, .5), tint(INK, .7)), sw=2))
    out.append(rect(560, 412, 92, GY - 412, C(tint(TERRA, .5), tint(INK, .72)), stroke=st, sw=2.5))
    for x in (583, 606, 629):
        out.append(line(x, 416, x, GY - 4, stroke=C(tint(TERRA, .65), tint(INK, .62)), sw=2))
    out.append(circle(640, 500, 4, C(INK, tint(INK, .5)), stroke='none', sw=0))
    # charpai near the wall, left
    out.append(poly([(36, 652), (252, 652), (282, 616), (68, 616)], C(PAPER, tint(INK, .75)), stroke=st, sw=2.5))
    for i in range(1, 9):
        t = i / 9
        out.append(line(36 + 216 * t, 652, 68 + 214 * t, 616, stroke=C(tint(TERRA, .4), tint(INK, .65)), sw=1.4))
    for i in range(1, 4):
        t = i / 4
        out.append(line(36 + 32 * t, 652 - 36 * t, 252 + 30 * t, 652 - 36 * t, stroke=C(tint(TERRA, .4), tint(INK, .65)), sw=1.4))
    out.append(poly([(36, 652), (252, 652), (282, 616), (68, 616)], 'none', stroke=C(tint(TERRA, .55), tint(INK, .7)), sw=6))
    for (x, y) in [(40, 652), (248, 652), (278, 618)]:
        out.append(rect(x - 4, y, 8, 26, C(tint(TERRA, .55), tint(INK, .7)), stroke=st, sw=1.6))
    # hand pump
    pc = C(tint(INK, .45), tint(INK, .75))
    out.append(rect(380, 640, 40, 12, pc, stroke=st, sw=2))
    out.append(rect(393, 566, 14, 76, pc, stroke=st, sw=2))
    out.append(path('M407,592 L432,594 L432,602 L407,602 Z', fill=pc, stroke=st, sw=2))
    out.append(rect(388, 556, 24, 12, pc, stroke=st, sw=2, rx=3))
    out.append(path('M396,560 L346,532', stroke=st, sw=6))
    out.append(path('M396,560 L346,532', stroke=pc, sw=3))
    # trough and the buffalo dozing beside it, at the edge of the light
    out.append(f'<ellipse cx="748" cy="706" rx="92" ry="13" fill="{C(tint(INK, .3), INK)}"/>')   # its shadow
    out.append(poly([(600, 676), (662, 676), (656, 708), (606, 708)], C(tint(TERRA, .45), tint(INK, .72)), stroke=st, sw=2.2))
    bc = C(tint(INK, .55), tint(INK, .95))
    out.append(f'<ellipse cx="744" cy="664" rx="74" ry="38" fill="{bc}" stroke="{st}" stroke-width="2.5"/>')
    out.append(path('M700,694 q-8,8 6,10 l30,0 M770,698 q14,6 30,2', stroke=st, sw=2.4, fill='none'))
    out.append(path('M688,650 Q660,644 652,664 Q648,690 664,694 Q690,698 700,676 Z', fill=bc, stroke=st, sw=2.5))
    out.append(path('M672,650 Q650,632 664,618 M690,648 Q700,626 718,630', stroke=C(PAPER, tint(INK, .5)), sw=4))
    out.append(path('M662,668 q5,3 10,0', stroke=C(PAPER, tint(INK, .5)), sw=1.8))                  # eye closed, dozing
    out.append(path('M816,658 q12,10 6,30', stroke=st, sw=2.2))                                        # tail
    return ''.join(out)


# sky with a few small stars (tiny dots, nothing like a sun)
o.append(rect(0, 0, W, GY, INK, stroke='none', sw=0))
for (x, y, r) in [(80, 60, 1.6), (210, 140, 1.2), (330, 70, 1.4), (520, 120, 1.2), (640, 50, 1.6), (740, 180, 1.2), (420, 230, 1.1), (110, 260, 1.2)]:
    o.append(circle(x, y, r, tint(INK, .35), stroke='none', sw=0))

o.append(scene(False))
# the lit copy, only inside the pools of light
o.append(f'<g clip-path="url(#ground)"><g clip-path="url(#pools)">{scene(True)}</g></g>')
o.append(f'<g clip-path="url(#wall)"><g clip-path="url(#wallpool)">{scene(True)}</g></g>')
# crisp rims where the light meets the dark
RIM = tint(SAFF, .75)
o.append(f'<g clip-path="url(#ground)">'
         f'<ellipse cx="{BIG[0]}" cy="{BIG[1]}" rx="{BIG[2]}" ry="{BIG[3]}" fill="none" stroke="{RIM}" stroke-width="3"/>'
         f'<ellipse cx="{SMALL[0]}" cy="{SMALL[1]}" rx="{SMALL[2]}" ry="{SMALL[3]}" fill="none" stroke="{RIM}" stroke-width="3"/></g>')
o.append(f'<g clip-path="url(#wall)"><ellipse cx="{WALLPOOL[0]}" cy="{WALLPOOL[1]}" rx="{WALLPOOL[2]:.1f}" ry="{WALLPOOL[3]}" '
         f'fill="none" stroke="{RIM}" stroke-width="3"/></g>')

# ---- the woman on a low stool, the diya at her feet --------------------------------
SHAWL = tint(TERRA, .4)
wx, wy = 150, 790
o.append(rect(124, 884, 56, 12, tint(TERRA, .45), sw=2.2))
o.append(line(130, 896, 128, 920, sw=3))
o.append(line(174, 896, 176, 920, sw=3))
o.append(limbq(f'M{wx - 6},880 Q{wx + 40},872 {wx + 52},890 L{wx + 50},922', PAPER, 18))
o.append(f'<ellipse cx="{wx + 54}" cy="926" rx="12" ry="5" fill="{INK}" stroke="{INK}" stroke-width="2"/>')
o.append(kameez(wx, 812, 62, 74, 888, PAPER, sw=2.6))
# the shawl over head and shoulders, face open
o.append(path(f'M{wx - 36},{820} Q{wx - 44},{860} {wx - 34},{892} L{wx + 34},{892} Q{wx + 44},{860} {wx + 36},{820} '
              f'Q{wx},{804} {wx - 36},{820} Z', fill=SHAWL, sw=2.6))
o.append(limbq(f'M{wx + 26},834 Q{wx + 40},862 {wx + 20},876', SHAWL, 14))
o.append(hand(wx + 16, 878, 7))
o.append(head(wx, wy, 24, SKIN, hair='none', expr='smile', look=(-1, -.4), cover=SHAWL))
# the diya: an open clay saucer with one small flame
dx, dy = 236, 922
o.append(circle(dx + 6, dy - 12, 14, tint(SAFF, .55), stroke='none', sw=0))
o.append(path(f'M{dx - 16},{dy - 6} Q{dx - 14},{dy + 6} {dx},{dy + 6} Q{dx + 14},{dy + 6} {dx + 20},{dy - 8} '
              f'Q{dx + 8},{dy - 3} {dx},{dy - 4} Q{dx - 8},{dy - 4} {dx - 16},{dy - 6} Z', fill=tint(TERRA, .6), sw=2.2))
o.append(path(f'M{dx + 7},{dy - 8} q5,-8 0,-16 q-5,8 0,16 Z', fill=SAFF, sw=1.4))

# ---- the boy lifting the lantern high on a bamboo pole --------------------------------
bx = 470
o.append(shalwar(bx, 818, 932, 52, PAPER))
o.append(kameez(bx, 718, 70, 80, 830, tint(SAFF, .3), sw=2.6))
LX, LY = 596, 452                        # lantern centre
P0, P1 = (530, 800), (LX, LY - 52)       # pole, bottom to top
o.append(line(*P0, *P1, stroke=INK, sw=8))
o.append(line(*P0, *P1, stroke=tint(SAFF, .5), sw=4))
o.append(path(f'M{P1[0]},{P1[1]} q8,-4 6,8 L{LX},{LY - 40}', stroke=INK, sw=2.4))
pt = lambda t: (P0[0] + (P1[0] - P0[0]) * t, P0[1] + (P1[1] - P0[1]) * t)
h1, h2 = pt(.2), pt(.4)
o.append(limbq(f'M{bx + 22},730 Q{bx + 40},{(730 + h1[1]) / 2} {h1[0]:.1f},{h1[1]:.1f}', tint(SAFF, .3), 14))
o.append(limbq(f'M{bx + 26},726 Q{bx + 46},{(726 + h2[1]) / 2 + 10} {h2[0]:.1f},{h2[1]:.1f}', tint(SAFF, .3), 14))
o.append(hand(*h1, 7.5))
o.append(hand(*h2, 7.5))
o.append(head(bx, 692, 24, SKIN2, hair='short', expr='smile', look=(1, -.6)))
# the lantern, as the 1.6 icon, larger, with its glow
o.append(f'<defs><radialGradient id="glow"><stop offset="0" stop-color="{tint(SAFF, .6)}" stop-opacity="1"/>'
         f'<stop offset=".45" stop-color="{tint(SAFF, .45)}" stop-opacity=".55"/>'
         f'<stop offset="1" stop-color="{tint(SAFF, .42)}" stop-opacity="0"/></radialGradient></defs>')
o.append(f'<ellipse cx="{LX}" cy="{LY + 30}" rx="120" ry="150" fill="url(#glow)"/>')
o.append(lantern_icon(LX, LY, 2.7))

open(OUT + '/4.4-circle-and-edge.svg', 'w').write(svg(W, H, ''.join(o)))
print('ok')
