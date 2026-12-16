"""Exact checks for the quartic example of Section 7 (Haynes's fourth case, P0 = (2,3,7))."""
from sympy import *
x, y = symbols('x y'); n = 4
def hom(c): return sum(v*x**(n-i)*y**i for i, v in enumerate(c))
def tr(f, g, k): return expand(sum((-1)**i*binomial(k, i)*diff(f, x, k-i, y, i)*diff(g, x, i, y, k-i) for i in range(k+1)))
def pair(f, g): return expand(tr(f, g, 4)/factorial(4)**2)          # apolarity pairing, <x^4, y^4> = 1
Q1 = hom([0, 0, 1, -6, 3]); Q2 = hom([3, -6, -4, 0, 0])
J = factor(diff(Q1, x)*diff(Q2, y) - diff(Q1, y)*diff(Q2, x))
print("Jacobian:", J)
print("(H1) resultant:", resultant(Q1.subs(y, 1), Q2.subs(y, 1), x), "(and neither vanishes at infinity together:",
      Q1.subs({x: 1, y: 0}), Q2.subs({x: 1, y: 0}), ")")
print("(H2) discriminant of the cubic factor:", discriminant(x**3 - 9*x**2 + 9*x + 4, x))
G = Matrix([[pair(Q1, Q1), pair(Q1, Q2)], [pair(Q1, Q2), pair(Q2, Q2)]])
print("Gram matrix of the pairing on Pi:", G.tolist(), " A = det =", G.det())
k = symbols('k'); print("radical: <Q1 + k Q2, Q_i> = 0 at k =", solve(pair(Q1 + k*Q2, Q1), k), solve(pair(Q1 + k*Q2, Q2), k))
# special forms at 0, 1, infinity:  tau = l^3 * m in Pi^perp
m0, m1 = symbols('m0 m1'); taus = []
for l in (x, x - y, y):
    t = expand(l**3*(m0*x + m1*y)); sol = solve([pair(Q1, t), pair(Q2, t)], [m0, m1], dict=True)[0]
    free = [v for v in (m0, m1) if v not in sol][0]
    taus.append(factor(t.subs(sol).subs(free, 1)))
print("tau at 0, 1, infinity:", taus)
M = Matrix([[Poly(t, x, y).coeff_monomial(x**(4-i)*y**i) for i in range(5)] for t in taus])
print("rank of the three special forms:", M.rank())
