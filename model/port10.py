# Best-value 10-year portfolios: greedy choice of a funding tier per problem by marginal network ENPV per dollar,
# then one joint simulation of the chosen portfolio. Budgets are $M per year for 10 years.
import sys, os; HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE)
import numpy as np, json, model as M
scale=np.load(os.path.join(HERE,'scale.npy')); M.dsig[:]=np.load(os.path.join(HERE,'sig.npy'))
n=M.n; ids=M.ids; R=0.03; N=3000
T10=json.load(open(os.path.join(HERE,'tiers10.json')))
amt={1:10.,2:100.,3:1000.,4:10000.}
cpv=lambda a: a/1000*sum(np.exp(-R*k) for k in range(1,11))   # $B PV of a/yr for 10 years
gain={tr:np.array(T10[str(tr)]['dn']) for tr in amt}
def P(extra): p=dict(M.BASE); p['extra']=extra; p['extra_years']=10; return p
def ev(T): return (M.V[None,:]*np.where(T<=2050,np.exp(-R*(T-2026)),0.0)).mean(0)
base=M.simulate(P(np.zeros(n)),scale,N=N); pvB=ev(base).sum(); sB=(base<=2050).mean(0).sum()
out={}
for B in (5000,10000,20000,100000):
    lvl=np.zeros(n,int); spent=0.0
    while True:
        best=None
        for i in range(n):
            if ids[i] in M.CLAIMED or lvl[i]==4: continue
            nl=lvl[i]+1; dc=amt[nl]-(amt[lvl[i]] if lvl[i] else 0)
            if spent+dc>B: continue
            dg=gain[nl][i]-(gain[lvl[i]][i] if lvl[i] else 0)
            r=dg/cpv(dc)
            if best is None or r>best[0]: best=(r,i,dc)
        if best is None or best[0]<=1: break
        lvl[best[1]]+=1; spent+=best[2]
    ex=np.array([amt[l] if l else 0 for l in lvl],float)
    T=M.simulate(P(ex),scale,N=N)
    out[str(B)]={'tiers':{ids[i]:int(lvl[i]) for i in range(n) if lvl[i]},'n_funded':int((lvl>0).sum()),'spent_musd_per_yr':spent,
                 'pv_gain_b':float(ev(T).sum()-pvB),'cost_pv_b':cpv(spent),'solved2050':float((T<=2050).mean(0).sum()),'solved2035':float((T<=2035).mean(0).sum()),
                 'baseline2050':float(sB)}
    print(B,out[str(B)]['n_funded'],round(out[str(B)]['pv_gain_b']),round(out[str(B)]['solved2050'],1),flush=True)
json.dump(out,open(os.path.join(HERE,'port10.json'),'w'))
