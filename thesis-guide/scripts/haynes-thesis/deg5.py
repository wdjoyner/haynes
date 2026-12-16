import mpmath as mp, sys, itertools, random
from fractions import Fraction
import deg
from deg import *
mp.mp.dps=int(sys.argv[2]) if len(sys.argv)>2 else 400
n=5; a=20; N=36
seed=int(sys.argv[1])
random.seed(seed)
rnd=lambda: [mp.mpf(random.randint(-3,3)) for _ in range(n+1)]
f0,f1,f2=rnd(),rnd(),rnd(); gs=[rnd() for _ in range(n-1)]
print("f0,f1,f2 =",[[int(x) for x in f] for f in (f0,f1,f2)])
c0=mp.mpf(0); R=mp.mpf(2)
vals=[]
for k in range(N):
    s=R*mp.expjpi(mp.mpf(2*k+1)/N)+c0
    ps,rs,_=Psi(n,f0,f1,f2,gs,s); vals.append((s,ps*rs**a))
coef=[sum(v*mp.expjpi(-mp.mpf((2*k+1)*j)/N) for k,(s,v) in enumerate(vals))/N/R**j for j in range(N)]   # F = sum coef_j s^j
mx=max(abs(c) for c in coef[:31])
print("coeffs 31.. rel:",mp.nstr(max(abs(c) for c in coef[31:])/mx,3))
F=[c/coef[30] for c in coef[:31]]
d=15; G=[mp.mpc(0)]*(d+1); G[d]=mp.mpf(1)
for k in range(1,d+1):
    acc=sum(G[i]*G[30-k-i] for i in range(d-k+1,d) if 0<=30-k-i<=d)
    G[d-k]=(F[30-k]-acc)/2
G2=[sum(G[i]*G[j-i] for i in range(max(0,j-d),min(d,j)+1)) for j in range(31)]
print("F/lead - G^2 max:",mp.nstr(max(abs(x-y) for x,y in zip(F,G2)),3))
print("imag parts max:",mp.nstr(max(abs(mp.im(g)) for g in G),3))
# rational recognition
fr=[]
ok=True
for g in G:
    x=mp.re(g); 
    # continued fraction
    num,den=1,0; pn,pd=0,1; y=x; best=None
    h0,h1,k0,k1=0,1,1,0
    for it in range(400):
        ai=int(mp.floor(y)); h0,h1=h1,ai*h1+h0; k0,k1=k1,ai*k1+k0
        fracp=y-ai
        if abs(x-mp.mpf(h1)/k1)<mp.mpf(10)**(-(mp.mp.dps-40)): best=(h1,k1); break
        if fracp==0: best=(h1,k1); break
        y=1/fracp
    if best is None: ok=False; fr.append(None)
    else: fr.append(Fraction(best[0],best[1]))
print("recognized:",ok, " denominators digits:",[len(str(f.denominator)) if f is not None else None for f in fr])
if ok:
    import sympy as sp
    s=sp.symbols('s')
    den=1
    for f in fr: den=den*f.denominator//sp.igcd(den,f.denominator)
    Gp=sp.Poly(sum(sp.Rational(f.numerator,f.denominator)*den*s**i for i,f in enumerate(fr)),s)
    print("lcm denominator digits:",len(str(den)))
    fl=sp.factor_list(Gp)
    print("factorization over Q: degrees",[ (sp.degree(p,s),m) for p,m in fl[1]])
    pass
if ok:
    open('degree15_polynomial.txt','w').write("# f0, f1, f2 (coefficient lists, highest degree first):\n# "+str([[int(x) for x in f] for f in (f0,f1,f2)])+"\n# G(s), integer coefficients, constant term first:\n"+"\n".join(str(int(c)) for c in reversed(Gp.all_coeffs()))+"\n")
