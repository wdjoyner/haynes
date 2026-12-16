from sympy import *
l,m=symbols('l m')
def run(al,be):
    f=[(l-1)**2*(l-al),l*(l-1)**2*(l-be),l**2]
    d=[diff(x,l) for x in f]
    u=[cancel((f[1]*d[2]-f[2]*d[1])/(l-1)),cancel((f[2]*d[0]-f[0]*d[2])/(l-1)),cancel((f[0]*d[1]-f[1]*d[0])/(l-1))]
    um=[x.subs(l,m) for x in u]
    cr=[cancel(expand(u[1]*um[2]-u[2]*um[1])/(l-m)),cancel(expand(u[2]*um[0]-u[0]*um[2])/(l-m)),cancel(expand(u[0]*um[1]-u[1]*um[0])/(l-m))]
    w=symbols('w')
    G=groebner(cr+[w*(l-m)-1],w,l,m,order='lex')
    mp_=[g for g in G.exprs if not g.has(w) and not g.has(l)][0]
    print("alpha,beta=",al,be," bitangent contact polynomial:",factor(mp_))
    quad=[fa for fa,_ in factor_list(mp_)[1] if degree(fa,m)==2]
    P1=2*l**3-(be+1)*l**2-(be+1)*l+2*al; P2=2*l**3-(be+2)*l**2-(be+2)*l+4*al
    for mq in quad:
        red=lambda e: rem(expand(e),mq,m)
        a=[red(x) for x in um]
        # is it the bitangent x3=0 ?
        if red(a[0])==0 and red(a[1])==0: print("  factor",mq,": this is L (x3=0)"); continue
        ok=True
        for x in ([a[1],-a[0],0],[0,a[2],-a[1]]):
            q=expand(sum(xi*ui for xi,ui in zip(x,u)))
            q=sum(red(c)*l**k for (k,),c in Poly(q,l).terms())
            qq,r=div(Poly(q,l),Poly(mq.subs(m,l),l))
            r=[red(c) for c in r.all_coeffs()]
            cub=Poly([red(c) for c in qq.all_coeffs()],l)
            cc=cub.all_coeffs(); cc=[0]*(4-len(cc))+cc
            M=Matrix([cc,Poly(P1,l).all_coeffs(),Poly(P2,l).all_coeffs()])
            minors=[red(M[:,[j for j in range(4) if j!=k]].det()) for k in range(4)]
            print("  factor",mq,": remainder",r," 3x3 minors with P1,P2:",minors)
run(Integer(3),Integer(-2)); run(Rational(1,2),Integer(5))
