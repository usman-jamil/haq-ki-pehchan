"""Chapter 3 illustration sketches: shared drawing helpers.

Briefs: notes/prompts/ch3-claude-design.md. Run any of clock_tower.py,
rooftops.py, teachers_slip.py, figures.py from this folder; each writes SVG
to en/illustrations/ch3/. Palette: ink, green, terracotta, saffron on paper,
plus tints (mixes with paper).
"""
import os
import math

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'en', 'illustrations', 'ch3')

INK = '#1E2A44'
GREEN = '#1F6B4A'
TERRA = '#B4462B'
SAFF = '#E2A01B'
PAPER = '#FBF6EC'


def _rgb(h):
    h = h.lstrip('#')
    return [int(h[i:i + 2], 16) for i in (0, 2, 4)]


def _hex(c):
    return '#%02X%02X%02X' % tuple(max(0, min(255, round(v))) for v in c)


def tint(col, t):
    """col at strength t over paper (t=1 is the full colour)."""
    a, p = _rgb(col), _rgb(PAPER)
    return _hex([p[i] + (a[i] - p[i]) * t for i in range(3)])


def blend(*pairs):
    """weighted mix of colours, e.g. blend((TERRA,.4),(SAFF,.2),(PAPER,.4))."""
    tot = sum(w for _, w in pairs)
    c = [0, 0, 0]
    for col, w in pairs:
        r = _rgb(col)
        for i in range(3):
            c[i] += r[i] * w / tot
    return _hex(c)


# Named tints used across the scenes
INK05, INK10, INK20, INK35, INK55, INK75 = (tint(INK, t) for t in (.05, .10, .20, .35, .55, .75))
SAFF15, SAFF30, SAFF55 = (tint(SAFF, t) for t in (.15, .30, .55))
TERRA15, TERRA25, TERRA45 = (tint(TERRA, t) for t in (.15, .25, .45))
GREEN15, GREEN25 = (tint(GREEN, t) for t in (.15, .25))
SKIN = blend((TERRA, .42), (SAFF, .18), (INK, .06), (PAPER, .34))
SKIN2 = blend((TERRA, .5), (SAFF, .14), (INK, .12), (PAPER, .24))
WOOD = blend((TERRA, .35), (SAFF, .25), (INK, .15), (PAPER, .25))
WOOD_D = blend((TERRA, .35), (SAFF, .15), (INK, .35), (PAPER, .15))
STONE = blend((TERRA, .16), (SAFF, .14), (INK, .06), (PAPER, .64))
STONE_D = blend((TERRA, .26), (SAFF, .16), (INK, .14), (PAPER, .44))

SW = 3  # main outline width


def svg(w, h, body, bg=PAPER):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" '
            f'width="{w}" height="{h}" stroke-linejoin="round" stroke-linecap="round">'
            f'<rect width="{w}" height="{h}" fill="{bg}"/>{body}</svg>')


def poly(pts, fill, stroke=INK, sw=SW, extra=''):
    d = 'M' + ' L'.join(f'{x:.1f},{y:.1f}' for x, y in pts) + ' Z'
    return f'<path d="{d}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}" {extra}/>'


def path(d, fill='none', stroke=INK, sw=SW, extra=''):
    return f'<path d="{d}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}" {extra}/>'


def line(x1, y1, x2, y2, stroke=INK, sw=SW, extra=''):
    return f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{stroke}" stroke-width="{sw}" {extra}/>'


def circle(cx, cy, r, fill, stroke=INK, sw=SW, extra=''):
    return f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r:.1f}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}" {extra}/>'


def rect(x, y, w, h, fill, stroke=INK, sw=SW, rx=0, extra=''):
    return (f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{rx}" '
            f'fill="{fill}" stroke="{stroke}" stroke-width="{sw}" {extra}/>')


def limb(pts, fill, width, sw=SW):
    """An outlined limb (sleeve, leg) along a polyline: ink stroke under a fill stroke."""
    d = 'M' + ' L'.join(f'{x:.1f},{y:.1f}' for x, y in pts)
    return (path(d, stroke=INK, sw=width + 2 * sw) +
            path(d, stroke=fill, sw=width))


def limbq(d, fill, width, sw=SW):
    return path(d, stroke=INK, sw=width + 2 * sw) + path(d, stroke=fill, sw=width)


def hand(x, y, r, skin=SKIN, sw=SW):
    return circle(x, y, r, skin, sw=sw * .8)


