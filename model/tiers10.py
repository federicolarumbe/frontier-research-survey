import sys, os; HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE)
import numpy as np, json, model as M
scale=np.load(os.path.join(HERE,'scale.npy')); M.dsig[:]=np.load(os.path.join(HERE,'sig.npy'))
n=M.n; ids=M.ids; op=[i for i,k in enumerate(ids) if k not in M.CLAIMED]; R=0.03; N=3000
def P(extra,yrs): p=dict(M.BASE); p['extra']=extra; p['extra_years']=yrs; return p
def ev(T):
    disc=np.where(T<=2050,np.exp(-R*(T-2026)),0.0); return (M.V[None,:]*disc).mean(0)
base=M.simulate(P(np.zeros(n),10),scale,N=N); pvB=ev(base)
tiers={1:10.,2:100.,3:1000.,4:10000.}; out={}
for tr,amt in tiers.items():
    dn=np.zeros(n); do=np.zeros(n); dp=np.zeros(n)
    for i in op:
        e=np.zeros(n); e[i]=amt; T=M.simulate(P(e,10),scale,N=N); g=ev(T)-pvB
        dn[i]=g.sum(); do[i]=g[i]; dp[i]=(T[:,i]<=2050).mean()-(base[:,i]<=2050).mean()
    out[tr]=dict(dn=dn.tolist(),do=do.tolist(),dp=dp.tolist())
    print('tier',tr,'done',flush=True)
json.dump(out,open(os.path.join(HERE,'tiers10.json'),'w'))
