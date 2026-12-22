"""Supply continuous passages for each open reading without the proposed answers."""
from .select import *
def main():
    ps=book()
    rs=rows(ps)
    tests=[t for t in table(OUT/'mask.tsv') if not t['x'] and t['guess']]
    selection=[]
    for group,scans in [('alder',{19,25,27,41,47}),('apple',{70,88,92,94,95}),('birch',{96,100}),('elm',{102,109,118,135}),('fig',{140,141,142}),('pear',{143,151,155,157}),('plum',{195,199,202})]:
        folder=OUT/group
        folder.mkdir(exist_ok=True)
        packet=[]
        targets=[t for t in tests if int(t['scan']) in scans]
        Random(408).shuffle(targets)
        for t in targets:
            s=int(t['scan'])
            p=ps[s-1]
            r,i=next((r,i) for r in rs[s] for i,t0 in enumerate(r.sites) if t0.ink==int(t['ink']))
            x=r.sites[max(0,i-3):i+3]
            packet.extend(dict(file=p['source'],ink=t.ink,box=' '.join(map(str,t.box))) for t in x)
            selection.append(dict(batch=group,scan=s,label=p['label'],row=r.n,kind=r.kind,ink=t['ink'],pair='',type='inside',gap=t['gap'],first=x[0].ink,last=x[-1].ink,local=str(ROOT/p['source']),yale=p['yale']))
        assert len({z['ink'] for z in packet})==len(packet)
        write(folder/'locations.tsv',packet)
        print(group,len(targets),len(packet))
    assert len(tests)==len(selection)
    write(OUT/'unread.tsv',selection)
if __name__=='__main__':main()
