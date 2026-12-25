"""Preserve original XML and show the neighbouring tokens of the only triple witness."""
from pathlib import Path
import csv,tarfile,hashlib,xml.etree.ElementTree as ET
d=Path(__file__).resolve().parent
p=d.parents[2]/'germanic/ref/originals/ReF-v1.0.2.tar.gz'
with (d/'complete.tsv').open() as f: reg={r['witness']:r for r in csv.DictReader(f,delimiter='\t')}
sites={k for k,r in reg.items() if int(r['gedan'])}
(d/'originals').mkdir(exist_ok=True)
with tarfile.open(p,'r|gz') as f:
 for m in f:
    if Path(m.name).stem in sites and m.name==reg[Path(m.name).stem]['archive_path']:
        b=f.extractfile(m).read()
        assert hashlib.sha256(b).hexdigest()==reg[Path(m.name).stem]['sha256']
        (d/'originals'/Path(m.name).name).write_bytes(b)
words=[];rows=[]
b=(d/'originals/F218.xml').read_bytes()
t=ET.fromstring(b)
print((t.findtext('header') or '')[:1107])
for i,u in enumerate(t.findall('token')):
    parts=[r.get('utf')for r in u.findall('tok_dipl')]
    tags=','.join(r.get('tag','') for r in u.findall('tok_anno/lemma'))
    w='|'.join(parts)
    words.append(w)
    if w.lower() in ('dan','gedan','getan'):
        xml=b[:b.find(('<token id="'+u.get('id')+'"').encode())].count(b'\n')+1
        rows.append([i,u.get('id'),xml,w,tags])
with (d/'F218.tsv').open('w') as stream:
    writer=csv.writer(stream,delimiter='\t',lineterminator='\n');writer.writerow('ordinal token xml_line word lemma context'.split())
    for i,ident,xml,w,tags in rows:writer.writerow([i+1,ident,xml,w,tags,' '.join(words[max(0,i-12):i+13])])
