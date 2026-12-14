"""Figure 2.6, three nested layers, as an SVG.

A copy of the "Three-layers" artboard on the Chapter 2 Design canvas, with the
HTML labels set as SVG text at the same places. Wording as in
en/figures/ch2-three-layers.svg. After the review, the ink pill that read
"proven gap" reads, on two lines, "No one set of rules" / "reaches all of
it"; it is wider and taller, sits higher in the cream corner, clear of every
boundary, and keeps its leader to the border between Checked and True.

Run from this folder: python3 three_layers.py
"""
import os

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'en', 'illustrations', 'ch2')
INK, PAPER = '#1E2A44', '#FBF6EC'
FONT = "font-family=\"'Noto Sans', Helvetica, Arial, sans-serif\""


def text(x, y, s, size, bold=True, anchor='start', col=INK):
    w = ' font-weight="700"' if bold else ''
    return f'<text x="{x}" y="{y}" font-size="{size}"{w} fill="{col}" text-anchor="{anchor}" {FONT}>{s}</text>'


SUN = ('<g transform="translate(190 54) scale(0.4)"><g stroke="#E2A01B" stroke-width="5" stroke-linecap="round">'
       '<path d="M100 18 V6"/><path d="M62 30 L54 20"/><path d="M138 30 L146 20"/><path d="M40 56 L28 50"/>'
       '<path d="M160 56 L172 50"/></g><circle cx="100" cy="66" r="36" fill="#E2A01B" stroke="#1E2A44" stroke-width="2.5"/></g>')
TICK = ('<g transform="translate(192 188)"><path d="M0 0 l7 8 l14 -16" fill="none" stroke="#1F6B4A" stroke-width="5" '
        'stroke-linecap="round" stroke-linejoin="round"/></g>')
LANTERN = ('<g transform="translate(177 283) scale(0.55)"><g stroke="#1E2A44" stroke-width="2.2" stroke-linejoin="round" '
           'stroke-linecap="round"><path d="M93 44 C93 30 107 30 107 44" fill="none"/>'
           '<rect x="88" y="42" width="24" height="6" rx="3" fill="#B4462B"/>'
           '<path d="M90 48 h20 l-2 24 h-16 z" fill="#F4DCAD"/>'
           '<path d="M100 54 c4 5 4 10 0 13 c-4 -3 -4 -8 0 -13 z" fill="#E2A01B" stroke-width="1.5"/>'
           '<rect x="88" y="72" width="24" height="6" rx="3" fill="#B4462B"/></g></g>')

# the pill: two lines; its lower-left corner (440, 62) lies 15 px outside the True ellipse,
# whose edge at y = 62 is at x = 300 + 280 * sqrt(1 - (188 / 210)^2), about 425
PX, PY, PW, PH = 440, 16, 156, 46
body = [
    f'<rect width="600" height="480" fill="{PAPER}"/>',
    '<ellipse cx="300" cy="250" rx="280" ry="210" fill="#F4DCAD" stroke="#E2A01B" stroke-width="3"/>',
    '<ellipse cx="300" cy="285" rx="200" ry="150" fill="#CFDACC" stroke="#1F6B4A" stroke-width="3"/>',
    '<ellipse cx="300" cy="320" rx="110" ry="80" fill="#EDD3C5" stroke="#B4462B" stroke-width="3"/>',
    SUN, TICK, LANTERN,
    f'<circle cx="395" cy="280" r="16" fill="{PAPER}" stroke="{INK}" stroke-width="2"/>',
    f'<line x1="508" y1="{PY + PH}" x2="462" y2="196" stroke="{INK}" stroke-width="2"/>',
    f'<circle cx="462" cy="197" r="3.5" fill="{INK}"/>',
    text(258, 87.8, 'True', 20),
    text(220, 197.4, 'Checked (proved)', 19),
    text(246, 323.4, 'Found quickly', 19),   # after S2: lantern and label centred on x 300
    text(395, 287.8, '?', 20, anchor='middle'),
    text(418, 286.4, 'unknown', 14, bold=False),
    f'<rect x="{PX}" y="{PY}" width="{PW}" height="{PH}" rx="14" fill="{INK}"/>',
    text(PX + PW / 2, PY + 19, 'No one set of rules', 13, anchor='middle', col=PAPER),
    text(PX + PW / 2, PY + 36, 'reaches all of it', 13, anchor='middle', col=PAPER),
]
svg = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 600 480" width="600" height="480" role="img" '
       'aria-label="Three nested regions: Found quickly inside Checked (proved) inside True; a question mark marks the unknown '
       'edge of Found quickly, and a tag says no one set of rules reaches all of True">'
       # the canvas set its labels in Noto Sans from Google Fonts; the SVG loads the same font
       '<style>@import url("https://fonts.googleapis.com/css2?family=Noto+Sans:wght@400;700&amp;display=block");</style>'
       + ''.join(body) + '</svg>')
open(os.path.join(OUT, '2.6-three-layers.svg'), 'w').write(svg)
print('ok')
