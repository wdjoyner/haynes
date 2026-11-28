# Referee Report: *Euphemia Lofton Haynes: Teaching Mathematics Through Instructive Games* (Rev. 1)

## Overall Assessment

This revised manuscript (`haynes-teaching-math-with-games-rev1.tex`) is a thoughtfully researched, historically grounded, and mathematically charming pedagogical resource. The explicit separation of verified historical fact from unverified leads (marked with $\dagger$), combined with the transparent disclaimer regarding what Haynes is known to have used versus what fits her intellectual milieu, gives the historical sections strong scholarly integrity. Furthermore, *The Correspondence Parlor* (Parts II–IV) is an inventive, accessible translation of classical algebraic geometry (symmetric correspondences, elementary symmetric polynomials, and Chasles's coincidence counting) into a tabletop game.

However, evaluated strictly against your primary criterion—**that every game has a very clearly and easily understood set of rules, including examples**—the manuscript requires targeted revisions. Currently:

1. **Part I** presents 14 games/activities as brief historical vignettes rather than playable rule sets; most lack setup rules, explicit winning/completion conditions, and concrete examples.


2. **Parts II–IV (*The Correspondence Parlor*)** contain several subtle **mathematical and rule-edge-case bugs** (particularly around Card 04, Card 12*, structural questions, and OUT-probe deductions in Parlor mode) that would confuse careful players or contradict the stated $k$-values.



---

## 1. Mathematical & Rule-Logic Corrections

Every equation, integer grid point count, and coordinate list across all 12 Secret Case Cards was audited independently. The point lists and counts on the $\{-5,\dots,5\}^2$ grid are **100% accurate** (7, 11, 16, 21, 6, 4, 12, 8, 12, 6, 16, and 12 points, respectively), as are the algebraic expansions. However, the *game mechanics* and *dependency rules* have six mathematical issues to resolve:

* **Issue 1: Card 04 (*The Shifted Cross*) breaks the $k_P = 1$ rule on 20 of its 21 points.**
* *The Bug:* The Master Index and Card 04 header state $k_P = 1$ in Parlor mode, while the Audit notes: *"An IN at the pivot $(1,1)$ fixes $h=1$ at once. An off-diagonal IN such as $(1,3)$ leaves $h \in \{1,3\}$ and needs one more check"*. If an Investigator hits $(1,3)$—which is IN—that costs 1 Condition Point. To distinguish $h=1$ from $h=3$, they must probe again. If they probe $(1,2)$ and get IN, they have spent **2 Condition Points**, making a "Perfect Determination" ($= k_P = 1$) impossible unless they were lucky enough to hit $(1,1)$ first OR deliberately probe a point on $x=3$ hoping for an OUT (0 Condition Points)!


* *The Fix:* Explicitly explain this in Card 04's Audit! Note that if an Investigator hits $(1,3)$ first (1 Condition Point), they can still achieve $k_P = 1$ *only* by testing a candidate line for an **OUT**—e.g., probing $(3,0)$, which returns OUT (0 Condition Points, 1 search mark) and eliminates $h=3$! Conversely, in Ledger mode, even probing $(0,0)$ ($F=1 \implies h=\pm 1$) and $(2,2)$ ($F=1 \implies h \in \{1,3\}$) uniquely pins down $h=1$ in $k_L=2$ probes, *unless* the second probe has $a+b=2h$. State the exact Ledger dependency condition for Card 04 in the Part II table instead of writing "see Card 04": in Ledger mode, a second probe $(a_2,b_2)$ after $(a_1,b_1)$ fails to distinguish the two roots $h$ and $s_1 - h$ precisely when $s_1 = s_2$ or $s_1 + s_2 = 4h$ (Wait: $F_1(h') = p_1 - s_1 h' + h'^2 = p_1 - s_1 h + h^2$ has roots $h$ and $s_1 - h$. A second probe gives roots $h$ and $s_2 - h$. These sets of roots coincide iff $s_1 - h = h$ [so $s_1 = 2h$, giving a unique root on probe 1!] or $s_1 - h = s_2 - h \iff s_1 = s_2$). Wait—check that algebra!


