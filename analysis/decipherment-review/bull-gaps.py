"""Look for a rival to the two known instances without using the reserved leaf."""
import re,csv
from pathlib import Path
here=Path(__file__).resolve().parent
key="okeodaly"
with (here/'bull-gaps.csv').open('w',newline='') as out:
    w=csv.writer(out)
    w.writerow(['edition','line','locus','substring','context','bounded','continuous'])
    for ed in ['ZL3b','IT2a']:
        seen=hits=0
        with (here/'../../handoff/sources'/(ed+'-n.txt')).open() as f:
            for i,line in enumerate(f,1):
                if not line.startswith('<f') or line.startswith('<f73'):continue
                m=re.match(r'<(f[^>,]+\.[^>,]+),[^>]*>\s*(.*)',line)
                if not m:continue
                seen+=1
                raw=m[2]
                # Prevent a hit inside a comment, special symbol or proposed alternative.
                blocked=re.sub(r'<[^>]*>|\[[^]]*\]|\{[^}]*\}|@\d+;', '|',raw)
                for hit in re.finditer(r'[.,]*'.join(key),blocked):
                    hits+=1
                    a,b=hit.span()
                    w.writerow([ed,i,m[1],hit[0],blocked[max(a-16,0):b+16],
                                (a==0 or blocked[a-1] in '.,') and (b==len(blocked) or blocked[b] in '.,'),hit[0]==key])
        print(ed,seen,'locus lines',hits,'matches')
