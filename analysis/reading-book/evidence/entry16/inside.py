"""Inspect the internal cuts in the f79v tail without partial views."""
from test import *
from evidence.model import PARTS

def main():
    ps=source()
    needle=next(t['b'] for t in table(OUT/'edge-cases.tsv') if t['scan']=='144' and t['row']=='23' and t['actual'])
    d=[]
    broad=[]
    for s,rr in rows(ps).items():
        if s in PARTS|{129,130}:continue
        for r in rr:
            if r.kind!='line' or r.bad or r.unsure:continue
            for i in range(len(r.sites)-2):
                u=r.sites[i:i+5]
                if u[0].seg!=u[2].seg or not all(a.codes for a in u[:3]) or words(key(u[:3]))!='G87 G54 G3':continue
                p=ps[s-1]
                ng=[b.box[0]-a.box[2] for a,b in zip(u,u[1:])]
                prev=[a for a in r.sites[max(0,i-3):i] if a.seg==u[0].seg]
                actual=len(u)==5 and u[-1].seg==u[0].seg and words(key(u))==needle
                D=dict(ink=u[0].ink,first_two=u[1].ink,previous=words(key(prev)),before=u[0].box[0]-prev[-1].box[2] if prev else '',
                    inside=ng[1],decision=p['evidence'][u[1].idx][0],grade=p['evidence'][u[1].idx][1])
                broad.append(dict(D,scan=s,folio=p['label'],row=r.n,matching=int(actual),box=' '.join(map(str,box(u[:3]))),
                     local=str(HERE.parents[2]/p['source']),yale=p['yale']))
                if actual:
                    d.append(dict(D,inner_max=max(ng),internal=' '.join(map(str,ng)),cuts=' '.join(p['evidence'][a.idx][0] for a in u)))
    write(OUT/'inside.tsv',d)
    write(OUT/'longer.tsv',broad)
    print(Counter(t['cuts'] for t in d))
    print(Counter((t['matching'],t['previous'].endswith('G296'),t['inside']>=15,t['decision']) for t in broad if t['previous']))
    print(Counter((t['matching'],t['previous'].endswith('G296'),t['inside']>=15) for t in broad if t['previous']))
    print(Counter((t['matching'],t['previous'],t['inside']>=15) for t in broad if t['previous'].endswith('G3 G296')))
if __name__=='__main__':main()
