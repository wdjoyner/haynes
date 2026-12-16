# at each of the 15 points of the line where 4 hyperosculating planes concur, reconstruct the net W and the plane quartic R, check R has class 5 (one cusp)
import mpmath as mp, itertools, sys
from deg import *
mp.mp.dps=90
n=5; a=20; N=40; f0,f1,f2,gs=setup(n,5)
c0=mp.mpc('0.123','0.077'); R=mp.mpf(3)
vals=[]
for k in range(N):
    s=R*mp.expjpi(mp.mpf(2*k)/N)+c0; ps,rs,_=Psi(n,f0,f1,f2,gs,s); vals.append(ps*rs**a)
coef=[sum(v*mp.expjpi(-mp.mpf(2*k*j)/N) for k,v in enumerate(vals))/N for j in range(N)]
F=coef[:31]; d=15; G=[mp.mpc(0)]*(d+1); G[d]=mp.sqrt(F[30])
for k in range(1,d+1):
    acc=sum(G[i]*G[30-k-i] for i in range(d-k+1,d) if 0<=30-k-i<=d); G[d-k]=(F[30-k]-acc)/(2*G[d])
rts=mp.polyroots(G[::-1],maxsteps=5000,extraprec=2000)
def nullvec(rows):
    A=mp.matrix(rows); U,S,V=mp.svd_c(A,full_matrices=True); 
    return [mp.conj(V[V.rows-1,j]) for j in range(V.cols)], abs(S[len(S)-1])/abs(S[0])
def gcd_roots(polys,tol=mp.mpf(10)**-25):
    r0=mp.polyroots(polys[0],maxsteps=5000,extraprec=2000)
    return [p for p in r0 if all(abs(mp.polyval(q,p))<tol*max(abs(x) for x in q)*max(1,abs(p))**(len(q)-1) for q in polys[1:])]
count=0
for w in rts:
    s=c0+R*w
    roots,T,vol,J,Q2=data(n,f0,f1,f2,gs,s)
    sv=sorted((abs(mp.svd_c(mp.matrix([T[i] for i in S]),compute_uv=False)[3]),S) for S in itertools.combinations(range(8),4))
    info=[]
    for _,S in sv[:2]:
        # g = sum c_j g_j with tau_p(g)=0 for p in S  => net W=<f0,Q2,g>
        cvec,rel=nullvec([T[i] for i in S])
        g=[sum(cvec[j]*gs[j][k] for j in range(4)) for k in range(6)]
        Wn=[f0,Q2,g]
        minors=[wr(Wn[1],Wn[2]),wr(Wn[2],Wn[0]),wr(Wn[0],Wn[1])]   # degree 8: dual curve before removing cusps
        cusps=gcd_roots(minors)
        # divide out the cusp factors -> quartic parametrization of R (the dual)
        den=[mp.mpc(1)]
        for p in cusps: den=pmul(den,[1,-p])
        Rpar=[]
        for m_ in minors:
            qq,rr=mp.mpc(0),None
            # polynomial division
            num=list(m_); q=[]
            for i in range(len(num)-len(den)+1):
                cq=num[i]/den[0]; q.append(cq)
                for j,dv in enumerate(den): num[i+j]-=cq*dv
            Rpar.append(q)
        # cusps of R: common roots of its 2x2 Wronskian minors
        m2=[wr(Rpar[1],Rpar[2]),wr(Rpar[2],Rpar[0]),wr(Rpar[0],Rpar[1])]
        m2=[[x for x in m] for m in m2]
        cusR=gcd_roots(m2,tol=mp.mpf(10)**-20)
        info.append((len(cusps),len(Rpar[0])-1,len(cusR)))
    if all(i==(4,4,1) for i in info): count+=1
    else: print("  s=",mp.nstr(s,6),info)
print("points where BOTH nets are genuine (4 cusps; dual = plane quartic with exactly 1 cusp, hence class 5):",count,"of",len(rts))
