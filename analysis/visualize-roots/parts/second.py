"""Anonymous second scoring in a new order. Never show the first ratings to the second reader."""
import random
from collections import defaultdict
from PIL import Image,ImageDraw,ImageFont
from prepare import HERE,read,save,sources,photograph
def make():
    records=sources()
    for r in read('display.tsv'):
        if r['box']: records[r['id'],r['part']]['box']=r['box']
    codemap={r['code']:r['large'] for r in read('codes.tsv')}
    draws={r['id']:f.stem for f in (HERE/'observations').glob('*.tsv') for r in read(f)}
    edits={(r['small'],r['part'],r['code']):r['box'] for r in read('adjustments.tsv')}
    keys=[]
    batches=defaultdict(list)
    # Assign a new reader outside both previous small drawing assignments.
    origins={f.stem:read(f) for f in (HERE/'reviews').glob('*.tsv')}
    active=set(origins)
    for k in sorted(origins):
        possible=[n for n in sorted(active) if n!=k and n not in {draws[r['small']] for r in origins[k]}]
        n=possible[-1]
        active.remove(n)
        for r in origins[k]:
            if (r['small'],r['part']) not in batches[n]:
                batches[n].append((r['small'],r['part']))
    font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',16)
    root=HERE/'second'
    root.mkdir(exist_ok=True)
    (HERE/'ratings').mkdir(exist_ok=True)
    rows=defaultdict(list)
    for group in origins.values():
        for r in group:rows[r['small'],r['part']].append(r['code'])
    for n,pairs in sorted(batches.items()):
        for start in range(0,len(pairs),5):
            out=Image.new('RGB',(6*260,5*212),'#f4f1e7')
            pen=ImageDraw.Draw(out)
            file=n+'-'+str(start//5+1)+'.jpg'
            for j,(i,p) in enumerate(pairs[start:start+5]):
                codes=rows[i,p].copy()
                random.Random('compare'+p+i).shuffle(codes)
                keys.append(dict(small=i,part=p,reader=n,file=file,**dict(zip('ABCDE',codes))))
                for k,code in enumerate(['']+codes):
                    a,b=k*260,j*212
                    pen.rectangle((a,b,a+259,b+211),fill=('#154336' if not k else ('#f4f1e7' if j%2 else '#e4dfd4')))
                    pen.text((a+5,b+2),('ABCDE'[k-1] if k else f'{i} · {p}'),fill=('#154336' if k else '#fff'),font=font)
                    row=records[codemap[code] if k else i,p].copy()
                    row['box']=edits.get((i,p,code),row['box'])
                    img=photograph(row)
                    img.thumbnail((250,184))
                    out.paste(img,(a+130-img.width//2,b+23+(184-img.height)//2))
            out.save(root/file,quality=92)
    save('second-key.tsv',keys)
if __name__=='__main__':make()
