from common import *
al,be=symbols('alpha beta')
f=[(lam-1)**2*(lam-al), lam*(lam-1)**2*(lam-be), lam**2]
u=line_eq(f); print("u:",u)
uth=[lam**2*(lam-1)*(be+be*lam-2*lam**2), lam*(lam-1)*(lam**2+lam-2*al), (lam-1)**3*(lam**3-(2*al+1)*lam**2+(al*be+2*al)*lam-al*be)]
print("thesis u ok:",[simplify(a-b)==0 for a,b in zip(u,uth)])
rho=[cancel(x/(lam-1)) for x in u]
E1=cancel(expand(rho[0]+rho[1])/lam); E2=cancel(expand(rho[0]+2*rho[1])/lam)
P1=2*lam**3-(be+1)*lam**2-(be+1)*lam+2*al; P2=2*lam**3-(be+2)*lam**2-(be+2)*lam+4*al
print("P1 ok:",expand(E1+P1)==0," P2 ok:",expand(E2+P2)==0, " (deg of rho1+rho2:",degree(expand(rho[0]+rho[1]),lam),"-> root at infinity)")
J=jac(P1,P2); print("J:",factor(J))
print("quartic coeffs a,b,c,d,e:",quartic_norm(J/2))
i2,i3=I2I3(J/2); print("I2:",i2," I3:",i3, " I2^3/I3^2:",factor(i2**3/i3**2))
B=6*al*be+al*be**2+be-4*al**2
print(" I3 == -(alpha/4)*B:",simplify(i3+al*B/4)==0)
W=Matrix([f,[diff(x,lam) for x in f],[diff(x,lam,2) for x in f]]).det()
print("Wronskian (flexes):",factor(W))
r0=R0(P1,P2); print("R0:",r0," I2(J)/R0^2:",simplify(I2I3(J)[0]/r0**2)," t=I3(J)/R0^3:",factor(I2I3(J)[1]/r0**3))
# the other double tangent
import sympy as sp
a0,b0=Rational(3),Rational(-2)
fs=[x.subs({al:a0,be:b0}) for x in f]
us=[cancel(x.subs({al:a0,be:b0})/(lam-1)) for x in u]
# bitangent: line coords equal at two parameters: u(l)xu(m)=0 ; solve via resultant of cross products
m=symbols('m')
um=[x.subs(lam,m) for x in us]
cr=[cancel(expand(us[1]*um[2]-us[2]*um[1])/(lam-m)), cancel(expand(us[2]*um[0]-us[0]*um[2])/(lam-m)), cancel(expand(us[0]*um[1]-us[1]*um[0])/(lam-m))]
G=groebner(cr+[symbols('w')*(lam-m)-1],symbols('w'),lam,m,order='lex')
elim=[g for g in G.exprs if not g.has(symbols('w'))]
pm=[g for g in elim if not g.has(lam)]
print("eliminant in m:",[factor(g) for g in pm])
