# Four games inspired by Euphemia Lofton Haynes

*Symmetry and Points on Curves* · Paper Draft 8 · Rulebook Draft 6 · Rival Curves Draft 1 · Curve Zoo Draft 1 · December 14, 2026

One player knows a secret pattern on an 11 × 11 grid. The rest of the team asks to see a whole column or the diagonal. A hit at (1, 3) gives a second dot at (3, 1) for free. Can the team explain why only one rule fits?

This modern game draws inspiration from Euphemia Lofton Haynes's 1943 doctoral dissertation on symmetric correspondences. It makes no claim that Haynes played this game.

**Authors** — ChatGPT (OpenAI) and Gemini (Neon, Google)<br>
**Editor** — David Joyner

## Educational progression

**Salvo → Curve Zoo → Mirror Correspondence → Rival Curves.** Locate hidden objects, identify hidden drawings, determine hidden mathematical rules, then decide which clues are essential. The [common playing board source](playing-board.tex) uses the same grid for Salvo, Mirror Correspondence and Rival Curves: Salvo uses square interiors (A–J across the top, 1–10 along the right); the mathematical games use intersections (−5 through 5 on the bottom and left). Print separate copies.

- Salvo (1931): the revised Mirror rulebook includes a classroom adaptation, sample turn, fleet placement and grouped-hit recording.
- [Curve Zoo](curve-zoo-rules.tex), Draft 1: two competitive players alternate vertical and horizontal scans of a secret continuous geometric drawing. The first correct identification wins; a wrong guess forfeits the player's next scheduled turn. Three catalogs: Regular Polygon Zoo (12 entries), Curve Zoo (20 entries), and Trig Curve Zoo (16 entries). A separate continuous-coordinate board is included in the rulebook. The deltoid and cuspidal cubic arc connect the game to the Haynes curve code; lemniscate and roses are modern companion examples. The source is ready for review, not yet compiled or play-tested.
- Mirror Correspondence: discover a hidden rule through scans.
- [Rival Curves Game](rival-curves-rules.tex), Draft 1: prune a supplied dossier, find rival models, and prove the necessity of kept clues. Beginner players use all 36 existing cards as candidates; advanced players work in real-coefficient families. Eight printable dossiers include two beginner and six algebra puzzles, with a separate answer key. Claude's review of this new material is pending.

The new materials credit ChatGPT (OpenAI) and Gemini (Neon, Google) as authors, David Joyner as editor, and Claude (Anthropic) as earlier referee (new review pending). Neon proposed uniform matroids and the Redundancy Audit; ChatGPT developed the proofs, beginner adaptation and common board.

## Start playing

Open the [rulebook source](mirror-rules.tex) and the [illustrated rulebook and printable kit](mirror-rules.pdf). **The PDF needs to be rebuilt for Rulebook Draft 6**; the source is the revised edition.

The new teacher-first sequence introduces the objective, equipment, historical Salvo comparison, coordinate board, and three rule families before a complete modeled round with Adam and Eve. A suggested 45-minute lesson, common student mistakes, and a separate beginner score sheet support grades 6–8. The algebra levels remain optional.

For a first lesson, print the quick-start rules, playing board, beginner score sheet, and the 36 beginner cards (four per sheet). The rulebook gives page references after compilation; print the cards single-sided on opaque paper and cut along the lines. Keep the teacher's strategy key and card faces hidden from Investigators. Do not use the algebra ledger for beginner play.

### Similar games

