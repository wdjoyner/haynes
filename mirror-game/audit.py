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
         ["Parallel Sum Lines","Two sums","(s+4)*(s-2)","1,1 -2,-2"],
         ["Biquadratic Octave","Biquadratic","p**2-5*q+45","0,3 2,5"],
         ["Product Six","Bilinear","p-6","2,3 -2,-3"],
         ["Thirteen Circle","Circle","q-13","2,3 2,-3"],
         ["Far Corners","Conic","q+2*p-64","4,4 3,5 -3,-5"],
         ["Two Rings","Biquadratic","p**2-7*q+31","1,2 3,4"]]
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
            (s+4)*(s-2),
            p**2-5*q+45,p-6,q-13,q+2*p-64,p*p-7*q+31][i]==0

def proves(i,H):
    S={x+y for x,y in H}
    if i<3: return bool(H)
    if i==3: return bool(H) and len(set.intersection(*(set(z) for z in H)))==1
    if i in (11,15): return len({x*x+y*y for x,y in H})>=2
    if i not in (8,9,14): return len(S)>=2
    for (a,b),(c,d),(e,f) in combinations([(x+y,x*y) for x,y in H],3):
        if (c-a)*(f-b)!=(e-a)*(d-b): return True
    return False

def best(H, i, seed=(), mirror=False):
    # Only fixed family symmetries apply. In Step and Biquadratic,
    # sign partners contribute duplicate rows, so rank is unaffected.
    sets = [{z for z in H if a in z} for a in I]
    if mirror:
        sets.append({z for z in H if z[0]==z[1]})
    for n in range(len(sets)+1):
        for C in combinations(range(len(sets)),n):
            if proves(i,set(seed).union(*(sets[j] for j in C))):
                return n,tuple(j-5 if j<11 else 'mirror' for j in C)
    raise ValueError("No determining set")

def inspect(i):
    H=[(x,y) for x in I for y in I if x<=y and hit(i,x,y)]
    W=[tuple(map(int,z.split(','))) for z in cards[i][3].split()]
    assert all(hit(i,*z) for z in W)
    assert proves(i,W[1:] if i==3 else W)
    full=set(H)|{(y,x) for x,y in H}
    assert full=={(x,y) for x in I for y in I if hit(i,x,y)}
    menu=(sum(x==y for x,y in H),sum(y==0 for x,y in full),
          'yes' if all((-x,-y) in full for x,y in full) else 'no')
    A,choice=best(H,i)
    B=best(H,i,mirror=True)[0]
    C=best(H,i,[tuple(sorted(W[0]))],True)[0]
    return H,menu,(len(full),len(H),menu[0],A,B,C),choice

if __name__=='__main__':
    print("Case hits orbits diagonal A B C | columns for A")
    for i in range(len(cards)):
        H,menu,counts,choice=inspect(i)
        print(i+1,*counts,'|',*choice)
    assert [inspect(i)[2] for i in range(16)] == [
        (7,4,1,1,1,0),(11,6,1,1,1,0),(16,8,0,1,1,0),(21,11,1,1,1,1),
        (6,4,2,2,1,1),(4,2,0,2,2,1),(12,6,0,1,1,1),(8,4,0,1,1,1),
        (12,6,0,2,2,1),(6,4,2,2,2,1),(16,9,2,1,1,1),(12,6,0,2,2,1),
        (4,2,0,2,2,1),(8,4,0,1,1,1),(6,4,2,3,2,2),(16,8,0,2,2,1)]

    # General Bilinear variation. Check every pair of distinct mirror orbits.
    keys = {1:(0,1,-4), 2:(0,1,0), 4:(1,-1,1),
            5:(1,0,-4), 6:(1,-1,-2), 13:(1,0,-6)}
    checked = 0
    for case,(a,b,c) in keys.items():
        H = inspect(case-1)[0]
        assert len(H) >= 2
        assert H == [(x,y) for x in I for y in I if x<=y and a*x*y+b*(x+y)+c==0]
        for (s,p),(t,r) in combinations([(x+y,x*y) for x,y in H],2):
            u,v,w = s-t,r-p,p*t-s*r
            assert any((u,v,w)) and u*b==v*a and v*c==w*b and w*a==u*c
            checked += 1
    print("General Bilinear proofs checked:",checked)
