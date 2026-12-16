from common import *
def rank_net(forms,pars,pt,deg=4):
    co=lambda P:[Poly(expand(P)+0*lam**deg,lam).coeff_monomial(lam**k) for k in range(deg+1)]
    base=[Matrix(co(f.subs(pt))) for f in forms]
    full=Matrix.hstack(*base)
    for j in range(deg+1):
        e=Matrix([1 if i==j else 0 for i in range(deg+1)])
        if Matrix.hstack(full,e).rank()>full.cols: full=Matrix.hstack(full,e)
    inv=full.inv(); k=len(forms)
    vecs=[[Matrix(co(diff(f,p).subs(pt))) for f in forms] for p in pars]
    for X in (lambda P: diff(P,lam), lambda P: lam*diff(P,lam), lambda P: expand(lam**2*diff(P,lam)-deg*lam*P)):
        vecs.append([Matrix(co(X(f.subs(pt)))) for f in forms])
    T=Matrix([sum([list((inv*v)[k:]) for v in vv],[]) for vv in vecs])
    return T.rank()
al,be,a,b,c=symbols('alpha beta a b c')
print("S5 curve family (alpha): dim of family+PGL2 orbit in Gr(3,5) =",rank_net([lam**2-al*lam+1,lam**2*(lam**2-al*lam+1),lam**2],[al],{al:Rational(7,3)})," (expect 1+3=4)")
print("S6 curve family (alpha,beta):",rank_net([(lam-1)**2*(lam-al),lam*(lam-1)**2*(lam-be),lam**2],[al,be],{al:3,be:-2})," (expect 2+3=5)")
q=a*lam**2+2*b*lam+c
print("S8 curve family (a,b,c):",rank_net([(lam-1)**2*q,lam*(lam-1)**2,lam*q],[a,b,c],{a:2,b:-3,c:5})," (expect 2+3=5; so (a:b:c) carries the 2 curve moduli and only ONE more parameter is left for L)")
