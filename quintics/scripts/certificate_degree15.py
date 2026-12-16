"""Exact certificate for Proposition 7.11 (the line l0) and the degree count of Section 7.

Line of pencils:  Pi(s) = < f0, f1 + s f2 >.   Exact arithmetic over Q and Q[s].   Requires sympy >= 1.13.
Frame of Pi(s)^perp (due to ChatGPT):  a fixed basis k1,k2,k3 of the forms apolar to f0,f1,f2, and the moving
vector e(s) = r3 - s r2, where <f_i, r_j> = delta_ij.   Run:  python3 certificate_degree15.py
"""
from sympy import symbols, Rational, binomial, Matrix, Poly, QQ, expand, diff, gcd, factor_list, zeros
from sympy.polys.matrices import DomainMatrix
import itertools, os

x, y, s, a, b, c = symbols('x y s a b c')
n = 5
F0 = [0, 3, 1, 3, 3, 0]; F1 = [0, 1, 3, 1, -2, -2]; F2 = [3, 1, 0, 2, 1, 3]      # coefficients, highest degree first
P = lambda e: Poly(QQ[s].to_sympy(e), s, domain=QQ)

# --- the three quadrics c0, c1, c2: coefficients of kappa(g) = (g,g)_4 ------------------------------------------
gs = symbols('g0:6'); g = sum(gs[i]*x**(n - i)*y**i for i in range(6))
kap = Poly(expand(sum((-1)**i*binomial(4, i)*diff(g, x, 4 - i, y, i)*diff(g, x, i, y, 4 - i) for i in range(5))), x, y)
Q = []
for mon in (x**2, x*y, y**2):
    qf = Poly(kap.coeff_monomial(mon), *gs)
    Q.append(Matrix(6, 6, lambda i, j: qf.coeff_monomial(gs[i]*gs[j])/(1 if i == j else 2)))
print("0. ranks of c0, c1, c2 on S^5:", [q.rank() for q in Q], "(Lemma 6.4; also proved by hand in the paper)")

# --- apolarity pairing with f as a row vector:  <f, g> = sum (-1)^i f_i g_{5-i} / binom(5,i) ---------------------
def lam(cs): return [(-1)**(n - j)*Rational(cs[n - j], binomial(n, j)) for j in range(n + 1)]
B = Matrix([lam(F0), lam(F1), lam(F2)]); assert B.rank() == 3
K = B.nullspace()                                  # k1, k2, k3
R = B.T*(B*B.T).inv()                              # columns r1, r2, r3 with B R = identity
assert B*R == Matrix.eye(3)

mons = [a**i*b**j*c**(3 - i - j) for i in range(4) for j in range(4 - i)]       # index = position; (i,j) -> a^i b^j c^(3-i-j)
idx = {(i, j): p for p, (i, j) in enumerate([(i, j) for i in range(4) for j in range(4 - i)])}
def Cmatrix(frame):
    """10 x 10 matrix of the upper triangular entries of adj M in the cubic monomials; frame = 4 rows."""
    M = (a*frame*Q[0]*frame.T + b*frame*Q[1]*frame.T + c*frame*Q[2]*frame.T).applyfunc(expand)
    adj = M.adjugate().applyfunc(expand)
    rows = []
    for i in range(4):
        for j in range(i, 4):
            pol = Poly(adj[i, j], a, b, c)
            rows.append([QQ[s].from_sympy(pol.coeff_monomial(m)) for m in mons])
    return DomainMatrix(rows, (10, 10), QQ[s])

frame = Matrix.hstack(*K, R[:, 2] - s*R[:, 1]).T
assert all(expand(v) == 0 for v in (Matrix([lam(F0)])*frame.T)) and all(expand(v) == 0 for v in ((Matrix([lam(F1)]) + s*Matrix([lam(F2)]))*frame.T))
C = Cmatrix(frame)
adjC, detC = C.adj_det(); D = P(detC)
rowdeg = [max(P(C.rep.getitem(i, j)).degree() for j in range(10)) for i in range(10)]
print("1. degrees in s of the ten rows of C:", rowdeg, " sum =", sum(max(d, 0) for d in rowdeg))
print("   deg det C(s) =", D.degree())
assert D.degree() == 15
cont, G = D.primitive(); G = Poly(G.as_expr(), s, domain=QQ)
if G.LC() < 0: G = -G
here = os.path.dirname(os.path.abspath(__file__))
stored = [int(t) for t in open(os.path.join(here, 'degree15_polynomial.txt')).read().split('\n') if t and t[0] != '#']
assert [int(v) for v in reversed(G.all_coeffs())] == stored
print("   G = primitive part of det C; leading coefficient", G.LC(), ", constant coefficient", G.all_coeffs()[-1])
print("   G equals the polynomial stored in degree15_polynomial.txt: True")
fl = factor_list(G.as_expr()); assert len(fl[1]) == 1 and fl[1][0][1] == 1
print("2. (C1) G is irreducible over Q, of degree", G.degree())

