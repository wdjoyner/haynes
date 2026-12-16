from sympy import *
l,m,s1,s2,al=symbols('lambda mu sigma1 sigma2 alpha')
def residual(f):
    """tangent at mu meets curve f(lambda) again: returns residual polynomial in lambda (coeffs in mu), content removed"""
    fm=[x.subs(l,m) for x in f]; d=[diff(x,m) for x in fm]
    u=[fm[1]*d[2]-fm[2]*d[1], fm[2]*d[0]-fm[0]*d[2], fm[0]*d[1]-fm[1]*d[0]]
    g=gcd(gcd(u[0],u[1]),u[2]); u=[cancel(x/g) for x in u]
    sec=expand(sum(ui*fi for ui,fi in zip(u,f)))
    q=Poly(cancel(sec/(l-m)**2),l); cs=q.all_coeffs(); c=0
    for z in cs: c=gcd(c,z)
    return [factor(cancel(z/c)) for z in cs], u
# deltoid T
r,u=residual([l**2*(l-1)**2,(l-1)**2,l**2]); print("deltoid residual quadratic coeffs:",r)
A,B,C=r; print("   (s0:s1:s2) = (A:-B:C); linear relation:", Matrix([[Poly(expand(z),m).coeff_monomial(m**k) for k in range(3)] for z in (A,-B,C)]).nullspace())
# limacon
q=l**2-al*l+1
r,u=residual([q,l**2*q,l**2]); print("limacon residual quadratic:",r)
A,B,C=r
F=factor(resultant(Poly(expand(s1*A+B),m),Poly(expand(s2*A-C),m),m)); print("limacon K:",F)
