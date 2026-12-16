from sympy import *
l,m,x0,x1,x2=symbols('lambda mu x0 x1 x2')
mons=[(i,j) for i in range(4) for j in range(4-i)]          # x1^i x2^j x0^(3-i-j)
P=symbols('p0:10')
Kgen=sum(P[k]*x1**i*x2**j*x0**(3-i-j) for k,(i,j) in enumerate(mons))
Fgen=Kgen.subs({x0:1,x1:l+m,x2:l*m})
# Galvin point
K0=27*x1**2*x2+54*x1**2*x0-36*x1*x2**2-216*x1*x2*x0+5*x2**3+180*x2**2*x0
p0={P[k]:Poly(K0,x0,x1,x2).coeff_monomial(x1**i*x2**j*x0**(3-i-j)) for k,(i,j) in enumerate(mons)}
F0=Fgen.subs(p0)
def dbl(lam):
    c=factor_list(F0.subs(l,lam))[1]; r=[solve(p,m)[0] for p,e in c if e==2]; return r[0]
nu,a1,a2,b1,b2,c1,c2,d1,d2=symbols('nu a1 a2 b1 b2 c1 c2 d1 d2')
eqs=[diff(Kgen,z).subs({x0:1,x1:2*nu,x2:nu**2}) for z in (x0,x1,x2)]
def block(L1,L2,M1,M2):
    Fm=diff(Fgen,m)
    return [Fgen.subs({l:L1,m:L2}),Fgen.subs({l:L1,m:M1}),Fm.subs({l:L1,m:M1}),Fgen.subs({l:L2,m:M2}),Fm.subs({l:L2,m:M2})]
eqs+=block(a1,a2,b1,b2)+block(c1,c2,d1,d2)
aux={nu:0,a1:2,a2:3,b1:dbl(2),b2:dbl(3),c1:1,c2:6,d1:dbl(1),d2:dbl(6)}
print("double correspondents of 2,3,1,6:",aux[b1],aux[b2],aux[d1],aux[d2])
pt={**p0,**aux}
print("equations vanish at Galvin point:",all(e.subs(pt)==0 for e in eqs))
V=list(P)+list(aux.keys())
Jm=Matrix([[diff(e,v).subs(pt) for v in V] for e in eqs])
print("Jacobian size",Jm.shape," rank",Jm.rank())
Ja=Jm[:,10:]; print("rank wrt auxiliary unknowns:",Ja.rank(), "(9 = aux isolated)")
ker=Jm.nullspace(); print("kernel dim (incl. scaling of p):",len(ker)," => projective dimension of solution set:",len(ker)-1)
# drop conditions one at a time: (a) only + one (b)
for name,sub in (("(a) alone",eqs[:3]),("(a)+(b1)",eqs[:8]),("(a)+(b2)",eqs[:3]+eqs[8:])):
    vs=[v for v in V if any(e.has(v) for e in sub)]
    Js=Matrix([[diff(e,v).subs(pt) for v in vs] for e in sub]); print(name,": solution set proj. dim =",len(vs)-Js.rank()-1 - (len([v for v in vs if v not in P]) - len([v for v in vs if v not in P])), " (vars",len(vs),"rank",Js.rank(),") -> p-dim:", 10-1-(Js.rank()-len([v for v in vs if v not in P])))
