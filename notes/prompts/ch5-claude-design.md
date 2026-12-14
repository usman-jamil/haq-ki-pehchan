# Chapter 5: prompts for Claude Design

Ready-to-paste prompts for the five chapter 5 visuals, in the same pattern
as `notes/prompts/ch4-claude-design.md`. Paste the **shared style** block
first, then the prompt for the item. The source briefs are in
`en/05-what-cannot-be-measured.md`; the list and status are in
`notes/illustrations.md`. If a brief changes, change it there first, then
here.

The shared style block is the chapter 4 block with chapter 5 added to its
opening, hospitals added to the settings, chapter 4 added to the
consistency note, and the screens line widened to instruments. Keep the
copies in step.

Chapter 5 is the step from mathematics into life, and the text says that
the link is a parallel, not a proof. The pictures must not overstate it.
Only figure 5.5 uses meaning icons, and only on its mathematics side (the
tick and sun of figure 2.6). Everything about life is drawn without a
lantern, tick or sun: the booklet does not claim that "what we live by" is
the same as "true". Medicine and measurement are shown with respect: the
monitor in 5.1 matters as much as the hand.

**Attach as style references** in the Claude Design project:
`en/illustrations/ch1/1.6-three-icons.png`,
`en/illustrations/ch2/2.6-three-layers.png`,
`en/illustrations/ch3/3.4-teachers-slip.png`,
`en/illustrations/ch4/4.1-phone-market.png` and
`en/illustrations/ch4/4.5-ai-layers.png`.

Sizes assume a portrait booklet page; confirm against the chosen trim size
before final artwork.

---

## Shared style (paste before every prompt)

```text
You are illustrating a short, full-colour Urdu booklet for young people in
Pakistan. The booklet is about whether truth needs proof. Chapter 1 used a
route through Pakistani cities; chapter 2 showed that some true statements
can never be proved; chapter 3 showed that no set of rules can vouch for
itself; chapter 4 showed that no machine, AI included, gets past these
limits; chapter 5 steps out of mathematics into everyday life, where the
things that matter most (kindness, fairness, worth, meaning) cannot be
measured. Chapter 5 respects science and medicine and never mocks them. The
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
terminals, bazaars, rooftops, schools, roads, trucks, villages,
hospitals). Natural,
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

Consistency with chapters 1 to 4: match the style of the attached images
(same line weight, flat shading, faces, proportions). The finding,
checking and true icons (lantern, tick, sun) must look exactly like the
attached icons from illustration 1.6.

Clocks and watches: draw faces with simple tick marks and hands only, no
numerals or brand names.
Phones, screens and instruments (monitors, thermometers, scales): plain
generic devices, no logos, no words or numbers; readings are simple marks.

Export: SVG or PDF (vector) as well as PNG at 300 dpi at the printed size.

Avoid: weddings, family scenes that tell their own story, named
characters, flags, political or religious symbols, Western settings or
dress, text in English inside the image, robots or glowing "AI brains".
```

---

## 5.1 Opening: the monitor and the hand

Full width, chapter opener. Landscape, about 3:2.

```text
Chapter-opening illustration, full width, landscape (3:2).

A hospital ward in Pakistan at night, calm and clean: a row of beds with
pale curtains, a ceiling fan, a window with the night outside, soft light
from a lamp at the nurses' desk. At the far end, a nurse in a white
uniform and dupatta writes on a chart.

Foreground: an old man with a white beard lies propped up on pillows in a
hospital bed, eyes open, calm. On his left, a bedside monitor on a stand
shows a pulse line and two or three readings drawn as simple marks (no
numbers, no words). Draw the pulse line in INK, not green: green means
checking in this booklet. A thin drip line runs to his arm.

On his right, a young woman in shalwar kameez and dupatta sits on a
stool, holding his hand in both of hers. Her face is visible, gentle.

The idea, shown without words: the monitor measures him; the hand cannot
be measured. Give both the same weight and the same clarity. Neither is
mocked or made cold: the monitor is good medicine, the hand is care.

No lantern, tick or sun. No words anywhere.
```

## 5.2 Figure: measured, and lived by

Half page. Drawn in `en/figures/ch5-measured.svg` by `tools/ch5_figures.py`.

```text
Restyle this diagram, half page, so it matches the attached chapter 2 to
4 diagrams in style. Keep the structure and all wording exactly as in the
attached SVG (English labels will be replaced with Urdu in layout).

Two equal panels side by side.

Left panel, "Measured": four rows, each a small rounded tile with a
simple instrument (a thermometer, a pulse line, a weighing scale, a
ruler) and, beside it, a name and a reading exactly as in the SVG
(Temperature 38.5 °C; Pulse 92 a minute; Weight 64 kg; Lahore to Karachi,
straight line 1,030 km).

Right panel, "Not measured, yet lived by": four rows, each an EMPTY
dashed tile where an instrument would go, and beside it one line:
"Cruelty is wrong", "Every person has worth", "A promise should be kept",
"A life can have meaning". The empty tiles are the point: draw nothing
inside them.

Caption under both panels: "Dashed boxes: no instrument gives a reading
for these."

Ink and its light tints only: no green, terracotta or saffron, and no
lantern, tick or sun. Neither panel should look better or worse than the
other. Cream background.
```

