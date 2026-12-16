# Referee report on Draft 2 of *On a Question of Euphemia Lofton Haynes Concerning Pencils of Binary Quintics*

**ChatGPT · December 16, 2026 · Recommendation — accept after revisions**

I reviewed the submitted TeX source and independently reconstructed the degree calculation. I contributed to the earlier reconstruction and residue arguments, so this is a co-author's technical review. Historical priority and independent human review remain outstanding. Section numbers below refer to Draft 2.

## Principal findings

The stationary-point bound closes the gap between constructing an annihilator and recovering the required curve. The reconstruction and the forward implication together answer Haynes's question under (H1) and (H2). The revised residue argument establishes the complementary reconstruction. Distinguish different nets from inequivalent systems. Inequivalence is proved for the running example only.

The most useful new step is §7's translation of concurrency into a rank condition. The proof for quartics correctly uses the common radical. For quintics the quadratic covariant supplies three independent quadrics. The restriction to a plane through a dependent quadruple forces a reducible member. The entire case of collinear quadruples can be deleted. Four collinear points and any fifth would lie in a plane, contradicting the weight bound.

## Exact check of §8

I constructed a separate SymPy calculation from the three displayed quintics. In ascending affine powers let B pair a form with each of the three quintics. A fixed basis of its kernel and a linear lift of (0,−s,1) give a frame valid at every finite s. This avoids the two exceptional charts in Draft 2.

| Check | Result |
| --- | --- |
| Primitive determinant | Degree 15, irreducible over the rationals |
| Leading and constant coefficients | 52773974870130771555960576 and −4010875561277652992 |
| Kernel at each conjugate root | Dimension one, satisfying the cubic Veronese relations |
| Homogeneous resultant and Jacobian discriminant | Degrees 5 and 14, each coprime to the determinant |
| Moving frame at infinity | Invertible coefficient matrix by the leading coefficient |

The independent implementation accompanies the revision in [verify_draft3.py](verify_draft3.py). Run `python verify_draft3.py` with SymPy installed and assertions enabled. These checks concern the degree certificate, the three ranks and the exceptional example. They do not constitute a complete audit of the older scripts.

## Three proposed additions

### Direct determinant proof

Use the ten coefficients of each upper triangular adjugate entry as a row of C. For a frame change P the adjugate transforms by congruence with the inverse and a scalar factor equal to the determinant of P squared. On the ten-dimensional symmetric square the scalar contributes exponent 20 and the congruence contributes −5. Thus the determinant is a section of the fifteenth Plücker power. Its divisor contains the reduced Haynes locus. The certificate gives 15 distinct intersections and a point off the divisor, forcing equality with multiplicity one. Keep Harris–Tu as a second check. Singularity of C alone does not guarantee a Veronese kernel vector for an arbitrary matrix. The divisor argument is essential.

### Geometric irreducibility

For a nonsquare parameter the ambient quadratic form is nondegenerate. The annihilator four-space has restricted rank at most two exactly when its orthogonal two-space is totally isotropic. The latter spaces form an irreducible fivefold. One can prove this by first choosing an isotropic line, then another in its orthogonal quotient, and finally forgetting the first line. Nonsquares form a single orbit, so this part of the incidence variety is irreducible of dimension seven.

For a square parameter the four-space must contain the radical. Otherwise it projects to a hyperplane of a nondegenerate five-space and has rank at least three. After dividing by the radical, the three-space must have degenerate restriction. This cuts a proper closed subset of the six-dimensional Grassmannian. Including the conic of parameters gives dimension at most six. Purity excludes a further hypersurface component. Irreducibility of the specialized rational polynomial alone would not suffice.

### Exceptional stationary point

Take the quartic parametrized by (1+t³, t²+t³, t⁴). Its reduced tangent coordinates are (t⁵+2t⁴, −t⁵−4t², −t³+3t+2), of orders 4, 2 and 0 at zero. With the line whose three coefficients equal one, the affine Jacobian is

$$
-2t(t^3-6t-8)(t^4+2t^3+t^2+1).
$$

It is square-free of degree eight. The pencil is base-point-free and infinity is unramified. This settles existence in Open Problem 3. A classification of all such quartics is a separate question.

## Readability and smaller corrections

- In §4.3 derive the apolar vanishing sequence from the duality formula. This excludes base points and the double cover of a conic, and justifies counting contacts branch by branch.
- In §6 say “at most a double pole” since the leading coefficient can vanish.
- In the abstract say the eight dual points lie on every quadric. Identifying the full base scheme requires another argument.
- Distinguish the homogeneous bracket from the affine Wronskian, which differ by a scalar. Define degree as the divisor coefficient measured on a Plücker line.
- Move notation to the Introduction. Add a diagram of the reconstruction, a small adjugate example, and glossary entries for the new linear algebra and geometry.
- Retain the historical caveat about Marletta and Berzolari. Update the authorship note to distinguish the original proofs, the co-author review and the new contributions.

The determinant gives an explicit equation. Writing it in Meulien's generators and proving the proposed formula in higher degrees remain substantial open questions.
