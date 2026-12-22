"""Run inside 02-plants after independent reading. No edits to reader files."""
import csv, collections, hashlib
from pathlib import Path
from PIL import Image,ImageDraw
def read(p,sep=','):
    with open(p,encoding='utf-8') as f:return list(csv.DictReader(f,delimiter=sep))
def save(p,rows):
    with open(p,'w',encoding='utf-8',newline='') as f:
        w=csv.DictWriter(f,fieldnames=rows[0].keys(),delimiter='\t' if p.endswith('tsv') else ',',lineterminator='\n')
        w.writeheader()
        w.writerows(rows)
idx={int(d['order']):d for d in read('sources.csv')}
panels={int(d['scan']):d['panel'] for d in read('panels.csv')}
assign=read('assignment.csv')
pairs={n:[a['reader'] for a in assign if int(a['scan'])==n] for n in idx}
split={int(d['scan']):d['split'] for d in read('../10-checks/split.csv') if 61<=int(d['scan'])<=104}
assert set(idx)==set(panels)=={s for s in split if split[s]=='development'}
bands=collections.defaultdict(list)
for row in Path('bands.txt').read_text().splitlines():
    n,*box=map(int,row.split())
    bands[n].append(box)
assert set(bands)==set(idx)
header='scan panel reader line order x0 y0 x1 y1 observed alternatives gap_px status'.split()
extra=[];spans=[];records=[];lines=collections.defaultdict(list)
def rect(d):
    return [int(d[k]) for k in ('x0','y0','x1','y1')]
def area(s,boxes):
    mask=Image.new('1',(int(idx[s]['width']),int(idx[s]['height'])))
    pen=ImageDraw.Draw(mask)
    for x,y,X,Y in bands[s]:pen.rectangle((x,y,X-1,Y-1),fill=1)
    total=mask.histogram()[1]
    for x,y,X,Y in boxes:pen.rectangle((x,y,X-1,Y-1),fill=0)
    return total,mask.histogram()[1]
drawing={'striped head','green leaf and blue tip','stem and leaf outline','leaves and branch','head edge','green taper','leaf edge','green blades surround blue scallops with pale enclosed spots','stalk between divergent contours','blue corolla tapering above fine enclosing outlines','blue dark patches within taper above leaves'}
ledger=read('ledger.csv')
for person in ledger:
    r=person['reader']
    directory=Path('readers')/r
    files=['spans','batch2','batch3']+(['batch4'] if r in ('07','09') else [])
    person['first_batch']='saved'
    person['later_batches']=' '.join(files[1:])+' saved'
    person['notes']=' '.join(str(directory/(p+'.md')) for p in files[1:])
    person['gap_px']='following, '+{'01':'PIL L cutoff 150','02':'PIL L cutoff 125','08':'visual conservative lower bound'}.get(r,'visual estimate')
    person['records']=' '.join(str(directory/(p+'.tsv')) for p in files)
    for note in [person['report']]+person['notes'].split():assert Path(note).is_file()
    for b,f in enumerate(files,1):
        p=directory/(f+'.tsv')
        for k,d in enumerate(read(p,'\t'),2):
            assert list(d)==header and None not in d.values(),(p,k,d)
            n=int(d['scan']);x,y,X,Y=rect(d)
            assert r in pairs[n] and r==d['reader'] and panels[n]==d['panel'],(p,k,d)
            assert 0<=x<X<=int(idx[n]['width']) and 0<=y<Y<=int(idx[n]['height']),(p,k,d)
            assert d['gap_px']=='' or int(d['gap_px'])>=0
            d['scan']=n
            lid=str(b)+'/'+d['line']
            if (r,n,d['line'],y)==('06',81,'top',225):lid+='/margin'
            d['line']=lid
            superseded=r=='07' and n==94 and lid in ('2/RB4','2/RB5','2/RB7','2/RB8')
            if not superseded:lines[(n,r,lid)].append(d)
            reason=''
            if r=='02' and (d['observed'] in drawing or d['alternatives'].startswith(('no bridge','no ink bridge'))):reason='drawing'
            elif r=='08' and d['observed'] in ('Blue green narrow descending band between brown traces','Narrow double contour','Twin sloping contours','Green crest rises below open interval','Green upright','Blank below earlier strokes','Blue cluster','Branch and blooms','Blue flower','Branch'):reason='drawing or open interval'
            elif superseded:reason='superseded by reader 07 batch4'
            elif n==92 and x>2800:reason='adjacent edge'
            elif n==99 and y>1170:reason='through opening'
            elif X-x>500:reason='wide context'
            elif (n,r,lid)==(86,'06','2/y976'):reason='location correction in batch3.md'
            if superseded:
                records.append(dict(path=str(p),source_row=k,table='superseded by readers/07/batch4.tsv',output_row=''))
                continue
            if reason:extra.append(dict(d,reason=reason))
            else:
                if r=='09' and n==97 and d['gap_px']:
                    d['status']='gap rejected: visible ink inside strip'
                    d['gap_px']=''
                spans.append(d)
            records.append(dict(path=str(p),source_row=k,table='context-only.tsv' if reason else 'spans.tsv',output_row=len(extra if reason else spans)+1))
