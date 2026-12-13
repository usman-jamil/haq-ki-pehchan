# Chapter 1: prompts for Claude Design

Ready-to-paste prompts for the nine chapter 1 visuals. Each prompt stands on
its own: paste the **shared style** block first, then the prompt for the
item. The source briefs are in `en/01-a-puzzle-and-a-question.md`; the list
and status are in `notes/illustrations.md`. If a brief changes, change it
there first, then here.

Sizes assume a portrait booklet page; confirm against the chosen trim size
before final artwork.

---

## Shared style (paste before every prompt)

```text
You are illustrating a short, full-colour Urdu booklet for young people in
Pakistan. The booklet is about whether truth needs proof, starting from a
puzzle about a route through Pakistani cities. The illustrations should be
warm, thoughtful and inviting, never preachy, and never mocking any group.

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
terminals, bazaars, rooftops, schools, roads, trucks). Natural, dignified,
everyday. Mix of boys and girls.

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

Export: SVG or PDF (vector) as well as PNG at 300 dpi at the printed size.

Avoid: weddings, family scenes that tell their own story, named
characters, flags, political or religious symbols, Western settings or
dress, text in English inside the image.
```

---

## 1.1 Opening: the salesman at the bus terminal

Full width, chapter opener. Landscape, about 3:2.

```text
Chapter-opening illustration, full width, landscape (3:2).

Early morning at a busy Pakistani intercity bus terminal. Soft dawn light
in saffron tints; the sky still pale.

Centre: a salesman in his thirties, in a cream shalwar kameez and a brown
waistcoat, a worn leather bag over his shoulder, stands in front of a large
wall map of Pakistan. He traces a route across it with one finger, looking
thoughtful, not stressed. On the map, eight small dots for cities and a
faint terracotta pencil line between some of them, as if he is still
trying routes.

Around him, without crowding him, each with a simple face and clear
Pakistani dress: travellers with bags and rolled bedding (one older man in
a Jinnah cap, one woman in a chador),
a chai stall with a steaming kettle and small glass cups, a coach roof
being loaded with luggage, a conductor calling out. The coach carries a
little bright truck-art trim along its side. Keep the background
lively but quieter in colour than the salesman and the map.

The map itself: schematic, no international border drawn; the dots and the
route line are what matter. No city names in the artwork.

Mood: the start of a journey, and the start of a puzzle.
```

## 1.2 Figure: eight cities on the map

Half page. This is a diagram, already drawn in `en/figures/ch1-map-cities.svg`.
Use this prompt only to restyle it; the city positions must not move.

```text
Clean diagram, half page, square.

A map of Pakistan with eight city dots in ink, each labelled (labels will be
replaced with Urdu later): Lahore, Islamabad, Peshawar, Quetta, Gwadar,
Karachi, Sukkur, Multan. Lahore is the home city: mark it with a slightly
larger dot and a small house icon.

Leave a light placeholder shape for the country outline, marked
"official outline goes here"; do not draw your own border. No routes yet,
no distances. Cream background, generous margins so labels are not cut at
the page edge.

Use the attached SVG for exact dot positions; do not move them.
```

## 1.3 Figure: the distance chart

Half page. Drawn in `en/figures/ch1-distance-chart.svg`; the numbers are
computed by `tools/ch1_route.py` and must not change.

```text
Restyle this distance chart, half page.

A triangular distance chart like the one in a road atlas: eight cities
along the edges, each cell shows the straight-line distance in kilometres
between two cities. Light saffron tint on alternate cells for easy reading;
ink numbers in a clear sans-serif; city names in ink (to be replaced with
Urdu).

Keep it calm and readable: a reader will use it with a pencil. Do not
change any number; use the attached SVG as the exact data.
```

## 1.4 Figure: the friend's route

Half page. Drawn in `en/figures/ch1-friends-route.svg`.

