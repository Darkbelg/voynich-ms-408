from .predict import *
from statistics import mean
def pool(file):
    for p in (file,'new-'+file):
        for t in table(OUT/(p+'.tsv')):
            yield t,'new' if t['fold']=='7' else 'reserve' if t['fold']=='0' else 'dev'
def main():
    data=defaultdict(list)
    lineno={}
    for t,p in pool('prediction'):
        lineno[t['first']]=t['row']
        if t['available']=='1':data[p,t['rule'],t['room']].append(t)
    report=[]
    for (p,r,w),g in data.items():
        right=lambda f:sum(t[f]==t['truth'] for t in g)
        cut=lambda f:sum(int(float(t[f])>=.5)==int(t['joint']) for t in g)
        report.append(dict(test=p,rule=r,width=w,n=len(g),available=sum(int(t['known']) for t in g),mode=right('mode'),base=right('base'),pair=right('pair'),both=right('both'),
            cuts=sum(int(t['joint']) for t in g),basecut=cut('cut_base'),trycut=cut('cut'),first=sum(int(t['start']) for t in g),last=sum(int(t['end']) for t in g)))
    write(OUT/'scores.tsv',report)
    data.clear()
    for t,p in pool('swap'):
        if lineno[t['a']]==lineno[t['b']] or t['known']=='0':continue
        for cond in ('all','tags','pos','strict'):
            if cond in ('tags','pos') and t[cond]=='0':continue
            if cond=='strict' and (t['tags']=='0' or t['pos']=='0' or t['echo']=='1'):continue
            data[p,t['rule'],cond].append(t)
    report=[]
    for (p,r,c),g in sorted(data.items()):
        s=defaultdict(list)
        for t in g:s[t['scan']].append(float(t['answer']))
        report.append(dict(test=p,rule=r,condition=c,n=len(g),scans=len(s),correct=sum(sum(v) for v in s.values()),ties=sum(t['answer']=='0.5' for t in g),scan_average=round(mean(map(mean,s.values())),5)))
    write(OUT/'swaps.tsv',report)
if __name__=='__main__':main()