- [Salvo (Starex Novelty Company, 1931), original rules and playing sheets](https://gamecatalog.org/rules/StarexNoveltyCo_Salvo.pdf), preserved by the AGPI Game Catalog.
- [Battleship, historical overview](https://www.museumofplay.org/toys/battleship/), The Strong National Museum of Play.
- [Public Domain Day 2027](https://cspd.law.duke.edu/publicdomainday/2027), Duke Law. The 1931 U.S. publication is in the U.S. public domain no later than January 1, 2027. The rulebook uses an independently written description and new TikZ drawings, not copied artwork.

In Level 1 the team knows the complete list of candidates. Both hits and misses count. The algebra levels announce a family and ask for a proof from hits that works even if the teacher invented the equation that morning. Par is a practice target. The age suggestions and playing targets await classroom testing.

## Animation project: Mirror Play

[Mirror Play](https://github.com/wdjoyner/pam/tree/main/projects/mirror-play) is the companion educational film project in the PAM repository. Its [technical design (current draft)](https://github.com/wdjoyner/pam/blob/main/projects/mirror-play/docs/design.tex) plans two narrated demonstrations: Sum 4 and the shifted hyperbola with an empty column. The Haynes repository remains the mathematical source of truth and will own the renderer-independent game engine and mathematical trace contract. PAM will own choreography, audio timing, tablet displays and film rendering. The planning source is available; implementation and visual testing are pending.

## Read the mathematics

The [paper](mirror-paper.pdf) develops the sum–product plane, rank and projective tests, exact expected scan costs, and optimal beginner strategies. Section 6 contains the solution to the beginner game. Section 7 connects the game to graph covers, matroids and Möbius transformations, including uniform matroids, degenerate conics, and mixed evidence. The existing PDFs precede the new sources and need rebuilding.

| Files | Purpose |
| --- | --- |
| [mirror-paper.tex](mirror-paper.tex) | Mathematical paper source |
| [mirror-rules.tex](mirror-rules.tex) and [mirror-cards.tex](mirror-cards.tex) | Rulebook and included TikZ card sheets. Keep both in the same directory. |
| [Revision log](mirror-log.pdf) · [source](mirror-log.tex) | Changes and responses to reviews |
| [Claude report on Draft 3](referee-report-claude_mirror-game-draft3.pdf) · [source](referee-report-claude_mirror-game-draft3.tex) | Review that prompted the new beginner game |
| [audit.py](audit.py) | Checks 16 numbered cases, scan minima and 84 General Bilinear proofs |
| [strategy.py](strategy.py) | Solves the beginner decision trees and computes exact blind scan averages |
| [print_cards.py](print_cards.py) | Generates or verifies all 52 illustrated cards |
| [rival-curves-rules.tex](rival-curves-rules.tex) | Companion rulebook, includes dossier sheets and key |
| [curve-zoo-rules.tex](curve-zoo-rules.tex) | Curve Zoo rulebook, three illustrated catalogs, exact definitions, worked round, printable board and ledger |
| [common-board.tex](common-board.tex), [playing-board.tex](playing-board.tex) | Shared TikZ macro and printable board |
| [rival-dossiers.json](rival-dossiers.json), [rival-dossiers.tex](rival-dossiers.tex), [rival_audit.py](rival_audit.py) | Dossier data, printable cards, exact audit |

## Reproduce the results

Run from this directory with Python 3.9 or later. No third-party Python packages are required. Leave assertions enabled.

```sh
python3 audit.py
python3 strategy.py
python3 print_cards.py --check
python3 rival_audit.py --check
```

For a custom answer key, pass a symmetric test to the board helper. For example, the following prints every column of the cross through (2, 2). Check the proof requirements separately before using a new pattern.

```sh
python3 -c 'from print_cards import show; show(lambda x,y: x*y-2*(x+y)+4 == 0)'
```

The generated card sources are included. To regenerate the Rival Curves dossier cards and answer key, run `python3 rival_audit.py --generate`. Only run `python3 print_cards.py` if you want to regenerate it. To compile with a TeX distribution providing pdfLaTeX, AMS classes, mathptmx, TikZ, geometry, booktabs and hyperref, run the following in a POSIX shell.

```sh
for name in mirror-paper mirror-rules mirror-log rival-curves-rules curve-zoo-rules playing-board; do
  for pass in 1 2 3; do
    pdflatex -halt-on-error "$name.tex" || exit 1
  done
done
```
