# 1. A puzzle and a question

Status: draft

<!--
Role in the argument: the doorway (step A in OUTLINE.md). The reader feels
the gap between checking and finding with their own hands. P vs NP is
unproven and the text says so; nothing later rests on it.

Illustration briefs are marked "Illustration 1.x". They are instructions
for the illustrator, not text for the reader. Full list and status:
notes/illustrations.md. Diagrams are drawn in en/figures/ by tools/.
-->

> **Illustration 1.1 (opening, full width).** A bus terminal in the early
> morning. A salesman in a cream shalwar kameez and brown waistcoat, a
> leather bag over his shoulder, stands in front of a large wall map of
> Pakistan, tracing a route with his finger. Around him, travellers with
> bags and bedding rolls, a chai stall, a coach being loaded.

A salesman lives in Lahore. His company wants him to visit seven other
cities: Islamabad, Peshawar, Quetta, Gwadar, Karachi, Sukkur and Multan. He
must visit each city once and then come home.

He can go in any order he likes. Which order makes the whole journey
shortest?

> **Figure 1.2 (diagram, half page).** The eight cities on the map of
> Pakistan: `en/figures/ch1-map-cities.svg`. The illustrator places the dots
> on an accurate outline of Pakistan taken from the official map.

To keep things simple, we measure distances in straight lines, as a bird
would fly. The chart below gives the distance between every pair of
cities, in kilometres.

> **Figure 1.3 (diagram, half page).** Distance chart, laid out like the
> chart in a road atlas: `en/figures/ch1-distance-chart.svg`.

## Try it yourself

Find a route that starts in Lahore, visits every other city once, returns
to Lahore, and is shorter than **3,400 km** in total.

Take a pencil. Draw on the map, add up the numbers, try again. Take your
time.

Done? Notice how you worked. You tried one order, added it up, changed two
cities round, added it up again. Perhaps you spotted a pattern that helped.
Even with eight cities it takes a while.

## Now check this one

A friend hands you this route and says: "Mine is under 3,500 km."

> **Figure 1.4 (diagram, half page).** The friend's route drawn on the map,
> with the distance written on each leg: `en/figures/ch1-friends-route.svg`.

Lahore → Multan → Sukkur → Karachi → Gwadar → Quetta → Islamabad →
Peshawar → Lahore.

Is your friend right?

This time you did not have to think hard. You read eight numbers from the
chart and added them up. A minute, perhaps less.

> **Illustration 1.5 (half width).** Two scenes side by side. Left: a girl
> in school uniform (white shalwar kameez, dupatta) at a desk, surrounded
> by crumpled paper and a map covered in crossed-out lines, chewing her
> pencil: "Finding". Right: the same girl, relaxed, adding a column of
> numbers with a cup of chai beside her: "Checking".

## The gap grows

With eight cities there are 2,520 different routes. With patience you
could try them all.

With twenty cities there are about sixty thousand million million. A
computer that checks a billion routes every second would need about two
years to try them all.

With thirty cities, the same computer would need about ten thousand times
the age of the universe.

That does not mean the salesman is stuck. People are clever, and so are the
methods they program into computers. Clever methods have found the
shortest route through tens of thousands of points. But nobody knows a
method that is sure to be fast for *every* map, however the cities are
scattered. And nobody has proved that no such method exists.

## Three different things

Look back at what you did, because three different things were going on.

**Finding.** Making a route under 3,400 km was slow work.

**Checking.** Testing your friend's route against 3,500 km was quick.

**What is true.** Before you picked up your pencil, it was already true or
false that a route under 3,400 km exists. The answer did not wait for you
to find it or to check it.

Now ask a different question about your friend's route: is it the
*shortest* possible? That too is simply true or false. But checking it is
not quick at all. Adding up eight numbers tells you nothing about the 2,519
other routes.

So what we can find, what we can check and what is true are linked.
Whatever you find, you can check. Whatever checks out is true. But they
are not the same thing, and the distances between them are what this
booklet is about.

