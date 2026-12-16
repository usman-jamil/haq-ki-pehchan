# Revision proposal, Stage 1: audit and plan

Reviewer: Claude, 16 December 2026, at the author's request ("Haq Ki
Pehchan — Comprehensive Editorial, Structural and Philosophical
Revision"). This is Stage 1 only. Nothing in `en/`, `ur/`, `tools/` or the
notes has been changed. Nothing is committed.

**Approved by the author on 16 December 2026 with the recommended
option in every case (section 11): title A, "beyond conclusive proof",
figure I.5 removed, the lock moved to chapter 5, Quran 91:7 to 91:8
removed, the author sentence in chapter 6 added, Rosser corrected, the
verification puzzle in chapter 5. Quran 42:11, for which no
recommendation was made, was not added. Implemented in Stage 2.**

Read: `CLAUDE.md`, `OUTLINE.md`, `README.md`, `en/00` to `en/07` and
`en/front-matter.md` at 871f29a, `notes/reviews/theology-review.md`,
`notes/glossary.md`, `notes/fact-check.md`, `notes/illustrations.md`, the
figure scripts in `tools/`, `ur/README.md`. The chapter 1 numbers were
recomputed with `tools/ch1_route.py`.

Unifying principle for every change below: **the limits of a method of
knowing are not necessarily the limits of truth itself.**

Decisions that need the author's approval are marked **[approve]** and
collected in section 12.

---

## 1. The two questions, and where the title stands

- **Question A.** Can a truth exist without proof?
- **Question B.** Can a person recognise a truth without proof?

The title (کیا حق کی پہچان ثبوت کی محتاج ہے؟) is question B.

| Where | Question A | Question B |
| --- | --- | --- |
| Ch1 | Hinted: the answer to the route puzzle was fixed before anyone looked | Not yet |
| Ch2 | **Proven** for mathematics: Gödel. Goldbach shows it informally | First case: we recognise Gödel's statement as true, *given an assumption about the rules* |
| Ch3 | | The assumption itself is accepted from outside, for reasons, not by proof |
| Ch4 | Machines do not change A | Machines do not settle B either way (rule 10) |
| Ch5 | Outside mathematics A is a philosophical claim, argued | B in general: proof, evidence and reasons; conclusive proof is not the only basis |
| Ch6 | Truth beyond comprehension (step E) | Recognised, not comprehended; the step of faith (F) |
| Ch7 | | Returned to the reader as questions |

