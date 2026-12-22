from sources import *
from collections import defaultdict, Counter
supplement={"05":[121],"06":[121],"09":[128,130,131,132],"10":[132,131,130,128]}
fields='scan panel reader line order x0 y0 x1 y1 observed alternatives gap_px status'.split()
def save(name,headers,rows):
    with (here/name).open('w',newline='') as f:
        w=csv.writer(f,delimiter='\t' if name.endswith('.tsv') else ',',lineterminator='\n')
        w.writerow(headers)
        w.writerows(rows)
def area(boxes):
    xs=sorted(set(x for a,b,c,d in boxes for x in (a,c)))
    result=0
    for x,z in zip(xs,xs[1:]):
        top=0
        for y,w in sorted((b,d) for a,b,c,d in boxes if a<=x and c>=z):
            result+=(z-x)*max(0,w-max(top,y))
            top=max(w,top)
    return result
def bbox(row):return tuple(int(row[x]) for x in ('x0','y0','x1','y1'))
def union(rows):
    x,y,z,w=zip(*(bbox(r) for r in rows))
    return min(x),min(y),max(z),max(w)
allrows=[]
ledger=[]
byrun=defaultdict(list)
perpanel=defaultdict(lambda:defaultdict(list))
for r,scans in assign.items():
    for batch,suffix in enumerate(['','2','3']+(['4'] if r in supplement else []),1):
        actual=supplement[r] if batch==4 else scans
        name=f'{r}/spans{suffix}.tsv'
        note=f'{r}/notes{suffix}.md'
        data=csv.DictReader((here/name).read_text().splitlines(),delimiter='\t')
        assert (here/note).is_file() and data.fieldnames==fields,(name,data.fieldnames)
        rows=list(data)
        ledger.append([r,'r'+r,'low','none','inherited',' '.join(map(str,actual)), batch,['instructions.md','batch2.md','batch3.md','batch4.md'][batch-1],'returned',note,name,len(rows)])
        for row in rows:
            assert len(row)==13 and None not in row.values() and row['reader']==r and row['observed'],(name,row)
            s=int(row['scan'])
            assert s in actual and row['panel'] in [p['panel'] for p in panels[s]],(name,row)
            a,b,c,d=bbox(row)
            assert 0<=a<c<=int(index[s]['width']) and 0<=b<d<=int(index[s]['height']),(name,row)
            assert not row['gap_px'] or row['gap_px'].isdigit(),(name,row)
            byrun[s,row['panel'],r,batch,row['line']].append(row)
            perpanel[s,row['panel']][r].append((a,b,c,d))
            allrows.append(row)
keys=Counter(tuple(row[k] for k in ('scan','panel','reader','line','order')) for row in allrows)
assert max(keys.values())==1,[k for k,v in keys.items() if v>1]
save('ledger.csv','reader agent effort fork model ordered_scans batch brief status report records spans'.split(),ledger)
save('spans.tsv',fields,([r[k] for k in fields] for r in allrows))
lines=[]
gaps=[]
for key,rows in sorted(byrun.items()):
    orders=[int(a['order']) for a in rows]
    assert orders==list(range(1,len(rows)+1)),(key,orders)
    lines.append([*key,*union(rows),len(rows)])
    for i,a in enumerate(rows):
        if not a['gap_px']:continue
        axis='unresolved'
        if i+1<len(rows):
            x,y,z,w=bbox(a)
            u,v,t,h=bbox(rows[i+1])
            axes={'+x':u-z,'+y':v-w,'-x':x-t,'-y':y-h}
            matching=[k for k,v in axes.items() if v==int(a['gap_px'])]
            if len(matching)==1:axis=matching[0]
        gaps.append([*key,a['order'],a['gap_px'],axis])
save('lines.tsv','scan panel reader batch line x0 y0 x1 y1 spans'.split(),lines)
save('gap-audit.tsv','scan panel reader batch line order gap_px exact_following_box_projection'.split(),gaps)
remaining={int(a):b for a,b in (line.split(' ',1) for line in (here/'remaining.txt').read_text().splitlines())}
panelout=[]
out=[]
for s in split:
    if s not in dev:
        out.append([s,'excluded test','','','','','','','','','','','unseen','',''])
        continue
    ids=[r for r,l in assign.items() if s in l]
    totals=[0]*7
    for p in panels[s]:
        m=perpanel[s,p['panel']]
        assert set(m)==set(ids),(s,p,m.keys())
        a,b=[m[i] for i in ids]
        volume=(int(p['right'])-int(p['left']))*(int(p['bottom'])-int(p['top']))
        left,right=int(p['left']),int(p['right'])
        clipped=[[(max(left,x),y,min(right,z),w) for (scan,_),groups in perpanel.items() if scan==s for x,y,z,w in groups[i] if x<right and z>left] for i in ids]
        ua,ub=map(area,clipped)
        both=area(clipped[0]+clipped[1])
        panelout.append([s,p['panel'],*ids,len(a),len(b),ua,ub,ua+ub-both,both,volume-both])
        totals=[x+y for x,y in zip(totals,[len(a),len(b),ua,ub,ua+ub-both,both,volume-both])]
    px=int(index[s]['width'])*int(index[s]['height'])
    assert totals[-1]+totals[-2]==px,s
    out.append([s,'partial',' '.join(p['panel'] for p in panels[s]),*ids,*totals,remaining[s],'../../../'+index[s]['file'],' '.join(f'{r}/notes{i}.md' for r in ids for i in (['','2','3']+(['4'] if s in supplement.get(r,[]) else [])))])
cols='reader_a reader_b spans_a spans_b boxes_a_px2 boxes_b_px2 common_px2 either_px2 outside_px2'.split()
save('panels.csv',['scan','panel',*cols],panelout)
save('coverage.csv',['scan','status','panels',*cols,'remaining','source','reports'],out)
save('reader-index.csv','reader scan panel batch runs spans gaps'.split(),([r,s,p,b,len(ln),sum(v[-1] for v in ln),sum(g[0:4]==[s,p,r,b] for g in gaps)] for (s,p,r,b),ln in sorted(((k,[l for l in lines if tuple(l[:4])==k]) for k in {tuple(l[:4]) for l in lines}))))
print(len(allrows),'spans',len(lines),'runs',len(gaps),'gaps',Counter(a[-1] for a in gaps))
