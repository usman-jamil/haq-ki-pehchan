"""Restyles of figures 3.3, 3.5 and 3.6 (structure and wording as in
en/figures/ch3-*.svg, drawn by tools/ch3_figures.py)."""
from lib import *

FONT = 'font-family="Noto Sans, Helvetica, Arial, sans-serif"'
NOTE = tint(INK, .78)


def text(x, y, s, size=15, col=INK, anchor='middle', bold=False):
    s = s.replace('&', '&amp;').replace('<', '&lt;')
    w = ' font-weight="700"' if bold else ''
    return f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" font-size="{size}"{w} fill="{col}" {FONT}>{s}</text>'


def fig_svg(w, h, body):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" '
            f'stroke-linejoin="round" stroke-linecap="round" {FONT}><rect width="{w}" height="{h}" fill="{PAPER}"/>{body}</svg>')


# ---- 3.3 the eight subsets ----------------------------------------------------
def bag(cx, top, members):
    """A drawstring cloth bag. Empty: slumped and flat."""
    fill = tint(INK, .1)
    out = ''
    if not members:
        b = top + 128
        body = (f'M{cx - 18},{top + 46} Q{cx - 60},{top + 66} {cx - 72},{b - 10} Q{cx - 74},{b} {cx - 60},{b} '
                f'L{cx + 60},{b} Q{cx + 74},{b} {cx + 72},{b - 10} Q{cx + 60},{top + 66} {cx + 18},{top + 46} Z')
        neck_y, frill_top = top + 46, top + 30
    else:
        b = top + 128
        bulge = 64 + 4 * len(members)
        body = (f'M{cx - 20},{top + 30} Q{cx - bulge},{top + 40} {cx - bulge + 2},{top + 86} '
                f'Q{cx - bulge + 4},{b} {cx},{b} Q{cx + bulge - 4},{b} {cx + bulge - 2},{top + 86} '
                f'Q{cx + bulge},{top + 40} {cx + 20},{top + 30} Z')
        neck_y, frill_top = top + 30, top + 12
    out += path(body, fill=fill, sw=2.2)
    # frill above the drawstring
    out += path(f'M{cx - 20},{neck_y} L{cx - 26},{frill_top} Q{cx - 13},{frill_top + 7} {cx},{frill_top} '
                f'Q{cx + 13},{frill_top + 7} {cx + 26},{frill_top} L{cx + 20},{neck_y} Z', fill=fill, sw=2.2)
    # the drawstring, tied
    out += path(f'M{cx - 22},{neck_y} Q{cx},{neck_y + 6} {cx + 22},{neck_y}', sw=2.4)
    out += path(f'M{cx + 6},{neck_y + 3} q8,10 4,22', sw=1.8)
    out += path(f'M{cx + 10},{neck_y + 2} q14,6 16,18', sw=1.8)
    if not members:
        out += path(f'M{cx - 46},{b - 10} Q{cx - 30},{b - 16} {cx - 14},{b - 10}', stroke=tint(INK, .35), sw=1.6)
        out += path(f'M{cx + 14},{b - 10} Q{cx + 30},{b - 16} {cx + 46},{b - 10}', stroke=tint(INK, .35), sw=1.6)
        out += text(cx, top + 100, '(empty)', 14, NOTE)
    else:
        n = len(members)
        y0 = top + 88 - (n - 1) * 10.5
        for i, m in enumerate(members):
            out += text(cx, y0 + i * 21 + 5, m, 15)
    return out


def subsets():
    W, H = 760, 420
    o = [text(W / 2, 36, '{Lahore, Quetta, Gwadar}: 3 members, 8 subsets', 19, bold=True)]
    rows = [[[], ['Lahore'], ['Quetta'], ['Gwadar']],
            [['Lahore', 'Quetta'], ['Lahore', 'Gwadar'], ['Quetta', 'Gwadar'], ['Lahore', 'Quetta', 'Gwadar']]]
    for r, row in enumerate(rows):
        for c, m in enumerate(row):
            o.append(bag(108 + c * 184, 58 + r * 160, m))
    o.append(text(W / 2, 400, 'Each member is either in or out of a bag: 2 × 2 × 2 = 8.', 15, NOTE))
    return fig_svg(W, H, ''.join(o))


