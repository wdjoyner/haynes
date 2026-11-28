#!/usr/bin/env python3
"""
Check the mathematics in haynes-teaching-math-with-games.tex and its revisions
haynes-teaching-math-with-games-rev1.tex and -rev2.tex.

Run with:   python3 check_parlor_cards.py
Needs:      sympy  (pip install sympy)

For each of the 12 Secret Case Cards of "The Correspondence Parlor" this
script checks

  * that the secret equation is symmetric, F(x, y) = F(y, x);
  * the integer points on the board {-5, ..., 5}^2 (list and count);
  * the coincidence points on y = x (integer, real, and the number at
    infinity, using Chasles's count of 2n coincidences for a symmetric
    (n, n) correspondence);
  * the Independence Number k in two senses:
      - "value probes": the Geometer reports the number F(a, b), so each
        probe is one linear equation in the family's parameters, and k is
        the rank of the probe matrix over the board;
      - "hits": the Geometer only says IN / OUT, and k is the least number
        of IN points that always pin down the curve in its family;
  * the worked examples printed on each card.

It also checks the small claims in Part I (Tower of Hanoi, binary cards,
magic squares, the Fifteen Puzzle) and the (s, p) = (x + y, xy) remarks.
Every check prints PASS or FAIL; the script exits with status 1 on a FAIL.
"""

import itertools
import sys
from fractions import Fraction

import sympy as sp

x, y, s, p = sp.symbols("x y s p")
# x, y as the two roots of t^2 - s t + p: used to rewrite symmetric F in (s, p)
sub = {x: (s + sp.sqrt(s**2 - 4*p)) / 2, y: (s - sp.sqrt(s**2 - 4*p)) / 2}
BOARD = range(-5, 6)
FAILS = []


def check(label, ok, detail=""):
    print(("PASS  " if ok else "FAIL  ") + label + (f"   [{detail}]" if detail else ""))
    if not ok:
        FAILS.append(label)


def grid_points(F):
    f = sp.lambdify((x, y), F, "math")
    return sorted((a, b) for a in BOARD for b in BOARD if f(a, b) == 0)


# ---------------------------------------------------------------------------
# The cards.  Each family is written F = F0 + sum_i t_i * m_i(x, y), linear in
# new parameters t_i (for the circle, t = (h, 2h^2 - r^2); for the line pair,
# t = (c1 + c2, c1 c2)).  Card 04 is the one family that is not linear in its
# parameter, and is handled separately.
# ---------------------------------------------------------------------------
CARDS = [
    # number, title, F0, monomials, secret parameter values, claimed count,
    # claimed points (or None), claimed integer coincidences, claimed k
    ("01", "Sum of Four", x + y, [1], [-4], 7,
     [(-1, 5), (0, 4), (1, 3), (2, 2), (3, 1), (4, 0), (5, -1)], [(2, 2)], 1),
    ("02", "Zero Balance", x + y, [1], [0], 11,
     [(a, -a) for a in BOARD], [(0, 0)], 1),
    ("03", "Step of Three", (x - y) ** 2, [1], [-9], 16, None, [], 1),
    ("05", "Rectangular Hyperbola", x * y, [x + y, 1], [0, -4], 6,
     [(1, 4), (2, 2), (4, 1), (-1, -4), (-2, -2), (-4, -1)], [(2, 2), (-2, -2)], 2),
    ("06", "Shifted Hyperbola", x * y, [x + y, 1], [-1, -2], 4,
     [(2, 4), (4, 2), (0, -2), (-2, 0)], [], 2),
    ("07", "Centered Five-Circle", x ** 2 + y ** 2, [-2 * (x + y), 1], [0, -25], 12,
     [(5, 0), (0, 5), (-5, 0), (0, -5), (3, 4), (4, 3), (-3, 4), (4, -3),
      (3, -4), (-4, 3), (-3, -4), (-4, -3)], [], 2),
    ("08", "Diagonal-Shifted Circle", x ** 2 + y ** 2, [-2 * (x + y), 1], [1, 2 - 10], 8,
     [(2, 4), (4, 2), (0, 4), (4, 0), (2, -2), (-2, 2), (0, -2), (-2, 0)], [], 2),
    ("09", "Eisenstein Ellipse", x ** 2 + y ** 2, [x * y, x + y, 1], [-1, 0, -7], 12,
     [(3, 2), (2, 3), (3, 1), (1, 3), (2, -1), (-1, 2), (1, -2), (-2, 1),
      (-1, -3), (-3, -1), (-2, -3), (-3, -2)], [], 3),
    ("10", "Origin-Passing Conic", x ** 2 + y ** 2, [x * y, x + y, 1], [1, -3, 0], 6,
     [(0, 0), (2, 2), (3, 0), (0, 3), (2, -1), (-1, 2)], [(0, 0), (2, 2)], 3),
    ("11", "Twin-Coincidence Pair", (x + y) ** 2, [-(x + y), 1], [-2, -8], 16,
     None, [(1, 1), (-2, -2)], 2),
    ("12", "Biquadratic Octave", x ** 2 * y ** 2, [x ** 2 + y ** 2, 1], [-5, 45], 12,
     [(0, 3), (0, -3), (3, 0), (-3, 0), (2, 5), (2, -5), (-2, 5), (-2, -5),
      (5, 2), (5, -2), (-5, 2), (-5, -2)], [], 2),
]


