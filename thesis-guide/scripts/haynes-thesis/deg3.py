import mpmath as mp, sys, pickle
from deg import *
n=4; f0,f1,f2,gs=setup(n,5)
def Aval(s):
    Q2=padd(f1,[s*x for x in f2])
    a=[f0[i]/mp.binomial(4,i) for i in range(5)]; b=[Q2[i]/mp.binomial(4,i) for i in range(5)]
    D=lambda i,j: a[i]*b[j]-a[j]*b[i]
    return D(0,4)**2+16*D(1,3)**2+12*D(0,2)*D(2,4)-48*D(1,2)*D(2,3)-8*D(0,1)*D(3,4)-8*D(0,3)*D(1,4)
n_,a,vals,coef=pickle.load(open("F4.pkl","rb"))
rat=[mp.mpmathify(v)/Aval(mp.mpmathify(s))**2 for s,v in vals]
print("F(s)/A(s)^2 at sample points (constant => F = const*A^2):")
print([mp.nstr(r,20) for r in rat[:4]])
print("max deviation:",mp.nstr(max(abs(r-rat[0]) for r in rat)/abs(rat[0]),5))
