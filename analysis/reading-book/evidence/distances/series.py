"""Supply the full set of maximal runs in continuous context without identifying the cuts."""
from .find import *
from random import Random
def main():
    ps=book()
    rs=rows(ps)
    positions=defaultdict(list)
    targets=[]
    for t in table(OUT/'alternation.tsv'):
        s=int(t['scan'])
        r=next(r for r in rs[s] if r.n==int(t['row']))
        i=next(i for i,a in enumerate(r.sites) if a.ink==int(t['first']))
        j=i+int(t['length'])
        assert r.sites[j-1].ink==int(t['last'])
        batch=next(name for bound,name in [(27,'leaf'),(52,'root'),(80,'bud'),(96,'seed'),(140,'pod'),(149,'tree'),(155,'bark'),(206,'nut')] if s<=bound)
        x=r.sites[max(0,i-1):j+1]
        positions[batch].append((s,x))
        p=ps[s-1]
        targets.append(dict(batch=batch,scan=s,label=p['label'],row=r.n,kind=r.kind,ink=t['first'],type='inside',source='series',
          first=x[0].ink,last=x[-1].ink,local=str(ROOT/p['source']),yale=p['yale']))
    for batch,items in positions.items():
        dest=OUT/batch
        dest.mkdir(exist_ok=True)
        packet={}
        Random(408).shuffle(items)
        for s,x in items:
            for a in x:
                packet[a.ink]=dict(file=ps[s-1]['source'],ink=a.ink,box=' '.join(map(str,a.box)))
        write(dest/'locations.tsv',list(packet.values()))
        print(batch,len(packet))
    write(OUT/'series.tsv',targets)
if __name__=='__main__':main()