def family(F0, mons, t):
    return sp.expand(F0 + sum(ti * sp.sympify(mi) for ti, mi in zip(t, mons)))


def row(mons, pt):
    return [sp.sympify(m).subs({x: pt[0], y: pt[1]}) for m in mons]


def rank(rows):
    return sp.Matrix(rows).rank() if rows else 0


def coincidence_report(F):
    """Integer and real coincidences on y = x, and Chasles's count at infinity."""
    n = sp.degree(F, x)                    # F is symmetric of bidegree (n, n)
    g = sp.Poly(sp.expand(F.subs(y, x)), x)
    finite = g.degree() if not g.is_zero else None
    real = sorted(set(sp.real_roots(g))) if g.degree() > 0 else []
    integer = [(int(r), int(r)) for r in real if r.is_integer and -5 <= r <= 5]
    at_inf = 2 * n - finite if finite is not None else None
    return n, integer, real, at_inf


def min_hits(F0, mons, t, pts):
    """Least m such that EVERY set of m IN points with distinct (s, p) pins the
    parameters down uniquely (rank = number of parameters); also the least m
    for which SOME set does."""
    k = len(mons)
    reps = {}
    for a, b in pts:                       # one point per mirror pair
        reps.setdefault((a + b, a * b), (a, b))
    reps = list(reps.values())
    some = every = None
    for m in range(1, len(reps) + 1):
        ranks = [rank([row(mons, q) for q in c]) for c in itertools.combinations(reps, m)]
        if some is None and any(r == k for r in ranks):
            some = m
        if every is None and all(r == k for r in ranks):
            every = m
    return some, every, len(reps)


print("=" * 72)
print("The Correspondence Parlor: the twelve Secret Case Cards")
print("=" * 72)
for (num, title, F0, mons, t, count, pts_claim, coinc_claim, k_claim) in CARDS:
    F = family(F0, mons, t)
    print(f"\nCard {num} — {title}:  F = {sp.factor(F)}")
    check(f"{num} symmetric", sp.expand(F - F.subs({x: y, y: x}, simultaneous=True)) == 0)
    pts = grid_points(F)
    check(f"{num} grid count = {count}", len(pts) == count, f"found {len(pts)}")
    if pts_claim is not None:
        check(f"{num} grid list as printed", sorted(pts_claim) == pts,
              f"missing {sorted(set(pts) - set(pts_claim))}, extra {sorted(set(pts_claim) - set(pts))}")
    n, ic, real, inf_ = coincidence_report(F)
    check(f"{num} integer coincidences {coinc_claim}", sorted(ic) == sorted(coinc_claim), f"found {ic}")
    print(f"      bidegree ({n},{n}); real coincidences x = {real}; "
          f"coincidences at infinity (Chasles 2n count) = {inf_}")
    # value-probe independence number: rank of the probe matrix on the board
    kv = rank([row(mons, q) for q in itertools.product(BOARD, BOARD)])
    check(f"{num} k (value probes) = {k_claim}", kv == k_claim, f"rank {kv}")
    some, every, npairs = min_hits(F0, mons, t, pts)
    print(f"      hits: {npairs} mirror classes on the board; some {some} hits suffice, "
          f"every {every} distinct hits suffice")
    check(f"{num} k (hits) = {k_claim}: {k_claim} well-chosen hits suffice, fewer never do",
          some == k_claim, f"some={some}, every={every}")
    if every != some:
        # the cards say which hits are needed: different values of the
        # monomials, i.e. different x + y (card 11) or x^2 + y^2 (card 12)
        key = sp.lambdify((x, y), sp.sympify(mons[0]), "math")
        ok = all((rank([row(mons, q1), row(mons, q2)]) == 2) == (key(*q1) != key(*q2))
                 for q1, q2 in itertools.combinations(pts, 2))
        check(f"{num} two hits suffice exactly when {mons[0]} differs", ok)

