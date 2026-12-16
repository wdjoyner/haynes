David, this is a substantial advance over the student guide. **I independently reproduced the degree-15 computation using exact arithmetic, and I believe the principal theorem is correct.**

I also found what appear to be solutions to two of the paper's open problems and a considerably shorter proof of the degree bound.

# Referee report — Draft 2

**Recommendation: Accept after revisions.**

The paper has developed into a worthwhile research contribution in classical invariant theory and algebraic geometry. The combination of historical reconstruction, elementary apolarity, and modern algebraic geometry works particularly well.

My assessment is based on the attached LaTeX source and independent computations. I have not independently established historical priority or checked every original reference.

## 1. Assessment of the principal results

| Result | Assessment |
|---|---|
| Section 4 — Apolar duality | Correct |
| Section 5 — Weight bound | Correct |
| Section 5 — Reconstruction theorem | Correct |
| Answer to Haynes's question | Correct under (H1) and (H2) |
| Section 6 — Residue identity | Correct |
| Complementary reconstruction | Correct |
| Inequivalence of the example systems | Convincing |
| Section 7 — Quartic criterion | Correct |
| Section 7 — Quintic rank-two criterion | Correct, with an opportunity to simplify |
| Section 8 — Degree 15 | Independently confirmed |
| General degree conjecture | Interesting, remains open |

The most significant development since the previous draft is the introduction of the net of quadrics associated with the fourth transvectant of a binary quintic. This provides precisely the connection between Haynes's geometric question and the degree computation that was previously missing.

## 2. Independent verification of the degree-15 theorem

I wrote a separate SymPy computation using the three forms specified in Section 8.4.

I chose a different polynomial basis for the apolar system, constructed the symmetric matrix of the restricted quadratic covariant, computed its ten distinct cofactors, and formed the resulting \(10\times10\) coefficient matrix.

The results were:

| Test | Independent result |
|---|---|
| Degree of the determinant after normalization | 15 |
| Irreducible over \(\mathbb Q\) | Yes |
| Kernel dimension at each root | 1 |
| Kernel satisfies the cubic Veronese relations | Yes |
| Resultant degree | 5 |
| Jacobian discriminant degree | 14 |
| Both relatively prime to the degree-15 polynomial | Yes |

My independently obtained primitive polynomial begins

\[
\begin{aligned}
G(s)={}&52773974870130771555960576s^{15}\\
&-300120821567931006717739776s^{14}\\
&+777852123232653960490286592s^{13}\\
&-\cdots
\end{aligned}
\]

and has constant coefficient

\[
-4010875561277652992.
\]

I did not use Fable's certificate script or polynomial file in deriving these results.

**I am satisfied that the computational evidence supports the theorem.**

## 3. A shorter proof of the degree-15 upper bound

This is my most important suggestion for the paper.

I believe Section 8 already contains the ingredients for proving the upper bound without invoking the Harris–Tu formula.

Let

\[
E_\Pi=\Pi^\perp
\]

be the rank-four vector bundle on the Grassmannian, and let \(M(w)\) be the symmetric matrix of the restricted quadratic form.

Its adjugate is a symmetric matrix whose entries are cubic forms in the three coordinates of \(w\).

The ten distinct entries therefore determine the same \(10\times10\) coefficient matrix \(C\) used in the certificate.

Under a change of basis \(B\) of \(E_\Pi\),

\[
M\longmapsto B^{\mathsf T}MB.
\]

Consequently,

\[
\operatorname{adj}(B^{\mathsf T}MB)
=(\det B)^2B^{-1}
\operatorname{adj}(M)B^{-\mathsf T}.
\]

The determinant of the induced transformation on the ten-dimensional space of symmetric matrices is

\[
(\det B)^{20}(\det B)^{-5}
=(\det B)^{15}.
\]

Thus

\[
\boxed{\det C\in
H^0\left(\operatorname{Gr}(2,S^5),\mathcal O(15)\right).}
\]