Today the text runs A and B together. The introduction asks "is proof the
only way to recognise what is true?" (B). Chapter 1 closes on B. Chapter
2 proves A and then, in one line, claims B ("you have just understood why
one of them is true"). The revision names both questions in the
introduction, says the title is B, and lets each chapter hand a B question
to the next (section 5).

---

## 2. The eight concerns: where, what to do, why, knock-on effects

### Concern 1. The introduction reveals too much

**Where.** `en/00b-introduction.md`, 2,114 words.
- It narrates all seven steps with their results ("The path, step by step").
- It carries all seven summary diagrams.
- It restates the three phrases and three senses of "truth" before the
  reader has met any of them.

| Section | Action | Why |
| --- | --- | --- |
| The question in one line | **Rewrite** | Name questions A and B; say that the title is B |
| Why ask it at all | **Remove** | Social argument (concern 2) |
| Three things to keep apart (lock) | **Shorten** to 3 or 4 lines, or **move** the lock to chapter 5 | Chapter 1 teaches the three layers properly. The lock is the cleanest "knowing *that* without knowing *what*" example, and chapter 5 needs one (recommended) |
| Figure I.1, three layers | **Move** to chapter 2, revised (13.3) | Chapter 2 is where the layers are proved different |
| The path, step by step, steps 1–7 | **Replace** with one paragraph that names the stages and how firm each is, without the results | This is the main spoiler |
| Figure I.2, stepping stones | **Move** to chapter 7 | It is the summary of what was shown |
| Figure I.3, bridge | **Move** to chapter 3 | It draws chapter 3's point |
| Figures I.4 and I.5 | **Remove** from the text; keep the files | Social argument (concern 2); see section 7 |
| Figure I.6 | **Move** to chapter 6, relabelled | It draws chapter 6's step |
| Figure I.7 | **Move** to chapter 7 | It is the close |
| Three kinds of "beyond" | **Shorten** to one sentence per phrase, after the new wording rule (section 4) | |
| What "truth" means here | **Rewrite**: "true statement" and "al-Haqq" only; drop "moral truth" | Concerns 2 and 4. Fuller categories come in chapter 5 |
| What "recognising" means | **Keep, shorten**; drop the cruelty example | It introduces پہچان early (concern 5) |
| How to read; 17:36 and 29:20 | **Keep** | |
| Where the booklet stands | **Shorten** to two sentences | Concern 8 |

**Target.** About 900 to 1,100 words, a cut of about 50%, with no diagrams.

**Knock-on effects.**
- `CLAUDE.md` rule 11 keeps the seven diagrams in the introduction.
  Moving them is a rule change **[approve]**.
- `OUTLINE.md` loses "with seven diagrams" and its 2,000-word line.
- `tools/build_en_pdf.py` and `tools/build_ur_pdf.py` must place figure
  briefs inside chapters. They already do this for chapter 1, but the
  chapters 2, 3, 6 and 7 placement needs a test build.

### Concern 2. Remove the social-progress argument everywhere

Every passage found (search terms: loneliness, injustice, restlessness,
progress, cruelty, worth, meaning, promise, kindness, justice, purpose,
struggle, "what we live by"):

| File | Lines (at 871f29a) | Content | Action |
| --- | --- | --- | --- |
| `CLAUDE.md` | "Audience and aim", bullet 3 | "material gain … have not solved the social struggles of society" | **Rewrite** the motivation as an intellectual one **[approve]** |
| `OUTLINE.md` | ch5 row; step D; wording rule; budget | "progress alone has not been enough", "Prove that cruelty is wrong", "same pattern in human life", "beyond measurement" | **Rewrite** (section 4) |
| `README.md` | "What the booklet does" | "asks whether the same pattern holds in human life" | **Rewrite** |
| `en/00-preface.md` | 35–46 | Progress, loneliness, injustice, restlessness, "measurable progress alone has not solved them" | **Remove**. Give the motivation as the author's intellectual path (P vs NP → knowing → Gödel → the habit of trusting only what can be proved) |
| `en/00-preface.md` | 57–58 | حق means "what is right, and what is owed" | **Keep**. This is the dictionary sense of the word, not an argument. It can be shortened to "more than one meaning" if you prefer |
| `en/00b-introduction.md` | 38–51, 131–154, 202–203, 212–213 | Why ask it; step 5; figures I.4 and I.5; moral truth; cruel act | **Remove** |
| `en/05-…` | almost all of it | Monitor and hand; cruelty, worth, promise, meaning; cruelty puzzle; shop scale ("cheating is wrong"); the non-cognitivism paragraph; "How, and what for"; "What this does not show"; "what we live by" | **Rebuild** the chapter (concern 3) |
| `en/06-the-turn.md` | 84–85 | "that a person has worth, that cruelty is wrong" | **Replace** with non-moral examples (other minds, the regularity of nature) |
| `en/06-the-turn.md` | 111–114 | Believer's reading: "we recognise worth, meaning and obligation and feel them as binding" | **Replace** with "that the world can be understood at all, and that our reasoning reaches truths we did not make" |
| `en/06-the-turn.md` | 145–149 | Fitra linked to "cruelty is wrong"; Quran 91:7–8 | **Remove the link**. Quran 91:7–8: see section 6 **[approve]** |
| `en/07-open-questions.md` | 59–60, 64–67, 92–93, 100, 103–106 | "Argued: wrong cannot be got from measurements"; the life parallel; Q2 cruelty; Q3 "justice matters"; Q4 progress | **Rewrite** Q2 and Q3; **replace** Q4 (section 3, ch7) |
| `tools/ch5_figures.py` | `measured()`, `parallel()` | Figures I.4 and I.5 | **Stop using** in the text; keep the files and script (section 7) |
| `tools/ch6_figures.py` | `STEPS[4]` | Stone 5, "What matters most is not measured" | **Relabel** |
| `tools/ch7_figures.py` | `QUESTIONS[3]` | Bookmark: "What might progress be missing?" | **Replace** |
| `notes/illustrations.md` | 5.1, 5.3, 5.4, I.4, I.5 | Hospital ward, desk of instruments, motorbike and signpost | **Mark** "dropped: social theme removed, 16 Dec 2026". Files kept |
| `notes/glossary.md` | cruelty, means and ends, moral truth, beyond measurement | | **Mark** obsolete; do not delete |
| `notes/fact-check.md` | F57, F58, F59, F60, F93, (F79) | Non-cognitivism, Hume's is/ought, Lahore–Karachi for figure 5.2, the scale | **Mark** `dropped`. F57 is reworded to fit the new chapter 5 |
| `notes/reviews/theology-review.md`, `fable-review-en-draft.md`, `notes/prompts/ch5-…` | several | Cruelty as the example of recognition | **Keep**, with a "historical" note at the top |
| `ur/` | 00, 00b, 05, 06, 07; `ur/figures/ch5-*`, `ch6-path`, `ch7-bookmark` | Translated social passages | Section 9 |

Nothing replaces these passages with other social or moral content. The
replacements are epistemic: memory, testimony, other minds, the
regularity of nature, the axioms of arithmetic.

**Risk.** Without the social motivation, the preface and introduction must
still give a young reader a reason to care. The proposed reason:
- the question of what can be known is old;
- most people quietly assume that only what is proved or verified counts;
- mathematics now has something exact to say about that assumption.

This is a change to the booklet's stated "why" **[approve]**.

### Concern 3. Rebuild chapter 5 as the philosophical bridge

Chapter 5 is rebuilt. The proposal is in section 3. Its title and the
phrase "beyond measurement" are discussed in section 4 **[approve]**.

### Concern 4. Kinds of truth, kept distinct

**Where the slides happen now.**
- "Truth" is used for a true arithmetic statement, a moral truth and
  al-Haqq (intro 195–206).
- The layers say "whatever checks out is true" (intro 68–71, ch1 135)
  without saying that, for proofs, this needs sound rules (13.3).
- "Verify" means checking a route (mathematics), checking a fact
  (empirical) and the "verification rule" (philosophy). In English, "check"
  and "verify" both appear in the three layers. `CLAUDE.md` and `OUTLINE.md`
  name the layers "findable ⊆ verifiable ⊆ true" while the text says
  "checked".

**Proposal.**
- Chapter 5 sets out the categories once, briefly, with one example each:
  - **Mathematical truth**: true of the whole numbers. "There is no
    largest prime."
  - **Provable in a system**: follows from these axioms by these rules.
    Kept apart from the first; chapter 2 is the proof that they differ.
  - **Empirical truth**: about the world, recognised by observation and
    evidence. Strong, revisable, never proof in the chapter 2 sense.
    "Gwadar is on the coast", for a reader who has never been there.
  - **Philosophical truth**: reached by reasoning, where no experiment
    applies. "Other people have minds." "The past was real." "The rule
    'believe only what can be verified' cannot verify itself."
  - **Theological truth**: claims about Allah, recognised in the tradition
    through signs, reason, fitra and revelation (chapter 6 only).
  - **Al-Haqq**: not a true statement but the Truth, the Real, a name of
    Allah. A different category: a statement is true; al-Haqq is the One by
    whom things are true. Preface and chapter 6 only. Never used as a
    premise.
- Print the sentence from the brief once, in chapter 5, at the bridge: "The
  fact that something cannot be proved does not make it true. Nor does the
  absence of proof necessarily make it false. We must still ask what
  reasons we have for recognising it as true."
- Wording rule in English: **check** for the three layers (mathematics);
  **verify** for the verification rule and empirical confirmation. Change
  `CLAUDE.md` and `OUTLINE.md` from "verifiable" to "checkable" for the
  middle layer. This matches the glossary's existing split of جانچنا and
  تصدیق **[approve: the classification change]**.

**Glossary distinctions (kept, and the existing conflations fixed).**

| Urdu | Used for | Note |
| --- | --- | --- |
| حق | The title; al-Haqq; where the double sense is meant | |
| سچائی | Truth of a statement, in the chapters | **New choice** |
| ثبوت | Proof, conclusive and formal | Today's row reads "proof, evidence | ثبوت". Split it |
| شواہد | Evidence | **New** |
| استدلال | Reasoning | Today's row reads "reasoning, argument | دلیل" |
| دلیل | A reason, an argument | |
| پہچان | Recognition | Unchanged |
| تصدیق | Verification | Unchanged |
| جانچنا | Checking (layers) | Unchanged |
| فہم / احاطہ | Comprehension, encompassing | |
| ایمان | Faith | |

Whether the chapters use سچائی for "truth is larger than proof" while the
title keeps حق is a translation decision **[approve]**.

### Concern 5. Recognition early, and a question carried forward

**Proposal.**
- The introduction introduces پہچان (kept, shortened).
- Each chapter ends on a recognition question that the next chapter takes
  up:

| End of | Question left |
| --- | --- |
| Ch1 | Behind finding and checking stood what is true. Does recognising it depend on proof? (as now) |
| Ch2 | We recognised that statement as true, though the rules could not prove it. How? And on what did that recognition rest? (sharpened from today's ending) |
| Ch3 | We trust the rules from outside, for reasons, not by proof. Could a faster machine make that unnecessary? |
| Ch4 | Every method here has a reach. Is the reach of a method the reach of truth? |
| Ch5 | We can know *that* something is, without understanding *what* it is. Is anything true that no human mind could understand at all? |
| Ch6 | What is left is questions (as now) |

**Overclaims to fix** (never imply that people can recognise every
unprovable truth, or that minds go beyond computation):
- Intro 103–105 and ch2 254–255: "you will understand / have just
  understood why one of them is true". Add **given that the rules never
  prove anything false**. Say once, in chapter 3, that for strong systems
  nobody can be sure of that assumption, so our recognition of their
  Gödel statements is only as firm as our reasons for trusting the rules.
  This is honest, and it strengthens question B: the recognition rests on
  reasons, not proof.
- Ch6 89–91 and 97–98: "whatever lay outside one set of rules could be
  reached from a larger one, and we understood it". Qualify it the same
  way.
- Figure I.6 star "Beyond proof, yet understood": becomes "Beyond proof,
  recognised for a reason".
- Ch3 108–111 and ch4 138–140 are already neutral (rule 10). Keep them.

### Concern 6. Strengthen chapter 6

Proposal in section 3 (chapter 6). In summary:
- The three propositions are separated and each gets its own standing.
- "Not currently", "may never" and "could not possibly" are distinguished.
- "Hard to deny" is removed from the text (ch6 102), from figure I.6, and
  from ch7 70 ("few would deny it").
- The anti-gaps sentence becomes a paragraph.
- Recognition versus comprehension of Allah is developed through "knowing
  *that* versus understanding *what*" from chapter 5.
- Both readings keep equal room.

### Concern 7. Refine the verification argument

**Where.** Ch6 42–85 (the puzzle and the sceptic's reply), ch6 answers,
ch7 Q1 ("Nobody lives by proof alone"), ch5 144–145 (the handover).

**Today's problem.** The puzzle tests "believe only what can be verified"
and concludes "nobody lives by verification alone". That runs together
four different claims, and the conclusion is broader than the argument.

**Proposal.** Move the puzzle to chapter 5, its natural home after the
rebuild **[approve: it moves a puzzle between chapters]**, and separate
the four claims:

| Claim | Verdict in the text |
| --- | --- |
| 1. A statement is true only if it can be verified | Fails its own test. That rule cannot itself be verified (F61). This is the self-refutation |
| 2. A belief is justified only if it is conclusively verified | Too strict. Memory, testimony, other minds and the regularity of nature would all fall. Nobody lives by it |
| 3. Verification as a method | Excellent and respected. Science rests on it. Not questioned |
| 4. Believe in proportion to the evidence | Sound. The booklet accepts it (the phrase "Believe in proportion to the evidence" is kept). The open question is what counts as evidence, and whether conclusive proof is the only basis for recognising truth |

- "Nobody lives by verification alone" is narrowed to "Nobody lives by
  *conclusive* verification alone".
- Ch7 Q1 is changed to match.
- The sceptic's examples ("that a person has worth, that cruelty is
  wrong") are replaced by "that other people have minds, that the future
  will resemble the past".

### Concern 8. Fewer repeated disclaimers

**Counted.**
- "Mathematics does not prove Allah / not a proof": preface 84–86; intro
  step 7 and 204–206; ch2 256–258; ch5 120–127; ch6 131–133, 161–162,
  170–173; ch7 76–78. That is 9 places.
- "P vs NP: nothing rests on it": intro 97–98; ch1 105–106, 172–173; ch7
  56–57. That is 4 places.
- "A parallel, not a proof": intro 152–154; ch5 several times; ch6 twice;
  ch7.

**Proposal.** Each disclaimer is stated once, at its key transition:

| Disclaimer | Where it stays |
| --- | --- |
| P vs NP is unproven | Ch1 at the name (once), ch7 summary |
| Gödel does not prove God | Ch2 "What Gödel did not say", preface (author's voice), ch6 at the step of faith, ch7 summary |
| Gödel says nothing outside formal systems | Ch5 at the bridge, once |
| Parallel, not derivation | Ch6 Islamic section, once, not twice |

Other places are cut.

---

## 3. Proposed revised outline (seven chapters kept)

### Revised single direction **[approve: central argument]**

Today: "Human reach is finite. Even in the most exact science, truth is
larger than proof. If so, the habit of trusting only what can be verified
deserves to be questioned, and a truth beyond our comprehension could
point to a Creator."

Proposed: "Even in the most exact science, truth is larger than proof, and
some truths are recognised, for good reasons, where proof does not reach.
The limits of a method of knowing are not necessarily the limits of truth
itself. If so, conclusive proof is not the only basis for recognising
truth, and a truth beyond our comprehension, recognised but never
comprehended, could point to al-Haqq."

The end point and the lean are the same. What changes:
- the middle step is epistemic (methods and reasons), not social;
- the habit questioned is narrowed from "trusting only what can be
  verified" to "treating conclusive proof as the only basis".

### Revised step table **[approve: claim classification]**

| Step | Claim | Standing |
| --- | --- | --- |
| A | Finding may be harder than checking | Unproven. Doorway only |
| B | In mathematics, truth is larger than proof (for any system that can be checked step by step, is free of contradiction and contains arithmetic) | Proven (Gödel; Rosser) |
| C | Such a system cannot prove its own consistency; no machine escapes B | Proven (Gödel II; Turing), stated with its conditions |
| D | The limits of a method are not necessarily the limits of truth; conclusive proof is not the only basis for recognising truth | **Argued** (philosophy). Mathematics gives one proven instance, not a premise for the rest |
| E | (1) Our understanding is limited; (2) some truths may be permanently beyond human comprehension | (1) widely agreed; (2) in the "may never" sense, well supported; in the "could not possibly" sense, a philosophical position. Not theorems |
| F | This could point to a Creator: recognised, not comprehended | A step of faith, with the naturalist reading beside it |

Step D changes from "a parallel" to "argued". It no longer rests on a
likeness to Gödel. It is argued on its own terms, from ordinary epistemic
examples, and Gödel is shown as the one place where the gap between a
method and truth is proven. The parallel survives as an illustration,
not as the step.

### Chapter by chapter

| # | Title | Role | Takeaway | Puzzle | Words (now → target) |
| --- | --- | --- | --- | --- | --- |
| 0 | Preface | Intention, author's voice | Why he wrote it (intellectual path); حق / al-Haqq as his hope; not a proof | | 917 → ~650 |
| – | Introduction | The question | Questions A and B; recognise / prove / comprehend; how firm each step will be; how to read | | 2,114 → ~1,000 |
| 1 | A puzzle and a question | Doorway (A) | Finding vs checking; checking a threshold vs checking optimality; unproven | Route under 3,400 km | 1,498 → ~1,300 |
| 2 | The shock | Pillar 1 (B) | Truth is larger than proof; the layers differ; we recognise the Gödel statement *given an assumption* | "This statement cannot be proved" | 2,385 → ~2,000 |
| 3 | Seeing from outside | Pillar 2 (C) | Such a system cannot prove its own consistency; trust in it comes from outside, for reasons | The notice on the wall | 1,223 → ~1,050 |
| 4 | Can AI escape? | Closes the escape route (C) | Computability limits bind machines; the time limit and the no-method limit are different | The perfect checker | 1,410 → ~1,200 |
| 5 | (see section 4) | The bridge (D) | Truth vs methods; proof, evidence, reasons; the four readings of verification; knowing *that* vs understanding *what* | Can "only the verified is true" be verified? (moved from ch6) | 1,314 → ~1,250 |
| 6 | The turn | E argued, F offered | Three propositions; recognised, not comprehended; both readings | **New**: "The number nobody will ever think of" (below) | 1,608 → ~1,450 |
| 7 | Open questions | Close | Shown / not shown (figure I.2); questions; no verdict | none | 1,259 → ~900 |

The total for the preface, introduction and chapters goes from about
13,700 words to about 10,800, a cut of about 21%. The front matter and
answers are extra.

### Chapter 5 in detail (about 1,250 words)

1. **Opening: the question chapter 2 left.** We recognised Gödel's
   statement as true. Not by proof, since the rules could not prove it.
   By reasoning from outside, on an assumption we accept for reasons.
   That is the shape of most of what we know.
2. **A method and its reach.** A metal detector finds coins on a beach
   but not a wooden box buried beside them. The box is no less there.
   Proof, observation, measurement, memory and testimony each reach so
   far. *The limits of a method of knowing are not necessarily the limits
   of truth.* Gödel is the one place where this is proven. Elsewhere it is
   argued, and the chapter says so once, plainly: Gödel's theorem is about
   formal systems and says nothing by itself outside them.
3. **Proof, evidence and reasons.** Three words, each with an example:
   - proof: the little game of chapter 2;
   - evidence: Gwadar is on the coast, though you have never been there;
     the sun will rise tomorrow;
   - reasoning: the axioms of arithmetic are recognised as true, not
     proved.

   Absence of proof is not absence of reasons. Then the brief's sentence:
   "cannot be proved does not make it true … nor false … we must still ask
   what reasons we have".
4. **Kinds of truth.** Mathematical, provable in a system, empirical,
   philosophical, each in one line. Theological truth and al-Haqq are
   named as chapter 6's subject.
5. **Puzzle: "Can the rule 'believe only what can be verified' itself be
   verified?"** The four readings (concern 7): the self-refuting one, the
   too-strict one, the method, and the sound one ("believe in proportion
   to the evidence"). The question left is: is conclusive proof the only
   basis for recognising truth?
6. **Knowing *that*, understanding *what*.** The lock (moved from the
   introduction): before anyone tries, you know *that* exactly one code
   opens it, without knowing *which*. 1,001 had factors before anyone
   found them. Recognising that something is does not need understanding
   what it is.
7. **Handover.** Is there truth that no human mind could understand at
   all?

No moral or social example remains. Every example is epistemic.

### Chapter 6 in detail (about 1,450 words)

1. **Three propositions, kept apart.**
   - (1) Our understanding is limited. A brain is finite; a life is finite.
     Widely agreed.
   - (2) Some truths may be permanently beyond human comprehension. Three
     strengths:
     - *not currently* (Goldbach, program C): open now;
     - *may never*: there are only so many sentences a person can read in
       a lifetime, and infinitely many truths, so most will never be read
       by anyone. Well supported, and it follows from counting;
     - *could not possibly*: truths that no human mind could grasp even in
       principle. A philosophical position, held by many believers and
       many who do not believe, but not a theorem.

     "Hard to deny" is removed.
   - (3) This may invite consideration of a Creator. The step of faith.
2. **Puzzle (new): "The number nobody will ever think of."** Only finitely
   many people will ever live, each thinking of finitely many numbers.
   - Is there a whole number that no human being will ever think of? Yes:
     there are infinitely many whole numbers.
   - Can you name one? No: naming it would be thinking of it.

   This is knowing *that* without knowing *which*, pushed to the edge. It
   is close in spirit to Gödel's and to Berry's self-reference, and it is
   simple enough for matric level. It is a fact about finite minds, not a
   gap that grows smaller with knowledge. **[approve: new puzzle]**
3. **The step of faith, both readings.**
   - The believer's reading: the order we understand is as much a sign as
     the edge, "so the sign does not shrink as knowledge grows" (promoted
     to a paragraph of its own, to answer the God-of-the-gaps objection).
   - The naturalist's reading, at the same length.
   - "Both readings start from the same facts. Mathematics does not choose
     between them." (kept verbatim)
4. **One answer from the Islamic tradition.**
   - It is not belief without reasons: 27:64, 41:53, 51:20–21, 6:75–79.
   - Fitra: 30:30, 7:172.
   - Iman bil-ghayb: 2:3.
   - Knowledge given in measure: 17:85, 2:255.
   - **Recognised, not comprehended**: 6:103, 20:110, and optionally 42:11.
     This is developed through *knowing that* vs *understanding what*: to
     recognise that Allah is, is not to encompass what He is. A likeness,
     said once.
5. **The author's position.** One sentence that points back to the
   preface: "The author takes this step; the preface says why. The
   chapters have tried to give both readings their due."
   **[approve: it brings the author's voice into a chapter, a mild
   change to theology review item 6]**
6. **One disclaimer:** not a mathematical proof; the reader decides.

### Chapter 7 in detail (about 900 words)

- The "Shown / not shown" list is updated to the new step table. The
  "Argued" entry becomes chapter 5's argument about methods and the
  verification rule. The "parallel" entry is removed. "Widely agreed" uses
  the three strengths.
- Figures I.2 (path) and I.7 (two readings) move here.
- Questions:
  1. "Nobody lives by *conclusive* proof alone. What do you trust, and on
     what reasons?"
  2. Recognition before explanation: a familiar face; Gödel's statement.
     Upbringing, fitra, or both? (cruelty removed)
  3. "What do you hold true without proof?": memory, a friend's word, that
     the world did not begin this morning. ("justice matters" removed)
  4. **New**, replacing "progress": "Where does a method you trust stop,
     and does truth stop there too?"
  5. "What would change your mind?" (kept)
- Bookmark question 4 becomes "Where does my method stop?"
- Closing: 3:190 and 2:256, kept.

### Transitions (brief, section 15)

| From → to | Today | Proposed |
| --- | --- | --- |
| Intro → 1 | "Let us begin with a puzzle" | Keep |
| 1 → 2 | Recognition and proof | Keep |
| 2 → 3 | "Can the rules prove it about themselves?" | Keep; add "on what did our recognition rest?" |
| 3 → 4 | AI | Keep |
| 4 → 5 | "What happens to truth there [in life]?" | "Is the reach of a method the reach of truth?" |
| 5 → 6 | "Does that rule pass its own test?" | "Is anything true that no human mind could understand?" |
| 6 → 7 | "A set of questions to carry" | Keep |

### Chapters 1 to 4: edits besides the maths (section 8)

- Cut about 10–15% each:
  - ch2: drop either Euclid or the sum of two even numbers (one worked
    proof is enough beside the little game); shorten the Hilbert story by
    a third;
  - ch4: fold "What AI does do" into "And AI?";
  - ch3: fold the short "What this does not say" into "Back to the three
    layers".
- End each chapter on its recognition question (concern 5).

---

## 4. Chapter 5's title and the phrase "beyond measurement" **[approve]**

The rebuilt chapter 5 is not about measurement. Keeping "What cannot be
measured" would promise the old chapter. The three-phrase wording rule
was built to stop a slide from one "beyond" to another. The middle phrase
is still needed, but it must name what chapter 5 now argues.

**Title options.**

| Option | Urdu (draft) | For | Against |
| --- | --- | --- | --- |
| **A. "A method and its limits"** (recommended) | طریقہ اور اس کی حد | States the unifying principle exactly; neutral; no hint of mysticism | Less vivid |
| B. "Recognising without proof" | ثبوت کے بغیر پہچان | Echoes the title word پہچان | Can be heard as "recognising without reasons", the very misreading the chapter fights |
| C. "Proof, evidence and reasons" | ثبوت، شواہد اور دلیل | Plain; names the three words | Reads like a textbook heading |
| D. "Other ways of knowing" | جاننے کے اور راستے | Inviting | Vague; could suggest intuition over reason |

**The middle phrase.** Replace "beyond measurement" with **"beyond
conclusive proof"** (Urdu: قطعی ثبوت سے ماورا). It means "recognised for
reasons, though no method settles it conclusively", and it is used in
chapter 5 only.

The new wording rule would be:
- "beyond proof": formal, ch2–4, proven;
- "beyond conclusive proof": ch5, argued;
- "beyond comprehension": ch6, with the three strengths.

An alternative is "beyond verification", but "verification" is the word
chapter 5 takes apart into four readings, so it would equivocate. The
other alternative is to drop the middle phrase and keep only two. That is
cleaner, but the introduction's "three kinds of beyond" would then become
two.

---

## 5. Quranic references: keep, relocate or flag

| Ref | Where now | Cited for | Proposal |
| --- | --- | --- | --- |
| 22:6, 20:114 | Preface | al-Haqq | **Keep** |
| 3:190 | Preface, ch7 | Reflect on creation | **Keep** both |
| 41:53 | Preface, ch6 | Signs in horizons and selves | **Keep** both |
| 16:125 | Preface | Invite with wisdom; argue in the best way | **Keep** |
| 2:256 | Preface, ch7 | No compulsion | **Keep**; preface or ch7 only, not both, if you want fewer repeats (concern 8) |
| 17:36 | Intro | Do not follow what you have no knowledge of | **Keep**. It fits the new chapter 5 too; it could move there |
| 29:20 | Intro | Travel and see how creation began | **Keep** |
| 27:64 | Ch6 | Bring your proof (burhan) | **Keep**; consider *also* citing it in chapter 5 at "proof, evidence and reasons" |
| 51:20–21 | Ch6 | Signs in the earth and in yourselves | **Keep** |
| 6:75–79 | Ch6 | Ibrahim reasons from star, moon and sun | **Keep**. It is the tradition's own example of recognising through reasons |
| 30:30, 7:172 | Ch6 | Fitra | **Keep**; drop the link to chapter 5's cruelty |
| 91:7–8 | Ch6 | The soul given a sense of wrong and right | **Flag, inseparable from the moral argument.** It was added (theology review item 5) to support the link from fitra to "cruelty is wrong", which concern 2 removes. Options: (a) **remove** (recommended, mark F79 `dropped`); (b) keep it as a plain description of fitra in the tradition, without any link to chapter 5 **[approve]** |
| 2:3 | Ch6 | Iman bil-ghayb | **Keep** |
| 17:85, 2:255 | Ch6 | Knowledge given in measure | **Keep** |
| 6:103, 20:110 | Ch6 | Not perceived, not encompassed | **Keep**; develop (concern 6) |
| 42:11 | Theology review only | "Nothing is like Him" | **Optional addition** to the recognised-not-comprehended paragraph **[approve]**; needs a fact-check row and proofreader confirmation |

**For scholarly verification** (unchanged and still open):
- F23 (30:30 and 7:172 for fitra; 2:3; 17:85 and 2:255);
- F64, F70–F81;
- the pronoun in 20:110 (F81);
- whether 22:6 and 20:114 are the best ayat for al-Haqq (F70);
- if added, 42:11;
- the reading of "recognised, not comprehended" (6:103, 20:110) as a
  summary of the tradition. This is the theology item a scholar should
  read most carefully (Open decisions in `CLAUDE.md`).

No ayah is used as a premise anywhere, now or in the proposal.

---

## 6. Figures

| Figure | File and script | Now | Proposal |
| --- | --- | --- | --- |
| I.1 three layers | `ch2-three-layers.svg`, `ch2_figures.py` | Intro | **Move** to ch2. **Relabel**: middle "Checked (proved, step by step)"; outer border note "if the rules never prove anything false"; caption "a picture, not a theorem" (13.3) |
| I.2 path | `ch6-path.svg`, `ch6_figures.py` | Intro | **Move** to ch7. Stone 5 becomes "A method's limits are not truth's limits / Argued". Stone 6's standing pill: "Widely held" (in place of "Widely agreed"). Stone 3 becomes "No such system proves its own consistency" (13.4) |
| I.3 bridge | `ch3-bridge.svg`, `ch3_figures.py` | Intro | **Move** to ch3; wording unchanged |
| I.4 measured | `ch5-measured.svg`, `ch5_figures.py` | Intro | **Remove** from the text. Keep the file and function. Mark "dropped" in `notes/illustrations.md` |
| I.5 parallel | `ch5-parallel.svg`, `ch5_figures.py` | Intro | **Remove**, *or* **redraw** for ch5 as "Proof inside truth (proven)" beside "Methods inside truth (argued)": no "In life", no "What we live by". Recommended: remove. Chapter 5 is clear without it, and the page count drops |
| I.6 step | `ch6-step.svg`, `ch6_figures.py` | Intro | **Move** to ch6. Label "Beyond comprehension: not a theorem, but hard to deny" becomes "Beyond comprehension: held by many, not a theorem". Star "Beyond proof, yet understood" becomes "Beyond proof, recognised for a reason" |
| I.7 readings | `ch7-readings.svg`, `ch7_figures.py` | Intro | **Move** to ch7. "No system vouches for itself" becomes "No such system proves its own consistency" (13.4) |
| 7.3 bookmark | `ch7-bookmark.svg`, `ch7_figures.py` | Back cover | Q4 replaced; Q1 updated |
| 1.2, 1.3 | ch1 map and chart | Ch1 | Unchanged |
| Illustrations 5.1, 5.3, 5.4 (and their ur copies) | `en/illustrations/ch5/` | Not in text (on hold) | Mark "dropped: social theme removed". **No files deleted** |

- Scripts and SVGs are regenerated together.
- `ur/figures/` copies are **not** redrawn now (no Urdu illustration
  work); they are listed as stale in section 9.

---

## 7. Mathematics and philosophy accuracy (brief section 13)

### 13.1 Travelling salesman (chapter 1)

- **Numbers verified**: 2,520 routes for 8 cities; one route under 3,400
  km (3,270 km, Lahore → Islamabad → Peshawar → Quetta → Gwadar → Karachi
  → Sukkur → Multan, also the shortest); the friend's route is 3,470 km;
  20 cities about 1.93 years at a billion a second; 30 cities about
  10,150 times the age of the universe.
- **Distinctions.**
  - Checking a route's length, validity and threshold is quick (the
    "Now check this one" section). Correct.
  - Checking optimality: line 121 says "checking it is not quick at all".
    That is an overclaim. The truth is that *no quick general way is
    known*: proving that no shorter route exists is believed hard (it is
    the complement of an NP-complete question) but is not proven hard.
    Fix: "nobody knows a quick way to check that".
  - Finding: "Find a route under 3,400 km" is the search form of the
    *decision* version. With these numbers the only route under 3,400 is
    the optimum, so for this map the threshold puzzle and the
    optimisation puzzle happen to coincide. The answers page already says
    so. Add half a line in the text so a sharp reader does not think the
    two versions are the same in general.
  - P and NP (lines 148–153): "problems whose answers can be found
    quickly" is a fair simplification for yes/no questions. Keep it, with
    an answers-page note that P and NP are defined for yes/no questions
    and that NP means a "yes" answer comes with something quick to check.
    The argument "if you can quickly find out whether a route exists, you
    do not need your friend's route" is right.

### 13.2 Gödel's first theorem (chapter 2)

- **Rosser misattribution (fix).** Lines 203–208 say that Rosser
  sharpened the theorem so that "it is enough that they never contradict
  themselves" for "contains true statements it cannot prove". In fact
  Gödel's own argument already shows, from consistency alone, that the
  Gödel sentence is unprovable and (therefore) true. What Rosser removed
  was the stronger assumption Gödel needed to show that the sentence's
  *negation* is also unprovable (undecidability).
  - Fix: "Gödel's argument needs only that the rules never contradict
    themselves to show that the statement cannot be proved. (In 1936
    Barkley Rosser showed that the same holds for its denial.)"
  - Or drop Rosser from the text and keep him in F27.
- **"True" needs a word.** True means "true of the ordinary whole numbers".
  One clause, the first time.
- **Soundness vs consistency.** The puzzle assumes the rules "never prove
  anything false" (soundness), and the summary uses "free of
  contradiction" (consistency). Both are correct for what each says, but
  the text should say in one sentence that the puzzle uses the stronger,
  easier assumption and that the weaker one is enough.
- **Recognition is conditional** (concern 5): "true, *if the rules never
  prove anything false*" must travel with every "you understood why it is
  true" (intro, ch2, ch6, figure I.6).
- **Goldbach (lines 95–99), "already true, or already false".** This
  assumes that every arithmetic statement is true or false. That is the
  usual view, but not everyone's (intuitionists). Low priority; optional
  half-sentence: "as most mathematicians hold".

### 13.3 The three-layer diagram

The diagram mixes two different relations:
1. *Found quickly ⊆ checked quickly*: about *efficiency*, for problems
   (P ⊆ NP).
2. *Proved ⊆ true*: about *provability*, for statements. It holds only
   *if the rules are sound*. Chapter 3 shows that this is exactly what the
   rules cannot prove about themselves.

The middle layer, "Checked (proved)", is the hinge. A proof can be
checked step by step, but a proof may be far too long to check quickly,
so "provable" is not "quickly checkable".

**Proposal.** Keep one picture (it is a good map), but:
- relabel the middle as "Checked (step by step)";
- mark the outer border "if the rules never prove anything false";
- caption it "a picture of how the ideas sit, not a theorem";
- in ch2 "Back to the three layers", say plainly that the two gaps are of
  different kinds: one about *time* (unproven), one about *possibility*
  (proven).

Chapter 4's "Two kinds of limit" already says this later; say it at
first use.

Also, "Whatever checks out is true" (intro 68–71, ch1 135) is correct for
routes and needs "for sound rules" for proofs.

### 13.4 Gödel's second theorem (chapter 3)

**Overgeneralised in**:
- intro step 3 ("No set of rules can vouch for itself");
- ch3 74 ("Describing yourself is not the same as vouching for yourself"),
  111 ("no such system can fully certify itself");
- ch7 51–52;
- figure I.7 and stone 3 of figure I.2 ("No system vouches for itself").

**The theorem says**: a system that can be checked step by step, is free
of contradiction and contains enough arithmetic cannot prove *its own
consistency*, expressed in the standard way.
- It does not say that no system can prove anything about itself.
- Some weak systems do prove their own consistency in a sense (for
  example Willard's self-verifying systems).
- It is about consistency, not about every kind of vouching.

**Fix.** "No such system can prove its own consistency" in the summary
places. The clock, the self-marked exam and the notice on the wall stay
as *analogies*, labelled as such once.

**Ch3 69–72**: "never proving anything false" cannot even be written as a
single sentence of arithmetic in general. The claim that the system
cannot prove it (F45, via Löb) is right in the form the booklet needs.
Optional: soften to "they cannot prove the larger promise either, in any
form".

### 13.5 Turing, Ulta, randomness (chapter 4)

- **Ulta and the halting problem**: correct as told.
- **"Every computer since … works within his description"**: correct for
  *what can be computed* (F52). Real machines have finite memory; the
  model idealises that. No change.
- **Line 129–130, "even a program that tosses coins can be imitated by
  one that does not"**: true for *what can be computed*, not for speed
  or for reproducing the same random outputs.
  - Fix: "anything a coin-tossing program can settle reliably, a program
    without coins can settle too, though perhaps far more slowly".
  - This keeps computability, efficiency and exact simulation apart.
- **Line 135–136**: "nor can it produce every true statement of
  arithmetic with no false one". Correct (F56).
- **"Speed helps with the first kind"**: correct, and the P vs NP caveat is
  already there.

### 13.6 Claims about human comprehension

- Ch6 101–103: "If [our understanding] is finite, it would be strange if
  no truth lay beyond it." The weak form ("may never") follows from
  counting. The strong form ("could not possibly") does not follow.
  Fixed by the three strengths (concern 6).
- "Hard to deny" (ch6 102, figure I.6) and "few would deny it" (ch7 70):
  replace with "held by many, not a theorem".
- Rule 10 holds throughout: no claim that minds do, or do not, go beyond
  machines. Keep ch3 108–111 and ch4 138–140 as they are.

### Philosophy (beyond 13)

- The "verification rule" self-refutation (F61) is sound against claim 1
  only (concern 7). The text must not use it against claim 4.
- The "knowing *that* / understanding *what*" distinction is used for the
  likeness to recognition of Allah. It must be marked once as a likeness
  (rule 2).

---

## 8. Conflicts with repository decisions

| Decision (file) | Conflict | Proposal |
| --- | --- | --- |
| `CLAUDE.md`, Audience and aim, bullet 3 (social struggles motivation) | Concern 2 removes it | Rewrite as the intellectual motivation **[approve]** |
| `CLAUDE.md` rule 6 ("beyond measurement" for ch5) | Chapter 5 rebuilt | New phrase (section 4) **[approve]** |
| `CLAUDE.md` rule 11 (seven diagrams kept in the introduction; chapters carry no illustrations) | Diagrams move to chapters 2, 3, 6, 7; I.4 and I.5 leave the text | Amend: "diagrams" are kept and placed where they explain; illustrations stay on hold **[approve]** |
| `CLAUDE.md` rule 4 (one puzzle per chapter) | Chapter 6 needs a new puzzle once the verification puzzle moves to chapter 5 | New puzzle (section 3) **[approve]** |
| `CLAUDE.md` settled decision "findable ⊆ verifiable ⊆ true" | "Verifiable" equivocates with empirical verification | "Findable ⊆ checkable ⊆ true", with the soundness note **[approve]** |
| `OUTLINE.md` single direction, step D "a parallel", chapter table, budget | All touched | Section 3 **[approve: central argument]** |
| Theology review, item 3 (cruelty as the example of recognition) and item 5 (91:8) | Concern 2 | Mark the review historical; 91:7–8 decision **[approve]** |
| Theology review, item 6 (lean in the voice, fairness in the argument) | Chapter 6's pointer to the author's belief (section 3) mildly crosses it | One sentence only, pointing to the preface **[approve]** |
| `README.md` "asks whether the same pattern holds in human life" | Concern 2 | Rewrite |
| User instruction "Keep illustrations as they are for now" | Marking 5.1, 5.3 and 5.4 dropped | Status note only; no file touched |

---

## 9. Urdu implications (no translation now)

The Urdu in `ur/` was translated from the 14 December English draft, at
the author's request, before the English was final. After the revision:

| File | State | Why |
| --- | --- | --- |
| `ur/00-preface.md` | **Revise** (one section out, motivation rewritten) | Concern 2 |
| `ur/00b-introduction.md` | **Retranslate** | Halved and restructured |
| `ur/01` | **Light revision** | 13.1 wording; a line or two |
| `ur/02` | **Revision** | Rosser, the conditional "true", cuts, the layers |
| `ur/03` | **Revision** | 13.4 qualifiers; figure moved in |
| `ur/04` | **Light revision** | Randomness sentence; cuts |
| `ur/05` | **Retranslate** | New chapter |
| `ur/06` | **Retranslate** | Restructured |
| `ur/07` | **Retranslate most** | New questions and summary |
| `ur/front-matter.md` | Unchanged | |
| `ur/figures/ch5-*` | Stale (dropped from text) | |
| `ur/figures/ch2-three-layers`, `ch6-path`, `ch6-step`, `ch7-readings`, `ch7-bookmark` | Stale (labels change) | |

**Terms becoming obsolete**:
- ظلم (cruelty);
- ذرائع اور مقاصد;
- اخلاقی سچائی;
- پیمائش سے ماورا (if renamed);
- مماثلت (only if the parallel is dropped from chapter 5).

**New or newly separated terms**:
- شواہد (evidence);
- استدلال (reasoning);
- سچائی (truth of a statement);
- طریقہ (method);
- قطعی ثبوت (conclusive proof);
- "knowing that / understanding what" (یہ جاننا کہ … / یہ سمجھنا کہ کیا …);
- "not now / may never / could not possibly" (ابھی نہیں / شاید کبھی نہیں /
  ممکن ہی نہیں);
- "consistency" (still open).

**`ur/README.md`** gets a note:
- the current Urdu is a pre-revision draft;
- stale files are listed;
- retranslate only from final English;
- add the new glossary rows first;
- keep ثبوت for proof only, never for evidence.

---

## 10. Documentation to update in Stage 2

| File | Updates |
| --- | --- |
| `CLAUDE.md` | Audience and aim; rules 6 and 11; the layers' wording; this revision under Settled decisions |
| `OUTLINE.md` | Direction, chapter table, step table, wording rule, budget |
| `README.md` | "What the booklet does"; ch5 title in the status table (all stay "draft") |
| `notes/glossary.md` | Splits and new rows; obsolete rows marked |
| `notes/fact-check.md` | F57 reworded; F58, F59, F60 and F93 marked `dropped`; F79 if 91:7–8 goes; F27 and F17 reworded for Rosser; new rows for the metal detector (none needed), the counting argument in ch6, 42:11 (if added), Willard (if cited; recommended not in text) |
| `notes/illustrations.md` | Figure moves; I.4, I.5, 5.1, 5.3 and 5.4 dropped |
| `notes/design.md` | Only if the figure captions change the colour rules (none expected) |
| `notes/reviews/theology-review.md`, `fable-review-en-draft.md` | Historical note at the top |

---

## 11. Alternatives where there is a real choice

1. **Chapter 5 title**: A (recommended), B, C or D (section 4).
2. **Middle phrase**: "beyond conclusive proof" (recommended), "beyond
   verification", or two phrases only.
3. **Figure I.5**: remove (recommended) or redraw as methods inside truth.
4. **The lock**: move to chapter 5 (recommended) or keep it shortened in
   the introduction.
5. **Quran 91:7–8**: remove (recommended) or keep it as a plain
   description of fitra.
6. **42:11**: add or not.
7. **Chapter 6 author sentence**: add (recommended) or leave the author's
   belief to the preface only.
8. **Rosser**: correct the sentence (recommended) or drop his name from
   the text.
9. **Where the verification puzzle lives**: chapter 5 (recommended) or
   stay in chapter 6, with chapter 5 given another puzzle (for example
   "Can you prove the sun will rise tomorrow?").

---

## 12. Decisions needing approval before Stage 2

1. Chapter 5's purpose (section 3) and title (section 4).
2. Replacing "beyond measurement", and the new three-phrase wording rule.
3. The central argument: the revised single direction, and step D changed
   from "parallel" to "argued".
4. The claim classification: the revised step table, the categories of
   truth, and "checkable" in place of "verifiable" for the layers.
5. Removing Quran 91:7–8 (or keeping it detached), and adding 42:11 (or
   not).
6. Moving the verification puzzle to chapter 5, and the new chapter 6
   puzzle.
7. The amendments to `CLAUDE.md` (Audience and aim; rules 6 and 11) and
   the historical marking of the reviews.
8. Figures I.4 and I.5 leaving the text, and illustrations 5.1, 5.3 and
   5.4 marked dropped (no files deleted).
9. The one-sentence pointer to the author's belief in chapter 6.

The structure stays at seven chapters plus a preface and an introduction.
No asset is deleted.
