import numpy as np, itertools, collections, sys
def eps_all(N):
    M=1<<N; return 1-2*((np.arange(M)[:,None]>>np.arange(N))&1).astype(np.int8)
def canon_rot(e):
    N=len(e); b=tuple((1-e)//2); return min(b[k:]+b[:k] for k in range(N))
def words(e,T):
    N=len(e); return collections.Counter(tuple(e[(i+np.arange(T))%N]) for i in range(N))
def walsh(e,T,maxord):
    N=len(e); out=[]
    for mask in range(1,1<<T):
        J=[j for j in range(T) if mask>>j&1]
        runs=sum(1 for j in J if j-1 not in J)
        if 2*runs<=maxord:
            out.append(int(sum(np.prod(e[(i+np.array(J))%N]) for i in range(N))))
    return tuple(out)
# (a) law of (S_0..S_T) under iid uniform colours vs word counts
def law(e,T):
    N=len(e); X=eps_all(N).astype(np.int32); rows=[X.sum(1)]
    for t in range(T): X=np.roll(e*X,1,axis=1); rows.append(X.sum(1))
    return tuple(sorted(collections.Counter(map(tuple,np.stack(rows,1))).items()))
print("(a) law <-> word counts")
for N in range(3,10):
    E=[e for e in eps_all(N)]; reps={}
    for e in E: reps.setdefault(canon_rot(e),e)
    reps=list(reps.values()); bad=0
    for T in range(1,N):
        L=collections.defaultdict(set); W=collections.defaultdict(set)
        for k,e in enumerate(reps):
            L[law(e,T)].add(k); W[tuple(sorted(words(e,T).items()))].add(k)
        if sorted(map(sorted,L.values()))!=sorted(map(sorted,W.values())): bad+=1; print(" mismatch",N,T)
    print(" N",N,"ok" if bad==0 else bad)
# (b) optimality: exists pair equal on orders < r_T, different word counts?
print("(b) optimal-order pairs: (T,N,m) -> exists?")
for T in (2,3,4):
    rT=2*((T+1)//2)
    for N in range(T+1,15):
        E=eps_all(N); reps={}
        for e in E: reps.setdefault(canon_rot(e),e)
        res=[]
        for m in range(2,N//2+1):
            G=collections.defaultdict(set)
            for e in reps.values():
                if (e==-1).sum()!=m: continue
                G[walsh(e,T,rT-2)].add(tuple(sorted(words(e,T).items())))
            if any(len(v)>1 for v in G.values()): res.append(m)
        print(" T",T,"N",N,"m with pair:",res,flush=True)
