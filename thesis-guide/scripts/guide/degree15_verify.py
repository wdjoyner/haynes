"""Independent check of the degree-15 polynomial G(s) in degree15_polynomial.txt.

Pencil:  Q1 = f0,  Q2 = f1 + s*f2   (binary quintics, coefficients highest degree first).
Claim:   the pencil has four dependent special forms tau_p exactly at the 15 roots of G,
         and at each root exactly two complementary quadruples are dependent.
This script does not use the code that produced G.  Numerical, 60 digits.
"""
import mpmath as mp, itertools, random, os
mp.mp.dps = 60
f0 = [0, 3, 1, 3, 3, 0]; f1 = [0, 1, 3, 1, -2, -2]; f2 = [3, 1, 0, 2, 1, 3]
G = [int(x) for x in open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'degree15_polynomial.txt')).read().split('\n') if x and x[0] != '#']
assert len(G) == 16                              # constant term first
ev = lambda c, x: mp.polyval(c, x)
der = lambda c: [c[i] * (len(c) - 1 - i) for i in range(len(c) - 1)]
def mul(a, b):
    r = [mp.mpf(0)] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b): r[i + j] += x * y
    return r
def sizes(s):
    """the 70 smallest singular values, one per choice of four double elements"""
    Q1 = [mp.mpc(x) for x in f0]; Q2 = [a + s * b for a, b in zip(f1, f2)]
    J = [x - y for x, y in zip(mul(Q1, der(Q2)), mul(Q2, der(Q1)))][1:]
    assert abs(J[0]) > 1e-20
    roots = mp.polyroots(J, maxsteps=500, extraprec=200)
    c = mp.mpf(7) / 11
    Q = [a + c * b for a, b in zip(Q1, Q2)]
    rows = []
    for p in roots:                              # tau_p(lambda^j) = (g Q' - g' Q)(p)
        r = [p**j * ev(der(Q), p) - (j * p**(j - 1) if j else 0) * ev(Q, p) for j in range(6)]
        nr = mp.sqrt(sum(abs(x)**2 for x in r)); rows.append([x / nr for x in r])
    out = []
    for S in itertools.combinations(range(8), 4):
        sv = mp.svd_c(mp.matrix([rows[i] for i in S]), compute_uv=False)
        out.append((sv[3], S))
    return sorted(out, key=lambda t: t[0])
zs = mp.polyroots(list(reversed(G)), maxsteps=2000, extraprec=400)
print("roots of G: %d, of which real: %d" % (len(zs), sum(1 for z in zs if abs(mp.im(z)) < 1e-40)))
worst_small, best_large = 0, 1
for z in zs:
    o = sizes(z)
    assert set(o[0][1]) | set(o[1][1]) == set(range(8)), "the two quadruples are not complementary"
    worst_small = max(worst_small, o[1][0]); best_large = min(best_large, o[2][0])
print("at every root exactly two complementary quadruples are dependent")
print("   largest 'zero' singular value :", mp.nstr(worst_small, 3))
print("   smallest nonzero one          :", mp.nstr(best_large, 3))
random.seed(1)
ctl = min(sizes(mp.mpc(random.uniform(-3, 3), random.uniform(-3, 3)))[0][0] for _ in range(5))
print("control, five random s: smallest singular value", mp.nstr(ctl, 3))