> **Illustration 1.6 (small, a strip of three).** Three simple drawings in
> a row, each in its layer colour (see `notes/design.md`): a hand holding a
> terracotta lantern over a dark map ("find"), a hand ticking a sum in
> green ("check"), and the same map lit by a saffron morning sun, a route
> already lying on it ("true"). These three icons return in later chapters.

## It is everywhere

The same puzzle hides in ordinary life: the school van that collects
twenty children every morning, the delivery rider with a bag full of
parcels, the courier truck that leaves the depot at dawn. In each case,
checking a plan is quick, and finding a good one can be very slow.

> **Illustration 1.7 (full width strip, three panels).** A school van in a
> narrow street, children in uniform climbing in. A delivery rider on a
> motorbike in a busy bazaar lane. A truck covered in bright truck art on
> the GT Road at dawn.

## The question has a name

Is the gap between finding and checking a law of nature, or have we simply
not been clever enough yet? Perhaps there is a method, waiting to be
discovered, that finds answers as quickly as we can check them.

Mathematicians gave the question a name. They call **P** the problems
whose answers can be *found* quickly, and **NP** the problems whose answers
can be *checked* quickly. Anything you can find quickly, you can also check
quickly: just find the answer again and compare. So every P problem is
also an NP problem. NP contains P.

But "contains" does not have to mean "is bigger than". Everyone who lives
in Lahore lives in Punjab. We know Punjab is bigger than Lahore because we
can point to someone who lives in Faisalabad. For P and NP, nobody has ever
pointed to a "Faisalabad": a problem that can be checked quickly but,
provably, cannot be solved quickly. Perhaps there is one. Perhaps there is
not. That is the whole question: **is P equal to NP?**

> **Illustration 1.8 (small).** Two circles, one inside the other, drawn
> as a simple map: a small circle labelled Lahore (P) inside a large one
> labelled Punjab (NP), with a dot for Faisalabad and a question mark over
> it. Green for NP (checking), terracotta for P (finding).

It has been open since 1971. In the year 2000 a mathematics institute named
seven of the hardest unsolved problems in mathematics and offered one
million US dollars for each; this is one of them, and the prize is still
unclaimed. AI has begun to help with other problems that stood open for
decades. It has not solved this one.

Most researchers believe the answer is no: that finding really is harder
than checking. It certainly feels that way: you felt it yourself a few
minutes ago. Yet nobody, not the best mathematicians and not the fastest computers, has
been able to prove it. Belief is not proof.

> **Illustration 1.9 (closing, half page).** Night on a flat rooftop in an
> old city neighbourhood, water tanks and a kite caught on a wire. A young
> person in shalwar kameez sits on a charpai looking up at the stars, a
> notebook open on their lap with the map of Pakistan sketched in it and a
> route drawn through the cities.

So the question stays open, and nothing later in this booklet rests on it.
It is a doorway, not a foundation. But it opens onto a larger question.
Finding a route was slow and checking one was quick. Behind both stood a
third thing: what is true, whether or not anyone has found it or checked
it. How do we come to know what is true? That is the question that runs
through this booklet:

**Does the recognition of truth depend on proof?**

Hold that thought. The next chapter is about something that *was* proved,
and it is far more surprising.

*Answers are at the back of the booklet.*

## Answers (for the answers page)

- Try it yourself. Only one route is under 3,400 km (in either direction):
  Lahore → Islamabad → Peshawar → Quetta → Gwadar → Karachi → Sukkur →
  Multan → Lahore, 3,270 km. It is also the shortest of all 2,520 routes.
- Now check this one. Your friend is right: 310 + 380 + 370 + 470 + 730 +
  690 + 140 + 380 = 3,470 km, which is under 3,500 km. But it is not the
  shortest route.

## Claims to verify

See `notes/fact-check.md` rows tagged ch1.
