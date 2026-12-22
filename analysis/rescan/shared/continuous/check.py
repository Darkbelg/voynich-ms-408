"""Audit the six sign positions of drawing 140 in the published reading book."""
import csv, json, hashlib
from pathlib import Path
from collections import Counter, defaultdict
from itertools import groupby
from PIL import Image

D = Path(__file__).resolve().parent
A = D.parents[2]
ROOT = A.parent
def rows(file, sep='\t'):
    with file.open(encoding='utf-8-sig',newline='') as f:
        yield from csv.DictReader(f,delimiter=sep)
def write(file,items):
    with (D/file).open('w',newline='') as f:
        out=csv.DictWriter(f,fieldnames=items[0],delimiter='\t',lineterminator='\n')
        out.writeheader()
        out.writerows(items)

path=A/'reading-book/readings.js'
book=json.loads(path.read_text().removeprefix('const manuscript=').strip().rstrip(';'))
pages=book['pages']
template=next(run[-1] for l,k,runs in pages[177]['lines'] for run in runs if run[0]==17811001)
target=[m[1] for m in template]
assert target==['G87','G3','G2','G296','G87','G63'] and not any(m[2] for m in template)
names=defaultdict(list)
for row in rows(ROOT/'inventory/panels.csv',','):
    if row['panel']!='101r-R':
        names[int(row['scan'])].append(row['panel'].replace('101r-L','101r'))
sections={(int(r['scan']),int(r['panel'])):r for r in rows(D.parent/'panels.tsv')}
panels={(int(r['scan']),int(r['ink'])):r['panels'] for r in
        rows(A/'dictionary/10-review/visual/symbols/current/locations.tsv') if r['panels']}
sources={int(r['scan']):r for r in rows(D.parent/'sources.tsv')}
def glyph(m):
    return book['variants'].get(m[2],{}).get('symbol') or book['key'][m[1]]
def union(boxes):
    return [pick(b[j] for b in boxes) for j,pick in enumerate([min,min,max,max])]
def xy(b):
    return ' '.join(map(str,b))

def blocks(pg):
    # Same as reader.js. Only consecutive straight lines can be carried across.
    a=[]
    for idx,(n,k,runs) in enumerate(pg['lines']):
        if a and not (k=='line' and a[-1][1]=='line' and a[-1][0]+1==n):
            yield a
            a=[]
        for r in runs:
            for j,m in enumerate(r[5]):
                a.append((n,k,r,j,m))
    if a:yield a

def read_hits():
    for pg in pages:
        scan=pg['scan']
        for block in blocks(pg):
            for start in range(len(block)-5):
                window=block[start:start+6]
                marks=[v[4] for v in window]
                changes=[i for i,m in enumerate(marks) if m[1]!=target[i]]
                if len(changes)>1:continue
                first,kind,r0,j0,m0=window[0]
                last,_,r1,j1,m1=window[-1]
                pos=changes[0]+1 if changes else 0
                sub=marks[pos-1][1] if pos else ''
                assert not any(m[1] in ('?','!') for m in marks)
                runids=list(dict.fromkeys(r[0] for _,_,r,_,_ in window))
                whole=len(runids)==1 and j0==0 and j1==len(r1[5])-1
                layout='whole' if whole else ('line break' if first!=last else
                    ('inside' if len(runids)==1 else 'spans groups'))
                gaps=[]
                for i,(l,k,r,j,m) in enumerate(window[1:],1):
                    if j==0:
                        gap='newline' if l!=window[i-1][0] else ('join' if r[4] else r[2])
                        gaps.append(f'{i} {gap}')
                firm=whole and 'possible' not in (r0[2],r1[3])
                panel=int(panels[scan,m0[0]].split(',')[0])
                sec=sections.get((scan,panel),{})
                folio=sec.get('folio') or 'f'+names[scan][max(panel-1,0)]
                bk=f'../../../parallel/index.html#{scan}/{panel}/{m0[0]}'+(f'/{m0[3]}' if m0[3] else '')
                # Retain row-specific boxes and exact part addresses, even for join aliases.
                boxes=[union([t[4][5] for t in items]) for _,items in groupby(window,key=lambda t:t[0])]
                yield dict(scan=scan,panel=panel,folio=folio,section=sec.get('section','O'),kind=kind,
                    row=first,end_row=last,position=pos,substitute=sub,layout=layout,firm=int(firm),
                    strict=int(sum((m[2] or m[1])!=c for m,c in zip(marks,target))<=1),
                    tentative=' '.join(str(i+1) for i,m in enumerate(marks) if m[4]),
                    starts_run=int(j0==0),ends_run=int(j1==len(r1[5])-1),
                    internal=' / '.join(gaps),before=r0[2] if j0==0 else 'inside',after=r1[3] if j1==len(r1[5])-1 else 'inside',
                    runs=' '.join(map(str,runids)),ink=' '.join(str(m[0])+('/'+str(m[3]) if m[3] else '') for m in marks),
                    aliases=' '.join(str(a) for m in marks for group in m[6:7] for a in group),
                    boxes=' / '.join(xy(b) for b in boxes),
                    recorded=' '.join(m[2] or m[1] for m in marks),
                    visual=bk,reader=f'../../../reading-book/index.html#{scan}',local='../'+sources[scan]['local'],
                    yale=pg['yale'],marks=marks,glyphs=''.join(glyph(m) for m in marks))

