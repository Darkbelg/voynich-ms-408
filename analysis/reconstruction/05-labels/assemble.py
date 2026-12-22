"""Run in this directory with python3 -B assemble.py on the saved readings."""
import csv,collections,hashlib,datetime
from view import src,panels,split,here,root,rows
from pathlib import Path
assert here==Path.cwd()
def write(name,header,body):
    with open(name,'w',encoding='utf-8',newline='') as out:
        w=csv.writer(out,delimiter='\t' if name.endswith('.tsv') else ',',lineterminator='\n')
        w.writerow(header.split());w.writerows(body)
def table(name):
    with open(name,encoding='utf-8') as f: return list(csv.DictReader(f,delimiter='\t'))
def rect(r):return tuple(int(r[k]) for k in ('x0','y0','x1','y1'))
def bounds(p):return tuple(int(p[k]) for k in ('left','top','right','bottom'))
def area(b):return (b[2]-b[0])*(b[3]-b[1])
def overlap(a,b):
    box=(max(a[0],b[0]),max(a[1],b[1]),min(a[2],b[2]),min(a[3],b[3]))
    return box if box[2]>box[0] and box[3]>box[1] else None
def complement(box,marks):
    # Disjoint complement by horizontal slabs, merging vertically adjacent runs.
    x,y,X,Y=box
    blocks=[b for a in marks if (b:=overlap(a,box))]
    cuts=sorted({y,Y}|{v for a in blocks for v in (a[1],a[3])})
    active={}
    for lo,hi in zip(cuts,cuts[1:]):
        runs=sorted((a,c) for a,b,c,d in blocks if b<=lo<d)
        prev=x; current={}
        for start,end in runs+[(X,X)]:
            if prev<start:
                key=prev,start
                current[key]=active.pop(key,lo)
            prev=max(prev,end)
        for (a,c),b in active.items():yield a,b,c,lo
        active=current
    for (a,c),b in active.items():yield a,b,c,Y

def covered(b,marks):return area(b)-sum(map(area,complement(b,marks)))
a=rows('assignment.csv')
assign=collections.defaultdict(list)
for r in a:assign['r'+r['reader']].append(int(r['scan']))
P={p['panel']:p for p in panels}
fields={r['panel']:r for r in table('fields.tsv')}
assert set(P)==set(fields)
header='scan panel reader line order x0 y0 x1 y1 observed alternatives gap_px status'
sources=[];notes=[];results=[];keys=set();index=[];lineitems=collections.defaultdict(list)
ledger=rows('ledger.csv')
for l in ledger+[dict(reader='lead')]:
    d=l['reader']; scans=assign[d] if d!='lead' else [175,181]
    files=['spans','batch2','batch3'] if d!='lead' else ['spans']
    counts=[];gaps=[];reports=[];raw=[]
    for stem in files:
        f=Path(d)/(stem+'.tsv');doc=Path(d)/(('report' if stem=='spans' else stem)+'.md')
        assert doc.stat().st_size>0
        reports.append(str(doc));raw.append(str(f))
        data=table(f);counts.append(len(data));gaps.append(sum(bool(r['gap_px']) for r in data))
        assert set(int(r['scan']) for r in data)<=set(scans)
        assert list(data[0])==header.split()
        prev={};sub=collections.Counter()
        for i,r in enumerate(data,2):
            s=int(r['scan']);p=r['panel'];order=int(r['order']);k=(p,r['line'])
            assert int(P[p]['scan'])==s and r['reader']==d and r['observed'] and r['status']
            if (s,d,r['line'],order)==(169,'r03','S',1) and r['x0']=='-4':r['x0']='0'
            assert overlap(rect(r),bounds(P[p]))==rect(r),(f,i,r)
            if r['gap_px']:assert int(r['gap_px'])>=0
            if order<=prev.get(k,-1):sub[k]+=1
            prev[k]=order
            if sub[k]:r['line']+='.'+str(sub[k]+1)
            key=(s,p,d,r['line'])
            assert (key,order) not in keys
            keys.add((key,order))
            results.append(r);index.append((len(results)+1,f,i))
            lineitems[key].append((rect(r),f,i))
    if d!='lead':
        l.update(status='three passes saved, partial',report=' '.join(reports),raw=' '.join(raw),assignment=l['assignment'].split(' | ')[0]+' | batch2.md | batch3.md',pass_counts=' '.join(map(str,counts)),gap_counts=' '.join(map(str,gaps)))
    notes.append('| '+d+' | '+' | '.join(f'[{c}]({file}) · [notes]({doc})' for c,file,doc in zip(counts,raw,reports))+' |')
write('ledger.csv',' '.join(ledger[0]),[l.values() for l in ledger])
write('spans.tsv',header,[r.values() for r in results])
write('raw-map.tsv','export_row source raw_row',index)
lines=[]
for k,v in lineitems.items():
    boxes=[t[0] for t in v]
    box=tuple(op(t[j] for t in boxes) for j,op in enumerate([min,min,max,max]))
    lines.append((*k,*box,len(v),v[0][1],' '.join(str(t[2]) for t in v)))