def head(cx, cy, r, skin=SKIN, hair='short', expr='smile', look=(0, 0),
         hair_col=INK, sw=SW, cover=None):
    """A simple face. hair: short, bald, grey, braid, cap (kufi), jinnah,
    none. cover: colour of a dupatta/chador drawn round the face."""
    lx, ly = look
    out = []
    if cover:
        # cloth round the head, face open
        out.append(path(f'M{cx - r * 1.32:.1f},{cy + r * 1.25:.1f} '
                        f'C{cx - r * 1.45:.1f},{cy - r * .4:.1f} {cx - r * 1.05:.1f},{cy - r * 1.55:.1f} {cx:.1f},{cy - r * 1.55:.1f} '
                        f'C{cx + r * 1.05:.1f},{cy - r * 1.55:.1f} {cx + r * 1.45:.1f},{cy - r * .4:.1f} {cx + r * 1.32:.1f},{cy + r * 1.25:.1f} Z',
                        fill=cover, sw=sw))
    if hair == 'braid' and not cover:
        out.append(path(f'M{cx + r * .7:.1f},{cy - r * .2:.1f} Q{cx + r * 1.25:.1f},{cy + r * .6:.1f} {cx + r * .95:.1f},{cy + r * 1.6:.1f}',
                        stroke=hair_col, sw=r * .32))
    out.append(circle(cx, cy, r, skin, sw=sw))
    # hair
    if hair in ('short', 'braid', 'grey') and not cover:
        hc = INK35 if hair == 'grey' else hair_col
        out.append(path(f'M{cx - r * .98:.1f},{cy - r * .02:.1f} A{r},{r} 0 0 1 {cx + r * .98:.1f},{cy - r * .02:.1f} '
                        f'Q{cx + r * .55:.1f},{cy - r * .62:.1f} {cx:.1f},{cy - r * .6:.1f} Q{cx - r * .55:.1f},{cy - r * .62:.1f} {cx - r * .98:.1f},{cy - r * .02:.1f} Z',
                        fill=hc, sw=sw))
        if hair == 'braid':
            out.append(line(cx, cy - r, cx, cy - r * .62, stroke=tint(SKIN, .7), sw=r * .08))
    elif hair == 'cap' and not cover:
        out.append(path(f'M{cx - r * .97:.1f},{cy - r * .28:.1f} A{r},{r} 0 0 1 {cx + r * .97:.1f},{cy - r * .28:.1f} Z',
                        fill=PAPER, sw=sw))
        out.append(path(f'M{cx - r * .8:.1f},{cy - r * .55:.1f} Q{cx:.1f},{cy - r * .75:.1f} {cx + r * .8:.1f},{cy - r * .55:.1f}',
                        stroke=INK35, sw=sw * .6, extra='stroke-dasharray="2 3"'))
    elif hair == 'jinnah' and not cover:
        out.append(path(f'M{cx - r * .98:.1f},{cy - r * .05:.1f} Q{cx:.1f},{cy - r * .5:.1f} {cx + r * .98:.1f},{cy - r * .05:.1f}',
                        fill=INK, sw=sw))
        out.append(poly([(cx - r * .9, cy - r * .35), (cx + r * .9, cy - r * .35),
                         (cx + r * .78, cy - r * 1.08), (cx - r * .78, cy - r * 1.08)], INK75, sw=sw))
        for i in range(5):
            yy = cy - r * .5 - i * r * .13
            out.append(path(f'M{cx - r * .7:.1f},{yy:.1f} q{r * .18:.1f},{-r * .06:.1f} {r * .35:.1f},0 t{r * .35:.1f},0 t{r * .35:.1f},0 t{r * .35:.1f},0',
                            stroke=INK, sw=sw * .45))
    # eyes
    ex = r * .36
    ey = cy - r * .02 + ly * r * .12
    for s in (-1, 1):
        out.append(circle(cx + s * ex + lx * r * .16, ey, max(1.4, r * .095), INK, stroke='none', sw=0))
    # mouth
    mx = cx + lx * r * .12
    my = cy + r * .42 + ly * r * .06
    if expr == 'smile':
        out.append(path(f'M{mx - r * .25:.1f},{my - r * .04:.1f} Q{mx:.1f},{my + r * .2:.1f} {mx + r * .25:.1f},{my - r * .04:.1f}', sw=sw * .7))
    elif expr == 'o':
        out.append(f'<ellipse cx="{mx:.1f}" cy="{my + r * .04:.1f}" rx="{r * .09:.1f}" ry="{r * .13:.1f}" fill="{INK}"/>')
    elif expr == 'flat':
        out.append(line(mx - r * .18, my + r * .05, mx + r * .18, my + r * .05, sw=sw * .7))
    elif expr == 'think':
        out.append(path(f'M{mx - r * .2:.1f},{my + r * .1:.1f} Q{mx:.1f},{my - r * .02:.1f} {mx + r * .22:.1f},{my + r * .06:.1f}', sw=sw * .7))
    elif expr == 'knowing':
        out.append(path(f'M{mx - r * .26:.1f},{my:.1f} Q{mx + r * .02:.1f},{my + r * .16:.1f} {mx + r * .28:.1f},{my - r * .1:.1f}', sw=sw * .7))
    return ''.join(out)


def beard(cx, cy, r, col=INK35, sw=SW):
    return path(f'M{cx - r * .82:.1f},{cy + r * .2:.1f} Q{cx - r * .7:.1f},{cy + r * 1.25:.1f} {cx:.1f},{cy + r * 1.3:.1f} '
                f'Q{cx + r * .7:.1f},{cy + r * 1.25:.1f} {cx + r * .82:.1f},{cy + r * .2:.1f} '
                f'Q{cx:.1f},{cy + r * .85:.1f} {cx - r * .82:.1f},{cy + r * .2:.1f} Z', fill=col, sw=sw * .8)


