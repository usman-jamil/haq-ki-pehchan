# 2. The shock

Status: draft

<!--
Role in the argument: the first pillar (step B in OUTLINE.md). Unlike
chapter 1, this is proven: truth is larger than proof. Wording rule: "beyond
proof" only. Never "beyond comprehension". The chapter returns to the three
layers from chapter 1 and keeps them distinct.

Illustration briefs are marked "Illustration 2.x". They are instructions
for the illustrator, not text for the reader. Full list and status:
notes/illustrations.md. Diagrams are drawn in en/figures/ by tools/.
-->

> **Illustration 2.1 (opening, full width).** A college classroom in
> Pakistan in the afternoon, ceiling fans turning, light coming through
> tall windows. A teacher in a grey shalwar kameez and waistcoat has just
> written one short line on the blackboard and stepped back. Students in
> the front rows (boys and girls, some in dupatta, one in a cap) lean
> forward; one has stopped writing mid-word; one is smiling as if she
> has seen a trick. The words on the board are left blank for the Urdu
> line set in layout.

## A dream of certainty

At the start of the twentieth century, mathematicians had a grand hope.

Mathematics already worked like a careful game. You begin with a few rules
that everyone accepts, called **axioms**. From them you take one small,
allowed step at a time, and the chain of steps is called a **proof**.
Anyone can check a proof: they only have to see that each step follows the
rules. It is exactly like checking your friend's route in chapter 1. Read
it, add it up, done.

The hope was to find one set of rules strong enough to prove *every* true
statement about numbers, and never a false one. Then every question in
mathematics could, at least in principle, be settled. The greatest
mathematician of the day, David Hilbert, gave the hope its motto: "We must
know. We will know."

> **Illustration 2.2 (half page).** An old printing press in a narrow
> lane of a book bazaar, a printer in a kurta feeding sheets in. Out of
> the press comes a neat stack of printed sheets, each marked with a green
> tick. Behind the press, far larger than the stack, a hillside of
> sheets glows in saffron light, untouched by the press. The press is
> proof; the hillside is truth. No words on the sheets.

He spoke those words at a meeting in Königsberg in September 1930. In the
same city, a day earlier, at a smaller conference held alongside that
meeting, a quiet young logician from Vienna, Kurt Gödel, had already
announced the result that would end the dream. Few people in the room
understood it yet. He published it the next year, in 1931.

## An old riddle

Gödel's idea starts from a riddle older than any of this. Read this
sentence:

> **This sentence is false.**

If it is true, then what it says holds, so it is false. If it is false,
then what it says does not hold, so it is true. It goes round and round
and never settles. It is a riddle, not mathematics.

> **Illustration 2.3 (half width).** The back of a brightly painted
> Pakistani truck on a highway, its tailboard decorated with flowers and
> peacocks like real truck art. Where the usual line of poetry would be,
> there is a single painted line (left blank for the Urdu "This sentence is
> false"). A boy on a motorbike behind the truck reads it with his head
> tilted, puzzled.

Gödel changed one word. Instead of *false*, he used *cannot be proved*.

## The puzzle

> **Puzzle.** Here is the statement:
>
> **"This statement cannot be proved."**
>
> Is it true or false? Take a few minutes before you read on.

Gödel did something clever to make this precise. He gave every statement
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

There is no going round in circles this time. The riddle had no answer.
Gödel's statement has a clear one: true, and beyond proof.

> **Figure 2.4 (diagram, half page).** The two cases as a simple flow:
> `en/figures/ch2-two-cases.svg`. "Can it be proved?" splits into "Yes:
> the rules prove something false (impossible)" and "No: then what it says
> is true". The second branch ends in the saffron sun.

Gödel's actual theorem asks even less of the rules: it is enough that they
never contradict themselves. In plain terms, any set of rules that can be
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

> **Illustration 2.5 (half width).** A rooftop water tank with a small leak.
> A man in a vest and shalwar, sleeves rolled up, has wrapped one patch
> round it and is pressing a second patch on, while a new drip has already
> started just below. His expression: amused patience, not despair.

This is not a gap that more effort will close, the way a better method
might one day close the gap in chapter 1. It is proven, and it is
permanent.

## Back to the three layers

In chapter 1 you met three things: what we can find, what we can check,
and what is true.

A proof belongs to the middle layer. A proof is something you can check,
one step at a time, like a route. Some proofs are very hard to find, but
once found, checking them is routine.

Chapter 1 asked whether *finding* is really harder than *checking*, and
nobody knows. Gödel answered a different question, about the next gap:
whether everything *true* can be *checked* by a proof. It cannot. For his
statement the trouble is not that the proof is hard to find. With these
rules, there is no proof to find.

So the layers really are different. What can be found sits inside what can
be checked, which sits inside what is true. Whether the first two are the
same, nobody knows. That the last two are not the same is proven.

> **Figure 2.6 (diagram, half page).** Three nested regions:
> `en/figures/ch2-three-layers.svg`. Inside, "found" (terracotta,
> lantern); around it, "checked / proved" (green, tick); around that,
> "true" (saffron, sun). A question mark sits on the border between the
> inner two; a firm line, marked "No one set of rules reaches all of it",
> sits between the outer two.

## What Gödel did not say

Results this surprising are easy to stretch. Three warnings:

- It does **not** say that everything is uncertain. Most of mathematics is
  proved, and those proofs stand.
- It does **not** say these truths are beyond our understanding. You have
  just understood why one of them is true.
- It does **not** prove anything about God. It says one precise thing:
  in mathematics, truth is larger than what any one set of rules can
  prove.

Still, that one thing is worth a moment's thought outside mathematics.
Many of us now trust only what can be checked. Yet in the most exact
subject we have, checking does not reach every truth.

But look again at the case argument. We said the statement is true *if the
rules never prove anything false*. How do we know that about our rules?
Can the rules prove it about themselves?

That is the next chapter.

*Answers are at the back of the booklet.*

## Answers (for the answers page)

- The puzzle. Within a given set of rules that can be checked step by step,
  is free of contradiction and is rich enough for arithmetic, the statement
  cannot be proved by those rules, and so it is true. Unlike "this sentence
  is false", it is not a paradox: "cannot be proved" and "false" are
  different things, and the gap between them is the whole point.

## Claims to verify

See `notes/fact-check.md` rows tagged ch2.
