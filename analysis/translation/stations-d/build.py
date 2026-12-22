"""Generate review strips and a two-level table using archived Vatican images."""
from pathlib import Path
import csv,hashlib,subprocess
from collections import defaultdict
dest=Path(__file__).resolve().parent
latin=dest.parents[1]/'sky/aldebaran-medieval/latin'
rows=list(csv.DictReader((latin/'register.csv').open()))
def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()
bounds={37:(260,1300,2300),38:(490,1550,2600),39:(240,1260,2310),40:(440,1520,2640),41:(240,1320,2370),42:(435,1545,2610),43:(225,1260,2300),44:(485,1550,2640),45:(210,1270,2280)}
sources={}
with (dest/'sources.tsv').open('w') as f:
    w=csv.writer(f,delimiter='\t',lineterminator='\n')
    w.writerow('image folio author version retrieved local original viewer sha256'.split())
    for i in bounds:
        img=f'{i:04}'
        a=next(row for row in rows if row['local'].endswith('/'+img+'.jpg'))
        src=latin/a['local']
        assert sha(src)==a['sha256']
        fol=a['version'].split()[-1]
        local='../../sky/aldebaran-medieval/latin/'+a['local']
        url='https://digi.vatlib.it/view/MSS_Reg.lat.1283.pt.A/'+img
        sources[i]=(fol,local,url)
        w.writerow([img,fol,a['author_or_institution'],a['version'],a['retrieved'],local,a['url'],url,a['sha256']])
def load(name):
    return list(csv.DictReader((dest/name).open(),delimiter='\t'))
def link(where):
    fol,local,url=sources[int(where[:2])]
    return f'[{fol}{where[-1]}]({local}) ([BAV]({url}))'
entries=load('entries.tsv')
raw=load('readings.tsv')
assert [int(r['station']) for r in entries]==list(range(1,29))
(dest/'views').mkdir(exist_ok=True)
sections=defaultdict(list)
indices=defaultdict(list)
with (dest/'evidence.tsv').open('w') as f:
    w=csv.writer(f,delimiter='\t',lineterminator='\n')
    w.writerow('station category castilian note folio column x0 y0 x1 y1 image local original_viewer detail detail_sha256'.split())
    for j,r in enumerate(raw,1):
        where=r['where']
        i=int(where[:2])
        l,m,rr=bounds[i]
        x,x1=(l,m+20) if where[-1]=='a' else (m-20,rr)
        y,y1=int(r['y0']),int(r['y1'])
        fol,local,url=sources[i]
        name='views/'+f'{j:02}.jpg'
        out=dest/name
        subprocess.run(['vips','crop',dest/local,str(out)+'[Q=95]',str(x),str(y),str(x1-x),str(y1-y)],check=True)
        station=r['station']
        indices[station].append(name)
        w.writerow([station,r['category'],r['castilian'],r['note'],fol,where[-1],x,y,x1,y1,f'{i:04}',local,url,name,sha(out)])
        note=r['note'] if r['note']!='.' else ''
        sections[station].append(f"* [{r['category']}]({name}) · {link(where)} · ({x}, {y})–({x1}, {y1}). “{r['castilian']}” {note}".rstrip())
with (dest/'table.md').open('w') as f:
    def line(s=''):
        print(s,file=f)
    line('# The 28 stations in the Castilian Kankaf section')
    line()
    line('[Scope, abbreviations and limits](README.md) · [machine-readable table](stations.tsv) · [evidence](evidence.tsv) · [source images](sources.tsv)')
    line()
    line('A plus indicates approval and a minus discouragement. A dot means no explicit statement found. A question mark leaves the criterion unscored. “Ref” inherits the preceding station. Birth forecasts appear in their own column. No explicit purging was found in any entry.')
    line()
    line('| Station | Opening, y | Make medicine | For women | Poison | Bath | Draw blood | Birth forecast | Other evidence |')
    line('|---|---|---|---|---|---|---|---|---|')
    with (dest/'stations.tsv').open('w') as data:
        w=csv.writer(data,delimiter='\t',lineterminator='\n')
        w.writerow(list(entries[0])+['folio','column','y_open','image','local','original_viewer','evidence_views'])
        for r in entries:
            where,ys=r['start'].split()
            n=r['station']
            fol,local,url=sources[int(where[:2])]
            assert (r['nativity']!='.')==any(a['station']==n and a['category']=='nativity' for a in raw)
            w.writerow(list(r.values())+[fol,where[-1],ys,'00'+where[:2],local,url,' '.join(indices[n])])
            cols=[f'[{n}](#station-{n})',link(where)+' '+ys]+[r[s] for s in 'medicine women poison bath bleed nativity_english other'.split()]
            line('| '+' | '.join(cols)+' |')
    line()
    for n,notes in sections.items():
        line('## '+('Introduction' if n=='0' else 'Station '+n))
        line()
        for item in notes:
            line(item)
        line()
