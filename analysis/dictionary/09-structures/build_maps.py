"""Assemble revised visual maps without overwriting prior layers."""
import csv,json
from pathlib import Path
from collections import defaultdict, Counter
D=Path(__file__).resolve().parent
A=D/'../08-concordance'
def read(path,delimiter='\t'):
    with open(path,encoding='utf-8-sig',newline='') as f: return list(csv.DictReader(f,delimiter=delimiter))
def data(path):return json.loads(Path(path).read_text().split('=',1)[1].strip().rstrip(';'))
def save(v):return json.dumps(v,ensure_ascii=False,separators=(',',':'))
def rect(r):return [int(r[k]) for k in ('x0','y0','x1','y1')]
def check(p,b):assert 0<=b[0]<b[2]<=p['w'] and 0<=b[1]<b[3]<=p['h'],(p['n'],b)
pages=data(A/'atlas.js')
def merge():
    old=json.loads((A/'mapping/index.js').read_text().split('mapIndex=')[1].strip().rstrip(';'))
    review={}
    changes=defaultdict(list)
    for folder in ('maps-a','maps-b','maps-c','challenge'):
        for r in read(D/folder/'review.tsv'):
            n=int(r['scan'])
            assert n not in review
            review[n]=dict(**r,folder=folder)
        for i,r in enumerate(read(D/folder/'edits.tsv'),2):
            n=int(r['scan'])
            changes[n].append((r,f'{folder}/edits.tsv#L{i}'))
    assert set(review)==set(range(1,214)),set(range(1,214))-set(review)
    second=defaultdict(list)
    followup={}
    archive=defaultdict(dict)
    for folder in ('revisions','surfaces'):
        for r in read(D/folder/'review.tsv'):
            followup[int(r['scan'])]=dict(**r,folder=folder)
        for i,r in enumerate(read(D/folder/'edits.tsv'),2):
            second[int(r['scan'])].append((r,f'{folder}/edits.tsv#L{i}'))
    opening=json.loads((D/'trials/maps.json').read_text())
    maps={}
    trace=[]
    stats=Counter()
    for p in pages:
        n=p['n']
        before=data(A/'first-page/groups.js')['1'] if n==3 else data(A/f'mapping/pages/{n}.js')+old[str(n)]['marks']
        ids={r['id'] for r in before}
        off=set()
        add=[]
        for r,origin in changes[n]:
            replaced=[] if r['replaces'].strip()=='-' else r['replaces'].split()
            assert set(replaced)<=ids,(n,origin,set(replaced)-ids)
            off.update(replaced)
            assert r['action'] in ('draw','exclude'),(n,r)
            if r['action']=='exclude':
                assert replaced
                continue
            b=rect(r)
            check(p,b)
            turn=int(r['turn'])
            assert turn in (0,90,180,270)
            add.append(dict(id=f'R{len(add)+1}',b=b,turn=turn,visible=r['visible'],note=r['caution'],replaces=replaced,source=origin))
        out=maps[n]=[r for r in before if r['id'] not in off]+add
        previous={r['id']:r for r in out}
        assert out==opening[str(n)]
        for idx,(r,origin) in enumerate(second[n],1):
            ids=[] if r['replaces']=='-' else r['replaces'].split()
            b=rect(r);check(p,b)
            assert r['action'] in ('draw','exclude')
            if r['action']=='exclude':assert ids and previous[ids[0]]['b']==b
            for k in ids:archive[n][k]=previous[k]
            if r['action']=='draw':
                add.append(dict(id=f'S{idx}',b=b,turn=int(r['turn']),visible=r['visible'],note=r['caution'],replaces=ids,source=origin))
                out.append(add[-1])
        off.update(archive[n])
        out=maps[n]=[r for r in out if r['id'] not in archive[n]]
        assert len(set(r['id']for r in out))==len(out)
        assert len(before)-len(off)+len(add)==len(out)
        if n in followup:
            review[n]['extra']=followup[n]['folder']
            for field in ('checked','outstanding'):
                review[n][field]+=' • Further inspection. '+followup[n][field]
        s=review[n]
        s.update(retired=sorted(off),added=len(add),prior=len(before),after=len(out))
        stats.update(prior=len(before),retired=len(off),added=len(add),after=len(out),auto=sum('zone' in r for r in out))
        for r in out:
            check(p,r['b'])
            m=r['id']
            trace.append([n,p['label'],m,*r['b'],r.get('turn',''),r.get('zone',''),r.get('guide',''),r.get('visible',''),r.get('note',''),r['source'] if 'replaces' in r else f'../08-concordance/index.html#{n}/1/{m}',f'index.html#map/{n}/{m}'])
    print(stats,'scans with edits',sum(bool(v) for v in changes.values()),'empty',[n for n,rs in maps.items() if not rs])
    (D/'maps.json').write_text(save(maps))
    (D/'maps.js').write_text('const maps='+save(maps)+',reviews='+save(review)+',archived='+save(archive)+';\n')
    with open(D/'boxes.csv','w') as f:
        out=csv.writer(f)
        out.writerow('scan folio box x0 y0 x1 y1 clockwise area guide observation uncertainty origin link'.split())
        out.writerows(trace)
    with open(D/'coverage.csv','w') as f:
        out=csv.writer(f)
        out.writerow('scan prior retired added after checked outstanding records local_tiff yale sha256'.split())
        for p in pages:
            n=p['n'];s=review[n]
            out.writerow([n,s['prior'],len(s['retired']),s['added'],s['after'],s['checked'],s['outstanding'],s['folder']+'/edits.tsv'+(' '+s['extra']+'/edits.tsv' if 'extra'in s else ''),p['file'],p['url'],p['sha']])
if __name__=='__main__':merge()
