Scripts accompanying "Two Ways to Count", Drafts 3 to 5 (December 16, 2026)
=======================================================================

Requirements: Python 3 with sympy and mpmath
    pip install sympy mpmath

check_referee_claims.py
    The referee's (ChatGPT's) own exact script for the worked example of
    Section 12: H_A, H_B, rank of the tau-forms, and the check modulo 439
    that only two of the 70 quadruples are dependent.

check_reconstruction.py
    Independent exact check of the same example: from (Q1, Q2, H_A) and
    (Q1, Q2, H_B), rebuild the curves; order 4, class 5, cusps at 1 and 5.

check_sections_6_7_8.py      (uses common.py)
    Jacobian coefficients in terms of minors; R0 = m03 - 3 m12;
    the second counterexample of Section 7 (w = -19/26, t = +1387/17576);
    8t = w(4w^2 - 3); t(k) = (k - 54)/(8k).

degree15_polynomial.txt
    The three quintics f0, f1, f2 and the exact integer polynomial G(s) of
    degree 15: the pencil <f0, f1 + s f2> has four dependent special forms
    exactly at the roots of G.

degree15_find.py  SEED [DIGITS]      (uses deg.py)
    How G was found: sample F(s) = (product of 70 determinants) x Res^20 on
    a circle, interpolate, take the square root, recognize rationals.
    "python3 degree15_find.py 11 400" reproduces degree15_polynomial.txt.

degree15_verify.py
    Independent check of G that shares no code with degree15_find.py: at
    each of the 15 roots, exactly two complementary quadruples of special
    forms are dependent (to 60 digits); at random s, none.

degree84_sextics.py                  (uses deg.py; slow, several minutes)
    The same count for pencils of sextics: degree 168 = 2 x 84.

check_figs.py
    Drafts 4 and 5: checks of the statements made in the new figure captions
    (tangent lines of the deltoid in the plane of lines, partner values of
    k, six special forms on a conic, the harmonic pair, the quadrilateral,
    the double tangents of the figure eight, the three correspondents on
    Galvin's quartic, the circle touched by the six tangents).

STATUS.  The degree 15 is a numerical result, not a theorem. G is
irreducible over Q, which does not prove that the hypersurface is
geometrically irreducible.
