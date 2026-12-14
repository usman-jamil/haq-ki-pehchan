# 3. Seeing from outside

Status: draft

<!--
Role in the argument: the second pillar (step C in OUTLINE.md, first half;
chapter 4 adds machines). No system of rules can fully certify itself:
from inside, the picture is never complete. Proven (Gödel's second
theorem). Wording rule: "beyond proof" only. Never "beyond
comprehension".

Rule 10: the chapter says the limit holds for anyone or anything that
reasons by rules. It makes no claim about whether people or machines can
step outside.

Cantor's theorem (sets, the teacher's slips, the set of everything) was
cut after the review of the full draft (S3 in
notes/reviews/fable-review-en-draft.md): a second idea and a second
puzzle. The chapter's puzzle is now the notice on the wall.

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

## A notice on a wall

> **Puzzle.** A notice on a wall says: "Every notice on this wall is
> true." Does it give you any reason to trust the wall? What would?
>
> Take a few minutes before you read on.

> **Illustration 3.7 (half width).** A notice board in a college
> corridor, paper notices pinned up in rows. One notice in the middle has
> a bold border. A student in shalwar kameez, a bag over his shoulder,
> stands reading it with his head tilted, unconvinced. No readable words
> on any notice.

## What this does not say

Try to make the picture complete from inside, and something is always
left outside.

None of this says mathematics is unreliable. Arithmetic works, and
mathematicians have strong reasons to trust it. Its freedom from
contradiction can even be proved, but only by stepping outside it, with
other rules, which then face the same question. The point is narrower: the
trust never comes from the rules vouching for themselves.

## Back to the three layers

In chapter 1 we said: whatever checks out is true. For the rules of
arithmetic, if they are free of contradiction, that sentence is one they
cannot prove about themselves. We rely on it from outside. That is a limit of proof, not of
understanding: you have just followed every step.

Today many people hope that AI, given enough speed and data, will one day
settle every question. But a computer also works by rules, only very fast.
Can a machine get past these limits?

That is the next chapter.

*Answers are at the back of the booklet.*

## Answers (for the answers page)

- The puzzle. No. If the wall held a false notice, this notice could say
  exactly the same thing, so its words alone tell you nothing; and if it
  is false itself, it is just one more false notice. It is like the twist
  in Gödel's second theorem: a system that contains a contradiction can
  still prove that it has none. What would give you a reason is something
  outside the wall: checking some of the notices against what you can see
  for yourself, or against a source you already trust.

## Claims to verify

See `notes/fact-check.md` rows tagged ch3. This chapter is the most
delicate mathematically; statements must be exact.
