# Response to Carbon's referee report on rev1

This file goes with `haynes-teaching-math-with-games-rev2.tex`; Carbon's report is in `referee-report-carbon_rev1.md`. Every mathematical statement in rev2, including the new Part I examples, is checked by `check_parlor_cards.py` (127 checks, all passing).

## Agreed and done

| Carbon's point | Change in rev2 |
|---|---|
| Part I games lacked playable rules and examples | Every Part I game now has setup, rules, goal, a worked example, its source, and its theme. Race to Twenty starts at 0; the sewing card gives the hole-numbering rule; Buzz explains "Fizz-Buzz"; there is a magic-square example (8 1 6 / 3 5 7 / 4 9 2) with a proof that the center is 5; binary cards use 13 = 8+4+1; paper folding gives the triangle-angle fold and the wax-paper parabola; dissections use a parallelogram cut into a rectangle; one-stroke figures use the open envelope and Königsberg; Hanoi gives its full rules and the 2-disk solution; Nim works out the nim-sum of (3,4,5); the Fifteen Puzzle gives its rules and a parity argument a student can follow; fallacy hunts include the 2 = 1 "proof"; Carroll's board, counters and a syllogism in which a counter slides; and a locus-challenge dialogue. |
| Issue 1: Card 04 cannot reach k_P = 1 after an off-diagonal hit | Card 04's audit and the dependency table now explain the free OUT test: after an IN at (1,3), an OUT at (3,0) rules out h = 3 for only a search mark. |
| Issue 2: OUT answers carry information | New ground rule: coefficients are real numbers, within stated limits (d > 0, c1 ≠ c2, r > 0). An OUT rules out single values only, except when finitely many candidates remain (Card 04). A Dependent Condition now means any answer forced by *everything* known, OUT answers included. |
| Issue 3: cost of structural questions | Stated outright: a structural question costs 1 point whether the answer is Yes or No, with examples of a useful Yes (Cards 02, 09) and a nearly useless No (Card 01). The line-pair family now excludes c1 = c2, so a double line can never be the secret. |
| Issue 4: thesis-mode dependency was too loose | The table and Card 12* now say: a set of probes is dependent exactly when their (s,p) points lie on a curve α sp + β s² + γ p + δ s + ε = 0 (a conic with no p² term), for example four collinear points, or five probes along y = 0. The script checks this criterion on 300 random sets and on Carbon's example. |
| Issue 5: coincidences at infinity | Added a short explanation: "at infinity" means x = y = ∞ on the projective line; each degree that F(x,x) falls short of 2n is one coincidence there. Contrasted with the circle meeting the line y = x in the projective plane. |
| Issue 6: wrong "Characterized!" | A wrong call costs 2 Condition Points; the Geometer says only "Not yet." Also stated (and checked) that for every card the board points determine the curve, so placing counters and stating F are equivalent. |
| Placard does not say how players learn k | The Geometer now announces Tier, family and k (Parts II, III and IV agree). Older players may predict k instead. |
| Worked-round continuity slip | Rewritten: the Dependent Conditions avoided were probing (1,4) after the hyperbola was fixed, and, had (1,4) been found first, probing its mirror (4,1). |
| Placard question (ii) uses ↦ | Reworded: "Is the pattern symmetric through the center: whenever (a,b) is IN, is (−a,−b) IN too?" |
| Cards split across pages | Each card is now a framed box that never breaks across a page. The printing note says to cut along the frames (or copy onto 4×6 cards). |
| Miner Normal date | "Miner Normal School (1909)". |
| Part IV whitespace | The Part IV intro now sits on the landscape page with the master index, which fits on that one page. |
| "soriteses" | Now "sorites." |

## Partly agreed

- **Card 04 in Ledger mode (k_L).** It is true that a probe with a + b = 2h settles h by itself. But h is unknown, so choosing such a probe is luck, and a generic probe leaves two candidates. I kept k_L = 2 and changed Perfect Determination to "*at most* k Condition Points," so a lucky single probe still earns the Gold Seal. The card explains both cases, and the script checks them: (0,2) and (1,1) leave one candidate, (0,0) and (2,2) leave two.
- **Fifteen Puzzle dates.** I could not confirm that *Amer. J. Math.* vol. 2 no. 4 went to press in early 1880, so I did not add "pub. 1880." The craze is now dated 1879–80, which removes the apparent anachronism without that claim.

## Not adopted

- **Buzz example "57 (both rules apply)".** 57 = 3 · 19 is not a multiple of 5, so it is plain "Buzz" (it contains a 7). Rev2 uses 35, 70 and 75 as the Fizz-Buzz examples; the script checks them.
- **newtx fonts.** The house style is Times via `mathptmx`, which compiles with pdflatex; `newtxtext`/`newtxmath` are not installed in the build environment here. No change.
- **Parlor-mode thesis count via homogeneous coefficients.** The family is monic in x²y², so the dependency condition is the same in both modes (the one stated above), and rev2 says so.
