import sys, os; HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE)
import numpy as np, json, model as M, time
scale=np.load(os.path.join(HERE,'scale.npy')); M.dsig[:]=np.load(os.path.join(HERE,'sig.npy'))
n=M.n; ids=M.ids; open_=[i for i,k in enumerate(ids) if k not in M.CLAIMED]
R=0.03; N=3000
def pv(T):  # expected PV of value, billions
    disc=np.where(T<=2050, np.exp(-R*(T-2026)), 0.0)
    return (M.V[None,:]*disc).mean(0)
def stats(T):
    med=np.array([np.median(T[:,i]) for i in range(n)])
    return dict(p35=(T<=2035).mean(0), p50=(T<=2050).mean(0), p30=(T<=2030).mean(0), med=med,
                q10=np.percentile(T,10,axis=0), q90=np.percentile(T,90,axis=0), ey=np.minimum(T,2051).mean(0))
def P(**kw):
    p=dict(M.BASE); p['extra']=np.zeros(n); p.update(kw); return p
t0=time.time()
base=M.simulate(P(),scale,N=N); B=stats(base); pvB=pv(base)
print('sim time',time.time()-t0)
out={'ids':ids,'baseline':{k:v.tolist() for k,v in B.items()}}
# betas
for nm,beta in [('pess',0.12),('opt',0.40)]:
    T=M.simulate(P(beta=beta),scale,N=N); out['baseline_'+nm]={k:v.tolist() for k,v in stats(T).items()}
# tier effects per problem (isolated budget, with deps -> network value)
tiers={1:10.,2:100.,3:1000.,4:10000.}
dE={}; dEstand={}; dP={}
for tr,amt in tiers.items():
    dE[tr]=np.zeros(n); dP[tr]=np.zeros(n); dEstand[tr]=np.zeros(n)
    for i in open_:
        ex=np.zeros(n); ex[i]=amt
        T=M.simulate(P(extra=ex),scale,N=N)
        g=pv(T)-pvB
        dE[tr][i]=g.sum(); dEstand[tr][i]=g[i]; dP[tr][i]=(T[:,i]<=2050).mean()-B['p50'][i]
cost_pv={tr:amt/1000*sum(np.exp(-R*k) for k in range(1,11)) for tr,amt in tiers.items()}
out['tiers']={str(tr):{'dENPV_network':dE[tr].tolist(),'dENPV_own':dEstand[tr].tolist(),'dP2050':dP[tr].tolist(),'cost_pv_b':cost_pv[tr]} for tr in tiers}
# AGI scenarios
scen={'agi_lab2x':P(lab=800.),'agi_cust5x':P(cust=150.),'agi_full':P(lab=800.,cust=150.,auto=2.0),
      'agi_transformative':P(lab=800.,cust=150.,auto=2.0,beta=0.40,sim=0.9),
      'agi_insight_only':P(lab=800.,cust=150.,auto=2.0,beta=0.40),
      'agi_ceilings_only':P(lab=800.,cust=150.,auto=2.0,sim=0.9),
      'lab_plus10':P(lab=410.),'cust_plus10':P(cust=40.),'conv_plus10_spread':None}
for nm,p in scen.items():
    if p is None:
        ex=np.zeros(n); ex[open_]=10000./len(open_); p=P(extra=ex)
    T=M.simulate(p,scale,N=N); s=stats(T); out[nm]={k:v.tolist() for k,v in s.items()}; out[nm]['pv_gain_b']=float((pv(T)-pvB).sum())
json.dump(out,open(os.path.join(HERE,'results.json'),'w'))
print('done',time.time()-t0)