Whenever the net contains a rank-two quadric, all its cofactors vanish at the corresponding \(w\). Hence

\[
\mathcal H_5\subseteq V(\det C).
\]

The exact computation proves that this determinant is nonzero and that the hypersurface has degree at least 15. The determinant supplies the matching upper bound.

Therefore

\[
\boxed{\deg\mathcal H_5=15.}
\]

This argument has three advantages:

- It considerably shortens the proof.
- It removes the dependence on a sophisticated degeneracy-locus formula.
- It produces an explicit determinantal representation of the combinant Haynes sought.

I would retain the Harris–Tu calculation as an independent geometric verification, perhaps in an appendix.

## 4. A possible solution to Open Problem 2 — irreducibility

I believe the irreducibility question can also be settled using the incidence variety \(D\) introduced in Section 8.

Fix a nonsquare quadratic \(w\). By the lemma in Section 7, \(q_w\) is nondegenerate on the six-dimensional space \(S^5\).

Write \(E=\Pi^\perp\). Then

\[
\operatorname{rank}(q_w|_E)\le2
\]

is equivalent to

\[
\dim(E\cap E^{\perp_{q_w}})\ge2.
\]

Since \(E^{\perp_{q_w}}\) has dimension two, this is precisely

\[
E^{\perp_{q_w}}\subseteq E.
\]

Thus the fiber over \(w\) is the orthogonal Grassmannian

\[
\operatorname{OGr}(2,6).
\]

This is irreducible of dimension five. The nonsquare quadratics form an irreducible two-dimensional homogeneous space. Consequently, the corresponding open part of \(D\) is irreducible of dimension seven.

For square \(w\), the form has rank five. A four-dimensional subspace on which its restriction has rank at most two must contain its one-dimensional radical. Passing to the five-dimensional nondegenerate quotient leaves a three-dimensional subspace with degenerate restriction.

That locus has dimension five. Since the square quadratics form a conic, the exceptional part of \(D\) has dimension at most six.

It therefore cannot contribute another seven-dimensional component to the hypersurface.

Together with the paper's purity argument, this gives

\[
\boxed{\mathcal H_5\text{ is geometrically irreducible}.}
\]

I recommend developing this into a formal proposition and checking it independently before removing the open problem.

## 5. A solution to Open Problem 3 — the exceptional vanishing sequence

The paper asks whether the exceptional sequence

\[
(0,2,4)
\]

actually occurs.

**I found an explicit example.**

Consider the rational quartic

\[
v(\lambda)=
\left(
1+\lambda^3,\;
\lambda^2+\lambda^3,\;
\lambda^4
\right).
\]

Its reduced tangent parametrization is

\[
u(\lambda)=
\left(
\lambda^5+2\lambda^4,\;
-\lambda^5-4\lambda^2,\;
-\lambda^3+3\lambda+2
\right).
\]

Direct calculation gives

\[
u\times u'
=-2\lambda(\lambda^3-6\lambda-8)v.
\]

At \(\lambda=0\), the three components of \(u\), suitably ordered, have vanishing orders

\[
0,\quad2,\quad4.
\]

Take the line

\[
L:x_1+x_2+x_3=0.
\]

The pencil is generated by

\[
Q_1=u_1-u_3,\qquad Q_2=u_2-u_3.
\]

Its affine Jacobian is

\[
\boxed{
J=-2\lambda(\lambda^3-6\lambda-8)
(\lambda^4+2\lambda^3+\lambda^2+1).
}
\]

I verified exactly that

