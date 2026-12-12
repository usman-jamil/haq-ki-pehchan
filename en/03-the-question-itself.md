# 3. The question itself

Status: outline

## Purpose

State P vs NP in plain language and make clear it is unsolved. This is the
chapter where the problem is discussed at length (budget up to 1,400 words).

## Points to cover

- P: problems where a solution can be found quickly.
- NP: problems where a proposed solution can be checked quickly.
- Everything in P is in NP (if you can find it, you can check it). So NP
  contains P.
- "Contains" does not mean "bigger": every set is a subset of itself. The
  open question is whether NP has anything extra.
- Analogy: everyone in Lahore lives in Punjab. We know Punjab is bigger
  because we can point to someone in Faisalabad. For P and NP nobody has
  yet proved that a "Faisalabad" problem exists.
- History in brief: Cook (1971), Levin, Karp's 21 problems (1972). Thousands
  of problems turned out to be the same problem in disguise (NP-complete).
- Most researchers believe P is not equal to NP. Belief is not proof.
- Why not chess? Chess is hard in a different way. For chess played on
  ever larger boards, it is proven that no fast method can always find the
  winning move. And unlike the seating plan, there is no known quick way
  even to check that a claimed winning strategy really wins: the strategy
  itself can be enormous. The seating plan is the right example because
  checking it is easy. (Do not say chess is proven to lie outside NP; that
  is not known.)

## Puzzle

Is recognising easier than finding? Ask the reader to think of an example
from their own life.

## Claims to verify

See `notes/fact-check.md` rows tagged ch3.
