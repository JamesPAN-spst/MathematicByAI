import math, itertools, numpy as np, sympy as sp
x=sp.symbols('x')
def omega(n): return len(sp.primefactors(n))
def periodic(e):
    N=len(e); return any(N%p==0 and all(e[i]==e[(i+p)%N] for i in range(N)) for p in range(1,N))
for N in range(4,13):
    T=[]
    for s in range(1,N//2+2):
        for S in itertools.combinations(range(N),s):
            for sg in itertools.product([1,-1],repeat=s-1):
                v=np.zeros(N,int); v[list(S)]=(1,)+sg; T.append(v)
    T=np.array(T); wt=(T!=0).sum(1)
    found=[]
    for eps in itertools.product([1,-1],repeat=N):
        if eps[0]!=1: continue          # global flip symmetry
        h=[1]
        for e in eps[:-1]: h.append(h[-1]*e)
        P=math.prod(eps)
        g=sp.gcd(sp.Poly(sum(c*x**j for j,c in enumerate(h)),x),sp.Poly(x**N-P,x))
        if g.degree()==0: continue
        Ds=[d for d in sp.divisors(2*N) if (P==1)==(N%d==0) and sp.rem(g,sp.Poly(sp.cyclotomic_poly(d,x),x)).is_zero]
        sd=min(sp.Rational(N,d)*2**omega(d) for d in Ds)
        hh=h+[P*v for v in h]; C=np.array([[hh[j+t] for j in range(N)] for t in range(N)])
        z=~(T@C.T).any(1)
        sm=wt[z].min() if z.any() else None
        if sm is not None and sm<sd: found.append((periodic(eps),eps,int(sm),sd))
    ap=[f for f in found if not f[0]]
    print(N,"cases(eps0=+1):",len(found),"aperiodic:",len(ap), ap[:2])
