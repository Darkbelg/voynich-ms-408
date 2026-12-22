"""Anonymous packets for scene and ink checks on the ordinary Yale photographs."""
from make import *
import subprocess,random
target=re.compile('◇▲[■△]◆●★✚')
def inside(r):return bool(target.search(r['text']))
def centre(r):
    a,b,c,d=map(int,r['box'].split())
    return ((a+c)//2,(b+d)//2)
def cmd(*args):subprocess.run(list(map(str,args)),check=True)
if __name__=='__main__':
    docs={int(r['order']):r for r in rows(A.parent/'index.csv',',')}
    data=[dict(r,packet=part) for part in ('development','test','anchor') for r in get('data/'+part+'.tsv')]
    views=collections.defaultdict(list)
    for r in data:views[int(r['scan'])].append(r)
    nums=[n for n,rs in views.items() if any(map(inside,rs))]
    rng=random.Random(2741)
    rng.shuffle(nums)
    mapping=[]
    def photo(n):return A.parent/docs[n]['file']
    for i,n in enumerate(nums,1):
        rs=views[n]
        locations=[r for r in rs if inside(r)]
        other=[r for r in rs if not inside(r) and len(r['text'])>=4 and '?' not in r['text']]
        locations += rng.sample(other,min(2,len(other)))
        locations.sort(key=lambda r:centre(r)[::-1])
        W,H=int(docs[n]['width']),int(docs[n]['height'])
        factor=min(960/W,800/H)
        ident=f'P{i:02}'
        for j,r in enumerate(locations,1):
            x,y=centre(r)
            mapping.append(dict(page=ident,point=j,x=round(x*factor),y=round(y*factor),scan=n,word=r['word'],original_x=x,original_y=y,
                                role='whole' if target.fullmatch(r['text']) else 'inside' if inside(r) else 'control'))
        cmd('vips','thumbnail',photo(n),HERE/f'visual/pages/{ident}.jpg[Q=91]',960,'--height',800)
    save('visual/key.tsv',mapping)
    save('visual/points.tsv',({k:r[k] for k in ('page','point','x','y')} for r in mapping))
    print('views',len(nums),'points',len(mapping),flush=True)
    marks=project(nums)
    examples=[]
    for token in '■△':
        for part in ('development','test','anchor'):
            byscan=collections.defaultdict(list)
            for r in data:
                m=target.fullmatch(r['text'])
                if r['packet']==part and m and m[0][2]==token:byscan[r['scan']].append(r)
            pool=[rng.choice(group) for group in byscan.values()]
            examples+=rng.sample(pool,min(5 if part!='anchor' else 1,len(pool)))
    controls=[r for r in data if int(r['scan']) in nums and not inside(r) and re.search('▲[△■]◆',r['text'])]
    examples+=rng.sample(controls,min(6,len(controls)))
    rng.shuffle(examples)
    key=[]
    for i,r in enumerate(examples,1):
        n,j=int(r['scan']),int(r['word'])
        m=re.search('▲[△■]◆',r['text'])
        tall=marks[n,j][m.start()+1]
        l,t,u,b=map(int,tall[7:11])
        x,y=(l+u)//2-128,(t+b)//2-86
        key.append(dict(window=i,scan=n,word=j,ink=tall[2],token=tall[5],x=x,y=y,role='whole' if inside(r) else 'control'))
        cmd('vips','crop',photo(n),HERE/f'ink/packet/{i:02}.png',x,y,310,172)
    save('ink/key.tsv',key)
    print('windows',len(key))
