"""Exploratory comparison after release, run from anywhere with Python 3."""
from collections import defaultdict, Counter
from pathlib import Path
from dataclasses import dataclass
import sys
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
from corpus import load, ok, bbox, slug, read, table, sha, raw, A

@dataclass
class Run:
    row: object
    j: int
    k: int
    value: tuple
    clean: bool

    def place(self):
        a = self.row.at(self.j, self.k)
        return f"{a['row']}/{a['group']}/{a['first']}.{a['part']}-{a['last']}.{a['lastpart']}@{a['box']}"

def blocks(rows, mode):
    block = []
    for r in rows:
        if r.k != 'line':
            continue
        x,y,X,Y = bbox(r.m)
        if block and (r.s != prev.s or r.star or y > bottom+120 or
                      Y < bottom-100 or x >= right or X <= left):
            yield block
            block = []
        prev, left, right, bottom = r,x,X,Y
        for j,k in r.groups:
            val = (r.base if mode == 'base' else r.strict)[j:k]
            clean = ok(r,j,k) and (mode != 'spacing' or (j,k) in r.trial)
            if mode == 'wild':
                val = tuple(c if not m[4] else '?' for c,m in zip(val,r.m[j:k]))
            block.append(Run(r,j,k,val,clean))
    if block:
        yield block

def keys(pair, mode):
    # The wildcard covers at most one position in the two-run repeat.
    if mode != 'wild':
        yield pair
        return
    for i,run in enumerate(pair):
        for j in range(len(run)):
            yield pair[:i] + (run[:j]+('*',)+run[j+1:],) + pair[i+1:]

def episodes(block, mode, n):
    vals = tuple(t.value for t in block)
    seen = defaultdict(list)
    for j in range(1,len(vals)-n-1):
        right = vals[j:j+n]
        if mode!='wild' and not all(t.clean for t in block[j:j+n]):
            continue
        if sum(v.count('?') for v in right)>1:
            continue
        ks = list(keys(right,mode))
        starts = sorted({i for k in ks for i in seen[k] if 8<=j-i<=80},reverse=True)
        for k in ks:
            seen[k].append(j)
        for i in starts:
            # Distinct candidate ordinals. Medicine, day and after all differ.
            # No test of the second reference or action here, only readability.
            if not all(block[k].clean for k in (i-1,j-1,i+n,j+n,j+n+1)):
                continue
            left = vals[i:i+n]
            if len(set(left+vals[i-1:i]+vals[j-1:j]+vals[i+n:i+n+1])) != n+3:
                continue
            if len(set(right+vals[i-1:i]+vals[j-1:j]+vals[i+n:i+n+1])) != n+3:
                continue
            if sum(v.count('?') for v in left+right)>1:
                continue
            yield i,j
            break

def run(rows, mode, n):
    result = []
    prior = defaultdict(list)
    baseline = defaultdict(list)
    counts = Counter()
    for block in blocks(rows,mode):
        r = block[0].row
        s = r.s
        vals = tuple(t.value for t in block)
        counts[r.d] += len(block)
        for i,j in episodes(block,mode,n):
            key = tuple(vals[i:i+n])
            other = tuple(vals[j:j+n])
            if '?' in sum(key,()):
                key = other
            ordinal = vals[i-1],vals[j-1]
            med = vals[i+n]
            b,a = vals[j+n:j+n+2]
            before = [p for p in prior[key] if p[0]!=s]
            same = [p for p in before if p[1]==b]
            base = [p for p in baseline[key] if p[0]!=s]
            after = [p for p in base if p[1]==b]
            valid = b not in vals[i:i+n]+ordinal+(med,) and b not in other
            place = lambda u,v: ' '.join(t.place() for t in block[u:v])
            def hit(source,idx):
                return int(source[-1][idx]==(a if idx==2 else b)) if source else ''
            result.append(dict(
                mode=mode, width=n, domain=r.d, scan=s, folio=index[s]['yale_label'],
                delta=j-i, first=place(i-1,i+n+1), second=place(j-1,j+n+2),
                core='/'.join(map(slug,key)), left='/'.join(map(slug,vals[i:i+n])),
                right='/'.join(map(slug,other)), change=int(vals[i:i+n]!=vals[j:j+n]),
                ordinal1=slug(ordinal[0]), ordinal2=slug(ordinal[1]), medicine=slug(med),
                reference=slug(b), action=slug(a), distinct=int(valid),
                prior_scan=before[-1][0] if before else '', reference_hit=hit(before,1),
                simple_reference_hit=hit(base,1) if before else '',
                any_reference=int(bool(same)) if before else '',
                same_ordinals=int(any(p[3]==ordinal for p in before)) if before else '',
                complete=int(any(p[3]==ordinal and p[4]==med for p in same)) if same else '',
                action_train=same[-1][0] if same else '', action_hit=hit(same,2),
                simple_action_hit=hit(after,2) if after and same else '',
                core_action_hit=hit(before,2)))
            if valid:
                prior[key].append((s,b,a,ordinal,med))
        for i in range(len(block)-n-1):
            if all(t.clean for t in block[i:i+n+2]):
                baseline[tuple(vals[i:i+n])].append((s,vals[i+n],vals[i+n+1]))
    for d in ['ALL']+sorted(counts):
        part = [p for p in result if p['domain']==d or d=='ALL']
        stats = dict(mode=mode,width=n,domain=d,runs=counts[d] if d!='ALL' else sum(counts.values()),
                     events=len(part),distinct=sum(p['distinct'] for p in part),
                     changed=sum(p['change'] for p in part))
        for col in ['reference_hit','simple_reference_hit','any_reference','same_ordinals',
                    'complete','action_hit','simple_action_hit','core_action_hit']:
            scored = [p[col] for p in part if p[col]!='']
            stats[col] = f'{sum(scored)}/{len(scored)}'
        summary.append(stats)
    return result

def returns(rows):
    # Post hoc check of the repeated outer run on f75r/f80v.
    ref = tuple('G1 G87 G3 G57 G8 G9'.split())
    counts = defaultdict(Counter)
    examples = []
    for block in blocks(rows,'strict'):
        for u,v,w in zip(block,block[1:],block[2:]):
            if not (u.clean and v.clean and w.clean) or u.value==v.value:
                continue
            for d in ('ALL',u.row.d):
                counts[d]['triples'] += 1
                counts[d]['returns'] += int(u.value==w.value)
                counts[d]['starts_ref'] += int(u.value==ref)
                counts[d]['returns_ref'] += int(u.value==w.value==ref)
            if u.value==w.value==ref:
                examples.append(dict(scan=u.row.s,domain=u.row.d,first=u.place(),
                                     middle=v.place(),last=w.place(),intervening=slug(v.value)))
    table(HERE/'returns.tsv',examples)
    table(HERE/'return-counts.tsv',[dict(domain=d,**counts[d]) for d in sorted(counts)])

if __name__=='__main__':
    rows = sorted(load(True), key=lambda r:r.s)
    index = {int(row['order']):row for row in read(A.parent/'index.csv',',')}
    print('readings.js',sha(raw))
    summary = []
    full = []
    for mode,n in [('strict',2),('base',2),('spacing',2),('wild',2),('strict',1)]:
        events = run(rows,mode,n)
        if n==2 and mode in ('strict','wild'):
            full.extend(events)
    table(HERE/'events.tsv',full)
    table(HERE/'summary.tsv',summary)
    returns(rows)
