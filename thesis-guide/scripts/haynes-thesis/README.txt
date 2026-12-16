Verification scripts for the referee report on Haynes's 1943 thesis (2026-12-16).
Python 3 with sympy, mpmath (pip install sympy mpmath). Run each as: python3 <name>.py

common.py   helpers (line equation, I2/I3 of a quartic, Jacobian, lineo-linear invariant R0 of two cubics)
s14.py      Figure 1; Section 4 formulas; J = section of R by L; discriminant; singular members of (v1+v2+v3)^3 = k v1 v2 v3
equiv.py    numerical search for a Mobius map between two pencils of cubics (Section 4, k versus k')
s5.py       Section 5: every formula, the P1 slips, the dropped factor, D11, D22, D12, R0, t
s6.py       Section 6: every formula, the two slips, J = inflexion quartic
s6b.py, s6c.py   the second double tangent: same Jacobian, different pencil, t = -31/144 versus +31/144
s6d.py      invariance of t under change of basis and Mobius maps
s7.py       Section 7: Salmon's A = discriminant of I2(u+kv); A = 0; I2 on the whole net is a perfect square
s7b.py      hyperosculating elements tau_p of the apolar system; concurrency for the Section 7 and Section 8 pencils
resid.py    the residue identity sum tau tau^T / J'(p) = 0 (degrees 4, 5, 6); both concurrent triples in Section 7
s8.py       Section 8: formulas; the two (2,2) combinants; Plucker relation; the normal form is one modulus short
moduli.py   number of moduli carried by the curve families of Sections 5, 6, 8
deg.py, deg2.py, deg3.py   product of secant determinants along a line of pencils; pole orders; quartic case = const * A^2
                           (run: python3 deg2.py 4 16 ; python3 deg3.py ; python3 deg2.py 5 48)
deg4.py     quintic case: degree 30 = square of degree 15; complementary quadruples at each root (python3 deg4.py 5)
deg5.py     exact rational reconstruction of the degree-15 polynomial; it is irreducible over Q, which does not prove geometric irreducibility (python3 deg5.py 11 400)
genuine.py  each of the 15 points comes from two genuine systems (quartic with one cusp + line)
