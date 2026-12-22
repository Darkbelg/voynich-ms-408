"""Build development from local Yale TIFFs and frozen independent notes."""
from pathlib import Path
import math, csv, re, hashlib, sys, os
from collections import defaultdict
import numpy as np
from PIL import Image, ImageDraw
from geometry import to_source, to_view
from compare import compare
from layout_coverage import coverage
from arcs import cut,extent
from spiral import make as make_spiral

home=Path(__file__).resolve().parent
os.chdir(home)
def read(path):
    with open(path, newline='', encoding='utf-8-sig') as f:
        return list(csv.DictReader(f))

def write(path, rows):
    with open(path,'w', newline='', encoding='utf8') as f:
        w=csv.DictWriter(f, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)

panels=defaultdict(list)
for row in read('../coordination/development.csv'):
    panels[int(row['scan'])].append((row['panel'], tuple(int(row[k]) for k in ('left','top','right','bottom'))))
index={int(row['order']):row for row in read('../../../index.csv') if int(row['order']) in panels}
assert len(index)==181
output=Path('development')
def names(n,box):
    x,y,r,b=box
    return '|'.join(name for name,(u,v,s,t) in panels[n] if x<s and y<t and r>u and b>v)

def notes(directory):
    items=defaultdict(list)
    pages=defaultdict(list)
    for path in sorted(Path(directory).glob('*.txt')):
        for line_num, line in enumerate(path.read_text().splitlines(),1):
            if not line.strip() or line.startswith('#'): continue
            n,kind,body=line.split(maxsplit=2)
            n=int(n)
            assert n in index
            key=f'{path}:{line_num}'
            if kind=='page':
                pages[n].append(f'{key} {body}')
                continue
            assert kind in ('box','ring','unsure','unseen','obscured'), (key,line)
            *coords,angle,basis=body.split(maxsplit=5)
            items[n].append((key,kind,tuple(map(int,coords)),'' if angle=='?' else int(angle)%360,basis))
    return items,pages

def render_ring(data,row):
    """Bilinear interpolation in 64-row slices, white off frame."""
    w,h=row['width'],row['height']
    out=np.full((h,w,3),255,np.uint8)
    for top in range(0,h,64):
        v=np.arange(top,min(top+64,h))[:,None]+.5
        u=np.arange(w)[None,:]+.5
        x,y=to_source(row,u,v)
        ok=(x>=0)&(y>=0)&(x<data.shape[1])&(y<data.shape[0])
        x=(x-.5).clip(0,data.shape[1]-1)
        y=(y-.5).clip(0,data.shape[0]-1)
        i,j=x.astype(int),y.astype(int)
        a,b=(x-i)[...,None],(y-j)[...,None]
        ii,jj=np.minimum(i+1,data.shape[1]-1),np.minimum(j+1,data.shape[0]-1)
        val=((1-a)*data[j,i]+a*data[j,ii])*(1-b)+((1-a)*data[jj,i]+a*data[jj,ii])*b
        out[top:top+len(v)][ok]=np.rint(val[ok]).astype(np.uint8)
    return Image.fromarray(out)

