# Fact-check ledger

Every factual claim in the booklet gets a row. A chapter cannot be marked
final while any of its rows is unverified.

Status values: `unverified`, `verified`, `corrected`, `dropped`.
A row is verified only when the Source column names something a reader
could look up (book, paper, encyclopedia entry, official page).

IDs are permanent. Rows for removed material are marked `dropped`, not
deleted.

| ID | Ch | Claim | Status | Source | Notes |
| --- | --- | --- | --- | --- | --- |
| F25 | 0, 1 | AI has begun to help solve mathematical problems that stood open for decades | verified | Scientific American, 12 Feb 2026, "AI uncovers solutions to Erdős problems, moving closer to transforming math" (scientificamerican.com/article/ai-uncovers-solutions-to-erdos-problems-moving-closer-to-transforming-math); Quanta Magazine, 3 Aug 2026, "How AI Tore Through a Mathematical Community" (quantamagazine.org/how-ai-tore-through-a-mathematical-community-20260803) | Checked 2026-12-13: SciAm reports AI tools helped move about 100 Erdős problems to solved, and says AI is nowhere near solving major open problems. Keep "help solve" and "open for decades"; do not say "hardest problems". Many AI-solved Erdős problems were obscure rather than hard |
| F26 | 0 | P vs NP is still unsolved | unverified | | Recheck just before printing |
| F27 | 0 | In 1931 Gödel proved that any consistent system of rules rich enough for arithmetic contains true statements it cannot prove | unverified | | Preface wording corrected from "can never be proven". See F17 |
| F01 | 1 | Generalised Sudoku (n² x n² grids) is NP-complete | dropped | | Sudoku replaced; ch1 now uses a route through Pakistani cities (F31) |
| F28 | 1 | Seating guests at k tables so no feuding pair shares a table is graph colouring, which is NP-complete for 3 or more tables | dropped | | Karp 1972 (chromatic number); Garey, Johnson and Stockmeyer 1976 (3-colouring) |
| F29 | 1 | 300 guests at 3 tables: 3^300 plans, a 144-digit number; a billion checks a second since the universe began covers only a 27-digit number | dropped | | 3^300 ≈ 1.37 × 10^143 (computed). Age of universe 13.8 billion years ≈ 4.35 × 10^17 s; × 10^9 ≈ 4.35 × 10^26 (computed). Source the age of the universe |
| F31 | 1 | Travelling salesman: deciding whether a route under a given length exists is NP-complete; finding the shortest route is at least as hard | unverified | | Karp 1972; Garey and Johnson, Computers and Intractability (1979) |
| F32 | 1 | City coordinates used for the eight cities in ch1 | verified | English Wikipedia articles for Lahore, Islamabad, Peshawar, Quetta, Gwadar, Karachi, Sukkur, Multan (coordinates line, read 2026-12-13) | Rounded to 2 decimals in `tools/ch1_route.py`. Four cities moved by up to 0.02°; this changed the shortest route from 3,280 to 3,270 km (see F33) |
| F33 | 1 | Ch1 numbers: straight-line distances; 2,520 routes for 8 cities; only one route under 3,400 km (3,270 km, also the shortest); friend's route 3,470 km | verified | Computed by `tools/ch1_route.py` from the F32 coordinates; legs of both routes added by hand | Rerun after any change to cities or coordinates. Shortest legs: 270+140+600+730+470+370+380+310 |
| F34 | 1 | 20 cities: about 6 × 10^16 routes, about 2 years at a billion a second; 30 cities: about 4.4 × 10^30 routes, about 10,000 times the age of the universe | unverified | | 19!/2 and 29!/2 (computed). Source the age of the universe (13.8 billion years) |
| F35 | 1 | Clever methods have found the shortest route through tens of thousands of points | unverified | | Concorde solver, 85,900-point instance solved 2006 (Applegate, Bixby, Chvátal, Cook) |
| F36 | 1 | School van, delivery and courier routes are problems of the same hard kind | unverified | | Vehicle routing generalises the travelling salesman problem |
| F02 | 1 | P vs NP is one of seven Clay Millennium Prize problems, announced in 2000, worth US$1 million each, and is unclaimed | unverified | | Check claymath.org |
| F03 | - | "Algorithm" derives from the Latinised name of al-Khwarizmi | dropped |  | Heritage chapter removed |
| F04 | - | "Algebra" derives from al-jabr in the title of his book (c. 820) | dropped |  | Heritage chapter removed |
| F05 | - | Al-Khalil ibn Ahmad (8th c.) computed letter permutations for Kitab al-Ayn | dropped |  | Heritage chapter removed |
| F06 | - | Al-Kindi (9th c.) wrote the first known description of frequency analysis | dropped |  | Heritage chapter removed |
| F07 | - | Panini was born at Shalatura, near present-day Attock, Pakistan | dropped |  | Heritage chapter removed |
| F08 | - | Panini's grammar is cited as a precursor of formal language notation | dropped |  | Heritage chapter removed |
| F09 | - | Al-Biruni estimated the Earth's radius from Nandana, near Pind Dadan Khan, Jhelum | dropped |  | Heritage chapter removed |
| F10 | - | Taxila was an ancient centre of learning | dropped |  | Heritage chapter removed |
| F11 | 3 | Cook published the NP-completeness of SAT in 1971 | unverified |  | Supports "open since 1971" in ch1 |
| F12 | - | Levin found the result independently in the USSR | dropped |  | History trimmed when P vs NP moved into ch1 |
| F13 | - | Karp listed 21 NP-complete problems in 1972 | dropped |  | History trimmed when P vs NP moved into ch1 |
| F14 | 1 | Most complexity researchers believe P ≠ NP | unverified |  | Gasarch polls are the usual source |
| F15 | - | Primality testing is in P (AKS, 2002) | dropped |  | Not used |
| F30 | - | Generalised chess (n x n boards) is proven to need exponential time; no fast check of a winning strategy is known | dropped |  | Chess aside cut when P vs NP moved into ch1 (single subject) |
| F16 | 2 | Gödel published the incompleteness theorems in 1931 | unverified |  | Ch2 calls him "a quiet young logician from Vienna" and does not state his age (born April 1906) |
| F17 | 2 | Statement of the first incompleteness theorem as worded in ch2: any system of rules that is free of contradiction and rich enough for ordinary arithmetic contains true statements it cannot prove | unverified |  | Must include "free of contradiction" and "rich enough for arithmetic". The ch2 case argument assumes the rules never prove anything false (soundness) and says so; the text notes that Gödel's theorem needs only consistency (with Rosser's 1936 refinement for plain consistency). The rules must also be a fixed list that can be checked mechanically; ch2 does not say this, which is acceptable at this level |
| F18 | - | Gödel's 1956 letter to von Neumann anticipated P vs NP | dropped |  | Not used |
| F19 | 3 | Second incompleteness theorem as worded in ch3: if a system of rules is free of contradiction and rich enough for ordinary arithmetic, it cannot prove that it is free of contradiction | unverified |  | Needs the same conditions as F17 (rules listed mechanically, enough arithmetic; the formal consistency statement chosen in the standard way). Gödel stated it in the 1931 paper (Theorem XI) with a proof sketch; the first full proof is in Hilbert and Bernays, Grundlagen der Mathematik vol. 2 (1939). Ch3 now says "In the same paper of 1931, Gödel stated that they cannot, with an outline of the proof" |
| F20 | 3 | Cantor's theorem: every set has more subsets than members, infinite sets included; Cantor showed this in 1891 | unverified |  | Cantor 1891, "Über eine elementare Frage der Mannigfaltigkeitslehre" (the diagonal argument). Ch3 tells it as the teacher's slip: the set of students whose names are not on their own slip |
| F21 | 3 | There is no set of everything, in the set theory mathematicians ordinarily use | unverified |  | Standard set theory (ZFC). Ch3's argument: such a set would have all its subsets among its members, so at least as many members as subsets, against Cantor (F20). Some less common set theories (Quine's New Foundations) do have a universal set, which is why ch3 says "ordinarily use" |
| F22 | 4 | Turing proved the halting problem undecidable in 1936 | unverified |  |  |
| F23 | 6 | Ayah references 7:172, 2:23, 4:82, 2:3, 17:85, 2:255, 7:12 support the ideas ch6 cites them for | unverified |  | Proofreaders to confirm. Cited by reference only; no translation is printed |
| F24 | 6 | Iblis's refusal is attributed to pride in the Quranic account | unverified |  |  |
| F37 | 5 | Any statistic or study cited about loneliness, injustice or wellbeing | unverified | | None cited yet. Add one row per figure if any is used; otherwise keep the chapter free of numbers |
| F38 | 1 | Every map of Pakistan in the booklet follows the official map issued by the Survey of Pakistan, including its depiction of Jammu and Kashmir | unverified | | Check the illustrator's artwork for 1.1, 1.2, 1.4 and any later map against the current official map before printing. The SVGs in `en/figures/` carry city dots only, no border |
| F39 | 2 | Hilbert said "We must know. We will know." at a meeting in Königsberg in September 1930 | unverified | | Address of 8 September 1930 to the Society of German Scientists and Physicians; the words are also on his gravestone in Göttingen |
| F40 | 2 | Gödel announced his incompleteness result in Königsberg a day before Hilbert's address, at a smaller conference held alongside that meeting | unverified | | Round-table discussion of 7 September 1930 at the conference on the epistemology of the exact sciences, held alongside the larger meeting |
| F41 | 2 | Adding the unprovable statement as a new rule produces a new system with its own unprovable true statement, without end | unverified | | Follows from the theorem applying to any consistent, effectively listed extension rich enough for arithmetic |
| F42 | 2 | Gödel gave every statement and proof a number (Gödel numbering), so that arithmetic statements can speak about provability, including their own | unverified | | Standard account; any textbook on the incompleteness theorems |
| F43 | 3 | Gödel's second theorem appeared in the same 1931 paper as the first | unverified | | "Über formal unentscheidbare Sätze der Principia Mathematica und verwandter Systeme I", Monatshefte für Mathematik und Physik 38 (1931). See F19 on the proof sketch |
| F44 | 3 | A system that contains a contradiction can prove anything at all, including that it has no contradiction; so a system of this kind that proves it is free of contradiction is not | unverified | | Principle of explosion (classical logic), together with F19 |
| F45 | 3 | A system of this kind that is free of contradiction cannot prove that whatever it proves is true (and so cannot prove that it never proves anything false) | unverified | | Follows from F19: "never proves 0 = 1" is one case of "never proves anything false". Löb's theorem (1955) gives the sharper form. "Whatever it proves is true" is a schema, not one sentence (Tarski); acceptable at this level |
| F46 | 3 | Adding "these rules are free of contradiction" (or "never prove anything false") as a new rule gives a larger system to which the second theorem applies again | unverified | | The larger system is still listed mechanically and rich enough for arithmetic. Turing 1939 (ordinal logics) and Feferman 1962 study this tower of extensions |
| F47 | 3 | The freedom from contradiction of arithmetic can be proved, but only with other rules from outside it, whose own freedom from contradiction is then open to the same question | unverified | | Gentzen 1936 proved Peano arithmetic consistent using induction up to the ordinal ε0, which arithmetic itself cannot prove (F19). Ch3 does not name Gentzen |
| F48 | 3 | A set with 3 members has 8 subsets, with 4 members 16 (2 to the power n, counting the empty set and the whole set) | unverified | | Computed; the eight are listed in the ch3 answers and drawn by `tools/ch3_figures.py` |
| F49 | 3 | Infinities come in sizes, and above every infinity there is a larger one | unverified | | Follows from Cantor's theorem (F20) applied again and again |
| F50 | 3 | Cantor's diagonal argument and Gödel's construction use the same twist (each builds something that speaks about, or disagrees with, the very thing it is matched with) | unverified | | Gödel's proof is usually described as a diagonal argument (the diagonal lemma). Ch3 presents this as a likeness of method, not as one result |
