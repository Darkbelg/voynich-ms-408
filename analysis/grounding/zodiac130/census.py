"""Count visual groups in the separate labels and circular lines on Yale 1006203."""
from pathlib import Path
from collections import defaultdict, Counter
import csv, subprocess, json, math
here=Path(__file__).resolve().parent
def kind(s):
    if s in [37,78,142,232]:return 'month'
    if s==79:return 'hole'
    if 171<=s<=175:return 'frame'
    for i,(l,r) in enumerate([(10,19),(27,31),(47,57),(68,72),(80,84),(96,110),(125,133),(158,170),(192,204),(218,224)]):
        if l<=s<=r:return 'label'
    return 'ring'
def panel(s):return 1+(s>=38)+(s>=80)+(s>=143)
raw=defaultdict(list)
for row in subprocess.check_output(['node',str(here.parent/'display.cjs'),'130'],text=True).splitlines():
    m=row.split('\t')
    raw[int(m[1])].append(m)
runs=defaultdict(list)
with open(here.parents[1]/'dictionary/10-review/visual/symbols/words.tsv') as f:
    for r in csv.DictReader(f,delimiter='\t'):
        if r['scan']!='130': continue
        n,s=int(r['word']),int(r['segment'])
        run=raw[n]
        r['tokens']=''.join(m[5] for m in run)
        r['groups']=' '.join(m[4] or m[3] for m in run)
        r['secure']=bool(run) and not any(m[3]=='?' or m[6]=='1' or m[11]=='1' for m in run) and not r['features'] and not r['span']
        r['seg']=s
        r['role']=kind(s)
        r['panel']=panel(s)
        runs[s].append(r)
if __name__=='__main__':
    for s,rs in runs.items():
        if kind(s)!='label':continue
        print(s,' '.join(r['tokens']+('' if r['secure'] else '*') for r in rs),';'.join(r['after'][0] for r in rs),rs[0]['box'],rs[0]['rotation'])
    for k in ['label','ring','month','hole','frame']:
        q=[r for s,rs in runs.items() if kind(s)==k for r in rs]
        print(k,len(q),Counter(r['secure'] for r in q))
    byseq=defaultdict(list)
    for s,rs in runs.items():
        if kind(s)=='label' and all(r['secure'] for r in rs):
            byseq[''.join(r['tokens'] for r in rs)].append(s)
    print('duplicates', {k:v for k,v in byseq.items() if len(v)>1})
    print('missing', sorted(set(range(1,233))-runs.keys()))
