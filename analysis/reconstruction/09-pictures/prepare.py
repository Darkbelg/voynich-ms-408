from source import *
from windows import windows
from regions import maps
from collections import defaultdict
from functools import lru_cache
get=lru_cache(1)(source)
def render(c,role,rng):
    a=np.asarray(c.convert('L'),dtype=float)
    bg=np.percentile(a,91)
    # Omit substrate and compress midtones. No interpolation across an erased region.
    m=np.clip((bg-a-26)*2.65,0,255).astype('uint8')
    y,x=np.where(m>40)
    img=Image.fromarray(255-m).crop((x.min(),y.min(),x.max()+1,y.max()+1))
    w,h=(410,410) if role<=5 else ((560,390) if role==6 else (1560,310))
    s=min((w-52)/img.width,(h-52)/img.height)
    img=img.resize((round(img.width*s),round(img.height*s)),Image.Resampling.LANCZOS)
    card=Image.new('L',(w,h),255)
    card.paste(img,(rng.randint(12,w-img.width-12),rng.randint(12,h-img.height-12)))
    return card
def sheet(cards,cols,w,h):
    out=Image.new('L',(cols*w,((len(cards)+cols-1)//cols)*(h+18)),245)
    for j,(id,card) in enumerate(cards):
        x=j%cols*w;y=j//cols*(h+18)
        card=card.copy();card.thumbnail((w,h))
        out.paste(card,(x,y+18));ImageDraw.Draw(out).text((x+4,y),id,fill=0)
    return out
if __name__=='__main__':
    rng=random.Random(920261217)
    keys=[];images={}; bundles=defaultdict(list)
    for key,items in maps.items():
        n,u,v,_,_=windows[key[0]]
        for j,(role,b) in enumerate(items):
            loc=key+'-'+str(j)
            box=[(u if i%2==0 else v)+2*z for i,z in enumerate(b)]
            c=get(n).crop(box)
            images[loc]=render(c,role,rng)
            keys.append(dict(loc=loc,role=role,scan=n,group=dev[n],box=box))
            bundles[role].append((loc,images[loc]))
    for r,b in bundles.items():
        sheet(b,6 if r<6 else 4,155 if r<6 else 264,155 if r<6 else 157).save('private/audit%d.png'%r)
    if not Path('decisions.json').exists():quit()
    held=json.load(open('decisions.json'))
    codes=random.SystemRandom()
    saved=Path('private/tokens.json')
    tokens=json.load(open(saved)) if saved.exists() else {}
    def tok(s):
        if s not in tokens:
            t='%06X'%codes.randrange(16**6)
            assert t not in tokens.values()
            tokens[s]=t
        return tokens[s]
    packets=defaultdict(list);geo=[]
    for k in keys:
        loc=k['loc'];r=k['role'];b=k['box'];k['held']=held.get(loc,'')
        if not k['held']:
            for q in ([r,5] if r<5 else [r]):
                k[str(q)]=tok(str(q)+'/'+loc)
                packets[q].append((k[str(q)],images[loc]))
        if loc[:2] in ['a1','b1','b2','c1','c2','c3','d1','e1','f1','g1']:
            k['map']=tok(loc[:2]);k['slot']=tok('slot/'+loc)
            geo.append([k['map'],k['slot'],'T' if r==6 else 'P',(b[0]+b[2])//2,(b[1]+b[3])//2,(b[2]-b[0])//100])
    saved.write_text(json.dumps(tokens,indent=2))
    Path('private/key.json').write_text(json.dumps(keys,indent=1))
    for q,data in packets.items():
        data.sort()
        for i in range(0,len(data),12):
            cols,w,h=(3,410,410) if q<6 else ((3,560,390) if q==6 else (1,1560,310))
            sheet(data[i:i+12],cols,w,h).save('packets/%d-%02d.png'%(q,i//12))
    with open('packets/geometry.csv','w') as f:
        wr=csv.writer(f);wr.writerow(['map','id','type','x','y','width_band'])
        for m in sorted(set(g[0] for g in geo)):
            a=[g for g in geo if g[0]==m]
            x=min(g[3] for g in a);y=min(g[4] for g in a)
            for _,id,t,u,v,w in sorted(a):wr.writerow([m,id,t,u-x,v-y,w])
