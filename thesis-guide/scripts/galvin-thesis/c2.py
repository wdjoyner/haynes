from sympy import *
from c1 import residual
l,m,s1,s2,x0,x1,x2=symbols('lambda mu sigma1 sigma2 x0 x1 x2')
def Kcurve(f):
    r,u=residual(f)
    if len(r)==3:
        A,B,C=r
        F=resultant(Poly(expand(s1*A+B),m),Poly(expand(s2*A-C),m),m)
    else:
        q=Poly(sum(c*l**(len(r)-1-i) for i,c in enumerate(r)),l)
        rm=rem(q,Poly(l**2-s1*l+s2,l)); F=resultant(Poly(rm.coeff_monomial(l),m),Poly(rm.coeff_monomial(1),m),m)
    fl=factor_list(F)[1]
    return [p for p,e in fl if Poly(p,s1,s2).total_degree()>0], r, u
def Fsym(K):   # correspondence equation F(lambda,mu) from K(s1,s2)
    return expand(K.subs({s1:l+m,s2:l*m}))
print("=== unicuspidal quartic, Gough form, (a,b,c)=(5/2,7/2,6) ===")
a,b,c=Rational(5,2),Rational(7,2),Integer(6)
f=[l**2*(l**2-2*a*l+c), l**2*(l**2-2*b*l+c), (l**2-2*a*l+c)*(l**2-2*b*l+c)]
Ks,r,u=Kcurve(f); K=Ks[0]; print("K3:",K, " degree",Poly(K,s1,s2).total_degree())
print("class of quartic:",max(degree(x,m) for x in u))
on_conic=factor(K.subs({s1:2*l,s2:l**2})); print("K ∩ conic (pairs {l,l}):",on_conic)
# bitangent contacts of the quartic
um=u; ul=[x.subs(m,l) for x in u]
cr=[cancel(expand(ul[1]*um[2]-ul[2]*um[1])/(l-m)),cancel(expand(ul[2]*um[0]-ul[0]*um[2])/(l-m))]
res=factor_list(resultant(Poly(cr[0],m),Poly(cr[1],m),m))
print("candidate bitangent-contact factors:",[(p,e) for p,e in res[1]])
F=Fsym(K)
D=factor(discriminant(Poly(F,m),m)); print("branch points (common tangents) polynomial:",D)
W=factor(Matrix([f,[diff(x,l) for x in f],[diff(x,l,2) for x in f]]).det()); print("flexes of quartic:",W)
print("F(2,3), F(1,6):",F.subs({l:2,m:3}),F.subs({l:1,m:6}))
# flex residuals: tangent at flex meets curve again at one point
rr=[z for z in r]
flexpoly=[p for p,e in factor_list(W)[1] if degree(p,l)==4][0]
A_,B_,C_=r
# residual quadratic at flex mu has root mu itself; other root = flex residual: sum = -B/A => other = -B/A - mu
other=cancel(-B_/A_-m)
resid=factor(resultant(Poly(numer(together(l-other)),m),Poly(flexpoly.subs(l,m),m),m)); print("flex-residual polynomial:",resid)
