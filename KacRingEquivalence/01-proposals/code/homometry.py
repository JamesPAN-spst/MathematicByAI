import numpy as np, sys, collections
def run(N):
    M=1<<N
    E=1-2*((np.arange(M)[:,None]>>np.arange(N))&1).astype(np.int8)   # eps_j, -1 = marker on edge j->j+1
    # 1) simulate Kac ring from all-white
    s=np.ones((M,N),np.int8); traj=[]
    for t in range(1,N+1):
        s=np.roll(E*s,1,axis=1); traj.append(s.sum(1,dtype=np.int32))
    traj=np.stack(traj,1)               # N*delta_t, t=1..N
    # 2) prefix-parity sequence sigma_j = prod_{k<j} eps_k ; Pi
    sig=np.cumprod(np.concatenate([np.ones((M,1),np.int8),E[:,:-1]],1),axis=1).astype(np.int32)
    Pi=E.prod(1).astype(np.int32)
    ac=np.zeros((M,N),np.int32)
    for t in range(1,N+1):
        sh=np.concatenate([sig[:,t:], sig[:,:t]*Pi[:,None]],1) if t<N else sig*Pi[:,None]
        ac[:,t-1]=(sig*sh).sum(1)
    assert (ac==traj).all(), "dictionary fails"
    assert ((traj-N)%4==0)[:, 1::2].all()  # even t (index t-1 odd) : N delta_t = N mod 4
    # dihedral canonical form of eps
    w=(1<<np.arange(N)).astype(np.int64)
    best=None
    for R in (E, E[:,::-1]):
        b=((1-R)//2).astype(np.int64)
        for k in range(N):
            c=np.roll(b,k,1)@w
            best=c if best is None else np.minimum(best,c)
    orbits=len(np.unique(best))
    keys=np.unique(traj,axis=0,return_inverse=True)[1].ravel()
    classes=keys.max()+1
    # nontrivial classes: classes containing >1 dihedral orbit
    d=collections.defaultdict(set)
    for kk,o in zip(keys,best): d[kk].add(o)
    nontriv=[v for v in d.values() if len(v)>1]
    ex=None
    if nontriv:
        v=sorted(min(nontriv,key=lambda s:min(s)))[:2]; ex=[format(x,f'0{N}b')[::-1] for x in v]
    bad=set().union(*nontriv) if nontriv else set()
    frac=np.isin(best,np.array(sorted(bad),dtype=np.int64)).mean() if bad else 0.0
    return orbits,classes,len(nontriv),round(float(frac),4),ex
# usage: python3 homometry.py NMAX NMIN
for N in range(int(sys.argv[2]),int(sys.argv[1])+1):
    print(N,*run(N),flush=True)