# ----------------------------------------------------------------- card 04
print("\nCard 04 — Shifted Cross:  F = (x - h)(y - h), h = 1")
h = sp.symbols("h")
F4 = (x - h) * (y - h)
pts = grid_points(F4.subs(h, 1))
check("04 symmetric", sp.expand(F4 - F4.subs({x: y, y: x}, simultaneous=True)) == 0)
check("04 grid count = 21", len(pts) == 21, f"found {len(pts)}")
check("04 double coincidence at (1,1)", sp.factor(F4.subs({y: x, h: 1})) == (x - 1) ** 2)
sols = sp.solve(F4.subs({x: 1, y: 3}), h)
check("04 hit (1,3) leaves h in {1,3}", sorted(sols) == [1, 3], f"{sols}")
# with value probes the parameter enters quadratically: one off-diagonal
# value probe leaves two candidates h and (a + b) - h
v = F4.subs({x: 1, y: 3, h: 1})
sols = sp.solve(F4.subs({x: 1, y: 3}) - v, h)
check("04 one value probe can leave two candidates", len(sols) == 2, f"{sols}")
# the family as a linear family xy - h s + h^2 needs two linear parameters
kv = rank([[-(a + b), 1] for a in BOARD for b in BOARD])
print(f"      as xy + u(x+y) + v with u = -h, v = h^2: rank {kv} (k = 1 only after imposing v = u^2)")

# ------------------------------------------------- specific printed examples
print("\nPrinted worked examples")
b_, c_, a_ = sp.symbols("b c a")
bil = x * y + b_ * (x + y) + c_
sol = sp.solve([bil.subs({x: 2, y: 2}), bil.subs({x: -2, y: -2})], [b_, c_])
check("Part II worked round: (2,2),(-2,-2) give b=0, c=-4", sol == {b_: 0, c_: -4}, f"{sol}")
sol = sp.solve([bil.subs({x: 2, y: 4}), bil.subs({x: 0, y: -2})], [b_, c_])
check("Card 06: (2,4),(0,-2) give b=-1, c=-2", sol == {b_: -1, c_: -2}, f"{sol}")
hh, w = sp.symbols("hh w")
circ = x ** 2 + y ** 2 - 2 * hh * (x + y) + w
sol = sp.solve([circ.subs({x: 0, y: 4}), circ.subs({x: 2, y: -2})], [hh, w])
check("Card 08: (0,4),(2,-2) give h=1, r^2=10", sol[hh] == 1 and 2 * sol[hh] ** 2 - sol[w] == 10, f"{sol}")
con = x ** 2 + y ** 2 + a_ * x * y + b_ * (x + y) + c_
sol = sp.solve([con.subs({x: 3, y: 2}), con.subs({x: 3, y: 1}), con.subs({x: -3, y: -1})], [a_, b_, c_])
check("Card 09: (3,2),(3,1),(-3,-1) give a=-1,b=0,c=-7", sol == {a_: -1, b_: 0, c_: -7}, f"{sol}")
check("Card 09: origin symmetry <=> b = 0",
      sp.expand(con - con.subs({x: -x, y: -y}, simultaneous=True) - 2 * b_ * (x + y)) == 0)
sol = sp.solve([con.subs({x: 0, y: 0}), con.subs({x: 3, y: 0}), con.subs({x: 2, y: 2})], [a_, b_, c_])
check("Card 10: (0,0),(3,0),(2,2) give a=1,b=-3,c=0", sol == {a_: 1, b_: -3, c_: 0}, f"{sol}")
bq = x ** 2 * y ** 2 + a_ * (x ** 2 + y ** 2) + c_
sol = sp.solve([bq.subs({x: 0, y: 3}), bq.subs({x: 2, y: 5})], [a_, c_])
check("Card 12: (0,3),(2,5) give a=-5, c=45", sol == {a_: -5, c_: 45}, f"{sol}")
# Part II worked round, Ledger and Parlor modes (Card 05, xy - 4)
F05 = x*y - 4
vals = {q: F05.subs({x: q[0], y: q[1]}) for q in [(0, 0), (-1, 1), (1, 1), (2, 2), (-2, -2)]}
check("worked round: F(0,0) = -4, F(-1,1) = -5, F(1,1) = -3",
      (vals[(0, 0)], vals[(-1, 1)], vals[(1, 1)]) == (-4, -5, -3))
