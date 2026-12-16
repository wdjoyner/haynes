"""Exact certificate for Theorem 8.2 (the hypersurface of Haynes pencils of binary quintics has degree 15).

Line of pencils:  Pi(s) = < f0, f1 + s f2 >.  Everything below is exact arithmetic over Q or Q[s].
Requires sympy >= 1.13.  Run:  python3 certificate_degree15.py
"""
from sympy import (symbols, Rational, binomial, Matrix, Poly, QQ, ZZ, expand, diff, gcd, factor_list,
                   resultant, discriminant, rem, zeros, eye)
from sympy.polys.matrices import DomainMatrix
import itertools, os, sys

x, y, s, a, b, c = symbols('x y s a b c')
n = 5
F0 = [0, 3, 1, 3, 3, 0]; F1 = [0, 1, 3, 1, -2, -2]; F2 = [3, 1, 0, 2, 1, 3]      # highest degree first
here = os.path.dirname(os.path.abspath(__file__))
Gc = [int(t) for t in open(os.path.join(here, 'degree15_polynomial.txt')).read().split('\n') if t and t[0] != '#']
G = Poly(sum(cf * s**i for i, cf in enumerate(Gc)), s, domain=QQ)                  # constant term first in the file

def form(cs): return sum(cf * x**(n - i) * y**i for i, cf in enumerate(cs))
def transv(f, g, k):
    return expand(sum((-1)**i * binomial(k, i) * diff(f, x, k - i, y, i) * diff(g, x, i, y, k - i) for i in range(k + 1)))

# --- 1. the three quadrics: coefficients of the quadratic covariant (g,g)_4 -------------------------------------
gs = symbols('g0:6'); g = form(gs)
cov = Poly(transv(g, g, 4), x, y)
Q = []
for mon in (x**2, x*y, y**2):
    qf = Poly(cov.coeff_monomial(mon), *gs)
    Q.append(Matrix(6, 6, lambda i, j: qf.coeff_monomial(gs[i]*gs[j]) / (1 if i == j else 2)))
print("1. ranks on S^5 of the quadrics [x^2], [xy], [y^2] of (g,g)_4 :", [q.rank() for q in Q])
assert [q.rank() for q in Q] == [5, 6, 5]

# --- 2. apolarity pairing as a linear form:  <f, g> = sum (-1)^i f_i g_{5-i} / binom(5,i) -----------------------
def lam(cs): return [(-1)**(n - j) * Rational(cs[n - j], binomial(n, j)) for j in range(n + 1)]
L0 = lam(F0); L1 = lam(F1); L2 = lam(F2)
Ls = [[sp for sp in L0], [L1[j] + s * L2[j] for j in range(6)]]
def minor(i, j): return expand(Ls[0][i]*Ls[1][j] - Ls[0][j]*Ls[1][i])

def chart(i0, i1):
    """basis of Pi(s)^perp valid where m_{i0 i1}(s) != 0; returns (m, 10x10 matrix over Q[s] of the cubic minors)."""
    m = minor(i0, i1); rows = []
    for k in range(6):
        if k in (i0, i1): continue
        v = [0]*6; v[i0] = minor(i1, k); v[i1] = -minor(i0, k); v[k] = m; rows.append(v)
    B = Matrix(rows)
    assert all(expand(sum(Ls[r][j]*B[i, j] for j in range(6))) == 0 for r in range(2) for i in range(4))
    M = (a * B*Q[0]*B.T + b * B*Q[1]*B.T + c * B*Q[2]*B.T).applyfunc(expand)
    mons = [a**i*b**j*c**(3 - i - j) for i in range(4) for j in range(4 - i)]
    C = []
    trip = list(itertools.combinations(range(4), 3))
    for p, I in enumerate(trip):
        for J in trip[p:]:
            d = Poly(expand(M.extract(list(I), list(J)).det(method='berkowitz')), a, b, c)
            C.append([d.coeff_monomial(mm) for mm in mons])
    return Poly(m, s, domain=QQ), DomainMatrix([[QQ[s].from_sympy(e) for e in r] for r in C], (10, 10), QQ[s]), mons

def P(e): return Poly(QQ[s].to_sympy(e), s, domain=QQ)

import time; T0 = time.time()
results = []
for (i0, i1) in ((0, 1), (4, 5)):
    m, C, mons = chart(i0, i1)
    adj, det = C.adj_det()
    D = P(det)
    assert D.degree() > 0
    q, r = D.div(G); assert r.is_zero, "G does not divide det"
    k = 0
    while True:
        q2, r2 = q.div(m)
        if not r2.is_zero: break
        q = q2; k += 1
    print("2. chart m_%d%d = %s : det C(s) has degree %d = const * G(s) * m^%d * (cofactor of degree %d)" %
          (i0, i1, m.as_expr(), D.degree(), k, q.degree()))
    results.append((m, C, adj, D, q, mons))
    # cofactor of positive degree would mean further values of s to examine

