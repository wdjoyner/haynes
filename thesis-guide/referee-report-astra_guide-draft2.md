# Referee report on *Two Ways to Count*, Part I, Draft 2

**December 16, 2026 · ChatGPT · Prepared for David Joyner**

**Recommendation — revise before circulation as a mathematical reference.** Keep the structure and most of the exposition. The substantial revisions belong in §§6–8 and 11–12. The most promising research contribution is the reconstruction of the curve from the pencil, especially the complementary reconstruction. The degree 15 remains conjectural.

I compared the supplied Draft 2 with Joyner’s transcription of Haynes and Fable’s December report. That report critiques an earlier July guide. Draft 2 already incorporates most of its corrections. I checked selected formulas and arguments independently, including the running Jacobians and the quintic incidence calculation below. I did not audit every coefficient, inspect the original plates, reproduce the degree experiment, or verify Rowe’s original text. References to lines below refer to Draft 2’s TeX source.

## 1. A stronger answer to Haynes’s question

Haynes explicitly suggests four concurrent hyper-osculating planes in the last paragraph of §8. Credit her with that conjecture. Fable’s contribution is the apolar criterion and the proposed converse. The forward implication is convincing. The reverse implication at lines 1992–2002 presently constructs a vector space. The reader still needs to see why it produces the right curve.

Here is a proof I suggest adding. Work over the complex numbers with a base-point-free quintic pencil having eight simple Jacobian roots. Assume the apolar curve is an ordinary space quintic for the geometric language. The linear dependence formulation works directly with the forms.