# --- (C2): the pencils at the roots of G satisfy (H1), (H2) ------------------------------------------------------
def sylv(A_, B_):
    da, db = len(A_) - 1, len(B_) - 1; S_ = zeros(da + db, da + db)
    for i in range(db):
        for j, v in enumerate(A_): S_[i, i + j] = v
    for i in range(da):
        for j, v in enumerate(B_): S_[db + i, i + j] = v
    return S_
ddet = lambda M_: P(DomainMatrix([[QQ[s].from_sympy(expand(e)) for e in M_.row(i)] for i in range(M_.rows)], M_.shape, QQ[s]).det())
def pmul(A_, B_):
    r = [0]*(len(A_) + len(B_) - 1)
    for i, u in enumerate(A_):
        for j, v in enumerate(B_): r[i + j] += u*v
    return [expand(t) for t in r]
dx = lambda A_: [A_[i]*(len(A_) - 1 - i) for i in range(len(A_) - 1)]
dy = lambda A_: [A_[i]*i for i in range(1, len(A_))]
Q2c = [F1[i] + s*F2[i] for i in range(6)]
Res = ddet(sylv(F0, Q2c))                                                        # resultant of the two binary quintics
J = [expand(u - v) for u, v in zip(pmul(dx(F0), dy(Q2c)), pmul(dy(F0), dx(Q2c)))]
Disc = ddet(sylv(dx(J), dy(J)))                                                  # zero iff the binary octavic J has a repeated root
assert not Res.is_zero and not Disc.is_zero and gcd(G, Res).degree() <= 0 and gcd(G, Disc).degree() <= 0
print("3. (C2) Res(f0, f1+s f2) has degree", Res.degree(), "and Disc(J) has degree", Disc.degree(), "; both are nonzero and prime to G")

# --- (C3), (C4) at the roots of G: the kernel of C is spanned by a vector of cubic monomials --------------------
for col in range(10):
    nv = [P(adjC.rep.getitem(i, col)).rem(G) for i in range(10)]
    if not nv[0].is_zero: break
assert not nv[0].is_zero
Cs = [[P(C.rep.getitem(i, j)) for j in range(10)] for i in range(10)]
assert all(sum((Cs[i][j]*nv[j] for j in range(10)), Poly(0, s, domain=QQ)).rem(G).is_zero for i in range(10))
A_, B_, C_ = nv[idx[(1, 0)]], nv[idx[(0, 1)]], nv[idx[(0, 0)]]                   # the point [a : b : c] = [n_{10} : n_{01} : n_{00}]
ok = all(((A_**i*B_**j*C_**(3 - i - j)) - nv[idx[(i, j)]]*C_**2).rem(G).is_zero for (i, j) in idx)
assert ok
print("4. (C3),(C4) mod G: column", col, "of adj C is nonzero with n_00 != 0, C n = 0, and")
print("   n_10^i n_01^j n_00^(3-i-j) = n_ij n_00^2 for all ten (i,j): True   (so rank C = 9 and n is a vector of cubic monomials)")

# --- (C4) at s = infinity: the pencil <f0, f2>, frame k1, k2, k3, r2 ---------------------------------------------
Cinf = Cmatrix(Matrix.hstack(*K, R[:, 1]).T); dinf = P(Cinf.det())
assert dinf.degree() == 0 and not dinf.is_zero
print("5. s = infinity: det C in the frame (k1,k2,k3,r2) is the nonzero number", dinf.LC(), "; -(leading coeff of det C(s)) =", -D.LC())
assert dinf.LC() == -D.LC()
print("ALL CHECKS PASSED")
