import numpy as np, math, itertools, collections
rng=np.random.default_rng(7)
def Qs(s,D): return np.sign(s)*D*np.floor(np.abs(s)/D+0.5)
N=16
X=np.array(list(itertools.product([1,-1],repeat=N)))
for trial in range(3):
    eps=rng.choice([1,-1],N); h=[1]
    for e in eps[:-1]: h.append(h[-1]*e)
    P=int(np.prod(eps)); hh=np.array(h+[P*v for v in h])
    W=np.array([[hh[j+t]*hh[j] for j in range(N)] for t in range(N)])
    S=X@W.T
    for c in [3.0,4.5]:
        Y=Qs(S,c*math.sqrt(N)).astype(int)
        cnt=collections.Counter(map(bytes,Y.astype(np.int8)))
        p=np.array(list(cnt.values()))/len(X); H=-(p*np.log2(p)).sum()
        print(f"trial{trial} P={P:+d} c={c}: H(Y)={H:.3f}  R_inf={N-H:.3f}  bound N(1-hbar)={'%.3f'%(N*(1-0.8804)) if c==4.5 else '-'}")
