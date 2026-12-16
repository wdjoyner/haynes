from sympy import *
import itertools
l=symbols('lambda')
Q1=2*l**5-6*l**4+3*l**3+9*l**2-15*l+5
Q2=4*l**5-20*l**4+30*l**3-35*l+25
HA=l**3-2*l**2; HB=6*l**3-24*l**2+29*l-15
FA=4*l**4-10*l**3-5*l+20; FB=2*l**4-7*l**3+11*l**2-10*l+5
def wr(a,b): return expand(a*diff(b,l)-b*diff(a,l))
print("J:",factor(wr(Q1,Q2)))
for name,H in (("H_A",HA),("H_B",HB)):
    net=[Q1,Q2,H]
    M=Matrix([[Poly(x,l).coeff_monomial(l**k) for k in range(6)] for x in net]); 
    u=[wr(net[1],net[2]),wr(net[2],net[0]),wr(net[0],net[1])]      # cross product = point curve R
    g=gcd(gcd(u[0],u[1]),u[2]); R=[expand(cancel(x/g)) for x in u]
    d=[diff(x,l) for x in R]; c=[R[1]*d[2]-R[2]*d[1],R[2]*d[0]-R[0]*d[2],R[0]*d[1]-R[1]*d[0]]
    g2=gcd(gcd(c[0],c[1]),c[2])
    print(name,": net rank",M.rank(),"| common factor of the three Wronskians:",factor(g),
          "| reconstructed curve: order",max(degree(x,l) for x in R),", cusp polynomial",factor(g2),
          ", class",max(degree(cancel(x/g2),l) for x in c))
    # in-net test: is H in the net {T_x} of Haynes's own curve?
a,b,c_=2,-3,5; q=a*l**2+2*b*l+c_
u1=-2*l**2*((a+b)*l+b+c_); print("u1 of Haynes's system:",factor(u1)," = 2*H_A:",expand(u1-2*HA)==0)
# 70 quadruples mod 439
p=439
J=Poly(wr(Q1,Q2),l,modulus=p); roots=[r for r in range(p) if J.eval(r)%p==0]
print("roots of J mod 439:",roots, "(need 8 distinct; leading coeff nonzero:",J.LC()%p!=0,")")
def tau(r):
    # functional g -> (g(r) Q1'(r) - g'(r) Q1(r)) on monomial basis l^k, k=0..5, mod p
    q1=int(Q1.subs(l,r))%p; dq1=int(diff(Q1,l).subs(l,r))%p
    return [ (pow(r,k,p)*dq1 - (k*pow(r,k-1,p) if k>0 else 0)*q1)%p for k in range(6)]
T={r:tau(r) for r in roots}
FAp=Poly(FA,l,modulus=p); FBp=Poly(FB,l,modulus=p)
dep=[]
for S in itertools.combinations(roots,4):
    M=Matrix([T[r] for r in S]).applyfunc(lambda x: x%p)
    # rank mod p
    rk=M.rank(iszerofunc=lambda x: x%p==0) if False else None
    from sympy.polys.matrices import DomainMatrix
    rk=DomainMatrix.from_Matrix(M).convert_to(GF(p)).rank()
    if rk<4: dep.append(S)
print("dependent quadruples:",dep)
print("roots of flex factor:",[r for r in roots if FAp.eval(r)%p==0]," roots of L∩R factor:",[r for r in roots if FBp.eval(r)%p==0])
