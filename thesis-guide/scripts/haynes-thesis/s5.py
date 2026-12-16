from common import *
al,l0=symbols('alpha lambda0')
f=[lam**2-al*lam+1, lam**2*(lam**2-al*lam+1), lam**2]
u=line_eq(f); print("u:",u)
g=gcd(gcd(u[0],u[1]),u[2]); rho=[cancel(x/g) for x in u]; print("common factor:",g," rho_u:",[factor(r) for r in rho])
th=[-lam**3*(2*lam-al), al*lam-2, 2*(lam**2-al*lam+1)**2]
print("thesis rho_u proportional:", [simplify(r/t) for r,t in zip(rho,th)])
# Plucker: cusps = common zeros of u (incl infinity)
print("deg of u's:",[degree(x,lam) for x in u], " -> class = 6 - #cusps")
v=[t.subs(lam,l0) for t in th]
Q1=expand(v[1]*th[0]-v[0]*th[1]); Q2=expand(v[2]*th[1]-v[1]*th[2])
P1=cancel(Q1/(lam-l0)); P2=cancel(Q2/(lam-l0))
print("P1 (true):",collect(expand(P1),lam,factor))
print("P2 (true):",collect(expand(P2),lam,factor))
P1th=(4-2*al*l0)*lam**3+(-2*al*l0**2+(al**2+4)*l0**2-2*al)*lam**2+(-al*l0**3+(al**2+4)*l0**2-2*al*l0)*lam+4*l0**3-2*al*l0**2
P2th=(2-al*l0)*lam**3+(-al*l0**2+2*(al**2+1)*l0-4*al)*lam**2+(-al*l0**3+2*(al**2+1)*l0**2-al*(al**2+6)*l0+2*(al**2+2))*lam+(2*l0**3-4*al*l0**2+2*(al**2+2)*l0-3*al)
for nm,Pt,Pth in (("P1",P1,P1th),("P2",P2,P2th)):
    r=[simplify(Poly(expand(Pt),lam).coeff_monomial(lam**k)/Poly(expand(Pth),lam).coeff_monomial(lam**k)) for k in range(3,-1,-1)]
    print(nm,"true/thesis coefficient ratios:",r)
    print("   diff with best scaling:", [factor(x) for x in Poly(expand(Pt*Poly(expand(Pth),lam).LC()-Pth*Poly(expand(Pt),lam).LC()),lam).all_coeffs()])
J=jac(P1,P2)
Jth=3*al*(2-al*l0)*lam**4+(2*(2-al*l0)*(3*al*l0-2*al**2-4))*lam**3+((2*al**3+22*al)*l0**2-(al**4+18*al**2+32)*l0+(2*al**3+22*al))*lam**2+(2*(2*l0-al)*(3*al-2*al**2*l0-4*l0))*lam+3*al*l0*(2*l0-al)
print("J true factor:",factor(J))
print("J thesis factor:",factor(Jth))
f1=(al*l0-2)*lam**2+(2*al*l0**2-(al**2+4)*l0+2*al)*lam-2*l0**2+al*l0
f2=-3*al*lam**2+(al**2+8)*lam-3*al
print("J_true/(f1 f2):",factor(cancel(J/(f1*f2))))
print("J_thesis/(f1 f2):",factor(cancel(Jth/(f1*f2))), " ; thesis J - (-f1*f2):",factor(expand(Jth+f1*f2)))
# residual intersections
LR=expand(sum(vi*fi for vi,fi in zip(v,f)))
print("L∩R quartic:",collect(LR,lam,factor))
LRth=(al*l0-2)*lam**4+(-al**2*l0+2*al)*lam**3+(2*al**2*l0**2-3*al*l0**3-3*al*l0+4*l0**2)*lam**2+(-al**2*l0**3+2*al*l0**4)*lam+al*l0**3-2*l0**4
print(" thesis quartic matches:",expand(LR-LRth)==0, [factor(c) for c in Poly(expand(LR-LRth),lam).all_coeffs()])
print(" L∩R/(lam-l0)^2 == f1:",simplify(cancel(LR/(lam-l0)**2)-f1)==0)
# inflexions: Wronskian
W=Matrix([f,[diff(x,lam) for x in f],[diff(x,lam,2) for x in f]]).det()
print("Wronskian:",factor(W))
# D invariants
def Dij(g,h):
    A1,B1,C1=[Poly(g,lam).coeff_monomial(lam**k) for k in (2,1,0)]; A2,B2,C2=[Poly(h,lam).coeff_monomial(lam**k) for k in (2,1,0)]
    return expand(A1*C2+A2*C1-2*(B1/2)*(B2/2))
D11,D22,D12=Dij(f1,f1),Dij(f2,f2),Dij(f1,f2)
D11th=-2*al**2*l0**4+2*al*(al**2+2)*l0**3+al**2/2*(-al**2-12)*l0**2+2*al*(al**2+2)*l0-2*al**2
D22th=-Rational(1,2)*(al**4-20*al**2+64)
D12th=-al*l0**2*(al**2+2)+l0/2*(al**4+32)-al*(al**2+2)
print("D11 ok:",expand(D11-D11th)==0, "D22 ok:",expand(D22-D22th)==0,"D12 ok:",expand(D12-D12th)==0)
print(" D11 true:",collect(D11,l0,factor)); print(" D12 true:",collect(D12,l0,factor)); print(" D12 - thesis:",factor(D12-D12th), " D11-thesis:",factor(D11-D11th))
# true invariant of pencil
r0=R0(P1,P2); i2,i3=I2I3(J)
print("R0:",r0); print("I2(J):",i2); print("I2/R0^2:",simplify(i2/r0**2)); print("I3(J):",i3)
print("I2 in D's:", simplify(i2 - (D12**2+3*D11*D22)/12*0) if False else factor(i2), )
x,y,z=symbols('x y z')
print(" I2(f1 f2) ?= (D12^2 + 3 D11 D22)/c :", factor(simplify((D12**2+3*D11*D22)/I2I3(f1*f2)[0])), factor(simplify((D12**2-D11*D22))) )
print(" I3(f1 f2):",factor(I2I3(f1*f2)[1]), " vs D12*(D12^2-9 D11 D22):",factor(simplify(D12*(D12**2-9*D11*D22)/I2I3(f1*f2)[1])))
