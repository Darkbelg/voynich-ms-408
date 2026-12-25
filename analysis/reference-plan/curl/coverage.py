"""Count opportunities only. Do not select, display, or tally any intervening reading."""
from pathlib import Path
from collections import defaultdict
from itertools import groupby
import sys, csv, io, re

D=Path(__file__).resolve().parent
S=D.parent/'structure'
sys.path.insert(0,str(S))
from screen import intervals,read,sha

def blocked():
    old={(int(r['inks'][:3]),int(r['line'])) for r in read(S/'boundary.tsv')}
    # Previously highlighted comparisons on the same pages.
    for scan,rows in {183:[36,37],189:[28,33,35],194:[18,35],195:[46,49],
                      196:[5,27],197:[24,25,27,28,29,30],198:[28],201:[17,25]}.items():
        old.update((scan,i) for i in rows)
    return old

def count(sample):
    omitted=blocked()
    queries=defaultdict(set)
    anchors=defaultdict(set)
    n=0
    for entry in intervals(sample):
        if entry['skip']:continue
        leaf=int(re.match('[0-9]+',entry['folio']).group())
        for line,row in enumerate(entry['lines'],entry['first']):
            if (entry['scan'],line) in omitted:continue
            groups=[]
            for word,parts in groupby(row,key=lambda t:t[3]):
                v=tuple(t[1] for t in parts)
                groups.append(None if None in v else v)
            n+=1
            for i,left in enumerate(groups):
                if not left or len(left)<2:continue
                for j in range(i+1,min(i+4,len(groups))):
                    right=groups[j]
                    if not right or len(right)<2:continue
                    anchors[left,right[:2]].add(leaf)
                    if j==i+1 and len(left)>=3 and left[-1]=='G75':
                        queries[left[:-1],right[:2]].add(leaf)
    usable={k for k,l in queries.items() if any(a!=b for a in l for b in anchors.get(k,()))}
    return [sample,n,len(queries),len(usable),len({k[0] for k in usable}),len({k[1] for k in usable}),
            len(set().union(*(queries[k] for k in usable)))]

def report():
    for r in read(S/'frozen.tsv'):assert sha(S/r['path'])==r['sha256']
    for r in read(S/'audit-inputs.tsv'):assert sha(D.parents[1]/r['path'])==r['sha256']
    result=io.StringIO()
    w=csv.writer(result,delimiter='\t',lineterminator='\n')
    w.writerow('part physical_rows distinct_short_frames cross_leaf_opportunities distinct_left_bases distinct_right_openings leaves_with_short_frame'.split())
    for sample in ['fit','check']:w.writerow(count(sample))
    print(result.getvalue())
    f=D/'coverage.tsv'
    if f.exists():assert f.read_text()==result.getvalue()
    else:f.write_text(result.getvalue())

if __name__=='__main__':report()
