"""Example 4.6: a pencil satisfying (H1), (H2) whose curve has a stationary point of type (0,2,4).  Exact.
The example is due to ChatGPT."""
from sympy import symbols, diff, expand, gcd, cancel, degree, resultant, Poly
t = symbols('t')
v = [1 + t**3, t**2 + t**3, t**4]
def cross(f):
    d = [diff(e, t) for e in f]
    return [expand(f[1]*d[2] - f[2]*d[1]), expand(f[2]*d[0] - f[0]*d[2]), expand(f[0]*d[1] - f[1]*d[0])]
cr = cross(v); g = gcd(gcd(cr[0], cr[1]), cr[2]); u = [cancel(e/t) for e in cr]
assert g == t and [expand(u[0] - (t**5 + 2*t**4)), expand(u[1] + t**5 + 4*t**2), expand(u[2] + t**3 - 3*t - 2)] == [0, 0, 0]
print("u = (v x v')/t =", u, "; orders of vanishing at 0:", [Poly(e, t).monoms()[-1][0] for e in u])
cu = cross(u); assert all(expand(cu[i] + 2*t*(t**3 - 6*t - 8)*v[i]) == 0 for i in range(3))
print("u x u' = -2 t (t^3 - 6t - 8) v : True")
Q1 = expand(u[0] - u[2]); Q2 = expand(u[1] - u[2]); W = expand(Q1*diff(Q2, t) - diff(Q1, t)*Q2)
assert expand(W + 2*t*(t**3 - 6*t - 8)*(t**4 + 2*t**3 + t**2 + 1)) == 0
print("Q1 Q2' - Q1' Q2 = -2 t (t^3 - 6t - 8)(t^4 + 2t^3 + t^2 + 1) : True ; degree", degree(W, t))
assert degree(W, t) == 8 and degree(gcd(W, diff(W, t)), t) == 0 and resultant(Q1, Q2, t) != 0 and degree(Q1, t) == 5 and degree(Q2, t) == 5
print("(H2): square-free of degree 8.  (H1): Res(Q1,Q2) =", resultant(Q1, Q2, t), ", leading coefficients", Poly(Q1, t).LC(), Poly(Q2, t).LC())
