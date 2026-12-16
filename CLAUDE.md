# Instructions for Claude

This repository is a short Urdu booklet. Read `README.md` and `OUTLINE.md`
before changing anything.

## Audience and aim

- Readers are young people in Pakistan, many of them sceptical.
- The booklet has ONE subject: truth, proof and the recognition of truth.
  It keeps two questions apart: (A) can a truth exist without proof? and
  (B) can a person recognise a truth without proof? The title asks B. Do
  not add a second theme (for example the scientific heritage of the
  region).
- Unifying principle: the limits of a method of knowing are not
  necessarily the limits of truth itself.
- The motivation is intellectual: many people quietly assume that only
  what is proved or verified counts as known, and mathematics now has
  something exact to say about that assumption. The booklet makes no
  social, moral or societal argument (loneliness, injustice, progress,
  morality, the meaning of life). That argument was removed on 16
  December 2026 (`notes/reviews/revision-proposal-2026-12.md`); do not
  bring it back or replace it with other social content.
- The aim is to invite reflection on ultimate truth and the recognition of
  Allah (al-Haqq), not to win an argument. The reader is free to think in
  any direction.

## Rules for the content

1. **Never overclaim.** P vs NP is unproven. Gödel's theorems do not prove
   the existence of Allah; they show that truth is larger than proof. Say so
   plainly. General disclaimers (not a proof of Allah, not against
   science, both readings start from the same facts, the reader decides)
   are stated in the preface and the introduction only; the chapters keep
   only the qualifications their accuracy needs (P vs NP unresolved, the
   conditions on Gödel's and Turing's results, consistency vs soundness,
   the standing of each step). Decided 16 December 2026
   (`notes/reviews/revision-proposal-2026-12b.md`).
2. **Analogy is analogy.** Links between mathematics and faith (fitra, iman
   bil-ghayb) are presented as parallels, never as derivations.
3. **No mention of the West, and no comparison between civilisations.**
   Never argue against science; the booklet respects it and builds on it.
   Never be critical or dismissive of the West, or of countries and
   people who do not believe. Honest reflection on our own society is
   fine; comparison with others is not.
4. **One idea per chapter, one puzzle per chapter.** Each chapter has a
   stated role in the argument (see `OUTLINE.md`); a passage that does not
   serve that role is cut. Each idea and puzzle is explained with plain
   worked examples (a rule, an axiom and a proof; a truth; how a
   self-contradiction works), so a reader new to it can follow. Keep to
   the word budget in `OUTLINE.md`.
5. **End with questions.** The final chapter gives no verdict.
6. **Keep three phrases apart.** "Beyond proof" for Gödel and Turing
   (chapters 2 to 4: true, but not provable by a given system; proven),
   "beyond conclusive proof" for chapter 5 (recognised for reasons, though
   no method settles it conclusively; argued), and "beyond comprehension"
   only in chapter 6, with its three strengths kept apart (not currently,
   may never, could not possibly) and never presented as a theorem. Two
   exceptions: the introduction may name all three phrases, each tied to
   its chapter and its standing, and the preface may state the author's
   own belief in truth beyond comprehension, as his belief.
   The step of faith is the next one, that this could point to a
   Creator, and it is always marked as such, with the naturalist reading
   given equal room.
7. **P vs NP is a doorway, not a pillar.** It is unproven. Nothing in the
   argument may rest on it.
8. **Plain language.** No jargon without a one-line explanation. A reader
   with matric-level mathematics must be able to follow.
9. **Quran references** are given as a reference only, in the form
   (Quran 10:6), in English and in Urdu alike. Do not print translations:
   they cannot carry the full expression of the Arabic and can mislead.
   The text may state the idea an ayah is cited for; the proofreaders
   confirm that each reference supports that idea. Cite the Quran where it
   invites looking, reflecting, questioning and asking for evidence, and
   where the booklet describes the Islamic tradition. Never use an ayah as
   a premise in the argument.
   Keep the categories of truth apart: a true statement of mathematics,
   what is provable in a given system, empirical truth, philosophical
   truth, theological truth, and al-Haqq, the Truth, a name of Allah. In
   English, "check" is for the three layers (mathematics) and "verify" for
   the verification rule and empirical confirmation.
