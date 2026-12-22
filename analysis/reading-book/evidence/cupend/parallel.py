"""All five-site insertions, exact closing matches and tight exceptions."""
from .select import *
def main():
    ps=book()
    rs=rows(ps)
    summary=[]
    for group,scans in [('pine',{77,112,137}),('beech',{149,154,184})]:
        folder=OUT/group
        folder.mkdir(exist_ok=True)
        packet=[]
        for t in table(OUT/'transfer.tsv'):
            if not ((t['size']=='5' and '1' in (t['tail'],t['same_end'])) or
                    (t['size']!='0' and t['tail']=='1' and int(t['gap'])<=6)):continue
            s=int(t['scan'])
            if s not in scans:continue
            p=ps[s-1]
            r,i=next((r,i) for r in rs[s] for i,t0 in enumerate(r.sites) if t0.ink==int(t['left']))
            x=r.sites[max(0,i-5):i+5]
            packet.extend(dict(file=p['source'],ink=t.ink,box=' '.join(map(str,t.box))) for t in x)
            summary.append(dict(batch=group,scan=s,label=p['label'],row=r.n,kind=r.kind,ink=t['left'],pair='',type='inside',gap=t['gap'],first=x[0].ink,last=x[-1].ink,local=str(ROOT/p['source']),yale=p['yale']))
        assert len({z['ink'] for z in packet})==len(packet)
        write(folder/'locations.tsv',packet)
    assert len(summary)==8
    write(OUT/'parallel.tsv',summary)
if __name__=='__main__':main()
