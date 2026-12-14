# Chapter 4: prompts for Claude Design

Ready-to-paste prompts for the five chapter 4 visuals, in the same pattern
as `notes/prompts/ch3-claude-design.md`. Paste the **shared style** block
first, then the prompt for the item. The source briefs are in
`en/04-can-ai-escape.md`; the list and status are in
`notes/illustrations.md`. If a brief changes, change it there first, then
here.

The shared style block is the chapter 3 block with one line on chapter 4
added to its opening, chapter 3 added to the consistency note, and a line
on phone screens. Keep the copies in step.

Only two chapter 4 visuals use the meaning icons. Illustration 4.4 uses a
lantern on purpose (it is about finding), and figure 4.5 is the three
layers with all three icons. Illustration 4.1 and figures 4.2 and 4.3 are
about neither finding, checking nor truth, so they carry no lantern, tick
or sun.

**Attach as style references** in the Claude Design project:
`en/illustrations/ch1/1.6-three-icons.png`,
`en/illustrations/ch2/2.1-classroom.png`,
`en/illustrations/ch2/2.6-three-layers.png`,
`en/illustrations/ch3/3.1-clock-tower.png` and
`en/illustrations/ch3/3.6-bridge.png`.

Sizes assume a portrait booklet page; confirm against the chosen trim size
before final artwork.

---

## Shared style (paste before every prompt)

```text
You are illustrating a short, full-colour Urdu booklet for young people in
Pakistan. The booklet is about whether truth needs proof. Chapter 1 used a
route through Pakistani cities; chapter 2 showed that some true statements
can never be proved; chapter 3 showed that no set of rules can vouch for
itself; chapter 4 asks whether a machine, AI included, can get past these
limits, and shows that it cannot, though it can search much faster. The
illustrations should be warm, thoughtful and inviting, never preachy, and
never mocking any group.

Style: flat editorial illustration with clean ink line work and soft
shading, like a well-made modern children's-and-adults' book. Calm
compositions with generous empty space. No photorealism, no 3D render.

Palette (use only these four colours plus their lighter tints, on a cream
page; do not add new hues):
- Ink #1E2A44: outlines, line work, dark areas
- Green #1F6B4A: the idea of CHECKING, always with a tick icon
- Terracotta #B4462B: the idea of FINDING, always with a lantern icon
- Saffron #E2A01B: the idea of WHAT IS TRUE, always with a sun icon;
  fills and light only, never for text
- Paper #FBF6EC: background
Skin tones, fabric, sky and shadow are made from tints of these colours.
No neutral greys or browns, anywhere (roads, metal, walls, clothing,
birds, buckets). Large areas use clean tints of ONE palette colour over
the cream paper (saffron, terracotta, green or cream); do not mix ink into
terracotta or saffron for large areas, which turns them brown. Ink tints
read as grey on cream, so keep them for small things (window glass,
shadows, distant outlines). Glows are saffron tints.
Never add a lantern, tick or sun that the prompt does not ask for: each
icon carries a meaning (finding, checked or proved, true), and an extra one
can say the opposite of the text.
Saffron means WHAT IS TRUE in this booklet, so do not use saffron as a
decorative fill behind question marks or doubtful things.
Colour must never be the only signal: green and terracotta look alike to
colour-blind readers, so pair them with their icon or shape.

People: Pakistani, in Pakistani dress (shalwar kameez, kurta, waistcoat,
dupatta, chador, Jinnah cap, school uniform) and Pakistani settings (bus
terminals, bazaars, rooftops, schools, roads, trucks, villages). Natural,
dignified, everyday. Mix of boys and girls.

Text: put no words in the artwork unless the prompt asks for a label.
Labels will be set in Urdu (Nastaliq) during layout, so leave clear space
for them instead of writing them.

Maps of Pakistan: never invent a border. Either keep the map loose and
schematic (no visible international border), or leave a clearly marked
placeholder where the official Survey of Pakistan outline will be placed.
Do not draw any other country's borders.

Faces: everyone in the foreground and middle ground has a simple face
(eyes, mouth) and recognisably Pakistani dress; no faceless blocks, and no
arm or object covering a face.
Groups: when a prompt asks for boys and girls, make the difference easy to
see (dupatta, braid or hair for girls; short hair or cap for boys).

Consistency with chapters 1 to 3: match the style of the attached images
(same line weight, flat shading, faces, proportions). The finding,
checking and true icons (lantern, tick, sun) must look exactly like the
attached icons from illustration 1.6.

Clocks and watches: draw faces with simple tick marks and hands only, no
numerals or brand names.
Phones and screens: plain generic devices, no logos, no app icons, no
words or numbers on the screen.

Export: SVG or PDF (vector) as well as PNG at 300 dpi at the printed size.

Avoid: weddings, family scenes that tell their own story, named
characters, flags, political or religious symbols, Western settings or
dress, text in English inside the image, robots or glowing "AI brains".
```

