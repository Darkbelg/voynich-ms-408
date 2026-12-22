"""Use the visual book's default shapes, without taking index runs as words."""
from collections import defaultdict, Counter
import json
import subprocess
from typing import NamedTuple
from check import HERE, write

SCANS = [*range(135,155), *range(183,206)]
class Mark(NamedTuple):
    ink: str
    code: str
    x: int
    y: int
    right: int
    bottom: int

def read():
    folder=HERE.parent
    m=json.loads((folder/'parallel/lines/map.js').read_text().removeprefix('const lineMap=').rstrip(';\n'))
    raw=subprocess.check_output(['node',str(folder/'grounding/display.cjs'),*map(str,SCANS)],text=True)
    byrun=defaultdict(list)
    for line in raw.splitlines():
        p,w,id,g,v,s,d,l,t,r,b,feature=line.split('\t')
        byrun[int(p),int(w)].append(Mark(id,g if d==feature=='0' else '?',*map(int,[l,t,r,b])))
    for p in SCANS:
        for i,words in sorted(m[str(p)]['rows'].items(),key=lambda z:int(z[0])):
            yield p,int(i),[a for w in words for a in byrun[p,w]]

def survey():
    local=[]
    margins=[]
    for p,line,m in read():
        c=[x.code for x in m]
        for i,a in enumerate(m):
            end=i==len(m)-1
            right=None if end else m[i+1].x-a.right
            if end or right>=20:
                margins.append(dict(scan=p,row=line,ink=a.ink,code=a.code,gap=right,
                    position='end' if end else '20-80' if right<=80 else '81-150' if right<=150 else '>150',
                    x=a.x,y=a.y,r=a.right,b=a.bottom))
            if c[i:i+4]!=['G3','G296','G296','G64']:continue
            u=m[i:i+4]
            after=m[i+4] if i+4<len(m) else None
            local.append(dict(scan=p,row=line,ink=' '.join(k.ink for k in u),x=min(k.x for k in u),
                y=min(k.y for k in u),r=max(k.right for k in u),b=max(k.bottom for k in u),
                preceding=c[i-1] if i else 'START',left_gap=a.x-m[i-1].right if i else '',
                max_internal=max(b.x-a.right for a,b in zip(u,u[1:])),
                next=after.code if after else 'END',next_id=after.ink if after else '',
                right_gap=after.x-u[-1].right if after else ''))
    write('four-shapes.tsv',local)
    write('edge-sites.tsv',margins)
    counts=[]
    for name,pages in [('135-154',range(135,155)),('183-205',range(183,206))]:
        for pos in ('end','20-80','81-150','>150'):
            dist=Counter(k['code'] for k in margins if k['scan'] in pages and k['position']==pos)
            counts.append(dict(scans=name,measure='G799',condition=pos,sites=dist.total(),matches=dist['G799'],unknown=dist['?']))
        loc=[k for k in local if k['scan'] in pages and k['max_internal']<=20]
        for gap in (None,10,15,20,25):
            hit=[k for k in loc if gap is None or k['left_gap']=='' or k['left_gap']>=gap]
            counts.append(dict(scans=name,measure='following G75',condition='any' if gap is None else 'left gap >= '+str(gap)+' or start',
                sites=len(hit),matches=sum(k['next']=='G75' and k['right_gap']<=20 for k in hit),unknown=sum(k['next']=='?' for k in hit)))
    write('ink-summary.tsv',counts)
if __name__=='__main__':survey()

