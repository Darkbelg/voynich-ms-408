"""Recount slot16 predictions from edition 15, using exact integer partition masses."""
from collections import Counter
import csv
from fractions import Fraction
from functools import cache
from hashlib import sha256
from itertools import groupby
import json
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
SLOT = HERE.parent
BOOK = SLOT.parents[1]
EDITION15 = "bedd8e317e097f00df8dfe046aa95c1e11b52178ef5792814b53e7e57b46ac78"
TARGETS = "300932e4ea473d0e09647d97c6af5130b4075e31cf6a1c23cd738ba54dacd6b7"
PREDICTIONS = "22aa91274be6ccb2390d34d6ec628f7b0e768d95f002e1eba910050eaa17de68"
# Explicit exclusions. The 131/132 holdout removes the entire shared 121-132 family.
TEST = {15, 18, 55}
SKIP = {15,16,17,18,55,56,156,164,165,171,179,181}
for lo, hi in [(37,40),(73,76),(101,104),(119,132),(145,148),(167,168),
               (175,176),(191,192),(199,200)]:
    SKIP.update(range(lo,hi+1))


def book():
    raw = (BOOK / 'readings.js').read_bytes()
    if sha256(raw).hexdigest() == EDITION15:
        return json.loads(raw.partition(b'=')[2].strip().rstrip(b';'))['pages']
    # Restoration checks each intermediate digest. No scoring code is imported.
    sys.path.insert(0,str(BOOK))
    from evidence.carry.previous import pages
    return pages('edition15')


def load(path,digest):
    assert sha256(path.read_bytes()).hexdigest() == digest,path
    with path.open(newline='') as f:
        return list(csv.DictReader(f,delimiter='\t'))


def segments(p):
    run, mark = 0, 0
    omit = set(p.get('detachedRows',[])) | set(p.get('layout',{}).get('open',[]))
    for n,kind,rr in p['lines']:
        flags = p['divisions'][run:run+len(rr)]
        run += len(rr)
        start = mark
        mark += sum(len(r[5]) for r in rr)
        if kind!='line' or n in omit or 'inside' in flags:
            continue
        for _,batch in groupby(rr,key=lambda r:r[1]):
            marks = [m for r in batch for m in r[5]]
            inks, tags, extents, trial = [], [], [], []
            for ink,group in groupby(marks,key=lambda m:m[0]):
                ms = list(group)
                start += len(ms)
                inks.append(ink)
                valid = all(m[1]!='?' and not m[4] for m in ms)
                tags.append(tuple(m[2] or m[1] for m in ms) if valid else None)
                extents.append((min(m[5][0] for m in ms),max(m[5][2] for m in ms)))
                trial.append(p['evidence'][start-1][0])
            assert len(inks)==len(set(inks))
            if len(inks)>=3:
                gaps = [b[0]-a[1] for a,b in zip(extents,extents[1:])]
                yield n, inks, tuple(tags), gaps, trial
        assert mark == start
    assert (run,mark)==(len(p['divisions']),len(p['evidence']))


def main():
    targets = {int(r['first']):r for r in load(SLOT.parent/'unused16/targets.tsv',TARGETS)}
    totals, positives, words = Counter(), Counter(), Counter()
    held = []
    scans = set()
    fragments = 0
    for p in book():
        s = p['scan']
        if not 3<=s<=206 or (s in SKIP and s not in TEST):
            continue
        for row,inks,z,gaps,marks in segments(p):
            if s in TEST:
                if inks[0] in targets:
                    t = targets.pop(inks[0])
                    assert (s,row,inks)==(int(t['scan']),int(t['row']),list(map(int,t['inks'].split())))
                    held.append((s,row,inks,z,gaps,marks))
                continue
            assert s not in SKIP
            scans.add(s)
            fragments += 1
            prev = None
            for i,g in enumerate(gaps):
                if -25<=g<=150:
                    for length in (2,4):
                        lo = i+1-length//2
                        hi = lo+length
                        if lo<0 or hi>len(z) or None in z[lo:hi]:
                            continue
                        totals[z[lo:hi]] += 1
                        if g>=15:
                            positives[z[lo:hi]] += 1
                if g<15:
                    continue
                if (prev is not None and i-prev<=8 and None not in z[prev:i+2]
                    and min(gaps[prev:i+1])>=-25 and max(gaps[prev:i+1])<=150):
                    words[z[prev+1:i+1]] += 1
                prev = i
    assert not targets
    print(len(scans),'training scans',fragments,'segments',words.total(),'tokens',len(words),'types')
    for size in (2,4):
        print(size,'sites',sum(n for v,n in totals.items() if len(v)==size),'eligible',
              sum(n for v,n in positives.items() if len(v)==size),'positive')
    print(len(held),'test segments',sum(len(t[2]) for t in held),'sites')

    # Multiply every partition of n sites by D**n. A previously unseen single
    # then contributes one unit. Every other k-site word contributes 4*c*D**(k-1).
    D = 4*words.total()
    @cache
    def mass(z):
        if not z:
            return 1
        ans = 0
        for k in range(1,min(8,len(z))+1):
            count = 4*words[z[:k]]
            if k==1 and not count:
                count = 1
            if count:
                ans += count*D**(k-1)*mass(z[k:])
        return ans

    exact = Counter()
    details = []
    out = []
    for s,row,inks,z,gaps,marks in held:
        for i in range(1,len(z)):
            record = dict(scan=s,row=row,segment=inks[0],ink=inks[i-1],following=inks[i],
                          trial=marks[i-1],px=gaps[i-1],pair='',four='',whole='')
            pair = z[i-1:i+1]
            if None not in pair:
                p = Fraction(positives[pair]+1,totals[pair]+2)
                record['pair'] = round(float(p),6)
                if i>=2 and i+2<=len(z) and None not in z[i-2:i+2]:
                    quad = z[i-2:i+2]
                    q = (positives[quad]+10*p)/(totals[quad]+10)
                    record['four'] = round(float(q),6)
                lo,hi = i-1,i+1
                while lo>0 and z[lo-1] is not None:
                    lo -= 1
                while hi<len(z) and z[hi] is not None:
                    hi += 1
                prob = Fraction(mass(z[lo:i])*mass(z[i:hi]),mass(z[lo:hi]))
                assert 0<prob<=1
                record['whole'] = round(float(prob),6)
                reason = ('forced' if prob==1 else 'rounded up' if record['whole']==1 else
                          'rounded down' if record['whole']==0 else 'interior score')
                if reason!='interior score':
                    exact[reason]+=1
                    details.append([s,row,inks[i-1],inks[i],reason,prob.numerator,prob.denominator])
            out.append({k:str(v) for k,v in record.items()})
    saved = load(SLOT/'predicted.tsv',PREDICTIONS)
    assert len(out)==len(saved)==444
    errors = [(i,k,a[k],b[k]) for i,(a,b) in enumerate(zip(saved,out),2) for k in a if a[k]!=b[k]]
    assert not errors, (len(errors),errors[:10])
    assert out==saved
    for s in (*sorted(TEST),0):
        part = [r for r in out if not s or int(r['scan'])==s]
        print(s or 'all',len(part),'matches',*(f'{k}={sum(bool(r[k]) for r in part)}' for k in ('pair','four','whole')))
    print('Whole scores at zero or one:',dict(exact))
    with (HERE/'extremes.tsv').open('w',newline='') as f:
        writer=csv.writer(f,delimiter='\t',lineterminator='\n')
        writer.writerow(['scan','row','ink','following','reason','numerator','denominator'])
        writer.writerows(details)

if __name__=='__main__':
    main()