```text
Restyle this route diagram, half page.

The same eight-city map as before. One closed route drawn as a green line
with small arrows: Lahore → Multan → Sukkur → Karachi → Gwadar → Quetta →
Islamabad → Peshawar → Lahore. Each leg carries its distance in a small
label: 310, 380, 370, 470, 730, 690, 140, 380 (km). Put a small direction
arrow on every leg, not only one, so the order is easy to follow.

A small green tick icon in the corner signals CHECKING. No country border:
leave the placeholder for the official outline. Use the attached SVG for
exact positions and numbers.
```

## 1.5 Finding vs checking

Half width, two scenes side by side. Portrait, about 4:5 overall.

```text
Two small scenes side by side, same girl in both, half-page width,
portrait overall.

The girl is about fourteen, in a white school shalwar kameez with a
dupatta worn over her shoulders (and lightly over her head if you like),
so she clearly reads as a schoolgirl in uniform.

LEFT scene (FINDING): she sits at a wooden desk surrounded by crumpled
paper balls (irregular, crinkled shapes with fold lines, clearly paper:
nothing round with lines that could read as clocks). In front of her, a
sketch map covered in crossed-out route lines in terracotta. She chews
her pencil with comic puzzlement: raised eyebrows, one eye squinting,
mouth pulled to one side. Not angry, not distressed. A small terracotta lantern icon in the top
corner of this panel.

RIGHT scene (CHECKING): the same girl, relaxed, leaning back, running her
pencil down a short column of numbers on a single tidy sheet, a cup of
chai beside her. A small green tick icon in the top corner of this panel.

Leave a clear strip under each scene for an Urdu caption. No words in the
image.
```

## 1.6 Three icons: find, check, true

Small strip of three. These icons return in later chapters, so they must
be simple and consistent.

```text
A row of three small, simple spot illustrations of equal size, like icons
with a bit of scene. Each must read clearly at 3 cm wide.

1. FINDING (terracotta): a hand, with visible wrist and the cuff of a
   kameez sleeve, grips the lantern's top handle from above and holds a
   terracotta lantern over a dark, unlit map; only the lantern's small
   circle of light shows part of the map. The hand must look natural and
   attached to an arm coming in from the edge of the frame.
2. CHECKING (green): a hand with a pencil drawing a green tick next to a
   short sum.
3. WHAT IS TRUE (saffron): the same map, now fully lit by a saffron
   morning sun rising behind it, with a route already lying on it,
   untouched, as if it had always been there.

Panels 1 and 3 show the identical folded map (same shape, same dots,
same route position); only the light changes. Flat, minimal, ink outlines.
No words. Also export each icon on its own, without background, for reuse.
```

## 1.7 The puzzle is everywhere

Full width strip, three panels. Landscape, about 3:1.

```text
Full-width strip of three equal panels, landscape (3:1), showing that
route puzzles are part of everyday life in Pakistan.

Panel 1: a yellow school van stopped in a narrow residential street in the
early morning; four or five children in school uniform (boys and girls,
with school bags) climbing in or waiting in line, a driver checking a list.

Panel 2: a delivery rider on a MOTORBIKE (a small 70cc-style
motorcycle with an engine and exhaust, not a bicycle) weaving through a busy bazaar
lane, a parcel box on the back, shop signs (no readable text) and hanging
goods around him.

Panel 3: a Pakistani truck covered in bright, richly detailed truck art
(painted panels, floral and geometric borders, a decorated wooden crown
over the cab, hanging chains and bells at the bumper), this is the
signature image of the strip, driving
on the GT Road at dawn, mist over fields, the sun low and saffron.

Each panel has a faint dotted terracotta line hinting at a route through
the scene. Consistent style and light across all three. No words.
```

## 1.8 Lahore (P) inside Punjab (NP)

Small diagram.

