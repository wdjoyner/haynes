from sympy import *
from c2 import Kcurve, Fsym
l,m,s1,s2,x0,x1,x2=symbols('lambda mu sigma1 sigma2 x0 x1 x2')
print("=== trinodal quartic f=(q2q3,q1q3,q1q2) ===")
q1=(l-1)*(l-4); q2=(l+1)*(l-2); q3=(l+3)*(l-5)      # nodal parameter pairs {1,4},{-1,2},{-3,5}
f=[expand(q2*q3),expand(q1*q3),expand(q1*q2)]
Ks,r,u=Kcurve(f); K=Ks[0]; print("class:",max(degree(x,m) for x in u)," deg K:",Poly(K,s1,s2).total_degree(), " residual coeff degrees:",[degree(z,m) for z in r])
print("K4:",K)
Kh=Poly(K,s1,s2).homogenize(x0).as_expr()
G=[diff(Kh,z) for z in (x0,s1,s2)]
for pair in ((1,4),(-1,2),(-3,5)):
    pt={x0:1,s1:pair[0]+pair[1],s2:pair[0]*pair[1]}
    print(" pair",pair,": K=",Kh.subs(pt)," grad=",[g.subs(pt) for g in G], end="")
    # tangent line to conic at lam: s2 = lam*s1 - lam^2 ; restrict K to it: should have double root besides the node
    for lam in pair:
        t=symbols('t'); restr=factor(K.subs({s1:t,s2:lam*t-lam**2})); print(" | tangent at",lam,":",restr,end="")
    print()
F=Fsym(K); D=factor(discriminant(Poly(F,m),m)); print("branch polynomial:",D)
W=factor(Matrix([f,[diff(x,l) for x in f],[diff(x,l,2) for x in f]]).det()); print("flexes:",W)
print("K ∩ conic:",factor(K.subs({s1:2*l,s2:l**2})))
print("=== four-cusped quintic (dual of Gough quartic), (a,b,c)=(1,2,3) ===")
a,b,c=1,2,3
th=[-a*l**5+l**4*(4*a*b+c)-2*l**3*(2*a*b**2+a*c+2*b*c)+2*c*l**2*(2*a*b+2*b**2+c)-c**2*l*(a+4*b)+c**3,
    b*l**5-l**4*(4*a*b+c)+2*l**3*(2*a**2*b+2*a*c+b*c)-2*c*l**2*(2*a**2+2*a*b+c)+c**2*l*(4*a+b)-c**3,
    (a-b)*(l**5-c*l**3)]
Ks,r,u=Kcurve(th); K=Ks[0]; print("K4:",K)
Kh=Poly(K,s1,s2).homogenize(x0).as_expr()
sing=solve_poly_system([diff(Kh,z).subs(x0,1) for z in (x0,s1,s2)],s1,s2)
print("finite singular points:",sing)
print("singular at infinity:",solve_poly_system([diff(Kh,z).subs({x0:0,s1:1}) for z in (x0,s1,s2)],s2), solve_poly_system([diff(Kh,z).subs({x0:0,s2:1}) for z in (x0,s1,s2)],s1))
# nature of singular point (-1,0,c) i.e. affine (s1,s2)=(0,-c)
sh=expand(K.subs({s2:s2-c}))
print("lowest-order part at (0,-c):",factor(Poly(sh,s1,s2).as_expr().as_poly(s1,s2).termwise(lambda mon,co: co if sum(mon)==2 else 0).as_expr()))
print("K ∩ conic:",factor(K.subs({s1:2*l,s2:l**2})))
