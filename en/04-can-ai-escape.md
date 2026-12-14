# 4. Can AI escape?

Status: draft

<!--
Role in the argument: closes the escape route (step C in OUTLINE.md,
second half). The limits of chapters 2 and 3 are not a weakness that a
faster machine will fix: they bind machines too. Delivers on the
subtitle. Proven (Turing 1936, with Gödel). Wording rule: "beyond proof"
only. Never "beyond comprehension", and leave "beyond measurement" to
chapter 5.

Rule 10: AI is a tool people build to pursue their own goals. The chapter
claims only that AI does not escape these limits. It says nothing either
way about whether human minds do.

Keep the two kinds of limit apart: limits time can fix (chapter 1) and
limits time cannot fix (Turing, Gödel). Undecidable means no single method
answers every case correctly; individual cases can still be settled. Say
so in the text.

Picks up from chapter 3 ("Can a machine get past these limits?") and
hands over to chapter 5 (life outside mathematics).

Illustration briefs are marked "Illustration 4.x" or "Figure 4.x". They
are instructions for the illustrator, not text for the reader. Full list
and status: notes/illustrations.md. Diagrams are drawn in en/figures/ by
tools/ch4_figures.py.
-->

> **Illustration 4.1 (opening, full width).** A busy mobile-phone market
> in a Pakistani city, late afternoon: narrow shopfronts stacked with
> phone covers, chargers and boxes, signboards left blank for Urdu. At a
> small repair counter, a young man in shalwar kameez has handed over his
> phone. Its screen shows only a spinning loading circle. The repairer, an
> older man in a waistcoat with a loupe pushed up on his forehead, holds
> the phone up and studies it; the young man leans in. Both faces ask the
> same thing: is it still working, or stuck for ever? No words on the
> screen.

## Still working, or stuck?

Everyone has watched a loading circle spin on a phone and wondered: is it
still working, or will it never finish?

A computer runs a **program**: a list of exact instructions, followed one
step at a time. Some programs finish and give an answer. Others go round
in a loop for ever. A program that says "start at 1 and keep adding 2
until you reach an even number" will never stop: adding 2 to an odd
number always gives another odd number.

That one is easy to see through. Others are not. And waiting does not
settle it: a program still running after an hour may finish in the next
minute, or never.

> **Puzzle.** Could someone write a perfect checker: a program that reads
> any other program and says, correctly and in a finite time, whether
> that program will ever finish?
>
> Take a few minutes before you read on.

## Turing's answer

In 1936, before any modern computer had been built, the mathematician
Alan Turing asked exactly this. First he described, very simply, what any
step-by-step procedure can do. Every computer since, and every AI that
runs on one, works within his description. Then he showed that no
perfect checker can exist.

His argument uses the twist you have already met twice. Suppose someone
had a perfect checker. Programs are written as text, so one program can
be given another to read, even itself. Using the checker, build a
contrary program. Call it *Ulta*. Ulta reads a program, asks the checker
whether that program would finish if it were given its own text, and then
does the opposite:

- If the checker says "it finishes", Ulta goes round in a loop for ever.
- If the checker says "it never finishes", Ulta stops at once.

Now give Ulta its own text. If the checker says Ulta finishes, Ulta loops
for ever. If it says Ulta never finishes, Ulta stops at once. Whatever the
checker says about Ulta, it is wrong. So a perfect checker cannot exist.

> **Figure 4.2 (diagram, half page).** How Ulta works:
> `en/figures/ch4-ulta.svg`. Ulta reads a program and asks the checker,
> "Will this program finish if it reads its own text?" Two branches:
> "Checker: it finishes" leads to "Ulta loops for ever" (a looping arrow);
> "Checker: it never finishes" leads to "Ulta stops at once" (a stop bar).
> Below: "Give Ulta its own text: it does the opposite of whatever the
> checker says about it."

Ulta is built to disagree with the checker about Ulta itself, just as the
teacher's slip disagreed with each student about that student, and
Gödel's statement spoke about its own proof.

This does not mean we can never tell whether a program will finish. For
the "keep adding 2" program we can, and programmers settle such questions
every day. What Turing proved is that no single method settles them all.

