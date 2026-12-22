"""Reproduce the two Macer prescription tests from the shared book export."""
import csv, json
from collections import Counter, defaultdict
from dataclasses import dataclass
from itertools import groupby
from pathlib import Path
from statistics import median

HERE=Path(__file__).resolve().parent
A=HERE.parent.parent
ROOT=A.parent
TABLE=A/'dictionary/10-review/visual/symbols/current'
TARGET=(7,43,50)
def table(path):
    with path.open() as f:
        yield from csv.DictReader(f,delimiter='\t')
def save(name,rows):
    with (HERE/name).open('w') as f:
        w=csv.writer(f,delimiter='\t',lineterminator='\n')
        w.writerows(rows)

herbs=sorted({int(r['scan']) for r in table(A/'herbal-index/voynich.tsv') if r['id'].startswith('H') and int(r['scan'])<=120})
other=[n for n in herbs if n not in TARGET]
source=(A/'reading-book/readings.js').read_text()
book=json.loads(source.removeprefix('const manuscript=').strip().rstrip(';'))
del source
whole={int(r['ink']):r for r in table(TABLE/'locations.tsv') if r['code']=='G13'}
@dataclass(frozen=True)
class Mark:
    i:int
    line:int
    run:int
    word:int
    trial:int
    ink:int
    code:str
    variant:str
    part:int
    tentative:int
    box:list
    aliases:list
    def tag(self):
        return str(self.ink)+(('.'+str(self.part)) if self.part else '')
def positions(pg):
    marks=[]
    run=trial=0
    for line,kind,words in pg['lines']:
        for word,segment,before,after,join,items in words:
            for ink,code,var,part,tentative,box,*al in items:
                i=len(marks)
                marks.append(Mark(i,line,run,word,trial,ink,code,var,part,tentative,box,al[0] if al else []))
                if pg['evidence'][i][0] in ('space','stop'):
                    trial+=1
            run+=1
    assert len(marks)==len(pg['evidence'])
    return marks
pgs={p['scan']:p for p in book['pages']}
pages={n:positions(p) for n,p in pgs.items()}
def source_row(n):
    p=pgs[n]
    return [n,p['label'],'../../../'+p['source'],p['yale']]
source_titles=['scan','folio','local','yale']
def brief(ms):
    return ' '.join((m.variant or m.code)+('~' if m.tentative else '') for m in ms)
def span(ms):
    return ' '.join(m.tag() for m in ms)
def serial(ms,mode,tip):
    def group(m):
        return m.code if tip=='pool' or (m.code=='G3' and tip=='pool3') else (m.variant or m.code)
    if mode=='parts': return tuple(map(group,ms))
    out=[]
    for ink,seq in groupby(ms,key=lambda m:m.ink):
        seq=list(seq)
        if ink in whole:
            num=int(whole[ink]['slants'])
            if len(seq)==2+num:
                assert [m.code for m in seq]==['G57']+['G8']*num+['G9']
                out.append('G13.'+str(num)+(':'+group(seq[-1]) if group(seq[-1])!='G9' else ''))
                continue
        out.extend(map(group,seq))
    return tuple(out)
def tokens(ms,kind,mode,tip):
    if kind=='four': return [(serial(ms[i:i+4],mode,tip),ms[i:i+4]) for i in range(len(ms)-3)]
    return [(serial(g,mode,tip),g) for _,s in groupby(ms,key=lambda m:getattr(m,kind)) for g in [list(s)]]
def eligible(it):
    return '?' not in it[0] and not any(m.tentative for m in it[1])
def ix(it,kind,end=False):
    return getattr(it[1][-1 if end else 0],'run' if kind=='four' else kind)
def pairs(ts,kind,lo,hi):
    for i,a in enumerate(ts):
        if not eligible(a):continue
        for j in range(i+1,len(ts)):
            b=ts[j]
            gap=ix(b,kind)-ix(a,kind,True)
            if gap>hi:break
            if gap<lo or not eligible(b):continue
            yield i,j
