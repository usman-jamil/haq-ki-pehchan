"""The booklet's front cover.

Round 5: K2 as it is seen from Concordia, at first light, made as a fine
mosaic. The tesserae are small and follow the light and the rock, so the
mountain reads as real and the mosaic stays in the background. A lone
explorer, very small and drawn as a real person, not a cartoon, stands on a
boulder at Concordia and looks up at it. Title and subtitle at the top; at the
foot, in Urdu, a two-sentence note: the words were written by AI, the thinking
behind them is the author's. No buildings, no religious symbols.

The scene is computed, not drawn by hand: each layer (sky, K2, the flanking
peaks, the glacier, the moraine) has a colour function, and the layer is cut
into small jittered triangles, each filled with the colour at its centre.
"""
import math
import random
from lib import *

W, H = 800, 1132                     # A5 proportion
NB = 1030                            # top of the note band
o = []
rnd = random.Random(11)
TITLE = 'کیا حق کی پہچان ثبوت کی محتاج ہے؟'
SUB1 = 'ریاضی اور جدید تحقیق کی روشنی میں'
URDU = "font-family=\"'Noto Nastaliq Urdu', 'Jameel Noori Nastaleeq', serif\""


# ---- colour and noise helpers ----------------------------------------------------------------------------
def rgb(c):
    c = c.lstrip('#')
    return [int(c[i:i + 2], 16) for i in (0, 2, 4)]


def hexc(v):
    return '#%02X%02X%02X' % tuple(max(0, min(255, round(x))) for x in v)


def mix(a, b, t):
    t = max(0., min(1., t))
    a, b = rgb(a), rgb(b)
    return hexc([a[i] + (b[i] - a[i]) * t for i in range(3)])


def shade(c, f):
    """darken (f < 1) or lighten (f > 1) a colour a little, for grout and jitter"""
    v = rgb(c)
    return hexc([x * f for x in v]) if f < 1 else hexc([x + (255 - x) * (f - 1) for x in v])


def smooth(e0, e1, x):
    t = max(0., min(1., (x - e0) / (e1 - e0)))
    return t * t * (3 - 2 * t)


def _h(ix, iy, seed):
    n = (ix * 374761393 + iy * 668265263 + seed * 982451653) & 0xFFFFFFFF
    n = ((n ^ (n >> 13)) * 1274126177) & 0xFFFFFFFF
    return (n & 0xFFFF) / 65535.


def vnoise(x, y, seed=0):
    ix, iy = math.floor(x), math.floor(y)
    fx, fy = x - ix, y - iy
    fx, fy = fx * fx * (3 - 2 * fx), fy * fy * (3 - 2 * fy)
    a, b = _h(ix, iy, seed), _h(ix + 1, iy, seed)
    c, d = _h(ix, iy + 1, seed), _h(ix + 1, iy + 1, seed)
    return a + (b - a) * fx + (c - a) * fy + (a - b - c + d) * fx * fy


def fbm(x, y, oct=4, seed=0):
    s, amp, f, tot = 0., 1., 1., 0.
    for k in range(oct):
        s += amp * vnoise(x * f, y * f, seed + k)
        tot += amp
        amp *= .5
        f *= 2.03
    return s / tot


def inside(pt, poly):
    x, y = pt
    c = False
    for i in range(len(poly)):
        x1, y1 = poly[i]
        x2, y2 = poly[i - 1]
        if (y1 > y) != (y2 > y) and x < (x2 - x1) * (y - y1) / (y2 - y1) + x1:
            c = not c
    return c


def seg_dist(p, a, b):
    """distance from p to segment ab"""
    ax, ay = a
    bx, by = b
    dx, dy = bx - ax, by - ay
    L = dx * dx + dy * dy
    t = max(0., min(1., ((p[0] - ax) * dx + (p[1] - ay) * dy) / L)) if L else 0.
    return math.hypot(p[0] - ax - t * dx, p[1] - ay - t * dy)


DEFS = []
clip_n = [0]


