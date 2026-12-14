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
booklet's seven summary diagrams are in the introduction.
-->

## Three words: axiom, rule, proof

Before the story, three words, each with an example.

Here is a very small game, played with pencil and paper.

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

Anyone can check this proof without being clever. They look at each line
and see that it is either the axiom or 3 more than an earlier line. It is
exactly like checking your friend's route in chapter 1: read it, add it
up, done. In mathematics, finding a proof can take years; checking one is
routine.

Now a question about the game. Can it ever write 10? Try: 2, 5, 8, 11. It
has jumped past 10. In fact it never will write 10. Every number the game
writes leaves 2 over when you divide it by 3, because 2 does, and adding 3
never changes what is left over. 10 leaves 1 over. So the sentence "the
game will never write 10" is true.

Notice where that truth came from. Not from playing the game: the game
only writes numbers, and it cannot even say a sentence like "the game
will never write 10". We saw it by standing outside the game and thinking
about it. Hold on to that picture: a truth about a set of rules, seen from
outside the rules. This little game is far too simple to speak about
itself. Gödel's surprise was that the same thing happens even with rules
rich enough to do so.

## Proof in real mathematics

Real mathematics plays the same game with richer axioms. Here is a real
proof, of the statement "the sum of two even numbers is even".

1. An even number is 2 times a whole number. That is what "even" means.
2. So two even numbers can be written as 2 × a and 2 × b, where a and b
   are whole numbers.
3. Their sum is 2 × a + 2 × b, which is the same as 2 × (a + b).
4. a + b is a whole number, so the sum is 2 times a whole number. It is
   even.

Four short steps cover every pair of even numbers there will ever be. You
do not have to try 4 + 6, then 10 + 12, then a million more. That is the
power of proof.

A second example is more than two thousand years old. A **prime number**
can be divided exactly only by 1 and by itself: 2, 3, 5, 7, 11, 13, and so
on. Do the primes ever end? Euclid proved that they do not. Take any list
of primes, say 2, 3 and 5. Multiply them together and add 1: 2 × 3 × 5 + 1
= 31. Divide 31 by any prime on the list and 1 is always left over. So
whatever prime divides 31 is not on the list. The same works for any list,
however long: some prime is always missing. So there is no largest prime.

## A truth waiting for its proof

Not every truth has a proof yet. Here is a statement that mathematicians
have wondered about for centuries:

> **Every even number greater than 2 is the sum of two prime numbers.**

Try it: 4 = 2 + 2, 6 = 3 + 3, 8 = 3 + 5, 10 = 5 + 5, 12 = 5 + 7, 100 = 3 +
97. Computers have checked every even number up to four billion billion
(4 followed by eighteen zeros) and found no exception. Yet nobody has
proved it. It could still fail for some even number further on.

Now notice something. The statement is already true, or already false.
If it is true, it was true before anyone checked a single number. If it
is false, there is an even number, right now, that is not the sum of two
primes, though nobody has found it. Either way, the truth does not wait
for the proof.

Nobody knows whether this statement will ever be proved. What Gödel found
was stronger: statements that are true and that, with the rules in hand,
can *never* be proved.

## A dream of certainty

At the start of the twentieth century, mathematicians had a grand hope:
to find one set of axioms and rules strong enough to prove *every* true
statement about numbers, and never a false one. Then every question in
mathematics could, at least in principle, be settled. The most
influential mathematician of the day, David Hilbert, gave the hope its
motto: "We must know. We will know."

He spoke those words at a meeting in Königsberg in September 1930. In the
same city, a day earlier, at a smaller conference, a quiet young
logician from Vienna, Kurt Gödel, had already announced the result that
would end the dream. Almost no one present grasped it yet. He published
it the next year, in 1931.

## An old riddle

Gödel's idea starts from a riddle older than any of this, discussed since
ancient Greece. Read this sentence:

> **This sentence is false.**

Take it slowly, one case at a time.

- **Suppose it is true.** Then what it says holds. It says that it is
  false. So it is false.
