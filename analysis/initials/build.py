"""Publish the photographic index from the current visual book. Run at repository root."""
import csv, json, hashlib, sys, re
from collections import Counter, defaultdict
from pathlib import Path
from PIL import Image
from survey import inventory, table, sources, ranges, base, extra

here=Path(__file__).resolve().parent
photos=here/'photos'
photos.mkdir(exist_ok=True)
def write_table(file,rows):
    with open(here/file,'w',encoding='utf8',newline='') as f:
        out=csv.DictWriter(f, fieldnames=list(rows[0]), delimiter='\t',lineterminator='\n')
        out.writeheader()
        out.writerows(rows)

def coords(box):
    return ' '.join(map(str,box))

def union(boxes):
    a,b,c,d=zip(*boxes)
    return [min(a),min(b),max(c),max(d)]

def classify(r):
    # The book's arm variant is independent of overall stem length or any inner marks.
    a,b,c,d=r['xy']
    w,h=c-a,d-b
    tags=[]
    if r['variant']=='G7b': tags.append('arm')
    if r['linepos']==1:
        if (r['code']=='G7' and h>=135) or (r['code']=='G3' and h>=120):tags.append('tall')
        if r['code'] in ('G63','G75') and w>=90:tags.append('sweep')
    return tags

def crop_box(focus,src):
    a,b,c,d=focus
    width=max(225,c-a+117,round((d-b+60)*1.62))
    height=max(128,d-b+60,round(width*.54))
    x=max(0,min(int(src['width'])-width,round(a-(width-c+a)*.4)))
    y=max(0,min(int(src['height'])-height,round(b-(height-d+b)*.46)))
    return (x,y,x+width,y+height)

