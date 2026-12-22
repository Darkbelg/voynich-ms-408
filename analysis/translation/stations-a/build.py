"""Reproduce the two tables and check the curated excerpt locations offline."""
import csv, hashlib, io, re, subprocess, sys
from pathlib import Path
HERE=Path(__file__).resolve().parent
LATIN=HERE.parent.parent/'sky/aldebaran-medieval/latin'
ROW=next(r for r in csv.DictReader((LATIN/'register.csv').open()) if r['local']=='originals/Picatrix.pdf')
PDF=LATIN/ROW['local']
LOCAL='../../sky/aldebaran-medieval/latin/'+ROW['local']
CHECK='--check' in sys.argv
assert PDF.resolve()==(HERE/LOCAL).resolve()
assert hashlib.sha256(PDF.read_bytes()).hexdigest()==ROW['sha256']
def export(name,table):
    out=io.StringIO()
    w=csv.DictWriter(out,fieldnames=list(table[0]),delimiter='\t',lineterminator='\n')
    w.writeheader(); w.writerows(table)
    if CHECK: assert (HERE/name).read_bytes()==out.getvalue().encode(),name
    else: (HERE/name).write_bytes(out.getvalue().encode())
    print(name,len(table))
def cite(p):
    return {'pdf_page':p+82,'local':LOCAL+'#page='+str(p+82),'original':ROW['url']+'#page='+str(p+82)}
def source_lines():
    for first,last in [(9,14),(228,234)]:
        src=subprocess.check_output(['pdftotext','-layout','-f',str(first+82),'-l',str(last+82),str(PDF),'-']).decode()
        pages=src.split('\f')
        for p,page in zip(range(first,last+1),pages):
            lines=[l.strip() for l in page.splitlines() if l.strip()][1:]
            for n,l in enumerate(lines,1):
                yield (p,n),l
lines=dict(source_lines())
def section(place):
    for r in place.split(','):
        p,s,e=map(int,re.split(r'[.-]',r))
        for i in range(s,e+1):
            yield p,i
def clean(s): return re.sub(r'[^a-z]','',s.lower())
# Corrections to the OCR layer after inspecting the corresponding printed lines.
FIX={
    (9,39):[('dilectionem I','dilectionem')],
    (10,37):[('afHigendum','affligendum')],
    (11,7):[('AIgebha','Algebha')],
    (11,9):[('vtrum','virum')],
    (11,27):[('luera','lucra')],
    (11,37):[('Aigafra','Algafra')],
    (13,6):[('infirmitates I','infirmitates')],
    (13,24):[('invitando I','invitando')],
    (13,34):[('Aigarf','Algarf')],
    (230,29):[('AIgebha','Algebha')],
    (233,34):[('Azie1','Aziel')],
    (234,4):[('damnificandurn','damnificandum')],
    (234,11):[('nerno','nemo')],
}
def locate(place,phrase):
    txts=[]; keys=[]
    for key in section(place):
        line=lines[key]
        for a,b in FIX.get(key,[]): line=line.replace(a,b)
        if key[1]%5==0: line=re.sub(r'\s+(?:[1-4I]?[S5]|[1-4]0)$','',line)
        line=re.sub(r'^(?:[pP][.·]\s*\d+\s+)?(?:\d+\s+)?','',line)
        text=clean(line)
        txts.append(text); keys.extend([key]*len(text))
    full=''.join(txts); search=clean(phrase)
    i=full.find(search)
    if i<0:
        print('MISSING',place,phrase,full); return None
    start,end=keys[i],keys[i+len(search)-1]
    if start==end: return f'{start[0]}.{start[1]}'
    if start[0]==end[0]: return f'{start[0]}.{start[1]}-{end[1]}'
    return f'{start[0]}.{start[1]}-{end[0]}.{end[1]}'
def read(file):
    entries=[]
    for line in (HERE/(file+'.txt')).read_text().splitlines():
        if line.startswith('@'):
            if file=='india':
                slot,name,rng,u,v,k=line[1:].split('|')
                extra=dict(zodiac_from=u,zodiac_to=v)
                volume='I.iv'; offset=1
            else:
                slot,name,rng,ruler,figure,material,k=line[1:].split('|')
                extra=dict(ruler=ruler,figure=figure,material=material)
                volume='IV.ix'; offset=28
            assert len(entries)+1==int(slot)
            st=dict(slot=int(slot),name=name,section=volume+'.'+str(int(slot)+offset),printed_lines=rng,
                    **cite(int(rng.split('.')[0])),**extra,note=k,aims=[])
            if name!='?':
                assert locate(rng,name)
                if file=='pliny': assert locate(rng,ruler)
            entries.append(st)
        else:
            codes,phrase,gloss=line.split('|')
            assert all(s[-1] in '+-' for s in codes.split())
            at=locate(rng,phrase)
            st['aims'].append(dict(codes=codes,phrase=phrase,gloss=gloss,at=at))
    assert len(entries)==28
    return entries
