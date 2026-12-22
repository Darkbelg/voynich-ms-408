"""Publish the selected historical comparisons, checking each excerpt where cited."""
import csv
import hashlib
import html
import io
from pathlib import Path
import re
import sys

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
A = 'analysis/claim-review/sources/'
B = 'analysis/recipe-parallels/'
C = 'analysis/reproductive-tests/05-recipes/'
N = 'analysis/north-italy/herbals/'
columns = 'plant witness locator local url name passage gloss properties qualification prediction'.split()
# Text source, source register, file recorded there, derivative used for line checks.
works = {
    'M': ('Macer Floridus, De viribus herbarum, L. Choulant ed. 1832', A+'SOURCES-commonness-a-02.tsv', A+'macer-choulant-1832/deviribusherbaru00mace_djvu.txt', None),
    'E': ('Old English Herbarium, T. O. Cockayne, Leechdoms I, English translation 1864', C+'sources.csv','originals/leechdomswortcun01cock_djvu.txt',None),
    'I': ('Tadhg Ó Cuinn, An Irish Materia Medica, M. P. S. Ó Conchubhair ed. and trans., CELT G600006', B+'targeted/sources.tsv','originals/G600006.html',None),
    'R': ('D. Leidig, Frauenheilkunde, 2004', B+'german/sources.tsv','originals/LeidigFrauenheilkunde.pdf',B+'german/auxiliary/study.txt'),
    'T': ('The Trotula, M. H. Green ed. and trans. 2001', C+'sources.csv','../../figures/fertility/comparison/originals/green.pdf',C+'derived/green.txt'),
    'W': ('E.-M. Wagner, Clm 28531 study, 2006',N+'sources.tsv','originals/wagner-study.pdf',N+'derived/wagner.txt'),
    'F': ('H. Fischer, Vitus Auslasser, 1925',A+'SOURCES-a-09.tsv',A+'auslasser-fischer/fischer1925.pdf',A+'auslasser-fischer/fischer1925.txt'),
}
for key, title, filename in [
    ('G','H. Fischer, Mittelalterliche Pflanzenkunde, 1929','mittelalterliche00fisc'),
    ('L','Le livre des simples medecines, Paris Ste-Geneviève MS 3113, P. Dorveaux ed. 1913','BIUSante_pharma_032591'),
    ('A','Alphita, J. L. G. Mowat ed. 1887','alphitaamedicob00mowagoog'),
    ('H','R. Dodoens, A niewe herball, H. Lyte trans. 1578','hin-wel-all-00000417-001'),
    ('D','Dioscorides, Arzneimittellehre, J. Berendes German translation 1902','despedaniosdios00pedagoog'),
]:
    works[key]=(title,A+'SOURCES-a-02.tsv',A+'names-a02/'+filename+'_djvu.txt',None)

def read_rows(path):
    with (ROOT/path).open(encoding='utf-8-sig',newline='') as f:
        return list(csv.reader(f,delimiter=',' if path.endswith('.csv') else '\t'))

sources={}
register=[]
for key,(title,reg,entry,derivative) in works.items():
    header,*body=read_rows(reg)
    nr,row=next((i,r) for i,r in enumerate(body,2) if r[0]==entry)
    source=entry if entry.startswith('analysis/') else str(((ROOT/reg).parent/entry).resolve().relative_to(ROOT))
    path=ROOT/source
    assert hashlib.sha256(path.read_bytes()).hexdigest()==row[header.index('sha256')],source
    text=derivative or source
    lines=(ROOT/text).read_text().split('\n')
    sources[key]=title,source,row[1],lines
    register.append((key,title,source,row[1],reg,nr,text))
results=[]
def plain(s):
    return ' '.join(s.split())

def write_tsv(filename,fields,data):
    out=io.StringIO()
    w=csv.writer(out,delimiter='\t',lineterminator='\n')
    w.writerow(fields)
    w.writerows(data)
    if '--check' in sys.argv:
        assert (HERE/filename).read_bytes()==out.getvalue().encode(),filename
    else:
        (HERE/filename).write_text(out.getvalue())

for item in (HERE/'readings.txt').read_text().splitlines():
    if not item or item.startswith('#'):
        continue
    n,key,span,locator,name,excerpt,gloss,props,note,test=item.split('~')
    title,path,url,lines=sources[key]
    blocks=[]
    for group in span.split(','):
        ids=list(map(int,group.split('-')))
        assert 1<=ids[0]<=ids[-1]<=len(lines)
        blocks.extend(lines[ids[0]-1:ids[-1]])
    raw=' '.join(blocks)
    if key=='I':
        raw=html.unescape(re.sub('<[^>]+>','',raw))
    raw=plain(raw)
    for part in excerpt.split(' … '):
        assert part in raw,(n,key,part,span,raw[:200])
    if key=='R':
        pages=sorted({1+sum(line.count('\f') for line in lines[:int(block.split('-')[0])]) for block in span.split(',')})
        locator+=' (PDF p. '+', '.join(map(str,pages))+')'
    locator+=' · lines '+span
    if key in ['D','E','H','G','A','M','L']:
        note+=' OCR.'
    results.append((int(n),title,locator,path,url,name,excerpt,gloss,props,note,test))

# A compact selection of names for directly contrasting alternatives and modifiers.
fields,*data=read_rows('analysis/herbal-index/plants.tsv')
plants={r[0]:dict(zip(fields,r)) for r in data}
for item in (HERE/'labels.txt').read_text().splitlines():
    if not item or item.startswith('#'):
        continue
    n,ident,gloss,qual,test=item.split('~')
    row=plants[ident]
    label=row['label']
    path=row['original'].split('#')[0]
    locator=ident+' · '+row['location']
    if row['box']:
        locator+=' · box '+row['box']
    results.append((int(n),row['title']+' ('+row['date']+')',locator,path,row['url'],label,
                    ('Register label '+label) if label else '',gloss,'',qual+' Via herbal-index/plants.tsv. '+row['register'],test))
assert {r[0] for r in results}==set(range(42,56))
for row in results:
    assert len(row)==len(columns) and (ROOT/row[3]).is_file() and row[4].startswith('https://'),row
    assert len(set(row[8].split('|')))==len(row[8].split('|'))
    assert row[10]
write_tsv('evidence.tsv',columns,sorted(results,key=lambda r:r[0]))
write_tsv('sources.tsv','id witness local url register record line_file'.split(),register)
print(len(results),'rows,',sum(bool(r[8]) for r in results),'with properties,',len(register),'text sources')
