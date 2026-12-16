import mpmath as mp, sys, itertools
import deg
from deg import *
mp.mp.dps=90
n=5; a=20; N=40
seed=int(sys.argv[1]) if len(sys.argv)>1 else 5
f0,f1,f2,gs=setup(n,seed)
c0=mp.mpc('0.123','0.077'); R=mp.mpf(3)
vals=[]
for k in range(N):
    s=R*mp.expjpi(mp.mpf(2*k)/N)+c0
    ps,rs,_=Psi(n,f0,f1,f2,gs,s); vals.append(ps*rs**a)
coef=[sum(v*mp.expjpi(-mp.mpf(2*k*j)/N) for k,v in enumerate(vals))/N for j in range(N)]   # F = sum coef_j w^j
mx=max(abs(c) for c in coef)
print("deg F: coeff30 rel",mp.nstr(abs(coef[30])/mx,3)," coeff31..39 rel max",mp.nstr(max(abs(c) for c in coef[31:])/mx,3))
F=coef[:31]
# polynomial square root, top-down
d=15; G=[mp.mpc(0)]*(d+1); G[d]=mp.sqrt(F[30])
for k in range(1,d+1):
    # coefficient of w^(30-k): sum_{i+j=30-k} G_i G_j
    acc=sum(G[i]*G[30-k-i] for i in range(d-k+1,d) if 0<=30-k-i<=d and i!=d-k and (30-k-i)!=d-k)
    G[d-k]=(F[30-k]-acc)/(2*G[d])
G2=[sum(G[i]*G[j-i] for i in range(max(0,j-d),min(d,j)+1)) for j in range(31)]
print("F - G^2 (rel max):",mp.nstr(max(abs(x-y) for x,y in zip(F,G2))/mx,3), " => F is a perfect square of a degree-15 polynomial")
rts=mp.polyroots(G[::-1],maxsteps=5000,extraprec=2000)
sep=min(abs(x-y) for x,y in itertools.combinations(rts,2))
print("roots of G: 15, min separation",mp.nstr(sep,5))
# at each root: which 4-subsets are dependent?
for w in rts[:15]:
    s=c0+R*w
    roots,T,vol,J,Q2=data(n,f0,f1,f2,gs,s)
    sv=[]
    for S in itertools.combinations(range(8),4):
        sg=mp.svd_c(mp.matrix([T[i] for i in S]),compute_uv=False); sv.append((abs(sg[3])/abs(sg[0]),S))
    sv.sort()
    print(" s=%s : smallest rel. sing. values %s %s | next %s ; complementary: %s"%(mp.nstr(s,8),mp.nstr(sv[0][0],3),mp.nstr(sv[1][0],3),mp.nstr(sv[2][0],3), set(sv[0][1])|set(sv[1][1])==set(range(8))))
