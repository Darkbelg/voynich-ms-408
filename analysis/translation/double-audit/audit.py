"""Enumerate alignments without assuming the two unchanged groups are one repeated form."""
from pathlib import Path
from itertools import combinations, product
from collections import Counter, defaultdict
from dataclasses import dataclass
from math import comb
from functools import lru_cache
import sys
import json
D=Path(__file__).resolve().parent
sys.path.insert(0,str(D.parent))
import corpus as c
def put(name,rows):
    c.save(D/(name+'.tsv'),rows)

contexts={r['context']:r for r in c.rows(D.parent/'contexts.tsv')}
lookup={int(n):lab for lab,r in contexts.items() for n in r['words'].split()}
dr=c.plants()
plants={lab:{dr[k]['plant'] for k in r['drawings'].split() if 'plant' in dr[k]} for lab,r in contexts.items()}
plants['-']=set()
A=('G2','G87','G54')
focus={88012005,178017032}
rival=178017034
photos={int(r['order']):dict(r,file='../'+r['file']) for r in c.rows(D.parents[1]/'grounding/sources.tsv')}
@dataclass(slots=True)
class W:
    scan:int
    place:str
    kind:str
    cat:str
    start:int
    total:int
    marks:tuple
    codes:tuple=()
    @property
    def id(self):return self.marks[0][0].ink
    def edge(self):return self.start==1,self.start+3==self.total
    def assign(self,style):
        def mark(m):
            if style=='rival' and m.ink==rival:
                assert m.strict=='G54'
                return 'G63'
            if style!='strict' and m.base=='G3':return 'G3'
            return m.strict
        self.codes=tuple(tuple(map(mark,v)) for v in self.marks)
    def evidence(self):
        ms=sum(self.marks,[])
        return dict(id=self.id,scan=self.scan,position=self.place,folio=contexts.get(self.place,{}).get('folio',photos[self.scan]['yale_label']),
                    row=ms[0].line,kind=self.kind,start=self.start,total=self.total,box=c.boxes(ms),
                    assigned=' / '.join(' '.join(c.seq(v)) for v in self.marks),ink=' / '.join(c.addr(v) for v in self.marks),
                    words=' '.join(str(v[0].word) for v in self.marks),
                    detail=json.dumps([[m.ink,m.part,m.box,m.aliases,m.components] for m in ms],separators=(',',':')))
def windows(pp,mode='index'):
    for scan,ll in pp.items():
        for l in ll:
            words=list(c.units([l],mode))
            for i in range(len(words)-3):
                marks=tuple(words[i:i+4])
                if not all(m.certain for u in marks for m in u):continue
                labs={lookup.get(m.word,'-') for u in marks for m in u}
                lab=labs.pop() if len(labs)==1 else '-'
                cat=contexts[lab]['drawings'][0] if lab!='-' and l[0].kind=='line' else 'X'
                yield W(scan,lab,l[0].kind,cat,i+1,len(words),marks)
def order(a,b):
    if 'HFX'.index(a.cat)>'HFX'.index(b.cat):return b,a
    return a,b
def linked(a,b):
    return bool(plants[a.place]&plants[b.place])
def ps(a,b):
    return dict(collection=a.cat+b.cat,left=a.place,right=b.place,ink_a=a.id,ink_b=b.id,
                link=int(linked(a,b)) if (a.cat,b.cat)==('H','F') else '',target=int({a.id,b.id}==focus))
@lru_cache(maxsize=60000)
def missing(short,long):
    return tuple(i+1 for i in range(len(long)) if long[:i]+long[i+1:]==short)
def narrow(a,b):
    x,y=a.codes[2:]
    u,v=b.codes[2:]
    if len(x)<4 or x[1:]!=u[1:] or min(len(y),len(v))<2:return False
    if y==v:return True
    if len(y)>len(v):y,v=v,y
    return any(1<k<len(v) for k in missing(y,v))
