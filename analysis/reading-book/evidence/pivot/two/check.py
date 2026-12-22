"""Numerical audit of the selected ten locations from the published reading book."""
import csv, json
from collections import defaultdict, Counter
from itertools import groupby
from math import comb
from pathlib import Path
from statistics import median

OUT=Path(__file__).resolve().parent
BOOK=OUT.parents[2]
ROOT=BOOK.parents[1]
SKIP={128,129,130,132,156,164,165,171,179,181}
SIG=('G3','G2','G296','G64','G75','G1','G87','G3','G296','G296')

def read(path):
    with path.open() as f:
        yield from csv.DictReader(f, delimiter='\t')

def save(name, data):
    with (OUT/name).open('w') as f:
        writer=csv.DictWriter(f, fieldnames=data[0], delimiter='\t', lineterminator='\n')
        writer.writeheader()
        writer.writerows(data)

def windows():
    registers={int(t['word']):t['register'] for t in read(ROOT/'analysis/dictionary/10-review/visual/symbols/current/words.tsv')}
    pages=json.loads((BOOK/'readings.js').read_text().split('=',1)[1].rstrip(';\n'))['pages']
    for p in pages:
        s=p['scan']
        if s in SKIP: continue
        div=iter(p['divisions'])
        for n,kind,runs in p['lines']:
            flags=[next(div) for _ in runs]
            if kind!='line' or 'inside' in flags or n in p.get('detachedRows',[]): continue
            for (seg,register),frag in groupby(runs,key=lambda run:(run[1],registers[run[0]])):
                sites=[]
                for ink,it in groupby((m for run in frag for m in run[-1]),key=lambda m:m[0]):
                    ms=list(it)
                    g=tuple(m[1] for m in ms) if all(m[1]!='?' and not m[4] for m in ms) else ()
                    box=[fn(m[5][i] for m in ms) for i,fn in enumerate([min,min,max,max])]
                    sites.append((ink,g,box,','.join(m[2] or '-' for m in ms)))
                for j in range(len(sites)-9):
                    block=sites[j:j+10]
                    if block[4][1]!=('G75',) or block[5][1]!=('G1',): continue
                    if not all(t[1] for t in block): continue
                    ids,groups,boxes,tags=zip(*block)
                    assert len(set(ids))==10
                    match=[gg==(h,) for gg,h in zip(groups,SIG)]
                    gaps=[b[0]-a[2] for a,b in zip(boxes,boxes[1:])]
                    d=gaps[4]
                    other=max(gaps[:4]+gaps[5:])
                    local=(ROOT/p['source']).resolve()
                    assert local.is_file()
                    yield dict(scan=s,register=register,folio=p['label'],row=n,segment=seg,
                               first=ids[0],last=ids[-1],middle=d,max_other=other,widest=int(d>other),
                               wide=int(20<=d<=150),compact=int(other<20),left=int(all(match[:5])),
                               right=int(all(match[5:])),both=int(all(match)),four=int(all(match[3:7])),
                               six=int(all(match[2:8])),eight=int(all(match[1:9])),
                               gaps=' '.join(map(str,gaps)),variants=' '.join(tags),
                               ink=' '.join(map(str,ids)),boxes=' | '.join(' '.join(map(str,b)) for b in boxes),
                               book=str(BOOK/'index.html')+f'#{s}/{ids[4]}/0',local=str(local),yale=p['yale'])
        assert next(div,None) is None

def hyper(n,l,r):
    return {i:comb(l,i)*comb(n-l,r-i) for i in range(max(0,l+r-n),min(l,r)+1)}

def add(a,b):
    d=Counter()
    for i,x in a.items():
        for j,y in b.items(): d[i+j]+=x*y
    return d

def test(data,subset,a,b,extra=()):
    bins=defaultdict(list)
    for t in data: bins[tuple(t[k] for k in ('scan','register',*extra))].append(t)
    observed=0
    expected=0
    dist={0:1}
    varied=0
    for ts in bins.values():
        n=len(ts)
        l=sum(t[a] for t in ts)
        r=sum(t[b] for t in ts)
        observed+=sum(t[a]*t[b] for t in ts)
        expected+=l*r/n
        h=hyper(n,l,r)
        assert sum(h.values())==comb(n,r)
        if len(h)>1: varied+=1
        dist=add(dist,h)
    total=sum(dist.values())
    assert abs(sum(k*v for k,v in dist.items())/total-expected)<1e-8
    tail=sum(v for i,v in dist.items() if i>=observed)/total
    def quantile(p):
        c=0
        for i in sorted(dist):
            c+=dist[i]
            if c/total>=p:return i
    return dict(subset=subset,extra='+'.join(extra),a=a,b=b,n=len(data),A=sum(t[a] for t in data),
                B=sum(t[b] for t in data),AB=observed,expected=round(expected,4),lo=quantile(.025),
                hi=quantile(.975),p_ge=round(tail,8),variable_strata=varied)

def main():
    data=list(windows())
    ref=list(read(OUT.parent/'parallel.tsv'))
    hits=[t for t in data if t['both']]
    assert len(hits)==len(ref)==14
    for t,r in zip(hits,ref):
        for k in ('scan','row','first','last','middle','max_other','local','yale'): assert str(t[k])==r[k],k
    assert len({(t['scan'],t['first']) for t in data})==len(data)
    freq=Counter((t['scan'],i) for t in data for i in t['ink'].split())
    for t in data:
        t['isolated']=int(all(freq[t['scan'],i]==1 for i in t['ink'].split()))
        t['untagged']=int(set(t['variants'].split())=={'-'})
    save('windows.tsv',data)
    results=[]
    for subset in ('all','four','six','eight','compact','wide','isolated','untagged'):
        group=[t for t in data if subset=='all' or t[subset]]
        results.append(test(group,subset,'left','right'))
        if subset in ('all','isolated','untagged'):
            for key in ('row','wide'):
                results.append(test(group,subset,'left','right',(key,)))
        if subset!='wide':
            for key in ('widest','wide'):
                results.append(test(group,subset,'both',key))
    save('tests.tsv',results)
    counts=[]
    for s,ts in groupby(data,key=lambda t:t['scan']):
        ts=list(ts)
        a=[t for t in ts if t['both']]
        b=[t for t in ts if not t['both']]
        counts.append(dict(scan=s,n=len(ts),left=sum(t['left'] for t in ts),right=sum(t['right'] for t in ts),
                           both=len(a),gaps=' '.join(str(t['middle']) for t in a),others=len(b),
                           others_median=median(t['middle'] for t in b) if b else '',
                           others_widest=sum(t['widest'] for t in b),others_wide=sum(t['wide'] for t in b)))
    save('scans.tsv',counts)
    print('Eligible',len(data),'targets',len(hits),'scans',len(counts))
    print('Median',median(t['middle'] for t in hits))
    print('Target variants',Counter(t['variants'] for t in hits))
if __name__=='__main__':main()
