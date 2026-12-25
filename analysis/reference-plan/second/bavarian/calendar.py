"""Preserve original diplomatic tokens for the four passages about announcing the new council."""
import csv,tarfile,hashlib
from pathlib import Path
from xml.etree import ElementTree as ET
here=Path(__file__).resolve().parent
archive=here.parents[2]/'germanic/ref/originals/ReF-v1.0.2.tar.gz'
assert hashlib.sha256(archive.read_bytes()).hexdigest()=='288a478d02de5796d14faa0b669879dc6bf67c47e2d7ee261815e15120b99f0e'
with tarfile.open(archive,'r|gz') as f:
    for m in f:
        if m.name=='./ReF-v1.0.2/ref-mlu/F252.xml':
            root=ET.parse(f.extractfile(m))
            break
records={int(t.get('id')[1:]):' '.join(d.get('utf') for d in t.findall('tok_dipl')) for t in root.iter('token')}
with (here/'calendar.tsv').open('w',newline='') as f:
    w=csv.writer(f,delimiter='\t',lineterminator='\n')
    w.writerow(['page','line','first','last','diplomatic'])
    for p,l,i,j in [(131,'16–17',14863,14875),(134,'10–12',15500,15514),(135,'2–4',15660,15675),(138,'6–10',16363,16400)]:
        w.writerow([p,l,i,j,' '.join(records[k] for k in range(i,j+1))])
