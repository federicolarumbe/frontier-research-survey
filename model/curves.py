# Expected open problems solved by each year, per scenario (rows for the report's solved-by-year chart)
import sys, os; HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE)
import numpy as np, json, model as M
scale=np.load(os.path.join(HERE,'scale.npy')); M.dsig[:]=np.load(os.path.join(HERE,'sig.npy'))
n=M.n; op=[i for i,k in enumerate(M.ids) if k not in M.CLAIMED]
def P(**kw): p=dict(M.BASE); p['extra']=np.zeros(n); p.update(kw); return p
ex=np.zeros(n); ex[op]=10000./len(op)
S={'baseline':P(),'lab2x':P(lab=800.),'cust5x':P(cust=150.),'agi':P(lab=800.,cust=150.,auto=2.0),'conv10':P(extra=ex),
   'transformative':P(lab=800.,cust=150.,auto=2.0,beta=0.40,sim=0.9)}
out={}
for k,p in S.items():
    T=M.simulate(p,scale,N=3000)[:,op]
    out[k]={int(y):round(float((T<=y).mean(0).sum()),2) for y in range(2026,2051)}
json.dump(out,open(os.path.join(HERE,'curves.json'),'w'),indent=1)
print({k:(v[2035],v[2050]) for k,v in out.items()})
