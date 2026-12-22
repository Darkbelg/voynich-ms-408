"""Look at the margins regardless of trial stops or dots."""
from ..model import book,rows,table,write,HERE
from collections import Counter
from random import Random
OUT=HERE/'cupend'
ROOT=HERE.parents[2]
SETS={'fern':{34,48,81},'vine':{86,91,97},'lime':{105,113,120,123},'bud':{98,119,126,134},'fruit':{162,163,172},'pod':{174,178,179,181},'twig':{180,185},'moss':{188,197,204}}
def allcases(ps):
    for s,rr in rows(ps).items():
        p=ps[s-1]
        for r in rr:
            for i,t in enumerate(r.sites):
                if t.codes!=(296,):continue
                a=r.sites[i-1] if i and r.sites[i-1].seg==t.seg else None
                pair=bool(a and a.codes==(296,))
                b=r.sites[i+1] if i+1<len(r.sites) else None
                g=b.box[0]-t.box[2] if b and b.seg==t.seg else None
                k='end' if not b else 'join' if g is None else 'wide' if g>=20 else 'near'
                yield s,p,r,i,t,pair,k,g
def main():
    ps=book()
    selected=[]
    for s,p,r,i,t,pair,k,g in allcases(ps):
        if not (k=='wide' and pair and r.kind=='line' or k=='end' and r.kind in ('line','label')):continue
        part=r.sites[max(0,i-4):i+4]
        batch,=[b for b,ss in SETS.items() if s in ss]
        if k=='end' and r.next:part+=r.next.sites[:3]
        selected.append((dict(batch=batch,scan=s,label=p['label'],row=r.n,kind=r.kind,ink=t.ink,pair=int(pair),type=k,gap=g,first=part[0].ink,last=part[-1].ink,local=str(ROOT/p['source']),yale=p['yale']),part))
    for batch in SETS:
        folder=OUT/batch
        folder.mkdir(exist_ok=True)
        cand=[(item,part) for item,part in selected if item['batch']==batch]
        Random(408).shuffle(cand)
        records=[]
        for item,part in cand:
            for site in part:
                records.append(dict(file=ps[item['scan']-1]['source'],ink=site.ink,box=' '.join(map(str,site.box))))
        print(batch,len(records),len(cand))
        assert len(records)==len({t['ink'] for t in records})
        write(folder/'locations.tsv',records)
    write(OUT/'sample.tsv',[q[0] for q in selected])
if __name__=='__main__':main()
