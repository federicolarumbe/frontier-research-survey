# Figures quoted in the report that are not in results.json / tiers10.json / port10.json
import sys, os; HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE)
import numpy as np, json, model as M
scale=np.load(os.path.join(HERE,'scale.npy')); M.dsig[:]=np.load(os.path.join(HERE,'sig.npy'))
n=M.n; ids=M.ids; op=[i for i,k in enumerate(ids) if k not in M.CLAIMED]; R=0.03; N=3000
recs=M.recs
def P(**kw): p=dict(M.BASE); p['extra']=np.zeros(n); p.update(kw); return p
def ev(T): return (M.V[None,:]*np.where(T<=2050,np.exp(-R*(T-2026)),0.0)).mean(0)
B=M.simulate(P(),scale,N=N); pvB=ev(B)
ex=np.zeros(n); ex[op]=10000./len(op)
T10=M.simulate(P(extra=ex,extra_years=10),scale,N=N)
out={'conv10y_spread':{'s2035':float((T10<=2035).mean(0)[op].sum()),'s2050':float((T10<=2050).mean(0)[op].sum()),'pv_gain_b':float((ev(T10)-pvB).sum())}}
A=M.simulate(P(lab=800.,cust=150.,auto=2.0),scale,N=N)
dP=(A<=2050).mean(0)-(B<=2050).mean(0)
und=dP*M.V
cl={}
for i,r in enumerate(recs): cl[r['id'][0]]=cl.get(r['id'][0],0)+und[i]
out['agi_undiscounted_b']=float(und.sum()); out['agi_cluster_share']={k:float(v/und.sum()) for k,v in cl.items()}
out['agi_top_value']={ids[i]:float(und[i]) for i in np.argsort(-und)[:8]}
out['agi_top_dp']={ids[i]:[float((B<=2050).mean(0)[i]),float((A<=2050).mean(0)[i])] for i in np.argsort(-dP)[:10]}
cnt={}
for i in op: cnt[ids[i][0]]=cnt.get(ids[i][0],0)+dP[i]
out['agi_count_by_cluster']=cnt
print(json.dumps(out,indent=1))
json.dump(out,open(os.path.join(HERE,'summary.json'),'w'),indent=1)
