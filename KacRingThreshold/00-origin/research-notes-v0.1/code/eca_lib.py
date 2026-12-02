import numpy as np
def step(X,rule):
    l=np.roll(X,1,1); r=np.roll(X,-1,1)
    tab=np.array([(rule>>k)&1 for k in range(8)],dtype=np.uint8)
    return tab[(l<<2)|(X<<1)|r]
def H(X):
    w=(1<<np.arange(X.shape[1])).astype(np.int64)
    _,c=np.unique(X.astype(np.int64)@w,return_counts=True); p=c/c.sum()
    return -(p*np.log2(p)).sum()
