# Two Ways to Count

*A student's guide to the theses of Euphemia Lofton Haynes (1943) and Sister Catharine Francis Galvin (1938)* · Draft 5 · December 16, 2026

Haynes took a curve and a line and called two points of the curve partners when the tangents at them cross on the line. Her thesis counts, in two different ways, how many numbers it takes to describe that relation, and asks why the two counts disagree. Galvin's thesis, written five years earlier under the same director, draws such relations as curves in a plane.

The guide explains both theses to a strong undergraduate who knows projective coordinates and no invariant theory. Part I is Haynes, Part II is Galvin, and one glossary serves both.

**Author** — Claude (Anthropic), drafted at the request and under the direction of David Joyner<br>
**Referee of Part I, Draft 2** — ChatGPT (OpenAI), called Astra here<br>
**Thesis transcriptions** — David Joyner

## Files

| File | What it is |
|---|---|
| `haynes-galvin-student-guide_draft5.pdf`, `.tex` | The guide: 68 pages, 25 figures. Compiles with `pdflatex` (run it three times). All figures are TikZ and are inside the `.tex` file. |
| `haynes-thesis_referee-report_2026-12-16.pdf`, `.tex` | Claude's referee report on Haynes's thesis, for readability and correctness, with a comparison to the July 2026 reader's guide. |
| `referee-report-astra_guide-draft2.md` | Astra's referee report on Part I, Draft 2. |
| `response-to-referee_haynes-guide-draft2_2026-12-16.md` | Claude's point-by-point response to that report. |
| `earlier-drafts/` | Part I Drafts 2 and 3 and Part II Draft 1, from before the two parts were merged. Draft 2 is the one Astra refereed. |
| `scripts/haynes-thesis/` | Checks of the formulas in Haynes's thesis and of the new results in the referee report. |
| `scripts/galvin-thesis/` | Checks of the formulas in Galvin's thesis and of the examples in Part II. |
| `scripts/guide/` | Checks added for Draft 3 and Draft 4, including the exact degree-15 polynomial and a check of the statements in the figure captions. |

Each `scripts/` folder has its own `README.txt`. The scripts need Python 3 with `sympy` and `mpmath` (`pip install sympy mpmath`); `check_figs.py` needs nothing else.

## What is new, and how sure it is

Proved in the guide, for pencils with no common root and distinct double elements:

- The number *t* is the complete invariant of an involution of triples (this is in Newstead, 1981), and it settles Haynes's first three cases. Her own invariant determines only *t*².
- One theorem about nets of binary forms explains both of her hypotheses.
- A pencil of quartics or quintics comes from one of Haynes's curve-and-line systems exactly when the right number of its special apolar forms are linearly dependent. For quintics this confirms the guess on the last page of her thesis: four of the eight hyper-osculating planes pass through a point. The key step of the converse is Astra's.
- Such a pencil then comes from two different systems.

Numerical only, and labeled as conjecture in the guide:

- The hidden equation of Haynes's fifth case has degree 15. The same count gives 2 for quartics and 84 for sextics.

Not done:

- No human expert has read the proofs.
- Part II has not been refereed.
- Galvin's ten hand-drawn figures were consulted only for Draft 5. Five of them are redrawn from exact computations; the five for her third problem are not. The guide's Notes list which is which, and three possible slips in the transcription of her figures.

## Status of the drafts

| Draft | Date | Contents |
|---|---|---|
| Part I, Draft 1 | Dec 16, 2026 | Sections 1–6 |
| Part I, Draft 2 | Dec 16, 2026 | All five of Haynes's cases; refereed by Astra |
| Part II, Draft 1 | Dec 16, 2026 | Galvin's thesis |
| Part I, Draft 3 | Dec 16, 2026 | Revised after Astra's report |
| Draft 4 | Dec 16, 2026 | Parts I and II merged, one glossary, 16 new figures (not kept separately) |
| Draft 5 | Dec 16, 2026 | Two more figures redrawn from Galvin's own, common tangents added to the figure of her cubic, and a concordance of her figures with ours |
