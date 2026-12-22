"""Freeze the review sample and supply positioned, labelled-dictionary reading packets."""
import csv,collections,random,json,subprocess,tempfile,os,itertools
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
HERE=Path(__file__).resolve().parent
os.chdir(HERE)
ROOT=HERE.parents[3]
def read(path):
    with open(path) as f:return list(csv.DictReader(f,delimiter='\t'))
def save(path,rows):
    rows=list(rows)
    with open(path,'w') as f:
        out=csv.DictWriter(f,fieldnames=rows[0],delimiter='\t',lineterminator='\n')
        out.writeheader();out.writerows(rows)
def source_register():
    return {int(d['order']):dict(d,file='../../'+d['file']) for d in read('../../../grounding/sources.tsv')}
src=source_register()
def load(path='design/book.tsv'):
    rows=[]
    seen=collections.Counter()
    with open(path) as f:
        for i,line in enumerate(f):
            n,run,id,g,v,s,t,l,y,r,b,feature=line.rstrip('\n').split('\t')
            seen[id]+=1
            rows.append(dict(scan=int(n),run=run,ink=id,part=seen[id],code=g,variant=v,sign=s,
                tentative=int(t),left=int(l),top=int(y),right=int(r),bottom=int(b),feature=int(feature),pos=i))
    return rows
def stretches(ms):
    for k,g in itertools.groupby(ms,lambda m:(m['scan'],m['run']) if m['code'] in ('G2','G296') else None):
        if k:yield list(g)
def bundle(ms):
    n=ms[0]['scan']
    return dict(scan=n,run=ms[0]['run'],ink=ms[0]['ink'],ids=' '.join(m['ink'] for m in ms),
        parts=' '.join(str(m['part']) for m in ms),left=min(m['left'] for m in ms),top=min(m['top'] for m in ms),
        right=max(m['right'] for m in ms),bottom=max(m['bottom'] for m in ms),
        position=ms[0]['pos'],pattern='+'.join(m['code'] for m in ms))
def prepare():
    rows=load()
    index=collections.defaultdict(list)
    for m in rows:index[m['ink']].append(m)
    checks=read('../results/checks.tsv')
    earlier={id for d in checks for id in d['ids'].split()}
    decisions={r['ink']:r for r in read('../results/decisions.tsv')}
    pool=[]
    for d in checks:
        if decisions.get(d['ink'],{}).get('action',d['status'])!='open':continue
        ms=[m for id in dict.fromkeys(d['ids'].split()) for m in index[id]]
        assert d['ids'].split()==[m['ink'] for m in ms] and d['boxes'].split()==[','.join(str(m[k]) for k in ['left','top','right','bottom']) for m in ms]
        pool.append(dict(**bundle(ms),kind='recheck'))
    assert len(pool)==148
    runs=list(stretches(rows))
    records=[bundle(ms) for ms in runs]
    save('design/whole.tsv',records)
    ns=sorted({m['scan'] for m in records}|{d['scan'] for d in pool})
    save('design/sources.tsv',[src[n] for n in ns])
    candidates=[d for d in records if d['scan'] in range(183,195) and not earlier.intersection(d['ids'].split()) and d['right']-d['left']<=120 and d['bottom']-d['top']<45]
    rng=random.Random(4083721)
    for code,k in [('G296',11),('G2',11),('G296+G296',11),('G2+G296',11)]:
        pool.extend(dict(**d,kind='comparison') for d in rng.sample([d for d in candidates if d['pattern']==code],k))
    guides=[*read('../../../parallel/review/late-guide/examples.tsv'),*read('../../../dictionary/10-review/visual/reader-guide/examples.tsv')]
    rng.shuffle(pool)
    private=[]
    for ix,d in enumerate(pool):
        group=ix//24+1
        tile=ix%24+1
        n=d['scan'];info=src[n]
        w,h=268,146
        x=min(max(0,(d['left']+d['right']-w)//2),int(info['width'])-w)
        y=min(max(0,(d['top']+d['bottom']-h)//2),int(info['height'])-h)
        assert x<=d['left']<d['right']<=x+w and y<=d['top']<d['bottom']<=y+h
        for e in guides:
            if n==int(e['scan']):
                assert (int(e['left'])>=d['right'] or int(e['right'])<=d['left'] or int(e['top'])>=d['bottom'] or int(e['bottom'])<=d['top']), (d,e)
        private.append(dict(group=group,tile=tile,x=x,y=y,w=w,h=h,**d))
    save('design/private.tsv',private)
    for group in range(1,9):
        save(f'sheets/{group}.tsv',[dict(tile=d['tile'],scan=d['scan'],ink=d['ink'],left=d['left'],top=d['top'],right=d['right'],bottom=d['bottom'],file=src[d['scan']]['file']) for d in private if d['group']==group])
    print(len(records),'stretches',sum(map(len,runs)),'guides',len(ns),'scans',len(private),'review locations')
    return private
def call(*args):
    subprocess.run(['vips',*map(str,args)],env=dict(os.environ,VIPS_CONCURRENCY='1'),check=True)
def panel(group,rows):
    # Draw external registration lines only. No highlighting over the handwriting.
    with tempfile.TemporaryDirectory(dir=HERE) as name:
        base=Path(name);paths=[]
        for i,d in enumerate(rows):
            x,y,w,h=[d[k] for k in ('x','y','w','h')]
            l,t,r,b=[d[k] for k in ('left','top','right','bottom')]
            l+=8-x;r+=8-x;t+=6-y;b+=6-y
            f=base/f'{i}.png'
            call('crop',src[d['scan']]['file'],f,x,y,w,h)
            bg=base/f'{i}.svg'
            bg.write_text(f'<svg xmlns="http://www.w3.org/2000/svg" width="284" height="158"><rect width="284" height="158" fill="#f3f1e8"/><path d="M {l},3 H {r} M {l},155 H {r} M 4,{t} V {b} M 280,{t} V {b}" fill="none" stroke="#ad381b" stroke-width="3"/></svg>')
            canvas=base/f'c{i}.png';out=base/f'tile{i}.png'
            call('extract_band',bg,canvas,0,'--n',3)
            call('insert',canvas,f,out,8,6)
            paths.append(str(out))
        for i in [0,1]:
            tmp=base/f'{i}-small.png'
            call('arrayjoin',' '.join(paths[i*12:i*12+12]),tmp,'--across',3,'--shim',2,'--background',204)
            call('resize',tmp,f'sheets/{group}-{i+1}.png',1.8,'--kernel','linear')
        print('sheets ready',group,flush=True)
if __name__=='__main__':
    items=prepare()
    with ThreadPoolExecutor(5) as pool:list(pool.map(lambda g:panel(g,[r for r in items if r['group']==g]),range(1,9)))
