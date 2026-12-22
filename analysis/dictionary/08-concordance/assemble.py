"""Join visual observations without treating similar shapes as identical words."""
import csv
import hashlib
import json
from collections import defaultdict, Counter
from PIL import Image
from atlas import HERE,LEX,LINES,rows,box,check,dump

pages=json.loads((HERE/'atlas.js').read_text()[12:-2])
anchors=json.loads((LEX/'entries.js').read_text()[16:-2])
records=defaultdict(list)
keys={a['id'] for a in anchors}
forms={}
for a in anchors:
    key=a['id']
    forms[key]=dict(name=a['title'],kind=a['type'],info=a['visible'],link='../07-lexicon/index.html#'+key,
                    src='../07-lexicon/'+a['examples'][0]['boxImage']['src'])
    for i,e in enumerate(a['examples'],1):
        records[e['scan']].append(dict(id=f'{key}.{i}',b=e['box'],turn=e['turn'],phase='reference',
            family=key,visible=a['visible'],near=e['note'],note=a['alternative'],
            links=[[key,e['role'].lower(),a['comparison']]],source=forms[key]['link']+'/'+str(i),
            src='../07-lexicon/'+e['boxImage']['src']))
for file in sorted(LINES.glob('*/cases.tsv')):
    for i,r in enumerate(rows(file),1):
        records[int(r['scan'])].append(dict(id=f'context-{file.parent.name}-{i}',phase='context',b=box(r),turn=None,
          family=r['kind'],visible=r['focal'],near='Before · '+r['before']+' / After · '+r['after'],
          note=r['position']+' · '+r['caveat'],links=[],source='../../line-context/'+file.parent.name+'/cases.tsv'))
for f in sorted((HERE/'readers').glob('*.tsv')):
    observations=list(rows(f))
    evidence=defaultdict(list)
    for c in rows(HERE/'comparisons'/f.name):
        assert c['entry'] in keys|{'-'},(f,c)
        assert c['relation'] in ('parallel','contrast','uncertain','new','surface'),(f,c)
        assert c['phase'] in ('fresh','directed'),(f,c)
        evidence[int(c['row'])].append(c)
    assert set(evidence)==set(range(1,len(observations)+1)),f
    for i,r in enumerate(observations,1):
        c=evidence[i]
        assert len({k['phase'] for k in c})==1
        assert int(r['turn']) in (0,90,180,270)
        assert None not in r and all(r.values()),(f,i,r)
        records[int(r['scan'])].append(dict(id=f'{f.stem}{i}',b=box(r),turn=int(r['turn']),phase=c[0]['phase'],
            family=r['family'],visible=r['visible'],near=r['nearby'],note=r['caution'],
            links=[[k['entry'],k['relation'],k['reason']] for k in c],source='readers/'+f.name,review='comparisons/'+f.name))

for i,r in enumerate(rows(HERE/'followup.tsv'),1):
    assert r['entry'] in keys
    records[int(r['scan'])].append(dict(id='check'+str(i),b=box(r),turn=int(r['turn']),phase='followup',
        family=r['family'],visible=r['visible'],near=r['nearby'],note=r['caution'],source='followup.tsv',
        links=[[r['entry'],r['relation'],r['reason']]]))

def turn(im,deg):
    return im.transpose({90:Image.Transpose.ROTATE_270,180:Image.Transpose.ROTATE_180,270:Image.Transpose.ROTATE_90}[deg]) if deg else im

def tiles(p):
    # Overlap preserves the adjoining line or label across a cut.
    def starts(limit,width,step):
        return sorted({min(x,max(0,limit-width)) for x in range(0,limit,step)})
    return [[x,y,min(x+1180,p['w']),min(y+820,p['h'])] for y in starts(p['h'],820,640) for x in starts(p['w'],1180,920)]

def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

def emit():
    assert set(records)==set(range(1,214))
    (HERE/'ink').mkdir(exist_ok=True)
    with (HERE/'locations.csv').open('w',newline='') as locations,(HERE/'coverage.csv').open('w',newline='') as coverage:
        out=csv.writer(locations)
        out.writerow('scan folio link id layer x0 y0 x1 y1 clockwise family visible nearby caution entry relation comparison record review crop crop_sha256 original yale source_sha256'.split())
        ledger=csv.writer(coverage)
        ledger.writerow('scan folio link fresh directed followup reference context regions guides runs tiles scope limits original yale source_sha256'.split())
        for p in pages:
            n=p['n']
            s=records[n]
            counts=Counter(r['phase'] for r in s)
            assert counts['fresh']>0,n
            src=[p['file'],p['url'],p['sha']]
            ledger.writerow([n,p['label'],'index.html#'+str(n),*(counts[k] for k in ('fresh','directed','followup','reference','context')),
                             sum(z['kind']!='spiral' for z in p['regions']),p['guides'],p['runs'],len(tiles(p)),p['scope'],p['limits'],*src])
            with Image.open(HERE/p['file']) as im:
                for r in s:
                    check(r['b'],p)
                    if 'src' not in r:
                        if r['family']=='surface': r['src']=p['map']
                        else:
                            r['src']='ink/'+r['id']+'.png'
                            cut=turn(im.crop(r['b']),r['turn'])
                            cut.save(HERE/r['src'],compress_level=2)
                    sha=digest(HERE/r['src'])
                    for edge in r['links'] or [['','','']]:
                        out.writerow([n,p['label'],f"index.html#{n}/{r['id']}",r['id'],r['phase'],*r['b'],r['turn'],r['family'],
                            r['visible'],r['near'],r['note'],*edge,r['source'],r.get('review',''),r['src'],sha,*src])
    dump(HERE/'readings.js',dict(forms=forms,records=records,tiles={p['n']:tiles(p) for p in pages}),'const book=')
    print(Counter(r['phase'] for s in records.values() for r in s))
    print(Counter(t for s in records.values() for r in s for _,t,_ in r['links']))
if __name__=='__main__':emit()