sol = sp.solve([bil.subs({x: 0, y: 0}) + 4, bil.subs({x: 1, y: 1}) + 3], [b_, c_])
check("worked round (Ledger): values at (0,0), (1,1) give b=0, c=-4", sol == {b_: 0, c_: -4}, f"{sol}")
check("worked round (Ledger): (-1,1) after (0,0) is dependent (same s)",
      rank([row([x + y, 1], (0, 0)), row([x + y, 1], (-1, 1))]) == 1)
check("worked round (Parlor): (0,0), (1,1) OUT; (2,2), (-2,-2) IN",
      vals[(0, 0)] != 0 and vals[(1, 1)] != 0 and vals[(2, 2)] == 0 and vals[(-2, -2)] == 0)
check("Card 01 (Ledger): F(0,0) = -c = -4", (x + y - 4).subs({x: 0, y: 0}) == -4)
F12 = x ** 2 * y ** 2 - 5 * (x ** 2 + y ** 2) + 45
check("Card 12: equals (x^2-5)(y^2-5) + 20", sp.expand(F12 - ((x**2 - 5) * (y**2 - 5) + 20)) == 0)


def smooth_in_P1xP1(F):
    """A curve of bidegree (2,2) in P^1 x P^1 that is smooth is irreducible
    (any two components would meet).  Check all four affine charts."""
    X0, X1, Y0, Y1 = sp.symbols("X0 X1 Y0 Y1")
    H = sp.expand(F.subs({x: X1 / X0, y: Y1 / Y0}) * X0 ** 2 * Y0 ** 2)
    for xs in ({X0: 1}, {X1: 1}):
        for ys in ({Y0: 1}, {Y1: 1}):
            G = H.subs({**xs, **ys})
            u = [v for v in (X0, X1) if v not in xs][0]
            w_ = [v for v in (Y0, Y1) if v not in ys][0]
            gb = sp.groebner([G, sp.diff(G, u), sp.diff(G, w_)], u, w_, order="lex")
            if list(gb) != [1]:
                return False
    return True


check("Card 12: smooth in P^1 x P^1, hence irreducible (genus 1)", smooth_in_P1xP1(F12))
check("Card 12: irreducible over Q", len(sp.factor_list(F12)[1]) == 1)

# ------------------------------------- thesis mode: general symmetric (2,2)
print("\nThesis mode: Card 12 inside the general symmetric (2,2) family")
# x^2y^2 + A xy(x+y) + B(x^2+y^2) + C xy + D(x+y) + E: five constants
# (H. S. White, Bull. AMS 44 (1938) 562: a symmetric (2,2) correspondence
# has five constants).  In (s, p) it is a conic with leading term p^2.
mons22 = [x*y*(x+y), x**2 + y**2, x*y, x + y, 1]
kv = rank([row(mons22, q) for q in itertools.product(BOARD, BOARD)])
check("general symmetric (2,2): k (value probes) = 5", kv == 5, f"rank {kv}")
some, every, npairs = min_hits(x**2*y**2, mons22, [0, -5, 0, 0, 45], grid_points(F12))
check("Card 12 in thesis mode: 5 hits needed and enough", some == 5, f"some={some}, every={every}, classes={npairs}")
G22 = sp.expand(sp.simplify((x**2*y**2 + a_*x*y*(x+y) + b_*(x**2+y**2) + c_*x*y).subs(sub, simultaneous=True)))
print(f"      in (s,p): {G22} + D s + E   (a conic: five points fix it)")

# ------------------------------------------------------- the (s, p) picture
print("\nThe (s, p) = (x + y, xy) representation")
for name, F in [("bilinear xy + b s + c", x*y + b_*(x+y) + c_),
                ("monic conic", con), ("biquadratic", bq)]:
    g = sp.expand(sp.simplify(F.subs(sub, simultaneous=True)))
    print(f"      {name:24s} ->  {g}")
gcon = sp.expand(sp.simplify(con.subs(sub, simultaneous=True)))
check("bilinear family is a line in (s,p)",
      sp.Poly(sp.expand(sp.simplify((x*y + b_*(x+y) + c_).subs(sub, simultaneous=True))), s, p).total_degree() == 1)