save('ledger.csv',ledger)
save('spans.tsv',spans);save('context-only.tsv',extra);save('provenance.csv',records)
out=[]
for (n,r,l),parts in lines.items():
    xs,ys,Xs,Ys=zip(*(rect(d) for d in parts))
    out.append(dict(scan=n,panel=panels[n],reader=r,line=l,x0=min(xs),y0=min(ys),x1=max(Xs),y1=max(Ys),windows=len(parts),context='context/%03d.jpg'%n))
save('lines.tsv',out)
cov=[];nav=['# Source and reader links','','Yale University Library, Beinecke MS 408. Local originals accessed 2026-12-17. [Index subset and SHA-256](sources.csv).','','|Scan|Panel|TIFF|Yale|Context|','|---|---|---|---|---|']
for n in sorted(split):
    d=dict(scan=n,panel='',status='excluded test',source='',context='',survey_boxes='',survey_px='',reader_a='',reader_b='',spans_a='',spans_b='',unboxed_px_a='',unboxed_px_b='',unboxed_px_both='',gap_samples='',remaining='',known_whole_main_rows_unvisited='',reports='')
    if n in idx:
        a,b=pairs[n]
        subsets=[[v for v in spans if v['scan']==n and v['reader']==r] for r in (a,b)]
        assert all(subsets)
        u,v=subsets
        total,either=area(n,map(rect,u+v))
        src='../../../'+idx[n]['file']
        context='context/%03d.jpg'%n
        assert Path(src).is_file() and Path(context).is_file()
        nav.append(f"|{n}|{panels[n]}|[local]({src})|[{idx[n]['image_id']}]({idx[n]['yale_original_url']})|[panel]({context})|")
        d.update(panel=panels[n],status='writing, partial detail',source=src,context=context,survey_boxes=' / '.join(' '.join(map(str,box)) for box in bands[n]),survey_px=total,reader_a=a,reader_b=b,spans_a=len(u),spans_b=len(v),unboxed_px_a=area(n,map(rect,u))[1],unboxed_px_b=area(n,map(rect,v))[1],unboxed_px_both=either,gap_samples=sum(bool(z['gap_px']) for z in u+v),remaining=next(v['detail_open'] for v in read('residuals.csv') if int(v['scan'])==n),known_whole_main_rows_unvisited=0,reports=' '.join(z['report']+' '+z['notes'] for z in ledger if z['reader'] in [a,b]))
    cov.append(d)
save('coverage.csv',cov)
nav.extend(['','## Independent files',''])
for z in ledger:
    nav.append('- '+z['reader']+' '+' · '.join(f'[{Path(p).name}]({p})' for p in (z['report']+' '+z['notes']+' '+z['records']).split()))
Path('links.md').write_text('\n'.join(nav)+'\n')
print(len(records),len(spans),collections.Counter(z['reason'] for z in extra),sum(bool(z['gap_px']) for z in spans),len(out))
print('possible duplicates',[(k,len(v)) for k,v in lines.items() if len(set(d['order'] for d in v))<len(v)][:20])
print('max widths',collections.Counter(d['reader'] for d in extra))