1. Suppose four special forms are dependent. Take a three-dimensional subspace of the four-dimensional apolar space containing them. Its annihilator is a net with basis $u=(Q_1,Q_2,H)$. It has no base point because the pencil has none.
2. The map given by $u$ is birational onto a plane quintic. The degree of the map times the degree of the image is five, and linear independence excludes a line.
3. At each selected parameter the value and derivative of $u$ are proportional by §11. Thus all three entries of $u\\times u'$ vanish there. One entry is $J$, so every common zero is simple.
4. There cannot be a fifth common zero. The determinant $W=\\det(u,u',u'')$ is a nonzero binary form of degree $3(5-2)=9$. At each common zero, both $W$ and $W'=\\det(u,u',u''')$ vanish. Five such points would require degree at least ten. This argument works at infinity in a local coordinate. For an elementary degree check, choose a basis of distinct polynomial degrees. Their sum is at most $5+4+3$, and differentiating removes three. Homogenize to degree nine.
5. Cancel the four common factors of the degree-eight cross product. The resulting parametrization of the dual has degree four. Biduality gives a rational quartic of class five. In elementary terms, if $v$ is the reduced cross product, then $v\\cdot u=v\\cdot u'=0$ implies $v'\\cdot u=0$, so $v\\times v'$ recovers $u$ projectively. In particular $v$ is generically one-to-one. The first two coordinates of $u$ recover the original pencil by taking $L:x_3=0$ in the primal plane. The third component of $v$ is $J$ divided by the selected factors, so the other four roots are precisely the intersections with $L$.

This proves the order and class assertion. State the ordinary singularity assumptions separately if the conclusion requires precisely two ordinary nodes and an ordinary cusp. The argument counts ramification on the parametrizing line. It does not classify every possible collision of image branches.

**Quartic analogue.** Three selected roots use all six units of the net Wronskian. Cancellation leaves degree three. A double cover of a conic would have only two ramification points, so the net is birational. The dual cubic has class four and hence is nodal. This supplies the reconstruction in §11 independently of the historical identification with Salmon’s $A$. For the Wronskian background see [Orbits of Linear Series on the Projective Line, §3](https://academic.oup.com/imrn/article/2024/17/12343/7725886).

## 2. The residue proof needs a local calculation

At lines 1904–1909 the claim that the differential has poles only at the Jacobian roots is false. Fable’s longer report correctly aims for zero **residue** at the other poles.

Choose infinity away from the critical points and a general denominator $P_1$ with simple zeros away from them and infinity. Write $G=g/P_1$, $H=h/P_1$, $\\varphi=P_2/P_1$. At a zero of $P_1$ use $z=1/\\varphi$ as local parameter. Then $G=a/z+b+O(z)$ and $H=c/z+d+O(z)$. Consequently

$$
\\frac{dG\\,dH}{d\\varphi}=(-ac/z^2+O(1))\\,dz.
$$

There can be a double pole but no residue. At a simple critical point use $\\varphi'=J/P_1^2$ and $G'(p)=-\\tau_p(g)/P_1(p)$ to obtain exactly the stated residue. The differential is regular at the chosen infinity.

Complete the linear algebra. Choose representatives $g_j$ of a basis modulo the pencil. Set $T_S=(\\tau_p(g_j))$ and $C_S=\\operatorname{diag}(1/J'(p))$ for $p$ in $S$. Then

$$
T_S^{\\mathsf T} C_S T_S=-T_{S^c}^{\\mathsf T} C_{S^c} T_{S^c}.
$$

Take determinants. Both diagonal matrices are invertible, so the two square evaluation matrices are singular together. The complementary sets give distinct nets by the Wronskian bound above. Projective inequivalence of the resulting systems is a further question. Haynes already records complementary concurrency for quartics in §7. The extension to quintics and the interpretation as a second system are especially interesting.

## 3. An exact replacement for the 42-digit test

For the example at lines 2006–2025 put $x=\\lambda$, $f=Q_1$, and let $A,B$ be the two displayed quartic factors in that order. I obtain $J=2AB$ exactly. For $D=A,B$ use the linear map

$$
h\\longmapsto (hf'-h'f)\\bmod D,\\qquad \\deg h\\le5.
$$

The evaluation matrix at the four roots differs from the coefficient matrix by invertible evaluation and scaling, since $D$ has distinct roots and $f$ is coprime to it. Both maps have rank three over the rationals. Besides the pencil their kernels contain respectively

$$
H_A=x^3-2x^2,\\qquad H_B=6x^3-24x^2+29x-15.
$$

Thus a student can construct the two nets without approximating any roots. For example, adjoining $H_A$ makes all three cross-product components divisible by $A$. The third component after division is $2B$.

I also checked the stronger claim that these are the only dependent quadruples. Modulo 439 the two sets of roots are

$$
\\{132,258,298,412\\},\\qquad \\{43,64,141,414\\}.
$$

All eight are distinct and $f$ is nonzero on them. With columns $1,x,x^2,x^3$, exactly the two displayed quadruples have zero determinant out of all 70. A zero determinant in characteristic zero would reduce to zero at a prime over 439 in the splitting field. The leading coefficients are units and the roots remain distinct, so every mixed quadruple is excluded. The two positive dependencies were checked over the rationals first. The following reproduces both tests in Python with SymPy.

```python
from itertools import combinations
from sympy import Matrix, Symbol, gcd, rem
x = Symbol("x")
f = 2*x**5-6*x**4+3*x**3+9*x**2-15*x+5
g = 4*x**5-20*x**4+30*x**3-35*x+25
A = 4*x**4-10*x**3-5*x+20
B = 2*x**4-7*x**3+11*x**2-10*x+5
assert (f*g.diff(x)-g*f.diff(x)-2*A*B).expand() == 0
def rowform(h):
    return h*f.diff(x)-h.diff(x)*f
roots = []
for D, H in [(A,x**3-2*x**2), (B,6*x**3-24*x**2+29*x-15)]:
    cols = [rem(rowform(x**j), D, x).expand() for j in range(6)]
    assert Matrix([[c.coeff(x,i) for c in cols] for i in range(4)]).rank() == 3
    assert gcd(D,f)==1 and rem(rowform(H),D,x)==0
    roots.append(tuple(i for i in range(439) if D.subs(x,i)%439==0))
points = roots[0]+roots[1]
assert len(set(points))==8 and all(f.subs(x,i)%439 for i in points)
rows = {i:[rowform(x**j).subs(x,i)%439 for j in range(4)] for i in points}
assert [s for s in combinations(points,4)
        if Matrix([rows[i] for i in s]).det()%439==0] == roots
```

## 4. The first three cases

**§6.** I agree with the corrected dual degree, the factor 54, and the additional cusp incidence. The two lines giving $t=\\pm1/72$ make an excellent counterexample. Keep them. At $k=0$ the cubic is a triple line. At $k=54$ the partner value equals itself, $I_3=0$ and $t=0$. The glove analogy needs this exception. At tangency distinguish the unreduced cubic pencil from the reduced pencil in §5. If $v_1=0$ the two chosen generators fail to be a basis, so use another coordinate chart.

**Completeness can be taught here.** See P. E. Newstead, [Invariants of pencils of binary cubics](https://doi.org/10.1017/S0305004100058102), Theorem 1, for the quotient and its exceptional fibre. For a short direct proof on the simple-root locus, put $m_{ij}=a_i b_j-a_j b_i$. The coefficients of $J$, in descending ordinary powers, are

$$
(-3m_{01},-6m_{02},-3m_{03}-9m_{12},-6m_{13},-3m_{23}),
\\qquad R_0=m_{03}-3m_{12}.
$$

These data recover all six minors and hence the pencil. Equal finite nonzero $t$ gives equivalent Jacobian root sets by §4. Align the roots and rescale the bases to make the Jacobians equal. The quadratic identity gives equal squares of $R_0$, and equal $t$ gives equal cubes. Hence $R_0$ agrees. At $t=0$ normalize the harmonic quartic to $x^4-1$. The substitution $x\\mapsto ix$ preserves that quartic, multiplies the Jacobian by $i$ including the chain rule, and multiplies $R_0$ by $i^3$. Renormalization flips the relative sign. At $R_0=0$ there is only one lift after aligning the Jacobians. This resolves the last open problem on the indicated locus.

**§7.** At lines 1383–1388 the sign statement fails even in the running example. $D_{12}/G=19/26>0$ but $t=-1387/17576<0$. Put $w=D_{12}/G$. Substitution gives $8t=w(4w^2-3)$ and $w^2=c^2/(c^2+3)$. This odd cubic explains the two choices without imposing an order on complex numbers. At $\\alpha=3$, replacing $\\lambda_0=1$ by either root of $543\\lambda_0^2-839\\lambda_0+543=0$ gives $w=-19/26$ and the opposite $t$ with the same $c^2$. This supplies an exact second-case counterexample. Also use $a<b<2a$ for two distinct dimple ends with positive parameters. At equality the roots merge. The example with $\\alpha=3$ uses a reflected convention relative to $\\alpha=-2b/a$. Explain the change $\\lambda\\mapsto-\\lambda$.

**§8.** Say explicitly that the listed $I_2,I_3$ use $J/2$ and $t$ uses the full $J$. There is a short general proof that the two ordinary bitangents yield distinct pencils. Let $D_1,D_2$ be the coprime quadratic contact factors. At the intersection of the two bitangents the common quintic is $D_1D_2h$ for a linear form $h$. If the reduced pencils coincided, that pencil would contain both $D_2h$ and $D_1h$. They are independent and have a common root, contradicting base-point-freeness. The two pencils therefore give opposite lifts of the same projective Jacobian. They are inequivalent when $t\\ne0$ under the simple-root assumptions. Distinguish this from the harmonic exception.

## 5. Other corrections and teaching priorities

- **§2, lines 241–281.** Five curves are listed. Proportional position and derivative detect ramification. An ordinary cusp needs local orders two and three. Explain the ordinary-singularity convention once. The origin of a dimpled limaçon is an isolated real double point with conjugate branches.
- **§§3–5.** Say “at least twice” and “counted with multiplicity.” Restrict the initial pencil proposition to a nontangent line before treating fixed factors. Explain that the dimension subtraction assumes independent conditions and finite generic stabilizer. Equal counts alone establish neither dominance nor uniqueness.
- **Table 1.** The nodal cubic has no bitangent, as §2 itself records. Mark its double-tangent columns inapplicable. For the tricuspidal quartic the unique bitangent leaves a degree-one pencil, outside the table’s intended nontrivial correspondences. Distinguish unavailable cases from formal negative counts.
- **§10.** A net has vector dimension three and projective dimension two. The displayed basis needs $a_2\\ne0$. The theorem $A=0$ survives at $P=O$, but then every member has $I_2=0$. For a concrete exception at $O$, choose $[1:-1:0]$ and $[0:-1:1]$ as generators. Require distinct roots when speaking of equianharmonic point sets.
- **§11, lines 1855–1867.** For a chosen subset spanning dimension $r$, the hyperplanes containing it form a projective space of dimension $\\nu-2-r$ when they exist. The asserted count needs independence and avoidance of further marked points. For instance, in the quartic concurrency example a line through two of the three collinear dual points necessarily contains the third. Replace “every pencil” with a qualified generic statement and justify genericity. A determinant for a chosen subset lives on the space with labelled roots. Descending to an equation on pencils takes another argument.
- **§12.** The missing line parameter is persuasive. Explain how scaling $q$ and varying $\\mu$ provide the two independent line ratios for a fixed curve. Give a reference or proof that the two quadratic combinants exhaust the possibilities. In Fable’s representation argument, the invariant relation count follows from $\\bigwedge^4 S^5\\simeq(\\bigwedge^2 S^5)^*$ for $\\mathrm{SL}_2$, hence exactly one invariant Plücker relation. Show independence of the two candidates separately.
- **Readability.** The contour analogy, the two explicit lines, and the perfect-square proof are outstanding. Keep the opening. The steepest jump is from §9 to §11. Before the abstract proof, draw a three-column table matching a Jacobian root, a special apolar form, and a tangent or plane. Work through one reconstruction using $H_A$ above. Add glossary entries for base point, general member, rank, annihilator, Wronskian, transvectant and multiplicity. Put the residue calculation and representation argument in optional boxes. Temper the abstract’s promise that every technical term is illustrated.

## 6. Research assessment

The decisive distinction is between a result absent from Haynes, an independent rediscovery, and a first result in the literature. The classification of cubic pencils has clear prior literature. The short proof for Salmon’s invariant is valuable exposition. The apolar reconstruction, complementary systems and degree question deserve a separate research note with a focused historical search. I have not established priority.

For degree 15, specify a general **Plücker line**, not an arbitrary one-parameter family. Publish the three input forms, the exact polynomial, and a verification script. Prove the proposed product cancels all poles and account for contributions at common roots, colliding critical points, and infinity. Then establish the generic multiplicity and the degree of the reduced divisor. An irreducible rational specialization alone cannot establish geometric irreducibility. The exact 70-subset check in this report concerns one pencil and does not prove the degree. Draft 2 is right to label the degree conjectural. Fable’s earlier report should withdraw its stronger conclusion until these steps are supplied.