# ---- 3.5 the slips grid -------------------------------------------------------
def slips():
    W, H = 620, 548
    cell, x0, y0 = 62, 250, 96
    on = [[1, 0, 1, 0], [1, 0, 0, 0], [0, 1, 1, 1], [0, 0, 0, 0]]   # as in ch3-slips.svg
    teacher = [1 - on[i][i] for i in range(4)]
    assert teacher == [0, 1, 0, 1]
    o = [text(374, 36, 'Whose names are on each slip', 17, bold=True),
         text(374, 60, '(names of students 1 to 4)', 14, NOTE)]
    for c in range(4):
        o.append(text(x0 + cell * c + cell / 2, 84, str(c + 1), 16, bold=True))

    def row(y, vals, label, bold, diag=None):
        out = text(234, y + cell / 2 + 6, label, 15, bold=bold, anchor='end')
        # the row as a paper slip
        out += rect(x0 - 4, y - 4 + 0, cell * 4 + 8, cell + 8, PAPER, stroke=tint(INK, .3), sw=1.4, rx=6)
        for c in range(4):
            x = x0 + c * cell
            fill = tint(INK, .16) if diag == c else PAPER
            out += rect(x, y, cell, cell, fill, sw=1.3)
            if vals[c]:
                out += circle(x + cell / 2, y + cell / 2, 9, INK, stroke='none', sw=0)
        return out

    for r in range(4):
        o.append(row(y0 + r * cell, on[r], f'Slip of student {r + 1}', False, diag=r))
    ty = y0 + 4 * cell + 22
    o.append(row(ty, teacher, "The teacher's slip", True))
    o.append(rect(x0, ty, cell * 4, cell, 'none', sw=3.5))
    for r in range(4):
        o.append(rect(x0 + r * cell, y0 + r * cell, cell, cell, 'none', sw=3.5))
    for i, s in enumerate(['Shaded squares: each student meets their own name.',
                           "The teacher's slip flips every shaded square,",
                           'so it differs from every slip.']):
        o.append(text(310, 478 + i * 24, s, 15, NOTE))
    return fig_svg(W, H, ''.join(o))


# ---- 3.6 the bridge -----------------------------------------------------------
def bridge():
    W, H = 840, 480
    o = []
    o.append(f'<ellipse cx="300" cy="250" rx="282" ry="212" fill="{SAFF30}" stroke="{SAFF}" stroke-width="3.5"/>')
    o.append(sun_icon(206, 86, .72))
    o.append(text(232, 94, 'True', 21, bold=True, anchor='start'))
    o.append(f'<ellipse cx="300" cy="285" rx="200" ry="150" fill="{GREEN15}" stroke="{GREEN}" stroke-width="3.5"/>')
    o.append(tick_icon(194, 184, .85))
    o.append(text(214, 191, 'Checked (proved)', 20, bold=True, anchor='start'))
    o.append(f'<ellipse cx="300" cy="330" rx="100" ry="70" fill="{TERRA15}" stroke="{TERRA}" stroke-width="3.5"/>')
    o.append(lantern_icon(262, 326, 1.1))
    o.append(text(280, 334, 'Found', 20, bold=True, anchor='start'))
    # "?" on the border between found and checked, as in figure 2.6
    o.append(circle(387, 295, 17, PAPER, sw=2.2))
    o.append(text(387, 302, '?', 21, bold=True))
    o.append(text(410, 301, 'unknown', 15, anchor='start'))
    # the bridge is the green border itself (no arrow into the outer ring)
    import math
    def on_green(deg):
        t = math.radians(deg)
        return 300 + 200 * math.cos(t), 285 - 150 * math.sin(t)
    (ax, ay), (bx, by) = on_green(8), on_green(62)
    o.append(path(f'M{ax:.1f},{ay:.1f} A200 150 0 0 0 {bx:.1f},{by:.1f}', sw=6.5))
    # label box outside all three regions, with a leader line to the border
    px, py = on_green(52)
    o.append(line(604, 104, px, py, sw=1.6))
    o.append(circle(px, py, 4.5, INK, stroke='none', sw=0))
    o.append(rect(604, 62, 216, 58, PAPER, sw=2, rx=10))
    o.append(text(712, 86, 'Whatever checks out', 15, bold=True))
    o.append(text(712, 108, 'is true', 15, bold=True))
    o.append(text(712, 150, 'This border cannot be', 14, NOTE))
    o.append(text(712, 170, 'proved from inside the rules', 14, NOTE))
    # the eye outside, with a line of sight to the same border
    ex, ey = 712, 300
    qx, qy = on_green(18)
    o.append(line(ex - 34, ey - 6, qx, qy, sw=1.6, extra='stroke-dasharray="5 6"'))
    o.append(circle(qx, qy, 4.5, INK, stroke='none', sw=0))
    o.append(path(f'M{ex - 28},{ey} Q{ex},{ey - 24} {ex + 28},{ey} Q{ex},{ey + 24} {ex - 28},{ey} Z', fill=PAPER, sw=2.6))
    o.append(circle(ex, ey, 9, INK, stroke='none', sw=0))
    o.append(circle(ex + 3, ey - 3, 2.5, PAPER, stroke='none', sw=0))
    o.append(text(ex, 346, 'Assumed', 15, bold=True))
    o.append(text(ex, 366, 'from outside', 15, bold=True))
    return fig_svg(W, H, ''.join(o))


for name, fn in [('3.3-subsets', subsets), ('3.5-slips-grid', slips), ('3.6-bridge', bridge)]:
    open(OUT + f'/{name}.svg', 'w').write(fn())
print('ok')