10. **Neutral on humans and machines.** Machines are tools people build to
    pursue their own goals. The booklet does not argue that human minds
    escape the limits machines face, nor that they do not.
11. **Illustrations are on hold.** Since 14 December 2026 the chapters
    carry no illustrations until the text is complete; then pictures are
    chosen afresh from the content. Diagrams that explain the argument
    are kept where they explain it: the three layers (ch2), the bridge
    (ch3), beyond proof and beyond comprehension (ch6), the path and the
    two readings (ch7), the chapter 1 map and distance chart (the puzzle
    needs them), and the bookmark. The introduction carries none. When pictures return, people are shown
    in Pakistani dress and Pakistani settings, briefs go in the chapter
    file and are listed in `notes/illustrations.md`, and diagrams are
    drawn as SVG in `en/figures/` by scripts in `tools/`.
12. **Keep examples on topic.** Choose examples that carry the idea without
    pulling attention elsewhere (no weddings, family feuds or named
    characters whose story competes with the point).

## Workflow

- English first, in `en/`. A chapter moves outline -> draft -> final.
- Every factual claim (dates, names, places, theorems) gets a row in
  `notes/fact-check.md`. A chapter is not final while any of its rows is
  unverified. IDs are permanent; rows for removed material are marked
  `dropped`, not deleted.
- Urdu goes in `ur/` only after the English chapter is final. Use the terms
  in `notes/glossary.md` and add new ones there.
- Proofreaders' corrections go in `ur/review-log.md`.
- Update the status table in `README.md` when a chapter changes stage.

## Settled decisions

- Title word: ثبوت (proof), not دلیل. The booklet questions whether truth
  needs proof; it does not question reasoning.
- The title is written to draw readers in. It is not a definition of
  P vs NP; the problem itself is explained in chapter 1.
- "AI" replaces مصنوعی ذہانت everywhere.
- Subtitle: ریاضی اور جدید تحقیق کی روشنی میں, one line. The question about AI
  is left off the subtitle because only chapter 4 is about it.
- Length: this is a booklet, not a book: 100 printed pages at most, all
  in. (The earlier 40 to 50 page limit was lifted on 14 December 2026.)
- Seven chapters plus a preface and an introduction, following the
  single direction in `OUTLINE.md`. The introduction is short: it states
  the two questions and how firm each step will be, without giving away
  the results. The heritage chapter is removed.
- Chapter 5 is "A method and its limits", the philosophical bridge: truth
  and methods; proof, evidence and reasons; what kind of rule the
  verification principle is (a difficulty, not a refutation); knowing
  *that* and understanding *what*. Decided 16
  December 2026; it replaced "What cannot be measured".
- The preface leans, implicitly, towards a higher truth (Allah): the
  title word حق is also al-Haqq, a name of Allah, and the preface says so
  once, as the author's hope. The chapters keep the argument fair to
  both readings. See `notes/reviews/theology-review.md`.
- Printed in full colour on good paper, with a four-colour palette (ink,
  green, terracotta, saffron) on a cream page. Finding, checking and true
  have fixed colours and icons. See `notes/design.md`.
- Found, checked and true are linked layers, not equal ones. The text
  must keep them distinct and never present them as the same thing. The
  two gaps are of different kinds: finding vs checking is about time
  (unproven); proved vs true is about possibility (proven), and "whatever
  is proved is true" holds only for rules that never prove anything false.
  Chapter 1 introduces them lightly; chapters 2 and 3 return to them.
- The chapter 1 puzzle is a route through cities on the map of Pakistan
  (the travelling salesman problem), not Sudoku and not a wedding.

## Open decisions

- Whether the chapters, and not only the preface, should lean towards
  belief (theology review, item 6 and "Tensions left open").
- A scholar's reading of the preface and chapter 6 for the theology,
  separate from the Urdu proofreading, before print.

## Commits

Small commits, one chapter or one concern each. Message format:
`ch3: draft`, `fact-check: verify Gödel date`, `ur ch1: translation`.