def mosaic(poly, step, colour, grout=.9, jitter=.38, seed=1, var=.035):
    """cut the polygon's bounding box into jittered triangles, colour each at its centre, clip to the polygon"""
    r = random.Random(seed)
    xs = [p[0] for p in poly]
    ys = [p[1] for p in poly]
    x0, x1, y0, y1 = min(xs) - step, max(xs) + step, min(ys) - step, max(ys) + step
    nx, ny = int((x1 - x0) / step) + 2, int((y1 - y0) / step) + 2
    V = [[(x0 + i * step + (r.uniform(-jitter, jitter) * step if 0 < i < nx - 1 else 0),
           y0 + j * step + (r.uniform(-jitter, jitter) * step if 0 < j < ny - 1 else 0))
          for i in range(nx)] for j in range(ny)]
    out = []
    for j in range(ny - 1):
        for i in range(nx - 1):
            a, b, c, d = V[j][i], V[j][i + 1], V[j + 1][i + 1], V[j + 1][i]
            tris = [(a, b, c), (a, c, d)] if (i + j) % 2 else [(a, b, d), (b, c, d)]
            for t in tris:
                cx, cy = sum(p[0] for p in t) / 3, sum(p[1] for p in t) / 3
                if not (inside((cx, cy), poly) or any(inside(p, poly) for p in t)):
                    continue
                col = colour(cx, cy)
                col = shade(col, 1 + r.uniform(0, var)) if r.random() < .5 else shade(col, 1 - r.uniform(0, var))
                d_ = 'M' + ' L'.join(f'{p[0]:.1f},{p[1]:.1f}' for p in t) + 'Z'
                out.append(f'<path d="{d_}" fill="{col}" stroke="{shade(col, grout)}" stroke-width=".55"/>')
    clip_n[0] += 1
    cid = f'cl{clip_n[0]}'
    DEFS.append(f'<clipPath id="{cid}"><path d="M' + ' L'.join(f'{x:.1f},{y:.1f}' for x, y in poly) + 'Z"/></clipPath>')
    return f'<g clip-path="url(#{cid})">' + ''.join(out) + '</g>'


# ---- palette for the scene: tints of the four colours only --------------------------------------------------
SNOW_SUN = tint(SAFF, .1)          # snow in the first sun: warm cream
SNOW_GLOW = tint(TERRA, .32)       # alpenglow on the snow
SNOW_SH = tint(INK, .34)           # snow in blue shadow
SNOW_DEEP = tint(INK, .5)
ROCK_SUN = tint(TERRA, .72)
ROCK_SH = tint(INK, .74)
ICE = tint(INK, .3)


# ---- the sky -------------------------------------------------------------------------------------------------
def sky(x, y):
    t = max(0., y / 760)
    c = mix(INK, tint(INK, .62), t ** 1.6)
    return mix(c, tint(TERRA, .42), smooth(.62, 1.05, t) * .55)   # a warm band low in the sky, first light


o.append(mosaic([(0, 0), (W, 0), (W, 800), (0, 800)], 20, sky, grout=.97, seed=2, var=.012))
for _ in range(420):                       # stars, fading out towards the warm horizon
    x, y = rnd.uniform(0, W), rnd.uniform(0, 620)
    if rnd.random() < y / 620:
        continue
    r = rnd.choice([.5, .6, .8, 1, 1.2])
    o.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{PAPER}" opacity="{(.25 + .6 * rnd.random()) * (1 - y / 700):.2f}"/>')

# ---- K2 from Concordia --------------------------------------------------------------------------------------
# The south face, seen up the Godwin-Austen glacier: a great, nearly symmetrical pyramid. The left skyline is
# the long west and south-west ridges; the right skyline is the Abruzzi spur with its shoulder, a gentle hump
# below the summit. Ridges on the face are modelled as ribs standing out towards the viewer; the gullies
# between them fall back. The sun comes from the right (east) and lights only the upper mountain.
K2 = [(-20, 900), (60, 812), (130, 744), (180, 694), (214, 652), (236, 628), (252, 600), (270, 580), (286, 552),
      (300, 534), (322, 500), (340, 470), (356, 446), (372, 420), (386, 398), (400, 378), (414, 364), (426, 354),
      (436, 343), (446, 352), (456, 360), (468, 372), (480, 392), (492, 412), (502, 428), (514, 440), (530, 448),
      (548, 454), (562, 460), (576, 474), (590, 494), (608, 520), (628, 548), (652, 580), (680, 620), (720, 676),
      (780, 760), (820, 820), (820, 900)]