def reversals(ts,kind):
    previous=defaultdict(list)
    for k,l in pairs(ts,kind,2,5):
        b,a=ts[k][0],ts[l][0]
        if a==b:continue
        for i,j in previous[a,b]:
            if 2<=ix(ts[k],kind)-ix(ts[j],kind,True)<=21:
                def middle(i,j):
                    return {x[0] for x in ts[i+1:j] if eligible(x) and x[0] not in (a,b)
                        and x[1][0].i>ts[i][1][-1].i and x[1][-1].i<ts[j][1][0].i}
                cues=middle(i,j)&middle(k,l)
                yield (i,j,k,l),cues
        previous[b,a].append((k,l))
def spells(ts,kind):
    singles,doubles=defaultdict(list),defaultdict(list)
    prior=defaultdict(list)
    for i,j in pairs(ts,kind,1,32):
        a,b=ts[i][0],ts[j][0]
        if a==b and ix(ts[j],kind)-ix(ts[i],kind,True)<=8:prior[j].append(i)
        elif a!=b:
            singles[a,b].append((i,j))
            for h in prior[i]:
                if ix(ts[j],kind)-ix(ts[h],kind,True)<=32:
                    doubles[a,b].append((h,i,j))
    return singles,doubles
def record(t,indices):
    return ' / '.join(span(t[i][1]) for i in indices)
def name(pair):
    return ' / '.join(' '.join(t) for t in pair)

def count_series(ms):
    # Maximal runs end at divisions of the original index. A repeated G8 inside G13 is still a free slant.
    ev=[]
    for _,s in groupby(ms,key=lambda x:x.run):
        run=list(s)
        for _,xs in groupby(run,key=lambda x:x.code):
            xs=list(xs)
            if xs[0].code=='?' or any(m.tentative for m in xs): continue
            if len(xs)>1 or xs[0].code in ('G296','G8'):
                ev.append((xs[0].code,len(xs),xs))
        for _,xs in groupby(run,key=lambda x:x.ink):
            xs=list(xs)
            if xs[0].ink in whole and not any(m.tentative for m in xs):
                n=int(whole[xs[0].ink]['slants'])
                assert n==len(xs)-2
                ev.extend([('G13+1',n+1,xs),('G13+2',n+2,xs)])
        for i,m in enumerate(run):
            if m.code in ('G2','G5'):
                j=i+1
                while j<len(run) and run[j].code=='G296':j+=1
                if not any(x.tentative for x in run[i:j]):
                    ev.append((m.code+'+cups',j-i+1,run[i:j]))
    return sorted(ev,key=lambda e:e[2][0].i)
def ordered(events):
    # Adjacency refers to the count family. No skipped event of the same family.
    def near(a,b,d):return b[2][0].run-a[2][0].run<=d
    return (sum(a[1]==3 and b[1]==4 and near(a,b,32) for a,b in zip(events,events[1:])),
            sum(a[1]==4 and b[1]==3 and near(a,b,32) for a,b in zip(events,events[1:])),
            sum(a[1]==b[1]==3 and c[1]==4 and near(a,b,8) and near(a,c,32)
                for a,b,c in zip(events,events[1:],events[2:])))
