from pathlib import Path
import sys,random,itertools,subprocess,csv,os,collections,concurrent.futures,tempfile
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from corpus import read,save,FACES
from collections import Counter
ROOT=Path(__file__).resolve().parent
os.chdir(ROOT)
def choose():
    rows=list(csv.reader(open('results/start.tsv'),delimiter='\t'))
    prior={d['ink']:d for f in ('masked','details') for d in read('../results/'+f+'.tsv') if d['scan']!='195'}
    seen=collections.defaultdict(set)
    for f in ['masked','details']:
        for d in read('../results/'+f+'.tsv'):
            seen[d['ink']].add((6 if f=='masked' else 0)+int(int(d['panel'])>=3))
    def item(section,anchor,ms):
        n=int(ms[0][0]); num=ms[0][2]
        x=int(ms[0][7]); y=round((int(ms[0][8])+int(ms[0][10]))/2)
        w,h=228,124
        left=min(max(0,x-66),int(FACES[n]['width'])-w)
        top=min(max(0,y-68),int(FACES[n]['height'])-h)
        pat=''.join(dict(G296='o',G2='=',G5='^')[m[3]] for m in ms)
        assert all(m[0]==ms[0][0] for m in ms)
        return dict(section=section,scan=n,folio=FACES[n]['yale_label'],run=ms[0][1],anchor=anchor,ink=num,
                    ids=' '.join(m[2] for m in ms),pattern=pat,left=left,top=top,width=w,height=h,
                    boxes=' '.join(','.join(m[7:11]) for m in ms),symbols=' '.join(m[5] for m in ms))
    cases=[]
    for k,g in itertools.groupby(rows,lambda d:d[1] if d[0]=='195' and d[3] in ('G2','G296') else None):
        if k:
            ms=list(g)
            cases.append(item('passage' if ms[0][2][:6] in ('195036','195037','195038') else 'page','-',ms))
    for j,d in enumerate(rows):
        if d[2] not in prior:continue
        p=prior.pop(d[2]);ms=rows[j+1:j+len(p['ids'].split())]
        e=item('comparison',d[2],ms)
        assert e['pattern']==p['pattern'] and [m[2] for m in ms]==p['ids'].split()[1:]
        cases.append(e)
    assert len(cases)==637 and not prior
    rng=random.Random(4083720)
    buckets=[[] for i in range(8)]
    rng.shuffle(cases)
    for c in sorted(cases,key=lambda d: {'passage':0,'comparison':1,'page':2}[d['section']]):
        banned=set(seen[c['anchor']])
        if c['section']=='passage':banned.update((2,4,6,7))
        for i,s in enumerate([115,116,159,161,175,176]):
            if c['scan']==s:banned.add(i)
        i=min((i for i in range(8) if i not in banned),key=lambda j:(len(buckets[j]),j))
        buckets[i].append(c)
    allrows=[]
    for i,group in enumerate(buckets):
        rng.shuffle(group)
        for j,c in enumerate(group):
            allrows.append(dict(panel=4*i+j//20+1,tile=j%20+1,**c))
    return allrows
def call(*args):
    subprocess.run(['vips',*map(str,args)],env=dict(os.environ,VIPS_CONCURRENCY='1'),check=True)
def panels(rows):
    with tempfile.TemporaryDirectory(dir=ROOT) as td:
        def make(n):
            paths=[]
            for d in rows:
                if d['panel']!=n:continue
                f=Path(td)/f"{n}-{d['tile']}.png"
                src=ROOT.parents[2]/FACES[d['scan']]['file']
                call('crop',src,f,d['left'],d['top'],d['width'],d['height'])
                paths.append(str(f))
            sheet=Path(td)/f"{n}.png"
            call('arrayjoin',' '.join(paths),sheet,'--across',4,'--shim',10,'--background',245)
            call('resize',sheet,f'plates/panel{n}.png',1.65,'--kernel','linear')
            print(n,len(paths),flush=True)
        with concurrent.futures.ThreadPoolExecutor(5) as pool:list(pool.map(make,range(1,33)))
if __name__=='__main__':
    rows=choose()
    save('design/key.tsv',rows)
    print(Counter(r['section'] for r in rows),Counter(r['panel'] for r in rows),flush=True)
    save('sources.tsv',(r for r in read('../gallery-sources.tsv') if int(r['order']) in {d['scan'] for d in rows}))
    panels(rows)