SUM = (436, 343)
RIBS = [  # (polyline, how far the rib stands out)
    ([SUM, (400, 378), (356, 446), (300, 534), (236, 628), (130, 744)], 26),             # west / south-west skyline
    ([SUM, (424, 380), (410, 430), (392, 500), (372, 580), (350, 660), (330, 740)], 22),  # south-southwest rib
    ([(440, 362), (446, 420), (452, 480), (446, 560), (452, 640), (448, 740)], 24),       # the central rib
    ([(470, 380), (488, 440), (506, 500), (520, 570), (536, 650), (548, 740)], 18),       # the rib below the shoulder
    ([SUM, (468, 372), (502, 428), (548, 454), (576, 474), (628, 548), (720, 676)], 26),  # the Abruzzi spur
    ([(392, 500), (360, 540), (318, 600), (280, 660)], 14),                               # spurs off the main ribs
    ([(410, 430), (428, 470), (420, 540), (414, 600)], 12),
    ([(452, 480), (478, 520), (490, 590), (500, 660)], 12),
    ([(576, 474), (580, 540), (592, 610), (604, 690)], 14),
    ([(300, 534), (300, 600), (290, 680)], 12),
]
SEGS = [(a, b, h) for pts, h in RIBS for a, b in zip(pts, pts[1:])]


def relief(x, y):
    """how far the face stands out towards the viewer at (x, y)"""
    best = -40.
    for a, b, h in SEGS:
        best = max(best, h - .95 * seg_dist((x, y), a, b))
    return best + 8 * fbm(x / 30, y / 30, 4, 3) + 2.5 * fbm(x / 8, y / 40, 2, 9)    # buttresses, and flutings down the snow


def rib_dist(x, y):
    return min(seg_dist((x, y), a, b) for a, b, h in SEGS)


def k2(x, y):
    e = 1.2
    gx = (relief(x + e, y) - relief(x - e, y)) / (2 * e)
    gy = (relief(x, y + e) - relief(x, y - e)) / (2 * e)
    n = (-gx, gy, 1.)                                      # normal; world y is up, screen y is down
    ln = math.sqrt(sum(v * v for v in n))
    L = (.78, .32, .54)
    lam = max(0., sum(n[i] * L[i] for i in range(3)) / ln)
    steep = math.hypot(gx, gy)
    sun = 1 - smooth(470, 560, y + .32 * (x - 434))         # the sun line, lower on the right
    rock = (1 - smooth(1, 5, rib_dist(x, y) + 7 * (fbm(x / 10, y / 22, 3, 21) - .5))) * smooth(.3, .55, fbm(x / 20, y / 12, 2, 23))   # broken rock on the ribs
    rock = max(rock, smooth(.75, 1.1, steep) * .7)
    rock *= smooth(372, 400, y)                             # the summit snowfield stays white
    band = smooth(.6, .75, fbm(x / 60, y / 9, 3, 31)) * smooth(400, 430, y) * (1 - smooth(520, 560, y))
    rock = max(rock, band * .8)                             # rock bands across the upper face
    lit = lam * sun
    snow_lit = mix(SNOW_GLOW, SNOW_SUN, smooth(.55, .9, lam))
    snow = mix(mix(SNOW_DEEP, SNOW_SH, smooth(.2, .7, lam)), snow_lit, smooth(.25, .65, lit) * (.4 + .6 * sun))
    rk = mix(ROCK_SH, ROCK_SUN, smooth(.3, .8, lit))
    c = mix(snow, rk, rock)
    return mix(c, tint(INK, .62), smooth(600, 800, y) * .45)  # the foot of the mountain, deep in shadow


# Round 7: K2 a little lower. The mountain is modelled at full height and squeezed towards its foot, so its
# shape, ridges and light all keep their proportions.
KB, KF = 790, .86                                          # the line it is squeezed towards, and by how much
K2_LOW = [(x, KB - (KB - y) * KF) for x, y in K2]
o.append(mosaic(K2_LOW, 6, lambda x, y: k2(x, KB - (KB - y) / KF), seed=4, var=.02))

def ridge(pts, seed, amp=12):
    """a jagged skyline through the given points, with rock teeth"""
    rr = random.Random(seed)
    out = []
    for (x1, y1), (x2, y2) in zip(pts, pts[1:]):
        n = max(1, int(math.hypot(x2 - x1, y2 - y1) / 16))
        for k in range(n):
            t = k / n
            out.append((x1 + (x2 - x1) * t + rr.uniform(-4, 4), y1 + (y2 - y1) * t + rr.uniform(-amp, amp * .4)))
    out.append(pts[-1])
    return out


