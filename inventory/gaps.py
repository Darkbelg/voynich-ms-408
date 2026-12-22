"""Locate concentrated groups of dark patches beyond the readers' regional boxes."""
from panels import *
from collections import Counter, defaultdict

areas=defaultdict(list)
for row in csv.DictReader(open(root/'regions.csv')):
    areas[int(row['scan'])].append(tuple(map(int,row['area'].split(','))))
with open(root/'outside_regions.csv','w') as f:
    out=csv.writer(f)
    out.writerow(['scan','image_id','panel','left','top','right','bottom','centres','component32','status'])
    for n,s in scans.items():
        cells=defaultdict(list)
        for row in csv.DictReader(open(root/f'traces/{n:03}.csv')):
            if row['contrast']!='32' or not row['shape']: continue
            l,t,w,h=(int(row[k]) for k in ('x','y','width','height'))
            x,y=l+w//2,t+h//2
            if any(a<=x<c and b<=y<d for a,b,c,d in areas[n]):continue
            cells[at(n,x,y),x//400*400,y//320*320].append(row['component'])
        bounds=dict(panels(n))
        for (k,x,y),ids in sorted(cells.items(),key=lambda z:-len(z[1])):
            a,b,c,d=bounds[k]
            out.writerow([n,s['image_id'],k,max(a,x),max(b,y),min(c,x+400),min(d,y+320),len(ids),' '.join(ids),'automatic only, outside reader region boxes'])

# Reproduce the two ordered lists used for the lead's follow-up. Keep the
# readers' original areas and counts immutable, even after looking at a tile.
cells=list(csv.DictReader(open(root/'outside_regions.csv')))
common={r['key'].split('.')[0] for r in csv.DictReader(open(root/'inventory.csv')) if r['id']<='F24' and '.' in r['key']}
for n in scans:
    d={r['component'] for r in csv.DictReader(open(root/f'traces/{n:03}.csv')) if r['contrast']=='32' and r['shape'] in common}
    for c in cells:
        if int(c['scan'])==n:c['hits']=len(d.intersection(c['component32'].split()))
selected=[]
for method in ('centres','hits'):
    seen=set()
    for r in sorted(cells,key=lambda r:-int(r[method])):
        if r['scan'] in seen or r in selected:continue
        seen.add(r['scan']);selected.append(r)
        if len(seen)==24:break
with open(root/'gap_selection.csv','w') as f:
    w=csv.DictWriter(f,fieldnames=selected[0].keys());w.writeheader();w.writerows(selected)
