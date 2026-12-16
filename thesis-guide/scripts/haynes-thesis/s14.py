from common import *
# ---- Figure 1 ----
print("Table check (ArgI, ArgII) for nu, chi, n:")
ok=True
table = {5:{8:[(8,5),(7,3),(6,1)],7:[(7,5),(6,3),(5,1)],6:[(6,5),(5,3),(4,1)],5:[(5,5),(4,3),(3,1)],4:[(4,5),(3,3),(2,1)]},
         4:{6:[(5,3),(4,1),(3,None)],5:[(4,3),(3,1),(2,None)],4:[(3,3),(2,1),(1,None)],3:[(2,3),(1,1),(0,None)]},
         3:{4:[(2,1),(1,None)],3:[(1,1),(0,None)]}}
for nu,rows in table.items():
    for n,ents in rows.items():
        kappa=2*(n-1)-nu; theta=(n-1)*(n-2)//2-kappa
        assert kappa>=0 and theta>=0
        for chi,(aI,aII) in zip([2,1,0],ents):
            I=n*(n+3)//2-theta-2*kappa-8+chi; rho=nu-(2-chi); II=2*(rho-1)-3
            assert I==n+nu-7+chi
            if I!=aI or (aII is not None and II!=aII) or (aII is None and II>=0): ok=False; print("MISMATCH",nu,n,chi,I,II,aI,aII)
print(" all table entries agree:",ok, "; closed form I-II = n-nu+2-chi")
# ---- Section 4 ----
v1,v2,v3,k,c=symbols('v1 v2 v3 k c')
f=[lam**2*(lam-1)**2,(lam-1)**2,lam**2]
u=line_eq(f); print("S4 u:",u)
rho=[simplify(ui/(-2*lam*(lam-1))) for ui in u]; print("S4 rho_u:",[factor(r) for r in rho])
P1=v2+v1*lam**3; P2=-v3+v1*(lam-1)**3
J=jac(P1,P2); print("S4 J:",factor(J), collect(expand(J/(3*v1)),lam))
Jr=expand(J/(3*v1))
LR=expand(v1*f[0]+v2*f[1]+v3*f[2])
print("S4 J/(3v1) == section of R by L:", expand(Jr-LR)==0)
i2,i3=I2I3(Jr); print("S4 I2,I3:",i2,i3)
S=v1+v2+v3; p=v1*v2*v3
print("  I2 ok:",simplify(i2-S**2/12)==0," I3 ok:",simplify(i3-(54*p-S**3)/216)==0)
print("  disc ~ I2^3-27 I3^2 =",factor(i2**3-27*i3**2))
print("S4 R0(P1,P2) =",R0(P1,P2), "  (I2(J_full) vs R0^2):",factor(I2I3(J)[0]), )
# k formula
sc=symbols('sc',positive=True)
ksol=solve(Eq(3*sqrt(3)*S**3, sc*(54*p-S**3)).subs({S:symbols('SS')**Rational(1,3)*1,}),symbols('SS')) if False else None
print("  k(+) = 54 sqrt(c)/(3^(3/2)+sqrt(c)); at c=27:",simplify(54*sqrt(27)/(3*sqrt(3)+sqrt(27))))
print("  R's line eq satisfies S^3=27 p:",simplify((sum(rho))**3-27*rho[0]*rho[1]*rho[2])==0)
# singular members of S^3 = k p
F=S**3-k*p
G=groebner([F,diff(F,v1),diff(F,v2),diff(F,v3), v3-1],v1,v2,k,v3,order='lex')
print("  singular locus (chart v3=1):",[factor(g) for g in G.exprs])
G0=groebner([F,diff(F,v1),diff(F,v2),diff(F,v3), v2-1, v3],v1,v2,k,v3,order='lex'); print("  chart v3=0,v2=1:",G0.exprs)
