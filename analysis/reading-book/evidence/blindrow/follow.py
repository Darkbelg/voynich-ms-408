"""Post-score checks. Keep the matched subset fixed when changing controls."""
from collections import defaultdict
from pathlib import Path
from statistics import mean
import csv
from test import OUT,model

def main():
    with (OUT/'cases.tsv').open() as f:
        rows = list(csv.DictReader(f,delimiter='\t'))
    out = []
    for split in ('development','reserve'):
        for method in ('prev4','next4'):
            for which in ('matched','known'):
                scores = defaultdict(list)
                for t in rows:
                    if t['mode']!='base' or t['split']!=split or not int(t['controls']):
                        continue
                    if which=='matched' and not int(t[method+'_matched_n']):
                        continue
                    if which=='known' and not int(t['known']):
                        continue
                    scores[t['kind'],int(t['scan'])].append(t)
                common = set.intersection(*({s for k,s in scores if k==kind} for kind in ('turn','stop')))
                for k in ('turn','stop'):
                    groups = [scores[k,s] for s in sorted(common)]
                    z = sum(groups,[])
                    out.append(dict(split=split,method=method,subset=which,kind=k,scans=len(common),
                                    n=len(z),hits=sum(int(t[method+'_ok']) for t in z),
                                    expected=round(sum(float(t[method+'_control']) for t in z),4),
                                    equal_scan_bits=round(mean(mean(float(t[method+'_gain']) for t in g) for g in groups),6)))
    model.write(OUT/'follow.tsv',out)

if __name__=='__main__':
    main()
