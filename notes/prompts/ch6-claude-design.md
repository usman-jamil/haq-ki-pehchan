# Chapter 6: prompts for Claude Design

Ready-to-paste prompts for the four chapter 6 visuals, in the same pattern
as `notes/prompts/ch5-claude-design.md`. Paste the **shared style** block
first, then the prompt for the item. The source briefs are in
`en/06-the-turn.md`; the list and status are in `notes/illustrations.md`.
If a brief changes, change it there first, then here.

The shared style block is the chapter 5 block with chapter 6 added to its
opening, deserts and courtyards added to the settings, and chapter 5 added
to the consistency note. Keep the copies in step.

Chapter 6 is the step faith takes, and the text marks it as a step, not a
result. The pictures must be quieter than the text, never louder: no
light from the heavens, no glowing horizons, no religious symbols, nothing
that preaches. The booklet's style rule against religious symbols applies
here most of all, because this is where they would be most tempting. Only
figure 6.3 uses meaning icons (the tick for proved, the sun for true). In
the scenes, light comes from ordinary sources (a fire, string bulbs) and
is never a lantern, which means finding, or a sun.

**Attach as style references** in the Claude Design project:
`en/illustrations/ch1/1.6-three-icons.png`,
`en/illustrations/ch1/1.9-rooftop.png` (night sky),
`en/illustrations/ch4/4.4-circle-and-edge.png` (night scene),
`en/illustrations/ch5/5.5-parallel.png` and
`en/illustrations/ch5/5.1-monitor-and-hand.png`.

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
measured; chapter 6 is the turn, where the reader is invited (not
pushed) to consider that some truth may lie beyond our comprehension. It
is quiet and open: an invitation, never a sermon. The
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
hospitals, deserts, courtyards). Natural,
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

Consistency with chapters 1 to 5: match the style of the attached images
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

## 6.1 Opening: the desert sky

Full width, chapter opener. Landscape, about 3:2.

```text
Chapter-opening illustration, full width, landscape (3:2).

The Cholistan desert in Pakistan at night, far from any town. Low, soft
dunes in pale saffron and terracotta tints under the dark; three camels
resting, folded on the sand; a small fire of thorn branches with a gentle
saffron glow on the faces near it.

By the fire sits an old camel herder in a turban and a chadar over his
shoulders, calm, looking into the fire. Beside him, a girl of about
fourteen in shalwar kameez and dupatta lies back on the sand, hands
behind her head, looking straight up. Both faces visible.

Above them, most of the picture is sky: deep ink-blue, the Milky Way as
a soft band, and more small stars than anyone could count, thinning into
darkness at the edges. The feeling: the sky goes on further than the eye
can follow. Calm and wondering, not lonely, not frightening.

The stars are small points and tiny four-point sparkles only: no sun
icon, no moon, no crescent, no shooting star, no light beams from the
sky. No mosque, fort or other building. No religious or other symbols. No
lantern (the light is the fire). No words.
```

## 6.2 Figure: the path so far

Half page, landscape strip. Drawn in `en/figures/ch6-path.svg` by
`tools/ch6_figures.py`.

```text
Restyle this diagram, half page, as a calm strip that matches the attached
chapter 5 diagrams in style. Keep the structure and all wording exactly as
in the attached SVG (English labels will be replaced with Urdu in layout).

Six stepping stones in a row, numbered 1 to 6, each a flat oval stone
seen slightly from above, with its line of text under it and a standing
pill under that:
1 "Finding may be harder than checking", pill "Unproven" (ink outline);
2 "Truth is larger than proof", pill "Proven" (solid ink);
3 "No system vouches for itself", pill "Proven" (solid ink);
4 "No machine escapes this", pill "Proven" (solid ink);
5 "What matters most is not measured", pill "A parallel" (dashed ink
  outline);
6 "Some truth is beyond comprehension", pill "A step of faith" (dotted ink
  outline).
Stones 1 to 5 are light ink tint. Stone 6 is cream with a dashed outline,
and stands after a clear gap marked by a thin dashed vertical line and
the small words "a gap".
Caption under all: "Steps 2 to 4 are mathematics. Step 5 leaves it. Step
6 is not a result."

The four kinds of standing must be told apart by SHAPE (solid, outline,
dashed, dotted), not by colour. Ink and its tints only: no green,
terracotta or saffron, and no lantern, tick or sun. Do not make stone 6
glow or look like a goal or a prize: it is simply a different kind of
step. Cream background.
```

## 6.3 Figure: beyond proof, and beyond comprehension

Half page. Drawn in `en/figures/ch6-step.svg` by `tools/ch6_figures.py`.