data={'india':read('india'),'pliny':read('pliny')}
if any(not r['at'] for group in data.values() for entry in group for r in entry['aims']):
    raise ValueError('Check printed lines before revising OCR corrections')
def feature_map(st):
    features={}
    for aim in st['aims']:
        for code in aim['codes'].split():
            key,sign=code[:-1],code[-1]
            assert features.get(key,sign)==sign,(st['slot'],key)
            features[key]=sign
    return features
central='healing medicine purging drink pain fever blood birth desire intercourse spouses friends journeys sailing crops custody captives building trade'.split()
extra=sorted({key for records in data.values() for st in records for key in feature_map(st)}-set(central))
features=central+extra
def matrix(file):
    for st in data[file]:
        present=feature_map(st)
        marked={7:'approaching a king or powerful person',8:'making images for the listed purposes',9:'making images for the listed purposes',25:'work on buildings'} if file=='india' else {}
        entry={k:v for k,v in st.items() if k not in ('aims','name','slot')}
        yield dict(slot=st['slot'],name=st['name'],**{k:present.get(k,'?') for k in features},
                   good_for=marked.get(st['slot'],'?'),bad_for='?',general_rating='?',
                   **entry,clauses=' / '.join(r['phrase'] for r in st['aims']) or '?',
                   glosses=' / '.join(r['gloss'] for r in st['aims']) or '?')
def all_aims():
    for source,records in data.items():
        for st in records:
            for j,a in enumerate(st['aims'],1):
                yield dict(list=source,slot=st['slot'],name=st['name'],order=j,codes=a['codes'],
                           latin=a['phrase'],english=a['gloss'],section=st['section'],printed_lines=a['at'],
                           **cite(int(a['at'].split('.')[0])))
def support():
    for source,records in data.items():
        for key in features:
            plus=[str(st['slot']) for st in records if feature_map(st).get(key)=='+']
            minus=[str(st['slot']) for st in records if feature_map(st).get(key)=='-']
            yield dict(list=source,feature=key,plus=' '.join(plus) or '?',minus=' '.join(minus) or '?',
                       unstated_or_missing=28-len(plus)-len(minus))
def sequence_check():
    for source,records in data.items():
        for index,entry in enumerate(records):
            ids=list(section(entry['printed_lines']))
            if not index: previous=ids[0]
            else:
                assert ids[0] == (previous[0],previous[1]+1) or ids[0]==(previous[0]+1,1)
            previous=ids[-1]
            assert all(i in lines for i in ids)
            loc=[int(a['at'].split('.')[0])*100+int(a['at'].split('.')[1].split('-')[0]) for a in entry['aims']]
            assert loc==sorted(loc)
            if not loc: assert source=='pliny' and index==21
    expected=[('india','healing','14 22 23 27','?'),('india','medicine','1 14','6'),
              ('pliny','blood','9 19','?'),('pliny','birth','10 19','?')]
    s=list(support())
    for name,key,pos,neg in expected:
        assert any(z['list']==name and z['feature']==key and z['plus']==pos and z['minus']==neg for z in s)
sequence_check()
export('stations.tsv',list(matrix('india')))
export('pliny.tsv',list(matrix('pliny')))
export('actions.tsv',list(all_aims()))
export('groups.tsv',list(support()))
export('sources.tsv',[dict(ROW,local=LOCAL,source_ledger='../../sky/aldebaran-medieval/latin/register.csv',used='I.iv.1–31, pp. 9–14 and IV.ix.29–57, pp. 228–234')])
def historical_tests():
    lookup={(r['list'],f"{r['slot']}.{r['order']}"):r for r in all_aims()}
    for line in (HERE/'tests.txt').read_text().splitlines():
        model,lst,compare,test,forecast,rival=line.split('|')
        keys=(compare+' '+test).split()
        used=[lookup[lst,key] for key in keys if key!='?']
        yield dict(model=model,list=lst,compare=compare,contrast_or_test=test,forecast=forecast,rival=rival,
                   lines=' / '.join(r['printed_lines'] for r in used),
                   latin=' / '.join(r['latin'] for r in used),local=' / '.join(dict.fromkeys(r['local'] for r in used)),
                   original=' / '.join(dict.fromkeys(r['original'] for r in used)))
export('predictions.tsv',list(historical_tests()))

if CHECK:
    links=re.findall(r'\]\(([^)]+)\)',(HERE/'README.md').read_text())
    for target in links:
        if target.startswith('https://'):
            assert target.split('#')[0]==ROW['url']
        else:
            assert (HERE/target.split('#')[0]).is_file(),target
    for name in ('sources','predictions','stations','pliny','actions'):
        with (HERE/(name+'.tsv')).open() as f:
            for row in csv.DictReader(f,delimiter='\t'):
                for path in row['local'].split(' / '):
                    assert (HERE/path.split('#')[0]).resolve()==PDF.resolve(),path
    print('Local evidence and citations verified.')