# ---- the glacier, running from Concordia up to K2's foot, with dark medial moraines ---------------------
GL = [(-10, 1030), (-10, 990), (390, 826), (490, 826), (810, 968), (810, 1030)]
VX, VY = 440, 760


def glacier(x, y):
    u = (x - VX) / max(8., y - VY)                         # lane across the glacier, in perspective
    m = 0.
    for c0, w in ((-2.4, .16), (-1.5, .12), (-.8, .09), (-.2, .07), (.4, .08), (1.1, .1), (1.9, .14), (2.8, .16)):
        m = max(m, 1 - smooth(0, w, abs(u - c0 - .25 * math.sin((y - 800) / 60) + .14 * (fbm(y / 30, x / 60, 2, 61) - .5))))
    depth = 300 / max(6., y - VY)                          # rows of the ice surface crowd together with distance
    swell = smooth(.2, .9, .5 + .5 * math.sin(depth * 5 + 2.4 * fbm(x / 50, y / 20, 2, 73)))   # bands across the ice, closer together far off
    crev = smooth(.62, .8, fbm(u * 6, depth * 4, 3, 75))                        # crevasse fields, darker
    base = mix(tint(INK, .64), tint(INK, .88), .35 * fbm(x / 26, y / 5, 3, 71) + .45 * swell + .3 * (1 - smooth(850, 950, y)))   # dimmer far off
    base = mix(base, tint(INK, .9), crev * .7)
    rocky = mix(tint(INK, .92), tint(TERRA, .75), fbm(x / 8, y / 8, 2, 81) * .35)
    return mix(base, rocky, m * (.65 + .35 * fbm(x / 10, y / 10, 2, 91)))     # dark stripes of rock carried down the ice


o.append(mosaic(GL, 8, glacier, seed=7, var=.02))
# low moraine humps across the middle distance, hiding K2's foot and the far end of the glacier
MID = ([(150, 860)] + ridge([(150, 822), (200, 792), (244, 802), (288, 758), (334, 778), (374, 742), (412, 768), (444, 754),
                            (476, 780), (514, 746), (556, 770), (602, 762), (644, 792), (700, 832)], 43, amp=7)
       + [(700, 900), (560, 900), (494, 852), (446, 842), (404, 850), (330, 900), (150, 900)])   # the glacier comes out narrow between the humps
def mid(x, y):
    c = mix(tint(INK, .95), tint(INK, .78), smooth(.45, .75, fbm(x / 12, y / 8, 3, 111)))
    dust = smooth(.55, .7, fbm(x / 10, y / 6, 2, 113)) * (1 - smooth(745, 800, y))   # snow on the crests
    return mix(c, tint(INK, .5), dust * .7)


o.append(mosaic(MID, 7, mid, seed=9, var=.02))

# ---- the peaks that frame K2 from Concordia, still in shadow: the ridges of Angelus and Marble Peak on the
# ---- left, Broad Peak's western spur on the right
LEFT = [(-10, 1030)] + ridge([(-10, 606), (34, 578), (66, 604), (100, 590), (136, 630), (180, 664), (222, 706), (262, 738),
                              (300, 764), (336, 796), (372, 826), (398, 856), (330, 890), (200, 936), (60, 984), (-10, 1004)], 41) + [(-10, 1030)]
RIGHT = [(810, 1030)] + ridge([(810, 556), (774, 578), (748, 566), (716, 606), (682, 636), (644, 672), (604, 708),
                               (566, 744), (530, 780), (506, 820), (498, 856), (570, 890), (690, 934), (810, 976)], 42) + [(810, 1030)]



def side(x, y, sx):
    rl = 9 * fbm(x / 30, y / 30, 4, int(sx) + 50)
    g = (9 * fbm((x + 1.5) / 30, y / 30, 4, int(sx) + 50) - rl) / 1.5
    c = mix(tint(INK, 1.08), tint(INK, .86), smooth(-.3, .5, g * (-1 if sx > 400 else 1) + .1))
    snow = smooth(.62, .72, fbm(x / 18, y / 18, 3, 77)) * (1 - smooth(650, 740, y))
    return mix(c, tint(INK, .6), snow * .6)


