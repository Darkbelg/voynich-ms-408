"""Non-overlapping layout coverage, separate from overlapping occurrence boxes."""
from collections import defaultdict

def coverage(scans,regions):
    pages=defaultdict(list)
    for r in regions:
        if r['state']!='inspected' and r['kind']=='box':
            pages[r['scan']].append(r)
    for scan in scans:
        w,h=scan['width'],scan['height']
        issues=pages[scan['scan']]
        ys=sorted({0,h}|{r[k] for r in issues for k in ('y0','y1')})
        for y,b in zip(ys,ys[1:]):
            active=[r for r in issues if r['y0']<=y<r['y1']]
            xs=sorted({0,w}|{r[k] for r in active for k in ('x0','x1')})
            for x,t in zip(xs,xs[1:]):
                here=[r for r in active if r['x0']<=x<r['x1']]
                status=next((key for key in ('unexamined','obscured','unresolved') if any(r['state']==key for r in here)),'inspected')
                yield dict(scan=scan['scan'],image_id=scan['image_id'],x0=x,y0=y,x1=t,y1=b,state=status,
                    level='layout only',basis='|'.join(r['id'] for r in here) or scan['id'])
