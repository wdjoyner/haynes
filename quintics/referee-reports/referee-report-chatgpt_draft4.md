# **Referee report: Haynes's pencils of binary quintics — Draft 4**

**Date:** December 17, 2026\
**Referee:** ChatGPT (OpenAI)\
**Recommendation:** Accept subject to minor mathematical and expository revisions.

## **1. Overall assessment**

Draft 4 is a substantial mathematical paper. Its principal results go well beyond explaining Haynes's 1943 doctoral dissertation. In particular, it answers her question about concurrent hyper-osculating planes and determines the degree of the combinant whose degree she left open.

I independently checked the central arguments, including the computational certificate for the degree-15 hypersurface. I found no fatal mathematical error in the main theorems.

**In addition, I believe one of the open problems in Section 8 can now be resolved completely by a relatively short elementary argument.** It concerns whether the eight special apolar forms constitute the entire scheme-theoretic base locus of the net of quadrics. I give a proof below.

### **Summary of assessment**

Mathematical correctness

9.5/10

Originality and mathematical interest

9/10

Rigor of computational certificate

9.5/10

Readability

8.5/10

Adherence to the style guide

9/10

Qualitative referee assessments, not measures of formal mathematical certification.

### **1.1. Materials and verification**

I retrieved the following directly from GitHub:

