import mpmath as mp, sys, itertools
from deg import *
n=int(sys.argv[1]); N=int(sys.argv[2]); f0,f1,f2,gs=setup(n,5)
# roots of Res(s) and of leading coeff of J in s
def lin_or_poly_roots(fn,deg):
    xs=[mp.mpf(i) for i in range(deg+1)]; ys=[fn(x) for x in xs]
    V=mp.matrix([[x**(deg-j) for j in range(deg+1)] for x in xs]); c=list(mp.lu_solve(V,mp.matrix(ys)))
    return mp.polyroots(c,maxsteps=500,extraprec=300)
resroots=lin_or_poly_roots(lambda s: res(f0,padd(f1,[s*x for x in f2])),n)
lcroot=lin_or_poly_roots(lambda s: wr(f0,padd(f1,[s*x for x in f2]))[0],1)[0]
def order(s0):
    e=mp.mpf(10)**-12
    a=Psi(n,f0,f1,f2,gs,s0+e)[0]; b=Psi(n,f0,f1,f2,gs,s0+2*e)[0]
    return mp.log(abs(b/a))/mp.log(2)
print("order of Psi at a base-point value of s:",mp.nstr(order(resroots[0]),8))
print("order of Psi where a Jacobian root is at infinity:",mp.nstr(order(lcroot),8))
if N>0:
    a=int(round(-order(resroots[0]))); nsub=int(mp.binomial(2*n-2,n-1))
    print("pole order a =",a,"; number of subsets",nsub,"; predicted degree of F = Psi*Res^a :",n*a-nsub)
    R=mp.mpf(3)
    vals=[]
    for k in range(N):
        s=R*mp.expjpi(mp.mpf(2*k)/N)+mp.mpc('0.123','0.077')
        ps,rs,_=Psi(n,f0,f1,f2,gs,s); vals.append((s,ps*rs**a))
    # polynomial coefficients by solving Vandermonde in shifted variable w=(s-c)/R
    coef=[sum(v*mp.expjpi(-mp.mpf(2*k*j)/N) for k,(s,v) in enumerate(vals))/N for j in range(N)]
    mx=max(abs(c) for c in coef)
    print("normalized |coeff_j| of F in w=(s-c)/R:")
    print(" ".join("%d:%s"%(j,mp.nstr(abs(c)/mx,3)) for j,c in enumerate(coef)))
    import pickle; pickle.dump((n,a,[(str(s),str(v)) for s,v in vals],[str(c) for c in coef]),open("F%d.pkl"%n,"wb"))
