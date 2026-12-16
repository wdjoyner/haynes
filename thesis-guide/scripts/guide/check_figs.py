"""Checks of the statements made in the new figure captions (Draft 4)."""
import sympy as sp, mpmath as mp, itertools, random
l=sp.symbols('lambda')
# (a) real tangent lines of T lie on S^3 = 27 p, outside the triangle v_i > 0
f=sp.Matrix([l**2*(l-1)**2,(l-1)**2,l**2]); u=f.cross(f.diff(l)); g=sp.gcd(sp.gcd(u[0],u[1]),u[2]); u=[sp.cancel(x/g) for x in u]
S=sum(u); p=u[0]*u[1]*u[2]
print("(a) tangent lines of T satisfy S^3 = 27 p:",sp.expand(S**3-27*p)==0)
signs=set()
for x in (-3,-0.5,0.3,0.7,1.5,4):
    v=[float(c.subs(l,x)) for c in u]; s=sum(v); v=[c/s for c in v]; signs.add(sum(1 for c in v if c<0))
print("    number of negative coordinates after scaling to S=1, at six real points:",signs)
# partner pairs and k = 54
k=sp.symbols('k'); t=(k-54)/(8*k)
print("(a) partners 30<->270, 36<->108, 54<->54:",[sp.simplify(t.subs(k,a)+t.subs(k,b))==0 for a,b in ((30,270),(36,108),(54,54))])
# (c) the six special forms of a pencil of quartics lie on a conic
mp.mp.dps=40; random.seed(3)
Q1=[mp.mpf(random.randint(-5,5)) for _ in range(5)]; Q2=[mp.mpf(random.randint(-5,5)) for _ in range(5)]
der=lambda c:[c[i]*(len(c)-1-i) for i in range(len(c)-1)]
def mul(a,b):
    r=[mp.mpf(0)]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b): r[i+j]+=x*y
    return r
J=[x-y for x,y in zip(mul(Q1,der(Q2)),mul(Q2,der(Q1)))][1:]
rts=mp.polyroots(J,maxsteps=400,extraprec=200)
Q=[a+mp.mpf(3)/7*b for a,b in zip(Q1,Q2)]
rows=[[p**j*mp.polyval(der(Q),p)-(j*p**(j-1) if j else 0)*mp.polyval(Q,p) for j in range(5)] for p in rts]
M=mp.matrix(rows)                                   # 6 x 5, rank 3: tau_p as functionals on quartics
U,Sg,V=mp.svd_c(M)
print("(c) singular values of the six tau_p (rank must be 3):",[mp.nstr(x,3) for x in Sg])
co=[[sum(M[i,j]*mp.conj(V[k,j]) for j in range(5)) for k in range(3)] for i in range(6)]   # coordinates in the 3-dim span
C=mp.matrix([[a*a,a*b,a*c,b*b,b*c,c*c] for a,b,c in co])
print("    det of the 6 x 6 matrix of quadratic monomials (zero iff on a conic):",mp.nstr(abs(mp.det(C))/mp.mpf(10)**0,3), " (scale of entries ~",mp.nstr(max(abs(x) for x in C),3),")")
# apolar figure: g = {-4,0} is harmonic to f = {-1,2}
cr=sp.Rational((-1-(-4))*(2-0),(-1-0)*(2-(-4)))
print("(apolar) cross-ratio (-1,2;-4,0) =",cr)
# quadrilateral: six points on K
K=lambda a,b: a*(a*a-2*b)-7*a-6
print("(quadrilateral) six pairs on K:",all(K(p+q,p*q)==0 for p,q in itertools.combinations((-2,-1,0,3),2)))
# lemniscate: K meets the conic at the contacts of the horizontal double tangents
y=(l-l**3)/(1+l**4)
print("(figure eight) dy/dlambda numerator:",sp.factor(sp.numer(sp.together(sp.diff(y,l)))), "| K on conic:",sp.factor((l**4+1)**2-16*l**4))

# Draft 5: Galvin's quartic Q0, panel (b): the three correspondents of lambda_1 = 7.55 lie on K0
K0 = lambda a, b: 54*a*a - 216*a*b + 180*b*b + 27*a*a*b - 36*a*b*b + 5*b**3
qa = l**2 - 5*l + 6; qb = l**2 - 7*l + 6
v = sp.Matrix([l**2*qa, l**2*qb, qa*qb]); u = v.cross(v.diff(l)); u = [sp.cancel(x/l) for x in u]
lam = sp.Rational(151, 20); x0 = v.subs(l, lam)
T = sp.Poly(sp.cancel(sum(a*b for a, b in zip(x0, u))/(l - lam)**2), l)
mus = [sp.re(r) for r in T.nroots(n=30)]
print("(Q0) tangents from lambda_1 = 7.55 touch at", [sp.N(m, 6) for m in mus])
for m in mus:
    S = sp.Poly(sum(a*b for a, b in zip([c_.subs(l, m) for c_ in u], v)), l)
    rr = [sp.re(r) for r in S.nroots(n=30) if abs(r - m) > 1e-6 and abs(r - lam) > 1e-6]
    print("     crosses again at", sp.N(rr[0], 8), "; K0 at the pair:", sp.N(K0(lam + rr[0], lam*rr[0]), 3))
# Draft 5: the symmetric three-nodal quartic z = e^{i theta} + k e^{-2 i theta}:
# the tangents from a node are at distance 1 - k^2 from the center
th = sp.symbols('theta'); kk = sp.Rational(13, 20)
zx = sp.cos(th) + kk*sp.cos(2*th); zy = sp.sin(th) - kk*sp.sin(2*th); N = (1/kk - kk, 0)
cond = (N[0] - zx)*sp.diff(zy, th) - (N[1] - zy)*sp.diff(zx, th)
d2 = (zx*sp.diff(zy, th) - zy*sp.diff(zx, th))**2/(sp.diff(zx, th)**2 + sp.diff(zy, th)**2)
sol = sp.nsolve(cond, th, 2.28, prec=30)
print("(three-nodal) contact at theta =", sp.N(sol, 8), "; distance^2 - (1-k^2)^2 =", sp.N(d2.subs(th, sol) - (1 - kk**2)**2, 3))
