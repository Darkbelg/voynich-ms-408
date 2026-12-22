from corpus import *
from random import Random
import tempfile
def selected():
    return [d for d in read(OUT/'pairs.tsv') if d['policy']=='local' and d['rule']=='all' and d['sample']!='fit'
         and d['axis']=='link' and d['fixed']=='2' and d['direction']!='0']
def build():
    rng=Random(7084)
    events={d['ink']+'/'+d['part']:d for d in read(OUT/'predictions.tsv')}
    subset=[(i,s,events[p[s+'_ink']+'/'+p[s+'_part']]) for i,p in enumerate(selected(),1) for s in ('a','b')]
    used={d['ink'] for _,_,d in subset}
    assert len(used)==68
    subset.extend((0,'-',d) for d in rng.sample([e for e in events.values() if e['ink'] not in used],12))
    rng.shuffle(subset)
    pages,_=load()
    key=[]
    with tempfile.TemporaryDirectory(dir=ROOT) as td:
        paths=[]
        for i,(pair,side,d) in enumerate(subset):
            n=int(d['scan']);row=pages[n,int(d['row'])]
            m=row.m[int(d['place'])-1]
            cx=round(m.l+(m.r-m.l)*(.4 if m.c=='G7' else .23))
            cy=round(float(d['y']))
            l=max(0,cx-68);t=cy-111
            file=Path(td)/f'{i}.png'
            run(['vips','crop',ROOT.parents[1]/FACES[n]['file'],file,str(l),str(t),'255','166'])
            paths.append(str(file))
            key.append(dict(panel=i//20+1,tile=i%20+1,pair=pair,side=side,left=l,top=t,w=255,h=166,**d))
        for i in range(0,len(paths),20):
            strip=Path(td)/'out.png'
            run(['vips','arrayjoin',' '.join(paths[i:i+20]),strip,'--across','4','--shim','10','--background','245'])
            run(['vips','resize',strip,ROOT/f'plates/detail{i//20+1}.png','1.65','--kernel','linear'])
    save(ROOT/'design/detail-key.tsv',key)
if __name__=='__main__':build()
