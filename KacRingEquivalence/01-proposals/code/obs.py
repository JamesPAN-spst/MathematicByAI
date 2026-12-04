import numpy as np, sys
# Known markers eps; observation map eta0 -> (N delta_t)_{t=0..N-1} is linear in eta0: count eps with rank < N
def obsmat(eps):
    N=len(eps); M=np.zeros((N,N))
    for j in range(N):
        e=np.zeros(N); e[j]=1; s=e.copy()
        for t in range(N):
            M[t,j]=s.sum(); s=np.roll(eps*s,1)
    return M
for N in map(int,sys.argv[1:]):
    bad=0;tot=1<<N
    for m in range(tot):
        eps=1-2*((m>>np.arange(N))&1)
        if np.linalg.matrix_rank(obsmat(eps))<N: bad+=1
    print(N,bad,tot,round(bad/tot,4))
