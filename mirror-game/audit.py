"""Run with Python 3. No third-party packages needed."""
from itertools import combinations
cards = [["Sum of Four","Sum","s-4","1,3"],
         ["Zero Balance","Sum","s","-2,2"],
         ["Step of Three","Step","(x-y)**2-9","1,4"],
         ["Shifted Cross","Cross","(x-1)*(y-1)","1,3 1,1"],
         ["Rectangular Hyperbola","Bilinear","p-4","2,2 -2,-2"],
         ["Shifted Hyperbola","Bilinear","p-s-2","2,4 0,-2"],
         ["Centered Five-Circle","Circle","q-25","5,0 3,4"],
         ["Diagonal-Shifted Circle","Circle","q-2*s-8","0,4 2,-2"],
         ["Eisenstein Ellipse","Conic","q-p-7","3,2 3,1 -3,-1"],
         ["Origin-Passing Conic","Conic","q+p-3*s","0,0 3,0 2,2"],
         ["Parallel Sum Lines","Two sums","(s-2)*(s+4)","1,1 -2,-2"],
         ["Biquadratic Octave","Biquadratic","p**2-5*q+45","0,3 2,5"]]
I = range(-5,6)
def hit(i,x,y):
    s,p,q=x+y,x*y,x*x+y*y
    return [s-4,
            s,
            (x-y)**2-9,
            (x-1)*(y-1),
            p-4,
            p-s-2,
            q-25,
            q-2*s-8,
            q-p-7,
            q+p-3*s,
            (s-2)*(s+4),
            p**2-5*q+45][i]==0

def proves(i,H):
    S={x+y for x,y in H}
    if i<3: return bool(H)
    if i==3: return bool(H) and len(set.intersection(*(set(z) for z in H)))==1
    if i==11: return len({x*x+y*y for x,y in H})>=2
    if i not in (8,9): return len(S)>=2
    for (a,b),(c,d),(e,f) in combinations([(x+y,x*y) for x,y in H],3):
        if (c-a)*(f-b)!=(e-a)*(d-b): return True
    return False

for i,(name,family,formula,witness) in enumerate(cards):
    H=[(x,y) for x in I for y in I if x<=y and hit(i,x,y)]
    assert all(hit(i,x,y)==hit(i,y,x) for x in I for y in I)
    W=[tuple(map(int,z.split(','))) for z in witness.split()]
    assert all(hit(i,*z) for z in W)
    assert proves(i,W[1:] if i==3 else W)
    diag=sum(x==y for x,y in H)
    assert 2*len(H)-diag==[7,11,16,21,6,4,12,8,12,6,16,12][i]
    scans=next(C for n in range(12) for C in combinations(I,n)
               if proves(i,[z for z in H if set(C).intersection(z)]))
    print(i+1,2*len(H)-diag,len(H),diag,len(scans),*scans,'|',*('%d,%d'%z for z in H))

