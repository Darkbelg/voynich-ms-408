"""Cross-check old isolated runs and agreement-based label sets in the current display."""
from positions import *
import sys,math
from functools import lru_cache
sys.path.insert(0,str(ROOT.parent/'grounding'))
import study as grounding
from evaluate import paired
def collect():
    pages=grounding.corpus(list(range(3,206)))
    return pages
def isolated(pages):
    singles=[];allcounts=[]
    source={int(r['order']):r for r in read(ROOT.parent/'grounding/sources.tsv')}
    for n,runs in pages.items():
        for w in runs.values():
            if 'G7' not in w.seq:continue
            allcounts.append(dict(**w.details(),hits=w.seq.count('G7')))
            if len(w.seq)==1:
                singles.append(dict(folio=source[n]['yale_label'],**w.details(),firm=int(w.strict),box=' '.join(w.items[0][7:11])))
    save(RES/'all-g7.tsv',allcounts)
    save(RES/'single.tsv',singles)
    print('G7 count',sum(d['hits'] for d in allcounts),'single',len(singles),'firm',sum(d['firm'] for d in singles))
def gather(pages):
    data=[];sets=defaultdict(set)
    def include(w,kind,tag,dist=''):
        firm=w.before=='start' and w.after=='end' and 4<=len(w.seq)<=9 and '?' not in w.seq
        data.append(dict(**w.details(),kind=kind,label=tag,distance=dist,candidate=int(firm)))
        if firm:sets[kind].add(w.seq)
    for test in (False,True):
        s=grounding.split(test)
        objs=paired(s['pharma'],'both')
        for n in s['pharma']:
            counts=Counter(w.segment for w in pages[n].values())
            for w in pages[n].values():
                if counts[w.segment]!=1:continue
                dist,tag=min(((w.distance(x,y),tag) for tag,x,y in objs[n]),default=(99999,None))
                if dist<=260:include(w,'drug',tag,round(dist,1))
        obs=grounding.observations(s,pages,'both',test)
        for k in ('star','person'):
            for n,label,v,ws in obs[k]:
                w,=ws
                include(w,'figure' if k=='person' else 'sky' if v else 'sky_control',label)
    save(RES/'inscriptions.tsv',data)
    counts=[]
    for label in ('person','bath','pipe','sky','sky_control','drug','vessel','roots'):
        for sel in ['all','candidate']:
            subset=[w for w in data if (sel=='all' or w['candidate']) and
                (w['kind']==label or w['label']==label or (label=='roots' and w['kind']=='drug' and w['label']!='vessel'))]
            for model,fam in families.items():
                counts.append(dict(condition=sel,label=label,family=model,n=len(subset),first=sum(w['seq'].split()[0] in fam for w in subset),
                  anywhere=sum(bool(set(w['seq'].split())&fam) for w in subset),leaves=len({w['scan'] for w in subset})))
    save(RES/'illustrated.tsv',counts)
    print('distinct labels',[(k,len(v)) for k,v in sets.items()])
    return sets
if __name__=='__main__':
    pages=collect()
    isolated(pages)
    sets=gather(pages)
