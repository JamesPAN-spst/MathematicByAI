import numpy as np
def ac(h): return np.array([int((h*np.roll(h,-t)).sum()) for t in range(len(h))])
def eps_from_h(h):  # Pi=+1 sector: eps_j = h_j h_{j+1}
    return h*np.roll(h,-1)
def dihedral_eq(e1,e2):
    N=len(e1)
    for R in (e2,e2[::-1]):
        for k in range(N):
            if (np.roll(R,k)==e1).all(): return True
    return False
def hset(N,S):
    h=np.ones(N,int); h[list(S)]=-1; return h
U=[0,1,4,10,12,17]; V=[0,1,8,11,13,17]
bad=[]
for N in range(18,80):
    a,b=hset(N,[u%N for u in U]),hset(N,[v%N for v in V])
    same=(ac(a)==ac(b)).all(); de=dihedral_eq(eps_from_h(a),eps_from_h(b))
    if not same or de: bad.append((N,same,de))
print("Bloom pair, N=18..79 failures:",bad)
# Singer: quadratic... use (13,4,1) and (31,6,1) difference sets, multipliers
def diffset_check(p,D):
    d=sorted({(x-y)%p for x in D for y in D if x!=y}); return len(d)==p-1
for p,D in [(13,[0,1,3,9]),(31,[1,5,11,24,25,27])]:
    assert diffset_check(p,D)
    classes=[]
    for a in range(1,p):
        S=sorted({(a*x)%p for x in D}); h=hset(p,S); e=eps_from_h(h)
        if not any(dihedral_eq(e,c) for c in classes): classes.append(e)
    h=hset(p,D); print(p,"autocorr",ac(h)[:6],"... distinct D_N classes among multiplier images:",len(classes))
# chirality count: +-1 seqs of length n not equal (up to shift & global sign) to reversal
for n in range(2,10):
    cnt=0
    for m in range(1<<n):
        s=1-2*((m>>np.arange(n))&1); r=s[::-1]
        if not any((np.roll(r,k)==sg*s).all() for k in range(n) for sg in (1,-1)): cnt+=1
    print("n",n,"chiral",cnt)
