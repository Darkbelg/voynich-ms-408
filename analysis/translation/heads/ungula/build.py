"""Reproduce the source map, selected excerpts and historical picture windows."""
from pathlib import Path
from hashlib import sha256
import csv, html, io, re, subprocess, sys
HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[3]
CHECK='--check' in sys.argv

def digest(path):
    return sha256((ROOT/path).read_bytes()).hexdigest()

def save(name, data):
    if isinstance(data,list):
        out=io.StringIO()
        csv.writer(out,delimiter='\t',lineterminator='\n').writerows(data)
        data=out.getvalue()
    if CHECK:
        assert (HERE/name).read_text()==data,name
    else:
        (HERE/name).write_text(data)

assert digest(HERE/'predictions.tsv')==(HERE/'predictions.sha256').read_text().split()[0]
sources=[['key','local','url','creator','edition_or_folio','retrieved','sha256','register','record','line_file','line_file_sha256']]
letters={}
originals={}
def add(key,register,line,derived='',version=''):
    with open(ROOT/register,encoding='utf-8-sig',newline='') as f:
        rows=list(csv.reader(f,delimiter=',' if register.endswith('.csv') else '\t'))
    if type(line)==str:
        line=next(j for j,r in enumerate(rows,1) if r[0]==line)
    r=rows[line-1]
    if key.startswith('B'):
        _,path,author,scope,url,date,expected=r[:7]
    elif key in ('A','M','D','F','X'):
        path,url,author,date,expected=r[:5]
        scope='Internet Archive OCR' if not path.endswith('pdf') else 'Fischer, 1925'
    elif key.startswith('V') or key=='W':
        path,url,author,date,scope,expected=r[:6]
    else:
        path,url,author,scope,date,expected=r[:6]
    if not path.startswith('analysis/'):
        path=str((ROOT/Path(register).parent/path).resolve().relative_to(ROOT))
    assert digest(path)==expected,path
    originals[key]=(path,url)
    lf=derived or (path if not path.endswith(('.pdf','.jpg')) else '')
    if lf:
        lines=(ROOT/lf).read_text(encoding='latin1' if key=='G' else 'utf8').split('\n')
        if lf.endswith('.html'):
            lines=[html.unescape(re.sub('<[^>]+>','',s)) for s in lines]
        letters[key]=lines
    sources.append([key,path,url,author,version or scope,date,expected,register,line,lf,digest(lf) if lf else ''])

for k,n in [('I',4),('G',3)]: add(k,'analysis/recipe-parallels/targeted/sources.tsv',n)
for k,n in [('A',6),('D',8),('F',12)]: add(k,'analysis/claim-review/sources/SOURCES-a-02.tsv',n)
add('X','analysis/claim-review/sources/SOURCES-a-09.tsv',15,'analysis/claim-review/sources/auslasser-fischer/fischer1925.txt')
add('M','analysis/claim-review/sources/SOURCES-commonness-a-02.tsv',2)
add('T','analysis/figures/fertility/comparison/sources.csv',2,'analysis/reproductive-tests/05-recipes/derived/green.txt','The Trotula, Green 2001, §108, n. 53')
add('P','analysis/figures/fertility/comparison/sources.csv',6,'analysis/vessel-comparison/213/region/reproduction/minerva.txt','Minerva 21, 2008, pp. 155–194, copy checked 18 Dec 2026')
ve='analysis/north-italy/herbals/sources.tsv'
add('W',ve,1224,'analysis/north-italy/herbals/derived/wagner.txt')
for n in (311,312,903,904,905,906):
    add(f'V{n}',ve,f'originals/marciana/{n:04}.jpg')
for n,rec in ((166,259),(264,301)):
    add(f'B{n}','analysis/reproductive-tests/01-plants/sources.csv',rec)
save('sources.tsv',sources)
images=[['key','file','x','y','width','height','scale','sha256']]
def photo(key,name,rect=(),scale=1):
    out=HERE/f'{name}.png'
    src=ROOT/originals[key][0]
    if not CHECK:
        if rect and scale==1:
            subprocess.run(['vips','crop',str(src),str(out),*map(str,rect)],check=True)
        else:
            subprocess.run(['vips','resize',str(src if not rect else HERE/'details.png'),str(out),str(scale)],check=True)
    images.append([key,out.name,*(rect or ('','','','')),scale,digest(out)])
for n in [311,903,905]: photo(f'V{n}',f'{n:04}',scale=.48)
for n in [166,264]: photo(f'B{n}',n,scale=.28)
photo('B166','166-names',(141,2630,1200,200))
photo('B264','264-names',(172,1660,1250,675))
photo('V312','0312',(170,119,1030,585))
photo('V904','0904',(265,98,983,790))
photo('V906','0906',(247,104,550,690))
photo('V904','details',(766,137,490,291))
photo('V904','detail-zoom',(766,137,490,291),2.8)
save('windows.tsv',images)

def select(key,first,last):
    return ' '.join(' '.join(letters[key][first-1:last]).split())
with (HERE/'passages.tsv').open() as f:
    rows=list(csv.reader(f,delimiter='\t'))
for key,locator,span,quote,gloss in rows[1:]:
    first,last=map(int,span.split('-'))
    s=select(key,first,last)
    for part in quote.split(' … '):
        assert part in s, (key,span,part)
        s=s[s.index(part)+len(part):]
# All lines mentioning either term in the edited Irish chapters, not the editor's apparatus.
counts=[['line','tokens','nearby_text']]
rx=re.compile(r'\b(?:ungula\s+cabalina|nenufar|raib\w*\s+uisc\w*|h?adh?ainn?e?|h?adh?ann|adhaind|po(?:rt|lt|rc)ulaca|pes pulli)\b',re.I)
for i,line in enumerate(letters['I'],1):
    if i<964 or i>2657: continue
    for hit in rx.finditer(line):
        counts.append([i,hit[0],line[max(0,hit.start()-55):hit.end()+55]])
save('irish-hits.tsv',counts)
assert sum(row[1]=='ungula cabalina' for row in counts)==1
# @key, replaced in the reader by full local and source links.
def expand(m):
    local,url=originals[m[1]]
    return f'([local](../../../../{local}), [original]({url}))'
for source,target in [('pictures.txt','pictures.md'),('report.txt','README.md')]:
    report=re.sub(r'@([A-Z][0-9]*)',expand,(HERE/source).read_text())
    for name in re.findall(r'\]\(([^)]+)\)',report):
        if not name.startswith('https://'): assert (HERE/name.split('#')[0]).exists(),name
    save(target,report)
print(len(sources)-1,'sources,',len(images)-1,'views,',len(rows)-1,'passages,',len(counts)-1,'Irish hits')