```text
Small, simple diagram that looks like a playful map rather than a maths
textbook figure.

A large rounded region (green fill tint, green outline, with a small green
tick icon) standing for NP, labelled later as Punjab (NP). Inside it, a
smaller rounded region (terracotta tint, terracotta outline, with a small
lantern icon) standing for P, labelled later as Lahore (P).

Inside the large region but outside the small one: a single small dot
for Faisalabad with a big, friendly question mark floating over it, drawn
in ink on a plain cream disc (not saffron: saffron means "true").

Do not draw the real shapes of Punjab or Lahore: these are soft schematic
blobs. Leave space beside each region and the dot for Urdu labels. No
words in the image.
```

## 1.9 Closing: the rooftop at night

Half page, chapter close. Portrait, about 4:5.

```text
Chapter-closing illustration, half page, portrait (4:5).

Night on the flat rooftop of a house in an old city neighbourhood. Water
tanks, a satellite dish, a kite whose string is snagged on an overhead
wire so it hangs there, the silhouettes of
neighbouring rooftops. Deep ink-blue sky full of stars.

A young person (teenager, any gender) in shalwar kameez sits cross-legged
on a charpai, seen from the side or three-quarter back, head tilted up,
face turned towards the stars, thoughtful and calm. Not facing the viewer,
not looking down. A notebook lies
open on their lap: on the page, a simple hand-drawn sketch of eight dots
joined by a single route (no country border). A small saffron lamp or the
glow from a stairwell door gives warm light to the scene; the glow and the
light on the floor are soft saffron tints, never grey or brown.

Mood: quiet wonder, an open question, not an answer. No words.
```

---

## Round 2: revision prompts

Use these in the same Claude Design project, with the round 1 image open,
to change only what the review found (`notes/illustrations.md`). The full
prompts above already include these fixes, for starting from scratch.

### 1.1 revision

```text
Keep the composition, palette and the salesman exactly as they are.
Change only the background people: give each a simple face (eyes, mouth)
and clear Pakistani dress. Make one an older man in a Jinnah cap and one a
woman in a chador. Add a little bright truck-art trim along the coach's
side. Export SVG and PNG.
```

### 1.4 revision

```text
Keep everything as it is. Add a small green direction arrow on every leg
of the route, following the order Lahore → Multan → Sukkur → Karachi →
Gwadar → Quetta → Islamabad → Peshawar → Lahore.
```

### 1.5 revision

```text
Keep the two-panel layout, desks, icons and caption spaces.
1. Replace the round "paper balls" (they read as clock faces) with clearly
   crumpled paper: irregular crinkled shapes with fold lines.
2. Left panel: change her expression from angry to comic puzzlement:
   raised eyebrows, one eye squinting, mouth pulled to one side, pencil
   in her mouth.
3. Both panels: make her read clearly as a schoolgirl in uniform: white
   shalwar kameez, dupatta over her shoulders (lightly over the head is
   fine), not a hood.
```

### 1.6 revision

```text
Keep panels 2 and 3. Redraw panel 1 only: a natural hand, with wrist and
the cuff of a kameez sleeve coming in from the top edge, grips the
lantern's handle from above. Then make the folded map in panel 1 the same
shape, dots and route position as the map in panel 3; only the light
differs (dark with a lantern pool of light vs fully lit by the sun).
```

### 1.7 revision

```text
Keep the three-panel layout, palette and the dotted route line.
Panel 1: show four or five children in school uniform (boys and girls,
school bags) climbing into the van or waiting in line.
Panel 2: replace the bicycle with a small motorbike (engine, exhaust,
fuel tank); keep the parcel box and rider.
Panel 3: make the truck art much richer: painted panels, floral and
geometric borders, a decorated wooden crown over the cab, chains and
bells hanging at the bumper.
```

### 1.8 revision

```text
Keep everything. Change only the disc behind the question mark from
saffron to plain cream with an ink outline.
```

### 1.9 revision

```text
Keep the night sky, rooftops, charpai, water tanks and doorway.
1. Turn the young person to a side or three-quarter back view, head tilted
   up, face towards the stars; the notebook with the route stays on
   their lap.
2. Replace the grey halo round the door and the brown light on the floor
   with soft saffron tints.
3. Make the kite hang from the overhead wire, its string snagged on it.
```
