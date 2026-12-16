from common import *
import itertools
a=symbols('a0:5'); b=symbols('b0:5'); k=symbols('k')
D=lambda i,j: a[i]*b[j]-a[j]*b[i]
A=D(0,4)**2+16*D(1,3)**2+12*D(0,2)*D(2,4)-48*D(1,2)*D(2,3)-8*D(0,1)*D(3,4)-8*D(0,3)*D(1,4)
I2=lambda c: c[0]*c[4]-4*c[1]*c[3]+3*c[2]**2
q=Poly(expand(I2([a[i]+k*b[i] for i in range(5)])),k)
disc=q.coeff_monomial(k)**2-4*q.coeff_monomial(k**2)*q.coeff_monomial(1)
print("Salmon's A == discriminant in k of I2(u+kv):",expand(A-disc)==0)
a1,a2,a3,x1,x2,x3=symbols('a1 a2 a3 x1 x2 x3')
M=Matrix([[0,0,a2-a1,-3*a2,6*a2],[6*a2,-3*a2,a2-a3,0,0]])
Q1=expand(a2*(lam-1)**2-a1*lam**2); Q2=expand(a2*lam**2*(lam-1)**2-a3*lam**2)
print("matrix rows = normalized coeffs of 6*Q1, 6*Q2:",quartic_norm(6*Q1)==tuple(M.row(0)), quartic_norm(6*Q2)==tuple(M.row(1)))
sub={**{a[i]:M[0,i] for i in range(5)},**{b[i]:M[1,i] for i in range(5)}}
print("A on Haynes pencil:",expand(A.subs(sub)))
# I2 restricted to the whole net of line sections of the tricuspidal quartic
sec=expand(x1*(lam-1)**2+x2*lam**2+x3*lam**2*(lam-1)**2)
print("I2 of general line section:",factor(I2(quartic_norm(sec))), "  I3:",factor(I2I3(sec)[1]))
# Rowe's B etc not needed. Apolar net and flex tangents: numeric check
import random
random.seed(3)
def apolar_check(A1,A2,A3):
    r1=[x.subs({a1:A1,a2:A2,a3:A3}) for x in M.row(0)]; r2=[x.subs({a1:A1,a2:A2,a3:A3}) for x in M.row(1)]
    # apolarity: sum (-1)^i C(4,i) a_i b_{4-i}
    c=symbols('c0:5')
    ap=lambda r: sum((-1)**i*binomial(4,i)*r[i]*c[4-i] for i in range(5))
    sol=solve([ap(r1),ap(r2)],c[:2],dict=True)[0]
    basis=[]
    for j in range(2,5):
        v=[sol[c[0]],sol[c[1]],c[2],c[3],c[4]]
        basis.append([x.subs({c[i]:(1 if i==j else 0) for i in range(2,5)}) for x in v])
    forms=[sum(binomial(4,i)*r[i]*lam**(4-i) for i in range(5)) for r in basis]   # net = apolar curve R_2^4
    W=factor(Matrix([forms,[diff(x,lam) for x in forms],[diff(x,lam,2) for x in forms]]).det())
    J=factor(jac(Q1.subs({a1:A1,a2:A2,a3:A3}),Q2.subs({a1:A1,a2:A2,a3:A3})))
    print("  flex polynomial of apolar quartic:",W); print("  Jacobian of pencil:",J)
    return forms,W
forms,W=apolar_check(2,3,7)