check("monic conic is NOT a line in (s,p) (it is s^2 + (a-2)p + bs + c)",
      sp.expand(gcon - (s**2 + (a_ - 2)*p + b_*s + c_)) == 0)
check("diagonal y = x maps to the parabola p = s^2/4",
      sp.simplify(((x*y) - (x+y)**2/4).subs(y, x)) == 0)

# ----------------------------------------------------------------- Part I
print("\nPart I claims")
T = [0]
for n in range(1, 6):
    T.append(2 * T[-1] + 1)
check("Tower of Hanoi: 3, 7, 15, 31 moves for 2..5 disks", T[2:6] == [3, 7, 15, 31])
cards = {2 ** i: [n for n in range(1, 32) if n >> i & 1] for i in range(5)}
check("binary cards 1,2,4,8,16 identify every number 1..31",
      all(sum(c for c, L in cards.items() if n in L) == n for n in range(1, 32)))
check("each binary card holds 16 numbers", all(len(L) == 16 for L in cards.values()))
sq = []
for perm in itertools.permutations(range(1, 10)):
    M = [perm[0:3], perm[3:6], perm[6:9]]
    lines = M + [tuple(M[i][j] for i in range(3)) for j in range(3)] + \
        [tuple(M[i][i] for i in range(3)), tuple(M[i][2 - i] for i in range(3))]
    if all(sum(L) == 15 for L in lines):
        sq.append(M)
check("3x3 magic squares: exactly 8, all with centre 5", len(sq) == 8 and all(M[1][1] == 5 for M in sq),
      f"{len(sq)} squares")


def parity(perm):
    perm, sgn = list(perm), 1
    for i in range(len(perm)):
        while perm[i] != i:
            j = perm[i]
            perm[i], perm[j] = perm[j], perm[i]
            sgn = -sgn
    return sgn


swap = list(range(16))
swap[13], swap[14] = swap[14], swap[13]  # tiles 14 and 15 swapped, blank home
check("Fifteen Puzzle: 14-15 swap is an odd permutation (unsolvable)", parity(swap) == -1)
# Nim: the first player loses exactly when the nim-sum is zero (heaps <= 5)
win = {}


def nim_win(h):
    h = tuple(sorted(h))
    if h not in win:
        win[h] = any(not nim_win(h[:i] + (h[i] - r,) + h[i + 1:])
                     for i in range(3) for r in range(1, h[i] + 1))
    return win[h]


check("Nim (three heaps <= 5): P-positions are exactly nim-sum 0",
      all(nim_win(hp) == ((hp[0] ^ hp[1] ^ hp[2]) != 0) for hp in itertools.product(range(6), repeat=3)))
# Bachet's race to 100 (add 1..10): the winning totals are 1, 12, 23, ..., 89
lose = [t for t in range(101) if (100 - t) % 11 == 0]
check("Race to 100 (Bachet 1612): key totals are 1, 12, ..., 89, 100", lose[:3] == [1, 12, 23] and 89 in lose)

# Race to 20 (add 1 or 2): the totals that win are 2, 5, ..., 20
key20 = [t for t in range(21) if (20 - t) % 3 == 0]
check("Race to 20 (add 1 or 2): key totals 2, 5, 8, 11, 14, 17, 20", key20 == [2, 5, 8, 11, 14, 17, 20])

# ------------------------------------------------ rev2: rules and examples
print("\nRev2: rule details and Part I examples")
# every card: the full set of board points pins the curve down in its family
for (num, title, F0, mons, t, *_rest) in CARDS:
    pts = grid_points(family(F0, mons, t))
    check(f"{num}: all board points determine the curve (rank {len(mons)})",
          rank([row(mons, q) for q in pts]) == len(mons))
# Card 04, Parlor: after IN at (1,3), an OUT at (3,0) rules out h = 3
cand = sorted(sp.solve(F4.subs({x: 1, y: 3}), h))
check("04: (1,3) IN leaves h in {1,3}; (3,0) is OUT for h=1 and IN for h=3",
      cand == [1, 3] and F4.subs({x: 3, y: 0, h: 1}) != 0 and F4.subs({x: 3, y: 0, h: 3}) == 0)
