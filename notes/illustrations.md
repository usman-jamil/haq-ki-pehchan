# Illustrations

Every illustration and figure in the booklet, so the illustrator has one
list to work from. The full brief for each sits in the chapter file where
the illustration appears.

## On hold (14 December 2026)

At the author's request, the illustrations were taken out of the chapters
until the text is complete. Pictures will then be chosen afresh from the
content. Every row in the list below that is not named here is **on hold**:
its brief is no longer in a chapter file, and its files stay in
`en/illustrations/` and `en/figures/` so nothing is lost. The briefs can be
recovered from git (the chapter files before commit "chapters: take the
illustrations out for now").

Still in the text, after the revision of 16 December 2026
(`notes/reviews/revision-proposal-2026-12.md`): the summary diagrams left
the introduction and sit in the chapters they explain. The `ch5-*`
figures and the chapter 5 illustrations left the text with the social
argument; their files and scripts are kept.

| ID | Where | Kind | Subject | File |
| --- | --- | --- | --- | --- |
| 1.2 | Chapter 1 | Figure | Eight cities on the map; the puzzle needs it | `en/figures/ch1-map-cities.svg` |
| 1.3 | Chapter 1 | Figure | Distance chart; the puzzle needs it | `en/figures/ch1-distance-chart.svg` |
| 2.1 | Chapter 2 | Figure | The three layers (was I.1, before that 2.6). Middle relabelled "Checked (step by step)"; note "if the rules never prove anything false" on the outer border; caption "A picture of how the ideas sit, not a theorem" | `en/figures/ch2-three-layers.svg` |
| 3.1 | Chapter 3 | Figure | The bridge (was I.3, before that 3.6); wording unchanged | `en/figures/ch3-bridge.svg` |
| 6.1 | Chapter 6 | Figure | Beyond proof and beyond comprehension (was I.6, before that 6.3). Star "Beyond proof, recognised for a reason"; right label "Beyond comprehension: held by many, not a theorem" | `en/figures/ch6-step.svg` |
| 7.1 | Chapter 7 | Figure | The path as seven stepping stones (was I.2, before that 6.2). Stone 3 "Rules cannot prove they are consistent"; stone 5 "A method's limit is not truth's limit", "Argued"; stone 6 "Some truth may be beyond comprehension", "Widely held"; stone 7 "Signs could point to a Creator" (second brief) | `en/figures/ch6-path.svg` |
| 7.2 | Chapter 7 | Figure | Common ground, two readings (was I.7). Middle item "No such system proves its own consistency"; believer box "Signs of a Creator, recognised, not comprehended" (second brief) | `en/figures/ch7-readings.svg` |
| 7.3 | Inside back cover | Figure | Bookmark with the five questions: "What do I recognise, and why?"; "Where does recognition come from?"; "Can I recognise what I cannot comprehend?"; "Where does my method stop?"; "What would change my mind?" | `en/figures/ch7-bookmark.svg` |

Dropped from the text on 16 December 2026 (social argument removed;
files kept, nothing deleted): I.4 measured and not measured
(`ch5-measured.svg`, was 5.2), I.5 the parallel of mathematics and life
(`ch5-parallel.svg`, was 5.5), and illustrations 5.1 (hospital ward),
5.3 (desk of instruments) and 5.4 (motorbike and blank signpost). The
figure and illustration IDs in the rounds below are historical: the
chapter illustrations will be chosen afresh when the text is complete.
The Urdu copies in `ur/figures/` of 2.1, 6.1, 7.1, 7.2 and 7.3 still
carry the old labels and must be redrawn before the Urdu is typeset.

The style rules below apply when illustrations return.

## Style rules

- Illustrations are there to draw the reader in, and each must serve the
  text it sits beside.
- People wear Pakistani dress (shalwar kameez, kurta, waistcoat, sherwani,
  dupatta, chador, Jinnah cap, school uniform) and appear in Pakistani
  settings: homes, rooftops, bazaars, schools, bus terminals, trucks.
- Humour is warm, never mocking. No group, region, sect or family role is
  made a butt of the joke.
- Show a mix of boys and girls, cities and towns.
- Any map of Pakistan uses the outline from the current official map of
  Pakistan issued by the Survey of Pakistan, including its depiction of
  Jammu and Kashmir. The generated SVGs carry city dots only; the
  illustrator adds the border, and the artwork is checked against the
  official map before printing (fact-check F38).
- Full colour, using only the four-colour palette and its tints in
  `notes/design.md`. Finding, checking and what is true always use their
  colour and icon (terracotta lantern, green tick, saffron sun).
- Diagrams (`Figure`) are drawn in `en/figures/` as SVG by scripts in
  `tools/` (chapter 1: `tools/ch1_figures.py`; chapter 2: `tools/ch2_figures.py`;
  chapter 3: `tools/ch3_figures.py`). Their English
  labels are replaced with Urdu for the printed edition.

## Prompts for Claude Design

Ready-to-paste prompts, one file per chapter, in `notes/prompts/`
(chapter 1: `notes/prompts/ch1-claude-design.md`; chapter 2:
`notes/prompts/ch2-claude-design.md`; chapter 3:
`notes/prompts/ch3-claude-design.md`; chapter 4:
`notes/prompts/ch4-claude-design.md`; chapter 5:
`notes/prompts/ch5-claude-design.md`; chapter 6:
`notes/prompts/ch6-claude-design.md`; chapter 7:
`notes/prompts/ch7-claude-design.md`). Each file starts with a
shared style block that carries the rules above.

## Status values

`brief` (described only), `sketch`, `final`. Sketches and restyles live in
`en/illustrations/ch<N>/`. Diagrams in `en/figures/` start
at `draft`.

## List

| ID | Ch | Kind | Subject | Size | Status |
| --- | --- | --- | --- | --- | --- |
| 1.1 | 1 | Illustration | Salesman at a bus terminal tracing a route on a wall map of Pakistan | full width | sketch |
| 1.2 | 1 | Figure | Eight cities on the map (`ch1-map-cities.svg`); outline from the official map | half page | draft |
| 1.3 | 1 | Figure | Distance chart, road-atlas style (`ch1-distance-chart.svg`) | half page | draft |
| 1.4 | 1 | Figure | The friend's route with leg distances (`ch1-friends-route.svg`) | half page | dropped (cut list: the route is in the text; reading the chart is the exercise; the files stay) |
| 1.5 | 1 | Illustration | Finding (crumpled paper, crossed-out map) vs checking (adding a column) | half width | dropped (cut list: figure 1.6 says it; the files stay) |
| 1.6 | 1 | Illustration | Three small drawings: lantern over a dark map, ticking a sum, map in morning sun | small strip | sketch |
| 1.7 | 1 | Illustration | School van, delivery rider in a bazaar, truck with truck art on the GT Road | full width strip | dropped (cut list: the "It is everywhere" section is cut; the files stay) |
| 1.8 | 1 | Illustration | Lahore (P) inside Punjab (NP), Faisalabad with a question mark | small | sketch |
| 1.9 | 1 | Illustration | Rooftop at night, charpai, stars, notebook with a route sketched | half page | dropped (cut list: pictures cut to about three a chapter; the files stay) |
| 2.1 | 2 | Illustration | College classroom, ceiling fans, teacher stepping back from one line on the blackboard, students leaning in | full width | sketch |
| 2.2 | 2 | Illustration | Printing press in a book bazaar: a ticked stack of proofs, and behind it a far larger saffron hillside of truth | half page | dropped (cut list: figure 2.6 carries the idea; the files stay) |
| 2.3 | 2 | Illustration | Truck art tailboard carrying "This sentence is false"; puzzled boy on a motorbike behind | half width | sketch |
| 2.4 | 2 | Figure | The two cases of "This statement cannot be proved" (`ch2-two-cases.svg`) | half page | draft |
| 2.5 | 2 | Illustration | Patching a leaking rooftop water tank; a new drip starts below each patch | half width | sketch |
| 2.6 | 2 | Figure | Three nested layers: found, checked (proved), true; "unknown" and "No one set of rules reaches all of it" (`ch2-three-layers.svg`; relabelled after review M6, updated; inner label "Found quickly" after should-fix S2) | half page | draft |
| 3.1 | 3 | Illustration | Clock tower in an old bazaar: a watch repairer sets a wristwatch by the tower, while the caretaker up in the tower sets the great clock by the radio | full width | sketch |
| 3.2 | 3 | Illustration | Old city at dusk from above: a handcart man lost at a fork, a girl on a rooftop seeing the lanes, a boy on a taller rooftop seeing what she cannot | half page | dropped (cut list: too much in one picture; the files stay) |
| 3.3 | 3 | Figure | The eight subsets of {Lahore, Quetta, Gwadar} as small bags, empty to full (`ch3-subsets.svg`) | half page | dropped (cut list: Cantor removed from ch3; the files stay) |
| 3.4 | 3 | Illustration | Classroom: students pass slips forward; the teacher fans them out and writes one new slip | half width | dropped (cut list: Cantor removed from ch3; the files stay) |
| 3.5 | 3 | Figure | The slips as a grid: own-name squares shaded corner to corner, the teacher's slip flipping each one (`ch3-slips.svg`) | half page | dropped (cut list: Cantor removed from ch3; the files stay) |
| 3.6 | 3 | Figure | The three layers; the bridge "Whatever checks out is true" is the border of "checked" itself, which cannot be proved from inside; an eye outside marks "assumed from outside"; "? unknown" between found and checked (`ch3-bridge.svg`) | half page | dropped (cut list: the bridge section is now two sentences; the files stay) |
| 3.7 | 3 | Illustration | College notice board; one bordered notice, a student reading it unconvinced (the ch3 puzzle) | half width | sketch |
| 4.1 | 4 | Illustration | Mobile-phone market: a repairer and a young man studying a phone stuck on a loading circle | full width | sketch |
| 4.2 | 4 | Figure | How Ulta works: asks the checker about a program reading itself, then does the opposite (`ch4-ulta.svg`) | half page | draft |
| 4.3 | 4 | Figure | Two kinds of limit: a long but finite list of routes, and a road ending at a barrier (`ch4-two-limits.svg`); headings "Limits of time" and "Limits that time does not touch" after should-fix S6 | half page | draft |
| 4.4 | 4 | Illustration | Village courtyard at night: a small oil lamp and a lantern held high; the larger circle of light has a longer edge | half width | dropped (cut list: the circle-and-edge paragraph is cut; the files stay) |
| 4.5 | 4 | Figure | The three layers: "found" grown by AI, the gap to "true" unchanged and labelled as in 2.6 (`ch4-ai-layers.svg`; relabelled to match 2.6) | half page | dropped (cut list: "Back to the three layers" is now three sentences; the files stay) |
| 5.1 | 5 | Illustration | Hospital ward at night: a bedside monitor measuring an old man's pulse, and a young woman holding his hand | full width | sketch |
| 5.2 | 5 | Figure | Two columns: measured readings, and things lived by with no instrument (`ch5-measured.svg`) | half page | draft |
| 5.3 | 5 | Illustration | A student's desk of measuring instruments around a blank card ("Cruelty is wrong") | half width | dropped (cut list: figure 5.2 shows the same thing; the files stay) |
| 5.4 | 5 | Illustration | Young man on a new motorbike at a fast road junction, looking up at a signpost with blank arms | half page | sketch |
| 5.5 | 5 | Figure | A parallel, not a proof: proved inside true (mathematics) beside measured inside what we live by (life) (`ch5-parallel.svg`) | half page | draft |
| 6.1 | 6 | Illustration | Cholistan desert at night: an old camel herder by a thorn fire, a girl lying back looking at the Milky Way | full width | brief |
| 6.2 | 6 | Figure | The path as seven stepping stones, each with its standing: unproven, proven (three), a parallel, widely agreed, a step of faith (`ch6-path.svg`; seventh stone added after review M2, Claude Design to update) | half page | draft |
| 6.3 | 6 | Figure | Beyond proof (Gödel's statement, understood) and beyond comprehension (the part of "true" outside what we can understand) (`ch6-step.svg`; label changed after review M2, Claude Design to update) | half page | draft |
| 6.4 | 6 | Illustration | An evening mushaira in a courtyard: listeners recognise a poem none of them could have written | half width | dropped (review M8: the human poet argues against the text; the files stay in `en/illustrations/ch6/`) |
| 7.1 | 7 | Illustration | A college lawn in late afternoon: five students in a loose circle, mid conversation, asking and disagreeing | full width | brief |
| 7.2 | 7 | Figure | Common ground, two readings: the proven results as a shared base, two equal paths to two readings, "You decide" (`ch7-readings.svg`) | half page | draft |
| 7.3 | 7 | Figure | Bookmark card with the five questions to carry (`ch7-bookmark.svg`); moved to the inside back cover; question 4 (machines) cut | small | draft |
| 7.4 | 7 | Illustration | Evening in a long-distance coach: a young man by the window, a closed booklet on his knee, fields and a canal passing | half page | brief |

## Review of the chapter 1 sketches

Made with Claude Design from `notes/prompts/ch1-claude-design.md` (PNG,
RGB). Files in `en/illustrations/ch1/`. Checked against the briefs and
`notes/design.md`. Round 1 was reviewed first; round 2 applied the
revision prompts and replaced the round 1 files.

| ID | Round 2 result | Still open |
| --- | --- | --- |
| 1.1 | Fixed: woman in chador, faces on background people, truck-art trim on the coach | The man by the chai stall still has his arm across his face; minor |
| 1.2 | Unchanged (not revised). Layout reference; the SVG stays the source | None |
| 1.3 | Unchanged (not revised). All 28 distances match `tools/ch1_route.py` | None |
| 1.4 | Not fixed: the new arrows sit under the distance labels, so only one shows | Resolved in the source instead: `ch1-friends-route.svg` now has an arrow on every leg, clear of the labels. Use the SVG |
| 1.5 | Fixed: crumpled paper, comic puzzled face, dupatta worn as school uniform | None |
| 1.6 | Fixed: panels 1 and 3 show the same map and route | The hand in panel 1 is still stiff; acceptable at icon size |
| 1.7 | Fixed: motorbike, five children, rich truck art with crown, flowers and chains | All five children look like girls; the brief asks for boys and girls. The van's open door is a dark grey outside the palette |
| 1.8 | Fixed: plain cream disc behind the question mark | None |
| 1.9 | Fixed: looking up at the sky, saffron light, kite snagged on the wire | None |

## Review of the chapter 2 sketches

Round 1, made with Claude Design from `notes/prompts/ch2-claude-design.md`
(PNG, RGB). Files in `en/illustrations/ch2/`. The chapter 1 lessons held:
text panels stayed blank, faces are visible, icons match 1.6.

| ID | Verdict | Fix in the next round |
| --- | --- | --- |
| 2.1 | Keep | Board panel blank, teacher and reactions good. Minor: fan blades are a neutral grey; no student is whispering |
| 2.2 | Keep | The size contrast between the ticked stack and the sunlit hillside reads at a glance. Minor: shelf sides are neutral grey |
| 2.3 | Redo detail | A stray curved mark floats above the truck. The "thinking" loop sits beside the truck's wheel instead of above the boy. The boy looks sideways, not up at the panel |
| 2.4 | Redo detail (meaning) | A green tick was added to "Then what it says is true". Green tick means checked or proved, and the point is that this statement is true but NOT proved. Remove it, and make the box outline ink. The SVG source had the same slip in a green outline; fixed in `tools/ch2_figures.py` |
| 2.5 | Redo pose and colour | The kneeling pose is awkward: one leg stretches back into the bucket. Shalwar, bucket, pipe, pigeons and walls are neutral grey; use ink tints |
| 2.6 | Keep | Matches the SVG; icons match 1.6 |

For print: ask for SVG or PDF exports where possible (these are flat,
vector-style drawings), or PNG at 300 dpi at the final printed size.

## Review of the chapter 3 sketches

Round 1, built on a Claude Design canvas ("Haq ki Pehchan, chapter 3
illustrations") from `notes/prompts/ch3-claude-design.md` and the Urdu
Booklet design system. Unlike chapters 1 and 2, the artwork is drawn as
SVG by scripts in `tools/ch3_illustrations/`, so each file in
`en/illustrations/ch3/` comes as SVG (vector, for print) and PNG (2x).
Figures 3.3, 3.5 and 3.6 are restyles; the sources in `en/figures/` are
unchanged, and the dots in 3.5 were checked against `ch3-slips.svg`.

| ID | Result | Open |
| --- | --- | --- |
| 3.1 | Chain reads at a glance: a dotted line of sight runs from the wristwatch to the tower clock, and the caretaker holds the radio to his ear with sound marks, one hand on the mechanism. No lantern, tick or sun; shop signs blank | At full width the caretaker's head is about 3 mm high; check on a printed proof. The customer's hands on her chador are stiff |
| 3.2 | Three levels: man with fruit cart at a fork, girl on the parapet, boy on a taller roof behind, stairway hut behind the girl. The way out is a lane that opens onto a wider road with a rickshaw | The high view is schematic: the lanes read more as a grid than as winding lanes |
| 3.3 | Eight drawstring bags, ink tints only; the empty bag is slumped and labelled "(empty)" | None |
| 3.4 | Slips pass along each bench toward the teacher at chest height, so no arm crosses a face. Girls in white with white dupatta and braid; boys in pale blue-grey, one in a cap. Board and slips blank | The teacher's writing arm is long; minor |
| 3.5 | Grid unchanged; each row drawn as a paper slip; teacher's slip outlined heavily | None |
| 3.6 | Redrawn after review. The first version ran an arrow from "Checked" out into the outer ring, which could read as "proved things become unproved truths". The bridge is now the green border itself, drawn thick in ink, with the label and the eye both pointing at it. The "? unknown" marker from 2.6 is restored. Both `tools/ch3_figures.py` and `tools/ch3_illustrations/figures.py` changed; PNG re-rendered at 2x | None |

Round 2 is prepared in `notes/prompts/ch3-claude-design.md` ("Round 2:
revision prompts") for 3.1, 3.2 and 3.4. Its main subject is colour: all
round 1 colours are mixes of the palette, but blending ink into terracotta
and saffron for large areas gives muddy browns, and large light-ink areas
read as grey on cream. Chapters 1 and 2 mostly use clean single-colour
tints. The shared style blocks of all three chapters now say so.

### Round 2 result

Built from the round 2 prompts by changing the scene scripts in
`tools/ch3_illustrations/` (`clock_tower.py`, `rooftops.py`,
`teachers_slip.py`); SVG and PNG (2x) in `en/illustrations/ch3/`
regenerated, and the same three artboards replaced on the chapter 3 canvas.
No change to 3.3, 3.5 or 3.6.

| ID | Result | Open |
| --- | --- | --- |
| 3.1 | Walls and tower in cream and light saffron tints; balconies, shutters and table in terracotta tints; shop interiors pale green or saffron; street light saffron; window glass a small ink tint. Door and caretaker drawn at twice the size (head now twice as high), radio and sound marks with him. Customer: one hand holds the chador edge at the chest, the other hangs relaxed from a white cuff | Grey beards (light ink tint) kept as hair colour |
| 3.2 | Dusk sky from saffron at the horizon to pale terracotta; roofs and walls in cream, saffron and terracotta tints; lit windows in saffron; long soft shadows in a light ink tint. Lanes redrawn as winding saffron paths: the man's fork, a left lane to a dead end, a lane that doubles back to him, and one way out round two bends to the road, where the rickshaw now passes. The boy is in profile, head tilted down towards the girl | The lower town is seen from almost straight above while the buildings behind are seen from the front; check it reads |
| 3.4 | Boys in white kameez with a dark sleeveless school sweater, one in a cap; girls unchanged. Teacher's table raised to waist height so her writing arm bends at the elbow with the hand on the slip. Desks and benches in terracotta tints, walls cream, floor light saffron | None |

### Review of round 2

The colour goal is met in all three: warm, light, and in step with
chapters 1 and 2.

| ID | Verdict | Still open |
| --- | --- | --- |
| 3.1 | Keep | Caretaker and radio now read clearly. Minor: the upper-floor windows and the tower's arched door are fairly large light-ink areas and still read as grey; a pale green or saffron tint would sit better. The relaxed hand reads as a separate hand poking out of the chador; tuck it in or let the chador cover it |
| 3.2 | Redo the lower town | Sky and colour are right, but the lanes are now a wide saffron ribbon laid over a flat tiled surface. There are no house walls along them, so nothing blocks the man's view and the point of the picture (from the lane you cannot see the way, from the roof you can) is lost. Keep the colours and the one way out; draw the lanes as narrow gaps between blocks of houses, as in round 1, but winding. This also resolves the mixed viewpoint noted above |
| 3.4 | Keep | Boys and girls are now easy to tell apart, the teacher's arm is natural, desks and floor are warm. None |

### Round 3 result (3.2)

Only the lower town of 3.2 was redrawn (`rooftops.py`); sky, colours,
background buildings, the girl, the boy and the road are unchanged. The
town is now blocks of houses seen from the same angle as the buildings
behind: each house shows its flat roof (cream and saffron tints, with a
few water tanks and washing lines) and one terracotta wall. The lanes are
the narrow gaps between the blocks, in deeper saffron, a little wider
than the cart. From the man's fork: a lane winding left and up to a dead
end, a lane that doubles back round a block to him, and a lane up to a
second fork, from which a short lane ends blind and the only way out
winds round two bends to the road, where the rickshaw passes. The man
stands at the fork between house walls with his cart in the lane behind
him. SVG, PNG and the canvas artboard updated.

| ID | Open |
| --- | --- |
| 3.2 | The man and cart are small (head about 2 mm at half page); check on a proof. The blocks are a regular grid; a few skewed blocks would look more like an old city |

## Review of the chapter 4 sketches

Round 1, built on a new Claude Design canvas ("Haq ki Pehchan, chapter 4
illustrations") from `notes/prompts/ch4-claude-design.md` and the Urdu
Booklet design system. As in chapter 3, the art is drawn as SVG by
scripts in `tools/ch4_illustrations/` (which reuse the chapter 3 drawing
helpers); each file in `en/illustrations/ch4/` comes as SVG and PNG (2x).
Figures 4.2, 4.3 and 4.5 are restyles; the sources in `en/figures/` are
unchanged, and their wording is kept word for word.

| ID | Result | Open |
| --- | --- | --- |
| 4.1 | Covered phone market in perspective: small shops with shelves of covers and boxes, hanging cables, blank signboards, tube lights, a few shoppers, the late-afternoon street at the far end. Repairer in waistcoat with a loupe pushed up, holding the phone at eye level; the customer, in pale green, leans in with a hand on the glass counter. The screen shows only a ring of ink dots, one darker. No lantern, tick or sun | The waistcoat is a dark ink area, which is allowed for clothing but heavy; the tools on the counter are small |
| 4.2 | Same boxes, arrows and words; light ink tint for the first, outcome and final boxes. The two outcome boxes match, with a loop arrow and a stop sign in ink | None |
| 4.3 | Two equal panels; alternating paper and light-ink cards shrinking to "…", a last card and a firm stop line; a road in light ink tint runs into a striped barrier | None |
| 4.4 | Night courtyard: mud wall and wooden door, charpai, hand pump, buffalo dozing by its trough. The woman on a stool in a green shawl with a clay diya (open saucer) and its small pool; the boy lifting the lantern (the 1.6 icon, larger) on a bamboo pole, its pool climbing the wall and touching the door, the trough and the buffalo's shadow. Inside each pool the scene is in daylight colours, outside in night ink, so the rims are crisp. Stars are tiny dots | Night ground and wall are large ink tints, as the brief asks for a deep ink-blue night. Faces are small at half width |
| 4.5 | Same frame, sizes, sun and tick as 3.6. Found grown: old border dashed inside, four terracotta arrows, label in terracotta with a leader ending in a dot. "? unknown" on the Found/Checked border; "proven gap" pill joined to the Checked/True border, with "No machine closes this gap" outside | None |

### Review of round 3 (3.2) and chapter 4 round 1

| ID | Verdict | Still open |
| --- | --- | --- |
| 3.2 | Keep. The point now reads: the lanes are gaps between house walls, the man at the fork cannot see over them, and from the girl's roof the one way out to the road is plain. One viewpoint throughout | Agree with the note above: the man and cart are small. On the final proof, enlarge them about 1.5 times. The regular grid can stay; it reads as a puzzle of lanes, which suits the picture |
| 4.1 | Redo the figures | The phone is drawn about three times the size of the repairer's head, which reads as a joke rather than a question. Both men's arms are far too long (the repairer's left arm bends down to the counter like a rope; the customer's hang to his knees), and the customer stands at the end of the counter, larger than the repairer. Keep the market, shelves, lights and colours. Draw the phone at its real size, and show the screen large in a round inset bubble beside it, joined by a thin line |
| 4.2 | Keep. Same boxes and words; outcome boxes equal | None |
| 4.3 | Keep. The list visibly ends; road and barrier calm | None |
| 4.4 | Keep the idea; fix three things | (1) The lantern pole runs across the boy's face: move the pole to his far side so his face is clear. (2) The woman's shawl is green, the checking colour, set against the boy's lantern (finding); that could read as "checking is the small light". Use a terracotta or cream shawl. (3) The lantern sits in a large round disc, like a badge on a stick: keep the glow but soften it into the light, not a hard disc. The two pools and their rims work well |
| 4.5 | Keep. Matches 3.6; only "Found" has grown; the proven gap and "No machine closes this gap" are clear | None |

### Round 2 result (4.1, 4.4)

Built from the round 2 prompts in `notes/prompts/ch4-claude-design.md` by
changing `phone_market.py` and `courtyard.py`; SVG, PNG (2x) and the two
canvas artboards updated. No change to 4.2, 4.3 or 4.5.

| ID | Result | Open |
| --- | --- | --- |
| 4.1 | Phone now real size in the repairer's raised hand, its screen shown enlarged in a round inset bubble joined by a thin ink line; inside, only the ring of ink dots. Both men at the same size and natural proportions: the repairer's other hand rests on the glass, the customer stands at the counter's end facing him, near hand on the counter, far arm relaxed. Counter shortened to make room | The customer stands at the end of the counter rather than behind it, so both faces stay visible. The repairer's eyebrows are hidden under the loupe band; his face reads calm rather than curious |
| 4.4 | Pole moved to the boy's right, held in both hands, clear of his face. The woman's shawl is terracotta over a cream kameez. The disc behind the lantern is replaced by a soft saffron glow that fades out over the wall | The boy's upper arm on the pole is long; minor |

### Review of chapter 4 round 2

| ID | Verdict | Still open |
| --- | --- | --- |
| 4.1 | Keep. The phone is real size and the inset bubble makes the loading circle read at once; both men now match in size, with faces clear. Leaving the customer at the end of the counter is fine | One small fix: the background shopper stands just under the repairer's raised elbow and, at that size, looks like a doll standing on the counter. Move him to the far end of the passage or remove him |
| 4.4 | Keep. The pole is clear of the boy's face, the shawl is terracotta, and the glow fades softly. The two pools and their rims carry the idea | The boy's arm on the pole is long (noted above); minor |

## Review of the chapter 5 sketches

Round 1, built on a new Claude Design canvas ("Haq ki Pehchan, chapter 5
illustrations") from `notes/prompts/ch5-claude-design.md` and the Urdu
Booklet design system. As in chapters 3 and 4, the art is drawn as SVG by
scripts in `tools/ch5_illustrations/` (reusing the chapter 3 drawing
helpers); each file in `en/illustrations/ch5/` comes as SVG and PNG (2x).
Figures 5.2 and 5.5 are restyles; the sources in `en/figures/` are
unchanged, and their wording is kept word for word. Only 5.5 carries
meaning icons, on its mathematics side.

| ID | Result | Open |
| --- | --- | --- |
| 5.1 | Night ward: window with the night outside, ceiling fan, curtained beds behind, the nurse in white with dupatta writing under the desk lamp's saffron glow. The old man with a white beard propped on pillows, calm; on his left the monitor on its stand with an ink pulse line and four plain bars for readings, and a drip line to his arm; on his right the young woman in a terracotta dupatta on a stool, holding his hand in both of hers. Floor and curtains pale green tints, walls cream, blanket terracotta tint | The joined hands are small for the idea they carry; a printed proof will show whether they hold their own against the monitor. The monitor frame is a light ink tint |
| 5.2 | Two equal panels; ink tints only; instruments redrawn (thermometer with scale marks, pulse, dial scale, ruler); dashed tiles empty | None |
| 5.3 | Desk seen from above at an angle under a daylight window: ruler, thermometer, kitchen scale with a dial, stopwatch (ticks only), rolled tape and pencil round a blank white card. The girl in white uniform and dupatta at the near edge, chin on her fist, puzzled | The stopwatch and pencil sit close to the card's edge; fine at half width |
| 5.4 | Evening junction: terracotta-to-saffron sky with no sun disc, city towers with lit windows, a flyover with light streaks, a wide road with lane dashes and soft traffic streaks, streetlights coming on. The young man on a new terracotta motorbike, helmet on his knee, phone with a simple map line, looking up at a tall post with five blank arms | The motorbike is simple and a little toy-like; the rider sits high on it. His look up to the signpost relies on the eyes alone |
| 5.5 | Same ellipses and pills as the source. Mathematics side with the sun and tick of 2.6; life side in ink only, light ink fill outside, cream inside, dashed pill. "Similar shape, not a proof" box on the dashed line | None |

### Review of chapter 5 round 1

| ID | Verdict | Still open |
| --- | --- | --- |
| 5.1 | Keep, with two fixes | (1) The desk lamp's glow is drawn as large concentric saffron circles behind the nurse's head. That reads as a sun, which means "true", or as a halo. Make it a soft cone of light falling down onto the desk. (2) The joined hands, the centre of the idea, are a small knot of circles. Draw them larger and clearer: her two hands wrapped round his one, at the front edge of the bed. The monitor (ink pulse, plain bars, no numbers) is right, and both sides get equal weight |
| 5.2 | Keep. Wording exact; dashed tiles empty; neither panel favoured | None |
| 5.3 | Keep | Minor: the girl's left arm sticks out sideways along the desk at a right angle. Let it rest naturally on the desk edge. The instruments, the blank card and her puzzled face carry the idea |
| 5.4 | Redo the rider | The blank signpost and the evening city work, with no sun disc. But the rider looks straight ahead, not up at the signpost, so the picture loses its one action: "where to?". The motorbike is toy-sized under him and he floats above the seat. Turn his head up and towards the signpost (three-quarter view, chin raised); draw the motorbike at real size with him seated on it |
| 5.5 | Keep. Same shapes, different colours; mathematics side with sun and tick, life side ink only with the dashed "A parallel" pill | None |

### Round 2 result (5.1, 5.3, 5.4)

Built from the round 2 prompts in `notes/prompts/ch5-claude-design.md` by
changing `ward.py`, `desk.py` and `signpost.py`; SVG, PNG (2x) and the
three canvas artboards updated. No change to 5.2 or 5.5.

| ID | Result | Open |
| --- | --- | --- |
| 5.1 | The round saffron glow behind the nurse is gone; a soft cone of pale saffron light falls from the lamp onto the desk. The joined hands are now larger, at the front edge of the bed: his darker hand lies across her lower hand, and her other hand closes over it, thumb along the top and three fingers curled over the back of his hand. Her arms reach naturally from the stool | The hands are still small against the whole frame (about a twelfth of its width); check on a proof that they read as the centre |
| 5.3 | Her left forearm now rests along the near edge of the desk, hand relaxed in front of her | None |
| 5.4 | Rider and bike redrawn: a street bike at real size with spoked wheels, engine, exhaust, tank, saddle and headlamp; the young man seated on the saddle, both feet on the ground, helmet on his knee, phone with a map line in his hand. His head is turned up towards the signpost in three-quarter view, chin raised, nose and eyes towards the blank arms | The bike frame is simplified; the far foot shows just behind the near one |

### Review of chapter 5 round 2

| ID | Verdict | Still open |
| --- | --- | --- |
| 5.1 | Keep. The round glow is gone; the lamp throws a soft cone onto the desk. The joined hands now read as hands holding hands | Agree with the note above: check on a printed proof that the hands carry the picture at full width |
| 5.3 | Keep. Her arm rests naturally | None |
| 5.4 | Keep. A real street bike, the rider seated on it, his head turned up towards the blank signpost | Minor: two rounded blobs hang in the scene, a solid terracotta one in the air beside his head and a pale green one at the foot of the signpost. If they are meant as passing cars, draw them as cars, smaller and further down the road; otherwise remove them |

### Chapter 6 sketches, round 1

Built from `notes/prompts/ch6-claude-design.md` by `tools/ch6_illustrations/`
(`desert.py`, `figures.py`, `mushaira.py`); SVG and PNG (2x) in
`en/illustrations/ch6/`, and a chapter 6 Design canvas with one artboard
each. The source figures in `en/figures/ch6-*.svg` are unchanged.

| ID | Result | Open |
| --- | --- | --- |
| 6.1 | Cholistan at night: low dunes in terracotta and saffron tints, three camels folded on the sand, a small thorn fire with a soft glow. The old herder in turban and chadar sits by the fire looking into it; the girl in kameez and dupatta lies back with her hands behind her head, face up to the sky. Most of the frame is ink sky with a soft Milky Way band and many small stars thinning to the edges, plus a few tiny four-point sparkles. No moon, crescent, beams or buildings | The figures are small against the sky (by design); check on a proof that both faces read. The girl is seen from above and side at once, a simplification |
| 6.2 | The six stones in a row, 1 to 5 ink tint with a darker side, 6 cream with a dashed outline after the dashed "a gap" line. Pills told apart by shape: outline, solid (three), dashed, dotted. Ink only; wording as in the source | None |
| 6.3 | The ink circle "What we can understand"; "True" overlaps it, solid saffron edge and pale fill inside, dashed edge and a fill fading to the right outside; a cream crescent on the left lies outside "True". Green "Proved" with the tick, the ink star "Beyond proof, yet understood", and the "Beyond comprehension?" label with a leader to a dot on the dashed edge. Labels moved off the boundary lines | None |
| 6.4 | An evening courtyard: two strings of plain bulbs between the walls, a neem tree, plain chairs at the back (an older man on one), striped durries, cups of chai. The old poet in a green sherwani and cap on a low platform with a bolster, one hand raised, eyes half closed. Nearest to us, the young woman with her eyes closed and a hand at her heart, and the young man in kurta leaning forward, looking up at the poet; four more listeners behind them. No words, lanterns or symbols | The poet is small at half width; check on a proof that his raised hand and half-closed eyes read |

### Review of chapter 6 round 1

| ID | Verdict | Still open |
| --- | --- | --- |
| 6.1 | Keep, with one fix. The sky carries the chapter: a quiet Milky Way, stars thinning into the dark, no moon, beams or symbols. The fire is the only light, and the herder reads well | The girl does not read as a girl lying on the sand looking up. Seen from straight above, her dupatta makes a diamond round her head, her raised elbows look like ears, and her face is turned sideways. Draw her from the side instead: lying back on the sand, knees bent, head on her hands, face in profile turned up to the sky, dupatta clearly round her head and shoulders |
| 6.2 | Keep. Standings told apart by shape; stone 6 after the gap, plain, not glowing | None |
| 6.3 | Keep. "True" overlaps "What we can understand" without matching it; the cream crescent, the solid and dashed edges, the star and the question mark are all right; nothing heavenly in the part beyond | Minor: "yet understood" runs very close to the circle's edge; nudge it left |
| 6.4 | Keep, with two fixes. The young woman with closed eyes and a hand at her heart carries the idea; plain bulbs, no lanterns, no words | (1) The poet's sherwani is green, the checking colour, on the one person whose words are being recognised. Use cream, ink or terracotta. (2) The sky is a flat grey-blue, which makes the evening dull; use a warm dusk gradient (terracotta to deep ink) so the bulbs glow |

### Chapter 6 round 2 result (6.1, 6.3, 6.4)

Built from the round 2 prompts in `notes/prompts/ch6-claude-design.md` by
changing `desert.py`, `figures.py` and `mushaira.py`; SVG, PNG (2x) and the
three canvas artboards updated. No change to 6.2.

| ID | Result | Open |
| --- | --- | --- |
| 6.1 | The girl redrawn from the side: lying on her back to the right of the fire, knees bent, both elbows up with her hands folded behind her head, her head in profile (forehead, nose, lips, chin) turned up to the sky, eye open. Her dupatta lies round the back of her head and over her shoulders. Everything else unchanged | The figures stay small against the sky; check on a proof that her profile reads |
| 6.3 | "Beyond proof, yet understood" and its star moved left and up, well inside the circle and clear of both the circle's edge and "Proved" | None |
| 6.4 | The poet's sherwani is now deep ink with saffron buttons; black cap and white beard kept. The sky runs from deep ink at the top to pale terracotta just above the wall, so the bulbs stand out against it | Where ink and terracotta meet, the gradient passes through a muted mauve band; check on a proof that it reads as dusk |

### Review of chapter 6 round 2

| ID | Verdict | Still open |
| --- | --- | --- |
| 6.1 | Keep. The girl now reads as lying on her back by the fire, knees bent, face in profile turned up to the sky, dupatta round her head and shoulders | Minor: her raised elbows make a tall narrow peak above her head; lower and widen them slightly if there is a later pass. Check on a proof that her profile reads at print size |
| 6.2 | Keep (unchanged from round 1) | None |
| 6.3 | Keep. "Beyond proof, yet understood" and its star sit well inside the circle, clear of every edge | None |
| 6.4 | Keep. The poet's sherwani is now deep ink, and the dusk sky runs from ink to pale terracotta, so the bulbs glow. The mauve band where the two meet reads as dusk | None |

All four chapter 6 visuals are accepted.

### Chapter 7 sketches, round 1

Built from `notes/prompts/ch7-claude-design.md` by `tools/ch7_illustrations/`
(`lawn.py`, `figures.py`, `coach.py`); SVG and PNG (2x) in
`en/illustrations/ch7/`, and a chapter 7 Design canvas with one artboard
each. The source figures in `en/figures/ch7-*.svg` are unchanged.

| ID | Result | Open |
| --- | --- | --- |
| 7.1 | Late afternoon on a college lawn: a long red-brick building with upper windows and a row of arches, a banyan with aerial roots to the right, long shadows on the grass. Five students in a loose open circle: front left, a young man with his chin on his hand; a young man leaning forward with open hands, asking; at the back, a young woman in a dupatta turning to look at him; opposite him, a young woman with her head tilted and one hand raised, disagreeing with a smile; front right, a young woman in a headscarf, smiling. Notebooks with plain covers, a bag, cups of chai. No words or symbols | The circle is open towards the viewer so every face shows; the students are small against the building, so check on a proof that the asking and disagreeing gestures read |
| 7.2 | The green common ground with the tick and its three results; one ink line rising and splitting into two mirror-image paths to two identical cream boxes; "You decide" between the paths. Both readings the same size, weight, height and colour. Wording as in the source | None |
| 7.3 | The bookmark card with a punched hole, "Questions to carry" with a short rule, and the six questions on two lines each, numbers in a lighter ink tint. Ink on cream only | None |
| 7.4 | Evening in a coach, seen across the aisle: three seats facing the way the coach is going. An older man in a cap dozing with his head against the seat; the young man in the middle, a closed plain booklet on his knee, turned to look out of the window at a distant village with a few lit windows; a woman in a chadar asleep. Curtains tied back, a luggage rack, a small reading light. Through the window: flat fields, a canal catching the last light, a line of trees, the sky from pale terracotta at the horizon to deep ink, a few faint stars. No sun, words or numbers | The young man is seen side-on, so his gaze reads from his head turn; check on a proof that he reads as thoughtful. The few faint stars are an addition the prompt did not ask for; remove them if unwanted |

### Review of chapter 7 round 1

| ID | Verdict | Still open |
| --- | --- | --- |
| 7.1 | Keep, with one minor fix. The setting is right (red-brick arches, banyan with aerial roots, long shadows) and the circle feels friendly and open. The young man asking, hands out, reads well | The young woman who disagrees reads as waving hello: a raised hand and a broad smile. Make the disagreement readable but friendly: palm turned outward at chest height, as in "wait, I'm not sure", head tilted, a small smile rather than a grin |
| 7.2 | Keep. The two readings are mirror images, ink only, equal in every way; green only on the common ground | None |
| 7.3 | Keep. Clean, generous spacing; looks worth keeping | None |
| 7.4 | Redo the young man's pose, and one colour fix. (1) He looks straight at the viewer, not out of the window, so the scene loses its point: a person thinking while the journey goes on. Turn his head and shoulders towards the window, face in profile or three-quarter view looking out at the village, eyes open. (2) The three passengers sit in identical poses in three separate seats, which reads like a waiting room. Seat him by the window in a pair of seats, with the dozing older man in the aisle seat beside him, and the woman in a chadar in the row in front or behind. (3) The luggage rack and the reading light are a neutral grey, which the style rules out: use an ink tint | Check that the village lights stay small and the sky has only a few faint stars |

### Chapter 7 round 2 result (7.1, 7.4)

Built from the round 2 prompts in `notes/prompts/ch7-claude-design.md` by
changing `lawn.py` and `coach.py`; SVG, PNG (2x) and the two canvas
artboards updated. No change to 7.2 or 7.3.

| ID | Result | Open |
| --- | --- | --- |
| 7.1 | The young woman in the green headscarf now holds one flat hand out at chest height, palm turned towards the young man asking ("wait, I'm not sure"); her other hand rests in her lap, her head is tilted, and her smile is small. Everything else unchanged | None |
| 7.4 | The young man and the older man now share a pair of seats: the young man in the window seat, a little further back, the older man in the aisle seat nearer to us, slumped with his arms folded and his head back against the seat, asleep. The woman in the chadar dozes in the row in front, her head against the window side, partly hidden by her seat back. The young man's head is drawn in profile, turned to the window, eyes open on the distant village; his hand rests on the closed booklet on his knee. The luggage rack and reading light are now a deep ink tint. The view, curtains and few faint stars unchanged | Seen side-on, the window seat sits slightly higher and smaller than the aisle seat to show depth; check on a proof that the pair reads as one row |

### Review of chapter 7 round 2

| ID | Verdict | Still open |
| --- | --- | --- |
| 7.1 | Keep. The young woman in the green headscarf now holds a flat hand out at chest height towards the young man asking: friendly disagreement, not a wave | None |
| 7.2 | Keep (unchanged from round 1) | None |
| 7.3 | Keep (unchanged from round 1) | None |
| 7.4 | Keep. The young man no longer looks at the viewer: in profile, eyes open, he looks ahead the way the coach is going, thoughtful, the booklet closed under his hand. The three passengers now differ in pose, and the rack and light are an ink tint. Seen from the side, the window is behind him, so looking ahead reads better than turning away to the glass; the brief in `en/07-open-questions.md` now says so | Minor, for a later pass only: the older man's folded arms are tangled, and his seat and the young man's read as two seats one behind the other rather than a pair. Neither blocks the picture |

All four chapter 7 visuals are accepted. Every chapter's illustrations
have now been accepted at least once; the minor cleanups still listed are
4.1 (background shopper), 5.4 (two stray blobs), 6.1 (the girl's elbows)
and 7.4 (the older man's arms, the seat pair).

### Front cover, round 1

Drawn by `tools/cover/cover.py`; SVG and PNG (2x) in
`en/illustrations/cover/`, and a cover Design canvas. Portrait, A5
proportion (800 x 1132).

| ID | Result | Open |
| --- | --- | --- |
| Cover | Title and subtitle exactly as in `README.md`, set in Nastaliq: the title large in cream at the top, a short saffron rule, the subtitle in two lines in pale saffron. Below, a night sky with a soft Milky Way band and many small stars; a young man in shalwar kameez stands on a city rooftop (parapet with round jaali openings, neighbouring roofs with water tanks and a few lit windows), holding a lantern low, its small pool of light on the roof, his face turned up to the sky. The lantern keeps its fixed meaning (finding): a small light searching under a sky far larger than it can reach. No other icons, no symbols | (1) The title is live text in Noto Nastaliq Urdu; the printer needs the chosen print font (Jameel Noori Nastaleeq or Noto Nastaliq Urdu, licence to confirm) or the text converted to outlines. (2) No author line; add one if wanted. (3) Check bleed and safe margins against the printer's cover template, and add a spine and back cover once the page count is fixed |

### Front cover, round 2

| ID | Result | Open |
| --- | --- | --- |
| Cover | The young man, his lantern and its pool of light are removed; the night sky, Milky Way, city roofs and rooftop are unchanged. The subtitle on the cover is now only its first line, ریاضی اور جدید تحقیق کی روشنی میں (colon dropped), slightly larger; the AI line is left off because only one chapter is about it | None. The shorter subtitle is now the booklet's subtitle everywhere: `README.md`, the settled decisions in `CLAUDE.md`, `notes/glossary.md`, the English draft's title page and the chapter 4 line that pointed to the cover's question |

### Front cover, round 3

| ID | Result | Open |
| --- | --- | --- |
| Cover | The city roofs are replaced by the Badshahi Mosque, Lahore, seen from the front across its courtyard: three white marble domes with finials, the central iwan with its great pointed arch and muqarnas niches, arcades on either side, corner turrets with chhatris, two front minarets, and a stretch of the enclosure wall. Red sandstone with white marble lines, and a light diamond mosaic over the stone and the courtyard paving. The courtyard has the ablution pool; no people. The night sky, Milky Way, title and subtitle are unchanged. At the foot, on an ink band, the note on who wrote the booklet, in Urdu, from "How this booklet was written" in `en/front-matter.md` | The Urdu note is a first translation and needs the proofreaders (`ur/review-log.md`). The front matter is still in draft, so the cover note follows it if it changes. The mosque is a recognisable building and a place of prayer: confirm the booklet's reviewers are content with it on the cover, given the rule against religious symbols inside the illustrations |

### Front cover, round 4

| ID | Result | Open |
| --- | --- | --- |
| Cover | The mosque is redrawn from a second photograph and made smaller, so its proportions stay true: a long low façade of five arches a side, the taller central iwan, three pale pinkish marble domes, slim turrets with chhatris, and a minaret at each end. Rainwater on the courtyard mirrors it, as in the photograph. The night sky, title and subtitle are unchanged. The note at the foot is shortened to two sentences and names only AI: اس کتابچے کے الفاظ AI نے لکھے ہیں۔ ان الفاظ کے پیچھے فکر محمد عثمان جمیل بھٹی کی ہے۔ | The proofreaders check the Urdu note. `en/front-matter.md` still names Claude and Anthropic inside the booklet; only the cover is shortened |

### Review of the front cover, round 4

| Point | Verdict | Open |
| --- | --- | --- |
| Craft | Strong. The title is large, clear and well set in Nastaliq; the subtitle on one line reads at once; the palette (ink sky, terracotta, saffron rules, cream type) matches the booklet. The mosque's proportions are true, and the reflection gives the lower half a calm weight | None |
| Subtitle | Right to shorten. Only chapter 4 is about AI, and the shorter line promises what the whole booklet delivers | None |
| Note on authorship | Clear and honest, and it agrees with `en/front-matter.md` (the cover says AI, the inside page names Claude) | Proofreaders to check the Urdu |
| The mosque | The one real question. The booklet is written for sceptical young readers and promises an invitation with no verdict; chapter 6 marks faith as a step the reader may or may not take. A mosque on the front tells the reader the destination before they open the book, and the readers most likely to put it down are the sceptics it is written for. It also sits against the illustration rule "no religious symbols", which the cover was never asked to keep but which every inside picture keeps. Round 1 (a figure with a lantern under a sky far larger than its light) carried the booklet's own idea: a small search under a truth larger than it can reach. Recommend the author decide this deliberately: keep the mosque if the cover is meant to reach readers who already believe; otherwise return to a sky-led cover with no building, or an everyday Pakistani scene under the night sky | Author's decision |
| Minor | The terracotta horizon line is the strongest line on the page and cuts the picture in two; a thinner or softer line would let the reflection join the building. The large empty band between subtitle and domes is fine on a print cover, where it gives the title room | For a later pass |

### Front cover, round 5

| ID | Result | Open |
| --- | --- | --- |
| Cover | The mosque is replaced, so the cover suggests no direction to a sceptical reader. K2 as seen from Concordia, at first light, made as a fine mosaic of small triangles whose colours follow the light and the rock, so the mountain reads as real and the mosaic stays in the background. The south face is a near-symmetrical pyramid: the long west ridge on the left, the Abruzzi spur and its shoulder on the right, rocky ribs and snow gullies between them, alpenglow on the summit pyramid and blue shadow below. Dark ridges frame it on either side, low moraine humps hide its foot, and the Godwin-Austen glacier with dark medial moraines runs towards the viewer. A lone explorer, about 30 px tall, stands on a rise of the foreground moraine with trekking poles and a pack, seen from behind, looking up. Title, subtitle and the two-line note are unchanged. Drawn by `tools/cover/cover.py`, which computes each layer's colours and cuts it into tesserae | The SVG is large (about 2.6 MB, some 30,000 tesserae); for print, export a high-resolution raster or PDF from it. The K2 silhouette follows photographs from Concordia but is drawn, not traced; check it against a reference photo before print |

### Review of the front cover, round 5

| Point | Verdict | Open |
| --- | --- | --- |
| Idea | Keep. This is the right cover. A small person looking up at something far larger than they can take in is the booklet's whole question, and it points nowhere in particular: believer and sceptic can both stand on that moraine. K2 is Pakistani, recognisable and neutral. The terracotta first light on the summit gives the page warmth without a sun or a glow from the sky | None |
| The mountain's foot | Fix. K2 ends in a near-straight horizontal edge about two thirds down, with a dark band below it and then the pale glacier, so the mountain seems to float. Let the dark side ridges and the moraine humps overlap its base with an irregular line, or carry the mountain's lower slopes down until they meet the glacier | Claude Design |
| The glacier | Minor. Its smooth pale shape reads as a lake, and the medial moraines as reflections. Narrowing it towards the mountain and roughening its surface would make it read as ice running towards the viewer | Claude Design |
| The explorer | Keep the figure; consider making it about one and a half times larger. At A5 the figure is about 3 mm tall, which is right for the idea but may disappear in print. Seen close, the silhouette with poles and pack is clear | Check on a printed proof |
| Corner | Fix. A small cream triangle shows in the top right corner of the PNG, outside the sky | Claude Design |
| Title, subtitle, note | Unchanged from round 4 and still good. The faint mosaic in the sky does not hurt the title's legibility | None |

The cover's files moved to `en/figures/cover.svg` and `en/figures/cover.png`; `tools/cover/cover.py` now writes there.

### Front cover, round 6

| ID | Result | Open |
| --- | --- | --- |
| Cover | The review's fixes. K2's foot: moraine humps of uneven height now overlap its base, and the shadow at its foot comes on gradually, so the mountain no longer ends in a straight edge. The glacier: it comes out narrow from a gap between the humps and widens towards the viewer, its edges under the feet of the side ridges; its surface has bands that crowd together with distance and eight dark moraine stripes that converge on K2, so it reads as ice, not a lake. The corner: an ink ground now lies under the whole picture, so no paper shows. The explorer is one and a half times larger (about 45 px, some 4.5 mm at A5) | Check the explorer's size on a printed proof |

### Front cover, round 7

| ID | Result | Open |
| --- | --- | --- |
| Cover | K2 a little lower, as the author asked: the mountain is squeezed towards its foot by 14%, so the summit drops from y 343 to about y 404 and its shape, ridges and light keep their proportions. More sky between the subtitle and the summit | None |

### Review of the front cover, rounds 6 and 7

| Point | Verdict | Open |
| --- | --- | --- |
| Cover | Accept. K2's foot now sits behind uneven moraine humps, so the mountain stands on the ground instead of floating; the glacier comes out narrow between the humps and widens towards the viewer, and reads as ice; no paper shows in the corner; the explorer is larger and reads clearly, poles and pack and all. Lowering K2 gives the subtitle room and puts the summit nearer the middle of the page, which steadies the whole cover | Minor: a thin pale horizontal line sits just left of the explorer's head and reads like a stick held out; remove it if it is not meant. Check the explorer and the Urdu note on a printed proof |

### After the review: figures 2.6, 6.2 and 6.3

| ID | Result | Open |
| --- | --- | --- |
| 2.6 | The ink pill that read "proven gap" now reads, on two lines, "No one set of rules" / "reaches all of it", as in `en/figures/ch2-three-layers.svg`. It is wider (156 x 46) and sits higher in the cream corner, its lower-left corner 15 px clear of the True ellipse; the leader still runs to the dot on the border between Checked and True. Everything else is unchanged. The figure now has an SVG, `en/illustrations/ch2/2.6-three-layers.svg`, drawn by `tools/ch2_illustrations/three_layers.py` from the Chapter 2 canvas artboard (also updated); it loads Noto Sans from Google Fonts, as the canvas did | None |
| 6.2 | Seven stones, as in `en/figures/ch6-path.svg`: 1 "Unproven" (ink outline); 2 to 4 "Proven" (solid ink); 5 "A parallel" (dashed); 6 "Some truth is beyond comprehension", "Widely agreed" (dash-dot), on an ordinary ink-tint stone before the gap; 7 "This could point to a Creator", "A step of faith" (dotted), on the cream stone with a dashed outline after the gap. Ink only; the five kinds of standing differ by outline. Stone 7 is plain, no glow. The figure is wider (1180) to hold seven stones at the same size; new caption | None |
| 6.3 | Only the label on the right: "Beyond comprehension:" (bold), "not a theorem,", "but hard to deny". Same leader and dot on the dashed edge of True | None |

### Review of 2.6, 6.2 and 6.3 after the full-draft review

| ID | Verdict | Open |
| --- | --- | --- |
| 2.6 | Keep. "No one set of rules / reaches all of it" on two lines, the pill clear of every boundary, its leader ending on the border between "Checked (proved)" and "True" | Figure 4.5 still says "proven gap" (the review named only 2.6). It reads correctly in chapter 4, but the two figures now name the same gap differently; align 4.5 if the author wants them to match |
| 6.2 | Keep. Seven stones in the right order; "Widely agreed" (dash-dot) before the gap and "A step of faith" (dotted) after it; five standings told apart by shape, ink only; stone 7 plain; caption as in the source | None |
| 6.3 | Keep. Only the right-hand label changed, to "Beyond comprehension: / not a theorem, / but hard to deny" | None |

### After the review: figure 4.5

| ID | Result | Open |
| --- | --- | --- |
| 4.5 | The ink pill that read "proven gap" now reads, on two lines, "No one set of rules" / "reaches all of it", styled like the pill in 2.6 (156 x 46, 13 px bold), as in `en/figures/ch4-ai-layers.svg`. Too tall for the saffron band, it moves up into the cream corner outside True, its lower-left corner clear of True's edge; its leader still runs to the dot on the border between Checked and True, and a short line still joins it to "No machine closes this gap", which moves right to sit beside it. Everything else unchanged | None |

### Review of figure 4.5 after the relabel

| ID | Verdict | Open |
| --- | --- | --- |
| 4.5 | Keep. The pill now matches 2.6 word for word and in style; its leader still ends on the border between "Checked (proved)" and "True", and the short line to "No machine closes this gap" is kept. Moving the pill up into the cream corner was the right way to make room | Minor: the pill's lower-left corner comes very close to True's outer edge, and "closes this gap" runs close to the right margin; check both on a proof |

### After the cut list: illustration 3.7 and figure 7.3

| ID | Result | Open |
| --- | --- | --- |
| 3.7 | New, for chapter 3's puzzle (a notice that says every notice on its wall is true). A cork notice board in a terracotta frame on a cream college corridor wall, a tube light above, a painted dado band and a tiled floor. Ten plain paper notices pinned in rows round the edge, and in the middle one larger notice with a bold ink border and a heavy heading bar. A student in a pale terracotta shalwar kameez, an ink cloth bag on his shoulder, stands at the right reading it: head tilted, fingers at his chin, one eyebrow raised. Lines stand for text; no readable words, and no lantern, tick or sun. Drawn by `tools/ch3_illustrations/notice.py` | The student's face is small at half width; check on a proof that "unconvinced" reads |
| 7.3 | Five questions, numbered 1 to 5; old question 4 ("Whose limits...") removed. The card is shortened from 640 to 580 high with the questions evenly spaced, as in `en/figures/ch7-bookmark.svg`. Style unchanged. It prints on the inside back cover | None |

### Review of 3.7 and 7.3 after the cut list

| ID | Verdict | Open |
| --- | --- | --- |
| 3.7 | Keep the idea and layout. The bordered notice in the middle stands out at once, no notice has readable words, and the hand at the chin with a frown reads as "unconvinced". No lantern, tick or sun | Redo the dress: the straight trousers and short V-neck top read as hospital scrubs, not shalwar kameez. Give him a knee-length kameez with side slits and a looser shalwar gathered at the ankle. Colour: the text lines on the notices, the strip-light end caps and the bag are neutral grey; use ink tints (`notes/design.md` has no neutral greys) |
| 7.3 | Keep. Five questions, evenly spaced, matching the source; card shortened to fit; ink on cream | None |

### Revision: illustration 3.7

| ID | Result | Open |
| --- | --- | --- |
| 3.7 | Dress redrawn: the short V-neck top and straight trousers read as hospital scrubs. The kameez now reaches the knee, with a round collar band, a short buttoned placket and a slit up each side showing the back panel; the shalwar is loose, with soft folds, gathered into a cuff at each ankle. The greys are gone: the text lines on the notices, the heading bar, the strip-light end caps and the bag are now ink lightened with its blue kept (`ink_light()` in `tools/ch3_illustrations/notice.py`), because `tint()` fades ink towards the warm paper and reads as neutral grey at low strength. The floor shadow now sits under the shoes. Layout, board, bordered notice, pose and expression unchanged | None |

### Review of 3.7, round 2

| ID | Verdict | Open |
| --- | --- | --- |
| 3.7 | Keep. He now wears a proper shalwar kameez: a knee-length kameez with a buttoned placket and side slits, and a loose shalwar gathered at the ankle. The greys are gone | Minor: the light tint on the notice lines and the strip-light caps reads as a fairly bright periwinkle blue rather than a soft ink tint. Acceptable; tone it down towards ink if it looks loud on a printed proof |

### After should-fix S2 and S6: figures 2.6 and 4.3

| ID | Result | Open |
| --- | --- | --- |
| 2.6 | The inner label reads "Found quickly". The lantern moves left so the lantern and label sit centred on the inner region, clear of its border and of the "?" marker. Everything else unchanged; rendered in Noto Sans as before | None |
| 4.3 | Headings now "Limits of time" (left) and "Limits that time does not touch" (right), centred over their panels and clear of the edges. Everything else unchanged | Fixed below |

### Revision: figure 4.3 colours

| ID | Result | Open |
| --- | --- | --- |
| 4.3 | The subtitles and "gets this far" notes, the shaded route cards and the road read as neutral grey: they were ink faded towards the warm paper with `tint()`. They are now ink lightened with its blue kept (`ink_light()` in `tools/ch4_illustrations/figures.py`, as in 3.7): notes #384F7F, cards and road #CDD6E9. Only 4.3 changes; 4.2 and 4.5 keep their colours | Checked below |
| 4.2 | Checked after 4.3: the four shaded boxes (top, the two outcomes, the bottom line) were `tint(INK, .1)`, #E5E2DB, and read as grey. They now use the same pale ink blue as 4.3, #CDD6E9. Nothing else changed | None |
| 4.5 | Checked after 4.3: no faded ink; every fill is a green, terracotta or saffron tint. Unchanged | None |

### Review of 2.6, 4.2 and 4.3 after the should-fix items

| ID | Verdict | Open |
| --- | --- | --- |
| 2.6 | Keep. The inner label reads "Found quickly", with the lantern beside it, both centred in the inner region and clear of its border and of the "?" marker. Everything else unchanged | None |
| 4.3 | Keep. Headings "Limits of time" and "Limits that time does not touch", centred and clear of the panel edges; the greys are now ink tints | None |
| 4.2 | Keep. Only the greys changed, to ink tints; wording and layout unchanged | None |
