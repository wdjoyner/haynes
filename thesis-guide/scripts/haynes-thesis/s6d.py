from sympy import *
from common import *
import random
# invariance of t=I3(J)/R0^3 under GL2 x GL2
random.seed(1)
c=[Rational(random.randint(-9,9)) for _ in range(8)]
P1=sum(c[i]*lam**(3-i) for i in range(4)); P2=sum(c[4+i]*lam**(3-i) for i in range(4))
t=lambda A,B: I2I3(jac(A,B))[1]/R0(A,B)**3
a,b,cc,d=2,3,-1,5
h=lambda P: expand(cancel(P.subs(lam,(a*lam+b)/(cc*lam+d))*(cc*lam+d)**3))
Q1=h(3*P1-2*P2); Q2=h(P1+7*P2)
print("t invariant under change of basis + Mobius:",t(P1,P2),t(Q1,Q2), " ; I2(J)/R0^2 =",I2I3(jac(P1,P2))[0]/R0(P1,P2)**2)
# direct numeric equivalence test of the two bitangent pencils (alpha=3,beta=-2)
import mpmath as mp, equiv
mp.mp.dps=40
m0=mp.polyroots([6,-1,6])[0]
al,be=3,-2
l=symbols('l'); f=[(l-1)**2*(l-al),l*(l-1)**2*(l-be),l**2]; dd=[diff(x,l) for x in f]
u=[cancel((f[1]*dd[2]-f[2]*dd[1])/(l-1)),cancel((f[2]*dd[0]-f[0]*dd[2])/(l-1)),cancel((f[0]*dd[1]-f[1]*dd[0])/(l-1))]
U=[[mp.mpf(int(x)) for x in Poly(x,l).all_coeffs()] for x in u]; U=[[mp.mpf(0)]*(6-len(x))+x for x in U]
av=[mp.polyval(x,m0) for x in U]; m1=mp.conj(m0)
cubs=[]
for x in ([av[1],-av[0],0],[0,av[2],-av[1]]):
    q=[sum(x[i]*U[i][j] for i in range(3)) for j in range(6)]
    while abs(q[0])<1e-30: q=q[1:]
    r=mp.polyroots(q,maxsteps=500,extraprec=400)
    rest=[z for z in r if abs(z-m0)>1e-15 and abs(z-m1)>1e-15]
    assert len(rest)==3
    cubs.append([1,-(rest[0]+rest[1]+rest[2]),rest[0]*rest[1]+rest[0]*rest[2]+rest[1]*rest[2],-rest[0]*rest[1]*rest[2]])
P1=[2,-(be+1),-(be+1),2*al]; P2=[2,-(be+2),-(be+2),4*al]
print("direct test, pencil(L) vs pencil(L'): min residual over all Mobius maps matching Jacobian roots:",mp.nstr(equiv.equivalent((P1,P2),tuple(cubs)),5))
print("control, pencil(L) vs itself:",mp.nstr(equiv.equivalent((P1,P2),(P2,[x+y for x,y in zip(P1,P2)])),5))
