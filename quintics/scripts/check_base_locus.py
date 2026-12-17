"""Checks for Lemma 6.4(i), Theorem 6.8, Corollary 6.9, Example 6.11 and Example 7.18 (Draft 5).

Exact arithmetic.  Requires sympy >= 1.13.   Run:  python3 check_base_locus.py
 1. Lemma 6.4(i), converse: a quintic with a0 = 1, a1 = 0 and kappa(g) = 0 is (x + r y)^4 (x - 4 r y).
 2. Running example: the three quadrics c0, c1, c2 on Pi^perp have exactly eight common zeros, all simple
    (Theorem 6.8), and the special form tau_p at a double element p is one of them.
 3. Running example: the matrix C of Definition 7.6 has rank 9 and its kernel is spanned by the cubic
    monomials of (a,b,c) = (5,3,1), the rank-two quadric of Example 6.7 (Example 7.18).
 4. The absolute invariant I^3 / (I^3 - 27 I_3^2) of the two quadruples J1, J2 (Example 7.18).
"""
from sympy import (symbols, binomial, Matrix, Poly, expand, diff, groebner, factor_list, gcd, Rational,
                   solve, resultant, discriminant, QQ, eye)

x, y, r = symbols('x y r')
n = 5

def transv(f, g, k):
    return expand(sum((-1)**i*binomial(k, i)*diff(f, x, k - i, y, i)*diff(g, x, i, y, k - i) for i in range(k + 1)))

def kappa(g):
    P = Poly(transv(g, g, 4), x, y)
    return [P.coeff_monomial(m) for m in (x**2, x*y, y**2)]

# ---- 1. the converse in Lemma 6.4(i) ---------------------------------------------------------------------------
a = symbols('a0:6')
g = sum(binomial(5, i)*a[i]*x**(5 - i)*y**i for i in range(6))
c = kappa(g)
want = [a[0]*a[4] - 4*a[1]*a[3] + 3*a[2]**2, a[0]*a[5] - 3*a[1]*a[4] + 2*a[2]*a[3], a[1]*a[5] - 4*a[2]*a[4] + 3*a[3]**2]
assert all(expand(ci - 28800*wi) == 0 for ci, wi in zip(c, want))
print("1. c0, c1, c2 = 28800 x the three quadrics of Lemma 6.4: True")
sub = {a[0]: 1, a[1]: 0, a[2]: -r**2, a[3]: -2*r**3, a[4]: -3*r**4, a[5]: -4*r**5}
assert expand(g.subs(sub) - (x + r*y)**4*(x - 4*r*y)) == 0
assert all(expand(w.subs(sub)) == 0 for w in want)
# with a0 = 1, a1 = 0 the equations force a4 = -3 a2^2, a5 = -2 a2 a3 and a3^2 = -4 a2^3
w1 = [w.subs({a[0]: 1, a[1]: 0}) for w in want]
assert expand(w1[2].subs({a[4]: -3*a[2]**2}) - 3*(a[3]**2 + 4*a[2]**3)) == 0
print("   a0 = 1, a1 = 0, kappa = 0  ==>  a3^2 = -4 a2^3 and g = (x + r y)^4 (x - 4 r y): True")