def build():
    data=inventory()
    book=json.loads(Path('analysis/parallel/book.js').read_text().split('=',1)[1].strip().rstrip(';'))
    keys={r['code']:r['symbol'] for r in table('analysis/parallel/groups.tsv')}
    runs={r['word']:r for r in table(base/'words.tsv')}
    open_ids={r['ink'] for r in table(base/'held.tsv')}
    byid=defaultdict(list)
    for rs in data.values():
        for r in rs:byid[r['ink']].append(r)
    notes={r['ink']:r for r in table(here/'notes.tsv')}
    flags={}
    for i,(lo,hi) in enumerate(ranges,1):
        for r in table(here/'readers'/f'{i:02}.tsv'):
            ink=r['ink']
            assert ink not in flags and ink in byid and lo<=int(byid[ink][0]['scan'])<=hi,ink
            flags[ink]=dict(r,batch=f'{i:02}')
    grouped={j:k for k,v in notes.items() for j in v['companions'].split()}
    selected=set(flags)|set(notes)
    audit=[]
    for scan,rs in data.items():
        for r in rs:
            ink=r['ink']
            start=r['pos']==1 or r['linepos']==1
            if start or extra(r):
                audit.append(dict(scan=scan,folio=r['folio'],row=r['row'],segment=r['segment'],ink=ink,part=r['part'],
                    box=r['box'],start=int(start),extra=int(extra(r)),book=f"../parallel/index.html#{scan}/0/{ink}"))
            if classify(r) or (start and r['variant']=='G7m'):selected.add(ink)
    selected-=set(grouped)
    assert selected<=byid.keys(), selected-byid.keys()
    write_table('survey.tsv',audit)
    records=[]
    for ink in sorted(selected,key=int):
        parts=byid[ink]
        r=next((v for v in parts if v['code']=='G7'),parts[0])
        scan=int(r['scan'])
        src=sources[scan]
        note=notes.get(ink,{})
        others=note.get('companions','').split()
        boxes=[item['xy'] for k in [ink]+others for item in byid[k]]
        focus=list(map(int,note['focus'].split())) if note.get('focus') else union(boxes)
        assert all(byid[k][0]['scan']==r['scan'] for k in others)
        flag=flags.get(ink,{})
        tags=list(dict.fromkeys(note.get('features','').split(',') if note else []))
        for t in classify(r):
            if t not in tags:tags.append(t)
        if 'possible' in tags:
            tags.remove('possible')
            section='uncertain'
        elif not tags:
            section='review'
            tags=flag.get('feature','arm').split(',')
        elif r['linepos']==1:section='initial'
        else:section='elsewhere'
        a,b,c,d=focus
        v=r['variant']
        if v in ['G7b','G3a','G3b']:glyph=book['variants'][v]['symbol']
        else:glyph=keys.get(r['code'],'')
        if r['code']=='G13':glyph=''
        loc=f"../parallel/index.html#{scan}/0/{ink}"
        path=f'photos/{ink}.webp'
        if r['status']=='open':assert ink in open_ids,ink
        desc=note.get('observation') or flag.get('observation','')
        if not desc:
            if v=='G7b':desc='The high right arm stretches out above the neighbouring writing.'
            elif v=='G7m':desc='The book places this arm between the compact and extended examples.'
            elif 'tall' in tags:desc='Compare the length of the upright strokes with the low writing beside them.'
            else:desc='The long curve extends into the space to the left of the other strokes.'
        records.append(dict(section=section,features=','.join(tags),scan=scan,folio=r['folio'],row=r['row'],
           segment=r['segment'],position=r['linepos'] or '',segment_position=r['pos'],ink=ink,companions=' '.join(others),
           aliases=r['aliases'],part=r['part'],parts=' | '.join(p['part']+' '+p['code']+' '+p['box'] for p in parts) if len(parts)>1 else '',
           code=r['code'],variant=v,tentative=r['tentative'],status=r['status'],slants=r['slants'],return_variant=r['return_variant'],
           contact=r['contact'],panels=r['panels'],word=r['word'],run_status=runs[r['word']]['status'],rotation=runs[r['word']]['rotation'],
           box=r['box'],focus=coords(focus),crop=coords(crop_box(focus,src)),width=c-a,height=d-b,
           observation=desc,book_note=r['note'],batch=flag.get('batch',''),reader_feature=flag.get('feature',''),
           reader_confidence=flag.get('confidence',''),reader_note=flag.get('observation',''),photo=path,book=loc,
           local='../../'+src['file'],yale=src['yale_original_url'],glyph=glyph))
    records.sort(key=lambda r:(r['scan'],int(r['segment']),r['segment_position']))
    # Keep data exports in group numbers. Only the HTML client renders font keys.
    write_table('catalogue.tsv',[{k:v for k,v in r.items() if k!='glyph'} for r in records])
    assert {r['ink'] for r in records if r['variant']=='G7b'}=={r['ink'] for rs in data.values() for r in rs if r['variant']=='G7b'}
    stats=dict(scans=len(data),starts=sum(r['start'] for r in audit),rows=sum(r['linepos']==1 for rs in data.values() for r in rs),
        extra=sum(r['extra'] for r in audit),unique=len(audit),flags=len(flags),sections=Counter(r['section'] for r in records))
    print(stats,flush=True)
    for sec in ['initial','elsewhere','uncertain','review']:
        part=[r for r in records if r['section']==sec]
        print(sec,len(set(r['scan'] for r in part)),Counter(a for r in part for a in r['features'].split(',')),
            'G7b',sum(r['variant']=='G7b' for r in part),flush=True)
    obj=dict(records=records,stats=stats,highlights=list(notes)[:12],
             sizes={s:[int(sources[s][k]) for k in ('width','height')] for s in data})
    (here/'data.js').write_text('const gallery='+json.dumps(obj,ensure_ascii=False,separators=(',',':'))+';\n')
    srcs={int(r['order']):r for r in table('analysis/grounding/sources.tsv')}
    source_rows=[]
    for scan in data:
        s=srcs[scan]
        assert s['file']=='../../'+sources[scan]['file'] and s['sha256']==sources[scan]['sha256']
        source_rows.append(s)
    write_table('sources.tsv',source_rows)
    if '--data-only' in sys.argv:return
    for scan in data:
        group=[r for r in records if r['scan']==scan]
        if not group:continue
        with Image.open(sources[scan]['file']) as im:
            for r in group:
                pic=im.crop(tuple(map(int,r['crop'].split())))
                pic.save(here/r['photo'],lossless=True,method=2)
    print('Saved',len(records),'lossless details.')
if __name__=='__main__':build()
