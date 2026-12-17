# Gate-time triviality check for SUBLINEAR_GROWTH_NOISY_CENSUS_GATES_2026_12_17.md (not a pre-registered test).
# Approximates the Mazzarisi et al. 2025-26 increment estimator from its Methods text; their own code was not used.
# Triviality check (gate only): does observation error on measured density, with no process noise,
# make logistic (theta=1) batch curves look sublinear under a Mazzarisi-style increment estimator?
import numpy as np
from scipy.optimize import minimize
rng=np.random.default_rng(1)
def x_t(x0,t,a,K,th):
    # rescaled theta-logistic dx/dt=(a/th) x (1-(x/K)^th); th->0 is Gompertz
    if abs(th)<1e-6: return K*np.exp(np.log(x0/K)*np.exp(-a*t))
    return K/(1+((K/x0)**th-1)*np.exp(-a*t))**(1/th)
def fit(n,dt):
    L=np.log(n[1:]/n[:-1])/dt
    i0=int(np.argmax(L)); neg=np.where(L[i0:]<=0)[0]
    i1=i0+neg[0]-1 if len(neg) else len(L)-1
    if i1-i0+1<3: return None   # need >=4 density points
    ni=n[i0:i1+1]; Li=L[i0:i1+1]
    def rss(p):
        la,lK,th=p
        if not -10<=th<=10: return 1e9
        with np.errstate(all='ignore'):
            g=np.log(x_t(ni,dt,np.exp(la),np.exp(lK),th)/ni)/dt
        r=np.sum((Li-g)**2); return r if np.isfinite(r) else 1e9
    best=None
    for th0 in (-3,-0.5,0.5,1,2,4):
        r=minimize(rss,[0.0,np.log(n.max()),th0],method='Nelder-Mead',options={'xatol':1e-6,'fatol':1e-10,'maxiter':4000})
        if best is None or r.fun<best.fun: best=r
    th=best.x[2]
    return None if abs(th)>9.9 else th
for case,(dt,T) in {'S3-like dt=1 t<=10':(1.0,10),'dense dt=0.25 t<=10':(0.25,10)}.items():
    t=np.arange(0,T+1e-9,dt)
    for sig in (0.0,0.02,0.05,0.10):
        ths=[]
        for k in range(400):
            n=x_t(0.01,t,1.0,1.0,1.0)*np.exp(sig*rng.standard_normal(len(t)))
            if sig==0: n=n*np.exp(1e-4*rng.standard_normal(len(t)))
            th=fit(n,dt)
            if th is not None: ths.append(th)
        ths=np.array(ths)
        print(f"{case:22s} obs-noise {sig:4.2f}: fitted {len(ths):3d}/400  median theta {np.median(ths):6.2f}  frac<1 {np.mean(ths<1):.2f}  frac<0 {np.mean(ths<0):.2f}")