dup=re.compile(r'duplic|repeat(?:s|ed)? (?:from|of|in |on |near |at |scan|exposure|edge|view|gutter|facing|fragment|[0-9])|re.?expos|facing (?:page|leaf)|adjacent (?:page|leaf)|underlying (?:page|leaf)|other (?:leaf|page)|opposite (?:page|leaf)|reappear|also (?:on|in|visible)|same (?:ink|marks|drawing|text)|sliver|gutter fragment|counterpart',re.I)
repeats=read('repeats.csv')
repeat_links={r['id']:r['related'] for r in repeats}
def region(scan,number,item,im,data,draw,scale,cache,refs):
    key,kind,coords,ccw,basis=item
    w,h=im.size
    state={'unsure':'unresolved','unseen':'unexamined','obscured':'obscured'}.get(kind,'unresolved' if ccw=='' else 'inspected')
    ring=kind=='ring'
    cx=cy=radius=halfheight=overlap=''
    if ring:
        cx,cy,radius,halfheight=coords
        assert ccw in ('',0,180) and radius>halfheight>0, item
        band=min(radius-1,halfheight+75)
        outer=radius+band
        coords=(cx-outer,cy-outer,cx+outer,cy+outer)
        overlap=min(160,round(math.pi*radius/2))
    x,y,r,b=coords
    box=x,y,r,b=max(x,0),max(y,0),min(w,r),min(h,b)
    assert x<r and y<b,(key,box)
    label=f"{scan['id']}-{number:03}"
    path=output/'views'/f'{label}.png'
    d='possible repeated exposure, see basis' if dup.search(basis) or (ring and not (0<=cx<w and 0<=cy<h)) else ''
    if label in repeat_links:
        d=('probable partial exposure of ' if label=='s122-019' else 'partial exposure of ')+repeat_links[label]
    if re.search(r'underlying sheet|clipped neighbouring|left sheet|adjoining (?:sheet|leaf)|re.appear|already visible|re.expos',basis,re.I):
        d=d or 'check underlying sheet'
    row=dict(id=label,scan=scan['scan'],image_id=scan['image_id'],panel=names(scan['scan'],box),
        parent_id=scan['id'],kind='ring' if ring else 'box',state=state,x0=x,y0=y,x1=r,y1=b,ccw=ccw,
        alternative='facing open' if ccw=='' else 'half-turn retained for comparison' if state=='unresolved' else 'see basis and second pass',
        basis=f'{key} {basis}',source=scan['source'],view=str(path),width='',height='',cx=cx,cy=cy,
        radius=radius,halfheight=halfheight,overlap=overlap,duplicate=d)
    if state=='unexamined':
        row['view']=''
    elif cache.get(label,{}).get('basis')==row['basis'] and path.exists() and all(str(row[k])==cache[label][k] for k in ('x0','y0','x1','y1','ccw','cx','cy','radius','halfheight')):
        row.update(width=int(cache[label]['width']),height=int(cache[label]['height']))
    else:
        if ring:
            row.update(width=round(2*math.pi*radius)+2*overlap,height=2*band)
            view=render_ring(data,row)
        else:
            view=im.crop(box).rotate(ccw or 0,Image.Resampling.BICUBIC,expand=True,fillcolor='white')
            row.update(width=view.width,height=view.height)
        view.save(path,compress_level=1)
    if label in refs:
        row['alternative']=' | '.join(f"{key} ccw {turn if turn!='' else '?'} {link}" for key,turn,_,link in refs[label])
        if any(delta!='' and delta>25 for _,_,delta,_ in refs[label]):
            row['state']=state='unresolved'
    if key.startswith('second/'):
        row['duplicate']=d=d if label in repeat_links else 'second-pass proposal, check against primary before counting'
        if state=='inspected' and kind!='ring':
            row['state']=state='unresolved'
    color={'unresolved':'#ed7300','unexamined':'#ee0049','inspected':'#00796f','obscured':'#9044aa'}[state]
    if d: color='#9044aa'
    if ring:
        a=radius
        start,end=extent(row)
        pts=[(cx+a*math.sin(math.radians(t)),cy-a*math.cos(math.radians(t))) for t in range(start,end+1)]
        draw.line([(round(u*scale),round(v*scale)) for u,v in pts],fill=color,width=2)
        x,y=pts[0]
    else:
        draw.rectangle(tuple(round(z*scale) for z in box),outline=color,width=2)
    draw.text((max(0,min(w-35,x))*scale,max(0,y)*scale),str(number),fill='white',stroke_width=1,stroke_fill=color)
    return row

def build(preview=False):
    items,pages=notes('notes')
    for n,more in notes('details')[0].items():
        items[n].extend(more)
    second,checks=notes('second')
    matches,refs=compare(items,second)
    output.mkdir(exist_ok=True)
    if not preview:
        assert set(checks)==set(index),set(index)-set(checks)
        write(output/'comparison.csv',matches)
        write(output/'repeats.csv',repeats)
        make_spiral(output,Path('../../../')/index[158]['file'])

    cachepath=output/'work.csv'
    cache={r['id']:r for r in read(cachepath)} if cachepath.exists() else {}
    if not preview: assert set(pages)==set(index), set(index)-set(pages)
    for folder in ('views','overlays','arcs'): (output/folder).mkdir(parents=True,exist_ok=True)
    scans=[]; regions=[]
    for n in sorted(pages):
        meta=index[n]
        src=Path('../../../')/meta['file']
        label=f's{n:03}'
        assert hashlib.sha256(src.read_bytes()).hexdigest()==meta['sha256']
        with Image.open(src) as original:
            im=original.convert('RGB')
        w,h=im.size
        assert (w,h)==(int(meta['width']),int(meta['height']))
        scale=min(1,2400/max(w,h))
        overlay=im.resize((round(w*scale),round(h*scale)),Image.Resampling.LANCZOS)
        draw=ImageDraw.Draw(overlay)
        method=' | '.join(pages[n]+checks[n])
        path=output/'overlays'/f'{label}.jpg'
        scan=dict(id=label,scan=n,image_id=meta['image_id'],panel=names(n,(0,0,w,h)),width=w,height=h,
            source=str(src),overlay=str(path),method=method,duplicate='check edge exposure in method' if dup.search(re.sub(r'[^.]*\bno\b[^.]*[.]','',method,flags=re.I)) else '')
        scans.append(scan)
        data=np.asarray(im) if any(i[1]=='ring' for i in items[n]) else None
        for number,item in enumerate(items[n],1):
            row=region(scan,number,item,im,data,draw,scale,cache,refs)
            regions.append(row)
            if row['duplicate']: scan['duplicate']='check flagged regions and method'
        overlay.save(path,quality=90)
        if n%10==0:print(n,len(regions),flush=True)
    if preview:
        write(cachepath,regions)
    else:
        write(output/'rings.csv',[cut(row,output) for row in regions if row['kind']=='ring'])
        write(output/'coverage.csv',list(coverage(scans,regions)))
        write(output/'scans.csv',scans)
        write(output/'regions.csv',regions)
        if cachepath.exists():cachepath.unlink()
    print(len(scans),len(regions))

if __name__=='__main__':build('--draft' in sys.argv)
