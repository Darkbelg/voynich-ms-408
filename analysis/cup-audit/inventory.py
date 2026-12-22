"""Reproduce the inventory from the visual book, independent of word or letter assumptions."""
from pathlib import Path
import collections,json,csv,os,itertools,statistics,math,subprocess
ROOT=Path(__file__).resolve().parent
os.chdir(ROOT)
def read(p):
    with open(p) as f:return list(csv.DictReader(f,delimiter='\t'))
def save(p,rows):
    rows=list(rows)
    with open(p,'w') as f:
        out=csv.DictWriter(f,fieldnames=rows[0],delimiter='\t',lineterminator='\n')
        out.writeheader();out.writerows(rows)
def emitted():
    return subprocess.check_output(['node','../grounding/display.cjs',*map(str,range(1,214))])
def load(path='design/current.tsv'):
    rows=[]
    seen=collections.Counter()
    with open(path) as f:
        for i,line in enumerate(f):
            n,run,id,g,v,s,t,l,y,r,b,feature=line.rstrip('\n').split('\t')
            seen[id]+=1
            rows.append(dict(scan=int(n),run=run,ink=id,part=seen[id],code=g,variant=v,sign=s,
                tentative=int(t),left=int(l),top=int(y),right=int(r),bottom=int(b),feature=int(feature),pos=i))
    return rows
def raw_records():
    data={}
    for n in range(1,214):
        pg=json.loads(Path(f'../parallel/data/{n:03}.js').read_text().split(',',1)[1].rstrip('\n);'))
        for m in pg:
            assert m[1] and (n,str(m[0])) not in data
            data[n,str(m[0])]=m
    return data
def chunks(rows):
    for k,g in itertools.groupby(rows,lambda m:(m['scan'],m['run']) if m['code'] in ('G2','G296') else None):
        if k:yield list(g)
def angledata():
    return {k:x[4] for k,x in raw_records().items()}
def sources():
    return {int(d['order']):d for d in read('../grounding/sources.tsv')}
def measure(ms,angles):
    n=ms[0]['scan']
    a=angles[n,ms[0]['ink']]
    u,v=math.cos(math.radians(a)),math.sin(math.radians(a))
    xs,ys=[],[]
    for m in ms:
        l,t,r,b=[m[k] for k in ('left','top','right','bottom')]
        x,y=(l+r)/2,(t+b)/2
        # The book supplies axis-aligned bounding rectangles even for a
        # rotated passage. Avoid inflating a rotated box by a second diagonal.
        width=math.hypot(u*(r-l),v*(b-t))
        height=math.hypot(v*(r-l),u*(b-t))
        for sign in (-1,1):
            xs.append(x*u+y*v+sign*width/2)
            ys.append(y*u-x*v+sign*height/2)
    xp,yp=(min(xs)+max(xs))/2,(min(ys)+max(ys))/2
    return dict(angle=a,cx=round(u*xp-v*yp,2),cy=round(v*xp+u*yp,2),w=round(max(xs)-min(xs),2),h=round(max(ys)-min(ys),2))
def key(ms,a):
    return dict(scan=ms[0]['scan'],run=ms[0]['run'],ink=ms[0]['ink'],part=ms[0]['part'],pos=ms[0]['pos'],
        ids=' '.join(m['ink'] for m in ms),pattern='+'.join(m['code'] for m in ms),
        boxes=' '.join(','.join(str(m[k]) for k in ('left','top','right','bottom')) for m in ms),
        **measure(ms,a))
def main():
    rows=load()
    angles=angledata()
    src=sources()
    seq=list(chunks(rows))
    touched=collections.Counter()
    spans=[];guides=[]
    for i,ms in enumerate(seq,1):
        for j,m in enumerate(ms):
            touched[m['pos']]+=1
            guides.append(dict(site=i,ordinal=j+1,**key([m],angles)))
        spans.append(dict(site=i,**key(ms,angles)))
    assert touched==collections.Counter(m['pos'] for m in rows if m['code'] in ('G2','G296'))
    scans=sorted({d['scan'] for d in guides})
    assert len(guides)==32869 and scans==sorted(set(range(3,207))-{117})
    assert all(Path(src[n]['file']).is_file() for n in scans)
    save('design/sites.tsv',spans);save('design/guides.tsv',guides)
    save('design/sources.tsv',[src[n] for n in scans])
    print(len(scans),'scans',len(spans),'sites',len(guides),'guides')
    print(collections.Counter(d['pattern'] for d in spans))
    print(sum(d['angle']%360!=0 for d in spans),'rotated',max(d['w'] for d in spans),max(d['h'] for d in spans))
    print('angles varying inside',sum(len({angles[m['scan'],m['ink']] for m in ms})>1 for ms in seq))
if __name__=='__main__':main()
