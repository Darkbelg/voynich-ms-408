"""Reproduce the name screen, references and manuscript excerpts from the local checkout."""
import csv, io, re, sys, subprocess
from pathlib import Path
from hashlib import sha256
HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[3]
CHECK='--check' in sys.argv
def read(path):
    with (ROOT/path).open(encoding='utf-8-sig',newline='') as f:
        return list(csv.reader(f, delimiter=',' if str(path).endswith('csv') else '\t'))
def save(name, table):
    buf=io.StringIO()
    csv.writer(buf,delimiter='\t',lineterminator='\n').writerows(table)
    if CHECK:
        assert (HERE/name).read_text()==buf.getvalue(),name
    else:
        (HERE/name).write_text(buf.getvalue())
def digest(path):
    return sha256((ROOT/path).read_bytes()).hexdigest()
assert digest(HERE/'predictions.tsv')==(HERE/'predictions.sha256').read_text().split()[0]
# Only identifier, folio, name and plant number from the working register.
register=read('analysis/translation/drawings.tsv')
names=[(r[9],r[8],r[18],r[15]) for r in register[1:]]
assert len(names)==372 and sum(bool(p) for _,_,p,_ in names)==86
assert len(set(p for _,_,p,_ in names if p))==71
hits={'H108':'anchor V416 E19788','H087':'primary V406 V408','H029':'secondary V402 A2876','H021':'possible W9868','H094':'reported F16378','H055':'doubtful D215002','H002':'no direct support for knapweed','H037':'no direct support for cornflower'}
save('register.tsv',[['id','folio','number','name','assessment']]+[[i,f,p,n,hits.get(i,'no direct support found' if p else 'unassigned')] for i,f,p,n in names])
# Search all drawing comments separately, including alternatives rejected in the register.
terms=r'\b(?:[ck]h?ard(?:o|u)\w*|thistl\w*|tease?l\w*|artichoke\w*|sea holly|eryng\w*|safflower|groundsel|senecio|nutmeg|spurge|carlina|cynara|dipsacus|cirsium|scolymus|houseleek|sempervivum|burdock|arctium|knapweed|cornflower|centaurea)\b'
screen=[['file','line','drawing','terms']]
for path in ['PLANTS.md','analysis/herbal-index/voynich.tsv','analysis/herbal-index/plants.tsv']:
    for line,t in enumerate((ROOT/path).read_text().splitlines(),1):
        m=re.findall(terms,t,re.I)
        if not m: continue
        if path=='PLANTS.md':
            ids=re.findall(r'\b[HF]\d{3}\b',t)
            key=' '.join(dict.fromkeys(ids))
            if line==339: key='F137'
        else:
            key=t.split('\t')[0]
        screen.append([path,line,key,' | '.join(dict.fromkeys(m))])
save('mentions.tsv',screen)
sources=[['key','local','url','creator','scope','retrieved','sha256','register','line']]
def source(key,register,line,scope=''):
    r=read(register)[line-1]
    path,url,author=r[:3]
    if path.startswith('originals/'): path=str(Path(register).parent/path)
    if key=='I' or key=='E':
        version,date,expected=r[3:6]
    elif key=='W' or key.startswith('V'):
        date,version,expected=r[3:6]
    else:
        date,expected=r[3:5]
        version='Internet Archive OCR'
    assert digest(path)==expected,path
    sources.append([key,path,url,author,scope or version,date,expected,register,line])
for k,n in [('A',6),('F',12)]:
    source(k,'analysis/claim-review/sources/SOURCES-a-02.tsv',n)
