# Introduction: the path through this booklet

Status: draft

<!--
Role: added 14 December 2026 at the author's request. Says in simple
words what the booklet is trying to do and lays out the whole train of
thought before chapter 1, so that the mathematics does not pull the
reader away from the crux. Carries the seven diagrams the author chose
(figures I.1 to I.7); they are the booklet's map and are not repeated in
the chapters.

Wording rule 6: this is the one place outside chapter 6 where "beyond
comprehension" appears, as a preview of chapter 6's step and labelled as
such. The standing of every step is stated where it is named.

The diagrams are drawn by tools/ch2_figures.py (I.1), tools/ch3_figures.py
(I.3), tools/ch5_figures.py (I.4, I.5), tools/ch6_figures.py (I.2, I.6)
and tools/ch7_figures.py (I.7). Their file names keep the chapter where
they were first drawn.

Quran by reference only: 17:36 (F74), 29:20 (F75).
-->

## The question in one line

This booklet asks one question: is proof the only way to recognise what is
true?

The question is very old. What is new is that mathematics, the most exact
subject we have, now has something precise to say about part of it. Before
we start, this introduction lays out the whole path in plain words, so that
you always know where you are and how firm the ground is under each step.
Some steps are proven. One is unproven. Some are arguments you may
disagree with. And the last is a step that each reader takes, or does not
take, for themselves.

## Why ask it at all

We have more progress than any generation before us: more medicine, more
machines, more information, more wealth. These are real goods. Yet
loneliness, injustice and restlessness have not gone away. Many people
feel that something is missing even when nothing is lacking.

There are many possible reasons. This booklet looks at one possibility,
and only as a possibility: that we have slowly come to treat as real only
what can be proved or measured, and so we overlook the things that cannot
be, which may be exactly the things our struggles are about. If that is
so, then it is worth asking whether proof and measurement really reach
every truth. Mathematics can answer that question for itself, and its
answer is surprising.

## Three things to keep apart

Three ideas come back in every chapter. Here they are with a simple
example.

A bag has a lock with a four-digit code. Your cousin forgot the code.

- **Finding.** To find the code, you may have to try 0000, 0001, 0002 and
  so on. There are 10,000 possible codes. At two seconds a try, that could
  take more than five hours.
- **Checking.** If someone whispers "it's 4071", you can check it in two
  seconds: turn the wheels and pull.
- **What is true.** Before anyone tries anything, one code already opens
  the lock. That fact does not wait to be found or checked.

These three are linked. Whatever you find, you can check. Whatever checks
out is true. But they are not the same thing. Finding can be far slower
than checking, and, as we will see, what is true can reach further than
what any set of rules can check.

> **Figure I.1 (diagram, half page).** The three layers:
> `en/figures/ch2-three-layers.svg`. Inside, "found quickly" (terracotta,
> lantern); around it, "checked / proved" (green, tick); around that,
> "true" (saffron, sun). A question mark on the inner border; a firm line,
> "No one set of rules reaches all of it", on the outer one.

Read the picture from the inside out. What we can find quickly sits inside
what we can check. Whether these two are really different is the famous
open question of chapter 1: nobody knows. What we can check by proof sits
inside what is true. That these two really are different was proved in
1931, and chapter 2 shows how.

## The path, step by step

Here is the whole path. Each stone carries one step and a word for how
firm it is.

> **Figure I.2 (diagram, half page).** The path as seven stepping stones:
> `en/figures/ch6-path.svg`. Each stone carries its step and its standing;
> the seventh stands a little apart, across a gap.

**Step 1. Finding may be harder than checking (chapter 1).** You will plan
a route through eight cities of Pakistan, and then check a friend's route.
Finding is slow; checking is quick. Is that gap permanent? This is the
question mathematicians call P versus NP. It is *unproven*, and nothing
later in the booklet rests on it. It is only a doorway.

**Step 2. Truth is larger than proof (chapter 2).** In 1931 Kurt Gödel
proved that any set of rules that can be checked step by step, that never
contradicts itself, and that is rich enough for ordinary arithmetic,
leaves some true statements unproved. This is *proven*. It does not say
that these truths are unknowable: you will understand for yourself why
one of them is true. It says that no one set of rules can prove them all.

**Step 3. No set of rules can vouch for itself (chapter 3).** A person who
says "I always tell the truth" has not told you anything: a liar would say
the same words. Gödel showed that something like this holds for rules too.
The rules can describe themselves, but they cannot prove that they are
trustworthy. That trust comes from outside. This too is *proven*.

> **Figure I.3 (diagram, half page).** The bridge:
> `en/figures/ch3-bridge.svg`. The three layers again. The border of
> "checked", where it meets "true", is marked: "Whatever checks out is
> true. This border cannot be proved from inside the rules." An eye
> outside all the layers looks at it: "Assumed from outside."

In the picture, the bold stretch of border is the promise "whatever
checks out is true". We rely on that promise all the time. Chapter 3
shows that the rules themselves cannot prove it. We stand outside them
when we trust it.

**Step 4. No machine escapes this (chapter 4).** Could a fast enough
computer, or a clever enough AI, get past these limits? In 1936 Alan
Turing showed that it cannot: some questions have no method that answers
them every time, however fast the machine. This is *proven*. AI is a tool
that people build for their own purposes, and the booklet takes no side
on whether human minds share these limits.

