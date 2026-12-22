"""Reconcile independent notes, render 01 interchange and freeze test locations."""
import csv,math
from collections import defaultdict
from pathlib import Path
from PIL import Image,ImageDraw
from geometry import strip
base=Path(__file__).resolve().parent
team=base.parent
coord=team.parent/'coordination'
def read(path):
    with path.open(newline='') as f: return list(csv.DictReader(f))
def save(name,fields,rows):
    with (base/name).open('w',newline='') as f:
        out=csv.DictWriter(f,fields.split(','))
        out.writeheader()
        out.writerows(rows)
panels=defaultdict(list)
for r in read(coord/'reserve.csv'): panels[int(r['scan'])].append(r)
sources={int(r['order']):r for r in read(team/'../../../index.csv') if int(r['order']) in panels}
groups={int(r['scan']):r['group'] for r in read(coord/'split.csv') if r['split']=='reserve'}
def parse():
    notes=defaultdict(lambda:[[],[]])
    for path in sorted((base/'readers').glob('*.txt')):
        for line,txt in enumerate(path.read_text().splitlines(),1):
            if not txt.strip():continue
            n,k,rest=txt.split(maxsplit=2)
            n=int(n)
            assert n in panels
            obs=dict(key=f'{path.stem}:{line}',kind=k,scan=n)
            if k=='page':
                obs.update(note=rest)
            else:
                x,y,a,b,t,note=rest.split(maxsplit=5)
                obs.update(coords=tuple(map(int,(x,y,a,b))),t='' if t=='?' else int(t)%360,note=note)
                assert k in {'box','unsure','unseen','ring'}
            notes[n][int(path.stem[1])-1].append(obs)
    return notes
def shared(a,b):
    if 'ring' in (a['kind'],b['kind']):
        return int(a['kind']==b['kind'] and abs(a['coords'][2]-b['coords'][2])<100)
    x,y,r,s=a['coords']
    i,j,k,l=b['coords']
    h=max(0,min(s,l)-max(y,j))*max(0,min(r,k)-max(x,i))
    return h/min((r-x)*(s-y),(k-i)*(l-j))
def delta(a,b):
    return abs((a['t']-b['t']+180)%360-180) if '' not in (a['t'],b['t']) else 180
def compare(n,pair):
    for seq,other in (pair,pair[::-1]):
        for a in seq:
            if a['kind']=='page':continue
            hits=[b for b in other if b['kind']!='page' and shared(a,b)>.4]
            reason=''
            if not hits: reason='alone'
            elif seq is pair[0]:
                if not any(b['kind']==a['kind'] for b in hits):reason='state'
                elif min(delta(a,b) for b in hits)>8 and not (a['t']=='' and any(b['t']=='' for b in hits)):reason='turn'
            if reason:
                print(n,reason,a['key'],a['kind'],*a['coords'],a['t'],a['note'][:38],'|',','.join(b['key']+' '+str(b['t']) for b in hits))
if __name__=='__main__':
    for n,pair in sorted(parse().items()):
        if all(any(a['kind']=='page' for a in seq) for seq in pair):
            print(n,*map(len,pair))
            compare(n,pair)

def panel_for(n,box):
    x,y,a,b=box
    return '|'.join(p['panel'] for p in panels[n] if int(p['left'])<a and int(p['right'])>x and int(p['top'])<b and int(p['bottom'])>y)
def evidence(a):
    t=a['t']
    return f"{a['key']} {a['kind']} {t if t!='' else '?'}° {a['note']}"
def coincident(a,b):
    if 'ring' in (a['kind'],b['kind']):return False
    def area(a):
        x,y,r,s=a['coords']
        return (r-x)*(s-y)
    return shared(a,b)>.6 and min(area(a),area(b))>.5*max(area(a),area(b))

def match(a,b):
    return shared(a,b)>.4 and (a['kind'] in ('box','ring'))==(b['kind'] in ('box','ring'))
def reconcile(n,pair):
    from decisions import primary,skip,extra,uncertain,dups
    seq,other=pair[::(-1 if primary.get(n,1)==2 else 1)]
    seq=[a for a in seq if a['kind']!='page']
    other=[a for a in other if a['kind']!='page']
    for a in seq+other:
        key=a['key']
        if key in skip:continue
        hits=[b for b in (other if a in seq else seq) if match(a,b)]
        if a in other and key not in extra and (hits or any(coincident(a,b) for b in seq)):continue
        kind='ring' if a['kind']=='ring' else 'box'
        t=a['t']
        normal=a['kind'] in ('box','ring') and hits and t!='' and min(delta(a,b) for b in hits)<30
        state='inspected' if normal else 'unresolved'
        if a['kind']=='unseen' or any(b['kind']=='unseen' for b in hits):
            state='obscured'
        if key in uncertain:state='unresolved'
        if key=='c1:48':state='obscured'
        if not hits: hits=[b for b in (other if a in seq else seq) if shared(a,b)>.4]
        alternative=' | '.join(evidence(b) for b in hits) or 'No second location aligned. See separate page accounts.'
        geom={}
        if kind=='box':
            box=a['coords']
            near=[b['coords'] for b in hits if coincident(a,b) and shared(a,b)>.84]
            if len(near)==1:
                box=tuple((min if i<2 else max)(u,v) for i,(u,v) in enumerate(zip(box,near[0])))
            # Narrow oblique crops put fine tips against white corners. Keep the
            # same guard on all isolated turns between figures in these two scans.
            if n in (133,134) and a['kind']=='box' and key not in dups:
                x,y,r,s=box
                box=(x-16,y-16,r+16,s+16)
            if key=='e1:35':
                alternative=evidence(next(b for b in other if b['key']=='e2:29'))+' | '+alternative
            if key=='e1:53':
                box=(0,488,49,1258)
            if key=='c2:5':
                box=(0,1216,76,2255)
                alternative=evidence(pair[0][3])
            if key=='c2:42':
                box=(360,1180,453,2055)
                alternative=evidence(pair[0][0])
        else:
            x,y,r,h=a['coords']
            h=max([65,h]+[b['coords'][3] for b in hits])
            edge=r+h+40
            box=(x-edge,y-edge,x+edge,y+edge)
            geom=dict(cx=x,cy=y,radius=r,halfheight=h,overlap=96)
        yield dict(kind=kind,ccw=t,state=state,basis=evidence(a),alternative=alternative,
                   panel=panel_for(n,box),duplicate=dups.get(key,''),**dict(zip(('x0','y0','x1','y1'),box)),**geom)