# --- 3. at the roots of G: a point of the net where the quadric has rank <= 2 ------------------------------------
m, C, adj, D, q, mons = results[0]
ok = False
for col in range(10):
    nvec = [P(adj.rep.getitem(i, col)).rem(G) for i in range(10)]
    if any(not v.is_zero for v in nvec): ok = True; break
assert ok, "adjugate vanishes mod G"
# C * n = 0 mod G
Cs = [[P(C.rep.getitem(i, j)) for j in range(10)] for i in range(10)]
assert all(sum((Cs[i][j]*nvec[j] for j in range(10)), Poly(0, s, domain=QQ)).rem(G).is_zero for i in range(10))
# Veronese conditions: n_alpha n_beta = n_gamma n_delta whenever alpha+beta = gamma+delta
expo = [Poly(mm, a, b, c).monoms()[0] for mm in mons]
bad = 0
for i in range(10):
    for j in range(i, 10):
        for k2 in range(10):
            for l in range(k2, 10):
                if (i, j) < (k2, l) and tuple(u+v for u, v in zip(expo[i], expo[j])) == tuple(u+v for u, v in zip(expo[k2], expo[l])):
                    if not (nvec[i]*nvec[j] - nvec[k2]*nvec[l]).rem(G).is_zero: bad += 1
print("3. mod G: adjugate column nonzero (so rank C = 9 at every root of G), C n = 0, Veronese relations violated:", bad)
assert bad == 0
fl = factor_list(G.as_expr()); print("   G irreducible over Q:", len(fl[1]) == 1 and fl[1][0][1] == 1, " degree", G.degree())
assert len(fl[1]) == 1 and fl[1][0][1] == 1 and G.degree() == 15
assert gcd(G, m).degree() <= 0                       # the chart is valid at the roots of G

# --- 4. the pencils at the roots of G satisfy (H1) and (H2) ------------------------------------------------------
def sylv(A_, B_):
    da, db = len(A_) - 1, len(B_) - 1; S_ = zeros(da + db, da + db)
    for i in range(db):
        for j, v in enumerate(A_): S_[i, i + j] = v
    for i in range(da):
        for j, v in enumerate(B_): S_[db + i, i + j] = v
    return S_
Q2c = [F1[i] + s*F2[i] for i in range(6)]
def ddet(M_): return P(DomainMatrix([[QQ[s].from_sympy(expand(e)) for e in M_.row(i)] for i in range(M_.rows)], M_.shape, QQ[s]).det())
Res = ddet(sylv(F0, Q2c))
def pmul(A_, B_):
    r = [0]*(len(A_) + len(B_) - 1)
    for i, u in enumerate(A_):
        for j, v in enumerate(B_): r[i + j] += u*v
    return [expand(t) for t in r]
# Jacobian as a binary form of degree 8:  J = (f_x g_y - f_y g_x)/5 ; coefficients highest first
def dx(A_): d = len(A_) - 1; return [A_[i]*(d - i) for i in range(d)]
def dy(A_): d = len(A_) - 1; return [A_[i]*i for i in range(1, d + 1)]
J = [expand(u - v) for u, v in zip(pmul(dx(F0), dy(Q2c)), pmul(dy(F0), dx(Q2c)))]
DiscJ = ddet(sylv(dx(J), dy(J)))                                   # vanishes iff J has a repeated root in P^1
print("4. deg Res(f0, f1+s f2) =", Res.degree(), ", deg Disc(J) =", DiscJ.degree(),
      "; gcd with G trivial:", gcd(G, Res).degree() <= 0, gcd(G, DiscJ).degree() <= 0)
assert gcd(G, Res).degree() <= 0 and gcd(G, DiscJ).degree() <= 0 and not Res.is_zero and not DiscJ.is_zero

# --- 5. finiteness of the degeneracy locus on the whole line -----------------------------------------------------
# finite s:  nonempty fiber forces det C(s) = 0 in every valid chart.
(m1, _, _, D1, q1, _), (m2, _, _, D2, q2, _) = results
common = gcd(D1, D2)
qq, rr = common.div(G); assert rr.is_zero
print("5. gcd of the two chart determinants = const * G * (degree %d)" % qq.degree())
assert gcd(m1, m2).degree() <= 0
assert qq.degree() == 0, "there are further values of s with possibly nonempty fiber"
# s = infinity: the pencil <f0, f2>
Ls = [L0, L2]
mm = Ls[0][0]*Ls[1][1] - Ls[0][1]*Ls[1][0]
i0, i1 = (0, 1) if mm != 0 else (4, 5)
m, Cinf, _ = chart(i0, i1)
print("   s = infinity: chart minor =", m.as_expr(), ", det C nonzero:", not P(Cinf.det()).is_zero)
assert not m.is_zero and not P(Cinf.det()).is_zero
print("ALL CHECKS PASSED")
