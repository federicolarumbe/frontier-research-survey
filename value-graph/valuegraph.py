"""Citation dependency value model for math (M) and physics (P) problems.
Value flows upstream along citations: each unit of research value created in field k
passes a share theta of itself to the work it cites (in proportion to its references),
discounted by a lag factor per hop. A problem's literature collects what reaches it;
solving the problem is worth a fraction c of that flow over 2026-2050."""
import json, os, numpy as np
HERE=os.path.dirname(os.path.abspath(__file__))
D=os.path.join(os.path.dirname(os.path.abspath(__file__)),'data','')
FM=json.load(open(D+"field_matrix_raw.json")); P=json.load(open(D+"problem_citations_raw.json")); T=json.load(open(D+"problem_tail_raw.json"))
F=sorted(FM["fields"], key=int); ix={f:i for i,f in enumerate(F)}; n=len(F)
names={"11":"Agri & Bio","12":"Arts & Hum","13":"Biochem & Genetics","14":"Business","15":"Chem Eng","16":"Chemistry","17":"Computer Science","18":"Decision Sci","19":"Earth & Planetary","20":"Economics","21":"Energy","22":"Engineering","23":"Environmental","24":"Immunology","25":"Materials","26":"Mathematics","27":"Medicine","28":"Neuroscience","29":"Nursing","30":"Pharmacology","31":"Physics & Astro","32":"Psychology","33":"Social Sci","34":"Veterinary","35":"Dentistry","36":"Health Prof"}
# A[j,k]: share of field k's references that land in field j (refs with no topic count as leakage)
A=np.zeros((n,n))
for k in F:
    fk=FM["fields"][k]; tot=fk["refs_looked_up"]
    for j,c in fk["to_field"].items(): A[ix[j],ix[k]]=c/tot
refs_per_year=np.array([FM["works_2019_2023"].get(k,0)/5*FM["fields"][k]["avg_refs"] for k in F])
# US R&D 2022 by OpenAlex field, $B/yr. Business R&D from NCSES BERD 2022 table 2 ($692B), split by industry->field shares;
# non-business R&D (~$195B: federal, university, nonprofit) split on HERD-like field shares. Rough, varied +-30% in Monte Carlo.
alloc={}
def add(total, shares):
    for f,s in shares.items(): alloc[f]=alloc.get(f,0)+total*s
add(116.1,{"27":.5,"13":.3,"30":.1,"24":.1})                 # pharmaceuticals
add(9.7,{"16":.72,"15":.28})                                  # other chemicals
add(104.7,{"22":.55,"17":.25,"25":.1,"31":.1})                # computers, electronics, semiconductors
add(71.3+19.5,{"22":1.0})                                     # transportation equipment, machinery
add(7.1,{"22":.6,"21":.4})                                    # electrical equipment
add(44.0,{"22":.5,"25":.2,"27":.2,"11":.1})                   # other manufacturing (incl. medical devices)
add(182.3,{"17":.9,"14":.1})                                  # information sector (software, internet)
add(74.8,{"17":.3,"13":.3,"27":.2,"22":.2})                   # professional, scientific, technical services
add(17.2,{"20":1.0})                                          # finance
add(45.0,{"22":.4,"27":.2,"17":.2,"21":.1,"23":.1})           # other nonmanufacturing
add(195.0,{"27":.3,"13":.15,"11":.06,"24":.04,"22":.16,"31":.07,"16":.03,"25":.02,"17":.05,"19":.03,"23":.02,"33":.03,"32":.02,"20":.01,"26":.01})
S=np.array([alloc.get(k,0.0) for k in F])
# problem literature: citing links per year from each field, extrapolated past the top-200 seeds
def lit_links(k):
    a=P[k]["citing_links_2019_2023_by_field"]; b=(T[k]["201-300"] or {"links":{}})["links"]; c=(T[k]["901-1000"] or {"links":{}})["links"]
    tot=lambda d: sum(d.values()); A1,B1,C1=tot(a)/2,tot(b),tot(c); N=P[k]["literature_count"]
    bins=[A1,A1,B1]; nb=int(np.ceil(N/100))
    for r in range(4,nb+1):
        if C1>0 and B1>0: v=B1*(C1/B1)**((r-3)/7)
        else: v=max(0.0,B1*(1-(r-3)/7))
        bins.append(v)
    total=sum(bins[:nb]); seen=A1*2+B1
    tailshare=np.zeros(n); td={**b}
    for f,x in c.items(): td[f]=td.get(f,0)+x
    if sum(td.values())==0: td=a
    for f,x in td.items(): tailshare[ix[f]]=x/sum(td.values())
    v=np.zeros(n)
    for f,x in a.items(): v[ix[f]]+=x
    for f,x in b.items(): v[ix[f]]+=x
    v+= tailshare*(total-seen)
    return v/5, total/max(seen,1)        # per year; coverage multiplier
L={}; COV={}
for k in P: L[k],COV[k]=lit_links(k)

def solve(theta, lag, b, Sx):
    """T_k = W_k + theta*lag*sum_m A[k,m] T_m ; inflow to problem i = theta*lag*sum_k s_ik T_k"""
    W=Sx*b
    Tk=np.linalg.solve(np.eye(n)-theta*lag*A, W)
    out={}
    for k in P:
        s=L[k]/refs_per_year
        out[k]=(theta*lag*s*Tk)
    return out, Tk

