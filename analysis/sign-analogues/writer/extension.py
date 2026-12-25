"""Narrower follow-up. Run with the shared book available."""
from test import collect,table,d,save,Counter,defaultdict,read
def check(words,runs,segments):
    cases=[];sums=[];details=[]
    blocks={(int(z['scan']),int(z['line'])):z['sample'] for z in table(d/'locations.tsv')}
    for (s,seg),ms in segments.items():
        ws=list(dict.fromkeys(m['word'] for m in ms))
        for k,w in enumerate(ws[1:-1],1):
            t=ws[k+1]
            if w not in runs or t not in runs:continue
            u=runs[w][0]; line=u['line']
            if line is None or any(m['line']!=line for m in runs[w]+runs[t]):continue
            sample='plants' if 4<=s<=113 else 'pools' if 135<=s<=154 else blocks.get((s,line))
            if not sample:continue
            q=tuple((m['variant'] or m['code']) if m['code']!='G13' else 'G13.'+str(m['slants'])+(m.get('returnVariant') or '') for m in runs[w])
            if q[-1]!='G75' or len(q)<3:continue
            nxt=tuple(m['code'] for m in runs[t][:2])
            cue=int(nxt==('G87','G3'))
            firm=int(words[w]['before']==words[w]['after']=='clear')
            def append(base,value):
                cases.append([sample,s,line,w,read(base),value,cue,firm,read(nxt),words[w]['ink'],words[w]['box']])
            append(q[:-1],0)
            if len(q)>=4 and q[-2]=='G64': append(q[:-2],1)
    save('extension','sample scan line word base long cue clear following ink box',cases)
    for sm in ['fit','check','pilot','pools','plants']:
        for strict in (0,1):
            groups=defaultdict(Counter)
            for sample,s,l,w,b,k,y,f,*_ in cases:
                if sample==sm and f>=strict:groups[s,b][k,y]+=1
            byscan=defaultdict(float); vals=[]
            for (s,b),c in groups.items():
                n=c.total(); a=c[1,0]+c[1,1]; z=c[0,1]+c[1,1]
                if not 0<a<n or not 0<z<n:continue
                pred=a*z/n
                byscan[s]+=c[1,1]-pred
                vals.append([n,a,z,c[1,1],pred,a*z*(n-a)*(n-z)/(n*n*(n-1))])
                details.append([sm,strict,s,b,*vals[-1]])
            out=[sm,strict,len(byscan),sum(t>0 for t in byscan.values()),len(vals),*[sum(v[i] for v in vals) for i in range(6)]]
            print(out)
            sums.append(out)
    head=' total long cue observed expected variance'
    save('cells','section clear scan base'+head,details)
    save('follow','section clear scans positive strata'+head,sums)
if __name__=='__main__':check(*collect())
