"""Exact checks for the Vaudreuil reading edition. Run with Python 3 and SymPy."""
from sympy import Matrix, cancel, diff, expand, resultant, sqrt, symbols

x, y, z, b, r, a, t, p, s, u = symbols("x y z b rho a t p s u")


def check(label, difference):
    if cancel(difference) != 0:
        raise AssertionError(label)
    print("Verified", label)


def f(x, y):
    return b**2*(b+3*x*y)*(x+y)**2 - 4*x**2*y**2*(b**2-r*x*y)


# The coefficients are in the order of the two columns in equation (2).
A = 4*b**6*r
B = -24*b**5*r
C = 36*b**4*r
D = 3*b**8
E = -4*b**6*(6*b+5*r)
F = 10*b**5*(9*b+4*r)
G = -4*b**3*(54*b**2-27*b*r+8*r**2)
H = 3*b**2*(81*b**2-96*b*r+32*r**2)
K = -12*b**8
L = 16*b**6*(3*b+r)
M = -8*b**5*(15*b+2*r)
N = 16*b**3*(9*b**2+4*b*r-4*r**2)
P = -4*b**2*(27*b**2+12*b*r-20*r**2)
Q = 16*r*(9*b**2-12*b*r+4*r**2)
h = ((A+B*p+C*p**2)*s**4 + (D+E*p+F*p**2+G*p**3+H*p**4)*s**2
     + p*(K+L*p+M*p**2+N*p**3+P*p**4+Q*p**5))
g = h.subs({s: x+z, p: x*z})
check("resultant and all 14 coefficients", resultant(f(x,y), f(z,y), y)
      - b**9*(x-z)**3*g)
rho = b-4*a**2
flex = rho*t**4+6*b**2*t**2-3*b**3
residual = (b+8*a**2)**2*t**4+2*b**2*(b-10*a**2)*t**2+b**4
check("diagonal (3)", h.subs({s: 2*t, p: t**2, r: rho}) - 16*t**4*flex*residual)
coords = [t**2*(t**2-2*a*t+b), t**2*(t**2+2*a*t+b), (t**2+b)**2-4*a**2*t**2]
wronskian = Matrix([[diff(v,t,i) for v in coords] for i in range(3)]).det()
check("flex determinant", wronskian + 8*a*t**2*flex)
check("reflection (4)", h.subs({s: 0, r: rho})
      - 4*p*(4*rho*p-3*b**2)*((b+8*a**2)*p**2-2*b**2*p+b**3)**2)
triangle = 3*b**3+b*(3*b-4*r)*p+9*b*p**2-27*p**3
bitangent = b**6-b**3*(3*b-r)*p**2+18*b**2*(b-r)*p**3-r*(15*b-16*r)*p**4
check("eliminant (6)", resultant(b**2*(b+3*p)*u-4*p**2*(b**2-r*p),
                                h.subs(s**2,u), u)+4*b**5*p*triangle*bitangent)
check("Table I", diff(g,x)-diff(g,z)+(x-z)*diff(h,p).subs({s:x+z, p:x*z}))
for i in [-8,8]:
    for j in [-8/sqrt(3),8/sqrt(3)]:
        contact = -2*i*j/(i+j)
        def point(q):
            return [v.subs({a:1,b:-32,t:q}) for v in coords]
        line = Matrix([point(i),point(j),point(t)]).det()
        check(f"Figure IV side ({i}, {j})", line-expand(line).coeff(t,4)
              *(t-i)*(t-j)*(t-contact)**2)
