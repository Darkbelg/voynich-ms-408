"""From analysis/reading-book run python3 -m evidence.names.test [--reserve]."""
from collections import Counter, defaultdict
from dataclasses import dataclass
from itertools import pairwise
from math import log
from statistics import mean
import sys
from ..model import HERE, PARTS, RESERVE, rows, table, write
from evidence.arms.prepare import base as archived

OUT=HERE/'names'
def codes(g):
    return tuple(x.codes for x in g)
def info(g):
    bounds=[fn(a.box[i] for a in g) for i,fn in enumerate((min,min,max,max))]
    return f"{g[0].ink}-{g[-1].ink} @ "+','.join(map(str,bounds))

@dataclass
class Site:
    scan:int
    row:int
    role:str
    offset:int
    edge:tuple
    seq:tuple
    near:tuple
    far:tuple
    gaps:tuple
    inside:int
    ink:str
    source:str

    def shape(self):
        return len(self.seq),sum(map(len,self.seq)),self.seq[0],self.seq[-1]
    def features(self,model):
        if model=='near':
            l,r=self.near
            return [('l',l),('r',r),('lr',l,r)]
        if model=='far':
            a,b,c,d=self.far
            return [('a',a),('b',b),('c',c),('d',d),('ab',a,b),('cd',c,d),('bc',b,c)]
        raise ValueError(model)

def load(reserve):
    stars=defaultdict(list)
    for t in table(HERE.parents[1]/'blocks/tests/stars.tsv'):
        stars[int(t['scan'])].append((int(t['row']),float(t['extra_distance'])))
    rr=rows(p for p in archived() if p['scan'] not in PARTS|{129,130} and
            (p['scan'] not in RESERVE or (reserve and p['scan'] in stars)))
    labels=defaultdict(list)
    for s,pg in rr.items():
        if 121<=s<=182:
            for r in pg:
                if r.kind=='label' and 4<=len(r.sites)<=8 and all(codes(r.sites)):
                    labels[codes(r.sites)].append(info(r.sites))
    shapes={(len(k),sum(map(len,k)),k[0],k[-1]) for k in labels}
    freq=Counter()
    for s,pg in rr.items():
        if s in RESERVE or s>=183:continue
        for r in pg:
            if r.kind!='line': continue
            for i,a in enumerate(r.sites):
                for n in range(4,min(8,len(r.sites)-i)+1):
                    q=r.sites[i:i+n]
                    if q[0].seg==q[-1].seg and all(codes(q)):
                        freq[codes(q)]+=1
    data=[]
    entries=Counter()
    for s,marks in stars.items():
        if s not in rr:continue
        for (start,d1),(end,d2) in pairwise(marks):
            if not start or not end or min(d1,d2)<=15 or end<=start:continue
            entries[s]+=1
            for r in rr[s][start-1:end-1]:
                assert r.kind=='line' and start<=r.n<end
                role=('only' if end==start+1 else 'first' if r.n==start else
                      'last' if r.n==end-1 else 'body')
                g=r.sites
                for n in range(4,9):
                    for i in range(3,len(g)-n-2):
                        j=i+n
                        w=g[i:j]
                        key=codes(w)
                        if (n,sum(map(len,key)),key[0],key[-1]) not in shapes:continue
                        if len({a.seg for a in g[i-3:j+3]})>1 or not all(codes(g[i-3:j+3])):continue
                        l,a,b,c,d,h=codes(g[i-3:i]+g[j:j+3])
                        gaps=[y.box[0]-x.box[2] for x,y in pairwise(g[i-1:j+1])]
                        if max(gaps)>150:continue
                        data.append(Site(s,r.n,role,i+1,(i<10,len(g)-j<10),key,
                                         (b,c),(l,a,d,h),(gaps[0],gaps[-1]),max(gaps[1:-1]),
                                         info(w),' | '.join(labels.get(key,()))))
    print('labels',len(labels),sum(map(len,labels.values())))
    print('entries',sum(n for s,n in entries.items() if (s in RESERVE)==reserve))
    return data,freq