## Two kinds of limit

Chapter 1 met a different kind of limit. For thirty cities, trying every
route would take a fast computer far longer than the age of the universe.
But the list of routes is finite. A faster machine gets further down it,
and a cleverer method might one day cut it short. That limit is about
time.

Turing's limit is not about time. Give the checker a faster machine, more
memory, a thousand years: Ulta still defeats it. There is no method to
wait for.

> **Figure 4.3 (diagram, half page).** Two kinds of limit:
> `en/figures/ch4-two-limits.svg`. Left, "Limits time can fix": a very
> long but finite row of routes that ends in a stop line, with markers
> showing that a faster machine gets further along it than a slow one.
> Right, "Limits time cannot fix": a road that ends at a barrier, with
> "No method exists, however fast the machine or long the wait". Ink
> only: neither side is about finding, checking or truth.

The second kind reaches into proof as well. Imagine a program that works
through every possible proof from the rules of arithmetic, one after
another, and stops only if it finds a contradiction. If the rules are
free of contradiction, as mathematicians have strong reasons to believe,
this program never finishes. But by Gödel's second theorem, the rules
cannot prove that. "This program never finishes" is then a true
statement about a machine, and it is beyond proof by those rules.

## And AI?

AI is a tool that people build to pursue their own goals. However it was
trained, an AI runs as a program on a computer. Its instructions may be
vast, they may have been shaped by learning from data, and they may even
include chance, like the toss of a coin. It is still a step-by-step
procedure of the kind Turing described.

So both kinds of limit bind it. Speed helps with the first kind. Nothing
helps with the second. An AI may be right about a great many programs,
far more than any person could check, but it cannot be a perfect checker.
Nor can it, or any program, produce every true statement of arithmetic
with no false one among them.

Do human minds escape these limits? That is a different question, and
this booklet leaves it open. The claim here is only about machines: a
faster machine is still a machine.

## What AI does do

None of this makes AI small. It searches faster than any person and
spots patterns nobody had noticed. It has already helped mathematicians
settle problems that stood open for decades. The circle of what we know
is growing quickly.

But as a circle grows, so does its edge. The more ground we light, the
longer the border where the light meets what we have not yet seen.

> **Illustration 4.4 (half width).** Night in a village courtyard: a
> charpai, a hand pump, a buffalo dozing by its trough. A woman in a
> shawl has a small clay oil lamp at her feet, lighting a small circle of
> ground. Beside her, a boy in shalwar kameez lifts a bright lantern high
> on a pole, and its circle of light is far wider. Around both circles,
> dark ground. The rim of the large circle is plainly much longer: it
> touches far more of the dark.

## Back to the three layers

So here is the answer to the question on the cover of this booklet. AI
can widen what we find, and widen it fast. That is the inner layer
growing.

But the layers around it do not move. What the rules can prove is fixed
by the rules, not by the speed of whoever searches. And the gap between
what can be proved and what is true binds every machine that works by
rules, however fast. AI can extend our search. It cannot close the gap
between truth and proof.

> **Figure 4.5 (diagram, half page).** The three layers once more:
> `en/figures/ch4-ai-layers.svg`. The "Found" region has grown: its old
> border is a faint dashed line, its new border a firm terracotta line,
> with small arrows pushing outwards, labelled "AI widens what we find".
> "Checked (proved)" and "True" are unchanged, with the "proven gap"
> marker from figure 2.6, labelled "No machine closes this gap". The "?
> unknown" marker stays on the border between Found and Checked.

So far every limit has been inside mathematics, where a statement can at
least be written down exactly. Most of what matters in a life cannot be
written down that way at all. What happens to truth there?

That is the next chapter.

*Answers are at the back of the booklet.*

## Answers (for the answers page)

- The puzzle. No. Alan Turing showed this in 1936. If a perfect checker
  existed, we could build Ulta, a program that asks the checker about
  itself and does the opposite. Whatever the checker said about Ulta
  would be wrong. So no program can say, for every program, whether it
  will finish. Particular programs can often be settled; what cannot
  exist is one method that settles them all, however fast the machine.

## Claims to verify

See `notes/fact-check.md` rows tagged ch4.
