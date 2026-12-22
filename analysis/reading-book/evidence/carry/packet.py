from ..model import book,HERE,rows,write
from collections import defaultdict
OUT=HERE/'carry'
def make():
 ps=book()
 rr=rows(ps)
 packets=defaultdict(list)
 src=[]
 for s,rlist in rr.items():
    for r in rlist:
        if r.kind!='line' or r.bad:continue
        for i,a in enumerate(r.sites):
            if a.first!=7 or [v.codes for v in r.sites[i:i+5]]!=[(7,),(57,),(8,),(63,),(57,)]:continue
            pp={80:'old',110:'old',188:'new',193:'new',191:'double',197:'pair',202:'last',205:'last'}[s]
            seq=r.sites[max(0,i-2):i+8]
            for t in seq:
                packets[pp].append(dict(file=ps[s-1]['source'],ink=t.ink,box=' '.join(map(str,t.box))))
            print(s,r.n,i,seq[0].ink,seq[-1].ink,[(v.ms[0][2] or v.codes,v.reason,ps[s-1]['evidence'][v.idx][:2]) for v in seq])
            src.append(dict(scan=s,row=r.n,pos=i+1,seg=a.seg,group=a.ink,batch=pp,first=seq[0].ink,last=seq[-1].ink,
                     gaps=' '.join(str(v.box[0]-u.box[2]) for u,v in zip(seq,seq[1:])),local=str(HERE.parents[2]/ps[s-1]['source']),yale=ps[s-1]['yale']))
 for name,packet in packets.items():
    d=OUT/name
    d.mkdir(exist_ok=True)
    write(d/'locations.tsv',packet)
 write(OUT/'passages.tsv',src)
if __name__=='__main__':make()