- **Suppose it is false.** Then what it says does not hold. It says that
  it is false, and that does not hold, so it is not false. It is true.

Each answer turns into the other. Think of a light switch wired so that
switching it on turns it off, and switching it off turns it on. It could
never stay in one position. The sentence is like that switch: it never
comes to rest.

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
statement cannot be proved using these rules".

Now suppose the rules never prove anything false. Follow the two cases.

- **Suppose it can be proved.** Then the rules have proved a statement
  that says it cannot be proved. The rules have proved something false.
  But we assumed they never do. So this case is impossible.
- **So it cannot be proved.** But that is exactly what it says. So what it
  says is true.

The statement is **true**, and the rules **cannot prove it**.

Set the two side by side. "This sentence is false" flips from true to
false and back, and never rests. "This statement cannot be proved" comes
to rest at once: true, and unprovable by these rules. The difference is
the one word Gödel changed. "False" and "cannot be proved" are not the
same thing. A false statement and a true one cannot be the same sentence,
which is why the riddle has no answer. But a true statement that the
rules cannot reach is no contradiction at all. It only means that the
rules do not reach every truth, just as the little game could never
write 10.

The theorem in its full form, as sharpened by Barkley Rosser in 1936,
asks even less of the rules: it is enough that they never contradict
themselves. In plain terms, any set of rules that can be
written down and checked step by step, that is free of contradiction, and
that is rich enough for ordinary arithmetic contains true statements it
cannot prove.

## Can we patch the hole?

The natural reply is: then add that statement as a new rule.

You can. But the new, larger set of rules is again free of contradiction
and rich enough for arithmetic, so Gödel's method builds a new statement
that *it* cannot prove. Patch that one, and another appears. However many
rules you add, as long as the list can still be checked step by step,
there is always a true statement left over.

Each such statement can be proved from a larger set of rules. What Gödel
showed is that no one set of rules proves them all.

This is not a gap that more effort will close, the way a better method
might one day close the gap in chapter 1. It is proven, and it is
permanent.

## Back to the three layers

In chapter 1 you met three things: what we can find quickly, what we can
check quickly, and what is true.

A proof belongs to the middle layer. A proof is something you can check,
one step at a time, like a route. Some proofs are very hard to find, but
once found, checking them is routine.

Chapter 1 asked whether *finding* is really harder than *checking*, and
nobody knows. Gödel answered a different question, about the next gap:
whether everything *true* can be *checked* by a proof. It cannot. For his
statement the trouble is not that the proof is hard to find. With these
rules, there is no proof to find.

So the layers really are different (figure I.1 in the introduction).
What can be found quickly sits inside
what can be checked, which sits inside what is true. Whether everything
that can be checked quickly can also be found quickly, nobody knows. That
what can be checked by proof falls short of what is true is proven.

## What Gödel did not say

Results this surprising are easy to stretch. Three warnings:

- It does **not** say that everything is uncertain. Most of mathematics is
  proved, and those proofs stand.
- It does **not** say these truths are beyond our understanding. You have
  just understood why one of them is true.
- It does **not** prove anything about God. It says one precise thing:
  in mathematics, truth is larger than what any one set of rules can
  prove.

But look again at the case argument. We said the statement is true *if the
rules never prove anything false*. How do we know that about our rules?
Can the rules prove it about themselves?

*Answers are at the back of the booklet.*

## Answers (for the answers page)

- The puzzle. No, the rules cannot prove it. If they did, they would have
  proved a statement that says it cannot be proved, which would be false,
  and we supposed the rules never prove anything false. So it cannot be
  proved, and that is exactly what it says: it is true. This holds for any
  set of rules that can be checked step by step, is free of contradiction
  and is rich enough for arithmetic. Unlike "this sentence is false", it
  is not a paradox: "cannot be proved" and "false" are different things,
  and the gap between them is the whole point.
- The little game. It writes 2, 5, 8, 11, 14, and so on: every number that
  leaves 2 over when divided by 3. It never writes 10, which leaves 1 over.

## Claims to verify

See `notes/fact-check.md` rows tagged ch2.