\[
\gcd(Q_1,Q_2)=1,
\qquad
\gcd(J,J')=1.
\]

The degrees also exclude a base point or Jacobian root at infinity.

Thus both (H1) and (H2) hold.

This gives an affirmative answer to the existence portion of Open Problem 3. It also supplies an excellent worked example illustrating why the qualification in the remark following the reconstruction theorem matters.

## 6. Mathematical corrections and clarifications

### A. Section 4.3 — The geometric dictionary

The assertion that a base-point-free apolar system defines a curve of degree \(\nu\) requires justification that the parametrization is generically one-to-one.

For quintics this follows immediately from primality of five and nondegeneracy. For quartics, exclude the double cover of a conic.

Also explain why (H2) ensures that the apolar system has no base point. A base point would imply that the original pencil contains a pure power, producing a multiple Jacobian root.

These observations should precede the geometric interpretation of the special forms.

### B. Section 6.1 — Residues

The earlier problem with the residue proof has been repaired correctly.

One minor wording change remains. Replace

> There is a double pole and no residue.

with

> There is at most a double pole, and its residue is zero.

The leading coefficient can vanish.

### C. Section 7.2 — Collinear quadruples

The lengthy treatment of two collinear quadruples appears unnecessary.

If four special points were collinear, adjoining any fifth special point would produce a plane containing at least five special points.

This contradicts the weight bound.

Consequently, every dependent quadruple spans a unique plane. The proof can be shortened considerably.

### D. Abstract — Base locus

The statement that the eight planes are *the base points* of the net of quadrics deserves a separate proof.

The displayed theorem establishes that all eight corresponding dual points belong to every quadric of the net. Identifying the entire scheme-theoretic base locus requires additional justification.

Until that is supplied, I would write:

> We construct a net of quadrics passing through the eight corresponding points of the dual projective space.

### E. Degree terminology

The paper uses degree to mean the coefficient of the Plücker hyperplane class.

This convention is explicitly defined, but readers may confuse it with the ordinary projective degree of the embedded hypersurface. I recommend consistently writing **Plücker divisor degree** when ambiguity is possible.

### F. Acknowledgments

The statements that ChatGPT has not read Draft 2 and that Sections 7 and 8 have not received a second reading can now be updated.

## 7. Readability

The paper is already substantially better organized than many research papers dealing with classical invariant theory.

Its strongest features are:

- The historical motivation.
- The explicit separation of hypotheses and conclusions.
- The running numerical example.
- The distinction between proved results and open problems.
- The glossary.
- The effort to make computational claims reproducible.

I would nevertheless recommend four improvements.

**First**, move Section 3, Notation, into the Introduction as a numbered subsection, consistent with your mathematics style guide.

**Second**, add a diagram summarizing the central construction:

```mermaid
flowchart TD
    A["Pencil of binary quintics"] --> B["Eight Jacobian roots"]
    A --> C["Four-dimensional apolar system"]
    B --> D["Eight special apolar forms"]
    C --> D
    D --> E["Four dependent forms"]
    E --> F["Reconstructed quartic and line"]
    E --> G["Complementary four forms"]
    G --> H["Second quartic and line"]
    D --> I["Net of quadrics"]
    I --> J["Rank-two quadric criterion"]
    J --> K["Degree-15 combinant"]
```

**Third**, provide a small worked example of the adjugate coefficient matrix before introducing the full \(10\times10\) matrix.

**Fourth**, expand the glossary to include:

- Adjugate matrix
- Base locus
- Corank
- Degeneracy locus
- Divisor
- Geometric irreducibility
- Orthogonal Grassmannian
- Plücker line
- Radical of a quadratic form
- Veronese embedding
- Vanishing sequence
- Wronskian weight

## 8. Overall assessment

The paper now appears to accomplish considerably more than the original project anticipated.

Haynes conjectured the geometric condition in 1943. Draft 2 supplies its proof, its converse, a complementary reconstruction, a characterization through quadratic covariants, and a computer-assisted determination of the degree of the missing combinant.

With the additional arguments above, Draft 3 could potentially establish:

1. The degree-15 theorem by a direct determinantal argument.
2. Geometric irreducibility of the hypersurface.
3. An explicit determinant representing the combinant.
4. The existence of the exceptional ramification case.

**I would pursue all four before submitting the paper for external human refereeing.** The remaining historical literature search is important, particularly before making claims of mathematical priority, but I now consider the degree-15 result substantially established.