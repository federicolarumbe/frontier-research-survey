import json, sys, os, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
recs = json.load(open(os.path.join(HERE, '..', 'data', 'research', 'all-records.json')))
CLAIMED = {r['id'] for r in recs if r['status']['state'] in ('claimed solution','verified solution','accepted by the field')}
ids = [r['id'] for r in recs]; idx = {k:i for i,k in enumerate(ids)}; n=len(ids)
gm = lambda a,b: float(np.sqrt(max(a,1e-9)*max(b,1e-9)))
H0 = np.array([gm(*r['us_fte_researchers']['range']) for r in recs])
S0 = np.array([gm(*r['annual_us_spend_musd']['total']) for r in recs])  # $M/yr
tau = np.array([r['ai_tractability']['tau_0_1'] for r in recs])
smax = np.array([float(r['core_model_params']['max_speedup_from_ai']) for r in recs])
dr = [r['core_model_params']['difficulty_researcher_years'] for r in recs]
dmed = np.array([d['median'] for d in dr], float)
dsig = np.array([max(0.3,(np.log(d['p90'])-np.log(d['p10']))/2.563) for d in dr])
p50c = np.array([r['p_solve']['by2050_current'] for r in recs])
p50f = np.array([r['p_solve']['by2050_focused'] for r in recs])
p35c = np.array([r['p_solve']['by2035_current'] for r in recs])
V = np.array([r['value_if_solved']['usd_billions'][1] for r in recs], float)
W = np.zeros((n,n))  # W[j,i] weight j->i
for r in recs:
    i=idx[r['id']]
    for e in r['dependencies'].get('downstream',[]) or []:
        if e['id'] in idx: W[i,idx[e['id']]]=max(W[i,idx[e['id']]],e['weight'] or 0)
    for e in r['dependencies'].get('upstream',[]) or []:
        if e['id'] in idx: W[idx[e['id']],i]=max(W[idx[e['id']],i],e['weight'] or 0)
np.fill_diagonal(W,0)
YEARS = np.arange(2027, 2051)
BASE = dict(lab=400.0, cust=30.0, beta=0.25, m0=1.5, price=1.35, lam=0.6, extra=np.zeros(n), auto=1.0)
def traj(p):
    # AI capability multiplier m(t), adoption a(t)
    cum = 3.0; m=[]; a=[]
    for k,t in enumerate(YEARS):
        cum += (p['lab']/400.0)*p['price']**(t-2026)
        m.append(p['m0']*(cum/3.0)**p['beta'])
        tmid = 2031 - 2.5*np.log2(p['cust']/30.0)
        a.append(0.15 + 0.80/(1+np.exp(-(t-tmid)/2.0)))
    return np.array(m), np.array(a)
def simulate(p, scale, N=3000, seed=1, deps=True):
    rng = np.random.default_rng(seed)
    D = scale[None,:]*np.exp(dsig[None,:]*rng.standard_normal((N,n)))
    m,a = traj(p)
    ny = p.get('extra_years', 99)
    H1 = H0*np.minimum(((S0+p['extra'])/S0)**p['lam'], 5.0); H0b = H0.copy()
    c1 = smax*(p['auto'])**0.5*np.minimum(((S0+p['extra'])/S0)**0.3, 3.0); c0 = smax*(p['auto'])**0.5
    acc = np.zeros((N,n)); T = np.full((N,n), 2100.0); solved=np.zeros((N,n),bool)
    for k,t in enumerate(YEARS):
        H, cap = (H1, c1) if k < ny else (H0b, c0)
        # transformative scenario: AI simulation replaces a share of experiments, lifting the ceiling to cap/(1-share)
        if p.get('sim', 0) > 0:
            share = p['sim']*np.sqrt(tau)/(1+np.exp(-(t-p.get('sim_mid', 2033))/2.0))
            cap = cap/(1-share)
        sp = np.minimum(1+tau*a[k]*(m[k]-1), cap)
        acc += H*sp
        new = (acc>=D)&~solved
        T[new]=t; solved|=new
        if deps and new.any():
            red = np.prod(np.where(new[:,:,None], 1-W[None,:,:], 1.0), axis=1)
            D = D*red
    for c in CLAIMED: T[:,idx[c]]=2026; 
    return T
def calibrate():
    # scale median difficulty so baseline P(solve by 2050) matches first-pass estimate (standalone, no deps)
    scale = dmed.copy()
    for it in range(30):
        T = simulate(BASE, scale, N=2000, deps=False)
        p = (T<=2050).mean(0)
        tgt = np.clip(p50c,0.02,0.98)
        # adjust in log space
        z = np.log(np.clip(p,0.005,0.995)/(1-np.clip(p,0.005,0.995))) - np.log(tgt/(1-tgt))
        scale = scale*np.exp(0.35*np.clip(z,-3,3))
    return scale
if __name__=='__main__':
    scale = calibrate()
    np.save(os.path.join(HERE,'scale.npy'), scale)
    T = simulate(BASE, scale, deps=False); p=(T<=2050).mean(0); p35=(T<=2035).mean(0)
    for i,k in enumerate(ids): print(k, round(p50c[i],2), round(p[i],2), '| 2035', p35c[i], round(p35[i],2), '| D scale', round(scale[i]/dmed[i],2))
