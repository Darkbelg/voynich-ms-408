"""Estimate wide vs close gaps inside fragments, then predict physical ends."""
from collections import Counter, defaultdict
from pathlib import Path
from statistics import mean
from random import Random
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parents[1]))
import model

# Subset described explicitly in layout/a.tsv through h.tsv. Compare only segment
# changes on these rows. Multiple gaps per row can include other interruptions.
PLANT = {
    5:(8,12),6:(1,3,5,7),7:(15,16,18,19),10:(1,5),15:(1,9),16:(7,9),
    24:(1,5),25:(7,9),26:(6,9),28:(8,8),33:(4,5),35:(1,3,7,8),
    40:(7,7),42:(4,4),45:(8,10),51:(9,9),54:(4,7),55:(1,8),
    69:(11,14),75:(1,6),76:(1,7),78:(7,13),82:(2,7),
    83:(10,14),84:(15,15),94:(1,6),100:(9,10),103:(2,7),105:(5,8),
    107:(6,11),113:(7,10),118:(1,6)
}

# Additional herbal range described by reader o, added after initial fitting.
LATE_PLANT={167:(2,5),168:(1,9),169:(7,8),174:(2,3)}

def around_plant(s,n,subset):
    z=subset.get(s,())
    return any(a<=n<=b for a,b in zip(z[::2],z[1::2]))

class Place:
    def __init__(self,r,a,b,k,sites):
        self.s,self.row,self.ink=r.s,r.n,a.ink
        self.seq=tuple(m.codes for m in sites)
        self.width=a.box[2]-a.box[0]
        self.span=a.box[2]-sites[0].box[0]
        self.box=tuple(fn(m.box[j] for m in sites) for j,fn in enumerate([min,min,max,max]))
        self.first=sites[0].ink
        self.gap=model.distance(a,b,k)
        self.y=model.training(self.gap)
        self.role=k
        self.targets=[]
        if k in ('wrap','edge'):
            self.targets.append('end')
            if k=='wrap' and model.trans(r) and not r.end:
                self.targets.append('ordinary')
        elif k=='join':
            self.targets.append('join')
            if around_plant(r.s,r.n,PLANT):
                self.targets.append('plant')
            if 'plant' in self.targets or around_plant(r.s,r.n,LATE_PLANT):
                self.targets.append('extended')
        elif self.y==1:
            self.targets.append('wide')

    def suffixes(self):
        for j in range(1,5):
            yield self.seq[-j:]

    def score(self,counts):
        p=counts[1][()]/(counts[1][()]+counts[0][()])
        for seq in self.suffixes():
            u,v=(c[seq] for c in counts)
            p=(v+15*p)/(u+v+15)
        self.p=p
        self.wide=v
        self.close=u

def collect():
    pages=model.book()
    data=defaultdict(list)
    totals={f:[Counter(),Counter()] for f in range(7)}
    for s,rr in model.rows(pages).items():
        if s in model.PARTS|{129,130}:continue
        f=model.fold(s)
        for r in rr:
            if r.kind!='line' or r.bad:continue
            for a,b,k,l,_ in r.contexts():
                l=l[-4:]
                if len(l)<4 or any(m.seg!=a.seg or not m.codes for m in l):continue
                t=Place(r,a,b,k,l)
                data[s].append(t)
                if f and t.y is not None:
                    c=totals[f][t.y]
                    c[()]+=1
                    c.update(t.suffixes())
    for f in totals:
        counts=[Counter(),Counter()]
        for g,cc in totals.items():
            if g and g!=f:
                for a,b in zip(counts,cc):a.update(b)
        for s,sites in data.items():
            if model.fold(s)==f:
                for t in sites:t.score(counts)
    return data

def compare(data):
    for s,sites in data.items():
        bysign=defaultdict(list)
        for t in sites:
            if t.role=='line':bysign[t.seq[-1]].append(t)
        for t in sites:
            if not t.targets:continue
            controls=[v for v in bysign[t.seq[-1]] if t.row!=v.row and
                      (t.role!='line' or v.y==0)]
            for match,vs in (
                ('one',controls),
                ('width',[v for v in controls if abs(t.width-v.width)<=5 and
                          abs(t.span-v.span)*5<=t.span]),
                ('two',[v for v in controls if v.seq[-2]==t.seq[-2]])):
                if not vs:continue
                wins=sum(v.p<t.p for v in vs)
                ties=sum(v.p==t.p for v in vs)
                yield dict(fold=model.fold(s),scan=s,row=t.row,ink=t.ink,first=t.first,
                           box=','.join(map(str,t.box)),width=t.width,span=t.span,
                           final='+'.join(f'G{g}' for g in t.seq[-1]),
                           cup=int(any(296 in z for z in t.seq[:-1])),
                           target=','.join(t.targets),match=match,
                           wide=t.wide,close=t.close,p=round(t.p,6),controls=len(vs),
                           wins=wins,ties=ties,rank=(wins+.5*ties)/len(vs))

def summarize(aa,interval):
    scans=defaultdict(list)
    for t in aa:scans[t['scan']].append(t['rank'])
    vals=[(sum(v),len(v)) for v in scans.values()]
    rank=sum(a for a,n in vals)/len(aa)
    low=high=''
    if interval:
        seed=Random(408)
        sims=[]
        for i in range(4000):
            pairs=seed.choices(vals,k=len(vals))
            sims.append(sum(a for a,n in pairs)/sum(n for a,n in pairs))
        sims.sort()
        low,high=round(sims[100],4),round(sims[-101],4)
    return dict(n=len(aa),scans=len(scans),rank=round(rank,4),low=low,high=high,
                equal_scan=round(mean(a/n for a,n in vals),4),
                positive_scans=sum(a/n>.5 for a,n in vals),
                ties=round(mean(t['ties']/t['controls'] for t in aa),4))

def main():
    data=collect()
    matches=list(compare(data))
    model.write(HERE/'matches.tsv',matches)
    summary=[]
    for group,folds in [('development',range(1,7)),('reserve',[0])]+[(f,[f]) for f in range(1,7)]:
        ff=[t for t in matches if t['fold'] in folds]
        for target in ['end','ordinary','join','plant','extended','wide']:
            tt=[t for t in ff if target in t['target'].split(',')]
            for match in ['one','width','two']:
                subset=[t for t in tt if t['match']==match]
                if not subset:continue
                summary.append(dict(group=group,target=target,match=match,
                              **summarize(subset,group=='reserve')))
    model.write(HERE/'summary.tsv',summary)
    sub=[]
    for group,folds in [('development',range(1,7)),('reserve',[0])]:
        cases=[t for t in matches if t['fold'] in folds and t['match']=='width' and
               'ordinary' in t['target']]
        for field in ('final','cup'):
            for tag in sorted(set(t[field] for t in cases)):
                tt=[t for t in cases if t[field]==tag]
                sub.append(dict(group=group,field=field,tag=tag,**summarize(tt,False)))
    model.write(HERE/'subsets.tsv',sub)

if __name__=='__main__':main()
