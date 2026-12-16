from sympy import *
lam = symbols('lambda')
def line_eq(f, x=lam):
    """line coordinates (u1,u2,u3) of the tangent: cross product f x f'."""
    f1,f2,f3 = f; d=[diff(g,x) for g in f]
    u1 = f2*d[2]-f3*d[1]; u2 = f3*d[0]-f1*d[2]; u3 = f1*d[1]-f2*d[0]
    return [factor(u) for u in (u1,u2,u3)]
def quartic_norm(J, x=lam):
    p = Poly(expand(J), x); c = [p.coeff_monomial(x**k) for k in range(4,-1,-1)]
    return c[0], c[1]/4, c[2]/6, c[3]/4, c[4]
def I2I3(J, x=lam):
    a,b,c,d,e = quartic_norm(J,x)
    return factor(a*e-4*b*d+3*c**2), factor(a*c*e+2*b*c*d-a*d**2-b**2*e-c**3)
def jac(P1,P2,x=lam): return expand(P1*diff(P2,x)-P2*diff(P1,x))
def cubic_norm(P,x=lam):
    p=Poly(expand(P),x); c=[p.coeff_monomial(x**k) for k in range(3,-1,-1)]
    return c[0],c[1]/3,c[2]/3,c[3]
def R0(P1,P2,x=lam):
    a=cubic_norm(P1,x); b=cubic_norm(P2,x)
    return factor(a[0]*b[3]-3*a[1]*b[2]+3*a[2]*b[1]-a[3]*b[0])