o.append(mosaic(LEFT, 8, lambda x, y: side(x, y, 0), seed=5, var=.02))
o.append(mosaic(RIGHT, 8, lambda x, y: side(x, y, 800), seed=6, var=.02))

# ---- the moraine at Concordia in the foreground: rubble and boulders ------------------------------------------
FG = [(-10, 1030)] + ridge([(-10, 930), (80, 912), (180, 935), (300, 950), (420, 944), (520, 956), (566, 940), (592, 930), (616, 932), (650, 948), (700, 954),
                          (810, 936)], 44, amp=4) + [(810, 1030)]


def moraine(x, y):
    n = fbm(x / 14, y / 14, 3, 101)
    return mix(tint(INK, 1), mix(tint(INK, .85), tint(TERRA, .8), .3), smooth(.4, .85, n))


o.append(mosaic(FG, 10, moraine, seed=8, var=.02))

# ---- the explorer: very small, a real person seen from behind, on a boulder, looking up at K2 ----------------
EX, EY, ES = 600, 932, .45                                # feet position and scale (the figure is 100 units tall)
FIG = ('M47,4 C52,1 58,3 58,9 C59,13 57,16 55,18 L60,20 C64,21 66,24 66,28 L67,44 C67,47 65,49 62,49 '
       'L61,56 C61,58 60,60 59,61 L61,78 L63,97 L67,99 L58,100 L56,82 L53,64 L49,64 L47,82 L45,100 L37,100 '
       'L40,97 L41,78 L41,61 C39,59 38,57 38,55 L37,49 C34,48 33,46 33,44 L34,28 C34,24 36,21 40,20 L45,18 '
       'C43,16 42,13 42,9 C42,6 44,5 47,4 Z')
PACK = 'M37,22 C37,17 63,17 63,22 L64,48 C64,51 36,51 36,48 Z'
o.append(f'<g transform="translate({EX - 50 * ES},{EY - 100 * ES}) scale({ES})">'
         f'<path d="M66,38 L74,100" stroke="{INK}" stroke-width="2.6" fill="none"/>'
         f'<path d="M34,40 L28,100" stroke="{INK}" stroke-width="2.6" fill="none"/>'
         f'<path d="{FIG}" fill="{INK}"/>'
         f'<path d="{PACK}" fill="{tint(INK, .95)}"/>'
         f'<path d="M63,24 L64,46" stroke="{tint(TERRA, .55)}" stroke-width="2.2" fill="none" opacity=".8"/>'   # first light on the pack
         f'<path d="M57,8 C58,12 57,15 55,17" stroke="{tint(TERRA, .5)}" stroke-width="1.6" fill="none" opacity=".7"/>'
         '</g>')

# ---- title and subtitle -------------------------------------------------------------------------------------
o.append(f'<text x="{W / 2}" y="150" text-anchor="middle" direction="rtl" font-size="54" fill="{PAPER}" {URDU}>{TITLE}</text>')
o.append(line(330, 210, 470, 210, stroke=tint(SAFF, .7), sw=2.4))
o.append(f'<text x="{W / 2}" y="270" text-anchor="middle" direction="rtl" font-size="28" fill="{tint(SAFF, .22)}" {URDU}>{SUB1}</text>')

# ---- the note on who wrote the booklet ----------------------------------------------------------------------
NOTE = ['اس کتابچے کے الفاظ AI نے لکھے ہیں۔',
        'ان الفاظ کے پیچھے فکر محمد عثمان جمیل بھٹی کی ہے۔']
o.append(rect(0, NB, W, H - NB, INK, stroke='none', sw=0))
o.append(line(330, NB, 470, NB, stroke=tint(SAFF, .7), sw=2))
for k, t in enumerate(NOTE):
    o.append(f'<text x="{W / 2}" y="{NB + 40 + k * 38}" text-anchor="middle" direction="rtl" unicode-bidi="embed" '
             f'font-size="20" fill="{tint(SAFF, .18)}" {URDU}>{t}</text>')

o.insert(0, '<defs>' + ''.join(DEFS) + '</defs>' + rect(-5, -5, W + 10, H + 10, INK, stroke='none', sw=0))
open(OUT + '/cover.svg', 'w').write(svg(W, H, ''.join(o)))
print('ok')
