"""Recount split and test whole groups without using any interval as a test anchor."""
import csv
import json
from itertools import groupby, pairwise, product
from pathlib import Path
from statistics import mean
from collections import Counter, defaultdict, namedtuple

HERE = Path(__file__).resolve().parent
RESERVE = {37,38,39,40,73,74,75,76,101,102,103,104,119,120,131,132,
           145,146,147,148,167,168,175,176,191,192,199,200}
SKIP = {128,129,130,132,156,164,165,171,179,181}
Location = namedtuple('Location','ink base tips left right mark')

def dump(name, records):
    with (HERE/name).open('w') as f:
        out = csv.DictWriter(f, fieldnames=records[0], delimiter='\t', lineterminator='\n')
        out.writeheader()
        out.writerows(records)

def pages():
    return json.loads((HERE.parents[1]/'readings.js').read_text().split('=',1)[1].strip().rstrip(';'))['pages']

def lines():
    for page in pages():
        scan = page['scan']
        if scan in SKIP:
            continue
        marks = iter(page['divisions'])
        for row,kind,runs in page['lines']:
            flags = [next(marks) for run in runs]
            if kind!='line' or 'inside' in flags:
                continue
            for _,frag in groupby(zip(runs,flags),key=lambda x:x[0][1]):
                positions = []
                for run,flag in frag:
                    for ink,group in groupby(run[5],key=lambda x:x[0]):
                        signs = list(group)
                        good = all(m[1]!='?' and not m[4] for m in signs)
                        positions.append(Location(ink,tuple(m[1] for m in signs) if good else (),
                            tuple(m[2] or m[1] for m in signs) if good else (),
                            min(m[5][0] for m in signs),max(m[5][2] for m in signs),''))
                    positions[-1] = positions[-1]._replace(mark=flag)
                assert len(set(m.ink for m in positions))==len(positions)
                gaps = [b.left-a.right for a,b in pairwise(positions)]
                wide = [i+1 for i,d in enumerate(gaps) if d>=20 or d< -25]
                spans = [(i,j) for i,j in pairwise(wide) if 20<=gaps[i-1]<=150 and 20<=gaps[j-1]<=150]
                yield scan,row,positions,gaps,spans
        assert next(marks,None) is None

def fit(data):
    whole,variants,anywhere = Counter(),Counter(),Counter()
    narrow,broad = Counter(),Counter()
    for scan,row,loc,gaps,spans in data:
        if scan in RESERVE:
            continue
        seq = tuple(m.base for m in loc)
        for i,j in spans:
            if all(seq[i:j]):
                whole[seq[i:j]] += 1
                variants[tuple(m.tips for m in loc[i:j])] += 1
        for n in range(3,7):
            for i in range(len(seq)-n+1):
                if all(seq[i:i+n]):
                    anywhere[seq[i:i+n]] += 1
        for i,d in enumerate(gaps,1):
            if seq[i-1] and seq[i] and (-25<=d<=6 or 20<=d<=150):
                (broad if d>=20 else narrow)[seq[i-1][-1],seq[i][0]] += 1
    base = broad.total()/(broad.total()+narrow.total())
    def weight(a,b):
        k = a[-1],b[0]
        return (broad[k]+5*base)/(broad[k]+narrow[k]+5)
    return whole,variants,anywhere,weight

def credit(opts,target):
    best = max(opts.values())
    return float(opts.get(target)==best)/sum(value==best for value in opts.values())

