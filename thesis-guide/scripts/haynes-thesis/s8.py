from common import *
import random
a,b,c,mu=symbols('a b c mu')
q=a*lam**2+2*b*lam+c
f=[(lam-1)**2*q, lam*(lam-1)**2, lam*q]
u=line_eq(f); print("u:",u)
uth=[-2*lam**2*(lam-1)*((a+b)*lam+b+c),(lam-1)*(lam+1)*q**2,(lam-1)**4*(c-a*lam**2)]
print("thesis u ok:",[simplify(x-y)==0 for x,y in zip(u,uth)])
d=[diff(x,lam) for x in f]
print("f1' ok:",expand(d[0]-2*(lam-1)*(2*a*lam**2+(3*b-a)*lam-b+c))==0," f2' ok:",expand(d[1]-(lam-1)*(3*lam-1))==0," f3' ok:",expand(d[2]-(3*a*lam**2+4*b*lam+c))==0)
rho=[cancel(x/(lam-1)) for x in uth]
E1=expand(rho[0]-rho[2]); E2=expand(rho[0]-rho[1])
Q1th=a*lam**5-3*a*lam**4+(a-2*b-c)*lam**3+(c-2*b-a)*lam**2-3*c*lam+c
Q2th=a**2*lam**5+(4*a*b+a**2)*lam**4+(4*a*b+4*b**2+2*a*c+2*b+2*a)*lam**3+(4*b*c+4*b**2+2*a*c+2*b+2*c)*lam**2+(4*b*c+c**2)*lam+c**2
print("Q1 ok (u1-u3 = Q1):",expand(E1-Q1th)==0, "  Q2 ok (u1-u2 = -Q2):",expand(E2+Q2th)==0)
# --- combinants of bidegree (2,2): self-apolarity of Jacobian (octavic) and of third transvectant (quartic)
x,y=symbols('x y')
def homog(P,n): return expand(y**n*P.subs(lam,x/y))
def transvectant(F,G,m,n,r):
    return expand(sum((-1)**i*binomial(r,i)*diff(F,x,r-i,y,i)*diff(G,x,i,y,r-i) for i in range(r+1))*factorial(m-r)*factorial(n-r)/(factorial(m)*factorial(n)))
def selfapolar(F,n): return transvectant(F,F,n,n,n)
def combs(Q1,Q2):
    F,G=homog(Q1,5),homog(Q2,5)
    Jc=transvectant(F,G,5,5,1); T3=transvectant(F,G,5,5,3); T5=transvectant(F,G,5,5,5)
    return selfapolar(Jc,8), selfapolar(T3,4), T5**2
c1,c2,c3=combs(Q1th,Q2th)
print("self-apolarity of J (identically zero?):",c1==0," ; of (Q1,Q2)^3:",c2==0)
print("  degrees in (a,b,c):",Poly(c1,a,b,c).total_degree(),Poly(c2,a,b,c).total_degree())
print("  proportional? c1*c2' - ... :", factor(c1)!=0 and simplify(c1/c2).is_number)
# general pencil: Plucker relation among the three quadratic invariants
random.seed(7)
rows=[]
for _ in range(4):
    A=sum(random.randint(-5,5)*lam**i for i in range(6)); B=sum(random.randint(-5,5)*lam**i for i in range(6))
    rows.append(list(combs(A,B)))
M=Matrix(rows); print("rank of [J-selfapolar, T3-selfapolar, (f,g)^5 ^2] on random pencils:",M.rank()," nullspace (Plucker relation):",M.nullspace())
# on the Haynes family: any linear combination vanishing?
pts=[(1,2,3),(2,-1,5),(3,1,-2),(1,1,4),(-2,3,1)]
M2=Matrix([[cc.subs({a:p[0],b:p[1],c:p[2]}) for cc in (c1,c2)] for p in pts])
print("rank of [c1,c2] on 5 members of Haynes's family:",M2.rank(), "(2 => no linear combination vanishes)")
# --- parameter count: dimension of the family of pencils mod PGL2
def pencil_rows(vals,with_mu):
    sub={a:vals[0],b:vals[1],c:vals[2]}
    ff=[(lam-1)**2*q, lam*(lam-1)**2, (mu if with_mu else 1)*lam*q]
    uu=line_eq(ff); r=[cancel(z/(lam-1)) for z in uu]
    return [expand(r[0]-r[2]), expand(r[0]-r[1])]
def tangent_rank(with_mu):
    pars=[a,b,c]+([mu] if with_mu else [])
    Q=pencil_rows(None,with_mu) if False else None
    ff=[(lam-1)**2*q, lam*(lam-1)**2, (mu if with_mu else 1)*lam*q]
    uu=line_eq(ff); r=[cancel(z/(lam-1)) for z in uu]; Qs=[expand(r[0]-r[2]),expand(r[0]-r[1])]
    pt={a:2,b:-3,c:5,mu:7}
    co=lambda P:[Poly(P,lam).coeff_monomial(lam**k) for k in range(6)]
    base=[Matrix(co(Qi.subs(pt))) for Qi in Qs]
    # tangent vectors: parameter derivatives and sl2 vector fields d/dl, l d/dl - (5/2), l^2 d/dl - 5 l ; as maps Pi -> S^5/Pi
    vecs=[]
    for p in pars: vecs.append([Matrix(co(diff(Qi,p).subs(pt)+0*lam**5)) for Qi in Qs])
    for X in (lambda P: diff(P,lam), lambda P: lam*diff(P,lam), lambda P: expand(lam**2*diff(P,lam)-5*lam*P)):
        vecs.append([Matrix(co(expand(X(Qi.subs(pt)))+0*lam**5)) for Qi in Qs])
    # quotient by Pi: complete base to basis, take coordinates
    B=Matrix.hstack(base[0],base[1]); comp=[Matrix([1 if i==j else 0 for i in range(6)]) for j in range(6)]
    full=B
    for e in comp:
        if Matrix.hstack(full,e).rank()>full.cols: full=Matrix.hstack(full,e)
    inv=full.inv()
    T=Matrix([list((inv*v[0])[2:])+list((inv*v[1])[2:]) for v in vecs])
    return T.rank(), T[:len(pars),:].rank()
print("dim of (family + PGL2-orbit) in Gr(2,6) [expected 7 for a hypersurface]: thesis normal form (a,b,c):",tangent_rank(False)," ; with extra modulus mu:",tangent_rank(True))
