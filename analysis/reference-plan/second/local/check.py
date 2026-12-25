"""D54 and D55. What association can we claim for the two f43v runs alone?"""
import csv
import json
import subprocess
from collections import defaultdict, Counter
from itertools import groupby
from math import comb
from pathlib import Path

HERE=Path(__file__).resolve().parent
A=HERE.parents[2]
CUR=A/'dictionary/10-review/visual/symbols/current'
SCANS=range(4,114)

def read(path, sep='\t'):
    with open(path) as f:
        yield from csv.DictReader(f, delimiter=sep)

def save(name, cols, rows):
    with (HERE/name).open('w',newline='') as f:
        out=csv.writer(f, delimiter='\t',lineterminator='\n')
        out.writerow(cols.split())
        out.writerows(rows)

def current(name):
    for r in read(CUR/name):
        if int(r['scan']) in SCANS:
            yield r

# Same population as review/check.py. Never skip over an unassigned run.
words={int(r['word']):r for r in current('words.tsv')}
positions=iter(current('locations.tsv'))
held={int(r['ink']) for r in current('held.tsv')}
outside={int(r['ink']) for r in read(A/'parallel/outside.csv',',')}
codes={r['code'] for r in read(CUR/'key.tsv')}
runs=defaultdict(list)
with subprocess.Popen(['node', A/'parallel/inventory.cjs',*map(str,SCANS)],stdout=subprocess.PIPE) as p:
    for s in p.stdout:
        m=json.loads(s)
        row=next(positions)
        w=m['word']
        assert (int(row['ink']),row['code'],row['variant'],int(row['word']),row['status'])==(
            m['id'],m['code'] or '',m['variant'] or '',w,m['status'])
        assert not outside.intersection([m['id'],*m['aliases']])
        if words[w]['status']=='comparable':
            assert m['code'] in codes and not (m['feature'] or m['tentative'] or m['id'] in held)
        runs[w].append(m)
    assert p.wait()==0 and next(positions,None) is None

def loc(w):
    m=runs[w][0]
    return (m['scan'],words[w]['segment'],m['line'])
def ready(w):
    return words[w]['status']=='comparable' and all(m['line'] is not None and m['line']==loc(w)[2] for m in runs[w])
def firm(w):
    return not any(words[w][key].startswith('possible') for key in ('before','after'))
def first(w):
    return runs[w][0]['id']
def details(w):
    return ' '.join(f"{m['id']}:{m['part'] or '-'}:{m['variant'] or '-'}" for m in runs[w])

seq={w:tuple(m['code'] for m in runs[w]) for w in runs if ready(w)}
assert len(seq)==9141
left,right,joined=map(seq.get,(8601606,8601607,4600204))
assert left[:-1]+right==joined and left[-1:]==right[-1:]==('G75',)
labels={'first':left,'second':right,'joined':joined,'first_without_curl':left[:-1],'retained_in_one':left+right}
def aliases(w):
    return ' '.join(f"{m['id']}={a}" for m in runs[w] for a in m['aliases'])

def named(w,name):
    if name=='same_opening': return seq[w][:3]==left[:3]
    return seq[w]==labels[name]
allnames=[*labels,'same_opening']
hits=[]
for w in seq:
    for name in allnames:
        if named(w,name):
            hits.append([name,w,words[w]['folio'],*loc(w),first(w),runs[w][-1]['id'],int(firm(w)),words[w]['before'],words[w]['after'],words[w]['box'],details(w),aliases(w)])
save('occurrences.tsv','form book_run folio scan segment line first last firm before after box ink_part_variant aliases',hits)
totals=[]
for strict in [False, True]:
    eligible=[w for w in seq if not strict or firm(w)]
    for name in allnames:
        match=[w for w in eligible if named(w,name)]
        totals.append([int(strict),len(eligible),name,len(match),len(set(loc(w)[0] for w in match))])
save('counts.tsv','firm_only runs form n scans',totals)

pairs=[]
for _,group in groupby(runs,key=loc):
    row=list(group)
    pairs.extend((a,b) for a,b in zip(row,row[1:]) if a in seq and b in seq)