def replicate(ws):
    by=defaultdict(list)
    for w in ws:
        a,b=w.codes[:2]
        if a==b and len(a)>=3:by[a].append(w)
    tab=[]
    for group,v in by.items():
        for x,y in combinations(v,2):
            if x.scan==y.scan:continue
            a,b=order(x,y)
            tab.append(dict(**ps(a,b),same_start=int(group==A),ordinary=int(a.kind==b.kind=='line'),
                            eligible_lengths=int(len(a.codes[2])==len(b.codes[2])>=4 and min(len(a.codes[3]),len(b.codes[3]))>=2 and abs(len(a.codes[3])-len(b.codes[3]))<=1),
                            close=int(narrow(a,b))))
    hf=[r for r in tab if r['collection']=='HF']
    assert (len(tab),len(hf),sum(r['close'] for r in tab),sum(r['close'] for r in hf))==(649,45,1,1)
    put('repeats',tab)
    for pool in (tab,hf,[r for r in hf if r['same_start']],[r for r in hf if r['same_start'] and r['right']=='178/2']):
        print('repeat',len(pool),sum(r['ordinary'] for r in pool),len(set((r['left'],r['right']) for r in pool)),sum(r['link']==1 for r in pool),sum(r['eligible_lengths'] for r in pool),flush=True)
    locs=defaultdict(list)
    for w in ws:
        if w.cat in 'HF':locs[w.place].append(w)
    pairs=[]
    for r in hf:
        left=next(w for w in locs[r['left']] if w.id==r['ink_a'])
        right=next(w for w in locs[r['right']] if w.id==r['ink_b'])
        for pool in ('panel','edge','lengths'):
            def keep(t,w):
                if pool=='panel':return True
                if t.edge()!=w.edge():return False
                return pool=='edge' or tuple(map(len,t.codes[2:]))==tuple(map(len,w.codes[2:]))
            v,u=([w for w in locs[t.place] if keep(t,w)] for t in (left,right))
            matches=[(a,b) for a,b in product(v,u) if narrow(a,b)]
            pairs.append(dict(**r,pool=pool,nA=len(v),nB=len(u),total=len(v)*len(u),matches=len(matches),
                              withoutA=sum(w.id!=left.id for w in v),withoutB=sum(w.id!=right.id for w in u),
                              other=sum(a.id!=left.id and b.id!=right.id for a,b in matches),
                              ids=' '.join(f'{a.id}/{b.id}' for a,b in matches)))
    put('layout',pairs)
    for pool in ('panel','edge','lengths'):
        parts=[r for r in pairs if r['pool']==pool]
        print(pool,sum(r['matches']/r['total'] for r in parts),sum(not(r['withoutA'] and r['withoutB']) for r in parts),next(r for r in parts if r['target']),flush=True)
def denominator(ws):
    n=Counter(w.cat for w in ws)
    scans=Counter((w.scan,w.cat) for w in ws)
    places=Counter(w.place for w in ws)
    out={}
    for i,a in enumerate('HFX'):
        for b in 'HFX'[i:]:
            if a==b:out[a+b]=comb(n[a],2)-sum(comb(k,2) for (s,c),k in scans.items() if c==a)
            else:out[a+b]=n[a]*n[b]-sum(k*scans[s,b] for (s,c),k in scans.items() if c==a)
    linked_pairs=sum(places[a]*places[b] for a,r in contexts.items() if r['drawings'][0]=='H' for b,s in contexts.items() if s['drawings'][0]=='F' and plants[a]&plants[b] and r['scan']!=s['scan'])
    print('windows',n, 'pairs',out, 'linked',linked_pairs,flush=True)
    return out,linked_pairs
