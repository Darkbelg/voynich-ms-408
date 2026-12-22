from .find import *
from random import Random
def main():
    ps=book()
    rs=rows(ps)
    byink={(r.s,a.ink):(r,i) for rr in rs.values() for r in rr for i,a in enumerate(r.sites)}
    positions=defaultdict(list)
    targets=[]
    def add(batch,s,k,typ,before,after):
        r,i=byink[s,k]
        x=r.sites[max(0,i-before):i+1+after]
        if typ=='turn':
            assert i+1==len(r.sites)
            x.extend(r.next.sites[:after])
        positions[batch].append((s,x))
        p=ps[s-1]
        targets.append(dict(batch=batch,scan=s,label=p['label'],row=r.n,kind=r.kind,ink=k,type='end' if typ=='turn' else 'inside',source=typ,first=x[0].ink,last=x[-1].ink,local=str(ROOT/p['source']),yale=p['yale']))
    for t in table(OUT/'matched.tsv'):
        s,k=int(t['scan']),int(t['left'])
        batch={26:'elm',28:'elm',44:'fir',112:'fir',136:'oak',137:'oak',142:'maple',154:'ash' if int(t['row'])<15 else 'pine',180:'birch',193:'birch',203:'teak',205:'teak'}[s]
        add(batch,s,k,'interval',2,3)
    taken={t['ink'] for t in targets}
    for t in table(HERE/'legroom/sites.tsv'):
        if t['status']!='stable' or int(t['optical'])>6 or int(t['left']) in taken:continue
        s,k=int(t['scan']),int(t['left'])
        add('reed' if s<=66 else 'fern' if s<=119 else 'rush',s,k,'optical',2,3)
    for s,k in [(183,183028052),(183,183044025),(194,194012053),(194,194035054),(74,74002018),(74,74007008)]:add('rose' if s==183 else 'lily',s,k,'turn',4,7)
    for s,k,b,a in [(37,37006012,6,7),(44,44001014,3,4),(45,45003014,3,4)]:add('ivy',s,k,'repeat',b,a)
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
    write(OUT/'sample.tsv',targets)
if __name__=='__main__':main()
