"""Meyer's Grundform (Apolaritaet und rationale Curven, Satz epsilon, p. 366) for the running example.

A pencil Pi of quintics without base point is the degree-5 part of the apolar ideal of a unique octavic f.
Then Pi^perp = { g_m : m in S^3 },  <g_m, h>_5 = <m h, f>_8.   Exact arithmetic.
Question tested: is the net of quadrics (g,g)_4 on Pi^perp the same as the net  m -> <w m^2, f>_8,  w in S^2 ?
"""
from sympy import *
x, y = symbols('x y')
def hom(c): return sum(v*x**(len(c)-1-i)*y**i for i, v in enumerate(c))
def tr(f, g, k): return expand(sum((-1)**i*binomial(k, i)*diff(f, x, k-i, y, i)*diff(g, x, i, y, k-i) for i in range(k+1)))
def pair(f, g, d): return expand(tr(f, g, d)/factorial(d)**2)
Q1 = hom([2, -6, 3, 9, -15, 5]); Q2 = hom([4, -20, 30, 0, -35, 25])
fc = symbols('f0:9'); f = hom(fc)
m3 = [x**(3-i)*y**i for i in range(4)]
eqs = [pair(expand(Q*m), f, 8) for Q in (Q1, Q2) for m in m3]
sol = solve(eqs, fc[:8], dict=True)[0]
f = expand(f.subs(sol).subs(fc[8], 1)); f = expand(f*lcm([fraction(c)[1] for c in Poly(f, x, y).coeffs()]))
print("Grundform f (unique up to scale):", factor(f))
# g_m as an explicit quintic:  <g_m, h> = <m h, f>_8 for all h
t = symbols('t0:4'); m = sum(a*b for a, b in zip(t, m3))
gc = symbols('g0:6'); g = hom(gc)
m5 = [x**(5-i)*y**i for i in range(6)]
s2 = solve([pair(g, h, 5) - pair(expand(m*h), f, 8) for h in m5], gc, dict=True)[0]
gm = expand(g.subs(s2))
print("g_m apolar to Q1, Q2:", pair(Q1, gm, 5) == 0, pair(Q2, gm, 5) == 0)
cov = Poly(tr(gm, gm, 4), x, y); net1 = [Poly(cov.coeff_monomial(mm), *t) for mm in (x**2, x*y, y**2)]
net2 = [Poly(pair(expand(w*m**2), f, 8), *t) for w in (x**2, x*y, y**2)]
mons = [t[i]*t[j] for i in range(4) for j in range(i, 4)]
M1 = Matrix([[p.coeff_monomial(mm) for mm in mons] for p in net1]); M2 = Matrix([[p.coeff_monomial(mm) for mm in mons] for p in net2])
print("ranks: (g,g)_4 net", M1.rank(), "; catalecticant net", M2.rank(), "; together", M1.col_join(M2).rank())
# Jacobian versus the covariant H_3(f) = det of the 4x4 matrix of 6th derivatives
H = Matrix(4, 4, lambda i, j: diff(f, x, 6-i-j, y, i+j)).det()
J = expand(diff(Q1, x)*diff(Q2, y) - diff(Q1, y)*diff(Q2, x))
print("H_3(f) proportional to the Jacobian of the pencil:", simplify(expand(H)/J).is_number)
