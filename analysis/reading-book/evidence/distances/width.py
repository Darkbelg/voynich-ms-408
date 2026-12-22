"""Which part of the row is responsible for a short interval?"""
from .find import *
from statistics import median,mean
def main():
    ps=book()
    idx={(s,a.ink):(r,i) for group,s,p,r in valid(ps) for i,a in enumerate(r.sites)}
    body={t['left']:t for t in table(HERE/'legroom/sites.tsv')}
    data=[]
    for t in table(OUT/'cases.tsv'):
        s=int(t['scan'])
        r,i=idx[s,int(t['left'])]
        a,b=r.sites[i:i+2]
        prev=sum(x.seg==a.seg for x in r.sites[:i])
        post=sum(x.seg==a.seg for x in r.sites[i+2:])
        u=body.pop(t['left'])
        assert t['right']==u['right'] and u['box_gap']==t['gap']
        q=t['continuation'].split('+')[0]
        d=int(u['optical']) if u['status']=='stable' else None
        shape='open' if d==None else 'close' if d<=6 else 'mid' if d<20 else 'wide'
        data.append(dict(t,px=u['optical'],status=u['status'],body=shape,prior_sites=prev,following_sites=post,
            edge='start' if prev==0 else 'end' if post==0 else 'one' if min(prev,post)==1 else 'inside',
            start_row=int(i==0),end_row=int(i+2==len(r.sites)),start_page=int(r.n==1),
            outcome='unknown' if not q else 'arch' if q=='57' else 'pocket' if q=='75' else 'other'))
    assert not body
    write(OUT/'place.tsv',data)
    report=[]
    for sample in ['all','reserve','dev']:
        for metric in ('kind','body'):
            for kind in ('close','mid','wide','open'):
                for edge in ('all','start','end','one','inside','interior'):
                    forms=[t for t in data if (sample=='all' or t['split']==sample) and t[metric]==kind and
                        (edge=='all' or t['edge']==edge or (edge=='interior' and t['edge']=='inside' and not t['start_page']))]
                    if not forms:continue
                    rec=dict(sample=sample,metric=metric,gap=kind,edge=edge,n=len(forms),scans=len({t['scan'] for t in forms}),
                            first_line=sum(t['start_page'] for t in forms),row_start=sum(t['start_row'] for t in forms),row_end=sum(t['end_row'] for t in forms))
                    for outcome in ('arch','pocket','other','unknown'):rec[outcome]=sum(t['outcome']==outcome for t in forms)
                    report.append(rec)
    write(OUT/'places.tsv',report)
if __name__=='__main__':main()
