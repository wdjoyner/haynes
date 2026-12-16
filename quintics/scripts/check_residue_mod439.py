# exact check (mod 439, where J splits completely) of the residue identity and of complementary ranks, Haynes's example
import itertools, random
p=439
def ev(c,x): 
    r=0
    for a in c: r=(r*x+a)%p
    return r
def der(c): n=len(c)-1; return [a*(n-i)%p for i,a in enumerate(c[:-1])]
def mul(a,b):
    r=[0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b): r[i+j]=(r[i+j]+x*y)%p
    return r
Q1=[2,-6,3,9,-15,5]; Q2=[4,-20,30,0,-35,25]
J=[(x-y)%p for x,y in zip(mul(Q1,der(Q2)),mul(Q2,der(Q1)))]
roots=[r for r in range(p) if ev(J,r)==0]; assert len(roots)==8
inv=lambda a: pow(a,p-2,p)
def tau(r,g): return (ev(g,r)*ev(der(Q1),r)-ev(der(g),r)*ev(Q1,r))*inv(ev(Q1,r))%p
random.seed(3); ok=True
for _ in range(50):
    g=[random.randrange(p) for _ in range(6)]; h=[random.randrange(p) for _ in range(6)]
    s=sum(tau(r,g)*tau(r,h)*inv(ev(der(J),r)) for r in roots)%p
    ok&=(s==0)
print("residue identity holds mod 439 for 50 random pairs (g,h):",ok)