# ---- 2. the base locus in the running example -------------------------------------------------------------------
def hom(cs): return sum(cf*x**(len(cs) - 1 - i)*y**i for i, cf in enumerate(cs))
Q1 = hom([2, -6, 3, 9, -15, 5]); Q2 = hom([4, -20, 30, 0, -35, 25])
mons = [x**(n - i)*y**i for i in range(n + 1)]
M = Matrix([[transv(Q, m, n) for m in mons] for Q in (Q1, Q2)])
basis = [sum(v[i]*mons[i] for i in range(6)) for v in M.nullspace()]
t = symbols('t0:4')
gg = sum(ti*bi for ti, bi in zip(t, basis))
quads = [expand(q/28800) for q in kappa(gg)]
count = 0
for k in range(4):                                   # chart t_k = 1, t_j = 0 for j > k
    chart = {t[k]: 1}; chart.update({t[j]: 0 for j in range(k + 1, 4)})
    eqs = [expand(q.subs(chart)) for q in quads]
    vars_ = list(t[:k])
    if not vars_:
        count += all(e == 0 for e in eqs); continue
    G = groebner(eqs, *vars_, order='lex')
    if G.exprs == [1]: continue
    last = Poly(G.exprs[-1], vars_[-1])              # univariate in the last variable
    assert last.gens == (vars_[-1],) and gcd(last, last.diff()).degree() == 0
    # shape position: every other variable is a polynomial in the last one
    assert all(Poly(e, *vars_).degree(v) == 1 for e, v in zip(G.exprs[:-1], vars_[:-1])) and len(G.exprs) == len(vars_)
    count += last.degree()
    print("   chart t%d = 1: %d points, eliminant square-free of degree %d" % (k, last.degree(), last.degree()))
assert count == 8
print("2. the three quadrics on Pi^perp have exactly 8 common zeros, all simple: True")
# tau_p = (x - p y)^4 (x - m y) is apolar to Q1 and Q2 exactly at the double elements
p_, m_ = symbols('p m'); cand = expand((x - p_*y)**4*(x - m_*y))
msol = solve(transv(Q1, cand, n), m_)[0]
num = Poly(expand((transv(Q2, cand, n).subs(m_, msol)).together().as_numer_denom()[0]), p_)
J1 = 4*p_**4 - 10*p_**3 - 5*p_ + 20; J2 = 2*p_**4 - 7*p_**3 + 11*p_**2 - 10*p_ + 5
assert num.rem(Poly(J1*J2, p_)).is_zero and num.degree() == 8
print("   (x - p y)^4 (x - m y) lies in Pi^perp exactly when J1(p) J2(p) = 0: True")

# ---- 3. the matrix C in the running example ----------------------------------------------------------------------
A_, B_, C_ = symbols('a b c')
Mq = [Matrix(4, 4, lambda i, j: Poly(q, *t).coeff_monomial(t[i]*t[j])/(1 if i == j else 2)) for q in quads]
Mabc = (A_*Mq[0] + B_*Mq[1] + C_*Mq[2])
adj = Mabc.adjugate().applyfunc(expand)
cub = [A_**i*B_**j*C_**(3 - i - j) for i in range(4) for j in range(4 - i)]
Cmat = Matrix([[Poly(adj[i, j], A_, B_, C_).coeff_monomial(mm) for mm in cub] for i in range(4) for j in range(i, 4)])
ker = Cmat.nullspace()
assert Cmat.rank() == 9 and len(ker) == 1
mv = Matrix([mm.subs({A_: 5, B_: 3, C_: 1}) for mm in cub])
assert Cmat*mv == Matrix([0]*10)
assert Mabc.subs({A_: 5, B_: 3, C_: 1}).rank() == 2
print("3. running example: rank C = 9, kernel spanned by m(5,3,1), and 5c0+3c1+c2 has rank 2 on Pi^perp: True")

# ---- 4. absolute invariants --------------------------------------------------------------------------------------
def jinv(F):
    P = Poly(F, p_); b0, b1, b2, b3, b4 = [Rational(P.coeff_monomial(p_**k)) for k in (4, 3, 2, 1, 0)]
    b1 /= 4; b2 /= 6; b3 /= 4
    I = b0*b4 - 4*b1*b3 + 3*b2**2
    I3 = b0*b2*b4 + 2*b1*b2*b3 - b0*b3**2 - b1**2*b4 - b2**3
    assert I**3 - 27*I3**2 != 0
    return I**3/(I**3 - 27*I3**2), I**3/I3**2
j1, j2 = jinv(J1), jinv(J2)
print("4. I^3/(I^3 - 27 I3^2) for J1, J2:", j1[0], ",", j2[0], "  (I^3/I3^2:", j1[1], ",", j2[1], ")")
assert j1[0] != j2[0]
print("ALL CHECKS PASSED")