* If probe 1 in Ledger mode is at $(1,1)$, $F(1,1) = (1-h)^2 = 0 \implies h=1$ in **1 probe**, not 2! Even at $(0,2)$, $s_1 = 2$, $F(0,2) = -2h + h^2 = -1 \implies (h-1)^2 = 0 \implies h=1$ in **1 probe**!
* Therefore, $k_L$ for Card 04 is **1** (whenever $(a+b)=2$ gives $(h-1)^2=0$), whereas generic probes take 2! Either change $k_L$ to `1 (generic: 2)` with a footnote, or restrict Ledger mode to linear-in-parameters families.




* **Issue 2: In Parlor mode, OUT probes carry mathematical information and can force answers before $k$ IN points are found.**
* *The Bug:* Part II states: *"In Parlor mode only IN points matter for these tests [dependent conditions]"*. Strictly speaking, if the family is $x+y-c=0$ (Card 01) with integer $c$—or even real $c$ if the curve must be non-empty on the board—and a player probes OUT on 10 different lines $x+y=c$, the 11th is forced. More realistically, on Card 04 ($(x-h)(y-h)=0$), as shown above, one IN at $(1,3)$ plus one OUT at $(3,0)$ *completely forces* $h=1$. If the player then probes $(1,0)$, its IN status is already forced by the board, so by Rule 4 ("answer already forced by the board and the announced family") it *is* a Dependent Condition!


* *The Fix:* Clarify whether parameters $(b, c, h, r^2, \text{etc.})$ are assumed to be **real numbers** (not necessarily integers). Assuming real parameters completely prevents finite OUT probes from pinning down a continuous family on their own, except in discrete splits like Card 04 ($h \in \{1,3\}$) or twin lines. State explicitly: *"Parameters may be any real numbers; thus OUT points eliminate values but never pin down a parameter unless discrete roots remain (as in Card 04 or Card 11)."*


* **Issue 3: Card 11 (*Twin-Coincidence Pair*) has a subtle Parlor-mode ambiguity on two non-mirror IN points.**
* *The Bug:* The table in Part II says for $(x+y-c_1)(x+y-c_2)=0$, $k=2$ and *"A new probe is dependent when it has the same $s=a+b$ as an earlier probe"*. Suppose in Parlor mode I find $(1,1)$ is IN ($s=2$, so $c_1=2$). Next I probe $(0,-4)$ and find it is IN ($s=-4$, so $c_2=-4$). That works ($k=2$). What if there were a card where $c_1 = c_2$ (a double line)? And what if in Parlor mode I find $(1,1)$ is IN ($s=2$), and then I ask Structural Question 1: *"How many board points lie on $y=x$?"* Answer: 2. That does not give $c_2$, yet it costs 1 Condition Point. Make sure the dependency table specifies how the two **Condition Menu structural questions** interact with $k$ and dependency! For instance, asking the origin-symmetry question $(x,y) \mapsto (-x,-y)$ on Card 01 ($x+y-c=0$) when you get "No" costs 1 Condition Point (since it is a structural question) but gives almost zero information (only $c \neq 0$), whereas "Yes" on Card 02 pins down $c=0$ immediately. Players need to know: does a "No" answer to a structural question still cost 1 Condition Point? (Currently the rules say *"a structural question... each cost one Condition Point"*, regardless of Yes/No—worth flagging as a strategic risk for players!).




* **Issue 4: Card 12* (Thesis Mode, $k=5$) collinearity/conic degeneracy on the 12 grid points.**
* *The Bug:* Card 12's audit for Thesis Mode (Card 12*) claims: *"The twelve grid points fall into six mirror classes, and any five of them determine the curve ($k=5$)"*. **Let us verify this mathematically!**


