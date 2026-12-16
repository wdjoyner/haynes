import mpmath as mp, itertools, random
from deg import *
mp.mp.dps=50
def check(n,f0,Q2,label):
    random.seed(2); gs=[[mp.mpf(random.randint(-9,9)) for _ in range(n+1)] for _ in range(n-1)]
    J=wr(f0,Q2); roots=mp.polyroots(J,maxsteps=2000,extraprec=600); dJ=pder(J)
    T=[[ (mp.polyval(g,p)*mp.polyval(pder(f0),p)-mp.polyval(pder(g),p)*mp.polyval(f0,p))/mp.polyval(f0,p) for g in gs] for p in roots]
    c=[1/mp.polyval(dJ,p) for p in roots]
    M=max(abs(sum(c[k]*T[k][i]*T[k][j] for k in range(len(roots)))) for i in range(n-1) for j in range(n-1))
    sc=max(abs(c[k]*T[k][i]*T[k][j]) for k in range(len(roots)) for i in range(n-1) for j in range(n-1))
    dep=sorted((abs(mp.svd_c(mp.matrix([T[i] for i in S]),compute_uv=False)[n-2])/abs(mp.svd_c(mp.matrix([T[i] for i in S]),compute_uv=False)[0]),[mp.nstr(roots[i],5) for i in S]) for S in itertools.combinations(range(len(roots)),n-1))
    print(label,": #roots",len(roots),"; |sum_p tau tau^T / J'(p)| / scale =",mp.nstr(M/sc,3)); 
    for v,S in dep[:3]: print("     ",mp.nstr(v,3),S)
def mob(P,n,a,b,c,d):
    xs=[mp.mpf(i) for i in range(n+1)]; ys=[sum(P[i]*(a*x+b)**(n-i)*(c*x+d)**i for i in range(n+1)) for x in xs]
    V=mp.matrix([[x**(n-j) for j in range(n+1)] for x in xs]); return list(mp.lu_solve(V,mp.matrix(ys)))
# Section 7 pencil P=(2,3,7), after lambda -> (2l+1)/(l+3): cusp parameters 0,1,inf go to -1/2, 2, -3
A1,A2,A3=2,3,7
Q1=[0,0,A2-A1,-2*A2,A2]; Q2=[A2,-2*A2,A2-A3,0,0]
check(4,[x+2*y for x,y in zip(mob(Q1,4,2,1,1,3),mob(Q2,4,2,1,1,3))],[x-3*y for x,y in zip(mob(Q1,4,2,1,1,3),mob(Q2,4,2,1,1,3))],"Sec.7 pencil (cusps now at -1/2, 2, -3)")
random.seed(9); r=lambda n:[mp.mpf(random.randint(-9,9)) for _ in range(n+1)]
check(4,r(4),r(4),"random quartic pencil"); check(5,r(5),r(5),"random quintic pencil"); check(6,r(6),r(6),"random sextic pencil")