- [Haynes quintics, Draft 4 — complete LaTeX source](https://github.com/wdjoyner/haynes/blob/main/quintics/haynes-quintics_draft4.tex?utm_source=chatgpt.com), 2,119 lines, blob SHA `535e1861c01e9426cdf86e4973d04ccbf88b366f`.
- [Joyner mathematical paper style guide — Draft 4](https://github.com/wdjoyner/trace-formulas/blob/main/joyner-math-paper-style-guide.md?utm_source=chatgpt.com), dated December 13, 2026.
- [Exact degree-15 certificate in Python](https://github.com/wdjoyner/haynes/blob/main/quintics/scripts/certificate_degree15.py?utm_source=chatgpt.com).

Following Section 7 of your style guide, I distinguish three verification levels: **Level 1**, independent mathematical derivation or computation; **Level 2**, comparison with a source actually consulted; and **Level 3**, reliance on established mathematical knowledge without consulting its original source.

I have reviewed the complete LaTeX manuscript. The assessment of mathematical correctness is substantially stronger than a review based solely on reading the proofs, because I also independently implemented the principal exact computation.

## **2. Mathematical correctness**

### **2.1. Assessment of the principal results**

| Result                                          | Verdict                               | Verification               |
| ----------------------------------------------- | ------------------------------------- | -------------------------- |
| Lemma on apolar annihilators                    | Correct                               | Level 1                    |
| Proposition on duality                          | Correct                               | Level 1                    |
| Theorem on nets                                 | Correct                               | Level 1                    |
| Stationary-point weight bound                   | Correct                               | Levels 1–2                 |
| Reconstruction theorem                          | Correct                               | Level 1                    |
| Answer to Haynes's question                     | Correct                               | Level 1                    |
| Exceptional stationary branch example           | Correct                               | Level 1, exact computation |
| Quadratic residue identity                      | Correct                               | Level 1                    |
| Complementary halves theorem                    | Correct                               | Level 1                    |
| Existence of a second system                    | Correct                               | Level 1                    |
| Projective inequivalence in the running example | Correct                               | Level 1, exact computation |
| Quartic combinant theorem                       | Correct                               | Level 1                    |
| Quadratic covariant lemma                       | Correct                               | Level 1                    |
| Rank-two quadric characterization               | Correct                               | Level 1                    |
| Determinant transformation law                  | Correct                               | Level 1                    |
| Exact degree-15 certificate                     | Correct                               | Level 1, exact computation |
| Degree-15 hypersurface theorem                  | Correct, with a wording qualification | Level 1                    |
| Harris–Tu calculation                           | Correct algebraic calculation         | Levels 1 and 3             |
| Geometric irreducibility theorem                | Correct                               | Level 1                    |

The arguments in Sections 4–7 are particularly satisfactory. The division between geometric arguments, invariant theory, exact computation and intersection theory is now clear.

### **2.2. Reconstruction theorem**

**Verdict: Correct. Level 1.**

The decisive observation is that a stationary point of a base-point-free net contributes at least two to the total Wronskian weight. Consequently,

\\[ 2\\#\operatorname{Stat}(N)\leq 3(\nu-2). \\]

For the two degrees under consideration, this gives

\\[ \begin{array}{c|c|c} \nu&\text{Total weight}& \text{Maximum stationary points}\\\ \hline 4&6&3\\\ 5&9&4 \end{array} \\]

The bound closes the gap between constructing a net with prescribed stationary points and proving that its dual curve has the required degree.

I also checked the cited Proposition 3.1 of Deopurkar and Patel. It states precisely the Wronskian multiplicity formula used in the manuscript.&#x20;

[image](https://www.google.com/s2/favicons?domain=https://academic.oup.com\&sz=32)

Oxford Academic



The exceptional possibility of a degree-two map onto a conic is correctly excluded in the quartic-pencil case. The use of biduality and the Gauss map in characteristic zero is appropriate.

### **2.3. Exceptional stationary branch**

**Verdict: Correct. Level 1.**

The example with vanishing sequence \\((0,2,4)\\) is worth retaining. It prevents the reader from incorrectly concluding that every reconstructed quartic necessarily has the ordinary singularities of Haynes's particular example.

I independently computed the cross products and obtained exactly the identities stated in the paper, including

\\[ u\times u' =-2t(t^3-6t-8)v \\]

and

\\[ \begin{aligned} Q_1Q_2'-Q_1'Q_2 ={}&-2t(t^3-6t-8)\\\ &{}\cdot(t^4+2t^3+t^2+1). \end{aligned} \\]

The latter polynomial is square-free.

This example demonstrates that the theorem genuinely extends Haynes's geometric setting rather than merely reproducing it.

### **2.4. Quadratic residue identity**

**Verdict: Correct. Level 1.**

The proof using the rational differential

\\[ \omega=\frac{dG\\,dH}{d\varphi} \\]

is elegant and mathematically convincing.

In particular, the manuscript correctly accounts for the possible poles at the roots of \\(P_1\\). Those poles contribute no residues. The treatment of infinity is also correct.

The resulting identity,

\\[ \boxed{ \sum\_{J(p)=0} \frac{\tau_p(g)\tau_p(h)}{J'(p)}=0, } \\]

is one of the most interesting results in the paper.

Since the argument does not depend on the degree being four or five, I recommend stating the identity for all \\(\nu\geq 3\\) satisfying (H1) and (H2). The restrictions on degree can then be introduced when applying the identity to reconstruct plane curves.

The complementary-halves argument follows correctly by taking determinants of

\\[ T_S^{\mathsf T}C_ST_S =-T\_{S'}^{\mathsf T}C\_{S'}T\_{S'}. \\]

This is a particularly nice connection between apolarity, residues and linear dependence.

### **2.5. The running example**

**Verdict: Correct. Level 1, exact computation.**

I independently verified the following calculations:

| Quantity checked                                | Result                  |
| ----------------------------------------------- | ----------------------- |
| Wronskian factorization                         | \\(2J_1J_2\\)           |
| GCD of the pencil generators                    | \\(1\\)                 |
| Square-freeness of \\(J_1J_2\\)                 | Confirmed               |
| GCD of the minors of the first net              | \\(J_1\\), up to scalar |
| GCD of the minors of the second net             | \\(J_2\\), up to scalar |
| Product-of-linear-forms identity in Section 6.2 | Confirmed               |
| Dependent quadruples modulo 439                 | Exactly two             |

I also reproduced the two absolute quartic invariants:

\\[ \frac{I(J_1)^3}{I_3(J_1)^2} =\frac{4374}{245}, \\]

\\[ \frac{I(J_2)^3}{I_3(J_2)^2} =\frac{3217428}{29929}. \\]

Thus the proof of projective inequivalence is correct.

The reduction modulo 439 is sufficient to rule out the other 68 quadruples in characteristic zero: a nonzero minor after good reduction certifies that the corresponding characteristic-zero minor is nonzero. I recommend adding a sentence explaining this, since readers unfamiliar with exact finite-field verification may wonder why the computation proves the characteristic-zero result.

### **2.6. The degree-15 certificate**

**Verdict: Correct. Level 1, independently reproduced.**

I wrote and executed a separate SymPy implementation. In particular, I used binomially normalized coefficients for the binary forms and constructed the moving apolar frame using a different right inverse.

My computation reproduced the following results.

Polynomial degree

# **15**

Distinct complex roots

# **15**

Irreducibility over the rational numbers

Leading and constant coefficients agree

All ten Veronese identities modulo G

Degree-5 resultant coprime to G

Degree-14 discriminant coprime to G

In particular, I recovered

\\[ \operatorname{lc}(G) =52773974870130771555960576 \\]

and

\\[ G(0)=-4010875561277652992. \\]

These agree exactly with the manuscript.

I am satisfied that the computation is exhaustive, rather than numerical evidence based on approximate roots.

The argument for obtaining a global degree bound from the determinant transformation law is also correct:

\\[ \delta\_{eP}=(\det P)^{15}\delta_e. \\]

The important calculation is

\\[ 2\cdot10-5=15, \\]

where the first contribution comes from the scalar factor in the adjugate transformation and the second from the determinant of the induced action on symmetric matrices.

One minor qualification is needed in the theorem's statement. The phrase *without multiple factors* should refer explicitly to the divisor on the Grassmannian, or to the corresponding element of its homogeneous coordinate ring. The polynomial representative in the ambient Plücker coordinates is not unique.

I suggest replacing that phrase with:

> The divisor of the section \\(\delta\\) on the Grassmannian is reduced and has Plücker divisor degree \\(15\\).

### **2.7. Irreducibility**

**Verdict: Correct. Level 1.**

The proof using the isotropic Grassmannian is convincing and avoids a potentially serious logical mistake: irreducibility over \\(\mathbb Q\\) of the polynomial obtained on a single line would not by itself establish geometric irreducibility of the global hypersurface.

The relevant dimensions are correctly calculated.

| Locus of quadratic parameters | Parameter dimension | Fiber dimension | Total dimension |
| ----------------------------- | ------------------- | --------------- | --------------- |
| Nonsquare binary quadratics   | 2                   | 5               | 7               |
| Square binary quadratics      | 1                   | At most 5       | At most 6       |

Since the Grassmannian \\(\mathrm{Gr}(2,6)\\) has dimension eight, every component of the Haynes hypersurface has dimension seven. The smaller-dimensional square locus therefore cannot contribute another hypersurface component.

I would retain this proof essentially unchanged.

## **3. New result: the complete base locus of the net of quadrics**

The third open problem in Section 8.2 asks whether the eight special apolar forms constitute the entire base locus of the net \\(\mathcal N\_\Pi\\), as a scheme.

I believe the following theorem resolves the problem affirmatively, under the paper's standing hypotheses.

### **3.1. Proposed theorem**

**Theorem.** Let \\(\Pi\subset S^5\\) be a pencil of binary quintics satisfying (H1) and (H2). Then the scheme-theoretic base locus of the net \\(\mathcal N\_\Pi\\) is the reduced complete intersection of three quadrics in \\(\mathbb P(\Pi^\perp)\\).

It consists precisely of the eight special apolar points

\\[ \bigl\\{[\tau_p]\:J(p)=0\bigr\\}. \\]

**Verification: Level 1. Independent proof.**

### **3.2. A preliminary lemma**

The key is to establish the converse to Lemma 6.4(i).

**Lemma.** A nonzero binary quintic \\(g\\) satisfies

\\[ (g,g)\_4=0 \\]

if and only if \\(g\\) has a root of multiplicity at least four.

**Proof.** The forward implication from a fourfold root to the vanishing of the covariant is already proved in the manuscript. We prove the converse.

Write

\\[ g=\sum\_{i=0}^{5}\binom5i a_i x^{5-i}y^i. \\]

After a linear change of variables and multiplication by a nonzero scalar, we may assume that

\\[ a_0=1,\qquad a_1=0. \\]

Indeed, choose coordinates so that the coefficient of \\(x^5\\) is nonzero and then use a shear to eliminate the coefficient of \\(x^4y\\).

The three equations defining the vanishing of \\((g,g)\_4\\) become

\\[ \begin{aligned} a_4+3a_2^2&=0,\\\ a_5+2a_2a_3&=0,\\\ -4a_2a_4+3a_3^2&=0. \end{aligned} \\]

Consequently,

\\[ a_4=-3a_2^2,\qquad a_5=-2a_2a_3 \\]

and

\\[ a_3^2=-4a_2^3. \\]

Since we work over \\(\mathbb C\\), there exists \\(r\in\mathbb C\\) such that

\\[ a_2=-r^2,\qquad a_3=-2r^3. \\]

Substitution gives

\\[ a_4=-3r^4,\qquad a_5=-4r^5. \\]

The quintic is therefore

\\[ \begin{aligned} g={}&x^5-10r^2x^3y^2-20r^3x^2y^3\\\ &-15r^4xy^4-4r^5y^5. \end{aligned} \\]

But this factors as

\\[ \boxed{g=(x+ry)^4(x-4ry).} \\]

Thus \\(g\\) has a root of multiplicity at least four. \\(\square\\)

### **3.3. Proof of the theorem**

By definition of the net, a point \\([g]\in\mathbb P(\Pi^\perp)\\) lies in its base locus if and only if

\\[ \kappa(g)=(g,g)\_4=0. \\]

By the preceding lemma, this holds if and only if \\(g\\) has a root of multiplicity at least four at some point \\(p\in\mathbb P^1\\).

Equivalently,

\\[ g\in\Pi^\perp\cap \ell_p^4S^1. \\]

Corollary 3.2 of the manuscript shows that this intersection is nonzero precisely when \\(p\\) is a double element of \\(\Pi\\). Moreover, the intersection is one-dimensional and is spanned by \\(\tau_p\\).

Hence, set-theoretically,

\\[ \operatorname{Bs}(\mathcal N\_\Pi) =\\{[\tau_p]\:J(p)=0\\}. \\]

By (H2), these are eight distinct points.

The common zero scheme of the three quadrics is therefore zero-dimensional in \\(\mathbb P^3\\). Since it has the expected codimension three, it is a complete intersection and has length

\\[ 2\cdot2\cdot2=8. \\]

It already contains eight distinct points. Each point must consequently have multiplicity one, and there can be no further scheme structure.

This proves the theorem. \\(\square\\)

### **3.4. Geometric significance**

This result provides an especially attractive interpretation of the eight hyper-osculating planes.

Schematic of the special Haynes configuration in dual projective space. The eight base points are partitioned between the two planes of a rank-two quadric.

For every pencil satisfying (H1) and (H2), not just those satisfying Haynes's condition, the eight special forms constitute a complete intersection of three quadrics.

Haynes's condition singles out those complete intersections for which the defining net contains a reducible quadric.

Moreover, the degree-two part of the ideal of a complete intersection of three quadrics is three-dimensional. We therefore obtain another corollary:

\\[ \boxed{ \mathcal N\_\Pi =H^0(\mathbb P^3,\mathcal I_Z(2)), } \\]

where \\(Z\\) is the set of eight special points.

In other words, the quadratic covariant produces **all quadrics through the eight special points**, not merely three examples of such quadrics.

I recommend incorporating these results into Section 6.2 of Draft 5 and removing the corresponding open problem. They require no computer-assisted proof.

I have not investigated whether this particular characterization of the quadratic covariant is already recorded in the classical invariant-theory literature. No claim of historical priority should yet be made.

## **4. A second result: generic uniqueness and inequivalence**

There is another opportunity to strengthen the manuscript using results it already contains.

Currently, the paper proves that a pencil satisfying Haynes's condition arises from at least two different nets. It proves that the two systems in the running example are projectively inequivalent.

I believe the existing results suffice to establish the following stronger statement.

**Proposed theorem.** For a general pencil in \\(\mathcal H_5\\), there are exactly two reconstructed curve-and-line systems, up to projective equivalence with the parameterization fixed. The two systems are projectively inequivalent even when changes of parameter are allowed.

### **4.1. Generic uniqueness**

On the hypersurface \\(\mathcal H_5\\), we have

\\[ \operatorname{rank}C\_\Pi\leq9. \\]

The exact certificate exhibits pencils at which

\\[ \operatorname{rank}C\_\Pi=9. \\]

Since \\(\mathcal H_5\\) is irreducible, this equality holds on a nonempty dense open subset.

For such a pencil, the kernel of \\(C\_\Pi\\) is one-dimensional. Because the cubic Veronese map is injective, there can be at most one projective parameter \\([w]\\) for which

\\[ C\_\Pi m(w)=0. \\]

Thus the net contains exactly one rank-two quadric.

That quadric factors uniquely, up to order and scalar factors, as

\\[ q=hh'. \\]

Its two planes give two complementary quadruples of special forms. Conversely, the proof of Theorem 6.5 shows that any dependent quadruple produces a rank-two quadric in the net.

Consequently, there are exactly two dependent quadruples. Each spans a unique hyperplane of \\(\Pi^\perp\\), and each hyperplane determines a unique reconstructed net.

### **4.2. Generic projective inequivalence**

The running example supplies a pencil whose two stationary quadruples are not related by a Möbius transformation.

On the finite étale cover that labels the distinct roots of \\(J\\), equivalence of two ordered quadruples up to permutations is a closed algebraic condition: it is expressed by equality of their cross-ratios under one of finitely many permutations.

The dependence conditions for the quadruples are also closed. Taking their finite union and descending through the finite cover shows that the existence of Möbius-equivalent complementary dependent quadruples is closed relative to \\(U_5\\).

The running example does not belong to this closed locus. Its complement is therefore a nonempty open subset of the irreducible Haynes hypersurface.

For a general Haynes pencil, its two stationary quadruples are not Möbius-equivalent, and hence the reconstructed systems cannot be projectively equivalent.

**Verdict: Correct, Level 1.** I recommend developing this argument into a corollary of the irreducibility theorem.

The classification of the exceptional pencils whose two systems *are* equivalent would remain an interesting open problem.

## **5. Minor mathematical corrections**

I found several local statements that should be corrected even though they do not invalidate the main theorems.

| Location                                             | Issue                                                                                                    | Verdict                      |
| ---------------------------------------------------- | -------------------------------------------------------------------------------------------------------- | ---------------------------- |
| Section 3.3, geometric dictionary                    | The range of degrees is not made sufficiently explicit. The immersivity assertion fails for \\(\nu=3\\). | Fixable gap                  |
| Literature review and glossary, self-associated sets | Self-association alone does not imply that eight points form a complete intersection of quadrics.        | False as a general statement |
| Section 6.2, Lemma on the quadratic covariant        | The converse to part (i) can now be proved.                                                              | Correct but incomplete       |
| Degree-15 theorem                                    | Clarify reducedness on the Grassmannian rather than of an arbitrary polynomial representative.           | Fixable wording              |
| Section 8.2, open problems                           | Two questions can be partially or completely resolved by the arguments above.                            | Revision recommended         |
| Glossary, Veronese map                               | The stated coordinate criterion needs the nonzero-coordinate hypothesis.                                 | False as written             |
| Glossary, stationary point                           | A stationary branch need not be an ordinary inflection, as the paper itself demonstrates.                | Fixable wording              |

### **5.1. Self-associated point sets**

The glossary currently gives an overly general characterization of eight self-associated points in projective three-space.

For example, take eight distinct points on a twisted cubic,

\\[ P_i=[1:t_i:t_i^2:t_i^3], \\]

and put

\\[ F(t)=\prod\_{i=1}^8(t-t_i). \\]

The residue identities

\\[ \sum\_{i=1}^8\frac{t_i^k}{F'(t_i)}=0, \qquad 0\leq k\leq6, \\]

give a quadratic self-association identity for these eight points with nonzero weights.

However, every quadric through the eight points contains the entire twisted cubic: its restriction to that curve has degree six and vanishes at eight distinct points.

Thus these eight points are not a zero-dimensional complete intersection of quadrics.

**Verification: Level 1.**

This distinction is relevant to the classical theory of self-associated configurations discussed by Eisenbud and Popescu.&#x20;

[image](https://www.google.com/s2/favicons?domain=https://www.sciencedirect.com\&sz=32)

ScienceDirect



The theorem in Section 3 of this report fixes this problem for the special configurations arising in the paper.

### **5.2. Veronese coordinate criterion**

The ten identities used in Proposition 7.11 are sufficient because the computation separately establishes

\\[ n\_{00}\ne0. \\]

Without that assumption, the displayed identities are not sufficient to characterize the Veronese surface.

For instance, a nonzero vector with only its \\(a^2b\\) coordinate nonzero satisfies those displayed identities trivially but is not a Veronese vector.

The computational proof is correct. Only the glossary's unrestricted formulation is false.

**Verification: Level 1.**

## **6. Readability assessment**

Draft 4 is substantially more readable than a typical research paper in classical invariant theory. Its background material makes a serious effort to accommodate a mathematically mature nonspecialist.

The running example is particularly effective. I would retain it throughout the paper and make it even more central.

### **6.1. Add a diagram explaining the two projective spaces**

Readers may have difficulty distinguishing the rational space quintic, its hyper-osculating planes and the associated points in dual space.

I suggest introducing the following diagram in Section 3.3.

The two equivalent geometric formulations of Haynes's condition.

This would explain visually why the original question about concurrent planes becomes a question about linear dependence of four vectors.

The manuscript currently contains no graphical illustrations. Two or three TikZ diagrams could significantly improve its educational value.

### **6.2. Dedicated displayed-mathematics review**

As required by Section 3.1 of the style guide, I recommend the following specific changes.

**Section 2.2 — Vanishing sequences and weights.**

The definition of weight is sufficiently important to deserve its own display:

```
The \emph{weight} of the linear series at $p$ is
\begin{equation}\label{eq:weight}
  w_p=\sum_{i=0}^{r}(a_i(p)-i).
\end{equation}
The weight measures how much the vanishing sequence
at $p$ differs from its generic value.
```

**Section 3.3 — Geometric dictionary.**

The paragraph beginning with “Under (H1) and (H2) the apolar series has no base point” contains several important results in rapid succession.

I suggest separating the vanishing sequences into a display:

\\[ \begin{array}{ll} p\text{ ordinary}:& (0,1,\ldots,\nu-2),\\\\[3pt] p\text{ a double element}:& (0,1,\ldots,\nu-3,\nu-1). \end{array} \\]

Then explain base-point-freeness, immersivity and birationality in separate paragraphs.

**Section 7.5 — Exact certificate.**

The relation

\\[ n\_{00}^2n=m(n\_{10},n\_{01},n\_{00}) \\]

deserves a separate display, followed by an intuitive explanation of its meaning:

> The one-dimensional kernel is not merely a line in a ten-dimensional vector space. It is represented by the cubic monomials of a point of the parameter plane. This is what produces an actual rank-two quadric.

This is the conceptual heart of the exact certificate.

### **6.3. Subsection introductions**

Several subsections begin immediately with a theorem or lemma. This violates the orienting-paragraph requirement of the style guide.

For instance, the subsection titled *The bound* could begin:

```
The reconstruction problem requires control of the
number of stationary points of a net. We obtain this
control by assigning a weight to each point and using
the total weight of the Wronskian.
```

Similarly, *Irreducibility* could begin:

```
The degree calculation does not show that the Haynes
hypersurface has only one component. We prove this by
studying the incidence variety of pencils and rank-two
quadrics.
```

These additions are small but would substantially improve the transitions between arguments.

## **7. Compliance with the mathematical paper style guide**

I reviewed the manuscript against the December 13, 2026 version of the guide.

Typesetting and document structure

90%

Background, notation and examples

90%

Readability and mathematical exposition

85%

Correctness and computational transparency

95%

Authorship and AI disclosure

100%

Qualitative compliance estimates based on source inspection; compiled page layout was not verified.

| Style-guide requirement                             | Assessment                            |
| --------------------------------------------------- | ------------------------------------- |
| 12-point Times, US Letter, one-inch margins         | Compliant                             |
| Default `newtxtext,newtxmath` packages              | Uses fallback `mathptmx`              |
| Numbered sections and subsections                   | Compliant                             |
| Indented subsection entries in contents             | Configured correctly in source        |
| Theorem and equation numbering within sections      | Compliant                             |
| Automated cross-references                          | Compliant                             |
| Abstract begins with AI disclosure                  | Compliant                             |
| Literature review                                   | Compliant                             |
| Background with examples                            | Compliant                             |
| Notation near beginning                             | Compliant                             |
| Strict prescribed order of background and notation  | Reversed                              |
| Orienting paragraph in every subsection             | Partially compliant                   |
| Display important mathematics                       | Minor revisions needed                |
| American English                                    | Minor revisions needed                |
| Summary of results and open problems                | Compliant                             |
| Glossary                                            | Minor mathematical corrections needed |
| Explicit result-status distinctions                 | Compliant                             |
| Exact computational verification                    | Compliant for principal certificate   |
| Detailed attribution of AI contributions            | Compliant                             |
| Warning against treating AI review as certification | Compliant                             |
| Compilation and absence of overfull boxes           | Not verified                          |

### **7.1. Additional style corrections**

The manuscript should use American spellings such as *inflection*, rather than *inflexion*, except when reproducing historical terminology or quotations.

The acknowledgments begin by saying that the paper was written by three AI systems, but subsequently explain that Gemini served as a referee rather than an author. I suggest:

> This paper was written by Claude and ChatGPT, with mathematical contributions and referee assistance from Gemini, at the request and under the editorial direction of David Joyner.

The notation section could remain where it is for pedagogical reasons, but its position before the background technically differs from the prescribed order. I would explicitly authorize that minor deviation rather than move a useful notation table merely for formal compliance.

I also recommend retaining `amsart`, in accordance with the guide's default document-class rule. Use `newtxtext,newtxmath` unless the fallback to `mathptmx` is necessitated by package availability.

### **7.2. Limitations of this review**

For transparency, the following checks remain outstanding:

- I did not compile the LaTeX manuscript or inspect the rendered PDF for overfull boxes, visual density or contents-page formatting.
- I independently reproduced the principal exact certificate and several worked examples, but did not execute every auxiliary script in the repository.
- I did not independently read every historical source cited in the literature review, or the separate revision log.
- I independently checked the Chern-class arithmetic in the Harris–Tu argument, but did not verify the precise statement and page number of the original degeneracy-locus formula.
- I have not established historical priority for the proposed additional theorems.

No repository files have been modified.

## **8. Recommended changes for Draft 5**

### **Draft 5 revision checklist**

0 of 9

Prove the converse in the quadratic covariant lemma.

Prove that the eight special points form a reduced complete intersection of three quadrics.

Show that the net consists of all quadrics through the eight points.

Prove that a general Haynes pencil has exactly two reconstructed nets.

Prove generic projective inequivalence of the two systems.

Revise the summary, abstract and open problems to reflect these results.

Correct the self-association and Veronese glossary entries.

Add TikZ diagrams and a dedicated readability pass.

Check remaining citations, compile the PDF and update the revision log.

&#x20;Copy revision checklist

## **9. Final recommendation**

**Accept subject to minor revisions, with a recommendation to incorporate the additional mathematical results.**

I regard the four strongest contributions of the existing manuscript as:

1. The affirmative answer, with converse, to Haynes's 1943 question.
2. The quadratic residue identity and complementary-system theorem.
3. The explicit degree-15 determinantal combinant.
4. The geometric irreducibility of the Haynes hypersurface.

The complete-intersection theorem proved in this report would constitute a fifth substantial contribution. The generic uniqueness and inequivalence results would further sharpen the classification.

What I particularly like about the complete-intersection result is that it requires only elementary invariant theory and Bézout's theorem. It resolves an open problem in the current manuscript without additional computational machinery.

I would not substantially reorganize or rewrite Draft 4. Its mathematical architecture is sound. Draft 5 should concentrate on incorporating these new results, correcting the relatively few local inaccuracies, and making the geometry more accessible to readers unfamiliar with classical invariant theory.