# Card 04, Ledger: a probe with a+b = 2h settles h; a generic one does not
for q, n_expected in [((0, 2), 1), ((1, 1), 1), ((0, 0), 2), ((2, 2), 2)]:
    v = F4.subs({x: q[0], y: q[1], h: 1})
    sols = set(sp.solve(F4.subs({x: q[0], y: q[1]}) - v, h))
    check(f"04 Ledger: probe {q} leaves {n_expected} candidate(s)", len(sols) == n_expected, f"{sols}")
# thesis mode: dependence examples
rows22 = lambda P: [row(mons22, q) for q in P]
check("thesis: five probes on y = 0 are dependent", rank(rows22([(0, 0), (1, 0), (-1, 0), (2, 0), (-2, 0)])) < 5)
# four probes with collinear (s,p) plus one more: (s,p) = (1,0),(2,0),(3,0),(4,0) on p = 0, plus (1,1) -> (2,1)
check("thesis: four collinear (s,p) plus one are dependent", rank(rows22([(1, 0), (2, 0), (3, 0), (4, 0), (1, 1)])) < 5)
# two with the same s and three collinear: (0,3),(1,2) have s=3; (1,0),(2,0),(3,0) on p = 0
check("thesis: two with equal s and three collinear are dependent", rank(rows22([(0, 3), (1, 2), (1, 0), (2, 0), (3, 0)])) < 5)
# the criterion: dependent iff the (s,p) lie on a*sp + b*s^2 + c*p + d*s + e = 0 (checked on random sets)
import random
random.seed(1)
ok = True
for _ in range(300):
    P = [(random.randint(-5, 5), random.randint(-5, 5)) for _ in range(5)]
    M = sp.Matrix([[ (a+b)*(a*b), (a+b)**2, a*b, a+b, 1] for a, b in P])
    ok &= (rank(rows22(P)) < 5) == (M.rank() < 5)
check("thesis: Ledger rows dependent iff (s,p) on a conic with no p^2 term (300 random sets)", ok)
# Buzz with Fizz
def buzz(n):
    b = n % 7 == 0 or "7" in str(n)
    f = n % 5 == 0
    return "Fizz-Buzz" if (b and f) else "Buzz" if b else "Fizz" if f else str(n)
seq = [buzz(n) for n in range(1, 23)]
check("Buzz example sequence 1..22",
      seq == "1 2 3 4 Fizz 6 Buzz 8 9 Fizz 11 12 13 Buzz Fizz 16 Buzz 18 19 Fizz Buzz 22".split(), " ".join(seq))
check("Buzz: 35, 70, 75 are Fizz-Buzz", all(buzz(n) == "Fizz-Buzz" for n in (35, 70, 75)))
# magic square example and the center argument
M3 = [[8, 1, 6], [3, 5, 7], [4, 9, 2]]
lines = M3 + [list(c) for c in zip(*M3)] + [[M3[i][i] for i in range(3)], [M3[i][2 - i] for i in range(3)]]
check("magic square 8 1 6 / 3 5 7 / 4 9 2 has all lines 15", all(sum(L) == 15 for L in lines))
check("center argument: 45 + 3*center = 60 gives 5", (60 - 45) % 3 == 0 and (60 - 45) // 3 == 5)
check("binary cards: 13 is on cards 1, 4, 8 only", [c for c in (1, 2, 4, 8, 16) if 13 & c] == [1, 4, 8])
check("Nim example: 3^4^5 = 2 and 1^4^5 = 0", 3 ^ 4 ^ 5 == 2 and 1 ^ 4 ^ 5 == 0)
# open envelope: square ABCD (A,B bottom), diagonals meeting at O, roof apex E on top side DC
E_env = [("A","B"),("B","C"),("C","D"),("D","A"),("A","O"),("O","C"),("B","O"),("O","D"),("D","E"),("E","C")]
deg = {}
for u, v in E_env:
    deg[u] = deg.get(u, 0) + 1; deg[v] = deg.get(v, 0) + 1
odd = sorted(k for k, d in deg.items() if d % 2)
check("open envelope: odd points are exactly the bottom corners A, B (degree 3)", odd == ["A", "B"] and deg["A"] == deg["B"] == 3)
kb = {"A": 5, "B": 3, "C": 3, "D": 3}
check("Konigsberg: 7 bridges, four land areas all odd", sum(kb.values()) == 14 and all(d % 2 for d in kb.values()))

print("\n" + ("All checks passed." if not FAILS else f"{len(FAILS)} check(s) FAILED: {FAILS}"))
sys.exit(1 if FAILS else 0)
