import numpy as np, itertools, json
def step(X,rule):  # X: (M,n) uint8
    l=np.roll(X,1,1); r=np.roll(X,-1,1)
    idx=(l<<2)|(X<<1)|r
    tab=np.array([(rule>>k)&1 for k in range(8)],dtype=np.uint8)
    return tab[idx]
n=16
X0=((np.arange(2**n)[:,None]>>np.arange(n))&1).astype(np.uint8)
w=(1<<np.arange(n)).astype(np.int64)
def H(X):
    codes=X.astype(np.int64)@w
    _,c=np.unique(codes,return_counts=True); p=c/c.sum()
    return -(p*np.log2(p)).sum()
# equivalence classes of ECA (reflection/complement) - keep min rep
def refl(r): return sum(((r>>int(f"{k:03b}"[::-1],2))&1)<<k for k in range(8))
def comp(r): return sum((1-((r>>(7-k))&1))<<k for k in range(8))
reps=sorted({min(r,refl(r),comp(r),refl(comp(r))) for r in range(256)})
res={}
for rule in reps:
    X=X0.copy(); row=[]
    for t in range(1,7):
        X=step(X,rule); row.append(round((n-H(X))/n,3))
    res[rule]=row
print(len(reps))
for r in [0,4,30,45,54,60,90,105,110,150,184,170,204,15,51,232,22,18,106,73]:
    rr=min(r,refl(r),comp(r),refl(comp(r)))
    print(r, res[rr])
json.dump(res,open("eca_loss.json","w"))
