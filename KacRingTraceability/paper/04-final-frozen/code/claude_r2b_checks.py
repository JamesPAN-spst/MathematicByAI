import numpy as np, math, itertools, sympy as sp
from fractions import Fraction
from scipy.optimize import linprog
x=sp.symbols('x')
def hseq(eps):
    h=[1]
    for e in eps[:-1]: h.append(h[-1]*e)
    return h, math.prod(eps)
def Wm(eps,m):
    N=len(eps); h,P=hseq(eps); hh=h+[P*v for v in h]
    return np.array([[hh[j+t]*hh[j] for j in range(N)] for t in range(m)])
# 1) C-022: exact LP uniqueness for N=5,6 by LP (independent of GPT's counting)
def unique(W, eta):
    N=W.shape[1]
    res=linprog(c=eta, A_eq=W, b_eq=np.zeros(W.shape[0]), A_ub=np.diag(eta), b_ub=np.zeros(N), bounds=[(-1,1)]*N, method="highs")
    return res.status==0 and res.fun>-1e-7
for N in [5,6]:
    tot=[0]*N
    for eps in itertools.product([1,-1],repeat=N):
        for m in range(1,N+1):
            W=Wm(eps,m)
            tot[m-1]+=sum(unique(W,np.array(eta)) for eta in itertools.product([1,-1],repeat=N))
    print("C-022 LP check N=%d:"%N,[str(Fraction(t,4**N)) for t in tot])
# 2) C-023: exponentially ill-conditioned full-rank ring N=3p
def build(p):
    z=np.exp(2j*np.pi/p); best=None
    A=np.array(list(itertools.product([0,1],repeat=p-1)))
    vals=A@z**np.arange(1,p); idx=np.argsort(vals.real)
    # nearest pair search (sorted by real part, local window)
    for w in range(1,60):
        d=np.abs(vals[idx[w:]]-vals[idx[:-w]]); k=np.argmin(d)
        if best is None or d[k]<best[0]: best=(d[k],idx[k+w],idx[k])
    v=np.concatenate([[0],A[best[1]]-A[best[2]]])
    h=np.zeros(3*p,int)
    for j in range(p):
        s=1+2*v[j]; trip={3:(1,1,1),1:(1,1,-1),-1:(1,-1,-1)}[s]; h[j],h[j+p],h[j+2*p]=trip
    # group 0: choose minus position to avoid zeros at order 3 and 3p
    for pos in range(3):
        g=[1,1,1]; g[pos]=-1; h[0],h[p],h[2*p]=g
        H=sp.Poly(sum(int(c)*x**j for j,c in enumerate(h)),x)
        if sp.gcd(H,sp.Poly(x**(3*p)-1,x)).degree()==0: break
    if h[0]==-1: h=-h
    N=3*p; Hz=np.fft.fft(h)  # values at all N-th roots (conjugated order irrelevant for moduli)
    return N, np.abs(Hz).min(), best[0]*2, p*2**(-p/2)
for p in [7,11,13,17]:
    N,smin,bound,ref=build(p); print("C-023 p=%d N=%d sigma_min=%.3e  2|sum v z^j|=%.3e  p2^{-p/2}=%.3e"%(p,N,smin,bound,ref))
# 3) C-024: sigma_min tail for biased markers, P(sigma_min<=s)/s^2
rng=np.random.default_rng(1)
for r in [0.0,0.5]:
    for N in [512,2048]:
        a=(1+r)/2; S=[]; inv=[]
        for _ in range(1500):
            eps=np.where(rng.random(N)<a,1,-1); h=np.concatenate([[1],np.cumprod(eps[:-1])]); P=eps.prod()
            if P==1: Hz=np.fft.fft(h)
            else: Hz=np.fft.fft(h*np.exp(1j*np.pi*np.arange(N)/N))
            m=np.abs(Hz); S.append(m.min()); inv.append((m**-2).sum() if m.min()>1e-9 else np.nan)
        S=np.array(S); inv=np.array(inv)
        print("C-024 r=%.1f N=%d  P(smin<=0.5)=%.3f P(smin<=0.25)=%.3f  median sum|H|^-2/lnN=%.2f"%(r,N,(S<=.5).mean(),(S<=.25).mean(),np.nanmedian(inv)/math.log(N)))
# 4) C-025 critical criterion H_c
from scipy.stats import norm
from scipy.optimize import brentq
def Hc(c):
    k=np.arange(-60,61); p=norm.cdf((k+.5)*c)-norm.cdf((k-.5)*c); p=p[p>0]; return -(p*np.log2(p)).sum()
print("C-025: H_c=1 at c=%.4f ; H_c(4.5)=%.4f"%(brentq(lambda c:Hc(c)-1,0.5,6),Hc(4.5)))
# 5) A-023: two-marker min collision distance 2N/g
for N in range(4,13):
    T=np.array(list(itertools.product([0,1,-1],repeat=N)))[1:]; wt=(T!=0).sum(1)
    for a in range(1,N):
        g=math.gcd(a,N)
        if g==1 or 2*a==N: continue
        eps=[1]*N; eps[a-1]=-1; eps[N-1]=-1
        z=~(T@Wm(eps,N).T).any(1); sm=wt[z].min()
        if sm!=2*N//g: print("A-023 MISMATCH",N,a,sm,2*N//g)
print("A-023 two-marker check done (N<=12)")