def count_all():
    loc=[source_titles+['line','run','trial','ink','part','aliases','code','variant','tentative','box','G13_slants','return','contact']]
    counts=[source_titles+['early_herbal','runs','family','1','2','3','4','5','7','12','30','max','3_4','4_3','3_3_4']]
    spots=[source_titles+['family','count','ink','run','codes','box']]
    all_events={}
    for n,ms in pages.items():
        if not ms:continue
        events=all_events[n]=count_series(ms)
        if n in TARGET:
            for m in ms:
                r=whole.get(m.ink,{})
                loc.append(source_row(n)+[m.line,m.word,m.trial+1,m.ink,m.part,' '.join(map(str,m.aliases)),m.code,
                    m.variant,m.tentative,' '.join(map(str,m.box)),r.get('slants',''),r.get('return_variant',''),r.get('contact','')])
        lookup=defaultdict(list)
        for f,v,g in events:
            lookup[f].append((f,v,g))
            if n in TARGET:
                spots.append(source_row(n)+[f,v,span(g),g[0].word,brief(g),' / '.join(' '.join(map(str,m.box)) for m in g)])
        for f in sorted(set(lookup)|{'G296','G8','G13+1','G13+2','G2+cups','G5+cups'}):
            C=Counter(x[1] for x in lookup[f])
            counts.append(source_row(n)+[int(n in herbs),ms[-1].run+1,f]+[C[k] for k in (1,2,3,4,5,7,12,30)]+
                          [max(C,default=0),*ordered(lookup[f])])
    save('positions.tsv',loc)
    save('counts.tsv',counts)
    save('events.tsv',spots)
    return all_events
def screen(events):
    rows=[['division','G13','tips','f3r_reversals','f3r_with_cue','f22r_reversals','f22r_with_cue',
           'same_reversal','split_opposite_pairs','controls_with_reversal','controls_with_cue',
           'shared_ordered_pairs','plantain_repeated_first','controls_repeated_first','controls_at_least_target','n_controls']]
    matches=[['division','G13','tips','terms','f3r_first','f22r_first','f25v_first','controls_repeated_first','controls_total']]
    examples=[['division','G13','tips','scan','terms','cues','ink','amounts_in_position']]
    for kind in ('run','trial','four'):
      for mode in ('parts','whole') if kind!='four' else ('parts',):
       for tip in ('separate','pool3','pool'):
        opts=[kind,mode,tip]
        shared=None
        records={}
        pairs_small=[]
        revlist=[]
        counts=[]
        for n in (*TARGET,*other):
            t=tokens(pages[n],*opts)
            rev=list(reversals(t,kind))
            revlist.append((len(rev),sum(bool(cues) for _,cues in rev)))
            single,double=spells(t,kind)
            if n in TARGET[:2]:
                shared=set(single) if shared is None else shared & single.keys()
                records[n]=(t,single,rev)
                pairs_small.append({(t[i][0],t[j][0]) for i,j in pairs(t,kind,2,5) if t[i][0]!=t[j][0]})
                for ids,cues in rev:
                    def preceding(i,v):
                        return {f for f,k,g in events[n] if k==v and 1<=ix(t[i],kind)-getattr(g[-1],'trial' if kind=='trial' else 'run')<=3}
                    am=preceding(ids[0],3)&preceding(ids[2],4)
                    examples.append(opts+[n,name([t[ids[0]][0],t[ids[1]][0]]),name(sorted(cues)),record(t,ids),' '.join(sorted(am))])
            else:
                counts.append(shared.intersection(double))
                if n==50:records[n]=(t,double,rev)
        def revkeys(n):
            t,_,rv=records[n]
            return {(t[i][0],t[j][0]) for (i,j,k,l),cue in rv}
        rv=revkeys(7)&revkeys(43)
        split=pairs_small[0]&{(b,a) for a,b in pairs_small[1]}
        rows.append(opts+[*revlist[0],*revlist[1],len(rv),len(split),sum(x>0 for x,y in revlist[3:]),sum(y>0 for x,y in revlist[3:]),
                          len(shared),len(counts[0]),sum(bool(s) for s in counts[1:]),sum(len(s)>=len(counts[0]) for s in counts[1:]),len(other)])
        for pair in sorted(counts[0]):
            matches.append(opts+[name(pair)]+[record(records[n][0],records[n][1][pair][0]) for n in TARGET]+[sum(pair in s for s in counts[1:]),len(other)])
    save('outcomes.tsv',rows)
    save('shared.tsv',matches)
    save('reversals.tsv',examples)
if __name__=='__main__':
    screen(count_all())
