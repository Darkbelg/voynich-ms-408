"""Forecast an obscured end without using its dimensions or any supplied divisions."""
from .base import *
import math
def source(ps,rev):
    for r,u,w in segments(ps):
        if rev:u=u[::-1];w=w[::-1]
        g=[gap(b,a) if rev else gap(a,b) for a,b in pairwise(u)]
        for i in range(2,len(w)):
            if w[i]=='!' or w[i-1] not in ('G296','G87') or set(w[i-2:i])&{'?','!'}:continue
            j=i-2
            while j>0 and i-j<4 and w[j-1] not in ('?','!'):j-=1
            yield dict(scan=r.s,row=r.n,ink=u[i].ink,first=u[j].ink,last=u[i-1].ink,band=panel(r.s),rev=int(rev),dl=g[i-2],dr=g[i-1],raw=text([full(a) for a in u[j:i+1]]),context=w[j:i],answer=w[i],box=box(u[j:i+1]))
def score(data,close):
    if close:data=[r for r in data if max(r['dl'],r['dr'])<15]
    labels=sorted({r['answer'] for r in data if r['answer']!='?'})
    for band in range(7):
        freqs=defaultdict(Counter)
        for t in data:
            if t['band'] in (band,0) or t['answer']=='?':continue
            ctx=t['context']
            for i in range(1,len(ctx)+1):freqs[ctx[-i:]][t['answer']]+=1
        for t in data:
            if t['band']!=band:continue
            ctx=t['context']
            s=t|dict(context=text(ctx),close=int(close))
            for i in range(1,5):
                if i>len(ctx):
                    for key in ('n','guess','p','log'):s[key+str(i)]=''
                    continue
                f=freqs[ctx[-i:]]
                n=sum(f.values())
                if i==1:p={k:(1+f[k])/(len(labels)+n) for k in labels}
                else:p={k:(4*p[k]+f[k])/(4+n) for k in labels}
                z=max(p,key=p.get)
                s['n'+str(i)]=n
                s['guess'+str(i)]=z
                s['p'+str(i)]=round(p[z],7)
                s['log'+str(i)]=round(math.log2(p[t['answer']]),8) if t['answer']!='?' else ''
            yield s
def main():
    ps=edition()
    result=[];reports=[]
    for rev in (0,1):
        wanted=['G75 G296','G54 G87'] if rev else ['G2 G296','G2 G87']
        data=list(source(ps,rev))
        for close in (0,1):
            trials=[r for r in score(data,close) if ' '.join(r['context'].split()[-2:]) in wanted]
            result.extend(trials)
            for pair in wanted:
                for sample in ('reserve','development'):
                    batch=[r for r in trials if ' '.join(r['context'].split()[-2:])==pair and (r['band']==0)==(sample=='reserve') and r['answer']!='?']
                    for step in (2,3,4):
                        s=str(step)
                        base=str(min(step-1,2))
                        v=[r for r in batch if r['guess'+s]]
                        if not v:continue
                        def hit(r,k):return int(r['guess'+k]==r['answer'])
                        def bits(r):return r['log'+s]-r['log'+base]
                        reports.append(dict(rev=rev,close=close,context=pair,set=sample,base=base,more=s,n=len(v),old=sum(hit(r,base) for r in v),new=sum(hit(r,s) for r in v),changed=sum(r['guess'+base]!=r['guess'+s] for r in v),bits=mean(map(bits,v)),wins=sum(bits(r)>0 for r in v),loss=sum(bits(r)<0 for r in v)))
    write(OUT/'predictions.tsv',result)
    write(OUT/'open.tsv',[r for r in result if r['answer']=='?'])
    write(OUT/'scores.tsv',reports)
if __name__=='__main__':main()
