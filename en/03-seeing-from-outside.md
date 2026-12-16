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

Illustrations were taken out of the chapters on 14 December 2026, at
the author's request, until the text is complete; the files stay in
en/illustrations/ and en/figures/ (see notes/illustrations.md). The
booklet's diagrams sit in the chapters they explain: figure 3.1, the
bridge (was I.3 in the introduction). Gödel's second theorem is always
stated with its conditions: such a system cannot prove its own
consistency (13.4 of notes/reviews/revision-proposal-2026-12.md).
-->

## Who vouches for the rules?

Chapter 2 ended with a question. Gödel's statement is true, we said, *if
the rules never prove anything false*. But how do we know that about the
rules?

The natural hope is to let the rules answer for themselves. Gödel had just
shown that the rules of arithmetic can speak about their own proofs.
Surely they can also prove one simple thing about themselves: "we never
contradict ourselves."

In the same paper of 1931, Gödel stated that they cannot. This is his
**second theorem**: if a system of rules can be checked step by step, is
free of contradiction and is rich enough for ordinary arithmetic, it
cannot prove that it is free of contradiction.

There is a twist. A system that does contain a contradiction can prove
anything at all, including that it has no contradiction. That sounds
strange, so here is how it works. Suppose a rulebook lets you prove both
"it is raining" and "it is not raining". Watch:

1. It is raining. (The rulebook proves this.)
2. So the sentence "it is raining, or the moon is made of cheese" is true.
   A sentence joined by "or" is true when either part is true, and the
   first part is.
3. It is not raining. (The rulebook proves this too.)
4. So the first part of the "or" sentence fails, and the second part must
   hold: the moon is made of cheese.

Nothing in these steps depended on the moon or on cheese. Put any
sentence there and the same four steps prove it. One contradiction, and
the rulebook can prove everything, true and false alike, including the
sentence "this rulebook has no contradiction".

So among systems of this kind, the only ones that can prove they are free
of contradiction are the ones that are not.

And never contradicting yourself is the least that rules can promise.
"Never proving anything false" promises more. If the rules cannot prove
the smaller promise about themselves, they cannot prove the larger one
either.

For rules of this kind, describing themselves is not the same as
vouching for their own consistency, that is, their freedom from
contradiction.

## A clock cannot check itself

A wall clock cannot tell you whether it is right. Whatever it shows about
itself is just another reading of the same clock. To check it, you need
something outside it: another clock, or the time announced on the radio.

A man who tells you "I always tell the truth" is in the same position: a
liar would say the same words. These are only likenesses. The theorem
itself is about one thing, a system proving its own freedom from
contradiction. With a clock it is obvious. With the rules of mathematics,
which can talk about themselves, it was not obvious at all.

So how did we see, in chapter 2, that Gödel's statement is true? As with
the little game, we stood outside the rules and assumed that they never
prove anything false. Given that assumption, its truth was plain.

Could we write the assumption in as a new rule? We could. But then we
have a new, larger system, and Gödel's second theorem applies to it too.
To be sure of it, we would have to step outside again.

This holds for anyone or anything that reasons by fixed rules, whether a
person working with pencil and paper or a machine. This booklet does not
claim that people can always step outside, or that machines never can. It
claims only this: no system of this kind can prove, from inside, that it
is free of contradiction.

## A notice on a wall

> **Puzzle.** A notice on a wall says: "Every notice on this wall is
> true." Does it give you any reason to trust the wall? What would?
>
> Hint: picture two walls. On the first, every notice is true. On the
> second, some notices are false. Could this notice hang on both?

## What this does not say

Try to make the picture complete from inside, and something is always
left outside.

None of this says mathematics is unreliable. Arithmetic works, and
mathematicians have strong reasons to trust it: its axioms say plain
things about the whole numbers we all know, and it has been used for
centuries without a contradiction turning up. Its freedom from
contradiction can even be proved, but only by stepping outside it, with
other rules, which then face the same question. The point is narrower: the
trust never comes from the rules vouching for themselves.

This matters for chapter 2. We recognised Gödel's statement as true by
trusting the rules from outside. That recognition is exactly as firm as
our reasons for the trust. For the rules of ordinary arithmetic those
reasons are very strong. For some far larger systems that mathematicians
use, nobody can be as sure, and so nobody can be as sure of their Gödel
statements either. Recognition here rests on reasons. It is not proof,
and it is not nothing.

## Back to the three layers

In chapter 1 we said: whatever checks out is true. For proofs, that
holds only if the rules never prove anything false, and the rules of
arithmetic cannot prove that about themselves. We rely on it from
outside.

> **Figure 3.1 (diagram, half page).** The bridge:
> `en/figures/ch3-bridge.svg`. The three layers again. The border of
> "checked", where it meets "true", is marked: "Whatever checks out is
> true. This border cannot be proved from inside the rules." An eye
> outside all the layers looks at it: "Assumed from outside."

That is a limit of proof, not of understanding.

Today many people hope that AI, given enough speed and data, will one day
settle every question. A computer also works by rules, only very fast.
Could a fast enough machine make this trust from outside unnecessary?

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
