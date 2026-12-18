# Natural experiments: how much did the citation flow into a problem's literature change after it was solved?
import json,sys,os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)));from oa import get
D=os.path.join(os.path.dirname(os.path.abspath(__file__)),'data','')
E_REAL={"Fermat's Last Theorem (1995)":(1995,"\"Fermat's last theorem\" OR \"Shimura-Taniyama\" OR \"modularity lifting\" OR \"semistable elliptic curves\"","26"),
   "Poincare conjecture (2003)":(2003,"\"Poincare conjecture\" OR \"Poincaré conjecture\" OR \"geometrization\" OR \"Ricci flow\"","26"),
   "Bounded prime gaps (2013)":(2013,"\"gaps between primes\" OR \"twin primes\" OR \"twin prime\" OR \"prime gaps\" OR \"admissible tuples\"","26"),
   "Green-Tao primes in AP (2004)":(2004,"\"arithmetic progressions\"","26"),
   "Kadison-Singer (2013)":(2013,"\"Kadison-Singer\" OR \"paving conjecture\" OR \"interlacing families\" OR \"Feichtinger conjecture\"","26|17"),
   "Kepler conjecture (1998)":(1998,"\"sphere packing\" OR \"Kepler conjecture\" OR \"sphere packings\"","26|17"),
   "Higgs boson discovery (2012)":(2012,"\"Higgs boson\" OR \"Higgs\"","31"),
   "Gravitational waves detected (2016)":(2016,"\"gravitational waves\" OR \"gravitational wave\" OR \"gravitational radiation\"","31")}
E_PLACEBO={"Riemann hypothesis (placebo 2004)":(2004,"\"Riemann hypothesis\" OR \"Riemann zeta\" OR \"zeta function\"","26"),
 "Riemann hypothesis (placebo 2013)":(2013,"\"Riemann hypothesis\" OR \"Riemann zeta\" OR \"zeta function\"","26"),
 "Goldbach (placebo 2004)":(2004,"Goldbach","26"),
 "Hodge conjecture (placebo 2008)":(2008,"\"Hodge conjecture\" OR \"Hodge classes\" OR \"algebraic cycles\"","26"),
 "Navier-Stokes regularity (placebo 2010)":(2010,"\"Navier-Stokes\" AND (regularity OR \"blow-up\" OR \"global existence\")","26"),
 "Langlands (placebo 2005)":(2005,"Langlands OR \"automorphic forms\"","26"),
 "Dark matter (placebo 2012)":(2012,"\"dark matter\"","31"),
 "Cuprate superconductivity (placebo 2008)":(2008,"cuprate OR cuprates OR \"high-Tc\"","31")}
E=E_PLACEBO if "placebo" in sys.argv else E_REAL
out={}
fieldyear={}
for f in ("26","17","31"):
    g=get("works",{"filter":f"primary_topic.field.id:{f},publication_year:1980-2024","group_by":"publication_year"})["group_by"]
    fieldyear[f]={int(x["key"]):x["count"] for x in g}
for name,(yr,q,f) in E.items():
    seeds=[]
    for p in (1,2):
        seeds+=get("works",{"filter":f"title.search:{q},primary_topic.field.id:{f},publication_year:<{yr}","sort":"cited_by_count:desc","per-page":100,"page":p,"select":"id"})["results"]
    post=get("works",{"filter":f"title.search:{q},primary_topic.field.id:{f},publication_year:>{yr-1}","sort":"cited_by_count:desc","per-page":100,"select":"id"})["results"]
    def links(ws):
        tot={}
        for i in range(0,len(ws),100):
            ids="|".join(w["id"].split("/")[-1] for w in ws[i:i+100])
            for x in get("works",{"filter":f"cites:{ids},publication_year:{yr-10}-{min(yr+15,2024)}","group_by":"publication_year"})["group_by"]:
                tot[int(x["key"])]=tot.get(int(x["key"]),0)+x["count"]
        return tot
    pub={}
    for x in get("works",{"filter":f"title.search:{q},primary_topic.field.id:{f},publication_year:{yr-10}-{min(yr+15,2024)}","group_by":"publication_year"})["group_by"]:
        pub[int(x["key"])]=x["count"]
    out[name]={"year":yr,"field":f,"links_to_pre_literature":links(seeds),"links_to_post_top100":links(post),"topic_works_per_year":pub}
json.dump({"field_works_per_year":fieldyear,"events":out},open(D+("placebo_events_raw.json" if "placebo" in sys.argv else "solved_events_raw.json"),"w"),indent=1)
fy=lambda f,y: fieldyear[f.split("|")[0]].get(y,1)
import numpy as np
for name,v in out.items():
    yr=v["year"]; f=v["field"]
    def norm(d,ys): return np.mean([ (d.get(y,0))/fy(f,y) for y in ys])
    pre=list(range(yr-5,yr)); post=[y for y in range(yr+3,yr+11) if y<=2024]
    a=norm(v["links_to_pre_literature"],pre); allpost={y:v["links_to_pre_literature"].get(y,0)+v["links_to_post_top100"].get(y,0) for y in range(yr-10,2025)}
    b=norm(allpost,post); c=norm(v["topic_works_per_year"],pre); d=norm(v["topic_works_per_year"],post)
    print(f"{name}: citation flow (field-normalized) x{b/a:.2f}; topic papers x{d/c:.2f}")
