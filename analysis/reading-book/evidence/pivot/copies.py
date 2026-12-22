"""Inspect the remaining instances of the ten-location sequence and both outer flanks."""
from .select import OUT
from ..model import book,rows,table,write
from random import Random
def main():
    ps=book()
    rs=rows(ps)
    source=list(table(OUT/'parallel.tsv'))
    targets=[r for r in source if int(r['first']) not in {157040001,197011001,191005019}]
    summary=[]
    for group,scans in {'pairA':{140,149},'pairB':{151},'pairC':{186,189},'pairD':{194,203},'pairE':{204}}.items():
        folder=OUT/group
        folder.mkdir(exist_ok=True)
        data=[]
        seqs=[a for a in targets if int(a['scan']) in scans]
        Random(408).shuffle(seqs)
        for t in seqs:
            s=int(t['scan'])
            r,i=next((r,i) for r in rs[s] for i,a in enumerate(r.sites) if a.ink==int(t['first']))
            part=r.sites[max(0,i-2):i+14]
            summary.append(dict(batch=group,scan=s,folio=ps[s-1]['label'],row=r.n,target=t['first'],first=part[0].ink,last=part[-1].ink,local=t['local'],yale=t['yale']))
            data.extend(dict(file=ps[s-1]['source'],ink=t.ink,box=' '.join(map(str,t.box))) for t in part)
        write(folder/'locations.tsv',data)
    assert len(summary)==11
    write(OUT/'copies.tsv',summary)
if __name__=='__main__':main()
