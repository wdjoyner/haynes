from common import *
import itertools
def study(Q1,Q2,deg,label):
    """pencil of binary forms of degree deg. apolar system = (deg-1)-dim space; hyperosculating elements l_p^(deg-1) m at Jacobian roots."""
    n=deg
    def ncoef(P): 
        p=Poly(P,lam); return [p.coeff_monomial(lam**(n-i))/binomial(n,i) for i in range(n+1)]
    r1,r2=ncoef(Q1),ncoef(Q2)
    # apolar pairing <f,g> = sum (-1)^i C(n,i) a_i b_{n-i}
    Mat=Matrix([[(-1)**i*binomial(n,i)*r[i] for i in range(n,-1,-1)] for r in (r1,r2)])  # acts on (b_0..b_n)
    ns=Mat.nullspace()
    J=Poly(jac(Q1,Q2),lam)
    print(label,": Jacobian factors:",factor(J.as_expr()))
    roots=J.nroots(n=40,maxsteps=200)
    import mpmath as mp
    mp.mp.dps=40
    NS=mp.matrix([[mp.mpf(Rational(x)) for x in v] for v in ns])   # (n-1) x (n+1), rows basis of apolar space in b-coords
    taus=[]
    for p in roots:
        p=mp.mpc(complex(p).real,complex(p).imag) if False else mp.mpmathify(p)
        # forms (lam-p)^(n-1) * (lam - m): 2-dim space spanned by (lam-p)^n and (lam-p)^(n-1); find the combination lying in apolar space
        def bcoef(poly):  # mp coefficient list high->low to normalized b_i
            return [poly[i]/mp.binomial(n,i) for i in range(n+1)]
        e1=bcoef(mp.taylor(lambda x:(x-p)**n,0,n)[::-1])
        e2=bcoef(([0]+mp.taylor(lambda x:(x-p)**(n-1),0,n-1)[::-1]))
        # condition: apolar to Q1 (then automatically to Q2 at Jacobian root)
        pair=lambda r,bb: sum((-1)**i*mp.binomial(n,i)*mp.mpf(Rational(r[i]))*bb[n-i] for i in range(n+1))
        c1,c2=pair(r1,e1),pair(r1,e2)
        tau=[c2*x-c1*y for x,y in zip(e1,e2)]
        chk=abs(pair(r2,tau))/ (abs(c1)+abs(c2))
        taus.append((p,tau,chk))
    print("   max |<Q2,tau>| (should be 0):",mp.nstr(max(t[2] for t in taus),3))
    res=[]
    for S in itertools.combinations(range(len(taus)),n-1):
        A=mp.matrix([taus[i][1] for i in S])
        s=mp.svd_c(A,compute_uv=False)
        res.append((abs(s[n-2])/abs(s[0]),S))
    res.sort()
    print("   smallest relative singular values over all %d-subsets of the %d hyperosculating elements:"%(n-1,len(taus)))
    for v,S in res[:4]: print("     ",mp.nstr(v,5),[mp.nstr(taus[i][0],6) for i in S])
    return taus
# Section 7 pencil (dual picture: tricuspidal quartic, point P=(a1,a2,a3))
A1,A2,A3=2,3,7
Q1=expand(A2*(lam-1)**2-A1*lam**2); Q2=expand(A2*lam**2*(lam-1)**2-A3*lam**2)
study(Q1,Q2,4,"Sec.7 pencil, P=(2,3,7)")
# random pencil of quartics for comparison
study(lam**4+2*lam**3-lam+5, 3*lam**4-lam**2+7*lam+1,4,"random quartic pencil")
# Section 8 pencil
a,b,c=2,-3,5
Q1=expand(a*lam**5-3*a*lam**4+(a-2*b-c)*lam**3+(c-2*b-a)*lam**2-3*c*lam+c)
Q2=expand(a**2*lam**5+(4*a*b+a**2)*lam**4+(4*a*b+4*b**2+2*a*c+2*b+2*a)*lam**3+(4*b*c+4*b**2+2*a*c+2*b+2*c)*lam**2+(4*b*c+c**2)*lam+c**2)
taus=study(Q1,Q2,5,"Sec.8 pencil, (a,b,c)=(2,-3,5)")
f=[(lam-1)**2*(a*lam**2+2*b*lam+c), lam*(lam-1)**2, lam*(a*lam**2+2*b*lam+c)]
W=factor(Matrix([f,[diff(x,lam) for x in f],[diff(x,lam,2) for x in f]]).det()); print("   flexes of R (Wronskian):",W)
print("   flex parameters:",[N(r,8) for r in Poly(W/ (lam-1)**2,lam).nroots()] )
study(lam**5+2*lam**3-lam+5, 3*lam**5-lam**2+7*lam+1,5,"random quintic pencil")
