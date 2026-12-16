# Along a line of pencils Pi(s)=<f0, f1+s f2> of binary n-ics, study D_S(s) = det[tau_p(g_j)]_{p in S} / (Vandermonde_S * vol)
import mpmath as mp, itertools, random, sys
mp.mp.dps=50
def pmul(a,b):
    r=[mp.mpc(0)]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b): r[i+j]+=x*y
    return r
def pder(c): n=len(c)-1; return [c[i]*(n-i) for i in range(n)]
def padd(a,b,sg=1):
    n=max(len(a),len(b)); a=[0]*(n-len(a))+list(a); b=[0]*(n-len(b))+list(b); return [x+sg*y for x,y in zip(a,b)]
def wr(a,b): return padd(pmul(a,pder(b)),pmul(b,pder(a)),-1)[1:]   # degree 2n-2 (top coeff cancels)
def setup(n,seed):
    random.seed(seed)
    rnd=lambda: [mp.mpf(random.randint(-9,9)) for _ in range(n+1)]
    f0,f1,f2=rnd(),rnd(),rnd(); gs=[rnd() for _ in range(n-1)]
    return f0,f1,f2,gs
def data(n,f0,f1,f2,gs,s):
    Q2=padd(f1,[s*x for x in f2])
    J=wr(f0,Q2)
    roots=mp.polyroots(J,maxsteps=2000,extraprec=600)
    vol=mp.det(mp.matrix([f0,Q2]+gs))
    T=[]
    for p in roots:
        q=mp.polyval(f0,p); dq=mp.polyval(pder(f0),p)
        T.append([ (mp.polyval(g,p)*dq-mp.polyval(pder(g),p)*q)/q for g in gs])
    return roots,T,vol,J,Q2
def res(a,b):
    # resultant via Sylvester
    m,n=len(a)-1,len(b)-1
    S=mp.matrix(m+n,m+n)
    for i in range(n):
        for j,x in enumerate(a): S[i,i+j]=x
    for i in range(m):
        for j,x in enumerate(b): S[n+i,i+j]=x
    return mp.det(S)
def Psi(n,f0,f1,f2,gs,s):
    roots,T,vol,J,Q2=data(n,f0,f1,f2,gs,s)
    out=mp.mpc(1); 
    for S in itertools.combinations(range(len(roots)),n-1):
        D=mp.det(mp.matrix([T[i] for i in S]))
        V=mp.mpc(1)
        for i,j in itertools.combinations(S,2): V*=(roots[j]-roots[i])
        out*=D/(V*vol)
    return out, res(f0,Q2), J[0]
if __name__=="__main__":
    n=int(sys.argv[1]); f0,f1,f2,gs=setup(n,5)
    nsub=mp.binomial(2*n-2,n-1)
    # check independence of g's
    gs2=[[mp.mpf(random.randint(-9,9)) for _ in range(n+1)] for _ in range(n-1)]
    s=mp.mpc('0.37','0.21')
    a=Psi(n,f0,f1,f2,gs,s)[0]; b=Psi(n,f0,f1,f2,gs2,s)[0]
    print("independent of choice of g's:",mp.nstr(a/b,15))
