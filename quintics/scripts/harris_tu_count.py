# Harris-Tu count: rank<=2 locus of symmetric map on E^* (rank e=nu-1, c(E^*)=1+sigma) twisted by O(1/2) on P^{m-1} x P^1
from sympy import *
X,S=symbols('X S')
def count(nu):
    e=nu-1; r=e-2; m=binomial(nu-2,2)
    c=lambda k: (binomial(e,k)*X**k+binomial(e-1,k-1)*X**(k-1)*S if 1<=k<=e else (1 if k==0 else 0))
    D=Matrix(r,r,lambda i,j: c(r-2*(i+1)+(j+1)+1)).det() if r>0 else 1
    D=expand(2**r*D)
    co=Poly(D,X,S).coeff_monomial(X**(m-1)*S)
    return co/2**(m-1)
for nu in range(4,11):
    print(nu, count(nu), binomial(nu-2,2)*catalan(nu-2))
