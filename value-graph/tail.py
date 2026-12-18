import json,sys,os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)));from oa import get
from concurrent.futures import ThreadPoolExecutor
OUT=os.path.join(os.path.dirname(os.path.abspath(__file__)),'data','')
Q=json.load(open('queries.json'))
def run(k):
    s,q,f=Q[k]; fl=('title.search:' if s=='t' else 'title_and_abstract.search:')+q+',primary_topic.field.id:'+f
    out={}
    for p,lab in ((3,"201-300"),(10,"901-1000")):
        d=get('works',{'filter':fl,'sort':'cited_by_count:desc','per-page':100,'page':p,'select':'id,cited_by_count'})['results']
        if not d: out[lab]=None; continue
        ids="|".join(w['id'].split('/')[-1] for w in d)
        g=get('works',{'filter':f'cites:{ids},publication_year:2019-2023','group_by':'primary_topic.field.id'})['group_by']
        out[lab]={"n":len(d),"seed_cites":sum(w['cited_by_count'] for w in d),"links":{x['key'].split('/')[-1]:x['count'] for x in g}}
    return k,out
with ThreadPoolExecutor(4) as ex: R=dict(ex.map(run,Q))
json.dump(R,open(OUT+'problem_tail_raw.json','w'),indent=1)
P=json.load(open(OUT+'problem_citations_raw.json'))
for k in Q:
    a=sum(P[k]['citing_links_2019_2023_by_field'].values())/2
    b=[sum(R[k][l]['links'].values()) if R[k][l] else 0 for l in ("201-300","901-1000")]
    print(k,P[k]['literature_count'],round(a),b)