---

## 4.1 Opening: still working, or stuck?

Full width, chapter opener. Landscape, about 3:2.

```text
Chapter-opening illustration, full width, landscape (3:2).

A busy mobile-phone market in a Pakistani city, late afternoon. A narrow
covered passage of small shopfronts, each stacked with phone covers,
chargers, cables and boxes; signboards above the shops are blank. A few
shoppers in the background.

Foreground: a small repair counter with a glass top, a few tiny
screwdrivers and an opened phone back on it. Behind it, the repairer, a
man in his fifties in shalwar kameez and a waistcoat, with a jeweller's
loupe pushed up on his forehead, holds a phone up at eye level and
studies its screen. Across the counter, the customer, a young man of about
twenty in shalwar kameez, leans in to look too.

The phone screen shows only a loading circle: a ring of small ink dots,
one darker, as if spinning. Draw the screen large enough that the circle
reads clearly. No words, numbers or icons on the screen.

The idea, shown without words: both faces ask the same question, "is it
still working, or stuck for ever?" Curious and patient, not angry.

The loading circle is ink, never saffron, and must not look like a sun.
No lantern, tick or sun anywhere. No brand names or logos. No robots. No
words anywhere.
```

## 4.2 Figure: how Ulta works

Half page. Drawn in `en/figures/ch4-ulta.svg` by `tools/ch4_figures.py`.

```text
Restyle this diagram, half page, as a clean flow chart that matches the
attached chapter 2 and 3 diagrams in style. Keep the structure and all
wording exactly as in the attached SVG (English labels will be replaced
with Urdu in layout).

Top box: "Ulta reads a program". Arrow down to a wider box: Ulta asks the
checker, "Will this program finish if it reads its own text?". Two
arrows split from it:
- left to "Checker: it finishes", then down to "Ulta loops for ever",
  with a circular looping arrow beside the words;
- right to "Checker: it never finishes", then down to "Ulta stops at
  once", with a simple stop sign (an octagon with a bar) beside the
  words.
A wide box across the bottom: "Give Ulta its own text: it does the
opposite of whatever the checker says about it."

Ink and its light tints only: this diagram is about neither finding,
checking nor truth, so no green, terracotta or saffron, and no lantern,
tick or sun. The two outcome boxes must look equal: neither is "right".
Do not draw Ulta or the checker as a robot or a face. Cream background.
```

## 4.3 Figure: two kinds of limit

Half page. Drawn in `en/figures/ch4-two-limits.svg` by
`tools/ch4_figures.py`.

```text
Restyle this diagram, half page, so it matches the attached chapter 2 and
3 diagrams in style. Keep the structure and all wording exactly as in the
attached SVG.

Two equal panels side by side.

Left panel, "Limits time can fix", subtitle "30 cities: a finite list of
routes". A long row of small cards (one card is one route) running into
the distance and getting smaller, then "...", then one last card and a
firm stop line: the list is very long but it ENDS. Two small arrows under
the row, one near the start labelled "a slow machine / gets this far",
one further along labelled "a faster machine / gets this far". Caption:
"A faster machine, or a cleverer method, gets further."

Right panel, "Limits time cannot fix", subtitle "A perfect checker". A
road that runs into a striped road barrier and stops. Caption: "No method
exists, however fast the machine or long the wait."

Ink and its light tints only: no green, terracotta or saffron, and no
lantern, tick or sun. The road and barrier are simple and calm, not a
warning sign. Cream background.
```

## 4.4 The circle and its edge

Half width. Portrait, about 4:5.

```text
Half-width illustration, portrait (4:5). A gentle metaphor: as the circle
of what we know grows, so does its edge with what we do not know. In this
picture the lantern stands for FINDING, as everywhere in the booklet.

Night in a village courtyard in Pakistan: a charpai, a hand pump, a mud
wall with a wooden door, a buffalo dozing by its trough at the edge of
the light. Deep ink-blue night around everything.

Left: a woman in her forties in shalwar kameez and a shawl sits on a low
stool. A small clay oil lamp (a diya: an open clay saucer with a single
small flame, clearly NOT a lantern) stands on the ground at her feet. It
lights a small circle of ground around her.

Right: a boy of about fourteen in shalwar kameez lifts a lantern high on
a bamboo pole. Draw the lantern exactly like the attached lantern icon
from 1.6, only larger: terracotta frame, saffron flame. It lights a much
wider circle of ground.

Make the two circles of light clear on the ground: soft saffron-tint
pools with a crisp rim where the light meets the dark. The rim of the
large circle should plainly be much longer, touching far more of the
dark ground, the wall, the buffalo's shadow. Both faces visible, calm,
looking out at the dark beyond the light.

The lantern is the only icon. No tick, no sun, no moon or stars drawn as
suns. No words.
```

