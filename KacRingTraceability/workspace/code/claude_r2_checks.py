import sympy as sp, math, itertools
x=sp.symbols('x')
def hseq(eps):
    h=[1]
    for e in eps[:-1]: h.append(h[-1]*e)
    return h, math.prod(eps)
def gcdinfo(eps):
    N=len(eps); h,P=hseq(eps)
    H=sum(c*x**j for j,c in enumerate(h))
    g=sp.gcd(sp.Poly(H,x),sp.Poly(x**N-P,x))
    return P,g
def smin(eps,maxs=6):
    import numpy as np
    N=len(eps); h,P=hseq(eps)
    hh=[h[j%N]*(P if (j//N)%2 else 1) for j in range(2*N)]
    C=np.array([[hh[j+t] for j in range(N)] for t in range(N)])
    for s in range(1,maxs+1):
        for S in itertools.combinations(range(N),s):
            sub=C[:,S]
            for sg in itertools.product([1,-1],repeat=s-1):
                v=sub@np.array((1,)+sg)
                if not v.any(): return s
    return None
for M in [3,15]:
    tl=[-1]+[1]*(M-2)+[-1]; eps=tl+tl
    P,g=gcdinfo(eps); N=2*M
    print("N",N,"P",P,"gcd",sp.factor(g.as_expr()),"deg",g.degree(),"smin",smin(eps,3))
# M=105 gcd only
M=105; tl=[-1]+[1]*(M-2)+[-1]; P,g=gcdinfo(tl+tl); print("N",2*M,"gcd==x^M+1:",sp.expand(g.as_expr()-(x**M+1))==0)
# C4(3) critical bound
def hbar(c):
    r=math.exp(-c*c/8); mu=2*r/(1-r)
    return (1+mu)*math.log2(1+mu)-mu*math.log2(mu)+mu, r, mu
for c in [4.5,5,5.3]: print(c, ["%.4f"%v for v in hbar(c)])
# check (k-1/2)^2 >= k/4 and Hoeffding-step identity
print(all((k-.5)**2-k/4>=0 for k in range(1,1000)))
