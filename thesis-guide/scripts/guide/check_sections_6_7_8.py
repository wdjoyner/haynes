from sympy import *
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import I2I3, R0, jac
lam=symbols('lambda')
# (i) Jacobian coefficients in terms of minors of normalized coefficients
a=symbols('a0:4'); b=symbols('b0:4')
P1=a[0]*lam**3+3*a[1]*lam**2+3*a[2]*lam+a[3]; P2=b[0]*lam**3+3*b[1]*lam**2+3*b[2]*lam+b[3]
m=lambda i,j: a[i]*b[j]-a[j]*b[i]
J=Poly(expand(P1*diff(P2,lam)-P2*diff(P1,lam)),lam).all_coeffs()
ref=[-3*m(0,1),-6*m(0,2),-3*m(0,3)-9*m(1,2),-6*m(1,3),-3*m(2,3)]
print("J coefficients match referee's formula:",all(expand(x-y)==0 for x,y in zip(J,ref)), "| R0 = m03-3 m12:",expand(R0(P1,P2)-(m(0,3)-3*m(1,2)))==0)
# (ii) second-case counterexample
al=Integer(3); L0=symbols('L0')
def data(l0):
    q=lam**2-al*lam+1; u=[-lam**3*(2*lam-al), al*lam-2, 2*q**2]
    v=[x.subs(lam,l0) for x in u]
    Q1=expand(v[1]*u[0]-v[0]*u[1]); Q2=expand(v[2]*u[1]-v[1]*u[2])
    return Q1,Q2
D12=-al*(al**2+2)*L0**2+Rational(1,2)*(al**4+32)*L0-al*(al**2+2)
D11=-2*al**2*L0**4+2*al*(al**2+2)*L0**3-Rational(1,2)*al**2*(al**2+12)*L0**2+2*al*(al**2+2)*L0-2*al**2
D22=-Rational(1,2)*(al**4-20*al**2+64)
G=al**4*L0-2*al**3*L0**2-2*al**3-6*al**2*L0+14*al*L0**2+14*al-16*L0
mp_=543*L0**2-839*L0+543
red=lambda e: rem(Poly(expand(e),L0),Poly(mp_,L0)).as_expr()
print("at roots of 543 L^2-839 L+543:  26*D12+19*G =",red(26*D12+19*G))
c2num=red(D12**2*105-361*D11*D22); print("  c^2 = 361/105 ?  residual:",c2num)
tnum=red(D12*(D12**2-9*D11*D22)*17576-1387*8*G**3); print("  t = +1387/17576 ?  residual:",tnum)
# direct check of t from the pencil at the algebraic lambda0 (numeric, high precision)
r0=nroots(Poly(mp_,L0),n=40)[0]
Q1,Q2=data(L0)
P1c=cancel(Q1/(lam-L0)); P2c=cancel(Q2/(lam-L0))
i3=I2I3(jac(P1c,P2c))[1]; rr=R0(P1c,P2c)
print("  direct t at that root:",N((i3/rr**3).subs(L0,r0),20)," vs 1387/17576 =",N(Rational(1387,17576),20))
print("8t = w(4w^2-3) at running example: w=19/26:",Rational(19,26)*(4*Rational(19,26)**2-3)/8, " t=",Rational(-1387,17576))
# (iv) k=54
k=symbols('k'); print("t(k)=(k-54)/(8k); partner of 54:",27*54/(54-27))