**Step 5. What matters most is not measured (chapter 5).** Here we leave
mathematics. A thermometer reads a fever; nothing reads that cruelty is
wrong. Yet almost all of us are sure that it is.

> **Figure I.4 (diagram, half page).** Measured, and not measured:
> `en/figures/ch5-measured.svg`. Left, instruments with readings (a
> temperature, a pulse, a weight, the Lahore to Karachi distance). Right,
> four things we live by ("Cruelty is wrong", "Every person has worth", "A
> promise should be kept", "A life can have meaning") with empty boxes
> where an instrument would go.

There is a likeness here. In mathematics, our best tool, proof, reaches
less far than truth. In life, our best tool, measurement, reaches less far
than what we live by.

> **Figure I.5 (diagram, half page).** The parallel:
> `en/figures/ch5-parallel.svg`. Left, "In mathematics": "Proved" inside
> "True", marked "Proven (Gödel)". Right, "In life": "Measured" inside
> "What we live by", in plain ink, marked "A parallel". Between them:
> "Similar shape, not a proof".

But a likeness is not a proof. Gödel's theorem is about rules for
arithmetic and says nothing by itself about kindness or justice. This step
is a *parallel*. Chapter 5 shows where it holds and where it breaks.

**Step 6. Some truth is beyond comprehension (chapter 6).** Proof has
limits, and so does measurement. Is there truth beyond what any human
mind can grasp at all? Mathematics does not say. But most of us agree
that our understanding is finite, and many who do not believe would
agree too. This step is *widely agreed, but not a theorem*.

> **Figure I.6 (diagram, half page).** Beyond proof and beyond
> comprehension: `en/figures/ch6-step.svg`. A circle "What we can
> understand", holding the green "Proved" region and, outside it but
> still inside the circle, a star: "Beyond proof, yet understood". The
> saffron "True" region reaches past the circle, its edge dashed and
> fading: "Beyond comprehension: not a theorem, but hard to deny".

Look at the star in the picture. Gödel's statement is beyond proof, yet
you will understand why it is true. Beyond proof is not the same as beyond
understanding. Step 6 is a further step, and it is marked as one.

**Step 7. This could point to a Creator (chapter 6).** The last step is
the one faith takes: that what lies beyond us is not just the edge of a
finite mind, but a sign of One who knows what we do not. Many find that
step reasonable. Many do not. Chapter 6 gives both readings the same room.
This step is *a step of faith*, offered as an invitation and never as a
result.

## Three kinds of "beyond"

The booklet uses three phrases and keeps them apart. Hold it to that.

- **Beyond proof** (chapters 2 to 4): true, but not provable by a given
  set of rules. Proven to exist.
- **Beyond measurement** (chapter 5): real to us, but not read by any
  instrument. A parallel, argued.
- **Beyond comprehension** (chapter 6): past the reach of any human mind.
  Widely agreed, not a theorem.

The easiest way to mislead someone with this subject is to slide from one
of these to another. If you ever catch the booklet doing it, you have
caught a mistake.

## What "truth" means here

The word "truth" is used in three ways, and it helps to say so now.

- **A true statement.** "There is no largest prime number." "Gödel's
  statement cannot be proved by these rules." True or false, whether or
  not anyone knows which. Chapters 1 to 4 use the word in this sense.
- **A moral truth.** "Cruelty is wrong." Chapter 5 asks how we know such
  things, and the answer is not "by measuring".
- **The Truth.** For a believer, al-Haqq, the Truth, is a name of Allah.
  This meaning appears only where the booklet speaks of faith, and it is
  always marked. The argument never uses it as a premise.

## What "recognising" means

The title asks about the *recognition* of truth, پہچان. Recognising is
different from proving and from measuring. You recognise a friend's face
in a crowd before you could describe it. You recognise that a cruel act
is wrong without measuring anything. In chapter 2 you will recognise that
Gödel's statement is true, although the rules cannot prove it.

So the question underneath the title is this: can something be
recognised as true even where proof cannot reach? And, at the very end:
could something be recognised even though it can never be comprehended?

## How to read this booklet

Each chapter has one idea and one puzzle. Try the puzzle before you read
on; the answers are at the back. Each step tells you how firm it is:
proven, unproven, argued, a parallel, widely agreed, or a step of faith.
Look for flaws, especially in the arguments, and talk about them with
others.

The Quran asks its readers not to follow what they have no knowledge of
(Quran 17:36), and to travel and see how creation began (Quran 29:20).
Bring the same care to this booklet, including to what it says.

## Where the booklet stands

The author is a believer, and the preface says so. But the argument is
laid out so that you can judge every step yourself, and the booklet ends
with questions, not a verdict.

> **Figure I.7 (diagram, half page).** Common ground, two readings:
> `en/figures/ch7-readings.svg`. A broad base, "Common ground (proven)":
> "Truth is larger than proof", "No system vouches for itself", "No
> machine escapes this". From it rise two paths of exactly equal size, in
> ink only: "The limits of finite minds in a world that simply is" and "A
> sign of a truth greater than us, that could point to a Creator".
> Between them: "You decide".

Someone who believes and someone who does not can stand on the same
proven ground. The theorems do not choose between them. Where you go from
there is yours to decide. Let us begin with a puzzle.

## Claims to verify

See `notes/fact-check.md` rows tagged intro.
