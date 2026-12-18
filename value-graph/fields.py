# Field-to-field reference matrix from a sample of works in each OpenAlex field, 2019-2023
import json, random, sys, os
from concurrent.futures import ThreadPoolExecutor
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from oa import get
OUT=os.path.join(os.path.dirname(os.path.abspath(__file__)),'data',''); os.makedirs(OUT,exist_ok=True)
fields=[f["id"].split("/")[-1] for f in get("fields",{"per-page":50,"select":"id"})["results"]]
tot=get("works",{"filter":"publication_year:2019-2023,type:article","group_by":"primary_topic.field.id"})["group_by"]
N={g["key"].split("/")[-1]:g["count"] for g in tot}
def field_sample(f, n=150):
    d=get("works",{"filter":f"primary_topic.field.id:{f},publication_year:2019-2023,type:article,referenced_works_count:>0","sample":n,"seed":42,"per-page":n,"select":"id,referenced_works"})
    refs=[r for w in d["results"] for r in w["referenced_works"]]
    nrefs=sum(len(w["referenced_works"]) for w in d["results"]); nw=len(d["results"])
    random.seed(1); random.shuffle(refs); refs=refs[:2500]
    counts={}; unk=0
    for i in range(0,len(refs),50):
        ids="|".join(r.split("/")[-1] for r in refs[i:i+50])
        res=get("works",{"filter":f"openalex_id:{ids}","per-page":50,"select":"id,primary_topic"})["results"]
        for w in res:
            pt=w.get("primary_topic")
            if pt: k=pt["field"]["id"].split("/")[-1]; counts[k]=counts.get(k,0)+1
            else: unk+=1
        unk+=50-len(res) if i+50<=len(refs) else 0
    return f,{"avg_refs":nrefs/nw,"sampled_works":nw,"refs_looked_up":len(refs),"to_field":counts,"unknown":unk}
with ThreadPoolExecutor(4) as ex: res=dict(ex.map(field_sample, fields))
json.dump({"works_2019_2023":N,"fields":res},open(OUT+"field_matrix_raw.json","w"),indent=1)
print("done", {f:round(v["avg_refs"],1) for f,v in res.items()})