## 5.3 The puzzle: instruments and a card

Half width. Portrait, about 4:5.

```text
Half-width illustration, portrait (4:5).

A student's desk by a window in daylight, seen from above at a slight
angle. Laid out neatly on the desk: a wooden ruler, a glass thermometer,
a small kitchen scale, a stopwatch, a rolled measuring tape, a pencil.
In the middle of them, a plain white card with clear empty space on it
(the Urdu words "Cruelty is wrong" will be set there in layout).

At the edge of the desk, a girl of about fifteen in school uniform and
white dupatta rests her chin on her hand and looks from the instruments
to the card, thoughtful, a little puzzled. Her face is visible.

The idea, shown without words: none of the instruments fits the card.
Do not show anyone being cruel; the picture is about the puzzle, not
about cruelty.

No lantern, tick or sun. No words or numbers on the instruments. No words
anywhere.
```

## 5.4 Means and ends: the blank signpost

Half page. Portrait, about 4:5.

```text
Half-page illustration, portrait (4:5).

A busy road junction on the edge of a Pakistani city at evening: a wide
new road, streetlights just coming on, traffic moving fast in soft
streaks, a flyover in the distance. The sky is a calm evening gradient of
terracotta and pale saffron tints, with NO sun disc in it (a sun means
"true" in this booklet).

Foreground: a young man of about twenty in shalwar kameez sits on a new
motorbike stopped at the junction, helmet resting on his knee, a phone
with a simple map shape in his hand: every means to travel fast and far.
He looks up at a tall signpost beside the road whose arms point in many
directions. Every arm is BLANK: no words, no arrows drawn on them.

His face is thoughtful, not lost or sad. The idea, shown without words:
he has every means to go anywhere; the question is where, and why.
Do not make the city look bad or the traffic look menacing: progress is
real and good here.

No lantern, tick or sun. No brand names or logos. No words anywhere.
```

## 5.5 Figure: a parallel, not a proof

Half page. Drawn in `en/figures/ch5-parallel.svg` by
`tools/ch5_figures.py`.

```text
Restyle this diagram, half page, so it matches the attached three-layers
diagrams (2.6 and 4.5) in style. Keep the structure and all wording
exactly as in the attached SVG.

Two pictures side by side, separated by a vertical dashed line.

Left, titled "In mathematics": two nested rounded regions as in 2.6.
Outer "True", saffron outline and pale saffron fill, sun icon, the word in
ink. Inner "Proved", green outline and pale green fill, tick icon. Under
it, a dark ink pill: "Proven (Gödel)".

Right, titled "In life": two nested rounded regions of the same shapes
and sizes, in INK ONLY. Outer "What we live by", ink outline and light
ink tint fill. Inner "Measured", ink outline and cream fill. No icons at
all on this side: no sun, no tick, no lantern, and no saffron or green.
Under it, a pill with a DASHED ink outline and cream fill: "A parallel".

On the dashed line between them, a small cream box with an ink outline:
"Similar shape, not a proof".

The two sides must look alike in shape and clearly different in colour:
that difference is the message. Labels never sit on a boundary line.
Cream background.
```

---

## Round 2: revision prompts

Use these in the chapter 5 Claude Design project, with the round 1 file
open (`en/illustrations/ch5/`, SVG preferred), to change only what the
review found (`notes/illustrations.md`). Paste the shared style block
first. No round 2 for 5.2 or 5.5.

### 5.1 revision

```text
Keep the ward, the window, the fan, the beds and curtains, the old man,
the monitor and drip, the young woman and the nurse, and all colours.
1. The nurse's desk lamp: remove the large round saffron circles behind
   her head; a round glow reads as a sun or a halo. Instead, a soft cone
   of pale saffron light falling from the lamp down onto the desk.
2. Make the joined hands the clear centre of the picture: larger, at the
   front edge of the bed, her two hands wrapped round his one hand, with
   fingers suggested by simple lines. Her arms at natural length.
```

### 5.3 revision

```text
Keep everything. One change: the girl's left arm now sticks out sideways
along the desk at a right angle. Let her forearm rest naturally along the
near edge of the desk, hand relaxed.
```

### 5.4 revision

```text
Keep the evening sky with no sun disc, the city, the flyover, the road,
the streetlights and the tall signpost with its blank arms.
Redraw only the rider and his motorbike:
1. A motorbike at real size (a common 70cc to 125cc street bike), the
   young man seated properly on the saddle, both feet on the ground,
   helmet resting on his knee, phone with a simple map shape in one hand.
2. Turn his head up and towards the signpost: three-quarter view, chin
   raised, eyes on the blank arms. That look is the whole idea of the
   picture: he has every means to go; the question is where.
3. Thoughtful, not lost or sad. Face visible.
```