def matched(data,freq,control):
    groups=defaultdict(lambda:[[],[]])
    for t in data:
        k=t.shape()+(t.role,t.edge)
        if control!='base':
            k+=tuple(g>=12 for g in t.gaps)
        if control=='freq':k+=((freq[t.seq].bit_length()-1)//2,)
        if control=='inside':k+=(t.inside>=12,)
        if control=='flanks':k+=t.near
        if control=='scan':k+=(t.scan,)
        groups[k][int(bool(t.source))].append(t)
    for ctr,pos in groups.values():
        for t in pos:
            # Drop controls sharing any candidate ink.
            choices=[u for u in ctr if (t.scan,t.row)!=(u.scan,u.row)
                     or abs(t.offset-u.offset)>=len(t.seq)]
            if choices:yield t,choices

def train(pairs,model):
    # Average control per hit, with reciprocal hit count per label type.
    counts=Counter(t.seq for t,_ in pairs)
    fit=defaultdict(Counter)
    for t,others in pairs:
        subset=fit[t.shape()]
        for i,items in enumerate((others,[t])):
            weight=1/(len(items)*counts[t.seq])
            for u in items:
                for f in u.features(model):
                    subset[i,f]+=weight
    return fit

def score(fit,model,cases):
    tot=Counter()
    for part in fit.values():tot.update(part)
    out=[]
    for t,others in cases:
        held=fit[t.shape()]
        def s(u):
            return sum(log((2+tot[1,f]-held[1,f])/(2+tot[0,f]-held[0,f])) for f in u.features(model))
        v=s(t)
        other=[s(u) for u in others]
        out.append(mean(1. if v>x+1e-10 else 0. if v<x-1e-10 else .5 for x in other))
    return out

def summary(cases,values):
    types=defaultdict(list)
    for (t,_),x in zip(cases,values):types[t.seq].append(x)
    return (len(types),round(mean(values),4),round(mean(mean(v) for v in types.values()),4))
def run(reserve):
    data,freq=load(reserve)
    dev=[t for t in data if t.scan not in RESERVE]
    test=[t for t in data if (t.scan in RESERVE)==reserve]
    splits=[sorted({u.scan for u in test if (u.scan-183)//2==k}) for k in range(12)]
    print('hits',sum(bool(t.source) for t in test),len({t.seq for t in test if t.source}))
    roots={t['ink'].split()[0] for t in table(HERE.parents[1]/'readings-g7/results/inscriptions.tsv')
           if t['candidate']=='1' and t['kind']=='drug'}
    output=[]
    for control in ['base','gaps','freq','inside','flanks','scan']:
        training=list(matched(dev,freq,control))
        allcases=[]
        predictions=defaultdict(list)
        for block in splits:
            if not block:continue
            cases=list(matched([t for t in test if t.scan in block],freq,control))
            if not cases:continue
            allcases.extend(cases)
            trainset=training if reserve else list(matched([t for t in dev if t.scan not in block],freq,control))
            for model in ['near','far']:
                predictions[model].extend(score(train(trainset,model),model,cases))
        if not allcases:continue
        print(control,'n',len(allcases),'(types, micro, macro)',{m:summary(allcases,v) for m,v in predictions.items()})
        for i,(t,cs) in enumerate(allcases):
            output.append(dict(control=control,scan=t.scan,row=t.row,role=t.role,offset=t.offset,
                        drug=int(any(q.split('-')[0] in roots for q in t.source.split(' | '))),
                        locations=len(t.seq),ink=t.ink,sources=t.source,before=t.gaps[0],after=t.gaps[1],
                        max_inside=t.inside,nonstar_count=freq[t.seq],controls=len(cs),
                        near=round(predictions['near'][i],5),far=round(predictions['far'][i],5),
                        example_control=cs[0].ink))
    write(OUT/('reserve.tsv' if reserve else 'development.tsv'),output)
if __name__=='__main__':run('--reserve' in sys.argv)