source('D','analysis/claim-review/sources/SOURCES-a-07.tsv',38,'Glossarium 1857, OCR')
source('I','analysis/recipe-parallels/targeted/sources.tsv',4)
source('E','analysis/reproductive-tests/05-recipes/sources.csv',3,'Leechdoms I 1864, pp. 224–225')
italy='analysis/north-italy/herbals/sources.tsv'
source('W',italy,1224)
boxes={n:(245,75,990,950) for n in (402,406,408,410,412,414,416,418,780)}
boxes.update({n:(710,70,550,1050) for n in (56,94,270,276,282,374,378,510,758,848,854)})
boxes.update({280:(705,65,550,1050),376:(200,65,660,1050)})
detail={94:(715,420,535,180),374:(755,245,505,380),416:(755,140,500,245),
        408:(740,130,513,485),402:(750,425,507,228),848:(744,163,505,180)}
zooms={416:2.5,374:2,408:2}
windows=[['key','folio','file','x','y','width','height','scale','sha256']]
for n,box in sorted(boxes.items()):
    key=f'V{n:03}'
    line=next(j for j,r in enumerate(read(italy),1) if r[0]==f'originals/marciana/{n:04}.jpg')
    source(key,italy,line)
    org=ROOT/sources[-1][1]
    folio=sources[-1][4].split(': ')[-1]
    for suffix in ['']+(['-excerpt'] if n in detail else []):
        image=HERE/f'{n:04}{suffix}.png'
        rect=detail[n] if suffix else box
        if not CHECK: subprocess.run(['vips','crop',str(org),str(image),*map(str,rect)],check=True)
        windows.append([key,folio,image.name,*rect,1,digest(image)])
        if suffix and n in zooms:
            big=HERE/f'{n:04}-zoom.png'
            if not CHECK: subprocess.run(['vips','resize',str(image),str(big),str(zooms[n])],check=True)
            windows.append([key,folio,big.name,*rect,zooms[n],digest(big)])
save('sources.tsv',sources)
save('windows.tsv',windows)
files=['analysis/north-italy/herbals/derived/wagner.txt','PLANTS.md','analysis/herbal-index/voynich.tsv','analysis/herbal-index/plants.tsv']
save('hashes.tsv',[['file','sha256']]+[[f,digest(f)] for f in files])
print(len(names),'drawings,',len(screen)-1,'term hits,',len(sources)-1,'sources')
entries=read(HERE/'readings.tsv')[1:]
assert sorted(row[0] for row in entries)==sorted(r[0] for r in sources if r[0].startswith('V'))
pages=['# Harvest dates in the Marciana herbal','',
       'Venice, Biblioteca Nazionale Marciana, Lat. VI, 59 (=2548), 1445–1448. Latin excerpts copied here from the manuscript. I expanded contractions and supplied punctuation, spaces and capitalisation. I regularised some u/v and i/j forms. An ellipsis indicates omission, brackets a doubtful expansion. Line numbers count down the indicated original column including its opening words. The [crop register](windows.tsv) gives original pixel coordinates. See [sources](sources.tsv) for retrieval and checksums.', '',
       'The opening six entries include both teasels and the neighbours on either side of the main thistle. The [comparison set](predictions.tsv) was fixed before reading those controls. V280 was added to follow the reference in V282. The last three passages are extra checks outside that set.', '']
for key,name,ids,where,latin,sense,limit in entries:
    path,url=next((r[1],r[2]) for r in sources if r[0]==key)
    folio,crop=next((r[1],r[2]) for r in windows if r[0]==key)
    zoom=next((r[2] for r in windows if r[0]==key and 'zoom' in r[2]),None)
    links=f'[Crop]({crop}) · [Local scan](../../../../{path}) · [Marciana]({url})'
    if zoom: links+=' · [Enlarged passage]('+zoom+')'
    pages.extend([f'## {ids} · {name} · f. {folio}, {where}', '', links, '', f'_{latin}_', '', sense+' '+limit, ''])
content='\n'.join(pages)
if CHECK: assert (HERE/'harvest.md').read_text()==content
else: (HERE/'harvest.md').write_text(content)
for page in ('harvest.md','README.md'):
    if not (HERE/page).exists() and not CHECK: continue
    for target in re.findall(r'\]\(([^)]+)\)',(HERE/page).read_text()):
        if not target.startswith('http'):
            assert (HERE/target.split('#')[0]).is_file(),target