def kameez(cx, ytop, wsh, whem, yhem, fill, sw=SW, neck=True, skin=SKIN):
    d = (f'M{cx - wsh / 2:.1f},{ytop + 14:.1f} Q{cx - wsh / 2:.1f},{ytop:.1f} {cx - wsh / 2 + 14:.1f},{ytop:.1f} '
         f'L{cx + wsh / 2 - 14:.1f},{ytop:.1f} Q{cx + wsh / 2:.1f},{ytop:.1f} {cx + wsh / 2:.1f},{ytop + 14:.1f} '
         f'L{cx + whem / 2:.1f},{yhem:.1f} L{cx - whem / 2:.1f},{yhem:.1f} Z')
    out = path(d, fill=fill, sw=sw)
    if neck:
        out += path(f'M{cx - wsh * .12:.1f},{ytop:.1f} L{cx:.1f},{ytop + wsh * .22:.1f} L{cx + wsh * .12:.1f},{ytop:.1f}',
                    fill=skin, sw=sw * .8)
    return out


def shalwar(cx, ytop, ybot, w, fill, sw=SW, feet=INK):
    out = ''
    for s in (-1, 1):
        x0 = cx + s * w * .26
        out += poly([(x0 - w * .25, ytop), (x0 + w * .25, ytop), (x0 + s * w * .02 + w * .13, ybot - 8),
                     (x0 + s * w * .02 - w * .13, ybot - 8)], fill, sw=sw)
        fx = x0 + s * w * .02 + s * 3
        out += f'<ellipse cx="{fx:.1f}" cy="{ybot - 5:.1f}" rx="{w * .17:.1f}" ry="6.5" fill="{feet}" stroke="{INK}" stroke-width="{sw * .7}"/>'
    return out


def tick_icon(x, y, s=1, col=GREEN):
    """The booklet's tick, as in 1.6/2.6."""
    return path(f'M{x - 10 * s:.1f},{y:.1f} l{8 * s:.1f},{9 * s:.1f} l{15 * s:.1f},{-18 * s:.1f}', stroke=col, sw=6 * s)


def sun_icon(x, y, s=1):
    out = ''
    for a in (-150, -120, -90, -60, -30):
        ra = math.radians(a)
        out += line(x + math.cos(ra) * 24 * s, y + math.sin(ra) * 24 * s, x + math.cos(ra) * 31 * s, y + math.sin(ra) * 31 * s,
                    stroke=SAFF, sw=3 * s)
    out += circle(x, y, 15 * s, SAFF, sw=1.8 * s)
    return out


def lantern_icon(x, y, s=1):
    """Lantern as in 1.6/2.6: ink handle, terracotta caps, pale glass, saffron flame."""
    out = path(f'M{x - 6 * s:.1f},{y - 15 * s:.1f} a{6 * s:.1f},{6 * s:.1f} 0 0 1 {12 * s:.1f},0', sw=2 * s)
    out += rect(x - 9 * s, y - 15 * s, 18 * s, 5 * s, TERRA, sw=1.6 * s, rx=2 * s)
    out += rect(x - 7 * s, y - 10 * s, 14 * s, 18 * s, SAFF30, sw=1.6 * s, rx=2 * s)
    out += path(f'M{x:.1f},{y - 5 * s:.1f} q{4 * s:.1f},{5 * s:.1f} 0,{9 * s:.1f} q{-4 * s:.1f},{-4 * s:.1f} 0,{-9 * s:.1f} Z', fill=SAFF, stroke=TERRA, sw=.8 * s)
    out += rect(x - 9 * s, y + 8 * s, 18 * s, 5 * s, TERRA, sw=1.6 * s, rx=2 * s)
    return out


def clock_face(cx, cy, r, h=12, m=5, fill=PAPER, sw=SW, ticks=12):
    out = circle(cx, cy, r, fill, sw=sw * 1.2)
    for i in range(ticks):
        a = math.radians(i * 360 / ticks - 90)
        l = r * (.16 if i % 3 == 0 else .1)
        out += line(cx + math.cos(a) * (r * .86 - l), cy + math.sin(a) * (r * .86 - l),
                    cx + math.cos(a) * r * .86, cy + math.sin(a) * r * .86, sw=sw * (1 if i % 3 == 0 else .7))
    ah = math.radians((h % 12 + m / 60) * 30 - 90)
    am = math.radians(m * 6 - 90)
    out += line(cx, cy, cx + math.cos(ah) * r * .48, cy + math.sin(ah) * r * .48, sw=sw * 1.3)
    out += line(cx, cy, cx + math.cos(am) * r * .72, cy + math.sin(am) * r * .72, sw=sw * .9)
    out += circle(cx, cy, max(2, r * .06), INK, stroke='none', sw=0)
    return out
