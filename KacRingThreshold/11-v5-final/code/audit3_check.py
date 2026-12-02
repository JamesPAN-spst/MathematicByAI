"""Exhaustive checks of the third-review claims (A)-(E) and the 4th-moment identity."""
import itertools, numpy as np
from math import gcd
from collections import Counter
def v2(n):
    k=0
    while n%2==0: n//=2; k+=1
    return k
def colours(b,t):            # c_i = sum_{k=1..t} b_{i-k} mod 2  (with multiplicity)
    N=len(b); return tuple(sum(b[(i-k)%N] for k in range(1,t+1))%2 for i in range(N))
ok=True
for N in range(2,11):
    B=list(itertools.product([0,1],repeat=N))
    for t in range(1,2*N+1):
        g=gcd(N,t); m=N//g; q=t//g
        cp=Counter(colours(b,t) for b in B)                       # fair markers: uniform b
        cm=Counter(tuple(1-x for x in c) for c in cp.elements())
        tv=0.5*sum(abs(cp[c]-cm[c]) for c in set(cp)|set(cm))/2**N
        predA = 1.0 if v2(t)>v2(N) else 0.0
        if abs(tv-predA)>1e-12: ok=False; print("A fail",N,t,tv)
        if q%2==0:   # (B) supports and sublattice parity (any mu: support check)
            Bp={sum(c) for c in cp}; Bm={N-x for x in Bp}
            if Bp!=set(range(0,N-g+1,2)) or Bm!=set(range(g,N+1,2)): ok=False; print("B fail",N,t)
            for c in cp:
                if any(sum(c[i] for i in range(N) if i%g==j)%2 for j in range(g)): ok=False
            # (C)/(D) fair TV of B_t
            wp=Counter(sum(c) for c in cp.elements()); wm=Counter(N-x for x in wp.elements())
            tvB=0.5*sum(abs(wp[x]-wm[x]) for x in set(wp)|set(wm))/2**N
            if g==2 and abs(tvB-2**(1-m))>1e-12: ok=False; print("C fail",N,t,tvB)
            if g%2==0 and tvB>g*2**(-m)+1e-12: ok=False; print("D fail",N,t,tvB)
            if (N,t)==(6,4): print("N=6,t=4 TV(B_t) =",tvB)
print("A-D exhaustive (N<=10, t<=2N):", ok)
# (E) reconstruction, Monte Carlo
rng=np.random.default_rng(1)
def reconstruct(c,t,mu):
    N=len(c); g=gcd(N,t); d=[(c[(i+1)%N]+c[i])%2 for i in range(N)]   # d_i = b_i + b_{i-t}
    bh=[None]*N
    for s in range(g):
        cyc=[s]; 
        while (cyc[-1]+t)%N!=s: cyc.append((cyc[-1]+t)%N)
        cand=[]
        for start in (0,1):
            vals={cyc[0]:start}
            for a,bidx in zip(cyc,cyc[1:]): vals[bidx]=(d[bidx]+vals[a])%2   # b_{i}=d_i+b_{i-t}, i=a+t
            cand.append(vals)
        w=[sum(v.values()) for v in cand]
        pick = cand[0] if (w[0]<=w[1])==(mu<0.5) else cand[1]
        for k,v in pick.items(): bh[k]=v
    hvec=[(c[i]+colours(bh,t)[i])%2 for i in range(N)]
    return bh, (hvec[0] if len(set(hvec))==1 else 0)
for N,t,mu in [(60,4,0.2),(61,6,0.3),(64,8,0.15)]:
    err=0; T=300
    for _ in range(T):
        b=list((rng.random(N)<mu).astype(int)); h=int(rng.integers(2))
        c=tuple((x+h)%2 for x in colours(b,t))
        bh,hh=reconstruct(c,t,mu); err += (hh!=h) or (bh!=b)
    g=gcd(N,t); r=1-2*mu
    print("E: N=%d t=%d mu=%.2f  error rate %.3f  bound %.3f"%(N,t,mu,err/T,min(1,g*np.exp(-N*r*r/(2*g)))))
# 4th moment identity E[X_i1 X_i2 X_i3 X_i4] = r^{2(i2-i1+i4-i3)} for sorted, i4-i1<t<=N/2
N,t,mu=12,5,0.3; r=1-2*mu
def X(e,i): return np.prod([e[(i-k)%N] for k in range(1,t+1)])
worst=0
E=list(itertools.product([1,-1],repeat=N)); W=[np.prod([mu if x==-1 else 1-mu for x in e]) for e in E]
for i1 in range(3):
    for i2 in range(i1,i1+t):
        for i3 in range(i2,i1+t):
            for i4 in range(i3,i1+t):
                ex=sum(w*X(e,i1)*X(e,i2)*X(e,i3)*X(e,i4) for e,w in zip(E,W))
                worst=max(worst,abs(ex-r**(2*(i2-i1+i4-i3))))
print("4th-moment identity max error:",worst)
