"""Exploratory controls for prior cup density and line type, using measured gaps only."""
from .test import *
from itertools import combinations
def main():
    ps=edition()
    cases=[]
    for r,meta in extract(ps):
        u=r.sites
        idx={a.ink:i for i,a in enumerate(u)}
        for t in spots(r,meta,15):
            if not t['triple'] or not t['stem'] or t['location']=='single':continue
            i,j=idx[t['first']],idx[t['pocket']]
            if i<4 or not all(a.codes and a.seg==u[i].seg for a in u[i-4:i]):continue
            if max(gap(a,b) for a,b in zip(u[i-4:i],u[i-3:i+1]))>150:continue
            def cue(v):return sum(int(a.codes==(64,))-int(a.codes==(296,)) for a in v)
            prev=u[i-4:i-1]
            right=u[j+2:j+5]
            next_ok=len(right)==3 and all(a.codes and a.seg==u[i].seg for a in right)
            cases.append(dict(t,cue=cue(prev),far=cue(u[i-7:i-4]) if i>=7 and all(a.codes and a.seg==u[i].seg for a in u[i-7:i-4]) else None,
                forward=cue(right) if next_ok else None,opening=int(t['location']=='first'),
                prior=full(u[i-1]),prev=' '.join(full(a) for a in prev),
                copy=int([a.codes for a in u[i-3:i]] in [[(296,),(296,),(75,)],[(296,),(64,),(75,)]]),
                third=int((i+j)*1.5/len(u))))
    write(OUT/'neighbours.tsv',cases)
    recs=[]
    for match in ['same','local']:
        lookup=defaultdict(list)
        for t in cases:lookup[t['scan'],t['stem' if match=='same' else 'previous']].append(t)
        for g in lookup.values():
            for a,b in combinations(g,2):
                if a['row']==b['row'] or a['loop']==b['loop']:continue
                if b['loop']:a,b=b,a
                z=dict(match=match,scan=a['scan'],sample=a['sample'],loop=a['ink'],cup=b['ink'],sameentry=int(a['start']==b['start']),
                    adjacent=int(a['prior']==b['prior'] and a['following']==b['following']),third=int(a['third']==b['third']),
                    copy=a['copy']|b['copy'],position=int(a['location']==b['location']),samecue=int(a['cue']==b['cue']))
                for k in ('cue','opening','far','forward'):
                    x,y=a[k],b[k]
                    z[k]=(x>y)-(x<y) if None not in (x,y) else None
                recs.append(z)
    write(OUT/'contrasts.tsv',recs)
    scores=[]
    for match in ['same','local']:
        for sample in ['all','reserve','dev']:
            for rule in ['all','noecho','position','samecue','sameentry','adjacent','third','adjacent+third','position+adjacent','samecue+adjacent','conflict','complete']:
                chosen=[]
                for t in recs:
                    if match!=t['match'] or sample not in ('all',t['sample']):continue
                    check=dict(t,noecho=not t['copy'],complete=None not in (t['far'],t['forward']),conflict=t['cue']*t['opening']==-1,all=True)
                    if all(check[k] for k in rule.split('+')):chosen.append(t)
                for k in ['cue','opening','far','forward']:
                    nums=[dict(t,score=t[k]) for t in chosen if t[k]!=None]
                    scores.append(stats(15,match,0,sample,rule+'_'+k,nums))
    write(OUT/'controls.tsv',scores)
if __name__=='__main__':main()

