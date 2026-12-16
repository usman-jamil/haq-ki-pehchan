# 1. A puzzle and a question

Status: draft

<!--
Role in the argument: the doorway (step A in OUTLINE.md). The reader feels
the gap between checking and finding with their own hands. P vs NP is
unproven and the text says so; nothing later rests on it.

Illustrations were taken out of the chapters on 14 December 2026, at
the author's request, until the text is complete; the files stay in
en/illustrations/ and en/figures/ (see notes/illustrations.md). The
booklet's diagrams sit in the chapters they explain (revision of 16
December 2026). Figures 1.2 and 1.3 stay: the puzzle needs the map and the distance chart.
-->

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

Done? If you did not find one, do not worry: that is the point. You
tried one order, added it up, swapped two cities, added it up again. Even
with eight cities it takes a while.

## Now check this one

A friend hands you this route and says: "Mine is under 3,500 km."

Lahore → Multan → Sukkur → Karachi → Gwadar → Quetta → Islamabad →
Peshawar → Lahore.

Is your friend right?

This time you did not have to think hard. You read eight numbers from the
chart and added them up. A minute, perhaps less.

## The gap grows

Why was finding so slow? Because the number of possible routes grows very
fast.

Start small. Suppose the salesman had only four cities: Lahore, Multan,
Islamabad and Peshawar. Starting and ending in Lahore, there are only
three different routes (a route and the same route driven backwards count
as one):

- Lahore → Multan → Islamabad → Peshawar → Lahore
- Lahore → Multan → Peshawar → Islamabad → Lahore
- Lahore → Islamabad → Multan → Peshawar → Lahore

Now add a fifth city, Sukkur. Each of the three routes has four legs, and
Sukkur can be slotted into any one of them. That makes 3 × 4 = 12 routes.
Add a sixth city: each of the 12 routes has five legs to slot it into, so
12 × 5 = 60. Each new city multiplies the count again:

| Cities | Routes |
| --- | --- |
| 4 | 3 |
| 5 | 12 |
| 6 | 60 |
| 7 | 360 |
| 8 | 2,520 |

So with eight cities there are 2,520 different routes. With patience you
could try them all.

Checking does not grow like this. For eight cities you added eight
numbers; for thirty cities you would add thirty. The work of checking
grows gently, one addition for each city. The work of trying every route
explodes.

With twenty cities there are about sixty thousand million million. A
computer that checks a billion routes every second would need about two
years to try them all.

With thirty cities, the same computer would need about ten thousand times
the age of the universe.

That does not mean the salesman is stuck. Clever methods have found the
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
*shortest* possible? That too is simply true or false. But adding up eight
numbers tells you nothing about the 2,519 other routes, and nobody knows a
quick way to check that a route is the shortest. So "is this route under
3,500 km?" and "is this the shortest route?" are different questions.
(On this map they happen to meet: the one route under 3,400 km is also
the shortest. With a different limit, they need not.)

The same three things appear with plain numbers. Is 1,001 a prime number,
or can it be split into smaller whole numbers multiplied together?

- **Finding.** You start dividing: by 2, by 3, by 5, by 7. It takes some
  trying before 7 works.
- **Checking.** If someone tells you "1,001 = 7 × 11 × 13", you can check
  it in a few seconds: 7 × 11 = 77, and 77 × 13 = 1,001.
- **What is true.** 1,001 was 7 × 11 × 13 before anyone divided anything.

So what we can find, what we can check and what is true are linked.
Whatever you find, you can check. Whatever checks out, if the checking
was done correctly, is true. But they are not the same thing, and the
distances between them are what this booklet is about.

## The question has a name

Is the gap between finding and checking a permanent fact, or have we
simply not been clever enough yet? Perhaps there is a method, waiting to be
discovered, that finds answers as quickly as we can check them.

Mathematicians gave the question a name. Here "quickly" has a precise
meaning: the work grows gently as the problem gets bigger, the way
checking a route did, one addition per city, and not explosively, the
way trying every route did. They call **P** the problems whose answers
can be *found* quickly, and **NP** the problems whose answers can be
*checked* quickly. Anything you can find quickly, you can also check
quickly: given a claimed answer, just find the answer yourself and
compare. So every P problem is also an NP problem. NP contains P.

But "contains" does not have to mean "is bigger than". Everyone who lives
in Lahore lives in Punjab. We know Punjab is bigger than Lahore because we
can point to someone who lives in Faisalabad. For P and NP, nobody has ever
pointed to a "Faisalabad": a problem that can be checked quickly but,
provably, cannot be solved quickly. Perhaps there is one. Perhaps there is
not. That is the whole question: **is P equal to NP?**

It has been open since 1971. In the year 2000 a mathematics institute named
seven famous unsolved problems in mathematics and offered one
million US dollars for each; this is one of them, and the prize is still
unclaimed.

Most researchers believe the answer is no: that finding really is harder
than checking. It certainly feels that way: you felt it yourself a few
minutes ago. Yet nobody, not the best mathematicians and not the
fastest computers, has been able to prove it. Belief is not proof.

So the question stays open, and nothing later in this booklet rests on it.
But it opens onto a larger question.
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
- A note on P and NP. Strictly, P and NP are defined for yes-or-no
  questions, such as "is there a route under 3,400 km?". NP means that
  when the answer is yes, there is something (here, the route itself)
  that lets you check the yes quickly. Finding the route and answering the
  yes-or-no question turn out to be equally hard for this problem.

## Claims to verify

See `notes/fact-check.md` rows tagged ch1.
