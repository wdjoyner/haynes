import mpmath as mp, sys, itertools, time
import deg
from deg import *
mp.mp.dps=260
n=6; f0,f1,f2,gs=setup(n,5)
def polyfit_roots(fn,d):
    xs=[mp.mpf(i) for i in range(d+1)]; ys=[fn(x) for x in xs]
    V=mp.matrix([[x**(d-j) for j in range(d+1)] for x in xs]); return mp.polyroots(list(mp.lu_solve(V,mp.matrix(ys))),maxsteps=500,extraprec=300)
resroots=polyfit_roots(lambda s: res(f0,padd(f1,[s*x for x in f2])),n)
t0=time.time()
e=mp.mpf(10)**-20
a1=Psi(n,f0,f1,f2,gs,resroots[0]+e)[0]; a2=Psi(n,f0,f1,f2,gs,resroots[0]+2*e)[0]
a=int(round(-mp.log(abs(a2/a1))/mp.log(2))); nsub=int(mp.binomial(2*n-2,n-1))
print("sextics: pole order a =",a," subsets",nsub," => deg F =",n*a-nsub," ; one evaluation takes %.1fs"%((time.time()-t0)/2))
N=int(sys.argv[1]) if len(sys.argv)>1 else 0
if N:
    R=mp.mpf(2); c0=mp.mpc('0.11','0.07'); vals=[]
    for k in range(N):
        s=R*mp.expjpi(mp.mpf(2*k)/N)+c0; ps,rs,_=Psi(n,f0,f1,f2,gs,s); vals.append(ps*rs**a)
    coef=[sum(v*mp.expjpi(-mp.mpf(2*k*j)/N) for k,v in enumerate(vals))/N for j in range(N)]
    mx=max(abs(c) for c in coef); D=n*a-nsub
    print("rel |coef| at degree D-1, D, D+1, D+2:",[mp.nstr(abs(coef[j])/mx,3) for j in (D-1,D,D+1,D+2)], " max beyond D:",mp.nstr(max(abs(c) for c in coef[D+1:])/mx,3))
    print("profile |coef_j|/max at j=0,20,...:",[mp.nstr(abs(coef[j])/mx,2) for j in range(0,D+1,21)])
    F=coef[:D+1]; d=D//2
    # bottom-up square root
    Gb=[mp.mpc(0)]*(d+1); Gb[0]=mp.sqrt(F[0])
    for k in range(1,d+1):
        acc=sum(Gb[i]*Gb[k-i] for i in range(1,k)); Gb[k]=(F[k]-acc)/(2*Gb[0])
    Gb2=[sum(Gb[i]*Gb[j-i] for i in range(max(0,j-d),min(d,j)+1)) for j in range(D+1)]
    print("bottom-up: F - G^2 rel max:",mp.nstr(max(abs(x-y) for x,y in zip(F,Gb2))/mx,3))
    G=[mp.mpc(0)]*(d+1); G[d]=mp.sqrt(F[D])
    for k in range(1,d+1):
        acc=sum(G[i]*G[D-k-i] for i in range(d-k+1,d) if 0<=D-k-i<=d); G[d-k]=(F[D-k]-acc)/(2*G[d])
    G2=[sum(G[i]*G[j-i] for i in range(max(0,j-d),min(d,j)+1)) for j in range(D+1)]
    print("F - G^2 rel max:",mp.nstr(max(abs(x-y) for x,y in zip(F,G2))/mx,3)," => degree of the hypersurface for sextics:",d)
