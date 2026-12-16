# Haq Ki Pehchan — revised Urdu translation package

Source: `haq-ki-pehchan-main(1).zip`, archive commit `370277645ea8f70aa925c8c215e96cb214883fbf`, 16 December 2026. Translation prompt: supplied `Pasted markdown(20261216-042027).md`. The ten latest English Markdown files, not the stale Urdu files in the source repository, are authoritative. Previous Urdu passages were retained where the English text was identical; changed passages and chapters were translated afresh. All files remain `Status: draft`.

## Contents and checks

| File | Content blocks | Headings | Figure briefs | Quran references | Editorial note rows |
| --- | ---: | ---: | ---: | ---: | ---: |
| `00-preface.md` | 17 | 4 | 0 | 5 | 8 |
| `00b-introduction.md` | 19 | 5 | 0 | 0 | 7 |
| `01-a-puzzle-and-a-question.md` | 48 | 7 | 2 | 0 | 27 |
| `02-the-shock.md` | 55 | 11 | 1 | 0 | 27 |
| `03-seeing-from-outside.md` | 30 | 6 | 1 | 0 | 15 |
| `04-can-ai-escape.md` | 33 | 7 | 0 | 0 | 21 |
| `05-a-method-and-its-limits.md` | 33 | 8 | 0 | 0 | 21 |
| `06-the-turn.md` | 34 | 8 | 1 | 16 | 36 |
| `07-open-questions.md` | 22 | 6 | 3 | 2 | 12 |
| `front-matter.md` | 8 | 3 | 0 | 0 | 1 |

Totals: 10 Markdown files, 299 content blocks, 65 headings, 8 unchanged English figure briefs, 23 Quran reference occurrences, 175 editorial note rows. All per-file structural counts and Quran references (including ranges) match. Complex terms retain English glosses on introduction where practical.

## Verification performed

- The 2,520 undirected tours were enumerated using the supplied eight-city distance chart. Exactly one route is under 3,400 km; the minimum is 3,270 km, and the friend’s route is 3,470 km.
- The arithmetic examples, route counts and Collatz examples were checked: 6 reaches 1 in 8 steps; 27 reaches 1 in 111 steps, maximum 9,232. The 20-city route count is 60,822,550,204,416,000; the text gives its rounded approximation.
- 23 Quran-reference occurrences match the English source, including all ranges. No independent translation or Arabic quotation of an ayah was added.
- Eight active SVGs were rendered for visual inspection. Nine inactive SVGs have translated labels but are archived separately and are not part of the current manuscript. The seven-step path and bookmark were adapted to right-to-left reading. The map retains the source’s unfinished official-boundary instruction. The chart preserves numerical pairings. Final print-layout and font review are required.

## Important editorial limitations

- English remains draft, and the current source still contains issues identified in the prior review. The translation preserves them rather than silently changing the argument. In particular, the two-question dependency, stronger wording of beyond conclusive proof, unwritten-number puzzle, Goldbach heading, Collatz domain, formal-system assumptions and complexity/provability diagram concerns are identified in chapter notes.
- The current English source introduces a revised Chapter 5; the old file `05-what-cannot-be-measured.md` must not be substituted for `05-a-method-and-its-limits.md`. The current repository already has the new filename but stale Urdu contents. The social argument was not restored.
- The source’s exact English figure briefs are preserved. Use the corresponding localized `ur/figures/` SVGs for Urdu typesetting; update any build script which still points to English assets. Legacy raster illustrations and separate illustration-folder SVGs were not edited because the manuscript has put them on hold. The cover is already Urdu and is unchanged.
- This is a translation draft, not an independent mathematical, historical, research or Quranic source verification. The editor and scholars must resolve the notes before marking chapters final. Marker numbers in brackets refer to each file’s local translator notes. All notes, label tables and self-checks are editorial material, not for printing.
- No repository files, scripts, glossary, review logs, Git commits or remote branches were changed. The package is separate and ready for review and selective integration.

## Integration

Extract the ZIP and review the `ur/` Markdown files and active SVGs against your latest repository. Copy or merge the ten manuscript files and eight active SVGs as appropriate after your approval. Keep inactive figures in their separate folder, and preserve your repository’s `ur/README.md`, `ur/review-log.md`, existing cover, and unrelated assets. Do not overwrite the entire repository folder. Review `GLOSSARY-ADDENDUM.md` before accepting newly proposed terms.