def recount(data,counts,weight,variant):
    filename = 'split-variants.tsv' if variant else 'split-sites.tsv'
    with (HERE.parent/filename).open() as f:
        published = {int(r['ink']):r for r in csv.DictReader(f,delimiter='\t')}
    tr = defaultdict(list)
    for scan,row,loc,gaps,spans in data:
        if scan not in RESERVE:
            continue
        for (x,y),(j,z) in pairwise(spans):
            if j!=y:
                continue
            group = loc[x:z]
            seq = tuple(m.tips if variant else m.base for m in group)
            if not all(seq) or min(y-x,z-y)<2 or z-x<5:
                continue
            target = y-x
            freq = {i:counts[seq[:i]]*counts[seq[i:]] for i in range(2,len(seq)-1)}
            pair = {i:weight(group[i-1].base,group[i].base) for i in freq}
            known = {i:f for i,f in freq.items() if f}
            point = (scan,row,loc[x].ink,loc[y-1].ink,loc[z-1].ink)
            def record(name,opts):
                tr[name].append((*point,credit(opts,target),credit({i:pair[i] for i in opts},target),
                                target in known, loc[y].ink))
            record('all_positions',freq)
            # Retrospective restriction to candidates sharing the target's two locations.
            matched_pair = {i:f for i,f in freq.items() if seq[i-1:i+1]==seq[target-1:target+1]}
            if len(matched_pair)>=2:
                record('same_pair',matched_pair)
                seen = {i:f for i,f in matched_pair.items() if f}
                if len(seen)>=2 and target in seen:
                    record('same_pair_known',seen)
            if len(known)<2:
                continue
            record('two_known_all_positions',freq)
            record('two_known_dictionary_only',known)
            if target not in known:
                continue
            record('published',known)
            r = published.pop(point[3])
            assert tuple(int(r[k]) for k in ('scan','row','first','ink','last'))==point
            assert list(map(int,r['positions'].split(',')))==list(known) and int(r['target'])==target
            assert tr['published'][-1][5:7]==(float(r['product']),float(r['pair']))
    assert not published
    out=[]
    for name,rows in tr.items():
        cols = list(zip(*rows))
        freq,pair = cols[5:7]
        sites = set()
        overlap = 0
        for s,n,a,b,c,_,_,_,next_ink in rows:
            if (s,n,a) in sites:
                overlap+=1
            sites.add((s,n,next_ink))
        out.append(dict(variants=int(variant),sample=name,n=len(rows),scans=len(set(cols[0])),
                        known=sum(cols[7]),product=round(sum(freq),4),pair=round(sum(pair),4),
                        product_better=sum(x>y for x,y in zip(freq,pair)),
                        pair_better=sum(x<y for x,y in zip(freq,pair)),shared_halves=overlap))
    return out

def matched(data,whole,anywhere):
    records=defaultdict(list)
    for scan,row,loc,gaps,spans in data:
        if scan not in RESERVE:
            continue
        seq = tuple(m.base for m in loc)
        for i in range(6,len(seq)-5):
            if not all(seq[i-6:i+6]):
                continue
            d = gaps[i-1]
            def score(c):
                return (1+sum(c[seq[i-n:i]] for n in range(3,7)))*(1+sum(c[seq[i:i+n]] for n in range(3,7)))
            f,g=score(whole),score(anywhere)
            scores=(f,g,f/g)
            for n in (1,2):
                k=seq[i-n:i+n]
                if -25<=d<=6 or 20<=d<=150:
                    records['decisive',2*n,scan,k].append((d>=20,scores))
                if 7<=d<=19:
                    records['doubtful',2*n,scan,k].append((d>=13,scores))
                    if loc[i-1].mark=='possible':
                        records['possible_doubtful',2*n,scan,k].append((d>=13,scores))
    strata=defaultdict(list)
    for (sample,n,scan,k),rows in records.items():
        pos=[r for y,r in rows if y]
        neg=[r for y,r in rows if not y]
        if pos and neg:
            for j,name in enumerate(('whole','anywhere','relative')):
                auc=mean((p[j]>q[j])+.5*(p[j]==q[j]) for p,q in product(pos,neg))
                strata[sample,n,scan,name].append((auc,len(pos),len(neg)))
    out=defaultdict(list)
    details=[]
    for (sample,n,scan,name),values in strata.items():
        a,b,c=zip(*values)
        out[sample,n,name].append((mean(a),len(a),sum(b),sum(c)))
        details.append(dict(sample=sample,matched=n,model=name,scan=scan,strata=len(a),positive=sum(b),
                            negative=sum(c),auc=round(mean(a),5)))
    dump('by-scan.tsv',details)
    summary=[]
    for (sample,n,name),values in out.items():
        scores,count,pos,neg=zip(*values)
        summary.append(dict(sample=sample,matched=n,model=name,scans=len(scores),strata=sum(count),
                            positive=sum(pos),negative=sum(neg),above=sum(v>.5 for v in scores),
                            below=sum(v<.5 for v in scores),auc=round(mean(scores),5)))
    return summary

if __name__=='__main__':
    data = list(lines())
    whole,variants,anywhere,weight=fit(data)
    dump('recount.tsv',recount(data,whole,weight,False)+recount(data,variants,weight,True))
    dump('matched.tsv',matched(data,whole,anywhere))
