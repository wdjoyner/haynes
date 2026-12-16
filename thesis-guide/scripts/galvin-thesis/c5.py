from sympy import *
from c2 import Kcurve, Fsym
l,m,s1,s2,x0,x1,x2=symbols('lambda mu sigma1 sigma2 x0 x1 x2')
a,b,c=symbols('a b c')
# Galvin family: cubic (corrected coefficient of x2^3)
Kg=-4*((a-b)**2-c)*x2**3+c**3*x0*x1**2+4*c*((a+b)**2-c)*x0*x2**2+3*c**2*x1**2*x2-4*c*(a+b)*x1*x2**2-4*c**2*(a+b)*x0*x1*x2
pt={a:Rational(5,2),b:Rational(7,2),c:6}
mons=[(i,j) for i in range(4) for j in range(4-i)]
vec=lambda E:[Poly(expand(E),x0,x1,x2).coeff_monomial(x1**i*x2**j*x0**(3-i-j)) for (i,j) in mons]
K0=Kg.subs(pt)
X=[lambda E: 2*x0*diff(E,x1)+x1*diff(E,x2), lambda E: x1*diff(E,x1)+2*x2*diff(E,x2), lambda E: -x1*diff(E,x0)-2*x2*diff(E,x1)]
rows=[vec(K0)]+[vec(diff(Kg,v).subs(pt)) for v in (a,b,c)]+[vec(Xi(K0)) for Xi in X]
M=Matrix(rows); print("Galvin family + PGL2 orbit: rank",M.rank(),"(6 = projective dimension 5)")
# check these lie in kernel of the conditions' Jacobian (p-part): reuse c4
import c4
ker=c4.Jm.nullspace(); Kp=Matrix([list(k[:10]) for k in ker])
print("family tangent vectors inside solution tangent space:", Matrix.vstack(Kp,M).rank()==Kp.rank(), " (rank of solution p-tangent space:",Kp.rank(),")")
# quintic dual to the same quartic: K4
A_,B_,C_=Rational(5,2),Rational(7,2),6
f=[l**2*(l**2-2*A_*l+C_), l**2*(l**2-2*B_*l+C_), (l**2-2*A_*l+C_)*(l**2-2*B_*l+C_)]
d=[diff(x,l) for x in f]; u=[f[1]*d[2]-f[2]*d[1], f[2]*d[0]-f[0]*d[2], f[0]*d[1]-f[1]*d[0]]; g=gcd(gcd(u[0],u[1]),u[2]); Q5=[expand(cancel(z/g)) for z in u]
Ks,r,uu=Kcurve(Q5); K=Ks[0]; print("K4 for dual quintic:",K)
Kh=Poly(K,s1,s2).homogenize(x0).as_expr()
print(" singular finite:",solve_poly_system([diff(Kh,z).subs(x0,1) for z in (x0,s1,s2)],s1,s2))
print(" K∩conic:",factor(K.subs({s1:2*l,s2:l**2})))
sh=expand(K.subs({s2:s2-6})); print(" tangent cone at (0,-6):",factor(sum(co*s1**i*s2**j for (i,j),co in Poly(sh,s1,s2).terms() if i+j==2)), " lower terms:",[co for (i,j),co in Poly(sh,s1,s2).terms() if i+j<2])
# lemniscate of Bernoulli
f=[l+l**3,l-l**3,1+l**4]
Ks,r,uu=Kcurve(f); print("lemniscate: class",max(degree(z,m) for z in uu)," K factors:",[factor(k) for k in Ks])
