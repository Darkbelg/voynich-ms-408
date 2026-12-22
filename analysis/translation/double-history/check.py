"""Rebuild line-level leads and verify the source ledger. Python 3 and pdftotext."""
from pathlib import Path
import os, csv, html, hashlib, subprocess, re
os.chdir(Path(__file__).resolve().parent)
sources = {
    'Barcelona':('recipe-parallels/roots',3,'97–98'),
    'Florence':('recipe-parallels/roots',2,'94–95'),
    'Venice':('north-italy/herbals',1431,'f. 362v'),
    'Leidig':('recipe-parallels/german',2,'53, 68, 157, 165, 184–192, 241, 243'),
    'Lemme':('north-italy/ricettari',4,'13–36'),
    'Ó Cuinn':('recipe-parallels/targeted',3,'lines 972–2652, 6002, 6314–6318, 6870'),
    'Ó Cuinn notes':('recipe-parallels/targeted',2,'lines 2718–2719, 3928'),
    'Luminare':('recipe-parallels/targeted',8,'54, 141'),
    'Cappelli':('cappelli',2,'97'),
    'Dorveaux':('recipe-parallels/salerno',5,'29, 52'),
    'Van den Berg':('recipe-parallels/salerno',4,'167'),
}
def tsv(name, rows):
    with open(name,'w',encoding='utf8') as f:
        csv.writer(f,delimiter='\t',lineterminator='\n').writerows(rows)
ledger=[('key','locus_pdf_or_file','local','url','creator','edition','retrieved','sha256','archive_ledger','line')]
links=['# Historical sources','', 'Page references count PDF sheets from 1. See the [dated checksums](sources.tsv).','']
paths={}
for key,(folder,num,locus) in sources.items():
    cap=key=='Cappelli'
    tab=Path('../..')/folder/('sources.csv' if cap else 'sources.tsv')
    row=next(csv.reader([tab.read_text().split('\n')[num-1]], delimiter=',' if cap else '\t'))
    path,url,author=row[:3]
    if cap: date,version,digest=row[4:7]; version=row[3]+', '+version
    elif folder.endswith(('salerno','targeted')): version,date,digest=row[3:6]
    else: date,version,digest=row[3:6]
    p=tab.parent/path
    assert hashlib.sha256(p.read_bytes()).hexdigest()==digest,key
    paths[key]=p
    ledger.append((key,locus,p,url,author,version,date,digest,tab,num))
    links.append(f'- [{key}]({p}) {locus} · [original]({url}) · [archive ledger]({tab}) line {num}')
tsv('sources.tsv',ledger)
Path('sources.md').write_text('\n'.join(links)+'\n')
def read(key):
    p=paths[key]
    if p.suffix=='.html': return p.read_text(encoding='latin-1').split('\n')
    return subprocess.check_output(['pdftotext','-layout',str(p),'-']).decode().split('\n')
double=re.compile(r'\b([^\W\d_]+(?:\s+[^\W\d_]+){0,3})\b[\s,.]+\1\b',re.I)
out=[('source','pass','line','pdf','match','context')]
for key,first,last in [('Ó Cuinn',972,2652),('Leidig',8233,8508),('Lemme',665,1915)]:
    lines=read(key)
    if key=='Leidig':
        assert lines==(paths[key].parent.parent/'auxiliary/study.txt').read_text().split('\n')
    for num in range(first,last+1):
        for mode in (('including struck text','omitting struck text') if key=='Ó Cuinn' else ('as printed',)):
            t=lines[num-1]
            if mode.startswith('omitting'): t=re.sub('<s>.*?</s>','',t)
            if key=='Ó Cuinn': t=html.unescape(re.sub('<[^>]+>','',t))
            for m in double.finditer(t):
                if len(m[1])<2 or re.fullmatch('[ivxlcdm]+',m[1],re.I): continue
                context=t[max(0,m.start()-37):m.end()+51]
                page='' if key=='Ó Cuinn' else 1+sum(line.count('\f') for line in lines[:num])
                out.append((key,mode,num,page,m[0],context.strip()))
tsv('leads.tsv',out)