ANN=sum(1.03**-t for t in range(25))            # 2026-2050 annuity, 3%
rng=np.random.default_rng(7); NS=4000
# c calibrated on natural experiments: field-normalized citation flow into a literature, years 3-10 after a solution vs 5 years before,
# divided by the same ratio for unsolved problems at arbitrary dates (placebos). c = ratio - 1. See events.py.
import json as _j
def _ratios(fn):
    d=_j.load(open(D+fn)); fy=d["field_works_per_year"]; r={}
    for nm,v in d["events"].items():
        yr=v["year"]; f=v["field"].split("|")[0]; g=lambda dd,y: dd.get(str(y),dd.get(y,0))/fy[f].get(str(y),1)
        pre=[y for y in range(yr-5,yr)]; post=[y for y in range(yr+3,yr+11) if y<=2024]
        a=np.mean([g(v["links_to_pre_literature"],y) for y in pre])
        b=np.mean([g(v["links_to_pre_literature"],y)+g(v["links_to_post_top100"],y) for y in post])
        r[nm]=(b/a, f)
    return r
EV=_ratios("solved_events_raw.json"); PL=_ratios("placebo_events_raw.json")
ev=list(EV.values()); pl_m=[x for x,f in PL.values() if f=="26"]; pl_p=[x for x,f in PL.values() if f=="31"]
def draw_c():
    x,f=ev[rng.integers(len(ev))]; base=pl_m if f=="26" else pl_p
    return max(0.02, x/base[rng.integers(len(base))]-1)
CS=[draw_c() for _ in range(20000)]; print("c percentiles 10/50/90:",np.round(np.percentile(CS,[10,50,90]),2))
draws={k:[] for k in P}; direct_share={k:[] for k in P}
for _ in range(NS):
    theta=rng.uniform(.3,.7)                      # share of a result's value credited to the work it builds on
    lagyrs=rng.uniform(3,10); lag=1.03**-lagyrs   # time lag per hop
    b=np.exp(rng.normal(np.log(5),.35))           # PV social benefit per $ of R&D (Jones & Summers: >=5)
    c=draw_c()                                     # share of the literature's downstream flow a solution adds (empirical)
    Sx=S*np.exp(rng.normal(0,.3,n))
    out,_=solve(theta,lag,b,Sx)
    for k,v in out.items(): draws[k].append(c*v.sum()*ANN)
# deterministic central case for channel breakdown
out,Tk=solve(.5,1.03**-6,5,S)
def paths(k, theta=.5, lag=1.03**-6, H=6):
    """value reaching problem k by hop count and by the field where it originates"""
    s=L[k]/refs_per_year; W=S*5; res=[]; orig=np.zeros(n); M=np.eye(n)
    for h in range(1,H+1):
        contrib=(theta*lag)**h * (s @ M) * W     # originates in field m, h hops away
        res.append(contrib.sum()); orig+=contrib; M=M@A
    return res, orig
R={}
old=json.load(open(os.path.join(HERE,"..","data","research","all-records.json"))); old={r["id"]:r for r in (old if isinstance(old,list) else old["records"])}
for _r in old.values():  # compare against the first-pass values, now kept under first_pass
    _v=_r["value_if_solved"]; _r["value_if_solved"]=_v.get("first_pass",_v)
for k in P:
    q=np.percentile(draws[k],[10,50,90])
    hops,orig=paths(k)
    top=np.argsort(-orig)[:5]
    direct=np.argsort(-L[k])[:5]
    R[k]={"name":old[k]["name"],"old_usd_b":old[k]["value_if_solved"]["usd_billions"],"new_usd_b":[round(x,2) for x in q],
          "inflow_central_usd_b_per_yr":round(float(out[k].sum()),3),"coverage_multiplier":round(COV[k],2),
          "hop_shares":[round(h/sum(hops),3) for h in hops],
          "origin_fields":{names[F[i]]:round(float(orig[i]/orig.sum()),3) for i in top},
          "citing_fields":{names[F[i]]:round(float(L[k][i]/L[k].sum()),3) for i in direct},
          "citing_links_per_yr":round(float(L[k].sum()))}
json.dump({"fields":{names[f]:{"us_rd_busd":round(float(S[i]),1),"self_ref_share":round(float(A[i,i]),3)} for i,f in enumerate(F)},"problems":R},
          open(os.path.join(HERE,"results.json"),"w"),indent=1)
for k,v in R.items(): print(k,v["old_usd_b"],v["new_usd_b"],v["citing_links_per_yr"],v["hop_shares"][:3],list(v["origin_fields"].items())[:3])
# relative certainty: each problem's value as a multiple of Riemann Hypothesis (M01), per draw
base=np.array(draws["M01"]); rel={}
for k in P:
    r=np.array(draws[k])/base; rel[k]=[round(x,2) for x in np.percentile(r,[10,50,90])]
    R[k]["relative_to_M01"]=rel[k]
    R[k]["spread_p90_over_p10"]={"old":round(R[k]["old_usd_b"][2]/R[k]["old_usd_b"][0],1),"new_absolute":round(R[k]["new_usd_b"][2]/max(R[k]["new_usd_b"][0],1e-9),1),"new_relative":round(rel[k][2]/rel[k][0],2)}
json.dump({"fields":{names[f]:{"us_rd_busd":round(float(S[i]),1),"self_ref_share":round(float(A[i,i]),3)} for i,f in enumerate(F)},
           "c_calibration":{"events":{k:round(v[0],2) for k,v in EV.items()},"placebos":{k:round(v[0],2) for k,v in PL.items()},"c_p10_p50_p90":[round(x,2) for x in np.percentile(CS,[10,50,90])]},
           "problems":R},open(os.path.join(HERE,"results.json"),"w"),indent=1)
print({k:(rel[k],R[k]["spread_p90_over_p10"]) for k in P})