def build(refresh=None):
    from decisions import repeats
    notes=parse()
    regions=[]
    scans=[]
    selection=[]
    for p in ('views','overlays'): (base/p).mkdir(exist_ok=True)
    for n in sorted(panels):
        info=sources[n]
        sid=f's{n:03}'
        src='../../../'+info['file']
        im=Image.open(team/src)
        w,h=im.size
        overview=im.resize((w//3,h//3))
        draw=ImageDraw.Draw(overview)
        rows=[]
        for seq in notes[n]:
            assert sum(a['kind']=='page' for a in seq)==1,n
        method=' | '.join(a['key']+' '+a['note'] for seq in notes[n] for a in seq if a['kind']=='page')
        meta=dict(scan=n,image_id=info['image_id'],source=src)
        for i,row in enumerate(reconcile(n,notes[n]),1):
            ident=f'{sid}-{i:03}'
            x,y,r,s=box=[row[k] for k in ('x0','y0','x1','y1')]
            assert 0<=x<r<=w and 0<=y<s<=h and row['panel'],(ident,box)
            row.update(meta,id=ident,parent_id=sid)
            color={'inspected':'#00699f','unresolved':'#ba4100','unexamined':'#e20077','obscured':'#781480'}[row['state']]
            if row['kind']=='ring':
                row.update(width=round(math.tau*row['radius'])+2*row['overlap'],height=2*(row['halfheight']+40))
                view=strip(im,row)
                for radius in (row['radius']-row['halfheight'], row['radius']+row['halfheight']):
                    a,b=row['cx'],row['cy']
                    draw.ellipse(((a-radius)/3,(b-radius)/3,(a+radius)/3,(b+radius)/3),outline=color,width=2)
            else:
                view=im.crop(box).rotate(row['ccw'] or 0,Image.Resampling.BICUBIC,expand=True,fillcolor='white')
                draw.rectangle((x/3,y/3,(r-1)/3,(s-1)/3),outline=color,width=2)
            draw.text((min(x/3,w//3-22),max(0,y/3-12)),str(i),fill=color,stroke_width=1,stroke_fill='white')
            row.update(view='',width=view.width,height=view.height)
            if row['state']!='unexamined':
                row['view']=f'private/views/{ident}.png'
                if refresh is None or n in refresh:view.save(team/row['view'])
            rows.append(row)
        overlay=f'private/overlays/{sid}.png'
        if refresh is None or n in refresh:overview.save(team/overlay)
        scans.append(dict(meta,id=sid,panel=panel_for(n,(0,0,w,h)),width=w,height=h,method=method,overlay=overlay,duplicate=' '.join(filter(None,[repeats.get(n,''),'See flagged neighbouring exposure(s).' if any(r['duplicate'] for r in rows) else '']))))
        regions.extend(rows)
        for p in panels[n]:
            eligible=sorted([a for a in rows if a['state']=='inspected' and int(p['left'])<=(a['x0']+a['x1'])/2<int(p['right']) and int(p['top'])<=(a['y0']+a['y1'])/2<int(p['bottom'])],key=lambda a:(a['y0'],a['x0'],a['id']))
            used=set()
            for rule,pool in [('first',eligible),('curve',[a for a in eligible if a['kind']=='ring']),('secondary',sorted([a for a in eligible if a['kind']=='box'],key=lambda a:(-(a['x1']-a['x0'])*(a['y1']-a['y0']),a['id'])))]:
                if not pool and rule!='first':continue
                a=pool[0] if pool else None
                if a and a['id'] in used:continue
                if a: used.add(a['id'])
                selection.append(dict(scan=n,image_id=info['image_id'],panel=p['panel'],group=groups[n],stratum='layout' if groups[n] in ('G133','G167') else 'ordinary',rule=rule,id=a['id'] if a else '',quarantine=a['duplicate'] if a else 'absent'))
    save('regions.csv','id,scan,image_id,panel,parent_id,kind,state,x0,y0,x1,y1,ccw,alternative,basis,source,view,width,height,cx,cy,radius,halfheight,overlap,duplicate',regions)
    save('scans.csv','id,scan,image_id,panel,width,height,source,overlay,method,duplicate',scans)
    save('selection.csv','scan,image_id,panel,group,stratum,rule,id,quarantine',selection)
