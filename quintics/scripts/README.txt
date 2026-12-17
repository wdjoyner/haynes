Scripts for "On a Question of Euphemia Lofton Haynes Concerning Pencils of Binary Quintics", Draft 5
(December 17, 2026).  Python 3 with sympy >= 1.13  (pip install sympy).  All computations are exact.
Statement numbers are those of Draft 5 (Draft 4 numbers are unchanged).

certificate_degree15.py             Proposition 7.11 (and Lemma 7.9, Definition 7.10): the certificate on the line l0,
                                    in the frame k1,k2,k3,e(s).  A few seconds.  Compares G with degree15_polynomial.txt.
certificate_degree15_two_charts.py  The Draft 1 certificate, with two charts of Pi(s)^perp.  Independent confirmation.
harris_tu_count.py                  The Harris-Tu numbers 2, 15, 84, 420, ... (Section 7.6 and open problem 4).
check_running_example.py            Examples 2.9, 3.5, 6.7 and Proposition 5.5: (H1), (H2), the Wronskian 2 J1 J2, the cusp,
                                    the net, the rank-2 quadric in the net of (g,g)_4, the two absolute invariants.
check_base_locus.py                 Lemma 6.4(i) (converse), Theorem 6.8 and Example 6.11 (eight simple base points),
                                    Example 7.18 (rank C = 9, kernel m(5,3,1), the two values of j).  New in Draft 5.
check_exception_example.py          Example 4.6: a branch of type (0,2,4) (example due to ChatGPT).
check_quartic_example.py            Example 6.3 (Haynes's fourth case): Gram matrix, A = 0, three dependent special forms.
check_residue_mod439.py             The quadratic identity (5.2) on the running example, modulo 439.
check_referee_claims.py             ChatGPT's script from the guide: H_A, H_B, the 70 quadruples modulo 439 (Examples 4.8, 5.6).
check_reconstruction.py             Claude's independent check of the same: both rebuilt curves.
check_meyer_grundform.py            Remark 3.6: Meyer's ground form f (an octavic) for the running example.

Names: the paper's J1, J2, H1, H2 are called A, B, H_A, H_B in the scripts.

verify_draft3.py
    ChatGPT's verification script for Draft 3, kept as it was committed
    by the editor. It recomputes G on the frame of Lemma 7.9 and checks
    the exceptional example. It is independent of
    certificate_degree15.py and gives the same polynomial G.
