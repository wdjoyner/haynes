from sympy import *
from common import I2I3, R0, jac
l,m=symbols('l m'); lam=symbols('lambda')
al,be=Integer(3),Integer(-2); mq=6*m**2-m+6
red=lambda e: rem(expand(e),mq,m)
f=[(l-1)**2*(l-al),l*(l-1)**2*(l-be),l**2]; d=[diff(x,l) for x in f]
u=[cancel((f[1]*d[2]-f[2]*d[1])/(l-1)),cancel((f[2]*d[0]-f[0]*d[2])/(l-1)),cancel((f[0]*d[1]-f[1]*d[0])/(l-1))]
a=[red(x.subs(l,m)) for x in u]
cubs=[]
for x in ([a[1],-a[0],0],[0,a[2],-a[1]]):
    q=expand(sum(xi*ui for xi,ui in zip(x,u))); q=sum(red(c)*l**k for (k,),c in Poly(q,l).terms())
    qq,r=div(Poly(q,l),Poly(mq.subs(m,l),l)); cubs.append(sum(red(c)*lam**k for (k,),c in qq.terms()))
P1=2*lam**3-(be+1)*lam**2-(be+1)*lam+2*al; P2=2*lam**3-(be+2)*lam**2-(be+2)*lam+4*al
J=jac(P1,P2); Jp=jac(*cubs); Jp=sum(red(c)*lam**k for (k,),c in Poly(Jp,lam).terms())
# proportional?
c0=Poly(J,lam).all_coeffs(); c1=Poly(Jp,lam).all_coeffs()
print("J' x J cross terms (0 => proportional):",[red(c1[i]*c0[0]-c1[0]*c0[i]) for i in range(5)])
def t_of(Pa,Pb):
    i2,i3=I2I3(jac(Pa,Pb)); r=R0(Pa,Pb); return i3, r
i3,r=t_of(P1,P2); print("L : t =",Rational(i3)/Rational(r)**3)
i3p,rp=t_of(*cubs)
# t' = i3p/rp^3 in Q(m): compute via inverse mod mq
num=red(i3p); den=red(expand(rp**3)); 
inv=invert(Poly(den,m),Poly(mq,m)); print("L': t =",red(num*inv.as_expr()))
