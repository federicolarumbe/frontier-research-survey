import json,sys,os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)));from oa import get
from concurrent.futures import ThreadPoolExecutor
OUT=os.path.join(os.path.dirname(os.path.abspath(__file__)),'data','')
Q=json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'queries.json')))
def run(k):
    s,q,f=Q[k]; fl=('title.search:' if s=='t' else 'title_and_abstract.search:')+q+',primary_topic.field.id:'+f
    seeds=[];meta=None
    for p in (1,2):
        d=get('works',{'filter':fl,'sort':'cited_by_count:desc','per-page':100,'page':p,'select':'id,display_name,cited_by_count,publication_year,primary_topic'})
        meta=d['meta']['count']; seeds+=d['results']
    byfield={}
    for i in (0,100):
        ids="|".join(w['id'].split('/')[-1] for w in seeds[i:i+100])
        if not ids: continue
        g=get('works',{'filter':f'cites:{ids},publication_year:2019-2023','group_by':'primary_topic.field.id'})['group_by']
        for x in g: kk=x['key'].split('/')[-1]; byfield[kk]=byfield.get(kk,0)+x['count']
    return k,{"query":Q[k],"literature_count":meta,"seed_n":len(seeds),"seed_citations":sum(w['cited_by_count'] for w in seeds),
      "seeds":[{"id":w['id'].split('/')[-1],"title":w['display_name'],"cites":w['cited_by_count'],"year":w['publication_year'],
                "field":(w.get('primary_topic') or {}).get('field',{}).get('display_name')} for w in seeds],
      "citing_links_2019_2023_by_field":byfield}
with ThreadPoolExecutor(4) as ex: R=dict(ex.map(run,Q))
json.dump(R,open(OUT+'problem_citations_raw.json','w'),indent=1)
for k,v in R.items(): print(k,v['seed_n'],sum(v['citing_links_2019_2023_by_field'].values()))
