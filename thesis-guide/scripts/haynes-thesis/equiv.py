# numeric test: are two pencils of binary cubics PGL2-equivalent?
import itertools, mpmath as mp
mp.mp.dps=40
def polyval(c,x): return mp.polyval(c,x)
def jac(P1,P2):
    # coefficient lists high->low
    import numpy as np
    def der(c): n=len(c)-1; return [c[i]*(n-i) for i in range(n)]
    def mul(a,b):
        r=[mp.mpf(0)]*(len(a)+len(b)-1)
        for i,x in enumerate(a):
            for j,y in enumerate(b): r[i+j]+=x*y
        return r
    def sub(a,b):
        n=max(len(a),len(b)); a=[0]*(n-len(a))+a; b=[0]*(n-len(b))+b
        return [x-y for x,y in zip(a,b)]
    r=sub(mul(P1,der(P2)),mul(P2,der(P1)))
    while abs(r[0])<mp.mpf(10)**-30: r=r[1:]
    return r
def mobius_from(z,w):
    # h with h(z_i)=w_i, i=0..2 ; returns 2x2
    def M(p):  # maps p0,p1,p2 -> 0,1,inf
        a,b,c=p
        return mp.matrix([[ (b-c), -a*(b-c)],[ (b-a), -c*(b-a)]])
    return mp.inverse(M(w))*M(z)
def compose(P,h):
    # P(h(l)) * (c l + d)^3 as coefficient list (deg 3)
    a,b,c,d=h[0,0],h[0,1],h[1,0],h[1,1]
    # evaluate at 4 points and interpolate
    xs=[mp.mpf(i) for i in range(4)]
    ys=[sum(P[i]*(a*x+b)**(3-i)*(c*x+d)**i for i in range(4)) for x in xs]
    V=mp.matrix([[x**(3-j) for j in range(4)] for x in xs])
    return list(mp.lu_solve(V,mp.matrix(ys)))
def rank_def(rows):
    A=mp.matrix(rows); s=mp.svd_r(A,compute_uv=False) if all(mp.im(x)==0 for x in A) else mp.svd_c(A,compute_uv=False)
    return [abs(x) for x in s]
def equivalent(Pa,Pb,verbose=False):
    Ja=mp.polyroots(jac(*Pa),maxsteps=200,extraprec=200); Jb=mp.polyroots(jac(*Pb),maxsteps=200,extraprec=200)
    best=None
    for perm in itertools.permutations(range(4)):
        h=mobius_from(Ja[:3],[Jb[perm[i]] for i in range(3)])
        # check 4th root
        z=Ja[3]; hz=(h[0,0]*z+h[0,1])/(h[1,0]*z+h[1,1])
        if abs(hz-Jb[perm[3]])>mp.mpf(10)**-20: continue
        hi=mp.inverse(h)   # pull back Pb's pencil? test: Pa o h^{-1} in pencil b
        res=[]
        for P in Pa:
            Q=compose([mp.mpc(x) for x in P],hi)
            s=mp.svd_c(mp.matrix([Q,[mp.mpc(x) for x in Pb[0]],[mp.mpc(x) for x in Pb[1]]]),compute_uv=False)
            res.append(abs(s[2])/abs(s[0]))
        m=max(res)
        if best is None or m<best: best=m
    return best
def pencil4(v):
    v1,v2,v3=v
    return ([v1,0,0,v2],[v1,-3*v1,3*v1,-v1-v3])
def kval(v): return sum(v)**3/(v[0]*v[1]*v[2])
if __name__=="__main__":
    k=mp.mpf(32)
    def pt(k,v1,v2):
        # solve (v1+v2+x)^3 = k v1 v2 x for x
        r=mp.polyroots([1,3*(v1+v2),3*(v1+v2)**2-k*v1*v2,(v1+v2)**3],maxsteps=200,extraprec=200)
        return [(mp.mpf(v1),mp.mpf(v2),x) for x in r]
    A=pt(k,1,1)[0]; B=pt(k,2,5)[1]; kp=27*k/(k-27); C=pt(kp,1,1)[0]; D=pt(kp,3,7)[2]
    def c_of(v):
        S=sum(v); p=v[0]*v[1]*v[2]; return 27*S**6/(54*p-S**3)**2
    for name,v in zip("ABCD",(A,B,C,D)): print(name,"k=",mp.nstr(kval(v),12),"Haynes c=",mp.nstr(c_of(v),12))
    print("same k   (A,B): min residual",mp.nstr(equivalent(pencil4(A),pencil4(B)),5))
    print("same k'  (C,D): min residual",mp.nstr(equivalent(pencil4(C),pencil4(D)),5))
    print("k vs k' (A,C): same Haynes c, min residual",mp.nstr(equivalent(pencil4(A),pencil4(C)),5))
    print("k vs k' (B,D):",mp.nstr(equivalent(pencil4(B),pencil4(D)),5))
