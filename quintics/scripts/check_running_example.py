from sympy import *
x,y=symbols('x y')
def hom(coeffs):  # highest first, degree n
    n=len(coeffs)-1
    return sum(c*x**(n-i)*y**i for i,c in enumerate(coeffs))
def transv(f,g,k):
    return expand(sum((-1)**i*binomial(k,i)*diff(f,x,k-i,y,i)*diff(g,x,i,y,k-i) for i in range(k+1)))
def apolar(f,g,n): return transv(f,g,n)   # full transvectant = apolarity pairing up to constant
n=5
Q1=hom([2,-6,3,9,-15,5]); Q2=hom([4,-20,30,0,-35,25])
HA=hom([0,0,1,-2,0,0]); HB=hom([0,0,6,-24,29,-15])
A=hom([4,-10,0,-5,20]); B=hom([2,-7,11,-10,5])
mons=[x**(n-i)*y**i for i in range(n+1)]
# 1. (f,f)_4 vanishes on l^4 m
p,q,r=symbols('p q r')
print("(f,f)_4 on l^4 m:", transv((x-p*y)**4*(q*x+r*y),(x-p*y)**4*(q*x+r*y),4))
# 2. Pi^perp
M=Matrix([[apolar(Q,m,n) for m in mons] for Q in (Q1,Q2)])
ns=M.nullspace(); G=[sum(v[i]*mons[i] for i in range(6)) for v in ns]
print("dim Pi^perp",len(G))
t=symbols('t0:4'); g=sum(ti*gi for ti,gi in zip(t,G))
cov=Poly(transv(g,g,4),x,y)
quad=[cov.coeff_monomial(m) for m in (x**2,x*y,y**2)]
target=expand(apolar(HA,g,n)*apolar(HB,g,n))
a,b,c=symbols('a b c')
eqs=Poly(expand(a*quad[0]+b*quad[1]+c*quad[2]-target),*t).coeffs()
print("rank-2 quadric <H_A,.><H_B,.> in the net of (g,g)_4 on Pi^perp:", solve(eqs,[a,b,c]))
# net genuinely 3-dim?
print("net dim:", Matrix([[Poly(qd,*t).coeff_monomial(ti*tj) for i,ti in enumerate(t) for tj in t[i:]] for qd in quad]).rank())
# 4. j-invariants of A and B
def I2I3(F):
    P=Poly(F.subs(y,1),x); a0,a1,a2,a3,a4=[P.coeff_monomial(x**k) for k in (4,3,2,1,0)]
    a1/=4; a2/=6; a3/=4
    return a0*a4-4*a1*a3+3*a2**2, a0*a2*a4+2*a1*a2*a3-a0*a3**2-a1**2*a4-a2**3
for nm,F in (("A",A),("B",B)):
    i2,i3=I2I3(F); print(nm,"I2^3/I3^2 =",Rational(i2)**3/Rational(i3)**2)

# --- additional checks used in the paper ---------------------------------------------------------------------
l = symbols('lambda')
q1 = 2*l**5-6*l**4+3*l**3+9*l**2-15*l+5; q2 = 4*l**5-20*l**4+30*l**3-35*l+25
Aa = 4*l**4-10*l**3-5*l+20; Bb = 2*l**4-7*l**3+11*l**2-10*l+5
print("(H1): Res(Q1,Q2) =", resultant(q1, q2, l), " (leading coefficients 2, 4 are nonzero)")
print("(H2): Disc(A), Disc(B), Res(A,B) =", discriminant(Aa, l), discriminant(Bb, l), resultant(Aa, Bb, l))
print("J = 2AB:", expand(q1*diff(q2, l) - q2*diff(q1, l) - 2*Aa*Bb) == 0)
# Haynes's curve for (a,b,c) = (2,-3,5): common factor of v x v' and the class
qq = 2*l**2 - 6*l + 5
v = [(l-1)**2*qq, l*(l-1)**2, l*qq]; d = [diff(c_, l) for c_ in v]
cr = [expand(v[1]*d[2]-v[2]*d[1]), expand(v[2]*d[0]-v[0]*d[2]), expand(v[0]*d[1]-v[1]*d[0])]
g_ = gcd(gcd(cr[0], cr[1]), cr[2]); uu = [cancel(c_/g_) for c_ in cr]
print("gcd of v x v':", factor(g_), "; class =", max(degree(c_, l) for c_ in uu))
# the pencil of the line x1+x2+x3=0: points (1,0,-1), (1,-1,0); and H_A in the net
T1 = expand(uu[0]-uu[2]); T2 = expand(uu[0]-uu[1])
M_ = Matrix([[Poly(e_, l).coeff_monomial(l**k) for k in range(6)] for e_ in (T1, T2, q1, q2)])
print("span(T_X) = span(Q1,Q2):", M_.rank() == 2, "; H_A in the net of the curve:",
      Matrix([[Poly(e_, l).coeff_monomial(l**k) for k in range(6)] for e_ in (uu[0], uu[1], uu[2], l**3-2*l**2)]).rank() == 3)
# <H_A, tau_p> = 0 at the roots of A (Example 4.5): tau_p = (x - p y)^4 (x - m y) with m fixed by <Q1, tau_p> = 0
p_, m_ = symbols('p m'); cand = expand((x - p_*y)**4*(x - m_*y))
msol = solve(apolar(Q1, cand, n), m_)[0]
num = numer(together(apolar(HA, cand, n).subs(m_, msol)))
print("<H_A, tau_p> vanishes at the roots of A:", rem(num, A.subs({x: p_, y: 1}), p_) == 0)
