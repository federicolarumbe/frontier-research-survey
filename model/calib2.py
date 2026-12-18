import sys, os; HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE)
import numpy as np, model as M
def logit(p): p=np.clip(p,0.005,0.995); return np.log(p/(1-p))
scale=M.dmed.copy(); sig=M.dsig.copy()
t50=np.clip(M.p50c,0.02,0.98); t35=np.clip(M.p35c,0.01,0.97)
for it in range(40):
    M.dsig[:]=sig
    T=M.simulate(M.BASE,scale,N=2000,deps=True)
    p50=(T<=2050).mean(0); p35=(T<=2035).mean(0)
    scale*=np.exp(0.35*np.clip(logit(p50)-logit(t50),-3,3))
    sig*=np.exp(0.15*np.clip(logit(t35)-logit(p35),-2,2)); sig=np.clip(sig,0.3,4.0)
M.dsig[:]=sig
T=M.simulate(M.BASE,scale,N=4000,deps=True)
p50=(T<=2050).mean(0); p35=(T<=2035).mean(0)
err=[]
for i,k in enumerate(M.ids):
    if k in M.CLAIMED: continue
    err.append((abs(p50[i]-M.p50c[i]),abs(p35[i]-M.p35c[i])))
    print(k, M.p50c[i], round(p50[i],2), M.p35c[i], round(p35[i],2), 'sig', round(sig[i],2))
e=np.array(err); print('mean abs err 2050',e[:,0].mean().round(3),'2035',e[:,1].mean().round(3))
np.save(os.path.join(HERE,'scale.npy'),scale); np.save(os.path.join(HERE,'sig.npy'),sig)
