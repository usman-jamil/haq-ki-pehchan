# 2. The shock

Status: draft

<!--
Role in the argument: the first pillar (step B in OUTLINE.md). Unlike
chapter 1, this is proven: truth is larger than proof. Wording rule: "beyond
proof" only. Never "beyond comprehension". The chapter returns to the three
layers from chapter 1 and keeps them distinct.

Illustrations were taken out of the chapters on 14 December 2026, at
the author's request, until the text is complete; the files stay in
en/illustrations/ and en/figures/ (see notes/illustrations.md). The
booklet's diagrams sit in the chapters they explain: figure 2.1, the
three layers (was I.1 in the introduction), is drawn by
tools/ch2_figures.py and relabelled after 13.3 of
notes/reviews/revision-proposal-2026-12.md: the two gaps are of
different kinds, and "proved is true" needs sound rules.
-->

## Three words: axiom, rule, proof

Before the story, three words, shown with a very small game played with
pencil and paper.

- **An axiom** is a starting point that everyone accepts without proof.
  Our game has one axiom: *the number 2 is written on the page.*
- **A rule** is an allowed step. Our game has one rule: *if a number is
  on the page, you may write the number that is 3 larger.*
- **A proof** is a chain of allowed steps that starts from the axioms.

Here is a proof that the game can write 14:

| Line | Number | Why it is allowed |
| --- | --- | --- |
| 1 | 2 | the axiom |
| 2 | 5 | the rule, from line 1 |
| 3 | 8 | the rule, from line 2 |
| 4 | 11 | the rule, from line 3 |
| 5 | 14 | the rule, from line 4 |

Anyone can check this proof, line by line, just as you checked your
friend's route in chapter 1. In mathematics, finding a proof can take
years; checking one is routine.

Now a question about the game. Can it ever write 10? Try: 2, 5, 8, 11. It
has jumped past 10. In fact it never will write 10. Every number the game
writes leaves 2 over when you divide it by 3, because 2 does, and adding 3
never changes what is left over. 10 leaves 1 over. So the sentence "the
game will never write 10" is true.

Notice where that truth came from. Not from playing the game, which only
writes numbers and cannot even say such a sentence. We saw it by standing
outside the game and thinking about it: a truth about a set of rules,
seen from outside the rules. Gödel's surprise was that the same thing
happens even with rules rich enough to speak about themselves.

## Proof in real mathematics

Real mathematics plays the same game with richer axioms. Here is a real
proof, more than two thousand years old. A **prime number**
can be divided exactly only by 1 and by itself: 2, 3, 5, 7, 11, 13, and so
on. Do the primes ever end? Euclid proved that they do not. Take any list
of primes, say 2, 3 and 5. Multiply them together and add 1: 2 × 3 × 5 + 1
= 31. Divide 31 by any prime on the list and 1 is always left over. So
whatever prime divides 31 is not on the list. The same works for any list,
however long: some prime is always missing. So there is no largest prime.

A few short steps cover every list there will ever be. That is the power
of proof.

## A truth waiting for its proof

Not every truth has a proof yet. Here is a statement that mathematicians
have wondered about for centuries:

> **Every even number greater than 2 is the sum of two prime numbers.**

Try it: 4 = 2 + 2, 6 = 3 + 3, 8 = 3 + 5, 10 = 5 + 5, 12 = 5 + 7, 100 = 3 +
97. Computers have checked every even number up to four billion billion
(4 followed by eighteen zeros) and found no exception. Yet nobody has
proved it. It could still fail for some even number further on.

Yet the statement is already true, or already false, as most
mathematicians hold. If it is false, there is an even number, right now,
that is not the sum of two primes, though nobody has found it. Either
way, the truth does not wait for the proof.

Nobody knows whether this statement will ever be proved. What Gödel found
was stronger: statements that are true and that, with the rules in hand,
can *never* be proved.

## A dream of certainty

At the start of the twentieth century, mathematicians hoped to find one
set of axioms and rules strong enough to prove *every* true statement
about numbers, and never a false one. The most influential mathematician
of the day, David Hilbert, gave the hope its motto at a meeting in
Königsberg in September 1930: "We must know. We will know."

A day earlier, in the same city, a quiet young logician from Vienna, Kurt
Gödel, had already announced the result that would end the dream. He
published it in 1931.

## An old riddle

Gödel's idea starts from a riddle older than any of this, discussed since
ancient Greece. Read this sentence:

> **This sentence is false.**

Take it slowly, one case at a time.

- **Suppose it is true.** Then what it says holds. It says that it is
  false. So it is false.
- **Suppose it is false.** Then what it says does not hold. It says that
  it is false, and that does not hold, so it is not false. It is true.

Each answer turns into the other, like a switch wired so that turning it
on turns it off. It never comes to rest.

Where does the trouble come from? Not from a sentence speaking about
itself. That is harmless. A library gives every book a number. Suppose a
page inside book number 4512 says: "Book 4512 has fewer than 100 pages."
That sentence speaks about the very book it is printed in, and it is
simply true or false: count the pages. The trouble starts only when a
sentence speaks about itself *and* denies its own truth.

The same knot can be tied without a sentence. An old story tells of a
village barber who shaves every man in the village who does not shave
himself, and no one else. Who shaves the barber?

- If he shaves himself, he is a man who shaves himself, and the barber
  shaves no such man. So he does not.
