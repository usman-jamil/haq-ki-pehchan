# 4. Can AI escape?

Status: draft

<!--
Role in the argument: closes the escape route (step C in OUTLINE.md,
second half). The limits of chapters 2 and 3 are not a weakness that a
faster machine will fix: they bind machines too. Proven (Turing 1936,
with Gödel). Wording rule: "beyond proof" only. Never "beyond
comprehension", and leave "beyond measurement" to chapter 5.

Rule 10: AI is a tool people build to pursue their own goals. The chapter
claims only that AI does not escape these limits. It says nothing either
way about whether human minds do.

Keep the two kinds of limit apart: limits time can fix (chapter 1) and
limits time cannot fix (Turing, Gödel). Undecidable means no single method
answers every case correctly; individual cases can still be settled. Say
so in the text.

Picks up from chapter 3 ("Can a machine get past these limits?") and
hands over to chapter 5 (life outside mathematics).

Illustrations were taken out of the chapters on 14 December 2026, at
the author's request, until the text is complete; the files stay in
en/illustrations/ and en/figures/ (see notes/illustrations.md). The
booklet's seven summary diagrams are in the introduction.
-->

## Still working, or stuck?

Everyone has watched a loading circle spin on a phone and wondered: is it
still working, or will it never finish?

A computer runs a **program**: a list of exact instructions, followed one
step at a time. Some programs finish and give an answer. Others go round
in a loop for ever. Here are three tiny programs.

- **Program A.** "Start at 10. Take away 1 until you reach 0, then stop."
  It stops after ten steps. Easy.
- **Program B.** "Start at 1. Keep adding 2 until you reach an even
  number, then stop." It never stops: 1, 3, 5, 7, and so on. Adding 2 to
  an odd number always gives another odd number. Also easy, once you see
  it.
- **Program C.** "Start with a number. If it is even, halve it. If it is
  odd, multiply it by 3 and add 1. Stop when you reach 1."

Try program C with 6: 6, 3, 10, 5, 16, 8, 4, 2, 1. It stops after eight
steps. Try it with 7: 7, 22, 11, 34, 17, 52, 26, 13, 40, 20, 10, 5, 16, 8,
4, 2, 1. It stops too. Start at 27 and it wanders for 111 steps, climbing
as high as 9,232, before it comes down to 1.

Does program C stop for *every* starting number? Nobody knows.
Computers have tried every starting number up to more than two thousand
billion billion, and every one reached 1. Yet nobody has proved that
every number will, and nobody has found one that does not.

So some programs are easy to see through, and some are not. And waiting
does not settle it: a program still running after an hour may finish in
the next minute, or never.

> **Puzzle.** Could someone write a perfect checker: a program that reads
> any other program and says, correctly and in a finite time, whether
> that program will ever finish?
>
> Hint: what if a program asked the checker about itself, and then did
> the opposite?

## Turing's answer

In 1936, before any modern computer had been built, the mathematician
Alan Turing asked a question that comes to the same thing. First he described, very simply, what any
step-by-step procedure can do. Every computer since, and every AI that
runs on one, works within his description. Then he showed that no
perfect checker can exist.

His argument, in the form it is usually told today, uses the twist you
met in chapter 2. Suppose someone
had a perfect checker. Programs are written as text, so one program can
be given another to read, even itself. Using the checker, build a
contrary program. Call it *Ulta*. Ulta reads a program, asks the checker
whether that program would finish if it were given its own text, and then
does the opposite:

- If the checker says "it finishes", Ulta goes round in a loop for ever.
- If the checker says "it never finishes", Ulta stops at once.

Now give Ulta its own text, and follow the two cases slowly.

| The checker says Ulta... | So Ulta, doing the opposite... | Was the checker right? |
| --- | --- | --- |
| finishes | loops for ever | No |
| never finishes | stops at once | No |

Whatever the checker says about Ulta, it is wrong. But we supposed the
checker is never wrong. This is the barber of chapter 2 again: a
description that contradicts itself, so nothing can fit it. Ulta is built
from the checker in a few simple steps, so if the checker existed, Ulta
would too. Ulta cannot exist, so a perfect checker cannot exist either.

Ulta is built to disagree with the checker about Ulta itself, just as
Gödel's statement spoke about its own proof.

This does not mean we can never tell whether a program will finish. For
programs A and B we can, and programmers settle such questions every day.
Program C may one day be settled too, by a clever proof. What Turing
proved is that no single method settles them all.

## Two kinds of limit

Chapter 1 met a different kind of limit. For thirty cities, trying every
route would take a fast computer far longer than the age of the universe.
But the list of routes is finite. A faster machine gets further down it.
For twenty cities, a computer that checks a billion routes a second needs
about two years; one a thousand times faster needs less than a day. And a
cleverer method might one day cut the list short. That limit is about
time.

Turing's limit is not about time. Give the checker a faster machine, more
memory, a thousand years: Ulta still defeats it. There is no method to
wait for.

## And AI?

AI is a tool that people build to pursue their own goals. However it was
trained, an AI runs as a program on a computer. Its instructions may be
vast, they may have been shaped by learning from data, and they may even
include chance, like the toss of a coin. It is still a step-by-step
procedure of the kind Turing described, and even a program that tosses
coins can be imitated by one that does not.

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
settle problems that stood open for decades. What we know
is growing quickly.

## Back to the three layers

In the picture of the three layers (figure I.1), AI finds more of what can be found,
and faster. But what the rules can prove is fixed by the
rules, not by the speed of whoever searches. AI can extend our search; it
cannot close the gap between truth and proof.

So far every limit has been inside mathematics, where a statement can at
least be written down exactly. Most of what matters in a life cannot be
written down that way at all. What happens to truth there?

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