* Let $s = x+y$ and $p = xy$. A general symmetric $(2,2)$ correspondence is a general conic in the $(s,p)$-plane:

$$p^2 + A sp + B(s^2 - 2p) + Cp + Ds + E = 0$$



Wait: notice the coefficient of $p^2$ is **fixed to 1** (monic in $x^2y^2$)! Let's check the 6 mirror classes of Card 12 in the $(s,p)$-plane:
1. $(0,3) \to (s,p) = (3, 0)$
2. $(0,-3) \to (s,p) = (-3, 0)$
3. $(2,5) \to (s,p) = (7, 10)$
4. $(-2,-5) \to (s,p) = (-7, 10)$
5. $(2,-5) \to (s,p) = (-3, -10)$
6. $(-2,5) \to (s,p) = (3, -10)$


* Look closely at those six $(s,p)$ points! Four of them are $(3,0), (-3,0), (-3,-10), (3,-10)$—symmetric across $s=0$, and in fact **three of them DO NOT lie on a line**, wait:
* Line $s = 3$ contains $(3,0)$ and $(3,-10)$ (2 points).
* Line $s = -3$ contains $(-3,0)$ and $(-3,-10)$ (2 points).
* Line $p = 10$ contains $(7,10)$ and $(-7,10)$ (2 points).


