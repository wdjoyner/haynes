"""Run python verify_draft3.py with SymPy. All calculations are exact."""
import sympy as sp

s, x, y, a, b, c = sp.symbols("s x y a b c")
# Rows in ascending powers of x on the chart y=1.
F = sp.Matrix([[0,3,3,1,3,0], [-2,-2,1,3,1,0], [3,1,2,0,1,3]])
pair = sp.Matrix(6,6,lambda i,j: (-1)**i/sp.binomial(5,i) if i+j==5 else 0)
B = F*pair
lift, params = B.gauss_jordan_solve(sp.Matrix([0,-s,1]))
lift = lift.subs({p:0 for p in params})
assert B*lift == sp.Matrix([0,-s,1])
E = sp.Matrix.hstack(*B.nullspace(), lift)

# Matrices for the three quadratic forms, up to a common scalar.
z = sp.Matrix(sp.symbols("z:6"))
f = sum(z[i]*x**i*y**(5-i) for i in range(6))
k = sp.expand(sum((-1)**i*sp.binomial(4,i)*sp.diff(f,x,i,y,4-i)
                  *sp.diff(f,x,4-i,y,i) for i in range(5)))
forms = [sp.hessian(k.coeff(x,2),z), sp.hessian(k.coeff(x,1).coeff(y,1),z),
         sp.hessian(k.coeff(y,2),z)]
assert [A.rank() for A in forms] == [5,6,5]
T = (E.T*(a*forms[0]+b*forms[1]+c*forms[2])*E).applyfunc(sp.expand)
powers = [(i,j) for i in range(4) for j in range(4-i)]
mons = [a**i*b**j*c**(3-i-j) for i,j in powers]
rows = []
for i in range(4):
    for j in range(i,4):
        P = sp.Poly(T.minor_submatrix(i,j).det(),a,b,c)
        rows.append([P.coeff_monomial(m) for m in mons])
C = sp.Matrix(rows)
G = sp.Poly(C.det(method="domain-ge"),s).primitive()[1]
print(G.as_expr())
assert G.degree()==15 and G.is_irreducible

# First adjugate column. Recover [a:b:c] from [ac^2:bc^2:c^3].
v = [sp.Poly(C.minor_submatrix(0,j).det(method="domain-ge")*(-1)**j,s).rem(G)
     for j in range(10)]
assert not v[0].is_zero
for n,(i,j) in enumerate(powers):
    assert (v[4]**i*v[1]**j*v[0]**(3-i-j)-v[n]*v[0]**2).rem(G).is_zero
p,q,r = F*sp.Matrix([x**i for i in range(6)])
q += s*r
# The missing root of p at infinity contributes 3s, up to a constant.
R = s*sp.resultant(p,q,x)
D = sp.discriminant(p*q.diff(x)-q*p.diff(x),x)
for polynomial,d in [(R,5),(D,14)]:
    assert sp.degree(polynomial,s)==d and sp.gcd(G,sp.Poly(polynomial,s)).degree()==0

# Exceptional stationary point.
V = sp.Matrix([1+x**3,x**2+x**3,x**4])
U = (V.cross(V.diff(x))/x).applyfunc(sp.cancel)
assert (U.cross(U.diff(x))+2*x*(x**3-6*x-8)*V).applyfunc(sp.expand)==sp.zeros(3,1)
p,q = U[0]-U[2],U[1]-U[2]
J = sp.expand(p*q.diff(x)-q*p.diff(x))
assert sp.gcd(p,q)==1 and sp.degree(J,x)==8 and sp.degree(sp.gcd(J,J.diff(x)),x)==0
print(sp.factor(J))
print("All checks passed.")