def broad(ws,style):
    # Index the earliest equal >=3 group plus the four lengths. For an
    # omission always query on the longer row. Equal lengths use one ID order.
    alternate=style=='rival'
    required=1 if alternate else 2
    fit=[]
    for w in ws:
        if w.kind!='line':continue
        sizes=tuple(map(len,w.codes))
        if min(sizes)>=2 and sum(sizes)>=11 and sum(v>=3 for v in sizes)>=required:fit.append(w)
    base,links=denominator(fit)
    hits=[]
    lookup=defaultdict(list)
    for w in fit:
        sizes=tuple(map(len,w.codes))
        for i,k in enumerate(w.codes):
            if len(k)>=3:lookup[i,k,sizes].append(w)
    seen=Counter()
    for x in fit:
        sizes=tuple(map(len,x.codes))
        # d is the group with the extra mark, or -1 if lengths agree.
        for d in range(0 if alternate else -1,4):
            if d>=0 and sizes[d]<3:continue
            size=tuple(q-int(j==d) for j,q in enumerate(sizes))
            for i,k in enumerate(x.codes):
                if len(k)<3 or i==d:continue
                for y in lookup.get((i,k,size),()):
                    if x.scan==y.scan or (d<0 and x.id>=y.id):continue
                    if any(len(x.codes[j])>=3 and x.codes[j]==y.codes[j] for j in range(i)):continue
                    equal=[j for j in range(4) if x.codes[j]==y.codes[j]]
                    if sum(sizes[j]>=3 for j in equal)<required:continue
                    sub=[j for j in range(4) if j not in equal and j!=d]
                    if (len(sub)!=2 if alternate else len(sub)>1):continue
                    retain=sum(size)-len(sub)
                    if retain<(10 if alternate else 11):continue
                    a,b=order(x,y)
                    seen[a.cat+b.cat]+=1
                    shifts=[[k+1 for k,(g,h) in enumerate(zip(x.codes[j],y.codes[j])) if g!=h] for j in sub]
                    if any(len(f)!=1 for f in shifts):continue
                    drops=missing(y.codes[d],x.codes[d]) if d>=0 else ()
                    if d>=0 and not drops:continue
                    double=[j for j in range(3) if j in equal and j+1 in equal and sizes[j]>=3 and x.codes[j]==x.codes[j+1]]
                    hits.append(dict(style=style,**ps(a,b),retain=retain,unchanged=' '.join(str(j+1) for j in equal),
                                    substitution=' '.join(f'{j+1}.{s[0]}' for j,s in zip(sub,shifts)),extra_on=('A' if a is x else 'B') if drops else '',
                                    extra=' '.join(f'{d+1}.{k}' for k in drops),interior=int(any(1<k<sizes[d] for k in drops)) if drops else '',
                                    double=' '.join(str(j+1) for j in double),original=int(0 in double and narrow(x,y)),
                                    same_edges=int(a.edge()==b.edge())))
    assert len({tuple(sorted((r['ink_a'],r['ink_b']))) for r in hits})==len(hits)
    assert sum(r['target'] for r in hits)==1
    print('hits',style,len(hits),flush=True)
    summaries=[]
    for collection,n in base.items():
        v=[r for r in hits if r['collection']==collection]
        summ=dict(style=style,collection=collection,distinct_scan_pairs=n,linked_opportunities=links if collection=='HF' else '',
                  candidates=seen[collection],hits=len(v),linked=sum(r['link']==1 for r in v) if collection=='HF' else '',
                  both=sum(bool(r['substitution'] and r['extra']) for r in v),interior=sum(r['interior']==1 for r in v),
                  common_double=sum(bool(r['double']) for r in v),original=sum(r['original'] for r in v),same_edges=sum(r['same_edges'] for r in v))
        summaries.append(summ)
        print(summ,flush=True)
    return hits,summaries
def main():
    ws=list(windows(c.pages()))
    hits=[];totals=[]
    for style in ('tips','strict','rival'):
        for w in ws:w.assign(style)
        if style=='tips':replicate(ws)
        hh,tt=broad(ws,style)
        hits+=hh;totals+=tt
        put('hits',hits);put('totals',totals)
    used={r[k] for r in hits+list(c.rows(D/'repeats.tsv')) for k in ['ink_a','ink_b']}
    subset=[w for w in ws if w.id in used or str(w.id) in used]
    assert len(subset)==len(set(map(int,used)))
    put('evidence',[w.evidence() for w in subset])
    sources=[r for k,r in photos.items() if k in {w.scan for w in subset}]
    assert all((D/r['file']).is_file() for r in sources)
    put('sources',sources)
if __name__=='__main__':main()