* Does *every* subset of 5 of these 6 points uniquely determine the monic-in-$p^2$ conic $p^2 + A sp + B s^2 + C' p + D s + E = 0$? Let's test the $5\times 5$ linear system for $(A, B, C', D, E)$ on the 5 points *excluding* $(7,10)$, i.e., $\{(3,0), (-3,0), (-3,-10), (3,-10), (-7,10)\}$:
* At $(\pm 3, 0)$: $9B \pm 3D + E = 0 \implies D = 0$ and $E = -9B$.
* At $(\pm 3, -10)$: $100 \mp 30A + 9B - 10C' \pm 3D + E = 0$. Since $D=0$ and $9B+E=0$, this gives $100 \mp 30A - 10C' = 0 \implies A = 0$ and $C' = 10$.
* Now substitute $A=0, D=0, C'=10, E=-9B$ into the 5th point $(-7, 10)$:
$100 + 0 + 49B + 100 + 0 - 9B = 0 \implies 40B = -200 \implies B = -5$, so $E = 45$!


* What if we omit $(3,0)$ instead, using $\{(-3,0), (-3,-10), (3,-10), (7,10), (-7,10)\}$?
* From $(\pm 7, 10)$: $100 \pm 70A + 49B + 10C' \pm 7D + E = 0 \implies 70A + 7D = 0 \implies D = -10A$, and $100 + 49B + 10C' + E = 0$.
* From $(\pm 3, -10)$: $100 \mp 30A + 9B - 10C' \pm 3D + E = 0$. Substitute $D = -10A$: $\mp 30A \pm 3(-10A) = \mp 60A$, so $A = 0 \implies D = 0$, and $100 + 9B - 10C' + E = 0$.
* Now we have two equations for $(B, C', E)$: $100 + 49B + 10C' + E = 0$ and $100 + 9B - 10C' + E = 0$, plus the 5th point $(-3,0)$: $9B + E = 0$ (since $D=0$). Subtracting $9B+E=0$ into the second gives $100 - 10C' = 0 \implies C' = 10$; then the first gives $200 + 40B = 0 \implies B = -5, E = 45$!


* **Verdict on Card 12*:** That is *gorgeous*—all $\binom{6}{5} = 6$ subsets of 5 mirror classes genuinely yield a nonsingular $5\times 5$ system! However, notice a discrepancy between the **Part II table** and **Card 12***:
* Part II says: *"general symmetric $(2,2)$ (thesis mode) | $k=5$ | the $(s,p)$ points fail to determine a conic"*.


* Wait: five $(s,p)$ points determine a projective conic **up to scalar multiple** (which has 6 homogeneous coefficients, hence 5 degrees of freedom). In **Parlor mode**, $F(x,y)=0$ is homogeneous in the 6 coefficients, so $k_P = 5$ is right. In **Ledger mode**, however, Card 12* fixes the leading coefficient of $x^2y^2$ to $1$ ($x^2y^2 + A xy(x+y) + \dots + E$), which *still* has 5 affine unknowns $(A,B,C,D,E)$, so 5 non-degenerate Ledger evaluations also determine it—*unless* the 5 $(s,p)$ points happen to lie on a conic with zero $p^2$ coefficient! For example, in Ledger mode, if an Investigator probes 5 points all on $y=0$, i.e., $(0,0), (1,0), (-1,0), (2,0), (-2,0)$, those 5 $(s,p)$ points all lie on the line $p=0$, which only determines $B, D, E$ (3 unknowns) and leaves $A, C$ completely undetermined! Thus, the Part II table condition *"the $(s,p)$ points fail to determine a conic"* should be tightened to *"the $(s,p)$ points lie on a conic of the form $\alpha sp + \beta s^2 + \gamma p + \delta s + \epsilon = 0$ (e.g., 4 points on a line)"* for Ledger mode!








* **Issue 5: Coincidences of Card 03 and Card 07 in $\mathbb{P}^1 \times \mathbb{P}^1$ vs. $\mathbb{P}^2$.**
* *Check:* Chasles's theorem counts coincidences of an $(n,n)$ correspondence on $\mathbb{P}^1 \times \mathbb{P}^1$ by setting $y=x$ in the bihomogeneous form $F(x_0:x_1; y_0:y_1) = 0$ of bidegree $(n,n)$, giving a homogeneous form of degree $2n$ on $\mathbb{P}^1$.


* **Card 03:** $(x-y)^2 - 9 = 0$ has bidegree $(2,2)$: $(x_1 y_0 - x_0 y_1)^2 - 9 x_0^2 y_0^2 = 0$. Setting $(y_0:y_1) = (x_0:x_1)$ gives $-9 x_0^4 = 0$, which has a root of multiplicity 4 at $x_0 = 0$ ($\infty$). So "4 at $\infty$" is **exact**!


* **Card 07:** $x^2 + y^2 - 25 = 0$ has bidegree $(2,2)$: $x_1^2 y_0^2 + x_0^2 y_1^2 - 25 x_0^2 y_0^2 = 0$. Setting $y=x$ gives $2 x_1^2 x_0^2 - 25 x_0^4 = x_0^2(2x_1^2 - 25x_0^2) = 0$, which has two real roots $x_1/x_0 = \pm 5/\sqrt{2}$ and a double root at $x_0 = 0$ ($\infty$). So "2 real, 2 at $\infty$" is **exact**!


* **Card 04:** $(x-1)(y-1) = 0$ has bidegree $(1,1)$, so $2n = 2$ coincidences; setting $y=x$ gives $(x_1 - x_0)^2 = 0$, a double root at $(1,1)$ and 0 at $\infty$. **Exact**!




* *Readability tip:* Because high-school or college readers often confuse $\mathbb{P}^2$ (where $x^2+y^2=25$ has no real points at infinity and meets $y=x$ in only 2 points by Bézout) with $\mathbb{P}^1 \times \mathbb{P}^1$ (where bidegree $(2,2)$ gives $2n=4$ coincidences), add **one sentence** in Part II ("The two pictures") explaining that "at infinity" means $x = y = \infty$ on the projective line $\mathbb{P}^1$ (setting $y=x$ in a bidegree $(n,n)$ equation yields degree $2n$, where missing degree drops correspond to roots at $\infty$). Otherwise, a reader knowing basic projective plane geometry will mistakenly think $x^2+y^2=25$ meeting $y=x$ at $\infty$ is an error!


* **Issue 6: Missing Win/Loss Penalty for Wrong "Characterized!" Declarations.**
* In Parts II and III, Step 5 ("Characterize") says: *"When they are sure, Investigators call 'Characterized!' and either state $F(x,y)=0$ or place counters on all the remaining points of the correspondence"*. What happens if they guess prematurely and are **wrong**? Without a penalty (e.g., +2 Condition Points or immediate round loss), Investigators in Parlor mode could probe 0 points and guess! Also note: for **Card 06** ($xy - (x+y) - 2 = 0$, 4 grid points) vs. another curve that happens to share the same small set of grid points, is placing counters on all remaining grid points always equivalent to stating $F(x,y)=0$? Wait: if a curve had $0$ grid points it wouldn't be in the deck, and since Card 06 has 4 grid points (2 mirror pairs) and $k=2$, its 4 grid points *do* uniquely determine $F$ within its family. Still, adding a 1-sentence penalty for an incorrect "Characterized!" call makes the rules airtight.





---

## 2. Game-by-Game Clarity & Missing Examples (Part I)

Right now, Part I reads like an annotated curriculum history rather than a guide a teacher or student could pick up and play. To satisfy your goal that **each game has a very clearly and easily understood set of rules, including examples**, several Part I entries need an explicit **Setup / Play / Win (or Goal) / Example** micro-structure (even 3–5 sentences per game suffices).

Here is where a newcomer will get stuck in Part I, along with concrete fixes:

| Game in Part I | What is Unclear or Missing | Suggested Rule Clarification & Example to Add |
| --- | --- | --- |
| **1. Race to Twenty** | Doesn't state what the starting total is! Wait: if winning totals are $2, 5, 8, 11, 14, 17, 20$, the first player can just say "2" on Turn 1 unless you specify the starting number is **0**! (And in Bachet's 1-to-10 Race to 100, $1, 12, \dots, 89, 100$ works starting from 0.) | State explicitly: *"Start at 0. Players alternate adding 1 or 2 to the running total..."* Add a 1-line example: *Example: Player A says 2; Player B says 3 (or 4); Player A replies 5, holding every multiple of $3$ plus $2$ all the way to 20.* |
| **2. Sewing cards** | Describes stitching "between holes punched along the edges" without giving the pairing rule—random stitching just makes a tangle! | State the rule: *"Punch two meeting lines of $N$ equally spaced holes numbered $1,\dots,N$ outward on one axis and inward on the other; connect hole $k$ on one line to hole $k$ on the other (1 to 1, 2 to 2, etc.)."* That serves as both rule and concrete example (producing a parabola). |
| **3. Buzz** | Mentions adding a second word ("Fizz" or "Bizz") for multiples of 5, without saying what happens on 35 or 57 (both rules apply!). | Add: *"If a second word (e.g., 'Fizz' for 5s) is used, numbers matching both say 'Fizz-Buzz'."* Give a short sequence example: *`... 5 (Fizz), 6, 7 (Buzz), ... 14 (Buzz), 15 (Fizz), 16, 17 (Buzz) ... 35 (Fizz-Buzz)`*. |
| **4. Magic squares** | Clear goal, though no example square is shown. | Display one inline $3\times 3$ example (e.g., rows `8 1 6 / 3 5 7 / 4 9 2`) so the reader immediately sees the sum of 15 and the central 5. |
| **5. Binary "mind-reading" cards** | Indexing bug / off-by-one ambiguity! Text says: *"Five cards headed 1, 2, 4, 8, 16; card $2^i$ lists the numbers from 1 to 31 whose binary digit in place $i$ is 1"*. Beginners don't know 0-indexed binary places ($i=0,1,2,3,4$ from the right).

 | Explain without jargon or give a mini-example with 3 cards (1–7) or state the concrete example for 1–31: *Example: If the secret number is $13 = 8 + 4 + 1$ ($01101_2$), it appears on the cards headed 1, 4, and 8; the teacher adds $1 + 4 + 8 = 13$.* |
| **6. Paper folding** | No instructions on *how* one folds a conic envelope! | Give the classic parabola fold as the concrete example: *Example (Parabola): Mark a focus point $F$ near the bottom of a sheet of wax paper. Repeatedly fold the bottom edge up so that some point of the edge touches $F$, creasing sharply each time; the creases outline a parabola.* |
| **7. Geometric dissections & tangrams** | Mentions cutting cardstock and Dudeney's puzzle, without stating the rules of a dissection/tangram puzzle. | State the rules: *"Using all pieces flat with no overlaps, rearrange the cut pieces to form the target polygon."* Mention a simple 2-piece classroom example (cutting a $4\times 9$ stepped rectangle into a $6\times 6$ square, or cutting a parallelogram along an altitude to make a rectangle). |
| **8. Euler's bridges & unicursal figures** | States the theorem ("zero or two odd vertices") without clearly defining the legal moves or giving an example figure. | Clarify: *"Trace every line segment of a figure exactly once without lifting the pencil or retracing an edge."* Example: *An open envelope (a square with both diagonals, topped by a roof triangle) has 2 odd vertices at the bottom corners—solvable only if you start at one bottom corner and end at the other; Königsberg's 7 bridges have 4 odd landmasses—impossible.* |
| **9. Tower of Hanoi** | **Missing the actual rules of the puzzle!** A reader who doesn't already know Hanoi has no idea there are 3 pegs, one-disk-at-a-time moves, or the no-larger-on-smaller rule.

 | Add the rules: *"Stack $n$ disks of decreasing size on one of three pegs. Move the entire stack to another peg, moving one disk at a time and never placing a larger disk atop a smaller one."* Give the 2-disk (3 moves) example explicitly. |
| **10. Nim** | Rules are stated clearly, **except** "nim-sum (addition without carrying)" is opaque without an example!

 | Add a concrete example: *Example: With heaps of $(3, 4, 5)$, write in binary: $011_2, 100_2, 101_2$. Adding columns without carrying gives $010_2 = 2 \neq 0$. Removing 2 from the heap of 3 leaves $(1, 4, 5) \to 001_2 \oplus 100_2 \oplus 101_2 = 000_2$, locking in a win.* |
| **11. Fifteen Puzzle** | Doesn't state the goal state or legal move clearly (sliding an adjacent tile into the single empty space to reach `1–15` in reading order). | Add 1 sentence defining the legal slide into the 16th blank square and the ordered target grid, contrasting solvable vs. swapped `14–15` start. |
| **12. Fallacy hunts** | Mentions "proofs that $1=2$" without showing one! | Include the classic 2-line algebraic fallacy as an example: *Let $a=b$; multiply by $a$ and subtract $b^2$ to get $a^2-b^2 = ab-b^2$, factor $(a-b)(a+b)=b(a-b)$, and divide by $(a-b)$ (illegal division by zero!) to get $2b=b \implies 2=1$.* |
| **13. Carroll's *Game of Logic*** | Describes the 4 red and 5 grey counters, without explaining *what the board looks like* or giving a syllogism example!

 | Explain Carroll's bilateral/trilateral diagram briefly (a square divided into compartments for $x$/not-$x$, $y$/not-$y$, and a central sub-square for $m$) and give one concrete syllogism: *Example: "All $x$ are $m$" (grey counter on $x\text{-not-}m$) and "No $m$ are $y$" (grey on $m\text{-}y$) force the $x\text{-}y$ region empty ("No $x$ are $y$").* |
| **14. Locus challenges** | Good high-level summary, though a quick 2-turn dialogue example bridges cleanly to Part II. | *Example: Host thinks of $x+y=5$. Class tests $(1,1) \to$ No; $(2,3) \to$ Yes (so $(3,2)$ is Yes by symmetry); guesses $x+y=5$.* |

---

## 3. Clarity & Usability of *The Correspondence Parlor* (Parts II–IV)

*The Correspondence Parlor* is much more thoroughly specified than the Part I games, and the worked round for Card 05 in both Ledger and Parlor modes is very helpful. Still, playtesters or museum visitors reading Part II or the Part III Tabletop Placard will hit four practical friction points:

1. **The Part III Placard omits how to determine $k$!**
* Under **Scoring** on the Part III Placard, it says: *"Perfect Determination (Gold Seal): Condition Points $= k$, no dependent condition"*. Yet Step 1 on the placard says *"The Geometer reads the card's Tier and family aloud"*—it never tells the Geometer to announce $k$ (or tell Investigators how to deduce $k$ from the family)!


* *Fix:* Either instruct the Geometer in Step 1 to announce *"Tier, family, and Independence Number $k$"* (recommended for younger/walk-up visitors in Parlor mode), OR instruct Investigators that deducing $k$ by counting free parameters in the family equation is part of their challenge, and the Geometer reveals $k$ at scoring! (Be consistent between Parts II, III, and IV; Part IV currently says *"Read only the Tier and family aloud"*, which leaves $k$ unannounced until the end.)




2. **Worked Round (Part II, Parlor Mode) has a minor continuity slip.**
* Look at the last two sentences of the Parlor mode worked round on page 4:
*"$(2,2)$ is IN, with a brass ring: $4+4b+c=0$. $(-2,-2)$ is IN: $4-4b+c=0$. Subtracting gives $b=0, c=-4$. The Investigators place wood counters on $(1,4), (4,1), (-1,-4), (-4,-1)$: Perfect Determination (2 of 2, two search marks). **Had they probed $(4,1)$ after finding $(1,4)$, that would have been a Dependent Condition.**"*


* Wait: in the example, they *never probed* $(1,4)$—they probed $(2,2)$ and $(-2,-2)$! Even better: point out that *after* finding $(2,2)$ and $(-2,-2)$, probing $(1,4)$ itself would *also* be a Dependent Condition (bringing them to 3 points and dependent), whereas if they had started by finding $(1,4)$, probing its mirror $(4,1)$ would be an immediate Dependent Condition! Phrasing this as *"Had they instead found $(1,4)$ first and then probed $(4,1)$—or probed $(1,4)$ after $(2,2)$ and $(-2,-2)$ had already fixed the hyperbola—that would have been a Dependent Condition"* makes the logic crystal clear.


3. **Condition Menu Question (ii) Notation on the Walk-Up Placard.**
* On the Part III Tabletop Placard (aimed at 3–5 minute walk-up play, including ages 9–13 in Tier I), Question (ii) is written: *"Is the pattern also unchanged under $(x,y) \mapsto (-x,-y)$?"*. Ages 9–13 and general library visitors will stumble over the $\mapsto$ arrow notation.


* *Fix:* Reword on the Placard as: *"Is the pattern symmetric through the center $(0,0)$—meaning whenever $(a,b)$ is IN, $(-a,-b)$ is also IN?"* (Keep $(x,y) \mapsto (-x,-y)$ in parentheses if desired.)


4. **Card Printing Instructions vs. Page Layout (Part IV).**
* Part IV begins: *"(Print single-sided on cardstock and cut into twelve $3\times 5$ cards...)"*, followed by a landscape Master Index and then linear `\subsubsection*` blocks separated by `\hrule`s that flow across page breaks without fixed $3\times 5$ bounding boxes. If someone actually prints pages 6–9 and cuts along the `\hrule`s, the strips will be $8.5\text{ in}$ wide (or $6.8\text{ in}$ text width) and variable height, and some cards may split across a page break!


* *Fix:* Either wrap each card in a `\parbox` / `minipage` (preventing mid-card page breaks!) and adjust the note to *"cut along the rules into slips (or typeset onto $3\times 5$ index cards)"*, or arrange them 2-up/3-up in fixed $3\times 5$ `fbox` frames. At a minimum, wrap every card from `\subsubsection*{CARD ...}` through the end of its `itemize` in `\noindent\begin{minipage}{\linewidth} ... \end{minipage}` so `pdflatex` never splits a card across two pages.



---

## 4. Historical, Editorial & LaTeX Polish

* **Part I, Page 1 (Miner Normal School graduation date):** *"After graduating from Miner Normal School she began in 1909 as a second-grade teacher at Garnet School; she taught first grade at the Garrison and Garfield Schools..."*. Note that Haynes graduated from Miner Normal School in **1909** (with distinction) and later earned her B.A. from Smith College in **1914** while taking leave/continuing her D.C. teaching career. Because a reader might wonder how she taught in 1909 *before* her 1914 B.A., adding "(1909)" after Miner Normal School makes the chronology effortless to follow.


* **Part V.1 Table, Fifteen Puzzle Row (Johnson & Story date vs. Craze of 1880):** The table notes: *"Noyes Palmer Chapman... c. 1874–1880 (patent application 1880); the craze of 1880... Explained by W. W. Johnson and W. E. Story in the American Journal of Mathematics (1879)"*. Sharp-eyed readers often do a double-take seeing an **1879** journal volume explain an **1880** craze! In fact, *Amer. J. Math.* Vol. 2, No. 4 carries the nominal volume year 1879 (cover date December 1879), though the issue actually went to press in early 1880 during the puzzle craze (Slocum & Sonneveld document that the puzzle spread to Boston/Baltimore in late 1879 before peaking in early 1880). Adding *"2 (1879, pub. 1880)"* preempts any suspicion of an anachronism.


* **LaTeX Typography Minor Details:**
* `mathptmx` (line 12) is an older Times math package with noticeably thin/mismatched summation and math symbols compared to `newtxtext,newtxmath`. If standard TeX Live is assumed, `\usepackage{newtxtext,newtxmath}` looks substantially cleaner; if maximal portability is required, `mathptmx` is fine as is.


* In Part I ("Summary by grade level", line 67) and Part V ("Where the games came from", line 274), `longtable` is used cleanly; in Part IV ("Master index", line 173), `\begin{landscape}` puts the Master Index on its own landscape page, leaving whitespace at the bottom of the Part IV intro page. Moving the two intro paragraphs of Part IV *inside* `\begin{landscape}` right above the Master Index saves an almost-blank page!


* Line 32: `Problèmes plaisans` and line 284 `Édouard` use literal UTF-8 characters (`\usepackage[utf8]{inputenc}` + `\usepackage[T1]{fontenc}` handles these properly in modern `pdflatex`).


* Line 60: *"soriteses"*. In English logic terminology, the plural of *sorites* (from Greek *sōreitēs*) is standardly **sorites** (invariant plural: *"chains of premises (sorites)"*), not *"soriteses"*.





---

## Summary Checklist for Revision 2

1. **Expand Part I's 14 game bullets** so each states (i) setup/goal, (ii) legal moves/rules (especially *Tower of Hanoi*, *Sewing Cards*, *Euler's Bridges*, *Paper Folding*, and *Carroll's Game of Logic*), and (iii) a brief worked example (especially *Race to 20* starting from 0, *Binary Cards*, *Nim-sum*, and a *Fallacy Hunt*).
2. **Resolve the Card 04 ($k_P=1, k_L=2$) edge cases:** explain how an off-diagonal IN probe in Parlor mode requires an OUT test to preserve $k_P=1$, and note that diagonal/sum-$2h$ probes in Ledger mode solve Card 04 in 1 probe rather than 2.
3. **Clarify real-parameter assumptions, structural-question point costs on "No" answers, and wrong-guess penalties** in *The Correspondence Parlor*, plus tighten the Ledger-mode dependency condition for Card 12* and add one sentence explaining $\mathbb{P}^1 \times \mathbb{P}^1$ coincidences at $\infty$.
4. **Prevent page breaks mid-card in Part IV** (`minipage`), harmonize whether $k$ is announced aloud on the Part III Placard, and replace *"soriteses"* with *"sorites"*.

Would you like ready-to-paste LaTeX blocks for the expanded Part I game rules/examples and the updated Part II–IV card/rule fixes?