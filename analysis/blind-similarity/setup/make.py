from sample import *
from itertools import combinations
def h(a):
    return hashlib.sha256(('opening-pilot-v1|'+a).encode()).hexdigest()
F={t['folio']:t for t in read('setup/frame.csv') if t['reason']=='candidate'}
T={t['folio']:t for t in read('setup/boxes.csv') if t['tx']}
S=sorted(set(F[n]['sheet'] for n in T),key=h)
def arrange(rem,groups):
    if not rem:return groups
    a=rem[0]
    for j in sorted(range(3),key=lambda j:(len(groups[j]),h(a+str(j)))):
        if len(groups[j])>=[5,5,4][j] or any(s[0]==a[0] for s in groups[j]):continue
        g=[x[:] for x in groups];g[j].append(a)
        r=arrange(rem[1:],g)
        if r:return r
groups=arrange(S,[[],[],[]]);print(groups)
key=[]; content={}
for n,t in T.items():
    f=F[n];g=next(i for i,G in enumerate(groups,1) if f['sheet'] in G)
    (b,db),(a,da)=sample(t)
    info=index[n+'r']
    key.append(dict(panel=g,folio=n,sheet=f['sheet'],picture=h('pic'+n)[:5].upper(),writing=h('txt'+n)[:5].upper(),x=float(t['tx'])/int(info['width']),y=float(t['ty'])/int(info['height']),density=db,**{k:v for k,v in t.items() if k!='folio'},tr=int(t['tx'])+450,tb=int(t['ty'])+250,p_density=da,hand=f['hand'],ZL_header=f['ZL_header'],**info))
    content[n]={'picture':a,'writing':b}
assert len({r[c] for r in key for c in ('picture','writing')})==2*len(key)
write('keys/pages.csv',key)
for c,target in [('picture','alpha'),('writing','beta')]:
    folder=Path('packets')/target;folder.mkdir(exist_ok=True)
    cards=[];pairs=[]
    for i,k in enumerate(sorted(range(1,4),key=lambda k:h(c+str(k))),1):
        block=sorted([r for r in key if r['panel']==k],key=lambda r:h('order'+r[c]))
        assert len(block)==len(groups[k-1])*2
        w=content[block[0]['folio']][c].width+36
        im=Image.new('L',(2*w,305*(len(block)//2)),255);pen=ImageDraw.Draw(im)
        for j,r in enumerate(block):
            x=(j%2)*w;y=(j//2)*305
            pen.text((x+15,y+6),r[c],font_size=21,fill=0)
            im.paste(content[r['folio']][c],(x+15,y+38))
            cards.append(dict(id=r[c],flag='',features=''))
        im.save(folder/f'board{i}.png')
        for a,b in combinations(block,2):
            pairs.append(dict(left=a[c],right=b[c],score='',reason=''))
    write(folder/'pair_template.csv',pairs)
    write(folder/'card_template.csv',cards)
    print(c,len(cards),len(pairs))
