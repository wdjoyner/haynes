from itertools import combinations
from sympy import Matrix, Symbol, gcd, rem
x = Symbol("x")
f = 2*x**5-6*x**4+3*x**3+9*x**2-15*x+5
g = 4*x**5-20*x**4+30*x**3-35*x+25
A = 4*x**4-10*x**3-5*x+20
B = 2*x**4-7*x**3+11*x**2-10*x+5
assert (f*g.diff(x)-g*f.diff(x)-2*A*B).expand() == 0
def rowform(h):
    return h*f.diff(x)-h.diff(x)*f
roots = []
for D, H in [(A,x**3-2*x**2), (B,6*x**3-24*x**2+29*x-15)]:
    cols = [rem(rowform(x**j), D, x).expand() for j in range(6)]
    assert Matrix([[c.coeff(x,i) for c in cols] for i in range(4)]).rank() == 3
    assert gcd(D,f)==1 and rem(rowform(H),D,x)==0
    roots.append(tuple(i for i in range(439) if D.subs(x,i)%439==0))
points = roots[0]+roots[1]
assert len(set(points))==8 and all(f.subs(x,i)%439 for i in points)
rows = {i:[rowform(x**j).subs(x,i)%439 for j in range(4)] for i in points}
assert [s for s in combinations(points,4)
        if Matrix([rows[i] for i in s]).det()%439==0] == roots
print("referee's script: all assertions pass")
