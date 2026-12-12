# Instructions for Claude

This repository is a short Urdu booklet. Read `README.md` and `OUTLINE.md`
before changing anything.

## Audience and aim

- Readers are young people in Pakistan, many of them sceptical, some who
  believe this region has produced no great minds and that the future lies
  only in the West.
- The aim is to invite thinking beyond the tangible, not to win an argument.
  The reader is free to think in any direction.

## Rules for the content

1. **Never overclaim.** P vs NP is unproven. Gödel's theorems do not prove
   the existence of Allah; they show that truth is larger than proof. Say so
   plainly in the text.
2. **Analogy is analogy.** Links between mathematics and faith (fitra, iman
   bil-ghayb) are presented as parallels, never as derivations.
3. **Do not run down the West.** Knowledge is a relay across civilisations.
   The message is "this belongs to you too".
4. **One idea per chapter, one puzzle per chapter.** Keep to the word
   budget in `OUTLINE.md` (about 1,000 English words a chapter).
5. **End with questions.** The final chapter gives no verdict.
6. **Plain language.** No jargon without a one-line explanation. A reader
   with matric-level mathematics must be able to follow.
7. **Quran references** are given as a reference only, in the form
   (Quran 10:6), in English and in Urdu alike. Do not print translations:
   they cannot carry the full expression of the Arabic and can mislead.
   The text may state the idea an ayah is cited for; the proofreaders
   confirm that each reference supports that idea.
8. **Neutral on humans and machines.** Machines are tools people build to
   pursue their own goals. The booklet does not argue that human minds
   escape the limits machines face, nor that they do not.

## Workflow

- English first, in `en/`. A chapter moves outline -> draft -> final.
- Every factual claim (dates, names, places, theorems) gets a row in
  `notes/fact-check.md`. A chapter is not final while any of its rows is
  unverified.
- Urdu goes in `ur/` only after the English chapter is final. Use the terms
  in `notes/glossary.md` and add new ones there.
- Proofreaders' corrections go in `ur/review-log.md`.
- Update the status table in `README.md` when a chapter changes stage.

## Settled decisions

- Title word: ثبوت (proof), not دلیل. The booklet questions whether truth
  needs proof; it does not question reasoning.
- The title is written to draw readers in. It is not a definition of
  P vs NP; the problem itself is discussed at length inside (chapter 3).
- "AI" replaces مصنوعی ذہانت everywhere, subtitle included.
- Length: 40 to 50 printed pages at most, all in.
- Findable, verifiable and true are linked layers, not equal ones. The text
  must keep them distinct and never present them as the same thing.
- The chapter 1 puzzle uses an everyday Pakistani setting, not Sudoku.

## Open decisions

None at present.

## Commits

Small commits, one chapter or one concern each. Message format:
`ch3: draft`, `fact-check: verify Panini birthplace`, `ur ch1: translation`.