hits=list(read_hits())
assert len({(h['scan'],h['ink']) for h in hits})==len(hits)
assert all(Path(D/h['local']).is_file() and h['yale']==sources[h['scan']]['original'] for h in hits)
summaries=[]
for name,select in [('within line',lambda h:h['layout']!='line break'),
                    ('whole group',lambda h:h['layout']=='whole'),
                    ('whole firm',lambda h:h['firm']),
                    ('across lines',lambda h:True)]:
    group=[h for h in hits if select(h)]
    for s in ('all','H','I','O'):
        part=[h for h in group if s=='all' or h['section']==s]
        c=Counter(h['position'] for h in part)
        result=dict(scope=name,section=s,exact=c[0],**{'mask'+str(j):c[j]+c[0] for j in range(1,7)},
                    unique=len(part),scans=len(set(h['scan'] for h in part)),tentative=sum(bool(h['tentative']) for h in part))
        summaries.append(result)
        if name=='within line' or s=='all':print(*result.values())
    if name=='within line':
        for j in range(7):
            subset=[h for h in group if h['position']==j]
            print(j,Counter(h['layout'] for h in subset),Counter(h['substitute'] for h in subset))
        strict=Counter(sum(c!=t for c,t in zip(h['recorded'].split(),target)) for h in group)
        print('strict',strict)
        print('3 to G296',Counter((h['section'],h['layout']) for h in group if h['position']==3 and h['substitute']=='G296'))
        print('2nd',Counter(h['internal'] for h in group if h['position']==2))
write('counts.tsv',summaries)
write('hits.tsv',[{k:v for k,v in h.items() if k not in ('glyphs','marks')} for h in hits])
print('All',len(hits),'on',len(set(h['scan'] for h in hits)),'scans')
print('Source hash',hashlib.sha256(path.read_bytes()).hexdigest())

# Native-pixel details for inspection only. Keep the TIFFs unchanged.
def plates():
    (D/'ink').mkdir(exist_ok=True)
    for scan,items in groupby(hits,key=lambda h:h['scan']):
        src=D/('../'+sources[scan]['local'])
        assert hashlib.sha256(src.read_bytes()).hexdigest()==sources[scan]['sha256']
        with Image.open(src) as im:
            if scan==167:
                im.crop((304,1050,1244,1360)).save(D/'93r-line12.png')
            elif scan==181:
                im.crop((594,2515,1534,2825)).save(D/'102v2-line12.png')
            for h in items:
                files=[]
                for i,coords in enumerate(h['boxes'].split(' / ')):
                    x,y,u,v=map(int,coords.split())
                    w=max(420,u-x+130)
                    b=max(184,v-y+94)
                    l=max(0,min(im.width-w,(x+u-w)//2))
                    t=max(0,min(im.height-b,(y+v-b)//2))
                    file='ink/'+str(h['marks'][0][0])+'-'+str(i)+'.png'
                    im.crop((l,t,l+w,t+b)).save(D/file)
                    files.append([file,l,t,w,b])
                h['plates']=files
if __name__=='__main__':
    plates()
    (D/'data.js').write_text('const matches='+json.dumps(hits,ensure_ascii=False,separators=(',',':'))+';\n')