write('lines.tsv','scan panel reader line x0 y0 x1 y1 spans source raw_rows',lines)
coverage=[];pending=[];bands=[];panelcounts=[];links=[]
for s,part in split.items():
    if part=='test':
        coverage.append([s,part,'excluded test','','','','','','','','','','','','reserved intact','','']);continue
    r=src[s];plist=[p for p in panels if int(p['scan'])==s]
    pair=[d for d in assign if s in assign[d]]
    assert len(pair)==2
    path='../../../'+r['file'];assert Path(path).exists()
    date=datetime.date.fromtimestamp(Path(path).stat().st_birthtime).isoformat()
    sources.append([s,r['yale_label'],'Yale University Library',r['image_id'],date,'local file creation date, acquisition proxy',r['width'],r['height'],r['bytes'],r['sha256'],path,r['yale_original_url']])
    ctx=' '.join(f"[{p['panel']}](context/{s}_{p['panel']}.jpg)" for p in plist)
    links.append(f"| {s} | {ctx} | [TIFF {r['image_id']}]({path}) · [Yale]({r['yale_original_url']}) |")
    amounts=collections.Counter();todo=[]
    for p in plist:
        panel=p['panel'];box=bounds(p)
        field=fields[panel]
        todo.append(panel+' '+field['revisit'])
        sets=[[rect(t) for t in results if t['reader']==d and t['panel']==panel] for d in pair+['lead']]
        a,b,c=sets
        assert a and b
        for d,marks in zip(pair+['lead'],sets):amounts[d]+=len(marks)
        both=covered(box,a+b);shared=covered(box,a)+covered(box,b)-both
        allarea=covered(box,a+b+c)
        amounts.update(total=area(box),union=both,shared=shared,any=allarea)
        panelcounts.append([s,panel,*pair,len(a),len(b),len(c),area(box),both,shared,area(box)-both,area(box)-allarea])
        for gap in complement(box,a+b):pending.append([s,panel,*gap,area(gap),covered(gap,c)])
        for interval in field['y_ranges'].split():
            y,Y=map(int,interval.split('-'));band=box[0],y,box[2],Y
            counts=[sum(overlap(band,t)!=None for t in v) for v in sets]
            bands.append([s,panel,*band,*pair,*counts,area(band),area(band)-covered(band,a+b),area(band)-covered(band,a+b+c),field['revisit']])
    assert amounts['total']==int(r['width'])*int(r['height'])
    coverage.append([s,part,'writing sampled',' '.join(p['panel'] for p in plist),*pair,amounts[pair[0]],amounts[pair[1]],amounts['lead'],amounts['total'],amounts['union'],amounts['shared'],amounts['total']-amounts['union'],amounts['total']-amounts['any'],' | '.join(todo),path,' '.join(d+'/'+f+'.md' for d in pair for f in ('report','batch2','batch3'))])
write('coverage.csv','scan split status panels reader_a reader_b spans_a spans_b lead_spans surface_px2 pair_union_px2 pair_overlap_px2 outside_pair_px2 outside_all_px2 remaining local_tiff reports',coverage)
write('panel-coverage.csv','scan panel reader_a reader_b spans_a spans_b lead_spans surface_px2 pair_union_px2 pair_overlap_px2 outside_pair_px2 outside_all_px2',panelcounts)
write('remaining.tsv','scan panel x0 y0 x1 y1 outside_pair_px2 lead_inside_px2',pending)
write('bands.csv','scan panel x0 y0 x1 y1 reader_a reader_b intersecting_a intersecting_b intersecting_lead area_px2 outside_pair_px2 outside_all_px2 revisit',bands)
write('sources.csv','scan yale_label institution image_id date date_basis width height bytes sha256 local_tiff original_url',sources)
Path('sources.md').write_text("""# Offline source key

Yale University Library, [MS 408](https://collections.library.yale.edu/catalog/2002046). The [local index](../../../index.csv) supplies Yale labels, TIFF URLs, dimensions, image IDs and SHA-256. [Source records](sources.csv) list verified development originals. All files already existed. Their 17 December 2026 creation dates are acquisition proxies. No separately documented retrieval times or edition numbers were used. Image ID plus checksum identifies each version. The navigation IDs in [coordinates](navigation.csv) are working addresses. In particular Yale calls scan 165 90r. Panel 90v2 is the local address for the same scan.

Scan | Panel overview | Original
---|---|---
"""+'\n'.join(links)+"""

## Observers

Each number links to the unchanged records for that pass. Native PNGs beside each report are named by scan and original x0_y0_x1_y1. [Export row lookup](raw-map.tsv) uses one-based file lines including headers.

Observer | First pass | Second pass | Third pass
---|---|---|---
"""+'\n'.join(notes)+'\n')
print(len(results),len(lines),sum(bool(t['gap_px']) for t in results),len(pending),len(bands),len(list(here.glob('*/*.png'))))
print(collections.Counter(len(r) for r in coverage))
