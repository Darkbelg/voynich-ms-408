"""Post hoc specificity challenge for the observed eight-place repeat. No value fitting."""
import csv, re, itertools
from pathlib import Path
with open('rings.csv') as f:
    fit=[r['locus'] for r in csv.DictReader(f) if r['role']=='fit']
def spans(s,join):
    if not join: return {w for w in s.split('.') if re.fullmatch('[a-z]+',w)}
    t=s.replace('.','')
    return {(t+t)[i:i+8] for i in range(len(t)) if '|' not in (t+t)[i:i+8]}
with open('inputs.csv') as f:
    inputs={(r['edition'],r['locus']):r['screen'] for r in csv.DictReader(f)}
with open('rivals.csv','w',newline='') as f:
    out=csv.writer(f)
    out.writerow(['edition','a','b','longest_whole_length','whole_at_least_eight','shared_eight_windows'])
    for ed in ('ZL3b','IT2a'):
        for a,b in itertools.combinations(fit,2):
            whole, windows=[spans(inputs[ed,a],j)&spans(inputs[ed,b],j) for j in (False,True)]
            out.writerow([ed,a,b,max(map(len,whole),default=0),' '.join(sorted(w for w in whole if len(w)>=8)),' '.join(sorted(windows))])
        for i,s in enumerate(Path('../../../handoff/sources/'+ed+'-n.txt').read_text().splitlines(),1):
            if s.startswith('<f') and not s.startswith('<f73') and 'okeodaly' in s:
                print(ed,i,s.split(',')[0],s.count('okeodaly'))