# Conditional independence of left and right roles within each stratum.
# Reassign the observed right roles without replacement within the stratum.
# If left and right target counts are a,b among n slots, E = ab/n,
# Pr(zero)= choose(n-a,b)/choose(n,b). This is a role benchmark only.
# Overlapping pairs are not independent samples or physical permutations.
test=[('first','second'),('second','first'),('first_without_curl','second'),('same_opening','second')]
scores=[]
strata=[]
matches=[]
for strict in [False,True]:
    valid=[(a,b) for a,b in pairs if not strict or (firm(a) and firm(b))]
    for block in ['scan','scan+edges','scan+lengths','scan+both_end_in_curl']:
        groups=defaultdict(list)
        for a,b in valid:
            key=(loc(a)[0],)
            if block=='scan+edges':
                key+=(words[a]['before']=='start',words[b]['after']=='end')
            if block=='scan+lengths':
                key+=(len(seq[a]),len(seq[b]))
            if block=='scan+both_end_in_curl':
                key+=(seq[a][-1:] == ('G75',), seq[b][-1:]==('G75',))
            groups[key].append((a,b))
        for lhs,rhs in test:
            left_n=right_n=actual=0
            expected=0
            zero=1
            mixed=0
            for key,slots in groups.items():
                n=len(slots)
                i=sum(named(a,lhs) for a,b in slots)
                j=sum(named(b,rhs) for a,b in slots)
                ok=[(a,b) for a,b in slots if named(a,lhs) and named(b,rhs)]
                if i*j:
                    mixed+=1
                    strata.append([int(strict),block,lhs,rhs,' '.join(map(str,key)),n,i,j,len(ok),i*j/n,comb(n-i,j)/comb(n,j)])
                if block=='scan' and not strict:
                    matches.extend([lhs,rhs,first(a),first(b),words[a]['folio'],*loc(a),int(firm(a) and firm(b))] for a,b in ok)
                left_n+=i
                right_n+=j
                actual+=len(ok)
                expected+=i*j/n
                zero*=comb(n-i,j)/comb(n,j)
            scores.append([int(strict),block,lhs,rhs,len(valid),left_n,right_n,mixed,actual,expected,1-zero])
save('matches.tsv','left right first_ink next_ink folio scan segment line firm',matches)
save('independence.tsv','firm_only stratum left right slots left_n right_n both_present_strata observed expected chance_of_one_or_more',scores)
save('contributing.tsv','firm_only stratum left right key slots left_n right_n observed expected chance_zero',strata)

# Is the reported preceding-row echo an isolated event? Compare all openers
# in earlier rows on a scan, matching physical row with no assumed placement.
rows=defaultdict(list)
for w in seq:
    scan,_,line=loc(w)
    rows[scan,line].append(w)
echo=[]
for w in seq:
    if not named(w,'same_opening'):continue
    scan,_,line=loc(w)
    if not rows[scan,line-1]:continue
    above=[v for v in rows[scan,line-1] if named(v,'same_opening')]
    echo.append([first(w),words[w]['folio'],scan,line,int(named(w,'first')),int(named(w,'joined')),len(above),' '.join(str(first(v)) for v in above)])
save('above.tsv','ink folio scan line first joined count_above ink_above',echo)
print(len(echo),sum(bool(r[6]) for r in echo))

# Compare the location of each observed opener to a draw at random from
# other comparable runs on the same scan. The number drawn equals the size
# of the preceding physical row (or next one for the reverse control).
# Overlapping neighbourhoods preclude treating these draws as independent.
totals=Counter(loc(w)[0] for w in seq)
openers=Counter(loc(w)[0] for w in seq if named(w,'same_opening'))
benchmarks=[]
for which in ('same_opening','first','joined'):
    for delta in (-1,1):
        for close in (False,True):
            n=obs=0
            expect=0.0
            for w in seq:
                if not named(w,which):continue
                scan,_,line=loc(w)
                before=rows[scan,line+delta]
                if not before:continue
                if close:
                    # Post hoc sensitivity to direct horizontal overlap
                    # of both full run boxes, not nearest-neighbour identities.
                    def overlaps(v):
                        x,_,X,_=map(int,words[v]['box'].split())
                        y,_,Y,_=map(int,words[w]['box'].split())
                        return x<Y and y<X
                    before=[v for v in before if overlaps(v)]
                n+=1
                obs+=any(named(v,'same_opening') for v in before)
                N=totals[scan]
                K=openers[scan]
                k=len(before)
                expect+=1-comb(N-K,k)/comb(N-1,k)
            benchmarks.append([which,delta,int(close),n,obs,expect])
save('echo.tsv','form row_offset overlap_only eligible observed expected',benchmarks)
