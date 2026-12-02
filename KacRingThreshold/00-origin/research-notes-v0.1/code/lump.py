import numpy as np, itertools, collections
def loc(rule,a,b,c): return (rule>>((a<<2)|(b<<1)|c))&1
pats=list(itertools.product([0,1],repeat=6))
Ps=[p for p in range(16) if p not in (0,15)]  # P(x,y) = (p>>(2x+y))&1
def proj(p,x,y): return (p>>(2*x+y))&1
exact=[];best={}
for f in range(256):
    for p in Ps:
        groups=collections.defaultdict(list)
        for z in pats:
            s1=[loc(f,z[k-1],z[k],z[k+1]) for k in range(1,5)]   # cells 1..4
            s2=[loc(f,s1[k-1],s1[k],s1[k+1]) for k in range(1,3)] # cells 2,3 = block i
            key=(proj(p,z[0],z[1]),proj(p,z[2],z[3]),proj(p,z[4],z[5]))
            groups[key].append(proj(p,*s2))
        err=0;g=0
        for key,v in groups.items():
            ones=sum(v); err+=min(ones,len(v)-ones)
            if ones*2>len(v): g|=1<<((key[0]<<2)|(key[1]<<1)|key[2])
        d=err/64
        if f not in best or d<best[f][0]: best[f]=(d,p,g)
        if d==0 and g not in (0,255): exact.append((f,p,g))
fs=sorted({e[0] for e in exact})
print("exact nontrivial (f,P,g):",len(exact),"distinct f:",len(fs))
print(fs)
for f in [30,54,110,184,90,150,105,128,232,22]:
    print(f,best[f], [e for e in exact if e[0]==f][:4])
import statistics
ds=[best[f][0] for f in range(256)]
print("hist of best defect:",collections.Counter(round(x,3) for x in ds).most_common(12))
