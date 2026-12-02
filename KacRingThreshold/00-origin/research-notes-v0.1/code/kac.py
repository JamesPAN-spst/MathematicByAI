import numpy as np
rng=np.random.default_rng(0)
mu=0.1; r=1-2*mu
print("N, t*_pred=ln(sqrt N)/|ln r|, t*_obs (first t with |delta_t - r^t| > 3/sqrt(N)... use crossing |r^t| < 2/sqrtN), sup_{t<N/4}|dev|*sqrt(N)")
for N in [10**2,10**3,10**4,10**5,10**6]:
    devs=[];tobs=[]
    for rep in range(20):
        m=(rng.random(N)<mu)
        s=np.ones(N,dtype=np.int8)  # all white: delta0=1
        T=min(N//4,400)
        d=[]
        for t in range(T):
            d.append(s.mean())
            s=np.roll(np.where(m,-s,s),1)
        d=np.array(d); pred=r**np.arange(T)
        devs.append(np.abs(d-pred).max()*np.sqrt(N))
        # macro "signal" lost in noise: first t where |pred|<sd of fluctuations
        sd=np.std(d[T//2:]) if T>40 else np.nan
        tobs.append(np.argmax(np.abs(pred)<2*sd) if sd==sd else np.nan)
    print(N, round(np.log(np.sqrt(N))/abs(np.log(r)),1), round(np.nanmean(tobs),1), round(np.mean(devs),2))