- If he does not shave himself, he is one of the men the barber shaves.
  So he does.

This time there is a way out: no such barber can exist. The description
contradicts itself, so nothing in the world can fit it. This is one of
the most useful tools in mathematics, called **proof by contradiction**:
suppose something exists, follow the steps, reach a contradiction, and
conclude that it cannot exist. Gödel uses it in a moment, and Turing uses
it in chapter 4.

Gödel changed one word in the riddle. Instead of *false*, he used *cannot
be proved*.

## The puzzle

> **Puzzle.** Suppose a set of rules never proves anything false. Here is
> a statement:
>
> **"This statement cannot be proved by these rules."**
>
> Could the rules prove it? And if they cannot, is it true or false?
> Take a few minutes before you read on.

Gödel did something clever to make this precise. It is the library again.
Once every book has a number, a page can speak about a book by its
number, even about the book it is printed in. Gödel gave every statement
and every proof a number, like a code. Then a statement *about numbers*
could secretly be a statement *about proofs*, even about itself. Inside
ordinary arithmetic he built a statement that says, in effect, "this
statement cannot be proved using these rules". It is a statement about
whole numbers, and "true" here means what it always means for such a
statement: it is so for the ordinary whole numbers 0, 1, 2, 3 and so on.

Now suppose the rules never prove anything false. Follow the two cases.

- **Suppose it can be proved.** Then the rules have proved a statement
  that says it cannot be proved. The rules have proved something false.
  But we assumed they never do. So this case is impossible.
- **So it cannot be proved.** But that is exactly what it says. So what it
  says is true.

The statement is **true**, and the rules **cannot prove it**.

Set the two side by side. "This sentence is false" never comes to rest.
"This statement cannot be proved" comes to rest at once: true, and
unprovable by these rules. That is the one word Gödel changed. A true
statement that the rules cannot reach is no contradiction at all. It only
means that the rules do not reach every truth, just as the little game
could never write 10.

The puzzle assumed something strong: that the rules never prove anything
false. Gödel's argument needs less. It is enough that the rules never
contradict themselves. (Barkley Rosser showed in 1936 that the denial of
such a statement cannot be proved either.) In plain terms: any set of
rules that can be written down and checked step by step, that is free of
contradiction, and that is rich enough for ordinary arithmetic leaves
some true statement about whole numbers unproved.

## Can we patch the hole?

The natural reply is: then add that statement as a new rule.

You can. But the larger set of rules is again free of contradiction and
rich enough for arithmetic, so Gödel's method builds a new statement that
*it* cannot prove. However many rules you add, as long as the list can
still be checked step by step, a true statement is left over. Each one
can be proved from larger rules; no one set proves them all. This gap is
not one that more effort will close. It is proven.

## Back to the three layers

In chapter 1 you met three things: what we can find, what we can check,
and what is true. A proof belongs to the middle layer: it is checked one
step at a time, like a route. Chapter 1 asked whether *finding* is really
harder than *checking*. Gödel answered a different question: whether
everything *true* can be *checked* by a proof. It cannot. For his
statement the proof is not merely hard to find. With these rules, there
is none.

> **Figure 2.1 (diagram, half page).** The three layers:
> `en/figures/ch2-three-layers.svg`. Inside, "found quickly" (terracotta,
> lantern); around it, "checked (step by step)" (green, tick); around
> that, "true" (saffron, sun). A question mark on the inner border; on the
> outer one, "No one set of rules reaches all of it", with the note "if
> the rules never prove anything false". Caption: "A picture of how the
> ideas sit, not a theorem."

The two gaps are of different kinds. The inner one, between finding and
checking, is about *time*, and nobody knows whether it is real. The outer
one, between what the rules can prove and what is true, is about
*possibility*: some proofs do not exist at all. That gap is proven.

One more thing the picture hides. "Whatever is proved is true" holds
only if the rules never prove anything false. Keep that in mind; the next
chapter is about it.

## What Gödel did not say

Results this surprising are easy to stretch. Three warnings:

- It does **not** say that everything is uncertain. Most of mathematics is
  proved, and those proofs stand.
- It does **not** say these truths are beyond our understanding. You have
  just seen why one of them is true, *given* that the rules never prove
  anything false. You recognised it by reasoning about the rules from
  outside, not by a proof inside them.
- It does **not** prove anything about God. It says one precise thing:
  in mathematics, truth is larger than what any one set of rules can
  prove.

So here is the first case of the title's question. You recognised a
truth that the rules could not prove. But that recognition rested on
something: we said the statement is true *if the rules never prove
anything false*. How do we know that about our rules? Can the rules prove
it about themselves?

*Answers are at the back of the booklet.*

## Answers (for the answers page)

- The puzzle. No, the rules cannot prove it. If they did, they would have
  proved a statement that says it cannot be proved, which would be false,
  and we supposed the rules never prove anything false. So it cannot be
  proved, and that is exactly what it says: it is true. Gödel's argument
  needs only that the rules are free of contradiction (and can be checked
  step by step, and are rich enough for arithmetic). Unlike "this sentence is false", it
  is not a paradox: "cannot be proved" and "false" are different things,
  and the gap between them is the whole point.
- The little game. It writes 2, 5, 8, 11, 14, and so on: every number that
  leaves 2 over when divided by 3. It never writes 10, which leaves 1 over.

## Claims to verify

See `notes/fact-check.md` rows tagged ch2.
