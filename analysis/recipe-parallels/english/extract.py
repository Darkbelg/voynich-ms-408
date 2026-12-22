"""Reconstruct the two columns of Connelly et al., Data Set S1, in PDF order."""
import csv, subprocess, xml.etree.ElementTree as ET
from collections import Counter
from itertools import groupby
from pathlib import Path
import re
root=ET.fromstring(subprocess.check_output(['pdftotext','-bbox','originals/ingredients.pdf','-']))
entries=[]
for j,p in enumerate(root.findall('.//{*}page'),1):
    columns={53:[],257:[]}
    for w in p:
        x=float(w.get('xMin'))
        if x not in columns:
            assert j==1
            continue
        name=' '.join(w.text.split())
        if name.startswith('Additional Recipes'):
            assert j==111
            continue
        columns[x].append((float(w.get('yMin')),name))
    names=sorted(columns[53])
    ids=[]
    parts=[]
    for y,s in sorted(columns[257]):
        parts.append(s)
        if '_' in s:
            ids.append((y,' '.join(parts)))
            parts=[]
    assert not parts and len(ids)==len(names),(j,len(ids),len(names),parts)
    for k,((y,name),(z,idx)) in enumerate(zip(names,ids),1):
        assert abs(y-z)<=8,(j,k,y,z,name,idx)
        entries.append((idx,name,j,k))
assert len(entries)==3548
groups=[(idx,list(rows)) for idx,rows in groupby(entries,key=lambda r:r[0])]
if __name__=='__main__':
    with open('entries.tsv','w') as f:
        out=csv.writer(f,delimiter='\t',lineterminator='\n')
        out.writerow(['chapter_id','ingredient','pdf_page','row_excluding_headings'])
        out.writerows(entries)
    print(len(groups),len(set(i for i,rs in groups)),len(set(r[1] for r in entries)))
    print([x for x,c in Counter(i for i,rs in groups).items() if c!=1])
    print(', '.join(n+' '+str(c) for n,c in Counter(r[1] for r in entries).most_common(145)))
    print(*list(dict.fromkeys(i.split('_')[0] for i,rs in groups))[-35:])
