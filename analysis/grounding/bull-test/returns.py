"""One fixed alternative. Change the first return alone, keep all earlier forms."""
from windows import *
from json import dumps
import itertools
alt=A[:-1]+'◈'
rs=list(rows('inventory.tsv'))
bands={r['run']:(r['folio'],r['band']) for r in rows('../centres/rings.tsv')}
out=[]
for k,r in enumerate(rs):
    if r['signs']!=alt:continue
    nextrow=rs[k+1]
    same=r['scan']==nextrow['scan'] and (r['segment']==nextrow['segment'] or r['run'] in bands and bands.get(nextrow['run'])==bands[r['run']])
    x,y,X,Y=map(int,r['box'].split())
    n=int(r['scan'])
    d=int(r['angle'])
    part=r['inks'].split()
    info=next(s for s in rows('../sources.tsv') if int(s['order'])==n)
    window(HERE/'groups'/(r['run']+'.jpg'),n,(x+X)//2,(y+Y)//2,d,330,156)
    out.append(dict(n=n,folio='f'+info['yale_label'].split(' (part)')[0],id=r['run'],ink=part[0],hook=part[-1],next=nextrow['signs'] if same else '—',box=r['box'],angle=d,gaps=r['before']+' '+r['after']))
save('returns.tsv',out)
(HERE/'returns.js').write_text('const returns='+dumps(out,ensure_ascii=False)+';\n')
v('arrayjoin',' '.join('groups/'+i['id']+'.jpg' for i in out),HERE/'eight.jpg','--across',2,'--shim',6)
window(HERE/'outer.png',130,4125,1526,96,490,196)
window(HERE/'twice.png',55,627,600,0,574,224)
window(HERE/'three.png',25,1255,833,0,1030,446)
window(HERE/'pharma.png',163,1314,2221,0,560,244)
for n in [48,125,163]:v('thumbnail',source(n),HERE/f'{n:03}.jpg',500)
# Retain the same two-run divisions. Look for up to one substitution in each complete run.
blocks=co.defaultdict(list)
for r in rs:
    key=bands.get(r['run'],(int(r['scan']),r['segment']))
    blocks[key].append(r)
controls=[]
for k,rr in blocks.items():
    for a,b in zip(rr,rr[1:]+(rr[:1] if isinstance(k[0],str) else [])):
        if not isinstance(k[0],str) and int(a['run'])+1!=int(b['run']):continue
        if any('?' in p['signs'] or p['flags'] or '1' in p['tentative'] for p in (a,b)):continue
        if len(a['signs'])!=len(A) or len(b['signs'])!=len(B):continue
        first,second=[sum(x!=y for x,y in zip(p['signs'],known)) for p,known in ((a,A),(b,B))]
        if max(first,second)>1:continue
        controls.append(dict(scan=a['scan'],left=a['run'],right=b['run'],first=a['signs'],second=b['signs'],changes=first+second,firstbox=a['box'],secondbox=b['box'],gap=b['before'],ink=a['inks'].split()[0]))
save('alternatives.tsv',controls)
