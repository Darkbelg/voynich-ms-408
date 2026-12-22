from check import *
import numpy as np
from PIL import Image
def write(p,items):
    with open(p,'w',encoding='utf-8',newline='') as f:
        w=csv.DictWriter(f,fieldnames=items[0].keys(),delimiter='\t' if p.endswith('tsv') else ',',lineterminator='\n');w.writeheader();w.writerows(items)
def keep(d,keys):
    return {k:d[k] for k in keys.split()}
def group(data,key):
    by=collections.defaultdict(list)
    for d in data:by[d[key]].append(d)
    return by
def union(shape,boxes):
    mask=np.zeros(shape,dtype=bool)
    for x,y,X,Y in boxes:mask[y:Y,x:X]=True
    return mask
def count(a):return int(a.sum())
def section(a,b):
    x,y,X,Y=b
    return a[y:Y,x:X]
def collect():
    root=Path('readers')
    for p in (root/'07/addendum.csv',root/'08/addendum.csv'):assert p.exists()
    dev={r['scan'] for r in rows('../../10-checks/split.csv') if 61<=int(r['scan'])<=104 and r['split']=='development'}
    panels={p['scan']:p for p in rows('../panels.csv') if p['scan'] in dev}
    assert dev==set(panels) and len(dev)==38
    ledger=[];assignments=[];sites={};raw=[];names=[];ids=set()
    gap={(d['reader'],d['scan']):d for d in rows('gap-strips.csv')}
    for i in range(1,11):
        r=f'{i:02}';d=root/r;ts=targets(r)
        if i%2==0:assert ts==targets(f'{i-1:02}')
        for k,t in ts.items():
            assert t['scan'] in dev and t['panel']==panels[t['scan']]['panel']
            sites[k]=t
        files=list(sorted(d.glob('*.tsv')))
        reports=list(sorted(d.glob('*.md')))
        assert (d/'report.md').exists() and (d/'B.tsv').exists() and (d/'A.tsv').exists()
        order=[a['scan'] for a in rows('../assignment.csv') if a['reader']==r]
        assert list(dict.fromkeys(t['scan'] for t in ts.values()))==order
        ledger.append(dict(reader=r,agent='r'+r,role='resumed visual reader',effort='low',scan_order=' '.join(order),batches=' '.join(p.stem for p in files),targets=len(ts),state='returned',gap='following toward increasing x',method='PIL L cutoff 105/119/148 per gap-strips.csv' if r=='09' else gap[(r,order[0])]['method'],reports=' '.join(map(str,reports)),raw=' '.join(map(str,files))))
        for f in files:
            which=[]
            for j,row in enumerate(rows(f),2):
                k=row['line'].split('/')[0];which.append(k);t=ts[k]
                assert None not in row.values() and None not in row
                assert r==row['reader'] and row['scan']==t['scan'] and row['panel']==t['panel'] and contains(bounds(t),bounds(row)),(f,j,row)
                uid=(r,row['line'],row['order']);assert uid not in ids,uid;ids.add(uid)
                raw.append(row);names.append((f,j))
            for pos,k in enumerate(dict.fromkeys(which),1):
                assignments.append(dict(reader=r,scan=ts[k]['scan'],batch=f.stem,position=pos,target=k,view=ts[k]['path'],records=which.count(k)))
    write('ledger.csv',ledger);write('assignment.csv',assignments)
    assert all(len({a['reader'] for a in assignments if a['target']==k})==2 for k in sites)
    old=group(rows('../spans.tsv'),'scan')
    wide=group([row for row in rows('../context-only.tsv') if row['reason']=='wide context'],'scan')
    data=group(list(dict(index=i,**v) for i,v in enumerate(raw)),'scan')
    prov=[None]*len(raw);coverage=[];by_target=[];longs=[];lines=[];repeated={'75A':'77A','92A':'93B','99A':'101A','100D':'reverse opening'}
    for n in map(str,range(61,105)):
        if n not in dev:
            coverage.append({'scan':n,'status':'excluded test'});continue
        p=panels[n];shape=(int(p['bottom']),int(p['right']))
        before=union(shape,map(bounds,old[n]))
        these=[t for t in sites.values() if t['scan']==n]
        wanted=union(shape,(bounds(t) for t in these if t['target'] not in repeated))
        allsites=union(shape,(bounds(t) for t in these))
        rc=sorted({d['reader'] for d in data[n]});assert len(rc)==2
        masks={r:np.zeros(shape,dtype=bool) for r in rc}
        for v in data[n]:
            i=v['index'];f,j=names[i];k=v['line'].split('/')[0];x,y,X,Y=bounds(v)
            oldarea=count(section(before,bounds(v)))
            reason='repeat view / '+repeated[k] if k in repeated else 'wide context' if X-x>500 else 'local window'
            if reason=='local window':masks[v['reader']][y:Y,x:X]=True
            if v['gap_px']:
                sample=gap[(v['reader'],n)]
                assert v['gap_px']==sample['raw_width'] and sample['line']==v['line'] and sample['after']==v['order']
                if 'reject' in sample['review']:raw[i]['gap_px']='';raw[i]['status']='gap rejected / see gap-strips.csv'
            prov[i]=dict(output_row=i+2,source=f,source_row=j,target=k,crop=sites[k]['path'],scope=reason,prior_short_window_px=oldarea,outside_prior_px=(X-x)*(Y-y)-oldarea)
        a,b=masks.values();either=a|b
        for t in these:
            k=t['target'];box=bounds(t)
            assert Path(t['path']).is_file()
            with Image.open(t['path']) as im:
                x,y,X,Y=bounds(t,'crop_');assert im.size==(X-x,Y-y)
            counts=collections.Counter(v['reader'] for v in data[n] if v['line'].startswith(k+'/'))
            by_target.append(dict(**t,readers=' '.join(rc),records_a=counts[rc[0]],records_b=counts[rc[1]],held_apart=repeated.get(k,''),outside_short_windows_px=count(~section(either,box)) if k not in repeated else ''))
        for d in wide[n]:
            box=bounds(d)
            assert section(allsites,box).all(),(d,'not fully tasked')
            longs.append(dict(**keep(d,'scan reader line order x0 y0 x1 y1'),matched_targets=' '.join(t['target'] for t in these if all(max(l,L)<min(h,H) for l,L,h,H in zip(box[:2],bounds(t)[:2],box[2:],bounds(t)[2:]))),outside_both_px=count(~section(either,box)),inside_both_px=count(section(a,box)&section(b,box))))
        coverage.append(dict(scan=n,status='partial detail',panel=p['panel'],targets=' '.join(t['target'] for t in these),readers=' '.join(rc),observations=len(data[n]),local_windows=sum(prov[v['index']]['scope']=='local window' for v in data[n]),reviewed_target_px=count(allsites),nonrepeat_target_px=count(wanted),short_record_px=count(either&wanted),beyond_prior_boxes_px=count(either&wanted&~before),both_readers_px=count(a&b&wanted),unboxed_px=count(wanted&~either),long_windows=len(wide[n]),reports=' '.join(l['reports'] for l in ledger if l['reader'] in rc)))
    write('coverage.csv',coverage);write('targets.csv',by_target);write('wide-interiors.csv',longs)
    write('provenance.csv',prov);write('observations.tsv',raw)
    for r in ledger:
        for l,items in group([d for d in raw if d['reader']==r['reader']],'line').items():
            xx,yy,XX,YY=zip(*(bounds(d) for d in items))
            lines.append(dict(scan=items[0]['scan'],reader=r['reader'],line=l,x0=min(xx),y0=min(yy),x1=max(XX),y1=max(YY),windows=len(items)))
    write('lines.tsv',lines)
    print(len(sites),len(raw),len(lines),len(longs),collections.Counter(d['scope'] for d in prov))
    print({k:sum(d.get(k,0) for d in coverage) for k in coverage[0] if k.endswith('_px')})
    print('wide windows with no local rectangle',sum(d['outside_both_px']==(int(d['x1'])-int(d['x0']))*(int(d['y1'])-int(d['y0'])) for d in longs))
if __name__=='__main__':collect()