## 4.5 Figure: the three layers, with AI

Half page. Drawn in `en/figures/ch4-ai-layers.svg` by
`tools/ch4_figures.py`. This is the chapter 2 and 3 three-layers diagram
with one change, so it must look like 2.6 and 3.6.

```text
Restyle this diagram, half page, so it matches the attached three-layers
diagrams (2.6 and 3.6) exactly in style. Keep the structure and all
wording exactly as in the attached SVG.

Three nested rounded regions, as in 2.6 and 3.6:
- Outer: "True", saffron outline and pale saffron fill, sun icon. The
  word itself is in ink, never in saffron.
- Middle: "Checked (proved)", green outline and pale green fill, tick
  icon. Same size and place as in 3.6.
- Inner: "Found", terracotta outline and pale terracotta fill, lantern
  icon.

New in this chapter: the "Found" region has GROWN. Its old border is a
faint dashed terracotta line inside it; its new border is a firm
terracotta line, still well inside "Checked". Four small terracotta
arrows push outwards from the old border to the new. A label outside all
three regions, to the right, "AI widens what we find", in terracotta
bold, joined to the new border by a thin terracotta leader line ending in
a small dot.

Unchanged from 2.6: a small ink "?" in a cream disc, with the word
"unknown", on the border between Found and Checked; and the dark "proven
gap" pill joined by a short line to the border between Checked and True.
A label outside all regions, to the right, "No machine closes this gap",
joined to the pill by a thin ink line.

Only "Found" changes size. "Checked" and "True" must stay exactly as in
3.6. No other icons, no robots or chips. Labels never sit on a boundary
line. Cream background.
```

---

## Round 2: revision prompts

Use these in the chapter 4 Claude Design project, with the round 1 file
open (`en/illustrations/ch4/`, SVG preferred), to change only what the
review found (`notes/illustrations.md`). Paste the shared style block
first. No round 2 for 4.2, 4.3 or 4.5.

### 4.1 revision

```text
Keep the covered phone market, the shelves, the tube lights, the blank
signboards, the colours and the background shoppers.
1. Draw the phone at its real size in the repairer's hand, held at eye
   level. Show its screen enlarged in a round inset bubble beside it,
   joined to the phone by a thin ink line: inside the bubble, only the
   loading circle (a ring of small ink dots, one darker). Not saffron.
2. Natural proportions for both men: arms reach to mid-thigh at most,
   elbows bent naturally. The repairer holds the phone up with one hand;
   his other hand rests on the counter.
3. Put the customer across the counter from the repairer, facing him,
   the same size as the repairer, leaning in a little to look at the
   phone. Both faces visible.
```

### 4.4 revision

```text
Keep the night courtyard, the wall and door, the charpai, the hand pump,
the buffalo, the two pools of light and their rims, which work well.
1. Move the lantern pole to the boy's far side, held in both hands, so
   that it crosses no part of his face.
2. Dress the woman in a terracotta or cream shawl, not green: green means
   checking in this booklet.
3. Remove the hard round disc behind the lantern. Keep a soft saffron
   glow that fades into the light on the ground.
```

---

## After review: figure 4.5 label

Figure 2.6 was relabelled after the review of the full draft (M6 in
`notes/reviews/fable-review-en-draft.md`); figure 4.5 now matches it. The
source `en/figures/ch4-ai-layers.svg` is redrawn.

```text
Update figure 4.5 (en/illustrations/ch4/4.5-ai-layers.png; source
en/figures/ch4-ai-layers.svg). Keep everything exactly as it is except
one label, so that it matches figure 2.6
(en/illustrations/ch2/2.6-three-layers.png).
The ink pill that reads "proven gap" now reads, on two lines, "No one set
of rules" / "reaches all of it", styled exactly like the pill in 2.6.
Make it wide enough for both lines. Keep its leader line to the border
between "Checked (proved)" and "True", keep the line from the pill to the
label "No machine closes this gap" on the right, and keep the pill clear
of every boundary line.
Save over the current files as SVG and 2x PNG, note the change in
notes/illustrations.md, then commit.
```

---

## After should-fix S6: figure 4.3 headings

"Limits time can fix" sat oddly beside a task that needs ten thousand
ages of the universe. The source `en/figures/ch4-two-limits.svg` is
redrawn.

```text
Update figure 4.3 (en/illustrations/ch4/4.3-two-limits.png; source
en/figures/ch4-two-limits.svg). Keep everything exactly as it is except
the two headings: left "Limits time can fix" becomes "Limits of time";
right "Limits time cannot fix" becomes "Limits that time does not touch".
Keep both headings centred over their panels and clear of the panel
edges. Save over the current files as SVG and 2x PNG, note the change in
notes/illustrations.md, then commit.
```
