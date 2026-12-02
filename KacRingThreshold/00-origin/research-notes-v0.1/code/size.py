import numpy as np
from eca_lib import *
for rule in [30,110,184,54]:
    out=[]
    for n in [10,12,14,16,18]:
        X=((np.arange(2**n)[:,None]>>np.arange(n))&1).astype(np.uint8)
        X=step(X,rule); X=step(X,rule); X=step(X,rule)
        out.append((n,round((n-H(X))/n/3,4)))
    print(rule,out)
