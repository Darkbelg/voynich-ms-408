from pathlib import Path
import csv,re,hashlib
from collections import defaultdict, Counter
HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[1]
A=HERE.parent
def read(p):
    with open(p,encoding='utf-8-sig',newline='') as f:return list(csv.DictReader(f,delimiter=',' if str(p).endswith('.csv') else '\t'))
def write(p,rows,keys=None):
    rows=list(rows)
    with open(p,'w',encoding='utf-8',newline='') as f:
        w=csv.DictWriter(f,fieldnames=keys or rows[0],delimiter='\t',lineterminator='\n',extrasaction='ignore')
        w.writeheader();w.writerows(rows)

def manuscripts():
    rows=[]
    # Keep published line references to older plant and source records stable.
    for tsv in sorted((HERE/'inputs').glob('*.tsv'), key=lambda p:(p.name=='shelf.tsv',p.name)):
        table=read(tsv)
        for n,r in enumerate(table,2):
            assert list(r)==('id book title date location status label common taxon image box original url register note'.split()),(tsv,n,list(r))
            assert re.fullmatch('[a-z0-9-]+',r['id']) and r['book'] and r['location'],(tsv,n,r['id'])
            assert r['status'] in ['named','unnamed','group','uncertain','missing'],(tsv,n,r['status'])
            assert r['image'] or r['status']=='missing',(tsv,n,r['status'])
            assert all(isinstance(v,str) for v in r.values()),(tsv,n)
            r['input']=str(tsv.relative_to(ROOT))+f'#L{n}'
            rows.append(r)
    counts=Counter(r['id'] for r in rows)
    assert len(rows)==len(counts),[k for k in counts if counts[k]>1]
    return rows

def voynich():
    records={r['order']:r for r in read(ROOT/'index.csv')}
    atlas=defaultdict(list)
    for n,r in enumerate(read(ROOT/'Historical plant matches.csv'),2):
        if r['Section']=='Unscored':
            assert r['Position']=='#217'
            continue
        atlas[r['Folio'],r['Position']].append((r,n))
    bot={r['id']:r for r in read(A/'visualize-roots/botanical-index.tsv')}
    voy=[];names=[]
    for typ in ('herbal','fragment'):
        for loc in read(A/f'plant-label-index/{typ}.csv'):
            h=loc['id']; vid=h if h.startswith('H') else 'F'+h.zfill(3)
            scan=loc['scan']; ix=records[scan]
            where=loc['folio'],loc['position']
            options=atlas.pop(where)
            orig=options[0][0];box=','.join(loc[k] for k in 'left top right bottom'.split())
            assert ix['file']==orig['Source TIFF'] and box==','.join(orig[k] for k in ('Crop left','Top','Right','Bottom')),(vid,box,orig)
            voy.append(dict(id=vid,folio=where[0],position=where[1],scan=scan,image=ix['file'],box=box,url=ix['yale_original_url'],
                features=orig['Features'],detail=bot.get(h,{}).get('plain_description',''),caution=orig['Reassessment'],sha256=ix['sha256']))
            for r,n in options:
                names.append(dict(id=f'atlas-{n}',source='Historical atlas',author='Project',date='',folio=where[0],targets=vid,scope='exact',
                    common=r['Plant'],taxon=r['Taxon'],note=r['Candidate traits and limitations'],local=f'Historical plant matches.csv#L{n}',url='',
                    order=r['Rank in historical reading'],score=r['Revised visual %'],context=r['Historical context']))
    assert len(voy)==372 and not atlas and len(names)==892
    return voy,names
