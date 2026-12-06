"""块 A 的快速核对（Claude, 2026-12-06）。
(1) rank W_T = min(T+1, N - deg gcd(H, x^N - Pi))  对全部标记穷举, N<=12
(2) 随机公平标记下 Q 上秩亏的比例，奇偶 N 对比
用法: python3 -I blockA_check.py
"""
import numpy as np, itertools
from sympy import Poly, symbols, gcd
x = symbols('x')
def hseq(eps):
    h=[1]
    for e in eps: h.append(h[-1]*e)
    return h  # h[N] = Pi
def Wmat(eps,T):
    N=len(eps); W=np.zeros((T+1,N),np.int64); m=np.ones(N,np.int64); pos=np.arange(N)
    for t in range(T+1):
        W[t]=m; m=m*np.array(eps)[pos%N]; pos=pos+1
    return W
def gdeg(eps):
    h=hseq(eps); N=len(eps); Pi=h[N]
    H=Poly(sum(h[k]*x**k for k in range(N)),x); return Poly(x**N-Pi,x).gcd(H).degree()
bad=0; tot=0
for N in range(3,11):
    for eps in itertools.product([1,-1],repeat=N):
        g=gdeg(eps); W=Wmat(eps,N-1)
        for T in range(N):
            tot+=1
            if np.linalg.matrix_rank(W[:T+1].astype(float))!=min(T+1,N-g): bad+=1
print("(1) rank formula violations:",bad,"of",tot)
rng=np.random.default_rng(7)
for N in list(range(15,41,1)):
    k=sum(gdeg(list(np.where(rng.random(N)<0.5,-1,1)))>0 for _ in range(400))
    print(f"(2) N={N:2d} P(rank-deficient)~{k/400:.3f}  sqrt(2/(pi N))*2={2*np.sqrt(2/np.pi/N):.3f}")
