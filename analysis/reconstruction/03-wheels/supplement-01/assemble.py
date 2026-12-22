from prepare import *
from geometry import rectangles,measures
from collections import defaultdict, Counter
header='scan panel reader line order x0 y0 x1 y1 observed alternatives gap_px status'.split()
def bounds(r):return tuple(int(r[k]) for k in ('x0','y0','x1','y1'))
def union(rs):
    x,y,z,w=zip(*(bounds(r) for r in rs))
    return min(x),min(y),max(z),max(w)
assigned={int(r['scan']):(r['reader_a'],r['reader_b']) for r in coverage}
boxes=defaultdict(list)
for row in read('../spans.tsv','\t'):
    s=int(row['scan'])
    assert s in eligible
    boxes[s].append((bounds(row),1<<assigned[s].index(row['reader'])))
runs=defaultdict(list)
rows=[]
ledger=[]
passcounts=Counter()
lines=[]
gaps=[]
repeated_rows=[]
def join(nums):return ' '.join(map(str,nums))
for reader,batch,order in assignments():
    base=f'{reader}/{batch}'
    data=read(base+'.tsv','\t')
    assert (work/(base+'.md')).exists()
    actual=[]
    for r in data:
        assert list(r)==header and None not in r.values(),(base,r)
        s=int(r['scan'])
        assert s in order and r['reader']==reader and r['observed'].strip(),(base,r)
        assert r['panel'] in reg[s]['panels'].split(),(base,r)
        if s not in actual:actual.append(s)
        a,b,c,d=bounds(r)
        assert 0<=a<c<=int(reg[s]['width']) and 0<=b<d<=int(reg[s]['height']),(base,r)
        if repeated(r):
            repeated_rows.append([r[k] for k in header])
            continue
        boxes[s].append(((a,b,c,d),4<<assigned[s].index(reader)))
        rows.append([r[k] for k in header])
        runs[s,r['panel'],reader,batch,r['line']].append(r)
        passcounts[s,r['panel'],reader]+=1
    brief='brief.md' if batch=='A' else 'coils.md' if batch=='H' and reader in ('07','08') else 'inner.md' if batch=='H' and reader in ('09','10') else batch+'.md'
    ledger.append([reader,'r'+reader,'low','resumed','inherited',batch,join(order),join(actual),len(data),base+'.md',base+'.tsv',sum(repeated(x) for x in data),'returned',brief])
seen=set()
for k,rs in sorted(runs.items()):
    for i,r in enumerate(rs):
        key=k[:3]+(k[-1],r['order'])
        assert key not in seen,key
        seen.add(key)
        assert int(r['order'])==i+1,(key,i)
        if not r['gap_px']:continue
        g=int(r['gap_px'])
        matching=[]
        if i+1<len(rs):
            x,y,z,w=bounds(r)
            u,v,t,h=bounds(rs[i+1])
            matching=[k for k,d in [('+x',u-z),('-x',x-t),('+y',v-w),('-y',y-h)] if d==g]
        gaps.append([*k,i+1,g,' '.join(matching) or 'check notes'])
    lines.append([*k,len(rs),*union(rs),*bounds(rs[0]),*bounds(rs[-1])])
table('new-spans.tsv',header,rows)
table('revisited.tsv',header,repeated_rows)
assert len(repeated_rows)==10
from overlaps import overlap
table('overlaps.tsv','scan panel reader batch line spans x0 y0 x1 y1 same_reader_prior_px2 run_px2 nearby_prior_ids',overlap(runs))
table('ledger.csv','reader agent effort context model batch assigned_order scans_with_new_spans spans report records earlier_row_spans status brief',ledger)
table('runs.tsv','scan panel reader batch line spans x0 y0 x1 y1 first_x0 first_y0 first_x1 first_y1 last_x0 last_y0 last_x1 last_y1',lines)
table('gap-audit.tsv','scan panel reader batch line order gap_px matching_projections',gaps)
panelout=[]
scanout=[]
totals=defaultdict(Counter)
span_counts=Counter()
with (work/'regions.tsv').open('w') as f:
    print('scan panel x0 y0 x1 y1 earlier supplement'.replace(' ','\t'),file=f)
    for p in navigation:
        s=int(p['scan'])
        name=p['panel']
        a,b=assigned[s]
        size=tuple(int(p[k]) for k in ('left','top','right','bottom'))
        hist=Counter()
        for x,y,z,w,m in rectangles(size,boxes[s]):
            hist[m]+=(z-x)*(w-y)
            label=['-',a,b,'both']
            print(s,name,x,y,z,w,label[m&3],label[m>>2],sep='\t',file=f)
        assert sum(hist.values())==(size[2]-size[0])*(size[3]-size[1])
        totals[s]+=hist
        one,two=passcounts[s,name,a],passcounts[s,name,b]
        span_counts[s,a]+=one
        span_counts[s,b]+=two
        panelout.append([s,name,a,b,one,two,*measures(hist)])
cols='a b spans_a spans_b earlier_px2 new_a_only_px2 new_b_only_px2 new_both_px2 revisited_px2 added_px2 added_both_px2 outside_px2'.split()
table('paired-coverage.csv',['scan','panel',*cols],panelout)
for v in coverage:
    s=int(v['scan'])
    if s not in eligible:
        scanout.append([s,'excluded test',*['']*len(cols),'unseen'])
        continue
    a,b=assigned[s]
    metrics=measures(totals[s])
    assert metrics[0]==int(v['either_px2']),s
    files=[l[9] for l in ledger if str(s) in l[6].split()]
    scanout.append([s,'partial' if files else 'no additional detail',a,b,span_counts[s,a],span_counts[s,b],*metrics,' '.join(files)])
table('coverage.csv',['scan','status',*cols,'reports'],scanout)
print(len(rows),'spans',len(lines),'runs',len(ledger),'reports',len(gaps),'gaps',Counter(g[-1] for g in gaps))
print('areas',measures(sum(totals.values(),Counter())))
print('record order vs assignment',[(r[0],r[5:8]) for r in ledger if r[6]!=r[7]])
