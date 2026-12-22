from .predict import *
EXTRA={
  'briar':'101005001-0 101011001-0',
  'heath':'192029001-9 192029030-36 192030034-40 192031028-34 192043001-20 192044001-26 192045001-8',
  'maple':'183046023-42 183053026-42 184001016-36',
  'ash':'194046033-48 194040031-47 195020001-15',
  'pine':'136050032-49 137014010-27',
  'elm':'146033006-15 136030001-5 145027008-17 145028039-48 149103001-4',
  'cedar':'41008008-17 61008008-17 147013001-10 147025001-10 147031001-10',
  'rowan':'193006006-23 163105001-4 200015045-50 200016001-8 200045045-50 200046001-8'}
def main():
    ps=edition()
    by={a.ink:(r,i) for s,rr in rows(ps).items() for r in rr for i,a in enumerate(r.sites)}
    full=[]
    for name,pairs in EXTRA.items():
        areas=[]
        for j,c in enumerate(pairs.split(),1):
            a,b=map(int,c.split('-'))
            r,l=by[a]
            m=r.sites[l:]
            if b:m=[t for t in m if t.ink<=a//1000*1000+b]
            reg=dict(area=name+str(j),photo=str(HERE.parents[2]/ps[r.s-1]['source']),rectangle=box(m))
            areas.append(reg)
            full.append(dict(**reg,scan=r.s,row=r.n,kind=r.kind,first=a,last=m[-1].ink,inks=' '.join(str(t.ink) for t in m)))
            print(name,j,r.s,r.n,r.kind,len(m),m[-1].ink)
        (OUT/name).mkdir(exist_ok=True)
        write(OUT/name/'areas.tsv',areas)
    write(OUT/'extra.tsv',full)
if __name__=='__main__':main()
