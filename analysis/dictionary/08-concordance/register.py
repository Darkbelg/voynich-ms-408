"""Address every imported run and area, without assigning any sign identities."""
import csv
import json
from atlas import HERE

pages=json.loads((HERE/'atlas.js').read_text()[12:-2])
records=json.loads((HERE/'readings.js').read_text()[11:-2])['records']

def overlaps(recs,b):
    x,y,u,v=b
    return ' '.join(r['id'] for r in recs if r['b'][0]<u and r['b'][2]>x and r['b'][1]<v and r['b'][3]>y)

with (HERE/'ink-runs.csv').open('w',newline='') as runs,(HERE/'areas.csv').open('w',newline='') as areas:
    wr=csv.writer(runs)
    wr.writerow('scan folio link area guide_id run_in_guide x0 y0 x1 y1 view_left view_right flags overlapping_guides intersecting_detail_boxes'.split())
    wa=csv.writer(areas)
    wa.writerow('scan folio link area kind state x0 y0 x1 y1 counterclockwise guides runs duplicate view intersecting_detail_boxes'.split())
    total=0
    outside=0
    for p in pages:
        n=p['n']
        recs=[r for r in records[str(n)] if r['phase']!='context' and r['family']!='surface']
        guides=json.loads((HERE/f'guides/{n}.js').read_text().split('=',1)[1][:-2])
        for z in p['regions']:
            key=z['id']
            url=f'index.html#{n}/{key}'
            area=guides[key]
            assert len(area)==z['lines'] and sum(len(g[2]) for g in area)==z['runs']
            wa.writerow([n,p['label'],url,key,z['kind'],z['state'],*z['b'],z['turn'],z['lines'],z['runs'],z['duplicate'],z['view'],overlaps(recs,z['b'])])
            for i,(ident,path,body) in enumerate(area,1):
                for j,(a,b,x,y,u,v,flags,other) in enumerate(body,1):
                    assert 0<=a<b<=z['w'] and 0<=x<u<=p['w'] and 0<=y<v<=p['h']
                    links=overlaps(recs,[x,y,u,v])
                    wr.writerow([n,p['label'],f'{url}/{i}/{j}',key,ident,j,x,y,u,v,a,b,' '.join(flags),' '.join(other),links])
                    total+=1
                    outside+=not links
print(total,'run addresses,',outside,'outside all detail boxes')
