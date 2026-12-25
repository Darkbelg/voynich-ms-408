"""Ordinary Yale crops. The first sheet stops before the ending."""
import random,subprocess,tempfile
from evaluate import table,a,d,save
def v(*s):subprocess.run(['vips',*map(str,s)],check=True)
picked={w:t for r in table(d/'attached.tsv') if r['left']=='G87 G3 G296 G296' for t in ('G64','G75')
        for w in r[t].split() if w[:3] in ('180','191','195','204')}
ls=[r for r in table(a/'dictionary/10-review/visual/symbols/current/locations.tsv') if r['word'] in picked and r['code']=='G3']
assert len(ls)==len(picked)==32
random.Random(408).shuffle(ls)
with tempfile.TemporaryDirectory() as work:
    for style in ('tips','context'):
        rows=[]
        for i,r in enumerate(ls):
            s=int(r['scan'])
            src=next((a.parent/'images').glob(str(s)+'_*.tif'))
            l,t,u,b=map(int,r['box'].split())
            x,y,w,h=(l-26,t-15,88,96) if style=='tips' else (l-95,t-65,310,204)
            target=f'{work}/{i}.png'
            v('crop',src,target,x,y,w,h)
            rows.append([i+1, r['word'],r['ink'],r['box'], x,y,w,h,picked[r['word']]])
        v('arrayjoin',' '.join(f'{work}/{i}.png' for i in range(len(ls))),d/(style+'.png'),'--across',8 if style=='tips' else 4,'--shim',6,'--background',235)
        save(style,'position word ink box x y width height ending',rows)
