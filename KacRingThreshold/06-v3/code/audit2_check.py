import itertools, numpy as np
from math import gcd
def rank2(A):
    A=A.copy()%2; n,m=A.shape; r=0
    for c in range(m):
        piv=[i for i in range(r,n) if A[i,c]]
        if not piv: continue
        A[[r,piv[0]]]=A[[piv[0],r]]
        for i in range(n):
            if i!=r and A[i,c]: A[i]^=A[r]
        r+=1
        if r==n: break
    return r
bad=0
for N in range(2,17):
    P=np.roll(np.eye(N,dtype=np.uint8),1,axis=0)  # (Pb)_i=b_{i-1}
    for t in range(1,2*N+1):
        A=np.zeros((N,N),dtype=np.uint8); Q=np.eye(N,dtype=np.uint8)
        for k in range(t): Q=(P@Q)%2; A^=Q
        g=gcd(N,t); q=t//g
        pred = N-g if q%2==0 else N-g+1
        if rank2(A)!=pred: bad+=1; print("rank mismatch",N,t,rank2(A),pred)
        # image characterisation: class parities p_j (j mod g): all equal (q odd) / all zero (q even)
        if N<=12:
            imgs={tuple((A@np.array(b))%2) for b in itertools.product([0,1],repeat=N)}
            cnt=0
            for c in itertools.product([0,1],repeat=N):
                p=[sum(c[i] for i in range(N) if i%g==j)%2 for j in range(g)]
                ok = all(x==0 for x in p) if q%2==0 else len(set(p))==1
                cnt+=ok
                if ok != (c in imgs): bad+=1
            assert cnt==len(imgs)
print("F2 rank/image mismatches:",bad)
# N=5,t=2 coarse-graining counterexample
N=5;t=2
def S_plus(eps,t):
    N=len(eps); return sum(np.prod([eps[(i-k)%N] for k in range(1,t+1)]) for i in range(N))
Sp=sorted({S_plus(e,t) for e in itertools.product([1,-1],repeat=N)})
print("N=5,t=2 support S+:",Sp," Y+:",sorted({s//3 for s in Sp})," Y-:",sorted({(-s)//3 for s in Sp}))
# fair markers stroboscopic: exact TV for N odd, mu=1/2
from collections import Counter
for N in [5,7,9]:
    row=[]
    for t in range(0,2*N+2):
        C=Counter(S_plus(e,t) for e in itertools.product([1,-1],repeat=N))
        tv=0.5*sum(abs(C[s]-C[-s]) for s in set(C)|{-x for x in C})/2**N
        row.append(round(tv,3))
    print("N",N,"mu=1/2 TV over t=0..:",row)
# biased markers, N odd t odd: exact TV small N (does it vanish?)
for N in [7,9]:
    mu=0.2; out=[]
    for t in [1,3,5,7]:
        C=Counter()
        for e in itertools.product([1,-1],repeat=N):
            w=np.prod([mu if x==-1 else 1-mu for x in e]); C[S_plus(e,t)]+=w
        tv=0.5*sum(abs(C[s]-C[-s]) for s in set(C)|{-x for x in C})
        out.append(round(tv,4))
    print("N",N,"mu=0.2 t odd TV:",out)
