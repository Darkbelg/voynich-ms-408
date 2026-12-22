from pathlib import Path
import math,csv,json,random,hashlib
from collections import defaultdict, Counter
from PIL import Image,ImageDraw,ImageFont
here=Path(__file__).resolve().parent
team=here.parent
D=team.parent
root=D.parents[1]
dev=D/'04-families/development'
def rows(p):return list(csv.DictReader(p.open()))
def records(p):return [json.loads(a) for a in p.open()]
def dump(p,data):
    with p.open('x') as out:
        for a in data:print(json.dumps(a),file=out)
def box(a):return [int(a[k]) for k in ('x0','y0','x1','y1')]
def ratio(b):return (b[2]-b[0])/(b[3]-b[1])
groups={int(a['scan']):a['group'] for a in rows(D/'coordination/split.csv')}
src={int(a['order']):a for a in rows(root/'index.csv')}
regs={a['id']:a for a in rows(here/'regions.csv')}
def make_key():
    rng=random.Random(4081705)
    results=records(here/'predictions04.jsonl')
    queries=records(here/'queries04.jsonl')
    assert len(queries)==len(results)==64
    blocked={a.split('\t')[0] for a in (dev/'padding.tsv').open()}
    pool=defaultdict(lambda:defaultdict(dict))
    total=0
    with (dev/'catalogue.tsv').open() as f:
        next(f)
        for line in f:
            a=line.rstrip('\n').split('\t')
            if a[-2] or a[0] in blocked:continue
            total+=1
            r=(int(a[11])-int(a[9]))/(int(a[12])-int(a[10]))
            bygroup=pool[a[4]][r]
            g=groups[int(a[1])]
            if g not in bygroup or a[0]<bygroup[g][0]:bygroup[g]=a
    assert total==702910
    keys=[]; seen=set()
    def assign(q,left,options):
        for start in [0,5]:
            order=list(range(start,start+5))
            rng.shuffle(order)
            for pair,j in zip(options,order):
                pair.setdefault('judges',[]).append('j'+str(j))
        for pair in options:
            code=rng.randrange(100000,1000000)
            assert code not in seen
            seen.add(code)
            keys.append(dict(code=str(code),query=q,left=left,**pair))
    for q,r in zip(queries,results):
        assert q['id']==r['query_id'] and r['query_angle']==0
        if not r['hits']:continue
        hits=r['hits'][:3]
        assert len(hits)==3 and len(set(groups[h['scan']] for h in hits))==3
        forbidden={groups[h['scan']] for h in hits}|{groups[q['scan']]}
        scale=hits[0]['scale']
        ar=ratio(q['box'])
        best=min((abs(math.log(r/ar)),a[0],a) for r,vals in pool[scale].items() for g,a in vals.items() if g not in forbidden)
        a=best[2]
        decoy=dict(id=a[0],scan=int(a[1]),image_id=a[2],parent=a[3],scale=a[4],box=list(map(int,a[5:9])),rect=list(map(int,a[9:13])),angle=float(a[13]))
        opts=[dict(role=role,right=h,turn=turn) for role,h,turn in zip(['first','second','third','decoy','half'],hits+[decoy,hits[0]],[0,0,0,0,180])]
        left=dict(scan=q['scan'],box=box(regs[q['id']]),patch=q['source'],rect=q['box'])
        assign(q['id'],left,opts)
    reps=rows(here/'repeats.csv')
    def repeat(a):return dict(scan=int(a['scan']),box=box(a),rotate=int(a['ccw']))
    for a in reps:
        if a['role']!='partial':continue
        ref=next(b for b in reps if b['role']=='reference' and b['repeat']==a['repeat'])
        assign(a['repeat']+'-'+a['scan'],repeat(a),[dict(role='repeat',right=repeat(ref),turn=0)])
    rng.shuffle(keys)
    dump(here/'key.jsonl',keys)
    print(Counter(r['status'] for r in results),len(keys),Counter(j for a in keys for j in a['judges']))
def fit(out,im,slot):
    x,y,w,h=slot
    f=min(w/im.width,h/im.height,4)
    im=im.resize((max(1,round(im.width*f)),max(1,round(im.height*f))))
    out.paste(im,(x+(w-im.width)//2,y+(h-im.height)//2))
def render():
    maps={a['parent_id']:a for a in records(D/'02-components/development/regions.jsonl')}
    cards=here/'cards'
    cards.mkdir(exist_ok=True)
    font=ImageFont.load_default(size=15)
    keys=records(here/'key.jsonl')
    def part(a,turn,side):
        n=a['scan']
        x,y,X,Y=a['box']
        with Image.open(root/src[n]['file']) as im:
            xx,yy=max(0,x-125),max(0,y-88)
            c=im.crop((xx,yy,min(im.width,X+125),min(im.height,Y+88)))
            ImageDraw.Draw(c).rectangle((x-xx,y-yy,X-xx-1,Y-yy-1),outline='#2282b0',width=max(1,c.width//200))
            if 'rotate' in a:patch=im.crop(a['box']).rotate(a['rotate'],expand=True)
            else:
                p=here/a['patch'] if 'patch' in a else D/'02-components'/maps[a['parent']]['view']
                u,v,U,V=a['rect']
                with Image.open(p) as view:
                    assert 0<=u<U<=view.width and 0<=v<V<=view.height,(a,p,view.size)
                    patch=view.crop((u,v,U,V))
        if turn:patch=patch.rotate(turn,expand=True)
        return patch,c,f'{side}   {n}   ({x},{y})–({X},{Y})   {patch.width} × {patch.height}'
    for a in keys:
        dest=cards/a['code']
        if dest.with_suffix('.jpg').exists():continue
        card=Image.new('RGB',(960,382),'#f5f3ed')
        draw=ImageDraw.Draw(card)
        draw.text((8,5),a['code'],font=font,fill='#1d2953')
        for side,offset,k,turn in [('A',0,'left',0),('B',480,'right',a['turn'])]:
            patch,c,caption=part(a[k],turn,side)
            fit(card,patch,(offset+8,28,464,187))
            fit(card,c,(offset+8,244,464,134))
            draw.text((offset+15,221),caption,font=font,fill='#1d2953')
            patch.save(str(dest)+side+'.png')
        card.save(dest.with_suffix('.jpg'),quality=95)
    for j in range(10):
        folder=here/'blind'/f'j{j}'
        folder.mkdir(parents=True,exist_ok=True)
        chosen=[a['code'] for a in keys if 'j'+str(j) in a['judges']]
        random.Random(901+j).shuffle(chosen)
        for i in range(0,len(chosen),3):
            partids=chosen[i:i+3]
            sheet=Image.new('RGB',(960,len(partids)*390),'#263046')
            for pos,code in enumerate(partids):
                sheet.paste(Image.open(cards/(code+'.jpg')),(0,pos*390))
            sheet.save(folder/f'{i//3+1:02}.jpg',quality=95)
        (folder/'ids.txt').write_text('\n'.join(chosen)+'\n')
if __name__=='__main__':
    make_key()
    render()
