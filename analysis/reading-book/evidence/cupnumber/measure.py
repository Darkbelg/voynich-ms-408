"""Mask the interior of all G87 + paired shafts + cups + G64 + G75 families."""
from .prepare import box,OUT
from ..model import book,rows,write,table,fold,PARTS,distance
from statistics import median,mean
from collections import Counter,defaultdict
from itertools import combinations
def spans(ps):
    for scan,rr in rows(ps).items():
        if scan in PARTS|{129,130} or not 3<=scan<=206:continue
        sizes=[s.box[2]-s.box[0] for r in rr for s in r.sites if s.codes==(87,)]
        if not sizes:continue
        size=median(sizes)
        for r in rr:
            if r.bad or r.kind!='line':continue
            u=r.sites
            for i,a in enumerate(u[:-2]):
                if a.codes!=(87,) or u[i+1].codes!=(3,):continue
                j=i+2
                while j<len(u) and u[j].codes and set(u[j].codes)=={296}:j+=1
                if j>=len(u) or u[j].seg!=a.seg or not u[j].codes:continue
                k=sum(len(s.codes) for s in u[i+2:j])
                prefix=int(i>0 and u[i-1].seg==a.seg and u[i-1].codes==(1,))
                start=i-prefix
                end='pocket' if u[j].codes==(75,) else 'other'
                if u[j].codes==(64,) and j+1<len(u) and u[j+1].seg==a.seg and u[j+1].codes==(75,):
                    end='pair'
                m=u[start:j+1+int(end=='pair')]
                h=u[i+1]
                width=u[j].box[0]-h.box[0]
                left=[x.codes for x in u[max(0,start-3):start] if x.seg==a.seg]
                right=[x.codes for x in u[start+len(m):start+len(m)+3] if x.seg==a.seg]
                context=lambda v:' '.join('+'.join('G'+str(n) for n in x) or '?' for x in v)
                yield dict(scan=scan,folio=ps[scan-1]['label'],row=r.n,fold=fold(scan),first=m[0].ink,shaft=h.ink,loop=u[j].ink,last=m[-1].ink,
                     sites=' '.join(str(t.ink) for t in m),box=' '.join(map(str,box(m))),prefix=prefix,tip=h.ms[0][2],ending=end,
                     next=context([u[j].codes]),cups=k,split=int(k!=j-i-2),width=width,ring=size,ratio=round(width/size,6),
                     local=round(width/(h.box[2]-a.box[0]),6),left=context(left),right=context(right),
                     before=distance(u[start-1],m[0],'line') if left else '',after=distance(m[-1],u[start+len(m)],'line') if right else '',
                     inside=max(distance(l,r,'line') for l,r in zip(m,m[1:])))
def key(t,n,side):
    l,r=t['left'].split()[-n:],t['right'].split()[:n]
    return (tuple(l) if side!='right' else None,tuple(r) if side!='left' else None)

def predictions(data):
    for ending,lead in [('pair',1),('pair',0),('pocket',1),('pocket',0),('other',1),('other',0)]:
        group=[t for t in data if t['prefix']==lead and t['ending']==ending and t['cups'] in (1,2)]
        for f in range(7):
            train=[t for t in group if t['fold'] not in (0,f)]
            if set(t['cups'] for t in train)!={1,2}:continue
            base=mean(t['cups']-1 for t in train)
            cutoff={m:mean(median(t[m] for t in train if t['cups']==k) for k in (1,2)) for m in ['width','ratio','local']}
            counts=defaultdict(Counter)
            for t in train:
                for n in (1,2,3):
                    for side in ('left','right','both'):
                        counts[side,n,key(t,n,side)][t['cups']]+=1
            for t in group:
                if t['fold']!=f:continue
                hints={}
                for side in ('left','right','both'):
                    p=base
                    for n in (1,2,3):
                        ct=counts[side,n,key(t,n,side)]
                        p=(ct[2]+5*p)/(ct.total()+5)
                    hints['p_'+side]=round(p,6)
                yield dict(**t,sample='development' if f else 'reserve',base=1+int(base>.5),
                      **{'cut_'+m:round(v,6) for m,v in cutoff.items()},
                      **{'try_'+m:1+int(t[m]>v) for m,v in cutoff.items()},**hints)
def summary(data):
    for name in sorted(set((t['ending'],t['prefix'],t['sample']) for t in data)):
        g=[t for t in data if (t['ending'],t['prefix'],t['sample'])==name]
        for field in ['base','try_width','try_ratio','try_local','p_left','p_right','p_both']:
            def right(t):
                return (1+int(t[field]>.5) if field.startswith('p_') else t[field])==t['cups']
            groups=defaultdict(list)
            for t in g:groups[t['scan']].append(right(t))
            counts=[sum(right(t) for t in g if t['cups']==k) for k in [1,2]]
            yield dict(ending=name[0],prefix=name[1],sample=name[2],field=field,sites=len(g),one=sum(t['cups']==1 for t in g),
                  one_right=counts[0],two_right=counts[1],correct=sum(counts),scans=len(groups),avg_scan=round(mean(map(mean,groups.values())),5))
def main():
    data=list(spans(book()))
    p=[t for t in data if t['ending']=='pair']
    print(Counter((t['prefix'],t['cups'],t['split']) for t in p))
    assert {(t['first'],t['cups']) for t in p if t['cups']<=4 and not t['split']}=={(int(t['ink']),int(t['k'])) for t in table(OUT/'independent/hits.tsv')}
    test=list(predictions(data))
    write(OUT/'spans.tsv',data)
    write(OUT/'predictions.tsv',test)
    write(OUT/'scores.tsv',list(summary(test)))
if __name__=='__main__':main()
