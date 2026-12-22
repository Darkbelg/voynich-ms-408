"""Photograph sheets for one-part comparisons. Never consult names, words, or old rankings."""
import csv,json,math,random
from collections import Counter,defaultdict
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
HERE=Path(__file__).resolve().parent
SITE=HERE.parent
entries=json.loads((SITE/'atlas.js').read_text()[12:].strip(' ;\n'))['entries']
def read(p):
    with open(HERE/p) as f:return list(csv.DictReader(f,delimiter='\t'))
def save(p,rows):
    with open(HERE/p,'w') as f:
        out=csv.DictWriter(f,fieldnames=rows[0],delimiter='\t',lineterminator='\n')
        out.writeheader()
        out.writerows(rows)

def sources():
    obs={}
    for path in sorted((HERE/'observations').glob('*.tsv')):
        for row in read(path):
            i,part=row['id'],row['part']
            assert i in entries and part in ['root','leaf','head'] and (i,part) not in obs,row
            assert row['role'] in ['main','extra'] and row['confidence'] in ['clear','low'] and len(row)==7,row
            l,t,r,b=map(int,row['box'].split(','))
            assert 0<=l<r<=100 and 0<=t<b<=100,row
            obs[i,part]=row
    for change in read('amendments.tsv'):
        key=change['id'],change['part']
        orig=obs.pop(key)
        if change['field']=='omit':continue
        orig[change['field']]=change['value']
        obs[orig['id'],orig['part']]=orig
    assert {i for i,p in obs}==set(entries),set(entries)-{i for i,p in obs}
    assert all(sum(r['role']=='main' for (j,p),r in obs.items() if j==i)==1 for i in entries)
    return obs

# The old atlas contributes only independent descriptive tags for the same part.
rename=dict(threads='strands',ring='banded',rings='banded',bars='horizontal',bar='horizontal',swelling='swollen',
            pair='paired',fingers='fork',hook='hooked',taper='tapered',fringe='fringed',
            holes='holes',curling='curled',tiers='rows',stripe='striped',notch='notched',dots='spotted')
colors=set('red green dark pale brown yellow blue ochre'.split())
def terms(row):
    e=entries[row['id']]
    orig=e[{'root':'base','leaf':'blade','head':'head'}[row['part']]]
    tags={rename.get(t,t):.48 for t in orig}
    tags.update({t:1 for t in row['tags'].split()})
    return tags
def comparison(a,b,weights):
    common=sum(weights.get(t,1)*min(a[t],b[t]) for t in a.keys()&b.keys())
    total=sum(weights.get(t,1)*v for t,v in a.items())+sum(weights[t]*v for t,v in b.items())
    return round(200*common/total,6)
def packet(obs):
    keys=[]; roster=[]; pool={};scores=[]
    for part in ('root','leaf','head'):
        small=sorted([i for i,p in obs if p==part and not i.startswith('H')],key=int)
        large=sorted([i for i,p in obs if p==part and i.startswith('H') and obs[i,p]['confidence']=='clear'])
        assert len(large)>=15
        random.Random('408'+part).shuffle(large)
        codes={h:part[0].upper()+str(n).zfill(3) for n,h in enumerate(large,1)}
        pool[part]=codes
        roster.extend(dict(code=c,large=h,part=part) for h,c in codes.items())
        d={i:terms(obs[i,part]) for i in large+small}
        counts=Counter(t for h in large for t in d[h])
        weights={t:.24 if t in colors else 1+math.log((len(large)+1)/(v+1)) for t,v in counts.items()}
        for i in small:
            rated={h:comparison(d[i],d[h],weights) for h in large}
            eligible=sorted(large,key=lambda h:(-rated[h],h))
            scores.extend(dict(small=i,part=part,large=h,feature_score=rated[h]) for h in eligible)
            group=eligible[:15]
            random.Random(i+part).shuffle(group)
            keys.append(dict(small=i,part=part,file=i+'-'+part+'.jpg',choices=' '.join(codes[h] for h in group)))
    former={r['id']:int(f.stem) for f in (HERE/'observations').glob('*.tsv') for r in read(f)}
    batches=defaultdict(list)
    order=[9,10,11,12,13,14,15,16,17,18,1,2,3,6,7,8,4,5,19,20]
    for n,item in enumerate(keys):
        batches[order[n*20//len(keys)]].append(item)
    for j,items in sorted(batches.items()):
        for item in items:
            assert j!=former[item['small']]
            item['batch']=f'{j:02}'
        (HERE/'sheets'/f'{j:02}.txt').write_text('\n'.join(item['file'] for item in items)+'\n')
    save('candidates.tsv',scores)
    save('key.tsv',keys)
    save('codes.tsv',roster)
    return keys,pool


def photograph(row):
    with Image.open(SITE/'tiles'/(row['id']+'.jpg')) as im:
        w,h=im.size
        l,t,r,b=[v*([w,h][k%2])/100 for k,v in enumerate(map(int,row['box'].split(',')))]
        dx,dy=(r-l)*.045,(b-t)*.045
        out=im.crop((max(0,l-dx),max(0,t-dy),min(w,r+dx),min(h,b+dy)))
        out.thumbnail((330,230),Image.Resampling.LANCZOS)
        return out

def make():
    obs=sources()
    keys,pool=packet(obs)
    labels={code:photograph(obs[h,p]) for p in pool for h,code in pool[p].items()}
    (HERE/'sheets').mkdir(exist_ok=True)
    font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',16)
    def sheet(items,file,cols,w,h):
        out=Image.new('RGB',(cols*w,math.ceil(len(items)/cols)*h),'#f2eee5')
        pen=ImageDraw.Draw(out)
        for k,(label,im) in enumerate(items):
            x=k%cols*w;y=k//cols*h
            target=label.startswith('#')
            if target:pen.rectangle([x,y,x+w-1,y+h-1],fill='#154336')
            pen.text((x+7,y+1),label,font=font,fill='white' if target else '#154336')
            img=im.copy()
            img.thumbnail((w-10,h-27))
            out.paste(img,(x+(w-img.width)//2,y+22+(h-24-img.height)//2))
        out.save(HERE/'sheets'/file,quality=91)
    for p,codes in pool.items():
        items=[(c,labels[c]) for c in codes.values()]
        for n in range(0,len(items),48):
            sheet(items[n:n+48],f'all-{p}-{n//48+1}.jpg',6,230,178)
        print(p,len(items))
    for row in keys:
        i,p=row['small'],row['part']
        sheet([('#'+i+' · '+p,photograph(obs[i,p]))]+[(c,labels[c]) for c in row['choices'].split()],row['file'],4,312,225)
    print(len(keys),'comparison sheets')
if __name__=='__main__':make()
