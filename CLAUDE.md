# Instructions for Claude

This repository is a short Urdu booklet. Read `README.md` and `OUTLINE.md`
before changing anything.

## Audience and aim

- Readers are young people in Pakistan, many of them sceptical.
- The booklet has ONE subject: the existence of truth beyond what can be
  verified. Do not add a second theme (for example the scientific heritage
  of the region).
- The motivation: material gain, measurable truth and scientific advancement
  have not solved the social struggles of society, possibly because
  something very fundamental is being missed. State this as a possibility,
  not a conclusion.
- The aim is to invite thinking beyond the tangible, not to win an argument.
  The reader is free to think in any direction.

## Rules for the content

1. **Never overclaim.** P vs NP is unproven. Gödel's theorems do not prove
   the existence of Allah; they show that truth is larger than proof. Say so
   plainly in the text.
2. **Analogy is analogy.** Links between mathematics and faith (fitra, iman
   bil-ghayb) are presented as parallels, never as derivations.
3. **No mention of the West, and no comparison between civilisations.**
   Never argue against science; the booklet respects it and builds on it.
   Never be critical or dismissive of the West, or of countries and
   people who do not believe. Honest reflection on our own society is
   fine; comparison with others is not.
4. **One idea per chapter, one puzzle per chapter.** Each chapter has a
   stated role in the argument (see `OUTLINE.md`); a passage that does not
   serve that role is cut. Keep to the word budget in `OUTLINE.md` (about
   1,000 English words a chapter, up to 1,400 for chapter 1).
5. **End with questions.** The final chapter gives no verdict.
6. **Keep three phrases apart.** "Beyond proof" for Gödel and Turing
   (chapters 2 to 4), "beyond measurement" for chapter 5, and "beyond
   comprehension" only in chapter 6, argued as widely agreed but not a
   theorem. The step of faith is the next one, that this could point to
   a Creator, and it is always marked as such, with the naturalist
   reading given equal room.
7. **P vs NP is a doorway, not a pillar.** It is unproven. Nothing in the
   argument may rest on it.
8. **Plain language.** No jargon without a one-line explanation. A reader
   with matric-level mathematics must be able to follow.
9. **Quran references** are given as a reference only, in the form
   (Quran 10:6), in English and in Urdu alike. Do not print translations:
   they cannot carry the full expression of the Arabic and can mislead.
   The text may state the idea an ayah is cited for; the proofreaders
   confirm that each reference supports that idea.
10. **Neutral on humans and machines.** Machines are tools people build to
    pursue their own goals. The booklet does not argue that human minds
    escape the limits machines face, nor that they do not.
11. **Illustrate generously.** Every chapter carries several illustrations.
    People are shown in Pakistani dress and Pakistani settings. Briefs go
    in the chapter file and are listed in `notes/illustrations.md`;
    diagrams are drawn as SVG in `en/figures/` by scripts in `tools/`.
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
- Length: 40 to 50 printed pages at most, all in.
- Seven chapters plus a preface, following the single direction in
  `OUTLINE.md`. The heritage chapter is removed.
- Printed in full colour on good paper, with a four-colour palette (ink,
  green, terracotta, saffron) on a cream page. Finding, checking and true
  have fixed colours and icons. See `notes/design.md`.
- Findable, verifiable and true are linked layers, not equal ones. The text
  must keep them distinct and never present them as the same thing.
  Chapter 1 introduces them lightly; chapters 2 and 3 return to them.
- The chapter 1 puzzle is a route through cities on the map of Pakistan
  (the travelling salesman problem), not Sudoku and not a wedding.

## Open decisions

None at present.

## Commits

Small commits, one chapter or one concern each. Message format:
`ch3: draft`, `fact-check: verify Gödel date`, `ur ch1: translation`.
