"""Count how often one-step and four-step crossing forecasts differ, by leaf."""
from collections import Counter, defaultdict
from csv import DictReader, writer
from pathlib import Path
import gzip
import sys
HERE = Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parents[2]))
from evidence.link19.base import leaf


def score(pick,answer):
    return 0.5 if pick=='=' else int(pick==answer)


stats = defaultdict(Counter)
with gzip.open(HERE/'division.tsv.gz','rt') as f:
    for t in DictReader(f,delimiter='\t'):
        split = 'reserve' if t['band']=='0' else 'development'
        l = leaf(int(t['scan']))
        for ref in ['book','px','agree']:
            if ref=='agree' and t['book']!=t['px']:
                continue
            actual = t['book'] if ref=='agree' else t[ref]
            if actual=='=':
                continue
            short = score(t['side1'],actual)
            long = score(t['side4'],actual)
            z = stats[split,ref,l]
            z['n']+=1
            z['one']+=short
            z['four']+=long
            z['win1']+=max(0,short-long)
            z['win4']+=max(0,long-short)
            z['delta']+=short-long

with (HERE/'division-leaves.tsv').open('w') as f:
    out = writer(f,delimiter='\t',lineterminator='\n')
    fields = ['n','one','four','win1','win4','delta']
    out.writerow(['set','ref','leaf',*fields])
    for key,z in sorted(stats.items()):
        out.writerow([*key,*[z[h] for h in fields]])
for split,ref in sorted(set(k[:2] for k in stats)):
    subset = [z for (s,r,l),z in stats.items() if s==split and r==ref]
    print(split,ref,len(subset),*[sum(z['delta']*sign>0 for z in subset) for sign in [1,-1]],
          *[sum(z[h] for z in subset) for h in fields])

# These bands describe location only. Held-out leaves remain in the reserve set.
from evidence.model import BANDS
with (HERE/'division-bands.tsv').open('w') as f:
    out = writer(f,delimiter='\t',lineterminator='\n')
    out.writerow(['set','ref','scanStart','scanEnd','leaves','oneWins','fourWins','tied',*fields])
    for split,ref in sorted(set(k[:2] for k in stats)):
        for start,end in BANDS:
            subset = [z for (s,r,l),z in stats.items() if s==split and r==ref and start<=l<=end]
            wins = sum(z['delta']>0 for z in subset)
            losses = sum(z['delta']<0 for z in subset)
            out.writerow([split,ref,start,end,len(subset),wins,losses,len(subset)-wins-losses,
                          *[sum(z[h] for z in subset) for h in fields]])
