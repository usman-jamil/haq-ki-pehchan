# 3. Seeing from outside

Status: draft

<!--
Role in the argument: the second pillar (step C in OUTLINE.md, first half;
chapter 4 adds machines). No system of rules can fully certify itself, and
no collection can hold everything: from inside, the picture is never
complete. Proven (Gödel's second theorem, Cantor). Wording rule: "beyond
proof" only. Never "beyond comprehension".

Rule 10: the chapter says the limit holds for anyone or anything that
reasons by rules. It makes no claim about whether people or machines can
step outside. Keep "subset" and "member" apart: never write that a set
"contains itself".

Picks up exactly where chapter 2 ends ("Can the rules prove it about
themselves?") and hands over to chapter 4 (can a machine get past these
limits?).

Illustration briefs are marked "Illustration 3.x" or "Figure 3.x". They
are instructions for the illustrator, not text for the reader. Full list
and status: notes/illustrations.md. Diagrams are drawn in en/figures/ by
tools/ch3_figures.py.
-->

> **Illustration 3.1 (opening, full width).** An old city bazaar at
> midday, with a tall clock tower at the end of the street. At the foot of
> the tower, a watch repairer in a kurta and cap sits at a small wooden
> stall, holding up a customer's wristwatch and setting it by the tower
> clock. The customer, a young woman in a chador, waits beside the stall.
> High up, a small door in the tower stands open, and the tower's
> caretaker leans out with a transistor radio held to his ear, setting the
> great clock by the time announced on the radio. Each clock is set by
> something outside it.

## Who vouches for the rules?

Chapter 2 ended with a question. Gödel's statement is true, we said, *if
the rules never prove anything false*. But how do we know that about the
rules?

The natural hope is to let the rules answer for themselves. Gödel had just
shown that the rules of arithmetic can speak about their own proofs.
Surely they can also prove one simple thing about themselves: "we never
contradict ourselves."

In the same paper of 1931, Gödel stated that they cannot, with an outline
of the proof. This is his
**second theorem**: if a system of rules can be checked step by step, is
free of contradiction and is rich enough for ordinary arithmetic, it
cannot prove that it is free of contradiction.

There is a twist. A system that does contain a contradiction can prove
anything at all, including that it has no contradiction. So among systems
of this kind, the only ones that can prove they are free of contradiction
are the ones that are not.

And never contradicting yourself is the least that rules can promise.
"Never proving anything false" promises more. If the rules cannot prove
the smaller promise about themselves, they cannot prove the larger one
either.

Describing yourself is not the same as vouching for yourself.

## A clock cannot check itself

A wall clock cannot tell you whether it is right. Whatever it shows about
itself is just another reading of the same clock. To check it, you need
something outside it: another clock, or the time announced on the radio.

With a clock this is obvious. With the rules of mathematics it was not
obvious at all. The rules can talk about themselves, yet they still cannot
vouch for themselves.

So how did we see, in chapter 2, that Gödel's statement is true? We stood
outside the rules and assumed that they never prove anything false. From
inside, the rules could not prove the statement. From outside, given that
assumption, its truth was plain.

Could we write the assumption in as a new rule? We could. But then we
have a new, larger system, and Gödel's second theorem applies to it too.
To be sure of it, we would have to step outside again.

This holds for anyone or anything that reasons by fixed rules, whether a
person working with pencil and paper or a machine. This booklet does not
claim that people can always step outside, or that machines never can. It
claims only this: from inside, no such system can fully certify itself.

> **Illustration 3.2 (half page).** An old city neighbourhood at dusk,
> seen from above. Down in a narrow lane, a man in shalwar kameez pushing
> a handcart of fruit has stopped at a fork, looking left and right,
> unable to see where the lanes lead. On a rooftop above him, a girl in a
> dupatta leans on the parapet and can see the whole pattern of lanes laid
> out below, the way out included. Further back, on a taller rooftop, a
> boy in a cap looks across at her, and from there he can see what she
> cannot: the stairway behind her, the roof under her own feet. Every view
> from outside has an edge of its own.

## Can a set contain everything?

Mathematics has a simpler place where the same thing happens.

A **set** is a collection of things, called its **members**. A
**subset** is any selection of its members: some of them, all of them, or
none at all.

> **Puzzle.** Take the set {Lahore, Quetta, Gwadar}. It has three members.
> How many subsets does it have?
>
> Now the real question. Could there be a set that contains *everything*:
> every city, every number, every set? Such a set would have all of its
> own subsets among its members. Is that possible?
>
> Take a few minutes before you read on.

Three members give eight subsets. Four members give sixteen. The subsets
always outnumber the members. But does that hold for an infinite set too?
In 1891 the mathematician Georg Cantor showed that it always does. His
idea fits in a classroom.

> **Figure 3.3 (diagram, half page).** The eight subsets of {Lahore,
> Quetta, Gwadar}, each drawn as a small bag holding its cities, from the
> empty bag to the full one: `en/figures/ch3-subsets.svg`.

Each student in a class hands in a slip with some classmates' names on
it: any names, perhaps their own, perhaps none. Every student is now
matched with one selection of the class. Can every possible selection be
somebody's slip?

The teacher writes one more slip, by a single rule: write down every
student whose name is *not* on their own slip.

Could this new slip be some student's slip? Take any student. If their
name is on their own slip, the rule leaves it off the new one. If it is
not, the rule puts it on. Either way, the new slip differs from theirs in
at least one name. So it is nobody's slip.

> **Illustration 3.4 (half width).** A school classroom in Pakistan,
> morning light, a green blackboard. Students, clearly boys and girls (girls
> in dupatta, one boy in a cap), pass folded paper slips forward along the
> benches. At the front, a woman teacher in shalwar kameez and dupatta
> holds the slips fanned out in one hand and, with a small smile, writes
> one new slip of her own. No words on any slip.

> **Figure 3.5 (diagram, half page).** The slips as a grid:
> `en/figures/ch3-slips.svg`. One row per student's slip, one column per
> name, a dot where the name is on the slip. The squares where each
> student meets their own name run corner to corner. The teacher's slip,
> as a last row, flips every one of those squares.

However many students there are, even infinitely many, some selection is
always left over. A set always has more subsets than members. That is how
Cantor found that infinities come in sizes, and that above every infinity
there is a larger one.

Notice the teacher's rule. Her slip is built to disagree with each student
about that very student. Gödel's statement used the same twist: it speaks
about itself, and says the rules cannot prove it.

Now the puzzle. A set of everything would have all of its own subsets
among its members, so it would have at least as many members as subsets.
That is impossible. In the set theory mathematicians ordinarily use, there
is no set of everything.

## The same pattern

Two results, one pattern. The rules cannot vouch for themselves. A
collection cannot hold every collection of its own members. Try to make
the picture complete from inside, and something is always left outside.

None of this says mathematics is unreliable. Arithmetic works, and
mathematicians have strong reasons to trust it. Its freedom from
contradiction can even be proved, but only by stepping outside it, with
other rules, which then face the same question. The point is narrower: the
trust never comes from the rules vouching for themselves.

## Back to the three layers

In chapter 1 we said: whatever checks out is true. That sentence is the
bridge between the middle layer and the outer one.

Now we can see something about the bridge itself. It cannot be checked
from inside the middle layer. A system of rules of this kind, free of
contradiction, cannot prove that whatever it proves is true. We cross that
bridge from outside, on an assumption. From inside, it stays beyond proof.
That is a limit of proof, not of understanding: you have just followed
every step.

> **Figure 3.6 (diagram, half page).** The three layers from chapter 2,
> with the bridge added: `en/figures/ch3-bridge.svg`. The bridge is the
> border of "Checked (proved)" itself, drawn thick in ink and labelled
> "Whatever checks out is true"; beside it, "This border cannot be proved
> from inside the rules". A small eye outside all three layers looks at the
> same border and marks "assumed from outside". As in figure 2.6, a "?"
> marked "unknown" sits on the border between "Found" and "Checked". No
> arrow runs out into the outer ring: that would suggest that proved
> things turn into unproved truths.

Today many people hope that AI, given enough speed and data, will one day
settle every question. But a computer also works by rules, only very fast.
Can a machine get past these limits?

That is the next chapter.

*Answers are at the back of the booklet.*

## Answers (for the answers page)

- The puzzle, part one. {Lahore, Quetta, Gwadar} has eight subsets: the
  empty one; {Lahore}; {Quetta}; {Gwadar}; {Lahore, Quetta}; {Lahore,
  Gwadar}; {Quetta, Gwadar}; and {Lahore, Quetta, Gwadar}. Each member is
  either in or out of a subset, so three members give 2 × 2 × 2 = 8.
- The puzzle, part two. No. A set of everything would have every one of
  its subsets among its members, so it would have at least as many members
  as subsets. But Cantor showed that every set has more subsets than
  members. So, in the set theory mathematicians ordinarily use, there is
  no set of everything.

## Claims to verify

See `notes/fact-check.md` rows tagged ch3. This chapter is the most
delicate mathematically; statements must be exact.
