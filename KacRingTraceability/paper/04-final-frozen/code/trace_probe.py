"""Kac 环可追溯性探针（Claude, 2026-12-06）。已知标记 eps，未知初色 eta0，观测 S_0..S_T。
输出：每个 (N, 标记样本) 的
  rankQ   : 完整记录 (T=N-1) 下 W 在 Q 上的秩
  T_inj   : 使 eta0 -> S_{0:T} 在 {±1}^N 上单射的最小 T（None=完整记录也不单射）
  T_typ   : 使 R_T/N <= 0.01 的最小 T（eta0 均匀，R_T = H(eta0|S_{0:T}) 精确计数）
用法: python3 -I trace_probe.py [N_max]
"""
import numpy as np, sys
def Wmat(eps,T):
    N=len(eps); W=np.zeros((T+1,N),np.int64); m=np.ones(N,np.int64); pos=np.arange(N)
    for t in range(T+1):
        W[t]=m; m=m*eps[pos%N]; pos=pos+1
    return W
def probe(eps):
    N=len(eps); W=Wmat(eps,N-1); rk=np.linalg.matrix_rank(W.astype(float))
    X=1-2*((np.arange(2**N)[:,None]>>np.arange(N))&1); S=X@W.T
    key=np.zeros(2**N,np.uint64); Tinj=None; Ttyp=None
    for t in range(N):
        key=key*np.uint64(1000003)+(S[:,t]+N).astype(np.uint64)
        _,c=np.unique(key,return_counts=True)
        R=(c*np.log2(c)).sum()/2**N            # H(eta0|S) = E log2 |fibre|
        if Ttyp is None and R/N<=0.01: Ttyp=t
        if len(c)==2**N: Tinj=t; break
    return rk,Tinj,Ttyp
if __name__=="__main__":
    rng=np.random.default_rng(1); Nmax=int(sys.argv[1]) if len(sys.argv)>1 else 16
    for N in range(8,Nmax+1,2):
        rows=[probe(np.where(rng.random(N)<0.5,-1,1)) for _ in range(10)]
        full=sum(r[0]==N for r in rows); inj=sum(r[1] is not None for r in rows)
        print(f"N={N:2d} 2N/log2N={2*N/np.log2(N):4.1f} fullrank={full}/10 injective={inj}/10",
              "T_inj:",sorted(r[1] for r in rows if r[1] is not None),
              "T_typ:",sorted(r[2] for r in rows if r[2] is not None),
              "| rank-deficient but injective:",sum(r[0]<N and r[1] is not None for r in rows))