```text
Restyle this diagram, half page, so it matches the attached chapter 2 to 5
three-layers diagrams in style. Keep the structure and all wording exactly
as in the attached SVG.

A firm ink circle, "What we can understand", label above it.
A saffron region "True" (sun icon, the word in ink) that OVERLAPS the
circle but is not the same as it:
- a thin cream crescent on the left of the circle lies outside "True"
  (we can understand false things too);
- inside the circle, the edge of "True" is a solid saffron line and its
  fill is pale saffron;
- a large part of "True" lies outside the circle to the right; there its
  edge is a dashed saffron line and its fill is paler still, fading.
Inside both the circle and "True": the green "Proved" region with its
tick, and, outside "Proved" but still inside the circle, a small ink star
for Gödel's statement, labelled "Beyond proof, yet understood".
Outside everything, to the right, the label "Beyond comprehension? A step
of faith, not a theorem", joined by a thin ink leader line ending in a dot
on the dashed part of "True".

Keep the question mark in "Beyond comprehension?": it is a question, not
a claim. Do not add light rays, a glow, clouds, a horizon or anything
heavenly to the part beyond the circle: it is simply further, and less
clear. No lantern, no other icons. Labels never sit on a boundary line.
Cream background.
```

## 6.4 Recognising what you could not have made

Half width. Portrait, about 4:5.

```text
Half-width illustration, portrait (4:5).

A small evening mushaira in a courtyard in Pakistan: a string of small
electric bulbs between two walls (plain bulbs, not lanterns), durries
spread on the floor, a few plain chairs at the back, a neem tree, a cup of
chai here and there.

At the front, an old poet in a sherwani and cap sits on a low platform
with a bolster behind him, reciting, one hand raised gently, eyes half
closed. No paper with writing on it.

Among the listeners, nearest to us: a young woman in shalwar kameez and
dupatta who has closed her eyes, moved, a hand at her heart; beside her,
a young man in kurta leaning forward, absorbed. Behind them, a few others,
older and younger, men and women, listening. All faces simple and
visible.

The idea, shown without words: none of them could have written this
poem, yet all of them recognise it at once.

Warm, quiet evening light from the bulbs. No lantern, tick or sun. No
words or letters anywhere, including on banners or walls. No religious or
other symbols.
```

---

## Round 2: revision prompts

Use these in the chapter 6 Claude Design project, with the round 1 file
open (`en/illustrations/ch6/`, SVG preferred), to change only what the
review found (`notes/illustrations.md`). Paste the shared style block
first. No round 2 for 6.2.

### 6.1 revision

```text
Keep the sky, the Milky Way, the stars, the dunes, the camels, the fire
and the herder exactly as they are.
Redraw only the girl, seen from the side rather than from above: lying
back on the sand to the right of the fire, knees bent, hands folded
behind her head, face in profile turned up to the sky, eyes open. Her
dupatta lies clearly round her head and shoulders. She should read at
once as a girl lying on her back looking up at the stars.
```

### 6.3 revision

```text
Keep everything. One change: move the label "Beyond proof, yet
understood" a little to the left so that it sits clearly inside the
circle, away from its edge.
```

### 6.4 revision

```text
Keep the courtyard, the bulbs, the tree, the chairs, the durries, the
listeners and the poet's pose.
1. The poet's sherwani: cream or a deep ink, not green (green means
   checking in this booklet). Keep his black cap and white beard.
2. The sky above the walls: a warm dusk gradient, from pale terracotta
   just above the wall to deep ink higher up, so the string bulbs glow
   against it. Not flat grey.
```

---

## After review: figures 6.2 and 6.3

After the review of the full draft (M2 in
`notes/reviews/fable-review-en-draft.md`), the step of faith moved: "some
truth is beyond comprehension" is now marked as widely agreed, and the
step of faith is the next one, "this could point to a Creator". The source
figures in `en/figures/` are redrawn. Use these in the chapter 6 Claude
Design project with the current files open. Paste the shared style block
first.

### 6.2 update

```text
Keep the style of the current figure 6.2. It now has SEVEN stepping
stones, in this order, using the attached source SVG
(en/figures/ch6-path.svg) for wording and layout:
1 "Finding may be harder than checking", pill "Unproven" (ink outline);
2, 3, 4 as now, pills "Proven" (solid ink);
5 "What matters most is not measured", pill "A parallel" (dashed);
6 "Some truth is beyond comprehension", pill "Widely agreed" (dash-dot
  outline), on an ordinary ink-tint stone BEFORE the gap;
7 "This could point to a Creator", pill "A step of faith" (dotted), on
  the cream stone with a dashed outline AFTER the gap.
Caption: "Steps 2 to 4 are mathematics. Step 5 leaves it. Step 6 is
widely agreed. Step 7 is not a result."
Ink only. The five kinds of standing are told apart by shape, not
colour. Stone 7 must not glow or look like a goal.
```

### 6.3 update

```text
Keep everything in figure 6.3 exactly as it is except the label on the
right. It now reads "Beyond comprehension:" (bold) then "not a theorem,"
then "but hard to deny", with the same leader line and dot on the dashed
edge of "True".
```

